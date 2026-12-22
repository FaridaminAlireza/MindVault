---
type: concept
level: 1-foundation
subject: Calculus
source: mathematical_concepts/calc_integeration_graphical_analogy.py
part_of: "[[Picturing higher-dimensional integrals]]"
tags: [math/calculus, level/1-foundation]
---
# Integrals as a word diagram

Part 1 of [[Picturing higher-dimensional integrals]] · Map: [[Calculus (map)]]


*A word-based diagram analogy*

## 1D integral (∫ f(x) dx) – area under a curve

Imagine the x-axis as a horizontal line and $f(x)$ as the height at each $x$. You are summing up tiny rectangles of width $dx$ and height $f(x)$.

**Result** = total area under the curve.

```
Height
  ^
f(x) |       *
     |      *
     |     *
     |    *
     +-----------------> x
```

---

## 2D integral (∬ f(x, y) dx dy) – volume under a surface

Now add a second horizontal axis ($y$). $f(x, y)$ = height above each $(x, y)$ point. You are summing tiny pillars of base $dx\,dy$ and height $f(x, y)$.

**Result** = total volume under the surface.

```
       ^
   z=f(x,y)
       |   /\
       |  /  \
       | /    \
       |/______\______> x
      /
     /
    y
```

---

## 3D integral (∭ F(x, y, z) dx dy dz) – 4D hypervolume

Now add a third horizontal axis ($z$). $F(x, y, z)$ = "height" in a 4th dimension. You are summing tiny 3D boxes $dx\,dy\,dz$, each weighted by $F(x, y, z)$.

**Result** = 4D hypervolume (hard to visualize, but same principle).

Imagine stacking 3D volumes along a 4th invisible axis. Each box contributes to the total sum.

---

## 4D integral (∭∫ G(x, y, z, t) dx dy dz dt) – accumulation over space and time

Time $t$ is often the 4th axis. At each moment $t$, you have a 3D "slice" (volume) of $G(x, y, z, t)$. Integrating over $t$ sums all these slices → total quantity across space + time.

```
Time
  ^
 t |
   |  slice at t1
   |  slice at t2
   |  slice at t3
   +-----------------> x, y, z axes
```

> You don't have to see the 4th dimension; just imagine summing slices along a new axis.

[[4D integral numerical example]] →

## Topics

[[Integration]]
