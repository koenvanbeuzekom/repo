---
tags: #concept #statistics #quantitative #hypothesis-testing #complete
---
# Hypothesis Testing

**Bron:** [[naked-statistics-wheelan]] (H. 8–9)
**Status:** Tier 1 — fundamenteel voor alle kwantitatief onderzoek
**Nodig voor:** [[data-driven-decision-making]], [[understanding-the-consumer]], [[research-methods-in-marketing]], [[master-thesis-requirements]]

---

## Wat Hypothesis Testing Doet

Statistical hypothesis testing geeft je een principiële manier om te beoordelen of een patroon dat je in steekproefdata waarneemt, waarschijnlijk een echt effect in de populatie weerspiegelt — of gewoon op toeval berust. Het is de ruggengraat van kwantitatief onderzoek en ligt ten grondslag aan elke survey-studie, A/B-test en regressie-gebaseerde analyse die je gaat uitvoeren of lezen.

---

## De Logica van Inferentie

De **Central Limit Theorem** (CLT) maakt inferentie mogelijk. Zelfs als de populatie een niet-normale verdeling heeft, benadert de verdeling van *steekproefgemiddelden* een normale verdeling naarmate de steekproefgrootte toeneemt. Hierdoor kun je de kans berekenen dat je een bepaald steekproefgemiddelde waarneemt als de nulhypothese waar zou zijn.

**Standard error (SE)** — de standaarddeviatie van de sampling distribution van het gemiddelde:

```
SE = SD / √n
```

Een grotere steekproef → kleinere SE → preciezere schatting van het populatiegemiddelde.

---

## De Nulhypothese en Alternatieve Hypothese

| | Definitie | Voorbeeld (A/B-test) |
|---|---|---|
| **H₀ (Nulhypothese)** | Geen effect; geen verschil; de status quo | "Versie A en versie B hebben dezelfde click-through rate" |
| **H₁ (Alternatieve hypothese)** | Er is een effect of verschil | "Versie B heeft een hogere click-through rate dan versie A" |

Je "bewijst" H₁ nooit. Je doet één van twee dingen:
- **H₀ verwerpen** — het bewijs is sterk genoeg om te concluderen dat het effect echt is
- **H₀ niet verwerpen** — onvoldoende bewijs; je kunt niet concluderen dat er een effect bestaat (afwezigheid van bewijs ≠ bewijs van afwezigheid)

---

## De P-Value

**Definitie:** De kans om een resultaat te observeren dat minstens zo extreem is als dat in je data, *uitgaande van de aanname dat de nulhypothese waar is*.

Een kleine p-value betekent dat de data zeer onwaarschijnlijk zou zijn als H₀ waar was → bewijs tegen H₀.

**Veelvoorkomende misinterpretaties:**
- ❌ "p = 0,03 betekent dat er 3% kans is dat de nulhypothese waar is" — onjuist
- ❌ "p < 0,05 betekent dat het effect groot of belangrijk is" — onjuist (zegt niets over de effect size)
- ✅ "p = 0,03 betekent: als de nulhypothese waar zou zijn, zou je deze data slechts 3% van de tijd zo extreem zien"

---

## Het Significantieniveau (α)

De drempel die je vooraf instelt om H₀ te verwerpen. Het conventionele niveau is **α = 0,05**.

```
Als p < α → verwerp H₀ (statistisch significant resultaat)
Als p ≥ α → verwerp H₀ niet
```

**α kiezen:**
- α = 0,05 — standaard in de meeste social science en marketingonderzoek
- α = 0,01 — gebruikt wanneer de kosten van een vals-positief hoog zijn (medische, juridische context)
- α = 0,10 — soms gebruikt in exploratory work waar het missen van een echt effect zwaarder weegt

Het α-niveau is een *menselijke beslissing* — er is niets magisch aan 0,05 (Wheelan; ook Saunders).

---

## Type I- en Type II-Fouten

|  | H₀ is in werkelijkheid WAAR | H₀ is in werkelijkheid ONWAAR |
|---|---|---|
| **H₀ verwerpen** | ❌ **Type I-fout** (vals-positief) | ✅ Correct (power) |
| **H₀ niet verwerpen** | ✅ Correct | ❌ **Type II-fout** (vals-negatief) |

- **Type I-fout (α):** Je concludeert dat er een effect is terwijl dat niet zo is. In marketing: een productvariant lanceren die in werkelijkheid niet beter presteert.
- **Type II-fout (β):** Je mist een echt effect. In marketing: een productvariant stopzetten die in werkelijkheid beter was.

**De afweging:** Het verlagen van α (strengere drempel) verhoogt β. Je kunt beide niet tegelijk minimaliseren zonder de steekproefgrootte te vergroten.

**Statistical power** = 1 − β = de kans om een echt effect correct te detecteren wanneer dat er is. Power van 0,80 betekent dat je 80% kans hebt om een werkelijk effect te detecteren.

---

## Confidence Intervals

Een confidence interval (CI) geeft een bereik van plausibele waarden voor de werkelijke populatieparameter.

```
95% CI = steekproefgemiddelde ± (1,96 × SE)
```

**Interpretatie:** Als je de studie 100 keer zou herhalen, zouden ongeveer 95 van de resulterende confidence intervals het werkelijke populatiegemiddelde bevatten.

