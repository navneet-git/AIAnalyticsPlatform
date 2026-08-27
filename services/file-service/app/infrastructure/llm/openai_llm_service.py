from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
)
from langchain_openai import ChatOpenAI

from app.application.interfaces.llm_service import ILLMService
from app.core.config import settings


class OpenAILLMService(ILLMService):

    def __init__(self):
        self.llm = ChatOpenAI(
            model=settings.openai_model,
            api_key=settings.openai_api_key,
            temperature=0,
        )

    async def generate(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt),
        ]

        response = await self.llm.ainvoke(messages)

        return response.content