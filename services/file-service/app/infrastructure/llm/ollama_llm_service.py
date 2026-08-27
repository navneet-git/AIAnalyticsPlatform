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
        system_prompt: str,
        user_prompt: str,
    ) -> str:

        messages = [
            SystemMessage(
                content=system_prompt,
            ),
            HumanMessage(
                content=user_prompt,
            ),
        ]

        response = await self.llm.ainvoke(
            messages,
        )

        return response.content