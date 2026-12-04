# Part 1: Why LangGraph Exists, State & Reducers

No prior LangGraph knowledge needed. We'll go one idea at a time — concepts first, code later.

---

## Step 1: Why LangGraph exists

An AI agent is basically a loop:

1. The LLM looks at the situation and decides what to do.
2. It might call a tool (an API, a search, a script).
3. The result goes back to the LLM.
4. The LLM decides again. This repeats until it says "done."

You *could* write that as a plain `while` loop — and for a toy, it works. It gets messy fast once you need branching ("if the tool failed, retry; if the output looks wrong, ask a human"), the ability to pause and resume, or several agents handing work to each other.

LangGraph's answer: describe that loop as a **graph** instead of a tangle of `if/else`. There are only three building blocks:

| Block | What it is | Plain meaning |
|---|---|---|
| **State** | A shared dictionary | The "clipboard" every step reads from and writes to (e.g. the message history) |
| **Nodes** | Plain Python functions | One unit of work — takes the state, returns updates to it |
| **Edges** | Connections between nodes | What runs next. A **conditional edge** picks the next node based on what's in the state |

Here's the classic agent, drawn that way:

```
        ┌──────────┐
START ─►│ call_llm │
        └────┬─────┘
             │  conditional edge:
             │  "did the LLM ask for a tool?"
       ┌─────┴──────┐
      yes           no
       ▼             ▼
 ┌───────────┐      END
 │ run_tools │
 └─────┬─────┘
       │ (normal edge, loops back)
       └──────► call_llm
```

Notice the loop isn't hidden inside code — it's an explicit arrow from `run_tools` back to `call_llm`. That one idea is most of LangGraph.

### A concrete example

Take a customer-support assistant. It reads a ticket, classifies it (refund, technical, or general question), routes it to the right handler, then either replies or escalates to a human.

- **Nodes:** `classify_ticket`, `handle_refund`, `handle_technical`, `answer_general`, `escalate`
- **State:** the ticket text, the category, the draft reply, whether it needs a human
- **Conditional edges:** after `classify_ticket` (which handler?), and after each handler (reply or escalate?)

You probably already think this way about many workflows. "Check the order → if paid, ship it; if not, send a reminder" is a graph with one conditional edge. The only difference in LangGraph is that an LLM can be the thing making the decision at each branch.

> ✏️ **Your turn:** pick any workflow you know — ordering food, approving a leave request, onboarding a new user. In plain words: what would the **nodes** be, what goes in the **state**, and where's the **conditional edge**? A rough sketch is fine.

---

## Step 2: State — the clipboard every node shares

State is the most important idea in LangGraph, so let's go one level deeper.

**1. You define the state's shape up front.**
For the support assistant, it has four fields: `ticket`, `category`, `reply`, `needs_human`. Every node sees this same structure.

**2. A node returns only what it changes — not the whole state.**
`classify_ticket` returns just `{category: "refund"}`. LangGraph merges that into the shared state. Nodes stay small and don't step on each other.

**3. Each field has a merge rule, called a *reducer*.**
This is the part that trips most people up. When a node returns a value for a field, LangGraph has to decide what to do with it:

| Field type | Merge rule | Example |
|---|---|---|
| Most fields | **Overwrite** — the new value replaces the old | `category`: empty → `"refund"` |
| Lists like chat history | **Append** — new items are added to the end | `messages` grows each turn |

That's why agents keep a full conversation history: the `messages` field uses an append reducer, so every LLM reply and tool result piles up instead of replacing the last one.

```
State before:  messages = [user: "Where's my refund?"]
Node returns:  messages = [ai: "Let me check..."]

Overwrite →    messages = [ai: "Let me check..."]               ← history lost
Append    →    messages = [user: "Where's my refund?",
                           ai: "Let me check..."]               ← history kept
```

> ✏️ **Your turn:** in the support assistant, should `needs_human` use overwrite or append? What about a field called `actions_taken` that records every step the assistant performed? Answer each with a one-line reason.

<details>
<summary>Show answers</summary>

- **`needs_human` → overwrite.** It's a current yes/no decision; only the latest value matters.
- **`actions_taken` → append.** It's a running log; overwriting would erase earlier steps.

**Rule of thumb:** *the current value of something* → overwrite. *A history of things* → append.

</details>

---

## What you now know

- An agent is a loop: decide → act → observe → decide again.
- LangGraph draws that loop as a graph of **state**, **nodes**, and **edges**.
- **Conditional edges** let the graph branch based on the state.
- Nodes return **partial updates**, merged using each field's **reducer** — overwrite or append.

## Up next

**[Part 2: Nodes & edges in depth →](../part-02-nodes-and-edges/)** — normal vs. conditional edges, `START` and `END`, and how routing decisions actually get made.

⬅️ [Back to main README](../README.md)
