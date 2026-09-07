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
        
    def analyze_question(
        self,
        file_path: str,
        question: str,
    ) -> dict:

        df = self.data_processing_service.read_file(
            file_path
        )

        return self._analyze_question(
            df,
            question,
        )


    def _analyze_question(
        self,
        df: pd.DataFrame,
        question: str,
    ) -> dict:

        question_lower = question.lower()

        # Detect average + month request
        if (
            "average" in question_lower
            and "month" in question_lower
        ):

            # Find possible month/date column
            month_column = None

            for column in df.columns:

                column_lower = str(column).lower()

                if (
                    "month" in column_lower
                    or "date" in column_lower
                ):
                    month_column = column
                    break

            # Find possible sales column
            sales_column = None

            for column in df.columns:

                column_lower = str(column).lower()

                if (
                    "sale" in column_lower
                    or "sales" in column_lower
                ):
                    sales_column = column
                    break

            if not month_column:
                return {
                    "question": question,
                    "error": "Month/date column could not be identified.",
                }

            if not sales_column:
                return {
                    "question": question,
                    "error": "Sales column could not be identified.",
                }

            result = (
                df.groupby(month_column)[sales_column]
                .mean()
                .reset_index()
            )

            return {
                "question": question,
                "operation": "average",
                "group_by": str(month_column),
                "metric": str(sales_column),
                "result": result.to_dict(
                    orient="records"
                ),
            }

        return {
            "question": question,
            "message": "No supported analytics operation detected.",
        }
        
    
    def execute_plan(
        self,
        df: pd.DataFrame,
        plan,
    ) -> dict:
        
        
        operation = plan.operation
        metric = plan.metric
        group_by = plan.group_by
        transform = plan.group_by_transform

        original_group_by = group_by
        
        if metric and metric not in df.columns:
            raise ValueError(
                f"Metric column '{metric}' not found."
            )

        if transform:
            if group_by not in df.columns:
                raise ValueError(
                    f"Group-by source column '{group_by}' not found."
                )

            if transform == "month":

                df = df.copy()

                df[group_by] = pd.to_datetime(
                    df[group_by],
                    dayfirst=True,
                    errors="coerce",
                )

                df["_analytics_group"] = (
                    df[group_by]
                    .dt.to_period("M")
                    .astype(str)
                )

                group_by = "_analytics_group"

            elif transform == "year":

                df = df.copy()

                df[group_by] = pd.to_datetime(
                    df[group_by],
                    dayfirst=True,
                    errors="coerce",
                )

                df["_analytics_group"] = (
                    df[group_by]
                    .dt.year
                )

                group_by = "_analytics_group"

            elif transform == "quarter":

                df = df.copy()

                df[group_by] = pd.to_datetime(
                    df[group_by],
                    dayfirst=True,
                    errors="coerce",
                )

                df["_analytics_group"] = (
                    df[group_by]
                    .dt.to_period("Q")
                    .astype(str)
                )

                group_by = "_analytics_group"

        if operation == "average":

            if not metric:
                raise ValueError(
                    "Metric is required for average operation."
                )

            if group_by:

                result = (
                    df.groupby(group_by)[metric]
                    .mean()
                    .reset_index()
                )

            else:

                result = {
                    "average": float(
                        df[metric].mean()
                    )
                }

        elif operation == "sum":

            if group_by:

                result = (
                    df.groupby(group_by)[metric]
                    .sum()
                    .reset_index()
                )

            else:

                result = {
                    "sum": float(
                        df[metric].sum()
                    )
                }

        elif operation == "count":

            if group_by:

                result = (
                    df.groupby(group_by)
                    .size()
                    .reset_index(
                        name="count"
                    )
                )

            else:

                result = {
                    "count": len(df)
                }

        elif operation == "max":

            result = {
                "max": float(
                    df[metric].max()
                )
            }

        elif operation == "min":

            result = {
                "min": float(
                    df[metric].min()
                )
            }

        else:

            raise ValueError(
                f"Unsupported analytics operation: {operation}"
            )

        if isinstance(result, pd.DataFrame):

            if transform:
                result = result.rename(
                    columns={group_by: original_group_by}
                )

            result = result.to_dict(
                orient="records"
            )

        return {
            "operation": operation,
            "metric": metric,
            "group_by": original_group_by,
            "result": result,
        }