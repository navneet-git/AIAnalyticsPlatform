from fastapi import FastAPI, UploadFile, File, Depends

from app.infrastructure.database.base import Base
from app.core.database import engine

from app.api.dependencies.repositories import get_file_repository
from app.infrastructure.repositories.file_repository_impl import (
    SqlAlchemyFileRepository,
)

from app.api.dependencies.storage import get_storage_service
from app.infrastructure.storage.local_storage_service import (
    LocalStorageService,
)
from app.application.services.file_upload_service import FileUploadService
from app.api.dependencies.services import get_file_upload_service

Base.metadata.create_all(bind=engine)
app = FastAPI()


@app.get("/files")
def get_files(
    repository: SqlAlchemyFileRepository = Depends(get_file_repository),
):
    return repository.get_all()

@app.post("/upload-test")
async def upload_test(
    file: UploadFile = File(...),
    storage: LocalStorageService = Depends(get_storage_service),
):
    path = await storage.save(file, file.filename)

    return {
        "filename": file.filename,
        "stored_at": str(path),
    }

@app.post("/api/v1/files/upload")
async def upload_file(
    file: UploadFile = File(...),
    service: FileUploadService = Depends(get_file_upload_service),
):
    result = await service.upload(file)

    return result