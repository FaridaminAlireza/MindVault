"""
PROOF OF THE DISTANCE-WEIGHTED
INTERPOLATION FORMULA

Suppose p1 and p2 are two
points, with scalar values d1
and d2:

p1 -------- s -------- p2
d1          0          d2

We want to find s, where
the scalar value is zero.

Assume:

d1 < 0
d2 > 0

Because the scalar field changes
linearly along the segment, the
fraction of the segment from p1
to s is

t = |d1| / (|d1| + |d2|)

This makes sense because if |d1|
is large, the zero crossing is
farther from p1.

Linear interpolation of the
positions gives

s = (1 - t)p1 + t p2

Now substitute t:

1 - t
= 1 - |d1|/(|d1| + |d2|)
= |d2|/(|d1| + |d2|)

Therefore

s =
|d2|/(|d1| + |d2|) p1
+
|d1|/(|d1| + |d2|) p2

The weights are opposite
distances because each endpoint's
weight indicates how close s is
to that endpoint.

For example, if |d2| is very
small, s is close to p2.

Then

weight(p1) -> 0
weight(p2) -> 1

Thus the formula is simply
ordinary linear interpolation,
with t written directly using
the scalar values d1 and d2.
"""