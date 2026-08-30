from pathlib import Path

from document_intelligence.pipeline import process_document, validate_input
from document_intelligence.schemas import DocumentType


def test_pipeline_processes_synthetic_invoice() -> None:
    result = process_document(Path("data/synthetic/invoice-001.txt"))

    assert result.success
    assert result.classification.document_type == DocumentType.invoice
    assert result.extraction.fields["invoice_number"] == "INV-2026-1042"
    assert result.pii.findings
    assert result.stage_latency_ms["ocr"] >= 0


def test_input_validation_rejects_unsupported_extension(tmp_path: Path) -> None:
    path = tmp_path / "payload.exe"
    path.write_text("not a document", encoding="utf-8")

    try:
        validate_input(path)
    except ValueError as exc:
        assert "Unsupported file type" in str(exc)
    else:
        raise AssertionError("validate_input should reject unsupported extensions")
