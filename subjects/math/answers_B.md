# Model Answers: Set B (Complex Analysis) + Set D Q2, Q3

Write these steps in the exam for full marks. Every number here was checked with sympy.

---

## B1

**Q.** State the Cauchy–Riemann equations and derive them.

### Statement
Let $f(z) = u(x,y) + i\,v(x,y)$, where $u$ and $v$ are real-valued functions of the real variables $x$ and $y$. The Cauchy–Riemann (C-R) equations are:

$$\dfrac{\partial u}{\partial x} = \dfrac{\partial v}{\partial y} \qquad \text{and} \qquad \dfrac{\partial u}{\partial y} = -\dfrac{\partial v}{\partial x}$$

In short form: $u_x = v_y$ and $u_y = -v_x$.

If these hold and the partial derivatives $u_x, u_y, v_x, v_y$ are **continuous**, then $f(z)$ is differentiable (analytic) at that point.

### Derivation
1. Let $f$ be differentiable at $z_0 = x_0 + iy_0$. By definition:

$$f'(z_0) = \lim_{\Delta z \to 0} \dfrac{f(z_0 + \Delta z) - f(z_0)}{\Delta z}, \qquad \Delta z = \Delta x + i\,\Delta y$$

2. This limit must be the **same along every path** to $z_0$. We take two paths.

3. **Along the real axis:** put $\Delta y = 0$, so $\Delta z = \Delta x$.

$$f'(z_0) = \lim_{\Delta x \to 0} \left[ \dfrac{u(x_0+\Delta x, y_0) - u(x_0,y_0)}{\Delta x} + i\,\dfrac{v(x_0+\Delta x, y_0) - v(x_0,y_0)}{\Delta x} \right]$$

$$f'(z_0) = \dfrac{\partial u}{\partial x} + i\,\dfrac{\partial v}{\partial x} \quad \cdots (1)$$

4. **Along the imaginary axis:** put $\Delta x = 0$, so $\Delta z = i\,\Delta y$.

$$f'(z_0) = \lim_{\Delta y \to 0} \left[ \dfrac{u(x_0, y_0+\Delta y) - u(x_0,y_0)}{i\,\Delta y} + i\,\dfrac{v(x_0, y_0+\Delta y) - v(x_0,y_0)}{i\,\Delta y} \right]$$

Use $\dfrac{1}{i} = -i$:

$$f'(z_0) = -i\,\dfrac{\partial u}{\partial y} + \dfrac{\partial v}{\partial y} \quad \cdots (2)$$

5. Since $f'(z_0)$ exists, $(1) = (2)$:

$$\dfrac{\partial u}{\partial x} + i\,\dfrac{\partial v}{\partial x} = \dfrac{\partial v}{\partial y} - i\,\dfrac{\partial u}{\partial y}$$

6. Equate real parts and imaginary parts:

$$\dfrac{\partial u}{\partial x} = \dfrac{\partial v}{\partial y}, \qquad \dfrac{\partial v}{\partial x} = -\dfrac{\partial u}{\partial y}$$

These are the C-R equations. ✓

⚠️ C-R is a **necessary** condition. It becomes **sufficient** only when $u_x, u_y, v_x, v_y$ are also continuous.

💡 Polar form: $\dfrac{\partial u}{\partial r} = \dfrac{1}{r}\dfrac{\partial v}{\partial \theta}$ and $\dfrac{\partial v}{\partial r} = -\dfrac{1}{r}\dfrac{\partial u}{\partial \theta}$.

**Answer:** $u_x = v_y$ and $u_y = -v_x$, got by equating $f'(z_0)$ along the real axis and the imaginary axis.

---

## B2

**Q.** Show that $f(z) = z^2 + \bar{z}$ is nowhere analytic.

**Method:** separate $u$ and $v$, find the four partials, test C-R.

1. Put $z = x + iy$, $\bar{z} = x - iy$:

$$f(z) = (x+iy)^2 + (x - iy) = (x^2 - y^2 + x) + i\,(2xy - y)$$

2. So:

$$u = x^2 - y^2 + x, \qquad v = 2xy - y$$

3. Partial derivatives:
- $u_x = 2x + 1$
- $u_y = -2y$
- $v_x = 2y$
- $v_y = 2x - 1$

4. First C-R equation $u_x = v_y$:

