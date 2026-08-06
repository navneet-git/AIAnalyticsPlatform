import shutil
import uuid
from pathlib import Path

from fastapi import UploadFile

from app.domain.storage.storage_service import StorageService


class LocalStorageService(StorageService):

    def __init__(self):
        self.upload_dir = Path("storage/uploads")
        self.upload_dir.mkdir(parents=True, exist_ok=True)

    async def save(self, file: UploadFile) -> Path:

        extension = Path(file.filename).suffix

        unique_name = f"{uuid.uuid4()}{extension}"

        file_path = self.upload_dir / unique_name

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        return file_path