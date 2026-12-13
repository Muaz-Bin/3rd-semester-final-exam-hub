## 1.1

**Evaluate $D = \begin{vmatrix} 1 & 0 & 2 & 0 \\ 3 & 1 & 0 & 2 \\ 0 & 2 & 1 & 0 \\ 1 & 0 & 3 & 1 \end{vmatrix}$.**

**Method:** expand along the column with the most zeros. Column 2 holds $0, 1, 2, 0$.

1. Only positions $(2,2)$ and $(3,2)$ are non-zero. Signs: $(-1)^{2+2} = +1$ and $(-1)^{3+2} = -1$. $$D = +1\cdot M_{22} - 2\cdot M_{32}$$
2. $M_{22}$ (delete row 2, column 2): $$M_{22} = \begin{vmatrix} 1 & 2 & 0 \\ 0 & 1 & 0 \\ 1 & 3 & 1 \end{vmatrix} = 1(1 - 0) - 2(0 - 0) + 0 = 1$$
3. $M_{32}$ (delete row 3, column 2): $$M_{32} = \begin{vmatrix} 1 & 2 & 0 \\ 3 & 0 & 2 \\ 1 & 3 & 1 \end{vmatrix} = 1(0 - 6) - 2(3 - 2) + 0 = -6 - 2 = -8$$
4. Combine: $$D = 1(1) - 2(-8) = 1 + 16 = 17$$

**Answer:** $D = 17$

## 1.2

**Write the augmented matrix and the matrix form of $x + y + 2z = 1$, $2x - y + z = 2$, $3x + 2y - z = 9$, then solve it by row reduction.**

1. Matrix form $AX = B$: $$\begin{bmatrix} 1 & 1 & 2 \\ 2 & -1 & 1 \\ 3 & 2 & -1 \end{bmatrix}\begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ 9 \end{bmatrix}$$
2. Augmented matrix: $$[A \mid B] = \left[\begin{array}{ccc|c} 1 & 1 & 2 & 1 \\ 2 & -1 & 1 & 2 \\ 3 & 2 & -1 & 9 \end{array}\right]$$
3. $R_2 \to R_2 - 2R_1$ and $R_3 \to R_3 - 3R_1$: $$\left[\begin{array}{ccc|c} 1 & 1 & 2 & 1 \\ 0 & -3 & -3 & 0 \\ 0 & -1 & -7 & 6 \end{array}\right]$$
4. $R_2 \to -\frac{1}{3}R_2$: $$\left[\begin{array}{ccc|c} 1 & 1 & 2 & 1 \\ 0 & 1 & 1 & 0 \\ 0 & -1 & -7 & 6 \end{array}\right]$$
5. $R_3 \to R_3 + R_2$: $$\left[\begin{array}{ccc|c} 1 & 1 & 2 & 1 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & -6 & 6 \end{array}\right]$$
6. Back-substitute: $-6z = 6 \Rightarrow z = -1$. Then $y + z = 0 \Rightarrow y = 1$. Then $x + y + 2z = 1 \Rightarrow x = 1 - 1 + 2 = 2$.
7. ✓ Check in equation 3: $3(2) + 2(1) - (-1) = 9$.

**Answer:** $x = 2$, $y = 1$, $z = -1$

## 1.3

**Find $A^{-1}$ for $A = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 1 & 4 \\ 5 & 6 & 0 \end{bmatrix}$ and use it to solve $x + 2y + 3z = 5$, $y + 4z = 7$, $5x + 6y = -1$.**

1. $$\lvert A \rvert = 1(0 - 24) - 2(0 - 20) + 3(0 - 5) = -24 + 40 - 15 = 1$$ Not zero, so $A^{-1}$ exists.
2. Cofactors:
   - Row 1: $C_{11} = +(0 - 24) = -24$, $C_{12} = -(0 - 20) = 20$, $C_{13} = +(0 - 5) = -5$
   - Row 2: $C_{21} = -(0 - 18) = 18$, $C_{22} = +(0 - 15) = -15$, $C_{23} = -(6 - 10) = 4$
   - Row 3: $C_{31} = +(8 - 3) = 5$, $C_{32} = -(4 - 0) = -4$, $C_{33} = +(1 - 0) = 1$
