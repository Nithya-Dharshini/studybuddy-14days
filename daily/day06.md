# Day 6: A chatbot that remembers

## Goal

Build a terminal chat for StudyBuddy that remembers the conversation, and see what happens when the history is trimmed.

## What has been done till now

| Day | Work |
|---|---|
| 1 | Set up the project structure |
| 2 | First LLM call with LangChain and Groq, `get_llm()` in `studybuddy/llm.py` |
| 3 | Open vs closed models, `LLM_PROVIDER` switch, model comparison |
| 4 | Prompt templates, `explain_chain` and `study_chain`, `.batch()` |
| 5 | Structured output with Pydantic: flashcards and quiz |

## What we are doing today

- Keep a chat history and send it on every turn
- Trim it to the system message plus the last 4 messages
- Give StudyBuddy a persona
- Add `stop` and `quiz me` commands

## Key ideas

- **LLMs are stateless.** Every call starts from zero.
- **Memory is a list.** The app stores the messages and sends them again.
- **History has a cost.** More messages means more tokens, slower replies and eventually the context window limit.
- **Trimming** keeps the system message and only the recent messages.
- **The system message** sets the tone and rules.

## What I did and why

### How one turn works

```mermaid
flowchart TD
    A[I type a message] --> B{stop or quiz me?}
    B -- Yes --> C[Switch quizzing off or on]
    B -- No --> D[System message + history + new message]
    D --> E[LLM]
    E --> F[Add reply to history]
    F --> G[Trim if a limit is set]
    G --> A
    C --> A
```

### 1. Chat function

```python
def chat(history, user_text, keep=KEEP_LAST, quiz=True):
    system = SystemMessage(PERSONA + (QUIZ_ON if quiz else QUIZ_OFF))
    messages = [system] + history[1:] + [HumanMessage(user_text)]

    reply = get_llm().invoke(messages)
    messages.append(reply)

    if keep is not None:
        messages = trim(messages, keep)

    return reply.content, messages
```

**Why:** the reply goes back into the history so the model can see what it said. The system message is rebuilt each turn so the quiz setting always applies.

### 2. Trimming

```python
def trim(history, keep):
    system, rest = history[0], history[1:]
    return [system] + rest[-keep:]
```

**Why:** `history[1:]` leaves out the system message before slicing, so it is never duplicated.

### 3. Persona

StudyBuddy is friendly, explains simply, keeps replies short, uses MySQL syntax, admits when it does not know, and does not write graded work.

**Why:** my first quiz rule was too loose, and it quizzed me on study plans. I limited questions to study concepts.

### 4. Quiz toggle

```python
if command == "stop":
    quiz = False
    continue
if command == "quiz me":
    quiz = True
    continue
```

**Why:** a request typed in the chat can be trimmed away. A variable in Python stays.

### How to run

```bash
python -m studybuddy.chat      # no trimming
python -m studybuddy.chat 4    # keep the last 4 messages
```

## Findings and conclusions

| Test | Result |
|---|---|
| No trimming | Remembered my name and exam date with 15 messages in history |
| Last 4 messages | History stayed at 5 (with the system message); name and date were forgotten |
| `stop`, with trimming | The next explanation had no quiz question |
| `quiz me` | Quiz questions came back |

With the last 4 messages kept, my first message (name and exam date) was dropped after the third exchange, so the fourth question could not be answered.

The model's SQL also needed checking:

- It accepted double-quoted column names at first. By default, MySQL reads `"price"` as text, not a column.
- One `CREATE TABLE` example had a stray `;` inside the brackets.
- It labelled `FULL OUTER JOIN` as available in MySQL. It is not; use `LEFT JOIN ... UNION ... RIGHT JOIN`.

**Conclusion:** chat memory is just the history the app sends. Trimming saves tokens but loses older facts.

## What I learnt

- How to keep and pass chat history with LangChain messages
- Why a chatbot forgets once messages are trimmed
- How the wording of a system message changes behaviour
- Settings that must not be forgotten belong in code
- Always check the SQL an LLM writes