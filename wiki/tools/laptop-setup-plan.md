---
tags: [tools, setup, planning]
status: planned
---
# Laptop Setup — Plan (studielaptop)

**Wanneer:** di 16 juni, 19:30–21:00 (zie agenda)
**Voorwaarde:** laptop verwacht binnen vóór 18 juni (vóór HDCC-week)
**Doel van dit blok:** basis werkomgeving operationeel — R/RStudio draait, vault is gesynct

---

## Stap 1 — Basis & sync (~15 min)

- Obsidian installeren, vault koppelen (Sync-plugin staat al aan)
- Browser instellen, cloud-opslag (OneDrive/Drive) koppelen

## Stap 2 — R + RStudio installeren (~20 min)

1. R: cran.r-project.org
2. RStudio Desktop: posit.co/download/rstudio-desktop
3. Open **RStudio** (niet R zelf — RStudio is de werkomgeving)

Zie [[r-basics]] voor uitleg interface (Source/Console/Environment/Files).

## Stap 3 — R packages installeren (~15-20 min, downloadtijd)

```r
install.packages(c("tidyverse", "pwr", "psych", "car", "readxl"))
```

## Stap 4 — Setup testen (~15 min)

- Draai het Week 1–2 basisscript uit [[r-basics]] (variabelen, vectors, dataframe)
- Maak een test-plot met `ggplot2` (histogram of scatterplot)

## Stap 5 — Restpunten (resterende tijd, indien over)

- PDF-reader / Office installeren
- Zotero overwegen voor referenties (thesis, [[master-thesis-requirements]])

---

## Als de laptop nog niet binnen is

Voer stap 1–3 dan uit op het huidige device — installaties zijn overdraagbaar/herhaalbaar, en je bespaart tijd zodra de nieuwe laptop er is.

## Open punten

- **Softwaretool bevestigen voor J2DDMD** (R/Python/SPSS) — volgt uit syllabus, kan [[r-basics]]-aanpak wijzigen

---

## Links

→ [[r-basics]] — volledige R-leernotitie
→ [[TODO]] — checklist en planning
