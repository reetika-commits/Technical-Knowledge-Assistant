import re
import numpy as np
from rank_bm25 import BM25Okapi
from src.ingestion.load_documents import LoadDocuments

class BM25RetrieverService:
    def __init__(self):
        self.documents = self.get_all_documents()
        tokenized_corpus = [self.tokenize_text(doc.page_content) for doc in self.documents]
        self.bm25=BM25Okapi(tokenized_corpus)
        
        
    def retrieve(self,query:str, k:int=4)->list:
        tokenized_query=self.tokenize_text(query)
        search_result=self.bm25.get_scores(tokenized_query)
        indices = np.argsort(search_result)[::-1][:k]
        top_k_result=[self.documents[ind] for ind in indices]
        return top_k_result


    def get_all_documents(self)->list:
        load_documents=LoadDocuments()
        return load_documents.load_all_documents()

    def tokenize_text(self, text: str) -> list:
        return re.findall(r"\b\w+\b", text.lower())