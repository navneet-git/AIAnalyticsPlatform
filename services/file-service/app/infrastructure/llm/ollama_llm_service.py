
from langchain_ollama import ChatOllama

from app.application.interfaces.llm_service import ILLMService
from app.core.config import settings

class OllamaLLMService(ILLMService):

    def __init__(self):

        self.llm = ChatOllama(
            # model="phi3.5",
            model=settings.ollama_model_phi,
            temperature=settings.temperature,
            num_predict=settings.num_predict,            
        )

    async def generate(
        self,
        prompt: str,
        
    ) -> str:

        response = await self.llm.ainvoke(
            prompt,
        )

        return response.content