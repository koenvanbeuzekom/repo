---
tags: #concept #statistics #research-design #quantitative #complete
---
# Sample Size and Statistical Power

**Bron:** Cohen, J. — *Statistical Power Analysis for the Behavioral Sciences* (2e ed., 1988); [[ab-testing]] (Wheelan H13-formule); [[naked-statistics-wheelan]]
**Status:** #complete
**Tier:** 1 — nodig vóór elke primaire data-studie; direct relevant voor het [[understanding-the-consumer]] groepsexamen en [[master-thesis-requirements]]
**Nodig voor:** [[research-methods-in-marketing]] | [[master-thesis-requirements]] | [[understanding-the-consumer]] | [[data-driven-decision-making]]

---

## Waarom dit belangrijk is

Het arbitrair kiezen van je steekproefomvang — of op basis van gemak — is een van de meest voorkomende en meest ingrijpende fouten in marketingonderzoek. Een te kleine steekproef zal echte effecten niet detecteren (underpowered: verspilde moeite, vals-negatieve resultaten). Een veel te grote steekproef verspilt middelen en markeert triviaal kleine effecten als "significant." Power-analyse is het instrument dat dit oplost.

> Cohen's fundamentele argument: *het meeste gedrags- en sociaal-wetenschappelijk onderzoek is chronisch underpowered — onderzoekers voeren routinematig studies uit die minder dan 50% kans hebben om de effecten te detecteren waar ze naar op zoek zijn.*

---

## De vier parameters — het kernraamwerk

Power-analyse omvat vier grootheden. Leg er drie vast en de vierde ligt vast.

| Parameter | Symbool | Definitie |
|---|---|---|
| **Effect size** | ES (d, r, f, f², w) | De omvang van het verschijnsel — hoe groot is het verschil of verband? |
| **Steekproefomvang** | n (of N) | Totaal aantal observaties of observaties per groep |
| **Alpha** | α | Significantieniveau — kans op een vals-positief resultaat (Type I error) |
| **Power** | 1 − β | Kans om een echt effect te detecteren — kans om een vals-negatief resultaat (Type II error) te vermijden |

**De onderzoeksdesign-vraag:**
- *A priori* (vóór dataverzameling): Gegeven α, power en de verwachte effect size → **welke n heb ik nodig?** ← doe dit
- *Sensitivity*: Gegeven α, power en een vaste n → **wat is het kleinste effect dat ik kan detecteren?** ← nuttig wanneer n beperkt is
- *Post hoc*: Gegeven α, n en het waargenomen effect → bereken de behaalde power ← omstreden; gebruik dit niet om niet-significante resultaten goed te praten

---

## Alpha (α) en Beta (β): de afweging tussen foutpercentages

| | **H₀ waar (geen effect)** | **H₀ onwaar (effect bestaat)** |
|---|---|---|
| **H₀ verwerpen** | Type I error (α) — vals-positief | Correcte verwerping ✅ |
| **H₀ niet verwerpen** | Correcte aanhouding ✅ | Type II error (β) — vals-negatief |

**Conventionele richtwaarden:**
- α = .05 (5% vals-positiefpercentage) — de bijna-universele conventie
- β = .20 (20% vals-negatiefpercentage) → power = 1 − .20 = **.80 (80%)**
- Power = .80 betekent: als het effect daadwerkelijk bestaat, heb je 80% kans om het te detecteren

**De afweging:** Het verlagen van α (strenger criterium) verhoogt β (meer vals-negatieven), tenzij je n verhoogt. De enige manier om beide tegelijk te verlagen is door de steekproefomvang te vergroten of een sterker design te gebruiken (bijv. repeated measures, stratificatie).

**Cohen's onderbouwing van de 4:1-verhouding:** α = .05, β = .20 betekent dat je accepteert dat vals-negatieven vier keer zo acceptabel zijn als vals-positieven. Dit weerspiegelt het historische gewicht dat gehecht wordt aan het niet ten onrechte claimen van effecten die niet bestaan. Cohen betoogde dat deze verhouding vaak ongerechtvaardigd is — in veel toegepaste contexten (bijv. het detecteren van een schadelijk producteffect) zijn vals-negatieven even kostbaar of kostbaarder.

