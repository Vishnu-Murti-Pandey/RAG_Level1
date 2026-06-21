from fastapi import APIRouter
from fastapi import UploadFile
from fastapi import File

import shutil

from rag.ingest import ingest_pdf
from rag.chain import ask_question

router = APIRouter()


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    path = f"uploads/{file.filename}"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    chunks = ingest_pdf(path)

    return {
        "message": "PDF processed",
        "chunks": chunks
    }


@router.post("/ask")
async def ask(question: str):
    result = ask_question(question)
    return result