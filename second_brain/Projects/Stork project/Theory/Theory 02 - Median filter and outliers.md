---
type: theory
subject: Stork project theory
---
# Theory 02 - Median filter and outliers

Project: [[White stork GPS project]] · Proofs: [[Theory 02a - Proofs for note 2]]

**2 · Median filter and outlier removal (`clean/`)**

## 1. The problem

GPS errors appear as **isolated jumps**: one (or a few) fixes far from their neighbours. A real flight also produces large steps. The filter must remove the first and keep the second.

---

## 2. Theory: the median filter

For a window of $2k+1$ samples (here $k=2$, window 5):

$$
\tilde{x}[n] = \operatorname{median}\{x[n-k], \dots, x[n], \dots, x[n+k]\}
$$

applied separately to latitude and longitude.

It is an **order-statistic filter** (Gonzalez & Woods: the standard remedy for salt-and-pepper noise in images; here the same idea in 1-D time).

### Key properties

1. **Nonlinear.** $\operatorname{med}(x+y) \ne \operatorname{med}(x)+\operatorname{med}(y)$ in general, so it has **no frequency response** and is not a convolution.
2. **Removes impulses.** A single outlier in a window of 5 is never the median (it sits at an extreme rank). In general, a window of $2k+1$ removes runs of up to $k$ consecutive outliers. With $k=2$: up to **2** bad fixes in a row.
3. **Preserves monotone signals and edges** (explained in detail in the next subsection): if the values in the window only go up (or only go down), the median is the middle value, so the filter leaves them unchanged; a sudden jump to a new level stays a sharp jump.
4. **Fails on sharp reversals.** A genuine 180° U-turn within a window looks like a spike (known limitation in PROJECT_LOG Day 3). 90° turns are safe.

### Monotone signals and edges: why the median keeps them

**What "monotone" means.** A sequence is **monotone** if it only moves in one direction:

- **non-decreasing**: $x[n-k] \le \dots \le x[n] \le \dots \le x[n+k]$ (never goes down);
- **non-increasing**: $x[n-k] \ge \dots \ge x[n] \ge \dots \ge x[n+k]$ (never goes up).

It does not have to rise at a constant rate: $[1, 2, 5, 6, 20]$ is monotone, $[1, 5, 2, 6, 20]$ is not (it goes down from 5 to 2). **Locally monotone** means monotone *inside each window*, even if the whole signal is not.

**Why the median then equals the middle value.** The median is found by sorting the $2k+1$ values and taking the one in the middle position (rank $k+1$). If the window is already monotone, it is **already sorted** (or sorted in reverse), so sorting changes nothing, and the middle of the sorted list is the middle of the window, which is $x[n]$:

$$
\text{window monotone} \;\Rightarrow\; \tilde{x}[n] = \operatorname{median}\{x[n-k], \dots, x[n+k]\} = x[n].
$$

*Example:* window $[10, 20, 30, 40, 50]$ is increasing; sorted it is the same list; the middle (3rd) value is 30 $= x[n]$. Also $[10, 11, 30, 60, 61]$ (speeding up) gives 30: constant speed is **not** required, only no reversal.

**Why this applies to a GPS track.** A bird moving in a roughly fixed direction for 5 fixes (20 minutes) changes each coordinate in one direction: flying south-west, latitude only decreases and longitude only decreases. So latitude and longitude are each locally monotone, and the median filter returns every fix unchanged ($\tilde{x}[n] = x[n]$): real movement is not "smoothed away", so the deviation $e[n]$ (Section 3) is 0 and nothing is flagged. The same holds along a curve, as long as neither coordinate reverses inside the window. A coordinate *does* reverse in a U-turn: that is exactly the failure case of property 4.

**Edges (sudden level changes).** An **edge** is a jump from one level to another, e.g. a bird that sits still and then takes off. The window that straddles the edge contains values from both levels, but it is still monotone, so the median picks one level or the other, never a value in between. Example, step from 0 to 1 with window 5:

| Position | Window | Median | Moving average |
|---|---|---|---|
| just before the edge | $[0, 0, 0, 1, 1]$ | 0 | 0.4 |
| just after the edge | $[0, 0, 1, 1, 1]$ | 1 | 0.6 |

The median keeps the jump **sharp** (0 → 1 in one sample); the average turns it into a **ramp** (0 → 0.2 → 0.4 → 0.6 → 0.8 → 1 over five samples). For a track, a ramp would shift positions towards the start of a flight and blur when it began; the median doesn't.

### Comparison: the moving average

The **moving average** (MA) is the simplest smoothing filter: replace each sample by the plain average of its window,

