# Greek Labor Rights RAG: notes for Claude Code

## What this project is
A learning project: a RAG system over Greek labor-rights documents, built step by step to practise embeddings, chunking, hybrid search, reranking and a FastAPI backend with JWT auth. The goal is for me (Alex) to understand and be able to explain every part in an interview, not just to have working code.

See `README.md` for the roadmap and `DECISIONS.md` for every technical decision so far.

## How to work with me
- **Learning mode for core logic.** For chunking functions, retrieval and scoring, evaluation, and JWT auth: do not write the implementation for me. Explain the concept, give hints or a skeleton with blanks, and review what I write. Write it only if I explicitly ask.
- **Boilerplate is fine.** Setup, file I/O, library calls I don't need to learn (e.g. PDF parsing internals), and fixing typos or imports: you can write these directly.
- **Explain your decisions.** When you choose a model, parameter, library or approach, say why in one or two sentences, so I can record it in `DECISIONS.md`.
- **Edit files in place.** Show me the diff; never duplicate a function or block in a file.
- **Run the tests** (`uv run test_chunking.py`) after any change to `chunking.py`.

## Project facts
- Windows, PowerShell, Python 3.12, `uv` for packages (`uv add`, `uv run`). Never use `pip` directly.
- Embedding model: `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` via FastEmbed. **128-token input limit**; anything beyond is silently ignored.
- Its Hugging Face tokenizer truncates at 128 by default: call `no_truncation()` and `no_padding()` before counting tokens.
- Vectors from this model are not normalized; normalize before using the dot product as cosine similarity.
- Source documents are in `data/`. `ingest.py` converts PDFs to markdown (`##` sections, `###` subheadings, `-` bullets) using PyMuPDF block extraction.
- Labor law changes over time: tests check what the documents say, not current law.
- No Anthropic API credit yet: steps up to evaluation are retrieval-only.

## Don't
- Don't commit `.env`, `inspect_pdf.py` or `inspect.txt`.
- Don't add dependencies without telling me why.