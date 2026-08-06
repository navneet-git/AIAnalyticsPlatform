from fastapi import FastAPI

from app.infrastructure.database.base import Base
from app.core.database import engine
from app.domain.entities.file import File

Base.metadata.create_all(bind=engine)
print(Base.metadata.tables.keys())
app = FastAPI()