---
tags: [personal-brand, website, over-koen]
status: voltooid
datum: 2026-06-11
gerelateerd: [[campagneplan-personal-brand]], [[competitive-brief-personal-brand]], [[Bronnen/creatives-guide-personal-branding-orenmeetsworld]]
---

# Over Koen — Herschrijvingsvoorstel

> Aanleiding: design/UX van de "Over Koen"-pagina (post=119) voelt niet goed — vooral layout/structuur van de secties en de mobiele weergave. Aanpak: volledige herschrijving (copy + sectiestructuur).

---

## 1. Diagnose

**Wat er nu staat:** de pagina opent met een H1 "WIE IS KOEN VAN BEUZEKOM?", een korte intro, een "Journal"-knop en een portretfoto. Daaronder volgt een Backstory-sectie ("VAN DE BOERDERIJ NAAR COMIC CON //") met vier losse afbeeldingen, en een afsluitende sectie "// PLATFORM & SOCIALS" met drie alinea's en een CTA-knop.

**Layout/structuurproblemen (zichtbaar in de block-editor lijstweergave):**

1. **Losse, ongestileerde paginatitel boven de hero.** WordPress/Kadence rendert eerst de standaard paginatitel "Over Koen" als kale tekst, en dáaronder pas de custom zwarte hero-box met "WIE IS KOEN VAN BEUZEKOM?". Dat oogt als twee aparte elementen die niet bij elkaar horen — en breekt met de "vette, clean-coded" uitstraling die de rest van de site heeft.
2. **Vier niveaus geneste Rij-lay-outs in de Backstory-sectie** (Rij › Sectie › Rij › Sectie › Rij › Sectie). Elke geneste rij voegt eigen kolominstellingen, afstand en max-breedte toe. Op een smal scherm stapelen deze niet voorspelbaar — de kans op rommelige witruimtes en wisselende breedtes is groot.
3. **Vier losse afbeeldingen** (Schotse hooglander, anime-figuren, JIBS-gebouw, een Gemini-gegenereerde abstracte afbeelding) verspreid over die geneste secties, zonder consistente verhouding. Op mobiel stapelen die waarschijnlijk allemaal onder elkaar met wisselende hoogtes.
4. **"// PLATFORM & SOCIALS" overlapt inhoudelijk met de hero** — beide praten over "digitale speeltuin", "geen funnels/pop-ups", wat op een toch al lange pagina als herhaling voelt.

**Positioneringsprobleem (uit [[competitive-brief-personal-brand]]):** de tekst vertelt wát Koen doet, maar claimt nog niet expliciet de positie *"jonge marketeer in wording, die het nu live documenteert"* — terwijl dat precies de vrije plek is die niemand van de vier referentiepersonen bezet. De Zweden-reis wordt genoemd, maar niet als het narratieve anker dat het zou kunnen zijn.

---

## 2. Nieuwe sectiestructuur (mobile-first, max. 2 niveaus)

| # | Sectie | Layout | Mobiele stapelvolgorde |
|---|---|---|---|
| 1 | **Hero** | 1 rij, 2 kolommen (tekst / portret) | Eyebrow → H1 → intro-tekst → CTA-knop → portretfoto |
| 2 | **Backstory** | 1 rij, 2 kolommen (tekst / fotogrid) | Eyebrow → H2 → 3 alinea's doorlopend → fotogrid (2 kolommen, max. 3 foto's) |
| 3 | **Het Platform** | 1 sectie, geen kolommen | H2 → 2 alinea's → CTA-knop |

Belangrijkste structurele wijzigingen t.o.v. nu:

- **Paginatitel uitschakelen** (Kadence: pagina-instellingen → "Page Title" → uitzetten, of via de Customizer voor dit template) en **"OVER KOEN" als eyebrow-label terugzetten binnen de hero-rij** zelf — zo blijft de styling in eigen beheer en verdwijnt het dubbele-titel-gevoel.
- **Backstory plat slaan van 4 naar 2 niveaus**: één Rij-layout met twee kolommen — links de drie alinea's doorlopend, rechts een simpele 2-koloms fotogrid met de Schotse hooglander, de anime-figuren en het JIBS-gebouw. De Gemini-afbeelding laten vervallen (voegt inhoudelijk niets toe en is het vierde, overtollige beeld) — eventueel hergebruiken in een journal-post.
- **"// PLATFORM & SOCIALS" inkorten** van 3 naar 2 alinea's, met de 4 contentpijlers uit [[Bronnen/creatives-guide-personal-branding-orenmeetsworld]] als kapstok in plaats van een herhaling van de hero-boodschap.

