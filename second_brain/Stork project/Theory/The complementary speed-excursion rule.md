---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/2_median_filter_and_outliers.md
part_of: "[[Theory 02 - Median filter and outliers]]"
tags: [stork-project/theory, level/2-core]
---
# The complementary speed-excursion rule

From [[Theory 02 - Median filter and outliers]] (section: 4. The complementary speed/excursion rule)

A jump of 5 km in 5 min is 16.7 m/s: plausible for a flying stork, so a speed
rule cannot catch it, but the median rule can. Conversely, **multi-fix
excursions** (2–5 bad fixes in a row, Day 5) can defeat a window-5 median
(property 2). Hence the excursion rule: a jump away > 30 m/s followed within
30 min by a jump back to < 1/3 of the jump distance flags all fixes in between.

| Error type | Median rule | Excursion rule |
|---|---|---|
| Single 5 km jump (16.7 m/s) | caught | missed |
| Single 20 km jump | caught | caught |
| 3 consecutive bad fixes | may miss | caught |

## Topics

[[Median filter (topic)]] · [[Thresholds and outliers]]
