---
type: theory
subject: Stork project theory
---
# Theory 12 - Social interaction and proximity

Project: [[White stork GPS project]] · Proofs: [[Theory 12a - Proofs for note 12]]

**12 · Social interaction from tracking data: proximity, synchrony, leadership**

Can we measure how close storks are, how that changes, and whether they **interact** (move together, follow each other), from GPS data? Theory, prior work, advantages for this project, and a feasibility plan.

---

## 1. What this dataset allows

- **Only nestlings were tagged** (June 2014 / 2015), so parent–offspring interactions can't be studied here. **Siblings** (same nest) and **cohort peers** (same year, same region) can.
- Candidate overlaps: Pius, Mira, Ingo (2014; Mira and Ingo tagged the same day) plus the other 2014 birds during their (often short) lives: Erich, Lorenz, Luca, Manuela, Alessia, Isolde, Jannika.
- Advantage of this pipeline: the **clock-aligned 5-min grid** gives every bird a position at the same instants, so **simultaneous pairs of fixes** come for free.

---

## 2. Static vs dynamic interaction

- **Static interaction:** overlap of the *areas* two animals use (home-range overlap), ignoring time. Two storks using the same fields on different days overlap statically.
- **Dynamic interaction:** dependence of their *movements in time*: being in the same place at the same time, moving together, following. This is the "interaction" we want.

---

## 3. Measures (for a pair, or "dyad", a and b)

### 3.1 Distance time series

$$
D_{ab}(t) = \operatorname{haversine}\big(\mathbf p_a(t), \mathbf p_b(t)\big)
$$

for every grid time $t$ where both have a position. Plot it over the year: together in the nest area → separating → (maybe) migrating together → winter.

### 3.2 Proximity index

Share of simultaneous fixes within a contact distance $\delta$:

$$
\text{Prox}_{ab}(\delta) = \frac{1}{n}\sum_{t} \mathbb 1\big(D_{ab}(t) < \delta\big)
$$

Choose $\delta$ by biology and noise: < ~20 m is within GPS error (two fixes each ± 5–8 m); 100 m ≈ same field; 1 km ≈ same area / same thermal.

### 3.3 Coefficient of sociality (Kenward et al.)

Compares observed simultaneous distances with distances between **all** fix pairs (what you'd expect if timing didn't matter):

