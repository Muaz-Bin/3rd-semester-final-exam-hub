# Model Answers: Set A (Linear Algebra) + Set D Q1

## A1

**Method:** expand along the column with the most zeros. Column 4 holds $9, 0, 5, 0$, so only 2 terms survive.

1. Signs in column 4 follow $(-1)^{i+4}$: $-,\ +,\ -,\ +$.

$$D = -9\,M_{14} + 0 - 5\,M_{34} + 0$$

2. First minor (delete row 1, column 4). Expand along row 1:

$$M_{14} = \begin{vmatrix} 3 & 5 & -2 \\ 9 & 2 & 8 \\ 5 & 8 & 2 \end{vmatrix}$$

$$M_{14} = 3(2\cdot 2 - 8\cdot 8) - 5(9\cdot 2 - 8\cdot 5) + (-2)(9\cdot 8 - 2\cdot 5)$$

$$M_{14} = 3(-60) - 5(-22) - 2(62) = -180 + 110 - 124 = -194$$

3. Second minor (delete row 3, column 4):

$$M_{34} = \begin{vmatrix} 2 & 1 & 4 \\ 3 & 5 & -2 \\ 5 & 8 & 2 \end{vmatrix}$$

$$M_{34} = 2(5\cdot 2 - (-2)\cdot 8) - 1(3\cdot 2 - (-2)\cdot 5) + 4(3\cdot 8 - 5\cdot 5)$$

$$M_{34} = 2(26) - 1(16) + 4(-1) = 52 - 16 - 4 = 32$$

4. Combine the results:

$$D = -9(-194) - 5(32) = 1746 - 160 = 1586$$

⚠️ Do not forget the sign pattern. The entry $9$ sits at position $(1,4)$, so its sign is $(-1)^{5} = -1$.

**Answer:** $D = 1586$

## A2

1. Coefficient matrix, unknowns and constants:

$$A = \begin{bmatrix} 2 & 1 & 4 \\ 3 & 5 & -2 \\ 9 & 2 & 8 \end{bmatrix},\quad X = \begin{bmatrix} x \\ y \\ z \end{bmatrix},\quad B = \begin{bmatrix} 9 \\ 3 \\ 15 \end{bmatrix}$$

2. Matrix form $AX = B$:

$$\begin{bmatrix} 2 & 1 & 4 \\ 3 & 5 & -2 \\ 9 & 2 & 8 \end{bmatrix} \begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 9 \\ 3 \\ 15 \end{bmatrix}$$

3. Augmented matrix: write the coefficients and the constants together.

$$[A \mid B] = \left[\begin{array}{ccc|c} 2 & 1 & 4 & 9 \\ 3 & 5 & -2 & 3 \\ 9 & 2 & 8 & 15 \end{array}\right]$$

⚠️ Keep each column for one variable. A missing variable gets a $0$, not an empty gap.

💡 Extra (not asked): $|A| = -110 \ne 0$, so there is a unique solution, $x = -\frac{3}{5}$, $y = \frac{9}{5}$, $z = \frac{21}{10}$.

**Answer:** $AX = B$ with $A$, $X$, $B$ as above, and $[A \mid B] = \left[\begin{array}{ccc|c} 2 & 1 & 4 & 9 \\ 3 & 5 & -2 & 3 \\ 9 & 2 & 8 & 15 \end{array}\right]$

## A3

**Method:** write $AX = B$, find $A^{-1} = \dfrac{1}{|A|}\,\text{adj}(A)$, then $X = A^{-1}B$.

$$A = \begin{bmatrix} 1 & 1 & 1 \\ 2 & -1 & 1 \\ 1 & 2 & -1 \end{bmatrix},\quad X = \begin{bmatrix} x \\ y \\ z \end{bmatrix},\quad B = \begin{bmatrix} 6 \\ 3 \\ 2 \end{bmatrix}$$

1. Determinant (expand along row 1):

$$|A| = 1\big((-1)(-1) - 1\cdot 2\big) - 1\big(2(-1) - 1\cdot 1\big) + 1\big(2\cdot 2 - (-1)\cdot 1\big)$$

$$|A| = 1(-1) - 1(-3) + 1(5) = 7 \ne 0$$

So $A^{-1}$ exists.

2. The 9 cofactors, $C_{ij} = (-1)^{i+j} M_{ij}$:

- $C_{11} = +\big((-1)(-1) - 1\cdot 2\big) = -1$
- $C_{12} = -\big(2(-1) - 1\cdot 1\big) = 3$
- $C_{13} = +\big(2\cdot 2 - (-1)\cdot 1\big) = 5$
- $C_{21} = -\big(1(-1) - 1\cdot 2\big) = 3$
- $C_{22} = +\big(1(-1) - 1\cdot 1\big) = -2$
- $C_{23} = -\big(1\cdot 2 - 1\cdot 1\big) = -1$
- $C_{31} = +\big(1\cdot 1 - 1(-1)\big) = 2$
- $C_{32} = -\big(1\cdot 1 - 1\cdot 2\big) = 1$
- $C_{33} = +\big(1(-1) - 1\cdot 2\big) = -3$

3. Cofactor matrix, then transpose it to get the adjoint:

$$C = \begin{bmatrix} -1 & 3 & 5 \\ 3 & -2 & -1 \\ 2 & 1 & -3 \end{bmatrix} \Rightarrow \text{adj}(A) = C^{T} = \begin{bmatrix} -1 & 3 & 2 \\ 3 & -2 & 1 \\ 5 & -1 & -3 \end{bmatrix}$$

4. Inverse:

$$A^{-1} = \dfrac{1}{7}\begin{bmatrix} -1 & 3 & 2 \\ 3 & -2 & 1 \\ 5 & -1 & -3 \end{bmatrix}$$

5. Solve $X = A^{-1}B$:

$$X = \dfrac{1}{7}\begin{bmatrix} -1\cdot 6 + 3\cdot 3 + 2\cdot 2 \\ 3\cdot 6 - 2\cdot 3 + 1\cdot 2 \\ 5\cdot 6 - 1\cdot 3 - 3\cdot 2 \end{bmatrix} = \dfrac{1}{7}\begin{bmatrix} 7 \\ 14 \\ 21 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}$$

6. ✓ Check in the equations: $1 + 2 + 3 = 6$, $2 - 2 + 3 = 3$, $1 + 4 - 3 = 2$.

⚠️ The class note writes $31$ in the third row. It is $30 - 3 - 6 = 21$.

**Answer:** $x = 1,\ y = 2,\ z = 3$

## A4

**Method:** $x_k = \dfrac{|A_k|}{|A|}$, where $A_k$ is $A$ with column $k$ replaced by $B$.

$$A = \begin{bmatrix} 2 & 1 & 1 \\ 3 & 5 & 2 \\ 2 & 1 & 4 \end{bmatrix},\quad B = \begin{bmatrix} 5 \\ 15 \\ 8 \end{bmatrix}$$

1. Main determinant:

$$|A| = 2(5\cdot 4 - 2\cdot 1) - 1(3\cdot 4 - 2\cdot 2) + 1(3\cdot 1 - 5\cdot 2) = 2(18) - 8 - 7 = 21$$

$|A| \ne 0$, so Cramer's rule works.

2. Replace column 1 by $B$:

$$|A_1| = \begin{vmatrix} 5 & 1 & 1 \\ 15 & 5 & 2 \\ 8 & 1 & 4 \end{vmatrix} = 5(20 - 2) - 1(60 - 16) + 1(15 - 40) = 90 - 44 - 25 = 21$$

3. Replace column 2 by $B$:

$$|A_2| = \begin{vmatrix} 2 & 5 & 1 \\ 3 & 15 & 2 \\ 2 & 8 & 4 \end{vmatrix} = 2(60 - 16) - 5(12 - 4) + 1(24 - 30) = 88 - 40 - 6 = 42$$

4. Replace column 3 by $B$:

$$|A_3| = \begin{vmatrix} 2 & 1 & 5 \\ 3 & 5 & 15 \\ 2 & 1 & 8 \end{vmatrix} = 2(40 - 15) - 1(24 - 30) + 5(3 - 10) = 50 + 6 - 35 = 21$$

5. Divide:

$$x_1 = \dfrac{21}{21} = 1,\quad x_2 = \dfrac{42}{21} = 2,\quad x_3 = \dfrac{21}{21} = 1$$

6. ✓ Check: $2 + 2 + 1 = 5$, $3 + 10 + 2 = 15$, $2 + 2 + 4 = 8$.

**Answer:** $(x_1, x_2, x_3) = (1, 2, 1)$

## A5

**Method:** $A^{-1} = \dfrac{1}{|A|}\,\text{adj}(A)$, with $\text{adj}(A) = (\text{cofactor matrix})^{T}$.

1. Determinant (row 1):

