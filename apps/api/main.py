from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from dotenv import load_dotenv

from db import get_db
from models import InterviewSession
from schemas import SessionCreateRequest, SessionCreateResponse

import uuid
from sqlalchemy import select
from storage import put_bytes
from tts import tts_mp3 , transcribe

from fastapi import UploadFile, File
from interviewer import decide_follow_up


load_dotenv()

app = FastAPI(title="Kaoz API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/api/session/create", response_model=SessionCreateResponse)
async def create_session(payload: SessionCreateRequest, db: AsyncSession = Depends(get_db)):
    s = InterviewSession(
        role=payload.role,
        language=payload.language,
        status="CREATED",
        current_question_index=0,
        cv_text=payload.cv_text,
        job_offer_text=payload.job_offer_text,
    )
    db.add(s)
    await db.commit()
    await db.refresh(s)
    return SessionCreateResponse(session_id=str(s.id), status=s.status)

@app.get("/api/session/{session_id}/question")
async def get_question(session_id: str, db: AsyncSession = Depends(get_db)):
    # 1) charger session
    sid = uuid.UUID(session_id)
    res = await db.execute(select(InterviewSession).where(InterviewSession.id == sid))
    s = res.scalar_one_or_none()
    if not s:
        return {"error": "session_not_found"}

    # 2) choisir question selon index (V1)
    idx = s.current_question_index
    if idx == 0:
        q_text = "Bonjour. Pouvez-vous vous présenter et m’expliquer pourquoi ce poste vous intéresse ? Répondez en 60 secondes maximum."
    else:
        q_text = "Pouvez-vous me donner un exemple concret d’une situation où vous avez dû résoudre un problème ?"

    # 3) générer audio
    audio_bytes = tts_mp3(q_text)

    # 4) upload MinIO
    key = f"sessions/{session_id}/questions/q{idx+1}.mp3"
    audio_url = put_bytes(key, audio_bytes, "audio/mpeg")

    # 5) retourner
    return {
        "session_id": session_id,
        "question_index": idx + 1,
        "question_text": q_text,      # utile en debug
        "audio_url": audio_url,
        "time_limit": 60
    }

@app.post("/api/session/{session_id}/answer")
async def answer(session_id: str, file: UploadFile = File(...), db: AsyncSession = Depends(get_db)):
    # 1) load session
    sid = uuid.UUID(session_id)
    res = await db.execute(select(InterviewSession).where(InterviewSession.id == sid))
    s = res.scalar_one_or_none()
    if not s:
        return {"error": "session_not_found"}

    # 2) read audio bytes
    audio_bytes = await file.read()

    # 3) store user audio on MinIO
    user_key = f"sessions/{session_id}/answers/a{(s.current_question_index+1)}.bin"
    user_audio_url = put_bytes(user_key, audio_bytes, file.content_type or "application/octet-stream")

    # 4) STT transcription
    transcript = transcribe(audio_bytes, filename=file.filename or "answer.wav")

    # 5) Decide follow-up vs next (V1 heuristic)
    # (on réutilise la question 1/2 en dur pour l’instant)
    if s.current_question_index == 0:
        question_text = "Présentation + motivation"
    else:
        question_text = "Exemple de résolution de problème"

    decision, response_text = decide_follow_up(question_text, transcript)

    # 6) If NEXT_QUESTION, increment index
    if decision == "NEXT_QUESTION":
        s.current_question_index += 1
        await db.commit()

    # 7) TTS response
    response_audio = tts_mp3(response_text)
    resp_key = f"sessions/{session_id}/responses/r{(s.current_question_index+1)}.mp3"
    response_audio_url = put_bytes(resp_key, response_audio, "audio/mpeg")

    return {
        "session_id": session_id,
        "decision": decision,
        "transcript": transcript,
        "user_audio_url": user_audio_url,
        "response_text": response_text,
        "response_audio_url": response_audio_url,
        "next_question_index": s.current_question_index + 1
    }
