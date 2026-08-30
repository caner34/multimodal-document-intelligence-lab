# multimodal-document-intelligence-lab

Clean-room document AI lab for OCR-oriented processing, document classification, structured extraction, PII detection/redaction, quality control, evaluation, and FastAPI serving.

Project status: Independent Demonstration / Reference Implementation

This repository uses synthetic documents only. It is inspired by general professional experience in document AI, but it contains no employer/client code, private prompts, confidential schemas, customer data, internal screenshots, credentials, or proprietary datasets.

## What This Demonstrates

The project models a production-minded document intelligence pipeline:

```mermaid
flowchart LR
    A[PDF, image, or text fixture] --> B[Input validation]
    B --> C[Quality checks]
    C --> D[OCR adapter]
    D --> E[Document classification]
    E --> F[Structured extraction]
    F --> G[PII detection and redaction]
    G --> H[Business validation]
    H --> I[Typed result with trace and latency]
    I --> J[Evaluation metrics]
```

The default CI path processes synthetic text fixtures that represent OCR output. An optional Tesseract OCR adapter is included for image/PDF experiments where local OCR tooling is available.

## Capabilities

- file validation and size limits
- text fixture OCR path for deterministic tests
- optional open-source Tesseract OCR adapter
- heuristic quality checks for orientation, blur proxy, brightness, and resolution
- rule-based document classification
- typed structured extraction for invoices, receipts, contracts, synthetic ID-like documents, and letters
- synthetic PII detection and redaction
- stage latency and trace IDs
- golden dataset evaluation
- FastAPI upload endpoint
- tests, linting, Docker, and reproducible commands

## Run Locally

```bash
python -m venv .venv
.venv/Scripts/activate
python -m pip install -e ".[dev]"
python -m pytest
python scripts/run_evaluation.py
```

Start the API:

```bash
uvicorn document_intelligence.api:app --reload
```

## API

- `GET /health`
- `GET /ready`
- `POST /process`

The upload endpoint accepts `.txt`, `.pdf`, `.png`, `.jpg`, and `.jpeg` files, enforces a size limit, stores uploads only in a temporary file, processes the document, and removes the temporary file.

## Evaluation

Golden references live in `evals/golden_documents.json`. Running `python scripts/run_evaluation.py` writes measured output to `evals/evaluation-results.json`.

The evaluation measures:

- document classification accuracy, precision, recall, and F1
- orientation accuracy
- field-level exact match
- schema validity
- PII recall
- end-to-end success rate
- p50 and p95 latency

These are clean-room demo metrics over synthetic fixtures, not production claims.

Latest local evaluation:

| Metric | Value |
|---|---:|
| Classification accuracy | 1.0000 |
| Classification macro precision | 1.0000 |
| Classification macro recall | 1.0000 |
| Classification macro F1 | 1.0000 |
| Orientation accuracy | 1.0000 |
| Field exact match | 1.0000 |
| Schema validity rate | 1.0000 |
| PII recall | 1.0000 |
| End-to-end success rate | 1.0000 |
| p50 latency | 0.654 ms |
| p95 latency | 0.693 ms |

## Security And Privacy

Documents are treated as untrusted input. Production deployments should add malware scanning, PDF sandboxing, authentication, authorization, rate limits, retention controls, prompt-injection testing for multimodal providers, and privacy-aware logging.

## Limitations

- Quality checks are transparent heuristics, not a learned document-quality model.
- Default OCR uses text fixtures for reproducibility; real OCR requires optional local dependencies and Tesseract installation.
- The classifier and extractor are deterministic reference implementations, not a replacement for a trained model on broad document types.
- The synthetic dataset is small by design so it can run quickly in CI.
