---
tags: #concept #research-design #quantitative #qualitative #complete
---
# Validity and Reliability

**Bron:** [[saunders-rmb]] (H5 tekst — bedreigingen op designniveau, reliability-framework; H11–12 — meetvaliditeit)
**Status:** #complete
**Tier:** 2 — direct getoetst in [[research-methods-in-marketing]] en [[master-thesis-requirements]]
**Nodig voor:** [[understanding-the-consumer]] | [[research-methods-in-marketing]] | [[master-thesis-requirements]]

---

## Het kernonderscheid

**Validity** — meet het instrument of de studie wat het beweert te meten?
**Reliability** — levert het instrument consistente resultaten op onder dezelfde omstandigheden?

Ze zijn verwant maar niet identiek:

```
Reliable maar niet valid:   ●●●●  consistent maar systematisch naast het doel
Valid maar niet reliable:   ●  ●●  ●  raakt het doel gemiddeld, maar inconsistent
Zowel valid als reliable:   ●●●●  consistent ÉN raak
```

**De kernregel:** Een meting kan reliable zijn zonder valid te zijn. Maar het kan niet valid zijn zonder reliable te zijn — als het werkelijk het construct meet, moet het consistente resultaten geven. Reliability is noodzakelijk maar niet voldoende voor validity.

---

## Soorten validity

### 1. Internal Validity (onderzoeksdesign)

Weerspiegelen de bevindingen van de studie correct het oorzaak-gevolgverband dat onderzocht wordt, of zijn ze te verklaren door confounding variables?

→ Uitgebreid behandeld in [[experimental-design]] (randomisatie, bedreigingen voor internal validity).

**In niet-experimenteel onderzoek:** Internal validity hangt af van hoe goed alternatieve verklaringen onder controle worden gehouden via design, steekproeftrekking of statistische correctie. Kwalitatief onderzoek gebruikt het parallelle begrip **credibility** (zie hieronder).

---

### 2. External Validity (generaliseerbaarheid)

Generaliseren de bevindingen voorbij de specifieke steekproef, setting en periode van de studie?

| Dimensie | Vraag | Bedreiging |
|---|---|---|
| **Population validity** | Gelden de resultaten voor andere mensen? | Niet-representatieve steekproef |
| **Ecological validity** | Gelden de resultaten in real-world settings? | Lab- of kunstmatige omstandigheden |
| **Temporal validity** | Gelden de resultaten op andere momenten? | Historische gebeurtenissen specifiek voor de onderzoeksperiode |

**Kwantitatief:** Aangepakt via [[probability-sampling|kansgestuurde steekproeftrekking]] en een voldoende steekproefomvang.
**Kwalitatief:** Aangepakt via **transferability** — voldoende contextuele details geven zodat lezers kunnen beoordelen of het toepasbaar is op hun eigen context.

---

### 3. Construct Validity (meting)

Meet de meting daadwerkelijk het theoretische construct dat het beoogt te representeren?

Dit is de meest complexe vorm van validity — en de belangrijkste voor survey-gebaseerd marketingonderzoek.

#### Content Validity
De meting dekt alle facetten van het construct, niet slechts enkele.

**Voorbeeld:** Een merkloyaliteitsschaal die alleen herhaalaankoopgedrag meet, mist attitudinale loyaliteit — onvolledige dekking van het construct.

**Beoordeling:** Beoordeling door experts; systematische vergelijking met bestaande gevalideerde schalen; literatuuronderzoek naar hoe het construct gedefinieerd wordt.

#### Face Validity
De meting *lijkt* het construct te meten in de ogen van niet-experts.

De zwakste vorm van validity — iets kan hoge face validity en lage construct validity hebben, of andersom. Noodzakelijk maar niet voldoende op zichzelf.

#### Criterion Validity
De meting correleert met een vastgesteld extern criterium (een "gouden standaard").

| Type | Criterium | Wanneer |
|---|---|---|
| **Concurrent** | Correleert met een bestaande gevalideerde meting op hetzelfde moment | Je hebt een bestaande schaal om mee te vergelijken |
| **Predictive** | Voorspelt een toekomstig criterium | Je kunt deelnemers volgen en toetsen aan een uitkomst uit de praktijk |

