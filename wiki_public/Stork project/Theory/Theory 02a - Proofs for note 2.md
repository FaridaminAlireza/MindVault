---
type: theory
subject: Stork project theory
---
# Theory 02a - Proofs for note 2

Project: [[White stork GPS project]] · Main note: [[Theory 02 - Median filter and outliers]]

**2a · Proofs for note 2 (median filter and outlier rules)**

Step-by-step derivations of every formula and claim in `2_median_filter_and_outliers.md`. Read Section 0 first; each proof lists what it uses and writes out each step.

---

## 0. Prerequisites

**P-a. Order statistics.** Sort $m$ numbers $x_1..x_m$ increasingly: $x_{(1)} \le x_{(2)} \le \dots \le x_{(m)}$. $x_{(j)}$ is the **$j$-th order statistic** (the $j$-th smallest).

**P-b. Median of an odd count.** For $m = 2k+1$ values, $\operatorname{median} = x_{(k+1)}$: exactly $k$ values are at or below it on one side and $k$ at or above it on the other.

**P-c. Counting characterisation** (used in most proofs). For $m = 2k+1$ values and a number $c$:

- if **at least $k+1$** values are $\le c$, then $\operatorname{median} \le c$;
- if **at least $k+1$** values are $\ge c$, then $\operatorname{median} \ge c$.

*Proof.* If $k+1$ values are $\le c$, then the $k+1$ smallest values are all $\le c$ (the smallest $k+1$ can't be larger than those $k+1$ values). So $x_{(k+1)} \le c$. The second claim is symmetric. ∎

**P-d. Linear system** (note 3): $\mathcal T\{a s_1 + b s_2\} = a\mathcal T\{s_1\} + b\mathcal T\{s_2\}$ for all signals and constants. To show a system is **not** linear, one counterexample suffices.

**P-e. Monotone sequence.** Non-decreasing: $x_1 \le x_2 \le \dots$; non-increasing: $x_1 \ge x_2 \ge \dots$ Constant sequences are both.

**P-f. Median filter** (window $2k+1$, here $k = 2$): $\tilde x[n] = \operatorname{median}\{x[n-k], \dots, x[n+k]\}$, applied to latitude and longitude **separately** (component-wise).

**P-g. Distances.** Great-circle distance (haversine, note 1). For the short distances in this note (≤ tens of km), a local flat (equirectangular) approximation $\Delta x = R\cos\varphi_{\text{lat}}\,\Delta\lambda_{\text{long}}$, $\Delta y = R\,\Delta\varphi_{\text{lat}}$ is accurate enough to reason with, so we argue in a local $(x, y)$ plane in metres.

**P-h. Triangle inequality.** $\lVert \mathbf a - \mathbf c\rVert \le \lVert \mathbf a - \mathbf b\rVert + \lVert \mathbf b - \mathbf c\rVert$.

---

## 1. Why a median is robust: it minimises absolute deviation

*Uses: P-a, P-b.*

**Claim.** For values $x_1..x_m$ ($m$ odd), the function $f(c) = \sum_i \lvert x_i - c\rvert$ is minimised at $c = \operatorname{median}$. (The mean minimises $\sum_i (x_i - c)^2$ instead.)

**Proof.**

1. $f$ is continuous and piecewise linear; between data points its slope is $f'(c) = \#\{x_i < c\} - \#\{x_i > c\}$ (each term $\lvert x_i - c\rvert$ has slope $+1$ if $x_i < c$, $-1$ if $x_i > c$).
2. For $c < x_{(k+1)}$: at most $k$ values are below $c$ and at least $k+1$ above, so $f'(c) \le k - (k+1) < 0$: $f$ decreases.
3. For $c > x_{(k+1)}$: at least $k+1$ below, at most $k$ above, so $f'(c) > 0$: $f$ increases.
4. Hence the minimum is at $c = x_{(k+1)}$, the median. ∎

**Why this means robustness.** In $\sum (x_i - c)^2$ one huge $x_i$ dominates, pulling the mean towards it. In $\sum \lvert x_i - c\rvert$ each point only "votes" with slope ±1 regardless of how far away it is, so a single extreme value can't move the minimiser past the middle of the data.

**Mean comparison.** Changing one value by $\Delta$ moves the mean of $m$ values by exactly $\Delta / m$, without limit as $\Delta \to \infty$. The median moves at most to a neighbouring order statistic (Lemma 2), however large $\Delta$ is.

---

## 2. Lemma: with at most $k$ outliers, the median stays among the good values

*Uses: P-c.*

**Claim.** In a window of $2k+1$ values, suppose at most $k$ are outliers (any values) and the rest are "good". Let $g_{\min}, g_{\max}$ be the smallest and largest good values. Then

$$
g_{\min} \le \operatorname{median} \le g_{\max}.
$$

**Proof.**

1. There are at least $2k+1-k = k+1$ good values.
2. All good values are $\le g_{\max}$, so at least $k+1$ values are $\le g_{\max}$. By P-c, median $\le g_{\max}$.
3. All good values are $\ge g_{\min}$, so at least $k+1$ values are $\ge g_{\min}$. By P-c, median $\ge g_{\min}$. ∎

**Corollary 2a (isolated spikes are removed).** If the good values in a window are (nearly) equal, say all $\approx g$, then the median $\approx g$: the outliers have **no** effect. In particular a **single** spike ($1 \le k$) or two consecutive spikes ($2 \le k$, with $k = 2$) are removed.

**Corollary 2b (bounded influence).** Even when the good values vary, the filtered value can't leave the range of the good values in the window, no matter how extreme the outliers are. (The median's **breakdown point** is ~50 %: you must corrupt more than half the window to move it arbitrarily.)

