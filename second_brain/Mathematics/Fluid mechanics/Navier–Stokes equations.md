---
type: concept
level: 3-advanced
subject: Fluid mechanics
source: mathematical_concepts/project_navier_stokes.py
tags: [math/fluid-mechanics, level/3-advanced]
---
# Navier–Stokes equations

Map: [[Fluid mechanics (map)]] · Source: `mathematical_concepts/project_navier_stokes.py`


*Navier–Stokes and fluid-mechanics prerequisites*

Study notes based on our discussions, 5 November 2026

---

## 1. The big picture

Fluid mechanics studies liquids and gases in motion. A fluid can flow and continuously deform. Examples include water, air, and oil.

Navier–Stokes describes how fluid velocity changes. It applies Newton's second law to fluids. The central idea is:

$$F = ma$$

Mass times acceleration equals net force. For a fluid, forces include:

- Pressure forces.
- Viscous forces.
- Body forces, such as gravity.

Before deriving the equations, understand:

- What a fluid element represents.
- Density and viscosity.
- Velocity fields.
- Acceleration of moving fluid.
- Divergence and volume change.
- Pressure and forces.
- Newton's second law.

---

## 2. What is a fluid element?

A fluid element is a tiny fluid portion. Imagine marking a tiny blob of water. It contains a fixed amount of fluid. We follow this same blob through time. It may move, stretch, rotate, or deform.

The blob is not a rigid object. Its shape and volume can change. Its identity remains the same. The same fluid particles remain inside it.

> **This is important:** The fluid element moves with the fluid. It is not a fixed region in space.

Two different viewpoints are useful:

- **A. Follow one moving fluid element.** This is the *material* viewpoint.
- **B. Observe velocity at fixed locations.** This is the *spatial* viewpoint.

Navier–Stokes can be expressed using fields defined at fixed spatial locations. But acceleration follows moving fluid particles. That difference leads to convective acceleration.

---

## 3. Density

Density measures mass per unit volume.

$$\text{density} = \frac{\text{mass}}{\text{volume}}$$

Symbol: $\rho$. Units: kg/m³.

**For example:** One cubic metre of water has approximately 1000 kg mass.

Density is not the same as viscosity.

- Density describes how much mass occupies a given volume.
- Viscosity describes resistance to deformation and relative motion inside a fluid.

A dense fluid is not necessarily viscous. A viscous fluid is not necessarily dense.

---

## 4. Viscosity

Viscosity measures internal resistance to flow.

Imagine two neighbouring fluid layers. One layer moves faster than the other. The fluid resists this relative motion. This resistance is associated with viscosity.

Dynamic viscosity is written as $\mu$. Units: Pa s, or kg/(m s). Water has relatively low viscosity. Honey has much higher viscosity.

A simple Newtonian-fluid relation is:

$$\text{shear stress} = \mu \times \text{velocity gradient}$$

For layers moving in the $x$ direction, with velocity changing across $y$:

$$\tau = \mu\,\frac{du}{dy}$$

Here:

- $\tau$ is shear stress.
- $\mu$ is dynamic viscosity.
- $u$ is the x-direction velocity.
- $y$ is the perpendicular direction.

A larger velocity gradient creates a larger viscous shear stress. A larger viscosity also creates a larger viscous shear stress.

