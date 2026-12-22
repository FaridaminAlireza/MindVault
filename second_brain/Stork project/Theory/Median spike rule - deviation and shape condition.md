---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/2a_proofs_median_filter.md
part_of: "[[Theory 02a - Proofs for note 2]]"
tags: [stork-project/theory, level/2-core]
---
# Median spike rule - deviation and shape condition

From [[Theory 02a - Proofs for note 2]] (section: 8. The deviation and the shape condition)

Definitions ([[Theory 02 - Median filter and outliers|note 2]]): deviation from the running median
$e[n] = \operatorname{dist}(\mathbf p[n], \tilde{\mathbf p}[n])$; neighbour distance
$q[n] = \operatorname{dist}(\mathbf p[n-1], \mathbf p[n+1])$; flag if
$e[n] > 1\text{ km}$ **and** $e[n] > 3\,q[n]$.

### 8.1 Straight flight: $e = 0$, never flagged
By Corollary 4a, $\tilde{\mathbf p}[n] = \mathbf p[n]$, so $e[n] = 0$. ∎

### 8.2 A 90° turn: $e = 0$, never flagged
Equal steps of length $d$ east, then north. Positions (in units of $d$):
$(-2,0), (-1,0), (0,0), (0,1), (0,2)$, corner at the centre.
1. East coordinates: $-2, -1, 0, 0, 0$ → monotone → median $0$.
2. North coordinates: $0, 0, 0, 1, 2$ → monotone → median $0$.
3. $\tilde{\mathbf p} = (0,0) = \mathbf p[n]$, so $e = 0$.
For the next point (window $(-1,0),(0,0),(0,1),(0,2),(0,3)$): east
$-1,0,0,0,0$ → 0; north $0,0,1,2,3$ → 1; $\tilde{\mathbf p} = (0,1) = \mathbf p[n]$. ∎

**Careful: this depends on the axes** (Section 8.5). The same 90° turn, rotated so the
bird flies north-east and then north-west, gives positions (units of
$d/\sqrt2$) $(-2,-2), (-1,-1), (0,0), (-1,1), (-2,2)$:
1. East: $-2,-1,0,-1,-2$ → median $-1$ (not monotone).
2. North: $-2,-1,0,1,2$ → median $0$.
3. $\tilde{\mathbf p} = (-1, 0)$: $e = d/\sqrt2 \approx 0.71\,d$ (no longer 0).
4. Neighbours $(-1,-1)$ and $(-1,1)$: $q = \sqrt2\,d \approx 1.41\,d$, so $3q \approx 4.2\,d > e$.
5. The shape condition fails → **not flagged**. ∎

So a 90° turn can give $e > 0$ in some orientations, but the **shape
condition** protects it in every orientation. This is why the rule needs both
parts, not just a deviation threshold (Day 3: a plain 500 m threshold
flagged 3,921 real flight turns).

### 8.3 An isolated spike: flagged
Bird still at $\mathbf 0$ (all good fixes $\approx \mathbf 0$), one bad fix at distance
$D$.
1. Lemma 2: $\tilde{\mathbf p}[n] \approx \mathbf 0$, so $e[n] \approx D$.
2. Neighbours both $\approx \mathbf 0$, so $q[n] \approx 0$ (GPS noise, metres).
3. For $D > 1$ km: $e > 1$ km and $e \gg 3q$ → flagged. ∎

If the bird is moving at speed $v$ with step $d = v\Delta t$:
1. Triangle inequality (P-h) through the middle (true) position $\mathbf p^{\text{true}}[n]$:
   $q = \lVert\mathbf p[n-1] - \mathbf p[n+1]\rVert \le \lVert\mathbf p[n-1] - \mathbf p^{\text{true}}[n]\rVert + \lVert\mathbf p^{\text{true}}[n] - \mathbf p[n+1]\rVert \le d + d = 2d$.
2. The shape condition $e > 3q$ then certainly holds when $e > 3\cdot2d = 6d$.
3. With $e \approx D$, the spike is flagged when $D \gtrsim \max(1\,\text{km}, 6d)$: the shape
   condition scales with the bird's own movement, which is why it protects
   real flight.

### 8.4 A U-turn (180°) in flight: wrongly flagged (the known limitation)
Steps of length $d$ east, then back west. Positions:
$(-2,0), (-1,0), (0,0), (-1,0), (-2,0)$, tip at the centre.
1. East coordinates: $-2, -1, 0, -1, -2$ → sorted $-2,-2,-1,-1,0$ → median $-1$.
2. North coordinates are all 0 → median 0. So $\tilde{\mathbf p} = (-1, 0)$, and
   $e = \lVert(0, 0) - (-1, 0)\rVert = 1$ unit $= d$ (tip to median).
3. Neighbours are both at $(-1,0)$: $q = 0$.
4. Shape condition $e > 3q = 0$ holds; deviation condition holds if $d > 1$ km.
5. A flight step of 1–3 km per 5 min reversing within one fix **is flagged**. ∎
This proves the limitation stated in [[Theory 02 - Median filter and outliers|note 2]] and PROJECT_LOG Day 3. It's rare
for storks (soaring turns are gradual at 5-min resolution).

### 8.5 Component-wise median is not rotation-invariant (caveat)
Medians of $x$ and $y$ separately depend on the axis directions: rotating the
coordinate system can change $\tilde{\mathbf p}$ (a "true" spatial median would
minimise $\sum \lVert \mathbf p_i - \mathbf c\rVert$, the **geometric median**, which has no
closed form). For a **detector** this is acceptable: straight paths (Section 8.1) and isolated
spikes (Section 8.3) behave the same in any axes, and turns are protected by the
shape condition in any axes (Section 8.2).

## Topics

[[Median filter (topic)]] · [[Thresholds and outliers]]
