# Day 3: Open and closed models (Groq, Ollama, LangChain)

## Goal
Run the same prompts on different models, including a local one, and choose a model for StudyBuddy.

## Previous day (Day 2)
- Set up a virtual environment for the project.
- Made my first LLM call using LangChain and Groq.
- Created `get_llm()` in `studybuddy/llm.py`.
- Pushed the work to GitHub.

## Plan for today (Day 3)
- Learn the difference between open-weight and closed models.
- Install Ollama and run a small model on my laptop.
- Let `get_llm()` switch between Groq and Ollama using `LLM_PROVIDER`.
- Compare three models on the same three prompts.
- Choose a model for StudyBuddy, then push the work to GitHub.

## Key ideas
- **Open-weight models** (Llama, Gemma, Mistral, gpt-oss) can be downloaded and run yourself, subject to their licences.
- **Closed models** (GPT, Gemini, Claude) are used through the provider's app or API.
- **Ollama** runs models on my laptop: private and no per-call fee, but limited by my hardware.
- **Groq** runs models in the cloud: fast, but data leaves my laptop and there are rate limits.
- **LangChain** gives a common interface, so switching models needs very little code.
- - **LangChain ecosystem:** `langchain-core` (shared basics), `langchain` (higher-level tools), `langchain-groq` and `langchain-ollama` (connect to providers), LangGraph (agent workflows), LangSmith (tracing and testing).

## What I did and why

### 1. Installed Ollama and pulled a small model
*Why:* to have a model that runs on my own laptop.
```bash
ollama pull llama3.2
python -m pip install langchain-ollama
```
I also added `langchain-ollama` to `requirements.txt`.

### 2. Updated `get_llm()` in `studybuddy/llm.py`
*Why:* the rest of StudyBuddy doesn't need to know which provider it is using.
```python
def get_llm(temperature: float = 0.3, max_tokens: int = 1024, model: str | None = None):
    provider = os.getenv("LLM_PROVIDER", "groq").strip().lower()

    if provider == "groq":
        return ChatGroq(model=model or "openai/gpt-oss-120b",
                        temperature=temperature, max_tokens=max_tokens)

    if provider == "ollama":
        return ChatOllama(model=model or "llama3.2",
                          temperature=temperature, num_predict=max_tokens)

    raise ValueError(f"Unknown LLM_PROVIDER: {provider}")
```
The provider is set in `.env` with `LLM_PROVIDER=groq` or `LLM_PROVIDER=ollama`.

### 3. Tested both providers
*Why:* to confirm the switch works before comparing.

### 4. Compared three models on three SQL prompts
*Why:* to choose using evidence. The script is `compare_models.py`.
```bash
LLM_PROVIDER=groq python compare_models.py
```

## Results

| Prompt | Model | Time (s) | Quality (1-5) | Notes |
|---|---|---|---|---|
| SQL JOIN | Groq large | 0.6 | 5 | Clear, 3 sentences |
| SQL JOIN | Groq small | 0.5 | 5 | Clear, good analogy |
| SQL JOIN | Local | 2.2 | 4 | Correct but wordier |
| 2nd highest salary | Groq large | 1.5 | 4 | Too long; wrongly says all its queries handle ties |
| 2nd highest salary | Groq small | 1.5 | 3 | Query correct, sample result wrong |
| 2nd highest salary | Local | 1.7 | 3 | Fails if the top salary is tied |
| WHERE vs HAVING | Groq large | 1.6 | 4 | Detailed, but confusing example |
| WHERE vs HAVING | Groq small | 0.9 | 5 | Concise and clear |
| WHERE vs HAVING | Local | 7.9 | 4 | Correct; example omits WHERE |

| Model | Average time (s) | Average quality |
|---|---|---|
| Groq large (`openai/gpt-oss-120b`) | 1.2 | 4.3 |
| Groq small (`openai/gpt-oss-20b`) | 1.0 | 4.3 |
| Local (`llama3.2`) | 3.9 | 3.7 |

## Cost, context window and free limits
Checked 23 December 2026.

| Model | Price per 1M tokens (input / output) | Context window | Free limits |
|---|---|---|---|
| gpt-oss-120b (Groq) | $0.15 / $0.60 | 131K | 30 requests/min, 1,000/day, 8K tokens/min, 200K tokens/day |
| gpt-oss-20b (Groq) | $0.075 / $0.30 | 131K | 30 requests/min, 1,000/day, 8K tokens/min, 200K tokens/day |
| llama3.2 (local) | No API fee | Up to 128K (Ollama's default is usually much smaller) | No API limits; limited by my laptop |

Sources: [Groq models](https://console.groq.com/docs/models), [Groq rate limits](https://console.groq.com/docs/rate-limits)

## Findings
- **A confident answer can be wrong.** The small model's query was right, but its sample output said Dave had the second highest salary. In its own data it was Alice.
- The local model's salary query was short but breaks when the top salary is tied.
- The local model was the slowest on average.

## My pick
**`openai/gpt-oss-120b` on Groq.** It matched the small model on average quality and was only slightly slower. I'll keep Ollama as the private, offline option.

This is a small test (three prompts, one run each), scored by my own judgement.