**Voorbeeld:** Een nieuwe merkattitudeschaal zou moeten correleren met daadwerkelijk aankoopgedrag (predictive) en met een gevestigde merkattitudeschaal (concurrent).

#### Convergent Validity
De meting correleert sterk met andere metingen van *hetzelfde* construct — zelfs als die andere methoden gebruiken.

**Voorbeeld:** Een zelfgerapporteerde meting van prijsgevoeligheid zou moeten correleren met een gedragsmatige meting van prijsgevoeligheid op basis van transactiedata.

#### Discriminant Validity
De meting correleert *zwak* met metingen van *andere* constructen waarmee het geen verband zou moeten hebben.

**Voorbeeld:** Een merkloyaliteitsschaal zou niet sterk moeten correleren met algemene klanttevredenheid (een ander construct). Veel overlap duidt erop dat de twee schalen mogelijk hetzelfde meten — construct-redundantie.

> Convergent + discriminant validity samen = **construct validity** in de volle betekenis. Beoordeeld met de **Average Variance Extracted (AVE)** en de **Heterotrait-Monotrait (HTMT) ratio** in SEM/CFA → [[structural-equation-modelling]]

---

## Soorten reliability

### Internal Consistency
De mate waarin items binnen een schaal die hetzelfde construct meten, onderling correleren.

**Cronbach's alpha (α):**
```
α = (k / (k-1)) × (1 - Σσᵢ² / σ²_total)
```
Waarbij k = aantal items, σᵢ² = variantie van item i, σ²_total = totale schaalvariantie.

**Interpretatiedrempels:**

| α | Beoordeling |
|---|---|
| ≥ 0.90 | Uitstekend (kan duiden op item-redundantie) |
| 0.80–0.89 | Goed |
| 0.70–0.79 | Acceptabel |
| 0.60–0.69 | Twijfelachtig |
| < 0.60 | Slecht — schaal moet herzien worden |

> α = 0.7 is de standaardminimum voor academisch onderzoek. Rapporteer α voor elke multi-item schaal in je scriptiemethodologie.

**Beperking van Cronbach's α:** Het is gevoelig voor het aantal items — meer items verhogen α ongeacht de werkelijke consistentie. Overweeg **McDonald's omega (ω)** als een robuustere alternatief voor kleine schalen.

### Test-Retest Reliability
Hetzelfde instrument afnemen bij dezelfde respondenten op twee verschillende momenten; de resultaten zouden stabiel moeten zijn als het construct stabiel is.

**Wanneer te gebruiken:** Stabiele eigenschappen (persoonlijkheid, merkequity-attitudes). Niet geschikt voor constructen waarvan verwacht wordt dat ze veranderen (stemming, actuele tevredenheid).

**Praktische beperking:** Duur; respondenten kunnen zich hun eerste antwoorden herinneren; het construct kan legitiem veranderen tussen de metingen.

### Inter-Rater Reliability
Twee of meer beoordelaars die onafhankelijk van elkaar dezelfde data coderen of scoren, zouden dezelfde resultaten moeten produceren.

**Beoordeling:**
- **Cohen's kappa (κ)** — voor categorische codering: κ > 0,6 acceptabel; κ > 0,8 goed
- **Intraclass correlation coefficient (ICC)** — voor continue beoordelingsschalen

**Wanneer essentieel:** Thematische analyse-codering; kwalitatieve content-analyse; elke studie waarin menselijke beoordeling de data oplevert.

---

## Validity in kwalitatief onderzoek

Kwantitatieve validity-begrippen vertalen zich niet direct naar kwalitatief werk. Saunders gebruikt (in navolging van Lincoln & Guba) parallelle **trustworthiness**-criteria:

| Kwantitatief begrip | Kwalitatief equivalent | Hoe vastgesteld |
|---|---|---|
| Internal validity | **Credibility** | Langdurige betrokkenheid; member checking; triangulatie |
| External validity | **Transferability** | Thick description; onderbouwing van purposive sampling |
| Reliability | **Dependability** | Audit trail; transparantie van methodologie |
| Objectivity | **Confirmability** | Reflexiviteit; documentatie van de positie van de onderzoeker |