> **Voor je scriptie:** Rapporteer power = .80 en α = .05 als je designdoelen. Als je uiteindelijke n tekortschiet, bereken dan je behaalde power en rapporteer de minimaal detecteerbare effect size.

---

## Effect size: Cohen's conventies

Effect size meet de omvang van een verschijnsel *in gestandaardiseerde eenheden*, onafhankelijk van de steekproefomvang. Cohen stelde conventies voor "klein," "gemiddeld" en "groot" voor — niet als absolute standaarden, maar als referentiepunten voor contexten waarin eerder onderzoek geen basis biedt voor een schatting.

### Cohen's d — gestandaardiseerd gemiddeld verschil

Gebruikt voor: t-tests; elke vergelijking van twee gemiddelden.

$$d = \frac{\mu_1 - \mu_2}{\sigma_{pooled}}$$

| Label | d | Intuïtie |
|---|---|---|
| **Klein** | 0.20 | Groepen overlappen ~85% van hun verdelingen |
| **Gemiddeld** | 0.50 | Groepen overlappen ~67% — "met het blote oog zichtbaar" |
| **Groot** | 0.80 | Groepen overlappen ~47% — "overduidelijk" |

**Marketingvoorbeeld:** Gemiddelde aankoopintentie voor Campagne A vs B, op een 7-puntsschaal.
- σ ≈ 1.5 (typisch voor attitude-schalen)
- Wil een verschil van 0.75 punten detecteren → d = 0.75 / 1.5 = **0.50** (gemiddeld)

**Verband met r:** d = 2r / √(1 − r²) ; r = d / √(d² + 4)

---

### Pearson r — correlatie-effect size

Gebruikt voor: correlatietoetsen; bivariate regressie; elk lineair verband.

| Label | r | r² (verklaarde variantie) |
|---|---|---|
| **Klein** | 0.10 | 1% |
| **Gemiddeld** | 0.30 | 9% |
| **Groot** | 0.50 | 25% |

> r = 0.30 verklaart slechts 9% van de variantie — wat in correlatietermen "matig" aanvoelt, verklaart een verrassend klein deel van de variantie. Daarom overschrijden marketingmodellen in surveydata zelden R² = 0.40–0.50.

---

### Cohen's f — effect size voor one-way ANOVA

Gebruikt voor: F-toetsen; one-way ANOVA; het vergelijken van gemiddelden tussen k ≥ 2 groepen.

$$f = \frac{\sigma_m}{\sigma}$$

waarbij σ_m = SD van de groepsgemiddelden, σ = SD binnen de groep.

| Label | f | η² (bij benadering) |
|---|---|---|
| **Klein** | 0.10 | ~0.01 |
| **Gemiddeld** | 0.25 | ~0.06 |
| **Groot** | 0.40 | ~0.14 |

**Omrekening:** f = √(η² / (1 − η²)); η² = f² / (1 + f²)

---

### Cohen's f² — effect size voor multiple regression

Gebruikt voor: multiple regression; het toetsen van de bijdrage van een set predictoren of een enkele predictor.

$$f^2 = \frac{R^2}{1 - R^2}$$

| Label | f² | R² (bij benadering) |
|---|---|---|
| **Klein** | 0.02 | ~2% |
| **Gemiddeld** | 0.15 | ~13% |
| **Groot** | 0.35 | ~26% |

**Voor één extra predictor in een groter model:** gebruik de incrementele R² (ΔR²), niet de R² van het volledige model.

---

### Cohen's w — effect size voor chi-square

Gebruikt voor: goodness-of-fit-toetsen; toetsen van verbanden in kruistabellen.

| Label | w |
|---|---|
| **Klein** | 0.10 |
| **Gemiddeld** | 0.30 |
| **Groot** | 0.50 |

**Verband met φ (phi):** Voor 2×2-tabellen geldt w = φ.