$$2x + 1 = 2x - 1 \;\Rightarrow\; 1 = -1$$

This is **impossible** for every $(x, y)$.

5. (The second equation $u_y = -v_x$ gives $-2y = -2y$, which holds, but both must hold.)

6. C-R fails at every point, so $f$ is not differentiable anywhere.

**Answer:** $u_x \ne v_y$ at every point, so $f(z) = z^2 + \bar{z}$ is **nowhere analytic**.

---

## B3

**Q.** Prove that $f(z) = x^2 + y^2$ is nowhere analytic.

1. Separate real and imaginary parts:

$$u = x^2 + y^2, \qquad v = 0$$

2. Partial derivatives:
- $u_x = 2x$
- $u_y = 2y$
- $v_x = 0$
- $v_y = 0$

3. C-R equations:

$$u_x = v_y \;\Rightarrow\; 2x = 0 \;\Rightarrow\; x = 0$$

$$u_y = -v_x \;\Rightarrow\; 2y = 0 \;\Rightarrow\; y = 0$$

4. Both hold **only at the single point** $(0, 0)$, i.e. $z = 0$.

5. Analytic at a point needs differentiability in a **neighbourhood** (an open region) of that point. No disc around $z = 0$ has C-R holding everywhere.

**Answer:** C-R holds only at $z = 0$, a point and not a region $\Rightarrow$ $f(z) = x^2 + y^2$ is **nowhere analytic**.

---

## B4

**Q.** Verify the C-R equations in polar form for $f(z) = r^2(\cos 2\theta + i \sin 2\theta)$.

**Polar C-R:**

$$\dfrac{\partial u}{\partial r} = \dfrac{1}{r}\dfrac{\partial v}{\partial \theta}, \qquad \dfrac{\partial v}{\partial r} = -\dfrac{1}{r}\dfrac{\partial u}{\partial \theta}$$

1. Separate:

$$u = r^2 \cos 2\theta, \qquad v = r^2 \sin 2\theta$$

2. Partial derivatives:
- $u_r = 2r\cos 2\theta$
- $u_\theta = -2r^2 \sin 2\theta$
- $v_r = 2r \sin 2\theta$
- $v_\theta = 2r^2 \cos 2\theta$

3. First equation:

$$\dfrac{1}{r}\,v_\theta = \dfrac{1}{r}\cdot 2r^2\cos 2\theta = 2r\cos 2\theta = u_r \;\checkmark$$

4. Second equation:

$$-\dfrac{1}{r}\,u_\theta = -\dfrac{1}{r}\cdot(-2r^2\sin 2\theta) = 2r\sin 2\theta = v_r \;\checkmark$$

5. Both hold for all $r$ and $\theta$, and all partials are continuous, so $f$ is analytic.

✓ Check in $x, y$: $f = r^2 e^{2i\theta} = z^2 = (x^2 - y^2) + i(2xy)$. Then $u_x = 2x = v_y$ and $u_y = -2y = -v_x$.

**Answer:** $u_r = \frac{1}{r}v_\theta = 2r\cos 2\theta$ and $v_r = -\frac{1}{r}u_\theta = 2r\sin 2\theta$, so polar C-R is satisfied ($f = z^2$, analytic).

---

## B5

**Q.** Given $\dfrac{\partial u}{\partial x} = 2x - y$ and $\dfrac{\partial v}{\partial x} = x + 2y$, find the analytic function $f(z) = u + iv$. ⭐ (marked "must")

### Method 1: Milne–Thomson
1. For analytic $f$:

$$f'(z) = \dfrac{\partial u}{\partial x} + i\,\dfrac{\partial v}{\partial x} = (2x - y) + i\,(x + 2y)$$

2. Put $x = z$, $y = 0$:

$$f'(z) = 2z + iz = (2 + i)\,z$$

3. Integrate with respect to $z$:

$$f(z) = (2+i)\,\dfrac{z^2}{2} + C = \left(1 + \dfrac{i}{2}\right) z^2 + C$$

### Method 2: check by integrating
1. By C-R, $v_y = u_x = 2x - y$. Integrate with respect to $y$:

$$v = 2xy - \dfrac{y^2}{2} + c(x)$$

2. Differentiate with respect to $x$ and use the given $v_x$:

