"""
Part 3: State and nodes in code.

Nodes are plain Python functions, so we can call them directly,
no graph needed yet. We'll wire them into a graph in Part 4.

Run:
    pip install -U langgraph
    python nodes_demo.py
"""

import operator
from typing import Annotated, TypedDict


# ---------------------------------------------------------------------------
# State: the shared clipboard
# ---------------------------------------------------------------------------
class SupportState(TypedDict):
    ticket: str                                        # overwrite (default)
    category: str                                      # overwrite (default)
    reply: str                                         # overwrite (default)
    needs_human: bool                                  # overwrite (default)
    actions_taken: Annotated[list[str], operator.add]  # append


# ---------------------------------------------------------------------------
# Nodes: read the state, return ONLY what changed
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


if __name__ == "__main__":
    # Call the nodes like normal functions
    state = {"ticket": "I want a refund for my last order"}

    update = classify_ticket(state)
    print("classify_ticket returned:", update)

    update = handle_refund(state)
    print("handle_refund returned:  ", update)

    # How the append reducer combines two updates
    print("\nappend reducer:", operator.add(["classified as refund"], ["drafted refund reply"]))
