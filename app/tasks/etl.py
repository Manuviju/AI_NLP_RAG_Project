import os
from app.services.ocr_service import ocr_from_pdf
from app.utils.embeddings import embed_texts
from app.utils.vectorstore import FaissVectorStore
from typing import List

def ingest_documents_to_vector_store(file_paths: List[str], vector_store: FaissVectorStore):
    texts = []
    metas = []
    for fp in file_paths:
        res = ocr_from_pdf(fp)
        texts.append(res.text)
        metas.append({"source": os.path.basename(fp), "text": res.text})
    embeddings = embed_texts(texts)
    vector_store.add(embeddings, metas)
