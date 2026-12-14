# Math Class Tests (Complex Analysis)

## Class Test 03 | Q1 | -
Given that $u(x, y) = x^3 - 3xy^2 + ax$, where $a$ is a real constant, obtain the value of $a$ for which $f(z) = u + iv$ is analytic.
???
**Idea:** $f = u + iv$ can be analytic only if $u$ is **harmonic**: $u_{xx} + u_{yy} = 0$.

1. Partial derivatives:
$$u_x = 3x^2 - 3y^2 + a, \qquad u_y = -6xy$$
$$u_{xx} = 6x, \qquad u_{yy} = -6x$$
2. Laplace's equation:
$$u_{xx} + u_{yy} = 6x - 6x = 0$$
This is $0$ **for every value of** $a$. The term $ax$ is linear, so its second derivatives are $0$.
3. Find $v$ to confirm. By C-R, $v_y = u_x = 3x^2 - 3y^2 + a$:
$$v = 3x^2y - y^3 + ay + c(x)$$
4. Then $v_x = 6xy + c'(x)$ must equal $-u_y = 6xy$, so $c'(x) = 0$ and $c$ is a constant.
5. So
$$f(z) = (x^3 - 3xy^2 + ax) + i(3x^2y - y^3 + ay) = z^3 + az$$
✓ Check: $z^3 = (x^3 - 3xy^2) + i(3x^2y - y^3)$ and $az = ax + iay$.

**Answer:** $u$ is harmonic for **every real** $a$, so $f(z) = z^3 + az + C$ is analytic for all real values of $a$ (no single special value).

⚠️ If your copy of the question has a different $u$, such as $u = x^3 + axy^2$, then $u_{xx} + u_{yy} = 6x + 2ax = 0$ gives $a = -3$. Always test with $u_{xx} + u_{yy} = 0$.

## Class Test 03 | Q2 | -
Identify the singularity at $z = 0$ and its type for $f(z) = z^2 \cos(1/z)$ and $f(z) = \dfrac{e^{3z} - 1}{z^3}$.
???
**Rule:** expand around $z = 0$ (Laurent series). No negative powers → removable. Highest negative power $1/z^n$ → pole of order $n$. Infinitely many negative powers → essential.

**(a)** $f(z) = z^2 \cos(1/z)$
1. Use $\cos w = 1 - \dfrac{w^2}{2!} + \dfrac{w^4}{4!} - \dfrac{w^6}{6!} + \cdots$ with $w = 1/z$:
$$\cos\frac{1}{z} = 1 - \frac{1}{2!\,z^2} + \frac{1}{4!\,z^4} - \frac{1}{6!\,z^6} + \cdots$$
2. Multiply by $z^2$:
$$z^2\cos\frac{1}{z} = z^2 - \frac{1}{2} + \frac{1}{24\,z^2} - \frac{1}{720\,z^4} + \cdots$$
3. The negative powers never stop.

**Answer (a):** $z = 0$ is an **essential singularity**.

**(b)** $f(z) = \dfrac{e^{3z} - 1}{z^3}$
1. $e^{3z} = 1 + 3z + \dfrac{9z^2}{2} + \dfrac{27z^3}{6} + \cdots$, so $e^{3z} - 1 = 3z + \dfrac{9z^2}{2} + \dfrac{9z^3}{2} + \cdots$
2. Divide by $z^3$:
$$f(z) = \frac{3}{z^2} + \frac{9}{2z} + \frac{9}{2} + \frac{27z}{8} + \cdots$$
3. The highest negative power is $1/z^2$ (finitely many negative powers).
4. Check with the limit: $\displaystyle\lim_{z \to 0} z^2 f(z) = \lim_{z \to 0} \frac{e^{3z} - 1}{z} = 3 \neq 0$, finite.

**Answer (b):** $z = 0$ is a **pole of order 2** (its residue, the coefficient of $1/z$, is $\tfrac{9}{2}$).

## Class Test 03 | Q3 | -
Verify if the function $f(z) = \ln(x^2 - y^2) + i\tan^{-1}(y/x)$ satisfies the Cauchy–Riemann equations.
???
**C-R equations:** $u_x = v_y$ and $u_y = -v_x$.

1. Separate: $u = \ln(x^2 - y^2)$, $v = \tan^{-1}\dfrac{y}{x}$.
2. Derivatives of $u$:
$$u_x = \frac{2x}{x^2 - y^2}, \qquad u_y = \frac{-2y}{x^2 - y^2}$$
3. Derivatives of $v$ (use $\dfrac{d}{dt}\tan^{-1}t = \dfrac{1}{1 + t^2}$):
$$v_x = \frac{1}{1 + y^2/x^2}\cdot\left(-\frac{y}{x^2}\right) = \frac{-y}{x^2 + y^2}, \qquad v_y = \frac{1}{1 + y^2/x^2}\cdot\frac{1}{x} = \frac{x}{x^2 + y^2}$$
4. Compare:
$$u_x = \frac{2x}{x^2 - y^2} \neq \frac{x}{x^2 + y^2} = v_y$$
$$u_y = \frac{-2y}{x^2 - y^2} \neq \frac{y}{x^2 + y^2} = -v_x$$
5. They could be equal only where $x(x^2 + 3y^2) = 0$, and there $\ln(x^2 - y^2)$ is not defined. So they hold at **no** point.

**Answer:** $f$ does **not** satisfy the Cauchy–Riemann equations, so it is not analytic.

