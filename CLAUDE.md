# Cadence — AI Engineering Learning Project
### Instructions & Reference Doc (as of Aug 2026)

This is the living spec for learning AI engineering by building one real project — **Cadence**, an AI Music Companion. Use this as project context in Claude Code. Check boxes off as you complete them.

---

## 1. Learner Profile

- **Background:** CS degree / software engineering experience (Python, REST APIs, system design fundamentals, Git, SQL, Docker already known — skip re-teaching these)
- **Goal:** Break into an AI engineering role as efficiently as possible
- **Learning style:** Build-first, learn-by-doing — minimize pure theory, maximize shipped code
- **Timeline:** ~3–4 months of focused study to be job-ready on core skills; the Cadence project itself is **open-ended** and will keep growing in scope
- **Domain:** Music — used to play piano, still plays sometimes but rusty; interested in discovery, theory, practice, and live music culture equally
- **Ambition:** Cadence should be architected with real multi-user product potential in mind, not just a solo script
- **Budget:** stay as close to $0 as possible throughout — prefer free tiers/open-source/local options over paid APIs (Gemini/Groq free tiers, local embeddings, local Chroma, LangSmith free tier, local LoRA/free Colab, free-tier hosting); only spend once the project is good enough to consider scaling into a real product

### Market reality (keep in view while job-hunting)
- Only ~2.5% of AI engineering postings target 0–2 years experience; most want 2–6 years
- Don't restrict search to "junior AI engineer" titles — general SWE roles doing AI feature work are a much bigger, less competitive pool given your background
- The market is saturated with "thin wrappers over GPT/Claude" — differentiate by building real orchestration, memory, and production systems (which is exactly what Cadence is designed to force you to do)
- Junior-specific AI talent supply is relatively less squeezed than senior/specialist supply — specialize rather than staying a generalist

---

## 2. Compressed Roadmap (CS/SWE background)

- **Weeks 1–2:** LLM API fluency — OpenAI/Anthropic SDKs, structured outputs, tool calling, streaming, token/cost tradeoffs
- **Weeks 3–6:** RAG done properly — chunking, embeddings, vector DB, hybrid search, reranking, RAGAS eval (not a toy "chat with a PDF" demo)
- **Weeks 7–10:** Agents + MCP — LangGraph, tool-calling patterns, memory design, at least one real MCP server
- **Weeks 11–14:** Production & LLMOps — FastAPI, Docker, real deployment, observability (LangSmith), guardrails, fine-tuning literacy (LoRA/QLoRA)
- **Ongoing:** Portfolio work, one open-source contribution (LangChain / LlamaIndex / vLLM), system design practice

---

## 3. Full Syllabus

Priority tags: **[Core]** = don't skip · **[Useful]** = do if time allows · **[Optional]** = nice-to-have

### Module 0 — Prereqs *(quick pass — mostly already known)*
- [ ] Python: async/await, typing, packaging, virtual envs
- [ ] REST API design, JSON schemas
- [ ] Git/GitHub workflows
- [ ] SQL (joins, indexing, query optimization)
- [ ] Docker basics
- [ ] Cloud fundamentals (AWS/GCP/Azure — compute, storage, IAM)

### Module 1 — Applied ML foundations **[Useful, keep light]**
- [ ] Supervised vs. unsupervised learning
- [ ] Train/test/validation splits, cross-validation
- [ ] Regression, classification, decision trees, ensembles (random forest, XGBoost)
- [ ] Clustering (k-means), dimensionality reduction (PCA)
- [ ] Evaluation metrics: precision/recall/F1, ROC-AUC, confusion matrix
- [ ] scikit-learn hands-on

### Module 2 — Deep learning & transformer internals **[Core]**
- [ ] Neural net basics: forward/backprop, activation functions, loss functions
- [ ] Optimization: gradient descent, Adam, learning rate scheduling
- [ ] Tokenization (BPE), embeddings, positional encoding
- [ ] Self-attention, multi-head attention, transformer architecture end-to-end
- [ ] Pretraining vs. fine-tuning vs. inference

### Module 3 — LLM engineering fundamentals **[Core]**
- [x] LLM APIs (OpenAI, Anthropic, open models via Groq/Together/Ollama) — done via Gemini free tier, `lessons/lesson_00_llm_basics.py`
- [ ] Prompting: zero/few-shot, chain-of-thought, system prompts
- [x] Structured outputs (JSON mode, Pydantic schemas)
- [x] Function/tool calling
- [ ] Context window management, token/cost economics
- [ ] Model comparison: latency, cost, quality tradeoffs

### Module 4 — RAG (Retrieval-Augmented Generation) **[Core]**
- [x] Document loading & chunking strategy — fixed-size baseline, `src/cadence/rag/ingest.py`
- [x] Embedding model selection — local `sentence-transformers` (`all-MiniLM-L6-v2`)
- [x] Vector databases: Chroma (local), Pinecone/Qdrant/Weaviate/pgvector (production)
- [ ] Hybrid search (vector + keyword), reranking
- [ ] Query transformation: multi-query, RAG fusion, decomposition, step-back, HyDE
- [ ] RAG evaluation: RAGAS, faithfulness, relevance, groundedness
- [ ] Multi-document / multi-tenant RAG patterns

### Module 5 — Agents & orchestration **[Core]**
- [ ] Agent architectures: ReAct, plan-and-execute, reflection/self-critique
- [ ] Tool-calling patterns and error handling
- [ ] Frameworks: LangGraph (production standard), CrewAI, AutoGen, Semantic Kernel, OpenAI Agents SDK, PydanticAI
- [ ] Multi-agent supervisor pattern
- [ ] Memory design: conversation, entity, long-term/external memory stores
- [ ] State management, checkpointing, human-in-the-loop approval gates

