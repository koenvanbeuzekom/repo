---
tags: #concept #research-design #quantitative #statistics #complete
---
# Randomization

**Bron:** [[naked-statistics-wheelan]] (Hfst. 13 — Program Evaluation)
**Status:** #complete
**Nodig voor:** [[experimental-design]] | [[ab-testing]] | [[control-treatment-groups]]

---

## Wat randomization doet

Randomization is het proces waarbij deelnemers willekeurig, zonder systematisch patroon, worden toegewezen aan [[control-treatment-groups|treatment- en control-groepen]]. Het is het kenmerkende element van een echt experiment en de belangrijkste designkeuze in experimenteel onderzoek.

**De unieke eigenschap van randomization:**

> Bij random toewijzing en een voldoende grote steekproef zullen de treatment- en control-groep statistisch equivalent zijn op *alle* vooraf bestaande kenmerken — inclusief kenmerken die je niet hebt gemeten en waar je niet aan had gedacht om te controleren.

Geen enkel regressiemodel, matching-procedure of statistische correctie kan deze eigenschap evenaren. Daarom wordt randomization de **gouden standaard** voor causale inferentie genoemd.

**Wat het onder controle houdt:**
- Alle geobserveerde confounders (bijv. leeftijd, inkomen, eerder gedrag)
- Alle niet-geobserveerde confounders (bijv. motivatie, persoonlijkheidskenmerken, genetische factoren)
- Alle confounders waarvan je het bestaan niet eens wist

---

## Waarom het werkt: de intuïtie

Stel dat je een nieuwe onboarding-flow (treatment) wilt testen tegen de huidige flow (control). Gebruikers komen binnen met verschillende niveaus van techvaardigheid, verschillende motivaties, verschillende demografische kenmerken. Zonder randomisatie verstoren deze verschillen de vergelijking.

Met randomisatie:
- Elke gebruiker heeft 50% kans op elke conditie, ongeacht zijn/haar kenmerken
- Bij een grote steekproef zijn techvaardige en niet-techvaardige gebruikers gelijk verdeeld over beide groepen
- Hetzelfde geldt voor elk ander kenmerk — gemeten of niet
- De verwachte waarde van elke pre-treatment variabele is identiek in beide groepen

Elk verschil in de uitkomst na de treatment kan dus worden toegeschreven aan de treatment zelf — niet aan vooraf bestaande verschillen tussen gebruikers.

---

## Methoden van randomization

### Simple Randomization
Elke eenheid wordt onafhankelijk en met gelijke kans toegewezen (bijv. muntje opgooien; random number generator).

- Eenvoudig te implementeren
- Bij kleine steekproeven kan dit bij toeval ongelijke groepsgroottes opleveren
- Bij zeer kleine steekproeven kan dit baseline-onbalans op belangrijke variabelen veroorzaken

### Block Randomization
Randomiseer binnen vooraf vastgestelde blokken om gelijke groepsgroottes over tijd te garanderen.

**Voorbeeld:** Wijs van elke 10 gebruikers die binnenkomen er precies 5 toe aan A en 5 aan B (in willekeurige volgorde binnen het blok). Voorkomt temporele onbalans als gebruikerskenmerken in de tijd veranderen.

### Stratified Randomization
Verdeel deelnemers in strata op basis van een belangrijke variabele (bijv. nieuwe versus terugkerende gebruikers, mobiel versus desktop), en randomiseer vervolgens apart binnen elk stratum.

**Doel:** Garandeert proportionele vertegenwoordiging van belangrijke subgroepen; verhoogt de power door de variantie binnen groepen op de stratificatievariabele te verminderen.

**Verband met sampling:** Analoog aan [[probability-sampling|stratified sampling]] — hetzelfde principe toegepast op experimentele toewijzing in plaats van steekproefselectie.

### Cluster Randomization
Randomiseer op groepsniveau (clusters) in plaats van op individueel niveau.

**Wanneer nodig:** Wanneer contaminatie tussen individuen waarschijnlijk is (sociale netwerken, klaslokalen, huishoudens). Behandel het cluster als de eenheid van randomisatie.

**Kosten:** Statistisch minder efficiënt dan individuele randomisatie — mensen binnen een cluster lijken op elkaar, dus elk cluster levert minder onafhankelijke informatie. Vereist een **design effect**-correctie in de analyse en een grotere totale steekproef.

---

## Wat randomization NIET oplost

| Probleem | Waarom randomization het niet oplost |
|---|---|
| **Non-compliance** | Als leden van de treatment group de treatment niet ontvangen (of leden van de control group deze juist opzoeken), garandeert randomization de toewijzing, niet de daadwerkelijke ontvangst |
| **Attrition** | Als uitval samenhangt met de treatment of de uitkomst, is de overgebleven steekproef niet langer representatief — zelfs als de toewijzing willekeurig was |
| **Meetfouten** | Randomization verbetert de datakwaliteit niet; slechte meetinstrumenten leveren in beide groepen slechte data op |
| **External validity** | Een willekeurig toegewezen labsteekproef vertegenwoordigt mogelijk niet de werkelijke populatie; random toewijzing ≠ random sampling |
| **Kleine steekproeven** | Randomization levert balans op *in verwachting*; kleine steekproeven kunnen bij toeval nog steeds onevenwichtige groepen opleveren |

---

## Praktische implementatie in digitale A/B-tests

**Mechanismen voor random toewijzing:**
- Hash-based assignment: hash de gebruikers-ID (of sessie-ID) en wijs toe op basis van het resultaat — zorgt ervoor dat dezelfde gebruiker altijd dezelfde variant ziet
- Percentage-split: traffic routing (bijv. nginx, CDN) routeert willekeurig x% naar elke variant

**Controles vooraf, voordat je live gaat:**
1. **A/A-test:** Voer twee identieke varianten uit. Als het systeem correct randomiseert, zou er geen significant verschil moeten zijn. Een significant A/A-resultaat duidt op een randomisatiebug.
2. **Sample ratio mismatch (SRM):** Controleer of de daadwerkelijke verdeling overeenkomt met de beoogde verhouding. Een SRM suggereert dat de toewijzing niet echt willekeurig is (bijv. bots die per variant anders worden gefilterd).
3. **Baseline metric check:** Controleer dat er geen significante verschillen zijn in pre-treatment metrics tussen groepen.

---

## Wanneer je niet kunt randomiseren

Soms is random toewijzing onmogelijk — om ethische, praktische of logistieke redenen. Opties:
- **Natural experiment:** Zoek een natuurlijk voorkomende bron van quasi-random variatie → [[experimental-design]]
- **Matched pair design:** Koppel elke treatment-eenheid aan een control-eenheid die vergelijkbaar is op belangrijke covariaten (vermindert maar elimineert confounding niet)
- **Difference-in-differences:** Gebruik panel data om tijdsinvariante confounders onder controle te houden
- **Erken de beperking:** Wees expliciet in je methodologie dat causale taal niet gerechtvaardigd is

---

## Verbonden pagina's

→ [[experimental-design]] — het bredere framework waarbinnen randomization valt
→ [[ab-testing]] — randomization in marketingexperimenten
→ [[control-treatment-groups]] — de groepen die door randomization ontstaan
→ [[probability-sampling]] — randomization in sampling versus toewijzing (conceptuele parallel)
→ [[hypothesis-testing]] — statistisch toetsen veronderstelt correcte randomization
→ [[validity-and-reliability]] — interne validiteit: randomization is de primaire controle (#gap)
← [[naked-statistics-wheelan]]
