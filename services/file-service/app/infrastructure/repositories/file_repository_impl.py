from sqlalchemy.orm import Session

from app.domain.entities.file import File
from app.domain.repositories.file_repository import FileRepository


class SqlAlchemyFileRepository(FileRepository):

    def __init__(self, db: Session):
        self.db = db

    def create(self, file: File) -> File:
        self.db.add(file)
        self.db.commit()
        self.db.refresh(file)
        return file

    def get_by_id(self, file_id: str) -> File | None:
        return (
            self.db.query(File)
            .filter(File.id == file_id)
            .first()
        )

    def get_by_name(self, file_name: str) -> File | None:
        return (
            self.db.query(File)
            .filter(File.file_name == file_name)
            .first()
        )

    def get_all(self) -> list[File]:
        return self.db.query(File).all()

    def delete(self, file: File) -> None:
        self.db.delete(file)
        self.db.commit()