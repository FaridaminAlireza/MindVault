---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/2a_proofs_median_filter.md
part_of: "[[Theory 02a - Proofs for note 2]]"
tags: [stork-project/theory, level/3-advanced]
---
# Median filter lemma - at most k outliers

From [[Theory 02a - Proofs for note 2]] (section: 2. Lemma: with at most $k$ outliers, the median stays among the good values)

*Uses: P-c.*

**Claim.** In a window of $2k+1$ values, suppose at most $k$ are outliers
(any values) and the rest are "good". Let $g_{\min}, g_{\max}$ be the smallest
and largest good values. Then
$$
g_{\min} \le \operatorname{median} \le g_{\max}.
$$

**Proof.**
1. There are at least $2k+1-k = k+1$ good values.
2. All good values are $\le g_{\max}$, so at least $k+1$ values are $\le g_{\max}$.
   By P-c, median $\le g_{\max}$.
3. All good values are $\ge g_{\min}$, so at least $k+1$ values are $\ge g_{\min}$.
   By P-c, median $\ge g_{\min}$. ∎

**Corollary 2a (isolated spikes are removed).** If the good values in a window
are (nearly) equal, say all $\approx g$, then the median $\approx g$: the outliers
have **no** effect. In particular a **single** spike ($1 \le k$) or two
consecutive spikes ($2 \le k$, with $k = 2$) are removed.

**Corollary 2b (bounded influence).** Even when the good values vary, the
filtered value can't leave the range of the good values in the window, no
matter how extreme the outliers are. (The median's **breakdown point** is
~50 %: you must corrupt more than half the window to move it arbitrarily.)

## Topics

[[Median filter (topic)]] · [[Thresholds and outliers]]
