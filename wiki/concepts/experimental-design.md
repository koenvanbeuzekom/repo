---
tags: #concept #research-design #quantitative #statistics #complete
---
# Experimental Design

**Bron:** [[naked-statistics-wheelan]] (H. 13 — Program Evaluation)
**Status:** #complete
**Tier:** 2 — nodig vóór het [[understanding-the-consumer]] groepsexamen en [[research-methods-in-marketing]]
**Nodig voor:** [[understanding-the-consumer]] | [[research-methods-in-marketing]] | [[master-thesis-requirements]]

---

## Het Kernprobleem: Causaliteit Vereist Een Counterfactual

Om te weten of X Y *veroorzaakt*, zou je dezelfde eenheid in beide toestanden moeten observeren — behandeld en onbehandeld — tegelijkertijd. Dat is onmogelijk. Experimental design is de set instrumenten die zo dicht mogelijk bij die counterfactual komt.

**De selection bias-valkuil (Wheelan H. 13):**
```
Claim: "Kinderen die het Head Start-programma volgden, verdienden later meer als volwassene."
Probleem: Die kinderen hadden ouders die gemotiveerd genoeg waren om hen aan te melden —
          stabielere thuissituaties, betrokkener verzorgers, hoger uitgangsniveau.
          De vergelijkingsgroep (niet-deelnemers) verschilt systematisch.
```
Elk waargenomen verschil in inkomen kan volledig te wijten zijn aan de gezinsachtergrond, niet aan het programma. Zonder random assignment kun je het effect van de interventie niet scheiden van het effect van wie zich ervoor aanmeldde.

---

## De Randomised Controlled Trial (RCT)

De RCT lost het selection bias-probleem op door deelnemers **willekeurig** aan condities toe te wijzen. Zie [[randomization]] voor het mechanisme; zie [[control-treatment-groups]] voor hoe de groepen worden gedefinieerd.

**Waarom het werkt:** Random assignment doorbreekt de link tussen kenmerken van deelnemers en groepslidmaatschap. Bij voldoende n zullen de treatment- en controlegroep statistisch gelijkwaardig zijn op *alle* baseline-kenmerken — inclusief ongemeten kenmerken waar je niet aan dacht om voor te controleren. Geen enkele observationele of quasi-experimentele methode bereikt dit.

**Kerncomponenten:**
1. **Random assignment** — geen self-selection, geen keuze van de onderzoeker
2. **Controlegroep** — vormt de counterfactual baseline
3. **Treatmentgroep** — ontvangt de interventie
4. **Outcome measurement** — identiek voor beide groepen
5. **Statistische toetsing** — bepaalt of het verschil signaal of ruis is → [[hypothesis-testing]]

---

## Soorten Experimental Design

### True Experimental (RCT)
- Random assignment naar condities ✅
- Onderzoeker controleert de interventie ✅
- Hoogste internal validity ✅
- Voorbeelden: clinical trials, correct uitgevoerde [[ab-testing|A/B-tests]], veldexperimenten met random assignment

### Quasi-Experimental
Geen random assignment — gebruikt natuurlijk voorkomende variatie of een vergelijkingsgroep waarvan beargumenteerd wordt dat deze vergelijkbaar is.

| Design | Mechanisme | Vereiste aanname |
|---|---|---|
| **Pre-post (voor-na)** | Vergelijk dezelfde groep voor vs. na de treatment | Geen externe gebeurtenissen veranderden de uitkomsten tijdens de studie |
| **Non-equivalent control group** | Vergelijk behandelde en onbehandelde groepen die niet random zijn toegewezen | Groepen zijn vergelijkbaar op alle relevante dimensies |
| **Difference-in-differences (DiD)** | Vergelijk de verandering in de treatmentgroep met de verandering in de controlegroep over tijd | Parallel trends — beide groepen zouden zonder treatment in hetzelfde tempo zijn veranderd |
| **Regression discontinuity (RD)** | Vergelijk eenheden net boven vs. net onder een drempelwaarde voor in aanmerking komen | Eenheden rond de drempel zijn verder vergelijkbaar; toewijzingsregel wordt gevolgd |
| **Instrumental variables (IV)** | Gebruik een variabele die de toewijzing van de treatment beïnvloedt maar niet direct de uitkomst | Het instrument is werkelijk exogeen; de exclusion restriction geldt |

### Natural Experiments
Gebeurtenissen buiten de controle van de onderzoeker die quasi-random variatie creëren in blootstelling aan de treatment. De onderzoeker identificeert en benut deze.

**Voorbeeld (Wheelan):** De Oregon Medicaid-loterij selecteerde willekeurig namen van een wachtlijst — wat onderzoekers een natural experimental design gaf om de gezondheidseffecten van Medicaid te evalueren. De loterij zorgde voor random assignment zonder dat de onderzoeker daar controle over had.

**Marketingvoorbeeld:** Een advertising blackout van een merk in één regio door een infrastructuurstoring kan worden benut als natural experiment naar advertentie-effectiviteit.

---

## Between-Subjects vs. Within-Subjects Design

| Design | Structuur | Sterk punt | Zwak punt |
|---|---|---|---|
| **Between-subjects** | Verschillende deelnemers per conditie | Geen carryover-effecten; schone vergelijking | Vereist meer deelnemers; ruis tussen groepen |
| **Within-subjects (repeated measures)** | Dezelfde deelnemers ervaren alle condities | Elke persoon is zijn eigen controle; kleinere n nodig | Volgorde-effecten; leereffecten; vermoeidheid; carryover |
| **Crossover** | Deelnemers krijgen condities in volgorde, gebalanceerd via counterbalancing | Combineert sterke punten | Washout-periode nodig; volgorde-effecten moeten in balans zijn |

