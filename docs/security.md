# Security And Privacy

Document AI systems process untrusted files. This repository keeps the controls small but explicit.

Implemented:

- file extension allow-list
- upload size limit
- temporary upload storage with deletion
- synthetic PII detection and redaction
- no real customer, employer, client, or personal documents
- no provider credentials

Production controls to add:

- malware scanning
- PDF sandboxing
- stricter MIME detection
- authentication and authorization
- rate limiting
- tenant isolation
- retention and deletion policies
- prompt-injection testing if multimodal LLM providers are added
- privacy-aware logs and traces
