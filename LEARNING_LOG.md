# Learning Log

Session-by-session record of what we covered while building Cadence. See `CLAUDE.md` for the full syllabus/roadmap this maps to.

---

## 2026-08-09 — Kickoff + Lesson 0: LLM API fundamentals

**Setup:**
- Connected `gh` (already authenticated), created public repo `github.com/AayushMehta0924/cadence`, pushed first commit
- Python tooling switched from bare system 3.9.6 to `uv`-managed 3.12
- Workspace structure: `lessons/` (numbered standalone lessons) vs `src/cadence/` (the real, growing package) — lessons graduate into the package once they become real features
- Added a standing **Budget** principle to `CLAUDE.md`: free tiers / open-source / local over paid, throughout the whole project, until there's a real reason to spend

**Code:** `lessons/lesson_00_llm_basics.py` — runs against Gemini's free tier (`gemini-flash-latest`), $0 cost.

### Code walkthrough — what, why, and the interview angle

**1. `basic_call()` — the request/response shape**
- *What:* one HTTP call, `contents` in, `response.text` out.
- *Why this way:* every LLM provider (OpenAI, Anthropic, Gemini) wraps the same underlying idea — a stateless HTTP POST to an inference endpoint. The model has no memory between calls; "conversation" is an illusion the *client* creates by resending prior turns in `contents` each time.
- *Interview angle:* "How does an LLM API maintain conversation state?" → it doesn't — you resend history yourself, which is exactly why context-window limits and token cost scale with conversation length. This is the seed of why RAG and memory systems exist at all.

**2. `streaming_call()` — token-by-token delivery**
- *What:* iterate over `generate_content_stream()` instead of getting one blob back.
- *Why this way:* the model generates one token at a time internally regardless of streaming or not — streaming just exposes that instead of buffering server-side until the full response is ready. Real chat UIs stream so users see progress instead of a multi-second blank wait.
- *Interview angle:* "How would you implement this over HTTP to a browser?" → Server-Sent Events (SSE) or a WebSocket, since a plain request/response can't push partial data. Also: streaming changes your error handling — you can fail *mid-response* after already showing the user partial output, which non-streaming calls can't do.

**3. `structured_output()` — typed output via a Pydantic schema**
- *What:* pass `response_schema=ChordSuggestion` (a `pydantic.BaseModel`) instead of parsing free text; get `.parsed` back as a real object.
- *Why this way:* LLM output is fundamentally text. Without a schema, extracting `key`, `chords`, `mood` from prose means writing fragile regex/string-matching that breaks the moment phrasing changes. Constraining generation to match a schema (JSON mode) makes the model's output a **contract** your code can trust.
- *Interview angle:* "Structured outputs vs. function calling for extraction — what's the difference?" → both constrain output shape; function calling additionally signals *intent to invoke something external*, while a response schema just shapes the answer itself. Also worth knowing: Pydantic here isn't LLM-specific — it's the same validation library FastAPI uses for request/response models, which is exactly why it's the natural bridge into the FastAPI serving layer in Phase 7.

