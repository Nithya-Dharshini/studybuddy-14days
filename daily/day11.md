# Day 11: RAG chatbot with sources (StudyBuddy v0.2)

## Goal
Answer questions from my own notes, show the source file and page, and say "I don't know" when the notes don't cover the question.

## What has been done till now
- Days 1 to 3: set up the tools and called LLMs
- Days 4 to 7: revision points, flashcards, chat memory and a web app
- Days 8 to 10: loading, splitting, embedding and retrieving my notes

## What are we doing today
Connecting retrieval to the LLM and adding an "Ask my notes" mode to the app.

## Key ideas
- **Closed-book vs open-book:** a plain LLM answers from memory; RAG gives it my notes first.
- **RAG:** retrieve chunks, augment the prompt, generate the answer.
- **Grounding:** the model is told to answer only from the context.
- **Reranking:** fetch many chunks quickly, then score each against the question and keep the best.

## What I did and why

```mermaid
flowchart LR
    Q[Question] --> R[Chroma: fetch 40 chunks]
    R --> RR[Cross-encoder: keep best 6]
    RR --> P[Prompt with file and page labels]
    Q --> P
    P --> L[LLM]
    L --> A[Answer and sources]
```

- Built `rag_chain` in `studybuddy/rag.py`, returning both the answer and the chunks.
- Added 1 to the PDF page numbers, which start at 0 in the metadata.
- Added a reranker because the right chunks were in the index but ranked too low:

```python
def retrieve(question, k=6):
    docs = candidates.invoke(question)
    scores = reranker.predict([(question, d.page_content) for d in docs])
    ranked = sorted(zip(scores, docs), key=lambda pair: pair[0], reverse=True)
    return [doc for _, doc in ranked[:k]]
```

- Added "Ask my notes" to the app, with the passages in an expander.

## Testing

| Question | Before reranking | After reranking |
|---|---|---|
| Cross join | Answered | Answered |
| Inner join | Answered | Answered |
| Left outer join | Answered | Answered |
| Self-join | I don't know | Answered |
| WHERE vs HAVING | I don't know | Answered |
| What is a transformer? (not in notes) | I don't know | I don't know |
| Capital of France? (not in notes) | I don't know | I don't know |

I opened the PDF and checked two cited pages (8 and 10); both matched.

## Findings and conclusions
- Score went from 5/7 to 7/7 after reranking.
- The self-join line was at rank 25 and the WHERE/HAVING line at rank 32, so the top 6 missed them.
- "I don't know" can mean retrieval failed, not that the notes lack the answer.
- Chat mode answers from model memory without sources; "Ask my notes" answers from my notes with a page.

## What I learnt
- Check what was retrieved before changing the prompt.
- A grounded prompt stops guessing, but it can't make up for poor retrieval.

## Limitations and next steps
- Only seven questions, and I tuned on the same ones I tested with.
- The citation format varies slightly between answers.
- The expander shows all passages given to the model, not only the ones it cited.