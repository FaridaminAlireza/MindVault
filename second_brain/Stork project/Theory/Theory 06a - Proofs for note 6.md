---
type: theory
subject: Stork project theory
---
# Theory 06a - Proofs for note 6

Project: [[White stork GPS project]] · Main note: [[Theory 06 - Spectral analysis]]

**6a · Proofs for note 6 (DFT, Lomb–Scargle, harmonics, permutation p-values)**

Uses 3a Section 7 (convolution theorem and its dual), 4a Section 0 (least squares, geometric series), 5a Section 0 (roots of unity). Every proof writes out each step, followed by a numeric check.

---

## 0. Prerequisites (review)

- **DFT** of $N$ samples $y[0], \dots, y[N-1]$: $Y[k] = \sum_{n=0}^{N-1}y[n]\,e^{-j2\pi kn/N}$, $k = 0, \dots, N-1$.
- **Orthogonality of complex exponentials:**

  $$\sum_{n=0}^{N-1}e^{j2\pi(k-l)n/N} = \begin{cases}N & k = l,\\ 0 & k \ne l \ (0 \le k, l < N).\end{cases}$$

  *Why:* if $k = l$ every term is $e^0 = 1$. If $k \ne l$, it is a geometric series with ratio $w = e^{j2\pi(k-l)/N} \ne 1$ and $w^N = e^{j2\pi(k-l)} = 1$, so the sum is $\frac{1 - w^N}{1 - w} = 0$ (5a Section 0).

- **Complex magnitude:** $\lvert z\rvert^2 = z\,\overline z$, and $\overline{e^{j\theta}} = e^{-j\theta}$.
- **Least squares with orthogonal regressors.** Fit $\mathbf y \approx \alpha\mathbf a + \beta\mathbf b$ by minimising $E = \lVert\mathbf y - \alpha\mathbf a - \beta\mathbf b\rVert^2$. Setting $\partial E/\partial\alpha = 0$ and $\partial E/\partial\beta = 0$: $(\mathbf a\cdot\mathbf a)\alpha + (\mathbf a\cdot\mathbf b)\beta = \mathbf y\cdot\mathbf a$ and $(\mathbf a\cdot\mathbf b)\alpha + (\mathbf b\cdot\mathbf b)\beta = \mathbf y\cdot\mathbf b$. If $\mathbf a\cdot\mathbf b = 0$ the equations separate: $\hat\alpha = \frac{\mathbf y\cdot\mathbf a}{\mathbf a\cdot\mathbf a}$, $\hat\beta = \frac{\mathbf y\cdot\mathbf b}{\mathbf b\cdot\mathbf b}$.
- **Residual is orthogonal to the fit:** at the least-squares solution the residual $\mathbf r = \mathbf y - \hat{\mathbf y}$ satisfies $\mathbf r\cdot\mathbf a = \mathbf r\cdot\mathbf b = 0$ (these are the two equations above), so also $\mathbf r\cdot\hat{\mathbf y} = 0$.
- **Exchangeability:** random variables $T_0, \dots, T_n$ are exchangeable if their joint distribution doesn't change when you permute them (relabel which is "observed" and which are "null").

---

## 1. DFT inversion and Parseval

**Inversion.** $y[n] = \frac1N\sum_{k=0}^{N-1}Y[k]\,e^{j2\pi kn/N}$. *Proof.*

1. Substitute the definition of $Y[k]$ (with summation index $m$ to keep it apart from $n$):

   $$\frac1N\sum_k Y[k]e^{j2\pi kn/N} = \frac1N\sum_k\Big(\sum_m y[m]e^{-j2\pi km/N}\Big)e^{j2\pi kn/N}.$$

2. Combine the exponentials: $e^{-j2\pi km/N}e^{j2\pi kn/N} = e^{j2\pi k(n-m)/N}$.
3. Swap the sums and take $y[m]$ out of the $k$-sum: $= \frac1N\sum_m y[m]\Big(\sum_k e^{j2\pi k(n-m)/N}\Big)$.
4. Orthogonality (Section 0, with the roles of $k$ and $n$ swapped): the inner sum is $N$ if $m = n$ and 0 otherwise. So only $m = n$ survives: $\frac1N\cdot y[n]\cdot N = y[n]$. ∎

**Parseval.** $\sum_n\lvert y[n]\rvert^2 = \frac1N\sum_k\lvert Y[k]\rvert^2$. *Proof.*

