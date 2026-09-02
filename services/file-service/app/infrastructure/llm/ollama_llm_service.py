from langchain_core.messages import (
    HumanMessage,
    SystemMessage,
)
from langchain_ollama import ChatOllama

from app.application.interfaces.llm_service import ILLMService


class OllamaLLMService(ILLMService):

    def __init__(self):

        self.llm = ChatOllama(
            model="llama3",
            temperature=0,
        )

    async def generate(
        self,
        prompt: str,
        
    ) -> str:

        response = await self.llm.ainvoke(
            prompt,
        )

        return response.content