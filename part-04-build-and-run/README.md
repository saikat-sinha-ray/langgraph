# Part 4: Build and Run Your First Graph

In [Part 3](../part-03-state-and-nodes/) we wrote the state and the nodes. Now we connect them into a graph and run it.

📄 **Full code:** [`support_graph.py`](./support_graph.py)

---

## The graph we're building

GitHub draws this diagram for you:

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

---

## Step 1: Write the routers

A router reads the state and returns the **name of the next node**. It does no work and returns no updates:

```python
def route_by_category(state: SupportState) -> str:
    return state["category"]

def route_after_handler(state: SupportState) -> str:
    return "escalate" if state["needs_human"] else END
```

This is the "keep routers dumb" rule from Part 2. The real decision was already made by a node, and the router just reads it.

---

## Step 2: Create a builder and add nodes

```python
from langgraph.graph import END, START, StateGraph

builder = StateGraph(SupportState)

builder.add_node("classify_ticket", classify_ticket)
builder.add_node("handle_refund", handle_refund)
builder.add_node("handle_technical", handle_technical)
builder.add_node("answer_general", answer_general)
builder.add_node("escalate", escalate)
```

`StateGraph(SupportState)` tells LangGraph what the state looks like. Each `add_node` gives a function a name in the graph.

---

## Step 3: Add the edges

```python
# Normal edge: always start here
builder.add_edge(START, "classify_ticket")

# Conditional edge: router's answer → next node
builder.add_conditional_edges(
    "classify_ticket",
    route_by_category,
    {
        "refund": "handle_refund",
        "technical": "handle_technical",
        "general": "answer_general",
    },
)

# After each handler: finish or escalate
for handler in ["handle_refund", "handle_technical", "answer_general"]:
    builder.add_conditional_edges(handler, route_after_handler, ["escalate", END])

builder.add_edge("escalate", END)
```

`add_conditional_edges` takes three things:

1. **The node it starts from**
2. **The router function**
3. **Where the router is allowed to go.** Use a dict to map the router's answer to a node name, or a list if the router already returns node names.

---

## Step 4: Compile and run

```python
graph = builder.compile()

result = graph.invoke({"ticket": "I want a refund for my last order"})
print(result)
```

- **`compile()`** checks your wiring (for example, that every edge points to a real node) and gives you a runnable graph.
- **`invoke()`** runs the graph from `START` to `END` and returns the final state.

You only pass the fields you know at the start. The nodes fill in the rest.

```bash
python support_graph.py
```

```
Ticket:      I want a refund for my last order
Category:    refund
Needs human: True
Reply:       We've received your refund request and a specialist will review it.
Actions:     ['classified as refund', 'drafted refund reply', 'escalated to a human agent']
```

Look at `actions_taken`: three different nodes each added one item, and none of them erased the others. That's the append reducer from Part 1 at work.

---

> ✏️ **Your turn:** run `graph.invoke({"ticket": "Can I get my money back?"})`. Before you run it, predict which nodes will run and what `actions_taken` will contain.

<details>
<summary>Show answer</summary>

"money back" matches the refund keywords, so the path is `classify_ticket → handle_refund → escalate`. Refunds always set `needs_human` to `True`.

```
['classified as refund', 'drafted refund reply', 'escalated to a human agent']
```

</details>

---

## What you now know

- **Routers** return the next node's name.
- Build with **`StateGraph`**, `add_node`, `add_edge`, and `add_conditional_edges`.
- **`compile()`** turns the builder into a runnable graph.
- **`invoke()`** runs it and returns the final state.

## Up next

**[Part 5: Watch Your Graph Run →](../part-05-watch-your-graph/)** See each step as it happens, and draw your graph automatically.

⬅️ [Back to main README](../README.md)
