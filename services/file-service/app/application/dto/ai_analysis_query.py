from pydantic import BaseModel


class AIAnalysisRequest(BaseModel):
    question: str