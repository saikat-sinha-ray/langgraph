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
