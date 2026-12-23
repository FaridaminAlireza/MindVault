---
type: theory
subject: Stork project theory
---
# Theory 08 - Markov chains and agent-based models

Project: [[White stork GPS project]] · Proofs: [[Theory 08a - Proofs for note 8]]

**8 · Markov chains and agent-based modelling (`simulation/`)**

Two parts: the **maths** of the simulator (Markov chains, correlated random walks), and the **modelling standards** ecologists use to describe and check an agent-based model (ABM). You need both for interviews in ecology groups.

---

# Part A: the maths

## 1. Markov chain of behaviour states

![[markov_states.png]]

*Figure: The three-state Markov chain of the simulation with the GMM-calibrated transition probabilities per 5-min step (arrow width ∝ probability). Long-run time budget: 55.9 % resting, 34.2 % foraging, 9.9 % travelling.*

States $z_t \in \{R, F, T\}$ at 5-min steps. **Markov property:** the next state depends only on the current one,

$$
P(z_{t+1} = j \mid z_t = i, z_{t-1}, \dots) = P(z_{t+1} = j \mid z_t = i) = P_{ij}
$$

$P$ is the **transition matrix** (rows sum to 1). GMM calibration (5 min):

| from \ to | R | F | T |
|---|---|---|---|
| **R** | 0.807 | 0.170 | 0.024 |
| **F** | 0.302 | 0.639 | 0.059 |
| **T** | 0.050 | 0.288 | 0.661 |

**Multi-step transitions:** $P(z_{t+n}=j \mid z_t=i) = (P^n)_{ij}$. E.g. diag$(P^3)$ = (0.65, 0.40, 0.33): after 15 min a travelling bird is still travelling with probability only 0.33. (This is the probability of being in T again after 15 min, not of having stayed in T the whole time.)

---

## 2. Stationary distribution (long-run time budget)

A distribution $\boldsymbol\pi$ that the chain keeps unchanged:

$$
\boldsymbol\pi P = \boldsymbol\pi, \qquad \sum_i \pi_i = 1
$$

i.e. $\boldsymbol\pi$ is the **left eigenvector of $P$ with eigenvalue 1** (= eigenvector of $P^\top$). For the matrix above: **(55.9, 34.2, 9.9) %**. The simulation gives 55.6 / 34.7 / 9.7 %: the code reproduces the theory. (Each simulated day starts from $\boldsymbol\pi$, so there is no burn-in.)

---

## 3. Bout lengths are geometric (memoryless)

Stay in state $i$ with probability $q = P_{ii}$ each step. The bout length $L$ (in steps):

$$
P(L = \ell) = (1-q)\,q^{\ell-1}, \qquad \mathbb E[L] = \frac{1}{1-q}, \qquad P(L \ge \ell) = q^{\ell-1}
$$

| State | $q$ | Mean bout | |
|---|---|---|---|
| R | 0.807 | 5.18 steps | **25.9 min** |
| F | 0.639 | 2.77 steps | **13.9 min** |
| T | 0.661 | 2.95 steps | **14.8 min** |

**Memoryless:** the chance a bout ends next step doesn't depend on how long it has lasted. Consequence: long bouts are **exponentially rare**. For travel, $P(L \ge 12 \text{ steps} = 60\text{ min}) = 0.661^{11} \approx 1\%$.

**This is the key limitation found on Day 9.** Real stork travel has a **heavy tail** (hours-long migration flights; longest 400 min; 23.5 % of travel time in bouts ≥ 60 min, vs 3.7 % in the simulation). A geometric distribution can't produce that. Fix (if extended): a **semi-Markov** model, where bout lengths come from an explicit distribution (e.g. a mixture of short local flights and long migration flights) instead of from $q$.

---

## 4. Correlated random walk (CRW) for movement

![[crw_kappa.png]]

