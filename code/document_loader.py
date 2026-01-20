import os
from langchain_community.document_loaders import PyPDFLoader

class SanskritDocumentLoader:
    def load(self, data_path="../data/sanskrit_docs"):
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        if not os.path.isabs(data_path):
            normalized = data_path.replace("\\", "/").lstrip("./")
            data_path = os.path.normpath(os.path.join(base_dir, normalized))
        documents = []
        for file in os.listdir(data_path):
            if file.lower().endswith(".pdf"):
                pdf_path = os.path.join(data_path, file)
                loader = PyPDFLoader(pdf_path)
                docs = loader.load()
                print(f"Loaded {len(docs)} pages from {file}")
                print("Sample content:\n", docs[0].page_content[:300])
                documents.extend(docs)
        return documents
