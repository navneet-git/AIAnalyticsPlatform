from pydantic import BaseModel, Field


class AnalyticsQueryRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=3,
        description="Natural language question about the uploaded dataset",
    )