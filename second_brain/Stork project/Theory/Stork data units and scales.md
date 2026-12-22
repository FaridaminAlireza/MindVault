---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/1_signals_and_variables.md
part_of: "[[Theory 01 - Signals and variables]]"
tags: [stork-project/theory, level/1-foundation]
---
# Stork data units and scales

From [[Theory 01 - Signals and variables]] (section: 5. Units and scales to keep in mind)

These are the sizes of the signals in **this** dataset (the four storks,
LifeTrack White Stork Oberschwaben), measured during the project. They tell
you what a "small" or "large" value is, and how many samples a behaviour
spans. Where each number comes from is explained below the table.

| Scale | Value | What it means |
|---|---|---|
| GPS noise per step (still bird) | median ~3.5 m (most common ~3 m) | A bird that does not move still shows a "step" of a few metres, because each fix is a few metres off |
| Foraging step | ~20–300 m per 5 min | Walking with pauses: 0.07–1 m/s on average over the 5 min |
| Flight step | ~1–3 km per 5 min; fastest 28.4 m/s | Soaring and gliding: 3–10 m/s on average |
| Mean travelling bout (rules) | ~13 min ≈ 2.6 steps | A flight typically covers only 2–3 consecutive 5-min samples |
| Daily cycle | 24 h = 288 steps (216 recorded, 02:00–20:00 UTC) | The dominant rhythm of activity |

---

### 5.1 Where these numbers come from

All values in the table were
measured from this study's own GPS data, not taken from the literature. When
all 5-min step lengths of the four storks are put in one histogram (on a log
scale, Day 4), three groups appear: a sharp peak at **~3 m** (birds standing
still; only GPS noise), a broad hump at **~20–300 m** (walking while
foraging) and a long tail at **~1–3 km** (flight). The fastest flight step, 28.4 m/s, is the largest step left
after erroneous GPS jumps were removed (Day 3). The 15 m and 1 km rule
thresholds were then placed by looking at these data. **15 m** sits about
5 × above the noise peak, so a still bird almost never crosses it (1a
Section 5.6). **1 km** has a different reason: between foraging and flight the
histogram has no clear gap (it is flat from about 200 to 650 m), so the line
was set where the **turning angles** change: up to 1 km the median absolute turn
is 53–68° (the tortuous path of foraging), above it 32° (1–2 km) and 17°
(2–5 km), meaning the bird moves in a fixed direction (PROJECT_LOG Day 5).
Both thresholds are therefore **our own data-based choices**; REFERENCES.md
marks them as such ([D]), since no published stork values exist for them.
The bout lengths and the daily cycle are likewise results computed from the
labelled data (below).

---

### 5.2 How we know about the GPS noise

From three independent sources, not
from one paper about these tags:

1. **The tag reports it.** Every e-obs fix carries the field
   `eobs_horizontal_accuracy_estimate`, the receiver's own estimate of its
   position error in metres (SENSORS.md). Over all 506,625 fixes the median is
   **5.1 m**, 99 % are under 42 m (PROJECT_LOG Day 3).
