---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/2_median_filter_and_outliers.md
part_of: "[[Theory 02 - Median filter and outliers]]"
tags: [stork-project/theory, level/1-foundation]
---
# Median filter

From [[Theory 02 - Median filter and outliers]] (section: 2. Theory: the median filter)

For a window of $2k+1$ samples (here $k=2$, window 5):

$$
\tilde{x}[n] = \operatorname{median}\{x[n-k], \dots, x[n], \dots, x[n+k]\}
$$

applied separately to latitude and longitude.

It is an **order-statistic filter** (Gonzalez & Woods: the standard remedy for
salt-and-pepper noise in images; here the same idea in 1-D time).

### Key properties
1. **Nonlinear.** $\operatorname{med}(x+y) \ne \operatorname{med}(x)+\operatorname{med}(y)$
   in general, so it has **no frequency response** and is not a convolution.
2. **Removes impulses.** A single outlier in a window of 5 is never the median
   (it sits at an extreme rank). In general, a window of $2k+1$ removes runs of
   up to $k$ consecutive outliers. With $k=2$: up to **2** bad fixes in a row.
3. **Preserves monotone signals and edges** (explained in detail in the
   next subsection): if the values in the window only go up (or only go
   down), the median is the middle value, so the filter leaves them
   unchanged; a sudden jump to a new level stays a sharp jump.
4. **Fails on sharp reversals.** A genuine 180° U-turn within a window looks
   like a spike (known limitation in PROJECT_LOG Day 3). 90° turns are safe.

### Monotone signals and edges: why the median keeps them

**What "monotone" means.** A sequence is **monotone** if it only moves in
one direction:

- **non-decreasing**: $x[n-k] \le \dots \le x[n] \le \dots \le x[n+k]$ (never goes down);
- **non-increasing**: $x[n-k] \ge \dots \ge x[n] \ge \dots \ge x[n+k]$ (never goes up).

It does not have to rise at a constant rate: $[1, 2, 5, 6, 20]$ is monotone,
$[1, 5, 2, 6, 20]$ is not (it goes down from 5 to 2). **Locally monotone** means
monotone *inside each window*, even if the whole signal is not.

**Why the median then equals the middle value.** The median is found by
sorting the $2k+1$ values and taking the one in the middle position (rank
$k+1$). If the window is already monotone, it is **already sorted** (or sorted
in reverse), so sorting changes nothing, and the middle of the sorted list is
the middle of the window, which is $x[n]$:

$$
\text{window monotone} \;\Rightarrow\; \tilde{x}[n] = \operatorname{median}\{x[n-k], \dots, x[n+k]\} = x[n].
$$

*Example:* window $[10, 20, 30, 40, 50]$ is increasing; sorted it is the same
list; the middle (3rd) value is 30 $= x[n]$. Also $[10, 11, 30, 60, 61]$ (speeding
up) gives 30: constant speed is **not** required, only no reversal.

**Why this applies to a GPS track.** A bird moving in a roughly fixed
direction for 5 fixes (20 minutes) changes each coordinate in one direction:
flying south-west, latitude only decreases and longitude only decreases. So
latitude and longitude are each locally monotone, and the median filter
returns every fix unchanged ($\tilde{x}[n] = x[n]$): real movement is not
"smoothed away", so the deviation $e[n]$ (Section 3) is 0 and nothing is
flagged. The same holds along a curve, as long as neither coordinate reverses
inside the window. A coordinate *does* reverse in a U-turn: that is exactly
the failure case of property 4.

**Edges (sudden level changes).** An **edge** is a jump from one level to
another, e.g. a bird that sits still and then takes off. The window that
straddles the edge contains values from both levels, but it is still
monotone, so the median picks one level or the other, never a value in
between. Example, step from 0 to 1 with window 5:

| Position | Window | Median | Moving average |
|---|---|---|---|
| just before the edge | $[0, 0, 0, 1, 1]$ | 0 | 0.4 |
| just after the edge | $[0, 0, 1, 1, 1]$ | 1 | 0.6 |

The median keeps the jump **sharp** (0 → 1 in one sample); the average turns
it into a **ramp** (0 → 0.2 → 0.4 → 0.6 → 0.8 → 1 over five samples). For a
track, a ramp would shift positions towards the start of a flight and blur
when it began; the median doesn't.

### Comparison: the moving average

The **moving average** (MA) is the simplest smoothing filter: replace each
sample by the plain average of its window,

$$
\bar{x}[n] = \frac{1}{2k+1}\sum_{m=-k}^{k} x[n+m], \qquad k = 2:\ \ \bar{x}[n] = \frac{x[n-2] + x[n-1] + x[n] + x[n+1] + x[n+2]}{5}.
$$

It is **linear** and a **convolution** with $h = \tfrac15(1, 1, 1, 1, 1)$ ([[Theory 03 - Convolution and LTI systems|note 3]]), so it has a
frequency response and its noise reduction can be computed exactly ([[Theory 04 - Smoothing filters|note 4]]).
It is the right tool for **many small, random errors** (it reduces their
variance by the window length), but the wrong tool for **a few large ones**:

| | Median (window 5) | Moving average (window 5) |
|---|---|---|
| Type | nonlinear (order statistic) | linear (convolution) |
| One outlier of size $A$ | removed completely | spread out: adds $A/5$ to 5 neighbouring samples |
| Straight (monotone) path | unchanged | unchanged at constant speed; slightly shifted when speed changes |
| Edge / sudden jump | kept sharp | turned into a ramp over 5 samples |
| Small random noise | reduced, less than MA | reduced: variance ÷ 5 ([[Theory 04 - Smoothing filters|note 4]]) |
| Has a frequency response | no | yes |

That is why the project uses the **median** to find GPS spikes, and treats
averaging-type smoothers (moving average, Savitzky–Golay) only as an optional
variant for features ([[Theory 04 - Smoothing filters|note 4]]).

### Worked example
```
x       = [0, 0, 0, 50, 0, 0, 0]
medfilt(x, 5) = [0, 0, 0, 0, 0, 0, 0]      # spike removed
moving avg 5  = [0, 10, 10, 10, 10, 10, 0] # spike smeared over 5 samples
```
Straight line: `medfilt([0,10,20,30,40,50], 5)` → unchanged in the interior
(edges are zero-padded by `scipy.signal.medfilt`, so ignore the ends).

## Topics

[[Convolution]] · [[Frequency-domain filtering]] · [[Median filter (topic)]] · [[Moving average]] · [[Sorting algorithms]] · [[Span and rank (topic)]] · [[Thresholds and outliers]] · [[Variance and standard deviation (topic)]]