**4. `tool_calling()` — the agent loop, in miniature**
- *What:* pass a plain Python function (`get_song_tempo`) as a `tool`; the model decides to call it, the SDK executes it locally, the result gets fed back in, and the model writes a final answer using it.
- *Why this way:* the model **never executes code** — it only ever emits "please call `get_song_tempo(song='Clair de Lune')`" as structured output. Your process runs the real function. This separation is a security boundary, not an implementation detail: it's why prompt injection can trick a model into *requesting* a dangerous call, but can't make it execute anything you didn't wire up yourself.
- *Interview angle:* "Walk me through how a tool-calling agent works end to end." → (1) send prompt + tool schemas, (2) model returns a tool-call request instead of text, (3) your code executes it, (4) you send the result back as a new message, (5) model produces the final answer — repeat for multi-step tasks. This request→execute→feed-back cycle *is* the ReAct pattern (Module 5), just with the SDK auto-looping it for us here. Production agents (Cadence's later ones) usually take manual control of this loop instead of the SDK's automatic version, so they can add logging, auth checks, retries, or a human-approval gate before a tool actually runs.

### Gotcha hit — and why it's an interview-relevant lesson, not just a bug

`gemini-2.0-flash` returned `429 RESOURCE_EXHAUSTED` with **0** free-tier quota — not rate-limited, just no longer free. Model generations had moved past this project's knowledge cutoff (now on Gemini 3.x). Fixed by switching to the `gemini-flash-latest` **alias**, which always points at the current recommended flash model.

- *Why this matters beyond fixing an error:* this is a real instance of a production LLMOps problem — **model versioning strategy**. A pinned version string (`gemini-2.0-flash`) is reproducible but can be deprecated out from under you. An alias (`gemini-flash-latest`) never goes stale but means the model's *behavior* can silently change overnight — same prompt, different output, with zero code change on your end.
- *Interview angle:* "How do you manage model version upgrades in production?" → pin exact versions for anything with regression tests / eval suites (Module 9) so upgrades are a deliberate, tested decision; use `latest`-style aliases only for low-stakes/dev contexts, exactly like we did here.

**Next up:** Phase 1 — RAG chatbot over a music theory reference. Covers Module 4 (chunking, embeddings, vector DB). Staying free-tier: local embeddings via `sentence-transformers`, local Chroma for the vector store.

---

## 2026-08-09 — Phase 1: RAG chatbot over music theory reference

**Scope decision:** built RAG over the music theory reference only. Deferred the practice-journal RAG source until there are real journal entries to index — fabricated journal data wouldn't be a meaningful test of retrieval.

**Data:** `data/music_theory/{scales,chords,progressions}.md` — original reference content on scales, chords, and progressions (~15 chunks total).

**Code:** `src/cadence/rag/{ingest,query,chat}.py` — this is the first code to "graduate" from `lessons/` straight into the real package, since it's an actual Cadence feature, not a warmup.

### Code walkthrough — what, why, and the interview angle

**`ingest.py` — chunking**
- *What:* fixed-size sliding window (500 chars, 50 char overlap) over each doc.
- *Why this way:* it's the standard RAG-101 baseline — trivial to reason about and to debug. Overlap exists so an idea that falls right on a chunk boundary still appears whole in at least one chunk instead of getting split in half.
- *Interview angle:* "What's wrong with fixed-size chunking?" → it's blind to structure — it can cut a sentence, a chord example, or a concept in half regardless of overlap. The fix is structure-aware chunking (split on markdown headers/paragraphs first, *then* pack into size-limited chunks) or semantic chunking (split where meaning changes, detected via embedding similarity between sentences). Fixed-size is the right *first* baseline, not the right *final* answer — expect to be asked to compare it against smarter strategies.

**`ingest.py` / `query.py` — embeddings**
- *What:* `sentence-transformers`' `all-MiniLM-L6-v2` turns each chunk (and later, each question) into a 384-dimensional vector. Same model used at index time and query time — non-negotiable, since two texts are only comparable if they're embedded into the same vector space.
- *Why this model:* small (~80MB), fast on CPU, runs fully offline after the first download, zero cost — good fit for the budget constraint and for a first RAG pipeline. Production systems often reach for a larger/better embedding model once retrieval quality matters more than iteration speed.
- *Interview angle:* "How do you pick an embedding model?" → tradeoffs are dimensionality (bigger = often better recall, more storage/compute), domain fit (general-purpose vs. code/legal/medical-specific models), and whether it needs to run locally vs. behind an API. Also good to know: embeddings are just vectors — "similarity search" is really nearest-neighbor search under cosine similarity (or dot product/L2, depending on the index).

**`ingest.py` — the vector store (Chroma)**
- *What:* `PersistentClient` writes the index to `data/chroma/` on disk; `collection.upsert()` stores id + text + embedding + metadata (`source` filename) per chunk together.
- *Why this way:* Chroma is free, runs embedded in-process (no server to stand up), and persists to a folder — the simplest possible "real" vector DB, appropriate for a single-user local project. Storing `source` as metadata means retrieved chunks can be traced back to which file they came from — useful for citations later.
- *Interview angle:* "Chroma vs. Pinecone/Qdrant/pgvector — how do you choose?" → Chroma/local options are great for dev and small/single-tenant scale; managed cloud vector DBs (Pinecone, Qdrant Cloud) earn their cost at multi-tenant scale, when you need replication, or when the index is too big to live on one machine. pgvector is the answer when you want vector search inside an existing Postgres database instead of standing up a separate system.

**`query.py` — retrieval + augmented generation**
- *What:* embed the question → `collection.query(..., n_results=k)` for top-k nearest chunks by embedding similarity → join them into the prompt template → generate.
- *Why this way:* this is RAG's actual definition — Retrieval (vector search) feeding Augmented Generation (the LLM call). The prompt explicitly instructs "answer ONLY from context... say you don't know if it's not there" — without that instruction, the model will happily blend in outside knowledge, which defeats the point of grounding it in *your* documents.
- *Interview angle:* "How do you reduce hallucination in a RAG system?" → the prompt-level "don't guess" instruction is the cheapest lever; stronger levers are citing sources so a human can verify, and RAGAS-style faithfulness evaluation (Module 4/9 — not built yet) that automatically scores whether the answer is actually supported by the retrieved context.

**`chat.py` — why so thin**
- *What:* a plain `input()`/`print()` loop calling `answer()`.
- *Why this way:* "basic chat interface" only needs to prove the pipeline works end-to-end interactively — a web UI is real work (Phase 7, FastAPI) that shouldn't block validating the RAG logic itself. Keeping the interface thin also means it's trivial to swap later (CLI → FastAPI endpoint → web UI) without touching `ingest.py`/`query.py` at all, since they don't know or care how they're being called.

### Verified end-to-end
Ran 3 sample questions through `retrieve()` + `answer()` (see terminal output) — retrieval pulled the right chunks each time, and every answer was correctly grounded in that context (e.g. correctly identified A minor as C major's relative minor, correctly named minor-key progressions from `progressions.md` for a "melancholic piano piece" prompt).

**Not done yet (explicitly deferred, tracked in `CLAUDE.md`):** hybrid search/reranking, query transformation (multi-query/HyDE/step-back), RAGAS evaluation, practice-journal RAG source, structure-aware chunking. These are natural "make it better" follow-ups once the baseline is proven — intentionally not bolted on all at once.

**Next up:** either strengthen this RAG pipeline (better chunking, RAGAS eval) or move to Phase 2 (Spotify tool-calling) — open question for next session.
