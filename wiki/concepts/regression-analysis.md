---
tags: #concept #statistics #quantitative #complete
---
# Regression Analysis

**Bron:** [[naked-statistics-wheelan]] (H. 11–12)
**Status:** Tier 3 — nodig voor scriptie; bouwt voort op [[hypothesis-testing]] en [[descriptive-statistics]]
**Nodig voor:** [[master-thesis-requirements]], [[research-methods-in-marketing]], [[data-driven-decision-making]]

---

## Wat Regressie Doet

Regression analysis schat de relatie tussen één **dependent variable** (de uitkomst die je wilt verklaren) en één of meer **independent variables** (predictoren). Het stelt je in staat om:
- Het effect van X op Y te kwantificeren
- Te controleren voor confounding variables
- Te beoordelen hoe goed een set variabelen een uitkomst verklaart
- Voorspellingen te doen

---

## Ordinary Least Squares (OLS)

De meest gangbare vorm: **lineaire regressie via Ordinary Least Squares**. Deze methode vindt de lijn (of het hypervlak bij multiple regression) die de som van gekwadrateerde residuen minimaliseert — de verticale afstanden tussen elk waargenomen datapunt en de regressielijn.

**Simple regression (één predictor):**
```
Y = α + βX + ε
```
- Y = dependent variable (uitkomst)
- X = independent variable (predictor)
- α (Alfa) = intercept (waarde van Y wanneer X = 0)
- β (Beta) = slope coefficient (verandering in Y bij een toename van 1 eenheid in X)
- ε (Epsilon) = error term (onverklaarde variatie)

**Marketingvoorbeeld:**
```
Purchase_intention = 2.1 + 0.43 × Brand_trust + ε
```
Interpretatie: voor elke toename van 1 punt in brand trust (op een schaal van 1–10) stijgt de purchase intention gemiddeld met 0,43 punt, met alle andere factoren constant gehouden.

---

## Multiple Regression

**Multiple regression** voegt extra independent variables toe om te controleren voor confounders:

```
Y = α + β₁X₁ + β₂X₂ + β₃X₃ + ε
```

Elke βᵢ vertegenwoordigt het effect van Xᵢ op Y *terwijl alle andere X-variabelen constant worden gehouden*. Deze "controleren voor"-logica is de grote kracht van regressie — het stelt je in staat om het effect van één variabele te isoleren terwijl je rekening houdt met andere.

**Marketingvoorbeeld:** het voorspellen van brand loyalty
```
Loyalty = α + β₁(trust) + β₂(satisfaction) + β₃(price_sensitivity) + ε
```
De coëfficiënten tonen het partiële effect van elke predictor; het zijn geen onafhankelijke correlaties.

---

## R² — Goodness of Fit

**R²** (coefficient of determination) meet het aandeel van de variantie in Y dat door het model wordt verklaard. Bereik: 0 tot 1.

| R²-waarde | Interpretatie |
|---|---|
| R² = 0,00 | Model verklaart niets van de variatie in Y |
| R² = 0,50 | Model verklaart 50% van de variatie in Y |
| R² = 1,00 | Model voorspelt Y perfect (meestal een teken dat er iets mis is) |

**Belangrijk:** een hoge R² betekent niet dat je model klopt. En een "lage" R² is soms juist te verwachten — consumentengedrag is complex, en een marketingmodel dat 20–30% van de variantie verklaart kan nog steeds betekenisvolle inzichten opleveren.

---

## Statistische Significantie van Coëfficiënten

Elke regressiecoëfficiënt heeft een standard error en een t-statistic, wat resulteert in een p-value. Een coëfficiënt wordt als statistisch significant beschouwd bij α = 0,05 als **p < 0,05** — wat betekent dat de variabele waarschijnlijk geen nul-effect heeft, gegeven de data.

→ Zie [[hypothesis-testing]] voor het volledige inferentiekader.

---

## Veelgemaakte Regressiefouten (Wheelan H. 12)

### 1. Lineariteit Aannemen
Regressie gaat uit van een lineaire relatie. Als de werkelijke relatie gebogen is (bijv. advertentie-effectiviteit stijgt eerst en vlakt dan af), zal een lineair model dit verkeerd weergeven.
**Oplossing:** plot residuen; probeer polynomiale of logaritmische transformaties.

### 2. Omitted Variable Bias
Als je een variabele weglaat die gecorreleerd is met zowel X als Y, raakt je coëfficiënt op X vertekend — deze vangt dan zowel het echte effect als het effect van de weggelaten variabele op.

**Marketingvoorbeeld:** onderzoeken of winkelbezoeken de omzet verhogen, zonder te controleren voor inkomen. Inkomen beïnvloedt zowel winkelbezoeken als aankoopbedragen → β zal opgeblazen worden.

### 3. Reverse Causality
De causale richting kan van Y naar X lopen, niet van X naar Y.

**Marketingvoorbeeld:** bedrijven met hogere klanttevredenheid investeren meer in R&D — maar leidt R&D-investering tot tevredenheid, of zorgt hoge tevredenheid voor winstgevendere bedrijven die *kunnen* investeren in R&D?

### 4. Multicollinearity
Wanneer twee independent variables sterk met elkaar gecorreleerd zijn, wordt het onmogelijk om hun individuele effecten te scheiden. Standard errors lopen op; coëfficiënten worden instabiel.

**Symptoom:** kleine veranderingen in de data leiden tot grote schommelingen in coëfficiënten.
**Oplossing:** verwijder een van de gecorreleerde variabelen; gebruik ridge regression; combineer variabelen tot een index.

