## 1.1

**মান বের করো $D = \begin{vmatrix} 1 & 0 & 2 & 0 \\ 3 & 1 & 0 & 2 \\ 0 & 2 & 1 & 0 \\ 1 & 0 & 3 & 1 \end{vmatrix}$।**

**Method:** সবচেয়ে বেশি zero যে column-এ, সেটা ধরে expand করো। Column 2-এ আছে $0, 1, 2, 0$।

1. শুধু position $(2,2)$ আর $(3,2)$ non-zero। Sign: $(-1)^{2+2} = +1$ আর $(-1)^{3+2} = -1$। $$D = +1\cdot M_{22} - 2\cdot M_{32}$$
2. $M_{22}$ (row 2, column 2 বাদ): $$M_{22} = \begin{vmatrix} 1 & 2 & 0 \\ 0 & 1 & 0 \\ 1 & 3 & 1 \end{vmatrix} = 1(1 - 0) - 2(0 - 0) + 0 = 1$$
3. $M_{32}$ (row 3, column 2 বাদ): $$M_{32} = \begin{vmatrix} 1 & 2 & 0 \\ 3 & 0 & 2 \\ 1 & 3 & 1 \end{vmatrix} = 1(0 - 6) - 2(3 - 2) + 0 = -6 - 2 = -8$$
4. Combine করো: $$D = 1(1) - 2(-8) = 1 + 16 = 17$$

**উত্তর:** $D = 17$

## 1.2

**$x + y + 2z = 1$, $2x - y + z = 2$, $3x + 2y - z = 9$-এর augmented matrix আর matrix form লেখো, তারপর row reduction দিয়ে solve করো।**

1. Matrix form $AX = B$: $$\begin{bmatrix} 1 & 1 & 2 \\ 2 & -1 & 1 \\ 3 & 2 & -1 \end{bmatrix}\begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ 9 \end{bmatrix}$$
2. Augmented matrix: $$[A \mid B] = \left[\begin{array}{ccc|c} 1 & 1 & 2 & 1 \\ 2 & -1 & 1 & 2 \\ 3 & 2 & -1 & 9 \end{array}\right]$$
3. $R_2 \to R_2 - 2R_1$ আর $R_3 \to R_3 - 3R_1$: $$\left[\begin{array}{ccc|c} 1 & 1 & 2 & 1 \\ 0 & -3 & -3 & 0 \\ 0 & -1 & -7 & 6 \end{array}\right]$$
4. $R_2 \to -\frac{1}{3}R_2$: $$\left[\begin{array}{ccc|c} 1 & 1 & 2 & 1 \\ 0 & 1 & 1 & 0 \\ 0 & -1 & -7 & 6 \end{array}\right]$$
5. $R_3 \to R_3 + R_2$: $$\left[\begin{array}{ccc|c} 1 & 1 & 2 & 1 \\ 0 & 1 & 1 & 0 \\ 0 & 0 & -6 & 6 \end{array}\right]$$
6. Back-substitute করো: $-6z = 6 \Rightarrow z = -1$। তারপর $y + z = 0 \Rightarrow y = 1$। তারপর $x + y + 2z = 1 \Rightarrow x = 1 - 1 + 2 = 2$।
7. ✓ Equation 3-এ check: $3(2) + 2(1) - (-1) = 9$।

**উত্তর:** $x = 2$, $y = 1$, $z = -1$

## 1.3

**$A^{-1}$ বের করো, যেখানে $A = \begin{bmatrix} 1 & 2 & 3 \\ 0 & 1 & 4 \\ 5 & 6 & 0 \end{bmatrix}$, আর সেটা দিয়ে $x + 2y + 3z = 5$, $y + 4z = 7$, $5x + 6y = -1$ solve করো।**

1. $$\lvert A \rvert = 1(0 - 24) - 2(0 - 20) + 3(0 - 5) = -24 + 40 - 15 = 1$$ Zero না, তাই $A^{-1}$ আছে।
2. Cofactor:
   - Row 1: $C_{11} = +(0 - 24) = -24$, $C_{12} = -(0 - 20) = 20$, $C_{13} = +(0 - 5) = -5$
   - Row 2: $C_{21} = -(0 - 18) = 18$, $C_{22} = +(0 - 15) = -15$, $C_{23} = -(6 - 10) = 4$
   - Row 3: $C_{31} = +(8 - 3) = 5$, $C_{32} = -(4 - 0) = -4$, $C_{33} = +(1 - 0) = 1$
