import asyncio

import pytest

from app.infrastructure.embeddings.ollama_embedding_service import (
    OllamaEmbeddingService,
)


@pytest.mark.asyncio
async def test_embedding():

    service = OllamaEmbeddingService()

    texts = [
        "Sales increased significantly in 2025.",
        "Customer retention improved during the year.",
        "The weather is sunny today.",
    ]

    embeddings = await service.embed_documents(
        texts,
    )

    print(f"Total embeddings: {len(embeddings)}")

    for index, embedding in enumerate(embeddings):

        print(
            f"Embedding {index + 1} dimension: "
            f"{len(embedding)}"
        )

        print(
            f"First 10 values: "
            f"{embedding[:10]}"
        )


if __name__ == "__main__":
    asyncio.run(test_embedding())