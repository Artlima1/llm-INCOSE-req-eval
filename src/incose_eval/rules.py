"""Registry of INCOSE rules evaluated by the graph (one node per rule)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Rule:
    id: str
    name: str
    description: str


RULES: list[Rule] = [
    Rule("R1", "Structured Statements", "TODO: rule description"),
    Rule("R2", "Active Voice", "TODO: rule description"),
    Rule("R3", "Appropriate Subject-Verb", "TODO: rule description"),
]
