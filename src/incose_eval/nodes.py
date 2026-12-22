"""Graph nodes: one per rule, plus a final aggregator."""

from collections.abc import Callable

from .llm import get_structured_llm
from .prompts import DEFAULT_STRATEGY, PromptStrategy, build_messages
from .rules import Rule
from .state import EvalState, RuleResult, RuleVerdict


def rule_sort_key(rule_id: str) -> tuple[int, str]:
    """Sort rule IDs numerically (R1, R2, ..., R10) instead of lexicographically."""
    suffix = rule_id[1:]
    return (int(suffix), rule_id) if rule_id.startswith("R") and suffix.isdigit() else (10**9, rule_id)


def evaluate_rule(
    rule: Rule,
    requirement: str,
    strategy: PromptStrategy | str = DEFAULT_STRATEGY,
    num_examples: int = 4,
) -> RuleResult:
    """Evaluate a single requirement against one INCOSE rule using the LLM."""
    llm = get_structured_llm()
    messages = build_messages(
        rule, requirement, strategy=strategy, num_examples=num_examples
    )
    verdict: RuleVerdict = llm.invoke(messages)
    return RuleResult(
        rule_id=rule.id,
        rule_name=rule.name,
        passed=verdict.passed,
        explanation=verdict.explanation,
    )


def make_rule_node(
    rule: Rule,
    strategy: PromptStrategy | str = DEFAULT_STRATEGY,
    num_examples: int = 4,
) -> Callable[[EvalState], dict]:
    """Create a LangGraph node callable bound to a specific INCOSE rule."""
    def node(state: EvalState) -> dict:
        try:
            result = evaluate_rule(
                rule,
                state["requirement"],
                strategy=strategy,
                num_examples=num_examples,
            )
            return {"results": {rule.id: result}}
        except Exception as exc:
            return {"errors": {rule.id: repr(exc)}}

    node.__name__ = f"rule_{rule.id}"
    return node


def aggregate(state: EvalState) -> dict:
    """Aggregate all per-rule results into a final compliance summary."""
    results = state.get("results", {})
    errors = state.get("errors", {})

    passed = sorted((rid for rid, r in results.items() if r.passed), key=rule_sort_key)
    failed = sorted((rid for rid, r in results.items() if not r.passed), key=rule_sort_key)
    errored = sorted(errors.keys(), key=rule_sort_key)

    return {
        "summary": {
            "passed": passed,
            "failed": failed,
            "errors": errored,
            "compliant": not failed and not errored,
        }
    }