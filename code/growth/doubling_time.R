# Doubling time of J774A.1 from the 6-well counts of C1 experimental, E1 (E2).
#
# Input: code/growth/data/C1exp_E1_counts.csv, one row per counted well:
#   plate, well, time_h (24 or 48), density (low, mid, high), cells_seeded,
#   volume_ml (medium the well was scraped into, 2 mL),
#   live_per_ml_1, live_per_ml_2, dead_per_ml_1, dead_per_ml_2 (the two trypan
#   blue counts, in cells per mL of the scraped suspension, dilution already
#   taken into account), confluence_pct (your estimate from the photograph).
# The plate map and the seeded numbers are filled in; you add the counts and the
# confluence. Leave a cell empty if you have only one count.
#
# Output in code/growth/output/: doubling_time_wells.csv (per well),
# doubling_time_summary.csv (per time point and density), doubling_time_result.csv
# (the doubling time and lag), doubling_time_figure.png

## load packages
library(ggplot2)
library(dplyr)
library(here)

# input
input <- here("code", "growth", "data", "C1exp_E1_counts.csv")

# output
outdir <- here("code", "growth", "output")
dir.create(outdir, showWarnings = FALSE)

# settings
lag_h <- 6            # lag after seeding, used for the per-well doubling time (C1 experimental, formula)
max_confluence <- 90  # wells at or above this confluence (%) are left out of the fit:
                      # near confluence the cells slow down, the doubling time reads too long

counts <- read.csv(input)
if (all(is.na(counts$live_per_ml_1))) {
  stop("No counts yet: enter the E1 counts in ", input)
}

# 1. Per well: live cells, viability, fold change since seeding.
# Mean of the two counts; counts_differ flags wells where they differ by more
# than 20% (C1: recount).
wells <- counts |>
  filter(!is.na(live_per_ml_1)) |>
  mutate(
    density = factor(density, levels = c("low", "mid", "high")),
    live_per_ml = rowMeans(cbind(live_per_ml_1, live_per_ml_2), na.rm = TRUE),
    dead_per_ml = rowMeans(cbind(dead_per_ml_1, dead_per_ml_2), na.rm = TRUE),
    counts_differ = abs(live_per_ml_1 - live_per_ml_2) / live_per_ml > 0.2,
    live_per_well = live_per_ml * volume_ml,
    viability_pct = 100 * live_per_ml / (live_per_ml + dead_per_ml),
    fold = live_per_well / cells_seeded,
    doublings = log2(fold),
    in_fit = is.na(confluence_pct) | confluence_pct < max_confluence
  )

# 2. Doubling time per well, with the lag from the settings:
#   Td = (t - L) * ln 2 / ln(N / N0)  =  (t - L) / log2(N / N0)
# Wells that did not grow (N <= N0) get no value.
wells$td_well_h <- ifelse(wells$doublings > 0,
                          (wells$time_h - lag_h) / wells$doublings, NA)
write.csv(wells, file.path(outdir, "doubling_time_wells.csv"), row.names = FALSE)

# 3. Doubling time over all wells, lag included.
# The 24 h and 48 h plates were seeded at different densities, so the counts
# cannot be compared directly; the fold change since seeding can. If the cells
# wait L hours and then double every Td hours:
#   log2(N / N0) = (t - L) / Td  =  -L / Td  +  t / Td
# a straight line in t with slope 1 / Td and intercept -L / Td. With wells at
# 24 h and 48 h, lm() finds both: Td = 1 / slope, L = -intercept / slope.
fitdata <- filter(wells, in_fit)
if (length(unique(fitdata$time_h)) >= 2) {
  fit <- lm(doublings ~ time_h, data = fitdata)
  slope <- coef(fit)[["time_h"]]
  td_fit <- 1 / slope
  lag_fit <- -coef(fit)[["(Intercept)"]] / slope
  td_ci <- sort(1 / confint(fit)["time_h", ])   # 95% interval of Td
} else {
  fit <- NULL
  td_fit <- NA
  lag_fit <- NA
  td_ci <- c(NA, NA)
  message("Wells below ", max_confluence, "% confluence at only one time point: ",
          "no fit, per-well doubling times only.")
}

