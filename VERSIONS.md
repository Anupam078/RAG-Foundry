# RAG-Foundry — Environment Versions

Last verified: 2026-11-28
Environment: Ubuntu under WSL2
Hardware: NVIDIA RTX 2050 (4 GB VRAM), 16 GB RAM

## Python and package tooling

| Component | Minimum / requirement | Installed or locked version | Notes |
|---|---|---|---|
| Python | >= 3.12 for this project | 3.12.3 | Python 3.12 recommended by the learning plan |
| uv | Project environment manager | 0.13.10 | Installed in Ubuntu |
| NumPy | >= 2.5.5 | 2.5.5 | Application dependency |
| Pydantic | >= 2.14.4 | 2.14.4 | Application dependency |
| pytest | >= 9.2.0 | 9.2.0 | Development dependency |

## Infrastructure and AI components

Record each component here when it is configured:

- PostgreSQL:
- pgvector extension:
- Qdrant server image tag and digest:
- Qdrant client:
- Sentence-Transformers:
- Embedding model:
- PyTorch:
- LLM provider/model:

## Reproducibility

- Dependency declarations: pyproject.toml
- Exact Python package resolution: uv.lock
- Setup command: uv sync
- Test command: uv run pytest -q

For infrastructure, record the image tag and digest where available.
For version-sensitive components, record the official source and date checked.

Qdrant container tag: qdrant/qdrant:v1.20.2
Observed server version: 1.20.2
Health endpoint: PASS