1. $\lvert Y[k]\rvert^2 = Y[k]\,\overline{Y[k]} = \Big(\sum_n y[n]e^{-j2\pi kn/N}\Big)\Big(\sum_m\overline{y[m]}e^{j2\pi km/N}\Big)$.
2. Multiply out: $= \sum_n\sum_m y[n]\overline{y[m]}\,e^{-j2\pi k(n-m)/N}$.
3. Sum over $k$ and move that sum inside: $\sum_k\lvert Y[k]\rvert^2 = \sum_n\sum_m y[n]\overline{y[m]}\Big(\sum_k e^{-j2\pi k(n-m)/N}\Big)$.
4. The inner sum is $N$ if $n = m$, else 0: $\sum_k\lvert Y[k]\rvert^2 = N\sum_n y[n]\overline{y[n]} = N\sum_n\lvert y[n]\rvert^2$. Divide by $N$. ∎

**Check:** $y = [1, 2, 0, -1]$: $Y = [2,\ 1 - 3j,\ 0,\ 1 + 3j]$. $\sum y^2 = 1 + 4 + 0 + 1 = 6$; $\frac14\sum\lvert Y\rvert^2 = \frac14(4 + 10 + 0 + 10) = 6$ ✓; inverting $Y$ returns $[1, 2, 0, -1]$ ✓. **Meaning:** the periodogram $P[k] = \frac1N\lvert Y[k]\rvert^2$ splits the signal's total energy (its variance, if the mean is removed) across frequencies.

---

## 2. Resolution and Nyquist

**Bins.** Bin $k$ completes $k$ cycles in the record of $N$ samples, i.e. in $N\Delta t$ seconds, so its frequency is $f_k = \frac{k}{N\Delta t}$, and neighbouring bins are $\Delta f = \frac{1}{N\Delta t}$ apart = 1 / (record length). **Nyquist.** For real data, bin $N - k$ carries no new information:

1. $e^{j2\pi(N-k)n/N} = e^{j2\pi n}e^{-j2\pi kn/N} = e^{-j2\pi kn/N}$ (since $e^{j2\pi n} = 1$).
2. So $Y[N - k] = \sum_n y[n]e^{-j2\pi(N-k)n/N} = \sum_n y[n]e^{j2\pi kn/N} = \overline{Y[k]}$ (for real $y$).
3. Hence only bins $0, \dots, N/2$ are distinct; the highest is $f_{N/2} = \frac{N/2}{N\Delta t} = \frac{1}{2\Delta t}$. ∎

Faster content aliases onto lower bins (5a Section 2). With 30-min bins ($\Delta t = 0.5$ h): highest frequency 1 cycle/h, shortest period **1 h**.

---

## 3. Leakage

1. A finite record is the (infinite) signal times a rectangular window: $x_{\text{rec}}[n] = x[n]\,w[n]$ with $w[n] = 1$ inside the record, 0 outside.
2. By the dual convolution theorem (3a Section 7), the spectrum of a product is the (periodic) convolution of the spectra: $X_{\text{rec}} = \frac{1}{2\pi}X \circledast W$.
3. $W$ is a Dirichlet kernel (4a Section 1): a main lobe plus side lobes.
4. Convolving a single spectral line (a pure sinusoid) with $W$ copies $W$ to that frequency: a peak with side lobes that **leak** into neighbouring frequencies. ∎

The nightly gaps make $w$ a comb (on by day, off by night). Its spectrum has peaks at 1, 2, 3 … cycles/day, so even pure noise sampled this way shows power at those periods: the **spectral window** problem of note 6 Section 4.

---

## 4. Lomb–Scargle = least-squares sinusoid fit

**Model.** For a trial frequency $\omega$, fit $\tilde y_j \approx a\,C_j + b\,S_j$ with $C_j = \cos\omega(t_j - \tau)$, $S_j = \sin\omega(t_j - \tau)$ and $\tilde y_j = y_j - \bar y$ (mean removed).

**Step 1: choose τ so that $C$ and $S$ are orthogonal** ($\sum_jC_jS_j = 0$).

