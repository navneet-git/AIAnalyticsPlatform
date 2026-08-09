from pydantic import BaseModel


class NumericStatisticsResponse(BaseModel):
    min: float | None
    max: float | None
    mean: float | None
    median: float | None
    std: float | None