from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader

def load_all(folder="data"):
    docs = []
    for path in sorted(Path(folder).rglob("*")):
        if path.suffix.lower() == ".pdf":
            docs.extend(PyPDFLoader(str(path)).load())
        elif path.suffix.lower() == ".txt":
            docs.extend(TextLoader(str(path), encoding="utf-8").load())
    return docs