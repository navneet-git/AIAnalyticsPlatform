from app.infrastructure.storage.local_storage_service import (
    LocalStorageService,
)


def get_storage_service() -> LocalStorageService:
    return LocalStorageService()