> **Shear stress ($\tau$):** How much tangential force is transmitted per unit area between neighboring fluid layers.
>
> A fluid element is an imaginary, very small portion of fluid. Imagine a tiny rectangular volume:
> - Width: $dx$
> - Height: $dy$
> - Depth: $dz$
>
> Its volume is: $dV = dx\,dy\,dz$. Its horizontal interface area is: $dA = dx\,dz$. This is the area relevant to shear stress in our example.
>
> The tangential force acts parallel to the surface between two fluid layers, not perpendicular to it.
>
> **Direction of forces.** Suppose the upper layer moves to the right:
> - Upper layer exerts a force on lower layer to the right.
> - Lower layer exerts a force on upper layer to the left.
>
> These forces are equal and opposite (Newton's third law).

Kinematic viscosity is written as $\nu$.

$$\nu = \frac{\mu}{\rho}$$

Units: m²/s. Dynamic viscosity measures viscous resistance. Kinematic viscosity compares it with density.

---

## 5. Velocity field

A flowing fluid has velocity throughout space. Velocity can vary with position and time. For a three-dimensional flow:

$$\mathbf{u} = (u, v, w)$$

Here:

- $u$ is velocity in the $x$ direction.
- $v$ is velocity in the $y$ direction.
- $w$ is velocity in the $z$ direction.

More precisely:

$$\mathbf{u} = \mathbf{u}(x, y, z, t)$$

This is called a **velocity field**. At every position and time, the field gives the local fluid velocity.

**For example:** $u = 3$ m/s means fluid moves at 3 m/s in the positive $x$ direction.

A velocity field is not one velocity for the entire fluid. Different locations can have different velocities.

---

## 6. Material derivative

The material derivative measures change experienced by a moving fluid particle. It answers this question: *How does a property change while I travel with the fluid?*

Suppose temperature is $T(x,t)$. A moving particle experiences:

$$\frac{dT}{dt} = \frac{\partial T}{\partial t} + u\,\frac{\partial T}{\partial x}$$

This is the chain rule.

**Why does the chain rule apply?** The particle's position changes with time. Therefore, $T$ changes for two reasons.

- **First reason:** Temperature may change at a fixed location. This is the local time change: $\partial T/\partial t$
- **Second reason:** The particle moves into another location. Temperature may differ there. This is the spatial-change contribution:

  $$\frac{\partial T}{\partial x}\,\frac{dx}{dt}$$

But $dx/dt$ is the particle's x velocity. Therefore $dx/dt = u$. So:

$$\frac{dT}{dt} = \frac{\partial T}{\partial t} + u\,\frac{\partial T}{\partial x}$$

In three dimensions:

$$\frac{D(\cdot)}{Dt} = \frac{\partial(\cdot)}{\partial t} + u\,\frac{\partial(\cdot)}{\partial x} + v\,\frac{\partial(\cdot)}{\partial y} + w\,\frac{\partial(\cdot)}{\partial z}$$

The symbol $D/Dt$ means material derivative.

**Why do we multiply by velocity?** A spatial gradient gives change per distance. Velocity gives distance travelled per time. Multiplying them gives change per time. Units confirm this:

$$\frac{\text{property}}{\text{metre}} \times \frac{\text{metre}}{\text{second}} = \frac{\text{property}}{\text{second}}$$

The velocity converts spatial change into change experienced per unit time.

---

## 7. Convective acceleration

Acceleration is the rate of velocity change. For a moving particle: acceleration = material derivative of velocity. The material acceleration is:

$$\frac{D\mathbf{u}}{Dt} = \frac{\partial\mathbf{u}}{\partial t} + (\mathbf{u}\cdot\nabla)\mathbf{u}$$

It has two contributions.

### A. Local acceleration

This is change at a fixed location: $\partial\mathbf{u}/\partial t$

**Example:** A pump starts increasing the flow speed. Velocity changes with time at fixed points.

### B. Convective acceleration

This is change caused by moving through space: $(\mathbf{u}\cdot\nabla)\mathbf{u}$

Even in steady flow, this can be nonzero.

- Steady means: Velocity at each fixed point does not change with time.
- It does not mean: A moving particle has zero acceleration.

**Example:** Water flows through a narrowing pipe. The water speeds up as it moves downstream. Velocity changes with position. A moving fluid particle therefore accelerates. This happens even if the flow is steady.

For one-dimensional flow:

$$a = \frac{\partial u}{\partial t} + u\,\frac{\partial u}{\partial x}$$

The second term is convective acceleration.

---

## 8. Why convective acceleration contains u

Consider velocity $u(x,t)$. A particle moves along $x$. Its position is $x(t)$. The particle experiences velocity $u(x(t), t)$. Differentiate with respect to time. Using the chain rule:

$$\frac{du}{dt} = \frac{\partial u}{\partial t} + \frac{\partial u}{\partial x}\,\frac{dx}{dt}$$

But the particle moves with velocity $u$. Therefore $dx/dt = u$. Substitute:

$$\frac{du}{dt} = \frac{\partial u}{\partial t} + u\,\frac{\partial u}{\partial x}$$

> The multiplication by $u$ is not arbitrary. It appears because position changes at the particle's velocity. A gradient alone measures change per distance. Multiplying by velocity gives change per time.

---

## 9. Practical convective-acceleration examples

**Example A: Flow through a narrowing pipe.** The pipe becomes narrower downstream. For incompressible steady flow, the same volume passes each cross-section. The average speed must increase when cross-sectional area decreases. A particle moving downstream encounters higher velocity. Its velocity changes with position. Therefore, convective acceleration exists.

**Example B: Flow through a constant-width pipe.** If velocity is uniform and steady, then $\partial u/\partial x = 0$. Also $\partial u/\partial t = 0$. Acceleration is zero in this simplified case.

**Example C: Flow around a bend.** Speed may remain constant, but velocity direction changes. Velocity is a vector. Changing direction means changing velocity. A particle can therefore accelerate even when its speed remains constant.

---

## 10. Divergence

Divergence measures local net expansion or contraction of a velocity field. For velocity $\mathbf{u} = (u, v, w)$:

$$\operatorname{div}\mathbf{u} = \frac{\partial u}{\partial x} + \frac{\partial v}{\partial y} + \frac{\partial w}{\partial z}$$

It is also written: $\operatorname{div}\mathbf{u} = \nabla\cdot\mathbf{u}$

| Divergence | Meaning |
|---|---|
| Positive | A small moving fluid element expands. |
| Negative | A small moving fluid element contracts. |
| Zero | Its volume has no instantaneous net change. |

This concerns the local volume of a moving fluid element. It does not mean the whole pipe or the entire flow region changes volume.

---

## 11. Why du/dx relates to expansion

Imagine a tiny one-dimensional fluid element. Its left face is at $x$. Its right face is at $x + dx$. The left face moves at velocity $u(x)$. The right face moves at velocity $u(x + dx)$.

Suppose: $u(x) = 3$ m/s, $u(x + dx) = 2$ m/s

The left face moves faster rightward. The right face moves more slowly rightward. The distance between faces decreases. The element contracts in the $x$ direction.

The velocity difference is approximately:

$$du = \frac{du}{dx}\,dx$$

- If $du/dx$ is negative, the element contracts along $x$.
- If $du/dx$ is positive, the element expands along $x$.
- If $du/dx$ is zero, there is no length change along $x$.

In three dimensions, the three directional contributions add. That gives:

$$\operatorname{div}\mathbf{u} = \frac{\partial u}{\partial x} + \frac{\partial v}{\partial y} + \frac{\partial w}{\partial z}$$

Positive divergence means net expansion. Negative divergence means net contraction. One direction may expand while another direction contracts. Divergence measures the net volume effect.

---

## 12. Volume change and divergence

For a tiny moving fluid element:

$$\operatorname{div}\mathbf{u} = \frac{1}{V}\,\frac{dV}{dt}$$

Here:

- $V$ is its instantaneous volume.
- $dV/dt$ is its volume-change rate.

This formula is a local kinematic relation. It says: *Divergence is fractional volume-change rate.*

**For example:** $\operatorname{div}\mathbf{u} = 0.2$ per second means the element's volume is increasing at approximately 20% per second at that instant.

- For negative divergence, the element's volume is decreasing.
- For zero divergence, its instantaneous volume remains unchanged.

The element itself is not fixed in space. It moves and may deform. The formula follows that same element.

---

## 13. Incompressibility

An incompressible fluid has constant density for each moving fluid particle. For constant-density flow:

$$\operatorname{div}\mathbf{u} = 0$$

This means local volume is preserved. A fluid element may still:

- Move.
- Change shape.
- Rotate.
- Stretch in one direction.
- Contract in another direction.

Its total volume remains unchanged.

**Example:** A small cube can become a long thin shape. Its volume can remain the same.

> **Therefore:** Incompressible does not mean undeformable. It does not mean velocity is constant. It does not mean the fluid is stationary.

For variable-density flow, the general mass-conservation equation applies.

---

## 14. Continuity equation: conservation of mass

Mass cannot spontaneously disappear or appear. For a moving fluid element:

$$\text{mass} = \text{density} \times \text{volume}$$

For a material element, its mass is constant. Therefore:

$$\frac{D(\rho V)}{Dt} = 0$$

Expanding this relation gives:

$$\frac{D\rho}{Dt} + \rho\,\operatorname{div}\mathbf{u} = 0$$

This is the **continuity equation**. An equivalent spatial form is:

$$\frac{\partial\rho}{\partial t} + \operatorname{div}(\rho\,\mathbf{u}) = 0$$

For constant density:

$$\operatorname{div}\mathbf{u} = 0$$

This is the incompressible continuity equation.

> **Important distinction:** Mass conservation is fundamental. Zero divergence requires constant density under the usual incompressible-flow assumption.

---

## 15. Pressure

Pressure is normal force per unit area.

$$\text{pressure} = \frac{\text{normal force}}{\text{area}}$$

Symbol: $p$. Units: pascal, Pa, or N/m².

Pressure acts in all directions at a point in a fluid at rest. In a moving fluid, pressure forces also act on fluid elements.

A pressure difference creates a net force. Fluid tends to accelerate from higher pressure toward lower pressure. Pressure force per unit volume is:

$$-\nabla p$$

The negative sign indicates the force points toward decreasing pressure.

**For example:** Pressure is higher behind a fluid element. It is lower ahead of the element. The resulting pressure force pushes it forward.

---

## 16. Body forces

Body forces act throughout the fluid volume. Gravity is the standard example.

- Gravity force per unit mass is: $\mathbf{g}$
- Gravity force per unit volume is: $\rho\,\mathbf{g}$

Here $\rho$ is density. Other body forces can exist, such as electromagnetic forces in suitable fluids.

---

## 17. Newton's second law for a fluid

For a solid particle:

$$\text{mass} \times \text{acceleration} = \text{net force}$$

For a tiny fluid element:

$$\rho \times \text{volume} \times \text{acceleration} = \text{total force on the element}$$

Divide by volume:

$$\rho \times \text{acceleration} = \text{force per unit volume}$$

The acceleration is material acceleration. The main forces are:

1. Pressure force per unit volume.
2. Viscous force per unit volume.
3. Body force per unit volume.

For a Newtonian fluid with constant viscosity, the viscous force term is:

$$\mu\,\nabla^2\mathbf{u}$$

For constant-density incompressible flow, the momentum equation becomes:

$$\rho\,\frac{D\mathbf{u}}{Dt} = -\nabla p + \mu\,\nabla^2\mathbf{u} + \rho\,\mathbf{g}$$

This is the incompressible Navier–Stokes equation.

---

## 18. Navier–Stokes equation

The incompressible Newtonian equation is:

$$\rho\left(\frac{\partial\mathbf{u}}{\partial t} + (\mathbf{u}\cdot\nabla)\mathbf{u}\right) = -\nabla p + \mu\,\nabla^2\mathbf{u} + \rho\,\mathbf{g}$$

Read it as:

> **Density × acceleration = pressure force + viscous force + body force**

**Left-hand side:**

| Term | Meaning |
|---|---|
| $\rho\,\partial\mathbf{u}/\partial t$ | Local acceleration contribution. |
| $\rho\,(\mathbf{u}\cdot\nabla)\mathbf{u}$ | Convective acceleration contribution. |

**Right-hand side:**

| Term | Meaning |
|---|---|
| $-\nabla p$ | Pressure force per unit volume. |
| $\mu\,\nabla^2\mathbf{u}$ | Viscous force per unit volume, for constant viscosity and incompressible flow. |
| $\rho\,\mathbf{g}$ | Gravity force per unit volume. |

---

## 19. What each Navier–Stokes term does

| Term | What it does |
|---|---|
| **Local acceleration** | The velocity changes with time at a fixed position. |
| **Convective acceleration** | The particle moves through regions with different velocity values or directions. |
| **Pressure force** | Pressure differences push fluid around. |
| **Viscous force** | Internal friction smooths velocity differences. It transfers momentum between neighbouring layers. |
| **Body force** | Gravity acts on the fluid mass. |

The equation balances all these effects.

---

## 20. Why the Laplacian appears

The Laplacian is the sum of second spatial derivatives. For a scalar function:

$$\nabla^2 f = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2} + \frac{\partial^2 f}{\partial z^2}$$

