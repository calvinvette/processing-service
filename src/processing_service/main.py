"""Processing Service - Second-pass diarization and enrichment."""
from fastapi import FastAPI
from celery import Celery

app = FastAPI(title="Processing Service", version="0.1.0")
celery_app = Celery("processing", broker="redis://localhost:6379/1")

@app.get("/health")
async def health():
    return {"status": "healthy"}

@celery_app.task
def post_process_transcription(transcription_id: str):
    """Second-pass diarization and enrichment."""
    pass
