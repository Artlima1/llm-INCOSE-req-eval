"""Graph nodes: one per rule, plus a final aggregator."""

from collections.abc import Callable

from .llm import get_llm
from .prompts import build_messages
from .rules import Rule
from .state import EvalState, RuleResult, RuleVerdict


def evaluate_rule(rule: Rule, requirement: str) -> RuleResult:
    """Ask the LLM whether `requirement` complies with `rule`."""
    llm = get_llm().with_structured_output(RuleVerdict)
    verdict: RuleVerdict = llm.invoke(build_messages(rule, requirement))
    return RuleResult(
        rule_id=rule.id,
        rule_name=rule.name,
        passed=verdict.passed,
        explanation=verdict.explanation,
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
