# RAG Engineering Mastery — Learning Continuity Summary

## 1. Progress Overview

- **Session 0.1:** RAG Foundations — completed
- **Session 0.2:** Retrieval Maths & Python Toolkit — completed
- **Session 0.3:** Environment, Repository & Smoke Tests — infrastructure setup documented; model-related smoke checks deferred
- **Next session:** Session 1.1 — Extracting Text from PDFs, HTML & DOCX

---

## 2. Session 0.1 — RAG Foundations

### Concepts covered

- Why LLMs can hallucinate, have knowledge limitations, and lack access to private or frequently changing information.
- What Retrieval-Augmented Generation (RAG) is and the problem it solves.
- The distinction between parametric knowledge stored in model weights and non-parametric knowledge supplied through retrieval.
- The two major RAG workflows:

  **Offline indexing pipeline:**
  Load → Clean → Chunk → Embed → Index

  **Online query pipeline:**
  Embed query → Retrieve → Assemble context → Generate answer

- How later RAG components connect to the overall architecture.
- Why RAG does not eliminate hallucinations; it provides relevant evidence and makes answers more verifiable.
- Why RAG is not simply “a vector database plus an LLM.”

### Required deliverable

- A one-page architecture diagram in `docs/rag-map.md`.
- The diagram should show both pipelines and at least five labelled failure points.

### Completion evidence

Session 0.1 was marked completed in the learning progress.

The exact final contents and assessment evidence for `docs/rag-map.md` should be verified from the repository rather than assumed.

---

## 3. Session 0.2 — Retrieval Maths & Python Toolkit

### Concepts covered

- Vectors as points or directions.
- Dot product as a measure of weighted agreement.
- L2 norm and vector normalization.
- Unit vectors and why normalization matters.
- NumPy broadcasting and matrix-vector multiplication.
- Shape reasoning:

  `(n, d) @ (d,) → (n,)`

- Vectorized scoring versus Python loops.
- `argsort` versus `argpartition` for top-k selection.
- Python type hints and Pydantic data models.

### Implementations and deliverables

- `src/rag/models.py`
- `src/rag/mathutil.py`
- Reusable `Chunk`, `Document`, and `SearchHit` Pydantic models.
- Vector normalization and top-k utility functions.
- Unit tests.

### Demonstrated progress

- Implemented vector operations and retrieval-math utilities.
- Practised normalization, vectorized scoring, and partial sorting.
- Worked with Pydantic models and tests.
- **12 tests passed** in the recorded work.

### Important understanding to retain

- A dot product between unit vectors is bounded by `[-1, 1]`.
- Normalization makes vector magnitudes comparable when using cosine similarity through dot products.
- Vectorized NumPy operations avoid much of the overhead of Python-level loops.
- `argpartition` can identify top-k candidates without fully sorting every score.

---

## 4. Session 0.3 — Environment, Repository & Smoke Tests

### Environment

- Windows laptop using Ubuntu WSL for development.
- Python managed with `uv`.
- Python version verified: **3.12.3**.
- Repository: `RAG-Foundry`
- Working directory:

  `/home/anupam/projects/RAG-Foundry`

- GitHub repository:

  `https://github.com/Anupam078/RAG-Foundry.git`

### Infrastructure verified

- WSL2 and Docker Desktop.
- Repository structure and development environment.
- `uv.lock` and environment reproducibility checks.
- PostgreSQL with pgvector:
  - pgvector extension version verified as **0.8.7**.
  - Vector query tested.
- Qdrant:
  - Server version verified as **1.20.2**.
  - Health endpoint checked.
- Secret hygiene:
  - `.env` ignored by Git.
  - `.env.example` and secret-scanning practices documented.
- Pytest result: **12 passed**.
- Smoke-test documentation reviewed and formatted.

### Documentation

- `docs/session-0.3-smoke.md`

The document records verified infrastructure checks, reproducibility guidance, and deferred checks.

### Deferred — not yet passed

The following model-related checks remain incomplete:

- Sentence-Transformers embedding execution.
- CUDA/CPU model execution.
- One LLM generation call.

These were deliberately deferred to avoid installing heavyweight ML dependencies before the curriculum requires them.

**Do not report the entire Session 0.3 smoke suite as fully passed.** The infrastructure checks are verified; model-related checks remain deferred.

### Environment decisions

- Use `uv` and the committed lockfile for reproducibility.
- Keep secrets in `.env`; never commit API keys.
- Use Docker Compose profiles to avoid running PostgreSQL and Qdrant concurrently when unnecessary.
- Respect the laptop's 16 GB RAM and 4 GB VRAM.
- Avoid unnecessary PyTorch, CUDA, or local LLM installations during early sessions.

---

## 5. Current Strengths and Areas to Reinforce

### Progress demonstrated

- Basic RAG architecture and data flow.
- Vector operations and similarity-related mathematics.
- NumPy vectorization and shape reasoning.
- Pydantic models and unit testing.
- Reproducible Python environment setup.
- PostgreSQL/pgvector and Qdrant infrastructure checks.
- Git and repository-based engineering workflow.

### Continue reinforcing

- Explain the complete RAG pipeline without notes.
- Predict NumPy operation shapes before executing them.
- Explain normalization and dot-product similarity from first principles.
- Diagnose shape and dtype errors independently.
- Keep infrastructure verification separate from model execution verification.

---

## 6. Repository and Environment Reference

- Repository: `RAG-Foundry`
- WSL path: `/home/anupam/projects/RAG-Foundry`
- Session 0.3 documentation: `docs/session-0.3-smoke.md`
- Session 0.1 expected architecture file: `docs/rag-map.md`
- Session 0.2 expected implementation files:
  - `src/rag/models.py`
  - `src/rag/mathutil.py`

Verify file existence and Git status before relying on these as committed artifacts.

---

## 7. Exact Next Action

Begin **Session 1.1: Extracting Text from PDFs, HTML & DOCX**.

Before teaching, read the exact Session 1.1 section from the canonical curriculum file.

Follow the official objectives, subtopics, practical requirements, deliverables, assessment, and completion criteria. Start with orientation and proceed in manageable teaching sections.

Do not jump ahead to Session 1.2.

---

## 8. Continuity Reminder

The purpose of this summary is to preserve learning progress, not to claim mastery beyond demonstrated evidence.

Session 0.3 model checks remain deferred. Session 0.1 artifact evidence should be verified from the repository.

Continue using the Project Instructions as the authoritative teaching and mentoring rules.
