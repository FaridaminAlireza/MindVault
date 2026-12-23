---
type: theory
subject: Stork project theory
---
# Theory 11a - Proofs for note 11

Project: [[White stork GPS project]] · Main note: [[Theory 11 - Multi-agent interaction]]

**11a · Proofs for note 11 (resource dynamics, giving-up rule, patch choice)**

Uses 8a Section 3 (geometric bouts). Every proof writes out each step, followed by a numeric check.

---

## 0. Prerequisites (review)

- **The model (note 11).** Each patch has a resource level $R \in [0, 1]$ that grows logistically and is eaten by the $n$ storks on it:

  $$\dot R = f(R) = g\,R(1 - R) - c\,n\,R,$$

  $g$ = regrowth rate, $c$ = consumption per stork (per step). Storks leave a patch with probability $p_{\text{leave}}(R) = p_0 + (1 - p_0)(1 - R)^\gamma$ per step and choose a new patch $p$ with probability $P(p) = w_p/\sum_lw_l$, $w_p = R_p^\beta(1 + \alpha n_p)e^{-d_p/\lambda_{\text{decay}}}$.

- **Fixed points and stability (1-D).** For $\dot R = f(R)$, a fixed point $R^*$ has $f(R^*) = 0$ (no change). Near it, write $R = R^* + \epsilon$; first-order Taylor (1a Section 0): $\dot\epsilon = f(R^* + \epsilon) \approx f(R^*) + f'(R^*)\epsilon = f'(R^*)\epsilon$. So $\epsilon$ shrinks if $f'(R^*) < 0$ (**stable**) and grows if $f'(R^*) > 0$ (**unstable**).
- **Discrete-time version.** The simulation updates $R_{t+1} = R_t + f(R_t)$ every 5 min. Near $R^*$: $\epsilon_{t+1} = \epsilon_t + f'(R^*)\epsilon_t = (1 + f'(R^*))\epsilon_t$, so $\epsilon$ shrinks iff $\lvert 1 + f'(R^*)\rvert < 1$.
- **Log-linear (softmax-type) choice:** $P(p) = \frac{w_p}{\sum_lw_l}$ with all $w_p > 0$; then $\frac{P(p)}{P(l)} = \frac{w_p}{w_l}$.

---

## 1. Equilibrium resource level with $n$ foragers

**Fixed points.**

1. Factor $R$ out of both terms: $f(R) = gR(1 - R) - cnR = R\,\big[g(1 - R) - cn\big]$.
2. A product is 0 iff a factor is 0: either $R = 0$, or $g(1 - R) - cn = 0$.
3. Solve the second: $g - gR = cn$ ⇒ $gR = g - cn$ ⇒ $R^* = 1 - \frac{cn}{g}$. It is a valid level ($R^* > 0$) only when $cn < g$. ∎

**Stability.**

1. Expand $f$: $f(R) = gR - gR^2 - cnR$, so $f'(R) = g - 2gR - cn$.
2. At $R^* = 1 - \frac{cn}{g}$: $2gR^* = 2g - 2cn$, so $f'(R^*) = g - (2g - 2cn) - cn = -g + cn = cn - g$. When $cn < g$ this is negative: **stable**.
3. At $R = 0$: $f'(0) = g - cn$. Positive (unstable) if $cn < g$; negative (stable) if $cn > g$. ∎

So: few foragers → the patch settles at $R^* = 1 - cn/g$, lower with more storks (**competition**); too many ($cn > g$) → the only stable state is $R = 0$: the patch is **exhausted**.

**Discrete-time check.** $\lvert 1 + f'(R^*)\rvert = \lvert 1 - (g - cn)\rvert < 1$ ⇔ $0 < g - cn < 2$. Fine for small $g$; with large $g$ the 5-min update could overshoot and oscillate, so keep $g$ small.

