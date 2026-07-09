---
tags: [tools, R, statistics, quantitative, learning]
status: in-progress
---
# R — Basics voor Marketingonderzoek

**Doel:** R leren voor statistische analyse in [[research-methods-in-marketing]] en [[master-thesis-requirements]]
**Software:** R + RStudio Desktop (beide gratis)
**Leerbron:** *R for Data Science* — gratis op r4ds.had.co.nz

---

## Installatie

1. Download R: cran.r-project.org
2. Download RStudio: posit.co/download/rstudio-desktop
3. Open RStudio (niet R zelf — RStudio is de werkomgeving)

---

## RStudio interface

| Paneel | Functie |
|--------|---------|
| **Source** (linksboven) | Scripts schrijven en opslaan (.R bestanden) |
| **Console** (linksonder) | Code direct uitvoeren, output zien |
| **Environment** (rechtsboven) | Alle variabelen en datasets in geheugen |
| **Files / Plots / Help** (rechtsonder) | Bestanden, grafieken, documentatie |

Tip: schrijf altijd in een script (Source), niet in de Console — dan bewaar je je werk.

---

## Week 1–2: Basisprincipes

### Variabelen en rekenen

```r
# Variabele aanmaken met <-
x <- 5
naam <- "Koen"
is_student <- TRUE

# Rekenen
x + 3        # 8
x * 2        # 10
sqrt(x)      # 2.23...
```

### Vectors

```r
# Vector = rij van waarden (denk: één kolom data)
scores <- c(72, 85, 91, 68, 77)

mean(scores)    # gemiddelde
sd(scores)      # standaarddeviatie
median(scores)  # mediaan
length(scores)  # aantal waarden
summary(scores) # min, Q1, mediaan, gem, Q3, max
```

### Dataframe (= dataset / tabel)

```r
# Dataframe aanmaken
data <- data.frame(
  respondent = 1:5,
  leeftijd   = c(23, 31, 28, 45, 22),
  score      = c(72, 85, 91, 68, 77)
)

# Kolom selecteren
data$leeftijd

# Rijen filteren
data[data$leeftijd > 25, ]

# Snel overzicht
head(data)     # eerste 6 rijen
str(data)      # structuur en datatypes
nrow(data)     # aantal rijen
```

### CSV importeren

```r
data <- read.csv("mijn_data.csv")

# Met expliciet pad
data <- read.csv("C:/Obsidian Vault Koen/data/survey.csv")
```

---

## Week 3–4: Beschrijvende statistiek & visualisatie

Aansluit op: [[descriptive-statistics]]

### Beschrijvende statistiek

```r
# Frequentietabel (voor categorische variabelen)
table(data$geslacht)

# Correlatiematrix
cor(data[, c("leeftijd", "score", "inkomen")])
```

### Visualisatie met ggplot2

```r
install.packages("ggplot2")  # eenmalig
library(ggplot2)

# Histogram
ggplot(data, aes(x = score)) +
  geom_histogram(bins = 10) +
  labs(title = "Verdeling scores", x = "Score", y = "Frequentie")

# Scatterplot
ggplot(data, aes(x = leeftijd, y = score)) +
  geom_point() +
  geom_smooth(method = "lm")  # regressielijn toevoegen

# Boxplot per groep
ggplot(data, aes(x = groep, y = score)) +
  geom_boxplot()
```

---

## Week 5–6: Toetsen en regressie

Aansluit op: [[hypothesis-testing]] | [[regression-analysis]]

### t-test (twee onafhankelijke groepen)

```r
# Zijn de gemiddelde scores verschillend tussen groep A en B?
t.test(score ~ groep, data = data)

# Output lezen:
# t = teststatistiek
# p-value = kans op dit resultaat als H0 waar is
# 95% CI = betrouwbaarheidsinterval voor het verschil
# Als p < 0.05 → significant verschil
```

### Correlatie

```r
cor.test(data$leeftijd, data$score)
# Geeft r, p-waarde, en betrouwbaarheidsinterval
```

