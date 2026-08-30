# Evaluation

The golden dataset in `evals/golden_documents.json` covers five synthetic document types:

- invoice
- receipt
- contract
- synthetic ID-like document
- letter

`scripts/run_evaluation.py` measures:

- classification accuracy
- macro precision, recall, and F1
- orientation accuracy
- field-level exact match
- schema-validity rate
- PII recall
- end-to-end success rate
- p50 and p95 latency

The default evaluation is deterministic and does not use LLM-as-judge.

Latest local run:

| Metric | Value |
|---|---:|
| Classification accuracy | 1.0000 |
| Classification macro F1 | 1.0000 |
| Orientation accuracy | 1.0000 |
| Field exact match | 1.0000 |
| PII recall | 1.0000 |
| End-to-end success rate | 1.0000 |
| p50 latency | 0.807 ms |
| p95 latency | 0.817 ms |
