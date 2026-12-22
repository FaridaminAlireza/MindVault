---
type: theory
subject: Stork project theory
---
# Theory 03a - Proofs for note 3

Project: [[White stork GPS project]] · Main note: [[Theory 03 - Convolution and LTI systems]]

**3a · Proofs for note 3 (convolution properties and the convolution theorem)**

Note 3 Section 3 already derives $y = s * h$ for LTI systems step by step. This note proves the **properties** and the **convolution theorem** that note 3 states. Every proof writes out each step, followed by a small numeric check.

---

## 0. Prerequisites (review)

- **Convolution** (note 3 Section 3): for sequences $s[n]$ and $h[n]$,

  $$(s*h)[n] = \sum_{k=-\infty}^{\infty} s[k]\,h[n-k].$$

  For each output index $n$: flip $h$, shift it by $n$, multiply with $s$ sample by sample, add up. Sequences are 0 outside the samples listed.

- **Running example** (note 3): $s = [2, 3, 1]$ at $n = 0, 1, 2$; $h = [1, 0.5]$ at $n = 0, 1$; $y = s*h = [2, 4, 2.5, 0.5]$.
- **Re-indexing a sum:** if $k$ runs over all integers, so does $m = n - k$ (for fixed $n$), so $\sum_k g(k) = \sum_m g(n - m)$. Nothing is added or lost, the terms are just listed in another order.
- **Swapping sums:** $\sum_a\sum_b c_{ab} = \sum_b\sum_a c_{ab}$ (finite sums, or sums that converge absolutely).
- **Unit impulse:** $\delta[n] = 1$ if $n = 0$, else 0.
- **DTFT** of a sequence: $X(e^{j\omega}) = \sum_n x[n]e^{-j\omega n}$, and its inverse $x[n] = \frac{1}{2\pi}\int_{-\pi}^{\pi}X(e^{j\omega})e^{j\omega n}d\omega$. Exponents add: $e^{-j\omega(a+b)} = e^{-j\omega a}e^{-j\omega b}$ (1a Section 0, Euler).
- **Expectation and independence** (1a Section 0): $\mathbb E$ is linear; for independent zero-mean variables $\mathbb E[X_iX_j] = 0$ when $i \ne j$, and $\mathbb E[X_i^2] = \operatorname{Var}(X_i)$.
- Note 3 Section 1a (notation), Section 3 (derivation).

---

## 1. Commutativity: $s * h = h * s$

**Proof.**

1. Start from the definition: $(s*h)[n] = \sum_k s[k]\,h[n-k]$.
2. Re-index with $m = n - k$, so $k = n - m$. As $k$ runs over all integers, so does $m$:

   $$(s*h)[n] = \sum_m s[n-m]\,h[m].$$

3. Swap the order of the two factors in each term (multiplication of numbers commutes): $= \sum_m h[m]\,s[n-m]$.
4. This is the definition of $(h*s)[n]$, with $m$ as the summation index. ∎

**Check** with the running example at $n = 1$: $(s*h)[1] = s[0]h[1] + s[1]h[0] = 2\cdot0.5 + 3\cdot1 = 4$; $(h*s)[1] = h[0]s[1] + h[1]s[0] = 1\cdot3 + 0.5\cdot2 = 4$ ✓. **Meaning:** "signal through filter" = "filter through signal"; which one you call the kernel is a choice.

---

## 2. Associativity: $(s*h_1)*h_2 = s*(h_1*h_2)$

**Proof.**

1. Let $g = s*h_1$, so $g[m] = \sum_k s[k]\,h_1[m-k]$.
2. Then $((s*h_1)*h_2)[n] = (g*h_2)[n] = \sum_m g[m]\,h_2[n-m]$.
3. Substitute $g[m]$:

   $$= \sum_m\Big(\sum_k s[k]\,h_1[m-k]\Big)h_2[n-m] = \sum_m\sum_k s[k]\,h_1[m-k]\,h_2[n-m].$$