**Member checking:** Bevindingen delen met deelnemers om te bevestigen dat ze hun ervaring weerspiegelen — de belangrijkste credibility-techniek in kwalitatief onderzoek.

**Reflexiviteit:** De onderzoeker erkent expliciet hoe de eigen achtergrond, perspectief en positie de dataverzameling en interpretatie kunnen hebben beïnvloed.

---

## Bedreigingen voor reliability en validity op designniveau (Saunders H5)

*Deze sectie behandelt bedreigingen op het niveau van het onderzoeksdesign — los van de meetbedreigingen hierboven. Relevant voor elke studie die causale of longitudinale claims doet.*

### De credibility-test

Raimond (1993) formuleert de standaard: *"Zal het bewijs en mijn conclusies de strengste toetsing doorstaan?"* Goed onderzoeksdesign verkleint de kans op een fout antwoord. Twee dimensies: reliability en validity.

### Bedreigingen voor reliability (Easterby-Smith et al., 2002)

Drie vragen om reliability op designniveau te beoordelen:
1. Leveren de metingen bij andere gelegenheden dezelfde resultaten op?
2. Komen andere waarnemers tot vergelijkbare observaties?
3. Is er transparantie over hoe betekenis is gegeven aan de ruwe data?

**Vier bedreigingen (Robson, 2002):**

| Bedreiging | Beschrijving | Beheersing |
|---|---|---|
| **Subject/participant error** | Data verzameld op verschillende momenten levert verschillende resultaten op (bijv. vrijdagmiddag vs. maandagochtend) | Kies een consistent, neutraal moment voor dataverzameling |
| **Subject/participant bias** | Respondenten zeggen wat zij denken dat de onderzoeker of manager wil horen | Zorg voor anonimiteit; waarborg onafhankelijkheid van de onderzoeker ten opzichte van het management |
| **Observer error** | Meerdere interviewers stellen vragen op verschillende manieren | Standaardiseer het interviewschema; train interviewers |
| **Observer bias** | Meerdere coderen interpreteren antwoorden verschillend | Gestructureerd coderingsschema; inter-rater reliability → Cohen's κ |

### Bedreigingen voor validity op designniveau (Robson, 2002)

Het meest kritisch bij longitudinale en experimentele designs, maar relevant wanneer er causale claims worden gedaan.

| Bedreiging | Beschrijving | Voorbeeld |
|---|---|---|
| **History** | Een externe gebeurtenis tijdens de studie — niet de interventie — veroorzaakte de verandering | Een merkattitude-onderzoek dat verstoord wordt door een schandaal bij een concurrent halverwege de studie |
| **Testing** | Bewustzijn van het feit dat men gemeten wordt, verandert het gedrag | Telesales-medewerkers vertragen wanneer ze weten dat gesprekstijden worden geregistreerd |
| **Instrumentation** | Het meetinstrument verandert tussen de meetmomenten | De vragenlijst is herzien tussen voor- en nameting |
| **Mortality** | Niet-willekeurige uitval van deelnemers | De meest ontevreden klanten haken af vóór de nameting |
| **Maturation** | Deelnemers veranderen van nature in de tijd, los van de interventie | Werknemers ontwikkelen zich professioneel tijdens een jaar durend managementonderzoek |
| **Ambiguity about causal direction** | Onduidelijk welke variabele welke veroorzaakt | Leidt slechte prestaties → naar een negatieve houding ten opzichte van beoordelingen, of andersom? |
| **Generalisability** | Bevindingen uit één context zijn mogelijk niet overdraagbaar (= external validity) | Conclusies uit een casestudy bij één bedrijf kunnen niet zomaar voor de hele sector worden aangenomen |

**Logische sprongen** (Raimond, 1993): Naast deze formele bedreigingen moet elke stap van de redenering — van steekproeftrekking tot interpretatie — bestand zijn tegen kritische toetsing. Populatie-identificatie → aannames bij dataverzameling → data-interpretatie → reikwijdte van de conclusie — elk van deze stappen kan onjuiste aannames introduceren.

---

## Veelvoorkomende bedreigingen in marketingonderzoek

