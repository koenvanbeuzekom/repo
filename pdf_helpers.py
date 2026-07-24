"""Gedeelde hulpfuncties voor het extraheren en opschonen van PDF-tekst.

Wordt gebruikt door extract_cohen.py en extract_gpower.py om PDF's uit
raw/Books/ in te lezen en de geëxtraheerde tekst basaal op te schonen
voordat deze als Markdown wordt weggeschreven naar wiki/sources/.
"""

import os
import re

from pypdf import PdfReader


def open_pdf(pdf_path):
    """Open een PDF-bestand en geef een pypdf PdfReader terug.

    Gooit een duidelijke FileNotFoundError als het pad niet bestaat,
    in plaats van de kale traceback die pypdf zelf zou geven.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF niet gevonden: {pdf_path}")
    return PdfReader(pdf_path)


def clean_text(text, normalize_quotes=False):
    """Schoon geëxtraheerde PDF-tekst basaal op.

    Verwijdert soft hyphens en comprimeert overtollige lege regels.
    Met normalize_quotes=True worden typografische aanhalingstekens
    (' ' " ") vervangen door rechte varianten — alleen gebruikt door
    extract_cohen.py, zodat de output van extract_gpower.py ongewijzigd
    blijft.
    """
    text = text.replace("\xad", "")
    if normalize_quotes:
        text = text.replace("’", "'").replace("‘", "'")
        text = text.replace("“", '"').replace("”", '"')
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()
