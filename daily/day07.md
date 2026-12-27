# Day 7: StudyBuddy becomes a web app

## Goal

Put the work from Days 2 to 6 into a Streamlit web app that runs in the browser: StudyBuddy v0.1.

## What has been done till now

| Day | Work |
|---|---|
| 1 | Set up the project structure |
| 2 | First LLM call with LangChain and Groq, `get_llm()` in `studybuddy/llm.py` |
| 3 | Open vs closed models, `LLM_PROVIDER` switch, model comparison |
| 4 | Prompt templates, `explain_chain` and `study_chain`, `.batch()` |
| 5 | Structured output with Pydantic: flashcards and quiz |
| 6 | Terminal chatbot with history, trimming and a persona |

## What are we doing today

- Build `app.py` with Streamlit
- Add a chat box that uses the Day 6 history and persona
- Add a sidebar with a topic box, a level selector and Explain and Flashcards buttons
- Show each flashcard in an expander

## Key ideas

- **Streamlit** builds a web app in plain Python.
- **Reruns:** the script runs again from the top after every click or message.
- **`st.session_state`** keeps data between reruns.
- **Display history and model memory are different.** The screen shows every message, while the model gets a trimmed list.
- **Secrets stay out of the code.** The API key lives in `.env`.

## What I did and why

### How the app works

```mermaid
flowchart TD
    A[Browser] --> B{What did I do?}
    B -- Type a message --> C["chat() with history"]
    B -- Explain --> D[study_chain]
    B -- Flashcards --> E[make_flashcards]
    C --> F[Groq model]
    D --> F
    E --> F
    F --> G[Result shown on the page]
```

### Setup

```bash
source .venv/bin/activate
pip install streamlit
streamlit run app.py
```

I added `streamlit` to `requirements.txt` so that others can install it.

### Keeping state between reruns

```python
defaults = {"history": [], "messages": [], "view": "chat",
            "notes": "", "cards": None}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value
```

Without this, the chat would reset on every click.

### Chat with memory

```python
reply, st.session_state.history = chat(
    st.session_state.history, prompt, keep=10)
```

I reused `chat()` from Day 6, so the persona and trimming come with it. `keep=10` remembers more than the earlier default of 4, but uses more tokens.

### Explain and Flashcards

```python
st.session_state.notes = study_chain.invoke(
    {"topic": topic, "level": level})

st.session_state.cards = make_flashcards(topic)

for i, card in enumerate(deck.cards, start=1):
    with st.expander(f"{i}. {card.question}"):
        st.write(card.answer)
```

The expander hides the answer, so I can test myself before opening it.

### Screenshot

![StudyBuddy v0.1](day07.png)

## Findings and conclusions
| Test | Result |
|---|---|
| Explain | Worked |
| Flashcards | Worked |
| Back to chat | Earlier messages were still there |
| Explain with an empty topic | Showed a warning |
| Recalling what I told it | Worked: it remembered that I love apples |

The Day 2 to 6 code could be reused in a web app without rewriting the chains.

### What StudyBuddy did with something personal

| I typed | What StudyBuddy did |
|---|---|
| I love apples | Steered back to MySQL |
| what do I like? | Said I love apples, then steered back to MySQL |

- **It remembered what I said.** The earlier message was in the history sent to the model.
- **It stays on study topics.** The persona asks it to steer back politely, and it did. This is a good thing for a study helper.
- **It is not privacy protection.** It repeated what I like when asked, so I should not type sensitive details into it.

## What I learnt

- How Streamlit reruns a script and why `session_state` matters
- How to connect existing LangChain functions to buttons and a chat box
- Chat memory means anything I type can be repeated back and is sent to the model
- A clean start does not prove an app works, so each button needs testing