# Part 4: State and Nodes in Code

In [Part 3](../part-03-hello-graph/) our state had a single field. Real graphs need more. This part covers a bigger **state** (several fields, plus one that appends) and the **nodes** that use it, for the customer-support assistant. We'll connect them into a graph in Part 5.

📄 **Code for this part:** [`nodes_demo.py`](./nodes_demo.py)

---

## Setup

You need Python 3.10 or newer.

```bash
pip install -U langgraph
```

---

## Step 1: The state is a `TypedDict`

Remember the shared clipboard from Part 1? In code, it looks like this:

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

A `TypedDict` is just a dictionary with named fields. It describes the shape of the state.

- The first four fields use the default reducer: **overwrite**.
- `actions_taken` is wrapped in `Annotated[..., operator.add]`. That's how you attach the **append** reducer.

Why `operator.add`? Adding two lists in Python joins them:

```python
["classified as refund"] + ["drafted refund reply"]
# → ['classified as refund', 'drafted refund reply']
```

So each node's new items get added to the end instead of replacing the list.

---

## Step 2: A node is a plain function

A node takes the state and returns **only the fields it changes**:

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

It doesn't touch `reply` or `needs_human`. It only returns what it decided.

For now the "classifier" is simple keyword matching, so you don't need an LLM or API key. We'll swap in a real LLM later in the series.

---

## Step 3: Try it — nodes work without a graph

Because nodes are plain functions, you can call them directly. This is also a handy way to test them.

```bash
python nodes_demo.py
```

```
classify_ticket returned: {'category': 'refund', 'actions_taken': ['classified as refund']}
handle_refund returned:   {'reply': "We've received your refund request...", 'needs_human': True, 'actions_taken': ['drafted refund reply']}

append reducer: ['classified as refund', 'drafted refund reply']
```

Each node returned a small piece. Merging those pieces into the state is the graph's job, which is coming in Part 5.

---

> ✏️ **Your turn:** write a `handle_technical` node. It should set a reply, set `needs_human` to `True` only if the ticket contains the word "urgent", and add `"drafted technical reply"` to `actions_taken`.

<details>
<summary>Show answer</summary>

```python
def handle_technical(state: SupportState) -> dict:
    urgent = "urgent" in state["ticket"].lower()
    return {
        "reply": "Please try restarting the app and updating to the latest version.",
        "needs_human": urgent,
        "actions_taken": ["drafted technical reply"],
    }
```

</details>

---

## What you now know

- The state is a **`TypedDict`**. Use `Annotated[list, operator.add]` for fields that should append.
- A node is a **plain function** that returns only what it changes.
- You can **test nodes on their own** by calling them directly.

## Up next

**[Part 5: Build and Run Your First Graph →](../part-05-build-and-run/)** Connect the nodes with edges and run the whole thing.

⬅️ [Back to main README](../README.md)
