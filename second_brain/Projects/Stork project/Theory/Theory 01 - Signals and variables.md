---
type: theory
subject: Stork project theory
---
# Theory 01 - Signals and variables

Project: [[White stork GPS project]] · Proofs: [[Theory 01a - Proofs for note 1]]

**1 · What is the signal?**

## 1. The raw signal: positions over time

A GPS tag produces a sequence of **fixes** $(t_n, \varphi_{\text{lat},n}, \lambda_{\text{long},n})$: time, latitude, longitude. As a signal:

$$
\mathbf{p}[n] = (\varphi_{\text{lat}}[n], \lambda_{\text{long}}[n]), \qquad n = 0, 1, \dots, N-1
$$

**Units: radians.** Inside every formula in these notes, $\varphi_{\text{lat}}$ and $\lambda_{\text{long}}$ are in **radians**. Movebank stores degrees, so convert before using them: $\text{rad} = \text{deg}\cdot\pi/180$ (e.g. 47.9° N → 0.836 rad, 9.6° E → 0.168 rad). Latitude is the angle at Earth's centre north of the equator; longitude is the angle east of the Greenwich meridian.

![[fig1_lat_long_radians.png]]

*Figure 1-1. Latitude (left, side view) and longitude (right, view from above the North Pole) as angles, with an example point near the study area.*

