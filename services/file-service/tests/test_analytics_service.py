import pandas as pd

from app.application.services.analytics_service import AnalyticsService
from app.application.models.analytics_plan import AnalyticsPlan


class MockDataProcessingService:

    def read_file(self, file_path: str) -> pd.DataFrame:

        return pd.DataFrame(
            {
                "Month": [
                    "Jan",
                    "Jan",
                    "Feb",
                    "Feb",
                    "Mar",
                    "Mar",
                ],
                "Sales": [
                    100,
                    200,
                    300,
                    500,
                    400,
                    600,
                ],
            }
        )


def test_average_sales_by_month():

    service = AnalyticsService(
        data_processing_service=MockDataProcessingService()
    )

    plan = AnalyticsPlan(
            operation="average",
            metric="Sales",
            group_by="Month",
    )

    result = service.execute_plan(
        df=service.data_processing_service.read_file("dummy.csv"),
        plan=plan,
    )

    assert result["operation"] == "average"
    assert result["metric"] == "Sales"
    assert result["group_by"] == "Month"

    assert result["result"] == [
        {
            "Month": "Feb",
            "Sales": 400.0,
        },
        {
            "Month": "Jan",
            "Sales": 150.0,
        },
        {
            "Month": "Mar",
            "Sales": 500.0,
        },
    ]
    

def test_monthly_sales_sum():

    data = {
        "Store": [1, 1, 1, 1, 1],
        "Date": [
            "05-02-2010",
            "12-02-2010",
            "19-02-2010",
            "26-02-2010",
            "05-03-2010",
        ],
        "Weekly_Sales": [
            100,
            200,
            300,
            400,
            500,
        ],
    }

    df = pd.DataFrame(data)

    service = AnalyticsService(
        data_processing_service=None
    )

    plan = type(
        "Plan",
        (),
        {
            "operation": "sum",
            "metric": "Weekly_Sales",
            "group_by": "Date",
            "group_by_transform": "month",
        },
    )()

    result = service.execute_plan(
        df=df,
        plan=plan,
    )

    assert result["result"][0]["Date"] == "2010-02"
    assert result["result"][0]["Weekly_Sales"] == 1000

    assert result["result"][1]["Date"] == "2010-03"
    assert result["result"][1]["Weekly_Sales"] == 500