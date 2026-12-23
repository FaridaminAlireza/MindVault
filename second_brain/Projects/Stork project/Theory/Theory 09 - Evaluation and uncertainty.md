---
type: theory
subject: Stork project theory
---
# Theory 09 - Evaluation and uncertainty

Project: [[White stork GPS project]] · Proofs: [[Theory 09a - Proofs for note 9]]

**9 · Evaluation and uncertainty (`experiments/`, `real_experiment/`)**

How the classifiers are scored, how certain the results are, and what can and can't be concluded from 20 simulated agents and 4 real storks.

---

## 1. Confusion matrix and per-class scores

For true class $c$ and predicted class $\hat c$, the **confusion matrix** $C_{c\hat c}$ counts points. For one class:

- **Precision** $= \frac{TP}{TP+FP}$: of the points labelled "travel", how many were travel?
- **Recall** $= \frac{TP}{TP+FN}$: of the true travel, how much was found?
- **F1** $= \frac{2\,\text{Precision}\cdot\text{Recall}}{\text{Precision}+\text{Recall}}$: harmonic mean; low if either is low.
- **Accuracy** $= \frac{\sum_c C_{cc}}{\sum C}$: share correct overall.
- **Macro-F1** $= \frac{1}{3}(F1_R + F1_F + F1_T)$: every class counts equally.

**Why macro-F1 and not only accuracy:** resting is ~56 % of the time, so a method that loses travelling completely can still have decent accuracy. Example (Day 8): speed rules at 60 min have accuracy 0.60 but travel F1 0.02. For 3 classes, random guessing gives macro-F1 around 0.33: at 60 min all methods (0.29–0.41) are near that.

---

## 2. Defining "truth" for a coarse step

A 60-min step spans 12 true 5-min states. The project uses the **dominant state** (ties → the more active one). That is a **convention**: other choices (state at the start; "any travel") give different scores. Two safeguards:

- **Time-budget error** (share of each state vs truth) doesn't depend on the convention;
- the conclusions are about **trends across intervals**, not exact values.

---

## 3. Bout detection, and why a high score can mislead

**Bout detection** = share of true bouts that at least one overlapping coarse step labels correctly. It rewards over-labelling: a method that calls everything "travel" detects every travel bout. At 60 min, GMM and unadapted rules detect 74–88 % of travel bouts but have travel F1 only 0.35–0.40 and over-count travel by +19 to +26 pp. **Always read detection together with precision, F1 or budget error.**

---

## 4. Downsampling phases

Sampling every $M$-th point can start at offset 0, 1, …, $M-1$. Using **all phases** uses all the data and removes dependence on an arbitrary start time. Scores are averaged over phases **within each agent first**, because the phases of one agent share the same underlying track (they're not independent).

---

## 5. Confidence intervals: what is the unit of independence?

Within one agent, consecutive steps are strongly **autocorrelated** (bouts last several steps). 129,600 simulated steps are not 129,600 independent observations. Treating them so (**pseudo-replication**) gives absurdly narrow CIs. The project uses the **agent** as the unit: one score per agent, then

$$
\bar x \pm t_{0.975,\,n-1}\,\frac{s}{\sqrt n}, \qquad n = 20,\ t_{0.975,19} \approx 2.09
$$

CIs ≤ ±0.02: the simulated results are stable across agents.

---

## 6. Four real storks: what can be concluded

- **n = 4 birds, one year each, one population.** The results describe *these* birds; they can't estimate population averages with useful precision.
- What *is* strong: the **sign** of the bias is the same for every method and **every bird** (and matches the simulation). Consistency across 4 of 4 individuals is good qualitative evidence, though not a statistical test with much power (if signs were random, P(all 4 match) = 1/16 per method).
- Better ways to quantify uncertainty on real data:
  - **report per bird** (done) rather than pooled only;
  - **block bootstrap**: resample **whole days** (or weeks) with replacement, recompute the budget shift, and take percentiles. Days keep the internal autocorrelation; individual points don't.

---

## 7. Real data have no labels: two substitutes

1. **Definition-free measures:** time-budget shifts vs the 5-min estimate.
2. **Agreement with a reference:** each method's own 5-min labels (self-consistency) or the 5-min GMM (most accurate at 5 min in simulation). This measures **stability**, not accuracy: two methods can agree and both be wrong.

**Real vs simulated** then asks: does reality show the **same direction** and roughly the same size? Here: same direction everywhere; real drifts ≈ half the simulated, explained by the heavy-tailed bout lengths (note 8).

---

## 8. Caveat on the 5-min ranking

The ABM's travelling state comes from the GMM calibration (median step ~800 m), while the rules call only ≥ 1 km travel. So at 5 min the rules are partly scored against a definition they don't use. **The robust result is the between-interval trend and the bias direction, not "GMM beats rules".** Saying this unprompted in an interview is a strong signal.

---

## 9. Summary of the findings in one table

| Interval | What still works |
|---|---|
| 5 min | 3 states; short flights resolved (GMM macro-F1 0.90 in simulation) |
| 15 min | 3-state GMM usable (sim F1 0.80; real agreement 0.78); speed rules lose most flights |
| ≥ 30 min | rest vs active only; 3-state budgets biased, direction depends on method |

Practical rule: **report the sampling interval and the method with every time budget**, and don't compare budgets across studies with different schedules.

---

## Try it

```python
import numpy as np
from sklearn.metrics import confusion_matrix, f1_score, cohen_kappa_score
y  = np.array([0,0,0,0,0,0,1,1,1,2])         # truth: R R R R R R F F F T
yh = np.array([0,0,0,0,0,0,1,1,1,1])         # travel missed
(y == yh).mean(), f1_score(y, yh, average="macro")   # 0.9 accuracy, low macro-F1
# block bootstrap over days (sketch)
rng = np.random.default_rng(0)
daily_shift = rng.normal(-1.8, 1.0, 300)     # e.g. per-day travel-share shifts
boots = [rng.choice(daily_shift, daily_shift.size).mean() for _ in range(2000)]
np.percentile(boots, [2.5, 97.5])
```

---

## Interview questions

- Why macro-F1 in addition to accuracy?
- How do you define the true state of a 60-min step? Does the choice matter?
- Why can a high bout-detection score be misleading?
- What is pseudo-replication? What's your unit of independence?
- What can you conclude from 4 birds, and what can't you?
- How would you put a confidence interval on a real-data result?
- Is the GMM better than the rules? (Careful answer: Section 8.)
