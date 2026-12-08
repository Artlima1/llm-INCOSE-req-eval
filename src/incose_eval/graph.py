"""Graph construction and invocation."""

from langgraph.graph import END, START, StateGraph

from .nodes import aggregate, make_rule_node
from .rules import RULES, Rule
from .state import EvalState

AGGREGATE = "aggregate"


def build_graph(rules: list[Rule] = RULES):
    """START -> every rule node (in parallel) -> aggregate -> END."""
    builder = StateGraph(EvalState)
    builder.add_node(AGGREGATE, aggregate)
    for rule in rules:
        builder.add_node(rule.id, make_rule_node(rule))
        builder.add_edge(START, rule.id)
        builder.add_edge(rule.id, AGGREGATE)
    builder.add_edge(AGGREGATE, END)
    return builder.compile()


def evaluate_requirement(requirement: str, graph=None) -> EvalState:
    graph = graph or build_graph()
    return graph.invoke({"requirement": requirement, "results": {}})
