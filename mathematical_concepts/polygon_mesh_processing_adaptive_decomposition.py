""" to read
ADAPTIVE BINARY SPACE DECOMPOSITION
WITH LINEAR INTERPOLANTS AT THE LEAVES

1. BASIC CONCEPT

Let f(x) be a function defined on a domain Ω.

Adaptive binary space decomposition recursively
divides Ω into two subregions.

Each node represents a region R.

Each internal node is subdivided:

    R -> R_left + R_right

Each leaf is not subdivided further and stores
a local linear approximation of f.

Therefore, the final representation is:

    f(x) ≈ L_i(x),    x ∈ R_i

where R_i are the leaf regions and L_i is the
linear interpolant associated with leaf i.


2. LINEAR INTERPOLANT

For a 1D leaf

    R = [x0, x1]

with

    f(x0) = y0
    f(x1) = y1,

the linear interpolant is

    L(x)
    =
    y0
    +
    (y1-y0)(x-x0)/(x1-x0).

Equivalently, with

    t = (x-x0)/(x1-x0),

we have

    L(x) = (1-t)y0 + ty1.

Thus the approximation exactly matches f
at the endpoints.


3. WHY LINEAR APPROXIMATION WORKS

If f is twice differentiable, Taylor's theorem
gives the linear-interpolation error as

    f(x) - L(x)
    =
    f''(ξ)/2
    ·
    (x-x0)(x-x1)

for some ξ in [x0,x1].

If

    |f''(x)| <= M,

then

    |f(x)-L(x)| <= M h²/8,

where

    h = x1-x0.

Therefore:

    smaller region
        ->
    smaller interpolation error.

More specifically, the error decreases
quadratically with the region size.


4. ADAPTIVITY

For each region R, calculate or estimate
the interpolation error E(R).

Given a tolerance ε:

    E(R) <= ε
        ->
    R becomes a leaf.

    E(R) > ε
        ->
    subdivide R.

Thus the subdivision is determined by
the local approximation error rather than
by a fixed global resolution.


5. RELATION TO CURVATURE

The error bound

    E <= M h²/8

contains two important quantities:

    M = maximum |f''(x)|
    h = region size.

Large curvature:

    large M
        ->
    larger error
        ->
    more subdivision.

Small curvature:

    small M
        ->
    smaller error
        ->
    less subdivision.

Therefore adaptive decomposition places
fine resolution where the function has
greater local complexity.


6. FINAL REPRESENTATION

After recursive subdivision, the domain
is partitioned into leaf regions:

    Ω = R1 ∪ R2 ∪ ... ∪ Rn.

The function is represented piecewise:

    f(x) ≈ L_i(x),  x ∈ R_i.

The binary tree stores the hierarchy of
the subdivision, while each leaf stores
its local linear approximation.


7. GENERAL ALGORITHM

    Start with Ω.

    Construct L for Ω.

    Estimate E(Ω).

    If E <= ε:
        keep Ω as a leaf.

    If E > ε:
        split Ω into two regions.

        Repeat recursively
        for both regions.

The process terminates when every leaf
satisfies the required error tolerance.


8. IN 2D

For

    f(x,y),

a leaf represents a spatial region R.

A linear approximation is a plane:

    L(x,y) = a + bx + cy.

The same adaptive principle applies:

    approximation error <= ε
        ->
    keep the region.

    approximation error > ε
        ->
    subdivide the region.

Thus:

    adaptive binary decomposition
              +
    local linear approximation
              =
    adaptive piecewise-linear representation.


9. CORE IDEA

The method balances:

    accuracy
    against
    number of regions.

It does not use the same resolution
everywhere.

Instead:

    simple region
        -> large leaf

    complex region
        -> smaller leaves

The mathematical justification is that
the local interpolation error decreases
as the leaf size decreases, approximately
as h² for linear interpolation.
"""