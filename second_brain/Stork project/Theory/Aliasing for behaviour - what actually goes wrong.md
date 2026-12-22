---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/5_resampling_and_aliasing.md
part_of: "[[Theory 05 - Resampling, interpolation and aliasing]]"
tags: [stork-project/theory, level/2-core]
---
# Aliasing for behaviour - what actually goes wrong

From [[Theory 05 - Resampling, interpolation and aliasing]] (section: 4. Aliasing for behaviour: what actually goes wrong)

Three distinct effects, all visible in the experiment.

### (a) Short bouts are missed
Suppose a bout lasts $D$ and fixes come every $\Delta$, with random phase.
- If $D < \Delta$: the probability that **any** fix falls inside the bout is
  $D/\Delta$. With travelling bouts of mean ~13 min (rules) and $\Delta = 60$
  min, roughly $13/60 \approx 22\%$ of bouts get even one fix.
- If bout lengths are geometric (Markov chain, [[Theory 08 - Markov chains and agent-based models|note 8]]) with
  $P(\text{stay}) = q$ per 5 min, mean bout $= 1/(1-q)$ steps. Rules:
  $q_T = 0.618 \Rightarrow 2.6$ steps ≈ 13 min.

### (b) Steps mix states (the displacement integrates behaviour)
A coarse step is the **vector sum** of the fine steps it spans:

$$
\mathbf{D}_M[n] = \sum_{i=0}^{M-1} \big(\mathbf{p}[nM+i+1] - \mathbf{p}[nM+i]\big)
$$

A 60-min step that contains 10 min of flight and 50 min of foraging is one
number: it cannot be labelled "travelling" *and* "foraging".

### (c) Path shortening (chord vs. arc)
The coarse step length is a chord: $\lVert\mathbf{D}_M\rVert \le \sum \lVert\Delta\mathbf{p}\rVert$
(triangle inequality). How much is lost depends on tortuosity:
- **Directed travel** (small turns): displacement grows ~linearly with $M$,
  little is lost.
- **Tortuous foraging / random walk:** for uncorrelated directions,
  $\mathbb{E}\lVert\mathbf{D}_M\rVert^2 = \sum \mathbb{E}\,d_i^2$, so the
  displacement grows only like $\sqrt{M}$. For a **correlated random walk**
  with mean cosine of turning angle $c = \mathbb{E}[\cos\phi_{\text{turn}}]$
  (von Mises: $c = I_1(\kappa)/I_0(\kappa)$), the mean squared displacement
  after $M$ steps of constant length $d$ is (Kareiva & Shigesada 1983, simplified)

  $$
  \mathbb{E}\lVert\mathbf{D}_M\rVert^2 = M d^2\left[\frac{1+c}{1-c} - \frac{2c\,(1-c^{M})}{M(1-c)^2}\right]
  $$

  (between $M d^2$ for $c=0$ and $M^2 d^2$ for $c \to 1$).
- **Resting** (pure GPS noise): displacement does **not grow** with $M$ at all,
  it stays ~noise size.

### Consequence for thresholds (important)
A threshold in "metres per interval" does **not** scale linearly with the
interval. "Resting < 15 m per 5 min" is not "< 45 m per 15 min": resting stays
~noise, foraging grows ~$\sqrt{M}$ to ~$M$ depending on tortuosity, travel ~$M$.
Options in an experiment:
1. keep the 5-min thresholds in **speed** units (m/s) — simple but biased,
   since tortuous movement looks slower at coarse sampling;
2. **re-fit** the classifier (e.g. GMM) at each sampling rate — fair to each
   rate, but the class definitions drift;
3. report both. Whichever is chosen, state it explicitly.

## Topics

[[Interpolation]] · [[Markov chain]] · [[Random walk]] · [[Sampling and aliasing]]
