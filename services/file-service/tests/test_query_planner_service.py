import pytest

from app.application.services.query_planner_service import (
    QueryPlannerService,
)


class MockLLMService:

    async def generate(
        self,
        prompt: str,
    ) -> str:

        return """
        {
            "operation": "average",
            "metric": "Sales",
            "group_by": "Month"
        }
        """


@pytest.mark.asyncio
async def test_create_average_sales_plan():

    service = QueryPlannerService(
        llm_service=MockLLMService()
    )

    plan = await service.create_plan(
        question="find out all months average sell",
        columns=[
            "Month",
            "Sales",
            "Product",
        ],
    )

    assert plan.operation == "average"
    assert plan.metric == "Sales"
    assert plan.group_by == "Month"