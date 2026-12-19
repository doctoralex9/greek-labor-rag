# Greek Labor Rights RAG

A retrieval-augmented generation (RAG) system that answers questions about Greek labor rights (leave, overtime, dismissals) from public Greek-language documents, served through a FastAPI backend with JWT authentication.

> **Status: work in progress.** Built step by step as a hands-on study of retrieval techniques. Every technical choice is recorded, with the reasoning and the measured results, in [`DECISIONS.md`](DECISIONS.md).

## Why this project

Most RAG tutorials use English text and a single chunking strategy. This project works with real Greek legal and guidance documents and measures each retrieval technique on the same test set, so every design decision is backed by numbers:

- multilingual embeddings for Greek text, including cross-lingual queries (English question, Greek source)
- chunking strategies sized against the embedding model's token limit
- hybrid search (dense vectors + BM25) and reranking
- an authenticated API in front of the retrieval pipeline

## Stack

| Area | Tools |
|---|---|
| Language and packaging | Python 3.12, [uv](https://docs.astral.sh/uv/) |
| Embeddings and reranking | [FastEmbed](https://github.com/qdrant/fastembed) (runs locally on CPU) |
| Vector store | [Qdrant](https://qdrant.tech/) (local mode) |
| PDF extraction | PyMuPDF |
| LLM | Anthropic Claude API |
| API | FastAPI, PyJWT, pwdlib (Argon2) |

## Roadmap

- [x] **Step 1:** Basic retrieval with a multilingual embedding model and cosine similarity
- [ ] **Step 2:** PDF ingestion and chunking (fixed-size and recursive), with token counts per chunk
- [ ] **Step 3:** Retrieval test set and hit-rate evaluation
- [ ] **Step 4:** Contextual chunk enrichment
- [ ] **Step 5:** Qdrant with metadata filtering and hybrid search (dense + BM25)
- [ ] **Step 6:** Reranking with a cross-encoder
- [ ] **Step 7:** Query transformation for follow-up questions
- [ ] **Step 8:** FastAPI service with JWT authentication (`/auth/register`, `/auth/login`, `/documents`, `/ask`)
- [ ] **Step 9 (optional):** Agentic retrieval, where the model calls search as a tool

## Getting started

Requires Python 3.12 and [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
git clone https://github.com/doctoralex9/greek-labor-rag.git
cd greek-labor-rag
uv sync
```

Create a `.env` file in the project root:

```
ANTHROPIC_API_KEY=your-key-here
```

The key is only needed from Step 4 onward; retrieval runs without it. Run the current step:

```bash
uv run main.py
```

The first run downloads the embedding model (about 220 MB).

## Project structure

```
.
├── data/              # source documents (PDF) and extracted markdown
├── ingest.py          # converts a PDF to structured markdown
├── chunking.py        # fixed-size chunking and token counts
├── test_chunking.py   # tests for the chunking functions
├── main.py            # Step 1 demo: semantic search over sample sentences
├── DECISIONS.md       # technical decisions, reasoning and measured results
├── pyproject.toml
└── uv.lock
```

## Data sources

All documents are publicly available. Labor law changes over time, so the test set checks what these specific documents say, not what the law says today. The date of each document is recorded in `DECISIONS.md`.

- University of the Aegean, Career Office: *Πρώτη δουλειά; Όσα πρέπει να ξέρεις για τα εργασιακά σου δικαιώματα* ([PDF](https://career.aegean.gr/wp-content/uploads/2026/05/Πρώτη-δουλειά_-σύντομος-οδηγός.pdf))
- Hellenic Labour Inspectorate: guide on labor disputes ([PDF](https://www.hli.gov.gr/wp-content/uploads/2023/09/ΟΔΗΓΟΣ-ΕΡΓΑΤΙΚΩΝ-ΔΙΑΦΟΡΩΝ-09.2023.pdf))
- gov.gr: terms and conditions of employment ([web](https://www.gov.gr/el/sdg/work-and-retirement/terms-and-conditions-of-employment))

## Disclaimer

This is a learning project, not legal advice. Answers may be incomplete or out of date. For a real labor issue, contact the Hellenic Labour Inspectorate or a lawyer.
