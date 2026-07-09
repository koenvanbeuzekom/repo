---
tags: #concept #research-design #quantitative #statistics #complete
---
# Probability Sampling

**Bron:** [[naked-statistics-wheelan]] (H. 10 — Polling and Public Opinion; H. 7–8 — Data and CLT)
**Status:** #complete
**Tier:** 2 — nodig vóór [[research-methods-in-marketing]] en het groepsexamen van [[understanding-the-consumer]]
**Nodig voor:** [[survey-design]] | [[research-methods-in-marketing]] | [[master-thesis-requirements]]

---

## Wat het is

Bij probability sampling heeft elke eenheid in de doelpopulatie een **bekende, niet-nul kans** om geselecteerd te worden. Deze eigenschap is wat statistische inferentie mogelijk maakt — de wiskundige rechtvaardiging om te generaliseren van een steekproef naar een populatie.

**Het kernwonder (Wheelan H. 10):** Een zorgvuldig getrokken aselecte steekproef van ~1.000 kan een populatie van 300 miljoen nauwkeurig representeren. Dit is geen intuïtie — dit is de [[hypothesis-testing|Central Limit Theorem]] in actie.

---

## Waarom random sampling werkt

De **Central Limit Theorem** (→ [[hypothesis-testing]]) garandeert dat steekproefgemiddelden en steekproefproporties bij benadering normaal verdeeld zijn rond de werkelijke populatiewaarde, *ongeacht de onderliggende populatieverdeling*, zolang:
- de steekproeftrekking random is
- n redelijk groot is (vuistregel: n ≥ 30)

Dit betekent dat je precies kunt berekenen hoeveel je steekproefschatting waarschijnlijk afwijkt — de **standard error**.

**Standard error van een proportie:**
```
SE = √(p̂(1 - p̂) / n)
```
Waarbij p̂ de steekproefproportie is en n de steekproefgrootte.

---

## De Margin of Error

De margin of error (MoE) is de ±bandbreedte rond een steekproefschatting waarbinnen de werkelijke populatiewaarde waarschijnlijk valt (bij een gegeven confidence level, doorgaans 95%).

**Volledige formule (95% confidence):**
```
MoE = 1.96 × √(p̂(1 - p̂) / n)
```

**Praktische benadering** (worst-case p̂ = 0,5; veelgebruikt bij polling):
```
MoE ≈ 1 / √n
```

**Voorbeeld:**
```
n = 1.000 → MoE ≈ 1/√1000 ≈ ±3,2 procentpunt
n = 400  → MoE ≈ 1/√400  = ±5,0 procentpunt
n = 100  → MoE ≈ 1/√100  = ±10,0 procentpunt
```

**Belangrijk inzicht — afnemende meeropbrengst:** Het verdubbelen van n halveert de MoE alleen met een factor √2 (~1,4). Van n=100 naar n=400 halveert de MoE; van n=400 naar n=1.600 halveert hem nogmaals. Heel grote steekproeven zijn duur voor kleine precisiewinst.

---

## Sample Size Formule

Om een gewenste margin of error e te bereiken bij 95% confidence:

```
n = (1.96)² × p̂(1 - p̂) / e²
```

Voor het conservatieve worst-case scenario (p̂ = 0,5):
```
n = 0,9604 / e²
```

**Voorbeeldtargets:**
| Gewenste MoE | Benodigde n |
|---|---|
| ±10% | ~96 |
| ±5% | ~384 |
| ±3% | ~1.068 |
| ±2% | ~2.401 |
| ±1% | ~9.604 |

**Praktische opmerking:** Dit zijn theoretische minima die uitgaan van perfecte random sampling. Echte studies tellen er 20–30% bij op om rekening te houden met verwachte non-respons.

---

## Soorten Probability Sampling

### 1. Simple Random Sampling (SRS)

