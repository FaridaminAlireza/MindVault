---
type: concept
subject: Trigonometry
---
# Compound angles

Index: [[Mathematics/Trigonometry/index|Trigonometry]]

![[compound_angles.png|420]]
*Figure: Compound angle: rotating by A and then by B lands at angle A + B on the unit circle, whose coordinates are cos(A + B) and sin(A + B). The expansion sin(A + B) = sin A cos B + cos A sin B checks numerically (0.8912 on both sides for A = 0.5, B = 0.6).*

## Key idea

### Compound angle formulas

*Compound Angles in Trigonometry*

#### 1. Introduction

A compound angle is an angle formed by combining two angles, usually represented as $(A + B)$ or $(A - B)$.

Trigonometric functions such as sine, cosine, and tangent have **compound angle formulas** that allow us to calculate values for combined angles using known values of individual angles.

These identities are very important in geometry, physics, and simplifying trigonometric expressions.

---

#### 2. Important Rules (Formulas) for Compound Angles

| | Sum | Difference |
|---|---|---|
| **Sine** | $\sin(A + B) = \sin A\cos B + \cos A\sin B$ | $\sin(A - B) = \sin A\cos B - \cos A\sin B$ |
| **Cosine** | $\cos(A + B) = \cos A\cos B - \sin A\sin B$ | $\cos(A - B) = \cos A\cos B + \sin A\sin B$ |
| **Tangent** | $\tan(A + B) = \dfrac{\tan A + \tan B}{1 - \tan A\tan B}$ | $\tan(A - B) = \dfrac{\tan A - \tan B}{1 + \tan A\tan B}$ |

---

#### 3. Proof of Cosine Compound Rule

We prove:

$$\cos(A + B) = \cos A\cos B - \sin A\sin B$$

**Proof using unit circle and geometry.** Consider two points on the unit circle:

- $P$ at angle $A$ → $(\cos A, \sin A)$
- $Q$ at angle $B$ → $(\cos B, \sin B)$

Now rotate point $Q$ by angle $A$ to get the point representing angle $(A + B)$. Rotation formula:

$$x' = x\cos A - y\sin A, \qquad y' = x\sin A + y\cos A$$

Substitute $Q = (\cos B, \sin B)$:

New x-coordinate $= \cos B\cos A - \sin B\sin A$

But this x-coordinate equals $\cos(A + B)$. Thus:

$$\cos(A + B) = \cos A\cos B - \sin A\sin B \qquad \text{Q.E.D.}$$

---

#### 4. Proof of Sine Compound Rule

Using the same rotation:

New y-coordinate $= \cos B\sin A + \sin B\cos A$

This y-value equals $\sin(A + B)$. Thus:

$$\sin(A + B) = \sin A\cos B + \cos A\sin B \qquad \text{Q.E.D.}$$

---

#### 5. Example Calculations

**Example 1: Find sin(75°)**

Break 75° into known angles: $75° = 45° + 30°$. Apply formula:

$$
\begin{aligned}
\sin(75°) &= \sin(45° + 30°) = \sin45°\cos30° + \cos45°\sin30° \\
&= (\sqrt2/2)(\sqrt3/2) + (\sqrt2/2)(1/2) \\
&= \sqrt6/4 + \sqrt2/4 = \frac{\sqrt6 + \sqrt2}{4}
\end{aligned}
$$

**Example 2: Find cos(15°)**

$15° = 45° - 30°$

$$
\begin{aligned}
\cos(15°) &= \cos(45° - 30°) = \cos45°\cos30° + \sin45°\sin30° \\
&= (\sqrt2/2)(\sqrt3/2) + (\sqrt2/2)(1/2) \\
&= \sqrt6/4 + \sqrt2/4 = \frac{\sqrt6 + \sqrt2}{4}
\end{aligned}
$$

**Example 3: Find tan(75°)**

$$
\begin{aligned}
\tan(75°) &= \tan(45° + 30°) = \frac{\tan45° + \tan30°}{1 - \tan45°\tan30°} \\
&= \frac{1 + 1/\sqrt3}{1 - (1)(1/\sqrt3)} = \frac{(\sqrt3 + 1)/\sqrt3}{(\sqrt3 - 1)/\sqrt3}
\end{aligned}
$$

