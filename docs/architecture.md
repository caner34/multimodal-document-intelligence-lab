# Architecture

The project separates deterministic document processing from optional OCR/provider dependencies.

| Layer | Responsibility |
|---|---|
| Input validation | Enforce allowed file types and size limits |
| Quality checks | Estimate orientation, brightness, resolution, and blur proxy |
| OCR adapter | Extract text from deterministic fixtures or optional Tesseract |
| Classification | Assign document type from reproducible rules |
| Extraction | Produce typed fields for each document type |
| PII handling | Detect and redact synthetic sensitive values |
| Evaluation | Score classification, extraction, PII recall, orientation, and latency |
| API | Expose a safe upload/process endpoint |

Quality checks are intentionally transparent heuristics. They should not be represented as a learned quality model.
