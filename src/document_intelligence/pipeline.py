from __future__ import annotations

import time
from pathlib import Path

from document_intelligence.classifier import classify_document
from document_intelligence.extraction import extract_fields
from document_intelligence.ocr import extract_text
from document_intelligence.pii import redact_pii
from document_intelligence.quality import assess_image_quality, assess_text_quality
from document_intelligence.schemas import ProcessedDocument, QualityReport

ALLOWED_SUFFIXES = {".txt", ".pdf", ".png", ".jpg", ".jpeg"}
MAX_FILE_BYTES = 5_000_000


def validate_input(path: Path, max_bytes: int = MAX_FILE_BYTES) -> None:
    if not path.exists():
        raise FileNotFoundError(path)
    if path.suffix.lower() not in ALLOWED_SUFFIXES:
        raise ValueError(f"Unsupported file type: {path.suffix}")
    if path.stat().st_size > max_bytes:
        raise ValueError(f"File exceeds size limit: {max_bytes} bytes")


def _timed(stage_latency_ms: dict[str, float], name: str, func):
    started = time.perf_counter()
    result = func()
    stage_latency_ms[name] = round((time.perf_counter() - started) * 1000, 3)
    return result


def _quality(path: Path, text: str) -> QualityReport:
    if path.suffix.lower() == ".txt":
        return assess_text_quality(text)
    return assess_image_quality(path)


def process_document(path: Path) -> ProcessedDocument:
    stage_latency_ms: dict[str, float] = {}
    _timed(stage_latency_ms, "input_validation", lambda: validate_input(path))
    ocr = _timed(stage_latency_ms, "ocr", lambda: extract_text(path))
    quality = _timed(stage_latency_ms, "quality", lambda: _quality(path, ocr.text))
    classification = _timed(stage_latency_ms, "classification", lambda: classify_document(ocr.text))
    extraction = _timed(
        stage_latency_ms,
        "structured_extraction",
        lambda: extract_fields(classification.document_type, ocr.text),
    )
    pii = _timed(stage_latency_ms, "pii_redaction", lambda: redact_pii(ocr.text))
    success = classification.document_type.value != "unknown" and not extraction.validation_errors
    return ProcessedDocument(
        filename=path.name,
        quality=quality,
        ocr=ocr,
        classification=classification,
        extraction=extraction,
        pii=pii,
        stage_latency_ms=stage_latency_ms,
        success=success,
    )