**Let op:** "95% confident" betekent niet dat er 95% kans is dat de werkelijke waarde in *dit specifieke* interval ligt — de parameter zit er ofwel in, of niet.

**Waarom CI's nuttiger zijn dan p-values:** Ze vertellen je iets over de *omvang* en *richting* van een effect, niet alleen of het een significantiedrempel overschrijdt. Een resultaat kan statistisch significant zijn maar praktisch betekenisloos (klein effect, grote steekproef).

---

## One-Tailed vs. Two-Tailed Tests

| Type | Gebruik wanneer | Voorbeeld |
|---|---|---|
| **Two-tailed** | Je wilt een verschil in *beide richtingen* detecteren | "Verschilt versie B van versie A?" |
| **One-tailed** | Je hebt een specifieke directionele voorspelling | "Is versie B *beter dan* versie A?" |

One-tailed tests hebben meer power maar vereisen een vooraf gestelde directionele hypothese. In marketingonderzoek zijn two-tailed tests de standaard, tenzij er een sterke vooraf bestaande reden is voor een directionele voorspelling.

---

## Hypothesis Testing in Marketingonderzoek

**Typische toepassingen:**
- **Survey-based studies:** Is de gemiddelde brand trust score significant verschillend tussen twee segmenten?
- **A/B-testing:** Levert de nieuwe advertentietekst een significant hogere CTR op? → [[ab-testing]]
- **Pre/post-studies:** Heeft de campagne het merkbewustzijn significant verschoven?
- **Regressie:** Wijkt de coëfficiënt van een predictorvariabele significant af van nul?

**Veelvoorkomende toetsen die je tegenkomt:**
| Situatie | Toets |
|---|---|
| Twee gemiddelden vergelijken | t-test (independent samples) |
| Gemiddelden vergelijken over 3+ groepen | ANOVA |
| Associatie tussen categorische variabelen | Chi-square |
| Relatie tussen continue variabelen | Pearson-correlatie / regressie |

---

## De Workflow

1. Stel H₀ en H₁ vast *voordat* je data verzamelt
2. Stel α in (meestal 0,05)
3. Verzamel data; bereken de toetsingsgrootheid
4. Bereken de p-value
5. Vergelijk p met α
6. Concludeer: verwerp H₀ of verwerp H₀ niet
7. Rapporteer effect size en CI, niet alleen significantie

---

## Verbonden Pagina's

← [[naked-statistics-wheelan]] | [[descriptive-statistics]]
→ [[regression-analysis]] | [[ab-testing]] | [[survey-design]]
→ [[research-philosophy]] | [[inductive-deductive]] | [[quantitative-methods]]
→ [[data-driven-decision-making]] | [[understanding-the-consumer]] | [[research-stats-gap]]


---

## 🧠 Jouw beurt

> *Vul dit in nadat je de note hebt gelezen. Niet kopiëren — schrijf in je eigen woorden.*

**Mijn eigen woorden** (3–5 zinnen: wat doet dit concept en waarom is het nuttig?):

Het concept hypothesis testing, test of een hypothese aanneembaar is. Hier verschillende tekens voor, zoals een afgeleide van a en van B. Het heeft ook te maken met standaard deviaite en standaard error. Wat ook veel terug komt is of H0 en H1 waar of onwaar is. Voor Marketing is 0,05 a al genoeg.

Ik heb terug gelezen, H0 is geen effect en H1 is wel effect, alleen bewijs je H1 niet, maar verwerp H0. Oftewel het is niet dat het klopt, maar het klopt niet, niet.

**Wat snap ik nog niet?** (wees eerlijk — dit is voor jou, niet voor een cijfer):

Ik snap nog niet wanneer je dit gebruikt, ik ken de tekens nog niet zo goed, bijvoorbeeld wat is H1, maar dat leer ik zo.

**Verband met iets wat ik al ken** (een ander concept, een voorbeeld uit de praktijk):

Het is een vorm van valideren, dat ken ik al, maar niet op basis van formules en cijfers.

---

### 📌 Correctie/aanvulling (review 10-06-2026)

- **α en β zijn geen "afgeleides"** (dat is een calculus-term) — het zijn gewoon Griekse letters die kansen voorstellen: **α** = kans op een Type I-fout (vals-positief, het significantieniveau dat je vooraf instelt), **β** = kans op een Type II-fout (vals-negatief). Geen differentiëren nodig.
- **H1 simpel uitgelegd:** H1 is gewoon het tegenovergestelde van H0. Zegt H0 "geen verschil", dan zegt H1 "er is wel een verschil". Bij een A/B-test: H1 = "versie B presteert beter dan versie A".
- **Wanneer gebruik je dit?** Elke keer dat je wilt weten of een verschil dat je in data ziet toeval is of echt — dus bij elke A/B-test, elk experiment, elke vergelijking tussen groepen.
- **Sterker verband:** het lijkt op een rechtszaak — je gaat uit van "onschuldig tot het tegendeel bewezen is" (H0 = geen effect), en je hebt sterk bewijs nodig om te "veroordelen" (H0 te verwerpen).

> Laatste review: *[10-06-2026]*
