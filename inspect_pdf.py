import pymupdf

doc = pymupdf.open("data/first_job.pdf")
for page_no, page in enumerate(doc, 1):
    for block in page.get_text("dict")["blocks"]:
        if block["type"] != 0:
            continue
        for line in block["lines"]:
            spans = line["spans"]
            text = "".join(s["text"] for s in spans)
            if not text.strip():
                continue
            info = [(s["font"][:18], round(s["size"], 1), bool(s["flags"] & 16)) for s in spans[:2]]
            print(f"p{page_no} {info} {text[:4]!r} | {text[:50]}")