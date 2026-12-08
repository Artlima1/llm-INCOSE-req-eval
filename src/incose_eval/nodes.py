"""Graph nodes: one per rule, plus a final aggregator."""

from collections.abc import Callable

from .rules import Rule
from .state import EvalState, RuleResult


def evaluate_rule(rule: Rule, requirement: str) -> RuleResult:
    """Check a single rule against a requirement.

    DUMMY: the prompt / LLM call will go here.
    """
    return RuleResult(
        rule_id=rule.id,
        rule_name=rule.name,
        passed=True,
        explanation="DUMMY: not implemented",
    )


def make_rule_node(rule: Rule) -> Callable[[EvalState], dict]:
    def node(state: EvalState) -> dict:
        return {"results": {rule.id: evaluate_rule(rule, state["requirement"])}}

    node.__name__ = f"rule_{rule.id}"
    return node


def aggregate(state: EvalState) -> dict:
    results = state.get("results", {})
    passed = sorted(rid for rid, r in results.items() if r.passed)
    failed = sorted(rid for rid, r in results.items() if not r.passed)
    return {"summary": {"passed": passed, "failed": failed, "compliant": not failed}}
