---
type: concept
subject: Trigonometry
---
# Principal angles

Index: [[Mathematics/Trigonometry/index|Trigonometry]]

*Principal Angles in Trigonometry*

![[principal_angles.png|420]]
*Figure: Angles that differ by a multiple of 360° end on the same ray: 420° (blue spiral), −300° and 60° all give the principal angle 60°. The quadrant letters (CAST) show which functions are positive in each quadrant.*

## Key idea

### 1. Introduction

A **principal angle** is the smallest positive angle measured from the positive x-axis to a given ray in standard position.

In standard trigonometry, angles can have infinitely many equivalent rotations because adding or subtracting multiples of 360° (or $2\pi$ radians) produces the same terminal side. Therefore, every angle has a unique principal angle inside a fixed interval.

| Unit | Principal angle range |
|---|---|
| Degrees | $0° \le \theta < 360°$ |
| Radians | $0 \le \theta < 2\pi$ |

**Examples:**

- The angle 390° has a principal angle: $390° - 360° = 30°$
- The angle −45° has a principal angle: $-45° + 360° = 315°$
- The angle $17\pi/6$ (≈510°) has a principal angle: $17\pi/6 - 2\pi = 17\pi/6 - 12\pi/6 = 5\pi/6$

### 2. Coterminal Angles

Angles with the same terminal side but different rotations are called **coterminal angles**. General rule:

$$\theta_{\text{coterminal}} = \theta + 360° \times k \quad (\text{where } k \text{ is any integer})$$

$$\theta_{\text{coterminal}} = \theta + 2\pi \times k \quad (\text{in radians})$$

**Proof:** Rotating a full circle brings you back to the same direction → the sine and cosine values repeat every 360° or $2\pi$:

$$\cos(\theta + 2\pi) = \cos\theta, \qquad \sin(\theta + 2\pi) = \sin\theta \quad \text{(periodicity of sine and cosine)}$$

Thus, adding multiples of a full rotation does not change the position of the terminal side.

### 3. Periodicity Rules

#### 3.1 Sine and Cosine

$$\sin(\theta + 2\pi) = \sin\theta, \qquad \cos(\theta + 2\pi) = \cos\theta$$

**Proof:** Using unit circle definition: coordinates of a point on unit circle at $\theta$ are $(\cos\theta, \sin\theta)$. A full rotation ($2\pi$) returns the point to the same location → coordinates unchanged.

#### 3.2 Tangent

$$\tan(\theta + \pi) = \tan\theta$$

**Proof:**

$$\tan(\theta + \pi) = \frac{\sin(\theta + \pi)}{\cos(\theta + \pi)} = \frac{-\sin\theta}{-\cos\theta} = \frac{\sin\theta}{\cos\theta} = \tan\theta$$

So tangent repeats every $\pi$ radians (180°).

#### 3.3 Even-Odd Identities

| | |
|---|---|
| $\cos(-\theta) = \cos\theta$ | even function |
| $\sin(-\theta) = -\sin\theta$ | odd function |
| $\tan(-\theta) = -\tan\theta$ | odd function |

**Proof:** Using symmetry of unit circle: Cosine is x-coordinate (symmetric about y-axis). Sine is y-coordinate (symmetric about x-axis).

### 4. Quadrant Rules for Signs

| Quadrant | Range | sin | cos | tan |
|---|---|---|---|---|
| I | 0° to 90° | + | + | + |
| II | 90° to 180° | + | − | − |
| III | 180° to 270° | − | − | + |
| IV | 270° to 360° | − | + | − |

#### Right Angle, Acute Angle, and Obtuse Angle

**Right Angle:** A right angle is an angle that measures exactly 90°, which is equal to $\pi/2$ radians. It represents a perfect quarter turn and is formed when two lines are perpendicular to each other. A small square symbol is often used to mark a right angle in diagrams.

**Acute Angle:** An acute angle is any angle that measures greater than 0° and less than 90° ($0 < \theta < 90°$). In radians, this means $0 < \theta < \pi/2$. Acute angles are always sharp and appear narrow. Example: 30°, 45°, 60° are acute angles.

**Obtuse Angle:** An obtuse angle is any angle that measures greater than 90° and less than 180° ($90° < \theta < 180°$). In radians, this means $\pi/2 < \theta < \pi$. Obtuse angles are wider than a right angle but less than a straight line. Example: 120°, 135° are obtuse angles.

### 5. Reference Angle

Reference angle is the acute angle formed by the terminal side of $\theta$ and the x-axis. It helps to compute trigonometric values using the nearest first-quadrant angle.

**Example:** $\theta = 210°$ (Quadrant III). Reference angle $= 210° - 180° = 30°$. So, $\sin(210°) = -\sin(30°) = -1/2$

---

**Example: Find the principal angle of −840°.** Add multiples of 360°:

- $-840 + 360 = -480$
- $-480 + 360 = -120$
- $-120 + 360 = 240°$

