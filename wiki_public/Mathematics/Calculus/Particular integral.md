---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_particular_integral.py
tags: [math/calculus, level/2-core]
---
# Particular integral

Map: [[Calculus (map)]] · Source: `mathematical_concepts/calc_particular_integral.py`


*Particular integral: intuitive numerical example*

## 1. The equation

Consider a simple spring-mass system under a constant force:

$$\frac{d^2x}{dt^2} - 3\frac{dx}{dt} + 2x = 5$$

- $x(t)$ = position of the mass
- LHS = natural dynamics of the system
- RHS = constant external force 5

This is a second-order linear differential equation with constant coefficients.

---

## 2. Complementary function (free motion)

Solve the homogeneous equation first (ignore the RHS):

$$\frac{d^2x}{dt^2} - 3\frac{dx}{dt} + 2x = 0$$

**Characteristic equation:**

$$m^2 - 3m + 2 = 0 \;\Rightarrow\; m = 1, 2$$

**Complementary function:**

$$x_c(t) = C_1e^t + C_2e^{2t}$$

- This represents the **natural motion** (transients) of the system.
- Alone, it does **not** satisfy the actual equation with forcing.

Test by plugging $x_c$ into full equation (take $C_1=1$, $C_2=0$ for example):

$$x_c'' - 3x_c' + 2x_c = e^t - 3e^t + 2e^t = 0$$

Does NOT equal 5, so we need the particular integral.

---

## 3. Particular integral (forced response)

- RHS is constant 5, so try constant guess: $x_p = A$
- Substitute into LHS: $x_p'' - 3x_p' + 2x_p = 0 - 0 + 2A = 5$
- Solve: $2A = 5 \Rightarrow A = 2.5$

So particular integral:

$$x_p = 2.5$$

- Represents the **steady-state position** of the system due to the constant force.
- Does **not** add new arbitrary constants.

---

## 4. General solution

$$x(t) = x_c + x_p = C_1e^t + C_2e^{2t} + 2.5$$

- Complementary function ($C_1e^t + C_2e^{2t}$) → transient/free motion
- Particular integral (2.5) → steady-state/forced motion

---

## 5. Apply initial conditions

Suppose: $x(0) = 0$, $x'(0) = 0$

- $x(0) = C_1 + C_2 + 2.5 = 0 \Rightarrow C_1 + C_2 = -2.5$
- $x'(0) = C_1 + 2C_2 = 0 \Rightarrow C_1 = -5,\ C_2 = 2.5$

**Final solution:**

$$x(t) = -5e^t + 2.5e^{2t} + 2.5$$

---

## 6. Behavior as t → ∞

- In a **damped system**, roots would be negative (e.g., $m = -1, -2$), so complementary function decays:
  $$x_c = C_1e^{-t} + C_2e^{-2t} \to 0$$
- Particular integral remains constant: $x_p = 2.5$

Hence, as $t \to \infty$:

$$x(t) \to x_p = 2.5$$

The system eventually settles at the steady-state position determined by the constant force.

---

## 7. Intuition

| | |
|---|---|
| **Complementary function** | transient/free motion, depends on initial conditions, dies out over time. |
| **Particular integral** | forced/steady-state response, independent of initial conditions. |

Ignoring $x_p$ would give the wrong long-term solution; only the complementary function cannot account for constant forcing.

---

## 8. Summary

1. Solve homogeneous equation → get $x_c$ (transients)
2. Guess $x_p$ based on RHS → forced response
3. Add: $x = x_c + x_p$
4. Apply initial conditions for constants
5. Long-term behavior = particular integral

> This shows clearly why the **particular integral is essential** even though the number of independent constants equals the order of the equation.

## Topics

[[Integration]]
