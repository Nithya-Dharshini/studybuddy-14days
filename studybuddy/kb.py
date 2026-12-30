from functools import lru_cache
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path
from langchain_chroma import Chroma
from studybuddy.loaders import load_all

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

def split_docs(docs, chunk_size=500, chunk_overlap=100):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, chunk_overlap=chunk_overlap
    )
    return splitter.split_documents(docs)

@lru_cache(maxsize=1)  # load the model only once
def get_embeddings():
    return HuggingFaceEmbeddings(model_name=MODEL_NAME)



CHROMA_DIR = str(Path(__file__).resolve().parent.parent / "chroma_db")


def build_index(data_dir="data"):
    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory=CHROMA_DIR,  # saved to disk
    )
    if not store.get(limit=1)["ids"]:  # add only when the store is empty
        store.add_documents(split_docs(load_all(data_dir)))
    return store


def get_retriever(k=4, mmr=False):
    search_type = "mmr" if mmr else "similarity"
    return build_index().as_retriever(
        search_type=search_type, search_kwargs={"k": k}
    )