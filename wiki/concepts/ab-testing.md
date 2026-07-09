---
tags: #concept #research-design #quantitative #statistics #marketing #complete
---
# A/B Testing

**Bron:** [[naked-statistics-wheelan]] (H13 — Program Evaluation); [[understanding-the-consumer]] (vak — direct getoetst)
**Status:** #complete
**Tier:** 2 — direct getoetst in [[understanding-the-consumer]] groepsexamen
**Nodig voor:** [[understanding-the-consumer]] | [[data-driven-decision-making]] | [[research-methods-in-marketing]]

---

## Wat het is

Een A/B-test is een **randomised controlled trial toegepast op marketing-, product- en digitale contexten**. Versie A (control — de bestaande baseline) wordt vergeleken met versie B (treatment — de nieuwe variant) door gebruikers of deelnemers willekeurig aan één van beide condities toe te wijzen en een uitkomst te meten.

De statistische logica is identiek aan die van een medische klinische trial of beleidsevaluatie (→ [[experimental-design]]). Wat marketing heeft toegevoegd is schaal: Google, Amazon en Netflix draaien elk duizenden A/B-tests tegelijk.

---

## Hoe het werkt

```
Alle gebruikers
    ↓
Willekeurige toewijzing (50/50 of een opgegeven verdeling)
    ↙           ↘
Groep A          Groep B
(Control)        (Treatment)
Toon versie A    Toon versie B
    ↓                ↓
Meet uitkomst    Meet uitkomst
         ↓
   Vergelijk: is het verschil
   groter dan toevallige variatie?
         ↓
   Hypothesis test → [[hypothesis-testing]]
```

**Wat getest kan worden:** koptekst, kleur/tekst van de CTA-knop, onderwerpregels van e-mails, lay-out van landingspagina's, prijsweergave, productaanbevelingen, onboarding-flows, advertentiecreaties, afrekenstappen, timing van notificaties.

**Wat niet A/B-getest kan worden:** dingen die niet willekeurig toegewezen kunnen worden (merkpositionering, culturele verschuivingen, langetermijneffecten op merkequity).

---

## Statistisch raamwerk

Een A/B-test is een two-sample hypothesis test op proporties (voor conversieratio's, klikratio's) of gemiddelden (voor omzet per gebruiker, sessieduur).

**H₀:** Er is geen verschil tussen variant A en variant B (elk waargenomen verschil is toe te schrijven aan toeval)
**H₁:** Variant B levert een andere uitkomst op dan variant A

De toetsingsgrootheid vergelijkt het waargenomen verschil met de standaardfout van dat verschil:

```
z = (p_B - p_A) / SE_diff

SE_diff = √[ p̄(1-p̄)(1/n_A + 1/n_B) ]

waarbij p̄ = (conversies_A + conversies_B) / (n_A + n_B)
```

Als |z| > 1,96, verwerp H₀ bij α = 0,05 (tweezijdig).

---

## Minimum Detectable Effect (MDE)

De MDE is het kleinste verschil tussen varianten dat je test is ontworpen om te detecteren. Je moet deze vóór het uitvoeren van de test specificeren — het bepaalt direct je vereiste steekproefomvang.

