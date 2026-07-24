"""Extraheer Cohen's 'Statistical Power Analysis for the Behavioral
Sciences' uit raw/Books/CohenPower.pdf en splits per hoofdstuk naar
Markdown-notes in wiki/sources/cohen-power/, inclusief een index-README.
"""

import re
import os
import sys

from pdf_helpers import open_pdf, clean_text

PDF_PATH = "raw/Books/CohenPower.pdf"
OUT_DIR = "wiki/sources/cohen-power"

CHAPTERS = [
    (1,  "The Concepts of Power Analysis"),
    (2,  "The t Test for Means"),
    (3,  "The Significance of a Product Moment rs"),
    (4,  "Differences between Correlation Coefficients"),
    (5,  "The Test that a Proportion is .50 and the Sign Test"),
    (6,  "Differences between Proportions"),
    (7,  "Chi-Square Tests for Goodness of Fit and Contingency Tables"),
    (8,  "The Analysis of Variance and Covariance"),
    (9,  "Multiple Regression and Correlation Analysis"),
    (10, "Set Correlation and Multivariate Methods"),
    (11, "Some Issues in Power Analysis"),
    (12, "Computational Procedures"),
]

def is_chapter_start(text, chapter_num):
    """Bepaal of de opgeschoonde paginatekst het begin van chapter_num is.

    Elk hoofdstuk heeft eigen OCR-eigenaardigheden (zie inline commentaar
    per geval), dus dit is geen generieke regex maar per hoofdstuk maatwerk.
    """
    # Only match within the first 100 chars of the page.
    # Each chapter has OCR quirks handled individually.
    head = text[:100]
    if chapter_num == 1:
        # "CHAPTER \nThe Concepts of Power Analysis" — no number
        return bool(re.match(r'CHAPTER\s*\nThe Concepts of Power', text))
    if chapter_num == 8:
        # "CHAPTER 8" appears mid first line due to layout
        return bool(re.search(r'CHAPTER\s+8\b', head))
    if chapter_num == 9:
        # "CHAPTER \nMultiple Regression" — number appears later as "9."
        return bool(re.match(r'CHAPTER\s*\nMultiple Regression', text))
    if chapter_num == 11:
        # OCR renders "11" as "I I"
        return bool(re.search(r'CHAPTER\s+I\s*I\b', head))
    return bool(re.match(rf'CHAPTER\s+{chapter_num}\b', text))

def extract_all_pages(reader):
    """Extraheer en schoon de tekst van elke pagina in de PDF op.

    Geeft een lijst van (pagina_index, opgeschoonde_tekst) terug, in
    volgorde en zonder pagina's over te slaan (ook lege pagina's blijven
    staan, nodig om hoofdstukgrenzen correct te kunnen matchen).
    """
    pages = []
    for i, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        pages.append((i, clean_text(text, normalize_quotes=True)))
    return pages

def split_into_chapters(pages):
    """Zoek voor elk hoofdstuk in CHAPTERS de eerste pagina-index waar het begint.

    Geeft een dict {hoofdstuknummer: start_page_index} terug.
    """
    chapter_boundaries = {}  # chapter_num -> start_page_index

    for i, (page_num, text) in enumerate(pages):
        for ch_num, _ in CHAPTERS:
            if ch_num not in chapter_boundaries and is_chapter_start(text, ch_num):
                chapter_boundaries[ch_num] = i
                print(f"  Chapter {ch_num} detected at PDF page {page_num + 1}")

    return chapter_boundaries

def build_chapter_content(pages, boundaries):
    """Voeg de paginateksten per hoofdstuk samen tot doorlopende content.

    Elk hoofdstuk loopt van zijn eigen start_idx tot de start_idx van het
    volgende hoofdstuk (of het einde van de PDF voor het laatste hoofdstuk).
    """
    sorted_chapters = sorted(boundaries.items())
    chapter_texts = {}

    for idx, (ch_num, start_idx) in enumerate(sorted_chapters):
        if idx + 1 < len(sorted_chapters):
            end_idx = sorted_chapters[idx + 1][1]
        else:
            end_idx = len(pages)

        text_parts = [text for _, text in pages[start_idx:end_idx] if text]
        chapter_texts[ch_num] = "\n\n".join(text_parts)

    return chapter_texts