---

## Power-tabellen: vereiste steekproefomvang

Alle onderstaande waarden gaan uit van **α = .05 (tweezijdig), power = .80**, gebaseerd op Cohen (1988).

### Independent samples t-test (n per groep)

| Effect | d | n per groep | Totaal N |
|---|---|---|---|
| Klein | 0.20 | 197 | 394 |
| Gemiddeld | 0.50 | 34 | 68 |
| Groot | 0.80 | 14 | 28 |

> **Praktische implicatie:** Het detecteren van een klein effect vereist bijna 400 respondenten. De meeste studentenenquêtes (n = 50–100) hebben alleen voldoende power voor grote effecten. Plan hiermee, of richt je expliciet op een gemiddeld effect.

### Paired / one-sample t-test (n observaties totaal)

| Effect | d | n |
|---|---|---|
| Klein | 0.20 | 199 |
| Gemiddeld | 0.50 | 34 |
| Groot | 0.80 | 15 |

> Paired designs zijn efficiënter dan independent samples — hetzelfde aantal metingen, maar afkomstig van paren, dus de totale N is de helft van het independent geval. Dit is waarom een within-subjects [[experimental-design]] kleinere steekproeven vereist. → [[control-treatment-groups]]

### Pearson-correlatie (n totaal)

| Effect | r | n |
|---|---|---|
| Klein | 0.10 | 782 |
| Gemiddeld | 0.30 | 84 |
| Groot | 0.50 | 29 |

> Een gemiddelde correlatie (r = .30) vereist 84 deelnemers. Veel gepubliceerde marketingstudies met n < 50 hebben weinig power voor gemiddelde correlaties — hun niet-significante bevindingen zijn inconclusief in plaats van bewijs voor het ontbreken van een verband.

### One-way ANOVA (n per groep; k = aantal groepen)

| Effect | f | k = 2 | k = 3 | k = 4 |
|---|---|---|---|---|
| Klein | 0.10 | 197/groep | 212/groep | 232/groep |
| Gemiddeld | 0.25 | 34/groep | 53/groep | 45/groep |
| Groot | 0.40 | 14/groep | 18/groep | 21/groep |

> Naarmate k toeneemt, neemt de vereiste n per groep toe (meer vergelijkingen). Voor k = 3, gemiddeld effect: ~53 per groep = **159 totaal**. Plan groepsgroottes zoveel mogelijk gelijk (een gebalanceerde ANOVA is maximaal efficiënt).

### Multiple regression (n totaal; u = aantal getoetste predictoren)

| Effect | f² | u = 1 | u = 3 | u = 5 | u = 10 |
|---|---|---|---|---|---|
| Klein | 0.02 | 485 | 547 | 613 | 727 |
| Gemiddeld | 0.15 | 68 | 77 | 92 | 119 |
| Groot | 0.35 | 30 | 40 | 47 | 66 |

**Vuistregel (Green, 1991 — afgeleid van Cohen):**
- Om een gemiddelde predictor-set te detecteren: **N ≥ 50 + 8m** (m = aantal predictoren)
- Om een gemiddelde individuele predictor te detecteren: **N ≥ 104 + m**

> 5 predictoren, gemiddeld effect op het volledige model: N ≥ 50 + 40 = 90. Voor het detecteren van een individuele predictor: N ≥ 104 + 5 = 109. Gebruik het grootste van de twee.

### Chi-square (n totaal; df = vrijheidsgraden van de toets)

| Effect | w | df = 1 | df = 2 | df = 4 |
|---|---|---|---|---|
| Klein | 0.10 | 785 | 964 | 1194 |
| Gemiddeld | 0.30 | 88 | 107 | 133 |
| Groot | 0.50 | 32 | 40 | 49 |

---

## Uitgewerkte voorbeelden

### Voorbeeld 1 — Survey: vergelijking merkattitude (independent t-test)

**Onderzoeksvraag:** Leidt blootstelling aan Influencer Campagne A vs B tot verschillende merkattitudescores?

