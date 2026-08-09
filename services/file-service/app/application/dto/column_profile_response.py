from pydantic import BaseModel


class ColumnProfileResponse(BaseModel):
    name: str
    data_type: str
    null_count: int
    null_percentage: float
    unique_count: int
    sample_values: list