### Lineaire regressie

```r
model <- lm(score ~ leeftijd + inkomen, data = data)
summary(model)

# Output lezen:
# Coefficients: effect van elke predictor
# R-squared: hoeveel variantie verklaard (0–1)
# p-values per predictor: is het effect significant?
```

---

## Niet-significant resultaat ≠ geen effect

Een p-waarde boven 0.05 betekent **niet** dat er geen verschil is — het kan betekenen dat de studie te weinig power heeft om het te detecteren.

Voorbeeld: t-test op n=4 per groep bij medium effect (d=0.5):

```r
library(pwr)

# Wat is de power bij n=4?
pwr.t.test(n = 4, d = 0.5, sig.level = 0.05, type = "two.sample")
# → power ≈ 0.18 (18%) — veel te laag
```

Met slechts 18% power mis je een echt effect 82% van de tijd. De studie is **onderpowerd**, niet het effect afwezig.

Hoeveel respondenten zijn wél nodig?

```r
# A priori: hoeveel n voor 80% power?
pwr.t.test(d = 0.5, sig.level = 0.05, power = 0.80, type = "two.sample")
# → n ≈ 64 per groep
```

> Cohen's argument: *de meeste studies falen niet omdat het effect niet bestaat, maar omdat n te klein is.*

Zie: [[sample-size-statistical-power]]

---

## Week 7: Power-analyse in R

Aansluit op: [[sample-size-statistical-power]] | [[gpower-manual]]

```r
install.packages("pwr")  # eenmalig
library(pwr)

# A priori: hoeveel respondenten nodig?

# t-test (twee groepen, Cohen's d = 0.5 = medium)
pwr.t.test(d = 0.5, sig.level = 0.05, power = 0.80, type = "two.sample")
# → n per groep

# Correlatie (r = 0.3 = medium)
pwr.r.test(r = 0.3, sig.level = 0.05, power = 0.80)

# ANOVA (f = 0.25 = medium, 3 groepen)
pwr.anova.test(k = 3, f = 0.25, sig.level = 0.05, power = 0.80)

# Regressie (f2 = 0.15 = medium, 3 predictoren)
pwr.f2.test(u = 3, f2 = 0.15, sig.level = 0.05, power = 0.80)
```

Effect size conventies (Cohen):

| Index | Klein | Medium | Groot |
|-------|-------|--------|-------|
| d     | 0.2   | 0.5    | 0.8   |
| r     | 0.1   | 0.3    | 0.5   |
| f     | 0.1   | 0.25   | 0.4   |
| f²    | 0.02  | 0.15   | 0.35  |

---

## Handige packages om te kennen

| Package | Gebruik |
|---------|---------|
| `tidyverse` | Data bewerken + visualiseren (bevat ggplot2 en dplyr) |
| `pwr` | Power-analyse |
| `psych` | Beschrijvende statistiek, Cronbach's α, factor analyse |
| `lm()` | Ingebouwd — lineaire regressie |
| `car` | ANOVA, diagnostiek |
| `readxl` | Excel-bestanden importeren |

```r
# Alles in één keer installeren
install.packages(c("tidyverse", "pwr", "psych", "car", "readxl"))
```

---

## Veelgemaakte beginnerfouten

- `<-` gebruiken voor toewijzing, niet `=` (werkt ook, maar gebruik `<-`)
- Hoofdlettergevoelig: `Data` ≠ `data`
- Package laden vergeten: `library(pwr)` moet elke sessie opnieuw
- Pad met backslashes: gebruik `/` of `\\` in R, niet `\`

---

## Verbonden pagina's

→ [[descriptive-statistics]] — wat je berekent in R
→ [[hypothesis-testing]] — wat `p-value` en `t.test()` output betekent
→ [[regression-analysis]] — theorie achter `lm()`
→ [[sample-size-statistical-power]] — theorie achter `pwr` package
→ [[survey-design]] — hoe je data verzamelt die je in R analyseert
→ [[gpower-manual]] — GUI-alternatief voor `pwr` package