$$v_x = 2y + c'(x) = x + 2y \;\Rightarrow\; c'(x) = x \;\Rightarrow\; c(x) = \dfrac{x^2}{2}$$

$$v = 2xy + \dfrac{x^2 - y^2}{2}$$

3. By C-R, $u_y = -v_x = -x - 2y$. Integrate with respect to $y$:

$$u = -xy - y^2 + d(x)$$

4. Use the given $u_x$:

$$u_x = -y + d'(x) = 2x - y \;\Rightarrow\; d(x) = x^2$$

$$u = x^2 - y^2 - xy$$

5. Compare with Method 1. Expand $\left(1 + \frac{i}{2}\right)(x^2 - y^2 + 2ixy)$:

$$\left(1 + \dfrac{i}{2}\right)z^2 = (x^2 - y^2 - xy) + i\left(2xy + \dfrac{x^2 - y^2}{2}\right)$$

Real part $= u$ ✓, imaginary part $= v$ ✓.

**Answer:** $f(z) = \left(1 + \dfrac{i}{2}\right) z^2 + C = \dfrac{(2+i)}{2}\,z^2 + C$

---

## B6

**Q.** Show that $u = x^3 - 3xy^2$ is harmonic. Find its harmonic conjugate $v$ and the analytic function $f(z)$.

### Step 1: harmonic check
1. $u_x = 3x^2 - 3y^2$, so $u_{xx} = 6x$.
2. $u_y = -6xy$, so $u_{yy} = -6x$.
3. Laplace's equation:

$$u_{xx} + u_{yy} = 6x - 6x = 0$$

So $u$ is **harmonic** ✓.

### Step 2: find $v$
4. By C-R, $v_y = u_x = 3x^2 - 3y^2$. Integrate with respect to $y$:

$$v = 3x^2 y - y^3 + c(x)$$

5. Differentiate with respect to $x$:

$$v_x = 6xy + c'(x)$$

6. By C-R, $v_x = -u_y = 6xy$. So:

$$6xy + c'(x) = 6xy \;\Rightarrow\; c'(x) = 0 \;\Rightarrow\; c(x) = \text{constant}$$

7. Take the constant as 0:

$$v = 3x^2 y - y^3$$

### Step 3: find $f(z)$
8. Write $f = u + iv$:

$$f = (x^3 - 3xy^2) + i\,(3x^2 y - y^3)$$

9. Recognise the binomial expansion:

$$(x + iy)^3 = x^3 + 3x^2(iy) + 3x(iy)^2 + (iy)^3 = (x^3 - 3xy^2) + i\,(3x^2y - y^3)$$

So $f(z) = z^3$.

✓ Milne–Thomson check: $f'(z) = u_x - i\,u_y = 3x^2 - 3y^2 + 6ixy$. Put $x = z, y = 0$: $f'(z) = 3z^2$, so $f = z^3$.

**Answer:** $u$ is harmonic, $v = 3x^2 y - y^3$, and $f(z) = z^3 + C$.

---

## B7

**Q.** Define holomorphic function and singularity. Classify the singularities of $\dfrac{\sin z}{z}$, $\dfrac{1}{(z-5)^3}$ and $\sin\dfrac{1}{z-a}$.

### Definitions (class-note wording)
- **Holomorphic function:** Holomorphic functions, also known as analytic functions, are functions that are differentiable at every point of an open subset of the complex plane. $f(z)$ is holomorphic in a region if it has a complex derivative $f'(z)$ at every point in that region.
- **Singularity:** a point where a function $f(z)$ stops being holomorphic (analytic).
- **Types:**
  1. *Removable:* $f$ can be redefined at the point to make it holomorphic (Laurent series has no negative powers).
  2. *Pole of order $n$:* $\lim_{z \to c} (z-c)^n f(z)$ is finite and non-zero (finitely many negative powers, highest $\frac{1}{(z-c)^n}$).
  3. *Essential:* the Laurent series has infinitely many negative powers.

### (i) $\dfrac{\sin z}{z}$ at $z = 0$
1. Expand $\sin z$:

$$\dfrac{\sin z}{z} = \dfrac{1}{z}\left(z - \dfrac{z^3}{3!} + \dfrac{z^5}{5!} - \cdots\right) = 1 - \dfrac{z^2}{3!} + \dfrac{z^4}{5!} - \cdots$$