$$|A| = 2(20 - 2) - 1(12 - 4) + 1(3 - 10) = 36 - 8 - 7 = 21 \ne 0$$

2. The 9 cofactors:

- $C_{11} = +(5\cdot 4 - 2\cdot 1) = 18$
- $C_{12} = -(3\cdot 4 - 2\cdot 2) = -8$
- $C_{13} = +(3\cdot 1 - 5\cdot 2) = -7$
- $C_{21} = -(1\cdot 4 - 1\cdot 1) = -3$
- $C_{22} = +(2\cdot 4 - 1\cdot 2) = 6$
- $C_{23} = -(2\cdot 1 - 1\cdot 2) = 0$
- $C_{31} = +(1\cdot 2 - 1\cdot 5) = -3$
- $C_{32} = -(2\cdot 2 - 1\cdot 3) = -1$
- $C_{33} = +(2\cdot 5 - 1\cdot 3) = 7$

3. Cofactor matrix and its transpose:

$$C = \begin{bmatrix} 18 & -8 & -7 \\ -3 & 6 & 0 \\ -3 & -1 & 7 \end{bmatrix} \Rightarrow \text{adj}(A) = \begin{bmatrix} 18 & -3 & -3 \\ -8 & 6 & -1 \\ -7 & 0 & 7 \end{bmatrix}$$

4. Inverse:

$$A^{-1} = \dfrac{1}{21}\begin{bmatrix} 18 & -3 & -3 \\ -8 & 6 & -1 \\ -7 & 0 & 7 \end{bmatrix}$$

5. ✓ Check: $A \cdot \text{adj}(A) = 21 I$. For example, row 1 of $A$ times column 1 of adj: $2(18) + 1(-8) + 1(-7) = 21$. Row 1 times column 2: $2(-3) + 1(6) + 1(0) = 0$.

⚠️ Forgetting to transpose is the most common mistake. The class note also writes $\frac{1}{25}$ once; it must be $\frac{1}{21}$.

**Answer:** $A^{-1} = \dfrac{1}{21}\begin{bmatrix} 18 & -3 & -3 \\ -8 & 6 & -1 \\ -7 & 0 & 7 \end{bmatrix}$

## A6

**Definition (class note):** a linear transformation is a special rule, or function, that maps vectors from one space to another. It keeps the origin fixed, keeps grid lines straight, and preserves vector addition and scalar multiplication.

Formally, $T: V \to W$ is linear if, for all vectors $u, v$ and every scalar $c$:

$$T(u + v) = T(u) + T(v) \quad \text{and} \quad T(cu) = c\,T(u)$$

### Part 1: $T(x, y) = (x + y,\ 2x - y)$

Let $u = (x_1, y_1)$, $v = (x_2, y_2)$ and $c$ a scalar.

1. Additivity:

$$T(u + v) = T(x_1 + x_2,\ y_1 + y_2) = \big((x_1 + x_2) + (y_1 + y_2),\ 2(x_1 + x_2) - (y_1 + y_2)\big)$$

$$T(u) + T(v) = (x_1 + y_1,\ 2x_1 - y_1) + (x_2 + y_2,\ 2x_2 - y_2) = \big(x_1 + x_2 + y_1 + y_2,\ 2x_1 + 2x_2 - y_1 - y_2\big)$$

Both are equal, so $T(u + v) = T(u) + T(v)$ ✓

2. Homogeneity:

$$T(cu) = T(cx_1,\ cy_1) = (cx_1 + cy_1,\ 2cx_1 - cy_1) = c\,(x_1 + y_1,\ 2x_1 - y_1) = c\,T(u)$$

So $T(cu) = c\,T(u)$ ✓

Both conditions hold, so $T$ is linear.

### Part 2: $T(x, y) = (x + 1,\ y)$

1. Quick test: $T(0, 0) = (1, 0) \ne (0, 0)$. A linear map must send $0$ to $0$, so $T$ is not linear.

2. Additivity fails in general:

$$T(u + v) = (x_1 + x_2 + 1,\ y_1 + y_2), \quad T(u) + T(v) = (x_1 + x_2 + 2,\ y_1 + y_2)$$

3. Counter-example: $u = (1, 2)$, $v = (3, 4)$.

$$T(u + v) = T(4, 6) = (5, 6), \quad T(u) + T(v) = (2, 2) + (4, 4) = (6, 6) \ne (5, 6)$$