3. Cofactor matrix, then transpose: $$\begin{bmatrix} -24 & 20 & -5 \\ 18 & -15 & 4 \\ 5 & -4 & 1 \end{bmatrix} \Rightarrow \text{adj}(A) = \begin{bmatrix} -24 & 18 & 5 \\ 20 & -15 & -4 \\ -5 & 4 & 1 \end{bmatrix}$$
4. $$A^{-1} = \dfrac{1}{1}\,\text{adj}(A) = \begin{bmatrix} -24 & 18 & 5 \\ 20 & -15 & -4 \\ -5 & 4 & 1 \end{bmatrix}$$
5. $X = A^{-1}B$ with $B = \begin{bmatrix} 5 \\ 7 \\ -1 \end{bmatrix}$: $$X = \begin{bmatrix} -120 + 126 - 5 \\ 100 - 105 + 4 \\ -25 + 28 - 1 \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \\ 2 \end{bmatrix}$$
6. ✓ Check in equation 1: $1 + 2(-1) + 3(2) = 5$.

**Answer:** $A^{-1} = \begin{bmatrix} -24 & 18 & 5 \\ 20 & -15 & -4 \\ -5 & 4 & 1 \end{bmatrix}$, and $x = 1$, $y = -1$, $z = 2$

## 1.4

**Solve $3x + y - z = 4$, $x + 2y + z = 1$, $2x - y + 3z = 8$ by Cramer's rule.**

1. $$\lvert A \rvert = \begin{vmatrix} 3 & 1 & -1 \\ 1 & 2 & 1 \\ 2 & -1 & 3 \end{vmatrix} = 3(6 + 1) - 1(3 - 2) + (-1)(-1 - 4) = 21 - 1 + 5 = 25$$
2. Replace column 1 by $B$: $$\lvert A_x \rvert = \begin{vmatrix} 4 & 1 & -1 \\ 1 & 2 & 1 \\ 8 & -1 & 3 \end{vmatrix} = 4(6 + 1) - 1(3 - 8) + (-1)(-1 - 16) = 28 + 5 + 17 = 50$$
3. Replace column 2 by $B$: $$\lvert A_y \rvert = \begin{vmatrix} 3 & 4 & -1 \\ 1 & 1 & 1 \\ 2 & 8 & 3 \end{vmatrix} = 3(3 - 8) - 4(3 - 2) + (-1)(8 - 2) = -15 - 4 - 6 = -25$$
4. Replace column 3 by $B$: $$\lvert A_z \rvert = \begin{vmatrix} 3 & 1 & 4 \\ 1 & 2 & 1 \\ 2 & -1 & 8 \end{vmatrix} = 3(16 + 1) - 1(8 - 2) + 4(-1 - 4) = 51 - 6 - 20 = 25$$
5. $$x = \dfrac{50}{25} = 2, \quad y = \dfrac{-25}{25} = -1, \quad z = \dfrac{25}{25} = 1$$
6. ✓ Check in equation 3: $2(2) - (-1) + 3(1) = 8$.

**Answer:** $x = 2$, $y = -1$, $z = 1$

## 1.5

**Which of these is a linear transformation? (a) $T(x, y, z) = (x + 2z,\ y - z)$ (b) $S(x, y) = (x,\ y^2)$. Justify.**

**(a)**
1. $T(0, 0, 0) = (0, 0)$ ✓
2. Additivity, with $u = (x_1, y_1, z_1)$ and $v = (x_2, y_2, z_2)$: $$T(u + v) = \big(x_1 + x_2 + 2(z_1 + z_2),\ y_1 + y_2 - (z_1 + z_2)\big)$$ $$= (x_1 + 2z_1,\ y_1 - z_1) + (x_2 + 2z_2,\ y_2 - z_2) = T(u) + T(v)$$ ✓
3. Homogeneity: $$T(cu) = (cx_1 + 2cz_1,\ cy_1 - cz_1) = c\,(x_1 + 2z_1,\ y_1 - z_1) = c\,T(u)$$ ✓

So $T$ **is** linear.

**(b)**
1. $S(0, 0) = (0, 0)$, so the first test passes. Keep checking.
2. The $y^2$ is a red flag. Test homogeneity with $u = (0, 1)$ and $c = 2$: $$S(2u) = S(0, 2) = (0, 4), \quad 2\,S(u) = 2(0, 1) = (0, 2)$$
3. $(0, 4) \neq (0, 2)$, so $S(cu) \neq c\,S(u)$.

