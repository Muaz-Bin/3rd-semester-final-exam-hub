# Model Answers: Set A (Linear Algebra) + Set D Q1

## A1

**Method:** যে column-এ সবচেয়ে বেশি zero আছে, সেটা ধরে expand করো। Column 4-এ আছে $9, 0, 5, 0$, তাই মাত্র 2টা term টিকে থাকে।

1. Column 4-এর sign গুলো $(-1)^{i+4}$ মেনে চলে: $-,\ +,\ -,\ +$।

$$D = -9\,M_{14} + 0 - 5\,M_{34} + 0$$

2. প্রথম minor (row 1, column 4 বাদ দাও)। Row 1 ধরে expand করো:

$$M_{14} = \begin{vmatrix} 3 & 5 & -2 \\ 9 & 2 & 8 \\ 5 & 8 & 2 \end{vmatrix}$$

$$M_{14} = 3(2\cdot 2 - 8\cdot 8) - 5(9\cdot 2 - 8\cdot 5) + (-2)(9\cdot 8 - 2\cdot 5)$$

$$M_{14} = 3(-60) - 5(-22) - 2(62) = -180 + 110 - 124 = -194$$

3. দ্বিতীয় minor (row 3, column 4 বাদ দাও):

$$M_{34} = \begin{vmatrix} 2 & 1 & 4 \\ 3 & 5 & -2 \\ 5 & 8 & 2 \end{vmatrix}$$

$$M_{34} = 2(5\cdot 2 - (-2)\cdot 8) - 1(3\cdot 2 - (-2)\cdot 5) + 4(3\cdot 8 - 5\cdot 5)$$

$$M_{34} = 2(26) - 1(16) + 4(-1) = 52 - 16 - 4 = 32$$

4. Result গুলো একসাথে বসাও:

$$D = -9(-194) - 5(32) = 1746 - 160 = 1586$$

⚠️ Sign pattern ভুলে যেও না। Entry $9$ বসে আছে position $(1,4)$-এ, তাই এর sign হলো $(-1)^{5} = -1$।

**উত্তর:** $D = 1586$

## A2

1. Coefficient matrix, unknown আর constant গুলো:

$$A = \begin{bmatrix} 2 & 1 & 4 \\ 3 & 5 & -2 \\ 9 & 2 & 8 \end{bmatrix},\quad X = \begin{bmatrix} x \\ y \\ z \end{bmatrix},\quad B = \begin{bmatrix} 9 \\ 3 \\ 15 \end{bmatrix}$$

2. Matrix form $AX = B$:

$$\begin{bmatrix} 2 & 1 & 4 \\ 3 & 5 & -2 \\ 9 & 2 & 8 \end{bmatrix} \begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 9 \\ 3 \\ 15 \end{bmatrix}$$

3. Augmented matrix: coefficient আর constant গুলো একসাথে লেখো।

$$[A \mid B] = \left[\begin{array}{ccc|c} 2 & 1 & 4 & 9 \\ 3 & 5 & -2 & 3 \\ 9 & 2 & 8 & 15 \end{array}\right]$$

⚠️ প্রতিটা column একটা variable-এর জন্য রাখো। কোনো variable না থাকলে সেখানে $0$ বসাও, ফাঁকা রেখো না।

💡 Extra (চাওয়া হয়নি): $|A| = -110 \ne 0$, তাই unique solution আছে, $x = -\frac{3}{5}$, $y = \frac{9}{5}$, $z = \frac{21}{10}$।

**উত্তর:** $AX = B$, যেখানে $A$, $X$, $B$ উপরের মতো, আর $[A \mid B] = \left[\begin{array}{ccc|c} 2 & 1 & 4 & 9 \\ 3 & 5 & -2 & 3 \\ 9 & 2 & 8 & 15 \end{array}\right]$

## A3

**Method:** $AX = B$ লেখো, $A^{-1} = \dfrac{1}{|A|}\,\text{adj}(A)$ বের করো, তারপর $X = A^{-1}B$।

$$A = \begin{bmatrix} 1 & 1 & 1 \\ 2 & -1 & 1 \\ 1 & 2 & -1 \end{bmatrix},\quad X = \begin{bmatrix} x \\ y \\ z \end{bmatrix},\quad B = \begin{bmatrix} 6 \\ 3 \\ 2 \end{bmatrix}$$

