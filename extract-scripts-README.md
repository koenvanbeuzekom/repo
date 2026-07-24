# PDF-extractiescripts

Twee Python-scripts die tekst uit boeken/handleidingen in `raw/Books/`
extraheren en als Markdown-notes wegschrijven naar `wiki/sources/`.

## Scripts

- **`extract_cohen.py`** — extraheert *Statistical Power Analysis for the
  Behavioral Sciences* (Cohen) uit `raw/Books/CohenPower.pdf`, splitst de
  tekst op hoofdstuk (via regex-detectie van `CHAPTER`-markers) en schrijft
  per hoofdstuk een note naar `wiki/sources/cohen-power/`, plus een
  index-`README.md`.
- **`extract_gpower.py`** — extraheert de *G\*Power 3.1 Manual* uit
  `raw/Books/GPowerManual.pdf` en schrijft de volledige tekst als één note
  naar `wiki/sources/gpower-manual.md`.

Beide scripts delen hun PDF-inleeslogica en tekstopschoning via
`pdf_helpers.py` (PDF openen met foutafhandeling, soft hyphens verwijderen,
overtollige lege regels comprimeren).

## Gebruiken

Installeer de dependency:

```bash
pip install -r requirements.txt
```

Draai een script vanuit de vault-root (zodat de relatieve paden naar
`raw/Books/` en `wiki/sources/` kloppen):

```bash
python extract_cohen.py
python extract_gpower.py
```

Als het bronbestand niet bestaat in `raw/Books/`, stopt het script met een
duidelijke foutmelding in plaats van een Python-traceback.