4. Homogeneity also fails: $T(2(1, 2)) = T(2, 4) = (3, 4)$, but $2\,T(1, 2) = (4, 4)$.

⚠️ The constant $+1$ is the red flag.

**Answer:** $T(x, y) = (x + y,\ 2x - y)$ is linear. $T(x, y) = (x + 1,\ y)$ is not linear.

## A7

**Definitions (class note):**
- **Eigenvalue:** a scalar $\lambda$ linked to a matrix. It shows how much an eigenvector is stretched or compressed. The direction stays the same, or is reversed if $\lambda < 0$.
- **Eigenvector:** a non-zero vector $v$ that changes only in magnitude, not direction, when multiplied by $A$.

$$Av = \lambda v, \quad v \ne 0$$

1. Characteristic equation:

$$|A - \lambda I| = \begin{vmatrix} 1 - \lambda & 2 \\ 5 & 4 - \lambda \end{vmatrix} = (1 - \lambda)(4 - \lambda) - 10 = 0$$

$$\lambda^2 - 5\lambda + 4 - 10 = \lambda^2 - 5\lambda - 6 = (\lambda - 6)(\lambda + 1) = 0$$

So $\lambda = 6$ or $\lambda = -1$.

2. For $\lambda = 6$:

$$(A - 6I)v = \begin{bmatrix} -5 & 2 \\ 5 & -2 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$$

- Row 1: $-5x + 2y = 0$. Row 2 is the same equation.
- So $y = \frac{5}{2}x$. Take $x = 2$, then $y = 5$.
- $v_1 = (2, 5)$.
- ✓ $A v_1 = (1\cdot 2 + 2\cdot 5,\ 5\cdot 2 + 4\cdot 5) = (12, 30) = 6(2, 5)$

3. For $\lambda = -1$:

$$(A + I)v = \begin{bmatrix} 2 & 2 \\ 5 & 5 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$$

- Row 1: $2x + 2y = 0$, so $y = -x$. Take $x = 1$.
- $v_2 = (1, -1)$.
- ✓ $A v_2 = (1 - 2,\ 5 - 4) = (-1, 1) = -1\,(1, -1)$

4. ✓ Sum $6 + (-1) = 5 = 1 + 4 = \text{trace}$. Product $6(-1) = -6 = 4 - 10 = |A|$.

**Answer:** $\lambda = 6$ with $v = k(2, 5)$, and $\lambda = -1$ with $v = k(1, -1)$, $k \ne 0$.

## A8

1. Write $A - \lambda I$ (subtract $\lambda$ on the diagonal only):

$$A - \lambda I = \begin{bmatrix} 5 - \lambda & 2 & 0 \\ 2 & 5 - \lambda & 0 \\ -3 & 4 & 6 - \lambda \end{bmatrix}$$

2. Expand along column 3 (two zeros). Only the $(3,3)$ entry survives, sign $+$:

$$|A - \lambda I| = (6 - \lambda)\begin{vmatrix} 5 - \lambda & 2 \\ 2 & 5 - \lambda \end{vmatrix} = (6 - \lambda)\big[(5 - \lambda)^2 - 4\big]$$

3. Factorise:

$$(5 - \lambda)^2 - 4 = \lambda^2 - 10\lambda + 21 = (\lambda - 7)(\lambda - 3)$$

$$|A - \lambda I| = (6 - \lambda)(\lambda - 7)(\lambda - 3) = 0 \Rightarrow \lambda = 6,\ 7,\ 3$$

4. For $\lambda = 6$:

$$A - 6I = \begin{bmatrix} -1 & 2 & 0 \\ 2 & -1 & 0 \\ -3 & 4 & 0 \end{bmatrix}$$

- Row 1: $-x + 2y = 0 \Rightarrow x = 2y$
- Row 2: $2x - y = 0 \Rightarrow 4y - y = 3y = 0 \Rightarrow y = 0$, so $x = 0$
- Row 3: $-3(0) + 4(0) + 0\cdot z = 0$ holds for every $z$, so **$z$ is free**. Take $z = 1$.
- $v_1 = (0, 0, 1)$
- ✓ $A v_1 = (0, 0, 6) = 6(0, 0, 1)$

5. For $\lambda = 7$:

$$A - 7I = \begin{bmatrix} -2 & 2 & 0 \\ 2 & -2 & 0 \\ -3 & 4 & -1 \end{bmatrix}$$

