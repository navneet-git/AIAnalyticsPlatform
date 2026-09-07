import asyncio

import pytest

from app.application.services.data_processing_service import (
    DataProcessingService,
)
from app.application.services.document_service import (
    DocumentService,
)
from app.infrastructure.embeddings.ollama_embedding_service import (
    OllamaEmbeddingService,
)
from app.infrastructure.vector_store.chroma_vector_store_service import (
    ChromaVectorStoreService,
)


@pytest.mark.asyncio
async def test_vector_store():

    data_processing_service = DataProcessingService()

    document_service = DocumentService(
        data_processing_service=data_processing_service,
    )

    embedding_service = OllamaEmbeddingService()

    vector_store = ChromaVectorStoreService(
        embedding_service=embedding_service,
    )

    file_path = "storage/uploads/a08f4f34-708d-43a0-9875-8a620eeba0b3.csv"
    file_id = "test-file-001"

    chunks = document_service.create_chunks(
        file_path=file_path,
        file_id=file_id
    )

    print(f"Chunks created: {len(chunks)}")

    await vector_store.add_documents(
        documents=chunks,
    )

    print("Documents stored successfully")

    results = await vector_store.similarity_search(
        query="What information is available in this dataset?",
        file_id=file_id,
        k=3,
    )

    results = await vector_store.similarity_search(
        query="What information is available in this dataset?",
        file_id="another-file-id",
        k=3,
    )

    print(f"\nResults found: {len(results)}")
    
    for index, document in enumerate(results):

        print(f"\n--- RESULT {index + 1} ---")
        print(document.page_content[:500])

    

if __name__ == "__main__":
    asyncio.run(test_vector_store())