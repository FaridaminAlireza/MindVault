---
type: concept
subject: Calculus
---
# Angular frequency

Index: [[Mathematics/Calculus/index|Calculus]]

*Frequency vs angular (circular) frequency*

![[angular_frequency.png|560]]
*Figure: sin(ωt) with frequency f = 2 Hz: one cycle takes T = 1/f = 0.5 s. The angular frequency ω = 2πf = 12.57 rad/s counts radians per second, because each cycle is a full turn of 2π radians.*

## Key idea

### 1) Frequency (f)

- **Symbol:** $f$
- **Unit:** Hertz (Hz) = cycles per second
- **Meaning:** How many complete cycles happen per second.
- **Example:** If a signal repeats 10 times per second: $f = 10$ Hz

### 2) Angular (Circular) Frequency (ω)

- **Symbol:** $\omega$
- **Unit:** radians per second (rad/s)
- **Meaning:** How fast the phase angle changes in radians per second.

Since one full cycle $= 2\pi$ radians:

$$\omega = 2\pi f, \qquad f = \frac{\omega}{2\pi}$$

### Why Two Different Quantities?

- In electronics & signal processing: $\sin(2\pi f t)$
- In physics & differential equations: $\sin(\omega t)$

Using $\omega$ makes equations cleaner (no repeated $2\pi$).

### Relationship Between Cycles and Radians

One full cycle = 360° = $2\pi$ radians.

If $f = 5$ Hz, then 5 cycles happen in 1 second (each cycle = $2\pi$ radians). So in one second, phase advances:

$$5 \times 2\pi = 10\pi \text{ radians}$$

This is radians per second — not total radians in general, but rate of phase change.

### Why Is This Important?

> Because oscillations are rotations in disguise.

A sine wave $\sin(\omega t)$ is the vertical projection of uniform circular motion.

- Instead of asking: *"How many cycles per second?"*
- Physicists ask: *"How fast is the angle changing?"*

That rate is angular frequency ($\omega$).

### When Is One Cycle = 2π?

One cycle equals $2\pi$ when we measure phase in radians. This happens when:

- Using sine/cosine
- Using complex exponentials $e^{i\theta}$
- Solving differential equations
- Doing Fourier transforms
- Studying rotations
- Physics oscillators

Because $\sin(\theta) = \sin(\theta + 2\pi)$, periodicity in radians is always $2\pi$.

### When Is One Cycle NOT 2π?

Only when measuring differently:

- **Degrees:** One cycle = 360°
- **Time domain:** One cycle = period $T$ ($T = 1/f$)
- **Spatial waves:** One cycle = wavelength $\lambda$

So "one cycle" depends on what variable you're measuring.

**Domain Comparison:**

| Domain | One cycle |
|---|---|
| Radians | $2\pi$ |
| Degrees | 360° |
| Time | $T$ seconds |
| Space | $\lambda$ meters |

But in phase space, one cycle is always $2\pi$.

### Why Physicists Prefer ω?

Harmonic oscillator equation:

$$\frac{d^2x}{dt^2} + \omega^2 x = 0$$

If written with frequency:

$$\frac{d^2x}{dt^2} + (2\pi f)^2 x = 0$$

Using $\omega$ keeps equations simpler.

### Deep Intuition

Think of oscillation as rotation. Constant rotation speed → constant angular frequency. Sine wave = projection of rotation. So:

- $f$ = how many laps per second
- $\omega$ = how fast the angle is sweeping

Mathematically: $\omega = \dfrac{d\theta}{dt}$

> Oscillation = rotation in disguise.
