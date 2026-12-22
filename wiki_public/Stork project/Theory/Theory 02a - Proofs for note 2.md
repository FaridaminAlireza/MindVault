---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/2a_proofs_median_filter.md
tags: [stork-project/theory, hub]
---
# Theory 02a - Proofs for note 2

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/2a_proofs_median_filter.md` · Main note: [[Theory 02 - Median filter and outliers]]

**2a · Proofs for note 2 (median filter and outlier rules)**

Step-by-step derivations of every formula and claim in
`2_median_filter_and_outliers.md`. Read Section 0 first; each proof lists what it
uses and writes out each step.

## Sections

- [[Prerequisites for proofs 2a]]
- [[Why a median is robust - it minimises absolute deviation]]
- [[Median filter lemma - at most k outliers]]
- [[A run of k+1 outliers survives the median filter]]
- [[Median filter passes monotone signals]]
- [[Median filter preserves edges]]
- [[The median filter is not linear (but is time-invariant)]]
- [[Mean vs median on a spike (the worked example)]]
- [[Median spike rule - deviation and shape condition]]
- [[Numbers in the speed and excursion rules]]

## Exercises

1. Prove P-c's second claim yourself.
2. Show a window-5 median removes **two** consecutive spikes at the centre
   but not three (Sections 2–3 with $k = 2$).
3. Compute $e$ and $q$ for a 135° turn with steps $d$; when is it flagged?
4. Show the moving average is linear and the median isn't, using
   `np.convolve` and `scipy.signal.medfilt` on $s_1, s_2$ from Section 6.

## Topics

[[Median filter (topic)]] · [[Thresholds and outliers]]
