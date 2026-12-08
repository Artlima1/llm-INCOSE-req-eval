"""Evaluate the rule graph against a ground-truth dataset and write a report.

Dataset format: CSV with `requirement_id`, `requirement_text` and one TRUE/FALSE
column per rule, where TRUE means the requirement VIOLATES that rule.

Usage (from src/):
    python -m incose_eval.evaluate [--data PATH] [--out DIR] [--limit N]
"""

import argparse
import csv
import json
import os
import re
from datetime import datetime
from pathlib import Path

from .graph import build_graph, evaluate_requirement
from .llm import DEFAULT_MODEL
from .rules import RULES

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATA = REPO_ROOT / "data" / "requirements_INCOSE_violations.csv"
DEFAULT_OUT = REPO_ROOT / "results"
RULE_COLUMN = re.compile(r"^R\d+$")


def load_dataset(path: Path) -> tuple[list[dict], list[str]]:
    """Return (rows, rule_columns). Each row: {"id", "text", "labels": {rule: bool}}."""
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rule_cols = [c for c in reader.fieldnames or [] if RULE_COLUMN.match(c)]
        rows = [
            {
                "id": r["requirement_id"],
                "text": r["requirement_text"],
                "labels": {c: r[c].strip().upper() == "TRUE" for c in rule_cols},
            }
            for r in reader
        ]
    return rows, rule_cols


def compute_metrics(pairs: list[tuple[bool, bool]]) -> dict:
    """Binary metrics with 'violation' as the positive class. pairs = (expected, predicted)."""
    tp = sum(e and p for e, p in pairs)
    tn = sum(not e and not p for e, p in pairs)
    fp = sum(not e and p for e, p in pairs)
    fn = sum(e and not p for e, p in pairs)
    n = len(pairs)
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {
        "n": n, "tp": tp, "fp": fp, "fn": fn, "tn": tn,
        "accuracy": (tp + tn) / n if n else 0.0,
        "precision": precision, "recall": recall, "f1": f1,
    }


def metrics_table(metrics: dict[str, dict]) -> str:
    lines = [
        "| Rule | N | TP | FP | FN | TN | Accuracy | Precision | Recall | F1 |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for name, m in metrics.items():
        lines.append(
            f"| {name} | {m['n']} | {m['tp']} | {m['fp']} | {m['fn']} | {m['tn']} "
            f"| {m['accuracy']:.2f} | {m['precision']:.2f} | {m['recall']:.2f} | {m['f1']:.2f} |"
        )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--limit", type=int, help="only evaluate the first N requirements")
    args = parser.parse_args()

    rows, rule_cols = load_dataset(args.data)
    if args.limit:
        rows = rows[: args.limit]

    rules = [r for r in RULES if r.id in rule_cols]
    skipped = [c for c in rule_cols if c not in {r.id for r in rules}]
    if not rules:
        raise SystemExit("No implemented rule matches the dataset columns.")
    model = os.getenv("LLM_MODEL", DEFAULT_MODEL)

    print(f"Model: {model}")
    print(f"Evaluating rules: {', '.join(r.id for r in rules)}")
    print(f"Skipped (not implemented): {', '.join(skipped) or '-'}\n")

    graph = build_graph(rules)
    predictions: list[dict] = []
    errors: list[dict] = []
    for i, row in enumerate(rows, 1):
        print(f"[{i}/{len(rows)}] requirement {row['id']}", flush=True)
        try:
            state = evaluate_requirement(row["text"], graph)
        except Exception as exc:  # keep going; record and exclude from metrics
            errors.append({"requirement_id": row["id"], "error": repr(exc)})
            print(f"    ERROR: {exc!r}")
            continue
        for rule in rules:
            result = state["results"][rule.id]
            expected = row["labels"][rule.id]
            predicted = not result.passed
            predictions.append({
                "requirement_id": row["id"],
                "rule_id": rule.id,
                "expected_violation": expected,
                "predicted_violation": predicted,
                "correct": expected == predicted,
                "explanation": result.explanation,
            })

    pairs = lambda preds: [(p["expected_violation"], p["predicted_violation"]) for p in preds]
    metrics = {r.id: compute_metrics(pairs([p for p in predictions if p["rule_id"] == r.id]))
               for r in rules}
    metrics["overall"] = compute_metrics(pairs(predictions))

    # --- write outputs ---
    slug = re.sub(r"[^A-Za-z0-9.-]+", "-", model).strip("-")
    out_dir = args.out / f"{datetime.now():%Y%m%d-%H%M%S}_{slug}"
    out_dir.mkdir(parents=True, exist_ok=True)

    with (out_dir / "predictions.csv").open("w", newline="", encoding="utf-8") as f:
        fields = ["requirement_id", "rule_id", "expected_violation",
                  "predicted_violation", "correct", "explanation"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(predictions)

    summary = {
        "model": model,
        "dataset": str(args.data),
        "date": datetime.now().isoformat(timespec="seconds"),
        "n_requirements": len(rows),
        "n_errors": len(errors),
        "rules_evaluated": [r.id for r in rules],
        "rules_skipped": skipped,
        "metrics": metrics,
        "errors": errors,
    }
    (out_dir / "metrics.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    table = metrics_table(metrics)
    texts = {row["id"]: row["text"] for row in rows}
    wrong = [p for p in predictions if not p["correct"]]
    report = [
        "# INCOSE rule evaluation report",
        "",
        f"- **Model:** `{model}`",
        f"- **Dataset:** `{args.data.name}` ({len(rows)} requirements, {len(errors)} errors)",
        f"- **Date:** {summary['date']}",
        f"- **Rules evaluated:** {', '.join(summary['rules_evaluated'])}",
        f"- **Rules skipped (not implemented):** {', '.join(skipped) or '-'}",
        "",
        "Positive class = rule **violated**.",
        "",
        table,
        "",
        f"## Misclassified ({len(wrong)})",
        "",
    ]
    for p in wrong:
        first_line = texts[p["requirement_id"]].splitlines()[0]
        report += [
            f"### Requirement {p['requirement_id']} / {p['rule_id']}",
            f"- Expected violation: {p['expected_violation']}, predicted: {p['predicted_violation']}",
            f"- Requirement: {first_line}",
            f"- LLM explanation: {p['explanation']}",
            "",
        ]
    if errors:
        report += ["## Errors", ""] + [f"- {e['requirement_id']}: `{e['error']}`" for e in errors]
    (out_dir / "report.md").write_text("\n".join(report) + "\n", encoding="utf-8")

    print("\n" + table)
    print(f"\nReport written to {out_dir}")


if __name__ == "__main__":
    main()
