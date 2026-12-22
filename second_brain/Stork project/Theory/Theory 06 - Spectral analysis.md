---
type: theory
subject: Stork project theory
---
# Theory 06 - Spectral analysis

Project: [[White stork GPS project]] · Proofs: [[Theory 06a - Proofs for note 6]]

**6 · Spectral analysis: DFT, Lomb–Scargle and the daily cycle (`signal/`)**

## 1. Question

Do storks have a daily activity rhythm, and is it real or produced by the tag schedule (which itself records only 02:00–20:00 UTC every day)?

Signal: activity fraction in 30-min bins, $y_j = \text{mean of } a[n]$ over the bin, with $a[n] = \mathbb{1}(d[n] \ge 15\,\text{m})$.

---

## 2. The DFT / FFT (regular sampling)

For $N$ uniformly spaced samples $y[n]$:

$$
Y[k] = \sum_{n=0}^{N-1} y[n]\, e^{-j 2\pi k n / N},
\qquad f_k = \frac{k}{N\,\Delta t}
$$

**Periodogram:** $P[k] = \frac{1}{N}\lvert Y[k]\rvert^2$ (power at frequency $f_k$). **Parseval:** $\sum_n y[n]^2 = \frac{1}{N}\sum_k \lvert Y[k]\rvert^2$, so power partitions the variance across frequencies.

Key facts:

- **Resolution:** $\Delta f = 1/(N\Delta t)$ = 1 / total duration. One year of data resolves periods near 24 h very finely.
- **Nyquist:** $f_{\max} = 1/(2\Delta t)$. With 30-min bins: shortest period 1 h (the analysis uses ≥ 2 h).
- **Leakage:** a finite record = signal × rectangular window, so each peak is convolved with a sinc and leaks into neighbours.
- **Requires uniform, gap-free samples.** The nightly 6-h gap would need invented values (zeros or interpolation), which **creates** a 24-h pattern by itself.

---

## 3. Lomb–Scargle (irregular sampling)

Lomb–Scargle fits, for each trial frequency $\omega$, the model $y(t) \approx A\cos\omega(t-\tau) + B\sin\omega(t-\tau)$ by least squares to the samples that **exist**, and reports the fit quality as power:

$$
P(\omega) = \frac{1}{2}\left[
\frac{\big(\sum_j \tilde y_j \cos\omega(t_j-\tau)\big)^2}{\sum_j \cos^2\omega(t_j-\tau)}
+ \frac{\big(\sum_j \tilde y_j \sin\omega(t_j-\tau)\big)^2}{\sum_j \sin^2\omega(t_j-\tau)}
\right]
$$

with $\tilde y_j = y_j - \bar y$ and the offset $\tau$ chosen so the sine and cosine terms are orthogonal:

$$
\tan(2\omega\tau) = \frac{\sum_j \sin 2\omega t_j}{\sum_j \cos 2\omega t_j}
$$

- For uniform, gap-free data it reduces to the classical periodogram.
- **Normalised** power (divided by the variance) ≈ fraction of variance explained by a sinusoid at that period: this project's 0.08–0.14 at 24 h.
- No invented night values: gaps are simply absent samples.

---

## 4. The sampling itself has a spectrum (spectral window)

If the samples occur only by day, the **sampling pattern** is periodic with 24 h. Any periodogram of irregular data is affected by this "spectral window": even a signal with **no** rhythm can show power at 24 h, simply because "daytime samples" and "missing night" alternate. That's why a **null model** is needed.

---

## 5. The null model: within-day rotation

For each day, rotate that day's activity sequence by a random offset (keeping it within the day's recorded samples), then recompute the periodogram; repeat 200 times.

- **Kept:** sampling times (so the same spectral window), and the within-day bout structure / autocorrelation.
- **Destroyed:** only a consistent time-of-day pattern.