1. Determinant (row 1 ধরে expand করো):

$$|A| = 1\big((-1)(-1) - 1\cdot 2\big) - 1\big(2(-1) - 1\cdot 1\big) + 1\big(2\cdot 2 - (-1)\cdot 1\big)$$

$$|A| = 1(-1) - 1(-3) + 1(5) = 7 \ne 0$$

তাই $A^{-1}$ exist করে।

2. 9টা cofactor, $C_{ij} = (-1)^{i+j} M_{ij}$:

- $C_{11} = +\big((-1)(-1) - 1\cdot 2\big) = -1$
- $C_{12} = -\big(2(-1) - 1\cdot 1\big) = 3$
- $C_{13} = +\big(2\cdot 2 - (-1)\cdot 1\big) = 5$
- $C_{21} = -\big(1(-1) - 1\cdot 2\big) = 3$
- $C_{22} = +\big(1(-1) - 1\cdot 1\big) = -2$
- $C_{23} = -\big(1\cdot 2 - 1\cdot 1\big) = -1$
- $C_{31} = +\big(1\cdot 1 - 1(-1)\big) = 2$
- $C_{32} = -\big(1\cdot 1 - 1\cdot 2\big) = 1$
- $C_{33} = +\big(1(-1) - 1\cdot 2\big) = -3$

3. Cofactor matrix বানাও, তারপর transpose করে adjoint পাও:

$$C = \begin{bmatrix} -1 & 3 & 5 \\ 3 & -2 & -1 \\ 2 & 1 & -3 \end{bmatrix} \Rightarrow \text{adj}(A) = C^{T} = \begin{bmatrix} -1 & 3 & 2 \\ 3 & -2 & 1 \\ 5 & -1 & -3 \end{bmatrix}$$

4. Inverse:

$$A^{-1} = \dfrac{1}{7}\begin{bmatrix} -1 & 3 & 2 \\ 3 & -2 & 1 \\ 5 & -1 & -3 \end{bmatrix}$$

5. $X = A^{-1}B$ solve করো:

$$X = \dfrac{1}{7}\begin{bmatrix} -1\cdot 6 + 3\cdot 3 + 2\cdot 2 \\ 3\cdot 6 - 2\cdot 3 + 1\cdot 2 \\ 5\cdot 6 - 1\cdot 3 - 3\cdot 2 \end{bmatrix} = \dfrac{1}{7}\begin{bmatrix} 7 \\ 14 \\ 21 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}$$

6. ✓ Equation গুলোতে check করো: $1 + 2 + 3 = 6$, $2 - 2 + 3 = 3$, $1 + 4 - 3 = 2$।

⚠️ Class note-এ third row-তে $31$ লেখা আছে। আসলে এটা $30 - 3 - 6 = 21$।

**উত্তর:** $x = 1,\ y = 2,\ z = 3$

## A4

**Method:** $x_k = \dfrac{|A_k|}{|A|}$, যেখানে $A_k$ মানে $A$-এর column $k$-এর জায়গায় $B$ বসানো।

$$A = \begin{bmatrix} 2 & 1 & 1 \\ 3 & 5 & 2 \\ 2 & 1 & 4 \end{bmatrix},\quad B = \begin{bmatrix} 5 \\ 15 \\ 8 \end{bmatrix}$$

1. Main determinant:

$$|A| = 2(5\cdot 4 - 2\cdot 1) - 1(3\cdot 4 - 2\cdot 2) + 1(3\cdot 1 - 5\cdot 2) = 2(18) - 8 - 7 = 21$$

$|A| \ne 0$, তাই Cramer's rule কাজ করবে।

2. Column 1-এর জায়গায় $B$ বসাও:

$$|A_1| = \begin{vmatrix} 5 & 1 & 1 \\ 15 & 5 & 2 \\ 8 & 1 & 4 \end{vmatrix} = 5(20 - 2) - 1(60 - 16) + 1(15 - 40) = 90 - 44 - 25 = 21$$

3. Column 2-এর জায়গায় $B$ বসাও:

$$|A_2| = \begin{vmatrix} 2 & 5 & 1 \\ 3 & 15 & 2 \\ 2 & 8 & 4 \end{vmatrix} = 2(60 - 16) - 5(12 - 4) + 1(24 - 30) = 88 - 40 - 6 = 42$$

4. Column 3-এর জায়গায় $B$ বসাও:

$$|A_3| = \begin{vmatrix} 2 & 1 & 5 \\ 3 & 5 & 15 \\ 2 & 1 & 8 \end{vmatrix} = 2(40 - 15) - 1(24 - 30) + 5(3 - 10) = 50 + 6 - 35 = 21$$

5. ভাগ করো:

$$x_1 = \dfrac{21}{21} = 1,\quad x_2 = \dfrac{42}{21} = 2,\quad x_3 = \dfrac{21}{21} = 1$$

6. ✓ Check: $2 + 2 + 1 = 5$, $3 + 10 + 2 = 15$, $2 + 2 + 4 = 8$।

**উত্তর:** $(x_1, x_2, x_3) = (1, 2, 1)$

## A5

**Method:** $A^{-1} = \dfrac{1}{|A|}\,\text{adj}(A)$, যেখানে $\text{adj}(A) = (\text{cofactor matrix})^{T}$।

1. Determinant (row 1):

$$|A| = 2(20 - 2) - 1(12 - 4) + 1(3 - 10) = 36 - 8 - 7 = 21 \ne 0$$

2. 9টা cofactor:

- $C_{11} = +(5\cdot 4 - 2\cdot 1) = 18$
- $C_{12} = -(3\cdot 4 - 2\cdot 2) = -8$
- $C_{13} = +(3\cdot 1 - 5\cdot 2) = -7$
- $C_{21} = -(1\cdot 4 - 1\cdot 1) = -3$
- $C_{22} = +(2\cdot 4 - 1\cdot 2) = 6$
- $C_{23} = -(2\cdot 1 - 1\cdot 2) = 0$
- $C_{31} = +(1\cdot 2 - 1\cdot 5) = -3$
- $C_{32} = -(2\cdot 2 - 1\cdot 3) = -1$
- $C_{33} = +(2\cdot 5 - 1\cdot 3) = 7$

3. Cofactor matrix আর তার transpose:

$$C = \begin{bmatrix} 18 & -8 & -7 \\ -3 & 6 & 0 \\ -3 & -1 & 7 \end{bmatrix} \Rightarrow \text{adj}(A) = \begin{bmatrix} 18 & -3 & -3 \\ -8 & 6 & -1 \\ -7 & 0 & 7 \end{bmatrix}$$

4. Inverse:

$$A^{-1} = \dfrac{1}{21}\begin{bmatrix} 18 & -3 & -3 \\ -8 & 6 & -1 \\ -7 & 0 & 7 \end{bmatrix}$$

5. ✓ Check: $A \cdot \text{adj}(A) = 21 I$। যেমন, $A$-এর row 1 গুণ adj-এর column 1: $2(18) + 1(-8) + 1(-7) = 21$। Row 1 গুণ column 2: $2(-3) + 1(6) + 1(0) = 0$।

⚠️ Transpose করতে ভুলে যাওয়াটাই সবচেয়ে common mistake। Class note-এ একবার $\frac{1}{25}$ লেখা আছে; এটা হবে $\frac{1}{21}$।

**উত্তর:** $A^{-1} = \dfrac{1}{21}\begin{bmatrix} 18 & -3 & -3 \\ -8 & 6 & -1 \\ -7 & 0 & 7 \end{bmatrix}$

## A6

**Definition (class note):** Linear transformation হলো একটা special rule বা function, যেটা এক space-এর vector কে আরেক space-এ map করে। এটা origin কে fixed রাখে, grid line গুলো সোজা রাখে, আর vector addition ও scalar multiplication preserve করে।

Formally, $T: V \to W$ linear হবে যদি সব vector $u, v$ আর প্রতিটা scalar $c$-এর জন্য:

$$T(u + v) = T(u) + T(v) \quad \text{and} \quad T(cu) = c\,T(u)$$

