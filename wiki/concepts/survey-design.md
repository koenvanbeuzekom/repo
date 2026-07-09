---
tags: #concept #research-design #quantitative #qualitative #complete
---
# Survey Design

**Bron:** [[naked-statistics-wheelan]] (H. 10 — Polling and Public Opinion); aangevuld vanuit kennis over research methods
**Status:** #complete
**Tier:** 2 — nodig vóór [[research-methods-in-marketing]] en het groepsexamen van [[understanding-the-consumer]]
**Nodig voor:** [[understanding-the-consumer]] | [[research-methods-in-marketing]] | [[master-thesis-requirements]]

---

## Wat Surveys Zijn

Een survey is een systematische methode om zelfgerapporteerde data te verzamelen van een gedefinieerde steekproef. Surveys zijn het dominante dataverzamelingsinstrument in marketingonderzoek — gebruikt voor brand tracking, segmentatie, concept testing, attitudemeting, en consumer insights.

**Twee toepassingen:**
- **Descriptief:** kenmerken van een populatie schatten (bijv. merkbekendheid = 42%)
- **Analytisch:** relaties tussen variabelen toetsen (bijv. voorspelt inkomen merkvoorkeur?)

---

## Meetschalen (NOIR)

Voordat je vragen ontwerpt, moet je weten welk meetniveau elke variabele vereist. Dit bepaalt welke statistieken je kunt toepassen.

| Schaal | Eigenschappen | Voorbeeld | Toegestane statistieken |
|---|---|---|---|
| **Nominal** | Alleen categorieën; geen volgorde | Geslacht, merkkeuze, land | Modus, frequentietellingen, chi-square |
| **Ordinal** | Geordende categorieën; intervallen niet gelijk | Likert agreement (1–5), tevredenheidsscore | Mediaan, percentielen, rangcorrelatie |
| **Interval** | Gelijke intervallen; geen echt nulpunt | Temperatuur (°C), NPS-score | Gemiddelde, SD, correlatie, regressie |
| **Ratio** | Gelijke intervallen + echt nulpunt | Leeftijd, inkomen, aankoopfrequentie | Alle statistieken inclusief ratio's |

**Belangrijke implicatie:** Ordinale data (bijv. een 5-punts Likert-schaal) behandelen als interval is gangbaar in marketingonderzoek — technisch omstreden, in de praktijk wijdverbreid. Ken het onderscheid voor de methodologische onderbouwing van je thesis.

---

## Soorten Vragen

### Gesloten Vragen
Vaste antwoordopties; makkelijker quantitatief te analyseren.

| Type | Format | Beste toepassing |
|---|---|---|
| **Dichotomous** | Ja/Nee | Eenvoudige feitencontroles |
| **Multiple choice** | Eén optie selecteren | Merkbekendheid, demografie |
| **Likert-schaal** | 1–5 of 1–7 mee eens–oneens | Attitudes, meningen (ordinal → behandeld als interval) |
| **Semantic differential** | Bipolaire bijvoeglijke naamwoorden (bijv. 1=Modern ↔ 7=Ouderwets) | Merkimago, perceptual mapping |
| **Rating scale** | Numerieke beoordeling van één attribuut | Tevredenheid, aanbevelingsintentie |
| **Ranking** | Een set opties op volgorde zetten | Relatieve voorkeur, prioriteit |

### Open Vragen
Respondenten antwoorden in eigen woorden; rijkere data maar lastiger te analyseren.
- Goed voor exploratieve fases — het vocabulaire begrijpen dat consumenten gebruiken
- Geanalyseerd via [[thematic-analysis]] of content analysis
- Minder geschikt voor grote steekproeven (coderen is arbeidsintensief)

### Hybride: NPS (Net Promoter Score)
Eén ratingvraag (0–10: "Hoe waarschijnlijk is het dat je ons aanbeveelt?") plus één open vraag ("Waarom?"). Veelgebruikt in de praktijk; methodologisch omstreden in de academische wereld.

---

## Het Total Survey Error Framework

Fouten in surveys komen uit twee bronnen: **sampling errors** (wie je vraagt) en **non-sampling errors** (hoe je vraagt en hoe ze antwoorden).

