from fastapi import FastAPI, UploadFile, File, Depends
from app.application.dto.file_upload_response import FileUploadResponse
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

from app.api.exception_handlers import (
    invalid_file_type_handler,
    file_too_large_handler,
    file_not_found_handler,
)

from app.core.exceptions import (
    InvalidFileTypeException,
    FileTooLargeException,
    FileNotFoundException,
)

from app.application.dto.data_profile_response import (
    DataProfileResponse,
)

from app.application.services.file_analysis_service import (
    FileAnalysisService,
)

from app.api.dependencies.analysis import (
    get_file_analysis_service,
)

from app.application.dto.visualization_response import (
    VisualizationResponse,
)

from app.application.services.file_visualization_service import (
    FileVisualizationService,
)

from app.api.dependencies.visualization import (
    get_file_visualization_service,
)

from app.api.routes.analytics import router as analytics_router

from app.api.dependencies.rag import (
    get_rag_ingestion_service,
)

from app.application.services.rag_ingestion_service import (
    RAGIngestionService,
)

Base.metadata.create_all(bind=engine)
app = FastAPI()

app.add_exception_handler(
    InvalidFileTypeException,
    invalid_file_type_handler,
)

app.add_exception_handler(
    FileTooLargeException,
    file_too_large_handler,
)

app.add_exception_handler(
    FileNotFoundException,
    file_not_found_handler,
)

app.include_router(
    analytics_router
)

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

@app.post("/api/v1/files/upload", response_model=FileUploadResponse, status_code=201)
async def upload_file(
    file: UploadFile = File(...),
    service: FileUploadService = Depends(get_file_upload_service),
    rag_ingestion_service: RAGIngestionService = Depends(
        get_rag_ingestion_service
    ),    
):
    result = await service.upload(file)
    await rag_ingestion_service.ingest(
    file_id=str(result.id),
    file_path=result.storage_path,
)
    return result


@app.post(
    "/api/v1/files/{file_id}/profile",
    response_model=DataProfileResponse,
)
async def profile_file(
    file_id: str,
    service: FileAnalysisService = Depends(
        get_file_analysis_service
    ),
):
    return service.profile(file_id)

@app.post(
    "/api/v1/files/{file_id}/visualizations",
    response_model=list[VisualizationResponse],
)
async def generate_visualizations(
    file_id: str,
    service: FileVisualizationService = Depends(
        get_file_visualization_service
    ),
):
    return service.generate(file_id)

