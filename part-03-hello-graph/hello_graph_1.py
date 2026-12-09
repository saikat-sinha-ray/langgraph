"""
Part 3, Example 1: the smallest possible LangGraph. One node.

Run:
    pip install -U langgraph
    python hello_graph_1.py
"""

from typing import TypedDict

from langgraph.graph import END, START, StateGraph


# 1. The state: a notebook with one page called "message"
class State(TypedDict):
    message: str


# 2. A node: a normal function that reads the notebook and returns a change
def say_hello(state: State) -> dict:
    return {"message": "Hello, " + state["message"] + "!"}


# 3. Build the graph: START -> say_hello -> END
builder = StateGraph(State)
builder.add_node("say_hello", say_hello)
builder.add_edge(START, "say_hello")
builder.add_edge("say_hello", END)
graph = builder.compile()

# 4. Run it
result = graph.invoke({"message": "World"})
print(result)
