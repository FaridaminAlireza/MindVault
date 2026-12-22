---
type: topic
subject: Stork project theory
source: animal_tracking/docs/theory/2_median_filter_and_outliers.md
tags: [stork-project/theory, hub]
---
# Theory 02 - Median filter and outliers

Project: [[White stork GPS project]] · Original: `animal_tracking/docs/theory/2_median_filter_and_outliers.md` · Proofs: [[Theory 02a - Proofs for note 2]]

**2 · Median filter and outlier removal (`clean/`)**

## Sections

- [[GPS outliers - the problem]]
- [[Median filter]]
- [[Median filter as an outlier detector]]
- [[The complementary speed-excursion rule]]
- [[Flag outliers instead of deleting]]

## Results in this project

106 median spikes and 19 excursion fixes out of 506,625 (most removals are
poor accuracy, 2,742). Fastest remaining step: 28.4 m/s.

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

## Interview questions

- Why a median and not a mean for outliers?
- How many consecutive outliers can a window-5 median remove? Why?
- Why the "3 × neighbour distance" condition?
- Why both a median rule and an excursion rule?
- What real behaviour could the median rule wrongly remove?

## Open checks

- Confirm the median is computed on lat/lon (degrees) but the deviation is
  measured in metres (haversine), not in degrees.
- Edge handling: `medfilt` zero-pads; confirm edge fixes of each segment are
  not falsely flagged.

## Topics

[[Distance on a sphere]] · [[Median filter (topic)]] · [[Thresholds and outliers]]
