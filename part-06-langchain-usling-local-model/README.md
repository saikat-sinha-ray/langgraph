# Part 6 — Run a Local LLM with Ollama and LangChain

> [!CAUTION]
> All commands were run on a **MacBook Air (Apple M5, 24 GB RAM)** with macOS and `uv`.
> On a different OS or hardware, use any AI assistant to find the equivalent commands.

## 1. Install Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

## 2. Download a model

```bash
ollama pull gemma3
ollama list
```

```text
NAME             ID              SIZE      MODIFIED
gemma3:latest    68ceab7e468a    3.4 GB    About a minute ago
```

## 3. Test it in the terminal

```bash
ollama run gemma3:latest
```

```text
>>> hi
Hi there! How's your day going so far? 😊
```

Exit with `/bye`.

## 4. Add LangChain for Ollama

```bash
uv add langchain_ollama
```

## 5. Code

<!-- TODO: paste main.py here -->

```python
from dotenv import load_dotenv

from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
load_dotenv()

def main():
    information = """ Elon Reeve Musk (/ˈiːlɒn/ ⓘ EE-lon; born June 28, 1971) is an industrialist. He is the chief executive officer (CEO) and largest shareholder of Tesla and SpaceX and has been the wealthiest person in the world since 2025, briefly becoming the only trillionaire (in terms of US dollars) in June 2026; as of December 2026, Forbes estimates his net worth to be $919 billion.

Born into the wealthy Musk family in Pretoria, South Africa, Musk emigrated to Canada in 1989; he has Canadian citizenship as his mother Maye was born there. He received bachelor's degrees in 1997 from the University of Pennsylvania before moving to California, United States, to pursue business ventures. In 1995, he co-founded Zip2, a web software company. Following its sale in 1999, he co-founded X.com, an e-commerce payment system that merged with Confinity in March 2000 to form PayPal.

In 2002, Musk became an American citizen and founded SpaceX, a space technology company, also becoming its CEO and chief engineer. Musk joined Tesla as an angel investor in 2004 and became its CEO and product architect in 2008. In 2015, Musk co-founded OpenAI to advance artificial intelligence (AI) research, but later left; his growing discontent with the organization's direction and leadership in the 2020s AI boom led him to establish xAI, which became a subsidiary of SpaceX in 2026. In 2022, he acquired a social media company, Twitter, and made significant changes, including re-establishing it as X Corp. and rebranding its social networking service as X in 2023. His other businesses include Neuralink, a neurotechnology company that he co-founded in 2016, and the Boring Company, a tunneling company that he founded in 2017. In November 2025, Tesla approved a pay package worth $1 trillion for Musk, which he is to receive over 10 years if certain milestones are met, such as achieving a market capitalization of $8.5 trillion. Musk became the first US-dollar trillionaire upon the initial public offering of SpaceX in June 2026, though a SpaceX stock collapse brought him under the threshold by the next month.

Musk was the largest donor in the 2024 United States presidential election, in which he supported Republican nominee Donald Trump. After Trump's inauguration in January 2025, Musk served as a Senior Advisor to President Trump and the de facto head of the Department of Government Efficiency (DOGE). Musk left the Trump administration in May 2025 and returned to managing his companies; shortly thereafter he had a public feud with Trump. Musk also became the largest political donor in American history when he supported Republican nominees in the 2026 midterm elections.

Musk is a supporter of global far-right politics, figures, and political parties. His political activities, statements and views have made him a polarizing figure. He has been criticized for making unscientific, false and misleading statements, promoting conspiracy theories, and affirming antisemitic, white nationalist and transphobic comments. His acquisition of Twitter was controversial because, following his pledge to decrease censorship, there was an increase in hate speech and misinformation on the service. His role in the second Trump administration attracted public backlash, particularly in response to DOGE and its cuts to the US Agency for International Development (USAID), which some researchers estimate have led to hundreds of thousands of deaths. """

    summary_template = """Given the information {information}, please summarize it in 3 sentences and give two facts about him."""

    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template,
    )

    #llm = ChatOpenAI(model="gpt-6.1-terra")
    llm = ChatOllama(temperature=0, model="gemma3:latest")

    chain = summary_prompt_template | llm
    response = chain.invoke(input={"information": information})

    print(response.content)


if __name__ == "__main__":
    main()
```

## 6. Run

```bash
uv run main.py
```

## 7. Output

```text
Here's a 3-sentence summary of the provided text, followed by two key facts about Elon Musk:

Elon Musk is a highly successful industrialist and entrepreneur, currently the wealthiest person in the world with a net worth of $919 billion as of December 2026, having built a vast empire through ventures like Tesla, SpaceX, PayPal, and numerous other innovative companies. He's driven a series of ambitious projects, from electric vehicles and space exploration to artificial intelligence and tunneling, while also engaging in significant political activity, including major donations and a controversial role in the Trump administration. Despite his achievements, Musk's actions and statements have faced considerable criticism regarding their accuracy, potential harm, and polarizing political views.

**Two Facts about Elon Musk:**

1.  **First Trillionaire:** He became the first person in the world to reach a net worth of $1 trillion in June 2026, primarily due to Tesla's stock performance.
2.  **Twitter/X Acquisition:** In 2022, he acquired Twitter and rebranded it as X Corp. and X, making significant changes to the platform.
```

> [!NOTE]
> Ollama must be running, and the model name in the code must match `ollama list`.
