import os

from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter


def ingest_pdf(file_path: str):

    loader = PyPDFLoader(file_path)

    docs = loader.load()

    file_name = os.path.basename(file_path)

    for doc in docs:
        doc.metadata["source"] = file_name

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    return {
        "documents": chunks,
        "pages": len(docs),
        "chunks": len(chunks)
    }