from app.application.interfaces.vector_store_service import (
    VectorStoreService,
)


class RAGService:

    def __init__(
        self,
        vector_store_service: VectorStoreService,
    ):
        self.vector_store_service = vector_store_service

    async def retrieve_context(
        self,
        question: str,
        file_id: str,
        k: int = 5,
    ) -> str:

        documents = await self.vector_store_service.similarity_search(
            query=question,
            file_id=file_id,
            k=k,
        )

        if not documents:
            return ""

        return "\n\n".join(
            document.page_content
            for document in documents
        )