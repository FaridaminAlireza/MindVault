---
type: concept
level: 2-core
subject: Fluid mechanics
source: mathematical_concepts/project_material_derivative.py
tags: [math/fluid-mechanics, level/2-core]
---
# Material derivative

Map: [[Fluid mechanics (map)]] · Source: `mathematical_concepts/project_material_derivative.py`


*Material derivative — study notes*

## 1. Big picture

The material derivative measures how a property changes while following a moving fluid particle.

Imagine following one tiny water particle as it travels through a pipe. Its temperature can change for two different reasons:

1. Temperature changes with time at its current location.
2. The particle moves to another location where temperature may be different.

We must add both contributions to calculate the total change.

## 2. First contribution: local time change

Temperature may change with time even at a fixed location. This is called **local time change**. Mathematically:

$$\frac{\partial T}{\partial t}$$

**For example:** Imagine a pipe with water at rest. At one location, temperature increases from 20 to 22 degrees over time. The temperature changes even though the water particle does not move. This is the local contribution.

## 3. Second contribution: change due to movement

Now imagine temperature varies from one location to another. A moving particle travels through these different temperature regions. Its temperature changes because it moves through space. This contribution is:

$$u\,\frac{\partial T}{\partial x}$$

Where:

- $\partial T/\partial x$ means temperature change per metre.
- $u$ is the particle's velocity in $x$.

**Why do we multiply them?**

$$\frac{\text{temperature}}{\text{metre}} \times \frac{\text{metre}}{\text{second}} = \frac{\text{temperature}}{\text{second}}$$

Velocity converts spatial change into change per unit time.

## 4. Putting both contributions together

The total temperature change experienced by the moving particle is:

$$\frac{dT}{dt} = \frac{\partial T}{\partial t} + u\,\frac{\partial T}{\partial x}$$

This follows from the chain rule.

- The first term describes local time change.
- The second term describes change due to the particle's movement.

Both contribute to the total change.

## 5. Example: why do we need both terms?

Imagine water flowing through a pipe. At a particular moment, temperature varies along the pipe. Suppose:

| Quantity | Value |
|---|---|
| Local time change | 2 degrees/second |
| Spatial temperature gradient | 3 degrees/metre |
| Water particle velocity | 2 metres/second |

**First: Calculate the local contribution.**

$$\frac{\partial T}{\partial t} = 2 \text{ degrees/second}$$

The temperature increases with time at each fixed location.

**Second: Calculate the movement contribution.**

$$u\,\frac{\partial T}{\partial x} = 2 \times 3 = 6 \text{ degrees/second}$$

The particle moves toward warmer regions. Its temperature increases due to movement.

**Third: Add both contributions.**

$$\frac{dT}{dt} = 2 + 6 = 8 \text{ degrees/second}$$

The particle experiences an increase of 8 degrees per second.

### Why would one term be insufficient?

- If we considered only local change: $dT/dt = 2$ degrees/second. We would miss the temperature increase caused by the particle moving.
- If we considered only movement: $dT/dt = 6$ degrees/second. We would miss the temperature increase occurring with time at fixed locations.

Therefore, we need both terms.

## 6. Material derivative in three dimensions

A fluid particle can move in three spatial directions. Its velocity components are:

- $u$ = velocity in $x$
- $v$ = velocity in $y$
- $w$ = velocity in $z$

Therefore:

$$\frac{DT}{Dt} = \frac{\partial T}{\partial t} + u\,\frac{\partial T}{\partial x} + v\,\frac{\partial T}{\partial y} + w\,\frac{\partial T}{\partial z}$$

The first term is local time change. The remaining terms describe change due to movement in space.

## 7. Connection to Navier–Stokes

The same principle applies to velocity. A moving fluid particle can experience changes in velocity for two reasons:

1. Velocity changes with time at a fixed location.
2. The particle moves into regions where velocity is different.

This gives material acceleration:

$$\frac{D\mathbf{u}}{Dt} = \frac{\partial\mathbf{u}}{\partial t} + (\mathbf{u}\cdot\nabla)\mathbf{u}$$

This is the acceleration used in Newton's second law for fluids.

> **Remember:**
> - Material acceleration = total acceleration
> - Local acceleration = time contribution
> - Convective acceleration = movement contribution

## 8. Final summary

The material derivative answers: *How does a property change while following a moving fluid particle?*

It combines:

| | |
|---|---|
| **Local change** | Change with time at a fixed location. |
| **Movement contribution** | Change due to travelling through space. |
| **Total change** | The sum of both contributions. |

> **The key idea:** A fluid particle experiences both changes simultaneously. That is why we must add both terms.

## Topics

[[Derivative]]
