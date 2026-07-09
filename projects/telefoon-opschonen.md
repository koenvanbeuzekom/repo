---
tags: [persoonlijk, telefoon, cloud-sync]
status: voltooid
datum: 2026-06-11
---

# Telefoon opschonen — checklist

> Doel: dubbele apps weg, alles naar de cloud (Notion, Gmail, Drive) zodat telefoon en laptop synchroon lopen en je overal verder kunt werken.

---

## 1. Keuzes (eenmalig vastleggen)

- [x] **Mail** → Gmail behouden, Mail-app verbergen — gekozen voor **doorsturen vanaf Outlook** i.p.v. account toevoegen aan Gmail-app (laatste gaf conflictmelding "account bestaat al op apparaat")
  - [x] Outlook.com → Instellingen (tandwiel) → Mail → Doorsturen → "E-mail doorsturen naar" → Gmail-adres ingevuld en opgeslagen
  - [x] ~~"Verzenden als" instellen in Gmail (web/SMTP)~~ — **werkt niet**: Microsoft heeft basis-auth voor SMTP bij Outlook/Hotmail-consumentenaccounts uitgefaseerd (volledig gehandhaafd sinds eind april 2026). Gmail's "Verzenden als" kan hierdoor niet meer authenticeren, ook niet met app-wachtwoord.
  - [x] ~~**Later evt.**: Hotmail-account toevoegen aan Gmail-app op telefoon via "Nog een account toevoegen" → Microsoft (OAuth) voor verzenden-als~~ — niet nodig
  - [x] Check in Outlook of "een kopie bewaren in Postvak IN" aanstaat — staat aan
  - [x] Mail-app (Apple) verplaatsen naar App Library — gedaan
- [x] **Notities** → Obsidian-vault blijft hoofdsysteem, gratis gebackupt via Google Drive voor desktop (i.p.v. Notion-migratie — Notion blijft voorlopig zoals het is). Apple Notes-app verbergen.
- [x] **Assistent** → Claude in dock gehouden; Gemini toch behouden (op startscherm) — bijgewerkt
- [x] **Agenda** → widget gehouden, losse Agenda-app naar App Library — gedaan
- [x] **Taken** → widget gehouden, Tasks-app naar App Library — gedaan

---

## 2. Obsidian-vault gratis backuppen via Google Drive (desktop)

> **Update (2026-06-11):** Mobiele koppeling vervalt (niet meer nodig) — dus Remotely Save is overbodig. Terug naar het oorspronkelijke, simpelere plan: Google Drive voor desktop spiegelt de vault-map automatisch naar de cloud als backup.

- [x] "Google Drive voor desktop" installeren/openen, ingelogd met je Google-account — gedaan
- [x] Check instellingen: **"Spiegelen"** geselecteerd (niet "Streamen") — staat aan
- [x] Map `C:\Obsidian Vault Koen` verplaatsen naar de Google Drive-map — gedaan
- [x] In Obsidian: kluis-icoon (linksonder) → "Open map als kluis" / "Bladeren" → wijs naar de nieuwe locatie — gedaan
- [x] Remotely Save-plugin uitschakelen of verwijderen (niet meer nodig) — gedaan

**Let op:**
- [x] Geef Google Drive na een wijziging een paar seconden de tijd om te syncen voor je het bestand elders opent

**Apple Notes:**
- [x] ~~Eventuele losse Apple Notes-notities overzetten naar de vault (nieuwe .md-bestanden), daarna Notes-app naar App Library~~ — niet nodig

---

## 3. Beginscherm herinrichten

**Doel-indeling — 1 scherm, 3 zones + dock:**

**Widgets bovenaan:** Tasks-widget + Agenda-widget

**Zone 1 — Werk (rij 1):** WHOOP · Analytics · WordPress · Notion — ✅ klopt al
**Zone 2 — Communicatie (rij 2):** Gmail · Gemini · WhatsApp · Berichten — (Slack-app verwijderd, vervangen door Gemini)
**Zone 3 — Systeem (rij 3):** Drive · Bestanden · Authenticator · Herinneringen

> Update: Obsidian-app van telefoon verwijderd (mobiele sync niet nodig). Notion vult de 4e plek in Zone 1. WhatsApp dock/zone-conflict is opgelost.

**Dock:** Safari · Claude · WhatsApp · Telefoon

- [x] Apps naar bovenstaande indeling slepen — gedaan
- [x] Overige apps naar App Library — gedaan

---

## 4. Overige schermen opruimen

- [x] Andere beginschermen checken (waar staan Authenticator/Herinneringen nu?) — gedaan
- [x] Instellingen → Beginscherm → "Toon alleen actieve pagina's", of: lang indrukken op beginscherm → puntjes onderin → vinkjes uitzetten bij lege pagina's — gedaan

---

## 5. Cloud-sync checken (telefoon ↔ laptop)

- [x] ~~Obsidian-vault op telefoon: zelfde notes/structuur zichtbaar als op laptop?~~ — niet relevant, Obsidian-app van telefoon verwijderd
- [x] Gmail/Drive op laptop toegankelijk? — bevestigd: Google Drive synct de vault-map actief (tijdelijke `.tmp.driveupload`-map zichtbaar tijdens upload)

---

## Verbonden pagina's

→ [[TODO]]