2. No negative powers. The limit as $z \to 0$ is 1 (finite).
3. Define $f(0) = 1$ and $f$ becomes holomorphic.

So $z = 0$ is a **removable singularity**.

### (ii) $\dfrac{1}{(z-5)^3}$ at $z = 5$
1. Test with $n = 3$:

$$\lim_{z \to 5} (z-5)^3 \cdot \dfrac{1}{(z-5)^3} = 1 \ne 0$$

2. The limit is finite and non-zero.

So $z = 5$ is a **pole of order 3**.

### (iii) $\sin\dfrac{1}{z-a}$ at $z = a$
1. Put $w = \frac{1}{z-a}$ in $\sin w = w - \frac{w^3}{3!} + \frac{w^5}{5!} - \cdots$:

$$\sin\dfrac{1}{z-a} = \dfrac{1}{z-a} - \dfrac{1}{3!\,(z-a)^3} + \dfrac{1}{5!\,(z-a)^5} - \cdots$$

2. There are **infinitely many** negative powers of $(z - a)$.

So $z = a$ is an **essential singularity**.

**Answer:** $\dfrac{\sin z}{z}$: removable at $z = 0$; $\dfrac{1}{(z-5)^3}$: pole of order 3 at $z = 5$; $\sin\dfrac{1}{z-a}$: essential singularity at $z = a$.

---

## B8

**Q.** Define the order of a zero. Show that $z \sin(z^2)$ has a zero of order 3 at $z = 0$.

### Definition
- A **zero** of an analytic function $f(z)$ is a value $z = z_0$ where $f(z_0) = 0$.
- $f$ has a zero of **order $k$** at $z = a$ if

$$f(a) = f'(a) = \cdots = f^{(k-1)}(a) = 0 \quad \text{but} \quad f^{(k)}(a) \ne 0$$

- A zero of order 1 is a **simple zero**.

### Method 1: derivatives
Let $f(z) = z\sin(z^2)$.

1. $f(0) = 0 \cdot \sin 0 = 0$
2. First derivative (product rule):

$$f'(z) = \sin(z^2) + 2z^2\cos(z^2) \;\Rightarrow\; f'(0) = 0$$

3. Second derivative:

$$f''(z) = 6z\cos(z^2) - 4z^3\sin(z^2) \;\Rightarrow\; f''(0) = 0$$

4. Third derivative:

$$f'''(z) = 6\cos(z^2) - 24z^2\sin(z^2) - 8z^4\cos(z^2) \;\Rightarrow\; f'''(0) = 6 \ne 0$$

