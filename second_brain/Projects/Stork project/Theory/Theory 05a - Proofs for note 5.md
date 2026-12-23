---
type: theory
subject: Stork project theory
---
# Theory 05a - Proofs for note 5

Project: [[White stork GPS project]] · Main note: [[Theory 05 - Resampling, interpolation and aliasing]]

**5a · Proofs for note 5 (interpolation, downsampling, aliasing, displacement)**

Uses 3a (convolution, convolution theorem), 4a Section 0 (geometric series), 1a Section 5 (noise steps). Every proof writes out each step, followed by a numeric check.

---

## 0. Prerequisites (review)

- **Taylor with remainder** (1a Section 0, full statement).
- **Rolle's theorem:** if a differentiable function $g$ has $g(a) = g(b)$, then $g'(\xi) = 0$ for some $\xi$ between $a$ and $b$. (A smooth curve that comes back to the same height has a flat point in between.)
- **Geometric series** (4a Section 0): $\sum_{i=0}^{M-1}r^i = \frac{1 - r^M}{1 - r}$ for $r \ne 1$, and its derivative form $\sum_{i=1}^{M-1}i\,r^{i-1} = \frac{d}{dr}\frac{1 - r^M}{1 - r}$.
- **Roots of unity:** $w = e^{j2\pi n/M}$ satisfies $w^M = e^{j2\pi n} = 1$. So

  $$\frac1M\sum_{r=0}^{M-1}e^{j2\pi rn/M} = \frac1M\sum_{r=0}^{M-1}w^r = \begin{cases}\frac1M\cdot M = 1 & \text{if } M \text{ divides } n \ (w = 1),\\[2pt] \frac1M\cdot\frac{1 - w^M}{1 - w} = \frac1M\cdot\frac{1 - 1}{1 - w} = 0 & \text{otherwise.}\end{cases}$$

  *Example:* $M = 3$, $n = 1$: $\frac13(1 + e^{j2\pi/3} + e^{j4\pi/3}) = \frac13\big(1 + (-\frac12 + j\frac{\sqrt3}{2}) + (-\frac12 - j\frac{\sqrt3}{2})\big) = 0$.

- **Uniform distribution:** if $U \sim \text{Uniform}[0, \Delta)$, $P(U < D) = D/\Delta$ for $0 \le D \le \Delta$.
- **Expectation** (1a Section 0): $\mathbb E[\sum X_i] = \sum\mathbb E[X_i]$, always. For independent $X, Y$: $\mathbb E[XY] = \mathbb E[X]\,\mathbb E[Y]$.
- **Turning-angle average:** for a turn distribution symmetric about 0, $\mathbb E[\sin\phi_{\text{turn}}] = 0$ (the contributions of $+\phi$ and $-\phi$ cancel), so $\mathbb E[e^{j\phi_{\text{turn}}}] = \mathbb E[\cos\phi_{\text{turn}}] + j\,\mathbb E[\sin\phi_{\text{turn}}] = \mathbb E[\cos\phi_{\text{turn}}] =: c$. For von Mises, $c = I_1(\kappa)/I_0(\kappa)$ (proved in 7a Section 3).

---

## 1. Linear interpolation

**Formula.** The straight line through $(t_a, \mathbf p_a)$ and $(t_b, \mathbf p_b)$:

$$\hat{\mathbf p}(\tau) = \mathbf p_a + \frac{\tau - t_a}{t_b - t_a}\,(\mathbf p_b - \mathbf p_a).$$

Checks: at $\tau = t_a$ the fraction is 0, so $\hat{\mathbf p} = \mathbf p_a$; at $\tau = t_b$ it is 1, so $\hat{\mathbf p} = \mathbf p_a + \mathbf p_b - \mathbf p_a = \mathbf p_b$; in between it changes linearly with $\tau$. ∎ *Example:* fixes at 10:03 (x = 100 m) and 10:08 (x = 160 m); grid time 10:05: $\hat x = 100 + \frac{2}{5}(160 - 100) = 124$ m.