---

## 3. A run of $k+1$ outliers survives

*Uses: P-c.*

**Claim.** If $k+1$ consecutive samples are outliers all $\ge B$ (e.g. a GPS excursion far to the north), and the window is centred on the middle one, then $\operatorname{median} \ge B$: the filter keeps the outlier.

**Proof.**

1. The window of $2k+1$ values contains those $k+1$ outliers, all $\ge B$.
2. So at least $k+1$ values are $\ge B$.
3. By P-c, median $\ge B$. ∎

*Example* ($k = 2$, note 2's Try-it `[0,1,2,40,41,42,6,7]`): the window centred on 41 is $(2, 40, 41, 42, 6)$; sorted $(2, 6, 40, 41, 42)$; median (3rd value) = 40, an outlier: the excursion survives.

**For this project ($k = 2$):** 3 consecutive bad fixes in one direction survive the window-5 median. That's exactly the multi-fix excursion found on Day 5 (pairs and triples of bad fixes 14–37 km away), and why the **excursion rule** was added. (Note 2's Try-it: `[0,1,2,40,41,42,6,7]` keeps 40–42.)

---

## 4. Monotone signals pass unchanged

*Uses: P-a, P-b, P-e.*

**Claim.** If the window $x[n-k], \dots, x[n+k]$ is monotone, then $\tilde x[n] = x[n]$.

**Proof.**

1. Non-decreasing case: the window is already sorted, so $x_{(j)} = x[n-k+j-1]$.
2. The median is $x_{(k+1)} = x[n-k+k] = x[n]$.
3. Non-increasing case: sorting reverses the window; the middle element is still position $k+1$ from either end, i.e. $x[n]$. ∎

**Corollary 4a (straight, constant-velocity movement).** If the bird moves in a straight line at any speed profile that doesn't reverse direction along each axis, then $x[n]$ (east) and $y[n]$ (north) are each monotone over the window (possibly constant), so the component-wise median returns the point itself. Real flight segments are therefore never altered, however fast.

---

## 5. Edges (steps) are preserved

*Uses: P-c.*

**Claim.** Let $x[n] = a$ for $n < n_0$ and $x[n] = b$ for $n \ge n_0$ (a step, e.g. a sudden change of position level). Then $\tilde x[n] = x[n]$ for all interior $n$.

**Proof.**

1. Take $n < n_0$. The window $n-k..n+k$ contains $b$'s only at indices $n_0..n+k$: at most $(n+k) - n_0 + 1 \le k$ of them (since $n \le n_0 - 1$).
2. So at least $k+1$ values equal $a$. By P-c (both directions), the median is $\le a$ and $\ge a$, i.e. $= a = x[n]$.
3. Take $n \ge n_0$. Symmetrically at most $k$ values are $a$, at least $k+1$ are $b$, so the median $= b$. ∎

(Compare the moving average, which turns the step into a ramp of length $2k+1$: note 3.)

---

## 6. The median filter is not linear (but is time-invariant)

*Uses: P-d.*

**Not linear.** One counterexample ($k = 1$, window 3, centre value):

- $s_1 = (0, 0, 1)$ → median 0.
- $s_2 = (0, 1, 0)$ → median 0.
- $s_1 + s_2 = (0, 1, 1)$ → median 1.

