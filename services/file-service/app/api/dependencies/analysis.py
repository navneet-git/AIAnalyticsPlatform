from fastapi import Depends

from app.application.services.data_processing_service import (
    DataProcessingService,
)
from app.application.services.file_analysis_service import (
    FileAnalysisService,
)
from app.api.dependencies.repositories import get_file_repository


def get_data_processing_service():
    return DataProcessingService()


def get_file_analysis_service(
    repository=Depends(get_file_repository),
    data_processing_service=Depends(
        get_data_processing_service
    ),
):
    return FileAnalysisService(
        repository=repository,
        data_processing_service=data_processing_service,
    )