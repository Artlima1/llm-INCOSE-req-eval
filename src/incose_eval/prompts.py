"""Prompt templates and strategy-based message builders for INCOSE rule evaluation."""

from enum import Enum

from .rules import Rule, RuleExample


class PromptStrategy(str, Enum):
    """Supported prompting strategies for controlled ablation comparisons."""

    ZERO_SHOT = "zero_shot"  # Base prompt only (rule description + requirement)
    ROLE = "role"            # + expert system persona
    NOTES = "notes"          # + rule-specific guidance notes
    FEW_SHOT = "few_shot"    # + balanced PASS/FAIL examples
    COT = "cot"              # + step-by-step reasoning instruction
    FULL = "full"            # All enhancements combined


DEFAULT_STRATEGY = PromptStrategy.ROLE

ROLE_SYSTEM_PROMPT = (
    "You are a senior systems and requirements engineer with deep expertise "
    "in the INCOSE Guide to Writing Requirements. Your task is to "
    "rigorously and objectively assess whether a given natural-language "
    "requirement complies with a specific INCOSE rule. Evaluate strictly "
    "against the specified rule only, ignoring violations of other rules."
)

# Included in all strategies so appended glossary blocks in dataset entries
# are not misclassified as extra sentences or rule violations (e.g. R18).
GLOSSARY_NOTE = (
    "Note: If the requirement text is followed by a '---' separator and a "
    "'Where the following terms are defined as follows:' section, treat that "
    "section as supporting glossary definitions, not as part of the "
    "requirement sentence itself."
)

BASE_USER_TEMPLATE = """Evaluate whether the following requirement complies with the INCOSE rule below.
Focus strictly on this single rule.
{glossary_note}

Rule {rule_id} - {rule_name}:
{rule_description}{notes_block}{examples_block}

Requirement:
\"\"\"
{requirement}
\"\"\"

{closing_instruction}"""

DEFAULT_CLOSING = (
    "Does the requirement comply with this rule? "
    "Provide a short justification in `explanation`, then return `passed=True` "
    "if it complies or `passed=False` if it violates the rule."
)

COT_CLOSING = (
    "Think step by step before deciding:\n"
    "1. Identify the exact words, clauses, or structures in the requirement "
    "relevant to this rule.\n"
    "2. Check whether they satisfy the rule or trigger any violation or "
    "exception.\n"
    "3. Write this concise step-by-step analysis in `explanation` first, "
    "then set `passed=True` if compliant or `passed=False` if violated."
)


def _select_balanced_examples(
    examples: tuple[RuleExample, ...], max_examples: int
) -> list[RuleExample]:
    """Pick up to `max_examples` alternating PASS and FAIL examples."""
    if max_examples <= 0 or not examples:
        return []

    passed = [e for e in examples if e.passed]
    failed = [e for e in examples if not e.passed]

    selected: list[RuleExample] = []
    for i in range(max(len(passed), len(failed))):
        if i < len(passed) and len(selected) < max_examples:
            selected.append(passed[i])
        if i < len(failed) and len(selected) < max_examples:
            selected.append(failed[i])
    return selected


def _format_examples(examples: list[RuleExample]) -> str:
    """Render selected few-shot examples into a formatted prompt section."""
    if not examples:
        return ""

    blocks = ["\n\nExamples:"]
    for idx, ex in enumerate(examples, 1):
        verdict = "PASS (compliant)" if ex.passed else "FAIL (violation)"
        blocks.append(
            f"Example {idx}:\n"
            f'Requirement: "{ex.requirement}"\n'
            f"Verdict: {verdict}\n"
            f"Explanation: {ex.explanation}"
        )
    return "\n\n".join(blocks)


def build_messages(
    rule: Rule,
    requirement: str,
    strategy: PromptStrategy | str = DEFAULT_STRATEGY,
    num_examples: int = 4,
) -> list[tuple[str, str]]:
    """Build LangChain `(role, content)` chat messages for evaluating `requirement` against `rule`.

    Accepts a `PromptStrategy` or its string value. `num_examples` only takes effect
    for strategies that include few-shot examples (`FEW_SHOT` and `FULL`).
    """
    strat = PromptStrategy(strategy)

    # Enable individual prompt components according to the chosen ablation strategy.
    use_role = strat in {PromptStrategy.ROLE, PromptStrategy.FULL}
    use_notes = strat in {PromptStrategy.NOTES, PromptStrategy.FULL}
    use_examples = strat in {PromptStrategy.FEW_SHOT, PromptStrategy.FULL}
    use_cot = strat in {PromptStrategy.COT, PromptStrategy.FULL}

    notes_block = f"\nAdditional guidance: {rule.notes}" if (use_notes and rule.notes) else ""
    examples_block = (
        _format_examples(_select_balanced_examples(rule.examples, num_examples))
        if use_examples
        else ""
    )
    closing = COT_CLOSING if use_cot else DEFAULT_CLOSING

    user_content = BASE_USER_TEMPLATE.format(
        glossary_note=GLOSSARY_NOTE,
        rule_id=rule.id,
        rule_name=rule.name,
        rule_description=rule.description,
        notes_block=notes_block,
        examples_block=examples_block,
        requirement=requirement,
        closing_instruction=closing,
    )

    messages: list[tuple[str, str]] = []
    if use_role:
        messages.append(("system", ROLE_SYSTEM_PROMPT))
    messages.append(("human", user_content))
    return messages