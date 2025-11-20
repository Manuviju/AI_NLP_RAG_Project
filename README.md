# AI/NLP Engine & RAG Pipeline (Python microservice)

## Overview
This project provides Python FastAPI microservices for OCR, Document Summarization, Rule Explanation,
Contextual Guidance, and a Retrieval-Augmented Generation (RAG) pipeline using a vector store.

The LLM adapter uses **OpenAI** for generation. API keys must be provided via environment variables or a secure secrets manager.

## Run locally (recommended)
1. Create virtualenv & install:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and update values (DO NOT commit `.env` to git):
   ```bash
   cp .env.example .env
   ```
3. Run the app:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

## Endpoints
- `POST /upload` (multipart file)
- `POST /ocr/{file_id}`
- `POST /summarize`
- `POST /explain-rule`
- `POST /guidance`
- `POST /rag-query`

## Notes on OpenAI API key management
- **Local development**: use `.env` (excluded from VCS). See `.env.example`.
- **Production**: use cloud provider secret manager (AWS Secrets Manager, Azure KeyVault, GCP Secret Manager) or Kubernetes Secrets.
- **Docker**: pass `OPENAI_API_KEY` as an environment variable or use Docker secrets.

## Next steps & recommendations
- Replace FAISS with Qdrant/Pinecone for distributed vector DB in production.
- Replace Tesseract OCR with AWS Textract or Google Vision for higher accuracy.
- Add authentication (JWT), logging, monitoring, and unit tests.
