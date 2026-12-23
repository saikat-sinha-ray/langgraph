# Part 7: Tracing with LangSmith

**LangSmith** records every run of your chain: what went in, what came out, how long it took and how many tokens it used. LangChain sends this automatically, so you only add settings to `.env`. Your Python code needs no changes.

## 1. Set up

1. Sign in to LangSmith and create an API key.
2. Add these lines to `.env`:

```dotenv
OPENAI_API_KEY=your_openai_key
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_langsmith_key
LANGSMITH_PROJECT=hello-world
LANGSMITH_ENDPOINT=https://aws.api.smith.langchain.com
```

Set `LANGSMITH_ENDPOINT` to match your account's region. A wrong region gives `403 Forbidden`.

| You log in at | Endpoint |
|---|---|
| `smith.langchain.com` | `https://api.smith.langchain.com` |
| `eu.smith.langchain.com` | `https://eu.api.smith.langchain.com` |
| `apac.smith.langchain.com` | `https://apac.api.smith.langchain.com` |
| `aws.smith.langchain.com` | `https://aws.api.smith.langchain.com` |

> Add `.env` to `.gitignore`. Never commit or share your keys.

## 2. Code

```python
from dotenv import load_dotenv

from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

load_dotenv()


def main():
    information = """Elon Reeve Musk (born June 28, 1971) is an industrialist. He is the chief executive officer (CEO) and largest shareholder of Tesla and SpaceX and has been the wealthiest person in the world since 2025, briefly becoming the only trillionaire (in terms of US dollars) in June 2026; as of December 2026, Forbes estimates his net worth to be $919 billion.

Born into the wealthy Musk family in Pretoria, South Africa, Musk emigrated to Canada in 1989; he has Canadian citizenship as his mother Maye was born there. He received bachelor's degrees in 1997 from the University of Pennsylvania before moving to California, United States, to pursue business ventures. In 1995, he co-founded Zip2, a web software company. Following its sale in 1999, he co-founded X.com, an e-commerce payment system that merged with Confinity in March 2000 to form PayPal.

In 2002, Musk became an American citizen and founded SpaceX, a space technology company, also becoming its CEO and chief engineer. Musk joined Tesla as an angel investor in 2004 and became its CEO and product architect in 2008. In 2015, Musk co-founded OpenAI to advance artificial intelligence (AI) research, but later left; his growing discontent with the organization's direction and leadership in the 2020s AI boom led him to establish xAI, which became a subsidiary of SpaceX in 2026. In 2022, he acquired a social media company, Twitter, and made significant changes, including re-establishing it as X Corp. and rebranding its social networking service as X in 2023. His other businesses include Neuralink, a neurotechnology company that he co-founded in 2016, and the Boring Company, a tunneling company that he founded in 2017. In November 2025, Tesla approved a pay package worth $1 trillion for Musk, which he is to receive over 10 years if certain milestones are met, such as achieving a market capitalization of $8.5 trillion. Musk became the first US-dollar trillionaire upon the initial public offering of SpaceX in June 2026, though a SpaceX stock collapse brought him under the threshold by the next month.

Musk was the largest donor in the 2024 United States presidential election, in which he supported Republican nominee Donald Trump. After Trump's inauguration in January 2025, Musk served as a Senior Advisor to President Trump and the de facto head of the Department of Government Efficiency (DOGE). Musk left the Trump administration in May 2025 and returned to managing his companies; shortly thereafter he had a public feud with Trump. Musk also became the largest political donor in American history when he supported Republican nominees in the 2026 midterm elections.

Musk is a supporter of global far-right politics, figures, and political parties. His political activities, statements and views have made him a polarizing figure. He has been criticized for making unscientific, false and misleading statements, promoting conspiracy theories, and affirming antisemitic, white nationalist and transphobic comments. His acquisition of Twitter was controversial because, following his pledge to decrease censorship, there was an increase in hate speech and misinformation on the service. His role in the second Trump administration attracted public backlash, particularly in response to DOGE and its cuts to the US Agency for International Development (USAID), which some researchers estimate have led to hundreds of thousands of deaths. """

    summary_template = """Given the information {information}, please summarize it in 3 sentences and give two facts about him."""

    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template,
    )

    llm = ChatOpenAI(model="gpt-6.1-terra")
    # llm = ChatOllama(temperature=0, model="gemma3:latest")  # local model

    chain = summary_prompt_template | llm
    response = chain.invoke(input={"information": information})

    print(response.content)


if __name__ == "__main__":
    main()
```

## 3. Run

```bash
pip install python-dotenv langchain-core langchain-openai langchain-ollama
python main.py
```

## 4. See the trace details

1. Sign in to LangSmith.
2. Open **Tracing** in the left menu and select the `hello-world` project.
3. In the **Traces** tab, click the latest run. A side panel opens.
4. Look at the run tree:

```
RunnableSequence        ← the whole chain
├── PromptTemplate      ← fills in the prompt
└── ChatOpenAI          ← calls the model
```

5. Click each step to see its details:

| Step | What to check |
|---|---|
| `RunnableSequence` | Original input, final output, total time |
| `PromptTemplate` | Your text replaced `{information}` |
| `ChatOpenAI` | Exact prompt, reply, tokens, time taken, model name |

6. A failed step shows its error message in the same panel.

No run showing? Check that `LANGSMITH_TRACING=true` is in `.env` and that you opened the right project, then run the script again.

## Try it

Switch to the `ChatOllama` line (Ollama must be running with `gemma3` pulled), run again, and compare the two traces for answer quality and speed.