**Error bound (where it is wrong).** Let $p(t)$ be one coordinate of the true path, with $\lvert p''(t)\rvert \le K$ on $[t_a, t_b]$ (bounded acceleration) and gap $h = t_b - t_a$. Then for every $\tau$ in the gap

$$\lvert p(\tau) - \hat p(\tau)\rvert \le \frac{K h^2}{8}.$$

*Proof.*

1. Fix a time $\tau$ strictly inside the gap. Define, for all $t$, $g(t) = p(t) - \hat p(t) - C\,(t - t_a)(t - t_b)$, with the constant $C$ chosen so that $g(\tau) = 0$, i.e. $C = \frac{p(\tau) - \hat p(\tau)}{(\tau - t_a)(\tau - t_b)}$.
2. $g$ has three zeros: $g(t_a) = 0$ (because $p(t_a) = \hat p(t_a)$ and the product is 0), $g(\tau) = 0$ (by the choice of $C$), $g(t_b) = 0$ (same as $t_a$).
3. Rolle on $[t_a, \tau]$ and on $[\tau, t_b]$: $g'$ has a zero in each, so two zeros. Rolle again between those two: $g''(\xi) = 0$ for some $\xi$ in the gap.
4. Compute $g''$: $\hat p$ is a straight line, so $\hat p'' = 0$; $(t - t_a)(t - t_b) = t^2 - (t_a + t_b)t + t_at_b$ has second derivative 2. So $g''(t) = p''(t) - 2C$, and $g''(\xi) = 0$ gives $C = p''(\xi)/2$.
5. Put this $C$ back into Step 1's definition: $p(\tau) - \hat p(\tau) = C(\tau - t_a)(\tau - t_b) = \frac{p''(\xi)}{2}(\tau - t_a)(\tau - t_b)$.
6. Bound each factor: $\lvert p''(\xi)\rvert \le K$. The product $q(\tau) = (\tau - t_a)(t_b - \tau)$ is a downward parabola, zero at both ends; $q'(\tau) = t_a + t_b - 2\tau = 0$ at the midpoint $\tau = \frac{t_a + t_b}{2}$, where $q = \frac h2\cdot\frac h2 = \frac{h^2}{4}$. So $\lvert p(\tau) - \hat p(\tau)\rvert \le \frac K2\cdot\frac{h^2}{4} = \frac{Kh^2}{8}$. ∎

**Meaning:** the error grows with the **square** of the gap and with the path's **acceleration** (curvature). Ingo's 20-min winter gaps have a bound $(20/5)^2 = 16\times$ that of 5-min gaps; straight flight ($K \approx 0$) interpolates almost perfectly, tortuous foraging does not.

**As a filter.** For 3× upsampling, insert two zeros between samples, $[x_0, 0, 0, x_1, 0, 0, \dots]$, and convolve with the triangle $(\frac13, \frac23, 1, \frac23, \frac13)$ (centred on the middle 1). At the position one step after $x_0$ the kernel overlaps $x_0$ with weight $\frac23$ and $x_1$ with weight $\frac13$: output $\frac23x_0 + \frac13x_1$, exactly the linear interpolation one third of the way. At $x_0$'s own position the weight is 1 and the zeros contribute nothing: $x_0$ is kept. So linear interpolation = a **first-order hold**, a mild low-pass filter (the triangle is MA ∗ MA, 3a Section 2, so its frequency response is a squared Dirichlet kernel, 4a Section 1).

---

## 2. Spectrum of a downsampled signal (aliasing formula)

**Claim.** Keeping every $M$-th sample, $x_M[n] = x[nM]$, gives

$$X_M(e^{j\omega}) = \frac1M\sum_{r=0}^{M-1}X\!\left(e^{j(\omega - 2\pi r)/M}\right).$$

**Proof.**

