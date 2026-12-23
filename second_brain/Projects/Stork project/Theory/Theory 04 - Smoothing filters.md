---
type: theory
subject: Stork project theory
---
# Theory 04 - Smoothing filters

Project: [[White stork GPS project]] · Proofs: [[Theory 04a - Proofs for note 4]]

**4 · Smoothing: moving average and Savitzky–Golay (`features/`)**

## 1. Linear filters as convolution

(Full review of the convolution, impulse response and the convolution theorem: note 3.)

A causal or centred **FIR filter** with coefficients $h[m]$, $m=-k..k$:

$$
y[n] = (x * h)[n] = \sum_{m=-k}^{k} h[m]\, x[n-m]
$$

It is **linear and time-invariant (LTI)**, so it is fully described by its **frequency response**

$$
H(e^{j\omega}) = \sum_{m=-k}^{k} h[m]\, e^{-j\omega m}, \qquad \omega \in [-\pi, \pi]
$$

where $\omega = 2\pi f \Delta t$ (radians per sample). On a 5-min grid, $\omega = \pi$ is the **Nyquist frequency**: a period of 2 samples = 10 min.

---

## 2. Moving average (MA)

$$
h[m] = \frac{1}{2k+1}, \quad m = -k..k
\qquad\Rightarrow\qquad
H(e^{j\omega}) = \frac{1}{2k+1}\,\frac{\sin\big((2k+1)\omega/2\big)}{\sin(\omega/2)}
$$

(a periodic sinc, the **Dirichlet kernel**; real because $h$ is symmetric, so zero phase).

- **Low-pass:** passes slow variation, attenuates fast variation.
- First zero at $\omega = 2\pi/(2k+1)$: for 5 points, a period of 5 samples = **25 min** is removed completely.
- Large **side lobes**: some high frequencies leak through with flipped sign.
- **Biased on curves.** For a parabola $x[n] = a n^2$: $\frac{1}{5}\sum_{m=-2}^{2} a(n+m)^2 = a n^2 + 2a$, an offset of $+2a$. With $a = 0.5$ that is the "+1" bias measured in Day 4.

---

## 3. Savitzky–Golay (SG)

**Idea:** in each window, fit a polynomial of degree $p$ by least squares and take its value at the centre.

For window positions $m = -k..k$, fit $x[n+m] \approx \sum_{i=0}^{p} c_i m^i$. In matrix form with the Vandermonde matrix $A_{mi} = m^i$:

$$
\mathbf{c} = (A^\top A)^{-1} A^\top \mathbf{x}_{\text{window}}, \qquad
y[n] = c_0
$$

Because $c_0$ is a fixed linear combination of the window values, **SG is also an FIR filter**: $h$ is the first row of $(A^\top A)^{-1}A^\top$. For $k=2$ (5 points), $p=2$:

$$
h = \tfrac{1}{35}\,(-3,\ 12,\ 17,\ 12,\ -3)
$$

Properties:

- **Exact for polynomials up to degree $p$:** a parabola passes unchanged (unlike the MA). So peaks and curves keep their height and position better.
- Flatter passband, wider than the MA of the same length; less attenuation of real fast changes, but still a low-pass filter.
- Negative coefficients at the edges are what "undo" the curvature bias.

---

## 4. The trade-off in this project: noise vs. signal time scale

Smoothing helps only when **noise varies faster than the behaviour**. Here:

| Time scale | Value |
|---|---|
| GPS noise | independent per fix (white): all frequencies |
| Flight bouts | median 1 step; 84 % ≤ 10 min (≤ 2 steps) |
| SG window | 5 points = 25 min |

The behaviour lives at the **same frequencies** as the noise, so any low-pass filter removes real signal too. Measured (Day 4):

| Variant | Median abs. turn | Flight speed change |
|---|---|---|
| raw | 34° | 0 |
| SG 5 pts, order 2 | 14° | −/+ 19 % (median) |
| MA 5 pts | much lower | −/+ 36 % |

Noise reduction gained: still-step 3.5 m → 2.8 m only. **Decision: features use raw positions**; SG is a sensitivity variant. This is a textbook case of "don't filter when signal and noise overlap in frequency".

### Why smoothing straightens paths

A turn is a change of direction over ~1 sample, i.e. high-frequency content in $x[n], y[n]$. Low-pass filtering rounds corners, so turning angles shrink (34° → 14°) and back-and-forth foraging looks more directed. Speeds of short flights drop because their peak is spread over the window.

---

## 5. Noise reduction, quantified

For white noise with variance $\sigma^2$, an FIR filter's output variance is $\sigma^2 \sum_m h[m]^2$:

- MA 5: $\sum h^2 = 5 \cdot (1/5)^2 = 0.2$ (noise std × 0.45)
- SG 5, p=2: $\sum h^2 = (9+144+289+144+9)/35^2 \approx 0.486$ (std × 0.70)

So SG removes **less noise** than an MA of the same length; that is the price of not biasing curves.

---

## Try it

```python
import numpy as np
from scipy.signal import savgol_filter, freqz
t = np.arange(20.0); y = 0.5 * t**2
savgol_filter(y, 5, 2)[2:-2] - y[2:-2]          # ~0
np.convolve(y, np.ones(5)/5, "same")[2:-2] - y[2:-2]   # +1
# frequency responses
h_ma = np.ones(5)/5
h_sg = np.array([-3,12,17,12,-3])/35
w, H1 = freqz(h_ma); _, H2 = freqz(h_sg)
# plot abs(H1), abs(H2) vs w/pi: SG passes more of the high band
```

---

## Interview questions

- Why is SG better than a moving average for paths?
- Show that SG is a linear filter. What are its 5-point coefficients?
- What does a 25-min window remove, in frequency terms?
- Why did you decide not to smooth? What evidence?
- When *would* smoothing be the right choice? (Noise much faster than the behaviour, e.g. 1 Hz bursts analysed for 5-min behaviour.)

---

## Open checks

- Confirm SG is applied in a local metric projection (x, y in metres) and that features are then computed back with exact spherical formulas.
- Confirm smoothing never crosses segment boundaries.

## See also (other sources)

- [[Spatial vs frequency-domain filtering]]