```
Total Survey Error
├── Sampling error       → zie [[probability-sampling]]
└── Non-sampling error
    ├── Coverage error
    ├── Non-response error
    └── Measurement error
```

### Coverage Error
Het sampling frame (de lijst waaruit je trekt) komt niet overeen met de doelpopulatie.

**Klassiek voorbeeld (Wheelan H. 10):** De *Literary Digest* peiling voor de Amerikaanse presidentsverkiezingen van 1936 stuurde stembiljetten naar 10 miljoen mensen, getrokken uit telefoonboeken en autoregistraties — waardoor systematisch arme kiezers gemist werden die op Roosevelt stemden. Resultaat: voorspelde een overwinning van Landon; Roosevelt won met een aardverschuiving. 2,4 miljoen reacties, en toch volledig fout.

**Marketingimplicatie:** Een online survey onder de social-media-volgers van je merk dekt betrokken fans, niet je markt. Het sampling frame bepaalt wie er in je steekproef kan zitten.

### Non-Response Error
Mensen die wel reageren, verschillen systematisch van mensen die dat niet doen.

- Lage responspercentages verhogen het risico op non-response bias
- Non-respondenten zijn vaak minder betrokken, hebben minder tijd, of staan negatiever tegenover het onderwerp
- Kan niet opgelost worden door de steekproefgrootte te verhogen; vereist ontwerpmaatregelen (incentives, follow-up, timing)

### Measurement Error
De vraag of het antwoordformat levert antwoorden op die de werkelijke attitudes of gedragingen niet weerspiegelen. Bronnen:

| Bron | Beschrijving | Voorbeeld |
|---|---|---|
| **Social desirability bias** | Respondenten antwoorden zoals ze denken dat het *hoort* | Duurzaam koopgedrag wordt overgerapporteerd |
| **Recall bias** | Onnauwkeurige herinnering van eerder gedrag | "Hoe vaak heb je vorige maand X gekocht?" |
| **Acquiescence bias** | Neiging om het eens te zijn met stellingen, ongeacht de inhoud | Sterk geformuleerde mee eens–oneens schalen |
| **Anchoring / order effects** | Eerdere vragen sturen antwoorden op latere vragen (→ [[cognitive-biases]]) | Vragen naar kwaliteit voordat naar prijs gevraagd wordt, beïnvloedt WTP |
| **Framing effects** | Vraagformulering verandert het antwoord | "Moeten we belastingen *verlagen*?" vs. "Moeten we investeringsuitgaven *verhogen*?" |
| **Leading questions** | Vraag impliceert een gewenst antwoord | "Ben je het er niet mee eens dat Merk X het beste is?" |
| **Double-barrelled questions** | Twee ideeën in één vraag | "Hoe tevreden ben je over de prijs en de kwaliteit?" |

---

## Principes voor Vraagontwerp

1. **Eén idee per vraag** — nooit double-barrelled
2. **Neutrale formulering** — vermijd het impliceren van een correct antwoord
3. **Elkaar uitsluitende en uitputtende antwoordopties** — vooral bij gesloten vragen
4. **Vermijd jargon** — gebruik het vocabulaire dat je respondenten daadwerkelijk gebruiken
5. **Funnelstructuur** — begin breed, ga naar specifiek; stel gevoelige vragen niet als eerste
6. **Let op de volgorde van vragen** — latere antwoorden worden verankerd door eerdere vragen
7. **Balanceer schalen** — gelijk aantal positieve en negatieve opties op een Likert-schaal
8. **Bied "weet niet" / "niet van toepassing" aan** — forced-choice op onkenbare items creëert ruis

---

## Pilot Testing

Voer altijd een kleine pilot uit (5–10 deelnemers) vóór volledige uitrol:
- Identificeer verwarrende vragen
- Controleer de invultijd (respondent fatigue = afname van datakwaliteit)
- Test logica-skips en routing
- Detecteer order effects

---

## Survey Modes

