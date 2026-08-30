# ruff: noqa: I001
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from document_intelligence.evaluation import evaluate_documents, load_golden_documents


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    cases = load_golden_documents(ROOT / "evals" / "golden_documents.json")
    results = evaluate_documents(ROOT, cases)
    output_path = ROOT / "evals" / "evaluation-results.json"
    output_path.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
