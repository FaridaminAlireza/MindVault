---
type: concept
level: 2-core
subject: Calculus
source: mathematical_concepts/calc_hyperbolic_functions.ipynb
tags: [math/calculus, level/2-core]
---
# Hyperbolic functions

Map: [[Calculus (map)]] · Source: `mathematical_concepts/calc_hyperbolic_functions.ipynb`

![[hyperbolic.png|560]]
*Figure: The hyperbolic functions: cosh is even with minimum 1, sinh is odd, both approach eˣ/2 for large x, and tanh rises from −1 to 1.*


Hyperbolic functions are counterparts to trigonometric functions, but instead of being derived from circles, they are based on hyperbolas. These functions play a significant role in mathematics, physics, and engineering.

The hyperbolic sine ($y = \sinh(x)$) and hyperbolic cosine ($y = \cosh(x)$) share many properties with their trigonometric counterparts $y = \sin(x)$ and $y = \cos(x)$, respectively.

> In the fields of machine learning and artificial intelligence, the hyperbolic tangent function $\tanh(x)$ is commonly used as an activation function in neural networks due to its smooth and bounded output.

## Hyperbolic Functions

$$\cosh(x) = \frac{1}{2}\left(e^{x} + e^{-x}\right)$$

$$\sinh(x) = \frac{1}{2}\left(e^{x} - e^{-x}\right)$$

$$\cosh(x) + \sinh(x) = e^{x}$$

$$\cosh(x) - \sinh(x) = e^{-x}$$

$$\tanh(x) = \frac{\sinh(x)}{\cosh(x)} = \frac{e^{x} - e^{-x}}{e^x + e^{-x}}$$

$$\cosh^2x - \sinh^2x = 1$$

## cosh²x + sinh²x

$$
\begin{aligned}
\cosh^2x + \sinh^2x &= \left(\frac{e^x + e^{-x}}{2}\right)^2 + \left(\frac{e^x - e^{-x}}{2}\right)^2 \\
&= \left(\frac{e^{2x} + e^{-2x} + 2}{4}\right) + \left(\frac{e^{2x} + e^{-2x} - 2}{4}\right) \\
&= \left(\frac{2e^{2x} + 2e^{-2x}}{4}\right) \\
&= \frac{e^{2x} + e^{-2x}}{2} = \cosh 2x
\end{aligned}
$$

## Derivatives

**Derivative of $\sinh x$:** Let $y = \sinh x = \dfrac{e^x - e^{-x}}{2}$. Then

$$\frac{dy}{dx} = \frac{e^x + e^{-x}}{2} = \cosh x$$

**Derivative of $\cosh x$:** Let $y = \cosh x = \dfrac{e^x + e^{-x}}{2}$. Then

$$\frac{dy}{dx} = \frac{e^x - e^{-x}}{2} = \sinh x$$

**Derivative of $\sinh^{-1}x$:** Let $y = \sinh^{-1}x$. Then $x = \sinh y$ and

$$\frac{dy}{dx} = \frac{1}{\cosh y} = \frac{1}{\sqrt{1 + \sinh^2 y}} = \frac{1}{\sqrt{1 + x^2}}$$

### Derivative of sinh⁻¹ in Details

**1: Let $y = \sinh^{-1}(x)$.** By definition of inverse hyperbolic sine:

$$x = \sinh(y)$$

**2: Differentiate both sides with respect to $x$**

$$\frac{d}{dx}[x] = \frac{d}{dx}[\sinh(y)]$$

$$1 = \cosh(y)\,\frac{dy}{dx}$$

(using the chain rule: derivative of $\sinh(y)$ is $\cosh(y)\,dy/dx$)

$$\frac{dy}{dx} = \frac{1}{\cosh(y)}$$

So, $\dfrac{d}{dx}[\sinh^{-1}(x)] = \dfrac{1}{\cosh(y)}$

**3: Express $\cosh(y)$ in terms of $x$.** Use the hyperbolic identity:

$$\cosh^2(y) - \sinh^2(y) = 1$$

And substitute $\sinh(y) = x$:

$$\cosh(y) = \sqrt{1 + x^2}$$

(We take the positive root because $\cosh(y) > 0$ for all real $y$)

**4: Final derivative**

$$\frac{d}{dx}[\sinh^{-1}(x)] = \frac{1}{\sqrt{1 + x^2}}$$

## Code

```python
# !python3 --version
# !pip3 install matplotlib
import math
import numpy as np
import matplotlib.pyplot as plt

def display_plot(plt):
    plt.legend()
    plt.grid()
    plt.show()
    plt.close()

def cosh(x):
    return (np.power(np.e,x) + np.power(np.e,-x)) / 2 

def sinh(x):
    return (np.power(np.e,x) - np.power(np.e,-x)) / 2

def tanh(x):
    return sinh(x)/cosh(x)

np.e

n = [i * 0.001 for i in range(-2000,2000)]
assert {round( -sinh(x)**2 + cosh(x)**2 , 1) for x in n} == {1,}

xpoints = np.array(n)
e_pow_x = np.array([np.power(np.e,x)  for x in n])
e_pow_minus_x = np.array([np.power(np.e,-x)  for x in n])
cosh_x = np.array([cosh(x) for x in n])
sinh_x = np.array([sinh(x) for x in n])

plt.plot(xpoints, e_pow_x, linestyle = 'dotted',label='e^x')
plt.plot(xpoints, e_pow_minus_x, linestyle = 'dotted',label='e^-x')
plt.plot(xpoints, cosh_x,label='cosh')
plt.plot(xpoints, sinh_x, label= 'sinh')
display_plot(plt)

cosh_2x = np.array([cosh(x)**2+sinh(x)**2 for x in n])

plt.plot(xpoints, cosh_x,label='cosh')
plt.plot(xpoints, cosh_2x,label='cos2h')
display_plot(plt)

tanh_x = np.array([tanh(x) for x in n])

plt.plot(xpoints, tanh_x,label='tanh')
display_plot(plt)
```

## Topics

[[Derivative]]
