import pandas as pd


class ChartRecommendationService:

    def recommend(
        self,
        df: pd.DataFrame,
    ) -> list[dict]:

        recommendations = []

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.tolist()

        categorical_columns = df.select_dtypes(
            include=["object", "category"]
        ).columns.tolist()

        datetime_columns = df.select_dtypes(
            include=["datetime"]
        ).columns.tolist()

        # Categorical + Numeric → Bar chart
        if categorical_columns and numeric_columns:
            recommendations.append({
                "chart_type": "bar",
                "x": categorical_columns[0],
                "y": numeric_columns[0],
            })

        # Date + Numeric → Line chart
        if datetime_columns and numeric_columns:
            recommendations.append({
                "chart_type": "line",
                "x": datetime_columns[0],
                "y": numeric_columns[0],
            })

        # Numeric + Numeric → Scatter chart
        if len(numeric_columns) >= 2:
            recommendations.append({
                "chart_type": "scatter",
                "x": numeric_columns[0],
                "y": numeric_columns[1],
            })

        return recommendations