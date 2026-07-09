# ============================================================
# Week 1 — R Basics oefening
# Zie: wiki/tools/r-basics.md voor uitleg
# ============================================================

# Voer een stuk code uit met: Ctrl+Enter (huidige regel of selectie)
# Voer het hele script uit met: Ctrl+Shift+Enter


# ------------------------------------------------------------
# 1. Variabelen
# ------------------------------------------------------------

naam <- "Koen"
leeftijd <- 28
is_student <- TRUE

naam
leeftijd


# ------------------------------------------------------------
# 2. Rekenen
# ------------------------------------------------------------

10 + 3
10 * 4
sqrt(81)       # wortel
10 ^ 2         # kwadraat
log(100)       # natuurlijke logaritme


# ------------------------------------------------------------
# 3. Vectors
# ------------------------------------------------------------

scores <- c(72, 85, 91, 68, 77, 83, 90, 61)

mean(scores)      # gemiddelde
sd(scores)        # standaarddeviatie
median(scores)    # mediaan
min(scores)       # laagste waarde
max(scores)       # hoogste waarde
length(scores)    # aantal waarden
summary(scores)   # alles in één keer


# ------------------------------------------------------------
# 4. Dataframe (kleine nep-dataset)
# ------------------------------------------------------------

respondenten <- data.frame(
  id        = 1:8,
  naam      = c("Anna", "Boris", "Cleo", "David", "Eva", "Frank", "Gina", "Hans"),
  leeftijd  = c(22, 35, 28, 41, 25, 33, 29, 47),
  score     = c(72, 85, 91, 68, 77, 83, 90, 61),
  groep     = c("A", "B", "A", "B", "A", "B", "A", "B")
)

# Bekijk de dataset
respondenten          # hele tabel
head(respondenten)    # eerste 6 rijen
str(respondenten)     # structuur en datatypes
nrow(respondenten)    # aantal rijen
ncol(respondenten)    # aantal kolommen

# Één kolom selecteren
respondenten$score
respondenten$leeftijd

# Filteren: alleen respondenten ouder dan 30
respondenten[respondenten$leeftijd > 30, ]

# Gemiddelde score per groep
tapply(respondenten$score, respondenten$groep, mean)


# ------------------------------------------------------------
# 5. Visualisatie met ggplot2
# ------------------------------------------------------------

library(ggplot2)

# Histogram van scores
ggplot(respondenten, aes(x = score)) +
  geom_histogram(bins = 5, fill = "steelblue", color = "white") +
  labs(title = "Verdeling scores", x = "Score", y = "Frequentie")

# Scatterplot leeftijd vs. score
ggplot(respondenten, aes(x = leeftijd, y = score)) +
  geom_point(size = 3) +
  geom_smooth(method = "lm", se = FALSE, color = "red") +
  labs(title = "Leeftijd vs. Score", x = "Leeftijd", y = "Score")

# Boxplot per groep
ggplot(respondenten, aes(x = groep, y = score, fill = groep)) +
  geom_boxplot() +
  labs(title = "Score per groep", x = "Groep", y = "Score")


# ------------------------------------------------------------
# 6. BONUS: t-test (komt terug in week 5-6)
# ------------------------------------------------------------

# Is de gemiddelde score significant verschillend tussen groep A en B?
t.test(score ~ groep, data = respondenten)

# Lees de output:
# t = teststatistiek
# p-value: als < 0.05 → significant verschil
# 95% CI: betrouwbaarheidsinterval voor het verschil
