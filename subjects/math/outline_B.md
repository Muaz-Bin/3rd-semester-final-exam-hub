# BLOCK 2 (Mon 14 Dec, 13:30–18:30): PART B — COMPLEX ANALYSIS (2 questions)

> This part comes from the full class notes, so the class problems below are very likely to appear in the exam. Learn the steps in order: each topic needs the one before it.

## 2.1 Complex Number Basics

### Key idea
- A complex number is $z = x + iy$, where $i^2 = -1$.
- Its conjugate is $\bar{z} = x - iy$.
- A complex function splits into two real functions: $f(z) = u(x,y) + i\,v(x,y)$. Here $u$ is the **real part** and $v$ is the **imaginary part**.

### Formula / Method
1. **Polar form:** $$z = r(\cos\theta + i\sin\theta) = re^{i\theta}$$
2. Link between the forms: $x = r\cos\theta$, $y = r\sin\theta$, $r^2 = x^2 + y^2$.
3. Useful identities (they turn polar answers into $x, y$): $$\cos 2\theta = \dfrac{x^2 - y^2}{r^2}, \qquad \sin 2\theta = \dfrac{2xy}{r^2}$$
4. To find $u$ and $v$: substitute $z = x + iy$, expand, and collect the terms without $i$ (that is $u$) and the terms with $i$ (that is $v$).

### Class problems
This is a prerequisite step. It is used in every problem below, for example $z^2 = (x + iy)^2 = (x^2 - y^2) + i(2xy)$, so $u = x^2 - y^2$ and $v = 2xy$.

📝 **Practice:** (1) Find $u$ and $v$ for $f(z) = z^3$. (2) Write $z = -1 + i$ in polar form. (3) Show that $z\bar{z} = x^2 + y^2 = r^2$.

## 2.2 Analytic (Holomorphic) Function

### Key idea
**Definition (class note):** Holomorphic functions, also known as **analytic functions**, are functions that are differentiable at every point of an open subset of the complex plane. A function $f(z)$ is holomorphic in a region if it has a complex derivative $f'(z)$ at every point in that region.

💡 "Analytic at a point" means differentiable in a whole neighbourhood of that point, not just at the point itself.

### Formula / Method
1. The complex derivative is $$f'(z_0) = \lim_{\Delta z \to 0} \dfrac{f(z_0 + \Delta z) - f(z_0)}{\Delta z}$$
2. The limit must be the **same from every direction** of $\Delta z$.
3. In practice, test analyticity with the Cauchy–Riemann equations (2.3).

### Class problems
The definition itself is the class question. Typical exam wording: "Define holomorphic function." Write the class-note definition above word for word.

📝 **Practice:** (1) Define a holomorphic function. (2) Explain why "differentiable at one point" is not enough for "analytic". (3) Is $f(z) = z^2$ holomorphic on the whole plane? Give a reason.

## 2.3 Cauchy–Riemann Equations

### Key idea
**Definition (class note):** if $f(z) = u(x,y) + iv(x,y)$, where $u$ and $v$ are real-valued functions of the real variables $x$ and $y$, the Cauchy–Riemann equations are:
$$\dfrac{\partial u}{\partial x} = \dfrac{\partial v}{\partial y} \qquad \text{and} \qquad \dfrac{\partial u}{\partial y} = -\dfrac{\partial v}{\partial x}$$
Short form: $u_x = v_y$ and $u_y = -v_x$. These relate the partial derivatives of $u$ and $v$. **If these conditions hold and the partial derivatives are continuous, $f(z)$ is complex-differentiable (analytic) at that point.**

### Formula / Method
**Derivation (class note, learn the outline):**
1. Start from $f'(z_0) = \lim_{\Delta z \to 0} \dfrac{f(z_0 + \Delta z) - f(z_0)}{\Delta z}$. The limit must be the same from every direction.
2. Along the real axis ($\Delta z = \Delta x$): $$f'(z_0) = \dfrac{\partial u}{\partial x} + i\,\dfrac{\partial v}{\partial x} \quad \text{(i)}$$
3. Along the imaginary axis ($\Delta z = i\Delta y$): $$f'(z_0) = -i\,\dfrac{\partial u}{\partial y} + \dfrac{\partial v}{\partial y} \quad \text{(ii)}$$
4. For differentiability, (i) = (ii). Equating the real parts gives $u_x = v_y$. Equating the imaginary parts gives $v_x = -u_y$, that is $u_y = -v_x$.

