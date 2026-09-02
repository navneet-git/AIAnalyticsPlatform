from app.application.interfaces.llm_service import ILLMService
from app.application.services.rag_service import RAGService


class AIAnalysisService:

    def __init__(
        self,
        llm_service: ILLMService,
        rag_service: RAGService,
    ):
        self.llm_service = llm_service
        self.rag_service = rag_service

    async def analyze(
        self,
        file_id: str,
        question: str,
    ) -> str:

        context = await self.rag_service.retrieve_context(
            question=question,
            file_id=file_id,
            k=5,
        )

        if not context:
            return (
                "I could not find relevant information "
                "in the uploaded file."
            )

        prompt = f"""
                You are a data analysis assistant.

                Answer the user's question using ONLY the provided context.

                If the context does not contain enough information,
                say that the information is not available.

                Context:
                {context}

                Question:
                {question}

                Provide a concise and accurate answer.
                """

        return await self.llm_service.generate(
            prompt=prompt,
        )