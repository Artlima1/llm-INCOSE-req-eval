"""Graph state definitions."""

from typing import Annotated, TypedDict

from pydantic import BaseModel, Field


class RuleVerdict(BaseModel):
    """Structured output the LLM fills for one rule.

    `explanation` is declared before `passed` so the model reasons before
    committing to the boolean verdict during structured generation.
    """

    explanation: str = Field(
        description="Concise reasoning and justification for the verdict."
    )
    passed: bool = Field(
        description="True if the requirement complies with the rule, False if it violates it."
    )


class RuleResult(BaseModel):
    """Outcome of checking one INCOSE rule against a requirement."""

    rule_id: str
    rule_name: str
    passed: bool
    explanation: str


def merge_dicts(left: dict, right: dict) -> dict:
    """Reducer: lets parallel rule nodes each add their own entry."""
    return {**left, **right}


class EvalState(TypedDict, total=False):
    requirement: str
    results: Annotated[dict[str, RuleResult], merge_dicts]
    errors: Annotated[dict[str, str], merge_dicts]
    summary: dict