Answer: 240°

**Example: Convert $25\pi/4$ to its principal angle.**

- $25\pi/4 - 2\pi = 25\pi/4 - 8\pi/4 = 17\pi/4$
- $17\pi/4 - 2\pi = 17\pi/4 - 8\pi/4 = 9\pi/4$
- $9\pi/4 - 2\pi = 9\pi/4 - 8\pi/4 = \pi/4$

Answer: $\pi/4$

### 6. Sine and Cosine Symmetry Rules (Based on Unit Circle Geometry)

We use the unit circle to analyze how coordinates change when angles move around the quadrants. Recall: on the unit circle, any angle $\theta$ has coordinates $(\cos\theta, \sin\theta)$.

#### A. Rules Involving π/2 (90°)

**Rule 1: $\sin(\pi/2 - \theta) = \cos\theta$**

*Proof:* Angle $(\pi/2 - \theta)$ corresponds to rotating down from the y-axis. On the unit circle: coordinates of $(\pi/2 - \theta) = (\sin\theta, \cos\theta)$. Thus y-value $= \cos\theta$. So $\sin(\pi/2 - \theta) = \cos\theta$.

*Example:* $\sin(\pi/2 - 30°) = \sin(60°) = \sqrt3/2 = \cos30°$

**Rule 2: $\sin(\pi/2 + \theta) = \cos\theta$**

*Proof:* Angle $(\pi/2 + \theta)$ puts the angle in Quadrant II. Coordinates: $(-\sin\theta, \cos\theta)$. So $\sin(\pi/2 + \theta) = \cos\theta$.

But note sign check: In Quadrant II, cosine is negative and sine positive. Thus, we keep $\sin(\pi/2 + \theta) = \cos\theta$ ($\cos\theta$ here will inherently have correct quadrant sign).

*Example:* $\sin(\pi/2 + 30°) = \sin120° = \sqrt3/2 = \cos30° = \sqrt3/2$

**Rule 3: $\cos(\pi/2 - \theta) = \sin\theta$**

*Proof:* From unit circle reflection: coordinates of $(\pi/2 - \theta) = (\sin\theta, \cos\theta)$. Thus $\cos(\pi/2 - \theta) = \sin\theta$.

**Rule 4: $\cos(\pi/2 + \theta) = -\sin\theta$**

*Proof:* Coordinates of $(\pi/2 + \theta)$: $(-\sin\theta, \cos\theta)$. So x-value $= -\sin\theta$. Thus $\cos(\pi/2 + \theta) = -\sin\theta$.

---

#### B. Rules Involving π (180°)

**Rule 5: $\sin(\pi - \theta) = \sin\theta$**

*Proof:* Angle is in Quadrant II: same vertical height as $\theta$ in Quadrant I. Coordinates of $(\pi - \theta) = (-\cos\theta, \sin\theta)$. y-value $= \sin\theta$. So $\sin(\pi - \theta) = \sin\theta$.

**Rule 6: $\sin(\pi + \theta) = -\sin\theta$**

*Proof:* Angle is in Quadrant III: both x and y negative. Coordinates: $(-\cos\theta, -\sin\theta)$. So $\sin(\pi + \theta) = -\sin\theta$.

**Rule 7: $\cos(\pi - \theta) = -\cos\theta$**

*Proof:* Coordinates of $(\pi - \theta) = (-\cos\theta, \sin\theta)$. So $\cos(\pi - \theta) = -\cos\theta$.

**Rule 8: $\cos(\pi + \theta) = -\cos\theta$**

*Proof:* Coordinates of $(\pi + \theta)$: $(-\cos\theta, -\sin\theta)$. x-value remains $-\cos\theta$. Thus $\cos(\pi + \theta) = -\cos\theta$.

---

### Summary of the Symmetry Rules

| Sine | Cosine |
|---|---|
| $\sin(\pi/2 - \theta) = \cos\theta$ | $\cos(\pi/2 - \theta) = \sin\theta$ |
| $\sin(\pi/2 + \theta) = \cos\theta$ | $\cos(\pi/2 + \theta) = -\sin\theta$ |
| $\sin(\pi - \theta) = \sin\theta$ | $\cos(\pi - \theta) = -\cos\theta$ |
| $\sin(\pi + \theta) = -\sin\theta$ | $\cos(\pi + \theta) = -\cos\theta$ |

---

**When θ > 90° in the expression $\sin(\pi/2 + \theta)$:**

- $\pi/2 + \theta$ becomes greater than 180°
- That means the resulting angle lies in **Quadrant III or Quadrant IV**, depending on the exact value of $\theta$
- In Quadrant III and Quadrant IV, **sine is negative**
- So $\sin(\pi/2 + \theta)$ gives a **negative value** when $\theta > 90°$

This still follows the identity $\sin(\pi/2 + \theta) = \cos\theta$. But since $\theta > 90°$ often puts $\cos\theta$ in a negative region, the result becomes negative.
