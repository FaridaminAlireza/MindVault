---
type: theory
subject: Stork project theory
---
# Theory 10 - Movement ecology context

Project: [[White stork GPS project]]

**10 · Movement ecology context**

How this project fits the field: the standard alternative method (HMMs), accelerometer data, the R tools ecologists use, and the vocabulary to place your results. This is what interviewers in ecology groups will probe.

---

## 1. The movement ecology framework

Nathan et al. (2008) frame movement as the product of four components: **internal state** (why move: hunger, migration urge), **motion capacity** (how: flapping, soaring, walking), **navigation capacity** (where), and **external factors** (weather, landscape, other animals). Behaviour classification from GPS estimates the *internal state* from the *movement path*. Your project asks how the **observation process** (sampling interval) limits that estimate.

---

## 2. Hidden Markov models (HMMs): the standard method

### Model

The same structure as your ABM (note 8), but run **backwards**: the states are **hidden**, and only steps and turns are observed.

$$
z_t \mid z_{t-1} \sim P_{z_{t-1},\cdot} \quad\text{(Markov chain)}, \qquad
d_t \mid z_t \sim \text{Gamma}(k_{z_t},\theta_{z_t}), \quad
\phi_{\text{turn},t} \mid z_t \sim \text{vM}(\mu_{z_t},\kappa_{z_t})
$$

**Likelihood** via the **forward algorithm**:

$$
\alpha_t(j) = f(x_t \mid z_t=j)\sum_i \alpha_{t-1}(i)\,P_{ij}, \qquad
L = \sum_j \alpha_T(j)
$$

($f(x_t\mid j)$ = gamma × von Mises density of the observed step and turn). Parameters by numerical maximum likelihood (or EM = Baum–Welch). States by **Viterbi** (most likely state sequence) or posterior state probabilities.

### HMM vs your GMM

| | GMM (this project) | HMM |
|---|---|---|
| Uses temporal order | no: each step independent | yes: neighbours inform each other via $P$ |
| Uses turning angles | no (log step only) | yes, jointly with steps |
| Output | thresholds / posteriors per step | state sequence + transition matrix |
| Boundary steps (10–15 m, 159 m–1 km) | decided by step alone | helped by context (a 12 m step inside a foraging bout → foraging) |

### "Why didn't you use an HMM?" A good answer

1. Scope: the project's question is about **sampling interval**, and the GMM and rules are the simplest methods that span "naive" to "data-driven".
2. The ABM **is** the HMM's generating model, so the simulation framework is ready to score an HMM next; that's the natural extension.
3. **HMMs don't escape the sampling problem.** An HMM is tied to its time step: if the 5-min process is Markov with matrix $P$, the 60-min process has matrix $P^{12}$, but the 60-min *steps* mix states (note 5), so the emission distributions no longer describe single states. An HMM fitted at 60 min will find 3 states that aren't the 5-min behaviours, which is the same issue the GMM showed. This is a real insight, not an excuse.

---

## 3. Continuous-time movement models (worth knowing)

Methods like the **ctmm** package model movement in continuous time (Ornstein–Uhlenbeck processes), so parameters don't depend on the sampling interval, and irregular sampling is handled naturally. They estimate home range and speed rather than discrete behaviours. Mention them as the principled answer to "interval-dependent methods".

---

## 4. Accelerometer (ACC) data: the skipped sensor

The tags also record **tri-axial acceleration** in short bursts. Signal processing per burst (axis $i \in \{x,y,z\}$):

- **Static component** (gravity, body posture): low-pass, e.g. running mean $\bar a_i[n]$ over ~1–2 s.
- **Dynamic component** (movement): $a_i[n] - \bar a_i[n]$ (a high-pass filter = signal minus its low-pass version).
- **ODBA** $= \sum_i \lvert a_i - \bar a_i \rvert$, **VeDBA** $= \sqrt{\sum_i (a_i - \bar a_i)^2}$: proxies for movement intensity and energy expenditure.
- **Spectral features:** dominant frequency and power (FFT of the burst): flapping has a clear wingbeat frequency; walking a step frequency. **Why it matters for storks:** they mostly **soar**, which has *low* ODBA despite high GPS speed, while flapping has high ODBA. GPS + ACC can separate **soaring vs flapping flight** and confirm "resting" vs "standing but feeding", which GPS alone can't. It is also independent of the GPS interval, so it is the natural tool to **validate** behaviour labels on real data. Good extension to propose.

---

## 5. Tools ecologists use (mostly R)

| Package | What for |
|---|---|
| `move2` | reading Movebank data, track objects |
| `moveHMM`, `momentuHMM`, `hmmTMB` | HMMs for movement (steps, turns, covariates) |
| `amt` | step lengths/turns, step-selection functions (habitat use) |
| `ctmm` | continuous-time models, home ranges, speed |
| MoveApps | no-code workflows on Movebank data (R and Python apps) |

You don't need to use them now. Knowing what they do, and that your Python pipeline reimplements the basic steps, shows you know the field.

---

## 6. Where your results sit

- **Known in the field:** sampling interval affects step-length and turning-angle distributions and HMM results; coarse sampling underestimates distance travelled. Key references: Postlethwaite & Dennis (2013, *PLOS ONE*; 5-min tracks sub-sampled to 10–60 min, an almost identical design), the 2025 caribou GPS video-collar validation (*Movement Ecology*; 20/60/120 min vs observed behaviour), Schlägel & Lewis (2016) and McClintock et al. (2014). Full list and comparison: `../RELATED_WORK.md`.
- **What your project adds** (in its own small way): a clean, reproducible comparison with **known truth** showing that the **direction of the time-budget bias depends on the method** (speed thresholds under-count travel; unadapted thresholds and refitted mixtures over-count it), and that the size of the effect depends on the **bout-length distribution** (heavy-tailed real travel vs memoryless simulated travel).
- **Practical message for study design:** match the GPS interval to the behaviour's bout length (≥ ~2 fixes per bout), and report interval + method with every time budget.

---

## 7. Vocabulary checklist

bout · time budget / activity budget · fix / fix rate / duty cycle · step length / turning angle · tortuosity / straightness · state-switching model · HMM / Viterbi · stopover · home range · migration strategy ("closer-to-home") · ODBA / VeDBA · biologging · Movebank / MoveApps · pseudo-replication · sampling interval / temporal resolution.

---

## Interview questions

- What is an HMM, and how does it relate to your ABM?
- Why didn't you use an HMM? Would it solve the sampling problem?
- What could accelerometer data add? What is ODBA?
- Why is soaring flight hard to detect with ACC alone, and easy with GPS?
- Which R packages would a movement ecologist use for this?
- What is new in your result, and what was already known?
