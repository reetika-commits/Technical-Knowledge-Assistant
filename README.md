# Technical Knowledge Assistant – RAG Evaluation Framework

## Overview

A Retrieval-Augmented Generation (RAG) based technical knowledge assistant designed to answer questions using a curated collection of Python, Pytest and Playwright documentation.

The project explores different retrieval strategies and LLM-based answer generation, with a focus on evaluating the reliability, relevance and faithfulness of RAG applications.

## Technology Stack

- **Language:** Python
- **LLM:** Qwen 2.5 3B (Ollama)
- **Embeddings:** Nomic Embed Text
- **Framework:** LangChain
- **Vector Database:** ChromaDB
- **Retrieval:** Dense Retrieval, BM25, Hybrid Retrieval
- **Ranking Fusion:** Reciprocal Rank Fusion (RRF)
- **Testing:** Pytest
- **Evaluation:** DeepEval, Ragas and Promptfoo (planned)

## Knowledge Sources

- Python official tutorial
- Pytest documentation
- Playwright Python documentation

## Implemented Features

- Document ingestion from TXT, PDF and Markdown files.
- Document splitting with metadata preservation.
- Embedding generation using Ollama.
- Persistent vector storage using ChromaDB.
- Dense semantic retrieval.
- BM25 keyword-based retrieval.
- Hybrid retrieval combining Dense and BM25 using RRF.
- LLM-based answer generation using LangChain and Ollama.
- Prompt-based context grounding.

## Project Architecture

```text
User Question
     |
     v
Hybrid Retriever
     |
     v
Retrieved Documents
     |
     v
Prompt Builder
     |
     v
Qwen LLM
     |
     v
Generated Answer
```

## Planned Enhancements

- RAG evaluation using DeepEval.
- Comparative evaluation using Ragas.
- Prompt testing and regression using Promptfoo.
- Retrieval and generation quality analysis.
- Evaluation dataset with expected answers and reference contexts.

## Project Objective

To understand, implement and evaluate RAG systems while developing practical AI Quality Assurance skills.