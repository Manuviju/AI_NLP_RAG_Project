FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN apt-get update && apt-get install -y build-essential tesseract-ocr libgl1 poppler-utils &&             pip install --no-cache-dir -r requirements.txt

COPY . /app
ENV PYTHONPATH=/app
EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