Elke eenheid heeft een gelijke kans op selectie. Trek n eenheden onafhankelijk van elkaar uit het volledige sampling frame.

**Wanneer gebruiken:** Je hebt een compleet, accuraat sampling frame en de populatie is relatief homogeen.

**Beperkingen:** Vereist een complete lijst van alle populatieleden (vaak niet beschikbaar). Geografisch verspreide populaties zijn duur om te bereiken.

---

### 2. Systematic Sampling

Selecteer elke k-de eenheid uit een geordende lijst, startend op een willekeurig punt.

```
k = populatiegrootte (N) / steekproefgrootte (n)
```

**Voorbeeld:** Klantendatabase van 10.000; je wilt n = 500. k = 20. Kies een willekeurig startpunt tussen 1–20, en neem dan elke 20e klant.

**Wanneer gebruiken:** Handig als er al een lijst bestaat. Ongeveer gelijkwaardig aan SRS als de lijst geen periodiek patroon bevat.

**Risico:** Als de lijst een verborgen periodiciteit heeft die overeenkomt met k, kan systematische bias ontstaan (bijv. een wekelijks patroon bij k=7).

---

### 3. Stratified Sampling

Verdeel de populatie in elkaar uitsluitende **strata** (subgroepen) op basis van een relevant kenmerk, en trek vervolgens een SRS binnen elk stratum.

**Twee benaderingen:**
- **Proportionate stratified:** Steekproefgrootte per stratum proportioneel aan de grootte van het stratum in de populatie
- **Disproportionate stratified:** Oversample kleine maar belangrijke strata voor voldoende power; weeg resultaten bij het combineren

