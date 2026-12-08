1. Chose FastEmbed, which runs locally on the CPU and doesn't require paid requests like an API embedding model does. It also includes BM25 support and a reranker. Before production, I will compare it with an API-based embedding model on the same set of test questions.

2. Chose to start with the smallest FastEmbed model that supports Greek (`paraphrase-multilingual-MiniLM-L12-v2`). Later, I will compare it with other models. It has a limit of 128 tokens. The chunk size must stay below that; otherwise, I will switch models.

3. The model's vectors are not normalized (norms 3.4–4.8), so I normalize them; the dot product is then cosine similarity. Cross-lingual retrieval works: an English question found the right Greek sentence.