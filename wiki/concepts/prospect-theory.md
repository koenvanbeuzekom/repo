---
tags: #concept #decision-theory #cognitive-biases #quantitative #complete
---
# Prospect Theory

**Bron:** [[kahneman-thinking-fast-and-slow]] (Deel IV, H. 26–34); oorspronkelijk artikel: Kahneman & Tversky (1979) *Econometrica* 47(2)
**Status:** #complete
**Nodig voor:** [[data-driven-decision-making]] | [[understanding-the-consumer]]

---

## Wat Het Is

Prospect theory is een descriptief model van besluitvorming onder risico, ontwikkeld door Kahneman en Tversky (1979). Het vervangt de normatieve aannames van expected utility theory door een psychologisch realistische beschrijving van hoe mensen onzekere uitkomsten daadwerkelijk evalueren.

**Nobelprijs-basis:** Kahneman ontving in 2002 de Nobelprijs voor de Economie mede voor dit werk.

---

## Kernprincipes

### 1. Reference Dependence

Mensen evalueren uitkomsten niet in absolute termen, maar relatief ten opzichte van een **reference point** — meestal de status quo of een opvallende verwachting.

- Dezelfde objectieve uitkomst voelt als een winst of een verlies, afhankelijk van waar het reference point ligt
- Reference points zijn beïnvloedbaar en kunnen verschuiven door framing, priming of context

**Implicatie:** consumenten evalueren geen absolute prijzen — ze evalueren prijs ten opzichte van hun reference price (wat ze verwachtten te betalen, wat ze laatst betaalden, wat concurrenten vragen).

---

### 2. De Value Function

De value function brengt objectieve uitkomsten in kaart als subjectieve waarde:

```
            Waarde
              ↑
              |    ∫   ← winsten (concaaf — afnemende meeropbrengsten)
  Verliezen ←---+---→ Winsten
              |
          ↘   |        ← verliezen (steiler, convex)
           ↘  |
```

**Drie belangrijke eigenschappen:**

| Eigenschap | Beschrijving |
|---|---|
| **Oorsprong bij reference point** | Gedefinieerd ten opzichte van nul (het reference point), niet ten opzichte van absolute welvaart |
| **Concaaf voor winsten** | Afnemend marginaal nut — de tweede winst van €100 voelt minder goed dan de eerste |
| **Convex en steiler voor verliezen** | Afnemende marginale disutility — maar de verlieskant is in totaal ongeveer 2:1 steiler |

---

### 3. Loss Aversion

**De meest robuuste bevinding in de behavioural economics:**

> Verliezen wegen ongeveer **2 tot 2,5 keer** zwaarder dan gelijkwaardige winsten.

Het verliezen van €100 voelt ongeveer net zo pijnlijk als het winnen van €200–€250 prettig voelt.

**Gevolgen:**

| Gevolg | Mechanisme |
|---|---|
| **Status quo bias** | Elke verandering creëert winsten en verliezen; omdat verliezen domineren, heeft de status quo de voorkeur |
| **Endowment effect** | Zodra je iets bezit, voelt het verliezen ervan als een verlies — WTA > WTP voor identieke items |
| **Sunk cost fallacy** | Verliezen nemen vereist het accepteren van een verlies, wat loss aversion tegenwerkt |
| **Risk-seeking in het verliesdomein** | Wanneer iemand al een zeker verlies tegemoet ziet, heeft een gok de voorkeur (zie Fourfold Pattern) |
| **Asymmetrische onderhandeling** | Concessies voelen groter dan gelijkwaardige winsten; verkopers hebben het gevoel "meer op te geven" |

**Marketingtoepassingen:**
- Voordelen framen als het voorkomen van een verlies ("bescherm wat je hebt", "mis dit niet") presteert in veel categorieën beter dan een gelijkwaardige gain framing
- Proefperiodes maken gebruik van het endowment effect — eenmaal in bezit wordt het product hoger gewaardeerd en voelt teruggeven als een verlies
- "Pain of paying" is reëel — contant betalen doet meer pijn dan een gelijkwaardige betaling met kaart of abonnement

---

### 4. Probability Weighting

Mensen wegen kansen niet lineair. De decision weight-functie is S-vormig:

