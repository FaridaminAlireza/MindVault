---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/1_signals_and_variables.md
part_of: "[[Theory 01 - Signals and variables]]"
tags: [stork-project/theory, level/1-foundation]
---
# Why angles are special (circular signals)

From [[Theory 01 - Signals and variables]] (section: 3. Why angles are special (circular signals))

Angles live on a circle: $179°$ and $-179°$ are 2° apart, not 358°. So:
- never average angles directly; average unit vectors instead:

  $\bar{\mathbf{u}} = \frac{1}{N}\sum (\cos\phi_{\text{turn},n}, \sin\phi_{\text{turn},n})$,
  
  mean direction $= \operatorname{atan2}(\bar u_y, \bar u_x)$,
  
  **mean resultant length**
  $\bar R = \lVert\bar{\mathbf{u}}\rVert \in [0,1]$ (1 = all the same direction);
- differences must be wrapped;
- distributions on angles use the **von Mises** family ([[Theory 07 - Statistical classification|note 7]]).

## Topics

[[Angles and bearings]] · [[Behaviour classification]] · [[Circular statistics]]
