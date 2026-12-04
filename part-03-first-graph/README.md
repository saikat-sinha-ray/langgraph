# Part 3: Your First Graph in Code

In [Part 1](../part-01-why-langgraph/) and [Part 2](../part-02-nodes-and-edges/) we built the mental model. Now let's turn the customer-support assistant into a real, runnable LangGraph.

No LLM or API key needed yet. The "classifier" is simple keyword matching, so you can focus purely on how the graph works. We'll plug in a real LLM in Part 4.

📄 **Full code:** [`support_graph.py`](./support_graph.py)

---

## Setup

You need Python 3.10 or newer.

```bash
pip install -U langgraph
python support_graph.py
```

---

## The graph we're building

GitHub renders this diagram automatically:

```mermaid
graph TD
    START([START]) --> classify_ticket
    classify_ticket -. refund .-> handle_refund
    classify_ticket -. technical .-> handle_technical
    classify_ticket -. general .-> answer_general
    handle_refund -.-> escalate
    handle_refund -.-> END([END])
    handle_technical -.-> escalate
    handle_technical -.-> END
    answer_general -.-> escalate
    answer_general -.-> END
    escalate --> END
```

Solid arrows are **normal edges**. Dotted arrows are **conditional edges**.

The code has five pieces, and each one maps to a concept you already know.

---

## Step 1: Define the state

```python
import operator
from typing import Annotated, TypedDict

class SupportState(TypedDict):
    ticket: str
    category: str
    reply: str
    needs_human: bool
    actions_taken: Annotated[list[str], operator.add]
```

This is the shared clipboard from Part 1.

- The first four fields use the default reducer, **overwrite**.
- `actions_taken` is wrapped in `Annotated[..., operator.add]`. That's how you attach the **append** reducer. `operator.add` on two lists joins them, so each node's new items are added to the end.

---

## Step 2: Write the nodes

A node is a plain function. It receives the state and returns **only the fields it changes**:

```python
def classify_ticket(state: SupportState) -> dict:
    text = state["ticket"].lower()
    if "refund" in text or "money back" in text:
        category = "refund"
    elif "error" in text or "crash" in text or "not working" in text:
        category = "technical"
    else:
        category = "general"
    return {"category": category, "actions_taken": [f"classified as {category}"]}
```

Notice it doesn't touch `reply` or `needs_human`. LangGraph merges this partial update into the state for you.

The handlers follow the same pattern. Each one sets a `reply`, decides `needs_human`, and logs an action:

```python
def handle_refund(state: SupportState) -> dict:
    return {
        "reply": "We've received your refund request and a specialist will review it.",
        "needs_human": True,  # refunds always need a human to approve
        "actions_taken": ["drafted refund reply"],
    }
```

---

## Step 3: Write the routers

Routers read the state and return the **name of the next node**. They do no work and return no updates:

```python
def route_by_category(state: SupportState) -> str:
    return state["category"]

def route_after_handler(state: SupportState) -> str:
    return "escalate" if state["needs_human"] else END
```

This is the "keep routers dumb" rule from Part 2. The real decision (which category?) was made in a **node**, and the router just reads the result.

---

## Step 4: Wire up the graph

```python
from langgraph.graph import END, START, StateGraph

builder = StateGraph(SupportState)

# Nodes
builder.add_node("classify_ticket", classify_ticket)
builder.add_node("handle_refund", handle_refund)
builder.add_node("handle_technical", handle_technical)
builder.add_node("answer_general", answer_general)
builder.add_node("escalate", escalate)

# Normal edge: always start here
builder.add_edge(START, "classify_ticket")

# Conditional edge: router's return value -> node name
builder.add_conditional_edges(
    "classify_ticket",
    route_by_category,
    {
        "refund": "handle_refund",
        "technical": "handle_technical",
        "general": "answer_general",
    },
)

# After every handler: reply (END) or escalate
for handler in ["handle_refund", "handle_technical", "answer_general"]:
    builder.add_conditional_edges(handler, route_after_handler, ["escalate", END])

builder.add_edge("escalate", END)

graph = builder.compile()
```

Two things to notice:

- **`builder` vs `graph`.** You add nodes and edges to a *builder*. `compile()` checks the wiring (for example, that every edge points to a real node) and gives you a runnable `graph`.
- **The third argument of `add_conditional_edges`** lists where the router is allowed to go. As a dict, it maps router output to a node name. As a list, the router returns node names directly. Either way, it also tells LangGraph how to draw the diagram.

---

## Step 5: Run it

### `invoke`: run start to finish and get the final state

```python
result = graph.invoke({"ticket": "I want a refund for my last order"})
print(result)
```

You only pass the fields you know at the start. The rest get filled in by the nodes. Output:

```
Ticket:      I want a refund for my last order
Category:    refund
Needs human: True
Reply:       We've received your refund request and a specialist will review it.
Actions:     ['classified as refund', 'drafted refund reply', 'escalated to a human agent']
```

Look at `actions_taken`. Three different nodes each added one item, and none of them overwrote the others. That's the append reducer at work.

### `stream`: watch the graph step by step

```python
for step in graph.stream(
    {"ticket": "URGENT: the app keeps crashing"},
    stream_mode="updates",
):
    print(step)
```

```
{'classify_ticket': {'category': 'technical', 'actions_taken': ['classified as technical']}}
{'handle_technical': {'reply': 'Please try restarting...', 'needs_human': True, 'actions_taken': ['drafted technical reply']}}
{'escalate': {'actions_taken': ['escalated to a human agent']}}
```

Each line is one node running and the **partial update** it returned. This is the best way to debug a graph: you see exactly which path it took and what each node changed.

### Bonus: draw your own graph

```python
print(graph.get_graph().draw_mermaid())
```

Paste the output into [mermaid.live](https://mermaid.live) to see the diagram. It's generated from your actual wiring, so it's a good way to spot mistakes.

---

> ✏️ **Your turn:** add a fourth category, `"billing"`, for tickets mentioning "invoice" or "charge". What do you need to change? Count the places before you start editing.

<details>
<summary>Show answer</summary>

Four places:

1. **`classify_ticket`:** add a keyword check that returns `"billing"`.
2. **A new node:** write `handle_billing` and register it with `builder.add_node(...)`.
3. **The `classify_ticket` conditional edge:** add `"billing": "handle_billing"` to the mapping.
4. **The handler loop:** add `"handle_billing"` so it can also reply or escalate.

The router `route_by_category` needs **no change**, because it just returns whatever category the node wrote. That's the payoff of keeping routers dumb.

</details>

---

## What you now know

- **State** is a `TypedDict`. Use `Annotated[list, operator.add]` for append fields.
- **Nodes** are plain functions that return partial updates.
- **Routers** return the next node's name, and are wired in with `add_conditional_edges`.
- Build with **`StateGraph`**, then **`compile()`**.
- Run with **`invoke`** for the final state, or **`stream`** to watch step by step.

## Up next

**Part 4: Tools and the agent loop.** We replace keyword matching with a real LLM and give it tools to call, building the `call_llm ⇄ run_tools` loop from Part 1.

⬅️ [Back to main README](../README.md)