For a velocity vector, it acts on each component.

Viscosity responds to velocity differences between neighbouring fluid regions. Second derivatives describe how velocity gradients vary in space. This leads to the Laplacian in the simple constant-viscosity equation. For more general fluids, the viscous term needs a fuller expression.

---

## 21. Navier–Stokes in one dimension

For a simplified one-dimensional flow:

$$\rho\left(\frac{\partial u}{\partial t} + u\,\frac{\partial u}{\partial x}\right) = -\frac{\partial p}{\partial x} + \mu\,\frac{\partial^2 u}{\partial x^2} + \rho\,g_x$$

This version shows the terms more clearly.

- **Left side:** Local acceleration. Convective acceleration.
- **Right side:** Pressure-gradient force. Viscous force. Gravity force.

This simplified equation is useful for understanding the physical meaning. Real flows may require multiple dimensions.

---

## 22. Boundary conditions

Navier–Stokes needs boundary conditions. The equations alone are not enough to determine a unique flow solution. Boundary conditions describe what happens at the domain's boundaries.

### A. No-slip condition

At a stationary solid wall, fluid velocity equals wall velocity. For a stationary wall:

$$\mathbf{u} = 0$$

This means fluid velocity at the wall is zero relative to the wall. It does not mean all nearby fluid is stationary. Velocity usually changes away from the wall.

