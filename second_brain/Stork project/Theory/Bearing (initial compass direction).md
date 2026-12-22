---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/1a_proofs_signals_and_geometry.md
part_of: "[[Theory 01a - Proofs for note 1]]"
tags: [stork-project/theory, level/1-foundation]
---
# Bearing (initial compass direction)

From [[Theory 01a - Proofs for note 1]] (section: 2. Bearing (initial compass direction))

> **Purpose.** The bearing $\beta[n]$ is the compass direction of each step (0° = north,
> 90° = east). It is needed for the turning angle (Section 3), for directional
> persistence of flight, and for leader–follower analyses ([[Theory 12 - Social interaction and proximity|note 12]]). This
> section derives the formula by laying a local flat map on the sphere at the
> first point and reading the direction to the second point off that map.

#### Claim

The compass bearing from point 1 towards point 2, clockwise from
north, is

$$
\beta = \operatorname{atan2}\big(\sin\Delta\lambda\cos\varphi_2,\ \ \cos\varphi_1\sin\varphi_2 - \sin\varphi_1\cos\varphi_2\cos\Delta\lambda\big).
$$

#### The idea in one picture

Lay a flat sheet (the **tangent plane**) on the
sphere at point 1: that is the local map a bird at point 1 "sees", with an
east arrow $\mathbf e$ and a north arrow $\mathbf n$ on it. Split $\mathbf u_2$ into the part along $\mathbf u_1$
and the rest, $\mathbf t$; the rest lies flat on the sheet and points towards point 2.
The bearing is the angle on the sheet from north to $\mathbf t$.

![[fig1a_bearing_tangent_plane.png|620]]

*Figure 1a-3. Bearing from point 1 (35° N, 30° E) to point 2 (60° N, 75° E),
chosen far apart so the geometry is visible. Blue sheet: tangent plane at
point 1, spanned by east $\mathbf e$ and north $\mathbf n$. $\mathbf u_1\cdot\mathbf u_2 = 0.786$; the dashed line is
$\mathbf t = \mathbf u_2 - (\mathbf u_1\cdot\mathbf u_2)\mathbf u_1$, drawn again at point 1 where it lies in the sheet; east
component 0.354, north 0.507, bearing 34.9°. Dotted: the great-circle path,
whose starting direction is $\mathbf t$.*

#### Proof

**Step 1: local east and north directions at point 1.**

Moving east means
increasing $\lambda$ with $\varphi$ fixed; moving north means increasing $\varphi$ with
$\lambda$ fixed. So the directions are the derivatives of $\mathbf u_1$ (the derivative of a
position gives the direction in which the point moves):

$$
\frac{\partial\mathbf u_1}{\partial\lambda_1} = \begin{pmatrix}-\cos\varphi_1\sin\lambda_1\\ \cos\varphi_1\cos\lambda_1\\ 0\end{pmatrix},\qquad
\frac{\partial\mathbf u_1}{\partial\varphi_1} = \begin{pmatrix}-\sin\varphi_1\cos\lambda_1\\ -\sin\varphi_1\sin\lambda_1\\ \cos\varphi_1\end{pmatrix}.
$$

Their lengths (square each component and add):

$$
\Big\lVert\frac{\partial\mathbf u_1}{\partial\lambda_1}\Big\rVert^2 = \cos^2\varphi_1(\sin^2\lambda_1 + \cos^2\lambda_1) = \cos^2\varphi_1
\quad\Rightarrow\quad \text{length } \cos\varphi_1 ,
$$

$$
\Big\lVert\frac{\partial\mathbf u_1}{\partial\varphi_1}\Big\rVert^2 = \sin^2\varphi_1(\cos^2\lambda_1 + \sin^2\lambda_1) + \cos^2\varphi_1 = 1
\quad\Rightarrow\quad \text{length } 1 .
$$

Dividing each by its length gives the unit vectors

$$
\mathbf e = \begin{pmatrix}-\sin\lambda_1\\ \cos\lambda_1\\ 0\end{pmatrix}\ (\text{east}),\qquad
\mathbf n = \begin{pmatrix}-\sin\varphi_1\cos\lambda_1\\ -\sin\varphi_1\sin\lambda_1\\ \cos\varphi_1\end{pmatrix}\ (\text{north}).
$$

Checks (all dot products written out):