The distance and bearing formulas below are derived by turning each fix into a 3D point on a sphere of radius $R$ (Earth's radius, ≈ 6371 km): $\mathbf p = R\,(\cos\varphi_{\text{lat}}\cos\lambda_{\text{long}},\ \cos\varphi_{\text{lat}}\sin\lambda_{\text{long}},\ \sin\varphi_{\text{lat}}) = R\,\mathbf u$.

Drop the point straight down to the equator plane: its height is $R\sin\varphi_{\text{lat}}$, its distance from the axis $R\cos\varphi_{\text{lat}}$, and that distance is split into $x$ and $y$ by the longitude (step by step in 1a Section 0). $\mathbf u$ is the unit vector (length 1) pointing the same way as P.

![[fig1a_latlong_to_xyz.png]]

*Figure 1-2. From latitude and longitude to x, y, z on a sphere of radius R (illustrative point 45° N, 60° E, so the angles are visible; with R = 6371 km, p = (2252, 3901, 4505) km).*

The fixes data $(t_n, \varphi_{\text{lat},n}, \lambda_{\text{long},n})$ is treated as **discrete-time, vector-valued** signal. Ideally the sampling is uniform, $t_n = t_0 + n\,\Delta t$, but in practice it is **irregular**:

In this study the sampling is mostly every 5 min, between 02:00 and 20:00 UTC, with denser 1 Hz bursts, a sparser 20-min winter schedule for Ingo, missed fixes and GPS noise. The full table of these irregularities (with sources), what 5 min, 20 min and 1 Hz mean, and charts of where data are present or missing, are in `../DATA_AVAILABILITY.md`.

So the raw data is a **non-uniformly sampled signal with gaps**. Most classical tools (convolution filters, FFT) assume uniform sampling; that is why the pipeline first builds a regular 5-min grid (note 5).

---

## 2. Measuring movement from GPS fixes: step length, speed, bearing, turning angle, activity and behaviour state

*The mathematical tools that turn each pair of consecutive positions into one value per 5-min step: the signals that every later note analyses.*

After resampling to the grid, the pipeline derives scalar signals. In code, `step_m[t]` is the step from point $t$ to $t+1$.

---

### 2.1 Step length $d[n]$

Great-circle distance (haversine), with Earth radius $R$:

$$
d[n] = 2R \arcsin\sqrt{\sin^2\!\frac{\Delta\varphi_{\text{lat}}}{2} + \cos\varphi_{\text{lat},n} \cos\varphi_{\text{lat},n+1}\sin^2\!\frac{\Delta\lambda_{\text{long}}}{2}}
$$

**Why haversine** (proof and full comparison in 1a Section 1): latitude and longitude are angles, not flat x, y. At 47.9° N one degree of longitude is only 74.5 km against 111.2 km for latitude, so treating degrees as a flat grid makes a step of 0.0005° N, 0.0010° E come out as 124 m instead of the true 93 m (34 % too long). The textbook arccos formula is exact on paper but rounds very short steps to 0 in a computer (a 0.1 m step gives 0 m even in double precision), which matters for 1 Hz bursts and still birds. Haversine is exact on a sphere and stable from centimetres to thousands of kilometres.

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

Change of direction at point $n$, wrapped to $(-\pi,\pi]$; **positive = left** in this project. Because compass bearings increase clockwise, a left turn *decreases* the bearing:

$$
\phi_{\text{turn}}[n] = \operatorname{wrap}\big(\beta[n-1] - \beta[n]\big), \qquad
\operatorname{wrap}(x) = \operatorname{atan2}(\sin x, \cos x)
$$

The turning angle is set to **undefined (NaN) unless both adjacent steps are ≥ 50 m**: below that, GPS jitter dominates the direction (Day 5 finding: reversal excess at 15–50 m steps).

![[fig1_step_bearing_turn.png]]

*Figure 1-3. An illustrative track of four fixes (not real data). Left: step lengths $d[n]$ and bearings $\beta[n]$, measured clockwise from north. Right: turning angles $\phi_{\text{turn}}[n] = \operatorname{wrap}(\beta[n-1]-\beta[n])$: negative at $p[1]$ (right turn, −44.5°), positive at $p[2]$ (left turn, +73.1°).*

---

### 2.5 Activity indicator $a[n]$ and fraction of time moving

Used for the daily cycle:

$$
a[n] = \mathbb{1}\big(d[n] \ge 15\ \text{m}\big) \in \{0, 1\}
$$

averaged in 30-min bins to give a fraction of time moving.

**What "averaged in 30-min bins" means.** A single $a[n]$ is only 0 or 1, so on its own it flickers and is hard to read. Instead the day is cut into half-hour blocks (**bins**: 02:00–02:30, 02:30–03:00, …). Each bin holds 6 five-minute steps. The average of $a[n]$ over those 6 steps is the **fraction of time moving** in that half hour:

$$
A[k] = \frac{1}{6}\sum_{n \in \text{bin } k} a[n] 
$$

$$
A[k] \in \{0, \tfrac16, \tfrac26, \dots, 1\}
$$

Example: in one half hour the six steps are 40 m, 55 m, 9 m, 120 m, 30 m, 70 m. Five are ≥ 15 m, so $a = 1, 1, 0, 1, 1, 1$ and $A = 5/6 \approx 0.83$: the bird was moving about 83 % of that half hour (25 of 30 minutes). A bin where the bird rested throughout gives $A = 0$; one spent walking or flying throughout gives $A = 1$.

Why do this: averaging turns a jumpy 0/1 signal into a smooth number between 0 and 1 (a moving average, see note 4); it can be compared across days and birds; and averaging $A[k]$ over many days at the same clock time gives the **daily activity cycle** (note 6: active plateau of 40–55 % from about 06:00 to 17:00 solar time). The bottom panel of Figure 1-4 shows $A[k]$ for one day.

**What the 15 m activity threshold is.** It is the cut-off that splits each 5-min step into *moving* ($d[n] \ge 15$ m, $a[n]=1$) or *still* ($d[n] < 15$ m, $a[n]=0$). It is chosen from the GPS noise: a bird that does not move still shows a "step" of about 3 m, because each fix is a few metres off. That noise step follows a Rayleigh distribution with scale ~3 m, so 15 m is about 5 × the noise scale and a still bird almost never crosses it (proof in 1a Section 5). Any step of 15 m or more is therefore real movement. The same 15 m value is the resting/foraging boundary of the threshold rules in note 7 (see also `../STORK_BEHAVIOURS.md`). It only says *whether* the bird moved, not *what* it was doing: slow foraging with pauses can stay below 15 m.

---

### 2.6 Behaviour state $z[n]$

Output of classification: $z[n] \in \{R, F, T\}$ (resting, foraging, travelling). In the ABM, $z[n]$ is *known*; in real data it is *estimated*.

![[fig1_activity_and_state.png]]

*Figure 1-4. One synthetic day of a **single bird** on the 5-min grid (02:00–20:00 UTC; simulated, not real data). The x axis of both panels is **time of day** (hours, UTC). **Top:** each dot is one 5-min step, its height the distance moved (log scale) and its colour the behaviour state $z[n]$ (known here, as in the ABM; on real data it is estimated). Dots above the dashed 15 m threshold count as moving ($a[n]=1$), dots below as still ($a[n]=0$); resting steps (~3 m) are GPS noise. **Bottom:** the activity summary: for each half hour, the share of its 6 steps that are moving (the average of $a[n]$); grey stubs mark half hours with 0 % moving. Resting gives 0 %, foraging and travelling mostly 100 %; a few foraging steps fall below 15 m, so "still" is not exactly the same as "resting".*

**Why are some foraging (blue) dots below 15 m?** In this figure the colour is the bird's *true* behaviour (known because the day is simulated), not a label computed from the threshold. A foraging stork walks, stops to watch for prey, pecks, swallows, and often turns back. If it pauses for most of a 5-min step, or walks out and back, its **net** displacement from one fix to the next can be under 15 m even though it was foraging the whole time. The simulation copies this: foraging steps are drawn from a wide distribution (median 60 m), whose lower tail reaches below 15 m. So $a[n]=0$ means "the bird ended up less than 15 m from where it was 5 min ago", not "the bird was resting". On real data, a threshold rule would label such steps *resting*: one of the known mismatches between labels and true behaviour (`../STORK_BEHAVIOURS.md` Section 6).

---

## 3. Why angles are special (circular signals)

Angles live on a circle: $179°$ and $-179°$ are 2° apart, not 358°. So:

- never average angles directly; average unit vectors instead:

  $\bar{\mathbf{u}} = \frac{1}{N}\sum (\cos\phi_{\text{turn},n}, \sin\phi_{\text{turn},n})$,

  mean direction $= \operatorname{atan2}(\bar u_y, \bar u_x)$,

  **mean resultant length** $\bar R = \lVert\bar{\mathbf{u}}\rVert \in [0,1]$ (1 = all the same direction);

- differences must be wrapped;
- distributions on angles use the **von Mises** family (note 7).

---

## 4. Signals as noise + truth

A useful model for every derived signal:

$$
\mathbf{p}_{\text{obs}}[n] = \mathbf{p}_{\text{true}}[n] + \boldsymbol{\varepsilon}[n],
\qquad \lVert\boldsymbol{\varepsilon}\rVert \sim \text{a few metres}
$$

For a still bird, $\mathbf{p}_{\text{true}}$ is constant, so $d[n] = \lVert\boldsymbol{\varepsilon}[n+1] - \boldsymbol{\varepsilon}[n]\rVert$: **pure noise**. That is the ~3 m mode of the step-length histogram, and why "resting" is defined as $d < 15$ m (≈ 2× accuracy). It also explains why turning angles of tiny steps are meaningless: the direction of a noise vector is uniform.

---

## 5. Units and scales to keep in mind

These are the sizes of the signals in **this** dataset (the four storks, LifeTrack White Stork Oberschwaben), measured during the project. They tell you what a "small" or "large" value is, and how many samples a behaviour spans. Where each number comes from is explained below the table.

| Scale | Value | What it means |
|---|---|---|
| GPS noise per step (still bird) | median ~3.5 m (most common ~3 m) | A bird that does not move still shows a "step" of a few metres, because each fix is a few metres off |
| Foraging step | ~20–300 m per 5 min | Walking with pauses: 0.07–1 m/s on average over the 5 min |
| Flight step | ~1–3 km per 5 min; fastest 28.4 m/s | Soaring and gliding: 3–10 m/s on average |
| Mean travelling bout (rules) | ~13 min ≈ 2.6 steps | A flight typically covers only 2–3 consecutive 5-min samples |
| Daily cycle | 24 h = 288 steps (216 recorded, 02:00–20:00 UTC) | The dominant rhythm of activity |

---

### 5.1 Where these numbers come from

All values in the table were measured from this study's own GPS data, not taken from the literature. When all 5-min step lengths of the four storks are put in one histogram (on a log scale, Day 4), three groups appear: a sharp peak at **~3 m** (birds standing still; only GPS noise), a broad hump at **~20–300 m** (walking while foraging) and a long tail at **~1–3 km** (flight). The fastest flight step, 28.4 m/s, is the largest step left after erroneous GPS jumps were removed (Day 3). The 15 m and 1 km rule thresholds were then placed by looking at these data. **15 m** sits about 5 × above the noise peak, so a still bird almost never crosses it (1a Section 5.6). **1 km** has a different reason: between foraging and flight the histogram has no clear gap (it is flat from about 200 to 650 m), so the line was set where the **turning angles** change: up to 1 km the median absolute turn is 53–68° (the tortuous path of foraging), above it 32° (1–2 km) and 17° (2–5 km), meaning the bird moves in a fixed direction (PROJECT_LOG Day 5). Both thresholds are therefore **our own data-based choices**; REFERENCES.md marks them as such ([D]), since no published stork values exist for them. The bout lengths and the daily cycle are likewise results computed from the labelled data (below).

---

### 5.2 How we know about the GPS noise

From three independent sources, not from one paper about these tags:

1. **The tag reports it.** Every e-obs fix carries the field `eobs_horizontal_accuracy_estimate`, the receiver's own estimate of its position error in metres (SENSORS.md). Over all 506,625 fixes the median is **5.1 m**, 99 % are under 42 m (PROJECT_LOG Day 3).
2. **Our own data show it.** When a stork stands still (e.g. at the roost before dawn), consecutive fixes should be identical, but the step lengths between them form a peak at **~3 m** with a median of ~3.5 m (DATA_SUMMARY "Features (Day 4)"). Those metres can only be measurement error. A Rayleigh model of 2D noise fits this peak with $\sigma_{\text{step}} = 2.97$ m (1a Section 5.6, which also explains why this is smaller than the tag's 5.1 m estimate).
3. **The literature documents the effect in general.** GPS location error in animal tags is a well-known problem: it inflates short step lengths and biases movement-model parameters (Jerde & Visscher 2005), creates spurious ~180° turning angles when steps are small relative to the error (Hurford 2009), and is usually screened using the tag's accuracy measures (Frair et al. 2010; Bjørneraas et al. 2010). Full references are in `../REFERENCES.md`.

So the *size* of the noise (~3 m per step) is measured from this dataset; the *fact* that GPS error creates fake movement, and how to handle it, comes from the papers above.

---

### 5.3 Bouts and the mean travelling bout

**What a bout is.** A **bout** is an unbroken run of consecutive 5-min steps with the same behaviour state. Example: the states R R F F F T T F R give a resting bout of 2 steps (10 min), a foraging bout of 3 steps (15 min), a travelling bout of 2 steps (10 min), a foraging bout of 1 step and then a new resting bout. A bout ends when the state changes.

**Mean travelling bout (rules).** "Rules" means the states come from the threshold rules of note 7 (resting < 15 m, foraging 15 m–1 km, travelling ≥ 1 km per 5 min).

**Transition matrix.** Counting, in the labelled data, how often each state is followed 5 min later by each other state gives the **transition matrix** $P$ (note 8 Section 1). In abstract form, with states R (resting), F (foraging), T (travelling):

$$
P = \begin{pmatrix}
p_{RR} & p_{RF} & p_{RT} \\
p_{FR} & p_{FF} & p_{FT} \\
p_{TR} & p_{TF} & p_{TT}
\end{pmatrix},
\qquad p_{ij} = P(z[n+1] = j \mid z[n] = i), \qquad \sum_j p_{ij} = 1 .
$$

Row = the state now, column = the state 5 min later; each row sums to 1 because the bird must be in some state next. The **diagonal** entries $p_{RR}, p_{FF}, p_{TT}$ are the probabilities of **staying** in the same state. With the rule labels of this study (PROJECT_LOG Day 5):

$$
P_{\text{rules}} = \begin{pmatrix}
0.846 & 0.150 & 0.005 \\
0.319 & 0.638 & 0.043 \\
0.003 & 0.379 & \mathbf{0.618}
\end{pmatrix}
\quad
\begin{matrix} \leftarrow \text{from R} \\ \leftarrow \text{from F} \\ \leftarrow \text{from T} \end{matrix}
$$

(rows can sum to 1.001 because of rounding). For travelling the stay probability is $p_{\text{stay}} = p_{TT} = 0.618$: a travelling step is followed by another travelling step 61.8 % of the time, and otherwise almost always by foraging (0.379: the bird lands and walks). If the next step continues the bout with probability $p_{\text{stay}}$ each time, the bout length follows a **geometric distribution** (prerequisite in 1a Section 0; proof in 8a Section 3) with mean

$$
\text{mean bout} = \frac{1}{1 - p_{\text{stay}}} = \frac{1}{1 - 0.618} = 2.6 \text{ steps} \approx 13 \text{ min}
$$

(proof in 8a; the same formula gives resting 6.5 steps ≈ 32 min and foraging 2.8 steps ≈ 14 min). So a typical flight, as the rules see it, is only **2–3 samples long**. Real flights have a long tail too: 23.5 % of travelling time is in bouts of 60 min or more (migration, long commutes; note 8 Section 3).

---

### 5.4 The daily cycle

Storks are active by day and roost at night, so their activity repeats every **24 h**. On the 5-min grid a full day is $24 \times 12 = 288$ steps; the tag records only 02:00–20:00 UTC, so 216 of them hold data. The project measured the cycle from the 30-min fraction of time moving (Section 2.5) with Lomb–Scargle (note 6): all four storks have their strongest period at **24.0 h**, far above a random-rotation null (DATA_SUMMARY "Daily cycle"). The day has a **plateau shape**: activity is ~1–10 % at dawn, stays at 40–55 % of steps moving from about 06:00 to 17:00 solar time, and falls after 18:00. A plateau (not a smooth sine) produces the extra harmonics at 12, 8, 6 and 4.8 h.

---

### 5.5 Why these scales matter

The behaviour of interest happens at **2–3 samples per bout**. At 30- or 60-min sampling, most flights fall between two fixes; that is the whole reason the sampling-rate question (note 5) is interesting.

---

## Interview questions

- What is your signal, and why is it irregularly sampled?
- Why haversine and not Euclidean distance on lat/lon?
- Why is the turning angle undefined below 50 m?
- Why can't you average turning angles?
- What does the ~3 m mode in step lengths represent?

## See also (other sources)

- [[Principal curvatures]]