**Numbers** (note 11's Try-it, $g = 0.05$, $c = 0.02$):

| $n$ | $R^* = 1 - 0.02n/0.05$ | $f'(R^*) = 0.02n - 0.05$ | $\lvert 1 + f'\rvert$ | Outcome |
|---|---|---|---|---|
| 0 | 1.0 | −0.05 | 0.95 | full patch |
| 1 | 0.6 | −0.03 | 0.97 | stable at 0.6 |
| 2 | 0.2 | −0.01 | 0.99 | stable at 0.2 (slow) |
| 3 | −0.2 (invalid) | — | — | $cn = 0.06 > g$: exhausted |

Iterating the 5-min update from $R = 1$ with $n = 1$ settles at 0.600 ✓.

---

## 2. Giving-up rule

**Claim.** $p_{\text{leave}}(R) = p_0 + (1 - p_0)(1 - R)^\gamma$ (with $0 \le p_0 \le 1$, $\gamma > 0$) is a probability that rises as the patch empties. **Proof.**

1. Endpoints: $R = 1$: $(1 - 1)^\gamma = 0$, so $p_{\text{leave}} = p_0$. $R = 0$: $(1 - 0)^\gamma = 1$, so $p_{\text{leave}} = p_0 + 1 - p_0 = 1$.
2. In between, $0 \le (1 - R)^\gamma \le 1$, so $p_0 \le p_{\text{leave}} \le 1$: a valid probability.
3. Derivative (chain rule, inner derivative $-1$): $\frac{dp_{\text{leave}}}{dR} = (1 - p_0)\cdot\gamma(1 - R)^{\gamma-1}\cdot(-1) = -\gamma(1 - p_0)(1 - R)^{\gamma-1} \le 0$. So leaving becomes more likely as $R$ falls. ∎

**Bout length.** If $R$ changes slowly, each step is a stay with probability $1 - p_{\text{leave}}(R)$, so the foraging bout is geometric (8a Section 3) with mean $\frac{1}{p_{\text{leave}}(R)}$ steps. **Example** ($p_0 = 0.05$, $\gamma = 2$):

| $R$ | $p_{\text{leave}} = 0.05 + 0.95(1 - R)^2$ | Mean bout (steps) |
|---|---|---|
| 0.9 | $0.05 + 0.95(0.01) = 0.0595$ | 16.8 |
| 0.5 | $0.05 + 0.95(0.25) = 0.2875$ | 3.5 |
| 0.1 | $0.05 + 0.95(0.81) = 0.8195$ | 1.2 |

Short in poor patches, long in rich ones. Over patches of different quality the bout lengths are a mixture of geometrics with different means, which is **not** geometric (heavier-tailed): one way the model departs from the Markov baseline.

---

## 3. Patch choice

**Claims and proofs.**

1. **Valid probabilities:** each $w_p > 0$ when $R_p > 0$ (a product of positive factors), so each $P(p) = w_p/\sum_lw_l$ is between 0 and 1, and $\sum_pP(p) = \sum_pw_p/\sum_lw_l = 1$.
2. **Log-odds are additive.** $\frac{P(p)}{P(l)} = \frac{w_p}{w_l}$ (the denominators cancel). Take logs and use $\log(xyz) = \log x + \log y + \log z$:

   $$\log\frac{P(p)}{P(l)} = \log w_p - \log w_l = \beta\log\frac{R_p}{R_l} + \log\frac{1 + \alpha n_p}{1 + \alpha n_l} - \frac{d_p - d_l}{\lambda_{\text{decay}}},$$

   since $\log w_p = \beta\log R_p + \log(1 + \alpha n_p) - d_p/\lambda_{\text{decay}}$. ∎ Each effect adds its own term.

3. **α = 0** gives $1 + \alpha n = 1$ for every patch: the social term drops out and choice ignores occupancy.
4. **Positive feedback:** $\frac{\partial\log w_p}{\partial n_p} = \frac{\alpha}{1 + \alpha n_p} > 0$ for $\alpha > 0$: each arriving stork raises the patch's attractiveness. **Negative feedback** comes from Section 1: more storks lower $R^*$, which lowers $R_p^\beta$. Group size is set by the balance.

**Example** ($\beta = 1$, $\alpha = 0.5$, $\lambda_{\text{decay}} = 3$ km): patch 1 has $R = 0.8$, 2 storks, 2 km away; patch 2 has $R = 0.4$, no storks, 1 km away. $w_1 = 0.8\times(1 + 0.5\times2)\times e^{-2/3} = 0.8\times2\times0.513 = 0.821$; $w_2 = 0.4\times1\times e^{-1/3} = 0.4\times0.717 = 0.287$. $P(1) = \frac{0.821}{0.821 + 0.287} = 0.741$. Log-odds by Claim 2: $\log2 + \log2 - \frac{2 - 1}{3} = 0.693 + 0.693 - 0.333 = 1.053$, and $e^{1.053} = 2.87 = w_1/w_2$ ✓.

---

## 4. Flight duration from distance

**Claim.** A flight to a target at distance $d$ at speed $v$ lasts $\lceil d/(v\Delta t)\rceil$ steps of length $\Delta t$. **Proof.** Each step covers $v\Delta t$; after $s$ steps the distance covered is $s\,v\Delta t$, which first reaches $d$ when $s \ge d/(v\Delta t)$, i.e. $s = \lceil d/(v\Delta t)\rceil$ (round up). ∎ So the travel-bout distribution is the distribution of $d/v$ over the chosen targets, **not** geometric (8a Section 3). **Example:** $d = 20$ km, $v = 4$ m/s, $\Delta t = 300$ s: $20000/(4\times300) = 16.7$ → 17 steps = 85 min (83 min of actual flight). Hours-long bouts need migration distances, which this model doesn't include.

---

## Exercises

1. For $g = 0.05$, $c = 0.02$, find the largest $n$ with $R^* > 0.1$.
2. Show that if all patches have equal $R$ and $d$, then $P(p) \propto 1 + \alpha n_p$.
