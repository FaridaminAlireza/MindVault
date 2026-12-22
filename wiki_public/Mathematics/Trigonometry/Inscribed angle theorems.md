---
type: concept
level: 2-core
subject: Trigonometry
source: mathematical_concepts/trig_inscribed_angle_theorems.py
tags: [math/trigonometry, level/2-core]
---
# Inscribed angle theorems

Map: [[Trigonometry (map)]] · Source: `mathematical_concepts/trig_inscribed_angle_theorems.py`

![[inscribed_angle.png|560]]
*Figure: The inscribed angle theorem: an angle at P on the circle subtending arc AB is half the central angle AOB (here 70° and 140°), wherever P lies on the major arc.*

> [!abstract] Overview *(added)*
> The **inscribed angle theorem**: an angle drawn from a point on a circle to two other points on the circle is **half the central angle** that subtends the same arc. Consequences: all inscribed angles on the same arc are equal, and an angle inscribed in a semicircle is a right angle (Thales). The proof splits into three cases depending on where the circle's centre lies.

> [!warning] Check *(added)*
> Case 3 has the factor 2 on the wrong side: it should be $\angle COD = 2\angle CAD$ and $\angle BOD = 2\angle BAD$, giving $\angle BOC = 2\angle BAC$, not $\angle BAC = 2\angle BOC$.

## Key terms

| Term | Meaning |
|---|---|
| **Chord** | A straight line joining any two points on the circle. |
| **Arc** | The curved part of the circle between two points. |
| **Inscribed Angle** | An angle with its vertex on the circle, and its sides (rays) passing through points on the circle. |
| **Central Angle** | An angle with its vertex at the center of the circle |
| **Subtend** | A chord or arc subtends an angle if the endpoints of the chord/arc lie on the sides (rays) of the angle. |

## Theorem

> The central angle subtending a given chord equals twice any inscribed angle that subtends the same chord.

In the usual notation (circle center $O$, chord $BC$, point $A$ on the circle), the appropriate central angle $BOC = 2 \times$ angle $BAC$.

## Proof

### Case 1: The diameter is one of the chords of the inscribed angle

Let the point $A$ make the inscribed angle with chords $AC$ (passing through center $O$), and another chord ($AB$).

Let's call:

- $\angle BAC = \theta_1$
- $\angle ABO = \theta_2$
- $\angle BOC = \beta$
- $\angle AOB = \alpha$

$AO = OB = r$ (radius) → $\theta_1 = \theta_2$

1. $\alpha + \beta = 180$ (The degree of flat line)
2. $\theta_1 + \theta_2 + \alpha = 180$ (The sum of triangle angles) → $2\theta_1 + \alpha = 180$
3. Deducting eq 2 from eq 1 gives:
   $$2\theta_1 - \beta = 0 \quad\Rightarrow\quad 2\theta_1 = \beta$$
   ($2 \times$ angle $BAC = BOC$)

### Case 2: The central angle is in the interior of the inscribed angle

Let's draw the radius $OA$.

- In $\triangle ABO$, $AO = BO = r$ → $\angle OAB = \angle OBA = \theta$, $\angle AOB = 180 - 2\theta$
- In $\triangle AOC$, $AO = CO = r$ → $\angle OAC = \angle OCA = \gamma$, $\angle AOC = 180 - 2\gamma$

Let's call $\angle BOC = \beta$.

$$
\begin{aligned}
\angle AOB + \angle AOC + \angle BOC &= 360 \\
\angle BOC &= 360 - \angle AOB - \angle AOC \\
\beta &= 360 - (180 - 2\theta) - (180 - 2\gamma) \\
\beta &= 360 - 180 + 2\theta - 180 + 2\gamma \\
\beta &= 2\theta + 2\gamma \\
\beta &= 2(\theta + \gamma)
\end{aligned}
$$

($2 \times$ angle $BAC = BOC$)

### Case 3: The central angle is in the exterior of the inscribed angle

Let's create a diameter by extending $OA$, calling the intercepting point $D$.

Let's call $\angle OAC = \alpha_1$, $\angle BAC = \alpha_2$.

Based on Case 1 and 2 proofs:

- eq1) $\angle CAD = 2\angle COD$
- eq2) $\angle BAD = 2\angle BOD$

Deducting eq1 from eq2 gives:

$$\angle BAD - \angle CAD = 2\angle BOD - 2\angle COD$$

$$\angle BAC = 2(\angle BOD - \angle COD) = 2(\angle BOC)$$

($2 \times$ angle $BAC = BOC$)
