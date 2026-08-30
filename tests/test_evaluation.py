from pathlib import Path

from document_intelligence.evaluation import evaluate_documents, load_golden_documents


def test_evaluation_scores_synthetic_dataset() -> None:
    root = Path(".")
    cases = load_golden_documents(root / "evals/golden_documents.json")
    results = evaluate_documents(root, cases)
    summary = results["summary"]

    assert summary["classification_accuracy"] == 1.0
    assert summary["classification_f1_macro"] == 1.0
    assert summary["field_exact_match"] == 1.0
    assert summary["pii_recall"] == 1.0
    assert summary["end_to_end_success_rate"] == 1.0