- Row 1: $-2x + 2y = 0 \Rightarrow y = x$ (row 2 is the same)
- Row 3: $-3x + 4y - z = 0 \Rightarrow -3x + 4x - z = 0 \Rightarrow z = x$
- $x$ is free. Take $x = 1$.
- $v_2 = (1, 1, 1)$
- ✓ $A v_2 = (5 + 2,\ 2 + 5,\ -3 + 4 + 6) = (7, 7, 7) = 7(1, 1, 1)$

6. For $\lambda = 3$:

$$A - 3I = \begin{bmatrix} 2 & 2 & 0 \\ 2 & 2 & 0 \\ -3 & 4 & 3 \end{bmatrix}$$

- Row 1: $2x + 2y = 0 \Rightarrow y = -x$ (row 2 is the same)
- Row 3: $-3x + 4y + 3z = 0 \Rightarrow -3x - 4x + 3z = 0 \Rightarrow z = \frac{7}{3}x$
- $x$ is free. Take $x = 3$ to clear the fraction.
- $v_3 = (3, -3, 7)$
- ✓ $A v_3 = (15 - 6,\ 6 - 15,\ -9 - 12 + 42) = (9, -9, 21) = 3(3, -3, 7)$

7. ✓ Sum $6 + 7 + 3 = 16 = 5 + 5 + 6 = \text{trace}$. Product $6\cdot 7\cdot 3 = 126 = |A|$.

⚠️ **Mistake in the class note:** for $\lambda = 6$ and $\lambda = 3$ the note concludes $v = (0, 0, 0)$. That is impossible: an eigenvector can never be the zero vector. The note forgot that $z$ is free. The note also writes $5 - \lambda$ instead of $6 - \lambda$ in the bottom-right corner.

**Answer:** $\lambda = 6,\ 7,\ 3$ with eigenvectors $v_1 = (0, 0, 1)$, $v_2 = (1, 1, 1)$, $v_3 = (3, -3, 7)$ (any non-zero multiples).

## A9

1. Characteristic determinant, expanded along row 1:

$$|A - \lambda I| = \begin{vmatrix} 2 - \lambda & 2 & 2 \\ 2 & 2 - \lambda & 2 \\ 2 & 2 & 2 - \lambda \end{vmatrix}$$

$$= (2 - \lambda)\big[(2 - \lambda)^2 - 4\big] - 2\big[2(2 - \lambda) - 4\big] + 2\big[4 - 2(2 - \lambda)\big]$$

2. Simplify each bracket:

- $(2 - \lambda)^2 - 4 = \lambda^2 - 4\lambda = \lambda(\lambda - 4)$
- $2(2 - \lambda) - 4 = -2\lambda$
- $4 - 2(2 - \lambda) = 2\lambda$

$$|A - \lambda I| = (2 - \lambda)\lambda(\lambda - 4) + 4\lambda + 4\lambda = \lambda\big[(2 - \lambda)(\lambda - 4) + 8\big]$$

$$= \lambda\big[-\lambda^2 + 6\lambda - 8 + 8\big] = -\lambda^2(\lambda - 6)$$

3. Set it to zero:

$$-\lambda^2(\lambda - 6) = 0 \Rightarrow \lambda = 6,\ 0,\ 0$$

4. For $\lambda = 6$:

$$A - 6I = \begin{bmatrix} -4 & 2 & 2 \\ 2 & -4 & 2 \\ 2 & 2 & -4 \end{bmatrix}$$

- Row 1 $\div 2$: $-2x + y + z = 0$
- Row 2 $\div 2$: $x - 2y + z = 0$
- Subtract: $-3x + 3y = 0 \Rightarrow y = x$. Then $z = 2x - y = x$.
- $x$ is free. Take $x = 1$: $v_1 = (1, 1, 1)$
- ✓ $A v_1 = (6, 6, 6) = 6(1, 1, 1)$

5. For $\lambda = 0$: solve $Av = 0$.

- Every row gives $2x + 2y + 2z = 0 \Rightarrow x + y + z = 0$
- Two free variables, $y$ and $z$: $x = -y - z$

$$v = y\begin{bmatrix} -1 \\ 1 \\ 0 \end{bmatrix} + z\begin{bmatrix} -1 \\ 0 \\ 1 \end{bmatrix}$$

- Two independent eigenvectors, for example $v_2 = (1, -1, 0)$ and $v_3 = (1, 0, -1)$
- ✓ $A v_2 = (0, 0, 0) = 0\cdot v_2$ and $A v_3 = (0, 0, 0)$