$\operatorname{med}(s_1 + s_2) = 1 \ne 0 = \operatorname{med}(s_1) + \operatorname{med}(s_2)$. ∎

**Time-invariant.** The rule "median of the window centred at $n$" uses only relative positions $n-k..n+k$. Shifting the input by $n_0$ shifts every window by $n_0$, so the output shifts by $n_0$. ∎

**Consequence (note 3).** Time-invariant but nonlinear ⇒ **no impulse response, no frequency response, no convolution form**. Its effect must be analysed directly (as in Sections 2–5), not with Fourier tools. Its "impulse response" is zero (Lemma 2: a single impulse is removed), yet it doesn't map every signal to zero (Section 4).

---

## 7. Mean vs median on a spike (the worked example)

![[median_vs_mean_spike.png]]

*Figure: The worked example x = [0, 0, 0, 50, 0, 0, 0]: the window-5 median returns all zeros (the spike is never the middle value), while the moving average spreads it into five samples of 10 (zero-padded ends).*

*Uses: convolution (note 3).*

**Moving average** with $h[m] = \frac{1}{2k+1}$ for $m = -k..k$, applied to a spike $s[n] = A\,\delta[n - n_0]$ (height $A$ at $n_0$, 0 elsewhere):

1. Convolution (3a Section 1 form): $y[n] = \sum_m h[m]\,s[n - m] = \sum_m h[m]\,A\,\delta[n - m - n_0]$.
2. $\delta[n - m - n_0] = 1$ only when $m = n - n_0$; every other term is 0.
3. So $y[n] = A\,h[n - n_0]$, which is $\frac{A}{2k+1}$ when $\lvert n - n_0\rvert \le k$ and 0 otherwise:

$$
y[n] = \begin{cases} \frac{A}{2k+1} & \lvert n - n_0\rvert \le k \\ 0 & \text{otherwise}\end{cases}
$$

