"""Extraheer de G*Power 3.1 Manual uit raw/Books/GPowerManual.pdf en
schrijf de volledige tekst als één Markdown-note naar
wiki/sources/gpower-manual.md.
"""

import sys

from pdf_helpers import open_pdf, clean_text

PDF_PATH = "raw/Books/GPowerManual.pdf"
OUT_PATH = "wiki/sources/gpower-manual.md"

HEADER = """---
source: "G*Power 3.1 Manual"
author: "Faul, Erdfelder, Lang, Buchner"
tags: [gpower, power-analysis, statistics, tools]
---

# G*Power 3.1 Manual

**Software:** G*Power 3.1 (gratis downloaden via uni.de)
**Relevantie:** Praktische handleiding voor power-analyse berekeningen; gebruik naast [[sample-size-statistical-power]]

Meest gebruikte tests voor marketingonderzoek:
- **t-test** (twee onafhankelijke groepen) → Cohen Ch. 2, effect size *d*
- **Correlatie** (Pearson r) → Cohen Ch. 3, effect size *r*
- **ANOVA** → Cohen Ch. 8, effect size *f*
- **Regressie** (F-test op R²) → Cohen Ch. 9, effect size *f²*

Zie ook: [[cohen-power/README]] | [[sample-size-statistical-power]]

---

"""


def extract_pages(reader):
    """Extraheer en schoon de tekst van elke pagina op, sla lege pagina's over.

    In tegenstelling tot extract_cohen.py worden aanhalingstekens hier NIET
    genormaliseerd, om de bestaande output van gpower-manual.md ongewijzigd
    te laten.
    """
    pages = []
    for page in reader.pages:
        text = page.extract_text() or ""
        text = clean_text(text, normalize_quotes=False)
        if text:
            pages.append(text)
    return pages


def main():
    """Lees de G*Power-PDF en schrijf de volledige tekst als één Markdown-note."""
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
