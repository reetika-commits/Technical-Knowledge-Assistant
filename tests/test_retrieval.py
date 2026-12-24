import pytest
from src.retrieval.retriever import Retriever

def test_retrieve_documents():
    retriever = Retriever()

    results = retriever.retrieve(
        "How do I handle exceptions in Python?",
        k=10
    )

    assert len(results) == 10

    for index, doc in enumerate(results, start=1):
        print(f"\nResult {index}:")
        print(f"Content: {doc.page_content}")
        print(f"Metadata: {doc.metadata}")


# 1. Python: How do I handle exceptions in Python?
# 2. Pytest: How do fixtures work in pytest?
# 3. Playwright: How can I intercept and mock network requests in Playwright?