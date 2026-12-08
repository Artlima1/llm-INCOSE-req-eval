"""Prompt templates for rule evaluation."""

from .rules import Rule

SYSTEM_PROMPT = (
    "You are an expert in requirements engineering and the INCOSE Guide for "
    "Writing Requirements. Assess whether the given requirement complies with "
    "the given rule."
)

USER_TEMPLATE = """Rule {rule_id} - {rule_name}:
{rule_description}

Requirement:
"{requirement}"

Does the requirement comply with this rule? Give a verdict and a short explanation."""


def build_messages(rule: Rule, requirement: str) -> list[tuple[str, str]]:
    return [
        ("system", SYSTEM_PROMPT),
        (
            "human",
            USER_TEMPLATE.format(
                rule_id=rule.id,
                rule_name=rule.name,
                rule_description=rule.description,
                requirement=requirement,
            ),
        ),
    ]