$$
C_s = \frac{D_E - D_O}{D_E + D_O}, \qquad
D_O = \overline{D_{ab}(t)}, \quad D_E = \overline{\lVert\mathbf p_a(t) - \mathbf p_b(t')\rVert}_{\text{all } t, t'}
$$

$C_s > 0$: closer than expected (attraction); $< 0$: avoidance; ≈ 0: independent.

### 3.4 Dynamic interaction index DI (Long & Nelson 2013)

Uses simultaneous **steps** (segments), not just positions. With step vectors of length $d_a, d_b$ and directions $\beta_a, \beta_b$:

$$
\text{DI}_\theta(t) = \cos\big(\beta_a(t) - \beta_b(t)\big), \qquad
\text{DI}_d(t) = 1 - \frac{\lvert d_a(t) - d_b(t)\rvert}{d_a(t) + d_b(t)}
$$

$$
\text{DI} = \frac1n\sum_t \text{DI}_\theta(t)\,\text{DI}_d(t) \in [-1, 1]
$$

Near 1: moving in the same direction at the same speed (cohesive movement). Only meaningful when both steps are above GPS noise (use the 50 m rule from note 1 for directions).

### 3.5 Leader–follower: time-lagged directional correlation

Signal processing applied to two birds (Nagy et al. 2010 used it for pigeon flocks; Flack et al. 2018 for storks). With unit velocity vectors $\hat{\mathbf v}_a(t)$:

$$
C_{ab}(\tau) = \big\langle \hat{\mathbf v}_a(t)\cdot\hat{\mathbf v}_b(t+\tau) \big\rangle_t, \qquad
\tau^*_{ab} = \arg\max_\tau C_{ab}(\tau)
$$

This is a **cross-correlation** (note 3's convolution with a flipped signal). $\tau^* > 0$: b copies a's direction $\tau$ later, so **a leads**. **Caveat:** at 5-min sampling, lags are multiples of 5 min. Leadership in flocks happens at seconds (Flack et al. used 1 Hz data). At 5 min this can only capture "who **departs** first" (e.g. at migration onset), not flight leadership.

### 3.6 Behavioural synchrony

Using the classified states $z_a(t), z_b(t)$ (notes 7, 9):

$$
S_{ab} = \frac{P(z_a = T,\ z_b = T)}{P(z_a = T)\,P(z_b = T)}
$$

$S > 1$: they travel at the same time more often than chance. Add a distance condition (both travelling **and** within 1 km) for "flying together".

### 3.7 Social network

Birds = nodes, edge weight = $\text{Prox}_{ab}$ or $C_s$. Node **strength** (sum of weights) = how social a bird is. With ≤ 10 birds this is descriptive, but it reuses graph analysis (your thesis on network comparison) directly: compare the summer network with the migration network.

---

## 4. Proximity is not interaction: null models

Two storks can be close because they like the same fields (static overlap), not because they respond to each other. Test against a **null** that keeps each bird's own space use but breaks their timing:

- **Time-shift null:** pair a's track with b's track shifted by $k$ whole days ($k = \pm1, \pm2, \dots$), keeping time of day. Same places, same daily rhythm, no simultaneity.
- p-value as in note 6: $p = \frac{1 + \#\{\text{null} \ge \text{obs}\}}{1 + n_{\text{null}}}$.

This mirrors the within-day rotation null used for the daily cycle. Caveat: during migration, places change daily, so shifted pairs are often far apart for trivial reasons. Use short shifts (±1–3 days) or analyse migration separately.

---

## 5. Detecting siblings from the data

1. **Movebank deployment records:** tagging position and date (attributes like deploy-on location / comments / ring ids). Same nest + same date → siblings.
2. **From the tracks:** the first weeks after tagging are ~100 % resting (in the nest; Day 10 timeline). If two birds' median nest-period positions are within ~20 m, they shared a nest. A data-driven test, worth reporting alongside the metadata.

---

## 6. Interaction measures also suffer from the sampling interval

Long et al. (2014) simulated correlated random walks with and without interaction at different sampling resolutions and showed that dynamic interaction indices differ in how well they detect interaction as resolution changes. Brief contacts (a 10-min joint flight) **alias** exactly like brief travel bouts (note 5): at 60 min most vanish. Your pipeline's downsampling machinery can measure this directly for storks.

---

## 7. Prior work (has this been done?)

**Yes, extensively, by the same research group whose data you use** (MPI of Animal Behavior, Fiedler / Flack / Wikelski):

- **Flack, Nagy, Fiedler, Couzin & Wikelski (2018), *Science* 360:911–914.** High-resolution GPS + accelerometers on a flock of 27 juvenile white storks migrating together: leaders find thermals and flap less, followers flap more and migrate shorter distances. Leader–follower analysis at 1 Hz.
- **Brønnvik et al. (2024)**, MPI press release "Storks fly with a little help from their friends": 158 storks from southern Germany, hourly GPS over their lifetimes; storks choose routes used by many other storks, and juveniles more than adults: first evidence of a social preference during migration.
- **Flack group, *Proc. R. Soc. B* (2023), doi:10.1098/rspb.2023.1268:** experimentally delayed juvenile migration; storks balance time, energy **and the availability of social information** when timing migration.
- **Synchronisation and coordination in thermalling flocks** of migrating white storks, Germany → Spain, high-resolution GPS (MPI group).
- **Rogerson (2020), PhD thesis, University of East Anglia:** GPS tracking of **parents, offspring and siblings** of white storks in Portugal (2016–2018): juvenile social interactions, migration and landfill use. The closest prior work to a "family" analysis.
- **Methods:** Long, Nelson et al. (2014), *J. Anim. Ecol.*: critical comparison of eight dynamic interaction indices, including sampling resolution; R package **wildlifeDI** (Long) implements them.

**What is *not* clearly covered (possible contribution, to verify with a literature search before claiming novelty):**

1. **Sibling vs non-sibling** proximity and synchrony in the German natal area before the first migration, at 5-min resolution;
2. **How sampling interval biases interaction measures** for storks, with **known truth** from an ABM with social attraction (note 11), plus real data;
3. Using real proximity patterns to **calibrate/validate the ABM's social attraction parameter α** (pattern-oriented modelling, note 8). Be modest: with ≤ 10 overlapping birds this is an **exploratory** analysis.

---

## 8. Advantages for this project and for you

| Advantage | Why |
|---|---|
| **Validates the ABM extension** | real proximity / synchrony become target patterns for α (note 11) |
| **Extends the research question naturally** | "how does sampling interval affect *interaction* estimates?" reuses the whole downsampling framework |
| **Reuses your strengths** | cross-correlation (signal processing), networks (thesis), null models (already used), PostGIS |
| **Direct relevance to target employers** | the MPI Animal Behavior **Collective Migration** group works exactly on social information in white storks; speaking their language is a strong signal |
| **Interpretable story** | "siblings together in the nest area, then apart (or not) at migration" is easy to show in one figure |

---

## 9. Limitations to state up front

- Few birds, short overlaps (most 2014 birds died within weeks/months).
- 5-min fixes: no flock-scale leadership (seconds); only co-location, co-departure and synchrony.
- Proximity ≠ interaction without a null model; shared preference for fields/roosts is a confound.
- Untagged storks (most of the flock) are invisible: two tagged birds may both follow the same untagged group.

---

## 10. Feasibility check (hours, before building anything)

1. Fetch deployment/individual metadata for all 18 storks (tagging location/date, ring ids, comments).
2. Nest-period positions → sibling candidates.
3. **Temporal overlap table:** which pairs have simultaneous fixes, for how long (wildlifeDI's `checkTO` does this in R).
4. **Spatial overlap:** for overlapping pairs, distribution of $D_{ab}(t)$ and number of days with any fix < 1 km.
5. Decide: if ≥ 2–3 pairs overlap for weeks with frequent proximity → build the analysis (Prox, $C_s$, DI, synchrony, time-shift null, network, sampling-interval effect). If not → report "insufficient overlap" in one paragraph and stop.

---

## Try it

```python
import numpy as np
rng = np.random.default_rng(0)
# two correlated walkers: b follows a with lag 2 steps and noise
T = 2000; head = np.cumsum(rng.vonmises(0, 2, T))
va = np.c_[np.cos(head), np.sin(head)]
vb = np.roll(va, 2, axis=0) + 0.3*rng.standard_normal((T, 2))
vb /= np.linalg.norm(vb, axis=1, keepdims=True)
lags = range(-6, 7)
C = [np.mean((va * np.roll(vb, -k, axis=0)).sum(1)) for k in lags]
list(lags)[int(np.argmax(C))]        # 2 -> a leads by 2 steps
```

---

## Interview questions

- Static vs dynamic interaction?
- Why is proximity not proof of interaction? What null model would you use?
- How does DI work? What do its two components measure?
- How do you find who leads, and why can't you do it at 5-min resolution?
- How would you detect siblings without metadata?
- What has the MPI group already shown about social behaviour in storks, and what could your analysis add?
- How does the sampling interval affect interaction estimates?

---

## References

- Flack A, Nagy M, Fiedler W, Couzin ID, Wikelski M (2018) From local collective behavior to global migratory patterns in white storks. *Science* 360:911–914. doi:10.1126/science.aap7781
- Brønnvik H et al. (2024) social route preference in white storks (see MPI press release "Storks fly with a little help from their friends").
- Flack group (2023) *Proc. R. Soc. B*, doi:10.1098/rspb.2023.1268 (delayed migration and social information).
- Rogerson K (2020) *Storks on the move*. PhD thesis, University of East Anglia.
- Long JA, Nelson TA, Webb SL, Gee KL (2014) A critical examination of indices of dynamic interaction for wildlife telemetry studies. *J. Anim. Ecol.* 83(5).
- Long JA, Nelson TA (2013) Measuring dynamic interaction in movement data. *Transactions in GIS*.
- Kenward RE et al.: coefficient of sociality $C_s$ (original reference listed in the `wildlifeDI` documentation).
- Nagy M, Ákos Z, Biro D, Vicsek T (2010) Hierarchical group dynamics in pigeon flocks. *Nature* 464:890–893.
- R package `wildlifeDI` (Long), CRAN.
