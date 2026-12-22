---
type: concept
level: 2-core
subject: Fluid mechanics
source: mathematical_concepts/project_newtons_law.py
tags: [math/fluid-mechanics, level/2-core]
---
# Newton's second law for fluids

Map: [[Fluid mechanics (map)]] · Source: `mathematical_concepts/project_newtons_law.py`


*Newton's laws — study style notes: Fluid Mechanics and Navier–Stokes Preparation*

## Big picture

Newton's laws connect motion with forces. They explain why objects accelerate. They also explain how fluids move.

For fluid mechanics, focus especially on:

- **Newton's first law:** equilibrium and inertia.
- **Newton's second law:** force and acceleration.
- **Newton's third law:** action and reaction.
- **Newton's law of viscosity:** internal fluid resistance.

> **Important distinction:** Newton's three motion laws describe mechanics. Newton's viscosity law describes fluid behavior. They are different physical principles.

## 1. Basic concepts before Newton's laws

### 1.1 Position

Position tells us where an object is. We often represent position by vector $\mathbf{x}$.

- In one dimension: $x$ = position along the horizontal direction.
- In three dimensions: $\mathbf{x} = (x, y, z)$.

### 1.2 Displacement

Displacement is the change in position.

$$\text{displacement} = \text{final position} - \text{initial position}$$

It has both magnitude and direction.

### 1.3 Velocity

Velocity describes position change over time.

$$u = \frac{dx}{dt}$$

Here, $u$ is velocity. Velocity has magnitude and direction.

For fluid mechanics, velocity can vary:

- From one location to another.
- From one moment to another.

We write the fluid velocity as $\mathbf{u}(\mathbf{x},t)$. This is a **velocity field**.

### 1.4 Acceleration

Acceleration describes velocity change over time.

$$a = \frac{du}{dt}$$

Acceleration can change:

- The speed of motion.
- The direction of motion.
- Both speed and direction.

Its unit is m/s².

### 1.5 Mass

Mass measures an object's inertia. Inertia means resistance to changing motion. Its unit is kilogram (kg).

### 1.6 Force

A force is an interaction affecting motion. Forces have magnitude and direction. The unit is the newton (N).

$$1\ \text{N} = 1\ \text{kg m/s}^2$$

**Examples:** Gravity. Pressure forces. Viscous forces. Contact forces.

## 2. Newton's first law

> **Statement:** An object remains at rest, or moves with constant velocity, unless a net external force acts. This is the law of inertia.

### Key idea

Zero net force means zero acceleration. It does not necessarily mean zero velocity. An object can move without accelerating.

**Example 1: A stationary book.** The book experiences:

- Gravity pulling downward.
- Table contact force upward.

These forces balance. The net force is zero. Therefore, the book does not accelerate.

**Example 2: A moving object.** Imagine an object moving at constant velocity. If its net force is zero, its velocity remains constant. It does not need a forward force to maintain constant velocity in ideal conditions. In everyday life, friction usually acts. A force may be needed to overcome friction.

### Mathematical form

If net force equals zero:

$$\sum \mathbf{F} = 0 \;\Rightarrow\; \text{acceleration} = 0 \;\Rightarrow\; \text{velocity} = \text{constant}$$

### Application to fluid mechanics

Consider fluid flowing steadily through a straight pipe. A fluid element may move at constant velocity. Its acceleration can be zero. This means its net force is zero. Pressure forces and viscous forces may balance.

> **Important:** Steady flow does not always mean zero acceleration. Steady means velocity does not change with time at a fixed location. Velocity can still vary across space. This distinction becomes important later.

## 3. Newton's second law

> **Statement:** The net force equals momentum change per unit time.

Momentum measures how much motion an object has. It depends on two things:

1. How much mass the object has.
2. How fast it is moving.

Momentum is mass multiplied by velocity:

$$\text{momentum} = \text{mass} \times \text{velocity}$$

For constant mass:

$$\text{net force} = \text{mass} \times \text{acceleration}, \qquad F = ma$$

