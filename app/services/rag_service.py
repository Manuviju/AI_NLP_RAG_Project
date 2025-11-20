from app.utils.embeddings import embed_texts
from app.utils.vectorstore import FaissVectorStore
from app.services.llm_adapter import OpenAIAdapter
from app.models.schemas import RAGQueryRequest, RAGQueryResponse
import numpy as np

llm = OpenAIAdapter()
DIM = 384  # adjust based on embedding model
vector_store = FaissVectorStore(dim=DIM)

def rag_query(req: RAGQueryRequest, top_k: int = None) -> RAGQueryResponse:
    top_k = top_k or 5
    query_vec = embed_texts([req.query])[0]
    results = vector_store.query(query_vec, top_k=top_k)
    context = "\n\n".join([r["meta"].get("text","") for r in results])
    sources = [{"meta": r["meta"], "score": r["score"]} for r in results]
    prompt = f"Answer the query using only the provided context. Query: {req.query}\n\nContext:\n{context}\n\nAnswer:"
    answer = llm.generate(prompt, max_tokens=400)
    return RAGQueryResponse(answer=answer, sources=sources)
