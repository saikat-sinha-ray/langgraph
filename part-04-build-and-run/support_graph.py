"""
Part 4: Build and run your first LangGraph, a customer-support assistant.

No LLM or API key needed: the "classifier" is simple keyword matching.

Run:
    pip install -U langgraph
    python support_graph.py
"""

import operator
from typing import Annotated, TypedDict

from langgraph.graph import END, START, StateGraph


# ---------------------------------------------------------------------------
# State (from Part 3)
# ---------------------------------------------------------------------------
class SupportState(TypedDict):
    ticket: str                                        # overwrite (default)
    category: str                                      # overwrite (default)
    reply: str                                         # overwrite (default)
    needs_human: bool                                  # overwrite (default)
    actions_taken: Annotated[list[str], operator.add]  # append


# ---------------------------------------------------------------------------
# Nodes (from Part 3): read state, return ONLY what changed
# ---------------------------------------------------------------------------
def classify_ticket(state: SupportState) -> dict:
    text = state["ticket"].lower()
    if "refund" in text or "money back" in text:
        category = "refund"
    elif "error" in text or "crash" in text or "not working" in text:
        category = "technical"
    else:
        category = "general"
    return {"category": category, "actions_taken": [f"classified as {category}"]}


def handle_refund(state: SupportState) -> dict:
    return {
        "reply": "We've received your refund request and a specialist will review it.",
        "needs_human": True,  # refunds always need a human to approve
        "actions_taken": ["drafted refund reply"],
    }


def handle_technical(state: SupportState) -> dict:
    urgent = "urgent" in state["ticket"].lower()
    return {
        "reply": "Please try restarting the app and updating to the latest version.",
        "needs_human": urgent,
        "actions_taken": ["drafted technical reply"],
    }


def answer_general(state: SupportState) -> dict:
    return {
        "reply": "Thanks for reaching out! You can find more details in our help center.",
        "needs_human": False,
        "actions_taken": ["drafted general reply"],
    }


def escalate(state: SupportState) -> dict:
    return {"actions_taken": ["escalated to a human agent"]}


# ---------------------------------------------------------------------------
# Routers: read state, return the NEXT node's name. No work, no updates.
# ---------------------------------------------------------------------------
def route_by_category(state: SupportState) -> str:
    return state["category"]  # "refund" | "technical" | "general"


def route_after_handler(state: SupportState) -> str:
    return "escalate" if state["needs_human"] else END


# ---------------------------------------------------------------------------
# Build the graph
# ---------------------------------------------------------------------------
builder = StateGraph(SupportState)

builder.add_node("classify_ticket", classify_ticket)
builder.add_node("handle_refund", handle_refund)
builder.add_node("handle_technical", handle_technical)
builder.add_node("answer_general", answer_general)
builder.add_node("escalate", escalate)

builder.add_edge(START, "classify_ticket")

builder.add_conditional_edges(
    "classify_ticket",
    route_by_category,
    {
        "refund": "handle_refund",
        "technical": "handle_technical",
        "general": "answer_general",
    },
)

for handler in ["handle_refund", "handle_technical", "answer_general"]:
    builder.add_conditional_edges(handler, route_after_handler, ["escalate", END])

builder.add_edge("escalate", END)

graph = builder.compile()


# ---------------------------------------------------------------------------
# Run it
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    tickets = [
        "I want a refund for my last order",
        "The app shows an error on login",
        "URGENT: the app keeps crashing",
        "What are your opening hours?",
    ]

    for ticket in tickets:
        result = graph.invoke({"ticket": ticket})
        print(f"\nTicket:      {ticket}")
        print(f"Category:    {result['category']}")
        print(f"Needs human: {result['needs_human']}")
        print(f"Reply:       {result['reply']}")
        print(f"Actions:     {result['actions_taken']}")
