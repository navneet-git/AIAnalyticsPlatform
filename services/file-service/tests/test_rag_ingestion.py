import asyncio

import pytest

from app.api.dependencies.rag import (
    get_rag_ingestion_service,
)


@pytest.mark.asyncio
async def test_ingestion():

    service = get_rag_ingestion_service()

    file_path = "storage/uploads/a08f4f34-708d-43a0-9875-8a620eeba0b3.csv"
    file_id = "test-file-001"

    chunk_count = await service.ingest(
        file_id=file_id,
        file_path=file_path,
    )

    print(
        f"Successfully indexed {chunk_count} chunks"
    )

    
if __name__ == "__main__":
    asyncio.run(test_ingestion())