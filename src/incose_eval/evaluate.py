"""Evaluate the rule graph against a ground-truth dataset and write a report.

Dataset format: CSV with an ID column, a text column and one label column per rule,
where TRUE or 1 means the requirement VIOLATES that rule. A column can also cover
several rules (`R07&08`, `R12-14`): it is violated if ANY of those rules is violated.

Usage (from src/):
    python -m incose_eval.evaluate [--data PATH] [--out DIR] [--limit N]
                                   [--strategy STRATEGY] [--num-examples K]
                                   [--max-concurrency C]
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
from .prompts import DEFAULT_STRATEGY, PromptStrategy
from .rules import RULES, RULES_BY_ID

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATA = REPO_ROOT / "data" / "requirements_INCOSE_violations.csv"
DEFAULT_OUT = REPO_ROOT / "results"

# Column names used by the different datasets (the first one found is used).
# `uuid` (originals) and `base_id` (rewrites) hold the same value for the same requirement.
ID_COLUMNS = ("requirement_id", "uuid", "base_id")
TEXT_COLUMNS = ("requirement_text", "text")
RULE_COLUMN = re.compile(r"^R\d+([&-]\d+)*$")  # R7, R07, R07&08, R12-14
LABELS = {"TRUE": True, "1": True, "FALSE": False, "0": False}

PREDICTION_FIELDS = [
    "requirement_id",
    "rule_id",
    "expected_violation",
    "predicted_violation",
    "correct",
    "explanation",
]


def parse_rule_column(column: str) -> list[str]:
    """Rule IDs covered by a column: R07 -> [R7], R07&08 -> [R7, R8], R12-14 -> [R12, R13, R14]."""
    numbers = [int(n) for n in re.findall(r"\d+", column)]
    if "-" in column:
        numbers = list(range(numbers[0], numbers[-1] + 1))
    return [f"R{n}" for n in numbers]


def load_dataset(path: Path) -> tuple[list[dict], dict[str, list[str]]]:
    """Return (rows, checks).

    rows: [{"id", "text", "labels": {check: bool}}]
    checks: {name: rule IDs}, e.g. {"R1": ["R1"], "R7/R8": ["R7", "R8"]}
    """
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames or []
        id_col = next(c for c in ID_COLUMNS if c in header)
        text_col = next(c for c in TEXT_COLUMNS if c in header)
        rule_cols = [c for c in header if RULE_COLUMN.match(c)]
        names = {c: "/".join(parse_rule_column(c)) for c in rule_cols}
        rows = [
            {
                "id": r[id_col],
                "text": r[text_col],
                "labels": {names[c]: LABELS[r[c].strip().upper()] for c in rule_cols},
            }
            for r in reader
        ]
    return rows, {names[c]: parse_rule_column(c) for c in rule_cols}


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


def compute_macro_metrics(per_rule_metrics: dict[str, dict]) -> dict:
    """Unweighted mean of accuracy, precision, recall, and F1 across evaluated rules."""
    valid = [m for m in per_rule_metrics.values() if m["n"] > 0]
    k = len(valid)
    # Confusion-matrix counts do not apply to macro averages and render as "-" in tables.
    return {
        "n": None, "tp": None, "fp": None, "fn": None, "tn": None,
        "accuracy": sum(m["accuracy"] for m in valid) / k if k else 0.0,
        "precision": sum(m["precision"] for m in valid) / k if k else 0.0,
        "recall": sum(m["recall"] for m in valid) / k if k else 0.0,
        "f1": sum(m["f1"] for m in valid) / k if k else 0.0,
    }


def metrics_table(metrics: dict[str, dict]) -> str:
    """Render per-rule and aggregate metrics as a Markdown table."""
    lines = [
        "| Rule | N | TP | FP | FN | TN | Accuracy | Precision | Recall | F1 |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    fmt_int = lambda v: "-" if v is None else str(v)
    for name, m in metrics.items():
        lines.append(
            f"| {name} | {fmt_int(m['n'])} | {fmt_int(m['tp'])} | {fmt_int(m['fp'])} "
            f"| {fmt_int(m['fn'])} | {fmt_int(m['tn'])} "
            f"| {m['accuracy']:.2f} | {m['precision']:.2f} | {m['recall']:.2f} | {m['f1']:.2f} |"
        )
    return "\n".join(lines)


def main() -> None:
    """CLI entry point: run rule evaluation over the dataset and save CSV/JSON/Markdown outputs."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--limit", type=int, help="only evaluate the first N requirements")
    parser.add_argument(
        "--strategy",
        choices=[s.value for s in PromptStrategy],
        default=DEFAULT_STRATEGY.value,
        help="prompting strategy to evaluate",
    )
    parser.add_argument(
        "--num-examples",
        type=int,
        default=4,
        help="number of few-shot examples per rule (used by few_shot / full)",
    )
    parser.add_argument(
        "--max-concurrency",
        type=int,
        default=5,
        help="max parallel LLM calls per requirement",
    )
    args = parser.parse_args()

    rows, checks = load_dataset(args.data)
    if args.limit is not None:
        rows = rows[: args.limit]

    # Evaluate only checks whose rules are all defined in RULES.
    skipped = [name for name, ids in checks.items() if not all(i in RULES_BY_ID for i in ids)]
    checks = {name: ids for name, ids in checks.items() if name not in skipped}
    rules = [r for r in RULES if any(r.id in ids for ids in checks.values())]
    if not rules:
        raise SystemExit("No implemented rule matches the dataset columns.")
    model = os.getenv("LLM_MODEL", DEFAULT_MODEL)

    # Create a timestamped, filesystem-safe run directory encoding model and strategy.
    slug = re.sub(r"[^A-Za-z0-9.-]+", "-", model).strip("-")
    tag = (
        f"{args.strategy}-{args.num_examples}shot"
        if args.strategy in {"few_shot", "full"}
        else args.strategy
    )
    out_dir = args.out / f"{datetime.now():%Y%m%d-%H%M%S}_{slug}_{tag}"
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"Model: {model}")
    print(f"Strategy: {args.strategy} (num_examples={args.num_examples})")
    print(f"Max concurrency: {args.max_concurrency}")
    print(f"Output dir: {out_dir}")
    print(f"Evaluating rules: {', '.join(checks)}")
    print(f"Skipped (not implemented): {', '.join(skipped) or '-'}\n")

    graph = build_graph(rules, strategy=args.strategy, num_examples=args.num_examples)
    predictions: list[dict] = []
    errors: list[dict] = []

    # Stream predictions to CSV and flush after each requirement so partial runs are preserved.
    with (out_dir / "predictions.csv").open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=PREDICTION_FIELDS)
        writer.writeheader()
        csv_file.flush()

        for i, row in enumerate(rows, 1):
            print(f"[{i}/{len(rows)}] requirement {row['id']}", flush=True)
            try:
                state = evaluate_requirement(
                    row["text"], graph, max_concurrency=args.max_concurrency
                )
            except Exception as exc:
                # Graph-level failure affecting all rules for this requirement.
                errors.append({"requirement_id": row["id"], "rule_id": "*", "error": repr(exc)})
                print(f"    ERROR: {exc!r}", flush=True)
                continue

            state_results = state.get("results", {})
            state_errors = state.get("errors", {})

            for name, rule_ids in checks.items():
                # Per-rule node failures are caught inside the graph and recorded in `state["errors"]`.
                failed = [i for i in rule_ids if i in state_errors]
                if failed:
                    for rule_id in failed:
                        err_msg = state_errors[rule_id]
                        errors.append({
                            "requirement_id": row["id"],
                            "rule_id": rule_id,
                            "error": err_msg,
                        })
                        print(f"    ERROR [{rule_id}]: {err_msg}", flush=True)
                    continue

                results = [state_results[i] for i in rule_ids]
                expected = row["labels"][name]
                # Invert polarity: the LLM reports compliance (`passed`), whereas dataset
                # ground truth and metrics treat a rule violation as the positive class.
                # A combined check is violated if any of its rules is violated.
                predicted = any(not r.passed for r in results)
                if len(results) == 1:
                    explanation = results[0].explanation
                else:
                    explanation = " | ".join(
                        f"{r.rule_id} {'PASS' if r.passed else 'FAIL'}: {r.explanation}"
                        for r in results
                    )
                pred_row = {
                    "requirement_id": row["id"],
                    "rule_id": name,
                    "expected_violation": expected,
                    "predicted_violation": predicted,
                    "correct": expected == predicted,
                    "explanation": explanation,
                }
                predictions.append(pred_row)
                writer.writerow(pred_row)

            csv_file.flush()

    # Compute per-rule metrics, micro-averaged overall metrics, and unweighted macro averages.
    pairs = lambda preds: [(p["expected_violation"], p["predicted_violation"]) for p in preds]
    per_rule = {
        name: compute_metrics(pairs([p for p in predictions if p["rule_id"] == name]))
        for name in checks
    }
    metrics = {
        **per_rule,
        "overall": compute_metrics(pairs(predictions)),
        "macro_avg": compute_macro_metrics(per_rule),
    }

    # Persist machine-readable run metadata and metrics.
    summary = {
        "model": model,
        "strategy": args.strategy,
        "num_examples": args.num_examples,
        "max_concurrency": args.max_concurrency,
        "dataset": str(args.data),
        "date": datetime.now().isoformat(timespec="seconds"),
        "n_requirements": len(rows),
        "n_errors": len(errors),
        "rules_evaluated": list(checks),
        "rules_skipped": skipped,
        "metrics": metrics,
        "errors": errors,
    }
    (out_dir / "metrics.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    # Build human-readable Markdown report with metrics table, misclassifications, and errors.
    table = metrics_table(metrics)
    texts = {row["id"]: row["text"] for row in rows}
    wrong = [p for p in predictions if not p["correct"]]
    report = [
        "# INCOSE rule evaluation report",
        "",
        f"- **Model:** `{model}`",
        f"- **Strategy:** `{args.strategy}` (num_examples={args.num_examples})",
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
        # Show only the first line so appended multi-line glossary definitions stay compact.
        first_line = (texts[p["requirement_id"]].splitlines() or [""])[0]
        report += [
            f"### Requirement {p['requirement_id']} / {p['rule_id']}",
            f"- Expected violation: {p['expected_violation']}, predicted: {p['predicted_violation']}",
            f"- Requirement: {first_line}",
            f"- LLM explanation: {p['explanation']}",
            "",
        ]
    if errors:
        report += ["## Errors", ""] + [
            f"- {e['requirement_id']} ({e['rule_id']}): `{e['error']}`" for e in errors
        ]
    (out_dir / "report.md").write_text("\n".join(report) + "\n", encoding="utf-8")

    print("\n" + table)
    print(f"\nReport written to {out_dir}")


if __name__ == "__main__":
    main()