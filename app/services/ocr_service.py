import tempfile
import pytesseract
from pdf2image import convert_from_path
from app.models.schemas import ExtractedTextResponse
from typing import Dict, Any
import os

def ocr_from_pdf(file_path: str) -> ExtractedTextResponse:
    images = convert_from_path(file_path, dpi=300)
    text_pieces = []
    for img in images:
        text_pieces.append(pytesseract.image_to_string(img))
    text = "\n".join(text_pieces)
    kv = {}
    return ExtractedTextResponse(text=text, key_values=kv)