### 5. Extrapolatie
Het model gebruiken om Y te voorspellen voor waarden van X die ver buiten het bereik van je data liggen. De lineaire relatie geldt daar mogelijk niet.

**Marketingvoorbeeld:** een model van advertentiefrequentie versus herinnering, gebaseerd op data van 1–20 advertentieblootstellingen, mag niet gebruikt worden om herinnering bij 200 blootstellingen te voorspellen.

### 6. Data Mining / p-Hacking
Veel modellen draaien totdat er één p < 0,05 oplevert, blaast de Type I error rate enorm op. Bij 20 tests zal er door toeval alleen al één significant lijken.

**Oplossing:** registreer hypotheses vooraf; gebruik Bonferroni-correctie voor multiple comparisons; rapporteer *alle* gedraaide modellen.

---

## Regressie in Marketingonderzoek

**Veelvoorkomende toepassingen:**

| Onderzoeksvraag | Dependent variable (Y) | Predictoren (X) |
|---|---|---|
| Wat drijft brand loyalty? | Loyalty score | Trust, satisfaction, switching costs |
| Beïnvloedt prijs de bereidheid om te betalen? | WTP | Prijsblootstelling, inkomen, brand equity |
| Wat voorspelt marktaandeel? | Marktaandeel % | Distributie, advertentie-uitgaven, prijsindex |
| Welke survey-items laden op brand equity? | Factor score | Survey-items → [[factor-analysis]] |

---

## Logistic Regression

Wanneer Y binair is (aankoop / geen aankoop; churn / geen churn), wordt **logistic regression** gebruikt in plaats van OLS. Deze voorspelt de *kans* (probability) op een uitkomst. De coëfficiënten worden uitgedrukt als log-odds of odds ratios in plaats van als unit changes.

→ Wordt verder behandeld zodra het scriptieonderwerp is bepaald.

---

## Gerelateerde Pagina's

← [[naked-statistics-wheelan]] | [[descriptive-statistics]] | [[hypothesis-testing]]
→ [[predictive-modelling]] | [[factor-analysis]] | [[ab-testing]]
→ [[quantitative-methods]] | [[survey-design]] | [[validity-and-reliability]]
→ [[master-thesis-requirements]] | [[data-driven-decision-making]] | [[research-stats-gap]]


---

## 🧠 Jouw beurt

> *Vul dit in nadat je de note hebt gelezen. Niet kopiëren — schrijf in je eigen woorden.*

**Mijn eigen woorden** (3–5 zinnen: wat doet dit concept en waarom is het nuttig?):

Dit concept stelt je in staat om doormiddel van constante variabelen te testen, het effect te meten van die variabelen op bijvoorbeeld koopintentie. Dit doe je door naast die constante variabelen verschillende predictoren te houden. Je test iedere keer dezelfde variabel, maar past net iedere keer iets aan om het effect te meten. 

**Wat snap ik nog niet?** (wees eerlijk — dit is voor jou, niet voor een cijfer):

Waarom heet dit regressie, moet het altijd minder worden? Zeg je ik verwacht deze uitkomst en test steeds om iets af te breken van die uitkomst tot dat je weet dat er geen invloeden meer zijn op de uitkomst? Ik weet het niet.

**Verband met iets wat ik al ken** (een ander concept, een voorbeeld uit de praktijk):

Iets wat ik al ken is A/B testen, hier pak je 2 variabelen en zet je ze naast elkaar, in plaats van 1 variabel en hier predictoren aan te hangen.

## Feedback Claude

**Wat klopt:** je snapt dat regressie het effect meet van variabelen op een uitkomst (bijv. koopintentie), en de link naar A/B-testen als verwant concept is een goede instinct.

**Wat klopt niet:** je "eigen woorden" beschrijven eigenlijk een experiment — iets steeds aanpassen en meten. Regressie werkt anders: je hebt één dataset en schat daarin hoeveel Y verandert voor elke eenheid toename in X, terwijl je de andere variabelen constant houdt. Je past niets aan — je _analyseert_ bestaande data. De kracht zit in dat "terwijl je de andere variabelen constant houdt": je kunt het effect van brand trust isoleren ook al variëren inkomen, leeftijd etc. tegelijk in je data.

**Je vraag over de naam:** "regressie" komt van Francis Galton (19e eeuw) die ontdekte dat kinderen van lange ouders gemiddeld minder lang waren dan hun ouders — een terugkeer naar het gemiddelde (_regression to the mean_). De techniek is naar dat fenomeen vernoemd maar heeft die betekenis allang losgelaten. Het hoeft dus niet "minder" te worden — de naam is gewoon historisch.

Dit komt veel terug in How Brands Grow van Byron Sharp: Merken die een uitzonderlijk jaar hebben (hoge groei, hoge loyaliteit) daarna vanzelf terugzakken naar het gemiddelde — niet omdat ze iets fout doen, maar omdat extreme uitkomsten statistisch gezien tijdelijk zijn. Zijn conclusie: marketeers schrijven zichzelf te veel toe als het goed gaat, en gaan te snel ingrijpen als het wat tegenvalt.

**Gecorrigeerde versie voor eigen woorden, ter referentie:**  
Regressie schat de relatie tussen een uitkomstvariabele (Y) en één of meer predictoren (X) in bestaande data. De kracht is dat je het effect van één predictor kunt isoleren terwijl je statistisch controleert voor de andere — zonder dat je een experiment hoeft op te zetten.

> Laatste review: *[25-06-2026]*
