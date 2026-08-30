from __future__ import annotations

from collections import Counter

from document_intelligence.schemas import ClassificationResult, DocumentType

RULES: dict[DocumentType, tuple[str, ...]] = {
    DocumentType.invoice: ("invoice", "due date", "vendor", "subtotal", "vat"),
    DocumentType.receipt: ("receipt", "merchant", "transaction", "paid", "card"),
    DocumentType.contract: ("agreement", "contract", "party", "effective date", "renewal"),
    DocumentType.id_like: ("synthetic id", "document id", "expires", "date of birth"),
    DocumentType.letter: ("dear", "subject", "sincerely", "recipient"),
}


def classify_document(text: str) -> ClassificationResult:
    lowered = text.lower()
    scores = Counter[DocumentType]()
    evidence: dict[DocumentType, list[str]] = {document_type: [] for document_type in RULES}
    for document_type, terms in RULES.items():
        for term in terms:
            if term in lowered:
                scores[document_type] += 1
                evidence[document_type].append(term)

    if not scores:
        return ClassificationResult(document_type=DocumentType.unknown, confidence=0.0, evidence=[])

    best, score = scores.most_common(1)[0]
    confidence = min(0.95, 0.45 + score / max(len(RULES[best]), 1))
    return ClassificationResult(
        document_type=best,
        confidence=round(confidence, 3),
        evidence=evidence[best],
    )
