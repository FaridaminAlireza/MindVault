---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/1_signals_and_variables.md
part_of: "[[Theory 01 - Signals and variables]]"
tags: [stork-project/theory, level/1-foundation]
---
# Signals as noise + truth

From [[Theory 01 - Signals and variables]] (section: 4. Signals as noise + truth)

A useful model for every derived signal:

$$
\mathbf{p}_{\text{obs}}[n] = \mathbf{p}_{\text{true}}[n] + \boldsymbol{\varepsilon}[n],
\qquad \lVert\boldsymbol{\varepsilon}\rVert \sim \text{a few metres}
$$

For a still bird, $\mathbf{p}_{\text{true}}$ is constant, so
$d[n] = \lVert\boldsymbol{\varepsilon}[n+1] - \boldsymbol{\varepsilon}[n]\rVert$:
**pure noise**. That is the ~3 m mode of the step-length histogram, and why
"resting" is defined as $d < 15$ m (≈ 2× accuracy). It also explains why
turning angles of tiny steps are meaningless: the direction of a noise vector
is uniform.

## Topics

[[Angles and bearings]] · [[Histogram]]
