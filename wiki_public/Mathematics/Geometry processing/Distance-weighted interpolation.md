---
type: concept
level: 2-core
subject: Geometry processing
source: mathematical_concepts/polygon_mesh_processing_distance_weighted_interpolation.py
tags: [math/geometry-processing, level/2-core]
---
# Distance-weighted interpolation

Map: [[Geometry processing (map)]] · Source: `mathematical_concepts/polygon_mesh_processing_distance_weighted_interpolation.py`


*Proof of the distance-weighted interpolation formula*

Suppose $p_1$ and $p_2$ are two points, with scalar values $d_1$ and $d_2$:

```
p1 -------- s -------- p2
d1          0          d2
```

We want to find $s$, where the scalar value is zero. Assume $d_1 < 0$, $d_2 > 0$.

Because the scalar field changes linearly along the segment, the fraction of the segment from $p_1$ to $s$ is

$$t = \frac{|d_1|}{|d_1| + |d_2|}$$

This makes sense because if $|d_1|$ is large, the zero crossing is farther from $p_1$.

Linear interpolation of the positions gives

$$s = (1 - t)\,p_1 + t\,p_2$$

Now substitute $t$:

$$1 - t = 1 - \frac{|d_1|}{|d_1| + |d_2|} = \frac{|d_2|}{|d_1| + |d_2|}$$

Therefore

$$s = \frac{|d_2|}{|d_1| + |d_2|}\,p_1 + \frac{|d_1|}{|d_1| + |d_2|}\,p_2$$

The weights are opposite distances because each endpoint's weight indicates how close $s$ is to that endpoint.

**For example**, if $|d_2|$ is very small, $s$ is close to $p_2$. Then weight($p_1$) → 0, weight($p_2$) → 1.

> Thus the formula is simply ordinary linear interpolation, with $t$ written directly using the scalar values $d_1$ and $d_2$.

## Topics

[[Interpolation]]
