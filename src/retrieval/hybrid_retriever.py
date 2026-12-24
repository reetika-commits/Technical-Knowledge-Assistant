from src.retrieval.bm25_retriever import BM25RetrieverService
from src.retrieval.retriever import Retriever

class HybridRetriever:
    def __init__(self):
        self.bm25_retriever=BM25RetrieverService()
        self.dense_retriever=Retriever()
        self.documents = {}

    def retrieve(self, query: str, k: int = 4, top_k: int = 4)->list:
        bm25_result=self.bm25_retriever.retrieve(query,k)
        dense_result=self.dense_retriever.retrieve(query,k)
        self.rrf_rank_calculation(bm25_result,k=60)
        self.rrf_rank_calculation(dense_result,k=60)
        rrf_result=self.rrf_fusion(top_k)
        return rrf_result
    
    def rrf_score(self, rank, k=60):
        return 1 / (k + rank)

    def rrf_rank_calculation(self, doc_list, k=60)->dict:
        for rank, doc in enumerate(doc_list, start=1):
            document_id = (
                            doc.metadata.get("source"),
                            doc.metadata.get("page"),
                            doc.page_content
                            )
            if document_id not in self.documents:
                self.documents[document_id] = {
                    "document": doc,
                    "score": 0
                }

            self.documents[document_id]["score"] += self.rrf_score(rank, k)


    def rrf_fusion(self, k=4)->list:

    # Sort by fused score (descending)
        fused = sorted(self.documents.items(), key=lambda x: x[0], reverse=True)
        top_documents = [
            item["document"]
            for document_id, item in fused[:k]
        ]
        return top_documents

