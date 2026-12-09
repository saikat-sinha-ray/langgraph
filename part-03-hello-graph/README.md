# Part 3: Hello, Graph!

Time to write your first LangGraph. We'll start with the **smallest graph possible**: one step, one piece of data. Nothing else.

📄 **Code for this part:** [`hello_graph_1.py`](./hello_graph_1.py) and [`hello_graph_2.py`](./hello_graph_2.py)

---

## The idea in plain words

A LangGraph is a **to-do list of Python functions** that run in a fixed order, sharing one **notebook**.

- Each **function** is a step (a *node*).
- The **notebook** is the *state*. Each step reads it and writes a change into it.
- The **arrows** say which step runs next (the *edges*).

That's all. In this part we make a graph that takes a name and says hello.

```mermaid
graph LR
    START([START]) --> say_hello --> END([END])
```

---

## Step 1: Install

You need Python 3.10 or newer.

```bash
pip install -U langgraph
```

---

## Step 2: Your first graph

Save this as `hello_graph_1.py`:

```python
from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class State(TypedDict):
    message: str


def say_hello(state: State) -> dict:
    return {"message": "Hello, " + state["message"] + "!"}


builder = StateGraph(State)
builder.add_node("say_hello", say_hello)
builder.add_edge(START, "say_hello")
builder.add_edge("say_hello", END)
graph = builder.compile()

result = graph.invoke({"message": "World"})
print(result)
```

Run it:

```bash
python hello_graph_1.py
```

```
{'message': 'Hello, World!'}
```

You just ran a LangGraph. Now let's see what every part did.

---

## Step 3: What each part does

### The state: the notebook

```python
class State(TypedDict):
    message: str
```

This says: "our notebook has **one page**, called `message`, and it holds text."

`TypedDict` is just Python's way of writing a dictionary where you list the keys up front. You can read this as `{"message": "some text"}`.

### The node: one step

```python
def say_hello(state: State) -> dict:
    return {"message": "Hello, " + state["message"] + "!"}
```

This is a normal Python function.

- **It receives the notebook** (`state`). `state["message"]` reads the `message` page.
- **It returns the change** as a dictionary. Here it says "write this new text on the `message` page."

There's nothing special about it. Nodes are just functions.

### The builder: drawing the graph

```python
builder = StateGraph(State)
builder.add_node("say_hello", say_hello)
builder.add_edge(START, "say_hello")
builder.add_edge("say_hello", END)
```

| Line | What it does |
|---|---|
| `StateGraph(State)` | Starts a new graph and tells it what the notebook looks like |
| `add_node("say_hello", say_hello)` | Gives the function a **name** in the graph (`"say_hello"`) |
| `add_edge(START, "say_hello")` | Draws an arrow: when the graph starts, go to `say_hello` |
| `add_edge("say_hello", END)` | Draws an arrow: after `say_hello`, stop |

`START` and `END` are the two special markers from Part 2.

### Compile and run

```python
graph = builder.compile()
result = graph.invoke({"message": "World"})
```

- **`compile()`** checks your drawing (for example, that every arrow points to a real step) and gives you something you can run.
- **`invoke(...)`** runs the graph. You hand it the starting notebook, `{"message": "World"}`, and it hands back the final notebook.

Here is the whole run:

```
Notebook at start:        {"message": "World"}
   say_hello runs  →  writes "Hello, World!"
Notebook at the end:      {"message": "Hello, World!"}
```

---

## Step 4: Add a second node

Now let's put two steps in a row. Save this as `hello_graph_2.py`:

```python
def say_hello(state: State) -> dict:
    return {"message": "Hello, " + state["message"] + "!"}


def shout(state: State) -> dict:
    return {"message": state["message"].upper()}


builder = StateGraph(State)
builder.add_node("say_hello", say_hello)
builder.add_node("shout", shout)
builder.add_edge(START, "say_hello")
builder.add_edge("say_hello", "shout")
builder.add_edge("shout", END)
graph = builder.compile()

print(graph.invoke({"message": "World"}))
```

```mermaid
graph LR
    START([START]) --> say_hello --> shout --> END([END])
```

```
{'message': 'HELLO, WORLD!'}
```

Follow the notebook through the two steps:

```
Start:                 "World"
after say_hello:       "Hello, World!"
after shout:           "HELLO, WORLD!"
```

Notice that **`shout` read what `say_hello` wrote**. That's how steps talk to each other: through the notebook. They never call each other directly.

> The full code for this step is in [`hello_graph_2.py`](./hello_graph_2.py).

---

> ✏️ **Your turn:** add a third node called `add_excited` that puts `" Have a great day!"` at the end of the message. Put it **after** `shout`. What will the final message be? Predict first, then run it.

<details>
<summary>Show answer</summary>

```python
def add_excited(state: State) -> dict:
    return {"message": state["message"] + " Have a great day!"}

builder.add_node("add_excited", add_excited)
builder.add_edge("shout", "add_excited")   # was: shout -> END
builder.add_edge("add_excited", END)
```

Remove the old `add_edge("shout", END)` line, otherwise `shout` would have two arrows.

Final message: `HELLO, WORLD! Have a great day!`

Because `add_excited` runs after `shout`, the added text is **not** shouted. Order matters.

</details>

---

## What you now know

- A graph is **functions (nodes) + a shared notebook (state) + arrows (edges)**.
- A node reads the state and **returns the change** as a dictionary.
- Build with `StateGraph`, `add_node` and `add_edge`.
- **`compile()`** makes it runnable, and **`invoke()`** runs it.
- Steps pass information to each other **through the state**.

## Up next

**[Part 4: State and Nodes in Code →](../part-04-state-and-nodes/)** Our state had one field. Next, we'll give it several fields and learn how updates are merged.

⬅️ [Back to main README](../README.md)
