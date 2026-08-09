# Cadence

An AI Music Companion — built as a hands-on way to learn AI engineering (LLM APIs, RAG, agents, MCP, fine-tuning, and production LLMOps) by shipping one real, growing project instead of disconnected tutorials.

Cadence touches music discovery, theory tutoring, piano practice feedback, and live concert discovery, and is designed with genuine multi-user product potential in mind.

The full learning roadmap and project spec lives in [`CLAUDE.md`](./CLAUDE.md) — it's the living source of truth for what's built, what's next, and why.

## Status

Early days — environment setup and Lesson 0 (LLM API fundamentals) in progress. See [`LEARNING_LOG.md`](./LEARNING_LOG.md) for a session-by-session log.

## Stack

Python (managed with [uv](https://github.com/astral-sh/uv)) · free-tier LLM APIs to start (Gemini/Groq), Anthropic/OpenAI added later · Chroma · LangGraph · FastAPI

Cost philosophy: free/open-source/local wherever possible — see the Budget note in `CLAUDE.md`.

## Setup

```bash
uv sync
cp .env.example .env   # then fill in your own API keys
```