$$
\bar{x}[n] = \frac{1}{2k+1}\sum_{m=-k}^{k} x[n+m], \qquad k = 2:\ \ \bar{x}[n] = \frac{x[n-2] + x[n-1] + x[n] + x[n+1] + x[n+2]}{5}.
$$

It is **linear** and a **convolution** with $h = \tfrac15(1, 1, 1, 1, 1)$ (note 3), so it has a frequency response and its noise reduction can be computed exactly (note 4). It is the right tool for **many small, random errors** (it reduces their variance by the window length), but the wrong tool for **a few large ones**:

| | Median (window 5) | Moving average (window 5) |
|---|---|---|
| Type | nonlinear (order statistic) | linear (convolution) |
| One outlier of size $A$ | removed completely | spread out: adds $A/5$ to 5 neighbouring samples |
| Straight (monotone) path | unchanged | unchanged at constant speed; slightly shifted when speed changes |
| Edge / sudden jump | kept sharp | turned into a ramp over 5 samples |
| Small random noise | reduced, less than MA | reduced: variance ÷ 5 (note 4) |
| Has a frequency response | no | yes |

That is why the project uses the **median** to find GPS spikes, and treats averaging-type smoothers (moving average, Savitzky–Golay) only as an optional variant for features (note 4).

### Worked example

```
x       = [0, 0, 0, 50, 0, 0, 0]
medfilt(x, 5) = [0, 0, 0, 0, 0, 0, 0]      # spike removed
moving avg 5  = [0, 10, 10, 10, 10, 10, 0] # spike smeared over 5 samples
```

Straight line: `medfilt([0,10,20,30,40,50], 5)` → unchanged in the interior (edges are zero-padded by `scipy.signal.medfilt`, so ignore the ends).

---

## 3. How this project uses it (not as a smoother, as a detector)

The median is used to **flag** fixes, not to replace positions. Deviation of a fix from its running median:

$$
e[n] = \operatorname{dist}\big(\mathbf{p}[n],\ \tilde{\mathbf{p}}[n]\big)
$$

A fix is flagged as a **median spike** if both hold:

$$
e[n] > 1\ \text{km} \quad\text{and}\quad e[n] > 3 \cdot \operatorname{dist}\big(\mathbf{p}[n-1], \mathbf{p}[n+1]\big)
$$

The **shape condition** is what makes it work: a spike is far from the median *and* its two neighbours are close to each other (the track jumps out and comes straight back). During a real flight turn, the neighbours are far apart too, so the ratio stays small. Without it, a plain "deviation > 500 m" rule flagged 3,921 fixes, mostly real flight turns (Day 3).

---

## 4. The complementary speed/excursion rule

A jump of 5 km in 5 min is 16.7 m/s: plausible for a flying stork, so a speed rule cannot catch it, but the median rule can. Conversely, **multi-fix excursions** (2–5 bad fixes in a row, Day 5) can defeat a window-5 median (property 2). Hence the excursion rule: a jump away > 30 m/s followed within 30 min by a jump back to < 1/3 of the jump distance flags all fixes in between.

| Error type | Median rule | Excursion rule |
|---|---|---|
| Single 5 km jump (16.7 m/s) | caught | missed |
| Single 20 km jump | caught | caught |
| 3 consecutive bad fixes | may miss | caught |

---

## 5. Why flag instead of delete?

Flags keep the decision **auditable and reversible**: `fix_clean` stores each rule's flag, so you can count, inspect and change thresholds without re-downloading. It also allows sensitivity analysis.

---

## Results in this project

106 median spikes and 19 excursion fixes out of 506,625 (most removals are poor accuracy, 2,742). Fastest remaining step: 28.4 m/s.

---

## Try it

```python
import numpy as np
from scipy.signal import medfilt
x = np.array([0,1,2,3,40,5,6,7,8,9.])
medfilt(x, 5)                 # 40 removed, line kept
y = np.array([0,1,2,40,41,5,6,7.])
medfilt(y, 5)                 # 2-sample run removed (k = 2)
z = np.array([0,1,2,40,41,42,6,7.])
medfilt(z, 5)                 # 3-sample run survives -> why excursion rule exists
```

---

## Interview questions

- Why a median and not a mean for outliers?
- How many consecutive outliers can a window-5 median remove? Why?
- Why the "3 × neighbour distance" condition?
- Why both a median rule and an excursion rule?
- What real behaviour could the median rule wrongly remove?

---

## Open checks

- Confirm the median is computed on lat/lon (degrees) but the deviation is measured in metres (haversine), not in degrees.
- Edge handling: `medfilt` zero-pads; confirm edge fixes of each segment are not falsely flagged.
