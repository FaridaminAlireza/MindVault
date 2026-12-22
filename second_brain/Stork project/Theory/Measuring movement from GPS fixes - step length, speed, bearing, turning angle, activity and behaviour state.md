---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/1_signals_and_variables.md
part_of: "[[Theory 01 - Signals and variables]]"
tags: [stork-project/theory, level/1-foundation]
---
# Measuring movement from GPS fixes - step length, speed, bearing, turning angle, activity and behaviour state

From [[Theory 01 - Signals and variables]] (section: 2. Measuring movement from GPS fixes: step length, speed, bearing, turning angle, activity and behaviour state)

*The mathematical tools that turn each pair of consecutive positions into one
value per 5-min step: the signals that every later note analyses.*

After resampling to the grid, the pipeline derives scalar signals. In code,
`step_m[t]` is the step from point $t$ to $t+1$.

---

### 2.1 Step length $d[n]$

Great-circle distance (haversine), with Earth radius $R$:

$$
d[n] = 2R \arcsin\sqrt{\sin^2\!\frac{\Delta\varphi_{\text{lat}}}{2} + \cos\varphi_{\text{lat},n} \cos\varphi_{\text{lat},n+1}\sin^2\!\frac{\Delta\lambda_{\text{long}}}{2}}
$$

**Why haversine** (proof and full comparison in [[Theory 01a - Proofs for note 1|1a Section 1]]): latitude and
longitude are angles, not flat x, y. At 47.9° N one degree of longitude is
only 74.5 km against 111.2 km for latitude, so treating degrees as a flat grid
makes a step of 0.0005° N, 0.0010° E come out as 124 m instead of the true
93 m (34 % too long). The textbook arccos formula is exact on paper but
rounds very short steps to 0 in a computer (a 0.1 m step gives 0 m even in
double precision), which matters for 1 Hz bursts and still birds. Haversine
is exact on a sphere and stable from centimetres to thousands of kilometres.

---

### 2.2 Speed $s[n]$

$s[n] = d[n] / \Delta t$, with $\Delta t = 300$ s on the grid.

---

### 2.3 Bearing $\beta[n]$

Compass direction of the step, clockwise from north:

$$
\beta[n] = \operatorname{atan2}\big(\sin\Delta\lambda_{\text{long}}\cos\varphi_{\text{lat},n+1},\;
\cos\varphi_{\text{lat},n}\sin\varphi_{\text{lat},n+1} - \sin\varphi_{\text{lat},n}\cos\varphi_{\text{lat},n+1}\cos\Delta\lambda_{\text{long}}\big)
$$

---

### 2.4 Turning angle $\phi_{\text{turn}}[n]$

Change of direction at point $n$, wrapped to $(-\pi,\pi]$;
**positive = left** in this project. Because compass bearings increase
clockwise, a left turn *decreases* the bearing:

$$
\phi_{\text{turn}}[n] = \operatorname{wrap}\big(\beta[n-1] - \beta[n]\big), \qquad
\operatorname{wrap}(x) = \operatorname{atan2}(\sin x, \cos x)
$$

The turning angle is set to **undefined (NaN) unless both adjacent steps are
≥ 50 m**: below that, GPS jitter dominates the direction (Day 5 finding:
reversal excess at 15–50 m steps).

![[fig1_step_bearing_turn.png|559]]

*Figure 1-3. An illustrative track of four fixes (not real data). Left: step
lengths $d[n]$ and bearings $\beta[n]$, measured clockwise from north. Right:
turning angles $\phi_{\text{turn}}[n] = \operatorname{wrap}(\beta[n-1]-\beta[n])$:
negative at $p[1]$ (right turn, −44.5°), positive at $p[2]$ (left turn, +73.1°).*

---

### 2.5 Activity indicator $a[n]$ and fraction of time moving

Used for the daily cycle:

$$
a[n] = \mathbb{1}\big(d[n] \ge 15\ \text{m}\big) \in \{0, 1\}
$$

averaged in 30-min bins to give a fraction of time moving.

**What "averaged in 30-min bins" means.** A single $a[n]$ is only 0 or 1, so
on its own it flickers and is hard to read. Instead the day is cut into
half-hour blocks (**bins**: 02:00–02:30, 02:30–03:00, …). Each bin holds
6 five-minute steps. The average of $a[n]$ over those 6 steps is the
**fraction of time moving** in that half hour:

$$
A[k] = \frac{1}{6}\sum_{n \in \text{bin } k} a[n] 
$$
$$
A[k] \in \{0, \tfrac16, \tfrac26, \dots, 1\}
$$

Example: in one half hour the six steps are 40 m, 55 m, 9 m, 120 m, 30 m, 70 m.
Five are ≥ 15 m, so $a = 1, 1, 0, 1, 1, 1$ and
$A = 5/6 \approx 0.83$: the bird was moving about 83 % of that half hour
(25 of 30 minutes). A bin where the bird rested throughout gives $A = 0$;
one spent walking or flying throughout gives $A = 1$.

Why do this: averaging turns a jumpy 0/1 signal into a smooth number between
0 and 1 (a moving average, see [[Theory 04 - Smoothing filters|note 4]]); it can be compared across days and
birds; and averaging $A[k]$ over many days at the same clock time gives the
**daily activity cycle** ([[Theory 06 - Spectral analysis|note 6]]: active plateau of 40–55 % from about
06:00 to 17:00 solar time). The bottom panel of Figure 1-4 shows $A[k]$ for
one day.

**What the 15 m activity threshold is.** It is the cut-off that splits each
5-min step into *moving* ($d[n] \ge 15$ m, $a[n]=1$) or *still* ($d[n] < 15$ m,
$a[n]=0$). It is chosen from the GPS noise: a bird that does not move still
shows a "step" of about 3 m, because each fix is a few metres off. That noise
step follows a Rayleigh distribution with scale ~3 m, so 15 m is about 5 × the
noise scale and a still bird almost never crosses it (proof in [[Theory 01a - Proofs for note 1|1a Section 5]]).
Any step of 15 m or more is therefore real movement. The same 15 m value is the
resting/foraging boundary of the threshold rules in [[Theory 07 - Statistical classification|note 7]] (see also
`../STORK_BEHAVIOURS.md`). It only says *whether* the bird moved, not *what* it
was doing: slow foraging with pauses can stay below 15 m.

---

### 2.6 Behaviour state $z[n]$

Output of classification: $z[n] \in \{R, F, T\}$
(resting, foraging, travelling). In the ABM, $z[n]$ is *known*; in real data it
is *estimated*.

![[fig1_activity_and_state.png|597]]

*Figure 1-4. One synthetic day of a **single bird** on the 5-min grid
(02:00–20:00 UTC; simulated, not real data). The x axis of both panels is
**time of day** (hours, UTC). **Top:** each dot is one 5-min step, its height
the distance moved (log scale) and its colour the behaviour state $z[n]$
(known here, as in the ABM; on real data it is estimated). Dots above the
dashed 15 m threshold count as moving ($a[n]=1$), dots below as still
($a[n]=0$); resting steps (~3 m) are GPS noise. **Bottom:** the activity
summary: for each half hour, the share of its 6 steps that are moving
(the average of $a[n]$); grey stubs mark half hours with 0 % moving. Resting
gives 0 %, foraging and travelling mostly 100 %; a few foraging steps fall
below 15 m, so "still" is not exactly the same as "resting".*

**Why are some foraging (blue) dots below 15 m?** In this figure the colour is
the bird's *true* behaviour (known because the day is simulated), not a label
computed from the threshold. A foraging stork walks, stops to watch for prey,
pecks, swallows, and often turns back. If it pauses for most of a 5-min step,
or walks out and back, its **net** displacement from one fix to the next can be
under 15 m even though it was foraging the whole time. The simulation copies
this: foraging steps are drawn from a wide distribution (median 60 m), whose
lower tail reaches below 15 m. So $a[n]=0$ means "the bird ended up less than
15 m from where it was 5 min ago", not "the bird was resting". On real data, a
threshold rule would label such steps *resting*: one of the known mismatches
between labels and true behaviour (`../STORK_BEHAVIOURS.md` Section 6).

## Topics

[[Agent-based models]] · [[Angles and bearings]] · [[Behaviour classification]] · [[Distance on a sphere]] · [[GPS noise]]
