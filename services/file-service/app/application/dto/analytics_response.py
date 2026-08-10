from pydantic import BaseModel


class AnalyticsResponse(BaseModel):
    question: str
    answer: str