**Polar form of C-R:**
$$\dfrac{\partial u}{\partial r} = \dfrac{1}{r}\,\dfrac{\partial v}{\partial \theta} \qquad \text{and} \qquad \dfrac{\partial v}{\partial r} = -\dfrac{1}{r}\,\dfrac{\partial u}{\partial \theta}$$

**Method: verify C-R / test analyticity**
1. Write $f$ in terms of $x$ and $y$, then separate $u$ and $v$.
2. Find $u_x$, $u_y$, $v_x$ and $v_y$.
3. Check both equations.
4. If they hold everywhere, $f$ is analytic. If they hold only at a point or along a line, $f$ is **nowhere analytic**, because analytic needs a whole region. If they can never hold, $f$ is nowhere analytic.

### Class problems

**Problem 1:** $f(z) = x^2 - y^2 + i\,2xy$. Verify the C-R equations.
1. $u = x^2 - y^2$, $v = 2xy$.
2. $u_x = 2x$, $v_y = 2x$, so $u_x = v_y$ ✓.
3. $u_y = -2y$, $v_x = 2y$, so $u_y = -v_x$ ✓.

**Answer:** C-R is satisfied everywhere. In fact $f = (x + iy)^2 = z^2$.

**Problem 3:** Prove that $f(z) = x^2 + y^2$ is nowhere analytic.
1. $u = x^2 + y^2$, $v = 0$.
2. $u_x = 2x$, $v_y = 0$. So $u_x = v_y$ gives $2x = 0$.
3. $u_y = 2y$, $v_x = 0$. So $u_y = -v_x$ gives $2y = 0$.
4. C-R holds only at the single point $(0,0)$, not in any region.

**Answer:** $f$ is nowhere analytic.

**Problem 4:** Determine where $f(z) = z^2 + \bar{z}$ is analytic.
1. $f = (x^2 - y^2 + 2ixy) + (x - iy)$, so $u = x^2 - y^2 + x$ and $v = 2xy - y$.
2. $u_x = 2x + 1$, $v_y = 2x - 1$.
3. $u_x = v_y$ would need $2x + 1 = 2x - 1$, that is $1 = -1$. This is impossible.

**Answer:** C-R never holds, so $f$ is **nowhere analytic**.

**Problem 5:** Verify the C-R equations in polar form for $f(z) = r^2(\cos 2\theta + i\sin 2\theta)$.
1. Polar parts: $u = r^2\cos 2\theta$, $v = r^2\sin 2\theta$.
2. $u_r = 2r\cos 2\theta$ and $\dfrac{1}{r}v_\theta = \dfrac{1}{r}\cdot 2r^2\cos 2\theta = 2r\cos 2\theta$. Equal ✓.
3. $v_r = 2r\sin 2\theta$ and $-\dfrac{1}{r}u_\theta = -\dfrac{1}{r}\cdot(-2r^2\sin 2\theta) = 2r\sin 2\theta$. Equal ✓.
4. Check in $x, y$ form: $f = (x^2 - y^2) + i(2xy) = z^2$. Then $u_x = 2x = v_y$ and $u_y = -2y = -v_x$ ✓.

**Answer:** C-R is satisfied and $f$ is analytic everywhere.

**Teacher's method (class note, 1/10/26):** convert to $x, y$ first, then check the ordinary (Cartesian) C-R equations.
1. $x = r\cos\theta$, $y = r\sin\theta$, $r^2 = x^2 + y^2$, so $\cos 2\theta = \dfrac{x^2 - y^2}{x^2 + y^2}$ and $\sin 2\theta = \dfrac{2xy}{x^2 + y^2}$.
2. $f = (x^2 + y^2)\left\{\dfrac{x^2 - y^2}{x^2 + y^2} + i\,\dfrac{2xy}{x^2 + y^2}\right\} = (x^2 - y^2) + i\,2xy$.
3. $u = x^2 - y^2$, $v = 2xy$: $u_x = 2x = v_y$ and $u_y = -2y = -v_x$ ✓.

The note ends: "The function satisfies Cauchy-Riemann equation, and is analytic everywhere." 💡 If the question says "in polar form", also show the polar check (steps 1–3 above).

