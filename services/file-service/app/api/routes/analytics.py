from fastapi import APIRouter, Depends, HTTPException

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

from app.api.dependencies.ai import get_ai_analysis_service

from app.api.dependencies.repositories import get_file_repository

from app.application.dto.ai_analysis_response import (
    AIAnalysisResponse,
)
from app.application.dto.ai_analysis_query import (
    AIAnalysisRequest,
)

from app.application.services.ai_analysis_service import (
    AIAnalysisService,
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

@router.post(
    "/files/{file_id}/ai-analysis",
    response_model=AIAnalysisResponse,
)
async def ai_analyze_file(
    file_id: str,
    request: AIAnalysisRequest,
    service: AIAnalysisService = Depends(
        get_ai_analysis_service
    ),
    repository=Depends(get_file_repository),
):
    file = repository.get_by_id(file_id)

    if not file:
        raise HTTPException(
            status_code=404,
            detail="File not found",
        )

    answer = await service.analyze(
        file_path=file.storage_path,
        question=request.question,
    )

    return AIAnalysisResponse(
        answer=answer,
    )