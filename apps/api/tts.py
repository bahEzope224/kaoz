import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def tts_mp3(text: str) -> bytes:
    resp = client.audio.speech.create(
        model="gpt-4o-mini-tts",
        voice="alloy",
        input=text,
    )
    return resp.read()

def transcribe(audio_bytes: bytes, filename: str = "answer.wav") -> str:
    # Le SDK attend un fichier-like avec un nom
    resp = client.audio.transcriptions.create(
        model="whisper-1",
        file=(filename, audio_bytes),
    )
    return resp.text