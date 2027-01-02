# Day 13: My first AI Agent in n8n (StudyBuddy v0.3)

Date: 2 January 2027

## Goal

Build an AI Agent in n8n that has a chat trigger, a chat model, memory and tools, and that decides which tool to call for each question.

## What has been done till now

- Days 1 to 3: set up the project and called open and closed models
- Days 4 to 7: chains, structured output, chat memory and a Streamlit web app (v0.1)
- Days 8 to 11: document loading, splitting, embeddings, Chroma and RAG over my notes
- Day 12: a 4-node n8n workflow

## What are we doing today

Replacing a fixed pipeline with an agent that chooses its own steps.

## Key ideas

- **Basic LLM Chain:** a fixed path, one prompt and one answer.
- **AI Agent:** the model can pick a tool, read the result and then answer.
- **Chat Model:** the brain.
- **Simple Memory:** recent chat history, kept per session ID (window of 5).
- **Tools:** the hands (Wikipedia, Calculator, HTTP Request).
- **My rule:** use a fixed workflow when the steps are known in advance, and an agent when the steps depend on the question.

## What I did and why

```mermaid
flowchart LR
    T[Chat Trigger] --> A[AI Agent]
    M[Groq: openai/gpt-oss-120b] -.-> A
    S[Simple Memory, window 5] -.-> A
    W[Wikipedia] -.-> A
    C[Calculator] -.-> A
    H[HTTP Request: Datamuse] -.-> A
```

| What I did | Why |
|---|---|
| Added a Chat Trigger and AI Agent | To chat with the agent and pass it a session ID |
| Attached the Groq model | It had already worked on Day 12 and supports tool calling |
| Added Simple Memory | So the agent can use earlier messages |
| Added Wikipedia and Calculator | For facts and arithmetic |
| Added an HTTP Request tool | To look up word definitions from a live API with no key |
| Wrote a System Message | To set the persona, tool rules and reply format |

### HTTP Request tool

- Method: `GET`
- URL: `https://api.datamuse.com/words`
- Query parameters: `md=d`, `max=1`, and `sp` set to:

```
{{ $fromAI('word', 'The single English word to define', 'string') }}
```

### System Message

```
You are StudyBuddy, a friendly AI study assistant for beginners.
Rules:
1. Use the Wikipedia tool whenever you need background facts or dates.
2. Always use the Calculator tool for arithmetic instead of guessing.
3. Use the HTTP Request tool when asked to define a single English word.
4. Keep every reply under 150 words, including the final question. Use no more than 3 short points.
5. End every explanation with one short check-your-understanding question.
```

## Test runs

All four were run in one session.

| Turn | My message | Tool in the log | Result | Pass |
|---|---|---|---|---|
| 1 | Hi! Today I am studying attention mechanisms. | None expected | Short introduction and a question | Yes |
| 2 | Who introduced the Transformer paper and when? | Wikipedia | Vaswani and seven co-authors, 2017 | Yes |
| 3 | If an attention matrix is 512 by 512, how many cells is that? | Calculator | 262,144 | Yes |
| 4 | What topic did I say I am studying today? | None (memory) | Attention mechanisms, in the Transformer | Yes |

I also tested the dictionary tool with the word "entropy". The log showed that HTTP Request ran.

### Screenshots

The agent using the Calculator tool:

![Agent calling the Calculator tool](day13-calculator.png)

The agent recalling the topic from memory:

![Agent answering from Simple Memory](day13-memory.png)

## Problems and fixes

- **Reply too long:** with "under 150 words", the self-attention answer was about 170 words. Adding "no more than 3 short points" and starting a new session brought it under the limit.
- **Tool description:** I had typed "Set Manually." into the description box by mistake, so I removed it.
- **`undefined` under the `$fromAI` expression:** expected in the editor, because the agent only fills the value during a run.

## Findings and conclusions

- The agent used Wikipedia and Calculator on the questions that needed them.
- A correct answer does not prove a tool ran, so I checked the execution log.
- The entropy reply was detailed. I did not compare it with the API output, so some of it may come from the model's own knowledge.
- The turns with tools called the model twice. Turn 2 used 3,680 tokens and turn 3 used 6,282, compared with 1,786 for turn 4.
- Four passing turns are a small test, not proof that the agent will always pick the right tool.

## What I learnt

- How the model, memory and tools attach to an AI Agent.
- A specific format rule worked better here than a word limit alone.
- How to read the execution log to see which tools ran.