Cancel $\sqrt3$ in denominator:

$$= \frac{\sqrt3 + 1}{\sqrt3 - 1}$$

(Optionally rationalize denominator)

---

#### 6. Summary

Compound angle rules help calculate trigonometric values of angles not on standard charts. They are essential for:

- Simplifying trigonometric expressions
- Analytical geometry and vectors
- Complex numbers and wave addition problems

### Multiple angle formulas

> [!warning] ⁂ !
> Corrected in place during formatting: the source had $\cos\theta = 2\cos^2\theta - 1$; it should be $\cos\theta = 2\cos^2(\theta/2) - 1$. Please confirm.

*Multiple Angle Formula*

#### sin 2A

From the formula $\sin(A+B) = \sin A\cos B + \cos A\sin B$, if we put $B=A$, then

$$\sin(A+A) = \sin A\cos A + \cos A\sin A$$

$$\Rightarrow \boxed{\sin(2A) = 2\sin A\cos A}$$

If $\theta = 2A$, then

$$\Rightarrow \sin(\theta) = 2\sin(\tfrac12\theta)\cos(\tfrac12\theta)$$

---

#### cos 2A

If we put $B=A$ in $\cos(A+B) = \cos A\cos B - \sin A\sin B$, we get:

$$\cos(A+A) = \cos A\cos A - \sin A\sin A$$

$$\Rightarrow \cos(2A) = \cos^2 A - \sin^2 A$$

Using Pythagoras's theorem, $\sin^2 A + \cos^2 A = 1$:

$$\sin^2 A = 1 - \cos^2 A$$

Replacing the term in $\cos(2A) = \cos^2 A - \sin^2 A$ results in

$$\cos(2A) = \cos^2 A - 1 + \cos^2 A$$

therefore

$$\Rightarrow \cos(2A) = 2\cos^2 A - 1$$

If we replace $\cos^2 A$ with $1 - \sin^2 A$ in the equation, it will result in:

$$\cos(2A) = \cos^2 A - \sin^2 A = 1 - \sin^2 A - \sin^2 A$$

$$\Rightarrow \cos(2A) = 1 - 2\sin^2 A$$

**We can write the result in other forms:**

- $\cos(2A) = 2\cos^2 A - 1 \;\Rightarrow\; 1 + \cos(2A) = 2\cos^2 A$
- $\cos(2A) = 1 - 2\sin^2 A \;\Rightarrow\; 1 - \cos(2A) = 2\sin^2 A$

**If we put $2A = \theta$:**

| In terms of A | In terms of θ |
|---|---|
| $\cos(2A) = \cos^2 A - \sin^2 A$ | $\cos(\theta) = \cos^2(\tfrac12\theta) - \sin^2(\tfrac12\theta)$ |
| $\cos(2A) = 2\cos^2 A - 1$ | $\cos(\theta) = 2\cos^2(\tfrac12\theta) - 1$ |
| $\cos(2A) = 1 - 2\sin^2 A$ | $\cos(\theta) = 1 - 2\sin^2(\tfrac12\theta)$ |

---

#### tan 2A

In the $\tan(A+B)$ formula, if we put $B=A$, it will result in:

$$\tan(A+B) = \frac{\tan A + \tan B}{1 - \tan A\tan B}$$

$$\tan(2A) = \frac{\tan A + \tan A}{1 - \tan A\tan A}$$

$$\Rightarrow \boxed{\tan(2A) = \frac{2\tan A}{1 - \tan^2 A}}$$

and when $\theta = 2A$:

$$\Rightarrow \tan(\theta) = \frac{2\tan(\tfrac12\theta)}{1 - \tan^2(\tfrac12\theta)}$$

## Proof / derivation

### Compound angles - proof for restricted angles

> [!warning] ⁂ !
> $\sin(A+B)$ proof: the last line should read $\sin(A+B) = \cos B\sin A + \cos A\sin B$ (it says $\cos A \sin A$). $\cos(A+B)$ proof: after dividing by $2rp$ the result is $(h^2 - xy)/rp$, not $/2rp$.

*A different proof for restricted angles, where angles $A$ and $B$ are both between 0 and 90.*

#### Proof for sin(A+B) and sin(A−B)

