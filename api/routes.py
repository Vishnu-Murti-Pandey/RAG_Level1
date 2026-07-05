from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File

import os
import shutil

from core.config import UPLOAD_FOLDER

from rag.ingest import ingest_pdf
from rag.chain import ask_question

from storage.vector_store import VectorStore

from services.document_service import DocumentService

router = APIRouter()

vector_store = VectorStore()    

document_service = DocumentService()

@router.post("/documents")
async def upload_document(file: UploadFile = File(...)):
    os.makedirs(
        UPLOAD_FOLDER,
        exist_ok=True
    )

    path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    results = ingest_pdf(path) 
    vector_store.add_documents(results["documents"])
    
    document_service.register_document(
        filename=file.filename, 
        pages=results["pages"], 
        chunks=results["chunks"], 
        file_size=file.size
    )

    return {
        "message": "Document uploaded successfully.",
        "document": { 
            "name": file.filename, 
            "pages": results["pages"], 
            "chunks": results["chunks"] 
        }
    }


@router.get("/documents")
def list_documents():
    documents = document_service.get_documents()

    return {
        "count": len(documents),
        "documents": documents
    }


@router.delete("/documents")
def clear_documents():

    vector_store.clear()
    document_service.clear()

    if os.path.exists(UPLOAD_FOLDER):
        shutil.rmtree(UPLOAD_FOLDER)

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    return {
        "message": "Knowledge base cleared."
    }


@router.post("/ask")
def ask(question: str):
    return ask_question(question)



# Architectures - 

# For Upload(intgestion)

# POST /documents
#         │
#         ▼
# routes.py
#         │
#         ▼
# ingest_pdf()
#         │
#         ▼
# Chunks
#         │
#         ▼
# VectorStore.add_documents()
#         │
#         ▼
# exists()
#         │
#  ┌──────┴─────────┐
#  │                │
# No               Yes
#  │                │
#  ▼                ▼
# create()       load()
#  │                │
#  ▼                ▼
# save()       add_documents()
#                   │
#                   ▼
#                save()


# For retrieval:

# POST /ask
#       │
#       ▼
# routes.py
#       │
#       ▼
# ask_question()
#       │
#       ▼
# get_retriever()
#       │
#       ▼
# VectorStore.get_retriever()
#       │
#       ▼
# load()
#       │
#       ▼
# FAISS
#       │
#       ▼
# Retriever
#       │
#       ▼
# invoke(question)
#       │
#       ▼
# Top K Chunks
#       │
#       ▼
# LLM