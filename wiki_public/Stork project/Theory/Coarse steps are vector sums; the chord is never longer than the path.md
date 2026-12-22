---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/5a_proofs_resampling_aliasing.md
part_of: "[[Theory 05a - Proofs for note 5]]"
tags: [stork-project/theory, level/2-core]
---
# Coarse steps are vector sums; the chord is never longer than the path

From [[Theory 05a - Proofs for note 5]] (section: 4. Coarse steps are vector sums; the chord is never longer than the path)

![[chord_vs_path.png|560]]
*Figure: A tortuous path sampled at every fix (grey) and at every 6th fix (red): each coarse step is a chord, never longer than the path it replaces, so measured distance and speed shrink as the interval grows.*

**Claim.** A coarse step is the sum of the fine steps it spans, and its length
is at most their total length.
**Proof.**
1. Fine steps: $\Delta\mathbf p_i = \mathbf p[nM + i + 1] - \mathbf p[nM + i]$, $i = 0, \dots, M-1$.
2. Add them; neighbouring terms cancel (telescoping). For $M = 3$:
   $(\mathbf p_1 - \mathbf p_0) + (\mathbf p_2 - \mathbf p_1) + (\mathbf p_3 - \mathbf p_2) = \mathbf p_3 - \mathbf p_0$.
   In general $\sum_{i=0}^{M-1}\Delta\mathbf p_i = \mathbf p[(n+1)M] - \mathbf p[nM] = \mathbf D_M[n]$.
3. Triangle inequality (length of a sum ≤ sum of lengths):
   $\lVert\mathbf D_M\rVert = \big\lVert\sum_i\Delta\mathbf p_i\big\rVert \le \sum_i\lVert\Delta\mathbf p_i\rVert$,
   with equality iff all fine steps point the same way. ∎

**Example:** three 100 m steps east, north, east: path 300 m, chord
$\sqrt{200^2 + 100^2} = 224$ m. So coarse sampling can only **under**-estimate path
length and speed, and more so for tortuous movement.
