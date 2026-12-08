"""Registry of INCOSE rules evaluated by the graph (one node per rule)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Rule:
    id: str
    name: str
    description: str


RULES: list[Rule] = [
    Rule(
        "R1",
        "Structured Statements",
        "The requirement must conform to an agreed pattern, e.g. "
        "'When <condition>, the <entity> shall <action> <object> <constraint>'.",
    ),
    Rule(
        "R2",
        "Active Voice",
        "The requirement must be written in the active voice, with the entity "
        "responsible for the capability as the grammatical subject.",
    ),
    Rule(
        "R3",
        "Appropriate Subject-Verb",
        "The subject must be the entity at the appropriate level (system, "
        "subsystem, etc.) and the verb must describe what that entity does.",
    ),
]
