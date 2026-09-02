from langchain_chroma import Chroma
from langchain_core.documents import Document

from app.application.interfaces.embedding_service import (
    EmbeddingService,
)
from app.application.interfaces.vector_store_service import (
    VectorStoreService,
)


class ChromaVectorStoreService(VectorStoreService):

    def __init__(
        self,
        embedding_service: EmbeddingService,
    ):
        self.vector_store = Chroma(
            collection_name="ai_analytics",
            embedding_function=embedding_service.embeddings,
            persist_directory="./chroma_db",
        )

    async def add_documents(
        self,
        documents: list[Document],
    ) -> None:

        await self.vector_store.aadd_documents(
            documents,
        )

    async def similarity_search(
        self,
        query: str,
        file_id: str,
        k: int = 5,
    ) -> list[Document]:

        return await self.vector_store.asimilarity_search(
            query,
            k=k,
            filter={
                "file_id": file_id,
            },
        )