| Kansgebied | Decision weight | Effect |
|---|---|---|
| Heel klein (rond 0%) | **Overgewaardeerd** | Loten, terrorismeverzekering, angst voor catastrofale risico's |
| Klein tot gemiddeld | Ondergewaardeerd | Een kans van 10% voelt minder spannend dan "zou moeten" |
| Groot (rond 100%) | Ondergewaardeerd | Een kans van 95% voelt veel minder dan zekerheid |
| Zeker (= 100%) | Correct gewaardeerd | Zekerheid krijgt een sterke premie |

**Certainty effect:** de overgang van 95% naar 100% kans voelt als een veel grotere verbetering dan de overgang van 45% naar 50%, ook al gaat het in beide gevallen om +5 procentpunt. Dit verklaart waarom mensen onevenredig veel betalen voor garanties, waarborgen en zekerheidsboodschappen.

---

## Het Fourfold Pattern

De interactie tussen de value function en probability weighting levert vier karakteristieke risicohoudingen op:

| | **Winsten** | **Verliezen** |
|---|---|---|
| **Hoge kans** | Risk-averse (angst om een bijna-zekere winst te verliezen — "neem het zekere") | Risk-seeking (hoop om een bijna-zeker verlies te vermijden — "ga all-in") |
| **Lage kans** | Risk-seeking (hoop op een grote winst — lottogedrag) | Risk-averse (angst voor een groot verlies — verzekeringsgedrag) |

**Zakelijke toepassingen:**
- Eisers (winstperspectief) zijn risk-averse → accepteren schikkingen onder de expected value
- Gedaagden (verliesperspectief bij hoge kans) zijn risk-seeking → wijzen redelijke schikkingsvoorstellen af
- Verzekeringen afsluiten: het kwadrant met lage kans op verlies → risk-averse → rationeel om te verzekeren, zelfs bij negatieve expected value
- Escalation of commitment: bedrijven diep in het verliesdomein worden risk-seeking → "niets te verliezen"-denken

---

## Framing Effects

Omdat uitkomsten worden geëvalueerd ten opzichte van een reference point, verandert *hoe* een uitkomst wordt beschreven de evaluatie ervan, zelfs wanneer de onderliggende feiten identiek zijn.

**Klassiek voorbeeld (Asian Disease Problem):**
- Programma A: "200 levens worden gered" → 72% kiest A
- Programma B: "1/3 kans dat 600 mensen overleven, 2/3 kans dat niemand overleeft" → 28% kiest B

Deze zijn wiskundig identiek. Framing als winst (levens gered) → risk-averse → de zekere optie heeft de voorkeur.

**Praktische implicatie:** "Bespaar €30" versus "voorkom een verlies van €30" — dezelfde waarde, ander emotioneel effect. Marketingteksten moeten overwegen welke frame de gewenste reactie oplevert, gegeven de productcategorie en de toestand van de consument.

---

## Prospect Theory vs. Expected Utility Theory

| Dimensie | Expected Utility Theory | Prospect Theory |
|---|---|---|
| Evaluatie van uitkomsten | Absoluut welvaartsniveau | Verandering ten opzichte van reference point |
| Vorm van de value function | Concaaf over de hele linie (risk-averse) | S-vormig; loss aversion-coëfficiënt ≈ 2–2,5 |
| Probability weighting | Lineair | Niet-lineair — certainty effect + overweging van kleine kansen |
| Reference point | Vast (meestal nul of huidige welvaart) | Variabel; beïnvloedbaar door framing |
| Status | Normative (hoe iemand *zou moeten* beslissen) | Descriptive (hoe mensen *daadwerkelijk* beslissen) |

---

## Gerelateerde Pagina's

→ [[decision-theory]] — expected utility theory; normatief raamwerk
→ [[cognitive-biases]] — loss aversion, framing effect, sunk cost, endowment effect, certainty effect
→ [[heuristics]] — probability weighting als heuristisch proces
→ [[dual-process-theory]] — System 1 stuurt prospect-theoretische reacties
→ [[consumer-decision-making]] — toegepast op aankoopbeslissingen
← [[kahneman-thinking-fast-and-slow]] | [[daniel-kahneman]]
