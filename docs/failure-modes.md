# Failure Modes

| Failure Mode | Example | Mitigation |
|---|---|---|
| Bad scan quality | Low resolution, blur, glare, or rotation | Quality checks and human re-upload workflow |
| OCR miss | Total amount or ID read incorrectly | Confidence thresholds and field-level validation |
| Misclassification | Receipt treated as invoice | Golden classification tests and fallback review queue |
| Extraction miss | Required field missing | Typed schemas and validation errors |
| PII miss | Synthetic ID or email not redacted | High-recall regex tests and redaction review |
| Malicious file | Executable uploaded as document | Extension allow-list, size limit, malware scanning in production |
| Prompt injection | Document tells model to ignore instructions | Treat OCR text as data; isolate prompts if VLMs are added |
| Retention leak | Uploaded files stored indefinitely | Temporary storage and explicit deletion policy |
