"""
RAG ingestion: load reference docs, chunk them, embed them, store in Chroma.

Run standalone to (re)build the index: `uv run -m cadence.rag.ingest`
"""

import glob
import os

import chromadb
from sentence_transformers import SentenceTransformer

DATA_DIR = "data/music_theory"
CHROMA_DIR = "data/chroma"
COLLECTION_NAME = "music_theory"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"  # small (~80MB), free, runs locally on CPU

# Naive fixed-size chunking with overlap. Simple to reason about, but can cut a
# chunk mid-sentence/mid-concept — structure-aware chunking (split on markdown
# headers) is the natural next upgrade once this baseline is working.
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50


def load_documents(data_dir: str) -> list[tuple[str, str]]:
    """Returns (source_filename, full_text) for every .md file in data_dir."""
    docs = []
    for path in sorted(glob.glob(os.path.join(data_dir, "*.md"))):
        with open(path) as f:
            docs.append((os.path.basename(path), f.read()))
    return docs


def chunk_text(text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> list[str]:
    """Slide a fixed-size window over the text. Overlap means each chunk shares
    some text with its neighbor, so an idea that spans a chunk boundary still
    appears whole in at least one chunk."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks


def build_index() -> None:
    model = SentenceTransformer(EMBEDDING_MODEL)
    client = chromadb.PersistentClient(path=CHROMA_DIR)
    collection = client.get_or_create_collection(COLLECTION_NAME)

    docs = load_documents(DATA_DIR)
    ids, texts, metadatas = [], [], []
    for source, text in docs:
        for i, chunk in enumerate(chunk_text(text)):
            ids.append(f"{source}::{i}")
            texts.append(chunk)
            metadatas.append({"source": source})

    embeddings = model.encode(texts).tolist()
    collection.upsert(ids=ids, documents=texts, embeddings=embeddings, metadatas=metadatas)

    print(f"Indexed {len(texts)} chunks from {len(docs)} documents into '{COLLECTION_NAME}'.")


if __name__ == "__main__":
    build_index()
