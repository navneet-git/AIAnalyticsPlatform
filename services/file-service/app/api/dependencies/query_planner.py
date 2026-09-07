from app.application.services.query_planner_service import (
    QueryPlannerService,
)
from app.api.dependencies.llm import get_llm_service


def get_query_planner_service() -> QueryPlannerService:

    llm_service = get_llm_service()

    return QueryPlannerService(
        llm_service=llm_service,
    )