**Problem 6 (HW):** $f(z) = r^2(\sin 2\theta + i\cos 4\theta)$. The class note confirms $\cos 4\theta$.
1. $u = r^2\sin 2\theta$, $v = r^2\cos 4\theta$.
2. First equation: $u_r = 2r\sin 2\theta$, but $\dfrac{1}{r}v_\theta = \dfrac{1}{r}(-4r^2\sin 4\theta) = -4r\sin 4\theta$. They are equal only where $\sin 2\theta = -2\sin 4\theta$.
3. Second equation: $v_r = 2r\cos 4\theta$, but $-\dfrac{1}{r}u_\theta = -\dfrac{1}{r}(2r^2\cos 2\theta) = -2r\cos 2\theta$. They are equal only where $\cos 4\theta = -\cos 2\theta$.
4. Both hold together only on the rays $\theta = \dfrac{\pi}{2}$ and $\theta = \dfrac{3\pi}{2}$ (the imaginary axis). That is a line, not a region.

**Answer:** C-R is not satisfied in any region, so $f$ is **not analytic**.

💡 **If your copy says $\cos 2\theta$:** $f = r^2(\sin 2\theta + i\cos 2\theta)$. Then $u_r = 2r\sin 2\theta$ but $\dfrac{1}{r}v_\theta = -2r\sin 2\theta$, and $v_r = 2r\cos 2\theta$ but $-\dfrac{1}{r}u_\theta = -2r\cos 2\theta$. Both would need $\sin 2\theta = 0$ and $\cos 2\theta = 0$ at once, which never happens. So again $f$ ($= i\,\bar{z}^2$) is **not analytic**.

**Problem 10:** Does $f(z) = \dfrac{x^2 - y^2}{x^2 + y^2} + i\,\dfrac{2xy}{x^2 + y^2}$ satisfy C-R for $z \ne 0$?
1. Use 2.1: $u = \cos 2\theta$, $v = \sin 2\theta$ (no $r$ at all).
2. $u_r = 0$, but $\dfrac{1}{r}v_\theta = \dfrac{2\cos 2\theta}{r}$.
3. $v_r = 0$, but $-\dfrac{1}{r}u_\theta = \dfrac{2\sin 2\theta}{r}$.
4. Both equations would need $\cos 2\theta = \sin 2\theta = 0$ at the same time. This is impossible.

**Answer:** C-R is **NOT satisfied** for $z \ne 0$, so $f$ $\left(= \dfrac{z}{\bar{z}}\right)$ is not analytic.

📝 **Practice:** (1) Show that $f(z) = \bar{z}$ is nowhere analytic. (2) Verify C-R for $f(z) = z^3$. (3) Verify the polar C-R equations for $f(z) = r^3(\cos 3\theta + i\sin 3\theta)$.

## 2.4 Analytic Function f(z), Harmonic & Conjugate

