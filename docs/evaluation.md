# Evaluation

The golden dataset in `evals/golden_documents.json` covers five synthetic document types:

- invoice
- receipt
- contract
- synthetic ID-like document
- letter

`scripts/run_evaluation.py` runs the same pipeline used by the API and writes results to `evals/evaluation-results.json`.

The checks are expected-value regression checks:

- classification match
- orientation match
- field-level exact match
- PII type recall
- end-to-end fixture success
- local fixture-path latency

The default path is deterministic and does not use LLM-as-judge. It uses text fixtures that stand in for OCR output, so the latency and quality numbers are not production OCR metrics.
