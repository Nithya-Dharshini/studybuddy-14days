# Day 8: Load documents and summarise them

## Goal
Make StudyBuddy read my own material (PDFs, a web page and a text file) and summarise it, instead of relying only on what the model learned in training.

## What has been done till now
StudyBuddy is a Streamlit app that can:
- chat while remembering recent messages
- explain a topic at school, college or professional level and turn it into revision points
- make flashcards (the code can also generate quizzes)

## What are we doing today
- Loading documents with LangChain document loaders
- Comparing stuff and map-reduce summarisation
- Adding `load_all()`, a summary chain and a "Summarise my notes" button

## Key ideas
- **Document:** text (`page_content`) plus information about it (`metadata`, such as source and page).
- **Document loader:** reads a PDF, web page or text file into Documents.
- **Context window:** a model can only read a limited amount at once, and longer prompts use more of the free tier.
- **Stuff:** put all the text into one prompt. Suits short text.
- **Map-reduce:** summarise each part, then summarise those summaries. Suits long text.

## What I did and why

### 1. Installed the loaders
To read PDFs and web pages.

```bash
python -m pip install langchain-community pypdf beautifulsoup4
```

### 2. Added documents to `data/`
PDFs on joins, GROUP BY and window functions, plus my own `sql_notes.txt`. Sources are listed in `sources.md`.

### 3. Tried the three loaders
To see how each one splits its input. Full script: `daily/day08_practice.py`.

```python
pdf = PyPDFLoader(str(next(Path("data").glob("Window*.pdf")))).load()
web = WebBaseLoader("https://en.wikipedia.org/wiki/SQL").load()
txt = TextLoader("data/sql_notes.txt", encoding="utf-8").load()
```

| Source | Documents | Why |
|---|---|---|
| Window function PDF | 4 | One per page |
| SQL web page | 1 | One per URL |
| Text file | 1 | One per file |

Each has a `source` in its metadata. PDF pages also record the page number.

### 4. Wrote `studybuddy/loaders.py`
So I can add new notes without changing the code.

```python
def load_all(folder="data"):
    docs = []
    for path in sorted(Path(folder).rglob("*")):
        if path.suffix.lower() == ".pdf":
            docs.extend(PyPDFLoader(str(path)).load())
        elif path.suffix.lower() == ".txt":
            docs.extend(TextLoader(str(path), encoding="utf-8").load())
    return docs
```

### 5. Added the summary chain
It uses stuff for short text and map-reduce for long text. Retries and one request at a time help with rate limits.

```python
def summarise_docs(docs):
    text = "\n\n".join(d.page_content for d in docs).strip()
    if not text:
        return "No readable notes found in data/."
    if len(text) <= 8000:
        return summarise_chain.invoke({"text": text})
    chunks = [text[i:i + 8000] for i in range(0, len(text), 8000)]
    parts = summarise_chain.batch([{"text": c} for c in chunks], config={"max_concurrency": 1})
    return summarise_chain.invoke({"text": "\n\n".join(parts)})
```

```mermaid
flowchart LR
  A[PDF and text files in data] --> B[load_all] --> C{8,000 characters or fewer?}
  C -->|Yes| D[Stuff: one call] --> F[Summary]
  C -->|No| E[Split into chunks] --> G[Summarise each chunk] --> H[Summarise the summaries] --> F
```

### 6. Added the button to `app.py`
So the summary can be run from the app.

```python
summarise = st.button("Summarise my notes")
# ...
elif summarise:
    st.session_state.summary = summarise_docs(load_all("data"))
    st.session_state.view = "summary"
```

## Findings and conclusions

| Method | Source | Time | What it missed |
|---|---|---|---|
| Stuff | Web page | 0.9s | Everything after the first 8,000 characters |
| Map-reduce | Window PDF | 33.9s | History and database support |
| Stuff (extra test) | Window PDF | 1.1s | Last 481 characters, which appear to be references |

- **Faster:** stuff.
- **More complete:** map-reduce covered its whole document, while stuff saw only the start of the web page. The two used different sources, so this is not a like-for-like test.
- **Same PDF:** stuff was about 30 times faster and kept more detail, so map-reduce was not worth it for 4 pages.
- **Grounding:** the practice summaries added points I did not see in the source, such as ROW_NUMBER and RANK. I then added "using only this text" to the app's prompt.
- **App summary:** it covered GROUP BY, joins and window functions, but three of its five bullets were about joins, probably because the Join PDF is much the longest. It did not mention WHERE versus HAVING from my text notes.

## What I learnt
- Loaders turn different file types into the same Document format.
- Map-reduce helps long text fit, but takes more calls and can lose detail.
- A summary can sound complete and still leave things out, so I should check it against the source.

## How to run
```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```
An API key in `.env` is needed.