from app.application.services.ai_analysis_service import AIAnalysisService
from app.application.services.analytics_service import AnalyticsService
from app.application.services.data_processing_service import (
    DataProcessingService,
)
from app.infrastructure.llm.ollama_llm_service import OllamaLLMService


def get_ai_analysis_service() -> AIAnalysisService:

    # Data processing dependency
    data_processing_service = DataProcessingService()

    # Deterministic analytics
    analytics_service = AnalyticsService(
        data_processing_service=data_processing_service,
    )

    # LLM implementation
    llm_service = OllamaLLMService()

    # AI orchestration
    return AIAnalysisService(
        analytics_service=analytics_service,
        llm_service=llm_service,
    )