# ---------------------------------------------------
# Install packages (run once)
# ---------------------------------------------------
install.packages("ordinal")
install.packages("readr")

# ---------------------------------------------------
# Load libraries
# ---------------------------------------------------
library(ordinal)
library(readr)

# ---------------------------------------------------
# Load CSV
# ---------------------------------------------------
# Example columns:
# Rater,System,RQ,Novelty

df <- read_csv("survey(Sheet1).csv")

# ---------------------------------------------------
# Convert variables to factors
# ---------------------------------------------------
df$Rater <- as.factor(df$Rater)

df$System <- factor(
  df$System,
  levels = c("Gemini", "GPT")
)

df$RQ <- as.factor(df$RQ)

# Ordered Likert scale
df$Novelty <- ordered(
  df$Novelty,
  levels = c(1,2,3,4,5)
)

# ---------------------------------------------------
# Fit Cumulative Link Mixed Model (CLMM)
# ---------------------------------------------------
model <- clmm(
  Novelty ~ System + RQ + (1 | Rater),
  data = df,
  link = "logit"
)

# ---------------------------------------------------
# Show model summary
# ---------------------------------------------------
summary(model)

# ---------------------------------------------------
# Odds ratios
# ---------------------------------------------------
exp(coef(model))

