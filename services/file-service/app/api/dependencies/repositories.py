from fastapi import Depends
from sqlalchemy.orm import Session

from app.api.dependencies.database import get_db
from app.infrastructure.repositories.file_repository_impl import (
    SqlAlchemyFileRepository,
)


def get_file_repository(
    db: Session = Depends(get_db),
) -> SqlAlchemyFileRepository:
    return SqlAlchemyFileRepository(db)