### B. No-penetration condition

Fluid cannot flow through an impermeable wall. Its normal velocity equals wall-normal velocity. For a stationary wall:

$$\mathbf{u}\cdot\mathbf{n} = 0$$

Here $\mathbf{n}$ is the wall's normal direction. For a stationary solid wall, no-slip includes no-penetration.

### C. Inlet condition

At an inlet, specify incoming flow. Possible data include:

- Velocity profile.
- Flow rate.
- Pressure, when appropriate.
- Temperature for thermal problems.

### D. Outlet condition

At an outlet, specify suitable outflow data. A common simplified condition is a specified reference pressure. Other outlet conditions depend on the physical problem and numerical method.

### E. Initial condition

For time-dependent flow, the initial velocity field must be specified. Initial pressure or density data may also be required.

---

## 23. Example: flow through a pipe

Imagine water flowing through a straight pipe. The pipe wall is stationary.

| Location | Fluid velocity |
|---|---|
| At the wall | zero |
| Near the wall | relatively small |
| Toward the centre | generally larger |

Viscosity transfers momentum between neighbouring fluid layers. Pressure decreases along the pipe. This pressure difference drives the flow.

For fully developed laminar pipe flow, the velocity profile is parabolic. It is zero at the wall. It is largest at the centre.

This is a useful example for connecting pressure, viscosity, and boundary conditions.

