# Part 8: What Are AI Agents?

## Definition

- "AI agent" has no single agreed definition, but most versions share common ground.
- An agent is software that uses an LLM to **reason, decide what to do, and then do it**.
- It picks the tools and steps at run time, based on the task or question.

## Agent vs chain

| | Chain | Agent |
|---|---|---|
| Who controls the flow | The developer | The LLM |
| Steps | Fixed in code | Decided while running |
| Role of the LLM | Does one or more steps, such as summarising | Also chooses the next step |

## Tools

- Tools are the abilities we give the LLM.
- Common examples: calling an API, searching, reading a database, running code.
- They are often functions we write beforehand.
- With tools, an LLM can automate tasks it couldn't handle by generating text alone.

## ReAct agents

- ReAct means **Reasoning + Acting**. It is an agent architecture introduced in a research paper.
- The LLM reasons about the problem, then chooses an action.
- Our program runs that action using a tool.
- This repeats in a loop until the task is complete.

```
Question → Reason → Act (tool) → See result ─┐
              ↑                              │
              └──────────── repeat ──────────┘
                              ↓ when done
                         Final answer
```

## LangChain and LangGraph

- Both offer ready-made ReAct agents that are easy to customise.
- These agents can call tools, handle complex workflows and keep state across long tasks.
