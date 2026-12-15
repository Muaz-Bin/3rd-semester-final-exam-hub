# 📒 Class Notes — Theory Only

The theory from the class notes, shortened: definitions, statements, formulas and rules only. ⭐ = the teacher's emphasis.

## Part A — Linear Algebra

### 1.1 Determinants
- $2\times2$: $\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc$.
- **Minor** $M_{ij}$: the determinant left after deleting row $i$ and column $j$. **Cofactor**: $C_{ij} = (-1)^{i+j} M_{ij}$.
- Sign pattern: $\begin{bmatrix} + & - & + \\ - & + & - \\ + & - & + \end{bmatrix}$.
- Expansion along row 1: $\lvert A \rvert = a_{11}C_{11} + a_{12}C_{12} + a_{13}C_{13}$.
- $4\times4$: expand along the row or column with the **most zeros**; each term is a $3\times3$ determinant.
- $\lvert A \rvert = 0$: singular (no inverse). $\lvert A \rvert \ne 0$: non-singular.
- Properties: $\lvert A^T \rvert = \lvert A \rvert$; swapping two rows changes the sign; a zero row or two equal rows give $0$; $\lvert AB \rvert = \lvert A \rvert\,\lvert B \rvert$.

### 1.2 System of Linear Equations
- Matrix form: $AX = B$, where $A$ = coefficient matrix, $X$ = unknowns, $B$ = constants.
- **Augmented matrix**: coefficients and constants together, $[A \mid B]$.
- **How to decide** ($n$ unknowns):
  - $\text{rank}(A) = \text{rank}[A \mid B] = n$: unique solution (same as $\lvert A \rvert \ne 0$).
  - $\text{rank}(A) = \text{rank}[A \mid B] < n$: infinitely many solutions.
  - $\text{rank}(A) \ne \text{rank}[A \mid B]$: no solution (inconsistent).
- Homogeneous $AX = 0$: always has $X = 0$; a non-zero solution exists only if $\lvert A \rvert = 0$.

