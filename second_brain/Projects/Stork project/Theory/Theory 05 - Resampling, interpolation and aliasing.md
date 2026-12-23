---
type: theory
subject: Stork project theory
---
# Theory 05 - Resampling, interpolation and aliasing

Project: [[White stork GPS project]] · Proofs: [[Theory 05a - Proofs for note 5]]

**5 · Resampling, interpolation and aliasing (`clean/`, `experiments/`)**

This note covers the core of the research question: **how does the GPS sampling interval affect behaviour classification?**

---

## 1. Why resample at all

Filters (note 4), the FFT (note 6) and fixed thresholds "per 5 min" all assume **uniform sampling**. The raw data mixes 1 Hz bursts, 5-min fixes and 20-min winter fixes. Resampling onto one grid gives:

- comparable statistics across birds (Mira's 274k fixes → 78k grid points);
- a clean definition of downsampling: every $M$-th grid point.

---

## 2. Linear interpolation onto a clock-aligned grid

Grid times $\tau_j = $ hh:00, hh:05, … For a grid time between fixes $t_a \le \tau_j \le t_b$ (the "bracket"):

$$
\hat{\mathbf{p}}(\tau_j) = \mathbf{p}(t_a) + \frac{\tau_j - t_a}{t_b - t_a}\,\big(\mathbf{p}(t_b) - \mathbf{p}(t_a)\big)
$$

**Assumption:** straight, constant-speed movement between the two fixes.

- Fine when $t_b - t_a \le 5$ min (the next fix is the next grid point).
- Rougher across Ingo's 20-min winter gaps (`bracket_s` up to 1200 s): tortuous movement inside the gap is replaced by a straight chord.
- **Never across segment boundaries** (gap > 20 min + 60 s, every night): no extrapolation and no invented night movement.

### How the code does it (`clean.resample_segment`)

For each animal and each segment (a run of kept fixes without a gap > 21 min):

1. **Grid times.** From the first fix time rounded **up** to the next 5-min mark, to the last fix time rounded **down**: `pd.date_range(t0.ceil("5min"), t1.floor("5min"), freq="5min")`. So no grid point lies outside the fixes (no extrapolation).
2. **Times as numbers.** Fix times and grid times are converted to seconds.
3. **Interpolate latitude and longitude separately** with `np.interp(grid_s, fix_s, lat)` and the same for `lon`. `np.interp` finds, for each grid time, the two fixes around it ($t_a \le \tau \le t_b$) and applies the formula above to each coordinate:

   $$\hat\varphi(\tau) = \varphi_a + w\,(\varphi_b - \varphi_a), \qquad \hat\lambda(\tau) = \lambda_a + w\,(\lambda_b - \lambda_a), \qquad w = \frac{\tau - t_a}{t_b - t_a} \in [0, 1].$$

   The weight $w$ says how far along the interval the grid time lies: $w = 0$ gives fix $a$, $w = 1$ fix $b$.

4. **Record the bracket.** `bracket_s` $= t_b - t_a$, the length of the interval used (0 if a fix falls exactly on the grid time), so later steps can see how far each point was interpolated.

Interpolating degrees linearly is a straight line on a lat/lon map. Over a 5-min interval (at most a few km) this differs from the great-circle path by far less than the GPS error.

**Worked example** (Pius, 1 July 2014, the first grid point of the day; the values are in `../DATA_SAMPLES.md` Section 5):

| | time | latitude | longitude |
|---|---|---|---|
| fix $a$ | 02:00:23 | 47.929971 | 9.420101 |
| fix $b$ | 02:05:06 | 47.929964 | 9.420104 |
| grid time $\tau$ | 02:05:00 | ? | ? |

- $t_b - t_a = 283$ s (this is `bracket_s`); $\tau - t_a = 277$ s; $w = 277/283 = 0.979$.
- latitude: $47.929971 + 0.979 \times (47.929964 - 47.929971) = 47.929964$;
- longitude: $9.420101 + 0.979 \times (9.420104 - 9.420101) = 9.420104$.

The grid point lies 97.9 % of the way from fix $a$ to fix $b$, so it is almost at fix $b$, as expected 6 s before it. The first grid point is 02:05, not 02:00, because there is no fix before 02:00:23 to interpolate from.

In signal terms, linear interpolation = reconstruction with a **triangle kernel** (first-order hold). It is itself a mild low-pass filter.

**Thinning 1 Hz bursts:** taking the interpolated value at each 5-min mark from 1 Hz data is effectively **point sampling** of a much denser signal: no averaging, so no anti-aliasing (see Section 4).

---

## 3. Downsampling (decimation)

![[aliasing_sine.png]]

*Figure: Aliasing: a rhythm with a 50-min period sampled every 60 min (above the Nyquist limit of 2 samples per period) looks like a 300-min rhythm, because 1/50 − 1/60 = 1/300 per minute.*

With grid step $\Delta t = 5$ min, sampling every $M$-th point:

$$
\mathbf{p}_M[n] = \mathbf{p}[nM], \qquad \Delta t_M = M\,\Delta t,
\quad M \in \{1, 3, 6, 12\} \;\Rightarrow\; 5, 15, 30, 60\ \text{min}
$$

### Classical aliasing (Signals & Systems)

The spectrum of the decimated signal is

$$
X_M(e^{j\omega}) = \frac{1}{M}\sum_{r=0}^{M-1} X\!\left(e^{j(\omega - 2\pi r)/M}\right)
$$

Any content above the new Nyquist frequency $\pi/M$ **folds back** onto lower frequencies. A standard decimator first low-pass filters (anti-aliasing); **GPS downsampling does not** (a tag sampling every 60 min simply takes one fix), so the experiment deliberately reproduces the un-filtered case. New Nyquist periods: 10 min (5-min data) → 30, 60, 120 min.

---

## 4. Aliasing for behaviour: what actually goes wrong

Three distinct effects, all visible in the experiment.

### (a) Short bouts are missed

Suppose a bout lasts $D$ and fixes come every $\Delta$, with random phase.

- If $D < \Delta$: the probability that **any** fix falls inside the bout is $D/\Delta$. With travelling bouts of mean ~13 min (rules) and $\Delta = 60$ min, roughly $13/60 \approx 22\%$ of bouts get even one fix.
- If bout lengths are geometric (Markov chain, note 8) with $P(\text{stay}) = q$ per 5 min, mean bout $= 1/(1-q)$ steps. Rules: $q_T = 0.618 \Rightarrow 2.6$ steps ≈ 13 min.

### (b) Steps mix states (the displacement integrates behaviour)

A coarse step is the **vector sum** of the fine steps it spans:

$$
\mathbf{D}_M[n] = \sum_{i=0}^{M-1} \big(\mathbf{p}[nM+i+1] - \mathbf{p}[nM+i]\big)
$$

A 60-min step that contains 10 min of flight and 50 min of foraging is one number: it cannot be labelled "travelling" *and* "foraging".

### (c) Path shortening (chord vs. arc)

The coarse step length is a chord: $\lVert\mathbf{D}_M\rVert \le \sum \lVert\Delta\mathbf{p}\rVert$ (triangle inequality). How much is lost depends on tortuosity:

- **Directed travel** (small turns): displacement grows ~linearly with $M$, little is lost.
- **Tortuous foraging / random walk:** for uncorrelated directions, $\mathbb{E}\lVert\mathbf{D}_M\rVert^2 = \sum \mathbb{E}\,d_i^2$, so the displacement grows only like $\sqrt{M}$. For a **correlated random walk** with mean cosine of turning angle $c = \mathbb{E}[\cos\phi_{\text{turn}}]$ (von Mises: $c = I_1(\kappa)/I_0(\kappa)$), the mean squared displacement after $M$ steps of constant length $d$ is (Kareiva & Shigesada 1983, simplified)

  $$
  \mathbb{E}\lVert\mathbf{D}_M\rVert^2 = M d^2\left[\frac{1+c}{1-c} - \frac{2c\,(1-c^{M})}{M(1-c)^2}\right]
  $$

  (between $M d^2$ for $c=0$ and $M^2 d^2$ for $c \to 1$).

- **Resting** (pure GPS noise): displacement does **not grow** with $M$ at all, it stays ~noise size.

### Consequence for thresholds (important)

A threshold in "metres per interval" does **not** scale linearly with the interval. "Resting < 15 m per 5 min" is not "< 45 m per 15 min": resting stays ~noise, foraging grows ~$\sqrt{M}$ to ~$M$ depending on tortuosity, travel ~$M$. Options in an experiment:

1. keep the 5-min thresholds in **speed** units (m/s) — simple but biased, since tortuous movement looks slower at coarse sampling;
2. **re-fit** the classifier (e.g. GMM) at each sampling rate — fair to each rate, but the class definitions drift;
3. report both. Whichever is chosen, state it explicitly.

---

## 5. Why the ABM makes this measurable

Real data has no ground-truth labels, so on real tracks you can only measure **label stability** (agreement between 5-min and coarser labels, change of time budget). In the ABM the true state of every 5-min step is known, so you can measure **accuracy**: for each coarse step, compare the predicted label with the true majority state (or the state at the step's start) over the $M$ fine steps it spans. State which convention is used.

---

## 6. Prediction before you look at results

With mean bouts of ~13–15 min:

- 15 min: travelling still mostly visible, but boundary steps mix states.
- 30 min: many travelling bouts fall within one step; travel share drops or merges into foraging; foraging/resting boundary shifts.
- 60 min: most short flights invisible; time budget biased towards the longest-lasting state (resting) and towards "intermediate" labels. Write your prediction down, then compare with `experiments/` output.

---

## Try it

```python
import numpy as np
rng = np.random.default_rng(0)
# correlated random walk, 600 steps of 30 m, von Mises kappa = 1
k = 1.0; d = 30
turn = rng.vonmises(0, k, 600); head = np.cumsum(turn)
xy = np.c_[np.cumsum(d*np.cos(head)), np.cumsum(d*np.sin(head))]
for M in (1, 3, 6, 12):
    sub = xy[::M]
    print(M, np.linalg.norm(np.diff(sub, axis=0), axis=1).mean() / M)
# metres per 5-min-equivalent: shrinks with M -> apparent speed drops
```

---

## Interview questions

- What does linear interpolation assume, and where is it wrong?
- Why not interpolate across nights?
- What is aliasing, and why is GPS downsampling "aliasing without an anti-aliasing filter"?
- If a travelling bout lasts 13 min, what fraction of bouts does 60-min sampling detect?
- Why can't you scale the 15 m threshold by 3 for 15-min data?
- How does the ABM turn "label stability" into "accuracy"?

---

## Open checks: how the project answered them (Days 8–9)

- **Thresholds at coarser rates:** both options were tested. `rules_speed` keeps the 5-min thresholds as **speeds**; `rules_fixed` keeps them as **metres per step** unchanged; `gmm` is **refitted** at each interval.
- **Truth of a coarse step (ABM):** the **dominant** true state over the fine steps it spans (ties → the more active state); time-budget error is reported as a convention-free check (note 9).
- **Segments:** downsampling happens within each daily segment.
- **Phases:** **all** $M$ offsets are used, averaged within each agent.

**Result vs the Section 6 prediction.** Travelling is lost first (mean bout ~15 min), resting survives best. The bias direction depends on the method, exactly as Section 4 predicts: speed thresholds **under**-count travel (path shortening makes coarse movement look slow), while unadapted metre thresholds and the refitted GMM **over**-count it (coarse steps are long because more time passed). Real storks show the same directions, at about half the size, because real travel bouts have a heavy tail (note 8).

## See also (other sources)

- [[Spatial vs frequency-domain filtering]]