3. Cofactor matrix, তারপর transpose: $$\begin{bmatrix} -24 & 20 & -5 \\ 18 & -15 & 4 \\ 5 & -4 & 1 \end{bmatrix} \Rightarrow \text{adj}(A) = \begin{bmatrix} -24 & 18 & 5 \\ 20 & -15 & -4 \\ -5 & 4 & 1 \end{bmatrix}$$
4. $$A^{-1} = \dfrac{1}{1}\,\text{adj}(A) = \begin{bmatrix} -24 & 18 & 5 \\ 20 & -15 & -4 \\ -5 & 4 & 1 \end{bmatrix}$$
5. $X = A^{-1}B$, যেখানে $B = \begin{bmatrix} 5 \\ 7 \\ -1 \end{bmatrix}$: $$X = \begin{bmatrix} -120 + 126 - 5 \\ 100 - 105 + 4 \\ -25 + 28 - 1 \end{bmatrix} = \begin{bmatrix} 1 \\ -1 \\ 2 \end{bmatrix}$$
6. ✓ Equation 1-এ check: $1 + 2(-1) + 3(2) = 5$।

**উত্তর:** $A^{-1} = \begin{bmatrix} -24 & 18 & 5 \\ 20 & -15 & -4 \\ -5 & 4 & 1 \end{bmatrix}$, আর $x = 1$, $y = -1$, $z = 2$

## 1.4

**Cramer's rule দিয়ে $3x + y - z = 4$, $x + 2y + z = 1$, $2x - y + 3z = 8$ solve করো।**

1. $$\lvert A \rvert = \begin{vmatrix} 3 & 1 & -1 \\ 1 & 2 & 1 \\ 2 & -1 & 3 \end{vmatrix} = 3(6 + 1) - 1(3 - 2) + (-1)(-1 - 4) = 21 - 1 + 5 = 25$$
2. Column 1-এর জায়গায় $B$ বসাও: $$\lvert A_x \rvert = \begin{vmatrix} 4 & 1 & -1 \\ 1 & 2 & 1 \\ 8 & -1 & 3 \end{vmatrix} = 4(6 + 1) - 1(3 - 8) + (-1)(-1 - 16) = 28 + 5 + 17 = 50$$
3. Column 2-এর জায়গায় $B$ বসাও: $$\lvert A_y \rvert = \begin{vmatrix} 3 & 4 & -1 \\ 1 & 1 & 1 \\ 2 & 8 & 3 \end{vmatrix} = 3(3 - 8) - 4(3 - 2) + (-1)(8 - 2) = -15 - 4 - 6 = -25$$
4. Column 3-এর জায়গায় $B$ বসাও: $$\lvert A_z \rvert = \begin{vmatrix} 3 & 1 & 4 \\ 1 & 2 & 1 \\ 2 & -1 & 8 \end{vmatrix} = 3(16 + 1) - 1(8 - 2) + 4(-1 - 4) = 51 - 6 - 20 = 25$$
5. $$x = \dfrac{50}{25} = 2, \quad y = \dfrac{-25}{25} = -1, \quad z = \dfrac{25}{25} = 1$$
6. ✓ Equation 3-এ check: $2(2) - (-1) + 3(1) = 8$।

**উত্তর:** $x = 2$, $y = -1$, $z = 1$

## 1.5

**এগুলোর মধ্যে কোনটা linear transformation? (a) $T(x, y, z) = (x + 2z,\ y - z)$ (b) $S(x, y) = (x,\ y^2)$। কারণ দেখাও।**

**(a)**
1. $T(0, 0, 0) = (0, 0)$ ✓
2. Additivity, $u = (x_1, y_1, z_1)$ আর $v = (x_2, y_2, z_2)$ নিয়ে: $$T(u + v) = \big(x_1 + x_2 + 2(z_1 + z_2),\ y_1 + y_2 - (z_1 + z_2)\big)$$ $$= (x_1 + 2z_1,\ y_1 - z_1) + (x_2 + 2z_2,\ y_2 - z_2) = T(u) + T(v)$$ ✓
3. Homogeneity: $$T(cu) = (cx_1 + 2cz_1,\ cy_1 - cz_1) = c\,(x_1 + 2z_1,\ y_1 - z_1) = c\,T(u)$$ ✓

তাই $T$ linear **হয়**।

