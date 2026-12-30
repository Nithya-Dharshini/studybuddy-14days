# Day 10: Vector Stores and Retrievers

## Goal
Build StudyBuddy's knowledge base and search it by meaning.

## What has been done till now
Days 1 to 9: LLM calls, chains, structured output, chat memory, a Streamlit app, document loading and summaries, text splitting and embeddings.

## What are we doing today
Storing 126 chunks in Chroma, adding a retriever and testing what it returns.

## Key ideas
- A vector store saves chunks with their embeddings.
- Semantic search finds chunks by meaning.
- `k` is the number of chunks returned.
- MMR balances relevance with variety.

## What I did and why
```mermaid
flowchart LR
    A[data/] --> B[split_docs] --> C[embeddings] --> D[(chroma_db)]
    Q[question] --> R[retriever] --> D
    D --> E[top k chunks]
```
- `build_index()` adds chunks only when the store is empty, to avoid duplicates.
- `get_retriever()` lets me change `k` and switch on MMR.
- `chroma_db/` is in `.gitignore` because it can be rebuilt.

```python
def build_index(data_dir="data"):
    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory=CHROMA_DIR,
    )
    if not store.get(limit=1)["ids"]:
        store.add_documents(split_docs(load_all(data_dir)))
    return store
```

## Five questions
| Question | Right chunk at k=3? | At k=6? | Source |
|---|---|---|---|
| Inner join vs left outer join? | Yes | Yes | Join.pdf p.3, p.8 |
| What does a cross join return? | Partial | Yes | Join.pdf p.2 |
| Why use HAVING with GROUP BY? | No | Yes | sql_notes.txt |
| Window function vs GROUP BY? | Yes | Yes | sql_notes.txt |
| What does PARTITION BY do? | Yes | Yes | Window function.pdf p.1 |

## Findings and conclusions
- 3/5 at k=3 and 5/5 at k=6.
- k=2 missed both answers I compared.
- MMR k=6 kept the HAVING answer but lost the cross join definition.
- Running `build_index()` twice kept 126 chunks.

## What I learnt
- A missed answer may be ranked low rather than absent.
- Retrieval needs checking by reading the chunks.
- `chroma_db` must be rebuilt if files or chunk size change.

## Next
Day 11: answer from my notes, cite the page and say "I don't know".