*Figure: Correlated random walks with von Mises turning angles: κ = 0 is a simple random walk that stays near the start (like a resting bird's GPS jitter), κ = 1 wanders (foraging-like), κ = 5 is directed (travel-like).*

Given the state $z_t$:

$$
d_t \sim \text{Gamma}(k_{z_t}, \theta_{z_t}), \qquad
\phi_{\text{turn},t} \sim \text{vonMises}(\mu_{z_t}, \kappa_{z_t})
$$

$$
\beta_{t+1} = \beta_t + \phi_{\text{turn},t} \ \ (\text{heading}), \qquad
\mathbf p_{t+1} = \mathbf p_t + d_t\,(\sin\beta_{t+1}, \cos\beta_{t+1})
$$

(compass convention: east = sin, north = cos). "Correlated" because the heading persists: the new direction is the old one plus a turn. $\kappa = 0$ (resting) gives a **simple** random walk (no persistence), matching GPS jitter of a still bird. The combination of a Markov state chain and state-dependent CRW is a **state-switching CRW**, the generating model behind a hidden Markov model (note 10).

---

## 5. Reproducibility

`SeedSequence(42).spawn(n_agents)` gives each agent an **independent, reproducible** random stream: changing the number of agents doesn't change agent 1's track, and parallel runs don't share streams.

---

# Part B: ABM as a modelling discipline

## 6. What makes something an ABM

An ABM simulates **individual agents** with **state variables** (here: position, heading, behaviour state) following **rules** (Markov switching + CRW) in an **environment**, and studies the **patterns that emerge** at the level of tracks or populations.

**Honest framing of this project's model:** the agents are **independent** (no interaction with each other or with the environment). Strictly, it is an **individual-based stochastic simulation** used as a *generative model with known truth*. That's appropriate for its purpose (measuring classifier accuracy), and you should describe it that way. It becomes a "full" ABM with:

- environment: resource sites / roosts (agents return; bounded movement),
- interactions: conspecific attraction (storks forage and migrate in groups),
- adaptive behaviour: state switching that depends on time of day or energy. Your earlier ABM work (Ottawa publication, UvA courses) is where you can show you know these richer forms.

---

## 7. The ODD protocol (standard in ecology)

**ODD = Overview, Design concepts, Details** (Grimm et al. 2006; updated 2020) is the standard way to describe an ABM in ecology papers. Writing one for your simulation is a cheap, high-value addition to the README.

1. **Purpose and patterns:** generate tracks with known behaviour to score classifiers; patterns to match: step distribution, rule time budget.
2. **Entities, state variables, scales:** storks (position, heading, state); 5-min steps; 18-h days; 30 days.
3. **Process overview and scheduling:** each step: switch state → draw turn and step → move.
4. **Design concepts:** stochasticity (all draws random), emergence (time budgets, bout structure), observation (5-min "GPS" sampling, downsampled).
5. **Initialisation:** state from the stationary distribution; random heading.
6. **Input data:** none (no environment).
7. **Submodels:** the Markov chain and the CRW (Part A).

---

## 8. Verification, calibration, validation (three different things)

| Term | Question | In this project |
|---|---|---|
| **Verification** | Does the code do what the model says? | 11 tests: shares = $\boldsymbol\pi$, transitions = $P$, steps refit to the input gammas (KS < 0.02), κ recovered |
| **Calibration** | Set parameters from data | GMM soft fits + GMM transition matrix |
| **Validation** | Does the model reproduce patterns it was **not** fitted to? | rule-based time budget: real 64.7 / 31.1 / 4.3 % vs simulated 64.8 / 30.9 / 4.3 %; step distribution over 5 orders of magnitude |

Validating against a pattern the model never saw is what makes the check convincing.

---

## 9. Pattern-oriented modelling (POM)

Grimm et al. (2005): a model is credible when it reproduces **multiple patterns at different scales** at once. Here: step-length distribution (fine scale) + time budget (aggregate) were matched; turning angles (34° vs 46°) and **bout-length tail** were not. Listing matched and unmatched patterns is exactly the POM way to state a model's limits.

---

## 10. Stochasticity, replicates and sensitivity

- **Replicates:** one run is one random outcome. 20 agents give a distribution; CIs across agents quantify run-to-run variation (note 9).
- **Sensitivity analysis:** vary one parameter at a time (e.g. $P_{TT}$, κ, the travel scale) and see whether the conclusions change. Natural next step: vary $P_{TT}$ to make travel bouts longer and check that the sampling effect shrinks, as Day 9 suggests.
- **Structural uncertainty:** different model *forms* (Markov vs semi-Markov) can matter more than parameter values: this project's main finding about the bout-length tail is exactly that.

---

## Try it

```python
import numpy as np
P = np.array([[.807,.170,.024],[.302,.639,.059],[.050,.288,.661]])
w, v = np.linalg.eig(P.T); pi = np.real(v[:, np.argmin(abs(w-1))]); pi/pi.sum()
1/(1-np.diag(P))*5                        # mean bouts in minutes
np.linalg.matrix_power(P, 12)             # 60-min transition matrix
# memorylessness: share of travel time in bouts >= 12 steps
q = .661; L = np.arange(1, 500); p = (1-q)*q**(L-1)
(L[L>=12]*p[L>=12]).sum() / (L*p).sum()   # ~5 %: real storks 23.5 %
```

---

## Interview questions

- What is the Markov property? What is a stationary distribution, and how do you compute it?
- Why are bout lengths geometric, and why is that a problem for storks?
- What is a correlated random walk? What does κ = 0 mean?
- Is your model really an ABM? (Honest answer + how to extend it.)
- Verification vs validation: which tests do which?
- What is ODD? What is pattern-oriented modelling?
- What would you change in the model first, and why? (Semi-Markov bouts.)
