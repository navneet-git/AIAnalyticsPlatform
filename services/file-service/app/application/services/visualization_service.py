import pandas as pd
import plotly.express as px
import json

from plotly.utils import PlotlyJSONEncoder

class VisualizationService:

    def create_bar_chart(
        self,
        df: pd.DataFrame,
        x: str,
        y: str,
    ):
        return px.bar(
            df,
            x=x,
            y=y,
        )

    def create_line_chart(
        self,
        df: pd.DataFrame,
        x: str,
        y: str,
    ):
        return px.line(
            df,
            x=x,
            y=y,
        )

    def create_scatter_chart(
        self,
        df: pd.DataFrame,
        x: str,
        y: str,
    ):
        return px.scatter(
            df,
            x=x,
            y=y,
        )

    def to_json(self, figure) -> dict:
        return json.loads(
            json.dumps(
                figure,
                cls=PlotlyJSONEncoder,
            )
        )