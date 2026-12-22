"""
JACOBIAN, DIRECTIONAL DERIVATIVE,
AND LOCAL LINEARIZATION

1. BASIC IDEA

For a single-variable function y = f(x)

the derivative f'(x) tells us how
a small change in x affects y:

Δy ≈ f'(x) Δx

So the derivative is a local
"sensitivity" or "slope" of the
function.

For a multivariable function with
multiple outputs, we need the same
idea for every input-output pair.

That is what the Jacobian provides.

---

2. JACOBIAN AS A LOCAL "MACHINE"

Suppose

F(x,y) = (u,v)

There are:

2 inputs: x, y
2 outputs: u, v

The Jacobian is

J =
[ ∂u/∂x   ∂u/∂y
∂v/∂x   ∂v/∂y ]

The most useful interpretation is:

The Jacobian is a local machine
that tells how small input changes
produce small output changes.
(small changes for each of the outputs)

In general,

ΔF ≈ J Δp

where

Δp = [Δx
      Δy]

and

ΔF = [Δu
      Δv].

---
3. WHY DOES THE JACOBIAN HAVE
   THIS PARTICULAR FORM?

The organization is:

             INPUT
            x       y

OUTPUT u   ∂u/∂x   ∂u/∂y
OUTPUT v   ∂v/∂x   ∂v/∂y

Therefore:

Rows = outputs
Columns = inputs

For example, ∂u/∂x
means:
"How does output u change
when input x changes?"

while, ∂v/∂x
means:
"How does output v change
when input x changes?"

The matrix arrangement is useful
because ordinary matrix multiplication
then combines all these effects:

[Δu]   [∂u/∂x  ∂u/∂y] [Δx]
[Δv] ≈ [∂v/∂x  ∂v/∂y] [Δy]

Therefore,

Δu ≈ (∂u/∂x)Δx + (∂u/∂y)Δy

Δv ≈ (∂v/∂x)Δx + (∂v/∂y)Δy

The Jacobian therefore collects
all the first-order effects in one
matrix.

---
4. EXAMPLE

Let

u = x² + y
v = xy

Therefore, F(x,y) = (x²+y, xy)

The Jacobian is
J =
[ 2x   1
  y    x ]

At the point (1,2),
J =
[ 2   1
  2   1 ]

This says:

A small change in x affects
(u,v) according to

[2
 2]

A small change in y affects
(u,v) according to

[1
 1]

These are the two columns
of the Jacobian.

---

5. WHY IS THIS USEFUL?

Suppose the input changes by

Δp = [0.01
      0]

Then

ΔF ≈ J Δp

= [2  1] [0.01]
  [2  1] [0]

= [0.02
  0.02]

So a tiny movement of 0.01
in x produces approximately

Δu = 0.02
Δv = 0.02

in the outputs.

We did not need to recalculate
the entire nonlinear function.

The Jacobian gives the local
approximation immediately.

---

6. DIRECTIONAL DERIVATIVE

Now suppose we do not simply
change x or y.

Instead, we move in some direction

d = [d₁
     d₂]

Then the Jacobian tells us the
output change caused by movement
in that direction:

Jd

This is the vector-valued analogue
of a directional derivative.

For example, using

J =
[2  1
2  1]

and

d = [1
     0]

we get

Jd = [2
      2]

So moving in the x-direction causes
the output to change locally in the
direction (2,2).

If instead

d = [1/√2
     1/√2]

then

Jd =
[3/√2
3/√2]

So the output responds differently
to this different input direction.

---

7. COMPARISON WITH A SCALAR FUNCTION

For a scalar function

f(x,y)

the gradient is

∇f =
[∂f/∂x
∂f/∂y]

The directional derivative is

D_d f = ∇f · d

So:

scalar output:

gradient · direction
↓
one number

That number tells how fast
the scalar function changes
in that direction.

For a vector-valued function

F(x,y) = (u,v)

we instead have

Jd

giving:

vector output:

Jacobian × direction
↓
a vector

That vector tells how every
output component changes in
that direction.

---

8. WHY THE DOT PRODUCT APPEARS
   FOR A SCALAR FUNCTION

The gradient contains the
partial derivatives:

∇f =
[∂f/∂x
∂f/∂y]

Suppose the movement is

d = [d₁
     d₂]

Then

∇f · d

= (∂f/∂x)d₁ + (∂f/∂y)d₂

This combines the effect of
both input changes into one number.

So the directional derivative
is essentially asking:

"Given that I move this way,
what is the resulting rate
of change of the output?"

---

9. JACOBIAN AS A GENERALIZED DERIVATIVE

For one input and one output:

y = f(x)

the derivative is

f'(x).

For several inputs but one output:

f(x,y)

the derivative information is
the gradient.

For several inputs and several
outputs:

F(x,y) = (u,v)

the derivative information is
the Jacobian.

So the Jacobian is best understood
as a generalization of the ordinary
derivative.

It is the local linear approximation
of a multivariable function.

In compact form:

F(p + Δp)
≈
F(p) + J(p)Δp

The Jacobian tells us how the
function behaves locally around
the point p.

---

10. GEOMETRIC INTERPRETATION

A geometric interpretation is useful
but is not required.

For a 2-input, 2-output function,
the Jacobian can be viewed as a
local transformation of space.

It can describe local:

* stretching
* compression
* rotation
* shearing

But the more general interpretation
is the "local sensitivity machine":

input changes
↓
J
↓
output changes

This interpretation also works when
the dimensions are different.

For example,

F(x,y) = (u,v,w)

has 2 inputs and 3 outputs.

Its Jacobian is

J =
[ ∂u/∂x   ∂u/∂y
∂v/∂x   ∂v/∂y
∂w/∂x   ∂w/∂y ]

It is a 3 × 2 matrix.

It still works exactly the same way:

# 3 output changes

J ×
2 input changes.

Therefore, you do not need to
visualize the Jacobian geometrically.

The conceptual definition is:

"The Jacobian tells how small
changes in every input affect
every output, locally."

---
J(p)Δp and J(p)d have the same mathematical form,
 but different meanings.

1. J(p)Δp

Δp is an actual small displacement in the input.

F(p + Δp) ≈ F(p) + J(p)Δp

So: J(p)Δp ≈ change in the output

It tells us how much the output changes 
for this particular small movement.

2. J(p)d

d is a direction vector, usually a unit vector.

J(p)d
gives the rate of output change per unit movement in direction d.

For example:

J =
[ ∂u/∂x   ∂u/∂y ]
[ ∂v/∂x   ∂v/∂y ]

d = [ dx ]
    [ dy ]

Then:

Jd =
[ (∂u/∂x)dx + (∂u/∂y)dy ]
[ (∂v/∂x)dx + (∂v/∂y)dy ]

Each row of J performs a dot product with d.

So:

first row · d = directional change of u
second row · d = directional change of v

Therefore, Jd gives the directional derivative 
of every output component.

3. Connection between them

If the actual displacement is

Δp = εd

where ε is a small distance, then:

JΔp = J(εd)
    = εJd

So:

Jd     = change per unit distance
JΔp    = actual approximate change

4. Scalar case
For a scalar function f(x,y), 
the gradient contains the same derivative information:

∇f = [ ∂f/∂x, ∂f/∂y ]

The directional derivative is: D_d f = ∇f · d
So the scalar case is essentially one dot product.

For a vector-valued function, 
we do the same thing for every output:

Jd = directional derivative of F

The Jacobian is therefore a generalization of the 
gradient/derivative to multiple outputs.

"""