| Mode | Sterke punten | Zwakke punten |
|---|---|---|
| **Online (zelfinvulling)** | Lage kosten, grote schaal, geen interviewer bias | Lage respons; sampling frame beperkingen; geletterdheid vereist |
| **Interview (telefonisch/face-to-face)** | Hogere respons, doorvragen mogelijk | Interviewer bias; kosten; verhoogde social desirability |
| **Postaal** | Bereikt niet-digitale populaties | Zeer lage respons; traag |
| **Mixed mode** | Combineert sterke punten | Mode effects — antwoorden variëren per mode |

---

## Ethiek in Survey Research

- Informed consent — deelnemers moeten het doel kennen en hun recht om zich terug te trekken
- Anonimiteit vs. vertrouwelijkheid — ken het verschil en wees accuraat in wat je belooft
- Gevoelige onderwerpen vereisen extra zorg (inkomen, gezondheid, politiek)
- Verplichtingen rond gegevensbescherming (GDPR in EU/Zweden)

---

## Relevantie voor dit Programma

| Vak | Toepassing |
|---|---|
| [[understanding-the-consumer]] | Groepsexamen = ontwerpen en uitvoeren van een empirische studie. Survey is waarschijnlijk het instrument. Coverage error en measurement error zijn de meest gemaakte fouten door studenten. |
| [[research-methods-in-marketing]] | Methodologiehoofdstuk vereist het onderbouwen van de instrumentkeuze en het documenteren van ontwerpbeslissingen |
| [[master-thesis-requirements]] | Surveykwaliteit bepaalt direct de datakwaliteit — fouten hier kunnen niet gecorrigeerd worden in de analyse |

---

## Verbonden Pagina's

→ [[probability-sampling]] — wie je vraagt (sampling error)
→ [[non-probability-sampling]] — wanneer random sampling niet haalbaar is
→ [[validity-and-reliability]] — meetkwaliteit; construct validity; interne consistentie
→ [[cognitive-biases]] — anchoring, framing, social desirability als measurement threats
→ [[descriptive-statistics]] — hoe surveydata na verzameling wordt samengevat
→ [[hypothesis-testing]] — surveys leveren data voor significantietoetsing
→ [[research-philosophy]] — positivistische traditie geeft de voorkeur aan gestructureerde surveys; interpretivistische traditie geeft de voorkeur aan open vragen
← [[naked-statistics-wheelan]] | [[research-stats-gap]]


---

## 🧠 Jouw beurt

> *Vul dit in nadat je de note hebt gelezen. Niet kopiëren — schrijf in je eigen woorden.*

**Mijn eigen woorden** (3–5 zinnen: wat doet dit concept en waarom is het nuttig?):

Survey design is het ontwerpen van data ophalen bij mensen, hier wordt houvast gegeven hoe je een goede enquête opbouwt, welke manieren er zijn wat de voor en nadelen zijn per manier en waar je rekening mee moet houden bij het ontwerpen van enquêtes en vragenlijsten. Dit is zeker nuttig, vooral als ik kijk naar mijn onderzoek voor Heroes Made in Asia.

**Wat snap ik nog niet?** (wees eerlijk — dit is voor jou, niet voor een cijfer):

Wat ik nog niet snap is welke methode wanneer de beste methode is en wanneer ik welke antwoordoptie kies, bijvoorbeeld likert-schaal 

**Verband met iets wat ik al ken** (een ander concept, een voorbeeld uit de praktijk):

Ik ken dit al via mijn Persona onderzoek, maar ook vanuit mijn scriptie voor mijn Bachelor.

## Correctie

Via het NOIR-framework kies je of de antwoordt optie Nominaal, Ordinaal, Interval of Ratio is. Dit betekend grofweg: 
Nominaal, leeftijd, geslacht, land. De antwoordopties staan vast, denk aan categorieën.
Ordinaal, dit heeft te maken met volgorde, bijvoorbeeld likert-5 of tevredenheid.
Interval, gelijke intervallen zonder nul-punt, 0 graden celsius is ook een waarde. NPS-score
Ratio, gelijke intervallen met nulpunt, leeftijd, inkomen, etc.

> Laatste review: *[25-06-2026]*
