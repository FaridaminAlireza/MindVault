---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/11_multi_agent_interaction.md
part_of: "[[Theory 11 - Multi-agent interaction]]"
tags: [stork-project/theory, level/2-core]
---
# Choosing where to go - a weighted (softmax-like) choice

From [[Theory 11 - Multi-agent interaction]] (section: 4. Choosing where to go: a weighted (softmax-like) choice)

$$
P(p) = \frac{w_p}{\sum_{l} w_l}, \qquad
w_p = R_p^{\beta}\,(1 + \alpha\,n_p)\,e^{-d_p/\lambda_{\text{decay}}}
$$
Taking logs: $\log w_p = \beta\log R_p + \log(1+\alpha n_p) - d_p/\lambda_{\text{decay}}$. This is the
form of a **step-selection / resource-selection function** used in movement
ecology: a log-linear score of resource, social and distance terms.
- $\beta$: how strongly resources matter.
- $\alpha$: **social attraction**. $\alpha = 0$ = no direct interaction;
  large $\alpha$ → strong aggregation, possibly **herding** on a few patches
  (positive feedback: more storks → more attractive → more storks), limited
  by depletion (negative feedback). The balance of these two feedbacks is
  the interesting emergent dynamics.
- $\lambda_{\text{decay}}$: distance decay (km); small λ_decay → short commutes.

## Topics

[[Agent-based models]]