6. ✓ Sum $6 + 0 + 0 = 6 = \text{trace}$. Product $0 = |A|$ (all rows equal).

💡 Shortcut: all rows are equal, so the rank is 1. That gives two zero eigenvalues, and the third is the trace, $6$.

**Answer:** $\lambda = 6$ with $v = (1, 1, 1)$; $\lambda = 0$ (twice) with $v = (1, -1, 0)$ and $(1, 0, -1)$, or any non-zero vector with $x + y + z = 0$.

## D1

### (a) Eigenvalues and eigenvectors of $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$

1. Characteristic equation:

$$|A - \lambda I| = \begin{vmatrix} 4 - \lambda & 1 \\ 2 & 3 - \lambda \end{vmatrix} = (4 - \lambda)(3 - \lambda) - 2 = 0$$

$$\lambda^2 - 7\lambda + 12 - 2 = \lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2) = 0$$

So $\lambda = 5$ or $\lambda = 2$.

2. For $\lambda = 5$:

$$(A - 5I)v = \begin{bmatrix} -1 & 1 \\ 2 & -2 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$$

- Row 1: $-x + y = 0 \Rightarrow y = x$. Take $x = 1$.
- $v_1 = (1, 1)$
- ✓ $A v_1 = (4 + 1,\ 2 + 3) = (5, 5) = 5(1, 1)$

3. For $\lambda = 2$:

$$(A - 2I)v = \begin{bmatrix} 2 & 1 \\ 2 & 1 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$$

- Row 1: $2x + y = 0 \Rightarrow y = -2x$. Take $x = 1$.
- $v_2 = (1, -2)$
- ✓ $A v_2 = (4 - 2,\ 2 - 6) = (2, -4) = 2(1, -2)$

4. Checks asked in the question:

$$\lambda_1 + \lambda_2 = 5 + 2 = 7 = 4 + 3 = \text{trace}(A)$$

$$\lambda_1 \lambda_2 = 5 \cdot 2 = 10 = 4\cdot 3 - 1\cdot 2 = |A|$$

**Answer (a):** $\lambda = 5$ with $v = (1, 1)$, and $\lambda = 2$ with $v = (1, -2)$. Sum $= 7 =$ trace ✓, product $= 10 = |A|$ ✓.

### (b) Which is linear? $T_1(x, y) = (2x + 3y,\ x - y)$, $T_2(x, y) = (xy,\ x)$

$T$ is linear if $T(u + v) = T(u) + T(v)$ and $T(cu) = c\,T(u)$. Let $u = (x_1, y_1)$, $v = (x_2, y_2)$.

**$T_1$:**

1. Additivity:

$$T_1(u + v) = \big(2(x_1 + x_2) + 3(y_1 + y_2),\ (x_1 + x_2) - (y_1 + y_2)\big)$$

$$T_1(u) + T_1(v) = (2x_1 + 3y_1 + 2x_2 + 3y_2,\ x_1 - y_1 + x_2 - y_2)$$

These are equal ✓

2. Homogeneity:

$$T_1(cu) = (2cx_1 + 3cy_1,\ cx_1 - cy_1) = c\,(2x_1 + 3y_1,\ x_1 - y_1) = c\,T_1(u)$$

✓ So $T_1$ is linear.

**$T_2$:**

1. $T_2(0, 0) = (0, 0)$, so the quick test passes. We must check the rules.

2. Homogeneity:

$$T_2(cu) = \big((cx_1)(cy_1),\ cx_1\big) = (c^2 x_1 y_1,\ cx_1), \quad c\,T_2(u) = (c\,x_1 y_1,\ cx_1)$$

These differ whenever $c^2 \ne c$ and $x_1 y_1 \ne 0$.

3. Counter-example: $u = (1, 1)$, $c = 2$.

$$T_2(2, 2) = (4, 2), \quad 2\,T_2(1, 1) = 2(1, 1) = (2, 2) \ne (4, 2)$$

4. Additivity also fails: $u = (1, 0)$, $v = (0, 1)$.

$$T_2(1, 1) = (1, 1), \quad T_2(1, 0) + T_2(0, 1) = (0, 1) + (0, 0) = (0, 1) \ne (1, 1)$$

⚠️ The product $xy$ is the red flag. $T(0) = 0$ alone does not prove a map is linear.

**Answer (b):** $T_1$ is linear. $T_2$ is not linear (counter-example: $T_2(2, 2) = (4, 2) \ne 2\,T_2(1, 1) = (2, 2)$).
