# Part 2: Nodes & Edges in Depth

In [Part 1](../part-01-why-langgraph/) we met the three building blocks — state, nodes, and edges. Now let's look closely at how a graph decides *what runs next*.

---

## Step 1: `START` and `END`

Every graph has two special markers:

- **`START`** — where the run begins
- **`END`** — where the run stops

They aren't nodes — they do no work. A graph must connect `START` to some node, and at least one path must reach `END`.

---

## Step 2: Normal edges — "always go here next"

```
handle_refund ──► END
```

Every time `handle_refund` finishes, the run ends. No decision involved.

---

## Step 3: Conditional edges — "look at the state, then choose"

A conditional edge needs a small helper called a **router**. It reads the state and returns the name of the next node:

```
after classify_ticket, look at state.category:
   "refund"      → handle_refund
   "technical"   → handle_technical
   anything else → answer_general
```

Nodes and routers have different jobs:

| | Node | Router |
|---|---|---|
| Job | Does work (call an LLM, run a tool) | Picks what runs next |
| Reads state? | Yes | Yes |
| Changes state? | **Yes** — returns updates | **No** — only returns a destination |

> ⚠️ **Common beginner mistake:** putting real work inside the router.
> Keep routers dumb — read a field, return a name. If a decision needs an LLM, do it in a **node** that writes the answer into state, then let the router read that field.

---

## Step 4: Loops are just edges pointing backward

The agent loop from Part 1 — `run_tools → call_llm` — is an ordinary edge that happens to point backward:

```
        ┌──────────┐
START ─►│ call_llm │◄──────────┐
        └────┬─────┘           │
             │ tool needed?    │
       ┌─────┴──────┐          │
      yes           no         │
       ▼             ▼         │
 ┌───────────┐      END        │
 │ run_tools │─────────────────┘
 └───────────┘
```

Two things to remember:

- **Every loop needs an exit** — a conditional edge that can reach `END`.
- **LangGraph enforces a maximum number of steps per run**, so a runaway loop fails with an error instead of running forever.

---

## Step 5: Parallel branches

If a node has **two outgoing normal edges**, both targets run **in parallel**:

```
              ┌──► check_order_history ──┐
classify ─────┤                          ├──► draft_reply
              └──► check_account_status ─┘
```

This is where Part 1's **reducers** matter again. If both parallel nodes write to the same field, LangGraph needs a merge rule for it. Without a reducer, it can't know which value should win — and it raises an error.

> ✏️ **Your turn:** suppose both checks write their findings to a field called `notes`. Which reducer should `notes` use — overwrite or append? What would go wrong with the other one?

<details>
<summary>Show answer</summary>

**`notes` → append.** Both checks produce findings, and you want to keep both.

With **overwrite**, the two parallel nodes would fight over the same field — one result would replace the other, so information is lost. That's exactly why LangGraph refuses parallel writes to a field without a reducer: it won't silently pick a winner for you.

</details>

---

## What you now know

- **`START`** and **`END`** mark where a run begins and stops.
- A **normal edge** always goes to the same next node.
- A **conditional edge** uses a **router** that reads state and returns the next node's name — routers decide, nodes do the work.
- **Loops** are edges pointing backward, and every loop needs an exit to `END`.
- Two outgoing normal edges run nodes **in parallel** — and shared fields then need an **append**-style reducer.

## Up next

**[Part 3: State and Nodes in Code →](../part-03-state-and-nodes/)** — writing the support assistant's state and nodes in Python.

⬅️ [Back to main README](../README.md)
