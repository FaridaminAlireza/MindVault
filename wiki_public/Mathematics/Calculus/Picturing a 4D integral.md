---
type: concept
level: 3-advanced
subject: Calculus
source: mathematical_concepts/calc_integeration_graphical_analogy.py
part_of: "[[Picturing higher-dimensional integrals]]"
tags: [math/calculus, level/3-advanced]
---
# Picturing a 4D integral

Part 3 of [[Picturing higher-dimensional integrals]] · Map: [[Calculus (map)]]


*Let's picture the 4D integral as stacked 3D volumes over time.*

---

## Visual analogy: 4D integral = accumulation over time

### 1. Start with a 3D volume at a fixed time t

- Imagine a 3D rectangular box where $x \in [0,1]$, $y \in [0,2]$, $z \in [0,3]$
- The function $f_1(x)\,f_2(y)\,f_3(z)$ gives a "height" at each point in this box
- Integrating over $x, y, z$ gives the volume of this box at time $t$. In our example, that volume = 27.

### 2. Now imagine multiple time slices

- $t \in [0,2]$, so you have many of these 3D volumes stacked along the t-axis
- Each slice has its own scaling factor $f_4(t) = t + 1$
- The 4D integral sums up the "volumes" of all these slices along $t$

```
Time t
  ^
  |   slice at t=0  (volume = 27*1)
  |   slice at t=1  (volume = 27*2)
  |   slice at t=2  (volume = 27*3)
  +-----------------> x, y, z axes
```

### 3. Integration over t

- By integrating $f_4(t)$ from 0 to 2, you sum all these slices: $\int_0^2 f_4(t)\,dt = 4$
- Multiply by the 3D volume of the spatial part $= 27 \cdot 4 = 108$

---

## Intuition

- Each 3D "slice" at a specific time is like a snapshot of the system
- The 4D integral adds all snapshots together → total accumulated quantity
- Geometrically, it's like stacking 3D volumes along a new axis and measuring the "hypervolume" of all stacks combined
- **Applications:** When you want something like:
  - Total heat exposure
  - Total radiation dose
  - Total energy consumed
  - Total mass processed over time

  Because these depend on what happens at every moment, not just endpoints.

---

## Notes

### 1. Triple integral (∭ F(x, y, z) dx dy dz) does NOT always mean "4D hypervolume" in a physical sense.

- Mathematically, you can think of $\iiint F(x, y, z)\,dx\,dy\,dz$ as summing over a 3D domain, giving a "hypervolume" in 4D if $F(x, y, z)$ is just a scalar field.
- But in applied problems, the value of $F(x, y, z)$ often already represents a physical quantity, like density, mass per unit volume, or energy density.
- So the triple integral $\iiint \rho(x, y, z)\,dx\,dy\,dz$ is the total mass in the 3D volume — we don't call it "4D hypervolume"; it's just a total scalar quantity in 3D space.

### 2. Why we need a 4D integral when adding time

- Suppose $\rho(x, y, z, t)$ is density as a function of space and time.
- A triple integral $\iiint \rho(x, y, z, t_0)\,dx\,dy\,dz$ gives the total mass at a fixed time $t_0$.
- If we want total mass accumulated over a time interval $[t_1, t_2]$, we must sum (integrate) over time as well:
  $$\iiint\!\!\int \rho(x, y, z, t)\,dx\,dy\,dz\,dt$$
- Here $dt$ adds a new dimension of accumulation, so we need a 4D integral.
- If we only used a triple integral over $x, y, z$, we could only capture a single snapshot in time.

### 3. Can we "simulate" time with a triple integral?

- Not really. A triple integral can only sum over 3 independent variables.
- Time is an independent variable, so to integrate over it we need an extra integral.
- The triple integral gives you the spatial total at one moment, not the total over a duration.

← [[4D integral numerical example]]

## Topics

[[Integration]]