Let's assume $\triangle QPR$, where angle $Q = A + B$. $QN$ is drawn perpendicular to the opposite side, dividing the opposite side into $y$ and $x$. So we have the angles $P$, $R$, $Q\,(A+B)$, and the corresponding sides $p$, $r$, and $(x+y)$.

**The strategy** is to say that

$$\text{area of } \triangle QPR = \triangle QPN + \triangle QNR$$

based on the formula for the area of a triangle: $\tfrac12 ab\sin C$

$$\Rightarrow \tfrac12 rp\sin(A+B) = \tfrac12 rh\sin A + \tfrac12 ph\sin B$$

Dividing both sides by $\tfrac12 rp$ gives:

$$\Rightarrow \sin(A+B) = \frac{h}{p}\sin A + \frac{h}{r}\sin B$$

$h/p = \cos B$ and $h/r = \cos A$. Therefore:

$$\Rightarrow \sin(A+B) = \cos A\sin A + \cos A\sin B$$

(this is proved for acute angles $A$ and $B$, but the result is true for all angles $A$ and $B$)

For $\sin(A-B)$, a similar method can be used based on the difference of two areas of triangles to derive the formula for $\sin(A-B)$. You will get

$$\sin(A-B) = \sin A\cos B - \cos A\sin B.$$

---

#### Proof for cos(A+B) and cos(A−B)

*(Where angles $A$ and $B$ are both between 0 and 90.)*

Let's assume $\triangle QPR$, where angle $Q = A + B$. $QN$ is drawn perpendicular to the opposite side, dividing the opposite side into $y$ and $x$. So we have the angles $P$, $R$, $Q\,(A+B)$, and the corresponding sides $p$, $r$, and $(x+y)$.

**The strategy** is to use the cosine formula to derive an expression for $\cos(A+B)$ (In a triangle $abc$: $a^2 = b^2 + c^2 - 2bc\cos A$).

In triangle $PQR$:

$$
\begin{aligned}
(x+y)^2 &= r^2 + p^2 - 2rp\cos(A+B) \\
2rp\cos(A+B) &= r^2 + p^2 - (x+y)^2 \\
2rp\cos(A+B) &= r^2 + p^2 - x^2 - y^2 - 2xy \\
2rp\cos(A+B) &= (r^2 - x^2) + (p^2 - y^2) - 2xy \\
2rp\cos(A+B) &= h^2 + h^2 - 2xy \\
2rp\cos(A+B) &= 2h^2 - 2xy
\end{aligned}
$$

Dividing both sides by $2rp$ gives:

$$\cos(A+B) = \frac{h^2 - xy}{2rp}$$

$$\cos(A+B) = \frac{h^2}{rp} - \frac{xy}{rp}$$

Since

$$\frac hr = \cos A, \qquad \frac hp = \cos B, \qquad \frac xr = \sin A, \qquad \frac yp = \sin B$$

then the expression becomes:

$$\Rightarrow \cos(A+B) = \cos A\cos B - \sin A\sin B$$

A similar method can be used to derive the expression for $\cos(A-B)$. The formula will be:

$$\cos(A-B) = \cos A\cos B + \sin A\sin B$$

---

#### Formula for tan(A+B) and tan(A−B)

We can use the above equations to derive the formulas for $\tan(A+B)$ and $\tan(A-B)$:

$$\tan(A+B) = \frac{\sin(A+B)}{\cos(A+B)} = \frac{\sin A\cos B + \cos A\sin B}{\cos A\cos B - \sin A\sin B}$$

Dividing the numerator and denominator of this fraction by $\cos A\cos B$ gives:

$$\tan(A+B) = \frac{\dfrac{\sin A\cos B}{\cos A\cos B} + \dfrac{\cos A\sin B}{\cos A\cos B}}{\dfrac{\cos A\cos B}{\cos A\cos B} - \dfrac{\sin A\sin B}{\cos A\cos B}} = \frac{\tan A + \tan B}{1 - \tan A\tan B}$$

Therefore:

$$\boxed{\tan(A+B) = \frac{\tan A + \tan B}{1 - \tan A\tan B}}$$

The formula for $\tan(A-B)$ can be derived similarly. The formula is

$$\tan(A-B) = \frac{\tan A - \tan B}{1 + \tan A\tan B}$$
