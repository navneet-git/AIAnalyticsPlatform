from fastapi import Depends

from app.api.dependencies.repositories import get_file_repository

from app.application.services.data_processing_service import (
    DataProcessingService,
)

from app.application.services.chart_recommendation_service import (
    ChartRecommendationService,
)

from app.application.services.visualization_service import (
    VisualizationService,
)

from app.application.services.file_visualization_service import (
    FileVisualizationService,
)


def get_file_visualization_service(
    repository=Depends(get_file_repository),
):
    return FileVisualizationService(
        repository=repository,
        data_processing_service=DataProcessingService(),
        chart_recommendation_service=ChartRecommendationService(),
        visualization_service=VisualizationService(),
    )