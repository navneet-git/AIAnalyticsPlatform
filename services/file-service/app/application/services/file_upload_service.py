from fastapi import UploadFile
from app.domain.entities.file import File as FileEntity
from app.domain.repositories.file_repository import FileRepository
from app.domain.storage.storage_service import StorageService
from pathlib import Path
from app.core.constants import ALLOWED_EXTENSIONS, MAX_FILE_SIZE
from app.core.exceptions import (
    FileTooLargeException,
    InvalidFileTypeException,
)
from uuid import uuid4
from app.api.dependencies.rag import get_rag_ingestion_service
from app.application.services.rag_ingestion_service import (
    RAGIngestionService,
)

class FileUploadService:

    def __init__(
        self,
        repository: FileRepository,
        storage_service: StorageService,
        ):
        self.repository = repository
        self.storage_service = storage_service

    async def upload(self, file: UploadFile):
        extension = self._validate_extension(file)

        self._validate_file_size(file)

        stored_file_name = f"{uuid4()}{extension}"

        storage_path = await self.storage_service.save(file, stored_file_name)
        file_entity = FileEntity(
            file_name=file.filename,
            ##stored_file_name=stored_file_name,
            extension=extension,
            storage_path=str(storage_path),
        )
        saved_file = self.repository.create(file_entity)
         
        return saved_file

    def _validate_file_name(self, file: UploadFile) -> None:
        if not file.filename:
            raise InvalidFileTypeException(
                "File name is required."
            )
    
    def _validate_extension(self, file: UploadFile) -> str:
        self._validate_file_name(file)

        extension = Path(file.filename).suffix.lower()

        if extension not in ALLOWED_EXTENSIONS:
            raise InvalidFileTypeException(
                f"Unsupported file type: {extension}"
            )

        return extension

    def _validate_file_size(self, file: UploadFile) -> None:
        file.file.seek(0, 2)

        file_size = file.file.tell()

        file.file.seek(0)

        if file_size > MAX_FILE_SIZE:
            raise FileTooLargeException(
                "File size exceeds the maximum allowed size of 50 MB."
            )