- $\mathbf e\cdot\mathbf u_1 = -\sin\lambda_1\cos\varphi_1\cos\lambda_1 + \cos\lambda_1\cos\varphi_1\sin\lambda_1 + 0 = 0$;
- $\mathbf n\cdot\mathbf u_1 = -\sin\varphi_1\cos\varphi_1\cos^2\lambda_1 - \sin\varphi_1\cos\varphi_1\sin^2\lambda_1 + \cos\varphi_1\sin\varphi_1 = -\sin\varphi_1\cos\varphi_1 + \cos\varphi_1\sin\varphi_1 = 0$;
- $\mathbf e\cdot\mathbf n = \sin\lambda_1\sin\varphi_1\cos\lambda_1 - \cos\lambda_1\sin\varphi_1\sin\lambda_1 + 0 = 0$.

So $\mathbf e$ and $\mathbf n$ are perpendicular to each other and to $\mathbf u_1$: they span the
**tangent plane** at point 1 (the local "map").

> **Geometric picture.**
> - The **tangent plane** at a point is the flat plane that touches the sphere
>   at that point and has the same orientation as the surface there.
> - $\mathbf u_1$ points outward ("up") from the centre of the sphere.
> - **East** is tangent to the circle of constant latitude; **north** is
>   tangent to the meridian (the circle from the North Pole to the South Pole).
> - These two directions meet at right angles, and both are perpendicular to
>   "up".

**Step 2: the direction to point 2 in that plane.**

1. **Split $\mathbf u_2$ into two parts.** The part of $\mathbf u_2$ along the unit vector $\mathbf u_1$ is
   its projection $(\mathbf u_1\cdot\mathbf u_2)\,\mathbf u_1$: the dot product $\mathbf u_1\cdot\mathbf u_2 = \cos\theta$ says how far
   $\mathbf u_2$ reaches along $\mathbf u_1$ (Section 1, $\theta$ = angle at O), and multiplying by $\mathbf u_1$
   turns that length into a vector. The rest is
   $$\mathbf t = \mathbf u_2 - (\mathbf u_1\cdot\mathbf u_2)\,\mathbf u_1, \qquad\text{so}\quad \mathbf u_2 = \underbrace{(\mathbf u_1\cdot\mathbf u_2)\,\mathbf u_1}_{\text{along } \mathbf u_1} + \underbrace{\mathbf t}_{\text{the rest}}.$$
2. **$\mathbf t$ is perpendicular to $\mathbf u_1$**, because its part along $\mathbf u_1$ has been removed.
   Check with the dot product (it is linear, and $\mathbf u_1\cdot\mathbf u_1 = \lVert\mathbf u_1\rVert^2 = 1$ for a unit vector):
   $$\mathbf t\cdot\mathbf u_1 = \mathbf u_2\cdot\mathbf u_1 - (\mathbf u_1\cdot\mathbf u_2)(\mathbf u_1\cdot\mathbf u_1) = \mathbf u_1\cdot\mathbf u_2 - (\mathbf u_1\cdot\mathbf u_2)\cdot1 = 0.$$
3. **So $\mathbf t$ lies in the tangent plane.** The tangent plane at point 1 is exactly
   the set of directions perpendicular to $\mathbf u_1$ (Step 1 showed $\mathbf e$ and $\mathbf n$ are such
   directions, and together they span all of them). $\mathbf t$ is the direction on
   the local map that points from point 1 towards point 2 (the starting
   direction of the great-circle path).
4. **Its length:** $\lVert\mathbf t\rVert^2 = \lVert\mathbf u_2\rVert^2 - (\mathbf u_1\cdot\mathbf u_2)^2 = 1 - \cos^2\theta = \sin^2\theta$ (Pythagoras: the two
   parts are perpendicular), so $\lVert\mathbf t\rVert = \sin\theta$. The length doesn't matter for the
   bearing, only the direction.
5. **East and north components of $\mathbf t$.** Dot with $\mathbf e$ and $\mathbf n$; the $\mathbf u_1$ part drops out
   because $\mathbf u_1\cdot\mathbf e = 0$ and $\mathbf u_1\cdot\mathbf n = 0$ (Step 1):
   $\mathbf t\cdot\mathbf e = \mathbf u_2\cdot\mathbf e - (\mathbf u_1\cdot\mathbf u_2)(\mathbf u_1\cdot\mathbf e) = \mathbf u_2\cdot\mathbf e - 0 = \mathbf u_2\cdot\mathbf e$, and likewise
   $\mathbf t\cdot\mathbf n = \mathbf u_2\cdot\mathbf n$. So we can work with $\mathbf u_2$ directly in Steps 3–4.

