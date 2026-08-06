import uuid

from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column

from app.infrastructure.database.base import Base

class File(Base):

    __tablename__ = "files"

    id: Mapped[str] = mapped_column(
        String,
        primary_key=True,
        default=lambda: str(uuid.uuid4())
    )

    file_name: Mapped[str] = mapped_column(String(255))

    extension: Mapped[str] = mapped_column(String(20))

    storage_path: Mapped[str] = mapped_column(String(500))