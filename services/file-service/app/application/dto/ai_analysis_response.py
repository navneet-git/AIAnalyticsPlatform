from pydantic import BaseModel


class AIAnalysisResponse(BaseModel):
    answer: str