### Part 1: $T(x, y) = (x + y,\ 2x - y)$

ধরো $u = (x_1, y_1)$, $v = (x_2, y_2)$ আর $c$ একটা scalar।

1. Additivity:

$$T(u + v) = T(x_1 + x_2,\ y_1 + y_2) = \big((x_1 + x_2) + (y_1 + y_2),\ 2(x_1 + x_2) - (y_1 + y_2)\big)$$

$$T(u) + T(v) = (x_1 + y_1,\ 2x_1 - y_1) + (x_2 + y_2,\ 2x_2 - y_2) = \big(x_1 + x_2 + y_1 + y_2,\ 2x_1 + 2x_2 - y_1 - y_2\big)$$

দুটোই সমান, তাই $T(u + v) = T(u) + T(v)$ ✓

2. Homogeneity:

$$T(cu) = T(cx_1,\ cy_1) = (cx_1 + cy_1,\ 2cx_1 - cy_1) = c\,(x_1 + y_1,\ 2x_1 - y_1) = c\,T(u)$$

তাই $T(cu) = c\,T(u)$ ✓

দুটো condition-ই hold করে, তাই $T$ linear।

### Part 2: $T(x, y) = (x + 1,\ y)$

1. Quick test: $T(0, 0) = (1, 0) \ne (0, 0)$। Linear map-কে অবশ্যই $0$ কে $0$-তে পাঠাতে হবে, তাই $T$ linear না।

2. সাধারণভাবে additivity fail করে:

$$T(u + v) = (x_1 + x_2 + 1,\ y_1 + y_2), \quad T(u) + T(v) = (x_1 + x_2 + 2,\ y_1 + y_2)$$

3. Counter-example: $u = (1, 2)$, $v = (3, 4)$।

$$T(u + v) = T(4, 6) = (5, 6), \quad T(u) + T(v) = (2, 2) + (4, 4) = (6, 6) \ne (5, 6)$$

4. Homogeneity-ও fail করে: $T(2(1, 2)) = T(2, 4) = (3, 4)$, কিন্তু $2\,T(1, 2) = (4, 4)$।

⚠️ Constant $+1$-টাই হলো red flag।

**উত্তর:** $T(x, y) = (x + y,\ 2x - y)$ linear। $T(x, y) = (x + 1,\ y)$ linear না।

## A7

**Definitions (class note):**
- **Eigenvalue:** একটা matrix-এর সাথে যুক্ত একটা scalar $\lambda$। এটা দেখায় একটা eigenvector কতটা stretch বা compress হয়। Direction একই থাকে, অথবা $\lambda < 0$ হলে উল্টে যায়।
- **Eigenvector:** একটা non-zero vector $v$, যেটা $A$ দিয়ে গুণ করলে শুধু magnitude বদলায়, direction বদলায় না।

$$Av = \lambda v, \quad v \ne 0$$

1. Characteristic equation:

$$|A - \lambda I| = \begin{vmatrix} 1 - \lambda & 2 \\ 5 & 4 - \lambda \end{vmatrix} = (1 - \lambda)(4 - \lambda) - 10 = 0$$

$$\lambda^2 - 5\lambda + 4 - 10 = \lambda^2 - 5\lambda - 6 = (\lambda - 6)(\lambda + 1) = 0$$

তাই $\lambda = 6$ অথবা $\lambda = -1$।

2. $\lambda = 6$-এর জন্য:

$$(A - 6I)v = \begin{bmatrix} -5 & 2 \\ 5 & -2 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$$

- Row 1: $-5x + 2y = 0$। Row 2-ও একই equation।
- তাই $y = \frac{5}{2}x$। $x = 2$ নাও, তাহলে $y = 5$।
- $v_1 = (2, 5)$।
- ✓ $A v_1 = (1\cdot 2 + 2\cdot 5,\ 5\cdot 2 + 4\cdot 5) = (12, 30) = 6(2, 5)$

3. $\lambda = -1$-এর জন্য:

$$(A + I)v = \begin{bmatrix} 2 & 2 \\ 5 & 5 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$$