1. Double-angle formula (1a Section 0): $\cos x\sin x = \frac12\sin2x$, so $\sum_jC_jS_j = \frac12\sum_j\sin2\omega(t_j - \tau)$.
2. Difference formula: $\sin2\omega(t_j - \tau) = \sin2\omega t_j\cos2\omega\tau - \cos2\omega t_j\sin2\omega\tau$.
3. Sum over $j$ ($\tau$ is a constant): $\sum_jC_jS_j = \frac12\big(\cos2\omega\tau\sum_j\sin2\omega t_j - \sin2\omega\tau\sum_j\cos2\omega t_j\big)$.
4. Set to 0 and rearrange: $\cos2\omega\tau\sum_j\sin2\omega t_j = \sin2\omega\tau\sum_j\cos2\omega t_j$, so

   $$\tan2\omega\tau = \frac{\sin2\omega\tau}{\cos2\omega\tau} = \frac{\sum_j\sin2\omega t_j}{\sum_j\cos2\omega t_j}. \qquad\blacksquare$$

**Step 2: coefficients.** With $\mathbf a = (C_j)$, $\mathbf b = (S_j)$ orthogonal, Section 0 gives $\hat a = \frac{\sum_j\tilde y_jC_j}{\sum_jC_j^2}$, $\hat b = \frac{\sum_j\tilde y_jS_j}{\sum_jS_j^2}$.

**Step 3: sum of squares explained by the fit.** Fitted values $\hat y_j = \hat aC_j + \hat bS_j$; residual $r_j = \tilde y_j - \hat y_j$.

1. $\sum\tilde y_j^2 = \sum(\hat y_j + r_j)^2 = \sum\hat y_j^2 + 2\sum\hat y_jr_j + \sum r_j^2$.
2. The middle term is 0 (residual orthogonal to the fit, Section 0). So $\sum\tilde y_j^2 - \sum r_j^2 = \sum\hat y_j^2$: the drop in the residual sum of squares equals the sum of squares of the fitted values.
3. Expand: $\sum\hat y_j^2 = \hat a^2\sum C_j^2 + 2\hat a\hat b\sum C_jS_j + \hat b^2\sum S_j^2 = \hat a^2\sum C_j^2 + \hat b^2\sum S_j^2$ (the middle term is 0 by Step 1).
4. Substitute $\hat a$, $\hat b$: $\hat a^2\sum C_j^2 = \frac{(\sum\tilde y_jC_j)^2}{(\sum C_j^2)^2}\sum C_j^2 = \frac{(\sum\tilde y_jC_j)^2}{\sum C_j^2}$, and the same for $S$. So

   $$\sum\hat y_j^2 = \frac{(\sum\tilde y_jC_j)^2}{\sum C_j^2} + \frac{(\sum\tilde y_jS_j)^2}{\sum S_j^2}.$$

The Lomb–Scargle power of note 6 Section 3 is **half** of this: $P(\omega) = \frac12\sum\hat y_j^2$. ∎

**Normalised power.** Divide the explained sum of squares by the total, $\sum\tilde y_j^2$:

$$P_{\text{norm}} = \frac{\sum\hat y_j^2}{\sum\tilde y_j^2} = \frac{2P}{\sum\tilde y_j^2} = R^2,$$

the **fraction of variance explained by a sinusoid at that period** (what `scipy.signal.lombscargle(..., normalize=True)` returns). So 0.11 at 24 h means a 24-h sine explains ~11 % of the activity variance. **Check:** 300 irregular times, a 24-h cosine plus noise: after choosing $\tau$, $\sum C_jS_j = 0$ (to rounding), and $2P/\sum\tilde y^2 = 0.2796$ equals the $R^2$ of an ordinary least-squares sine–cosine fit, $0.2796$ ✓.

**Why τ matters:** shifting all times by a constant shifts $\tau$ by the same amount, so $C_j$, $S_j$ and the power are unchanged (time-shift invariance), and for evenly spaced data the result equals the classical periodogram.

---

## 5. Harmonics of a non-sinusoidal daily pattern

A 24-h periodic signal has a Fourier series with frequencies $h/24$ h⁻¹ only ($h = 1, 2, \dots$; note 6 Section 6a): periods 24, 12, 8, 6, 4.8 h. A pure sine has only $h = 1$; any other shape has more.

**Plateau example.** Activity = 1 for $0 \le t < W$ each day, else 0 (period $T = 24$ h). **Claim.** $\lvert c_h\rvert = \frac WT\left\lvert\operatorname{sinc}\frac{hW}{T}\right\rvert$, with $\operatorname{sinc}(x) = \frac{\sin\pi x}{\pi x}$. *Proof.*

