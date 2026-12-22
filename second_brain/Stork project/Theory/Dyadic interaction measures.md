---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/12_social_interaction_and_proximity.md
part_of: "[[Theory 12 - Social interaction and proximity]]"
tags: [stork-project/theory, level/2-core]
---
# Dyadic interaction measures

From [[Theory 12 - Social interaction and proximity]] (section: 3. Measures (for a pair, or "dyad", a and b))

### 3.1 Distance time series
$$
D_{ab}(t) = \operatorname{haversine}\big(\mathbf p_a(t), \mathbf p_b(t)\big)
$$
for every grid time $t$ where both have a position. Plot it over the year:
together in the nest area → separating → (maybe) migrating together → winter.

### 3.2 Proximity index
Share of simultaneous fixes within a contact distance $\delta$:
$$
\text{Prox}_{ab}(\delta) = \frac{1}{n}\sum_{t} \mathbb 1\big(D_{ab}(t) < \delta\big)
$$
Choose $\delta$ by biology and noise: < ~20 m is within GPS error (two fixes each
± 5–8 m); 100 m ≈ same field; 1 km ≈ same area / same thermal.

### 3.3 Coefficient of sociality (Kenward et al.)
Compares observed simultaneous distances with distances between **all** fix
pairs (what you'd expect if timing didn't matter):
$$
C_s = \frac{D_E - D_O}{D_E + D_O}, \qquad
D_O = \overline{D_{ab}(t)}, \quad D_E = \overline{\lVert\mathbf p_a(t) - \mathbf p_b(t')\rVert}_{\text{all } t, t'}
$$
$C_s > 0$: closer than expected (attraction); $< 0$: avoidance; ≈ 0: independent.

### 3.4 Dynamic interaction index DI (Long & Nelson 2013)
Uses simultaneous **steps** (segments), not just positions. With step vectors of
length $d_a, d_b$ and directions $\beta_a, \beta_b$:
$$
\text{DI}_\theta(t) = \cos\big(\beta_a(t) - \beta_b(t)\big), \qquad
\text{DI}_d(t) = 1 - \frac{\lvert d_a(t) - d_b(t)\rvert}{d_a(t) + d_b(t)}
$$
$$
\text{DI} = \frac1n\sum_t \text{DI}_\theta(t)\,\text{DI}_d(t) \in [-1, 1]
$$
Near 1: moving in the same direction at the same speed (cohesive movement).
Only meaningful when both steps are above GPS noise (use the 50 m rule from
[[Theory 01 - Signals and variables|note 1]] for directions).

### 3.5 Leader–follower: time-lagged directional correlation
Signal processing applied to two birds (Nagy et al. 2010 used it for pigeon
flocks; Flack et al. 2018 for storks). With unit velocity vectors
$\hat{\mathbf v}_a(t)$:
$$
C_{ab}(\tau) = \big\langle \hat{\mathbf v}_a(t)\cdot\hat{\mathbf v}_b(t+\tau) \big\rangle_t, \qquad
\tau^*_{ab} = \arg\max_\tau C_{ab}(\tau)
$$
This is a **cross-correlation** ([[Theory 03 - Convolution and LTI systems|note 3]]'s convolution with a flipped signal).
$\tau^* > 0$: b copies a's direction $\tau$ later, so **a leads**.
**Caveat:** at 5-min sampling, lags are multiples of 5 min. Leadership in
flocks happens at seconds (Flack et al. used 1 Hz data). At 5 min this can
only capture "who **departs** first" (e.g. at migration onset), not flight
leadership.

### 3.6 Behavioural synchrony
Using the classified states $z_a(t), z_b(t)$ ([[Theory 07 - Statistical classification|notes 7]], 9):
$$
S_{ab} = \frac{P(z_a = T,\ z_b = T)}{P(z_a = T)\,P(z_b = T)}
$$
$S > 1$: they travel at the same time more often than chance. Add a distance
condition (both travelling **and** within 1 km) for "flying together".

### 3.7 Social network
Birds = nodes, edge weight = $\text{Prox}_{ab}$ or $C_s$. Node **strength**
(sum of weights) = how social a bird is. With ≤ 10 birds this is descriptive,
but it reuses graph analysis (your thesis on network comparison) directly:
compare the summer network with the migration network.

## Topics

[[Behaviour classification]] · [[Convolution]] · [[GPS noise]]
