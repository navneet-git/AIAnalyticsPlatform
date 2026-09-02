from abc import ABC, abstractmethod

from langchain_core.documents import Document


class VectorStoreService(ABC):

    @abstractmethod
    async def add_documents(
        self,
        documents: list[Document],
    ) -> None:
        pass

    @abstractmethod
    async def similarity_search(
        self,
        query: str,
        file_id: str,
        k: int = 5,
    ) -> list[Document]:
        pass