from src.retrieval.hybrid_retriever import HybridRetriever
from src.generation.llm_service import LLMService
from src.generation.prompt_builder import PromptBuilder

class RAGPipeline:
    def __init__(self):
        self.retriever=HybridRetriever()
        self.llm=LLMService()
        self.prompt=PromptBuilder()

    def ask(self, question:str):
        retriever_result=self.retriever.retrieve(question)
        prompt=self.prompt.prompt_service(question,retriever_result)
        response=self.llm.generate(prompt)
        return response.content