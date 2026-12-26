
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
import torch
import os


class RAGPipeline:

    def __init__(
        self,
        persist_directory="/content/drive/MyDrive/NEXORA/chroma_db",
        collection_name="nexora_research"
    ):
        device = "cuda" if torch.cuda.is_available() else "cpu"

        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            model_kwargs={"device": device}
        )

        self.vectorstore = Chroma(
            collection_name=collection_name,
            embedding_function=self.embeddings,
            persist_directory=persist_directory
        )

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=300,
            chunk_overlap=50
        )

    def add_pdf(self, pdf_path):
        if not os.path.exists(pdf_path):
            raise FileNotFoundError(pdf_path)

        documents = PyPDFLoader(pdf_path).load()
        chunks = self.splitter.split_documents(documents)

        self.vectorstore.add_documents(chunks)

        return {
            "documents_loaded": len(documents),
            "chunks_added": len(chunks)
        }

    def add_text(self, text, source="user_text"):
        if not text or not text.strip():
            raise ValueError("Text cannot be empty.")

        from langchain_core.documents import Document

        document = Document(
            page_content=text,
            metadata={"source": source}
        )

        chunks = self.splitter.split_documents([document])
        self.vectorstore.add_documents(chunks)

        return {"chunks_added": len(chunks)}

    def search(self, query, k=3):
        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")

        results = self.vectorstore.similarity_search_with_score(
            query,
            k=k
        )

        return [
            {
                "content": doc.page_content,
                "metadata": doc.metadata,
                "distance": float(score)
            }
            for doc, score in results
        ]
