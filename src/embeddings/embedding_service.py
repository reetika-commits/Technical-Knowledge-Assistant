from src.ingestion.load_documents import LoadDocuments
from src.vector_store.chroma_service import ChromaService

class EmbeddingService:
    def __init__(self):
            self.chroma_service = ChromaService()
            self.vector_store = self.chroma_service.get_vector_store()
    

    def get_all_chunks(self)->list:
        load_doc=LoadDocuments()
        return load_doc.load_all_documents()

    def create_vector_store(self):
        all_chunks = self.get_all_chunks()
        if self.vector_store._collection.count() > 0:
            print("Collection already contains documents.")
            return self.vector_store
        
        batch_size = 100
        
        for start in range(0, len(all_chunks), batch_size):
            batch = all_chunks[start:start + batch_size]
            self.vector_store.add_documents(batch)
            print(
                f"Stored: {min(start + batch_size, len(all_chunks))}"
                f"/{len(all_chunks)}"
            )

        print("Total stored documents:", self.vector_store._collection.count())
        return self.vector_store

    def delete(self):
        self.vector_store._collection.delete(
            where={"source": "data/pytest_tutorial/docs-pytest-org-en-latest.pdf"}
            )
        print("Remaining records:", self.vector_store._collection.count())

    def insert_pdf(self):
        ld=LoadDocuments()

        all_chunks=ld.load_pdf()
        batch_size = 100

        for start in range(0, len(all_chunks), batch_size):
                     batch = all_chunks[start:start + batch_size]
                     self.vector_store.add_documents(batch)
                     print(
                         f"Stored: {min(start + batch_size, len(all_chunks))}"
                         f"/{len(all_chunks)}"
                     )
        print("Total records:", self.vector_store._collection.count())
         
c=EmbeddingService()
c.create_vector_store()