---

## 3. Nieuwe copy

> **Update na feedback (2026-06-11):** de eerste versie van deze copy las te "AI-glad" — veel rule-of-three-opsommingen, een "nieuw hoofdstuk"-cliché en clausules die hetzelfde nog een keer zeiden. Hieronder een tweede versie die dichter bij de bestaande tekst blijft (die had al een eigen stem — "lekker", "vette", "Best handige skills") en alleen de positionering een fractie scherper zet, zonder gladstrijken.

### Sectie 1 — Hero

**Eyebrow:** `OVER KOEN`

**H1:** `WIE IS KOEN VAN BEUZEKOM?`

**Intro (alinea 1):**

> Ik ben Koen, 25 jaar en gek op marketing. Vanaf augustus ruil ik Nederland tien maanden in voor de Zweedse bossen, voor mijn Master *Strategic Marketing* aan de Jönköping International Business School. Dit platform houdt een beetje bij wat daarvan terechtkomt.

**Intro (alinea 2 — vrijwel ongewijzigd t.o.v. huidige tekst):**

> Omdat ik weiger een saaie, standaard website te bouwen, is dit mijn eigen digitale speeltuin geworden. Geen irritante verkoop-funnels, pop-ups of 'boek nu'-knoppen. Gewoon een vette, clean-coded site waar ik experimenteer met design en storytelling, en laat zien wat ik tof vind.

**CTA-knop:** `Journal` → `/journal/`

---

### Sectie 2 — Backstory

**Eyebrow:** `BACKSTORY`

**H2:** `VAN DE BOERDERIJ NAAR COMIC CON //`

**Alinea 1 (huidige tekst, lichte redactie):**

> Dat stilzitten niks voor mij is, merkte ik al tijdens mijn studie, toen ik met een team medestudenten het platform *YourCave* oprichtte. Inmiddels ben ik na mijn bachelor en een minor *Branding* beland in de evenementenwereld bij Easyfairs. Hier coördineer ik de marketing en community-activatie voor evenementen als *Heroes Dutch Comic Con* — een wereld vol data, psychologie en community building.

**Alinea 2 (ongewijzigd — werkte al goed):**

> Mijn basis ligt op een boerderij in Giessenburg, waar ik opgroeide als enige jongen tussen maar liefst zeven vrouwen. Als je dat overleeft, leer je vanzelf wel hoe je goed moet luisteren en observeren. Best handige skills voor een marketeer.

**Fotogrid (2 kolommen, 3 afbeeldingen):**
- Schotse hooglander (Giessenburg/boerderij)
- Anime-figuren (Comic Con)
- JIBS-gebouw (Zweden)

*(Gemini-afbeelding vervalt — geen directe link met de tekst, en het vierde overtollige beeld in de grid.)*

---

### Sectie 3 — Het Platform

**H2:** `// PLATFORM & SOCIALS` *(ongewijzigd)*

**Alinea 1 (ingekort, lijst blijft ongelijkmatig i.p.v. opsomming):**

> Naast mijn masterstudie in Zweden is dit platform mijn ultieme creatieve uitlaatklep. In mijn Journal — en wie weet binnenkort ook op social media — schrijf ik over van alles: marketing, psychologie en gezondheid, cultuur, koken, en de dingen die ik onderweg tegenkom.

**Alinea 2 (ongewijzigd — werkte al goed):**

> Ik ben gefascineerd door hoe de wereld om ons heen werkt, waarom we bepaalde keuzes maken en hoe we een beetje scherp blijven in een prestatiecultuur. Ik laat me daarbij graag inspireren door scherpe denkers en creatievelingen, maar schrijf net zo graag over onverwachte onderwerpen die me die week toevallig bezighouden.

**Alinea 3 (ongewijzigd — werkte al goed):**

> Dwaal lekker rond, test de knoppen, lees een artikel en laat vooral van je horen als je over dezelfde onderwerpen wilt sparren en samen wilt groeien.

**CTA-knop:** `// WAT NU? ->` → `/journal/`

---

