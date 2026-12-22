"""
MATERIAL DERIVATIVE — STUDY NOTES
=================================

1. BIG PICTURE
--------------

The material derivative measures how
a property changes while following
a moving fluid particle.

Imagine following one tiny water particle
as it travels through a pipe.

Its temperature can change for
two different reasons:

1. Temperature changes with time
   at its current location.

2. The particle moves to another location
   where temperature may be different.

We must add both contributions
to calculate the total change.

2. FIRST CONTRIBUTION: LOCAL TIME CHANGE
----------------------------------------

Temperature may change with time
even at a fixed location.

This is called local time change.

Mathematically:

    partial T / partial t

For example:

Imagine a pipe with water at rest.

At one location, temperature increases
from 20 to 22 degrees over time.

The temperature changes even though
the water particle does not move.

This is the local contribution.

3. SECOND CONTRIBUTION: CHANGE DUE TO MOVEMENT
-----------------------------------------------

Now imagine temperature varies
from one location to another.

A moving particle travels through
these different temperature regions.

Its temperature changes because
it moves through space.

This contribution is:

    u * partial T / partial x

Where:

    partial T / partial x

Means temperature change per metre.

    u

Is the particle's velocity in x.

Why do we multiply them?

    temperature / metre
    * metre / second
    = temperature / second

Velocity converts spatial change
into change per unit time.

4. PUTTING BOTH CONTRIBUTIONS TOGETHER
---------------------------------------

The total temperature change experienced
by the moving particle is:

    dT/dt = partial T/partial t
            + u * partial T/partial x

This follows from the chain rule.

The first term describes local time change.

The second term describes change
due to the particle's movement.

Both contribute to the total change.

5. EXAMPLE: WHY DO WE NEED BOTH TERMS?
--------------------------------------

Imagine water flowing through a pipe.

At a particular moment, temperature
varies along the pipe.

Suppose:

    Local time change = 2 degrees/second

    Spatial temperature gradient
    = 3 degrees/metre

    Water particle velocity
    = 2 metres/second

FIRST: Calculate the local contribution.

    partial T/partial t = 2 degrees/second

The temperature increases with time
at each fixed location.

SECOND: Calculate the movement contribution.

    u * partial T/partial x

    = 2 * 3

    = 6 degrees/second

The particle moves toward warmer regions.

Its temperature increases due to movement.

THIRD: Add both contributions.

    dT/dt = 2 + 6

    dT/dt = 8 degrees/second

The particle experiences an increase
of 8 degrees per second.

WHY WOULD ONE TERM BE INSUFFICIENT?

If we considered only local change:

    dT/dt = 2 degrees/second

We would miss the temperature increase
caused by the particle moving.

If we considered only movement:

    dT/dt = 6 degrees/second

We would miss the temperature increase
occurring with time at fixed locations.

Therefore, we need both terms.

6. MATERIAL DERIVATIVE IN THREE DIMENSIONS
-------------------------------------------

A fluid particle can move
in three spatial directions.

Its velocity components are:

    u = velocity in x
    v = velocity in y
    w = velocity in z

Therefore:

    DT/Dt = partial T/partial t
            + u * partial T/partial x
            + v * partial T/partial y
            + w * partial T/partial z

The first term is local time change.

The remaining terms describe change
due to movement in space.

7. CONNECTION TO NAVIER-STOKES
------------------------------

The same principle applies to velocity.

A moving fluid particle can experience
changes in velocity for two reasons.

1. Velocity changes with time
   at a fixed location.

2. The particle moves into regions
   where velocity is different.

This gives material acceleration:

    D(u_vector)/Dt
    = partial(u_vector)/partial t
      + (u_vector . grad)u_vector

This is the acceleration used
in Newton's second law for fluids.

Remember:

    Material acceleration = total acceleration

    Local acceleration = time contribution

    Convective acceleration = movement contribution

8. FINAL SUMMARY
----------------

The material derivative answers:

How does a property change
while following a moving fluid particle?

It combines:

LOCAL CHANGE:
Change with time at a fixed location.

MOVEMENT CONTRIBUTION:
Change due to travelling through space.

TOTAL CHANGE:
The sum of both contributions.

The key idea:

A fluid particle experiences
both changes simultaneously.

That is why we must add both terms.
"""
