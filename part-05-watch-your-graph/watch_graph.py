"""
Part 5: Watch your graph run, step by step, and draw it.

Uses the same graph as Part 4 (copied into this folder as support_graph.py).

Run:
    pip install -U langgraph
    python watch_graph.py
"""

from support_graph import graph

# 1. Stream: see each node's update as it happens
print("--- Streaming one run, node by node ---")
for step in graph.stream(
    {"ticket": "URGENT: the app keeps crashing"},
    stream_mode="updates",
):
    print(step)

# 2. Draw: print a Mermaid diagram of the graph
#    Paste the output into https://mermaid.live to see it
print("\n--- Mermaid diagram ---")
print(graph.get_graph().draw_mermaid())