4. Swap the two sums: $= \sum_k\sum_m s[k]\,h_1[m-k]\,h_2[n-m]$.
5. $s[k]$ doesn't depend on $m$, so take it out of the inner sum: $= \sum_k s[k]\Big(\sum_m h_1[m-k]\,h_2[n-m]\Big)$.
6. In the inner sum, re-index with $l = m - k$ (so $m = l + k$, and $n - m = (n-k) - l$):

   $$\sum_m h_1[m-k]\,h_2[n-m] = \sum_l h_1[l]\,h_2[(n-k) - l] = (h_1*h_2)[n-k].$$

7. So $((s*h_1)*h_2)[n] = \sum_k s[k]\,(h_1*h_2)[n-k] = (s*(h_1*h_2))[n]$. ∎

**Check:** $h_1 = [0.5, 0.5]$ (2-point average), $h_2 = [1, -1]$ (difference). $h_1*h_2 = [0.5, 0, -0.5]$. Both $(s*h_1)*h_2$ and $s*(h_1*h_2)$ give $[1, 1.5, -0.5, -1.5, -0.5]$ ✓. **Meaning:** two filters in series = one filter with kernel $h_1*h_2$. E.g. two 3-point moving averages: $[\frac13,\frac13,\frac13]*[\frac13,\frac13,\frac13] = \frac19[1, 2, 3, 2, 1]$, a 5-point triangular filter.

---

## 3. Distributivity and identity

**Distributivity: $s*(h_1+h_2) = s*h_1 + s*h_2$.**

1. $(s*(h_1+h_2))[n] = \sum_k s[k]\,(h_1[n-k] + h_2[n-k])$.
2. Multiply out each term: $= \sum_k\big(s[k]h_1[n-k] + s[k]h_2[n-k]\big)$.
3. Split the sum into two sums: $= \sum_k s[k]h_1[n-k] + \sum_k s[k]h_2[n-k] = (s*h_1)[n] + (s*h_2)[n]$. ∎

**Identity: $s*\delta = s$.**

1. $(s*\delta)[n] = \sum_k s[k]\,\delta[n-k]$.
2. $\delta[n-k] = 1$ only when $n - k = 0$, i.e. $k = n$; every other term is 0.
3. So the sum has one surviving term: $s[n]\cdot1 = s[n]$. ∎

---

## 4. Output length $N + L - 1$

**Claim.** If $s$ is nonzero only for $n = 0, \dots, N-1$ and $h$ only for $n = 0, \dots, L-1$, then $y = s*h$ can be nonzero only for $n = 0, \dots, N+L-2$: $N + L - 1$ samples. **Proof.**

1. A term $s[k]\,h[n-k]$ can be nonzero only if both factors can be: $0 \le k \le N-1$ and $0 \le n - k \le L-1$.
2. From the second: $k \le n \le k + L - 1$.
3. Smallest possible $n$: take $k = 0$ and $n - k = 0$, giving $n = 0$.
4. Largest possible $n$: take $k = N-1$ and $n - k = L-1$, giving $n = N + L - 2$.
5. The indices $0, 1, \dots, N+L-2$ are $N + L - 1$ values. ∎

**Check:** $N = 3$, $L = 2$: $3 + 2 - 1 = 4$ samples, $y = [2, 4, 2.5, 0.5]$ ✓. (`np.convolve` mode `full` returns all $N+L-1$; `same` crops to $N$; `valid` keeps only the $N - L + 1$ outputs that never touch the zero padding.)

---

## 5. DC gain = $\sum_m h[m]$

**Proof.**

1. Constant input $s[n] = 1$ for all $n$ ("DC", zero frequency).
2. Use the commuted form (Section 1): $y[n] = \sum_m h[m]\,s[n-m] = \sum_m h[m]\cdot1 = \sum_m h[m]$.
3. So a constant $c$ comes out as $c\sum_m h[m]$. A smoother must have $\sum_m h[m] = 1$ so constants pass unchanged. ∎

**Check:** 5-point MA: $5 \times \frac15 = 1$; Savitzky–Golay: $\frac{-3 + 12 + 17 + 12 - 3}{35} = \frac{35}{35} = 1$ ✓.

---

## 6. Noise variance through an FIR filter: $\sigma^2\sum h^2$

**Set-up.** Input white noise: $\mathbb E[s[n]] = 0$, $\operatorname{Var}(s[n]) = \sigma^2$, and different samples uncorrelated: $\mathbb E[s[n]\,s[m]] = \sigma^2$ if $n = m$, else 0. **Proof.**

