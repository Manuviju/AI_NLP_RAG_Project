from fastapi import FastAPI, UploadFile, File, HTTPException
from app.models.schemas import *
from app.services.ocr_service import ocr_from_pdf
from app.services.summarizer_service import summarize_text
from app.services.rule_explainer_service import explain_rule
from app.services.guidance_service import provide_guidance
from app.services.rag_service import rag_query
import uuid
import shutil
import os

app = FastAPI(title="AI/NLP Engine & RAG Pipeline")

UPLOAD_DIR = "./uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload", response_model=UploadResponse)
async def upload_file(file: UploadFile = File(...)):
    file_id = str(uuid.uuid4())
    dest_path = os.path.join(UPLOAD_DIR, f"{file_id}_{file.filename}")
    with open(dest_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return UploadResponse(file_id=file_id, message=dest_path)

@app.post("/ocr/{file_id}", response_model=ExtractedTextResponse)
async def ocr_file(file_id: str):
    matches = [p for p in os.listdir(UPLOAD_DIR) if p.startswith(file_id)]
    if not matches:
        raise HTTPException(status_code=404, detail="File not found")
    file_path = os.path.join(UPLOAD_DIR, matches[0])
    return ocr_from_pdf(file_path)

@app.post("/summarize", response_model=SummaryResponse)
async def summarize(req: SummaryRequest):
    text = req.text
    if not text and req.file_id:
        matches = [p for p in os.listdir(UPLOAD_DIR) if p.startswith(req.file_id)]
        if not matches:
            raise HTTPException(status_code=404, detail="File not found")
        file_path = os.path.join(UPLOAD_DIR, matches[0])
        text = ocr_from_pdf(file_path).text
    return summarize_text(text)

@app.post("/explain-rule", response_model=RuleExplainResponse)
async def explain_rule_endpoint(req: RuleExplainRequest):
    return explain_rule(req)

@app.post("/guidance", response_model=GuidanceResponse)
async def guidance_endpoint(req: GuidanceRequest):
    return provide_guidance(req)

@app.post("/rag-query", response_model=RAGQueryResponse)
async def rag_query_endpoint(req: RAGQueryRequest):
    return rag_query(req)
