# Setting up the environment

## 1. Install the `uv` package manager

```sh
brew install uv
```

## 2. Create a project

```sh
uv init --no-package
```

This creates a project with a set of default files.

## 3. Install the dependencies

```sh
uv add langchain langchain-openai python-dotenv
```

The `langchain-openai` package is required to connect LangChain to OpenAI models.

## 4. Create a `.gitignore` file

Add the following entries:

```gitignore
.venv/
.env
```

## 5. Add your OpenAI API key

Create a `.env` file in the project folder and add:

```env
OPENAI_API_KEY=your-api-key
```

Keep `.env` out of Git so your API key isn’t committed.

## 6. Test the environment and API key

Add the following code to your `main.py` file created in the project directory and run the file.

```python
from dotenv import load_dotenv
import os
load_dotenv()
def main():
    print("Hello from building-agents!")
    print(os.environ.get("OPENAI_API_KEY"))


if __name__ == "__main__":
    main()
```
It should print `Hello from building-agents!` and the OpenAI API key.
