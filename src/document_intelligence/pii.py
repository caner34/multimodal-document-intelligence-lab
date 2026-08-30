from __future__ import annotations

import re

from document_intelligence.schemas import PIIFinding, RedactionResult

PATTERNS: dict[str, re.Pattern[str]] = {
    "email": re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE),
    "phone": re.compile(r"(?:\+?1[-.\s]?)?555[-.\s]?\d{4}"),
    "synthetic_id": re.compile(r"\bSYN-ID-\d{4}\b", re.IGNORECASE),
}


def detect_pii(text: str) -> list[PIIFinding]:
    findings: list[PIIFinding] = []
    for pii_type, pattern in PATTERNS.items():
        for match in pattern.finditer(text):
            findings.append(
                PIIFinding(
                    pii_type=pii_type,
                    value=match.group(0),
                    start=match.start(),
                    end=match.end(),
                )
            )
    return sorted(findings, key=lambda item: item.start)


def redact_pii(text: str) -> RedactionResult:
    findings = detect_pii(text)
    redacted = text
    for finding in reversed(findings):
        redacted = redacted[: finding.start] + f"[REDACTED_{finding.pii_type.upper()}]" + redacted[finding.end :]
    return RedactionResult(findings=findings, redacted_text=redacted)
