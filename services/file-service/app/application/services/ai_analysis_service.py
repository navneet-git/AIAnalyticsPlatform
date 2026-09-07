from app.application.interfaces.llm_service import ILLMService
from app.application.services.rag_service import RAGService
from app.application.services.query_planner_service import QueryPlannerService
from app.application.services.analytics_service import AnalyticsService 

import time

class AIAnalysisService:

    def __init__(
        self,
        llm_service: ILLMService,
        rag_service: RAGService,
        query_planner_service: QueryPlannerService,
        analytics_service: AnalyticsService,
    ):
        self.llm_service = llm_service
        self.rag_service = rag_service
        self.query_planner_service = query_planner_service
        self.analytics_service = analytics_service
    
    
    
    async def analyze(
        self,
        file_id: str,
        file_path: str,
        question: str,
    ) -> dict:

        question_lower = question.lower()

        analytics_keywords = [
            "average",
            "avg",
            "sum",
            "total",
            "count",
            "maximum",
            "minimum",
            "max",
            "min",
            "highest",
            "lowest",
            "by month",
            "by year",
        ]

        is_analytics_query = any(
            keyword in question_lower
            for keyword in analytics_keywords
        )

        if is_analytics_query:

            return await self.analyze_analytics(
                file_path=file_path,
                question=question,
            )

        return await self.analyze_rag(
            file_id=file_id,
            question=question,
        )
        
    
    async def analyze_rag(
        self,
        file_id: str,
        question: str,
    ) -> str:

        start = time.perf_counter()
                
        context = await self.rag_service.retrieve_context(
            question=question,
            file_id=file_id,
            k=3,
        )

        retrieval_time = time.perf_counter() - start
        
        start = time.perf_counter()
        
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

        answer = await self.llm_service.generate(
            prompt=prompt,
        )
        llm_time = time.perf_counter() - start
        
        print(f"Context characters: {len(context)}")
        print(f"Prompt characters: {len(prompt)}")
        print(f"Prompt words: {len(prompt.split())}")
        
        print(f"RAG retrieval: {retrieval_time:.3f}s")
        print(f"LLM generation: {llm_time:.3f}s")
        print(f"Total: {retrieval_time + llm_time:.3f}s")
        
        return answer
    
    
    async def analyze_analytics(
        self,
        file_path: str,
        question: str,
    ) -> dict:

        # Read the dataset once to get its schema
        df = self.analytics_service.data_processing_service.read_file(
            file_path
        )

        columns = df.columns.tolist()
        print(df.columns.tolist())
        print(df.head(5).to_string())       
        # Ask LLM to create structured analytics plan
        plan = await self.query_planner_service.create_plan(
            question=question,
            columns=columns,
        )

        # Execute the plan using Pandas
        result = self.analytics_service.execute_plan(
            df=df,
            plan=plan,
        )

        
        return {
            "question": question,
            "plan": plan.model_dump(),
            "result": result,
        }