**Design:**
- Attitude gemeten op een 7-punts Likertschaal (σ ≈ 1.5)
- Wil een verschil van 0.75 punten detecteren → d = 0.75 / 1.5 = **0.50** (gemiddeld)
- α = .05, power = .80

**Vereiste n:** ~34 per groep → **totaal N = 68**

**Interpretatie:** Als het werkelijke verschil 0.75 schaalpunten is, heeft een studie met 68 deelnemers 80% kans om dit te detecteren. Met slechts 30 per groep daalt de power tot ~65%.

---

### Voorbeeld 2 — Correlationeel onderzoek: tevredenheid en loyaliteit

**Onderzoeksvraag:** Voorspelt klanttevredenheid de herhaalaankoopintentie (r)?

**Eerdere literatuur suggereert:** r ≈ .30–.35 in deze categorie → richt op r = .30 (gemiddeld).

**Vereiste n:** 84 deelnemers voor 80% power (α = .05).

**Interpretatie:** Met n = 84 heb je, als de werkelijke correlatie .30 is, 80% kans om een significant resultaat te vinden. Met n = 50 is de power ≈ 57% — een muntworp.

---

### Voorbeeld 3 — Multiple regression: model voor aankoopintentie

**Onderzoeksvraag:** Voorspellen waargenomen kwaliteit, merkvertrouwen, prijsperceptie en sociale invloed de aankoopintentie?

**Inputs:** u = 4 predictoren; verwachte R² ≈ .13 → f² = .13 / .87 = **0.15** (gemiddeld)

**Vereiste n (vuistregel):** N ≥ 50 + (8 × 4) = 82; N ≥ 104 + 4 = 108 voor individuele predictoren.

**Beslissing:** Richt op **N = 110** om voldoende power te hebben voor zowel het volledige model als de bijdragen van individuele predictoren.

---

### Voorbeeld 4 — A/B-test: conversieratio (proporties)

Dit is dezelfde formule die gebruikt wordt in [[ab-testing]] — een speciaal geval van Cohen's raamwerk voor twee proporties.

**Inputs:**
- Baseline conversieratio p̄ = 5% (0.05)
- Minimum detectable effect (MDE) δ = 1 procentpunt
- α = .05, power = .80

$$n \approx \frac{16 \cdot p̄(1-p̄)}{\delta^2} = \frac{16 \times 0.05 \times 0.95}{0.0001} = \frac{0.76}{0.0001} = 7{,}600 \text{ per variant}$$

**Totaal N = 15.200.** Kleine absolute veranderingen bij uitkomsten met een lage baseline vereisen grote steekproeven. → [[ab-testing]]

---

## Power-analyse met G*Power-software

**G*Power** (Faul et al., 2009; gratis te downloaden bij HHU Düsseldorf) implementeert Cohen's raamwerk voor alle veelvoorkomende toetsen met een grafische interface. Geen programmeerwerk vereist.

**Werkwijze voor een a-priori-analyse in G*Power:**
1. Selecteer de testfamilie (t, F, χ², z, correlatie)
2. Selecteer de statistische toets (independent samples t-test, one-way ANOVA, etc.)
3. Selecteer het analysetype: *A priori* (bereken n)
4. Voer in: effect size, α, power (0.80), aantal groepen/staarten
5. Klik op Calculate → output: n per groep, totaal n, kritische t/F/z-waarde, werkelijke power

**G*Power-inputs voor de bovenstaande voorbeelden:**
- Voorbeeld 1: Toets = t-test (independent); d = 0.5; α = .05; power = .80; staarten = 2 → **n = 34/groep**
- Voorbeeld 3: Toets = F-test (fixed effects, omnibus); f² = 0.15; α = .05; power = .80; u = 4 → **n = 85 totaal**

> Voor je scriptie: voer de a-priori-analyse uit in G*Power, maak een screenshot van de output, en voeg deze toe aan de methodologische bijlage. Dit toont methodologische zorgvuldigheid aan en wordt bij veel programma's verwacht.

---

## Waarom post-hoc-power-analyse problematisch is

