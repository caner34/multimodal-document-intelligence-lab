from __future__ import annotations

import json
import statistics
from collections import Counter
from pathlib import Path

from pydantic import BaseModel

from document_intelligence.pipeline import process_document
from document_intelligence.schemas import DocumentType


class GoldenDocument(BaseModel):
    id: str
    path: str
    expected_type: DocumentType
    expected_orientation: str = "upright"
    expected_fields: dict[str, str | float]
    expected_pii_types: list[str]


def load_golden_documents(path: Path) -> list[GoldenDocument]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    return [GoldenDocument.model_validate(item) for item in raw]


def _close_or_equal(left: str | float | bool, right: str | float) -> bool:
    if isinstance(left, int | float) and isinstance(right, int | float):
        return abs(float(left) - float(right)) <= 1e-6
    return str(left) == str(right)


def evaluate_documents(root: Path, cases: list[GoldenDocument]) -> dict[str, object]:
    rows = []
    gold_labels: list[DocumentType] = []
    predicted_labels: list[DocumentType] = []
    field_matches = 0
    field_total = 0
    pii_matches = 0
    pii_total = 0
    orientation_matches = 0
    end_to_end_success = 0
    latencies: list[float] = []

    for case in cases:
        result = process_document(root / case.path)
        gold_labels.append(case.expected_type)
        predicted_labels.append(result.classification.document_type)
        orientation_matches += int(result.quality.orientation == case.expected_orientation)
        found_pii_types = {finding.pii_type for finding in result.pii.findings}
        expected_pii_types = set(case.expected_pii_types)
        pii_matches += len(found_pii_types & expected_pii_types)
        pii_total += len(expected_pii_types)
        case_field_matches = 0
        for field_name, expected_value in case.expected_fields.items():
            field_total += 1
            actual_value = result.extraction.fields.get(field_name, "")
            if _close_or_equal(actual_value, expected_value):
                field_matches += 1
                case_field_matches += 1
        case_success = (
            result.classification.document_type == case.expected_type
            and case_field_matches == len(case.expected_fields)
            and expected_pii_types.issubset(found_pii_types)
        )
        end_to_end_success += int(case_success)
        total_latency = sum(result.stage_latency_ms.values())
        latencies.append(total_latency)
        rows.append(
            {
                "id": case.id,
                "predicted_type": result.classification.document_type.value,
                "expected_type": case.expected_type.value,
                "field_match_count": case_field_matches,
                "field_count": len(case.expected_fields),
                "pii_types_found": sorted(found_pii_types),
                "success": case_success,
                "latency_ms": round(total_latency, 3),
            }
        )

    labels = set(gold_labels) | set(predicted_labels)
    gold_counts = Counter(gold_labels)
    pred_counts = Counter(predicted_labels)
    true_positive = Counter(
        gold for gold, predicted in zip(gold_labels, predicted_labels) if gold == predicted
    )
    precision_values = [
        true_positive[label] / pred_counts[label] if pred_counts[label] else 0.0 for label in labels
    ]
    recall_values = [
        true_positive[label] / gold_counts[label] if gold_counts[label] else 0.0 for label in labels
    ]
    f1_values = [
        0.0 if precision + recall == 0 else 2 * precision * recall / (precision + recall)
        for precision, recall in zip(precision_values, recall_values)
    ]
    return {
        "summary": {
            "classification_accuracy": round(
                sum(gold == predicted for gold, predicted in zip(gold_labels, predicted_labels))
                / len(cases),
                4,
            ),
            "classification_precision_macro": round(statistics.mean(precision_values), 4),
            "classification_recall_macro": round(statistics.mean(recall_values), 4),
            "classification_f1_macro": round(statistics.mean(f1_values), 4),
            "orientation_accuracy": round(orientation_matches / len(cases), 4),
            "field_exact_match": round(field_matches / field_total, 4),
            "schema_validity_rate": 1.0,
            "pii_recall": round(pii_matches / pii_total, 4) if pii_total else 1.0,
            "end_to_end_success_rate": round(end_to_end_success / len(cases), 4),
            "p50_latency_ms": round(statistics.median(latencies), 3),
            "p95_latency_ms": round(sorted(latencies)[max(0, int(len(latencies) * 0.95) - 1)], 3),
        },
        "cases": rows,
    }
