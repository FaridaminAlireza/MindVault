---
type: concept
level: 2-core
subject: Trigonometry
source: mathematical_concepts/trig_compound_angles.py
part_of: "[[Compound angles]]"
tags: [math/trigonometry, level/2-core]
---
# Compound angles: proof for restricted angles

Part 2 of [[Compound angles]] · Map: [[Trigonometry (map)]]

> [!warning] Check *(added)*
> $\sin(A+B)$ proof: the last line should read $\sin(A+B) = \cos B\sin A + \cos A\sin B$ (it says $\cos A \sin A$). $\cos(A+B)$ proof: after dividing by $2rp$ the result is $(h^2 - xy)/rp$, not $/2rp$.

*A different proof for restricted angles, where angles $A$ and $B$ are both between 0 and 90.*

## Proof for sin(A+B) and sin(A−B)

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

## Proof for cos(A+B) and cos(A−B)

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

## Formula for tan(A+B) and tan(A−B)

We can use the above equations to derive the formulas for $\tan(A+B)$ and $\tan(A-B)$:

$$\tan(A+B) = \frac{\sin(A+B)}{\cos(A+B)} = \frac{\sin A\cos B + \cos A\sin B}{\cos A\cos B - \sin A\sin B}$$

Dividing the numerator and denominator of this fraction by $\cos A\cos B$ gives:

$$\tan(A+B) = \frac{\dfrac{\sin A\cos B}{\cos A\cos B} + \dfrac{\cos A\sin B}{\cos A\cos B}}{\dfrac{\cos A\cos B}{\cos A\cos B} - \dfrac{\sin A\sin B}{\cos A\cos B}} = \frac{\tan A + \tan B}{1 - \tan A\tan B}$$

Therefore:

$$\boxed{\tan(A+B) = \frac{\tan A + \tan B}{1 - \tan A\tan B}}$$

The formula for $\tan(A-B)$ can be derived similarly. The formula is

$$\tan(A-B) = \frac{\tan A - \tan B}{1 + \tan A\tan B}$$

← [[Compound angle formulas]] · [[Multiple angle formulas]] →
