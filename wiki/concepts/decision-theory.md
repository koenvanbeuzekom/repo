---
tags: #concept #statistics #quantitative #decision-theory #complete
---
# Decision Theory

**Bron:** [[naked-statistics-wheelan]] (H. 5 — Basic Probability); [[kahneman-thinking-fast-and-slow]] (Delen II–IV)
**Status:** #complete
**Nodig voor:** [[data-driven-decision-making]] (Semester 1, Week 1 — hoogste urgentie)

---

## Wat Het Is

Decision theory is de studie van hoe individuen en organisaties keuzes maken, met name onder onzekerheid of bij onvolledige informatie. Het combineert probability, statistiek en economie om kaders te bieden voor het structureren en evalueren van beslissingen.

Twee takken:
- **Normative** — hoe beslissingen *zouden moeten* worden genomen (rational choice, expected utility theory)
- **Descriptive** — hoe beslissingen *daadwerkelijk* worden genomen (cognitive biases, heuristics → zie [[consumer-decision-making]])

---

## Kernconcepten

### Expected Value (EV)

**Expected value** = het kans-gewogen gemiddelde van mogelijke uitkomsten.

```
EV = Σ [P(uitkomst) × Waarde(uitkomst)]
```

**Voorbeeld (Wheelan H. 5):** een spel betaalt $100 als je kop gooit, niets bij munt.
```
EV = 0,5 × $100 + 0,5 × $0 = $50
```
Een rationele actor speelt mee als de inleg lager is dan $50.

**Verzekeringen en EV:** een verzekering is een aankoop met een negatieve expected value (de verzekeraar moet winst maken). Toch rationeel om te kopen, omdat de *disutility* van een catastrofaal verlies veel groter is dan de premiekosten — daarom is expected utility (en niet de ruwe EV) het betere beslissingscriterium.

**Law of Large Numbers:** naarmate het aantal trials toeneemt, convergeert het waargenomen gemiddelde naar de expected value. Verzekeraars kunnen dekking aanbieden omdat over duizenden polissen heen de werkelijke uitbetalingen de actuariële voorspellingen benaderen.

### Expected Value vs. Expected Utility
- **Expected value (EV)** — kans-gewogen gemiddelde van uitkomsten in geld
- **Expected utility** — kans-gewogen gemiddelde van *tevredenheid* met uitkomsten
- **Risk aversion** — een zekere uitkomst verkiezen boven een risicovolle met dezelfde expected value (afnemend marginaal nut van geld)

*Marketingtoepassing:* consumenten die garanties, uitgebreide garanties of premium producten kopen, betalen vaak meer dan de EV — ze kopen reductie van onzekerheid, niet alleen functionaliteit.

### Beslissen Onder Onzekerheid
- **Risk** — kansen zijn bekend (bijv. een muntworp)
- **Uncertainty** (Knightiaans) — kansen zijn onbekend (bijv. toetreding tot een nieuwe markt)
- **Ambiguity** — zelfs de structuur van mogelijkheden is onduidelijk

### Decision Trees
- Visueel raamwerk voor het structureren van opeenvolgende beslissingen met probabilistische uitkomsten
- **Nodes:** beslismomenten (vierkanten) en kanselementen (cirkels)
- **Branches:** mogelijke uitkomsten met toegekende kansen
- **Berekening:** werk achterwaarts (backward induction) — bereken de EV bij elk kansknooppunt, kies dan de beslistak met de hoogste waarde

**Voorbeeld:**
```
Nieuw product lanceren?
├── [P=0,4] Succes → €500k winst
└── [P=0,6] Mislukking → −€100k verlies

EV = 0,4(500) + 0,6(−100) = 200 − 60 = €140k
```
→ Positieve EV → lanceren (uitgaande van risiconeutraliteit en geen beter alternatief).

### Bayesian Reasoning
- Het bijwerken van overtuigingen (kansen) naarmate nieuw bewijs binnenkomt
- Bayes' theorema: P(A|B) = P(B|A) × P(A) / P(B)
- Relevant voor predictive modelling en het updaten van data

---

## Behavioural Decision Theory (Kahneman & Tversky)

Klassieke decision theory gaat uit van rationele actoren die expected utility maximaliseren. Behavioural decision theory — gebaseerd op [[dual-process-theory|dual process theory]] en [[prospect-theory|prospect theory]] — documenteert hoe echte beslissingen *systematisch* van dit ideaal afwijken.

### Waarom Afwijkingen Systematisch Zijn, Niet Willekeurig

[[dual-process-theory|System 1]] (snel, automatisch) domineert de meeste beslissingen. Het gebruikt [[heuristics]] — mentale vuistregels — die meestal voldoende zijn maar in specifieke situaties voorspelbare fouten opleveren. Deze fouten zijn geen ruis; ze zijn patroonmatig en uitbuitbaar.

### Belangrijkste Afwijkingen

| Afwijking | Mechanisme | Implicatie voor beslissingen |
|---|---|---|
| **Loss aversion** | Verliezen voelen ~2× erger dan gelijkwaardige winsten ([[prospect-theory]]) | Status quo wordt verkozen; bezuinigingen op bestaande budgetten worden sterker weerstaan dan gelijkwaardige uitgavenverhogingen |
| **Framing effects** | Dezelfde informatie anders gepresenteerd → andere keuzes | "90% overlevingskans" vs. "10% sterftekans" — identieke feiten, systematisch andere keuzes |
| **Anchoring** | Schattingen worden vertekend richting een initiële referentiewaarde | Het eerste getal dat je tegenkomt, domineert latere schattingen; onderhandelingen worden verankerd door openingsbiedingen |
| **Availability bias** | Het gemak van herinneren wordt gebruikt als proxy voor kans | Recente, levendige mislukkingen (of successen) sturen risico-inschattingen onevenredig |
| **Overconfidence** | Voorspellingsintervallen te smal; vertrouwen ≠ accuraatheid | Planning fallacy: tijd en kosten worden systematisch onderschat |
| **Certainty effect** | Zekere uitkomsten wegen zwaarder dan zeer waarschijnlijke uitkomsten | Mensen betalen een premie voor 100% versus 95%; garanties krijgen prijzen boven de expected value |
| **Sunk cost fallacy** | Onomkeerbare kosten uit het verleden beïnvloeden toekomstige beslissingen | Doorgaan met slechte projecten om een verlies niet te hoeven erkennen |

