---
tags: #concept #research-design #quantitative #statistics #complete
---
# Quantitative Methods

**Bron:** [[saunders-rmb]] (H. 5, 12)
**Status:** #complete
**Tier:** 1 — fundamenteel onderscheid; nodig vóór elke beslissing over research design
**Nodig voor:** [[research-methods-in-marketing]] | [[master-thesis-requirements]] | [[data-driven-decision-making]] | [[understanding-the-consumer]]

---

## Wat Quantitative Research Is

Quantitative research verzamelt en analyseert **numerieke data** om verschijnselen te meten, beschrijven of verklaren via statistische methoden. Het toetst hypothesen, schat populatieparameters, en identificeert relaties tussen variabelen.

**Kerndoel:** Breedte en precisie. *Hoeveel*, *hoe vaak*, en *is er een relatie* — over een grote, representatieve steekproef.

**Filosofische basis:** Positivisme — er bestaat een objectieve werkelijkheid die onafhankelijk van de waarnemer gemeten kan worden. → [[research-philosophy]]

**Redeneeraanpak:** Doorgaans deductief — hypothesen afgeleid uit theorie worden tegen data getoetst. → [[inductive-deductive]]

---

## Wanneer Quantitative Methods Gebruiken

| Voorwaarde | Waarom quantitative past |
|---|---|
| De constructen zijn goed gedefinieerd en meetbaar | Kunnen geoperationaliseerd worden in survey-items of metrics |
| Je wilt generaliseren naar een populatie | Vereist probability sampling + voldoende n |
| Je toetst een bestaande theorie of hypothese | Deductief: theorie → hypothese → data → toets |
| Je hebt precisie en vergelijkbaarheid nodig | Cijfers maken gestandaardiseerde vergelijking tussen groepen/tijd mogelijk |
| De onderzoekscontext vraagt om objectiviteit | Positivistische epistemologie; onafhankelijkheid van de onderzoeker |

---

## Van Construct naar Getal: Operationalisatie

**Operationalisatie** is het proces waarbij een abstract theoretisch construct wordt vertaald naar een meetbare variabele.

```
Construct: "Brand loyalty"
    ↓
Dimensies: Attitudinal loyalty + Behavioural loyalty
    ↓
Indicatoren: "Ik prefereer Merk X boven alternatieven" (1–7 Likert)
            "Ik ben van plan Merk X opnieuw te kopen" (1–7 Likert)
            "Aantal aankopen in de afgelopen 6 maanden" (telling)
    ↓
Schaal: Multi-item Likert-schaal (3 attitudinal items + 1 behavioural)
```

Slechte operationalisatie → lage construct validity → betekenisloze resultaten, ongeacht steekproefgrootte of statistische verfijning. → [[validity-and-reliability]]

**Meetniveaus** beïnvloeden welke statistieken geldig zijn. → [[survey-design]] (NOIR-sectie)

---

## Methoden van Dataverzameling

### Surveys en Vragenlijsten
De dominante quantitative methode in marketingonderzoek. → [[survey-design]]

- Gestructureerd; gesloten vragen; Likert-schalen
- Online, postaal, telefonisch, of face-to-face
- Sterke punten: grote n; lage kosten; gestandaardiseerd; maakt statistische generalisatie mogelijk
- Zwakke punten: oppervlakkig; geen diepgang; measurement error; non-response bias

### Experimenten en A/B-Tests
Random toewijzing aan condities; meet causaal effect van een interventie. → [[experimental-design]] | [[ab-testing]]

- Sterke punten: stelt causaliteit vast; controleert confounding
- Zwakke punten: kunstmatige omstandigheden; ethische beperkingen; generaliseert mogelijk niet

### Secundaire Data-analyse
Analyseren van bestaande datasets (bedrijfsdata, overheidsstatistieken, syndicated research, social media data).

- Sterke punten: goedkoop; grote n; longitudinale data mogelijk
- Zwakke punten: niet verzameld voor jouw doel; wisselende kwaliteit; beperkte construct-dekking

### Structured Observation
Systematisch tellen of timen van waarneembaar gedrag volgens een vooraf gedefinieerd schema.

---

## Analysemethoden

### Descriptive Statistics
Data samenvatten vóór elke toetsing. → [[descriptive-statistics]]
Gemiddelde, mediaan, SD, verdelingen, correlatie.

### Hypothesis Testing
Toetsen of een relatie of verschil reëel is of door toeval ontstaan is. → [[hypothesis-testing]]
t-test, ANOVA, chi-square, correlatie.

### Regressieanalyse
Modelleren van de relatie tussen een afhankelijke variabele en een of meer voorspellers. → [[regression-analysis]]
OLS-regressie; multiple regressie; controles voor confounders.

