---
tags: #concept #research-design #quantitative #statistics #complete
---
# Control- en Treatment-groepen

**Bron:** [[naked-statistics-wheelan]] (Hfst. 13 — Program Evaluation)
**Status:** #complete
**Nodig voor:** [[experimental-design]] | [[ab-testing]] | [[research-methods-in-marketing]]

---

## Definities

**Treatment group** (ook: experimentele groep, interventiegroep)
De deelnemers die de interventie, het programma of de variant ontvangen die wordt getest. De "B" in een A/B-test.

**Control group**
De deelnemers die de interventie niet ontvangen — zij vertegenwoordigen het counterfactual: wat er zou zijn gebeurd zonder treatment. De "A" in een A/B-test.

**Waarom beide nodig zijn:** Zonder een control group kun je het effect van de treatment niet onderscheiden van het effect van tijd, context, regression to the mean, of welke andere factor dan ook die de uitkomst beïnvloedt. Pre-post designs zonder control group zijn juist om deze reden het zwakste experimentele design.

---

## Soorten control groups

| Type | Beschrijving | Wanneer geschikt |
|---|---|---|
| **No-treatment control** | Control group ontvangt niets | Wanneer een placebo-effect geen issue is; de meeste online A/B-tests |
| **Placebo control** | Control group ontvangt een neutrale interventie die de treatment-procedure nabootst maar geen actief component bevat | Medische trials; elk onderzoek waarbij het feit dat je behandeld wordt, gedrag verandert |
| **Active comparator** | Control group ontvangt de huidige best practice of bestaande versie | Wanneer de vraag is "is de nieuwe versie *beter* dan de huidige versie?" in plaats van "werkt het überhaupt?" |
| **Waitlist control** | Control group ontvangt de treatment na de experimentele periode | Ethisch compromis wanneer het volledig onthouden van treatment problematisch is |

**Marketing-default:** De meeste A/B-tests gebruiken een active comparator — de control is de bestaande versie (status quo) en de treatment is de voorgestelde nieuwe variant.

---

## Equivalentie bij baseline vaststellen

Random toewijzing (→ [[randomization]]) zou groepen moeten opleveren die statistisch equivalent zijn op alle kenmerken *vóórdat* de treatment wordt toegepast. Dat is precies het hele punt van randomisatie.

**Pre-test checks:**
- Vergelijk gemiddelden en verdelingen van belangrijke baseline-variabelen tussen groepen
- Een significant verschil bij baseline suggereert dat de randomisatie mogelijk is mislukt of dat de groepen te klein zijn
- Bij kleine experimenten kan stratified randomisation balans op specifieke variabelen waarborgen (→ [[randomization]])

**Balance table:** Rapporteer een tabel met pre-treatment kenmerken (leeftijd, geslacht, eerder koopgedrag, etc.) per groep. Als de groepen equivalent zijn, mag geen enkel kenmerk significant verschillen. Dit is standaardpraktijk in academisch experimenteel onderzoek.

---

## De counterfactual-logica

De control group levert het **counterfactual**: de uitkomst die je voor de behandelde eenheden zou hebben waargenomen, als zij niet behandeld waren.

```
Observed:     Treatment group → outcome_T
              Control group → outcome_C
Estimate:     Average Treatment Effect (ATE) = E[outcome_T] - E[outcome_C]
```

Deze schatting is alleen onvertekend als de groepen vergelijkbaar zijn — wat randomisatie waarborgt. In observationele studies kan de vergelijkingsgroep systematisch verschillen (selection bias), waardoor de schatting vertekend raakt.

---

## Bedreigingen die ontstaan na toewijzing

### Attrition (verschillende uitval)
Als deelnemers in de ene conditie vaker uitvallen — en hun uitval samenhangt met de uitkomst — zijn de overgebleven steekproeven niet langer vergelijkbaar.

**Voorbeeld:** Bij een baantrainingsexperiment kunnen deelnemers die halverwege het programma een baan vinden, uit de treatment group vallen. De overgebleven treatment group is dan een selecte subset — minder vaardig, meer achtergesteld — waardoor de treatment minder effectief lijkt dan hij is.

**Analyse:** Intention-to-treat (ITT)-analyse: analyseer alle deelnemers zoals oorspronkelijk toegewezen, ongeacht of ze de treatment hebben afgerond. Dit behoudt de randomisatie en geeft een conservatieve, onvertekende schatting.

### Contamination (Spillover)
Leden van de control group worden alsnog blootgesteld aan de treatment.

**Voorbeeld:** Een lid van de treatment group vertelt een vriend in de control group over de nieuwe productfunctie. De uitkomst van de control group is nu gedeeltelijk "behandeld".

**Oplossing:** Randomiseer op clusterniveau (huishouden, team, winkel, buurt) in plaats van op individueel niveau wanneer er risico op contamination bestaat.

### Non-Compliance
Leden van de treatment group ontvangen of gebruiken de treatment niet daadwerkelijk; leden van de control group zoeken de treatment juist op.

**Analyse:** Onderscheid tussen Complier Average Causal Effect (CACE) en Intent-to-treat (ITT). Rapporteer beide: ITT geeft het beleidsrelevante effect; CACE schat het effect op degenen die daadwerkelijk hebben meegewerkt.

---

## Blinding en de control group

- **Single-blind:** Deelnemers weten niet in welke groep ze zitten — elimineert demand characteristics bij deelnemers
- **Double-blind:** Ook de beoordelaars van de uitkomst weten de groepstoewijzing niet — elimineert beoordelaarsbias
- **Bij digitale A/B-tests:** Blinding is doorgaans automatisch; gebruikers weten niet dat ze in een variant zitten

→ Zie [[experimental-design]] voor meer over blinding.

---

## Verbonden pagina's

→ [[experimental-design]] — het volledige RCT-framework
→ [[ab-testing]] — control/treatment-structuur in marketingexperimenten
→ [[randomization]] — hoe groepen equivalent worden gemaakt
→ [[hypothesis-testing]] — toetsen of het groepsverschil reëel is
→ [[validity-and-reliability]] — interne validiteit; attrition als validiteitsbedreiging (#gap)
← [[naked-statistics-wheelan]]
