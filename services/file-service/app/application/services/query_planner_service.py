import json

from app.application.models.analytics_plan import AnalyticsPlan
from app.application.interfaces.llm_service import ILLMService


class QueryPlannerService:

    def __init__(
        self,
        llm_service: ILLMService,
    ):
        self.llm_service = llm_service

    async def create_plan(
        self,
        question: str,
        columns: list[str],
    ) -> AnalyticsPlan:

        system_prompt = """
            You are an analytics query planner.

            Convert the user's question into a JSON analytics plan.

            Supported operations:
            - average
            - sum
            - count
            - max
            - min

            Rules:
            - metric must be an actual column from the supplied columns.
            - group_by must be an actual column from the supplied columns.
            - If the question asks for monthly analysis, identify the appropriate month/date column.
            - Return ONLY valid JSON.
            - Do not explain your answer.
            - If the question does not match any of the supported operations, return an empty JSON object: {}
            - Never invent a column that does not exist in the provided columns.

            JSON format:
            {
                "operation": "average",
                "metric": "Sales",
                "group_by": "Month"
            }
            """

        user_prompt = f"""
            Available columns:
            {json.dumps(columns)}

            User question:
            {question}
            """

        response = await self.llm_service.generate(
            f"{system_prompt}\n{user_prompt}"
        )

        plan_data = json.loads(response)

        return AnalyticsPlan(**plan_data)