1. Define a "comb" $p[n] = \frac1M\sum_{r=0}^{M-1}e^{j2\pi rn/M}$. By the roots-of-unity fact (Section 0), $p[n] = 1$ when $n$ is a multiple of $M$ and 0 otherwise.
2. Let $v[n] = x[n]\,p[n]$: it keeps $x$ at multiples of $M$ and zeroes the rest.
3. **Modulation shifts the spectrum.** For any $\alpha$, the DTFT of $x[n]e^{j\alpha n}$ is $\sum_n x[n]e^{j\alpha n}e^{-j\omega n} = \sum_n x[n]e^{-j(\omega - \alpha)n} = X(e^{j(\omega - \alpha)})$.
4. Write $v[n] = \frac1M\sum_r x[n]e^{j(2\pi r/M)n}$ and apply Step 3 to each term with $\alpha = 2\pi r/M$: $V(e^{j\omega}) = \frac1M\sum_{r=0}^{M-1}X(e^{j(\omega - 2\pi r/M)})$.
5. Now relate $X_M$ to $V$. Since $v$ is zero except at multiples of $M$, and $v[nM] = x[nM] = x_M[n]$: $V(e^{j\omega}) = \sum_n v[n]e^{-j\omega n} = \sum_n v[nM]e^{-j\omega nM} = \sum_n x_M[n]e^{-j(\omega M)n} = X_M(e^{j\omega M})$.
6. So $X_M(e^{j\omega'}) = V(e^{j\omega'/M})$ with $\omega' = \omega M$. Substitute Step 4 at frequency $\omega'/M$: $X_M(e^{j\omega'}) = \frac1M\sum_r X\big(e^{j(\omega'/M - 2\pi r/M)}\big) = \frac1M\sum_r X\big(e^{j(\omega' - 2\pi r)/M}\big)$. ∎

**Meaning.** The $M$ copies, shifted by $2\pi r/M$, **overlap** unless $X$ is zero above $\pi/M$: content faster than the new Nyquist rate folds onto slow frequencies (aliasing). A tag sampling every 60 min applies no low-pass filter first, so this folding is what happens. **Example:** a 50-min oscillation ($f = 1/50$ min⁻¹) sampled every 60 min ($f_s = 1/60$ min⁻¹) produces exactly the same samples as a slow oscillation with $f - f_s = \frac{1}{50} - \frac{1}{60} = \frac{1}{300}$ min⁻¹, i.e. a **5-hour** period (checked numerically: the two sample sequences are identical).

---

## 3. Probability that a short bout gets a fix

**Claim.** Fixes at times $\phi_{\text{phase}} + i\Delta$ ($i$ = whole numbers) with a random phase $\phi_{\text{phase}} \sim \text{Uniform}[0, \Delta)$. A bout $[t_0, t_0 + D)$ with $D \le \Delta$ contains a fix with probability $D/\Delta$. **Proof.**

1. Fixes are $\Delta$ apart and the bout is at most $\Delta$ long, so it contains at most one fix.
2. Measure the first fix at or after $t_0$: it is at $t_0 + u$ with $u = (\phi_{\text{phase}} - t_0) \bmod \Delta$, a number in $[0, \Delta)$.
3. The bout contains a fix iff $u < D$.
4. Shifting a uniform variable by a constant and wrapping it modulo $\Delta$ keeps it uniform on $[0, \Delta)$ (the circle has no preferred point). So $u \sim \text{Uniform}[0, \Delta)$.
5. $P(u < D) = D/\Delta$. ∎

**Example:** mean travel bout $D = 13$ min, $\Delta = 60$ min: $13/60 = 0.217$, so only ≈ 22 % of such bouts get any fix (a simulation with $10^6$ random phases gives 0.217). For $D > \Delta$ at least one fix is certain.

---

## 4. Coarse steps are vector sums; the chord is never longer than the path

![[chord_vs_path.png]]

*Figure: A tortuous path sampled at every fix (grey) and at every 6th fix (red): each coarse step is a chord, never longer than the path it replaces, so measured distance and speed shrink as the interval grows.*

**Claim.** A coarse step is the sum of the fine steps it spans, and its length is at most their total length. **Proof.**

1. Fine steps: $\Delta\mathbf p_i = \mathbf p[nM + i + 1] - \mathbf p[nM + i]$, $i = 0, \dots, M-1$.
2. Add them; neighbouring terms cancel (telescoping). For $M = 3$: $(\mathbf p_1 - \mathbf p_0) + (\mathbf p_2 - \mathbf p_1) + (\mathbf p_3 - \mathbf p_2) = \mathbf p_3 - \mathbf p_0$. In general $\sum_{i=0}^{M-1}\Delta\mathbf p_i = \mathbf p[(n+1)M] - \mathbf p[nM] = \mathbf D_M[n]$.
3. Triangle inequality (length of a sum ≤ sum of lengths): $\lVert\mathbf D_M\rVert = \big\lVert\sum_i\Delta\mathbf p_i\big\rVert \le \sum_i\lVert\Delta\mathbf p_i\rVert$, with equality iff all fine steps point the same way. ∎

**Example:** three 100 m steps east, north, east: path 300 m, chord $\sqrt{200^2 + 100^2} = 224$ m. So coarse sampling can only **under**-estimate path length and speed, and more so for tortuous movement.

---

## 5. Mean squared displacement (MSD)

### 5.1 Uncorrelated directions: grows like $M$

**Claim.** If the fine steps are independent with mean $\mathbf 0$ and length $d$, $\mathbb E\lVert\mathbf D_M\rVert^2 = Md^2$. **Proof.**

1. $\lVert\mathbf D_M\rVert^2 = \mathbf D_M\cdot\mathbf D_M = \big(\sum_i\Delta\mathbf p_i\big)\cdot\big(\sum_j\Delta\mathbf p_j\big) = \sum_i\sum_j\Delta\mathbf p_i\cdot\Delta\mathbf p_j$.
2. Split into $i = j$ terms and $i \ne j$ terms: $= \sum_i\lVert\Delta\mathbf p_i\rVert^2 + \sum_{i\ne j}\Delta\mathbf p_i\cdot\Delta\mathbf p_j$.
3. Take expectations. For $i \ne j$, independence gives $\mathbb E[\Delta\mathbf p_i\cdot\Delta\mathbf p_j] = \mathbb E[\Delta\mathbf p_i]\cdot\mathbb E[\Delta\mathbf p_j] = \mathbf 0\cdot\mathbf 0 = 0$.
4. Each $\lVert\Delta\mathbf p_i\rVert^2 = d^2$, and there are $M$ of them: $\mathbb E\lVert\mathbf D_M\rVert^2 = Md^2$. ∎

So the typical (root-mean-square) displacement is $d\sqrt M$.

### 5.2 Correlated random walk: the formula in note 5

**Set-up.** Constant step length $d$; headings $\theta_{i+1} = \theta_i + \phi_{\text{turn},i}$ with independent, identically distributed, symmetric turns; $c = \mathbb E[\cos\phi_{\text{turn}}]$. **Claim.**

$$\mathbb E\lVert\mathbf D_M\rVert^2 = Md^2\left[\frac{1+c}{1-c} - \frac{2c(1-c^M)}{M(1-c)^2}\right].$$

**Proof.**

1. Each step is $\Delta\mathbf p_i = d(\cos\theta_i, \sin\theta_i)$, so $\Delta\mathbf p_i\cdot\Delta\mathbf p_j = d^2(\cos\theta_i\cos\theta_j + \sin\theta_i\sin\theta_j) = d^2\cos(\theta_j - \theta_i)$ (difference formula, 1a Section 0).
2. For $j > i$, $\theta_j - \theta_i = \phi_{\text{turn},i} + \phi_{\text{turn},i+1} + \dots + \phi_{\text{turn},j-1}$: a sum of $k = j - i$ independent turns.
3. Use complex exponentials to turn the sum into a product: $e^{j(\theta_j - \theta_i)} = e^{j\phi_{\text{turn},i}}\cdots e^{j\phi_{\text{turn},j-1}}$. Independence ⇒ the expectation of the product is the product of expectations: $\mathbb E[e^{j(\theta_j - \theta_i)}] = c\cdot c\cdots c = c^k$.
4. Real parts: $\mathbb E[\cos(\theta_j - \theta_i)] = c^k$ (since $c^k$ is real). By symmetry the same holds for $j < i$ with $k = \lvert j - i\rvert$, and for $j = i$ ($c^0 = 1$).
5. From Section 5.1 Step 1, $\mathbb E\lVert\mathbf D_M\rVert^2 = d^2\sum_i\sum_jc^{\lvert j-i\rvert}$. Count the pairs: $M$ pairs with $\lvert j - i\rvert = 0$; for lag $k \ge 1$ there are $M - k$ ordered pairs with $j - i = k$ and $M - k$ with $i - j = k$. So

   $$\mathbb E\lVert\mathbf D_M\rVert^2 = d^2\Big[M + 2\sum_{k=1}^{M-1}(M - k)c^k\Big].$$

6. Evaluate the sum. Split it: $\sum_{k=1}^{M-1}(M-k)c^k = M\sum_{k=1}^{M-1}c^k - \sum_{k=1}^{M-1}k\,c^k$.
   - First part: $\sum_{k=1}^{M-1}c^k = \frac{c - c^M}{1 - c}$ (geometric series from $k = 1$).
   - Second part: $\sum_{k=1}^{M-1}k\,c^k = c\frac{d}{dc}\sum_{k=0}^{M-1}c^k = c\frac{d}{dc}\frac{1 - c^M}{1 - c} = c\,\frac{-Mc^{M-1}(1-c) + (1 - c^M)}{(1 - c)^2}$ (quotient rule).
   - Combine and simplify (the $c^M$ terms collect): $\sum_{k=1}^{M-1}(M-k)c^k = \frac{Mc}{1 - c} - \frac{c(1 - c^M)}{(1 - c)^2}$.
7. Substitute into Step 5: $d^2\Big[M + \frac{2Mc}{1-c} - \frac{2c(1-c^M)}{(1-c)^2}\Big]$. Combine the first two terms: $M + \frac{2Mc}{1-c} = M\frac{(1 - c) + 2c}{1 - c} = M\frac{1 + c}{1 - c}$. Take $Md^2$ out: $\mathbb E\lVert\mathbf D_M\rVert^2 = Md^2\Big[\frac{1+c}{1-c} - \frac{2c(1-c^M)}{M(1-c)^2}\Big]$. ∎

**Checks.**

- $c = 0$: bracket $= 1 - 0$, so $Md^2$, matching Section 5.1 ✓.
- $c \to 1$ (straight line): the displacement is $Md$, so $M^2d^2$ (the formula approaches this as $c \to 1$).
- Numeric: $M = 12$, $c = 0.34$ (foraging, κ = 0.73). Formula: $22.80\,d^2$; the direct sum of Step 5 gives the same $22.80\,d^2$; a simulation with 200,000 von Mises walks gives $22.96\,d^2$ (sampling noise). Root-mean-square displacement $\sqrt{22.80}\,d = 4.78\,d$, i.e. **40 %** of the path length $12d$: a 60-min step "sees" less than half of a foraging hour's movement.

### 5.3 Resting: displacement doesn't grow

For a still bird, all fine steps are noise, and the telescoping sum of Section 4 leaves only the two end errors: $\mathbf D_M = \boldsymbol\varepsilon_{(n+1)M} - \boldsymbol\varepsilon_{nM}$. That is the same as a single 5-min step of a still bird, so it has the same Rayleigh distribution (1a Section 5), whatever $M$ is. ∎

---

## 6. Consequence: thresholds can't be scaled linearly

From Sections 5.1–5.3, as the interval grows by a factor $M$:

- resting displacement stays the same (Section 5.3),
- foraging grows like $\sqrt M$ to $M$, depending on $c$ (Sections 5.1–5.2),
- directed travel grows like $M$ (Section 5.2 with $c \to 1$).

A threshold "per interval" that separates states at 5 min therefore needs a **different** multiplier for each state at coarser intervals, so no single rescaling of 15 m / 1 km is correct for all states. ∎ (Hence the two strategies tested on Day 8: speed thresholds and refitting.)

---

## Exercises

1. Compute $\sqrt{\mathbb E\lVert\mathbf D_{12}\rVert^2} / (12d)$ for $c = 0.47$ (travelling, κ = 1.07) and compare with the 40 % for foraging.
2. Simulate Section 3 and check the 22 %.
