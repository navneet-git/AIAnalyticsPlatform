from langchain_ollama import OllamaEmbeddings

from app.application.interfaces.embedding_service import (
    EmbeddingService,
)


class OllamaEmbeddingService(EmbeddingService):

    def __init__(
        self,
        model: str = "nomic-embed-text",
    ):
        self.embeddings = OllamaEmbeddings(
            model=model,
        )

    async def embed_documents(
        self,
        texts: list[str],
    ) -> list[list[float]]:

        return await self.embeddings.aembed_documents(
            texts,
        )

    async def embed_query(
        self,
        text: str,
    ) -> list[float]:

        return await self.embeddings.aembed_query(
            text,
        )