### De Planning Fallacy

Met name relevant voor zakelijk werk en scriptiewerk:
- Beslissers nemen een **inside view** — ze stellen zich hun specifieke plan voor, ankeren op een best-case scenario, en raadplegen de base rate niet (hoe lang/duur soortgelijke projecten daadwerkelijk zijn)
- Correctie: **reference class forecasting** — zoek vergelijkbare afgeronde projecten en gebruik hun verdeling om verwachtingen te bepalen
- Toepassing: bij het inschatten van tijdlijnen voor de scriptie of groepsprojecten, pas outside-view-denken toe — hoe lang duren dit soort dingen écht?

### Prospect Theory en Zakelijke Beslissingen

[[prospect-theory|Prospect theory]] voorspelt specifieke patronen bij managers:
- Bedrijven die mogelijke verliezen tegemoet zien, worden risicozoekend (escalation of commitment)
- Bedrijven in een winstpositie worden risicomijdend (accepteren suboptimale zekere uitkomsten)
- De *framing* van zakelijke problemen (winst vs. verlies) verschuift systematisch de risicovoorkeur van de beslisser

→ Volledige behandeling: [[prospect-theory]] | [[cognitive-biases]] | [[heuristics]]

---

## Relevantie voor Dit Programma

| Vak | Hoe decision theory voorkomt |
|---|---|
| [[data-driven-decision-making]] | Kernonderwerp — problemen structureren, onzekerheid managen, analytische uitkomsten evalueren |
| [[understanding-the-consumer]] | Descriptive tak — hoe consumenten daadwerkelijk beslissen (biases, heuristics) |
| [[master-thesis-requirements]] | Methodologische onderbouwing — analytische keuzes verdedigen |

---

## Bronnen

- [[naked-statistics-wheelan]] (H. 5 — Basic Probability: expected value, EV-voorbeelden, law of large numbers, verzekeringen) ✅
- [[kahneman-thinking-fast-and-slow]] (Delen II–IV: heuristics, cognitive biases, prospect theory, framing, loss aversion) ✅

---

## Gerelateerde Pagina's

→ [[data-driven-decision-making]] | [[understanding-the-consumer]] | [[predictive-modelling]]
→ [[descriptive-statistics]] | [[hypothesis-testing]]
→ [[dual-process-theory]] | [[heuristics]] | [[cognitive-biases]] | [[prospect-theory]]
← [[research-stats-gap]] | [[kahneman-thinking-fast-and-slow]] | [[naked-statistics-wheelan]]


---

## 🧠 Jouw beurt

> *Vul dit in nadat je de note hebt gelezen. Niet kopiëren — schrijf in je eigen woorden.*

**Mijn eigen woorden** (3–5 zinnen: wat doet dit concept en waarom is het nuttig?):

Decision theory maakt duidelijk hoe mensen en bedrijven keuzen maken en hoe deze keuzen worden beïnvloed. Bijvoorbeeld door heuristiek of bias. Je heb normative (hoe het zou moeten) en Descriptive (hoe het daadwerkelijk gebeurt). In deze theory zitten erg interessante concepten die je vaak terug ziet, maar dan tot de kern verklaard.

**Wat snap ik nog niet?** (wees eerlijk — dit is voor jou, niet voor een cijfer):

Wat ik nog niet zo goed snap is hoe ik het gebruik, hoe ik hier mijn voordeel uit haal en hoe ik zorg dat mijn eigen fallacy's beperkt blijven.

**Verband met iets wat ik al ken** (een ander concept, een voorbeeld uit de praktijk):

Ik heb het boek van Kahneman gelezen, maar als ik het ergens mee zou moeten vergelijken zou ik zeggen: De beinvloedings principes van Cialdini.

---

### 📌 Correctie/aanvulling (review 10-06-2026)

- **Cialdini-vergelijking klopt, met nuance:** beide gaan over voorspelbare patronen in gedrag, maar Cialdini's principes zijn technieken die *anderen* op jou toepassen (overtuiging), terwijl decision theory/Kahneman's biases fouten in *je eigen* denken zijn. Twee kanten van dezelfde medaille.
- **Wat ontbreekt in de samenvatting:** de *behavioural* tak (biases, heuristics) is goed beschreven, maar decision theory is óók een **toolkit** — expected value (EV), expected utility, decision trees, Bayesian reasoning. Dit zijn instrumenten die je in [[data-driven-decision-making]] (hoogste urgentie) moet kunnen *toepassen*, niet alleen herkennen.
- **Hoe gebruik je EV/decision trees?** Zet opties, kansen en uitkomsten op papier, bereken de EV per tak, kies de tak met de hoogste waarde. Toepasbaar op bijv. scriptiekeuzes: "welk onderzoeksdesign kost minder tijd bij gelijke kans op een goed resultaat?"
- **Eigen fallacies beperken:** gebruik **reference class forecasting** (outside view) — in plaats van "dit kost mij 2 weken" (inside view, vaak te optimistisch), kijk hoe lang vergelijkbare taken bij anderen duurden. Concreet toepasbaar tijdens je scriptieplanning.

> Laatste review: *[10-06-2026]*
