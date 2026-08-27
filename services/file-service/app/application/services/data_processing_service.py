import pandas as pd
from app.core.constants import ALLOWED_EXTENSIONS

class DataProcessingService:

    def read_file(self, file_path: str) -> pd.DataFrame:

        file_extension ="." + file_path.split(".")[-1]
        
        if file_extension in ALLOWED_EXTENSIONS and file_extension ==".csv":
            return pd.read_csv(file_path)
        elif file_extension in ALLOWED_EXTENSIONS:
            return pd.read_excel(file_path)
        
        raise ValueError(
            f"Unsupported file type: {file_path}"
        )
    
    def profile(self, df: pd.DataFrame) -> dict:

        row_count = len(df)

        columns = []

        for column in df.columns:

            series = df[column]

            null_count = int(series.isnull().sum())

            null_percentage = (
                (null_count / row_count) * 100
                if row_count > 0
                else 0
            )

            unique_count = int(series.nunique())

            sample_values = (
                series.dropna()
                .head(5)
                .tolist()
            )

            columns.append({
                "name": column,
                "data_type": str(series.dtype),
                "null_count": null_count,
                "null_percentage": round(
                    null_percentage,
                    2,
                ),
                "unique_count": unique_count,
                "sample_values": sample_values,
            })

        return {
            "row_count": row_count,
            "column_count": len(df.columns),
            "duplicate_row_count": int(
                df.duplicated().sum()
            ),
            "columns": columns,
            "numeric_statistics": self.numeric_statistics(df),
        }

    def statistics(self, df: pd.DataFrame) -> dict:

        numeric_df = df.select_dtypes(
            include="number"
        )

        if numeric_df.empty:
            return {}

        return numeric_df.describe().to_dict()
    
    def numeric_statistics(self,   df: pd.DataFrame,) -> dict:

        numeric_df = df.select_dtypes(
            include="number"
        )

        if numeric_df.empty:
            return {}

        result = {}

        for column in numeric_df.columns:

            series = numeric_df[column]

            result[column] = {
                "min": self._safe_value(series.min()),
                "max": self._safe_value(series.max()),
                "mean": self._safe_value(series.mean()),
                "median": self._safe_value(series.median()),
                "std": self._safe_value(series.std()),
            }

        return result

    def _safe_value(self, value):

        if pd.isna(value):
            return None

        return float(value)