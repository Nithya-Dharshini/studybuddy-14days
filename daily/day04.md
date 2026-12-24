# Day 4: My First AI Workflow, a Chain of Fixed Steps I Designed (the Most Common Shape of Real AI Apps)

## Goal

Build two LangChain chains for StudyBuddy:

- `explain_chain`: explains a topic at school, college or professional level
- `study_chain`: explains a topic, then turns the explanation into three revision points

## What has been done till now

- **Day 1:** Set up the StudyBuddy project and repository.
- **Day 2:** Created a virtual environment, made my first LLM call with LangChain and Groq, and added `get_llm()`.
- **Day 3:** Compared open and closed models, and added an `LLM_PROVIDER` switch to `get_llm()`.

## What are we doing today

Moving from a single model call to a workflow: prompt templates joined into chains, tested on SQL topics.

## Key ideas

- **Prompt template:** a prompt with blanks such as `{topic}` and `{level}`, filled in from code.
- **LCEL:** the pipe syntax, `prompt | model | parser`, joins steps into one chain.
- **Output parser:** `StrOutputParser` turns the AI message into plain text.
- **`.batch()`:** runs a chain on many inputs at once.
- **Workflow versus agent:** in a workflow I decide the steps; in an agent the model decides.

## Diagram: how `explain_chain` works

```mermaid
flowchart LR
    A["Input: level + topic"] --> B["Explain prompt"]
    B --> C["Model"]
    C --> D["StrOutputParser"]
    D --> E["Output: explanation text"]
```

## Diagram: how `study_chain` works

```mermaid
flowchart TD
    A["Input: level + topic"] --> B["Step 1: Explain prompt"]
    B --> C["Step 1: Model"]
    C --> D["Step 1: StrOutputParser"]
    D --> E["Wrap explanation as text"]
    E --> F["Step 2: Points prompt"]
    F --> G["Step 2: Model"]
    G --> H["Step 2: StrOutputParser"]
    H --> I["Output: 3 revision points"]
```
Step 1 is `explain_chain`. Steps 1 and 2 together make `study_chain`.

## What I did and why

| What I did | Why |
|---|---|
| Added `explain_chain` and `study_chain` to `studybuddy/chains.py` | To keep the chains in one reusable place |
| Put the system prompt inside the template | So the calling code only passes `topic` and `level` |
| Fed the explanation into a second prompt | So each step does one job |
| Ran three SQL topics with `.batch()` | To test several inputs in one call |
| Described each level in the prompt | The first answers for college and professional were too similar |
| Asked for exactly three one-line points | The first revision points had sub-bullets and extra detail |

## Findings and conclusions

- Specific prompts gave better results: the three levels became clearly different.
- All three topics (joins, GROUP BY, indexes) produced exactly three revision points.
- A word limit in a prompt is not guaranteed: the professional answer still ran slightly over 120 words.
- Removing the `explain_chain = ...` line caused a `NameError`: a chain must be defined before another chain can use it.
- Model answers need checking: `FULL OUTER JOIN` appeared in the output, but MySQL does not support it.

**Conclusion:** A fixed chain is a simple, predictable way to build an AI feature when the steps are known in advance.