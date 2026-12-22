---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/2a_proofs_median_filter.md
part_of: "[[Theory 02a - Proofs for note 2]]"
tags: [stork-project/theory, level/1-foundation]
---
# Prerequisites for proofs 2a

From [[Theory 02a - Proofs for note 2]] (section: 0. Prerequisites)

**P-a. Order statistics.** Sort $m$ numbers $x_1..x_m$ increasingly:
$x_{(1)} \le x_{(2)} \le \dots \le x_{(m)}$. $x_{(j)}$ is the **$j$-th order
statistic** (the $j$-th smallest).

**P-b. Median of an odd count.** For $m = 2k+1$ values,
$\operatorname{median} = x_{(k+1)}$: exactly $k$ values are at or below it on
one side and $k$ at or above it on the other.

**P-c. Counting characterisation** (used in most proofs). For $m = 2k+1$ values
and a number $c$:
- if **at least $k+1$** values are $\le c$, then $\operatorname{median} \le c$;
- if **at least $k+1$** values are $\ge c$, then $\operatorname{median} \ge c$.

*Proof.* If $k+1$ values are $\le c$, then the $k+1$ smallest values are all
$\le c$ (the smallest $k+1$ can't be larger than those $k+1$ values). So
$x_{(k+1)} \le c$. The second claim is symmetric. ∎

**P-d. Linear system** ([[Theory 03 - Convolution and LTI systems|note 3]]): $\mathcal T\{a s_1 + b s_2\} = a\mathcal T\{s_1\} + b\mathcal T\{s_2\}$
for all signals and constants. To show a system is **not** linear, one
counterexample suffices.

**P-e. Monotone sequence.** Non-decreasing: $x_1 \le x_2 \le \dots$;
non-increasing: $x_1 \ge x_2 \ge \dots$ Constant sequences are both.

**P-f. Median filter** (window $2k+1$, here $k = 2$):
$\tilde x[n] = \operatorname{median}\{x[n-k], \dots, x[n+k]\}$, applied to
latitude and longitude **separately** (component-wise).

**P-g. Distances.** Great-circle distance (haversine, [[Theory 01 - Signals and variables|note 1]]). For the short
distances in this note (≤ tens of km), a local flat (equirectangular)
approximation $\Delta x = R\cos\varphi_{\text{lat}}\,\Delta\lambda_{\text{long}}$, $\Delta y = R\,\Delta\varphi_{\text{lat}}$ is accurate
enough to reason with, so we argue in a local $(x, y)$ plane in metres.

**P-h. Triangle inequality.** $\lVert \mathbf a - \mathbf c\rVert \le \lVert \mathbf a - \mathbf b\rVert + \lVert \mathbf b - \mathbf c\rVert$.

## Topics

[[Distance on a sphere]]
