# Prompt Template Basics

A `PromptTemplate` is a prompt with a placeholder, like `{information}`, that you fill in at run time.

## Code 1: Only a template string

```python
from dotenv import load_dotenv

load_dotenv()


def main():
    information = """Elon Reeve Musk (born June 28, 1971) is an industrialist. ... (long biography text) ..."""

    summary_template = """Given the information {information}, please summarize it in 3 sentences and give two facts about him."""


if __name__ == "__main__":
    main()
```

## Code 2: Template string + PromptTemplate object

```python
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()


def main():
    information = """Elon Reeve Musk (born June 28, 1971) is an industrialist. ... (long biography text) ..."""

    summary_template = """Given the information {information}, please summarize it in 3 sentences and give two facts about him."""

    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template,
    )


if __name__ == "__main__":
    main()
```

## Differences

| | Code 1 | Code 2 |
|---|---|---|
| `information` text | yes | yes |
| `summary_template` (plain string) | yes | yes |
| `PromptTemplate(...)` object | **no** | **yes** |
| Usable in a LangChain chain | no | yes |

The only real difference is this block in Code 2:

```python
summary_prompt_template = PromptTemplate(
    input_variables=["information"],
    template=summary_template,
)
```

- `template` is the prompt text with the `{information}` placeholder.
- `input_variables` lists the placeholder names. They must match the names inside the braces.

## What each part does

- `load_dotenv()` loads secrets (such as API keys) from `.env`.
- `information` is the input text to summarize.
- `summary_template` is the instruction. In Code 1 it is just a string.
- `PromptTemplate` wraps that string so LangChain can fill and chain it.
- `if __name__ == "__main__":` runs `main()` once when the file is executed.

## Key takeaway

Code 1 only has data and a string. Code 2 turns the string into a real prompt object, which is the first building block.