5. First three values ($f, f', f''$) are 0 and $f'''(0) \ne 0$, so $k = 3$.

### Method 2: series (shortcut)
1. $\sin w = w - \frac{w^3}{3!} + \frac{w^5}{5!} - \cdots$ with $w = z^2$:

$$z\sin(z^2) = z\left(z^2 - \dfrac{z^6}{3!} + \dfrac{z^{10}}{5!} - \cdots\right) = z^3 - \dfrac{z^7}{3!} + \dfrac{z^{11}}{5!} - \cdots$$

2. The lowest power is $z^3$, so the zero has order 3. ✓

**Answer:** $f(0) = f'(0) = f''(0) = 0$ and $f'''(0) = 6 \ne 0$, so $z\sin(z^2)$ has a **zero of order 3** at $z = 0$.

---

## B9

**Q.** State Taylor's theorem for complex functions. Write the Taylor series of $e^z$ about $z = 0$.

### Taylor's theorem
Suppose $f$ is analytic throughout a disc $\lvert z - z_0 \rvert < R$. Then for every $z$ in the disc:

$$f(z) = \sum_{n=0}^{\infty} a_n (z - z_0)^n, \qquad a_n = \dfrac{f^{(n)}(z_0)}{n!}, \quad n = 0, 1, 2, \ldots$$

The series converges to $f(z)$ inside the open disc. Written out:

$$f(z) = f(z_0) + f'(z_0)(z - z_0) + \dfrac{f''(z_0)}{2!}(z - z_0)^2 + \cdots$$

Radius of convergence: $R = \lim_{n \to \infty} \left\lvert \dfrac{a_n}{a_{n+1}} \right\rvert$.

### Series of $e^z$ about $z = 0$
1. $f(z) = e^z$, so $f^{(n)}(z) = e^z$ for every $n$.
2. At $z_0 = 0$: $f^{(n)}(0) = 1$, so $a_n = \dfrac{1}{n!}$.
3. Therefore:

$$e^z = \sum_{n=0}^{\infty} \dfrac{z^n}{n!} = 1 + z + \dfrac{z^2}{2!} + \dfrac{z^3}{3!} + \cdots$$

4. Radius: $R = \lim \left\lvert \dfrac{1/n!}{1/(n+1)!} \right\rvert = \lim (n+1) = \infty$, valid for all $z$.

**Answer:** $e^z = \displaystyle\sum_{n=0}^{\infty} \frac{z^n}{n!} = 1 + z + \frac{z^2}{2!} + \cdots$, valid for all $z$ ($R = \infty$).

---

## B10

**Q.** Define residue. State the residue theorem.

### Residue (class-note wording)
A residue is a complex number proportional to the contour integral of a meromorphic function around an isolated singularity. Near an isolated singularity $z_0$, write the Laurent series:

$$f(z) = \sum_{n=-\infty}^{\infty} a_n (z - z_0)^n$$

The **coefficient $a_{-1}$ of the $\dfrac{1}{z - z_0}$ term is the residue**, written $\text{Res}(f, z_0)$.

**Formulas:**
- Simple pole: $\text{Res}(f, z_0) = \lim_{z \to z_0} (z - z_0) f(z)$
- Simple pole, $f = \frac{p}{q}$: $\text{Res}(f, z_0) = \dfrac{p(z_0)}{q'(z_0)}$
- Pole of order $n$:

$$\text{Res}(f, z_0) = \dfrac{1}{(n-1)!} \lim_{z \to z_0} \dfrac{d^{\,n-1}}{dz^{\,n-1}}\left[(z - z_0)^n f(z)\right]$$

### Residue theorem
Let $C$ be a simple closed curve (anticlockwise). Let $f$ be analytic inside and on $C$ except at finitely many isolated singularities $z_1, z_2, \ldots, z_n$ **inside** $C$. Then:

$$\oint_C f(z)\,dz = 2\pi i \sum_{k=1}^{n} \text{Res}(f, z_k)$$

⚠️ Only singularities **inside** $C$ count.

**Answer:** Residue = coefficient of $\dfrac{1}{z - z_0}$ in the Laurent series; $\oint_C f(z)\,dz = 2\pi i \sum \text{Res}(f, z_k)$ over singularities inside $C$.

---

## B11

**Q.** Evaluate over $C: \lvert z \rvert = 2$: (a) $\oint_C \dfrac{dz}{z^2 + 1}$ (b) $\oint_C \dfrac{e^z}{z^2 - 3z}\,dz$ (c) $\oint_C \dfrac{5z - 2}{z(z - 1)}\,dz$

**Method:** singularities → keep those inside → residue of each → $2\pi i \sum$.

### (a) $\dfrac{1}{z^2 + 1}$
1. Singularities: $z^2 + 1 = 0 \Rightarrow z = i, -i$ (simple poles).
2. Inside? $\lvert i \rvert = 1 < 2$ and $\lvert -i \rvert = 1 < 2$. **Both inside.**
3. Residues, $p = 1$, $q = z^2 + 1$, $q' = 2z$:

$$\text{Res}(i) = \dfrac{1}{2i}, \qquad \text{Res}(-i) = \dfrac{1}{-2i} = -\dfrac{1}{2i}$$

4. Integral:

$$\oint_C \dfrac{dz}{z^2+1} = 2\pi i\left(\dfrac{1}{2i} - \dfrac{1}{2i}\right) = 0$$

### (b) $\dfrac{e^z}{z^2 - 3z} = \dfrac{e^z}{z(z-3)}$
1. Singularities: $z = 0$ and $z = 3$ (simple poles).
2. Inside? $\lvert 0 \rvert < 2$ yes. $\lvert 3 \rvert = 3 > 2$ **no, outside**.
3. Residue at $z = 0$, $p = e^z$, $q = z^2 - 3z$, $q' = 2z - 3$:

$$\text{Res}(0) = \dfrac{e^0}{2(0) - 3} = -\dfrac{1}{3}$$

4. Integral:

$$\oint_C \dfrac{e^z}{z^2 - 3z}\,dz = 2\pi i\left(-\dfrac{1}{3}\right) = -\dfrac{2\pi i}{3}$$

### (c) $\dfrac{5z - 2}{z(z - 1)}$
1. Singularities: $z = 0$ and $z = 1$ (simple poles).
2. Inside? $\lvert 0 \rvert < 2$ and $\lvert 1 \rvert < 2$. **Both inside.**
3. Residues by the limit formula:

$$\text{Res}(0) = \lim_{z \to 0} z \cdot \dfrac{5z - 2}{z(z-1)} = \dfrac{-2}{-1} = 2$$

$$\text{Res}(1) = \lim_{z \to 1} (z-1) \cdot \dfrac{5z - 2}{z(z-1)} = \dfrac{3}{1} = 3$$

4. Integral:

$$\oint_C \dfrac{5z-2}{z(z-1)}\,dz = 2\pi i\,(2 + 3) = 10\pi i$$

**Answer:** (a) $0$ (b) $-\dfrac{2\pi i}{3}$ (c) $10\pi i$

---

## B12

**Q.** Evaluate $\oint_{\lvert z \rvert=2} \dfrac{\sin(\pi z)}{(z - 1)^3 (z - 3)}\,dz$.

1. **Singularities:** $z = 1$ (pole of order 3) and $z = 3$ (simple pole).
2. **Inside?** $\lvert 1 \rvert = 1 < 2$ inside. $\lvert 3 \rvert = 3 > 2$ outside. Only $z = 1$ counts.
3. **Residue at $z = 1$** (order $n = 3$):

$$\text{Res}(1) = \dfrac{1}{2!}\lim_{z \to 1}\dfrac{d^2}{dz^2}\left[(z-1)^3 f(z)\right] = \dfrac{1}{2}\,g''(1), \qquad g(z) = \dfrac{\sin(\pi z)}{z - 3}$$

4. Write $g = s \cdot h$ with $s = \sin(\pi z)$, $h = \dfrac{1}{z-3}$. Then $g'' = s''h + 2s'h' + sh''$.

5. Values at $z = 1$:
- $s(1) = \sin\pi = 0$
- $s'(1) = \pi\cos\pi = -\pi$
- $s''(1) = -\pi^2\sin\pi = 0$
- $h'(z) = -\dfrac{1}{(z-3)^2} \Rightarrow h'(1) = -\dfrac{1}{4}$
- $h''(z) = \dfrac{2}{(z-3)^3} \Rightarrow h''(1) = \dfrac{2}{-8} = -\dfrac{1}{4}$

6. So:

$$g''(1) = 0 + 2(-\pi)\left(-\dfrac{1}{4}\right) + 0 = \dfrac{\pi}{2}$$

$$\text{Res}(1) = \dfrac{1}{2}\cdot\dfrac{\pi}{2} = \dfrac{\pi}{4}$$

7. **Residue theorem:**

$$\oint_{\lvert z \rvert = 2} \dfrac{\sin(\pi z)}{(z-1)^3(z-3)}\,dz = 2\pi i \cdot \dfrac{\pi}{4} = \dfrac{i\pi^2}{2}$$

⚠️ The class note's final answer $\frac{\pi^2(\pi+1)i}{4}$ is wrong (slip in the second derivative). The correct residue is $\frac{\pi}{4}$ (sympy confirms).

**Answer:** $\dfrac{i\pi^2}{2}$

---

## D2

**Q.** a) Show that $u = x^2 - y^2 + 2x$ is harmonic. Find its harmonic conjugate $v$ and the analytic function $f(z) = u + iv$.
b) Find and classify the singularities of $f(z) = \dfrac{z + 1}{z^2 (z - 2)}$.