| Bedreiging | Type | Beschrijving |
|---|---|---|
| **Common method bias** | Construct validity | Zowel de IV als de DV worden gemeten met dezelfde survey op hetzelfde moment — gedeelde method variance verhoogt correlaties kunstmatig |
| **Social desirability bias** | Meetvaliditeit | Respondenten antwoorden zoals zij denken dat het *zou moeten*, niet zoals ze daadwerkelijk voelen → [[cognitive-biases]] |
| **Response format effects** | Meetvaliditeit | Schaalrichting, aantal punten en labels beïnvloeden allemaal de antwoorden, los van de werkelijke attitude |
| **Translation equivalence** | Construct validity | Constructen vertalen zich niet zomaar één-op-één tussen talen/culturen in cross-cultureel onderzoek |
| **Halo effect** | Construct validity | Algemene merkaffectie vertroebelt de beoordelingen van specifieke kenmerken → [[cognitive-biases]] |

---

## Relevantie voor dit programma

| Vak | Toepassing |
|---|---|
| [[understanding-the-consumer]] | Empirisch groepsonderzoek — instrumenten moeten valid en reliable zijn; bespreek dit in de methodesectie |
| [[research-methods-in-marketing]] | Centraal in het methodologiehoofdstuk — onderbouw de validity van het instrument voor elk gemeten construct |
| [[master-thesis-requirements]] | Scriptie-examinatoren zullen vragen: hoe heb je construct validity vastgesteld? Rapporteer Cronbach's α voor alle schalen. Behandel common method bias. |

---

## Verbonden pagina's

→ [[experimental-design]] — internal validity in de zin van onderzoeksdesign
→ [[survey-design]] — vragenlijstontwerp; meetfouten als bedreiging voor validity
→ [[probability-sampling]] — external validity via representatieve steekproeftrekking
→ [[cognitive-biases]] — social desirability, halo effect als bedreigingen voor validity
→ [[qualitative-methods]] — trustworthiness-criteria in kwalitatief onderzoek
→ [[quantitative-methods]] — reliability en validity in kwantitatieve analyse
→ [[structural-equation-modelling]] — AVE, HTMT, CFA voor construct validity (#gap)
← [[saunders-rmb]] | [[research-stats-gap]]


---

## 🧠 Jouw beurt

> *Vul dit in nadat je de note hebt gelezen. Niet kopiëren — schrijf in je eigen woorden.*

**Mijn eigen woorden** (3–5 zinnen: wat doet dit concept en waarom is het nuttig?):

Validity en reliabilty zorgen voor consistentie en betrouwbaarheid in de onderzoeksmethode en de resultaten. Er zijn veel bedreigingen die dit in de weg zitten, voor mijn thesis is het belangrijk een goed onderzoek te ontwerpen die Valide en Realiable zijn zodat deze wanneer kritisch getoests, nog steeds stand houdt. 

- **Reliability** = consistentie — meet je hetzelfde als je het herhaalt?
- **Validity** = meet je wat je _bedoelt_ te meten?

Het verschil: een weegschaal die consequent 2 kg te zwaar aangeeft is **reliable maar niet valid**.

**Wat snap ik nog niet?** (wees eerlijk — dit is voor jou, niet voor een cijfer):

Ik heb veel moeite om de hoeveelheid aan bedreigingen te onthouden, je hebt in deze note veel vormen van vallidity en relliability, deze onthouden vind ik lastig.

**Over de bedreigingen onthouden:** je hoeft ze niet allemaal te kennen. Voor je thesis zijn er drie die echt tellen:

1. **Construct validity** — meet mijn schaal het construct dat ik zeg te meten? (rapporteer Cronbach's α)
2. **Internal validity** — als ik een causaal verband claim, klopt die redenering? (history, common method bias)
3. **External validity** — kan ik generaliseren? (sampling, context)

De rest is context — je herkent ze als je ze tegenkomt.

**Verband met iets wat ik al ken** (een ander concept, een voorbeeld uit de praktijk):

Ik moet hierbij erg denken aan de interpretatie van data, wat kan je concluderen uit onderzoek en wanneer is een claim rechtvaardig. Ook omdat het onderzoeksdesign al invloed heeft op de resultaten.

> Laatste review: *[2-7-2026]*
