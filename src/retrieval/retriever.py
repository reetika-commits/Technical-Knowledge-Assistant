from src.vector_store.chroma_service import ChromaService

class Retriever:
    def __init__(self):
        self.chroma_service = ChromaService()
        self.vector_store = self.chroma_service.get_vector_store()

    def retrieve(self, query: str, k: int = 4)->list:
        results=self.vector_store.similarity_search(query,k)
        return results
