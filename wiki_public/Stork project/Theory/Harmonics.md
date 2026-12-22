---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/6_spectral_analysis.md
part_of: "[[Theory 06 - Spectral analysis]]"
tags: [stork-project/theory, level/1-foundation]
---
# Harmonics

From [[Theory 06 - Spectral analysis]] (section: 6. Harmonics)

A daily pattern that is **not** a pure sine produces power at integer
multiples of the base frequency.

### 6a. The Fourier series (complete version)
A signal with period $T$ ($T = 24$ h here; fundamental frequency $f_0 = 1/T$,
angular $\omega_0 = 2\pi/T$) can be written as a sum of a constant and
sinusoids at the **harmonics** $h f_0$, $h = 1, 2, \dots$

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

*Why these formulas:* over one period, $\cos(h\omega_0t)$ and $\sin(k\omega_0t)$ are
**orthogonal**: $\int_0^T\cos(h\omega_0t)\cos(k\omega_0t)\,dt = \frac T2$ if $h = k \ge 1$, else 0
(same for sin·sin), and $\int_0^T\cos(h\omega_0t)\sin(k\omega_0t)\,dt = 0$ always.
(Proof: product-to-sum identities, [[Theory 01a - Proofs for note 1|1a Section 0]], turn each product into cosines or
sines of $(h\pm k)\omega_0t$, which integrate to 0 over a period unless the
frequency is 0.) Multiply $y(t)$ by one basis function and integrate: every
other term drops out, leaving its coefficient.

#### Amplitude–phase form

One sinusoid per harmonic:

$$
y(t) = a_0 + \sum_{h\ge1} A_h\cos(h\omega_0t - \theta_h),\qquad
A_h = \sqrt{a_h^2 + b_h^2},\quad \theta_h = \operatorname{atan2}(b_h, a_h)
$$

(expand with $\cos(a-b)$: $A_h\cos\theta_h = a_h$, $A_h\sin\theta_h = b_h$). $A_h$ is the
harmonic's **amplitude**, $\theta_h/(h\omega_0)$ the time of its peak; for $h = 1$
this is the daily **acrophase** used in cosinor analysis.

#### Complex form

Using Euler's formula ([[Theory 01a - Proofs for note 1|1a Section 0]]):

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

For a piecewise smooth $y$, the series equals $y(t)$ wherever
$y$ is continuous and the midpoint of the jump where it jumps; near a jump the
partial sums overshoot by ~9 % (**Gibbs phenomenon**). Sharp edges (an
on/off pattern) need many harmonics; smooth shapes need few.

#### Sampled signals

With $N$ samples per period (288 for 5-min data over
24 h), only harmonics up to $h = N/2$ (the Nyquist limit, [[Theory 05 - Resampling, interpolation and aliasing|note 5]]) can be
represented, and the integrals become sums: the coefficients are the DFT
$Y[h]/N = c_h$ ([[Theory 06a - Proofs for note 6|6a Section 1]]).

#### Worked example

(Proof in [[Theory 06a - Proofs for note 6|6a Section 5]].) Activity = 1 for $W = 11$ h each day, else 0.
Then $a_0 = W/T = 0.458$ and $A_h = 2\frac WT\lvert\operatorname{sinc}(hW/T)\rvert$ =
0.63, 0.08, 0.20, 0.08, 0.10 for $h = 1..5$; Parseval checks: $a_0^2 + \frac12\sum A_h^2 = 0.458$
= the mean square of the 0/1 signal.

Peaks at 24/2 = 12 h, 24/3 = 8 h, 24/4 = 6 h, 24/5 = 4.8 h are these
harmonics. A **flat-topped plateau** (activity ~40–55 % from 06 to 17 h, low
at the edges) resembles a rectangular pulse, whose Fourier coefficients decay
like a sinc: strong odd and even harmonics. They are **not separate rhythms**.

## Topics

[[Fourier series]] · [[Integration]] · [[Periodogram and spectrum]] · [[Sampling and aliasing]]

## See also (other sources)

- [[Fourier series symmetry - even and odd harmonics]]
- [[Fourier series example with period 4]]
