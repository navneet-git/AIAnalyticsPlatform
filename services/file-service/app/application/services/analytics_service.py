import pandas as pd


class AnalyticsService:

    def __init__(
        self,
        data_processing_service,
    ):
        self.data_processing_service = data_processing_service

    def analyze(
        self,
        file_path: str,
        question: str,
    ) -> dict:

        df = self.data_processing_service.read_file(
            file_path
        )

        return self._analyze_dataframe(
            df,
            question,
        )

    def _analyze_dataframe(
        self,
        df: pd.DataFrame,
        question: str,
    ) -> dict:

        numeric_columns = df.select_dtypes(
            include="number"
        )

        return {
            "question": question,

            "dataset": {
                "rows": len(df),
                "columns": len(df.columns),
                "column_names": df.columns.tolist(),
            },

            "data_types": {
                column: str(dtype)
                for column, dtype in df.dtypes.items()
            },

            "missing_values": df.isnull().sum().to_dict(),

            "statistics": numeric_columns.describe().to_dict(),
        }