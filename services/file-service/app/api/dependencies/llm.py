from app.infrastructure.llm.ollama_llm_service import (
    OllamaLLMService,
)


def get_llm_service() -> OllamaLLMService:
    return OllamaLLMService()