This is the central law for fluid motion.

### 3.1 What does it mean physically?

A net force changes momentum. For a fixed mass, it changes velocity.

- A larger force produces greater acceleration.
- A larger mass needs more force for the same acceleration.

### 3.2 Direction matters

Force and acceleration are vectors. Acceleration points in the net-force direction.

**For example:** A force acts to the right. The object accelerates to the right. Its velocity may initially point left. It will first slow down, then possibly reverse direction.

### 3.3 Multiple forces

Usually, several forces act simultaneously. The net force is their vector sum.

**For example:**

| Force | Value |
|---|---|
| Horizontal pressure force | 8 N right |
| Viscous force | 3 N left |
| Net force | 5 N right |

If mass equals 2 kg:

$$a = \frac{F}{m} = \frac{5}{2} = 2.5\ \text{m/s}^2 \text{ right.}$$

### 3.4 Why momentum form matters

The more general form is:

$$\text{net force} = \text{rate of momentum change}, \qquad F = \frac{d(mu)}{dt}$$

For constant mass, this becomes:

$$F = m\,\frac{du}{dt}$$

For changing mass, the full momentum balance requires additional care. This matters in systems with inflow and outflow, such as fluid control volumes.

## 4. Applying Newton's second law to fluids

A fluid is continuously deforming. We therefore study a small fluid element. Imagine a tiny moving volume of water. It has:

- A small volume $dV$.
- Density $\rho$.
- Mass $dm = \rho\,dV$.
- Velocity $\mathbf{u}$.
- Acceleration $\mathbf{a}$.

Newton's second law still applies:

$$\text{net force on element} = \text{mass} \times \text{acceleration}$$

For a fluid element:

$$\text{net force} = \rho\,dV\,\mathbf{a}$$

Divide by its volume:

$$\text{net force per unit volume} = \rho\,\mathbf{a}$$

This is a key starting point for the Navier–Stokes equations.

### 4.1 Which forces act on the element?

There are two broad categories.

**A. Body forces.** These act throughout the fluid's volume. Example: gravity.

$$\text{Gravity force} = \text{mass} \times \text{gravitational acceleration}$$

Per unit volume:

$$\text{gravity force density} = \rho\,\mathbf{g}$$

**B. Surface forces.** These act on the element's surfaces. Examples:

- Pressure forces.
- Viscous forces.

Pressure pushes on a surface. Viscosity creates tangential resistance between neighboring fluid layers.

### 4.2 Momentum balance

The general idea is:

$$\text{pressure forces} + \text{viscous forces} + \text{body forces} = \text{mass} \times \text{acceleration}$$

This becomes the momentum equation. For a Newtonian fluid, it leads to the Navier–Stokes equations.

## 5. Newton's third law

> **Statement:** For every action, there is an equal and opposite reaction.

If object A exerts force on B, then B exerts an opposite force on A. These forces:

- Have equal magnitude.
- Have opposite directions.
- Act on different objects.

**Example 1: Pushing a wall.** Your hand pushes the wall forward. The wall pushes your hand backward. These forces do not cancel on one single object. They act on different objects.

**Example 2: Swimming.** A swimmer pushes water backward. The water pushes the swimmer forward. This reaction helps produce movement.

### Application to fluid mechanics

Third-law interactions help explain:

- Forces between fluid and pipe walls.
- Forces between fluid and solid surfaces.
- Jet propulsion.
- Flow-induced forces on objects.

**Example: Flow inside a pipe.** The fluid exerts force on the pipe wall. The pipe wall exerts an opposite force on the fluid. These are an action-reaction pair.

### Important distinction

Pressure and viscous forces act on the fluid element's surfaces. Newton's third law helps ensure consistent force interactions across interfaces.

> Do not confuse this with force balance. Force balance sums forces acting on the same chosen object.

## 6. Newton's law of viscosity

This is not one of Newton's three laws of motion. It is a **constitutive law** for fluids. It describes how shear stress relates to velocity variation across layers.

