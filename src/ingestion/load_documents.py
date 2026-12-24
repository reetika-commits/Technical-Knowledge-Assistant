from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path
import pymupdf

class LoadDocuments:
    def __init__(self)->None:
        self.path_txt="data/python_tutorial"
        self.path_pdf="data/pytest_tutorial/docs-pytest-org-en-latest.pdf"
        self.path_md="data/playwright_tutorial"
        self.md_heading_regex = r"\n(?=#+\s+)"
        self.md_separators=[self.md_heading_regex,
                                "\n\n","\n"," ",""]
        self.doc_separators=["\n\n", "\n", " ", ""]
        
    def load_txt(self)->list:
        chunks_list=[]
        directory_path = Path(self.path_txt)
        for file_path in directory_path.glob("*.txt"):
            document = Document(
            page_content=file_path.read_text(encoding="utf-8"),
            metadata={"source": str(file_path)})
            chunks=self.split_document(document)
            chunks_list.extend(chunks)
        # print(f"No of txt chunks {len(chunks_list)}")
        return chunks_list            

            
    def load_pdf(self) -> list:
        file_path = Path(self.path_pdf)
        chunks_list = []

        with pymupdf.open(file_path) as pdf:
            for page_number, page in enumerate(pdf):
                page_text = page.get_text()

                if not page_text.strip():
                    continue
                document = Document(
                    page_content=page_text,
                    metadata={
                        "source": str(file_path),
                        "page": page_number,
                        "total_pages": len(pdf)
                    }
                )

                chunks = self.split_document(document)
                chunks_list.extend(chunks)

        # print(f"No of pdf chunks: {len(chunks_list)}")
        return chunks_list

    def load_md(self)->list:
        directory_path = Path(
            self.path_md)
        chunks_list=[]
        for file_path in directory_path.glob("*.md"):
            document=Document(page_content=file_path.read_text(encoding="utf-8"),
                              metadata={"source": str(file_path)})
            chunks = self.split_md(document)
            chunks_list.extend(chunks)

        # print(f"No of md chunks {len(chunks_list)}")
        return chunks_list

    def split_document(self, doc):
        text_splitter=RecursiveCharacterTextSplitter(separators = self.doc_separators,
                                                     is_separator_regex=True,
                                                     chunk_size=1000,
                                                     chunk_overlap=150)
        return text_splitter.split_documents([doc])

    def split_md(self, doc):
        text_splitter=RecursiveCharacterTextSplitter(separators=self.md_separators,
                                                     is_separator_regex=True,
                                                     chunk_size=1000,
                                                     chunk_overlap=150)
        return text_splitter.split_documents([doc])

    def load_all_documents(self)->list:
        all_chunks = []

        all_chunks.extend(self.load_txt())
        all_chunks.extend(self.load_pdf())
        all_chunks.extend(self.load_md())
        # print("Total no of chunks ",len(all_chunks))
        return all_chunks


c=LoadDocuments()
c.load_all_documents()
