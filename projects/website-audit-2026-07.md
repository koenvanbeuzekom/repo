---
tags: [project, personal-brand, website, audit]
status: active
---
# Website-audit — koenvanbeuzekom.nl vs. benchmarks

> Gegenereerd: 2026-07-09
> Scope: Uitvoering van [[TODO#🏆 Doel: beste personal brand website van Nederland]] — criteria, benchmark, gap-analyse, verbeterplan
> Nieuwe positionering (input voor deze sessie): **"Ik maak gedragswetenschap toegankelijk voor marketeers."**
> Benchmarks (input voor deze sessie): Rutger Bregman, Yvette van Boven, Sanne Cornelissen, Martijn Verspeek

---

## ⚠️ Strategische spanning om eerst te checken

Deze positionering ("gedragswetenschap toegankelijk voor marketeers") staat nergens anders in de vault en wijkt af van twee eerdere documenten:

- [[projects/competitive-brief-personal-brand]] (2026-06-06) adviseerde juist **breedte/generalist "in wording"** als vrije positie, met andere benchmarks (Van Noort, Launspach, Bregman, Klöpping).
- [[projects/campagneplan-personal-brand]] stelt expliciet: *"Geen funnels, geen pop-ups, geen 'boek nu'-knoppen. Dat is geen positionering, dat is houding."*

Een expertise-positionering ("ik maak X toegankelijk voor Y") trekt normaal naar een duidelijker aanbod + CTA-structuur (zie Cornelissen hieronder) — dat botst met de anti-funnel houding uit het campagneplan. Dat hoeft geen probleem te zijn, maar is een keuze die je bewust moet maken, niet iets wat impliciet meeloopt in dit verbeterplan. Ik ga in dit document uit van de nieuwe positionering zoals je 'm nu aanleverde, maar merk de spanning hier expliciet aan.

---

## 1. Criteria (uit TODO)

Positionering/uniciteit · Storytelling · Design & UX · Mobiel · Laadsnelheid · SEO/vindbaarheid · Conversie (leads/contact) · Toegankelijkheid · Contentdiepte

## 2. Benchmark-profielen (kort)

| | Positionering | Sterkste element | Zwakste element |
|---|---|---|---|
| **Rutger Bregman** (rutgerbregman.com) | Morele visionair, internationaal | Autoriteit via externe social proof (Guardian, TED, Vox-quotes i.p.v. eigen bio); rijke content-architectuur (books/essays/media/videos apart) | Essays zijn schaars op de homepage — newsletter/boeken domineren, weinig "leven" |
| **Sanne Cornelissen** (sannecornelissen.nl) | Gedragspsycholoog + AI, "werk slimmer om leuker te leven" | **Precies jouw model**: expertise → eigen methode ("The Shortcut") → social proof (Defensie, Uber, Danone) → heldere CTA's (boek spreker, plan gesprek). Progressieve bio (kort → diep) | Drukke navigatie (meerdere sub-merken: Shortcut, Shortclub, boek) |
| **Martijn Verspeek** (martijnverspeek.nl) | Authentieke ondernemer/spreker, regionaal karakter | Herkenbare eigen taal/format ("Kampvuurgesprekken", "goeiegast") — een claimbaar begrip i.p.v. generiek "keynote" | Sterk verkoop-/ticketgedreven; weinig diepgang buiten events |
| **Yvette van Boven** (yvettevanboven.com) | Toegankelijke thuiskok/illustrator | Warme, consistente visuele identiteit (fotografie + illustratie); duidelijke contentcategorieën | Homepage zelf geeft toe nog "in opbouw" te zijn — geen sterke hero-boodschap |
| **Jij** (koenvanbeuzekom.nl) | "Marketeer, masterstudent en eeuwig nieuwsgierig" + NL→Zweden journey | Eigen, herkenbare visuele stijl (terminal-aesthetic, code-tokens); technisch schoon (Lighthouse Performance 83, Accessibility 96, SEO 100, Best Practices 100 — zie [[wiki/tools/web-design-leerplan]]) | **Geen zichtbare expertise-positionering, geen aanbod, geen social proof, geen CTA buiten nieuwsbrief** |

---

## 3. Grootste gaps

### Gap 1 — Positionering staat niet op de site (grootste gap)
Je hero zegt nu "marketeer, masterstudent en eeuwig nieuwsgierig" + een journey-teaser. Nergens staat "ik maak gedragswetenschap toegankelijk voor marketeers." Cornelissen bewijst hoe dit moet: één zin die *wie-voor-wie-welke-transformatie* combineert, direct onder de hero. Zonder die zin concurreer je niet op je nieuwe positionering — je bent gewoon nog "een marketeer met een journal."

### Gap 2 — Geen aanbod, dus geen conversie
Bregman verkoopt boeken, Cornelissen verkoopt sprekersboekingen/workshops/boek, Verspeek verkoopt events/kampvuurgesprekken. Alle drie hebben een expliciete "dit kun je van mij krijgen"-sectie. Jouw site heeft alleen een nieuwsbrief-CTA. Als "gedragswetenschap toegankelijk maken voor marketeers" de positionering is, ontbreekt het antwoord op: toegankelijk *via wat*? Content? Talks? Een framework? Dit is zowel een contentvraag als een designvraag (zie spanning hierboven — bewust kiezen, niet automatisch een "boek nu"-knop kopiëren).

### Gap 3 — Geen signature concept/methode
Cornelissen heeft "The Shortcut", Verspeek heeft "Kampvuurgesprekken" en "goeiegast" — een claimbaar, herhaalbaar begrip dat je expertise samenvat. Jij hebt nog geen eigen term voor "gedragswetenschap × marketing." Dat maakt content moeilijker herkenbaar en deelbaar.

### Gap 4 — Geen social proof / autoriteit
Bregman leunt zwaar op externe quotes (Guardian, TED). Cornelissen toont klantlogo's (Defensie, Uber, Danone) en testimonials. Jij hebt nog niets — logisch bij een net gelanceerd merk, maar wel een concrete actie: elke keer dat iemand relevants over je werk zegt (LinkedIn-comment, collega-quote, gastoptreden), vastleggen voor later gebruik.

### Gap 5 — Contentdiepte en cadans
Drie journalposts vs. jarenlange output bij alle vier de benchmarks. Verwacht gat gezien levensfase — maar zonder een vaste cadans en een duidelijke contentpijler die de nieuwe positionering bewijst, blijft het gat groeien in plaats van krimpen.

### Gap 6 — Performance-restpunten (kleiner, bekend)
Al gedocumenteerd in [[wiki/tools/web-design-leerplan]] Fase 2b: resterende 404/ChunkLoadError op LiteSpeed JS-combinatie, ~25KB ongebruikte CSS, ~147KB ongebruikte JS (Site Kit), hero-afbeelding kan kleiner. Geen blocker, wel op de lijst.

### Gap 7 — Mobiel & UX-heuristieken nog niet formeel getoetst
Fase 3 van het leerplan (Nielsen-heuristieken) staat nog open. Voor conversie-elementen (Gap 2) is een degelijke mobiele CTA-flow een randvoorwaarde vóórdat je iets toevoegt.

---

## 4. 12-weken sprintplan

> Loopt van week van 9 juli t/m week van 30 september 2026 — sluit aan op de al geplande kwartaalreview (wo 30 sept, zie [[projects/jaarplan-2026-2027]]) en het vertrek naar Jönköping (~24 juli). Weken 4–6 vallen in de verhuis-/settle-in-periode: bewust licht gehouden.
> Copy/content schrijf je zelf ([[CLAUDE]]-afspraak) — waar het om tekst gaat, lever ik outline/structuur/feedback, geen kant-en-klare copy.

| Week | Periode | Focus | Concrete actie |
|---|---|---|---|
| 1 | 9–15 jul | Positionering vastzetten | Beslis de spanning uit sectie 0: expertise-positionering + licht aanbod, of vasthouden aan anti-funnel houding met een zachtere invulling. Schrijf 1 zin hero-copy die de gekozen positionering samenvat (ik lever 3 richtingen als outline) |
| 2 | 16–22 jul | Hero + aanbod-sectie live | Hero-copy + eerste versie "wat kun je van mij verwachten"-sectie (content? talks? nieuwsbrief-only, expliciet gemaakt?) implementeren vóór launch-deadline 24 juli |
| 3 | 23–24 jul | Launch | Social-launch LinkedIn-post + bio-updates LinkedIn/Instagram (staat al gepland in [[TODO]]); site-QA (mobiel, links, laatste pagina's) |
| 4 | 25–31 jul | Verhuisweek — licht | Alleen monitoren; geen nieuw werk. Buffer-journalpost blijft staand volgens bestaand ritme |
| 5 | 1–7 aug | Settle-in — licht | Performance-restpunten oppakken indien tijd: LiteSpeed JS-combinatie 404 testen/oplossen (Fase 2b bekend issue) |
| 6 | 8–14 aug | Settle-in — licht | Hero-afbeelding optimaliseren (629×419 → 577×315) + ongebruikte CSS/JS opschonen, als tijd het toelaat |
| 7 | 15–21 aug | Signature concept | Eigen term/framework voor "gedragswetenschap × marketing" bedenken (zoals Cornelissen's "The Shortcut") — ik lever 3-5 richtingen op basis van je bestaande schrijfstijl |
| 8 | 22–28 aug | Contentpijler opzetten | Eerste contentstuk in het signature-format schrijven (jij schrijft, ik lever structuur) — dit wordt je herhaalbare format |
| 9 | 29 aug–4 sep | Mobiel & UX-audit | Fase 3 uit [[wiki/tools/web-design-leerplan]]: Nielsen-heuristieken toepassen, 3-5 verbeterpunten kiezen en implementeren |
| 10 | 5–11 sep | Social proof verzamelen | Bestaande reacties/quotes/gastmomenten inventariseren en op een vaste plek op de site zetten (ook al is het nog klein — begin nu) |
| 11 | 12–18 sep | Tweede contentstuk in signature-format | Ritme bevestigen; evalueren of het format werkt of aanpassing nodig heeft |
| 12 | 19–29 sep | Terugblik & voorbereiding kwartaalreview | Deze audit opnieuw kort langslopen: wat is opgelost, wat staat nog open — als input voor de geplande review op 30 sept |

---

## Connected Pages

→ [[TODO]] | [[projects/jaarplan-2026-2027]] | [[projects/competitive-brief-personal-brand]] | [[projects/campagneplan-personal-brand]] | [[wiki/tools/web-design-leerplan]]