1. Definition (note 6 Section 6a): $c_h = \frac1T\int_0^T y(t)e^{-j2\pi ht/T}dt = \frac1T\int_0^W e^{-j2\pi ht/T}dt$ ($y = 1$ on $[0, W)$, 0 elsewhere).
2. Integrate ($\int e^{at}dt = e^{at}/a$ with $a = -j2\pi h/T$): $c_h = \frac1T\cdot\frac{e^{-j2\pi hW/T} - 1}{-j2\pi h/T} = \frac{1 - e^{-j2\pi hW/T}}{j2\pi h}$.
3. Take out $e^{-j\pi hW/T}$ (as in 4a Section 1): $1 - e^{-j2\pi hW/T} = e^{-j\pi hW/T}\big(e^{j\pi hW/T} - e^{-j\pi hW/T}\big) = e^{-j\pi hW/T}\cdot2j\sin(\pi hW/T)$.
4. So $c_h = e^{-j\pi hW/T}\,\frac{2j\sin(\pi hW/T)}{j2\pi h} = e^{-j\pi hW/T}\,\frac{\sin(\pi hW/T)}{\pi h}$.
5. Magnitude ($\lvert e^{-j\theta}\rvert = 1$): $\lvert c_h\rvert = \frac{\lvert\sin(\pi hW/T)\rvert}{\pi h} = \frac WT\cdot\frac{\lvert\sin(\pi hW/T)\rvert}{\pi hW/T} = \frac WT\left\lvert\operatorname{sinc}\frac{hW}{T}\right\rvert$. ∎

**Numbers** for an idealised rectangle with $W = 11$ h: $\lvert c_h\rvert$ = 0.316, 0.041, 0.098, 0.040, 0.051 for $h = 1..5$ (amplitudes $A_h = 2\lvert c_h\rvert$, note 6 Section 6a). $h = 2$ is **weak** here because $2W/T = 22/24 = 0.92$ is close to 1, where sinc is 0. The real data show a strong 12-h peak, so the real daily profile is **not** a clean rectangle: it has a gradual dawn rise, a later fall and day-to-day variation in plateau length, all of which change the harmonic pattern. **Meaning:** the 12, 8, 6, 4.8 h peaks come from the **shape** of one daily rhythm, not from separate rhythms; their sizes describe that shape.

---

## 6. Permutation (null-model) p-value: why "+1"

**Claim.** If, under the null hypothesis, the observed statistic $T_0$ and the $n$ null statistics $T_1, \dots, T_n$ are exchangeable (and have no ties), then

$$p = \frac{1 + \#\{i \ge 1: T_i \ge T_0\}}{n + 1}$$

satisfies $P(p \le \alpha) \le \alpha$ for every $\alpha$: it never rejects too often. **Proof.**

1. Let $\rho$ be the rank of $T_0$ from the top among all $n + 1$ values ($\rho = 1$: largest). Then $\#\{i \ge 1: T_i \ge T_0\} = \rho - 1$, so $p = \frac{\rho}{n+1}$.
2. Exchangeability: relabelling the $n + 1$ values doesn't change their joint distribution, so $T_0$ is equally likely to hold each rank: $P(\rho = r) = \frac{1}{n+1}$ for $r = 1, \dots, n+1$.
3. $p \le \alpha$ ⇔ $\rho \le \alpha(n+1)$. Let $r^* = \lfloor\alpha(n+1)\rfloor$ (largest whole number $\le \alpha(n+1)$). Then $P(p \le \alpha) = P(\rho \le r^*) = \frac{r^*}{n+1} \le \frac{\alpha(n+1)}{n+1} = \alpha$. ∎

Without the "+1" (i.e. $p = \rho'/n$ counting only nulls), a result with no null above it would get $p = 0$, which overstates the evidence. **Example:** $n = 200$ and no null reaches $T_0$: $\rho = 1$, $p = 1/201 \approx 0.005$, the smallest possible value (a bound, not an exact p-value). The **within-day rotation** null keeps sampling times and bout structure, so exchangeability holds approximately for everything except the time-of-day pattern being tested: that's why it's a fair null.

---

## Exercises

1. Verify Parseval with `np.fft.fft` on random data.
2. Generate an irregularly sampled 24-h sine; check that `lombscargle` normalised power equals the $R^2$ of a least-squares sine fit.
3. Recompute $\lvert c_h\rvert$ for $W = 12$ h: which harmonics vanish, and why?

## See also (other sources)

- [[QR decomposition#QR factorization|QR factorization]]
- [[Spatial vs frequency-domain filtering]]