"Post-hoc"-power-analyse — het berekenen van de behaalde power nadat een niet-significant resultaat is gevonden, om te beargumenteren dat de studie "underpowered" was — is logisch circulair en misleidend:

1. **Het is tautologisch:** Een niet-significant resultaat bij een kleine n impliceert altijd lage power. De berekening voegt geen informatie toe.
2. **De effect size klopt niet:** Post-hoc-power gebruikt de *waargenomen* effect size, die ruis bevat. Het werkelijke effect kan groter, kleiner of nul zijn.
3. **Wat in plaats daarvan te rapporteren:** Rapporteer de minimaal detecteerbare effect size voor jouw n en α. Lezers kunnen dan zelf beoordelen of de studie gevoelig genoeg was om ertoe te doen.

---

## Veelvoorkomende fouten bij het plannen van de steekproefomvang

| Fout | Waarom het ertoe doet | Oplossing |
|---|---|---|
| **Dezelfde n gebruiken als een geciteerde studie** | Hun n was gekozen voor hun context, effect size en design | Voer je eigen power-analyse uit |
| **Aannemen dat effecten groot zijn omdat het construct "belangrijk zou moeten zijn"** | Kleine tot gemiddelde effecten zijn de norm in marketingonderzoek | Ga standaard uit van gemiddeld, tenzij de literatuur groot rechtvaardigt |
| **Uitval vergeten** | Non-respons, uitval en exclusiecriteria verlagen de effectieve n | Werf 15–25% extra om na uitsluitingen je doel-n te halen |
| **Geen onderscheid maken tussen n per groep en totaal N** | Veelvoorkomende oorzaak van underpowered studies | Geef altijd duidelijk aan welke je bedoelt |
| **Power = .80 als plafond gebruiken** | .80 = 20% kans om een echt effect te missen | Voor onderzoek met hoge inzet of bevestigend onderzoek: richt op .90 |
| **Covariaten / design-effecten negeren** | Het toevoegen van covariaten of clustering verandert de vereiste n | Rapporteer het design-effect bij gestratificeerde of cluster-steekproeven → [[probability-sampling]] |

---

## Effect size schatten: waar haal je die vandaan

Het kiezen van een realistische effect size voordat je data hebt, is het lastigste onderdeel. Bronnen:

1. **Eerdere literatuur:** Meta-analyses in jouw vakgebied geven de beste schattingen. Een meta-analyse van merkattitude-studies geeft je het populatiegemiddelde effect.
2. **Pilotstudies:** Kleine voorlopige dataverzameling (n = 20–30) geeft een ruwe schatting van de effect size — maar behandel dit als een indicatie van de orde van grootte, niet als precieze input.
3. **Cohen's conventies als terugvaloptie:** Gebruik *gemiddeld* (d = 0.5, r = 0.3, f² = 0.15) als standaard voor onverkend terrein. Dit is Cohen's bedoelde gebruik van de conventies — niet als "verwachte" effect sizes, maar als "redelijk bij gebrek aan betere informatie."
4. **Drempel voor praktische significantie:** Werk terug vanaf het kleinste effect dat praktisch ertoe zou doen. Als een verschuiving van 0.5 punt in attitude (op een 7-puntsschaal) een marketingbeslissing zou veranderen, gebruik dat dan als je doel-d.

---

## De "Minimum Detectable Effect"-aanpak (sensitivity analysis)

Wanneer de steekproefomvang vaststaat (door budget, organisatie of toegang), voer dan een **sensitivity analysis** uit in plaats van een a-priori-analyse:

*Gegeven mijn n, α en power-doel — wat is het kleinste effect dat ik betrouwbaar kan detecteren?*

**Voorbeeld:** Je hebt toegang tot n = 50 per groep voor een independent samples t-test (totaal N = 100).
- α = .05, power = .80 → minimaal detecteerbare d ≈ 0.56

