from pydantic import BaseModel, Field

class SessionCreateRequest(BaseModel):
    cv_text: str = Field(min_length=20)
    job_offer_text: str = Field(min_length=20)
    role: str = Field(default="RH")
    language: str = Field(default="fr")

class SessionCreateResponse(BaseModel):
    session_id: str
    status: str
