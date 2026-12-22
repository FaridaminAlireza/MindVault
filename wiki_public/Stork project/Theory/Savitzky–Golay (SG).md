---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/4_smoothing_filters.md
part_of: "[[Theory 04 - Smoothing filters]]"
tags: [stork-project/theory, level/2-core]
---
# Savitzky–Golay (SG)

From [[Theory 04 - Smoothing filters]] (section: 3. Savitzky–Golay (SG))

**Idea:** in each window, fit a polynomial of degree $p$ by least squares and
take its value at the centre.

For window positions $m = -k..k$, fit $x[n+m] \approx \sum_{i=0}^{p} c_i m^i$.
In matrix form with the Vandermonde matrix $A_{mi} = m^i$:

$$
\mathbf{c} = (A^\top A)^{-1} A^\top \mathbf{x}_{\text{window}}, \qquad
y[n] = c_0
$$

Because $c_0$ is a fixed linear combination of the window values, **SG is also
an FIR filter**: $h$ is the first row of $(A^\top A)^{-1}A^\top$.
For $k=2$ (5 points), $p=2$:

$$
h = \tfrac{1}{35}\,(-3,\ 12,\ 17,\ 12,\ -3)
$$

Properties:
- **Exact for polynomials up to degree $p$:** a parabola passes unchanged
  (unlike the MA). So peaks and curves keep their height and position better.
- Flatter passband, wider than the MA of the same length; less attenuation of
  real fast changes, but still a low-pass filter.
- Negative coefficients at the edges are what "undo" the curvature bias.

## Topics

[[Curvature]] · [[Frequency-domain filtering]] · [[Least squares]]
