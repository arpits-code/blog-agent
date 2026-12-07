import operator
from typing import TypedDict, List, Annotated
from langgraph.graph import StateGraph, START, END


class WithAdd(TypedDict):
    sections: Annotated[List[tuple[int, str]], operator.add]


class WithoutAdd(TypedDict):
    sections: List[tuple[int, str]]


def build(state_type):
    def node_one(state):
        return {"sections": [(2, "second section")]}

    def node_two(state):
        return {"sections": [(1, "first section")]}

    g = StateGraph(state_type)
    g.add_node("node_one", node_one)
    g.add_node("node_two", node_two)
    g.add_edge(START, "node_one")
    g.add_edge("node_one", "node_two")
    g.add_edge("node_two", END)
    return g.compile()


print("With operator.add:   ", build(WithAdd).invoke({"sections": []}))
print("Without operator.add:", build(WithoutAdd).invoke({"sections": []}))