from abc import ABC, abstractmethod
from pathlib import Path

from fastapi import UploadFile



class StorageService(ABC):

    @abstractmethod
    async def save(self, file: UploadFile, file_name: str) -> Path:
        """Save uploaded file and return its path."""
        pass