2. **Our own data show it.** When a stork stands still (e.g. at the roost
   before dawn), consecutive fixes should be identical, but the step lengths
   between them form a peak at **~3 m** with a median of ~3.5 m (DATA_SUMMARY
   "Features (Day 4)"). Those metres can only be measurement error. A Rayleigh
   model of 2D noise fits this peak with $\sigma_{\text{step}} = 2.97$ m ([[Theory 01a - Proofs for note 1|1a Section 5.6]], which
   also explains why this is smaller than the tag's 5.1 m estimate).
3. **The literature documents the effect in general.** GPS location error in
   animal tags is a well-known problem: it inflates short step lengths and
   biases movement-model parameters (Jerde & Visscher 2005), creates spurious
   ~180° turning angles when steps are small relative to the error
   (Hurford 2009), and is usually screened using the tag's accuracy measures
   (Frair et al. 2010; Bjørneraas et al. 2010). Full references are in
   `../REFERENCES.md`.

So the *size* of the noise (~3 m per step) is measured from this dataset; the
*fact* that GPS error creates fake movement, and how to handle it, comes from
the papers above.

---

### 5.3 Bouts and the mean travelling bout

**What a bout is.** A **bout** is an unbroken run of consecutive 5-min steps
with the same behaviour state. Example: the states R R F F F T T F R give a
resting bout of 2 steps (10 min), a foraging bout of 3 steps (15 min), a
travelling bout of 2 steps (10 min), a foraging bout of 1 step and then a new
resting bout. A bout ends when the state changes.

**Mean travelling bout (rules).** "Rules" means the states come from the
threshold rules of [[Theory 07 - Statistical classification|note 7]] (resting < 15 m, foraging 15 m–1 km, travelling
≥ 1 km per 5 min).

**Transition matrix.** Counting, in the labelled data, how often each state
is followed 5 min later by each other state gives the **transition matrix**
$P$ ([[Theory 08 - Markov chains and agent-based models|note 8]] Section 1). In abstract form, with states R (resting),
F (foraging), T (travelling):

$$
P = \begin{pmatrix}
p_{RR} & p_{RF} & p_{RT} \\
p_{FR} & p_{FF} & p_{FT} \\
p_{TR} & p_{TF} & p_{TT}
\end{pmatrix},
\qquad p_{ij} = P(z[n+1] = j \mid z[n] = i), \qquad \sum_j p_{ij} = 1 .
$$

Row = the state now, column = the state 5 min later; each row sums to 1
because the bird must be in some state next. The **diagonal** entries
$p_{RR}, p_{FF}, p_{TT}$ are the probabilities of **staying** in the same
state. With the rule labels of this study (PROJECT_LOG Day 5):

$$
P_{\text{rules}} = \begin{pmatrix}
0.846 & 0.150 & 0.005 \\
0.319 & 0.638 & 0.043 \\
0.003 & 0.379 & \mathbf{0.618}
\end{pmatrix}
\quad
\begin{matrix} \leftarrow \text{from R} \\ \leftarrow \text{from F} \\ \leftarrow \text{from T} \end{matrix}
$$

(rows can sum to 1.001 because of rounding). For travelling the stay
probability is $p_{\text{stay}} = p_{TT} = 0.618$: a travelling step is
followed by another travelling step 61.8 % of the time, and otherwise almost
always by foraging (0.379: the bird lands and walks). If the next step continues the bout
with probability $p_{\text{stay}}$ each time, the bout length follows a
**geometric distribution** (prerequisite in [[Theory 01a - Proofs for note 1|1a Section 0]]; proof in 8a
Section 3) with mean

$$
\text{mean bout} = \frac{1}{1 - p_{\text{stay}}} = \frac{1}{1 - 0.618} = 2.6 \text{ steps} \approx 13 \text{ min}
$$

(proof in 8a; the same formula gives resting 6.5 steps ≈ 32 min and
foraging 2.8 steps ≈ 14 min). So a typical flight, as the rules see it, is
only **2–3 samples long**. Real flights have a long tail too: 23.5 % of
travelling time is in bouts of 60 min or more (migration, long commutes;
[[Theory 08 - Markov chains and agent-based models|note 8]] Section 3).

---

### 5.4 The daily cycle

Storks are active by day and roost at night, so their
activity repeats every **24 h**. On the 5-min grid a full day is
$24 \times 12 = 288$ steps; the tag records only 02:00–20:00 UTC, so
216 of them hold data. The project measured the cycle from the 30-min
fraction of time moving (Section 2.5) with Lomb–Scargle ([[Theory 06 - Spectral analysis|note 6]]): all four
storks have their strongest period at **24.0 h**, far above a random-rotation
null (DATA_SUMMARY "Daily cycle"). The day has a **plateau shape**: activity
is ~1–10 % at dawn, stays at 40–55 % of steps moving from about 06:00 to
17:00 solar time, and falls after 18:00. A plateau (not a smooth sine)
produces the extra harmonics at 12, 8, 6 and 4.8 h.

---

### 5.5 Why these scales matter

The behaviour of interest happens at
**2–3 samples per bout**. At 30- or 60-min sampling, most flights fall
between two fixes; that is the whole reason the sampling-rate question
([[Theory 05 - Resampling, interpolation and aliasing|note 5]]) is interesting.

## Topics

[[Agent-based models]] · [[Angles and bearings]] · [[GPS noise]] · [[Histogram]] · [[Markov chain]] · [[Periodogram and spectrum]]
