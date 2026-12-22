---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/2a_proofs_median_filter.md
part_of: "[[Theory 02a - Proofs for note 2]]"
tags: [stork-project/theory, level/3-advanced]
---
# A run of k+1 outliers survives the median filter

From [[Theory 02a - Proofs for note 2]] (section: 3. A run of $k+1$ outliers survives)

*Uses: P-c.*

**Claim.** If $k+1$ consecutive samples are outliers all $\ge B$ (e.g. a GPS
excursion far to the north), and the window is centred on the middle one,
then $\operatorname{median} \ge B$: the filter keeps the outlier.

**Proof.**
1. The window of $2k+1$ values contains those $k+1$ outliers, all $\ge B$.
2. So at least $k+1$ values are $\ge B$.
3. By P-c, median $\ge B$. ∎

*Example* ($k = 2$, [[Theory 02 - Median filter and outliers|note 2]]'s Try-it `[0,1,2,40,41,42,6,7]`): the window centred on
41 is $(2, 40, 41, 42, 6)$; sorted $(2, 6, 40, 41, 42)$; median (3rd value) = 40, an
outlier: the excursion survives.

**For this project ($k = 2$):** 3 consecutive bad fixes in one direction survive
the window-5 median. That's exactly the multi-fix excursion found on Day 5
(pairs and triples of bad fixes 14–37 km away), and why the **excursion rule**
was added. ([[Theory 02 - Median filter and outliers|Note 2]]'s Try-it: `[0,1,2,40,41,42,6,7]` keeps 40–42.)

## Topics

[[Median filter (topic)]] · [[Thresholds and outliers]]
