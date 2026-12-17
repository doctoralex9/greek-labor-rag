from tokenizers import Tokenizer
"""
we use Tokenizer class from hagging face tokenazires library and .from_pretrained method that creates
tokenizer model, obviously from MiniLM
"""
tokenizer = Tokenizer.from_pretrained("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

"""tokenizer.json, comes configured when we downloaded from hagging face
but for counting, we need it raw (without truncation, which is cutting long text(
at 128 tokens))
"""
tokenizer.no_truncation()

"""
By default, model process several texts at once as a matrix and every row of a matrix must have the same size.  
So, short texts get filled with a special filler token, [PAD], so to have all the same size. We turn it of, 
so every short text keeps, its real length. 
"""
tokenizer.no_padding()
print("truncation:", tokenizer.truncation, "| padding:", tokenizer.padding)


def fixed_size_chunks(text: str, chunk_size: int, overlap: int) -> list[str]:
    """Split text into chunks of chunk_size characters,
    each starting (chunk_size - overlap) characters after the previous one."""
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than 0")
    if overlap < 0:
        raise ValueError("overlap must be non-negative")
    if overlap >= chunk_size:
        raise ValueError("overlap must be less than chunk_size")

    chunks = []

    for start in range(0, len(text), chunk_size - overlap):
        chunk = text[ start : start + chunk_size ]
        chunks.append(chunk)
        if start + chunk_size >= len(text):
            break
    return chunks    


def count_tokens(text: str) -> int:
    return len(tokenizer.encode(text).ids)

if __name__ == "__main__":
    with open("data/first_job.md", encoding="utf-8") as f:
        text = f.read()

    print(f"document: {len(text)} characters, {count_tokens(text)} tokens")
    for size in [300, 500, 800]:
        chunks = fixed_size_chunks(text, chunk_size=size, overlap=size // 5)
        tokens = [count_tokens(c) for c in chunks]
        over = sum(t > 128 for t in tokens)
        print(f"size={size}: {len(chunks)} chunks, max {max(tokens)} tokens, {over} over 128")

    print("\n--- example chunk (size=500) ---")
    print(fixed_size_chunks(text, 500, 100)[3])