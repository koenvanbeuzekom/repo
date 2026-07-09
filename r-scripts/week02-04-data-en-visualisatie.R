# ============================================================
# Week 2–4 — Data bewerken & visualiseren
# Zie: wiki/tools/r-basics.md voor uitleg
# ============================================================

# Gebruik Ctrl+Enter om regel voor regel uit te voeren
# Gebruik Ctrl+Shift+Enter om het hele script te draaien

library(tidyverse)   # dplyr + ggplot2 + meer


# ============================================================
# WEEK 2 — Data structuren en dplyr
# ============================================================

# ------------------------------------------------------------
# Nep-dataset: enquête onder 20 consumenten
# Scenario: merkvoorkeur-onderzoek (aansluit op J2UTCS)
# ------------------------------------------------------------

set.seed(42)  # zorgt dat willekeurige getallen reproduceerbaar zijn

survey <- data.frame(
  id          = 1:20,
  leeftijd    = c(22, 35, 28, 41, 25, 33, 29, 47, 31, 26,
                  38, 23, 44, 27, 36, 30, 42, 24, 39, 28),
  geslacht    = c("V","M","V","M","V","V","M","M","V","M",
                  "V","M","M","V","M","V","M","V","M","V"),
  merk        = c("A","B","A","A","B","C","B","A","C","B",
                  "A","C","B","A","C","B","A","B","C","A"),
  tevredenheid = c(7,5,8,6,9,4,7,5,8,6,
                   7,3,5,8,6,7,4,9,5,8),  # schaal 1–10
  herkoopintentie = c(4,3,5,4,5,2,4,3,5,3,
                      4,2,3,5,3,4,2,5,3,4)  # schaal 1–5
)

# Bekijk de data
head(survey, 10)
str(survey)
summary(survey)


# ------------------------------------------------------------
# dplyr: de 5 basisoperaties
# ------------------------------------------------------------

# 1. filter() — rijen selecteren
survey %>% filter(geslacht == "V")
survey %>% filter(leeftijd > 30 & merk == "A")

# 2. select() — kolommen selecteren
survey %>% select(id, merk, tevredenheid)

# 3. mutate() — nieuwe kolom berekenen
survey <- survey %>%
  mutate(leeftijdsgroep = ifelse(leeftijd < 30, "Jong", "Ouder"))

# 4. arrange() — sorteren
survey %>% arrange(desc(tevredenheid))       # hoogste tevredenheid eerst

# 5. summarise() + group_by() — samenvattingen per groep
survey %>%
  group_by(merk) %>%
  summarise(
    n             = n(),
    gem_tevreden  = mean(tevredenheid),
    sd_tevreden   = sd(tevredenheid),
    gem_herkoopintentie = mean(herkoopintentie)
  )


# ------------------------------------------------------------
# Frequentietabellen
# ------------------------------------------------------------

table(survey$merk)
table(survey$geslacht, survey$merk)   # kruistabel

# Als proporties
prop.table(table(survey$merk))
round(prop.table(table(survey$merk)) * 100, 1)   # als percentages


# ============================================================
# WEEK 3 — Beschrijvende statistiek
# Aansluit op: wiki/concepts/descriptive-statistics.md
# ============================================================

# ------------------------------------------------------------
# Centrale tendentie en spreiding
# ------------------------------------------------------------

mean(survey$tevredenheid)
median(survey$tevredenheid)
sd(survey$tevredenheid)
var(survey$tevredenheid)
range(survey$tevredenheid)
quantile(survey$tevredenheid, probs = c(0.25, 0.75))  # Q1 en Q3

# psych::describe() geeft alles in één tabel
library(psych)
describe(survey[, c("leeftijd", "tevredenheid", "herkoopintentie")])


# ------------------------------------------------------------
# Correlatie
# Aansluit op: wiki/concepts/hypothesis-testing.md
# ------------------------------------------------------------

# Correlatie tussen tevredenheid en herkoopintentie
cor(survey$tevredenheid, survey$herkoopintentie)

