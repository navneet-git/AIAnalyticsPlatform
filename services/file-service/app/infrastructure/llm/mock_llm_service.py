from app.application.interfaces.llm_service import ILLMService


class MockLLMService(ILLMService):

    async def generate(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:

        return (
            "Test response from LLM service. "
            f"Question: {user_prompt}"
        )