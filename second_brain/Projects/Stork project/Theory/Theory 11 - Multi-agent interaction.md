---
type: theory
subject: Stork project theory
---
# Theory 11 - Multi-agent interaction

Project: [[White stork GPS project]] · Proofs: [[Theory 11a - Proofs for note 11]]

**11 · Multi-agent interaction in the ABM**

Theory for the extension in `docs/ABM_INTERACTION_BRIEF.md`. Builds on note 8.

---

## 1. From independent agents to interacting agents

In the Day 7 model, each agent's track depends only on its own random draws:

$$
\text{track}_i = F(\text{parameters}, \text{seed}_i)
$$

With interaction, an agent's decisions depend on **other agents** and on a **shared environment** they change:

$$
\text{track}_i = F\big(\text{parameters}, \text{seed}_i, \{\text{track}_j\}_{j\ne i}, \text{environment}\big)
$$

That's what makes it a **multi-agent system**: outcomes such as group sizes, patch depletion and flight lengths are **emergent**: no single rule specifies them.

Two kinds of interaction:

| Type | Mechanism | In this model |
|---|---|---|
| **Indirect** (via the environment, "stigmergy") | agents change a shared resource, others respond to the change | foragers deplete patches; others avoid depleted patches |
| **Direct** (agent ↔ agent) | an agent responds to other agents' presence or behaviour | social attraction: patches with more storks are more attractive |

Biologically both are realistic for white storks: they forage in groups on fields, are attracted to other storks (local enhancement), and use social information, including during migration.

---

## 2. The environment: logistic regeneration with depletion

For patch $p$ with resource $R_p \in [0,1]$ and $n_p$ foragers:

$$
R_p(t+1) = R_p(t) + \underbrace{g\,R_p(1-R_p)}_{\text{logistic regrowth}} - \underbrace{c\,n_p R_p}_{\text{consumption}}
$$

- With no foragers, $R_p \to 1$ (carrying capacity).
- With $n$ foragers staying, the equilibrium is $R^* = 1 - \frac{c\,n}{g}$ (when $cn < g$), else 0: **the more storks, the poorer the patch**. That's competition.
- Small $R_p$ also regrows slowly (the $R_p$ factor): overexploited patches recover slowly, a classic consumer–resource feature.

---

## 3. Leaving a patch: a giving-up rule

$$
p_{\text{leave}} = p_0 + (1-p_0)\,(1-R_p)^{\gamma}
$$

Rich patch ($R_p \approx 1$): leave rarely, at base rate $p_0$. Depleted patch: leave almost surely. This is a simple version of the **marginal value theorem** (Charnov 1976): leave when the local gain rate drops below what's expected elsewhere. **Consequence:** foraging bouts are **no longer geometric**. Their length depends on patch quality and on how many others are there.

---

## 4. Choosing where to go: a weighted (softmax-like) choice

$$
P(p) = \frac{w_p}{\sum_{l} w_l}, \qquad
w_p = R_p^{\beta}\,(1 + \alpha\,n_p)\,e^{-d_p/\lambda_{\text{decay}}}
$$

Taking logs: $\log w_p = \beta\log R_p + \log(1+\alpha n_p) - d_p/\lambda_{\text{decay}}$. This is the form of a **step-selection / resource-selection function** used in movement ecology: a log-linear score of resource, social and distance terms.

- $\beta$: how strongly resources matter.
- $\alpha$: **social attraction**. $\alpha = 0$ = no direct interaction; large $\alpha$ → strong aggregation, possibly **herding** on a few patches (positive feedback: more storks → more attractive → more storks), limited by depletion (negative feedback). The balance of these two feedbacks is the interesting emergent dynamics.
- $\lambda_{\text{decay}}$: distance decay (km); small λ_decay → short commutes.

---

## 5. Emergent flight durations (why this targets the bout-length tail)

Travel now ends **on arrival**, so a bout lasts

$$
T_{\text{travel}} \approx \frac{d_{\text{target}}}{\bar v}
$$

Its distribution follows the **distances to chosen patches**, not a geometric law. With patches spread over ~10 km and $\bar v \approx 4$ m/s, flights last up to ~40 min with a shape set by geometry, distance decay and social choice. **Limit to state honestly:** local commuting doesn't create hours-long flights; the real 400-min bouts are **migration**, which this model doesn't include. So compare against **local (non-migration) real days**.

---

## 6. Bounded movement (home range)

Agents now return to patches and the roost, so the area used stays bounded. The ABM then has a **home range**, and coarse sampling of returning movement behaves differently from sampling a drifting random walk: the displacement over a long interval saturates at the commuting distance instead of growing like $\sqrt{t}$ (note 5).

---

## 7. Consequences for the experiment design

- **Agents are no longer independent:** they share patches. The unit of independence for confidence intervals becomes the **replicate environment** (a full run with its own seed), not the agent (note 9, pseudo-replication).
- **Truth is still known**, so the Day 8 accuracy machinery works unchanged.
- **Hypothesis to test:** longer, distance-determined flights and aggregation make travel bouts more regular and longer, so **the sampling-interval bias shrinks** compared with the memoryless model, moving towards the real-data result (≈ half the simulated bias).

---

## 8. ODD additions (design concepts that become relevant)

- **Interaction:** direct (social attraction via $n_p$), indirect (depletion).
- **Sensing:** agents know all patches' resources and occupancy (a strong simplification: real storks perceive only nearby patches, so a perception radius is a natural refinement).
- **Adaptation:** leaving and target choice respond to resources and others.
- **Emergence:** group sizes, patch use, flight-length distribution, home range.
- **Stochasticity:** all choices random with the probabilities above.
- **Collectives:** none explicitly (no flocks); groups emerge on patches.

---

## 9. Verification checks (what the tests should show)

- $\alpha = 0$ with unlimited resources reduces approximately to the baseline.
- Resource dynamics: deplete with foragers, recover without, stay in [0, 1].
- Travel duration ≈ distance / speed.
- Increasing α increases mean group size (a monotone, testable prediction).

---

## Try it

```python
import numpy as np
g, c = 0.05, 0.02
for n in (0, 1, 3, 5):
    R = 1.0
    for _ in range(500):
        R = np.clip(R + g*R*(1-R) - c*n*R, 0, 1)
    print(n, round(R, 3), "theory", max(0, 1 - c*n/g))
# target choice
R = np.array([1, .5, .9]); n = np.array([0, 4, 1]); d = np.array([2., 1., 6.])
for alpha in (0, 1, 3):
    w = R * (1 + alpha*n) * np.exp(-d/3); print(alpha, (w/w.sum()).round(2))
```

---

## Interview questions

- What makes your model a multi-agent system now?
- Direct vs indirect interaction: examples from your model?
- What positive and negative feedbacks are there, and what do they produce?
- Why are flight durations no longer geometric?
- Why does the unit of independence change, and what do you use instead?
- What does the interaction model still not explain? (Migration, the daily cycle.)
