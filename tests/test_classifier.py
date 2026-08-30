from document_intelligence.classifier import classify_document
from document_intelligence.schemas import DocumentType


def test_classifies_invoice_text() -> None:
    result = classify_document("Invoice Number: INV-1\nVendor: Test\nSubtotal: 10\nVAT: 2")

    assert result.document_type == DocumentType.invoice
    assert result.confidence > 0.5
