---
tags: [project, agents, automation]
status: active
---
# Claude-agents project

**Status:** Actief
**Laatste update:** 2026-06-13
**Eigenaar:** Koen

---

## Doel

Persoonlijke workflow-automatisering met Claude agents: terugkerende taken uit de routine overnemen (weekreviews, planning, kennisbank-onderhoud), zodat er meer tijd overblijft voor studie en personal brand.

## Context

Gestart tijdens de wekelijkse review van 13 juni 2026. Koen doorloopt wekelijks handmatig een vast ritueel met Claude: terugkijken (agenda + inboxen verwerken via [[TODO]]) en vooruitblikken (prioriteiten bepalen, agenda plannen). Doel van dit project is dit ritueel (deels) te automatiseren met een dedicated agent.

## Huidige stand

- Project net gestart (13 juni 2026)
- Kickoff ingepland: wo 17 juni, 19:30–21:30 — scope vastleggen + eerste agent bouwen
- Eerste agent gekozen: **weekreview-agent**
- Eerste versie van de `weekreview`-skill gebouwd (on-demand, geen scheduled task) en live getest tijdens de review van 13 juni — werkte goed voor "vooruitblikken"

## Open vragen

- Welke stappen van de weekreview neemt de agent over vs. blijft handmatig? (eerste versie doet zowel terugkijken als vooruitblikken; verfijnen tijdens kickoff)
- Output: rapport in chat, automatische update van [[TODO]], of een nieuwe weeknote? (nu: chat + TODO-update)

## Volgende stappen

- [x] Trigger bepaald: **on-demand skill** (niet scheduled) ✅ 2026-06-13
- [x] Eerste versie gebouwd (`weekreview`-skill, lokaal gepackaged) ✅ 2026-06-13
- [x] Getest op een echte weekreview-cyclus (terugkijken + vooruitblikken, 13 juni) ✅ 2026-06-13
- [ ] Tijdens kickoff (17 juni): skill evalueren, verfijnen, eventueel evals toevoegen

## Betrokkenen / bronnen

- [[TODO]] — bron voor takenstatus
- Google Calendar (gekoppeld) — bron voor agenda-overzicht
- `schedule`-skill — voor eventuele automatische trigger

## Beslissingen (log)

| Datum | Beslissing | Reden |
|-------|-----------|-------|
| 2026-06-13 | Focus: persoonlijke workflow-automatisering | Sluit aan op bestaand weekritueel, direct toepasbaar |
| 2026-06-13 | Eerste agent: weekreview-agent | Concreet, bouwt direct op het werk van vandaag |
| 2026-06-13 | Trigger: on-demand skill, geen scheduled task | Koen wil controle houden over wanneer de review draait |

## Sessie-aantekeningen

2026-06-13 — Project opgestart tijdens wekelijkse review. Twee agenda-blokken ingepland: laptop setup (16 juni) en agents-kickoff (17 juni). Plan voor laptop setup uitgewerkt in [[wiki/tools/laptop-setup-plan]].

2026-06-13 — `weekreview`-skill gebouwd en direct live getest (zelfde sessie). Vooruitblikken-deel leverde een bondig voorstel op (LinkedIn/Instagram bio's); Koen koos om die in juli te doen — TODO.md bijgewerkt met die planning. Skill werkt, verder verfijnen tijdens kickoff op 17 juni.
