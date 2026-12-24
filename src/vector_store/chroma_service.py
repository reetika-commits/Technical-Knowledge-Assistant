from src.config.settings import EMBEDDING_MODEL, CHROMA_COLLECTION_NAME,CHROMA_PERSIST_DIRECTORY
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

class ChromaService:
    def __init__(self):
            self.embedding_model = OllamaEmbeddings(
                        model=EMBEDDING_MODEL)
            
    def get_vector_store(self):
        return Chroma(
            collection_name=CHROMA_COLLECTION_NAME,
            embedding_function=self.embedding_model,
            persist_directory=CHROMA_PERSIST_DIRECTORY
        )
