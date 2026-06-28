from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

UPLOAD_FOLDER = "uploads"

VECTOR_DB_PATH = "vector_store"

MODEL_NAME = "gpt-4.1-mini"