"""
Lesson 0 — LLM API Fundamentals (Module 3 warmup)

Four things you'll use in nearly every AI app, all in one file:
1. A basic call
2. Streaming
3. Structured output (a typed object back, not just prose)
4. Tool/function calling

Free tier (Gemini) — costs $0 to run.
"""

import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = "gemini-flash-latest"  # alias for the current recommended flash model


def basic_call() -> None:
    """A prompt goes in, text comes out — the atomic unit of every LLM app."""
    response = client.models.generate_content(
        model=MODEL,
        contents="In one sentence, why do musicians practice scales?",
    )
    print(response.text)


def streaming_call() -> None:
    """Real apps show tokens as they're generated instead of waiting for the
    full response — that's what powers the "typing" effect in chat UIs."""
    for chunk in client.models.generate_content_stream(
        model=MODEL,
        contents="List 3 famous jazz pianists, one line each.",
    ):
        print(chunk.text, end="", flush=True)
    print()


class ChordSuggestion(BaseModel):
    """Raw model output is just text. In production you usually want a typed
    object back so the rest of your code doesn't have to regex-parse prose."""

    key: str
    chords: list[str]
    mood: str


def structured_output() -> None:
    response = client.models.generate_content(
        model=MODEL,
        contents="Suggest a 4-chord progression for a melancholic piano piece.",
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=ChordSuggestion,
        ),
    )
    suggestion: ChordSuggestion = response.parsed
    print(suggestion)


def get_song_tempo(song: str) -> int:
    """Stands in for a real Spotify API call — this is the exact shape
    Cadence's real Spotify tool will take in Phase 2."""
    fake_tempos = {"clair de lune": 66, "take five": 176}
    return fake_tempos.get(song.lower(), 120)


def tool_calling() -> None:
    """The model doesn't call functions itself — it says which function it
    wants and with what arguments; the SDK runs it and feeds the result back
    in. This request/response loop is the foundation every agent is built on."""
    response = client.models.generate_content(
        model=MODEL,
        contents="What's the tempo of Clair de Lune?",
        config=types.GenerateContentConfig(tools=[get_song_tempo]),
    )
    print(response.text)


if __name__ == "__main__":
    print("--- 1. Basic call ---")
    basic_call()

    print("\n--- 2. Streaming ---")
    streaming_call()

    print("\n--- 3. Structured output ---")
    structured_output()

    print("\n--- 4. Tool calling ---")
    tool_calling()
