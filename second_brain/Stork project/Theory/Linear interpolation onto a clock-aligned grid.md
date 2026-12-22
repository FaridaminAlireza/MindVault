---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/5_resampling_and_aliasing.md
part_of: "[[Theory 05 - Resampling, interpolation and aliasing]]"
tags: [stork-project/theory, level/2-core]
---
# Linear interpolation onto a clock-aligned grid

From [[Theory 05 - Resampling, interpolation and aliasing]] (section: 2. Linear interpolation onto a clock-aligned grid)

Grid times $\tau_j = $ hh:00, hh:05, … For a grid time between fixes
$t_a \le \tau_j \le t_b$ (the "bracket"):

$$
\hat{\mathbf{p}}(\tau_j) = \mathbf{p}(t_a) + \frac{\tau_j - t_a}{t_b - t_a}\,\big(\mathbf{p}(t_b) - \mathbf{p}(t_a)\big)
$$

**Assumption:** straight, constant-speed movement between the two fixes.
- Fine when $t_b - t_a \le 5$ min (the next fix is the next grid point).
- Rougher across Ingo's 20-min winter gaps (`bracket_s` up to 1200 s):
  tortuous movement inside the gap is replaced by a straight chord.
- **Never across segment boundaries** (gap > 20 min + 60 s, every night): no
  extrapolation and no invented night movement.

### How the code does it (`clean.resample_segment`)

For each animal and each segment (a run of kept fixes without a gap > 21 min):

1. **Grid times.** From the first fix time rounded **up** to the next 5-min
   mark, to the last fix time rounded **down**: `pd.date_range(t0.ceil("5min"),
   t1.floor("5min"), freq="5min")`. So no grid point lies outside the fixes
   (no extrapolation).
2. **Times as numbers.** Fix times and grid times are converted to seconds.
3. **Interpolate latitude and longitude separately** with `np.interp(grid_s,
   fix_s, lat)` and the same for `lon`. `np.interp` finds, for each grid time,
   the two fixes around it ($t_a \le \tau \le t_b$) and applies the formula above to
   each coordinate:
   $$\hat\varphi(\tau) = \varphi_a + w\,(\varphi_b - \varphi_a), \qquad \hat\lambda(\tau) = \lambda_a + w\,(\lambda_b - \lambda_a), \qquad w = \frac{\tau - t_a}{t_b - t_a} \in [0, 1].$$
   The weight $w$ says how far along the interval the grid time lies: $w = 0$
   gives fix $a$, $w = 1$ fix $b$.
4. **Record the bracket.** `bracket_s` $= t_b - t_a$, the length of the interval
   used (0 if a fix falls exactly on the grid time), so later steps can see
   how far each point was interpolated.

Interpolating degrees linearly is a straight line on a lat/lon map. Over a
5-min interval (at most a few km) this differs from the great-circle path by
far less than the GPS error.

**Worked example** (Pius, 1 July 2014, the first grid point of the day; the
values are in `../DATA_SAMPLES.md` Section 5):

| | time | latitude | longitude |
|---|---|---|---|
| fix $a$ | 02:00:23 | 47.929971 | 9.420101 |
| fix $b$ | 02:05:06 | 47.929964 | 9.420104 |
| grid time $\tau$ | 02:05:00 | ? | ? |

- $t_b - t_a = 283$ s (this is `bracket_s`); $\tau - t_a = 277$ s; $w = 277/283 = 0.979$.
- latitude: $47.929971 + 0.979 \times (47.929964 - 47.929971) = 47.929964$;
- longitude: $9.420101 + 0.979 \times (9.420104 - 9.420101) = 9.420104$.

The grid point lies 97.9 % of the way from fix $a$ to fix $b$, so it is almost
at fix $b$, as expected 6 s before it. The first grid point is 02:05, not
02:00, because there is no fix before 02:00:23 to interpolate from.

In signal terms, linear interpolation = reconstruction with a **triangle
kernel** (first-order hold). It is itself a mild low-pass filter.

**Thinning 1 Hz bursts:** taking the interpolated value at each 5-min mark
from 1 Hz data is effectively **point sampling** of a much denser signal: no
averaging, so no anti-aliasing (see Section 4).

## Topics

[[Interpolation]] · [[Sampling and aliasing]]