So $S$ is **not** linear.

⚠️ Passing $T(0) = 0$ does not prove linearity. You still need both rules.

**Answer:** (a) linear; (b) not linear (counter-example $S(0,2) = (0,4) \neq 2\,S(0,1) = (0,2)$)

## 1.6

**Find the eigenvalues and eigenvectors of $A = \begin{bmatrix} 1 & 1 & -2 \\ -1 & 2 & 1 \\ 0 & 1 & -1 \end{bmatrix}$.**

1. $$A - \lambda I = \begin{bmatrix} 1 - \lambda & 1 & -2 \\ -1 & 2 - \lambda & 1 \\ 0 & 1 & -1 - \lambda \end{bmatrix}$$
2. Expand along row 3 (it has a zero). Signs for row 3: $+\,-\,+$. $$\det(A - \lambda I) = -1\cdot\begin{vmatrix} 1 - \lambda & -2 \\ -1 & 1 \end{vmatrix} + (-1 - \lambda)\begin{vmatrix} 1 - \lambda & 1 \\ -1 & 2 - \lambda \end{vmatrix}$$
3. The two minors: $$\begin{vmatrix} 1 - \lambda & -2 \\ -1 & 1 \end{vmatrix} = (1 - \lambda) - 2 = -(1 + \lambda), \quad \begin{vmatrix} 1 - \lambda & 1 \\ -1 & 2 - \lambda \end{vmatrix} = (1 - \lambda)(2 - \lambda) + 1 = \lambda^2 - 3\lambda + 3$$
4. So $$\det(A - \lambda I) = (1 + \lambda) - (1 + \lambda)(\lambda^2 - 3\lambda + 3) = (1 + \lambda)(-\lambda^2 + 3\lambda - 2) = -(\lambda + 1)(\lambda - 1)(\lambda - 2)$$
5. $\det(A - \lambda I) = 0 \Rightarrow \lambda = -1, 1, 2$.
6. **$\lambda = 2$:** $$A - 2I = \begin{bmatrix} -1 & 1 & -2 \\ -1 & 0 & 1 \\ 0 & 1 & -3 \end{bmatrix}$$ Row 2: $-x + z = 0 \Rightarrow x = z$. Row 3: $y - 3z = 0 \Rightarrow y = 3z$. Take $z = 1$: $v_1 = \begin{bmatrix} 1 \\ 3 \\ 1 \end{bmatrix}$. (Row 1: $-1 + 3 - 2 = 0$ ✓)
7. **$\lambda = 1$:** $$A - I = \begin{bmatrix} 0 & 1 & -2 \\ -1 & 1 & 1 \\ 0 & 1 & -2 \end{bmatrix}$$ Row 1: $y = 2z$. Row 2: $-x + y + z = 0 \Rightarrow x = 3z$. Take $z = 1$: $v_2 = \begin{bmatrix} 3 \\ 2 \\ 1 \end{bmatrix}$.
8. **$\lambda = -1$:** $$A + I = \begin{bmatrix} 2 & 1 & -2 \\ -1 & 3 & 1 \\ 0 & 1 & 0 \end{bmatrix}$$ Row 3: $y = 0$. Row 1: $2x - 2z = 0 \Rightarrow x = z$. Take $z = 1$: $v_3 = \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}$.
9. ✓ Checks: $Av_1 = \begin{bmatrix} 2 \\ 6 \\ 2 \end{bmatrix} = 2v_1$, $Av_2 = \begin{bmatrix} 3 \\ 2 \\ 1 \end{bmatrix} = 1\cdot v_2$, $Av_3 = \begin{bmatrix} -1 \\ 0 \\ -1 \end{bmatrix} = -1\cdot v_3$. Trace: $2 + 1 - 1 = 2 = 1 + 2 - 1$. Product: $2 \cdot 1 \cdot (-1) = -2 = \lvert A \rvert$.

**Answer:** $\lambda = 2$, $v = (1, 3, 1)$; $\lambda = 1$, $v = (3, 2, 1)$; $\lambda = -1$, $v = (1, 0, 1)$