# Met p-waarde
cor.test(survey$tevredenheid, survey$herkoopintentie)

# Correlatiematrix voor meerdere variabelen
cor(survey[, c("leeftijd", "tevredenheid", "herkoopintentie")])


# ------------------------------------------------------------
# Cronbach's alpha (betrouwbaarheid schaal)
# Aansluit op: wiki/concepts/validity-and-reliability.md
# Stel: tevredenheid + herkoopintentie vormen één schaal
# ------------------------------------------------------------

schaal_items <- survey[, c("tevredenheid", "herkoopintentie")]
alpha(schaal_items)
# Alpha > 0.7 = voldoende betrouwbaar


# ============================================================
# WEEK 4 — Visualisatie met ggplot2
# ============================================================

# ggplot2 werkt in lagen:
# ggplot(data, aes(x, y)) + geom_*() + labs() + theme_*()


# ------------------------------------------------------------
# Histogram
# ------------------------------------------------------------

ggplot(survey, aes(x = tevredenheid)) +
  geom_histogram(binwidth = 1, fill = "steelblue", color = "white") +
  labs(
    title = "Verdeling tevredenheidsscores",
    x = "Tevredenheid (1–10)",
    y = "Aantal respondenten"
  ) +
  theme_minimal()


# ------------------------------------------------------------
# Staafdiagram — gemiddelde tevredenheid per merk
# ------------------------------------------------------------

survey %>%
  group_by(merk) %>%
  summarise(gem = mean(tevredenheid), se = sd(tevredenheid) / sqrt(n())) %>%
  ggplot(aes(x = merk, y = gem, fill = merk)) +
  geom_col() +
  geom_errorbar(aes(ymin = gem - se, ymax = gem + se), width = 0.2) +
  labs(
    title = "Gemiddelde tevredenheid per merk",
    x = "Merk",
    y = "Gem. tevredenheid",
    caption = "Foutbalken = ±1 SE"
  ) +
  theme_minimal() +
  theme(legend.position = "none")


# ------------------------------------------------------------
# Boxplot — spreiding per merk
# ------------------------------------------------------------

ggplot(survey, aes(x = merk, y = tevredenheid, fill = merk)) +
  geom_boxplot(alpha = 0.7) +
  geom_jitter(width = 0.1, size = 2, alpha = 0.5) +   # individuele punten
  labs(
    title = "Tevredenheid per merk",
    x = "Merk",
    y = "Tevredenheid (1–10)"
  ) +
  theme_minimal() +
  theme(legend.position = "none")


# ------------------------------------------------------------
# Scatterplot met regressielijn
# ------------------------------------------------------------

ggplot(survey, aes(x = tevredenheid, y = herkoopintentie, color = merk)) +
  geom_point(size = 3) +
  geom_smooth(method = "lm", se = TRUE, color = "black", linetype = "dashed") +
  labs(
    title = "Tevredenheid vs. herkoopintentie",
    x = "Tevredenheid (1–10)",
    y = "Herkoopintentie (1–5)",
    color = "Merk"
  ) +
  theme_minimal()


# ------------------------------------------------------------
# Verdeling per groep (facets)
# ------------------------------------------------------------

ggplot(survey, aes(x = tevredenheid, fill = geslacht)) +
  geom_histogram(binwidth = 1, position = "dodge") +
  facet_wrap(~ merk) +   # apart paneel per merk
  labs(
    title = "Tevredenheid per merk en geslacht",
    x = "Tevredenheid",
    y = "Aantal",
    fill = "Geslacht"
  ) +
  theme_minimal()


# ============================================================
# REFLECTIEVRAGEN (beantwoord in commentaar)
# ============================================================

# 1. Welk merk heeft de hoogste gemiddelde tevredenheid?
# 2. Is de correlatie tussen tevredenheid en herkoopintentie sterk?
# 3. Wat zou je doen als alpha() < 0.7 uitkomt?
# 4. Wat vertelt de boxplot dat het staafdiagram niet laat zien?
