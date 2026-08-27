from typing import Any
from pydantic import BaseModel


class AnalyticsResponse(BaseModel):
    answer: dict[str, Any]