import pytest
from src.rag.rag_pipeline import RAGPipeline

def test_rag():
    rag=RAGPipeline()
    response=rag.ask(
        "How do I handle exceptions in Python?"
    )

    print(response)

# 1. Python: How do I handle exceptions in Python?
# 2. Pytest: How do fixtures work in pytest?
# 3. Playwright: How can I intercept and mock network requests in Playwright?