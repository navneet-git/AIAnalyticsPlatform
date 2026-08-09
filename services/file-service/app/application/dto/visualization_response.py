from pydantic import BaseModel


class VisualizationResponse(BaseModel):
    chart_type: str
    x: str
    y: str
    title: str
    chart: dict