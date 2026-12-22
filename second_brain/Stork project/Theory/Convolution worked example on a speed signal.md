---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/3_convolution_and_lti.md
part_of: "[[Theory 03 - Convolution and LTI systems]]"
tags: [stork-project/theory, level/2-core]
---
# Convolution worked example on a speed signal

From [[Theory 03 - Convolution and LTI systems]] (section: 4. Worked example on a speed signal)

5-min speeds (m/s) around a short flight:

```
n    : 0     1     2     3     4     5     6
s[n] : 0.02  0.03  0.02  9.0   0.05  0.02  0.03
```

**Moving average, $h = \tfrac15(1,1,1,1,1)$**, at $n = 3$:

$$
y[3] = \tfrac15(0.03 + 0.02 + 9.0 + 0.05 + 0.02) = 1.82\ \text{m/s}
$$

and $y[1] = y[2] = y[4] = y[5] \approx 1.8$ as well: the 9 m/s flight becomes
five points of ~1.8 m/s. **The impulse response tells you this in advance:**
a spike of height 9 becomes $9 \cdot h = (1.8, 1.8, 1.8, 1.8, 1.8)$.

**Savitzky–Golay, $h = \tfrac1{35}(-3,12,17,12,-3)$**, the spike becomes
$9 \cdot h \approx (-0.77,\ 3.09,\ 4.37,\ 3.09,\ -0.77)$: still smeared (peak
4.4 instead of 9), plus **negative** speeds next to it, which are physically
impossible. That's one reason the project computes features on raw
positions and applies SG to **positions** (not to speeds) only as a
sensitivity variant.

**Median filter** (window 5) at $n=3$: median$\{0.03, 0.02, 9.0, 0.05, 0.02\} = 0.03$.
The flight **disappears**. It is not linear (no impulse response), so this
can't be predicted with $h$. Useful for GPS spikes in positions, harmful if
applied to real short flights in speed: which is why it's only used as a
**detector** on positions with the shape condition ([[Theory 02 - Median filter and outliers|note 2]]).

| Filter | Output at the spike | Behaviour |
|---|---|---|
| none | 9.0 | real flight kept |
| moving average | 1.82 (spread over 25 min) | flight smeared, looks like slow movement |
| Savitzky–Golay | 4.37, with negative side lobes | less smeared, artefacts |
| median | 0.03 | flight erased |

## Topics

[[Convolution]] · [[Median filter (topic)]] · [[Moving average]]
