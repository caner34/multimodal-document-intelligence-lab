from __future__ import annotations

import re

from document_intelligence.schemas import DocumentType, ExtractionResult


def _match(pattern: str, text: str) -> str | None:
    match = re.search(pattern, text, flags=re.IGNORECASE | re.MULTILINE)
    return match.group(1).strip() if match else None


def _money(pattern: str, text: str) -> float | None:
    value = _match(pattern, text)
    if value is None:
        return None
    return float(value.replace(",", ""))


def extract_fields(document_type: DocumentType, text: str) -> ExtractionResult:
    if document_type == DocumentType.invoice:
        fields = {
            "invoice_number": _match(r"^Invoice Number:\s*([A-Z0-9-]+)", text) or "",
            "vendor": _match(r"^Vendor:\s*(.+)", text) or "",
            "currency": _match(r"^Currency:\s*([A-Z]{3})", text) or "",
            "total_amount": _money(r"^Total:\s*([0-9,.]+)", text) or 0.0,
            "due_date": _match(r"^Due Date:\s*([0-9-]+)", text) or "",
        }
    elif document_type == DocumentType.receipt:
        fields = {
            "merchant": _match(r"^Merchant:\s*(.+)", text) or "",
            "transaction_date": _match(r"^Transaction Date:\s*([0-9-]+)", text) or "",
            "total_amount": _money(r"^Paid:\s*([0-9,.]+)", text) or 0.0,
            "payment_method": _match(r"^Payment Method:\s*(.+)", text) or "",
        }
    elif document_type == DocumentType.contract:
        fields = {
            "contract_id": _match(r"^Contract ID:\s*([A-Z0-9-]+)", text) or "",
            "party_a": _match(r"^Party A:\s*(.+)", text) or "",
            "party_b": _match(r"^Party B:\s*(.+)", text) or "",
            "effective_date": _match(r"^Effective Date:\s*([0-9-]+)", text) or "",
            "renewal_notice_days": _money(r"^Renewal Notice Days:\s*([0-9]+)", text) or 0.0,
        }
    elif document_type == DocumentType.id_like:
        fields = {
            "document_id": _match(r"^Document ID:\s*([A-Z0-9-]+)", text) or "",
            "full_name": _match(r"^Name:\s*(.+)", text) or "",
            "date_of_birth": _match(r"^Date of Birth:\s*([0-9-]+)", text) or "",
            "expires": _match(r"^Expires:\s*([0-9-]+)", text) or "",
        }
    elif document_type == DocumentType.letter:
        fields = {
            "sender": _match(r"^Sender:\s*(.+)", text) or "",
            "recipient": _match(r"^Recipient:\s*(.+)", text) or "",
            "subject": _match(r"^Subject:\s*(.+)", text) or "",
            "date": _match(r"^Date:\s*([0-9-]+)", text) or "",
        }
    else:
        fields = {}

    missing = [name for name, value in fields.items() if value in ("", 0.0)]
    confidence = 1.0 if not missing else max(0.2, 1 - len(missing) / max(len(fields), 1))
    return ExtractionResult(
        document_type=document_type,
        fields=fields,
        confidence=round(confidence, 3),
        validation_errors=[f"missing:{name}" for name in missing],
    )
