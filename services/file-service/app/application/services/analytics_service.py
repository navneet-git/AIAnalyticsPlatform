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
    ) -> str:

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
    ) -> str:

        return (
            f"Dataset contains {len(df)} rows "
            f"and {len(df.columns)} columns. "
            f"Question received: {question}"
        )