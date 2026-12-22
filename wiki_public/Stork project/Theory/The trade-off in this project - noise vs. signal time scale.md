---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/4_smoothing_filters.md
part_of: "[[Theory 04 - Smoothing filters]]"
tags: [stork-project/theory, level/2-core]
---
# The trade-off in this project - noise vs. signal time scale

From [[Theory 04 - Smoothing filters]] (section: 4. The trade-off in this project: noise vs. signal time scale)

Smoothing helps only when **noise varies faster than the behaviour**. Here:

| Time scale | Value |
|---|---|
| GPS noise | independent per fix (white): all frequencies |
| Flight bouts | median 1 step; 84 % ≤ 10 min (≤ 2 steps) |
| SG window | 5 points = 25 min |

The behaviour lives at the **same frequencies** as the noise, so any low-pass
filter removes real signal too. Measured (Day 4):

| Variant | Median abs. turn | Flight speed change |
|---|---|---|
| raw | 34° | 0 |
| SG 5 pts, order 2 | 14° | −/+ 19 % (median) |
| MA 5 pts | much lower | −/+ 36 % |

Noise reduction gained: still-step 3.5 m → 2.8 m only.
**Decision: features use raw positions**; SG is a sensitivity variant. This is
a textbook case of "don't filter when signal and noise overlap in frequency".

### Why smoothing straightens paths
A turn is a change of direction over ~1 sample, i.e. high-frequency content in
$x[n], y[n]$. Low-pass filtering rounds corners, so turning angles shrink
(34° → 14°) and back-and-forth foraging looks more directed. Speeds of short
flights drop because their peak is spread over the window.

## Topics

[[Frequency-domain filtering]]