**Wanneer gebruiken:** De populatie bevat herkenbare subgroepen waarvan je wilt zorgen dat ze vertegenwoordigd zijn (bijv. leeftijdsgroepen, regio's, klantsegmenten). Vermindert sampling error vergeleken met SRS.

**Marketingvoorbeeld:** Brand tracker voor een product met bekende regionale variatie — stratificeer naar regio om te zorgen dat alle regio's vertegenwoordigd zijn, ook als de noordelijke regio maar 8% van de populatie is.

---

### 4. Cluster Sampling

Verdeel de populatie in **clusters** (geografische gebieden, scholen, organisaties), selecteer willekeurig clusters, en onderzoek vervolgens alle (of een random steekproef van) leden binnen de geselecteerde clusters.

**Wanneer gebruiken:** Er bestaat geen compleet sampling frame voor individuen; clusters zijn natuurlijke eenheden (bijv. klaslokalen, winkels, postcodes).

**Trade-off:** Efficiënter uit te voeren dan SRS (geconcentreerd veldwerk), maar statistisch minder efficiënt — mensen binnen een cluster lijken vaak op elkaar, dus krijg je minder onafhankelijke informatie per respondent. Vereist correctie via het **design effect** in de analyse.

---

### Vergelijkingstabel

| Methode | Frame vereist | Controle over subgroepen | Kosten | Statistische efficiëntie |
|---|---|---|---|---|
| Simple random | Complete lijst | Nee | Hoog (verspreid) | Hoogst |
| Systematic | Complete lijst | Nee | Gemiddeld | ~SRS |
| Stratified | Complete lijst + stratuminfo | Ja | Gemiddeld | Hoger dan SRS |
| Cluster | Alleen lijst van clusters | Beperkt | Laag | Lager dan SRS |

---

## Het Sampling Frame Probleem

Het sampling frame is de **operationele definitie van je populatie** — de lijst waaruit je daadwerkelijk steekproeft. Fouten in het frame veroorzaken [[survey-design|coverage error]]:

- **Under-coverage:** Sommige populatieleden hebben geen kans om geselecteerd te worden (bijv. mensen zonder internettoegang die uitgesloten worden van online surveys)
- **Over-coverage:** Niet-leden worden in het frame opgenomen (bijv. verouderde e-mailadressen)
- **Duplicatie:** Leden komen meerdere keren voor (verhoogt hun selectiekans)

**De les van Gallup vs. Literary Digest (Wheelan H. 10):** In 1936 voorspelde Gallup correct Roosevelts overwinning met 50.000 zorgvuldig gekozen respondenten. De Literary Digest had 2,4 miljoen reacties en zat er catastrofaal naast. Het verschil zat volledig in het sampling frame: Gallup steekproefde representatief; het frame van de Digest sloot systematisch armere, pro-Roosevelt kiezers uit.

**Regel:** Een grote vertekende steekproef is erger dan een kleine representatieve. n kan frame-problemen niet oplossen.

---

## Sampling Error vs. Andere Fouten

Probability sampling geeft je controle over **sampling error** (het verschil tussen steekproefschatting en werkelijke populatiewaarde door toeval). Het lost niet op:
- Coverage error (frame komt niet overeen)
- Non-response error (wie weigert of niet bereikt kan worden)
- Measurement error (slechte vragen)

→ Zie [[survey-design]] voor het volledige Total Survey Error framework.

---

## Relevantie voor dit Programma

| Vak | Toepassing |
|---|---|
| [[understanding-the-consumer]] | Groepsexamen vereist het ontwerpen van een studie — sampling strategie moet benoemd en onderbouwd worden |
| [[research-methods-in-marketing]] | Methodologiehoofdstuk moet de sampling-aanpak rechtvaardigen en beperkingen erkennen |
| [[master-thesis-requirements]] | Steekproefgrootte en sampling-methode beïnvloeden direct de externe validiteit; thesisbeoordelaars zullen hierop doorvragen |

---

## Verbonden Pagina's

→ [[non-probability-sampling]] — wanneer probability sampling niet haalbaar is
→ [[survey-design]] — het instrument; coverage en non-response errors
→ [[hypothesis-testing]] — CLT en inferentie vanuit steekproeven
→ [[descriptive-statistics]] — samenvatten van steekproefdata
→ [[validity-and-reliability]] — externe validiteit hangt af van representativiteit van de steekproef
← [[naked-statistics-wheelan]] | [[research-stats-gap]]


---

## 🧠 Jouw beurt

> *Vul dit in nadat je de note hebt gelezen. Niet kopiëren — schrijf in je eigen woorden.*

**Mijn eigen woorden** (3–5 zinnen: wat doet dit concept en waarom is het nuttig?):

Probability sampling gaat over dataverzameling d.m.v. steekproeven en de verschillende vormen met betrekking tot groepen. Er zijn 4 soorten en het verschil zit in voornamelijk in het frame en in de controle over de subgroepen. Wat dit doet is zorgen dat iedere groep van een populatie gerepresenteerd wordt binnen de steekproef, het gaat bijvoorbeeld fout wanneer mensen zonder internet worden uitgesloten bij een online survey. Het is nuttig omdat je op deze manier kan generaliseren van steekproef naar populatie op een accurate wijze.

De kern is: **elke eenheid heeft een bekende, niet-nul kans op selectie**. Dit ging notoire mis bij de Digest. Zij sloten systematisch armere kiezers uit via hun frame (telefoonnummers + autobezitters in de jaren '30), waardoor hun n=2,4 miljoen niets waard was. Frame-kwaliteit wint altijd van sample-omvang.

**Wat snap ik nog niet?** (wees eerlijk — dit is voor jou, niet voor een cijfer):

Het is best duidelijk, de schrijftaal van deze note is vooral lastig merk ik. Ik heb al veel enquête's gehouden, maar kan nog niet zo makkelijk identificeren welke waar bij hoorde, waarschijnlijk vooral systematic sampling.

**Verband met iets wat ik al ken** (een ander concept, een voorbeeld uit de praktijk):

Nee, ik kan geen ander concept bedenken.

> Laatste review: *[2-7-2026]*
