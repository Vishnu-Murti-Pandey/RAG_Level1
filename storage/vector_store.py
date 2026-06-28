import os
import shutil

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

from core.config import (
    OPENAI_API_KEY,
    VECTOR_DB_PATH
)


class VectorStore:

    def __init__(self):
        self.embeddings = OpenAIEmbeddings(
            api_key=OPENAI_API_KEY
        )

    #######################################################
    # Internal Helpers
    #######################################################

    def _index_path(self):
        return os.path.join(
            VECTOR_DB_PATH,
            "index.faiss"
        )

    #######################################################
    # Exists
    #######################################################

    def exists(self):
        return os.path.exists(
            self._index_path()
        )

    #######################################################
    # Create
    #######################################################

    def create(self, documents):
        db = FAISS.from_documents(
            documents,
            self.embeddings
        )
        self.save(db)
        return db

    #######################################################
    # Load
    #######################################################

    def load(self):
        if not self.exists():
            raise FileNotFoundError(
                "Vector database does not exist."
            )

        return FAISS.load_local(
            VECTOR_DB_PATH,
            self.embeddings,
            allow_dangerous_deserialization=True
        )

    #######################################################
    # Save
    #######################################################

    def save(self, db):
        db.save_local(VECTOR_DB_PATH)

    #######################################################
    # Add Documents
    #######################################################

    def add_documents(self, documents):
        if not self.exists():
            db = self.create(documents)

        else:
            db = self.load()
            db.add_documents(documents)
            self.save(db)

        return len(documents)

    #######################################################
    # Retriever
    #######################################################

    def get_retriever(self, k: int = 4):
        db = self.load()
        return db.as_retriever(
            search_kwargs={
                "k": k
            }
        )

    #######################################################
    # List Documents
    #######################################################

    def list_documents(self):
        if not self.exists():
            return []

        db = self.load()
        docs = db.docstore._dict.values()

        return sorted(
            {
                doc.metadata.get("source")
                for doc in docs
            }
        )

    #######################################################
    # Delete Everything
    #######################################################

    def clear(self):
        if os.path.exists(VECTOR_DB_PATH):
            shutil.rmtree(VECTOR_DB_PATH)