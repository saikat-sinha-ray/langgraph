# Part 5: Watch Your Graph Run

In [Part 4](../part-04-build-and-run/), `invoke()` gave us only the final result. In this part you'll see **each step as it happens**, which is the easiest way to understand and debug a graph.

📄 **Code for this part:** [`watch_graph.py`](./watch_graph.py). It uses the same graph from Part 4, which is copied here as `support_graph.py`.

---

## Step 1: `stream` instead of `invoke`

```python
for step in graph.stream(
    {"ticket": "URGENT: the app keeps crashing"},
    stream_mode="updates",
):
    print(step)
```

```bash
python watch_graph.py
```

```
{'classify_ticket': {'category': 'technical', 'actions_taken': ['classified as technical']}}
{'handle_technical': {'reply': 'Please try restarting...', 'needs_human': True, 'actions_taken': ['drafted technical reply']}}
{'escalate': {'actions_taken': ['escalated to a human agent']}}
```

Each line is **one node running**. It shows the node's name and the **partial update** it returned.

From these three lines you can read the whole story:

1. `classify_ticket` decided it's a technical issue.
2. `handle_technical` saw the word "URGENT" and set `needs_human` to `True`.
3. The router read that and sent the run to `escalate`.

| | `invoke()` | `stream()` |
|---|---|---|
| What you get | The final state only | Every step, one at a time |
| Best for | Getting the answer | Learning and debugging |

---

## Step 2: Draw your graph automatically

```python
print(graph.get_graph().draw_mermaid())
```

This prints a [Mermaid](https://mermaid.js.org/) diagram of your graph. Paste it into [mermaid.live](https://mermaid.live) to see the picture.

The drawing is generated from your **actual wiring**, not from what you meant to write. If an arrow is missing or goes to the wrong place, you'll spot it right away.

---

> ✏️ **Your turn:** add a fourth category, `"billing"`, for tickets that mention "invoice" or "charge". Count how many places in `support_graph.py` need to change before you start. Then stream a billing ticket to check it takes the right path.

<details>
<summary>Show answer</summary>

Four places:

1. **`classify_ticket`:** add a keyword check that returns `"billing"`.
2. **A new node:** write `handle_billing` and register it with `builder.add_node(...)`.
3. **The `classify_ticket` conditional edge:** add `"billing": "handle_billing"` to the mapping.
4. **The handler loop:** add `"handle_billing"` so it can also finish or escalate.

The router `route_by_category` needs **no change**, because it just returns whatever category the node wrote. That's the payoff of keeping routers dumb.

</details>

---

## What you now know

- **`stream(..., stream_mode="updates")`** shows each node and the update it returned.
- Use `invoke` to get the answer, and `stream` to see how the graph got there.
- **`draw_mermaid()`** draws your graph from the real wiring.

## Up next

**Part 6: Tools and the agent loop.** We replace keyword matching with a real LLM and give it tools to call.

⬅️ [Back to main README](../README.md)