### 6.1 Imagine two water layers

Imagine two neighboring fluid layers. The upper layer moves faster. The lower layer moves slower. Their relative motion creates shear deformation. Viscosity measures resistance to this deformation.

### 6.2 Shear stress

Shear stress is tangential force divided by the area.

$$\tau = \frac{\text{tangential force}}{\text{area}}$$

Its unit is pascal (Pa): $1\ \text{Pa} = 1\ \text{N/m}^2$

### 6.3 Newton's law of viscosity

For simple shear flow:

$$\tau = \mu\,\frac{du}{dy}$$

Here:

| Symbol | Meaning |
|---|---|
| $\tau$ | shear stress |
| $\mu$ | dynamic viscosity |
| $u$ | velocity in the $x$ direction |
| $y$ | coordinate perpendicular to the layers |
| $du/dy$ | velocity gradient across the layers |

The velocity gradient measures how quickly velocity changes with $y$.

### 6.4 Physical interpretation

- A larger velocity gradient gives a larger shear stress.
- A larger viscosity gives a larger shear stress.

For the same velocity gradient, honey has greater shear stress than water.

### 6.5 Units

- **Dynamic viscosity:** $\mu$ = Pa s. Equivalently: $\mu$ = kg/(m s)
- **Kinematic viscosity:** $\nu = \mu/\rho$. Its unit is $\nu$ = m²/s

### 6.6 Direction of viscous force

Viscous forces resist relative motion. If the upper layer moves right faster than the lower layer, the layers exert opposing tangential forces.

- The upper layer is slowed by the lower layer's viscous action.
- The lower layer is pulled forward by the upper layer's viscous action.

The forces are opposite. This is consistent with Newton's third law.

## 7. How Newton's laws lead to Navier–Stokes

The Navier–Stokes equations express Newton's second law for fluid motion. They combine:

- Fluid acceleration.
- Pressure forces.
- Viscous forces.
- Body forces.

For an incompressible Newtonian fluid with constant viscosity:

$$\rho\,\frac{D\mathbf{u}}{Dt} = -\nabla p + \mu\,\nabla^2\mathbf{u} + \rho\,\mathbf{g}$$

This is the vector form. Meaning of each term:

| Term | Meaning |
|---|---|
| $\rho$ | fluid density |
| $D\mathbf{u}/Dt$ | material acceleration |
| $-\nabla p$ | pressure force per unit volume |
| $\mu\,\nabla^2\mathbf{u}$ | viscous force per unit volume, under these assumptions |
| $\rho\,\mathbf{g}$ | gravitational force per unit volume |

### 7.1 Material acceleration

A fluid element can accelerate for two different reasons.

- **Local acceleration:** $\partial\mathbf{u}/\partial t$. Velocity changes with time at a fixed location.
- **Convective acceleration:** $(\mathbf{u}\cdot\nabla)\mathbf{u}$. Velocity changes from place to place. A moving fluid element experiences this spatial variation as it travels.

Total material acceleration:

$$\frac{D\mathbf{u}}{Dt} = \frac{\partial\mathbf{u}}{\partial t} + (\mathbf{u}\cdot\nabla)\mathbf{u}$$

This is the acceleration used in Newton's second law for fluids.

### 7.2 Why density appears

Newton's law uses mass times acceleration. For a fluid, mass per volume is density. Therefore, acceleration multiplied by density gives force per unit volume: $\rho \times \text{acceleration}$. This is why density appears in the Navier–Stokes equation.

## 8. Steady flow and Newton's first law

Steady flow means:

$$\frac{\partial\mathbf{u}}{\partial t} = 0$$

At a fixed location, velocity does not change with time. But velocity may vary spatially. Therefore, convective acceleration may remain.

**Example:** Water flows through a narrowing pipe. The flow can be steady. Velocity increases as the pipe narrows. A moving fluid element changes speed. It therefore has acceleration.

> So: steady flow does not necessarily mean zero acceleration. This is an important distinction when applying Newton's second law.

## 9. Gravity and Newton's law of gravitation

