from typing import Optional
from pydantic import BaseModel


class AnalyticsPlan(BaseModel):
    operation: str
    metric: Optional[str] = None
    group_by: Optional[str] = None
    group_by_transform: Optional[str] = None