### Module 6 — MCP (Model Context Protocol) **[Core — differentiator]**
- [ ] MCP architecture: servers, clients, tools, resources
- [ ] Build an MCP server exposing a real tool/data source
- [ ] Connect MCP servers to agent frameworks
- [ ] Note: still a rare skill among junior candidates — worth prioritizing

### Module 7 — Fine-tuning & model customization **[Useful]**
- [ ] When to fine-tune vs. prompt vs. RAG (decision framework)
- [ ] LoRA, QLoRA, PEFT
- [ ] Dataset prep and formatting
- [ ] Serving fine-tuned/open-weight models: vLLM, Hugging Face, Ollama
- [ ] RLHF/DPO — conceptual understanding only

### Module 8 — Production / LLMOps **[Core]**
- [ ] Wrap AI systems in FastAPI
- [ ] Containerize and deploy (Docker → cloud)
- [ ] Observability/tracing: LangSmith or equivalent
- [ ] Semantic caching, rate limiting, cost monitoring
- [ ] Guardrails: input/output filtering, PII redaction, prompt-injection defenses
- [ ] CI/CD adapted for AI systems (prompt versioning, model version pinning)

### Module 9 — Evaluation & testing **[Core]**
- [ ] Golden datasets and regression testing for prompts
- [ ] Automated eval pipelines
- [ ] A/B testing and human-in-the-loop evaluation
- [ ] Debugging silent failures (hallucination, retrieval drift, tool-call errors)

### Module 10 — System design **[Core]**
General:
- [ ] Load balancing, caching layers, database sharding/replication
- [ ] Message queues, CAP theorem, consistency models
- [ ] API rate limiting, horizontal vs. vertical scaling

AI-specific:
- [ ] Designing a RAG system at scale (ingestion pipeline, index refresh, multi-tenant isolation)
- [ ] Designing a multi-agent system (orchestration, failure isolation, retries)
- [ ] Cost-optimized inference architecture (model routing, caching, batching)
- [ ] Designing for LLM latency/throughput under load

### Module 11 — Security & responsible AI **[Useful]**
- [ ] Prompt injection and jailbreak defenses
- [ ] Data leakage risks in RAG pipelines
- [ ] Bias/fairness basics

### Module 12 — Portfolio & job readiness **[Core, ongoing]**
- [ ] 3–5 substantial projects (Cadence as flagship)
- [ ] One open-source contribution (LangChain, LlamaIndex, or vLLM)
- [ ] System design mock interviews
- [ ] Behavioral interview prep (STAR method, SWE background as bridge story)

---

## 4. Flagship Project: Cadence — AI Music Companion

### Concept
One system that touches nearly every module above — discovery + practice + theory + live music, built around a real hobby (piano) with genuine multi-user product potential.

### Tech stack & APIs
- **Music data:** Spotify Web API (OAuth, playlists, audio features), Last.fm, MusicBrainz
- **Concerts:** Ticketmaster / Songkick / Bandsintown
- **Audio analysis:** librosa (pitch/timing feedback for piano practice)
- **LLMs:** OpenAI / Anthropic APIs
- **RAG:** Chroma (dev) → Pinecone/Qdrant (prod), RAGAS for eval
- **Agents:** LangGraph (core), MCP servers per integration
- **Fine-tuning:** LoRA/QLoRA/PEFT on taste/recommendation data
- **Serving:** FastAPI, Docker
- **Observability:** LangSmith or equivalent

### Phase 1 — Knowledge chatbot *(Modules 3, 4)*
- [x] RAG over music theory reference (scales, chords, progressions)
- [ ] RAG over your own practice journal entries — deferred until real journal entries exist
- [x] Basic chat interface

### Phase 2 — Real tool-calling *(Module 3)*
- [ ] Spotify OAuth integration
- [ ] Last.fm integration
- [ ] Playlist creation/editing via tool calls
- [ ] Pull audio features (tempo, key, energy) from listening history

### Phase 3 — Piano companion *(personal/audio layer)*
- [ ] Practice log tracker (pieces, sessions, notes)
- [ ] Record yourself playing → librosa pitch/timing analysis
- [ ] Feedback loop tracking improvement over time

### Phase 4 — Multi-agent orchestra *(Modules 5, 6)*
- [ ] Discovery Agent
- [ ] Theory Tutor Agent
- [ ] Concert Scout Agent (Ticketmaster/Songkick/Bandsintown)
- [ ] Practice Coach Agent
- [ ] Supervisor Agent routing/composing requests
- [ ] Each integration built as its own MCP server

### Phase 5 — Autonomous agent *(Module 5 advanced, Module 9)*
- [ ] Scheduled background agent (tracks new releases, updates taste profile)
- [ ] Proactive weekly digest (playlist + practice plan)
- [ ] State persistence
- [ ] Eval loop to prevent autonomous drift

### Phase 6 — Fine-tuning *(Module 7)*
- [ ] Fine-tune embedding/classifier on your own taste data
- [ ] Optional: LoRA fine-tune for the Theory Tutor's teaching persona

### Phase 7 — Production hardening *(Modules 8, 9, 10, 11)*
- [ ] Multi-tenant auth (per-user Spotify connection)
- [ ] Observability, guardrails, rate limiting
- [ ] Prompt-injection defense on ingested web content
- [ ] System design doc: scaling to 10K users
- [ ] CI/CD, cloud deployment

---

## 5. How to use this doc in Claude Code

- Keep this file at the project root as `instructions.md` (or rename to `CLAUDE.md` for automatic context loading)
- Update checkboxes as modules/phases complete — treat it as the living spec
- Suggested first task: **scaffold Phase 1** — repo structure, RAG pipeline, first working chatbot
- Revisit Section 1 (market reality) periodically alongside project work, not just at the end