---

## Internal Validity

Internal validity = de mate van vertrouwen dat het waargenomen verschil tussen condities wordt veroorzaakt door de treatment, en niet door iets anders.

**Bedreigingen:**

| Bedreiging | Wat het is | Voorbeeld |
|---|---|---|
| **Selection bias** | Groepen verschillen systematisch op baseline | Vrijwilligers vs. niet-vrijwilligers; zelf-geselecteerde treatmentgroepen |
| **History effects** | Externe gebeurtenissen tijdens de studie beïnvloeden de uitkomsten | Economische schok tijdens een marketingexperiment van 6 maanden |
| **Maturation** | Deelnemers veranderen van nature in de tijd, los van de treatment | Consumenten worden tijdens een digital adoption-studie van nature techvaardiger |
| **Testing/instrumentation effects** | De meting zelf verandert wat er gemeten wordt | Een voortest verhoogt bewustzijn van het onderwerp; verandert antwoorden op de natest |
| **Regression to the mean** | Groepen geselecteerd op extreme scores neigen naar het gemiddelde | "Topprestaties" selecteren voor een treatment — die zouden sowieso deels regresseren |
| **Attrition** | Verschil in uitval tussen condities | Treatmentgroep valt vaker uit als de interventie zwaar is |
| **Contamination** | Leden van de controlegroep komen in aanraking met de treatment | Controlegroep komt via sociaal contact in aanraking met de treatment-variant |
| **Demand characteristics** | Deelnemers raden de hypothese en gedragen zich daarnaar | → [[cognitive-biases]] |
| **Experimenter bias** | Onderzoeker beïnvloedt onbewust dataverzameling of coding | Niet-geblindeerde beoordeling van uitkomsten |

→ [[randomization]] elimineert selection bias. Blinding controleert experimenter bias en demand characteristics. Zorgvuldige timing en pre-registration pakken history effects en p-hacking aan.

---

## External Validity

External validity = generaliseerbaarheid van resultaten buiten de specifieke studieomstandigheden.

| Bedreiging | Wat het is |
|---|---|
| **Population validity** | Steekproef is niet representatief; resultaten generaliseren niet naar de doelpopulatie |
| **Ecological validity** | Lab- of gecontroleerde omstandigheden weerspiegelen niet het gedrag in de echte wereld |
| **Temporal validity** | Het effect was waar ten tijde van de studie maar geldt mogelijk later niet meer |
| **Treatment fidelity** | De interventie werd op verschillende locaties of door verschillende beoordelaars anders uitgevoerd |

**De internal-external validity tradeoff:** Strakke experimentele controle verhoogt de internal validity maar verlaagt de ecological validity. Veldexperimenten leveren wat controle in voor generaliseerbaarheid naar de echte wereld.

→ Zie [[validity-and-reliability]] voor het volledige framework inclusief construct validity en reliability (#gap — hierna bouwen).

---

## Blinding

| Type | Wie is geblindeerd |
|---|---|
| **Single-blind** | Deelnemers weten niet in welke conditie ze zitten |
| **Double-blind** | Noch deelnemers, noch outcome-beoordelaars weten de groepstoewijzing |
| **Triple-blind** | Ook analisten zijn geblindeerd tot de analyse is afgerond |

In digitale/marketingexperimenten is blinding vaak automatisch — gebruikers weten niet welke variant ze zien, en het platform serveert condities zonder menselijke tussenkomst.

---

## Pre-Registration

Het publiekelijk registreren van de hypothese, het design, de primaire uitkomstmaat en het analyseplan *voordat* data wordt verzameld:
- Voorkomt **HARKing** (Hypothesising After Results are Known — exploratory bevindingen presenteren als confirmatory)
- Voorkomt **p-hacking** (meerdere analyses uitvoeren of stopregels toepassen totdat p < ,05)
- Toont integriteit aan peer reviewers en scriptie-examinatoren
- Vereist door toptijdschriften; verwacht bij academisch scriptiewerk

---

## Relevantie voor Dit Programma

| Vak | Toepassing |
|---|---|
| [[understanding-the-consumer]] | Groepsexamen — ontwerp een studie; moet onderbouwen of het design causale claims kan ondersteunen |
| [[research-methods-in-marketing]] | Het onderscheid experimenteel vs. niet-experimenteel is fundamenteel voor het methodehoofdstuk |
| [[master-thesis-requirements]] | Examinatoren zullen vragen: rechtvaardigt jouw design causale taal? (bijv. "veroorzaakt" vs. "hangt samen met") |

---

## Gemarkeerde Hiaten

- [[validity-and-reliability]] #gap — internal/external validity, construct validity, reliability — **hierna bouwen**; Saunders H. 5 is waarschijnlijk de bron
- [[sample-size-statistical-power]] #gap — formele power-analyse, G*Power, effect size-maten — vereist een aparte statistiekbron naast Wheelan

---

## Verbonden Pagina's

→ [[ab-testing]] — RCT toegepast op marketing
→ [[control-treatment-groups]] — de twee kerngroepen in elk experiment
→ [[randomization]] — waarom random assignment de gouden standaard is
→ [[hypothesis-testing]] — statistische toetsing van experimentele uitkomsten
→ [[sample-size-statistical-power]] — hoeveel deelnemers nodig zijn (#gap)
→ [[validity-and-reliability]] — volledige behandeling van internal/external validity (#gap)
→ [[survey-design]] — niet-experimentele dataverzameling (contrast)
→ [[cognitive-biases]] — demand characteristics, experimenter bias
← [[naked-statistics-wheelan]] | [[research-stats-gap]]
