---
tags: #concept #statistics #quantitative #complete
---
# Descriptive Statistics

**Bron:** [[naked-statistics-wheelan]] (H. 2–4, 6–7)
**Status:** Tier 1 — fundamenteel; nodig vanaf dag één
**Nodig voor:** [[data-driven-decision-making]], [[understanding-the-consumer]], [[research-methods-in-marketing]], [[master-thesis-requirements]]

---

## Wat Descriptive Statistics Doen

Descriptive statistics *vatten een dataset samen en beschrijven* die. Ze beantwoorden de vraag "hoe ziet deze data eruit?" voordat je gaat toetsen of modelleren. Elk stuk quantitative marketingonderzoek begint hier.

---

## Maten van Centrale Tendentie

Deze beantwoorden allemaal: "wat is de typische waarde?"

| Maat | Definitie | Wanneer gebruiken |
|---|---|---|
| **Mean (gemiddelde)** | Som van alle waarden ÷ aantal waarden | Symmetrische data zonder extreme outliers |
| **Median (mediaan)** | De middelste waarde na sorteren | Scheve data (bijv. inkomen, huizenprijzen) |
| **Mode (modus)** | Meest voorkomende waarde | Categorische data; survey-antwoorden |

**Het onderscheid Mean vs. Median is belangrijk in marketing:**
- Gemiddeld inkomen = wordt omhoog getrokken door miljardairs → overschat de typische consument
- Mediaan inkomen = niet beïnvloed door extremen → representeert de "middelste" consument beter
- Een merk dat zich richt op "de gemiddelde klant" op basis van means kan zijn markt ernstig verkeerd inschatten

---

## Maten van Spreiding (Dispersion)

Deze beantwoorden: "hoe variabel is deze data?"

### Variance

Het gemiddelde van de gekwadrateerde afwijkingen van het gemiddelde.

```
Variance = Σ(xᵢ - x̄)² / n
```

Kwadrateren zorgt ervoor dat negatieve afwijkingen positieve niet wegstrepen. Maar kwadrateren verandert ook de eenheid (bijv. als x in euro's is, is variance in euro's²).

### Standard Deviation (SD)

De vierkantswortel van de variance — brengt de spreiding terug naar de oorspronkelijke eenheid.

```
SD = √Variance
```

**Interpretatie:** De meeste observaties vallen binnen ±1 SD van het gemiddelde bij een ongeveer normale verdeling. Een grotere SD betekent meer variabiliteit in de data.

**Marketingvoorbeeld:** Klanttevredenheidsscores — een gemiddelde van 7,2 (op 10) zegt weinig zonder de SD. SD = 0,4 betekent dat de meeste klanten dicht bij 7,2 zitten. SD = 2,5 betekent dat de antwoorden sterk verspreid zijn — zeer tevreden *en* zeer ontevreden klanten bestaan naast elkaar.

---

## De Normale Verdeling

De klassieke "klokvorm" (bell curve). Symmetrisch rond het gemiddelde. Volledig gekarakteriseerd door zijn gemiddelde (μ) en standard deviation (σ).

**De 68–95–99,7 regel:**
- ~**68%** van de observaties valt binnen **±1 SD** van het gemiddelde
- ~**95%** van de observaties valt binnen **±2 SD** van het gemiddelde
- ~**99,7%** van de observaties valt binnen **±3 SD** van het gemiddelde

```
        |      68%      |
        |         95%         |
        |            99.7%            |
   μ-3σ  μ-2σ  μ-1σ    μ    μ+1σ  μ+2σ  μ+3σ
```

**Waarom dit belangrijk is:** Statistische inferentie (hypothesis testing, confidence intervals) steunt op eigenschappen van de normale verdeling. De Central Limit Theorem garandeert dat steekproefgemiddelden bij benadering normaal verdeeld zijn, ongeacht de onderliggende populatieverdeling — mits de steekproef groot genoeg is.

→ Zie [[hypothesis-testing]] voor hoe dit gebruikt wordt bij inferentie.

---

## Percentielen

Een percentiel geeft het percentage observaties aan dat *onder* een bepaalde waarde valt.

- **50e percentiel** = mediaan (de helft van de data zit onder deze waarde)
- **25e percentiel** = eerste kwartiel (Q1)
- **75e percentiel** = derde kwartiel (Q3)
- **Interquartile range (IQR)** = Q3 − Q1 (middelste 50% van de data)

**Marketingtoepassing:** Klantsegmentatie — de top 10% van de uitgevers (90e percentiel) identificeren voor premium targeting.

