from app.application.services.document_service import DocumentService
from app.application.interfaces.vector_store_service import VectorStoreService


class RAGIngestionService:

    def __init__(
        self,
        document_service: DocumentService,
        vector_store_service: VectorStoreService,
    ):
        self.document_service = document_service
        self.vector_store_service = vector_store_service

    async def ingest(
        self,
        file_id: str,
        file_path: str,
    ) -> int:

        chunks = self.document_service.create_chunks(
            file_path=file_path,
            file_id=file_id,
        )

        if not chunks:
            return 0

        await self.vector_store_service.add_documents(
            documents=chunks,
        )

        return len(chunks)