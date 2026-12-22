---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/1a_proofs_signals_and_geometry.md
part_of: "[[Theory 01a - Proofs for note 1]]"
tags: [stork-project/theory, level/2-core]
---
# Turning angle - wrapping and sign

From [[Theory 01a - Proofs for note 1]] (section: 3. Turning angle: wrapping and sign)

> **Purpose.** The turning angle $\phi_{\text{turn}}[n]$ measures how sharply the bird changes
> direction between two steps: near 0 for straight flight, large for tortuous
> foraging. It is one of the key features for classifying behaviour ([[Theory 07 - Statistical classification|note 7]]).
> Two details must be right: the angle must go the **short way round**
> (wrapping), and left and right turns must get consistent **signs**.

#### Why wrapping is needed

Bearings live on a circle: 350° and 10° are only
20° apart (through north), but subtracting the numbers gives 340°. A turning
angle must be the **short way round**, a value between −180° and +180°.

![[fig1a_turning_angle_wrap.png|482]]

*Figure 1a-4. Left: previous heading 350°, new heading 10°. The raw
difference $\beta[n-1] - \beta[n] = 340°$ goes the long way round (dashed); wrapping gives
−20°, the short way: a 20° right turn. Right: sign convention, flying east
(90°) and turning to 45° is a left turn (+45°); turning to 135° is a right
turn (−45°).*

#### Wrap

$\operatorname{wrap}(x) = \operatorname{atan2}(\sin x, \cos x)$. Since $\sin$ and $\cos$ repeat every
$2\pi$, $\sin(x + 2\pi k) = \sin x$ and $\cos(x + 2\pi k) = \cos x$ for any whole number $k$, so
atan2 returns the one angle in $(-\pi, \pi]$ that differs from $x$ by a multiple of
$2\pi$. $\blacksquare$

**Example.**

Bearings $\beta[n-1] = 350°$, $\beta[n] = 10°$.
Raw difference $\beta[n-1] - \beta[n] = 350° - 10° = 340°$. $\sin 340° = -\sin 20° = -0.342$,
$\cos 340° = \cos 20° = 0.940$, so $\operatorname{atan2}(-0.342, 0.940) = -20°$. The bird turned 20°
**right** (clockwise from 350° through north to 10°), which the sign
convention below gives as $-20°$. ✓

#### Alternative: the modulo formula (in degrees)

$$\operatorname{wrap}(\Delta\beta) = \big((\Delta\beta + 180°) \bmod 360°\big) - 180°,\qquad \Delta\beta = \beta[n-1] - \beta[n].$$

**How it works, step by step:**

1. **Shift up by 180°.** The target interval $[-180°, 180°)$ becomes $[0°, 360°)$.
2. **Reduce modulo 360°.** $a \bmod 360°$ is the remainder after removing whole
   turns: $a - 360°\cdot\lfloor a/360°\rfloor$, always in $[0°, 360°)$. Removing whole turns doesn't
   change a direction.
3. **Shift back down by 180°.** The result is in $[-180°, 180°)$ and differs from
   $\Delta\beta$ by a whole number of turns: it is the same turn, the short way. ∎

**Examples.**

- $\Delta\beta = 340°$: $340 + 180 = 520$; $520 \bmod 360 = 160$; $160 - 180 = -20°$ ✓ (same as atan2).
- $\Delta\beta = -340°$ (from 10° to 350°): $-340 + 180 = -160$; $-160 \bmod 360 = 200$ (add one
  turn); $200 - 180 = +20°$: a 20° left turn ✓.
- $\Delta\beta = 45°$: $225 \bmod 360 = 225$; $225 - 180 = 45°$ (already in range, unchanged) ✓.

**Comparison with atan2.**

| | $\operatorname{atan2}(\sin\Delta\beta, \cos\Delta\beta)$ | $((\Delta\beta + 180°) \bmod 360°) - 180°$ |
|---|---|---|
| Output range | $(-180°, 180°]$ | $[-180°, 180°)$ |
| Exactly 180° (U-turn) | $+180°$ | $-180°$ (same direction, other label) |
| Cost | two trig functions + atan2 | one addition, one modulo |
| Units | radians in the trig functions | works directly in degrees (or radians with $\pi$, $2\pi$) |
| Rounding | tiny trig rounding (e.g. 359.999…) | exact for exact inputs |

Both give the same answer except at exactly ±180°, where the two labels
describe the same reversal.

#### Pitfall

The modulo must be the **floor** version, whose result has the
sign of the divisor (Python `%`, NumPy `np.mod`). C's `fmod`, JavaScript `%` and
Java `%` keep the sign of the dividend, so for $\Delta\beta = -340°$ they return
$-160$ in step 2 and the formula gives $-340°$, not $+20°$ (checked
numerically). In those languages use atan2, or add 360° when the remainder is
negative.

#### Sign convention

Compass bearings increase **clockwise**. A **left** turn
is counter-clockwise, so the bearing **decreases**: $\beta[n] < \beta[n-1]$, which makes
$\beta[n-1] - \beta[n] > 0$. Hence $\phi_{\text{turn}}[n] = \operatorname{wrap}(\beta[n-1] - \beta[n]) > 0$ for a left
turn. $\blacksquare$

**Example.** Heading east ($\beta = 90°$) then north-east ($\beta = 45°$) is a left turn:
$\operatorname{wrap}(90° - 45°) = +45°$ ✓.

#### Why NaN for a still bird

If the true position doesn't change, the step
is the difference of two noise vectors (Section 5.4), whose direction is uniform
on the circle, so the "turn" is pure noise.

## Topics

[[Angles and bearings]] · [[Behaviour classification]]