**Interpretatie:** Je studie heeft voldoende power om effecten van d ≥ 0.56 te detecteren. Als het werkelijke effect kleiner is (d = 0.3), zul je dit waarschijnlijk missen. Rapporteer dit expliciet in de methodesectie als beperking. → [[validity-and-reliability]]

---

## Relevantie voor dit programma

| Vak | Toepassing |
|---|---|
| [[understanding-the-consumer]] | Empirisch groepsonderzoek: onderbouw je survey-n met een power-analyse vóór dataverzameling. Standaard: n = 68–85 voor een t-test of regressie met een gemiddeld effect. |
| [[research-methods-in-marketing]] | De onderbouwing van de steekproefomvang in het methodehoofdstuk moet naar power verwijzen. Vermeld: aangenomen effect size, α, doel-power, resulterende n. |
| [[master-thesis-requirements]] | Scriptie-examinatoren zullen vragen: "Hoe heb je je steekproefomvang bepaald?" "Wat is de power van je studie?" Een a-priori-power-analyse wordt verwacht in kwantitatieve scripties. |
| [[data-driven-decision-making]] | Begrijpen waarom geaggregeerde resultaten (grote n, minieme effecten) statistisch significant maar praktisch betekenisloos kunnen zijn. → [[ab-testing]] |

---

## Verbonden pagina's

→ [[hypothesis-testing]] — α, β, Type I/II-fouten; het statistische raamwerk waar power-analyse aan dienstbaar is
→ [[ab-testing]] — n ≈ 16p̄(1-p̄)/δ² is een speciaal geval van Cohen's raamwerk voor proporties
→ [[experimental-design]] — power-analyse is essentieel vóór het uitvoeren van elk experiment; within-subjects designs vereisen een kleinere n
→ [[validity-and-reliability]] — voldoende power is een voorwaarde voor valide conclusies; underpowered studies zijn niet betrouwbaar
→ [[probability-sampling]] — het steekproefdesign beïnvloedt de effectieve n (design-effect bij cluster-/gestratificeerde steekproeven)
→ [[survey-design]] — onderbouwing van de steekproefomvang is een vereist onderdeel van een goed opgezet surveyonderzoek
→ [[descriptive-statistics]] — effect sizes zijn gestandaardiseerde versies van het gemiddelde verschil / de correlatie
→ [[regression-analysis]] — f² en R² verbinden regressieresultaten met power-vereisten
← [[saunders-rmb]] | [[naked-statistics-wheelan]] | [[research-stats-gap]]

---

## Primaire bron — volledige tekst

Cohen (1988) is geëxtraheerd naar de vault: [[cohen-power/README]]

Directe hoofdstukken:
- [[cohen-power/ch01-the-concepts-of-power-analysis|H1 — The Concepts of Power Analysis]]
- [[cohen-power/ch02-the-t-test-for-means|H2 — The t Test for Means]]
- [[cohen-power/ch03-the-significance-of-a-product-moment-rs|H3 — The Significance of a Product Moment rs]]
- [[cohen-power/ch04-differences-between-correlation-coefficients|H4 — Differences between Correlation Coefficients]]
- [[cohen-power/ch05-the-test-that-a-proportion-is-50-and-the-sign-test|H5 — The Test that a Proportion is .50 and the Sign Test]]
- [[cohen-power/ch06-differences-between-proportions|H6 — Differences between Proportions]]
- [[cohen-power/ch07-chisquare-tests-for-goodness-of-fit-and-contingency-tables|H7 — Chi-Square Tests for Goodness of Fit and Contingency Tables]]
- [[cohen-power/ch08-the-analysis-of-variance-and-covariance|H8 — The Analysis of Variance and Covariance]]
- [[cohen-power/ch09-multiple-regression-and-correlation-analysis|H9 — Multiple Regression and Correlation Analysis]]
- [[cohen-power/ch10-set-correlation-and-multivariate-methods|H10 — Set Correlation and Multivariate Methods]]
- [[cohen-power/ch11-some-issues-in-power-analysis|H11 — Some Issues in Power Analysis]]
- [[cohen-power/ch12-computational-procedures|H12 — Computational Procedures]]