A plain shuffle would destroy autocorrelation too, making the null too easy to beat. **p-value:** $p = \frac{1 + \#\{\text{null} \ge \text{observed}\}}{1 + n}$. With $n = 200$ and no null run reaching the observed power, $p = 1/201 \approx 0.005$: the smallest possible, not an exact value.

**Result:** 24.0 h peak for all four storks, power 0.08–0.14 vs null 95 % ≈ 0.002 (~50–70× above).

---

## 6. Harmonics

A daily pattern that is **not** a pure sine produces power at integer multiples of the base frequency.

### 6a. The Fourier series (complete version)

A signal with period $T$ ($T = 24$ h here; fundamental frequency $f_0 = 1/T$, angular $\omega_0 = 2\pi/T$) can be written as a sum of a constant and sinusoids at the **harmonics** $h f_0$, $h = 1, 2, \dots$

#### Sine–cosine form

$$
y(t) = a_0 + \sum_{h=1}^{\infty}\big(a_h\cos(h\omega_0 t) + b_h\sin(h\omega_0 t)\big)
$$

with coefficients (integrals over any one period):

$$
a_0 = \frac1T\int_0^T y(t)\,dt \ \ (\text{the mean}),\qquad
a_h = \frac2T\int_0^T y(t)\cos(h\omega_0 t)\,dt,\qquad
b_h = \frac2T\int_0^T y(t)\sin(h\omega_0 t)\,dt .
$$

*Why these formulas:* over one period, $\cos(h\omega_0t)$ and $\sin(k\omega_0t)$ are **orthogonal**: $\int_0^T\cos(h\omega_0t)\cos(k\omega_0t)\,dt = \frac T2$ if $h = k \ge 1$, else 0 (same for sin·sin), and $\int_0^T\cos(h\omega_0t)\sin(k\omega_0t)\,dt = 0$ always. (Proof: product-to-sum identities, 1a Section 0, turn each product into cosines or sines of $(h\pm k)\omega_0t$, which integrate to 0 over a period unless the frequency is 0.) Multiply $y(t)$ by one basis function and integrate: every other term drops out, leaving its coefficient.

#### Amplitude–phase form

One sinusoid per harmonic:

$$
y(t) = a_0 + \sum_{h\ge1} A_h\cos(h\omega_0t - \theta_h),\qquad
A_h = \sqrt{a_h^2 + b_h^2},\quad \theta_h = \operatorname{atan2}(b_h, a_h)
$$

(expand with $\cos(a-b)$: $A_h\cos\theta_h = a_h$, $A_h\sin\theta_h = b_h$). $A_h$ is the harmonic's **amplitude**, $\theta_h/(h\omega_0)$ the time of its peak; for $h = 1$ this is the daily **acrophase** used in cosinor analysis.

#### Complex form

Using Euler's formula (1a Section 0):

$$
y(t) = \sum_{h=-\infty}^{\infty} c_h e^{jh\omega_0t},\qquad
c_h = \frac1T\int_0^T y(t)e^{-jh\omega_0t}dt,
$$

with $c_0 = a_0$, $c_h = \tfrac12(a_h - jb_h)$, $c_{-h} = \overline{c_h}$ for real $y$, so $A_h = 2\lvert c_h\rvert$.

#### Power (Parseval for series)

$$
\frac1T\int_0^T y(t)^2\,dt = a_0^2 + \frac12\sum_{h\ge1}A_h^2 = \sum_h\lvert c_h\rvert^2 .
$$

Each harmonic carries power $A_h^2/2$: this is what a periodogram peak measures.

#### Convergence

For a piecewise smooth $y$, the series equals $y(t)$ wherever $y$ is continuous and the midpoint of the jump where it jumps; near a jump the partial sums overshoot by ~9 % (**Gibbs phenomenon**). Sharp edges (an on/off pattern) need many harmonics; smooth shapes need few.

#### Sampled signals

With $N$ samples per period (288 for 5-min data over 24 h), only harmonics up to $h = N/2$ (the Nyquist limit, note 5) can be represented, and the integrals become sums: the coefficients are the DFT $Y[h]/N = c_h$ (6a Section 1).

#### Worked example

(Proof in 6a Section 5.) Activity = 1 for $W = 11$ h each day, else 0. Then $a_0 = W/T = 0.458$ and $A_h = 2\frac WT\lvert\operatorname{sinc}(hW/T)\rvert$ = 0.63, 0.08, 0.20, 0.08, 0.10 for $h = 1..5$; Parseval checks: $a_0^2 + \frac12\sum A_h^2 = 0.458$ = the mean square of the 0/1 signal.

Peaks at 24/2 = 12 h, 24/3 = 8 h, 24/4 = 6 h, 24/5 = 4.8 h are these harmonics. A **flat-topped plateau** (activity ~40–55 % from 06 to 17 h, low at the edges) resembles a rectangular pulse, whose Fourier coefficients decay like a sinc: strong odd and even harmonics. They are **not separate rhythms**.

---

## 7. What it tells you about behaviour

- Activity plateau during daylight fits soaring birds that depend on thermals.
- Ingo's higher edge-of-day activity may relate to his Moroccan wintering and 20-min winter schedule; worth checking before interpreting.
- **For the ABM:** the model uses a time-homogeneous Markov chain, so it has no daily cycle. Known simplification.

---

## Try it

```python
import numpy as np
from scipy.signal import lombscargle
rng = np.random.default_rng(0)
# 20 days, samples only 02-20 h, every 30 min, activity = plateau + noise
t = np.array([d*24 + h for d in range(20) for h in np.arange(2, 20, 0.5)])
hour = t % 24
y = ((hour > 6) & (hour < 17)).astype(float)*0.5 + 0.05 + 0.1*rng.standard_normal(t.size)
periods = np.linspace(2, 48, 2000)
p = lombscargle(t, y - y.mean(), 2*np.pi/periods, normalize=True)
periods[np.argsort(p)[-5:]]        # 24 h and harmonics
# now a null: constant activity, same sampling -> how much 24 h power?
y0 = 0.3 + 0.1*rng.standard_normal(t.size)
lombscargle(t, y0 - y0.mean(), 2*np.pi/np.array([24.0]), normalize=True)
```

---

## Interview questions

- Why Lomb–Scargle and not an FFT here?
- What is the spectral window, and why is it a problem with a day-only tag?
- Explain your null model. Why not just shuffle?
- Why is p = 0.005 a lower bound, not an exact p-value?
- What are the 12 h and 8 h peaks?
- What does a normalised power of 0.1 mean?

---

## Open checks

- Confirm the activity series is mean-subtracted before Lomb–Scargle.
- Confirm the null rotates within each day's *recorded* window (not across the night gap).
- Check the period grid always includes exactly 24 h and 12 h (Day 5 note).

## See also (other sources)

- [[Spatial vs frequency-domain filtering]]
- [[Implementing the Fourier transform]]
- [[Fourier series symmetry - even and odd harmonics]]
- [[Fourier series example with period 4]]
