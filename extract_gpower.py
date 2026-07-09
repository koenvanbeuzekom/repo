import PyPDF2
import re

with open("raw/Books/GPowerManual.pdf", "rb") as f:
    r = PyPDF2.PdfReader(f)
    pages = []
    for page in r.pages:
        t = page.extract_text() or ""
        t = t.replace("\xad", "")
        t = re.sub(r"\n{3,}", "\n\n", t).strip()
        if t:
            pages.append(t)

header = """---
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

with open("wiki/sources/gpower-manual.md", "w", encoding="utf-8") as f:
    f.write(header)
    f.write("\n\n---\n\n".join(pages))

print(f"Done: {len(pages)} pages -> wiki/sources/gpower-manual.md")
