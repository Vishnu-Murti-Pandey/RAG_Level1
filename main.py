from fastapi import FastAPI

from api.routes import router

app = FastAPI(
    title="PDF RAG Chatbot"
)

app.include_router(router)