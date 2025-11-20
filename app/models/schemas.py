from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class UploadResponse(BaseModel):
    file_id: str
    message: str

class ExtractedTextResponse(BaseModel):
    text: str
    key_values: Dict[str, Any] = {}

class SummaryRequest(BaseModel):
    text: Optional[str] = None
    file_id: Optional[str] = None

class SummaryResponse(BaseModel):
    summary: str
    key_values: Dict[str, Any] = {}

class RuleExplainRequest(BaseModel):
    clause_text: str
    perspective: Optional[str] = "tenant"
    jurisdiction: Optional[str] = None

class RuleExplainResponse(BaseModel):
    plain_language: str
    actions_required: List[str] = []
    applicability: str = ""

class GuidanceRequest(BaseModel):
    event_type: str
    context: Dict[str, Any] = {}
    jurisdiction: Optional[str] = None
    user_role: Optional[str] = "tenant"

class GuidanceResponse(BaseModel):
    steps: List[str]
    legal_references: List[str] = []
    risks: List[str] = []

class RAGQueryRequest(BaseModel):
    query: str
    jurisdiction: Optional[str] = None

class RAGQueryResponse(BaseModel):
    answer: str
    sources: List[Dict[str, Any]] = []
