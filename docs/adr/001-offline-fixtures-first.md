# ADR 001: Use Offline Fixtures For The Default Path

## Context

OCR and multimodal providers can be slow, platform-dependent, or credential-dependent. The default path should still be runnable in CI without paid services or local OCR tools.

## Decision

Use synthetic text fixtures as deterministic OCR output in the default path. Keep optional Tesseract support behind an adapter for local OCR experiments.

## Consequences

The repository remains reproducible and testable without secrets. The tradeoff is that real image/PDF OCR quality must be evaluated separately when OCR dependencies and sample files are available.