# A negative lag means the cells grew faster on day 1 than on day 2: usually
# growth slowing towards confluence. Lower max_confluence and look again.
# A 95% interval with a negative bound means the slope is not clearly above 0:
# too few wells, or too much scatter.

result <- data.frame(
  td_h = td_fit,
  td_ci_low_h = td_ci[1],
  td_ci_high_h = td_ci[2],
  lag_h = lag_fit,
  wells_in_fit = nrow(fitdata),
  wells_left_out = sum(!wells$in_fit),
  td_per_well_mean_h = mean(fitdata$td_well_h, na.rm = TRUE),
  td_per_well_sd_h = sd(fitdata$td_well_h, na.rm = TRUE),
  lag_assumed_h = lag_h
)
write.csv(result, file.path(outdir, "doubling_time_result.csv"), row.names = FALSE)

# 4. Per time point and density: the numbers for the notebook and for N_conf.
# live_per_cm2 of the just-confluent wells (90-100%) is N_conf of the formula.
summ <- wells |>
  group_by(time_h, density) |>
  summarise(cells_seeded = first(cells_seeded),
            live_mean = mean(live_per_well), live_sd = sd(live_per_well),
            live_per_cm2 = mean(live_per_well) / 9.5,   # 6-well growth area, cm2
            viability_pct = mean(viability_pct),
            confluence_pct = mean(confluence_pct),
            td_well_h = mean(td_well_h, na.rm = TRUE),
            n = n(), counts_differ = sum(counts_differ, na.rm = TRUE),
            .groups = "drop")
write.csv(summ, file.path(outdir, "doubling_time_summary.csv"), row.names = FALSE)

print(summ)
cat(sprintf("\nDoubling time (fit): %.1f h, 95%% interval %.1f to %.1f h\n",
            td_fit, td_ci[1], td_ci[2]))
cat(sprintf("Lag (fit): %.1f h\n", lag_fit))
cat(sprintf("Per-well doubling time with a lag of %g h: %.1f ± %.1f h\n",
            lag_h, result$td_per_well_mean_h, result$td_per_well_sd_h))
cat(sprintf("Wells in the fit: %d, left out (>= %g%% confluent): %d\n",
            result$wells_in_fit, max_confluence, result$wells_left_out))

# 5. Figure: doublings since seeding against time, the fitted line through them.
fig <- ggplot(wells, aes(time_h, doublings, colour = density, shape = in_fit)) +
  geom_hline(yintercept = 0, colour = "grey80") +
  geom_point(size = 3) +
  scale_colour_manual(values = c(low = "#9ecae1", mid = "#3182bd", high = "#08306b")) +
  scale_shape_manual(values = c(`TRUE` = 16, `FALSE` = 1),
                     labels = c(`TRUE` = "in the fit",
                                `FALSE` = paste0(">= ", max_confluence, "% confluent, left out")),
                     name = NULL) +
  scale_x_continuous(limits = c(0, 50), breaks = c(0, 24, 48)) +
  labs(x = "hours after seeding", y = "doublings since seeding, log2(live / seeded)",
       title = if (is.null(fit)) "No fit" else
         sprintf("J774A.1: doubling time %.1f h, lag %.1f h", td_fit, lag_fit)) +
  theme_bw()
if (!is.null(fit)) {
  fig <- fig + geom_abline(intercept = coef(fit)[[1]], slope = coef(fit)[[2]],
                           colour = "grey40", linetype = "dashed")
}
ggsave(file.path(outdir, "doubling_time_figure.png"), fig, width = 6.5, height = 4.5, dpi = 300)
fig