def slugify(title):
    """Zet een hoofdstuktitel om naar een bestandsnaam-vriendelijke slug."""
    title = title.lower()
    title = re.sub(r'[^a-z0-9\s]', '', title)
    title = re.sub(r'\s+', '-', title.strip())
    return title

def write_chapter_note(out_dir, ch_num, title, content):
    """Schrijf een hoofdstuk weg als Markdown-note met frontmatter.

    Geeft de bestandsnaam terug (relatief aan out_dir).
    """
    slug = slugify(title)
    filename = f"ch{ch_num:02d}-{slug}.md"
    filepath = os.path.join(out_dir, filename)

    frontmatter = f"""---
source: "Statistical Power Analysis for the Behavioral Sciences"
author: "Jacob Cohen"
chapter: {ch_num}
title: "{title}"
tags: [cohen, power-analysis, statistics]
---

# Chapter {ch_num}: {title}

"""
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(frontmatter + content)

    return filename

def write_index_note(out_dir, chapters_written):
    """Schrijf een README.md met een overzicht (index) van alle hoofdstukken."""
    filepath = os.path.join(out_dir, "README.md")
    lines = [
        "---",
        'source: "Statistical Power Analysis for the Behavioral Sciences"',
        'author: "Jacob Cohen"',
        "tags: [cohen, power-analysis, statistics]",
        "---",
        "",
        "# Cohen – Statistical Power Analysis for the Behavioral Sciences (2nd ed.)",
        "",
        "**Author:** Jacob Cohen  ",
        "**Edition:** Second Edition  ",
        "**Publisher:** Lawrence Erlbaum Associates  ",
        "",
        "## Chapters",
        "",
    ]
    for ch_num, title, filename in chapters_written:
        lines.append(f"- [[{filename[:-3]}|Chapter {ch_num}: {title}]]")

    lines += [
        "",
        "## Key concepts",
        "",
        "- [[sample-size-statistical-power]]",
        "- [[experimental-design]]",
        "- Effect size indices: *d*, *r*, *q*, *g*, *h*, *w*, *f*, *f²*",
    ]

    with open(filepath, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

def main():
    """Lees de Cohen-PDF, splits op hoofdstuk en schrijf Markdown-notes weg
    naar OUT_DIR (inclusief een index-README)."""
    os.makedirs(OUT_DIR, exist_ok=True)

    print(f"Reading {PDF_PATH}...")
    try:
        reader = open_pdf(PDF_PATH)
    except FileNotFoundError as e:
        print(f"FOUT: {e}")
        sys.exit(1)

    print(f"Total pages: {len(reader.pages)}")
    pages = extract_all_pages(reader)

    print("\nDetecting chapter boundaries...")
    boundaries = split_into_chapters(pages)

    if not boundaries:
        print("WARNING: No chapter boundaries detected. Saving full text as single file.")
        full_text = "\n\n".join(t for _, t in pages if t)
        with open(os.path.join(OUT_DIR, "full-text.md"), "w", encoding="utf-8") as f:
            f.write(full_text)
        return

    print(f"\nFound {len(boundaries)} chapters. Extracting content...")
    chapter_texts = build_chapter_content(pages, boundaries)

    chapters_written = []
    for ch_num, title in CHAPTERS:
        if ch_num not in chapter_texts:
            print(f"  Skipping chapter {ch_num} (not found)")
            continue
        filename = write_chapter_note(OUT_DIR, ch_num, title, chapter_texts[ch_num])
        chapters_written.append((ch_num, title, filename))
        word_count = len(chapter_texts[ch_num].split())
        print(f"  Wrote {filename} ({word_count:,} words)")

    write_index_note(OUT_DIR, chapters_written)
    print(f"\nDone. {len(chapters_written)} chapter files + index saved to {OUT_DIR}/")

if __name__ == "__main__":
    main()