### 1.7 Gaussian Elimination
- Idea (class note: "Solve using Gaussian Elimination"): reduce $[A \mid B]$ to **upper-triangular** form, then **back-substitute**.
- Row operations: $R_i \leftrightarrow R_j$; $R_i' = kR_i$ ($k \ne 0$); $R_i' = R_i + kR_j$ (teacher also uses $R_i' = aR_i + bR_j$, $a \ne 0$).
- Pick a "better" pivot row; make every entry **below** the pivot "zero".
- Target shape: $$\left[\begin{array}{ccc|c} * & * & * & * \\ 0 & * & * & * \\ 0 & 0 & * & * \end{array}\right]$$
- Solve the last row for $z$, then $y$, then $x$.
- Row operations do not change the solution.

### 1.3 Inverse Matrix
- ⭐ (teacher's suggestion) $A^{-1}$ satisfies $AA^{-1} = A^{-1}A = I$; it exists only if $\lvert A \rvert \ne 0$.
- $$A^{-1} = \dfrac{1}{\lvert A \rvert}\,\text{adj}(A), \qquad \text{adj}(A) = (\text{cofactor matrix})^T$$
- $2\times2$: $\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \dfrac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$.
- Solving a system: $X = A^{-1}B$.

### 1.4 Cramer's Rule
- ⭐ Class note: "cramer করতে হবে" (you must know it).
- For $AX = B$ with $\lvert A \rvert \ne 0$: $$x = \dfrac{\lvert A_x \rvert}{\lvert A \rvert}, \quad y = \dfrac{\lvert A_y \rvert}{\lvert A \rvert}, \quad z = \dfrac{\lvert A_z \rvert}{\lvert A \rvert}$$
- $A_x$ = $A$ with column 1 replaced by $B$ (column 2 for $A_y$, column 3 for $A_z$).
- If $\lvert A \rvert = 0$, Cramer's rule cannot be used.

### 1.5 Linear Transformation
- ⭐ **Definition (class note):** a special rule or function that maps vectors from one space to another. It keeps the origin fixed, keeps grid lines straight, and preserves **vector addition and scalar multiplication**.
- Formal: $T(u + v) = T(u) + T(v)$ and $T(cu) = c\,T(u)$.
- **How to decide** if a given function is linear:
  1. Is $T(0) = 0$? If not, it is not linear.
  2. Check $T(u + v) = T(u) + T(v)$.
  3. Check $T(cu) = c\,T(u)$.
  4. If either fails, it is not linear (give a counter-example).
- Red flags: a constant term, $x^2$, $xy$, $\lvert x \rvert$, $\sin x$.

### 1.6 Eigenvalues & Eigenvectors
- ⭐⭐ Eigenvalue $\lambda$: possible big question.
- **Eigenvalue (class note):** scalar values linked to a matrix or linear transformation; they show how much an eigenvector is stretched or compressed. Direction stays the same, but is reversed if $\lambda < 0$.
- **Eigenvector (class note):** non-zero vectors that, when multiplied by a matrix, change only in magnitude, not direction.
- $$Av = \lambda v, \qquad v \ne 0$$
- Characteristic equation: $\det(A - \lambda I) = 0$ (subtract $\lambda$ on the diagonal only).
- For each $\lambda$, solve $(A - \lambda I)v = 0$; one variable is free.
- Checks: $\sum \lambda = \text{trace}(A)$; $\prod \lambda = \lvert A \rvert$.
- ⚠️ The note got $v = (0,0,0)$ for some $\lambda$: an eigenvector can **never be zero**; set the free variable to 1.

## Part B — Complex Analysis

### 2.1 Complex Numbers
- $z = x + iy$, $i^2 = -1$, conjugate $\bar{z} = x - iy$, modulus $\lvert z \rvert = \sqrt{x^2 + y^2}$.
- Polar: $z = r(\cos\theta + i\sin\theta) = re^{i\theta}$, with $x = r\cos\theta$, $y = r\sin\theta$, $r^2 = x^2 + y^2$.
- $f(z) = u(x,y) + i\,v(x,y)$: $u$ = real part, $v$ = imaginary part.
- Useful: $\cos 2\theta = \dfrac{x^2 - y^2}{r^2}$, $\sin 2\theta = \dfrac{2xy}{r^2}$.

### 2.2 Analytic / Holomorphic Function
- **Definition (class note):** holomorphic functions, also known as analytic functions, are differentiable at every point of an open subset of the complex plane.
- $f(z)$ is holomorphic in a region if it has a complex derivative $f'(z)$ at every point of that region.
- Analytic at a single point or along a line only means **nowhere analytic** (it needs a whole region).

### 2.3 Cauchy–Riemann Equations
- ⭐ For $f = u + iv$ ($u$, $v$ real functions of $x$, $y$): $$\dfrac{\partial u}{\partial x} = \dfrac{\partial v}{\partial y}, \qquad \dfrac{\partial u}{\partial y} = -\dfrac{\partial v}{\partial x}$$
- If C-R holds and the partial derivatives are continuous, $f$ is analytic there.
- Polar form: $$\dfrac{\partial u}{\partial r} = \dfrac{1}{r}\dfrac{\partial v}{\partial \theta}, \qquad \dfrac{\partial v}{\partial r} = -\dfrac{1}{r}\dfrac{\partial u}{\partial \theta}$$
- **Derivation outline:**
  1. $f'(z) = \lim_{\Delta z \to 0} \dfrac{f(z + \Delta z) - f(z)}{\Delta z}$, the same from every direction.
  2. Along $\Delta z = \Delta x$: $f'(z) = u_x + i\,v_x$.
  3. Along $\Delta z = i\Delta y$: $f'(z) = v_y - i\,u_y$.
  4. Equate real and imaginary parts: $u_x = v_y$, $u_y = -v_x$.
- **How to decide:** write $u$, $v$ → find $u_x, u_y, v_x, v_y$ → check both equations in a region.

### 2.4 Harmonic Function & Conjugate
- **Harmonic**: $u_{xx} + u_{yy} = 0$ (Laplace's equation).
- If $f = u + iv$ is analytic, both $u$ and $v$ are harmonic.
- **Harmonic conjugate**: $v$ such that $u + iv$ is analytic.
- If $u$ is not harmonic, no analytic $f$ exists.
- Finding $v$: $v = \int u_x\,dy + c(x)$, then fix $c(x)$ from $v_x = -u_y$.
- ⭐ Problem 9 type ("must"): given $u_x$ and $v_x$, use Milne–Thomson: $$f'(z) = u_x + i\,v_x = u_x - i\,u_y$$ then put $x = z$, $y = 0$ and integrate in $z$.

### 2.5 Taylor & Laurent Series
- **Taylor (class note):** if $f$ is analytic in the disk $\lvert z - z_0 \rvert < R$, then $$f(z) = \sum_{n=0}^{\infty} a_n (z - z_0)^n, \qquad a_n = \dfrac{f^{(n)}(z_0)}{n!}$$ and the series converges to $f(z)$ in that open disk.
- Radius of convergence: $L = \lim_{n \to \infty}\left\lvert \dfrac{a_{n+1}}{a_n} \right\rvert$, $R = \dfrac{1}{L}$.
  - $L = \infty \Rightarrow R = 0$; $L$ finite, non-zero $\Rightarrow R$ finite; $L = 0 \Rightarrow R = \infty$.
- Memorise: $e^z = \sum \dfrac{z^n}{n!}$, $\sin z = z - \dfrac{z^3}{3!} + \dfrac{z^5}{5!} - \cdots$, $\cos z = 1 - \dfrac{z^2}{2!} + \dfrac{z^4}{4!} - \cdots$.
- **Laurent**: $f(z) = \sum_{n=-\infty}^{\infty} a_n (z - z_0)^n$ in an annulus $r < \lvert z - z_0 \rvert < R$. Negative powers = principal part.

### 2.6 Zeros
- ⭐ **Zero (class note):** any $z = z_0$ in the domain of analytic $f$ with $f(z_0) = 0$.
- **Order $k$**: $f(a) = f'(a) = \cdots = f^{(k-1)}(a) = 0$ but $f^{(k)}(a) \ne 0$.
- Order 1 = **simple zero**.
- Shortcut: the lowest power of $(z - a)$ in the series is the order.

### 2.7 Singularities
- ⭐ **Singularity (class note):** a point where $f(z)$ ceases to be holomorphic. Three types:
- **Removable**: $f$ can be redefined at the point to make it holomorphic (e.g. $\dfrac{\sin z}{z}$ at $0$; limit is $1$).
- **Pole**: a point where $f \to \infty$.
  - Simple pole: $\lim_{z \to c}(z - c)f(z)$ is finite and non-zero.
  - Pole of order $n$: $\lim_{z \to c}(z - c)^n f(z)$ is finite and non-zero.
- **Essential**: behaviour is chaotic; infinitely many negative powers (e.g. $e^{1/z}$ at $0$, $\sin\dfrac{1}{z-a}$ at $z = a$).
- **How to decide** (Laurent series at the point): no negative powers → removable; highest negative power $\dfrac{1}{(z-c)^n}$ → pole of order $n$; infinitely many → essential.
- ⚠️ The note says "multiple poles" for $n > 1$: fine, but the order-$n$ definition holds for every $n \ge 1$ ($n = 1$ is simple), and the limit must be **finite and** non-zero.

### 2.8 Residues
- **Definition (class note):** a complex number proportional to the contour integral of a meromorphic function around an isolated singularity; the **coefficient of $\dfrac{1}{z - z_0}$** in the Laurent series.
- Simple pole: $$\text{Res}(f, z_0) = \lim_{z \to z_0} (z - z_0) f(z)$$
- Simple pole, $f = \dfrac{p(z)}{q(z)}$: $$\text{Res}(f, z_0) = \dfrac{p(z_0)}{q'(z_0)}$$
- Pole of order $n$: $$\text{Res}(f, z_0) = \dfrac{1}{(n-1)!}\lim_{z \to z_0} \dfrac{d^{n-1}}{dz^{n-1}}\left[(z - z_0)^n f(z)\right]$$

### 2.9 Residue Theorem & Contour Integration
- **Residue theorem (class note):** evaluates line integrals of analytic functions over closed curves: $$\oint_C f(z)\,dz = 2\pi i \sum_{k=1}^{n} \text{Res}(f, z_k)$$ summed over the singularities **inside** $C$.
- Method: denominator $= 0$ → keep poles inside $C$ (for $\lvert z \rvert = 2$ keep $\lvert z_k \rvert < 2$) → residues → multiply the sum by $2\pi i$.
- Cauchy's integral formula: $\oint_C \dfrac{f(z)}{z - a}\,dz = 2\pi i\,f(a)$, $\;\oint_C \dfrac{f(z)}{(z - a)^{n+1}}\,dz = \dfrac{2\pi i}{n!} f^{(n)}(a)$.
- No singularity inside $C$ → integral $= 0$ (Cauchy's theorem).

## Part C — Statistics & Probability

### 3.0 Probability Basics
- **Probability (class note):** the likelihood of an event occurring; it quantifies the chance of it happening. $0 \le P(A) \le 1$.
- **Sample space $S$**: the set of all possible outcomes (two coins: $S = \{HH, HT, TH, TT\}$).
- **Event**: a subset of the sample space. **Compound event**: two or more outcomes.
- **Mutually exclusive**: cannot happen simultaneously; $P(A \cap B) = 0$, $P(A \cup B) = P(A) + P(B)$, $P(A/B) = 0$.
- **Independent**: occurrence of one does not affect the other; $P(A \cap B) = P(A)\,P(B)$, $P(A/B) = P(A)$.
- General addition rule: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.
- ⚠️ The note writes $+P(A)P(B)$ for independent events; correct is $P(A \cup B) = P(A) + P(B) - P(A)\,P(B)$.
- **Joint**: $P(A \cap B)$, both together. **Marginal**: one event alone, $P(A) = \sum_B P(A, B)$.
- **Conditional**: $P(A/B) = \dfrac{P(A \cap B)}{P(B)}$, $P(B) > 0$.
- **Probability distribution (class note):** a function giving the likelihood of each value a variable can take.
  - Discrete: Binomial, Geometric, Hypergeometric (also Poisson).
  - Continuous: Uniform, Normal, Exponential.

### 3.1 Binomial Theorem
- $$(a + b)^n = \sum_{r=0}^{n} \binom{n}{r} a^{n-r} b^r, \qquad \binom{n}{r} = \dfrac{n!}{r!\,(n-r)!}$$
- General term: $T_{r+1} = \binom{n}{r} a^{n-r} b^r$.
- $n + 1$ terms; sum of coefficients $= 2^n$; $\binom{n}{r} = \binom{n}{n-r}$.

### 3.2 Dice & Probability Rules
- $P(A) = \dfrac{\text{favourable outcomes}}{\text{total outcomes}}$; $P(A^c) = 1 - P(A)$.
- One die: $n(S) = 6$. Two dice: $n(S) = 36$.
- Two dice, ways to get sum $s$: $6 - \lvert s - 7 \rvert$ (sum $7$ is most likely, $6$ ways).
- "At least one": $P = 1 - P(\text{none})$.

### 3.3 Random Variable, Expectation & Variance
- **PMF (class note):** probability function of a discrete r.v., $p(x)$; $\sum p(x) = 1$.
- **PDF (class note):** probability function of a continuous r.v., $f(x)$; $\int f(x)\,dx = 1$.
- **Expectation** (also population mean / expected value): $$\mu = E(X) = \sum x\,p(x) \quad \text{or} \quad \int x f(x)\,dx$$
- $E(X^2) = \sum x^2 p(x)$ or $\int x^2 f(x)\,dx$.
- ⭐ **Variance**: $$\sigma^2 = \text{Var}(X) = E\left[(X - \mu)^2\right] = E(X^2) - \mu^2$$
- ⭐ **Standard deviation**: $\sigma = \sqrt{E(X^2) - \mu^2}$.
- Properties ($c$ constant; $X$, $Y$ independent):
  - $E(c) = c$, $E(cX) = cE(X)$, $E(X + c) = E(X) + c$, $E(X \pm Y) = E(X) \pm E(Y)$, $E(XY) = E(X)E(Y)$.
  - $\text{Var}(c) = 0$, $\text{Var}(cX) = c^2\,\text{Var}(X)$, $\text{Var}(X + c) = \text{Var}(X)$.
  - $\text{Var}(X \pm Y) = \text{Var}(X) + \text{Var}(Y)$ (always plus).

### 3.4 Binomial Distribution
- Conditions: $n$ fixed trials; two outcomes; constant $p$; independent trials (with replacement).
- $$P(X = x) = \binom{n}{x} p^x q^{n-x}, \qquad q = 1 - p, \quad x = 0, 1, \dots, n$$
- Mean $= np$, Variance $= npq$.
- "Find the distribution": list every $x$, find each $P(X = x)$, check $\sum P = 1$.

### 3.7 Hypergeometric Distribution
- Use when drawing **without replacement** (class note: "Binomial না কারণ Selection Process চলে আসে, তাই Hyper geometric").
- $N$ items, $K$ successes, draw $n$: $$P(X = x) = \dfrac{\binom{K}{x}\binom{N-K}{n-x}}{\binom{N}{n}}$$
- Mean $= \dfrac{nK}{N}$.
- **How to decide**: with replacement / constant $p$ → binomial; without replacement → hypergeometric.

### 3.5 Poisson Distribution
- ⭐⭐ Possible big $\lambda$ question.
- **Definition (class note):** a discrete distribution for the number of occurrences of an event in a fixed interval of time, space or volume, where events occur independently and the average rate $\lambda$ is constant.
- $$P(X = x) = \dfrac{e^{-\lambda}\lambda^x}{x!}, \qquad x = 0, 1, 2, \dots$$
- **Mean = Variance = $\lambda$.**
- Mean outline: $E(X) = \sum x\dfrac{e^{-\lambda}\lambda^x}{x!} = \lambda e^{-\lambda}\sum \dfrac{\lambda^{x-1}}{(x-1)!} = \lambda e^{-\lambda}e^{\lambda} = \lambda$.
- Variance outline: $E[X(X-1)] = \lambda^2$, so $E(X^2) = \lambda^2 + \lambda$ and $\text{Var} = \lambda^2 + \lambda - \lambda^2 = \lambda$.
- Limit of binomial: $n \to \infty$, $p \to 0$, $np = \lambda$ fixed.

### 3.6 Normal (Gaussian) Distribution
- **Definition (class note):** a continuous distribution for many natural phenomena; symmetric bell-shaped curve; the highest point (mean) is the most probable value; probabilities decrease away from the mean.
- $$f(x) = \dfrac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{1}{2}\left(\frac{x - \mu}{\sigma}\right)^2}, \qquad -\infty < x < \infty$$
- ⚠️ The note calls this a "PMF"; it is a **PDF** (continuous variable).
- Mean $= \mu$, Variance $= \sigma^2$; mean = median = mode; total area $= 1$.
- Standardise: $Z = \dfrac{X - \mu}{\sigma} \sim N(0, 1)$; table gives $\Phi(z) = P(Z \le z)$.
- ⭐ "Important" problem type: $P(X > a) = 1 - \Phi\!\left(\dfrac{a - \mu}{\sigma}\right)$; $P(a < X < b) = \Phi(z_b) - \Phi(z_a)$; $P(Z < -a) = 1 - \Phi(a)$.
- ⚠️ The note puts $x$ into $f(x)$ as if it were $P$: that is only the curve's height, **not a probability**. Use $z$ and the Z table.
- Empirical rule: $68.27\%$, $95.45\%$, $99.73\%$ within $\mu \pm \sigma$, $\mu \pm 2\sigma$, $\mu \pm 3\sigma$.
