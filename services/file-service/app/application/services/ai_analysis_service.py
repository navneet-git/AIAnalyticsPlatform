from app.application.interfaces.llm_service import ILLMService


class AIAnalysisService:

    def __init__(
        self,
        analytics_service,
        llm_service: ILLMService,
    ):
        self.analytics_service = analytics_service
        self.llm_service = llm_service

    async def analyze(
        self,
        file_path: str,
        question: str,
    ) -> str:

        analytics_result = self.analytics_service.analyze(
            file_path=file_path,
            question=question,
        )

        system_prompt = """
            You are an expert data analyst.

            Analyze the provided dataset analytics and answer
            the user's question.

            Provide:

            1. Executive summary
            2. Key insights
            3. Data quality observations
            4. Recommendations

            Only use the supplied dataset analytics.
            Do not invent information that is not present.
            """

        user_prompt = f"""
            Dataset Analytics:

            {analytics_result}

            User Question:

            {question}
            """

        return await self.llm_service.generate(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
        )