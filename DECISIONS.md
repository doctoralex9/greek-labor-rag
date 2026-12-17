1. Chose FastEmbed, which runs locally on the CPU and doesn't require paid requests like an API embedding model does. It also includes BM25 support and a reranker. Before production, I will compare it with an API-based embedding model on the same set of test questions.

2. Chose to start with the smallest FastEmbed model that supports Greek (`paraphrase-multilingual-MiniLM-L12-v2`). Later, I will compare it with other models. It has a limit of 128 tokens. The chunk size must stay below that; otherwise, I will switch models.

3. The model's vectors are not normalized (norms 3.4–4.8), so I normalize them; the dot product is then cosine similarity. Cross-lingual retrieval works: an English question found the right Greek sentence.

4. PDF extraction

Method: Plain-text extraction (page.get_text()) lost the document's structure: bullets were split from their text, lines were wrapped at page width, and there were no paragraph breaks. To see what the PDF actually contains, I wrote a short inspection script (inspect_pdf.py) that prints, for every line, its font, size, bold flag and PyMuPDF block, and compared its output (inspect.txt) with the PDF itself.

Findings:   

PyMuPDF blocks map one-to-one to paragraphs and bullet items.
Section headings are Aptos Bold 14pt, usually preceded by a Segoe UI Emoji icon (which extracts as a blank space).
Callouts (Tip, Σημαντικό) use the same icon but in regular weight, so the icon alone can't identify a heading.
Subheadings are whole lines in Aptos Bold 11pt with no icon.

Decision: Ingestion works per block and outputs markdown: ## for sections (all text bold, and 14pt or with an icon), ### for subheadings, - for bullets, and one line per paragraph. This lets the recursive chunker split on the document's structure.

Source: "Πρώτη δουλειά", University of the Aegean, May 2026.

5. Fixed-size chunking (baseline)

Method: I split first_job.md (6110 characters, 1681 tokens) into fixed-size character chunks with 20% overlap, and counted the tokens in each chunk with the model's own tokenizer.

Findings:

| Size (characters) | Chunks | Max tokens | Over 128 |
|---|---|---|---|
| 300 | 26 | 100 | 0 |
| 400 | 19 | 127 | 0 |
| 500 | 16 | 150 | 15 |
| 800 | 10 | 233 | 9 |

The tokenizer truncates at 128 tokens by default, so it must be turned off before counting. Otherwise no chunk ever appears to be over the limit.
At size 300, 18 of the 26 chunks start in the middle of a word.

Decision: Use 300 characters with 60 overlap as the baseline. 400 also fits, but only by one token, so another document could go over the limit. Next, I will compare it with recursive chunking, which splits on the document's structure.