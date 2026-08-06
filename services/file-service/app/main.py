from fastapi import FastAPI, UploadFile, File, Depends

from app.domain.entities.file import File as FileEntity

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
    path = await storage.save(file)

    return {
        "filename": file.filename,
        "stored_at": str(path),
    }