- Row 1: $2x + 2y = 0$, তাই $y = -x$। $x = 1$ নাও।
- $v_2 = (1, -1)$।
- ✓ $A v_2 = (1 - 2,\ 5 - 4) = (-1, 1) = -1\,(1, -1)$

4. ✓ যোগফল $6 + (-1) = 5 = 1 + 4 = \text{trace}$। গুণফল $6(-1) = -6 = 4 - 10 = |A|$।

**উত্তর:** $\lambda = 6$-এর জন্য $v = k(2, 5)$, আর $\lambda = -1$-এর জন্য $v = k(1, -1)$, $k \ne 0$।

## A8

1. $A - \lambda I$ লেখো (শুধু diagonal থেকে $\lambda$ বিয়োগ করো):

$$A - \lambda I = \begin{bmatrix} 5 - \lambda & 2 & 0 \\ 2 & 5 - \lambda & 0 \\ -3 & 4 & 6 - \lambda \end{bmatrix}$$

2. Column 3 ধরে expand করো (দুটো zero আছে)। শুধু $(3,3)$ entry টিকে থাকে, sign $+$:

$$|A - \lambda I| = (6 - \lambda)\begin{vmatrix} 5 - \lambda & 2 \\ 2 & 5 - \lambda \end{vmatrix} = (6 - \lambda)\big[(5 - \lambda)^2 - 4\big]$$

3. Factorise করো:

$$(5 - \lambda)^2 - 4 = \lambda^2 - 10\lambda + 21 = (\lambda - 7)(\lambda - 3)$$

$$|A - \lambda I| = (6 - \lambda)(\lambda - 7)(\lambda - 3) = 0 \Rightarrow \lambda = 6,\ 7,\ 3$$

4. $\lambda = 6$-এর জন্য:

$$A - 6I = \begin{bmatrix} -1 & 2 & 0 \\ 2 & -1 & 0 \\ -3 & 4 & 0 \end{bmatrix}$$

- Row 1: $-x + 2y = 0 \Rightarrow x = 2y$
- Row 2: $2x - y = 0 \Rightarrow 4y - y = 3y = 0 \Rightarrow y = 0$, তাই $x = 0$
- Row 3: $-3(0) + 4(0) + 0\cdot z = 0$ যেকোনো $z$-এর জন্য hold করে, তাই **$z$ free**। $z = 1$ নাও।
- $v_1 = (0, 0, 1)$
- ✓ $A v_1 = (0, 0, 6) = 6(0, 0, 1)$

5. $\lambda = 7$-এর জন্য:

$$A - 7I = \begin{bmatrix} -2 & 2 & 0 \\ 2 & -2 & 0 \\ -3 & 4 & -1 \end{bmatrix}$$

- Row 1: $-2x + 2y = 0 \Rightarrow y = x$ (row 2-ও একই)
- Row 3: $-3x + 4y - z = 0 \Rightarrow -3x + 4x - z = 0 \Rightarrow z = x$
- $x$ free। $x = 1$ নাও।
- $v_2 = (1, 1, 1)$
- ✓ $A v_2 = (5 + 2,\ 2 + 5,\ -3 + 4 + 6) = (7, 7, 7) = 7(1, 1, 1)$

6. $\lambda = 3$-এর জন্য:

$$A - 3I = \begin{bmatrix} 2 & 2 & 0 \\ 2 & 2 & 0 \\ -3 & 4 & 3 \end{bmatrix}$$

- Row 1: $2x + 2y = 0 \Rightarrow y = -x$ (row 2-ও একই)
- Row 3: $-3x + 4y + 3z = 0 \Rightarrow -3x - 4x + 3z = 0 \Rightarrow z = \frac{7}{3}x$
- $x$ free। Fraction সরাতে $x = 3$ নাও।
- $v_3 = (3, -3, 7)$
- ✓ $A v_3 = (15 - 6,\ 6 - 15,\ -9 - 12 + 42) = (9, -9, 21) = 3(3, -3, 7)$

7. ✓ যোগফল $6 + 7 + 3 = 16 = 5 + 5 + 6 = \text{trace}$। গুণফল $6\cdot 7\cdot 3 = 126 = |A|$।