**De MDE kiezen:**
- Een te kleine MDE → enorme steekproef nodig → de test loopt maandenlang
- Een te grote MDE → je detecteert alleen effecten die al groot genoeg zijn om zonder test op te vallen
- Praktische vuistregel: stel de MDE in op de kleinste verbetering die een echte zakelijke beslissing zou veranderen (vaak 1–5 procentpunten voor conversieratio's)

---

## Berekening van de steekproefomvang

Bereken vóór het lanceren van een A/B-test hoeveel observaties je per variant nodig hebt om je MDE betrouwbaar te detecteren. Zonder deze berekening loop je tegen de meest voorkomende A/B-testfout aan: underpowered tests.

**Formule (two-proportion test, gelijke groepsgroottes):**

```
n = (z_α/2 + z_β)² × 2p̄(1 - p̄) / δ²
```

Waarbij:
- `z_α/2 = 1,96` voor α = 0,05 (tweezijdig); `1,645` voor eenzijdig
- `z_β = 0,84` voor 80% power; `1,28` voor 90% power
- `p̄` = baseline conversieratio (huidige proportie voor variant A)
- `δ` = MDE (minimaal te detecteren absolute verschil)
- `n` = vereist aantal observaties **per variant**

**Praktische benadering** (α = 0,05, 80% power):

```
n ≈ 16 × p̄(1 - p̄) / δ²
```

**Voorbeeld:**
```
Baseline conversieratio p̄ = 0,05 (5%)
MDE δ = 0,01 (wil een verbetering van 1pp naar 6% detecteren)

n ≈ 16 × 0,05 × 0,95 / 0,01²
  = 16 × 0,0475 / 0,0001
  = 7.600 per variant → 15.200 totaal
```

**Belangrijk inzicht — afnemende meeropbrengsten:** Het halveren van de MDE verviervoudigt de vereiste steekproef. Steeds kleinere effecten eisen maakt tests al snel onhaalbaar.

→ Voor het volledige power-analyseraamwerk (Cohen's d, G*Power, effect size-conventies): [[sample-size-statistical-power]] #gap

---

## Hoe lang draaien

Berekeningen van de steekproefomvang geven je een doel voor het *aantal observaties*, geen tijdsperiode. Reken dit om naar een duur door te delen door de dagelijkse traffic naar elke variant.

**Minimale looptijd, ongeacht de steekproefomvang:**
- **Minimaal 1–2 volledige bedrijfscycli** (doorgaans minimaal 1–2 weken) om variatie per dag van de week op te vangen
- **Minimaal 1 volledige aankoopcyclus** als de uitkomst een aankoop is (sommige categorieën hebben maandelijkse aankoopcycli)
- **Lang genoeg om noviteitseffecten uit te laten doven** — nieuwe varianten krijgen op korte termijn een engagement-boost puur door nieuwigheid

---

## Power-analyse

**Statistical power** (1 − β) = de kans om een echt effect correct te detecteren wanneer dat aanwezig is.

| Power | β (miskansratio) | Interpretatie |
|---|---|---|
| 0,80 | 0,20 | 80% kans om een echt effect te detecteren; standaardminimum |
| 0,90 | 0,10 | 90% kans; gebruik dit wanneer het missen van een effect kostbaar is |
| 0,50 | 0,50 | Muntje opgooien — onbruikbaar voor besluitvorming |

**Underpowered tests zijn niet neutraal** — ze leveren systematisch misleidende resultaten op:
- Echte effecten worden niet gedetecteerd → echte verbeteringen worden afgeschreven
- De weinige effecten die *wel* significant blijken in een underpowered test zijn waarschijnlijk overschat (winner's curse / publicatiebias)

→ Zie [[hypothesis-testing]] voor het Type I/II-foutenraamwerk.

---

## 8 veelvoorkomende valkuilen

### 1. Te vroeg stoppen (het peeking-probleem)
Tussentijds resultaten checken terwijl de test loopt en stoppen zodra p < 0,05.

**Waarom dit fout is:** De p-value fluctueert tijdens een lopende test. Als je 20 keer checkt en stopt zodra p < 0,05, is je werkelijke vals-positiefpercentage veel hoger dan 5%, zelfs als H₀ waar is. Dit is de meest voorkomende A/B-testfout.

**Oplossing:** Bereken de vereiste n vóór de lancering. Stop wanneer n bereikt is, niet wanneer het dashboard een significant resultaat toont.

---

### 2. Underpowered tests
Een test draaien met te weinig observaties om de werkelijke effect size te detecteren.

**Gevolg:** De meeste echte effecten worden niet gedetecteerd; effecten die wél significant blijken, zijn waarschijnlijk overschatte schattingen (winner's curse).

**Oplossing:** Bereken de steekproefomvang vooraf met de MDE- en power-formule hierboven.

---

### 3. Multiple comparisons (te veel varianten testen)
A/B/C/D/E-tests gelijktijdig draaien zonder correctie.

**Waarom dit fout is:** Bij 5 varianten getest met elk α = 0,05 is de kans op minstens één vals-positief resultaat ~23% (1 − 0,95⁵), niet 5%.

**Oplossing:** Pas een Bonferroni-correctie toe (deel α door het aantal vergelijkingen) of gebruik een vooraf gespecificeerde primaire variant. Gebruik anders een geschikt multivariate testraamwerk.

---

### 4. Geen rekening houden met seizoensinvloeden en weekpatronen
Een test draaien over een gedeeltelijke week of tijdens een ongebruikelijke periode.

**Oplossing:** Draai volledige weken (veelvouden van 7 dagen). Vermijd lanceringen tijdens uitverkopen, feestdagen of nieuwsgebeurtenissen die het gedrag van gebruikers veranderen.

---

### 5. Niet-representatieve traffic
De traffic tijdens de testperiode is niet representatief voor de populatie waar je in geïnteresseerd bent.

**Voorbeelden:** Draaien tijdens een promotionele actie die koopjesjagers aantrekt; starten direct na een productrelaunch die de samenstelling van gebruikers verandert.

---

### 6. Contaminatie / netwerkeffecten
Leden van de control-groep worden via sociaal contact of gedeelde infrastructuur blootgesteld aan de treatment.

**Voorbeelden:** Het testen van een referral-programma — behandelde gebruikers vertellen het aan vrienden, die in de control-groep zitten. Platformeffecten waarbij een verandering in de ervaring van één gebruiker die van anderen beïnvloedt.

**Oplossing:** Randomiseer op socialeplatforms op clusterniveau (huishouden, vriendengroep), niet op individueel niveau.

---

### 7. Praktische significantie negeren
Een overwinning claimen omdat p < 0,05 op een triviaal klein effect.

**Voorbeeld:** Een verbetering van 4,00% naar 4,01% conversieratio is statistisch significant bij n = 1.000.000, maar betekenisloos voor zakelijke beslissingen.

**Oplossing:** Vermeld en evalueer altijd de effect *size*, niet alleen de p-value. Een confidence interval laat de range van plausibele effectgroottes zien. → [[hypothesis-testing]]

---

### 8. Testen op de verkeerde metric
Optimaliseren voor een proximate metric (clicks) die niet correleert met de bedrijfsuitkomst waar het je echt om gaat (omzet, retentie).

**Voorbeeld:** Een variant met een hogere CTR maar een lagere add-to-cart-ratio; een onderwerpregel die opens stimuleert maar geen reacties.

**Oplossing:** Specificeer vooraf een primaire metric die gekoppeld is aan bedrijfswaarde. Secundaire metrics zijn alleen voor verkenning.

---

## Statistical vs. Practical Significance

| | Statistical significance | Practical significance |
|---|---|---|
| **Definitie** | p < α; het is onwaarschijnlijk dat het effect nul is | Het effect is groot genoeg om relevant te zijn voor beslissingen |
| **Wat het bepaalt** | Steekproefomvang (grote n maakt zelfs minieme effecten detecteerbaar) | Effect size in verhouding tot kosten en context |
| **Kun je het ene zonder het andere hebben?** | Ja — een grote n levert p < ,05 op bij betekenisloze effecten | Ja — een kleine n mist echte, grote effecten |
| **Wat te rapporteren** | p-value EN confidence interval EN effect size | De besluitrelevantie van de omvang |

---

## Multivariate testing

Een uitbreiding van A/B-testing waarbij meerdere variabelen tegelijk worden getest met factoriële designs.

- Test 2+ variabelen tegelijk (bijv. koptekst × CTA-knop)
- Efficiënter dan opeenvolgende A/B-tests wanneer er voldoende traffic is
- Vereist een veel grotere steekproef: n groeit multiplicatief met het aantal cellen
- Onthult interactie-effecten die A/B-tests missen (Koptekst A + CTA Rood kan beter presteren dan alle andere combinaties)

Praktische drempel: gebruik multivariate testing wanneer je genoeg traffic hebt om alle cellen voldoende power te geven; gebruik anders sequentiële A/B-tests.

---

## Relevantie voor dit programma

| Vak | Toepassing |
|---|---|
| [[understanding-the-consumer]] | A/B-testing expliciet genoemd in de syllabus; het empirische groepsonderzoek kan dit design gebruiken |
| [[data-driven-decision-making]] | Het evalueren van analytische uitkomsten van bedrijfsexperimenten |
| [[research-methods-in-marketing]] | Experimenteel onderzoeksdesign is een van de methodologie-opties voor het methodehoofdstuk |
| [[master-thesis-requirements]] | Als de scriptie een experimenteel design gebruikt, worden power-analyse en pre-registratie verwacht |

---

## Gemarkeerde hiaten

- [[sample-size-statistical-power]] #gap — **hoogste resterende prioriteit** — power-analyseformule en G*Power-doorloop; nodig voor het ontwerpen van het empirische J2UTCS-onderzoek
- [[validity-and-reliability]] #gap — volledige behandeling van internal/external validity; nodig om A/B-testresultaten kritisch te evalueren
- [[quasi-experimental-design]] #gap — natuurlijke experimenten, DiD, regression discontinuity (H13 behandelt deze voor niet-willekeurige settings)

---

## Verbonden pagina's

→ [[experimental-design]] — het volledige RCT-raamwerk
→ [[control-treatment-groups]] — het definiëren van de vergelijkingsgroepen
→ [[randomization]] — het mechanisme dat A/B-tests valide maakt
→ [[hypothesis-testing]] — p-value, α, Type I/II-fouten, confidence intervals
→ [[sample-size-statistical-power]] — power-analyse en vereiste n (#gap)
→ [[validity-and-reliability]] — internal/external validity (#gap)
→ [[cognitive-biases]] — demand characteristics; noviteitseffecten als vorm van een history-effect
← [[naked-statistics-wheelan]] | [[understanding-the-consumer]] | [[research-stats-gap]]


---

## 🧠 Jouw beurt

> *Vul dit in nadat je de note hebt gelezen. Niet kopiëren — schrijf in je eigen woorden.*

**Mijn eigen woorden** (3–5 zinnen: wat doet dit concept en waarom is het nuttig?):

A/B testen is een test opsplitsen in 2 versie, bijvoorbeeld de kleur van een button. Het klinkt best simpel, maar het meten van de impact kan tot in den treuren. 

**Wat snap ik nog niet?** (wees eerlijk — dit is voor jou, niet voor een cijfer):

De formules snap ik nog niet, ik snap dat een test door veel variabelen beïnvloed kan worden, maar hoe je dit door formules berekend nog niet.

**Verband met iets wat ik al ken** (een ander concept, een voorbeeld uit de praktijk):

Ik ken A/B testen al vanuit e-mailmarketing, iets wat hier op lijkt is bijvoorbeeld verschillende thumbnails op YouTube, niet echt een vergelijkbaar concept aangezien dit hetzelfde is.

> Laatste review: *[13-06-2026]*
