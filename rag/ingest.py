from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

from core.config import OPENAI_API_KEY


def ingest_pdf(file_path: str):

    # Load PDF
    loader = PyPDFLoader(file_path)
    docs = loader.load()

    # Chunks text
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )
    chunks = splitter.split_documents(docs)

    # create Embeddings
    embeddings = OpenAIEmbeddings(
        api_key=OPENAI_API_KEY
    )

    # vector store -> FAISS
    vector_store = FAISS.from_documents(
        chunks,
        embeddings
    )

    vector_store.save_local("vector_store")

    return len(chunks)