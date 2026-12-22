---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/6a_proofs_spectral.md
part_of: "[[Theory 06a - Proofs for note 6]]"
tags: [stork-project/theory, level/2-core]
---
# Harmonics of a non-sinusoidal daily pattern

From [[Theory 06a - Proofs for note 6]] (section: 5. Harmonics of a non-sinusoidal daily pattern)

A 24-h periodic signal has a Fourier series with frequencies $h/24$ h⁻¹ only
($h = 1, 2, \dots$; [[Theory 06 - Spectral analysis|note 6]] Section 6a): periods 24, 12, 8, 6, 4.8 h. A pure sine
has only $h = 1$; any other shape has more.

**Plateau example.** Activity = 1 for $0 \le t < W$ each day, else 0 (period $T = 24$ h).
**Claim.** $\lvert c_h\rvert = \frac WT\left\lvert\operatorname{sinc}\frac{hW}{T}\right\rvert$, with $\operatorname{sinc}(x) = \frac{\sin\pi x}{\pi x}$.
*Proof.*
1. Definition ([[Theory 06 - Spectral analysis|note 6]] Section 6a): $c_h = \frac1T\int_0^T y(t)e^{-j2\pi ht/T}dt = \frac1T\int_0^W e^{-j2\pi ht/T}dt$
   ($y = 1$ on $[0, W)$, 0 elsewhere).
2. Integrate ($\int e^{at}dt = e^{at}/a$ with $a = -j2\pi h/T$):
   $c_h = \frac1T\cdot\frac{e^{-j2\pi hW/T} - 1}{-j2\pi h/T} = \frac{1 - e^{-j2\pi hW/T}}{j2\pi h}$.
3. Take out $e^{-j\pi hW/T}$ (as in [[Theory 04a - Proofs for note 4|4a Section 1]]):
   $1 - e^{-j2\pi hW/T} = e^{-j\pi hW/T}\big(e^{j\pi hW/T} - e^{-j\pi hW/T}\big) = e^{-j\pi hW/T}\cdot2j\sin(\pi hW/T)$.
4. So $c_h = e^{-j\pi hW/T}\,\frac{2j\sin(\pi hW/T)}{j2\pi h} = e^{-j\pi hW/T}\,\frac{\sin(\pi hW/T)}{\pi h}$.
5. Magnitude ($\lvert e^{-j\theta}\rvert = 1$): $\lvert c_h\rvert = \frac{\lvert\sin(\pi hW/T)\rvert}{\pi h} = \frac WT\cdot\frac{\lvert\sin(\pi hW/T)\rvert}{\pi hW/T} = \frac WT\left\lvert\operatorname{sinc}\frac{hW}{T}\right\rvert$. ∎

**Numbers** for an idealised rectangle with $W = 11$ h: $\lvert c_h\rvert$ = 0.316, 0.041,
0.098, 0.040, 0.051 for $h = 1..5$ (amplitudes $A_h = 2\lvert c_h\rvert$, [[Theory 06 - Spectral analysis|note 6]] Section 6a).
$h = 2$ is **weak** here because $2W/T = 22/24 = 0.92$ is close to 1, where sinc is 0.
The real data show a strong 12-h peak, so the real daily profile is **not** a
clean rectangle: it has a gradual dawn rise, a later fall and day-to-day
variation in plateau length, all of which change the harmonic pattern.
**Meaning:** the 12, 8, 6, 4.8 h peaks come from the **shape** of one daily
rhythm, not from separate rhythms; their sizes describe that shape.

## Topics

[[Fourier series]] · [[Periodogram and spectrum]]
