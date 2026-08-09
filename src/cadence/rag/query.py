"""
RAG query: embed the question, retrieve the closest chunks, and generate an
answer grounded in only that retrieved context.
"""

import os

import chromadb
from dotenv import load_dotenv
from google import genai
from sentence_transformers import SentenceTransformer

from cadence.rag.ingest import CHROMA_DIR, COLLECTION_NAME, EMBEDDING_MODEL

load_dotenv()

_embedder = SentenceTransformer(EMBEDDING_MODEL)
_client = chromadb.PersistentClient(path=CHROMA_DIR)
_collection = _client.get_collection(COLLECTION_NAME)
_llm = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
LLM_MODEL = "gemini-flash-latest"

PROMPT_TEMPLATE = """Answer the question using ONLY the context below. \
If the context doesn't contain the answer, say you don't know — don't guess.

Context:
{context}

Question: {question}"""


def retrieve(question: str, k: int = 3) -> list[str]:
    """Embed the question with the *same* model used at ingest time — the query
    and the documents have to live in the same vector space for similarity
    search to mean anything."""
    query_embedding = _embedder.encode([question]).tolist()
    results = _collection.query(query_embeddings=query_embedding, n_results=k)
    return results["documents"][0]


def answer(question: str) -> str:
    """The 'augmented generation' half of RAG: stuff retrieved chunks into the
    prompt so the model answers from them instead of from training data."""
    chunks = retrieve(question)
    context = "\n\n---\n\n".join(chunks)
    prompt = PROMPT_TEMPLATE.format(context=context, question=question)
    response = _llm.models.generate_content(model=LLM_MODEL, contents=prompt)
    return response.text
