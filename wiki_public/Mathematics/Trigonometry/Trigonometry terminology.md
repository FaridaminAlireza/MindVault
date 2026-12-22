---
type: concept
subject: Trigonometry
---
# Trigonometry terminology

Index: [[Mathematics/Trigonometry/index|Trigonometry]]

*Trigonometric terminology*

This document provides a thorough geometric and historical explanation of the six classical trigonometric functions:

> sine, cosine, tangent, cotangent, secant, cosecant

The exposition is primarily inspired by Classical Euclidean geometry, Unit circle, and right-triangle definitions.

![[trig_terminology.png|640]]
*Figure: Left: the right-triangle definitions of sine, cosine and tangent. Right: the same functions as lengths on the unit circle — sin θ and cos θ are the coordinates of P, tan θ is the tangent segment at x = 1 (the origin of the name), and sec θ is where the tangent line at P meets the x-axis.*

## Key idea

### 1. The geometric setup

We begin with a unit circle centered at the origin $(0, 0)$. Let:

- A ray from the origin form an angle $\theta$ with the positive x-axis.
- The ray intersects the unit circle at point $P = (\cos\theta, \sin\theta)$.

This single construction contains all six trigonometric functions. Alternatively, consider a right triangle with:

- Hypotenuse = 1
- Angle $\theta$ at the origin

The unit circle and right triangle viewpoints are equivalent.

### 2. Sine

**Historical origin:**

- The word "sine" comes from the Latin "sinus", meaning bay or fold.
- This arose from a mistranslation of the Arabic "jiba", itself a transliteration of the Sanskrit "jya", meaning chord or half-chord.

**Geometric meaning:** Sine measures a vertical length.

- **Definition (unit circle):** $\sin\theta$ = y-coordinate of point $P$
- **Definition (right triangle):** $\sin\theta$ = opposite / hypotenuse

**Geometric interpretation:** Draw a perpendicular from point $P$ to the x-axis. The length of this perpendicular is $\sin\theta$.

**Example:** If $\theta = 30°$, $\sin 30° = 1/2$

**Proof (unit circle):**

- The unit circle has radius 1.
- The y-coordinate of point $P$ is the vertical projection.
- Thus $\sin^2\theta + \cos^2\theta = 1$ (Pythagorean theorem).

### 3. Cosine (complementary sine)

**Name logic:**

- "co-" means complement.
- Cosine originally meant "sine of the complementary angle". That is: $\cos\theta = \sin(90° - \theta)$

**Geometric meaning:** Cosine measures a horizontal length.

- **Definition (unit circle):** $\cos\theta$ = x-coordinate of point $P$
- **Definition (right triangle):** $\cos\theta$ = adjacent / hypotenuse

**Geometric interpretation:** Drop a perpendicular from $P$ to the y-axis. The horizontal distance is $\cos\theta$.

**Example:** If $\theta = 60°$, $\cos 60° = 1/2$

**Proof:**

- In a right triangle, the adjacent side of $\theta$ is the opposite side of its complement.
- Thus cosine is a co-function of sine.

### 4. Tangent (the touching line)

**Etymology:** From Latin "tangere" = to touch.

**Geometric origin:**

- The tangent line touches the unit circle at exactly one point.
- Its length is the distance between the touching point (The point that ray with angle $\theta$ reaches the border of circle) and the intersection of tangent with the line passing the center and point $(1,0)$)

- **Definition:** $\tan\theta = \sin\theta / \cos\theta$
- **Right triangle definition:** $\tan\theta$ = opposite / adjacent

**Example:** If $\theta = 45°$, $\tan 45° = 1$

**Proof:** Similar triangles formed between the unit circle and tangent line yield $\tan\theta = y/x = \sin\theta/\cos\theta$.

### 5. Secant (the cutting line)

**Etymology:** From Latin "secare" = to cut.

**Geometric origin:** A secant line cuts the circle at two points.

- **Definition:** $\sec\theta = 1/\cos\theta$

**Geometric construction:**

- Extend the ray from the origin until it intersects the vertical tangent line
- The distance from the origin to this point is $\sec\theta$.

**Example:** If $\theta = 60°$, $\cos 60° = 1/2$, $\sec 60° = 2$

**Proof:** By similar triangles, the hypotenuse-like segment equals $1/\cos\theta$.

### 6. Cosecant (complementary secant)

**Name logic:** Cosecant means "secant of the complementary angle". That is: $\operatorname{cosec}\theta = \sec(90° - \theta)$

