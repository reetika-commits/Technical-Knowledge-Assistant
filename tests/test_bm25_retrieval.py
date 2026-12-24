import pytest
from src.retrieval.bm25_retriever import BM25RetrieverService

def test_retrival_documents():
    bm25_service=BM25RetrieverService()
    results=bm25_service.retrieve(
          "How do I handle exceptions in Python?",
          k=4
    )
    for index, doc in enumerate(results, start=1):
            print(f"\nResult {index}:")
            print(f"Content: {doc.page_content}")
            print(f"Metadata: {doc.metadata}")

          
# 1. Python: How do I handle exceptions in Python?
# 2. Pytest: How do fixtures work in pytest?
# 3. Playwright: How can I intercept and mock network requests in Playwright?