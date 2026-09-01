# Document Intelligence Pipeline

A small document-processing pipeline for OCR-oriented inputs, quality checks,
document classification, structured extraction, PII redaction, and API serving.

The default path uses synthetic text fixtures so the pipeline can be tested
without external OCR services. An optional Tesseract adapter is available for
local image and PDF experiments.

The examples are synthetic. This repository does not contain employer or client documents.

## Pipeline

The current version covers a narrow path:

- validate an uploaded file
- read text through an OCR adapter boundary
- run simple quality checks
- classify the document with rules
- extract typed fields
- detect and redact a few synthetic PII patterns
- return a typed result with trace IDs and stage latency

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
    I --> J[Regression checks]
```

## Default fixture path

The default OCR adapter reads `.txt` fixtures from `data/synthetic/`. Those files represent text that would normally come from OCR. This makes the regression suite deterministic, but it does not measure image OCR quality.

The classifier and extractor are rule-based. That is intentional for this repository: the behavior is transparent, quick to test, and easy to inspect during changes.

## Synthetic invoice example

One checked fixture starts as OCR-like text:

```text
Document Type: Invoice
Invoice Number: INV-2026-1042
Vendor: Northwind Industrial Supplies
Currency: USD
Total: 13924.00
Due Date: 2026-04-30
Contact: finance@example.test
```

The deterministic pipeline classifies it as `invoice`, extracts typed fields,
and redacts the synthetic email value:

```json
{
  "document_type": "invoice",
  "invoice_number": "INV-2026-1042",
  "vendor": "Northwind Industrial Supplies",
  "currency": "USD",
  "total_amount": 13924.0,
  "due_date": "2026-04-30",
  "pii": ["email"]
}
```

Related professional article:
[Legal Document Classifier: How AI is Transforming Know Your Business](https://medium.com/@dataspecta/legal-document-classifier-how-ai-is-transforming-know-your-business-064239f9e048).
Caner Burc BASKAYA is publicly listed as a co-author.

## Related professional figures

The public article includes architecture figures for the professional Legal
Document Classifier system. They are copied here with reuse permission and should
not be read as diagrams of this repository's small synthetic fixture path.

![Public Legal Document Classifier architecture figure from the DataSpecta article](docs/assets/legal-document-classifier-architecture-professional.png)

![Public multimodal processing figure from the DataSpecta Legal Document Classifier article](docs/assets/legal-document-classifier-multimodal-professional.png)

## Article-reported professional metrics

These values come from the public DataSpecta article and refer to the
professional system, not this repository's deterministic regression fixtures.

| Metric | Value | Qualification |
|---|---:|---|
| Processing speed | 8 seconds/document | Professional article claim; not public repo fixture latency. |
| Classification cost | US$0.007/classification | Professional article claim. |
| Audit trail coverage | 100% | Article states all classifications are logged. |

## Regression fixtures

Golden references live in `evals/golden_documents.json`. Running `python scripts/run_evaluation.py` writes measured output to `evals/evaluation-results.json`.

The current regression set contains five synthetic fixtures:

- invoice
- receipt
- contract
- ID-like synthetic document
- letter

All five currently pass the expected classification, orientation,
structured-field, schema, and PII checks. The raw JSON contains per-case results
and latency.

The fixture suite is intended to catch implementation regressions and keep the
example reproducible. It is not an estimate of real-world OCR, classification,
or extraction accuracy.

Local latency is reported for the fixture path. It should not be compared with
production OCR or hosted multimodal model latency.

## Image and PDF experimentation

The upload endpoint accepts `.txt`, `.pdf`, `.png`, `.jpg`, and `.jpeg` files. It enforces a size limit, stores uploads only in a temporary file, processes the document, and removes the temporary file.

The optional Tesseract adapter is the place to experiment with real OCR. That path depends on local OCR tooling and is not required for CI.

## Security and privacy

The API validates file extensions and upload size, uses temporary storage, and
removes uploaded files after processing. The PII examples are synthetic.

Production use would still need malware scanning, PDF sandboxing, authentication,
authorization, retention controls, and privacy-aware logging.

## Limitations

- Quality checks are transparent heuristics, not a learned document-quality model.
- The fixture set has one clean example per primary type.
- The rules do not handle broad layout variation.
- The optional OCR path depends on local Tesseract setup and is outside the
  default CI path.

## Run locally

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

API endpoints:

- `GET /health`
- `GET /ready`
- `POST /process`
