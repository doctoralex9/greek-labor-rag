"""Convert a PDF into markdown that keeps its structure.

Output rules (based on inspecting data(first inspect.txt)/first_job.pdf):
- each PDF text block becomes one element (blocks are paragraphs or bullet items)
- a block whose text is all bold becomes a heading:
    size >= 13pt, or preceded by an emoji icon  -> "## "  (section)
    otherwise                                   -> "### " (subheading)
- a block that starts with a "•" becomes a "- " bullet
- everything else is a paragraph, with its wrapped lines joined into one line
- consecutive headings of the same level are merged (the two-line title)
"""

import re
import pymupdf

BULLET = "•"
SECTION_SIZE = 13


def is_bold(span: dict) -> bool:
    return bool(span["flags"] & 16) or "Bold" in span["font"]


def join_lines(lines: list[str]) -> str:
    text = ""
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if not text:
            text = line
        elif text.endswith("-") and line[0].isdigit():
            text += line  # "11-" + "11-2025" -> "11-11-2025"
        else:
            text += " " + line
    return re.sub(r"\s+", " ", text).strip()


def block_to_element(block: dict) -> tuple[str, str] | None:
    lines, spans, has_icon = [], [], False
    for line in block["lines"]:
        parts = []
        for span in line["spans"]:
            if "Emoji" in span["font"]:
                has_icon = True  # the icon extracts as a blank space, drop it
                continue
            parts.append(span["text"])
            if span["text"].strip():
                spans.append(span)
        lines.append("".join(parts))

    text = join_lines(lines)
    if not text:
        return None

    if text.startswith(BULLET):
        return "bullet", text.lstrip(BULLET).strip()

    if all(is_bold(s) for s in spans):
        size = max(s["size"] for s in spans)
        level = "##" if size >= SECTION_SIZE or has_icon else "###"
        return level, text

    return "paragraph", text


def pdf_to_markdown(path: str) -> str:
    elements: list[tuple[str, str]] = []
    for page in pymupdf.open(path):
        for block in page.get_text("dict")["blocks"]:
            if block["type"] != 0:  # skip images
                continue
            element = block_to_element(block)
            if element is None:
                continue
            kind, text = element
            if elements and kind.startswith("#") and elements[-1][0] == kind:
                elements[-1] = (kind, elements[-1][1] + " " + text)
            else:
                elements.append(element)

    # Paragraphs and headings are separated by a blank line.
    # Consecutive bullets stay together as one list.
    out = ""
    previous = None
    for kind, text in elements:
        line = f"- {text}" if kind == "bullet" else (text if kind == "paragraph" else f"{kind} {text}")
        if previous is None:
            out = line
        elif kind == "bullet" and previous == "bullet":
            out += "\n" + line
        else:
            out += "\n\n" + line
        previous = kind
    return out + "\n"


if __name__ == "__main__":
    markdown = pdf_to_markdown("data/first_job.pdf")
    with open("data/first_job.md", "w", encoding="utf-8") as f:
        f.write(markdown)
    print(f"{len(markdown)} characters written to data/first_job.md")