## 4. Implementatie-aandachtspunten (Kadence)

1. ~~Paginatitel uitschakelen voordat de nieuwe hero live gaat~~ — **gedaan**: "Pagina Instellingen" → Pagina Titel → Uitschakelen. De dubbele titel boven de hero is weg, "WIE IS KOEN VAN BEUZEKOM?" opent nu direct.
2. Bij het platslaan van de Backstory-sectie: bouw de nieuwe 2-koloms rij **eerst apart op** (zie stap-voor-stap hieronder), en verwijder de oude geneste Rij-lay-outs pas als de nieuwe sectie goed staat. Check daarna wel of er geen oude kolominstellingen (max-breedte, tussenruimte) zijn blijven hangen die de nieuwe rij beïnvloeden.
3. Fotogrid: gebruik dezelfde aspect ratio voor alle drie de afbeeldingen (bijv. vierkant of 4:3), zodat de grid op mobiel netjes oogt.
4. Na implementatie: pagina op een echt mobiel toestel openen (niet alleen de editor-preview) om stapelvolgorde en witruimtes te checken — de Kadence mobiele preview wijkt soms af van een echt scherm.

---

## 5. Stap-voor-stap: Backstory herbouwen

**Doel:** van 4 geneste niveaus (Rij › Sectie › Rij › Sectie › Rij › Sectie) naar 1 Rij-lay-out met 2 kolommen.

**Aanpak — eerst nieuw bouwen, dan pas oud verwijderen** (zo raak je onderweg geen content kwijt):

1. Voeg **onder** de bestaande Backstory-structuur een nieuwe **Rij-lay-out** toe, kolomverdeling 50/50 (of 60/40 tekst-zwaar).
2. **Linkerkolom** (tekst):
   - Tekstblok: eyebrow `BACKSTORY` (zelfde kleine-caps-stijl als de hero-eyebrow)
   - Heading H2: `VAN DE BOERDERIJ NAAR COMIC CON //`
   - Paragraaf 1 — lichte redactie, zie copy v2 sectie 3 ("Dat stilzitten niks voor mij is...")
   - Paragraaf 2 — ongewijzigd, zie copy v2 sectie 3 ("Mijn basis ligt op een boerderij...")
3. **Rechterkolom** (fotogrid): voeg een **Gallery-block** toe, of een Rij-lay-out met 2 kolommen × 2 rijen:
   - Schotse hooglander (Giessenburg/boerderij)
   - Anime-figuren (Comic Con)
   - JIBS-gebouw (Zweden)
   - *(Gemini-afbeelding niet meenemen)*
   - Stel voor alle 3 afbeeldingen dezelfde aspect ratio in (vierkant of 4:3) via Afbeelding-instellingen → Crop/Aspect Ratio
4. Kopieer/dupliceer de 3 afbeeldingen vanuit de oude structuur naar de nieuwe gallery (dupliceren is veiliger dan verplaatsen — de oude structuur blijft dan intact tot je klaar bent)
5. Check de nieuwe sectie in de live preview, desktop én mobiel
6. Pas als alles klopt: verwijder de oude geneste Rij/Sectie-blokken — selecteer in de lijstweergave het buitenste "Rij lay-out" van de oude Backstory-structuur en verwijder het
7. Opslaan en live checken op `/over-koen/`

**Tip:** gebruik de lijstweergave (linkerpaneel) om te zien welke blokken genest zitten — dat werkt betrouwbaarder dan klikken in de canvas.

---

## Volgende stappen

- [ ] Copy v2 hierboven beoordelen/aanpassen
- [x] Paginatitel uitschakelen in Kadence — gedaan, dubbele titel is weg
- [x] Hero-sectie herbouwen (eyebrow + H1 + 2 alinea's + CTA + portret) — gedaan
- [x] Backstory-sectie platslaan naar 1 rij / 2 kolommen + fotogrid — gedaan, oude geneste structuur verwijderd
- [x] "// Platform & Socials" inkorten naar 3 alinea's (zie copy v2) — gedaan
- [x] Op echt mobiel toestel controleren — gedaan, ziet er goed uit

---

## Verbonden pagina's

→ [[campagneplan-personal-brand]]
→ [[competitive-brief-personal-brand]]
→ [[Bronnen/creatives-guide-personal-branding-orenmeetsworld]]
