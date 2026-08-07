from fastapi import Depends

from app.application.services.file_upload_service import FileUploadService
from app.api.dependencies.repositories import get_file_repository
from app.api.dependencies.storage import get_storage_service
from app.domain.repositories.file_repository import FileRepository
from app.domain.storage.storage_service import StorageService


def get_file_upload_service(
    repository: FileRepository = Depends(get_file_repository),
    storage_service: StorageService = Depends(get_storage_service),
) -> FileUploadService:

    return FileUploadService(
        repository=repository,
        storage_service=storage_service,
    )