# Session 0.3 — Environment Smoke Evidence

## Verified
- WSL2 and Docker Desktop available
- Python 3.12.3 through uv
- uv lock --check passed
- pytest: 12 passed
- pre-commit secret scan passed
- .env is ignored by Git
- PostgreSQL + pgvector 0.8.7:
  - vector extension version verified
  - SELECT '[1,2,3]'::vector passed
- Qdrant 1.20.2:
  - server version verified
  - health endpoint passed

## Deferred — Not Yet Passed
- Sentence-Transformers embedding smoke test
- CUDA/CPU model execution smoke test
- One LLM generation call

Reason: avoid heavyweight model installation during environment setup.
These checks will be completed when the curriculum reaches model integration.
CPU execution is the fallback; no local LLM is required at this stage.

## Reproducibility
- Dependencies are managed with uv and uv.lock.
- PostgreSQL and Qdrant use separate Compose profiles.
- Do not run both database services simultaneously on this 16 GB machine.
- Secrets belong in .env, never in Git.
