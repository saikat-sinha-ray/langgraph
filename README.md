# LangGraph from Scratch

A beginner-friendly, step-by-step tutorial for learning LangGraph: concepts first, then code.
No prior LangGraph knowledge needed.

---

## Who this is for

- Developers who have never used LangGraph
- Anyone curious about how AI agents actually work under the hood
- Basic Python knowledge helps from Part 3 onward (functions and dictionaries are enough)

## Tutorial contents

| Part | Topic | What you'll learn | Status |
|---|---|---|---|
| [Part 1](./part-01-why-langgraph/) | Why LangGraph exists, State & reducers | The agent loop, state/nodes/edges, overwrite vs. append | ✅ Available |
| [Part 2](./part-02-nodes-and-edges/) | Nodes & edges in depth | `START`/`END`, routers, loops, parallel branches | ✅ Available |
| [Part 3](./part-03-hello-graph/) | Hello, Graph! | Your first graph: one node, then two. Runnable, no API key | ✅ Available |
| [Part 4](./part-04-state-and-nodes/) | State and nodes in code | Several fields, reducers in code, the support assistant's nodes | ✅ Available |
| [Part 5](./part-05-build-and-run/) | Build and run the support graph | Routers, conditional edges, `compile`, `invoke` | ✅ Available |
| [Part 6](./part-06-watch-your-graph/) | Watch your graph run | `stream` step by step, draw your graph | ✅ Available |
| Part 7 | Tools and the agent loop | Real LLM + tool calling | 🚧 Coming soon |
| Part 8 | Memory & checkpointing | Pause, resume, human-in-the-loop | 🚧 Coming soon |
| Part 9 | Multi-agent graphs | Agents handing work to each other | 🚧 Coming soon |

## Key concepts at a glance

| Concept | One-line explanation |
|---|---|
| **Agent loop** | The LLM decides, acts with a tool, sees the result, and decides again |
| **Graph** | The agent loop drawn as explicit boxes and arrows instead of hidden `if/else` logic |
| **State** | A shared dictionary every node reads from and writes to |
| **Node** | A plain Python function: one unit of work |
| **Edge** | Defines what runs next |
| **Conditional edge** | Picks the next node based on what's in the state |
| **Router** | The function behind a conditional edge: reads state, returns the next node's name |
| **Reducer** | The merge rule for a state field: **overwrite** (current value) or **append** (history) |

## Running example

The whole series uses one example: a **customer-support assistant** that reads a ticket, classifies it (refund, technical, or general), routes it to the right handler, and then either replies or escalates to a human.

```mermaid
graph LR
    START([START]) --> classify_ticket
    classify_ticket -.-> handle_refund
    classify_ticket -.-> handle_technical
    classify_ticket -.-> answer_general
    handle_refund -.-> escalate
    handle_technical -.-> escalate
    answer_general -.-> escalate
    handle_refund -.-> END([END])
    handle_technical -.-> END
    answer_general -.-> END
    escalate --> END
```

## How to use this tutorial

1. Read the parts in order. Each one builds on the previous.
2. Try each ✏️ exercise before opening the answers.
3. From Part 3 onward, run the code yourself (start with the tiny graph in Part 3):

```bash
pip install -U langgraph      # requires Python 3.10+
cd part-03-hello-graph
python hello_graph_1.py
```

---

## Contributing

Found a mistake or have a suggestion? Open an issue or a pull request.

## License

MIT
