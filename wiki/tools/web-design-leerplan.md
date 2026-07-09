---
tags: [tools, webdesign, css, javascript, wordpress, learning, personal-brand]
status: in-progress
---
# Webdesign & Development — Leerplan

**Doel:** Beter worden in het bouwen van goede websites, direct toegepast op [koenvanbeuzekom.nl](https://koenvanbeuzekom.nl) (WordPress + Kadence-thema)
**Niveau:** Redelijk comfortabel met HTML/CSS/JS en WordPress — dit is een verdiepingstraject, geen basiscursus
**Aanpak:** Elke fase = een echte verbetering aan je eigen site. Geen losse oefeningen op CodePen — alles wat je leert, verandert iets aan de site die mensen al bezoeken.
**Connectie met personal brand:** Elke afgeronde stap is potentieel materiaal voor een journal post (contentpijler "🌍 Het Platform & De Reis" uit [[campagneplan-personal-brand]])

---

## Fase 1 — Design system fundament

**Doel:** Stop met losse kleurtjes en lettergroottes kiezen — bouw een klein, consistent systeem.

### CSS Custom Properties (design tokens) — definitieve set

Gebaseerd op de bestaande Kadence-instellingen (zwart/wit, JetBrains Mono + Space Grotesk) plus de drie accentkleuren uit het palet. Type-scale opgeschoond naar een consistente ratio van **1.25 (Major Third)**, basis = 1rem = 17px (huidige bodygrootte):

```css
:root {
  /* Kleuren */
  --color-bg: #000000;
  --color-text: #ffffff;
  --color-accent-lime: #D4FF00;
  --color-accent-blue: #0033FF;
  --color-accent-pink: #FF2E9F;
  --color-contrast-1: #E5E5EA;
  --color-contrast-2: #AEAEB2;

  /* Typografie */
  --font-heading: "Space Grotesk", sans-serif;
  --font-body: "JetBrains Mono", monospace;

  /* Type-scale — ratio 1.25, basis 1rem = 17px */
  --text-xs:  0.8rem;    /* ~13.6px — captions, meta */
  --text-sm:  1rem;      /* 17px — body, h6 */
  --text-md:  1.25rem;   /* ~21px — h5 */
  --text-lg:  1.563rem;  /* ~26.5px — h4 */
  --text-xl:  1.953rem;  /* ~33px — h3 */
  --text-2xl: 2.441rem;  /* ~41.5px — h2 */
  --text-3xl: 3.052rem;  /* ~52px — h1 */

  /* Fluid varianten voor h1-h3 (mobiel → desktop, geen harde breakpoints) */
  --text-h1: clamp(2.5rem, 1.8rem + 3vw, var(--text-3xl));
  --text-h2: clamp(1.75rem, 1.4rem + 2vw, var(--text-2xl));
  --text-h3: clamp(1.4rem, 1.2rem + 1vw, var(--text-xl));

  /* Spacing-schaal (8px-grid) */
  --space-1: 0.5rem;
  --space-2: 1rem;
  --space-3: 1.5rem;
  --space-4: 2rem;
  --space-5: 2.5rem;
  --space-6: 3rem;
}
```

Toepassen via **Kadence → Customizer → Additional CSS**. Kleuren blijven ook gewoon beschikbaar via Kadence's eigen Global Palette — de tokens hierboven zijn er vooral om consistent met `var(--...)` te kunnen verwijzen in eigen CSS-regels (zoals het journal-grid in Fase 2).

> Aanname: bg = zwart (#000000), tekst = wit (#ffffff) op basis van het "Basis"-palet. Check dit even in Customizer → Global Palette voordat je publiceert.

### Oefenproject

Herontwerp de **journal-overzichtspagina** met je nieuwe variabelen — vervang hardcoded waarden door `var(--...)`.

**Stap 1 — typografie globaal toepassen.** Voeg dit toe ná het `:root`-blok in Additional CSS:

```css
body, p, li {
  font-family: var(--font-body);
  font-size: var(--text-sm);
  color: var(--color-text);
  background-color: var(--color-bg);
}

h1 { font-family: var(--font-heading); font-size: var(--text-h1); }
h2 { font-family: var(--font-heading); font-size: var(--text-h2); }
h3 { font-family: var(--font-heading); font-size: var(--text-h3); }
h4 { font-family: var(--font-heading); font-size: var(--text-lg); }
h5 { font-family: var(--font-heading); font-size: var(--text-md); }
h6 { font-family: var(--font-heading); font-size: var(--text-sm); }
```

Dit is site-breed — eerst op Preview testen voordat je publiceert, en checken of dit niet botst met Kadence's eigen H3/body-instelling (die had je al op JetBrains Mono staan, dus zou moeten matchen).

**Stap 2 — journal-grid (Fase 2 vooruitgetrokken).** Om de overzichtspagina als grid te stylen heb ik de class-namen nodig die Kadence gebruikt voor de post-cards. Rechtermuisklik → Inspecteren op een artikel-card op de journal-overzichtspagina, en stuur me de class van het container-element (iets als `.entry-card` of `.kadence-post-card` — Kadence varieert per layout-instelling).

**Resources:**
- [web.dev/learn/css](https://web.dev/learn/css) — gratis, modulair, precies dit niveau
- [type-scale.com](https://type-scale.com) — type-scale genereren en visueel testen
- Kadence docs: Global Palette & Typography

---

## Fase 2 — Layout & interactie

**Doel:** Verder dan wat de page builder standaard biedt.

### CSS Grid voor editorial layouts

De journal-pagina gebruikt het Gutenberg "Latest Posts"-blok (`wp-block-latest-posts`, al op `is-grid columns-3`). Onze tokens overschrijven de standaard-styling met een eigen, responsive grid en card-styling:

```css
.wp-block-latest-posts.is-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: var(--space-4);
  list-style: none;
  padding: 0;
}

.wp-block-latest-posts__list > li {
  width: auto; /* override Gutenberg's is-grid percentage-width */
  background-color: var(--color-bg);
  border: 1px solid var(--color-contrast-2);
  border-radius: 4px;
  overflow: hidden;
  padding: var(--space-2);
  transition: border-color 0.2s ease;
}

.wp-block-latest-posts__list > li:hover {
  border-color: var(--color-accent-lime);
}

.wp-block-latest-posts__featured-image img {
  width: 100%;
  height: auto;
  display: block;
  border-radius: 2px;
  margin-bottom: var(--space-2);
}

.wp-block-latest-posts__post-title {
  font-family: var(--font-heading);
  font-size: var(--text-md);
  color: var(--color-text);
  text-decoration: none;
}
```

Asymmetrisch "featured" item (grootste kaart breder maken) kan later via `:first-child { grid-column: span 2; }` op `.wp-block-latest-posts__list > li`.

### Vanilla JS — kleine, smaakvolle toevoegingen

- Leesvoortgangsbalk bovenaan een artikel
- "Terug naar boven"-knop die verschijnt na scrollen
- Subtiele hover-states (transition op cards/links)

```js
// Leesvoortgangsbalk
window.addEventListener("scroll", () => {
  const scrolled = (window.scrollY / (document.body.scrollHeight - window.innerHeight)) * 100;
  document.querySelector(".progress-bar").style.width = scrolled + "%";
});
```

### Performance & accessibility meten

- **Lighthouse** (Chrome DevTools → tab "Lighthouse") — draai een audit op je homepage en journal-pagina
- **Core Web Vitals**: LCP (laadsnelheid grootste element), CLS (layout shifts), INP (interactie-snelheid)
- Je gebruikt al `.webp` voor afbeeldingen — goed teken, check of lazy-loading aanstaat

### Fase 2b — Lighthouse-audit resultaten (incognito, homepage)

**Startpunt:** Performance 74, Accessibility 96, Best Practices 100, SEO 100
FCP 3.4s 🔴, LCP 4.5s 🔴, Speed Index 3.4s 🟠, TBT 180ms 🟢, CLS 0 🟢

**Diagnose:** grootste boosdoener was render-blocking requests (~2.000ms) — jQuery + jquery-migrate (99KB), Kadence theme CSS (header/content/footer/global/rankmath, ~105KB), en Google Fonts CSS zonder preconnect (~770ms).

**Toegepaste wijzigingen (LiteSpeed Cache → Pagina optimalisatie):**
- CSS verkleinen → AAN
- Lettertypeweergave optimalisatie → Swap
- CSS combineren → getest, weer UIT (geen meetbare winst, risico op lay-out issues)
- JS verkleinen → getest, weer UIT
- JS laden uitstellen ("Uitgesteld") → getest, **teruggedraaid** — verhoogde TBT van 180ms naar 390-860ms (uitgestelde scripts voerden allemaal tegelijk uit, main thread juist meer geblokkeerd)

**Eindresultaat:** Performance **83** (was 74), Accessibility 96, Best Practices 100, SEO 100
FCP 2.4s 🟠 (was 3.4s 🔴), LCP 3.5s 🟠 (was 4.5s 🔴), Speed Index 2.4s 🟢 (was 3.4s 🟠), TBT 250ms 🟠, CLS 0 🟢

**Bekend issue (pre-existing, niet door deze sessie veroorzaakt):** console toont 2x 404 + ChunkLoadError voor `/wp-content/litespeed/js/lang-en.js` en `lang-nl-json.js`. Komt door LiteSpeed's "JS combineren extern en inline" (stond al aan) dat een vertaal-chunk van een script niet correct meebundelt. Geen zichtbaar effect op de site, maar opruimen waard in een latere sessie — test dan: zet "JS combineren extern en inline" uit en kijk of de 404's verdwijnen.

**Resterende lage-prioriteit opportunities:** hero-afbeelding (629×419 → 577×315, ~15KB), unused CSS ~25KB, unused JS ~147KB (Site Kit-gerelateerd), 7 long main-thread tasks.

Status: ✅ afgerond. Mooie, meetbare verbetering (74 → 83) zonder de site te breken.

**Resources:**
- [web.dev/learn](https://web.dev/learn) — vervolg op de CSS-cursus, modules over JS en performance
- [MDN Web Docs](https://developer.mozilla.org) — naslagwerk voor specifieke CSS/JS-eigenschappen

---

## Fase 3 — UX-principes toepassen

**Doel:** Niet alleen mooi, ook bruikbaar.

- Lees Nielsen's 10 usability-heuristieken (kort, praktisch, [nngroup.com](https://www.nngroup.com/articles/ten-usability-heuristics/))
- Audit je eigen site ermee: navigatie, leesbaarheid van artikelen, consistentie tussen pagina's
- Kies 3–5 concrete verbeterpunten en implementeer ze (bijv. duidelijkere call-to-action naar Journal, betere mobiele navigatie, contrast-check op tekstkleuren)

---

## Fase 4 — Documenteren als content

Elke fase die je afrondt, is potentieel een journal post in de stijl van "Ik bouw iets" (journal-post-02): wat je probeerde, wat werkte, wat niet, en wat je volgende keer anders zou doen. Dit dient twee doelen tegelijk: je wordt beter in webdesign **en** je bouwt content voor je personal brand.

---

## Verbonden pagina's

→ [[campagneplan-personal-brand]] — contentpijler "Het Platform & De Reis"
→ [[competitive-brief-personal-brand]] — positionering "journal als thuisbasis"

---

## Voortgang

- [x] Fase 1 — Design system fundament (CSS variabelen + type-scale, live op koenvanbeuzekom.nl)
- [x] Fase 2a — CSS Grid + vanilla JS (leesvoortgangsbalk, terug-naar-boven, live op koenvanbeuzekom.nl)
- [x] Fase 2b — Lighthouse-audit (performance 74 → 83, live op koenvanbeuzekom.nl)
- [ ] Fase 3 — UX-audit (Nielsen-heuristieken, 3-5 verbeteringen)
- [ ] Fase 4 — Eerste "ik bouw iets"-vervolgpost over een van de fases
