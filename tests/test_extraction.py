from document_intelligence.extraction import extract_fields
from document_intelligence.pii import redact_pii
from document_intelligence.schemas import DocumentType


def test_invoice_extraction_returns_typed_fields() -> None:
    text = """Invoice Number: INV-2026-1042
Vendor: Northwind Industrial Supplies
Currency: USD
Total: 13924.00
Due Date: 2026-04-30"""

    result = extract_fields(DocumentType.invoice, text)

    assert result.fields["invoice_number"] == "INV-2026-1042"
    assert result.fields["total_amount"] == 13924.0
    assert not result.validation_errors


def test_pii_redaction_detects_synthetic_values() -> None:
    result = redact_pii("Contact finance@example.test and reference SYN-ID-8842.")

    assert {finding.pii_type for finding in result.findings} == {"email", "synthetic_id"}
    assert "finance@example.test" not in result.redacted_text