Newton's law of universal gravitation describes attraction between masses. For two point masses:

$$F = \frac{G\,m_1m_2}{r^2}$$

$G$ is the gravitational constant. Near Earth's surface, we usually use:

$$\text{weight} = mg$$

Here, $g$ is approximately 9.81 m/s².

In fluid mechanics, gravity is a body force. For a fluid volume:

$$\text{gravity force} = \rho \times \text{volume} \times g$$

Gravity matters in:

- Hydrostatic pressure.
- Flow down slopes.
- Free-surface flows.
- Buoyancy.
- Density-driven motion.

Hydrostatic pressure variation:

$$\frac{dp}{dz} = -\rho g$$

This assumes $z$ points upward and the fluid is at rest.

## 10. Which laws should you master?

For your Navier–Stokes project:

**Essential:**

1. Newton's first law.
2. Newton's second law.
3. Newton's third law.
4. Newton's law of viscosity.
5. Gravity as a body force.

**Highest priority:** Newton's second law. It provides the momentum balance. Newton's law of viscosity is also essential for Newtonian fluids.

**Useful supporting concepts:**

- Position, displacement, velocity.
- Acceleration and momentum.
- Mass and density.
- Pressure and shear stress.
- Body and surface forces.
- Velocity fields and fluid elements.

**For later textile or material-flow projects:** The same mechanics can describe forces in deforming materials and fluids. However, textile fibers and fabrics may require more complex material models. They are not always Newtonian fluids.

## 11. Common confusions

| Confusion | Correction |
|---|---|
| 1. Zero net force means zero velocity. | Zero net force means zero acceleration. Velocity can remain constant. |
| 2. Steady flow means no acceleration. | Steady flow removes local acceleration. Convective acceleration may remain. |
| 3. Newton's third-law forces cancel. | They act on different objects. They do not cancel in one object's force balance. |
| 4. Viscosity is the same as shear stress. | Viscosity is a material property. Shear stress is force per area. |
| 5. Newton's law of viscosity is Newton's second law. | They are separate physical laws. One relates stress to deformation rate. The other relates force to momentum change. |

## 12. Quick summary

- **Newton's first law:** No net force means no acceleration.
- **Newton's second law:** Net force changes momentum. For constant mass: $F = ma$
- **Newton's third law:** Interactions produce equal opposite forces.
- **Newton's law of gravitation:** Masses attract each other. Near Earth: weight $= mg$
- **Newton's law of viscosity:** $\tau = \mu\,du/dy$
- **Navier–Stokes:** Newton's second law applied to fluids. Pressure, viscosity, and gravity contribute to fluid motion.

## 13. Check your understanding

**Question 1:** A water element moves at constant velocity. What is its acceleration?

> **Answer:** Zero, if its velocity is constant in both magnitude and direction.

**Question 2:** Can steady flow have acceleration?

> **Answer:** Yes. Spatial velocity variation can produce convective acceleration.

**Question 3:** What causes viscous shear stress?

> **Answer:** A velocity gradient between neighboring layers.

**Question 4:** Which Newton law forms the basis of the Navier–Stokes momentum equation?

> **Answer:** Newton's second law.

**Question 5:** Do action-reaction forces act on the same fluid element?

> **Answer:** Not as a third-law pair. They act on interacting bodies.

**Question 6:** What is the difference between dynamic and kinematic viscosity?

> **Answer:** Dynamic viscosity is $\mu$. Kinematic viscosity is $\mu$ divided by density.

**Question 7:** Why does density multiply acceleration?

> **Answer:** It converts acceleration into force per unit volume.

## Suggested learning order

1. Review velocity and acceleration.
2. Understand force and momentum.
3. Study Newton's three motion laws.
4. Learn pressure and shear stress.
5. Study Newton's law of viscosity.
6. Apply forces to a fluid element.
7. Derive the momentum equation.
8. Continue with Navier–Stokes.

*End of notes*

## Topics

[[Gradient]] · [[Laplacian]]