**Numbers for Figure 1a-3.**

(35° N 30° E → 60° N 75° E):
$\mathbf u_1 = (0.709, 0.410, 0.574)$, $\mathbf u_2 = (0.129, 0.483, 0.866)$,
$\mathbf u_1\cdot\mathbf u_2 = 0.709(0.129) + 0.410(0.483) + 0.574(0.866) = 0.786$ ($\theta = 38.2°$);
$\mathbf t = \mathbf u_2 - 0.786\,\mathbf u_1 = (-0.428, 0.161, 0.415)$, $\lVert\mathbf t\rVert = 0.618 = \sin38.2°$ ✓,
$\mathbf t\cdot\mathbf u_1 = 0$ ✓; east $= 0.354$, north $= 0.507$, $\beta = \operatorname{atan2}(0.354, 0.507) = 34.9°$, the
same as the formula in the claim ✓.

**Step 3: east component.**

$$
\mathbf u_2\cdot\mathbf e = (\cos\varphi_2\cos\lambda_2)(-\sin\lambda_1) + (\cos\varphi_2\sin\lambda_2)(\cos\lambda_1) + (\sin\varphi_2)(0)
= \cos\varphi_2\,(\sin\lambda_2\cos\lambda_1 - \cos\lambda_2\sin\lambda_1).
$$

The bracket is $\sin(\lambda_2 - \lambda_1) = \sin\Delta\lambda$ (difference formula
$\sin(a - b) = \sin a\cos b - \cos a\sin b$, $a = \lambda_2$, $b = \lambda_1$). So

$$
\text{east} = \cos\varphi_2\sin\Delta\lambda .
$$

**Step 4: north component.**

$$
\mathbf u_2\cdot\mathbf n = (\cos\varphi_2\cos\lambda_2)(-\sin\varphi_1\cos\lambda_1) + (\cos\varphi_2\sin\lambda_2)(-\sin\varphi_1\sin\lambda_1) + (\sin\varphi_2)(\cos\varphi_1).
$$

Take $-\sin\varphi_1\cos\varphi_2$ out of the first two terms:

$$
= -\sin\varphi_1\cos\varphi_2\,(\cos\lambda_2\cos\lambda_1 + \sin\lambda_2\sin\lambda_1) + \cos\varphi_1\sin\varphi_2 .
$$

The bracket is $\cos(\lambda_2 - \lambda_1) = \cos\Delta\lambda$. So

$$
\text{north} = \cos\varphi_1\sin\varphi_2 - \sin\varphi_1\cos\varphi_2\cos\Delta\lambda .
$$

**Step 5: angle from the components.**

A compass bearing starts at north and
turns towards east, so $\beta$ is the angle whose cosine is proportional to the
north component and whose sine is proportional to the east component:
$\beta = \operatorname{atan2}(\text{east}, \text{north})$ (Section 0; atan2 uses both signs to get the
right quadrant, and a common positive factor such as the length of $\mathbf t$
doesn't change it). Substituting Steps 3–4 gives the claim. $\blacksquare$

**Example.**

The foraging step of Section 1, from (47.9° N, 9.6° E) to
(47.9005° N, 9.6010° E). Multiplying the components by $R$ to get metres:
east $= R\cos\varphi_2\sin\Delta\lambda = 74.5$ m, north $= R(\cos\varphi_1\sin\varphi_2 - \sin\varphi_1\cos\varphi_2\cos\Delta\lambda) = 55.6$ m.
$\beta = \operatorname{atan2}(74.5, 55.6) = 53.3°$ (north-east). Check: $\sqrt{74.5^2 + 55.6^2} = 93.0$ m, the
haversine distance of Section 1 ✓.

> **How a bearing is read.** Start at north (0°), rotate clockwise, and
> measure the angle until you reach the direction of travel: east = 90°,
> south = 180°, west = 270°.

## Topics

[[Angles and bearings]] · [[Derivative]] · [[Distance on a sphere]] · [[Dot product]] · [[Span and rank (topic)]]

## See also (other sources)

- [[Orthonormal sets, subspaces and bases]]
