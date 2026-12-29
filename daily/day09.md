# Day 9: Splitting Text and Creating Embeddings

## Goal
Cut my study notes into small chunks and turn text into embeddings, so StudyBuddy can later find passages by meaning.

## What has been done till now
Days 1 to 8 built the setup, LLM calls, chains, structured output, chat memory, a Streamlit web app, and document loading and summarising.

## What are we doing today
- Comparing chunk sizes
- Embedding sentences with a free local model
- Scoring similarity with cosine similarity
- Starting `studybuddy/kb.py`

## Key ideas
- **Chunking:** small pieces are easier to search and fit in a prompt.
- **Overlap:** neighbouring chunks share some text, so context is less likely to be lost.
- **Embedding:** a list of numbers representing the meaning of a text.
- **Cosine similarity:** a higher score means two embeddings are closer.
- **Token limit:** `all-MiniLM-L6-v2` only reads the first 256 tokens. Chunk size is in characters, so the two need checking against each other.

## What I did and why

```mermaid
flowchart LR
    A[Documents in data/] --> B[Split into chunks]
    B --> C[Embed with MiniLM]
    C --> D[Compare with cosine similarity]
```

I put the two reusable steps in `studybuddy/kb.py`:

```python
from functools import lru_cache

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

def split_docs(docs, chunk_size=500, chunk_overlap=100):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, chunk_overlap=chunk_overlap
    )
    return splitter.split_documents(docs)

@lru_cache(maxsize=1)  # load the model only once
def get_embeddings():
    return HuggingFaceEmbeddings(model_name=MODEL_NAME)
```

I then used `day09_experiment.py` to compare chunk sizes and score every pair of six sentences.

## Findings and conclusions

### Chunk sizes (overlap = 20%)
| Size | Chunks | Over 256 tokens |
|---|---|---|
| 300 | 207 | 0 |
| 500 | 126 | 0 |
| 600 | 110 | 2 |
| 700 | 94 | 6 |
| 800 | 81 | 12 |
| 1000 | 68 | 15 |
| 2000 | 35 | 25 |

Roughly three quarters or more of chunks ended without sentence punctuation at 300 (165 of 207), 1000 (52 of 68) and 2000 (27 of 35). This is a rough check, as headings and code also lack full stops.

**Chosen size: 500 with 100 overlap.** It was the largest size I tested with no chunk over the token limit.

### Similarity scores
| Pair | Score |
|---|---|
| JOIN / GROUP BY | 0.412 |
| JOIN / dinner with friends | 0.410 |
| JOIN / Window functions | 0.279 |
| GROUP BY / Window functions | 0.273 |
| GROUP BY / dinner | 0.197 |
| Window functions / puppies | 0.120 |
| Window functions / dinner | 0.116 |
| GROUP BY / puppies | 0.050 |
| JOIN / puppies | 0.045 |
| Window functions / tax | 0.024 |
| Dinner / puppies | 0.010 |
| Dinner / tax | -0.016 |
| Puppies / tax | -0.024 |
| JOIN / tax | -0.040 |
| GROUP BY / tax | -0.062 |

### Surprising pair
"A JOIN combines rows from two tables" and "I will join two friends at the table for dinner" scored 0.410, almost the same as two SQL sentences (0.412). The shared words probably explain it.

## What I learnt
- A bigger chunk is not better if the model cannot read all of it.
- Similar words can raise a score even when the meanings differ.
- The default splitter breaks on paragraphs, lines and spaces, not specifically on sentences.

## Next step
Day 10: store the chunk embeddings and search them by meaning.