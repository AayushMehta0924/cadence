# Learning Log

Session-by-session record of what we covered while building Cadence. See `CLAUDE.md` for the full syllabus/roadmap this maps to.

---

## 2026-08-09 — Kickoff + Lesson 0: LLM API fundamentals

**Setup:**
- Connected `gh` (already authenticated), created public repo `github.com/AayushMehta0924/cadence`, pushed first commit
- Python tooling switched from bare system 3.9.6 to `uv`-managed 3.12
- Workspace structure: `lessons/` (numbered standalone lessons) vs `src/cadence/` (the real, growing package) — lessons graduate into the package once they become real features
- Added a standing **Budget** principle to `CLAUDE.md`: free tiers / open-source / local over paid, throughout the whole project, until there's a real reason to spend

**Concepts covered (Module 3 — LLM engineering fundamentals):**
- Basic chat completion call
- Streaming responses (token-by-token, what powers "typing" UIs)
- Structured output — getting a typed Pydantic object back instead of prose to parse
- Tool/function calling — the model requests a function + args, your code runs it and returns the result; this loop is the foundation of every agent

**Code:** `lessons/lesson_00_llm_basics.py` — runs against Gemini's free tier (`gemini-flash-latest`), $0 cost.

**Gotcha hit:** the model name `gemini-2.0-flash` returned a 429 with 0 free-tier quota — model generations had moved on since my training data. Fixed by switching to the `gemini-flash-latest` alias, which always points at the current recommended flash model, so this won't go stale the same way again.

**Next up:** Phase 1 — RAG chatbot over a music theory reference. Covers Module 4 (chunking, embeddings, vector DB). Staying free-tier: local embeddings via `sentence-transformers`, local Chroma for the vector store.
