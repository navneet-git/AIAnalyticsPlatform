from pydantic import BaseModel
from uuid import UUID
from datetime import datetime


class FileUploadResponse(BaseModel):
    id: UUID
    original_file_name: str
    stored_file_name: str
    extension: str
    storage_path: str
    uploaded_at: datetime

    model_config = {
        "from_attributes": True
    }