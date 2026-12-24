import os
from dotenv import load_dotenv

load_dotenv()

#LLM_PROVIDER = os.getenv("LLM_PROVIDER")
LLM_PROVIDER= "ollama"

# LLM configuration
LLM_MODEL = "qwen2.5:3b"
HF_MODEL = os.getenv("HF_MODEL")
HF_TOKEN = os.getenv("HF_TOKEN")


# Embedding configuration
EMBEDDING_MODEL = "nomic-embed-text:latest"

# Vector database configuration
CHROMA_PERSIST_DIRECTORY = "./chroma_db"
CHROMA_COLLECTION_NAME = "technical_knowledge"