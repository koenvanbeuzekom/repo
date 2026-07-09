---
title: Installatie-checklist nieuwe laptop (Windows)
created: 2026-06-16
tags: [setup, laptop, checklist]
---

# Installatie-checklist nieuwe laptop (Windows)

Stap-voor-stap plan om je nieuwe Windows-laptop klaar te maken, afgestemd op jouw workflow: Obsidian + Google Drive-sync, R/RStudio, Python en je studie-/marketingwerk. Werk de fases van boven naar beneden af en vink af terwijl je gaat.

> Tip: de meeste software installeer je in één keer via **winget** (de pakketbeheerder die standaard in Windows zit). Open daarvoor **PowerShell als administrator** (Start → typ "PowerShell" → rechtermuisknop → "Als administrator uitvoeren"). De kant-en-klare commando's staan in fase 2.

---

## Fase 0 — Voordat je begint

- [x] Zorg dat je **oude laptop** aan en bereikbaar is (voor data-overzet, fase 5).
- [x] Verzamel je **wachtwoorden / wachtwoordmanager** (Microsoft-account, Google, Apple, e.d.).
- [x] Zorg voor een stabiele **wifi-verbinding** en de oplader.

---

## Fase 1 — Eerste Windows-setup

- [x] Doorloop de Windows out-of-box setup (taal: Nederlands, regio, toetsenbord).
- [x] Log in met je **Microsoft-account** (of maak er één aan) — dit synct instellingen.
- [x] Sla vingerafdruk/PIN (Windows Hello) op voor snel inloggen.
- [x] Draai **Windows Update** helemaal leeg: Instellingen → Windows Update → Controleren op updates. Herhaal tot er niets meer komt (meestal 2–3 rondes + herstart).
- [x] Verwijder eventuele **bloatware** die de fabrikant heeft voorgeïnstalleerd.
- [x] Stel **energiebeheer** in naar wens (Instellingen → Systeem → Energie).

---

## Fase 2 — Apps & software installeren

Open **PowerShell als administrator** en plak het onderstaande blok. Dit installeert alles in één keer. (Pas de lijst aan als je iets niet wilt.)

```powershell
# Kern: browser, Obsidian, Google Drive
winget install --id Google.Chrome -e
winget install --id Obsidian.Obsidian -e
winget install --id Google.GoogleDrive -e

# Studie & data: R, RStudio, Python, Git
winget install --id RProject.R -e
winget install --id Posit.RStudio -e
winget install --id Python.Python.3.13 -e
winget install --id Git.Git -e

# Handig: editor, archiever, PDF-lezer
winget install --id Microsoft.VisualStudioCode -e
winget install --id 7zip.7zip -e
winget install --id Adobe.Acrobat.Reader.64-bit -e
```

> Werkt een ID niet (versies veranderen)? Zoek het juiste ID met bijv. `winget search python` of `winget search rstudio` en vervang het.

Na installatie nog handmatig nalopen:

- [x] **Microsoft Office / Microsoft 365** installeren via je account (als je dat gebruikt) — niet via winget, maar via [office.com](https://office.com).
- [x] **Python-pakketten** die je in je scripts gebruikt: open PowerShell en draai `pip install PyPDF2` (en eventuele andere libraries die je nodig hebt).
- [x] **R-packages** opnieuw installeren: open RStudio en draai je gebruikelijke `install.packages(...)`. Tip: maak op je oude laptop een lijst met `installed.packages()[, "Package"]` en gebruik die om alles in één keer terug te zetten.
- [x] Controleer in PowerShell of alles werkt: `R --version`, `python --version`, `git --version`.

---

## Fase 3 — Bestanden & sync (Google Drive + vault)

Je Obsidian-vault staat in je Google Drive (`Mijn Drive\Obsidian Vault Koen`), dus de sync is hier de sleutel.

- [x] Open **Google Drive voor desktop** en log in met je Google-account.
- [x] Kies bij voorkeur **"Bestanden streamen"** of **"Spiegelen"** zodat `Mijn Drive` weer op dezelfde plek verschijnt. Spiegelen houdt een volledige lokale kopie aan (handig als offline werken belangrijk is).
- [x] Wacht tot **`Obsidian Vault Koen`** volledig is gesynchroniseerd (controleer het sync-icoon — geen lopende pijltjes meer).
- [x] Open **Obsidian** → "Open folder as vault" → wijs naar `Mijn Drive\Obsidian Vault Koen`.
- [x] Controleer dat je notities, mappen (`wiki/`, `projects/`, `drafts/`) en plugins er allemaal zijn.
- [x] Controleer dat de Obsidian **community plugins** zijn ingeschakeld (staan in `.obsidian/`, syncen mee via Drive).

> Let op: laat Obsidian pas los op de vault **nadat** Drive klaar is met syncen, om conflicten te voorkomen.

---

## Fase 4 — Instellingen, accounts & beveiliging

- [x] Log in bij je **browser** (Chrome) en sync bladwijzers, wachtwoorden, extensies.
- [x] Stel je **wachtwoordmanager** in.
- [ ] Zet **BitLocker** (schijfversleuteling) aan: Instellingen → Privacy en beveiliging → Apparaatversleuteling. Bewaar de herstelsleutel veilig.
- [x] Controleer **Windows Defender / antivirus** is actief.
- [x] Stel een **back-upstrategie** in: Drive dekt je vault al; overweeg Windows Bestandsgeschiedenis of een extra cloud-back-up voor de rest.
- [x] Log in bij overige diensten die je gebruikt (e-mail, agenda, studieportaal).
- [x] Stel je **regionale instellingen** (datum, valuta €, tijdzone Amsterdam) en standaardapps in.

---

## Fase 5 — Data overzetten van je oude laptop

- [x] **Documenten, downloads, foto's**: kopieer via Google Drive, een externe schijf, of het netwerk.
- [x] **R-omgeving**: kopieer je `r-scripts/`-map (staat al in de vault/Drive → komt automatisch mee). Vergeet `.RData`/`.Rhistory` niet als je die wilt behouden.
- [x] **Python-scripts**: zitten ook al in de vault (`extract_cohen.py`, `extract_gpower.py`) → komen mee via Drive.
- [x] **Browserprofiel**: komt mee via Chrome-sync (fase 4).
- [x] **Licenties / software-keys** die niet aan een account hangen: noteer en activeer opnieuw.
- [x] Controleer dat **niets ontbreekt** voordat je de oude laptop wist of weggeeft.

---

## Fase 6 — Controle & afronding

- [x] Open je vault in Obsidian en bewerk een testnotitie → controleer dat de wijziging in Drive synct.
- [x] Draai een klein **R-script** en een **Python-script** om te bevestigen dat beide werken.
- [x] Herstart de laptop één keer volledig en check dat alles automatisch opstart zoals gewenst.
- [ ] Maak een eerste volledige **back-up**.
- [ ] Oude laptop pas wissen ná minimaal een paar dagen probleemloos werken op de nieuwe.

---

*Gemaakt op 2026-06-16. Pas gerust aan naar je eigen voorkeuren.*
