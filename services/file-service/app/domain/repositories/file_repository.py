from abc import ABC, abstractmethod

from app.domain.entities.file import File


class FileRepository(ABC):

    @abstractmethod
    def create(self, file: File) -> File:
        pass

    @abstractmethod
    def get_by_id(self, file_id: str) -> File | None:
        pass

    @abstractmethod
    def get_by_name(self, file_name: str) -> File | None:
        pass

    @abstractmethod
    def get_all(self) -> list[File]:
        pass

    @abstractmethod
    def delete(self, file: File) -> None:
        pass