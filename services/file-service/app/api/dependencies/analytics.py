from app.application.services.analytics_service import AnalyticsService
from app.api.dependencies.services import (
    get_data_processing_service,
)


def get_analytics_service() -> AnalyticsService:

    data_processing_service = get_data_processing_service()

    return AnalyticsService(
        data_processing_service=data_processing_service,
    )