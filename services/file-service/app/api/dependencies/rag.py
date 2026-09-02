from app.application.services.rag_ingestion_service import (
    RAGIngestionService,
)
from app.application.services.document_service import (
    DocumentService,
)
from app.application.services.data_processing_service import (
    DataProcessingService,
)
from app.infrastructure.embeddings.ollama_embedding_service import (
    OllamaEmbeddingService,
)
from app.infrastructure.vector_store.chroma_vector_store_service import (
    ChromaVectorStoreService,
)


def get_rag_ingestion_service() -> RAGIngestionService:

    data_processing_service = DataProcessingService()

    document_service = DocumentService(
        data_processing_service=data_processing_service,
    )

    embedding_service = OllamaEmbeddingService()

    vector_store_service = ChromaVectorStoreService(
        embedding_service=embedding_service,
    )

    return RAGIngestionService(
        document_service=document_service,
        vector_store_service=vector_store_service,
    )