### Geavanceerde Multivariate Methoden

| Methode | Doel | Pagina |
|---|---|---|
| **Factoranalyse** | Veel gemeten variabelen reduceren tot onderliggende latente factoren | [[factor-analysis]] #gap |
| **Clusteranalyse** | Respondenten of objecten groeperen in homogene segmenten | [[cluster-analysis]] #gap |
| **Structural Equation Modelling (SEM)** | Een volledig theoretisch model met latente variabelen tegelijk toetsen | [[structural-equation-modelling]] #gap |
| **MANOVA** | Hypothesetoetsing met meerdere afhankelijke variabelen | — |
| **Conjoint analysis** | Het relatieve belang van productattributen meten | — |

### Power Analysis en Steekproefgrootte
Bepalen hoeveel observaties je nodig hebt om een effect van een bepaalde grootte te detecteren. → [[sample-size-statistical-power]] #gap

---

## De Quantitative Research Workflow

```
Onderzoeksvraag + theoretisch kader
        ↓
Hypothesen (H₁, H₂, ... → deductief)
        ↓
Operationalisatie (constructen → gemeten variabelen)
        ↓
Research design (survey / experiment / secundaire data)
        ↓
Sampling (probability sampling heeft de voorkeur → [[probability-sampling]])
        ↓
Dataverzameling
        ↓
Data cleaning (ontbrekende waarden, outliers, schaalbetrouwbaarheid)
        ↓
Descriptive statistics (verdelingen, gemiddelden, correlaties)
        ↓
Hypothesis testing / modelleren
        ↓
Resultaten interpreteren → hypothesen accepteren/verwerpen
        ↓
Rapporteren: effect sizes + confidence intervals, niet alleen p-values
```

---

## Kwaliteitscriteria

| Criterium | Wat het betekent | Hoe ermee om te gaan |
|---|---|---|
| **Internal validity** | Bevindingen weerspiegelen de werkelijke causale relatie | Experimenteel design; controlevariabelen in regressie |
| **External validity** | Bevindingen generaliseren naar de doelpopulatie | Probability sampling; voldoende n |
| **Construct validity** | Variabelen meten daadwerkelijk de beoogde constructen | Gevalideerde schalen; Cronbach's α; CFA |
| **Reliability** | Meting is consistent | α ≥ 0,70; test-retest waar mogelijk |

→ Volledige uitwerking: [[validity-and-reliability]]

---

## Veelgemaakte Fouten in Quantitative Marketing Research

| Fout | Beschrijving |
|---|---|
| **Ordinale data behandelen als interval** | Likert-itemscores analyseren met gemiddelden en parametrische tests — omstreden maar gangbaar; benoem dit in je methodologie |
| **Non-response bias negeren** | Lage respons + geen non-respons-analyse = onbekende generaliseerbaarheid |
| **Statistische en praktische significantie verwarren** | p < .05 bij n = 10.000 kan een verwaarloosbaar klein effect betekenen → [[hypothesis-testing]] |
| **Fishing for significance (p-hacking)** | Meerdere tests draaien zonder correctie verhoogt het Type I error percentage |
| **Common method bias** | Voorspeller en uitkomst meten in dezelfde survey blaast correlaties op |
| **Ontbrekende data negeren** | Listwise deletion bij veel items vermindert n en introduceert bias; gebruik multiple imputation |

---

## Relevantie voor dit Programma

| Vak | Toepassing |
|---|---|
| [[data-driven-decision-making]] | Kernaanpak voor de schriftelijke opdracht en mondelinge verdediging |
| [[understanding-the-consumer]] | Groepsstudie gebruikt waarschijnlijk een quantitative instrument (survey) |
| [[research-methods-in-marketing]] | Moet quantitative competentie aantonen in het methodehoofdstuk |
| [[master-thesis-requirements]] | Veel marketingscripties gebruiken quantitative of mixed-methods designs |

---

## Verbonden Pagina's

→ [[qualitative-methods]] — de contrasterende aanpak
→ [[mixed-methods-design]] — beide combineren
→ [[research-philosophy]] — positivistische grondslagen
→ [[inductive-deductive]] — quantitative is doorgaans deductief
→ [[descriptive-statistics]] | [[hypothesis-testing]] | [[regression-analysis]] — kern quantitative tools
→ [[survey-design]] | [[probability-sampling]] — quantitative dataverzameling
→ [[experimental-design]] | [[ab-testing]] — quantitative causale designs
→ [[validity-and-reliability]] — kwaliteitscriteria
→ [[sample-size-statistical-power]] — bepalen van benodigde n (#gap)
← [[saunders-rmb]] | [[research-stats-gap]]
