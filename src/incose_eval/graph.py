"""Graph construction and invocation."""

from langgraph.graph import END, START, StateGraph

from .nodes import aggregate, make_rule_node
from .prompts import DEFAULT_STRATEGY, PromptStrategy
from .rules import SINGLE_REQUIREMENT_RULES, Rule
from .state import EvalState

AGGREGATE = "aggregate"


def build_graph(
    rules: list[Rule] = SINGLE_REQUIREMENT_RULES,
    strategy: PromptStrategy | str = DEFAULT_STRATEGY,
    num_examples: int = 4,
):
    """START -> every rule node (in parallel) -> aggregate -> END."""
    builder = StateGraph(EvalState)
    builder.add_node(AGGREGATE, aggregate)
    for rule in rules:
        builder.add_node(
            rule.id,
            make_rule_node(rule, strategy=strategy, num_examples=num_examples),
        )
        builder.add_edge(START, rule.id)
        builder.add_edge(rule.id, AGGREGATE)
    builder.add_edge(AGGREGATE, END)
    return builder.compile()


def evaluate_requirement(
    requirement: str,
    graph=None,
    strategy: PromptStrategy | str = DEFAULT_STRATEGY,
    num_examples: int = 4,
    max_concurrency: int = 5,
) -> EvalState:
    graph = graph or build_graph(strategy=strategy, num_examples=num_examples)
    return graph.invoke(
        {"requirement": requirement, "results": {}, "errors": {}},
        config={"max_concurrency": max_concurrency},
    )