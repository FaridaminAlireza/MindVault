---
type: concept
level: 2-core
subject: Trigonometry
source: mathematical_concepts/trig_compound_angles.py
part_of: "[[Compound angles]]"
tags: [math/trigonometry, level/2-core]
---
# Multiple angle formulas

Part 3 of [[Compound angles]] · Map: [[Trigonometry (map)]]

> [!warning] Check *(added)*
> Corrected in place during formatting: the source had $\cos\theta = 2\cos^2\theta - 1$; it should be $\cos\theta = 2\cos^2(\theta/2) - 1$. Please confirm.

*Multiple Angle Formula*

## sin 2A

From the formula $\sin(A+B) = \sin A\cos B + \cos A\sin B$, if we put $B=A$, then

$$\sin(A+A) = \sin A\cos A + \cos A\sin A$$

$$\Rightarrow \boxed{\sin(2A) = 2\sin A\cos A}$$

If $\theta = 2A$, then

$$\Rightarrow \sin(\theta) = 2\sin(\tfrac12\theta)\cos(\tfrac12\theta)$$

---

## cos 2A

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

## tan 2A

In the $\tan(A+B)$ formula, if we put $B=A$, it will result in:

$$\tan(A+B) = \frac{\tan A + \tan B}{1 - \tan A\tan B}$$

$$\tan(2A) = \frac{\tan A + \tan A}{1 - \tan A\tan A}$$

$$\Rightarrow \boxed{\tan(2A) = \frac{2\tan A}{1 - \tan^2 A}}$$

and when $\theta = 2A$:

$$\Rightarrow \tan(\theta) = \frac{2\tan(\tfrac12\theta)}{1 - \tan^2(\tfrac12\theta)}$$

← [[Compound angles - proof for restricted angles]]