💡 The well-known textbook version is $f(z) = \tfrac{1}{2}\ln(x^2 + y^2) + i\tan^{-1}(y/x) = \log z$. There $u_x = \dfrac{x}{x^2 + y^2} = v_y$ and $u_y = \dfrac{y}{x^2 + y^2} = -v_x$, so C-R **is** satisfied (for $z \neq 0$). If your teacher meant this version, write this method and say "C-R satisfied".

## Class Test 04 | Q1 | -
State the Residue Theorem. Evaluate the contour integral $\oint_C \dfrac{1}{z^2 + 1}\,dz$, where $C$ is the positively oriented circle given by $|z - i| = 1$.
???
**Residue Theorem:** if $f(z)$ is analytic inside and on a simple closed curve $C$ (positively oriented), except at a finite number of singular points $z_1, z_2, \dots, z_n$ inside $C$, then
$$\oint_C f(z)\,dz = 2\pi i \sum_{k=1}^{n} \text{Res}(f, z_k)$$

**Evaluation:**
1. Singularities: $z^2 + 1 = 0 \Rightarrow z = i, \ -i$ (simple poles).
2. Which are inside $C$: centre $i$, radius $1$.
   - $z = i$: distance $|i - i| = 0 < 1$ → **inside**.
   - $z = -i$: distance $|-i - i| = 2 > 1$ → outside.
3. Residue at $z = i$ (simple pole, $p/q'$ rule):
$$\text{Res}(f, i) = \frac{1}{2z}\Big|_{z = i} = \frac{1}{2i}$$
4. Apply the theorem:
$$\oint_C \frac{dz}{z^2 + 1} = 2\pi i \cdot \frac{1}{2i} = \pi$$

**Answer:** $\pi$

## Class Test 04 | Q2 | -
Verify that $u(x, y) = x^3 - 3xy^2$ is harmonic, and find its harmonic conjugate $v(x, y)$ such that $f(z) = u + iv$ is analytic with $f(0) = 0$.
???
1. Harmonic check:
$$u_x = 3x^2 - 3y^2, \quad u_{xx} = 6x, \qquad u_y = -6xy, \quad u_{yy} = -6x$$
$$u_{xx} + u_{yy} = 6x - 6x = 0 \ \Rightarrow \ u \text{ is harmonic } ✓$$
2. C-R: $v_y = u_x = 3x^2 - 3y^2$. Integrate with respect to $y$:
$$v = 3x^2y - y^3 + c(x)$$
3. C-R: $v_x = -u_y$:
$$6xy + c'(x) = 6xy \Rightarrow c'(x) = 0 \Rightarrow c(x) = C$$
4. So $v = 3x^2y - y^3 + C$ and
$$f(z) = (x^3 - 3xy^2) + i(3x^2y - y^3) + iC = z^3 + iC$$
5. Condition $f(0) = 0$: $0 + iC = 0 \Rightarrow C = 0$.

**Answer:** $v(x, y) = 3x^2y - y^3$ and $f(z) = z^3$.

## Class Test 04 | Q3 | -
Find the residue of $f(z) = \dfrac{e^z}{(z - 1)^3}$ at its singularity $z = 1$.
???
1. $z = 1$ is a **pole of order 3** (numerator $e^1 \neq 0$).
2. Formula for a pole of order $n$:
$$\text{Res}(f, z_0) = \frac{1}{(n - 1)!}\lim_{z \to z_0}\frac{d^{\,n-1}}{dz^{\,n-1}}\left[(z - z_0)^n f(z)\right]$$
3. Here $n = 3$ and $(z - 1)^3 f(z) = e^z$:
$$\text{Res}(f, 1) = \frac{1}{2!}\lim_{z \to 1}\frac{d^2}{dz^2}e^z = \frac{1}{2}e^1$$
4. ✓ Series check: $e^z = e \cdot e^{z-1} = e\left(1 + (z-1) + \dfrac{(z-1)^2}{2!} + \cdots\right)$, so the coefficient of $\dfrac{1}{z-1}$ in $f$ is $\dfrac{e}{2}$.

**Answer:** $\text{Res}(f, 1) = \dfrac{e}{2}$

## Class Test 04 | Q4 | -
Evaluate $\displaystyle\int_{-\infty}^{\infty} \frac{1}{x^2 + 4}\,dx$.
???
**Method (residues):** close the real line with a large semicircle in the upper half-plane. The integral over the semicircle tends to $0$ (the degree of the denominator is 2 more than the numerator), so
$$\int_{-\infty}^{\infty} f(x)\,dx = 2\pi i \sum \text{Res}(f(z)) \text{ at poles in the upper half-plane}$$
1. Poles of $\dfrac{1}{z^2 + 4}$: $z^2 = -4 \Rightarrow z = 2i, \ -2i$. Only $z = 2i$ is in the upper half-plane.
2. Residue at $z = 2i$:
$$\text{Res}(f, 2i) = \frac{1}{2z}\Big|_{z = 2i} = \frac{1}{4i}$$
3. So
$$\int_{-\infty}^{\infty}\frac{dx}{x^2 + 4} = 2\pi i \cdot \frac{1}{4i} = \frac{\pi}{2}$$
4. ✓ Check by calculus: $\displaystyle\int \frac{dx}{x^2 + 4} = \frac{1}{2}\tan^{-1}\frac{x}{2}$, so the value is $\dfrac{1}{2}\left(\dfrac{\pi}{2} + \dfrac{\pi}{2}\right) = \dfrac{\pi}{2}$.

**Answer:** $\dfrac{\pi}{2}$
