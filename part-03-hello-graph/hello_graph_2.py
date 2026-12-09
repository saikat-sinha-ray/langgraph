"""
Part 3, Example 2: two nodes in a row.

Run:
    pip install -U langgraph
    python hello_graph_2.py
"""

from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class State(TypedDict):
    message: str


def say_hello(state: State) -> dict:
    return {"message": "Hello, " + state["message"] + "!"}


def shout(state: State) -> dict:
    return {"message": state["message"].upper()}


builder = StateGraph(State)
builder.add_node("say_hello", say_hello)
builder.add_node("shout", shout)
builder.add_edge(START, "say_hello")
builder.add_edge("say_hello", "shout")
builder.add_edge("shout", END)
graph = builder.compile()

result = graph.invoke({"message": "World"})
print(result)