---

## Correlatie

De correlatiecoëfficiënt (**r**) meet de lineaire relatie tussen twee variabelen. Bereik: −1 tot +1.

| Waarde | Interpretatie |
|---|---|
| r = +1 | Perfecte positieve correlatie |
| r = 0 | Geen lineaire relatie |
| r = −1 | Perfecte negatieve correlatie |
| |r| > 0,7 | Sterk |
| 0,3 < |r| < 0,7 | Matig |
| |r| < 0,3 | Zwak |

**Correlatie ≠ causaliteit.** Twee variabelen kunnen gecorreleerd zijn omdat:
1. X veroorzaakt Y
2. Y veroorzaakt X (omgekeerde causaliteit)
3. Een derde variabele Z veroorzaakt beide (omitted variable bias)
4. Puur toeval (spurious correlation)

**Marketingvoorbeeld:** IJsverkoop en verdrinkingsdoden zijn gecorreleerd — beide worden veroorzaakt door warm weer, niet door elkaar. Vraag altijd: wat zou deze relatie nog meer kunnen verklaren?

→ Zie [[regression-analysis]] voor het controleren van variabelen en het isoleren van causale relaties.

---

## Datakwaliteit en Bias

Descriptive statistics zijn slechts zo goed als de data. Belangrijke biases:

| Bias | Wat het is | Marketingvoorbeeld |
|---|---|---|
| **Selection bias** | De steekproef representeert de populatie niet | Alleen bestaande klanten ondervragen — mist niet-klanten |
| **Publication bias** | Studies met positieve resultaten worden gepubliceerd; null-resultaten niet | Marketing "best practice"-artikelen overschatten effect sizes |
| **Recall bias** | Respondenten herinneren eerder gedrag verkeerd | "Hoe vaak koop je merk X?" — overschatting bij aspirational brands |
| **Survivorship bias** | Alleen entiteiten bestuderen die "overleefd" hebben | Alleen succesvolle productlanceringen analyseren — negeert mislukkingen |
| **Healthy user bias** | Mensen die één gezond gedrag vertonen, doen vaak ook andere — vertroebelt studies | Diëten van mensen die regelmatig sporten vergelijken — zij slapen ook beter, roken minder, etc. |

---

## Frequentieverdelingen

Een frequentieverdeling laat zien hoe vaak elke waarde (of bereik aan waarden) voorkomt in een dataset. In marketing:
- Verdeling van NPS-scores binnen een klantenbestand
- Verdeling van bestelwaarden in een e-commerce dataset
- Verdeling van merkattitudescores in een survey

Gevisualiseerd als een histogram. De vorm vertelt je of de data symmetrisch is (normaal), rechts-scheef (lange staart van hoge waarden), of links-scheef.

---

## Quick Reference Card

| Statistiek | Formule | Interpretatie |
|---|---|---|
| Mean | Σx / n | Centrale tendentie; gevoelig voor outliers |
| Median | Middelste waarde | Centrale tendentie; robuust tegen outliers |
| Standard deviation | √[Σ(x−x̄)²/n] | Typische afstand tot het gemiddelde |
| Variance | Σ(x−x̄)²/n | SD² |
| r (correlatie) | Cov(X,Y) / (σₓ × σᵧ) | Sterkte van lineaire samenhang |

---

## Verbonden Pagina's

← [[naked-statistics-wheelan]]
→ [[hypothesis-testing]] | [[regression-analysis]] | [[decision-theory]]
→ [[research-philosophy]] | [[quantitative-methods]] | [[survey-design]]
→ [[data-driven-decision-making]] | [[understanding-the-consumer]] | [[research-stats-gap]]


---

## 🧠 Jouw beurt

> *Vul dit in nadat je de note hebt gelezen. Niet kopiëren — schrijf in je eigen woorden.*

**Mijn eigen woorden** (3–5 zinnen: wat doet dit concept en waarom is het nuttig?):

Descriptive stastistics is basically Wiskunde B. Selection bias is iets wat we bij HMIA ook hebben, alleen bestaande klanten worden ondervraagt.

**Wat snap ik nog niet?** (wees eerlijk — dit is voor jou, niet voor een cijfer):

De formules weet ik nog niet, dus snap ik ze ook niet.

**Verband met iets wat ik al ken** (een ander concept, een voorbeeld uit de praktijk):

Persona onderzoek bij HMIA is alleen gedaan bij bestaande bezoekers, hierdoor weten we niet wat mogelijk nieuwe bezoekers willen.

> Laatste review: *[11-6-2026]*
