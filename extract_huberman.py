"""Extraheer 'Andrew Huberman Decoded' uit raw/Books/ en schrijf de
volledige tekst als één Markdown-note naar wiki/sources/huberman-decoded.md.

Generieke, niet-hoofdstuk-gesplitste extractie, naar het patroon van
extract_gpower.py.
"""

import sys

from pdf_helpers import open_pdf, clean_text

PDF_PATH = "raw/Books/Andrew Huberman Decoded (Success Decoded).pdf"
OUT_PATH = "wiki/sources/huberman-decoded.md"

HEADER = """---
source: "Andrew Huberman Decoded"
author: "Success Decoded"
tags: [huberman, neuroscience, health, summary]
---

# Andrew Huberman Decoded

**Author:** Success Decoded

---

"""


def extract_pages(reader):
    """Extraheer en schoon de tekst van elke pagina op, sla lege pagina's over."""
    pages = []
    for page in reader.pages:
        text = page.extract_text() or ""
        text = clean_text(text, normalize_quotes=False)
        if text:
            pages.append(text)
    return pages


def main():
    """Lees de Huberman-PDF en schrijf de volledige tekst als één Markdown-note."""
    try:
        reader = open_pdf(PDF_PATH)
    except FileNotFoundError as e:
        print(f"FOUT: {e}")
        sys.exit(1)

    pages = extract_pages(reader)

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(HEADER)
        f.write("\n\n---\n\n".join(pages))

    print(f"Done: {len(pages)} pages -> {OUT_PATH}")


if __name__ == "__main__":
    main()
