from fastapi import APIRouter, Depends

from app.application.dto.analytics_query import (
    AnalyticsQueryRequest,
)

from app.application.dto.analytics_response import (
    AnalyticsResponse,
)

from app.application.services.analytics_service import (
    AnalyticsService,
)

from app.application.services.data_processing_service import (
    DataProcessingService,
)

from app.api.dependencies.repositories import (
    get_file_repository,
)


router = APIRouter(
    prefix="/api/v1/files",
    tags=["Analytics"],
)


@router.post(
    "/{file_id}/analyze",
    response_model=AnalyticsResponse,
)
def analyze_file(
    file_id: str,
    request: AnalyticsQueryRequest,
    repository=Depends(get_file_repository),
):

    file = repository.get_by_id(file_id)

    if file is None:
        return {
            "question": request.question,
            "answer": "File not found.",
        }

    service = AnalyticsService(
        data_processing_service=DataProcessingService()
    )

    answer = service.analyze(
        file.storage_path,
        request.question,
    )

    return {
        "question": request.question,
        "answer": answer,
    }