---

## 24. Prerequisite physics concepts

You should be comfortable with these ideas.

1. **Newton's laws.** Especially Newton's second law: force = mass × acceleration. For fluids, apply it to a small moving fluid element.
2. **Position, velocity, and acceleration.** Velocity is position change per time. Acceleration is velocity change per time. Remember velocity is a vector. Direction changes also count as acceleration.
3. **Force.** Understand net force and force components. Know the difference between:
   - Force.
   - Force per unit area.
   - Force per unit volume.
   - Force per unit mass.
4. **Pressure.** Pressure is normal force per area. Understand pressure differences and how they create fluid motion.
5. **Mass and density.** Density is mass per volume. Understand how density relates to mass conservation.
6. **Volume and deformation.** Understand expansion, contraction, and stretching. A moving fluid element can deform. Its volume may change or remain constant.
7. **Viscosity and shear.** Understand internal friction between layers. Know that velocity gradients can produce shear stress.
8. **Gravity.** Understand gravitational acceleration. Know that gravity acts on fluid mass.
9. **Conservation of mass.** Mass of a material fluid element is conserved. This leads to the continuity equation.

---

## 25. Mathematical prerequisites

You have already encountered several of these mathematical tools.

- **A. Partial derivatives.** A field can depend on position and time. A partial derivative changes one variable, holding the others fixed. Example: $\partial u/\partial t$ means time change at fixed position.
- **B. Chain rule.** A moving particle experiences a field along its changing position. The chain rule gives the material derivative.
- **C. Gradient.** The gradient points toward the direction of greatest increase. For pressure: $\nabla p$ describes spatial pressure change.
- **D. Divergence.** Divergence measures local net expansion or contraction of a velocity field.
- **E. Laplacian.** The Laplacian sums second derivatives. It appears in viscous diffusion for the simple Newtonian-fluid model.
- **F. Vector dot product.** The dot product appears in $(\mathbf{u}\cdot\nabla)\mathbf{u}$. It combines velocity components with spatial derivatives.
- **G. Vector fields.** Velocity and acceleration are vector fields. Pressure and density are scalar fields.
- **H. Differential equations.** Navier–Stokes is a system of nonlinear partial differential equations. You need partial derivatives, initial conditions, and boundary conditions.

---

## 26. Concepts you have already encountered

From your recent study:

- Partial derivatives.
- Chain rule.
- Velocity as a field.
- Local time variation.
- Convective acceleration.
- Divergence.
- Expansion and contraction.
- Density.
- Dynamic viscosity.
- Kinematic viscosity.
- Pressure-gradient force.
- Material fluid elements.
- Volume-change rate.
- Incompressibility.
- Continuity equation.
- Newton's second law.
- Boundary conditions.

