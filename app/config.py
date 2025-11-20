from pydantic import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    S3_ENABLED: bool = False
    S3_BUCKET: str = ""
    S3_REGION: str = "us-east-1"
    AWS_ACCESS_KEY_ID: str = ""
    AWS_SECRET_ACCESS_KEY: str = ""
    VECTOR_STORE_PATH: str = "./vector_store/faiss_index"
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    LLM_BACKEND: str = "openai"  # using OpenAI adapter by default
    OPENAI_API_KEY: Optional[str] = None
    MAX_RAG_RESULTS: int = 5

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
