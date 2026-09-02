from app.application.services.ai_analysis_service import (
    AIAnalysisService,
)
from app.application.services.rag_service import (
    RAGService,
)

from app.infrastructure.embeddings.ollama_embedding_service import (
    OllamaEmbeddingService,
)

from app.infrastructure.vector_store.chroma_vector_store_service import (
    ChromaVectorStoreService,
)

from app.infrastructure.llm.ollama_llm_service import (
    OllamaLLMService,
)


def get_ai_analysis_service() -> AIAnalysisService:

    embedding_service = OllamaEmbeddingService()

    vector_store_service = ChromaVectorStoreService(
        embedding_service=embedding_service,
    )

    rag_service = RAGService(
        vector_store_service=vector_store_service,
    )

    llm_service = OllamaLLMService()

    return AIAnalysisService(
        llm_service=llm_service,
        rag_service=rag_service,
    )