⚠️ **Class note-এর ভুল:** $\lambda = 6$ আর $\lambda = 3$-এর জন্য note-এ conclusion টানা হয়েছে $v = (0, 0, 0)$। এটা impossible: eigenvector কখনো zero vector হতে পারে না। Note-এ ভুলে যাওয়া হয়েছে যে $z$ free। Note-এ bottom-right corner-এ ভুল করে $5 - \lambda$ লেখা আছে, হওয়ার কথা $6 - \lambda$।

**উত্তর:** $\lambda = 6,\ 7,\ 3$, eigenvector গুলো $v_1 = (0, 0, 1)$, $v_2 = (1, 1, 1)$, $v_3 = (3, -3, 7)$ (বা এদের যেকোনো non-zero multiple)।

## A9

1. Characteristic determinant, row 1 ধরে expand করো:

$$|A - \lambda I| = \begin{vmatrix} 2 - \lambda & 2 & 2 \\ 2 & 2 - \lambda & 2 \\ 2 & 2 & 2 - \lambda \end{vmatrix}$$

$$= (2 - \lambda)\big[(2 - \lambda)^2 - 4\big] - 2\big[2(2 - \lambda) - 4\big] + 2\big[4 - 2(2 - \lambda)\big]$$

2. প্রতিটা bracket simplify করো:

- $(2 - \lambda)^2 - 4 = \lambda^2 - 4\lambda = \lambda(\lambda - 4)$
- $2(2 - \lambda) - 4 = -2\lambda$
- $4 - 2(2 - \lambda) = 2\lambda$

$$|A - \lambda I| = (2 - \lambda)\lambda(\lambda - 4) + 4\lambda + 4\lambda = \lambda\big[(2 - \lambda)(\lambda - 4) + 8\big]$$

$$= \lambda\big[-\lambda^2 + 6\lambda - 8 + 8\big] = -\lambda^2(\lambda - 6)$$

3. এটাকে zero ধরো:

$$-\lambda^2(\lambda - 6) = 0 \Rightarrow \lambda = 6,\ 0,\ 0$$

4. $\lambda = 6$-এর জন্য:

$$A - 6I = \begin{bmatrix} -4 & 2 & 2 \\ 2 & -4 & 2 \\ 2 & 2 & -4 \end{bmatrix}$$

- Row 1 $\div 2$: $-2x + y + z = 0$
- Row 2 $\div 2$: $x - 2y + z = 0$
- বিয়োগ করো: $-3x + 3y = 0 \Rightarrow y = x$। তারপর $z = 2x - y = x$।
- $x$ free। $x = 1$ নাও: $v_1 = (1, 1, 1)$
- ✓ $A v_1 = (6, 6, 6) = 6(1, 1, 1)$

5. $\lambda = 0$-এর জন্য: $Av = 0$ solve করো।

- প্রতিটা row থেকে আসে $2x + 2y + 2z = 0 \Rightarrow x + y + z = 0$
- দুটো free variable, $y$ আর $z$: $x = -y - z$

$$v = y\begin{bmatrix} -1 \\ 1 \\ 0 \end{bmatrix} + z\begin{bmatrix} -1 \\ 0 \\ 1 \end{bmatrix}$$

- দুটো independent eigenvector, যেমন $v_2 = (1, -1, 0)$ আর $v_3 = (1, 0, -1)$
- ✓ $A v_2 = (0, 0, 0) = 0\cdot v_2$ আর $A v_3 = (0, 0, 0)$

6. ✓ যোগফল $6 + 0 + 0 = 6 = \text{trace}$। গুণফল $0 = |A|$ (সব row সমান)।

💡 Shortcut: সব row সমান, তাই rank হলো 1। এতে দুটো zero eigenvalue পাওয়া যায়, আর তৃতীয়টা হলো trace, $6$।

**উত্তর:** $\lambda = 6$-এর জন্য $v = (1, 1, 1)$; $\lambda = 0$ (দুইবার)-এর জন্য $v = (1, -1, 0)$ আর $(1, 0, -1)$, অথবা $x + y + z = 0$ মানে এমন যেকোনো non-zero vector।

## D1

### (a) $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$-এর eigenvalue আর eigenvector

1. Characteristic equation:

$$|A - \lambda I| = \begin{vmatrix} 4 - \lambda & 1 \\ 2 & 3 - \lambda \end{vmatrix} = (4 - \lambda)(3 - \lambda) - 2 = 0$$

$$\lambda^2 - 7\lambda + 12 - 2 = \lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2) = 0$$

তাই $\lambda = 5$ অথবা $\lambda = 2$।

2. $\lambda = 5$-এর জন্য:

$$(A - 5I)v = \begin{bmatrix} -1 & 1 \\ 2 & -2 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$$

- Row 1: $-x + y = 0 \Rightarrow y = x$। $x = 1$ নাও।
- $v_1 = (1, 1)$
- ✓ $A v_1 = (4 + 1,\ 2 + 3) = (5, 5) = 5(1, 1)$

3. $\lambda = 2$-এর জন্য:

$$(A - 2I)v = \begin{bmatrix} 2 & 1 \\ 2 & 1 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}$$

- Row 1: $2x + y = 0 \Rightarrow y = -2x$। $x = 1$ নাও।
- $v_2 = (1, -2)$
- ✓ $A v_2 = (4 - 2,\ 2 - 6) = (2, -4) = 2(1, -2)$

4. প্রশ্নে যে check গুলো চাওয়া হয়েছে:

$$\lambda_1 + \lambda_2 = 5 + 2 = 7 = 4 + 3 = \text{trace}(A)$$

$$\lambda_1 \lambda_2 = 5 \cdot 2 = 10 = 4\cdot 3 - 1\cdot 2 = |A|$$

**উত্তর (a):** $\lambda = 5$-এর জন্য $v = (1, 1)$, আর $\lambda = 2$-এর জন্য $v = (1, -2)$। যোগফল $= 7 =$ trace ✓, গুণফল $= 10 = |A|$ ✓।

### (b) কোনটা linear? $T_1(x, y) = (2x + 3y,\ x - y)$, $T_2(x, y) = (xy,\ x)$

$T$ linear হবে যদি $T(u + v) = T(u) + T(v)$ আর $T(cu) = c\,T(u)$ হয়। ধরো $u = (x_1, y_1)$, $v = (x_2, y_2)$।

**$T_1$:**

1. Additivity:

$$T_1(u + v) = \big(2(x_1 + x_2) + 3(y_1 + y_2),\ (x_1 + x_2) - (y_1 + y_2)\big)$$

$$T_1(u) + T_1(v) = (2x_1 + 3y_1 + 2x_2 + 3y_2,\ x_1 - y_1 + x_2 - y_2)$$

এরা সমান ✓

2. Homogeneity:

$$T_1(cu) = (2cx_1 + 3cy_1,\ cx_1 - cy_1) = c\,(2x_1 + 3y_1,\ x_1 - y_1) = c\,T_1(u)$$

✓ তাই $T_1$ linear।

**$T_2$:**

1. $T_2(0, 0) = (0, 0)$, তাই quick test pass করে। এখন rule গুলো check করতেই হবে।

2. Homogeneity:

$$T_2(cu) = \big((cx_1)(cy_1),\ cx_1\big) = (c^2 x_1 y_1,\ cx_1), \quad c\,T_2(u) = (c\,x_1 y_1,\ cx_1)$$

যখনই $c^2 \ne c$ আর $x_1 y_1 \ne 0$, তখন এরা আলাদা।

3. Counter-example: $u = (1, 1)$, $c = 2$।

$$T_2(2, 2) = (4, 2), \quad 2\,T_2(1, 1) = 2(1, 1) = (2, 2) \ne (4, 2)$$

4. Additivity-ও fail করে: $u = (1, 0)$, $v = (0, 1)$।

$$T_2(1, 1) = (1, 1), \quad T_2(1, 0) + T_2(0, 1) = (0, 1) + (0, 0) = (0, 1) \ne (1, 1)$$

⚠️ Product $xy$-টাই হলো red flag। শুধু $T(0) = 0$ দিয়ে কোনো map linear প্রমাণ হয় না।

**উত্তর (b):** $T_1$ linear। $T_2$ linear না (counter-example: $T_2(2, 2) = (4, 2) \ne 2\,T_2(1, 1) = (2, 2)$)।