1. Output: $y[n] = \sum_m h[m]\,s[n-m]$ (Section 1 form).
2. Mean: $\mathbb E[y[n]] = \sum_m h[m]\,\mathbb E[s[n-m]] = 0$ (linearity), so $\operatorname{Var}(y[n]) = \mathbb E[y[n]^2]$.
3. Square the sum by writing it as a product of two copies with different indices:

   $$y[n]^2 = \Big(\sum_m h[m]s[n-m]\Big)\Big(\sum_l h[l]s[n-l]\Big) = \sum_m\sum_l h[m]h[l]\,s[n-m]\,s[n-l].$$

4. Take expectations (linearity; the $h$ values are constants):

   $$\mathbb E[y[n]^2] = \sum_m\sum_l h[m]h[l]\,\mathbb E\big[s[n-m]\,s[n-l]\big].$$

5. $\mathbb E[s[n-m]\,s[n-l]] = \sigma^2$ if $n - m = n - l$, i.e. $m = l$, else 0. So only the terms with $l = m$ survive:

   $$\mathbb E[y[n]^2] = \sum_m h[m]h[m]\,\sigma^2 = \sigma^2\sum_m h[m]^2. \qquad\blacksquare$$

**Check:** 5-point MA: $\sum h^2 = 5\times\frac{1}{25} = 0.2$ (noise variance cut to 20 %); SG: $\frac{9 + 144 + 289 + 144 + 9}{35^2} = \frac{595}{1225} = 0.486$ (48.6 %).

---

## 7. The convolution theorem

**Claim.** If $y = s*h$, then $Y(e^{j\omega}) = S(e^{j\omega})\,H(e^{j\omega})$.

**Proof.**

1. Definition of the DTFT of $y$, then substitute the convolution:

   $$Y(e^{j\omega}) = \sum_n y[n]e^{-j\omega n} = \sum_n\Big(\sum_k s[k]h[n-k]\Big)e^{-j\omega n}.$$

2. Split the exponential, since $n = k + (n - k)$: $e^{-j\omega n} = e^{-j\omega k}\,e^{-j\omega(n-k)}$. So

   $$Y = \sum_n\sum_k s[k]e^{-j\omega k}\;h[n-k]e^{-j\omega(n-k)}.$$

