"""Graph state definitions."""

from typing import Annotated, TypedDict

from pydantic import BaseModel, Field


class RuleVerdict(BaseModel):
    """Structured output the LLM fills for one rule."""

    passed: bool = Field(description="True if the requirement complies with the rule.")
    explanation: str = Field(description="Short justification of the verdict.")


class RuleResult(BaseModel):
    """Outcome of checking one INCOSE rule against a requirement."""

    rule_id: str
    rule_name: str
    passed: bool
    explanation: str


def merge_dicts(left: dict, right: dict) -> dict:
    """Reducer: lets parallel rule nodes each add their own entry to `results`."""
    return {**left, **right}


class EvalState(TypedDict, total=False):
    requirement: str
    results: Annotated[dict[str, RuleResult], merge_dicts]
    summary: dict