### (a)
1. Partials of $u$:
- $u_x = 2x + 2$, $u_{xx} = 2$
- $u_y = -2y$, $u_{yy} = -2$

2. Laplace:

$$u_{xx} + u_{yy} = 2 - 2 = 0$$

So $u$ is **harmonic** ✓.

3. By C-R, $v_y = u_x = 2x + 2$. Integrate with respect to $y$:

$$v = 2xy + 2y + c(x)$$

4. Differentiate with respect to $x$:

$$v_x = 2y + c'(x)$$

5. By C-R, $v_x = -u_y = 2y$. So $c'(x) = 0$ and $c(x) = $ constant (take 0):

$$v = 2xy + 2y$$

6. Write $f = u + iv$ and group into $z$:

$$f = (x^2 - y^2 + 2xy\,i) + 2(x + iy) = (x+iy)^2 + 2(x+iy) = z^2 + 2z$$

✓ Milne–Thomson: $f'(z) = u_x - i\,u_y = (2x + 2) + 2iy$. Put $x = z, y = 0$: $f' = 2z + 2$, so $f = z^2 + 2z$.

### (b)
1. Singularities: denominator $z^2(z - 2) = 0 \Rightarrow z = 0, \; z = 2$.
2. **At $z = 0$:** numerator $z + 1 = 1 \ne 0$ there. Test $n = 2$:

$$\lim_{z \to 0} z^2 \cdot \dfrac{z+1}{z^2(z-2)} = \dfrac{1}{-2} = -\dfrac{1}{2} \ne 0$$

Finite and non-zero, so **pole of order 2**.

3. **At $z = 2$:** test $n = 1$:

$$\lim_{z \to 2} (z-2)\cdot\dfrac{z+1}{z^2(z-2)} = \dfrac{3}{4} \ne 0$$

So **simple pole**.

💡 $z = -1$ makes the numerator 0. That is a zero of $f$, not a singularity.

**Answer:** (a) $u$ is harmonic, $v = 2xy + 2y$, $f(z) = z^2 + 2z + C$. (b) $z = 0$: pole of order 2; $z = 2$: simple pole.

---

## D3

**Q.** a) Evaluate $\oint_{\lvert z \rvert=1} \dfrac{z + 1}{z^2 (z - 2)}\,dz$. b) Find the residue of $\dfrac{e^z}{(z - 1)^2}$ at $z = 1$.

### (a)
1. **Singularities:** $z = 0$ (pole of order 2) and $z = 2$ (simple pole). (See D2(b).)
2. **Inside $\lvert z \rvert = 1$?** $\lvert 0 \rvert < 1$ inside. $\lvert 2 \rvert = 2 > 1$ **outside**. Only $z = 0$ counts.
3. **Residue at $z = 0$** (order $n = 2$):

$$\text{Res}(0) = \dfrac{1}{1!}\lim_{z \to 0}\dfrac{d}{dz}\left[z^2 \cdot \dfrac{z+1}{z^2(z-2)}\right] = \lim_{z \to 0}\dfrac{d}{dz}\left[\dfrac{z+1}{z-2}\right]$$

4. Quotient rule:

$$\dfrac{d}{dz}\left[\dfrac{z+1}{z-2}\right] = \dfrac{(z-2) - (z+1)}{(z-2)^2} = \dfrac{-3}{(z-2)^2}$$

5. At $z = 0$:

$$\text{Res}(0) = \dfrac{-3}{(-2)^2} = -\dfrac{3}{4}$$

6. **Residue theorem:**

$$\oint_{\lvert z \rvert = 1} \dfrac{z+1}{z^2(z-2)}\,dz = 2\pi i\left(-\dfrac{3}{4}\right) = -\dfrac{3\pi i}{2}$$

⚠️ Do not add $\text{Res}(2) = \frac{3}{4}$: $z = 2$ is outside $\lvert z \rvert = 1$.

### (b)
1. $z = 1$ is a pole of order 2 ($e^1 \ne 0$).
2. Formula with $n = 2$:

$$\text{Res}(1) = \dfrac{1}{1!}\lim_{z \to 1}\dfrac{d}{dz}\left[(z-1)^2\cdot\dfrac{e^z}{(z-1)^2}\right] = \lim_{z \to 1}\dfrac{d}{dz}\,e^z = e^1$$

✓ Series check: $e^z = e \cdot e^{z-1} = e\left(1 + (z-1) + \cdots\right)$, so $\dfrac{e^z}{(z-1)^2} = \dfrac{e}{(z-1)^2} + \dfrac{e}{z-1} + \cdots$. The coefficient of $\frac{1}{z-1}$ is $e$.

**Answer:** (a) Only $z = 0$ is inside, $\text{Res}(0) = -\dfrac{3}{4}$, integral $= -\dfrac{3\pi i}{2}$. (b) $\text{Res} = e$.
