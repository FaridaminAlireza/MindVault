---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/10_movement_ecology_context.md
part_of: "[[Theory 10 - Movement ecology context]]"
tags: [stork-project/theory, level/1-foundation]
---
# Accelerometer (ACC) data - the skipped sensor

From [[Theory 10 - Movement ecology context]] (section: 4. Accelerometer (ACC) data: the skipped sensor)

The tags also record **tri-axial acceleration** in short bursts. Signal
processing per burst (axis $i \in \{x,y,z\}$):
- **Static component** (gravity, body posture): low-pass, e.g. running mean
  $\bar a_i[n]$ over ~1–2 s.
- **Dynamic component** (movement): $a_i[n] - \bar a_i[n]$ (a high-pass filter
  = signal minus its low-pass version).
- **ODBA** $= \sum_i \lvert a_i - \bar a_i \rvert$, **VeDBA** $= \sqrt{\sum_i (a_i - \bar a_i)^2}$:
  proxies for movement intensity and energy expenditure.
- **Spectral features:** dominant frequency and power (FFT of the burst):
  flapping has a clear wingbeat frequency; walking a step frequency.
**Why it matters for storks:** they mostly **soar**, which has *low* ODBA
despite high GPS speed, while flapping has high ODBA. GPS + ACC can separate
**soaring vs flapping flight** and confirm "resting" vs "standing but
feeding", which GPS alone can't. It is also independent of the GPS interval,
so it is the natural tool to **validate** behaviour labels on real data. Good
extension to propose.

## Topics

[[Frequency-domain filtering]]