So a spike of height 50 with $k = 2$ becomes **10 on 5 samples**: smeared, not removed (note 2's example `[0,10,10,10,10,10,0]` with zero-padded edges). Total "mass" is conserved: $5 \times 10 = 50$ (DC gain 1).

**Median:** by Corollary 2a, the output is 0 everywhere. ∎

---

## 8. The deviation and the shape condition

Definitions (note 2): deviation from the running median $e[n] = \operatorname{dist}(\mathbf p[n], \tilde{\mathbf p}[n])$; neighbour distance $q[n] = \operatorname{dist}(\mathbf p[n-1], \mathbf p[n+1])$; flag if $e[n] > 1\text{ km}$ **and** $e[n] > 3\,q[n]$.

### 8.1 Straight flight: $e = 0$, never flagged

By Corollary 4a, $\tilde{\mathbf p}[n] = \mathbf p[n]$, so $e[n] = 0$. ∎

### 8.2 A 90° turn: $e = 0$, never flagged

Equal steps of length $d$ east, then north. Positions (in units of $d$): $(-2,0), (-1,0), (0,0), (0,1), (0,2)$, corner at the centre.

1. East coordinates: $-2, -1, 0, 0, 0$ → monotone → median $0$.
2. North coordinates: $0, 0, 0, 1, 2$ → monotone → median $0$.
3. $\tilde{\mathbf p} = (0,0) = \mathbf p[n]$, so $e = 0$. For the next point (window $(-1,0),(0,0),(0,1),(0,2),(0,3)$): east $-1,0,0,0,0$ → 0; north $0,0,1,2,3$ → 1; $\tilde{\mathbf p} = (0,1) = \mathbf p[n]$. ∎

**Careful: this depends on the axes** (Section 8.5). The same 90° turn, rotated so the bird flies north-east and then north-west, gives positions (units of $d/\sqrt2$) $(-2,-2), (-1,-1), (0,0), (-1,1), (-2,2)$:

1. East: $-2,-1,0,-1,-2$ → median $-1$ (not monotone).
2. North: $-2,-1,0,1,2$ → median $0$.
3. $\tilde{\mathbf p} = (-1, 0)$: $e = d/\sqrt2 \approx 0.71\,d$ (no longer 0).
4. Neighbours $(-1,-1)$ and $(-1,1)$: $q = \sqrt2\,d \approx 1.41\,d$, so $3q \approx 4.2\,d > e$.
5. The shape condition fails → **not flagged**. ∎

So a 90° turn can give $e > 0$ in some orientations, but the **shape condition** protects it in every orientation. This is why the rule needs both parts, not just a deviation threshold (Day 3: a plain 500 m threshold flagged 3,921 real flight turns).

### 8.3 An isolated spike: flagged

Bird still at $\mathbf 0$ (all good fixes $\approx \mathbf 0$), one bad fix at distance $D$.

1. Lemma 2: $\tilde{\mathbf p}[n] \approx \mathbf 0$, so $e[n] \approx D$.
2. Neighbours both $\approx \mathbf 0$, so $q[n] \approx 0$ (GPS noise, metres).
3. For $D > 1$ km: $e > 1$ km and $e \gg 3q$ → flagged. ∎

If the bird is moving at speed $v$ with step $d = v\Delta t$:

1. Triangle inequality (P-h) through the middle (true) position $\mathbf p^{\text{true}}[n]$: $q = \lVert\mathbf p[n-1] - \mathbf p[n+1]\rVert \le \lVert\mathbf p[n-1] - \mathbf p^{\text{true}}[n]\rVert + \lVert\mathbf p^{\text{true}}[n] - \mathbf p[n+1]\rVert \le d + d = 2d$.
2. The shape condition $e > 3q$ then certainly holds when $e > 3\cdot2d = 6d$.
3. With $e \approx D$, the spike is flagged when $D \gtrsim \max(1\,\text{km}, 6d)$: the shape condition scales with the bird's own movement, which is why it protects real flight.

### 8.4 A U-turn (180°) in flight: wrongly flagged (the known limitation)

Steps of length $d$ east, then back west. Positions: $(-2,0), (-1,0), (0,0), (-1,0), (-2,0)$, tip at the centre.

1. East coordinates: $-2, -1, 0, -1, -2$ → sorted $-2,-2,-1,-1,0$ → median $-1$.
2. North coordinates are all 0 → median 0. So $\tilde{\mathbf p} = (-1, 0)$, and $e = \lVert(0, 0) - (-1, 0)\rVert = 1$ unit $= d$ (tip to median).
3. Neighbours are both at $(-1,0)$: $q = 0$.
4. Shape condition $e > 3q = 0$ holds; deviation condition holds if $d > 1$ km.
5. A flight step of 1–3 km per 5 min reversing within one fix **is flagged**. ∎ This proves the limitation stated in note 2 and PROJECT_LOG Day 3. It's rare for storks (soaring turns are gradual at 5-min resolution).

### 8.5 Component-wise median is not rotation-invariant (caveat)

Medians of $x$ and $y$ separately depend on the axis directions: rotating the coordinate system can change $\tilde{\mathbf p}$ (a "true" spatial median would minimise $\sum \lVert \mathbf p_i - \mathbf c\rVert$, the **geometric median**, which has no closed form). For a **detector** this is acceptable: straight paths (Section 8.1) and isolated spikes (Section 8.3) behave the same in any axes, and turns are protected by the shape condition in any axes (Section 8.2).

---

## 9. Numbers in the speed / excursion rules

- 5 km in 5 min: $5000 / 300 = 16.7$ m/s < 30 m/s → the speed rule **misses** it; Section 8.3 (with $D = 5$ km, neighbours close) → the median rule **catches** it.
- 20 km in 5 min: $20000 / 300 = 66.7$ m/s > 30 m/s → speed rule catches it (jump away **and** back); median rule catches it too.
- Excursion of 3 bad fixes: Section 3 → median misses; excursion rule (jump away
  > 30 m/s, return within 30 min to < 1/3 of the jump) catches it.

| Case | Median rule | Excursion rule | Proof |
|---|---|---|---|
| single 5 km spike | ✅ | ❌ | Section 8.3, Section 9 |
| single 20 km spike | ✅ | ✅ | Section 8.3, Section 9 |
| 3 consecutive bad fixes | ❌ | ✅ | Section 3 |
| straight fast flight | not flagged | not flagged | Section 8.1 |
| 90° turn | not flagged | not flagged | Section 8.2 |
| 180° turn, steps > 1 km | **flagged (false positive)** | not flagged | Section 8.4 |

---

## Exercises

1. Prove P-c's second claim yourself.
2. Show a window-5 median removes **two** consecutive spikes at the centre but not three (Sections 2–3 with $k = 2$).
3. Compute $e$ and $q$ for a 135° turn with steps $d$; when is it flagged?
4. Show the moving average is linear and the median isn't, using `np.convolve` and `scipy.signal.medfilt` on $s_1, s_2$ from Section 6.

## See also (other sources)

- [[Spatial vs frequency-domain filtering]]