Your earlier mathematics also includes:

- Vector calculus basics.
- Gradients.
- Dot products.
- Linear algebra.
- Differential equations.

Some topics need further practice, especially physical interpretation and derivation.

---

## 27. Important distinctions

| Pair | Distinction |
|---|---|
| Density versus viscosity | Density: mass per volume. Viscosity: resistance to relative fluid motion. |
| Velocity versus speed | Speed is magnitude of velocity. Velocity includes direction. |
| Steady versus zero acceleration | Steady means no time change at a fixed spatial location. A steady flow can have acceleration because velocity changes with position. |
| Local versus convective acceleration | Local: change at a fixed location. Convective: change along a moving particle's path. |
| Fixed region versus moving fluid element | A fixed region stays in space. A material element moves with the fluid. |
| Incompressible versus undeformable | Incompressible: volume remains constant. Undeformable: shape cannot change. An incompressible element can change shape. |
| Zero divergence versus zero velocity | Zero divergence means no local net expansion. Velocity can still be nonzero. |

---

## 28. Suggested study order

Study these topics in this order:

1. Newton's second law.
2. Density and pressure.
3. Viscosity and shear stress.
4. Velocity fields.
5. Partial derivatives and chain rule.
6. Material derivative.
7. Convective acceleration.
8. Divergence and volume change.
9. Conservation of mass.
10. Continuity equation.
11. Pressure and viscous forces.
12. Navier–Stokes derivation.
13. Boundary and initial conditions.
14. Simple pipe-flow examples.

> Do not memorize the full equation first. Understand each term physically. Then derive the equation from force balance.

---

## 29. Quick self-check questions

1. What is a fluid element?
2. Does it remain fixed in space?
3. Can its shape change?
4. What does density measure?
5. What does viscosity measure?
6. Why is velocity a vector field?
7. What does $\partial u/\partial t$ mean?
8. Why does the chain rule apply?
9. Why is velocity multiplied by a gradient?
10. What is convective acceleration?
11. Can steady flow have acceleration?
12. What does positive divergence mean?
13. What does negative divergence mean?
14. Can an incompressible element change shape?
15. What does zero divergence mean?
16. What does the continuity equation conserve?
17. How does pressure create force?
18. What does viscosity do physically?
19. What is the role of gravity?
20. Why are boundary conditions necessary?
21. What does no-slip mean?
22. What does no-penetration mean?

---

## 30. Core equations to remember

| Name | Equation |
|---|---|
| Density | $\rho = \text{mass}/\text{volume}$ |
| Dynamic viscosity, Newtonian shear | $\tau = \mu\,du/dy$ |
| Kinematic viscosity | $\nu = \mu/\rho$ |
| One-dimensional material derivative | $\dfrac{D(\cdot)}{Dt} = \dfrac{\partial(\cdot)}{\partial t} + u\,\dfrac{\partial(\cdot)}{\partial x}$ |
| Three-dimensional material derivative | $\dfrac{D(\cdot)}{Dt} = \dfrac{\partial(\cdot)}{\partial t} + u\,\dfrac{\partial(\cdot)}{\partial x} + v\,\dfrac{\partial(\cdot)}{\partial y} + w\,\dfrac{\partial(\cdot)}{\partial z}$ |
| One-dimensional acceleration | $a = \dfrac{\partial u}{\partial t} + u\,\dfrac{\partial u}{\partial x}$ |
| Divergence | $\operatorname{div}\mathbf{u} = \dfrac{\partial u}{\partial x} + \dfrac{\partial v}{\partial y} + \dfrac{\partial w}{\partial z}$ |
| Volume-change relation | $\operatorname{div}\mathbf{u} = \dfrac{1}{V}\,\dfrac{dV}{dt}$ |
| Continuity equation | $\dfrac{\partial\rho}{\partial t} + \operatorname{div}(\rho\,\mathbf{u}) = 0$ |
| Incompressible continuity | $\operatorname{div}\mathbf{u} = 0$ |
| Incompressible Navier–Stokes | $\rho\left(\dfrac{\partial\mathbf{u}}{\partial t} + (\mathbf{u}\cdot\nabla)\mathbf{u}\right) = -\nabla p + \mu\,\nabla^2\mathbf{u} + \rho\,\mathbf{g}$ |

*End of notes*

## Topics

[[Chain rule]] · [[Derivative]] · [[Dot product]] · [[Gradient]] · [[Laplacian]]
