import pymupdf

def pdf_to_text(path: str) -> str:
    doc = pymupdf.open(path)
    return "\n".join(page.get_text() for page in doc)

if __name__ == "__main__":
    text = pdf_to_text("data/first_job.pdf")
    with open("data/first_job.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{len(text)} characters")