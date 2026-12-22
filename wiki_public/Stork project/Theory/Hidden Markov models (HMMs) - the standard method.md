---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/10_movement_ecology_context.md
part_of: "[[Theory 10 - Movement ecology context]]"
tags: [stork-project/theory, level/3-advanced]
---
# Hidden Markov models (HMMs) - the standard method

From [[Theory 10 - Movement ecology context]] (section: 2. Hidden Markov models (HMMs): the standard method)

### Model
The same structure as your ABM ([[Theory 08 - Markov chains and agent-based models|note 8]]), but run **backwards**: the states
are **hidden**, and only steps and turns are observed.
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
($f(x_t\mid j)$ = gamma × von Mises density of the observed step and turn).
Parameters by numerical maximum likelihood (or EM = Baum–Welch). States by
**Viterbi** (most likely state sequence) or posterior state probabilities.

### HMM vs your GMM
| | GMM (this project) | HMM |
|---|---|---|
| Uses temporal order | no: each step independent | yes: neighbours inform each other via $P$ |
| Uses turning angles | no (log step only) | yes, jointly with steps |
| Output | thresholds / posteriors per step | state sequence + transition matrix |
| Boundary steps (10–15 m, 159 m–1 km) | decided by step alone | helped by context (a 12 m step inside a foraging bout → foraging) |

### Why this project used a GMM rather than an HMM
1. Scope: the project's question is about **sampling interval**, and the
   GMM and rules are the simplest methods that span "naive" to "data-driven".
2. The ABM **is** the HMM's generating model, so the simulation framework is
   ready to score an HMM next; that's the natural extension.
3. **HMMs don't escape the sampling problem.** An HMM is tied to its time step:
   if the 5-min process is Markov with matrix $P$, the 60-min process has
   matrix $P^{12}$, but the 60-min *steps* mix states ([[Theory 05 - Resampling, interpolation and aliasing|note 5]]), so the
   emission distributions no longer describe single states. An HMM fitted at
   60 min will find 3 states that aren't the 5-min behaviours, which is the
   same issue the GMM showed. This is a real insight, not an excuse.

## Topics

[[Agent-based models]] · [[Hidden Markov models]] · [[Markov chain]] · [[Maximum likelihood]] · [[Mixture models and EM]]