3. Swap the sums: $Y = \sum_k\sum_n s[k]e^{-j\omega k}\;h[n-k]e^{-j\omega(n-k)}$.
4. Take $s[k]e^{-j\omega k}$ out of the inner sum (it doesn't depend on $n$): $Y = \sum_k s[k]e^{-j\omega k}\Big(\sum_n h[n-k]e^{-j\omega(n-k)}\Big)$.
5. In the inner sum, re-index with $m = n - k$: $\sum_m h[m]e^{-j\omega m} = H(e^{j\omega})$, the same for every $k$.
6. So $Y = H(e^{j\omega})\sum_k s[k]e^{-j\omega k} = H(e^{j\omega})\,S(e^{j\omega})$. ∎

**Check** at $\omega = 0.7$ with the running example: computing $Y$ directly from $y = [2, 4, 2.5, 0.5]$ and computing $S\cdot H$ from $s$ and $h$ both give $5.2319 - 5.4721j$ ✓.

**Eigenfunction view** (note 3 Section 5) is the special case $s[n] = e^{j\omega_0n}$:

1. $y[n] = \sum_m h[m]\,e^{j\omega_0(n-m)}$.
2. Split the exponential: $= \sum_m h[m]\,e^{j\omega_0n}e^{-j\omega_0m}$.
3. $e^{j\omega_0n}$ doesn't depend on $m$: $= e^{j\omega_0n}\sum_m h[m]e^{-j\omega_0m} = H(e^{j\omega_0})\,e^{j\omega_0n}$.

So a complex sinusoid comes out as the **same** sinusoid times the complex number $H(e^{j\omega_0})$: scaled by $\lvert H\rvert$ and phase-shifted by $\arg H$.

**Dual (used for leakage, note 6).** Multiplication in time is (periodic) convolution in frequency: $x[n]w[n] \;\leftrightarrow\; \frac{1}{2\pi}\int_{-\pi}^{\pi}X(e^{j\theta})\,W(e^{j(\omega-\theta)})\,d\theta$. *Proof.*

1. DTFT of the product: $\sum_n x[n]w[n]e^{-j\omega n}$.
2. Replace $x[n]$ by its inverse DTFT: $x[n] = \frac{1}{2\pi}\int X(e^{j\theta})e^{j\theta n}d\theta$:

   $$\sum_n\Big(\frac{1}{2\pi}\int X(e^{j\theta})e^{j\theta n}d\theta\Big)w[n]e^{-j\omega n}.$$

3. Swap sum and integral: $\frac{1}{2\pi}\int X(e^{j\theta})\Big(\sum_n w[n]e^{j\theta n}e^{-j\omega n}\Big)d\theta$.
4. Combine exponents: $e^{j\theta n}e^{-j\omega n} = e^{-j(\omega-\theta)n}$, so the inner sum is $\sum_n w[n]e^{-j(\omega-\theta)n} = W(e^{j(\omega-\theta)})$. ∎

---

## 8. Zero phase for symmetric kernels

**Claim.** If $h[m] = h[-m]$ for all $m$ (centred and symmetric), then $H(e^{j\omega})$ is real: the filter adds no phase shift, so it doesn't move features in time. **Proof.**

1. $H(e^{j\omega}) = \sum_m h[m]e^{-j\omega m}$. Split into $m = 0$, $m > 0$, $m < 0$: $= h[0] + \sum_{m\ge1}h[m]e^{-j\omega m} + \sum_{m\le-1}h[m]e^{-j\omega m}$.
2. In the last sum write $m = -m'$ with $m' \ge 1$, and use $h[-m'] = h[m']$: $\sum_{m'\ge1}h[m']e^{j\omega m'}$.
3. Rename $m'$ back to $m$ and combine the two sums: $H = h[0] + \sum_{m\ge1}h[m]\big(e^{-j\omega m} + e^{j\omega m}\big)$.
4. Euler (1a Section 0): $e^{-j\omega m} + e^{j\omega m} = 2\cos(\omega m)$. So

   $$H(e^{j\omega}) = h[0] + 2\sum_{m\ge1}h[m]\cos(\omega m),$$

   a sum of real numbers. ∎

**Check:** centred 3-point MA, $h[-1] = h[0] = h[1] = \frac13$: $H = \frac13 + 2\cdot\frac13\cos\omega = \frac{1 + 2\cos\omega}{3}$. At $\omega = \pi/2$: $\frac13$; at $\omega = \pi$: $-\frac13$ (real; the negative sign is a flip, not a time shift).

---

## 9. Cross-correlation is a convolution (used in note 12)

**Claim.** $r_{ab}[\tau] = \sum_n a[n]\,b[n+\tau]$ equals $(\tilde a * b)[\tau]$, where $\tilde a[n] = a[-n]$ (time-reversed $a$). **Proof.**

1. $(\tilde a * b)[\tau] = \sum_k\tilde a[k]\,b[\tau - k] = \sum_k a[-k]\,b[\tau - k]$.
2. Re-index with $n = -k$ (so $k = -n$ and $\tau - k = \tau + n$): $= \sum_n a[n]\,b[\tau + n] = r_{ab}[\tau]$. ∎

**Check:** $a = [1, 2]$, $b = [0, 1, 2]$. Directly: $r[0] = 1\cdot0 + 2\cdot1 = 2$, $r[1] = 1\cdot1 + 2\cdot2 = 5$, $r[2] = 1\cdot2 = 2$, $r[-1] = 2\cdot0 = 0$. Convolving the reversed $a = [2, 1]$ with $b$: $[0, 2, 5, 2]$, the same values ✓. In frequency (Section 7 plus time reversal), $R_{ab} = \overline{A}\,B$ for real signals.

---

## Exercises

1. Show two 3-point moving averages in series equal the kernel $\frac19(1,2,3,2,1)$ (Section 2): write out the 5 output samples of the convolution by hand.
2. Verify Section 6 numerically: filter white noise with the SG kernel and compare the output variance with $0.486\,\sigma^2$.

## See also (other sources)

- [[Correlation theorem]]
