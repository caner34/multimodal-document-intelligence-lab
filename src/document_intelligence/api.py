from __future__ import annotations

import os
import tempfile
from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile

from document_intelligence.pipeline import ALLOWED_SUFFIXES, MAX_FILE_BYTES, process_document
from document_intelligence.schemas import ProcessedDocument

app = FastAPI(title="Multimodal Document Intelligence Lab", version="0.1.0")
UPLOAD_FILE = File(...)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/ready")
async def ready() -> dict[str, str]:
    return {"status": "ready", "mode": "offline-text-fixture"}


@app.post("/process", response_model=ProcessedDocument)
async def process(file: UploadFile = UPLOAD_FILE) -> ProcessedDocument:
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in ALLOWED_SUFFIXES:
        raise HTTPException(status_code=415, detail=f"Unsupported file type: {suffix}")

    max_bytes = int(os.environ.get("MAX_UPLOAD_BYTES", str(MAX_FILE_BYTES)))
    content = await file.read(max_bytes + 1)
    if len(content) > max_bytes:
        raise HTTPException(status_code=413, detail="File exceeds configured size limit")

    temp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as handle:
            handle.write(content)
            temp_path = Path(handle.name)
        return process_document(temp_path)
    except (RuntimeError, ValueError) as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    finally:
        if temp_path and temp_path.exists():
            temp_path.unlink()
