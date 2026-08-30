from __future__ import annotations

from enum import Enum
from uuid import uuid4

from pydantic import BaseModel, Field


class DocumentType(str, Enum):
    invoice = "invoice"
    receipt = "receipt"
    contract = "contract"
    id_like = "id_like"
    letter = "letter"
    unknown = "unknown"


class QualityReport(BaseModel):
    orientation: str
    orientation_confidence: float = Field(ge=0, le=1)
    blur_score: float = Field(ge=0)
    brightness: float = Field(ge=0)
    width: int = Field(ge=0)
    height: int = Field(ge=0)
    warnings: list[str] = Field(default_factory=list)


class OCRResult(BaseModel):
    text: str
    engine: str
    confidence: float = Field(ge=0, le=1)
    pages: int = Field(default=1, ge=1)


class ClassificationResult(BaseModel):
    document_type: DocumentType
    confidence: float = Field(ge=0, le=1)
    evidence: list[str] = Field(default_factory=list)


class ExtractionResult(BaseModel):
    document_type: DocumentType
    fields: dict[str, str | float | bool]
    confidence: float = Field(ge=0, le=1)
    validation_errors: list[str] = Field(default_factory=list)


class PIIFinding(BaseModel):
    pii_type: str
    value: str
    start: int
    end: int


class RedactionResult(BaseModel):
    findings: list[PIIFinding]
    redacted_text: str


class ProcessedDocument(BaseModel):
    document_id: str = Field(default_factory=lambda: f"doc_{uuid4().hex[:12]}")
    trace_id: str = Field(default_factory=lambda: str(uuid4()))
    filename: str
    quality: QualityReport
    ocr: OCRResult
    classification: ClassificationResult
    extraction: ExtractionResult
    pii: RedactionResult
    stage_latency_ms: dict[str, float]
    success: bool
