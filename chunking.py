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

    for start in range(0, len(text), chunk_size-overlap):
        chunk = text[start : start + chunk_size]
        chunks.append(chunk)
        if start + chunk_size >= len(text): 
            break
    return chunks 

if __name__ == "__main__":
    print(fixed_size_chunks("abcdefghij", chunk_size=4, overlap=1))
    