**(b)**
1. $S(0, 0) = (0, 0)$, তাই প্রথম test pass। Check চালিয়ে যাও।
2. $y^2$ একটা red flag। $u = (0, 1)$ আর $c = 2$ নিয়ে homogeneity test করো: $$S(2u) = S(0, 2) = (0, 4), \quad 2\,S(u) = 2(0, 1) = (0, 2)$$
3. $(0, 4) \neq (0, 2)$, তাই $S(cu) \neq c\,S(u)$।

তাই $S$ linear **না**।

⚠️ $T(0) = 0$ pass করলেই linearity prove হয় না। দুটো rule-ই check করতে হবে।

**উত্তর:** (a) linear; (b) linear না (counter-example $S(0,2) = (0,4) \neq 2\,S(0,1) = (0,2)$)

## 1.6

**$A = \begin{bmatrix} 1 & 1 & -2 \\ -1 & 2 & 1 \\ 0 & 1 & -1 \end{bmatrix}$-এর eigenvalue আর eigenvector বের করো।**

1. $$A - \lambda I = \begin{bmatrix} 1 - \lambda & 1 & -2 \\ -1 & 2 - \lambda & 1 \\ 0 & 1 & -1 - \lambda \end{bmatrix}$$
2. Row 3 ধরে expand করো (এতে একটা zero আছে)। Row 3-এর sign: $+\,-\,+$। $$\det(A - \lambda I) = -1\cdot\begin{vmatrix} 1 - \lambda & -2 \\ -1 & 1 \end{vmatrix} + (-1 - \lambda)\begin{vmatrix} 1 - \lambda & 1 \\ -1 & 2 - \lambda \end{vmatrix}$$
3. দুটো minor: $$\begin{vmatrix} 1 - \lambda & -2 \\ -1 & 1 \end{vmatrix} = (1 - \lambda) - 2 = -(1 + \lambda), \quad \begin{vmatrix} 1 - \lambda & 1 \\ -1 & 2 - \lambda \end{vmatrix} = (1 - \lambda)(2 - \lambda) + 1 = \lambda^2 - 3\lambda + 3$$
4. তাহলে $$\det(A - \lambda I) = (1 + \lambda) - (1 + \lambda)(\lambda^2 - 3\lambda + 3) = (1 + \lambda)(-\lambda^2 + 3\lambda - 2) = -(\lambda + 1)(\lambda - 1)(\lambda - 2)$$
5. $\det(A - \lambda I) = 0 \Rightarrow \lambda = -1, 1, 2$।
6. **$\lambda = 2$:** $$A - 2I = \begin{bmatrix} -1 & 1 & -2 \\ -1 & 0 & 1 \\ 0 & 1 & -3 \end{bmatrix}$$ Row 2: $-x + z = 0 \Rightarrow x = z$। Row 3: $y - 3z = 0 \Rightarrow y = 3z$। $z = 1$ ধরো: $v_1 = \begin{bmatrix} 1 \\ 3 \\ 1 \end{bmatrix}$। (Row 1: $-1 + 3 - 2 = 0$ ✓)
7. **$\lambda = 1$:** $$A - I = \begin{bmatrix} 0 & 1 & -2 \\ -1 & 1 & 1 \\ 0 & 1 & -2 \end{bmatrix}$$ Row 1: $y = 2z$। Row 2: $-x + y + z = 0 \Rightarrow x = 3z$। $z = 1$ ধরো: $v_2 = \begin{bmatrix} 3 \\ 2 \\ 1 \end{bmatrix}$।
8. **$\lambda = -1$:** $$A + I = \begin{bmatrix} 2 & 1 & -2 \\ -1 & 3 & 1 \\ 0 & 1 & 0 \end{bmatrix}$$ Row 3: $y = 0$। Row 1: $2x - 2z = 0 \Rightarrow x = z$। $z = 1$ ধরো: $v_3 = \begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}$।
9. ✓ Check: $Av_1 = \begin{bmatrix} 2 \\ 6 \\ 2 \end{bmatrix} = 2v_1$, $Av_2 = \begin{bmatrix} 3 \\ 2 \\ 1 \end{bmatrix} = 1\cdot v_2$, $Av_3 = \begin{bmatrix} -1 \\ 0 \\ -1 \end{bmatrix} = -1\cdot v_3$। Trace: $2 + 1 - 1 = 2 = 1 + 2 - 1$। গুণফল: $2 \cdot 1 \cdot (-1) = -2 = \lvert A \rvert$।

**উত্তর:** $\lambda = 2$, $v = (1, 3, 1)$; $\lambda = 1$, $v = (3, 2, 1)$; $\lambda = -1$, $v = (1, 0, 1)$
