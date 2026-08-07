import shutil
import uuid
from pathlib import Path

from fastapi import UploadFile

from app.domain.storage.storage_service import StorageService


class LocalStorageService(StorageService):

    def __init__(self):
        self.upload_dir = Path("storage/uploads")
        self.upload_dir.mkdir(parents=True, exist_ok=True)

    async def save(self, file: UploadFile, file_name: str) -> Path:

        destination = self.upload_dir / file_name

        with destination.open("wb") as buffer:
            while chunk := await file.read(1024 * 1024):
                buffer.write(chunk)

        return destination