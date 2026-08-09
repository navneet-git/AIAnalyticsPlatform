from pydantic import BaseModel

from app.application.dto.column_profile_response import (
    ColumnProfileResponse,
)

from app.application.dto.numeric_statistics_response import (
    NumericStatisticsResponse,
)


class DataProfileResponse(BaseModel):
    row_count: int
    column_count: int
    duplicate_row_count: int

    columns: list[ColumnProfileResponse]

    numeric_statistics: dict[
        str,
        NumericStatisticsResponse,
    ]