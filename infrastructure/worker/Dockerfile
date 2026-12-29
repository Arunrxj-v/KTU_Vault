FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY backend/requirements.txt backend/requirements-web.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/app ./backend/app
COPY ingestion ./ingestion
COPY ai-engine ./ai-engine
COPY workers ./workers

ENV PYTHONPATH=/app:/app/backend:/app/ai-engine

CMD ["python", "workers/worker.py"]