**Proof:**

Start with definitions:

$$\operatorname{cosec}(\theta) = \frac{1}{\sin(\theta)}, \qquad \sec(x) = \frac{1}{\cos(x)}$$

Now evaluate $\sec(90° - \theta)$:

$$\sec(90° - \theta) = \frac{1}{\cos(90° - \theta)}$$

Use complementary identity: $\cos(90° - \theta) = \sin(\theta)$. Substitute:

$$\sec(90° - \theta) = \frac{1}{\sin(\theta)}$$

But $1/\sin(\theta) = \operatorname{cosec}(\theta)$. Therefore: $\operatorname{cosec}(\theta) = \sec(90° - \theta)$

- **Algebraic definition:** $\operatorname{cosec}\theta = 1/\sin\theta$
- **Geometric meaning:** The cosecant corresponds to a vertical secant segment.

**Example:** If $\theta = 30°$, $\sin 30° = 1/2$, $\operatorname{cosec} 30° = 2$

### 7. Cotangent (complementary tangent)

**Name logic:** Cotangent means "tangent of the complementary angle". That is: $\cot\theta = \tan(90° - \theta)$

**Proof:**

Start with the definitions:

$$\cot(\theta) = \frac{\cos(\theta)}{\sin(\theta)}, \qquad \tan(x) = \frac{\sin(x)}{\cos(x)}$$

Now evaluate $\tan(90° - \theta)$:

$$\tan(90° - \theta) = \frac{\sin(90° - \theta)}{\cos(90° - \theta)}$$

Use complementary angle identities: $\sin(90° - \theta) = \cos(\theta)$, $\cos(90° - \theta) = \sin(\theta)$. Substitute:

$$\tan(90° - \theta) = \frac{\cos(\theta)}{\sin(\theta)}$$

But $\cos(\theta)/\sin(\theta) = \cot(\theta)$. Therefore: $\cot(\theta) = \tan(90° - \theta)$

- **Algebraic definition:** $\cot\theta = \cos\theta/\sin\theta$
- **Geometric meaning:** Ratio of horizontal to vertical lengths.
- **Right triangle definition:** $\cot\theta$ = adjacent / opposite

**Example:** If $\theta = 45°$, $\cot 45° = 1$

**Proof:** From $\tan\theta$ = opposite / adjacent, $\cot\theta$ is its complementary ratio.

### 8. Fundamental identities

**Pythagorean identity:**

$$\sin^2\theta + \cos^2\theta = 1$$

**Derived identities:**

$$1 + \tan^2\theta = \sec^2\theta, \qquad 1 + \cot^2\theta = \operatorname{cosec}^2\theta$$

**Proof:** These follow directly from the Pythagorean theorem applied to the geometric constructions.

### 9. Derivatives (Calculus Applications)

| | |
|---|---|
| $\frac{d}{dx}(\sin x)$ | $\cos x$ |
| $\frac{d}{dx}(\cos x)$ | $-\sin x$ |
| $\frac{d}{dx}(\tan x)$ | $\sec^2 x$ |
| $\frac{d}{dx}(\cot x)$ | $-\csc^2 x$ |
| $\frac{d}{dx}(\sec x)$ | $\sec x\tan x$ |
| $\frac{d}{dx}(\csc x)$ | $-\csc x\cot x$ |

### 10. Summary

| Function | Meaning of the name |
|---|---|
| sine | historical half-chord |
| cosine | sine of complement |
| tangent | touching line |
| secant | cutting line |
| cosecant | secant of complement |
| cotangent | tangent of complement |

> **Key insight:**
> - The "co-" functions are named for complements, not reciprocals.
> - Reciprocal interpretations came later.

**Ratios:**

- $\sin$ = opp/hyp, $\cos$ = adj/hyp, $\tan$ = opp/adj
- $\csc$ = hyp/opp, $\sec$ = hyp/adj, $\cot$ = adj/opp
- $\tan\theta = \sin\theta/\cos\theta$, $\cot\theta = \cos\theta/\sin\theta$

**Reciprocal Relationships:**

$$\csc\theta = \frac{1}{\sin\theta}, \qquad \sec\theta = \frac{1}{\cos\theta}, \qquad \cot\theta = \frac{1}{\tan\theta}$$

**Pythagorean Identities:**

$$\sin^2\theta + \cos^2\theta = 1, \qquad 1 + \tan^2\theta = \sec^2\theta, \qquad 1 + \cot^2\theta = \csc^2\theta$$