### Key idea
- **Harmonic function:** $u$ is harmonic if $u_{xx} + u_{yy} = 0$ (Laplace's equation).
- If $f = u + iv$ is analytic, both $u$ and $v$ are harmonic.
- **Harmonic conjugate:** $v$ is a harmonic conjugate of $u$ if $u + iv$ is analytic.

### Formula / Method
**Method A (integrate, as in the class notes):**
1. Check that $u$ is harmonic. If it is not, **no analytic $f$ exists**.
2. Find $u_x$ and $u_y$.
3. By C-R, $v_y = u_x$. Integrate with respect to $y$: $v = \int u_x\,dy + c(x)$.
4. Differentiate $v$ with respect to $x$ and set $v_x = -u_y$. This gives $c'(x)$, so you get $c(x)$.
5. Write $f = u + iv$ and turn it into $z$: group the terms into $(x + iy)^n$.

**Method B (Milne–Thomson, fastest):**
1. $f'(z) = u_x - i\,u_y = u_x + i\,v_x$.
2. Put $x = z$, $y = 0$.
3. Integrate with respect to $z$, and add $+\,C$.

### Class problems

**Problem 2 (HW):** $u_x = 2x$ and $v_x = 2y$ are the partial derivatives of an analytic function. Find the function.
1. By C-R, $v_y = u_x = 2x$. Integrate in $y$: $v = 2xy$ (this also gives $v_x = 2y$ ✓).
2. By C-R, $u_y = -v_x = -2y$. With $u_x = 2x$, this gives $u = x^2 - y^2$.
3. $f = x^2 - y^2 + i\,2xy = (x + iy)^2$.

**Answer:** $f(z) = z^2$

**Problem 7 (HW):** Find the analytic function $f(z) = u + iv$ such that $u = x^3 - 3xy^2$.
1. $u_x = 3x^2 - 3y^2$, $u_y = -6xy$.
2. $u_{xx} + u_{yy} = 6x - 6x = 0$, so $u$ is harmonic ✓.
3. $v_y = u_x = 3x^2 - 3y^2$, so $v = 3x^2y - y^3 + c(x)$.
4. $v_x = 6xy + c'(x)$ must equal $-u_y = 6xy$. So $c'(x) = 0$ and $c$ is a constant.
5. $f = (x^3 - 3xy^2) + i(3x^2y - y^3) = (x + iy)^3$.

**Answer:** $v = 3x^2y - y^3$, $f(z) = z^3$

**Problem 8:** $u = x^3 - 3x^2y + 3xy^2 + y^3$ (as written in the note).

⚠️ **Mistake in the note:** this $u$ is **not harmonic**: $$u_{xx} + u_{yy} = (6x - 6y) + (6x + 6y) = 12x \ne 0$$ So no analytic function exists, and the integration in the note fails. The note also integrates $v_y$ with respect to $y$ but adds $c(y)$ instead of $c(x)$. It gets $c(y) = -6xy^2 + 3x^2y$ (which still contains $x$) and $v = 6x^2y - 9xy^2 + y^3$. This $v$ fails C-R: $v_y - u_x = 3x^2 - 12xy \ne 0$. Do not copy it. The intended question is almost certainly $u = x^3 - 3x^2y - 3xy^2 + y^3$:
1. $u_x = 3x^2 - 6xy - 3y^2$, $u_y = -3x^2 - 6xy + 3y^2$.
2. $u_{xx} + u_{yy} = (6x - 6y) + (-6x + 6y) = 0$, harmonic ✓.
3. $v = \int u_x\,dy = 3x^2y - 3xy^2 - y^3 + c(x)$.
4. $v_x = 6xy - 3y^2 + c'(x)$ must equal $-u_y = 3x^2 + 6xy - 3y^2$. So $c'(x) = 3x^2$ and $c = x^3$.
5. $v = x^3 + 3x^2y - 3xy^2 - y^3$.

**Answer:** $f(z) = (1 + i)z^3 + C$. Ask your teacher which version is right.

**Problem 9 (marked "must question" in the note) ⭐⭐:** Given $\dfrac{\partial u}{\partial x} = 2x - y$ and $\dfrac{\partial v}{\partial x} = x + 2y$, find the analytic function $f(z) = u + iv$.
1. Milne–Thomson: $f'(z) = u_x + i\,v_x = (2x - y) + i(x + 2y)$.
2. Put $x = z$, $y = 0$: $f'(z) = 2z + iz = (2 + i)z$.
3. Integrate: $f(z) = (2 + i)\dfrac{z^2}{2} + C$.

**Answer:** $$f(z) = \dfrac{(2 + i)z^2}{2} + C = \left(1 + \dfrac{i}{2}\right)z^2 + C$$

✓ Check: $u = x^2 - y^2 - xy$, so $u_x = 2x - y$ ✓. $v = 2xy + \dfrac{x^2 - y^2}{2}$, so $v_x = 2y + x$ ✓.

**Extra (harmonic conjugate):** $u = e^x\cos y$.
1. $u_{xx} + u_{yy} = e^x\cos y - e^x\cos y = 0$, harmonic ✓.
2. $v_y = u_x = e^x\cos y$, so $v = e^x\sin y + c(x)$.
3. $v_x = e^x\sin y + c'(x) = -u_y = e^x\sin y$, so $c$ is a constant.

**Answer:** $v = e^x\sin y$ and $f = e^x(\cos y + i\sin y) = e^z$.

📝 **Practice:** (1) Show that $u = 2xy$ is harmonic and find $f(z)$. (2) Find $f(z)$ if $u = x^2 - y^2 - y$. (3) Given $u_x = 3x^2 - 3y^2$ and $v_x = 6xy$, find $f(z)$ by Milne–Thomson.

## 2.5 Taylor Series

### Key idea
**Theorem (class note):** suppose $f$ is analytic throughout a disk $\lvert z - z_0 \rvert < R$. Then
$$f(z) = \sum_{n=0}^{\infty} a_n (z - z_0)^n, \qquad a_n = \dfrac{f^{(n)}(z_0)}{n!}, \quad n = 0, 1, 2, \dots$$
The series converges to $f(z)$ inside the open disk.

### Formula / Method
1. Find $f(z_0), f'(z_0), f''(z_0), \dots$ and look for the pattern of $f^{(n)}(z_0)$.
2. Set $a_n = \dfrac{f^{(n)}(z_0)}{n!}$ and write the series.
3. **Radius of convergence:** $$R = \lim_{n \to \infty} \left\lvert \dfrac{a_n}{a_{n+1}} \right\rvert$$ The cases are $R = 0$, $R$ a finite positive number, or $R = \infty$.
   **Class-note form:** let $L = \lim_{n \to \infty} \left\lvert \dfrac{a_{n+1}}{a_n} \right\rvert$, then $R = \dfrac{1}{L}$. So $L = \infty$ gives $R = 0$, a finite $L \neq 0$ gives $R = \dfrac{1}{L}$, and $L = 0$ gives $R = \infty$.
4. **Series to memorise:** $$\sin z = z - \dfrac{z^3}{3!} + \dfrac{z^5}{5!} - \cdots, \quad \cos z = 1 - \dfrac{z^2}{2!} + \dfrac{z^4}{4!} - \cdots, \quad e^z = 1 + z + \dfrac{z^2}{2!} + \cdots$$
5. **Laurent series** (needed for singularities and residues): like a Taylor series but with negative powers too: $$f(z) = \sum_{n=-\infty}^{\infty} a_n (z - z_0)^n$$

### Class problems
**Taylor series of $e^z$ about $z = 0$:**
1. $f^{(n)}(z) = e^z$ for every $n$, so $f^{(n)}(0) = 1$ and $a_n = \dfrac{1}{n!}$.
2. $e^z = \sum_{n=0}^{\infty} \dfrac{z^n}{n!} = 1 + z + \dfrac{z^2}{2!} + \dfrac{z^3}{3!} + \cdots$
3. $R = \lim \left\lvert \dfrac{1/n!}{1/(n+1)!} \right\rvert = \lim (n + 1) = \infty$. (Class-note form: $L = \lim \dfrac{1}{n + 1} = 0$, so $R = \infty$.)

**Answer:** the series converges for every $z$ ($R = \infty$).

📝 **Practice:** (1) State Taylor's theorem for complex functions. (2) Find the Taylor series of $\dfrac{1}{1 - z}$ about $z = 0$ and its radius of convergence. (3) Write the first three non-zero terms of $\sin(2z)$ about $z = 0$.

## 2.6 Zeros of a Complex Function

### Key idea
**Definition (class note):** a zero of an analytic function $f(z)$ is any value $z = z_0$ in the domain of $f$ where $f(z_0) = 0$.

**Order of a zero:** $f$ has a zero of **order $k$** at $z = a$ if $f(a) = f'(a) = \cdots = f^{(k-1)}(a) = 0$ but $f^{(k)}(a) \ne 0$. A zero of order 1 is a **simple zero**.

### Formula / Method
1. Solve $f(z) = 0$ to find the zeros.
2. At each zero, differentiate until the derivative is not $0$. The first non-zero derivative $f^{(k)}$ gives order $k$.
3. Shortcut: expand $f$ in a series about the zero. The lowest power $(z - a)^k$ gives the order $k$.

### Class problems
**Class example:** show that $f(z) = z\sin(z^2)$ has a zero of order 3 at $z = 0$.
1. $f(0) = 0$.
2. $f'(z) = \sin(z^2) + 2z^2\cos(z^2)$, so $f'(0) = 0$.
3. $f''(z) = 6z\cos(z^2) - 4z^3\sin(z^2)$, so $f''(0) = 0$.
4. $f'''(0) = 6 \ne 0$.

**Answer:** zero of **order 3** at $z = 0$.

✓ Shortcut: $z\sin(z^2) = z\left(z^2 - \dfrac{z^6}{3!} + \cdots\right) = z^3 - \dfrac{z^7}{3!} + \dfrac{z^{11}}{5!} - \cdots$. The lowest power is $z^3$, so the order is 3.

📝 **Practice:** (1) Define the order of a zero. (2) Find the order of the zero of $f(z) = z^2\sin z$ at $z = 0$. (3) Find the zeros of $f(z) = (z - 2)^3(z^2 + 9)$ and their orders.

## 2.7 Singularities

### Key idea
**Definition (class note):** singularities are points where a function $f(z)$ stops being holomorphic (analytic). There are three types:
1. **Removable singularity:** $f(z)$ can be redefined at the point to make it holomorphic.
2. **Pole:** a point where the function goes to infinity.
   - **Simple pole:** if $\lim_{z \to c} (z - c)f(z)$ is finite and non-zero, then $z = c$ is a simple pole.
   - **Multiple poles (pole of order $n$):** if $\lim_{z \to c} (z - c)^n f(z)$ is finite and non-zero for some integer $n > 1$, then $z = c$ is a pole of order $n$. The note calls these **multiple poles**; $n = 1$ is the simple pole.
3. **Essential (isolated) singularity:** the behaviour of the function is chaotic. The Laurent series has **infinitely many** negative powers.

### Formula / Method
**How to classify:** expand $f$ in a Laurent series around the point.
1. No negative powers: **removable**.
2. Finitely many negative powers, the highest being $\dfrac{1}{(z - c)^n}$: **pole of order $n$**.
3. Infinitely many negative powers: **essential**.

**Teacher's boxed pole test:** $$\lim_{z \to a} (z - a)^m f(z) \neq 0 \text{ (and finite)}$$ Then $z = a$ is a pole of order $m$. The right $m$ is the one that makes the limit finite and non-zero: a smaller $m$ gives $\infty$, a larger $m$ gives $0$.

### Class problems
**Example 1 (removable):** $\dfrac{\sin z}{z}$ at $z = 0$.
$$\dfrac{\sin z}{z} = 1 - \dfrac{z^2}{3!} + \dfrac{z^4}{5!} - \cdots \to 1 \text{ as } z \to 0$$
**Answer:** no negative powers, so $z = 0$ is a **removable** singularity (define $f(0) = 1$).

**Example 2 (pole):** $f(z) = \dfrac{1}{(z - 5)^3}$.
$$\lim_{z \to 5} (z - 5)^3 \cdot \dfrac{1}{(z - 5)^3} = 1 \ne 0$$
**Answer:** **pole of order 3 at $z = 5$** (the boxed test with $m = 3$).

**Example 3 (essential):** $e^{1/z}$ at $z = 0$, and $\sin\dfrac{1}{z - a}$ at $z = a$.
$$\sin\dfrac{1}{z - a} = \dfrac{1}{z - a} - \dfrac{1}{3!\,(z - a)^3} + \dfrac{1}{5!\,(z - a)^5} - \cdots$$
**Answer:** infinitely many negative powers, so there is an **essential singularity at $z = a$** (and likewise $e^{1/z} = 1 + \dfrac{1}{z} + \dfrac{1}{2!\,z^2} + \cdots$ has one at $z = 0$).

📝 **Practice:** (1) Define singularity and name the three types. (2) Classify the singularity of $\dfrac{1 - \cos z}{z}$ at $z = 0$. (3) Find and classify the singularities of $\dfrac{z}{(z - 1)^2(z + 4)}$.

## 2.8 Residues

### Key idea
**Definition (class note):** a residue is a complex number proportional to the contour integral of a meromorphic function around an isolated singularity. When a function has a singularity, we evaluate the integral around that point using its Laurent series: **the coefficient of the $\dfrac{1}{z - z_0}$ term is called the residue.**

### Formula / Method
1. **Simple pole:** $$\operatorname{Res}(f, z_0) = \lim_{z \to z_0} (z - z_0)\,f(z)$$
2. **Simple pole, alternate ($p/q$ rule):** if $f = \dfrac{p(z)}{q(z)}$, then $$\operatorname{Res}(f, z_0) = \dfrac{p(z_0)}{q'(z_0)}$$
3. **Pole of order $n$:** $$\operatorname{Res}(f, z_0) = \dfrac{1}{(n-1)!}\,\lim_{z \to z_0} \dfrac{d^{n-1}}{dz^{n-1}}\left[(z - z_0)^n f(z)\right]$$
4. **Essential singularity:** no formula. Write the Laurent series and read off the coefficient of $\dfrac{1}{z - z_0}$.

### Class problems
The residues of the class problems are worked in 2.9. The quick values:

| Function | Point | Residue |
|---|---|---|
| $\dfrac{1}{z^2 + 1}$ | $z = i$ | $\dfrac{1}{2i}$ |
| $\dfrac{1}{z^2 + 1}$ | $z = -i$ | $-\dfrac{1}{2i}$ |
| $\dfrac{e^z}{z^2 - 3z}$ | $z = 0$ | $-\dfrac{1}{3}$ |
| $\dfrac{5z - 2}{z(z - 1)}$ | $z = 0$ | $2$ |
| $\dfrac{5z - 2}{z(z - 1)}$ | $z = 1$ | $3$ |
| $\dfrac{\sin(\pi z)}{(z - 1)^3(z - 3)}$ | $z = 1$ | $\dfrac{\pi}{4}$ |

📝 **Practice:** (1) Define residue. (2) Find the residue of $\dfrac{z + 2}{z(z - 1)}$ at $z = 1$. (3) Find the residue of $\dfrac{e^z}{z^3}$ at $z = 0$.

## 2.9 Residue Theorem & Contour Integration

### Key idea
**Residue theorem (class note):** used to evaluate line integrals of analytic functions over closed curves:
$$\oint_C f(z)\,dz = 2\pi i \sum_{k=1}^{n} \operatorname{Res}(f, z_k)$$
The sum is over the residues **inside** the contour $C$.

### Formula / Method
1. Set the denominator to $0$ to find the singularities.
2. Keep only the ones **inside** $C$ ($\lvert z \rvert = 2$ means keep those with $\lvert z \rvert < 2$).
3. Find each residue ($p/q$ rule for simple poles, the derivative formula for order $n$).
4. Answer $= 2\pi i \times (\text{sum of the residues})$.

### Class problems
All on $C: \lvert z \rvert = 2$.

**Problem 1:** Find the residues of $f(z) = \dfrac{1}{z^2 + 1}$ and evaluate $\oint_C f(z)\,dz$ on the circle of radius 2 centred at the origin.
1. $z^2 + 1 = 0$ gives $z = \pm i$. Both have $\lvert z \rvert = 1 < 2$, so both are inside.
2. $p/q$ rule with $q' = 2z$: $\operatorname{Res}(i) = \dfrac{1}{2i}$, $\operatorname{Res}(-i) = \dfrac{1}{-2i} = -\dfrac{1}{2i}$.
3. $\oint_C f\,dz = 2\pi i\left(\dfrac{1}{2i} - \dfrac{1}{2i}\right)$.

**Answer:** $0$

**Problem 2:** $\oint_C \dfrac{e^z}{z^2 - 3z}\,dz$.
1. $z^2 - 3z = z(z - 3) = 0$ gives $z = 0$ and $z = 3$.
2. Only $z = 0$ is inside, because $3$ is outside radius 2.
3. $p/q$ rule with $q' = 2z - 3$: $\operatorname{Res}(0) = \dfrac{e^0}{2 \cdot 0 - 3} = -\dfrac{1}{3}$.
4. Integral $= 2\pi i \cdot \left(-\dfrac{1}{3}\right)$.

**Answer:** $-\dfrac{2\pi i}{3}$

⚠️ **Label slip in the note:** it writes $P(i) = 1$, $q'(i) = -3$, $\operatorname{Res}(f, i) = \dfrac{1}{-3}$. It means the pole $z = 0$, so write $\operatorname{Res}(f, 0) = -\dfrac{1}{3}$. The value is right. The note's "radius = 2, so not possible" for $z = 3$ just means that pole is outside $C$.

**Problem 3:** $\oint_C \dfrac{5z - 2}{z(z - 1)}\,dz$.
1. Poles $z = 0$ and $z = 1$, both inside.
2. $\operatorname{Res}(0) = \lim_{z \to 0} \dfrac{5z - 2}{z - 1} = \dfrac{-2}{-1} = 2$.
3. $\operatorname{Res}(1) = \lim_{z \to 1} \dfrac{5z - 2}{z} = \dfrac{3}{1} = 3$.
4. Integral $= 2\pi i(2 + 3)$.

**Answer:** $10\pi i$

**Problem 4:** $\oint_C \dfrac{\sin(\pi z)}{(z - 1)^3(z - 3)}\,dz$.
1. $z = 3$ is outside. $z = 1$ is a pole of order 3.
2. Let $g(z) = (z - 1)^3 f(z) = \dfrac{\sin(\pi z)}{z - 3}$. Then $\operatorname{Res} = \dfrac{1}{2!}\,g''(1)$.
3. Write $g = s \cdot h$ with $s = \sin(\pi z)$, $h = \dfrac{1}{z - 3}$. Then $g'' = s''h + 2s'h' + sh''$.
4. At $z = 1$: $s = \sin\pi = 0$, $s' = \pi\cos\pi = -\pi$, $s'' = -\pi^2\sin\pi = 0$.
5. At $z = 1$: $h' = -\dfrac{1}{(z - 3)^2} = -\dfrac{1}{4}$, $h'' = \dfrac{2}{(z - 3)^3} = \dfrac{2}{(-2)^3} = -\dfrac{1}{4}$.
6. $g''(1) = 0 + 2(-\pi)\left(-\dfrac{1}{4}\right) + 0 = \dfrac{\pi}{2}$, so $\operatorname{Res} = \dfrac{\pi}{4}$.
7. Integral $= 2\pi i \cdot \dfrac{\pi}{4}$.

**Answer:** $$\oint_C \dfrac{\sin(\pi z)}{(z - 1)^3(z - 3)}\,dz = \dfrac{i\pi^2}{2}$$

⚠️ **Mistake in the note:** the note's final answer, $\dfrac{\pi^2(\pi + 1)i}{4}$, is wrong (an algebra slip in the second derivative). You can confirm it with the Laurent series: near $z = 1$, the coefficient of $\dfrac{1}{z - 1}$ is $\dfrac{\pi}{4}$.

**Extra (teacher said "integration"; not in the notes yet):**
- **Cauchy's integral formula:** $$\oint_C \dfrac{f(z)}{z - a}\,dz = 2\pi i\,f(a), \qquad \oint_C \dfrac{f(z)}{(z - a)^{n+1}}\,dz = \dfrac{2\pi i}{n!}\,f^{(n)}(a)$$ Here $f$ is analytic inside and on $C$, and $a$ is inside $C$.
- **Real integral 1:** $$\int_{-\infty}^{\infty} \dfrac{dx}{x^2 + 1} = \pi$$ Use the only pole in the upper half-plane, $z = i$: $\operatorname{Res}(i) = \dfrac{1}{2i}$, so the integral is $2\pi i \cdot \dfrac{1}{2i} = \pi$.
- **Real integral 2:** $$\int_0^{2\pi} \dfrac{d\theta}{2 + \cos\theta} = \dfrac{2\pi}{\sqrt{3}}$$ Put $z = e^{i\theta}$, so $\cos\theta = \dfrac{1}{2}\left(z + \dfrac{1}{z}\right)$ and $d\theta = \dfrac{dz}{iz}$. The integral becomes $\oint_{\lvert z \rvert = 1} \dfrac{2\,dz}{i(z^2 + 4z + 1)}$. The poles are $z = -2 \pm \sqrt{3}$. Only $z = -2 + \sqrt{3}$ is inside, with residue $\dfrac{2}{i \cdot 2\sqrt{3}} = \dfrac{1}{i\sqrt{3}}$. So the integral is $2\pi i \cdot \dfrac{1}{i\sqrt{3}} = \dfrac{2\pi}{\sqrt{3}}$.

📝 **Practice:** (1) Evaluate $\oint_{\lvert z \rvert = 2} \dfrac{z}{(z - 1)(z + 3)}\,dz$. (2) Use Cauchy's integral formula to evaluate $\oint_{\lvert z \rvert = 1} \dfrac{\cos z}{z}\,dz$. (3) Evaluate $\oint_{\lvert z \rvert = 3} \dfrac{e^{2z}}{(z - 1)^2}\,dz$.
