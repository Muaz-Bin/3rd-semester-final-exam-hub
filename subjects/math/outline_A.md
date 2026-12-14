# BLOCK 0 (Mon 14 Dec, 02:40–03:15): START HERE

## 0.1 Exam Pattern & Teacher's Suggestion

### The teacher's suggestion (decoded)

This comes from a friend's note of what the teacher said in class.

| Original note | Meaning | Where to study |
|---|---|---|
| Linear (১টা) | **1 question** from Linear Algebra | Block 1 |
| Inverse Matrix | Find the inverse of a matrix | 1.3 |
| Definition → linear transformation (box: "transformation হবে কিনা কোনো function দেয়া থাকলে") | Define LT, and **check whether a given function is a linear transformation** | 1.5 |
| CT-র question | Class Test questions may come again. Revise your CT paper | All parts |
| complex (২টা) → residue, integration, harmonic, conjugate | **2 questions** from Complex Analysis | Complex part |
| singularity | Types of singularity | Complex part |
| binomial theory, dice | Binomial theorem, binomial distribution, dice probability | Statistics part |
| cussian (Gaussian), distribution | Normal (Gaussian) distribution | Statistics part |
| stat থেকে ৩টা থাকবে, lemda, big question | **3 questions** from Statistics, and a **big question on $\lambda$ (lambda)** | Poisson $\lambda$ **or** eigenvalue $\lambda$ (1.6) |

> **About "lemda":** the Linear Algebra notes spend a lot of time on **eigenvalues $\lambda$**. So the big $\lambda$ question may be eigenvalues, not Poisson. **Prepare both:** 1.6 (eigenvalues) and the Poisson distribution in Statistics.

### Expected exam pattern

**Linear Algebra 1 + Complex 2 + Statistics 3 + CT questions.**

### What the class notes cover

- **Complex Analysis notes (30 images):** two copies of the same course. They cover Cauchy–Riemann equations (definition, derivation, problems 1–6 and 10), finding the analytic function $f(z)$ (problems 2, 7, 8, 9), holomorphic functions, Taylor series, zeros, singularities (removable, poles, essential), residues and the residue theorem, and residue problems 1–4.
- **Linear Algebra notes (17 pages):** systems of equations and the augmented matrix, $3\times3$ and $4\times4$ determinants (the $4\times4$ HW answer is $1586$), the inverse by adjoint and $X = A^{-1}B$, Cramer's rule (the note says "cramer করতে হবে", so you must know it), Gaussian elimination (a worked example and 3 practice systems), the definition of a linear transformation, and eigenvalues and eigenvectors ($2\times2$, $3\times3$ and HW).
- **Statistics notes (new):** probability basics (sample space, events, compound and mutually exclusive events), independent, joint, marginal and conditional probability, probability distributions (binomial, hypergeometric), expectation, variance and SD (the company-profit problem), and the Poisson and normal distributions (the bookstore and water-consumption problems). The Statistics part of this site uses these notes.

### Priority by marks

**Statistics (3) > Complex (2) > Linear (1).** All three parts now have class notes, so their class problems are very likely to appear.

### Where the corrections are

The class notes have a few mistakes. They are corrected in this site (look for ⚠️):
- **Eigenvectors** (1.6): the note gets the zero vector for two eigenvectors.
- **Problem 8** in "Finding the analytic function $f(z)$" (Complex part).
- **Residue Problem 4** (Complex part).
- **Gaussian elimination** (1.7): practice Q2 and Q4 were probably miscopied.
- Small slips in 1.2 and 1.3 are also marked.

# BLOCK 1 (Mon 14 Dec, 09:30–12:30): PART A — LINEAR ALGEBRA (1 question)

## 1.1 Determinants (3×3 and 4×4)

### Key idea

A determinant is a single number made from a square matrix. You need it for the inverse (1.3), Cramer's rule (1.4) and eigenvalues (1.6). The class notes do $3\times3$ and $4\times4$ determinants.

### Formula / Method

1. **$2\times2$:** $$\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc$$
2. **$3\times3$ (expand along row 1):** $$\lvert A \rvert = a_{11}(a_{22}a_{33} - a_{23}a_{32}) - a_{12}(a_{21}a_{33} - a_{23}a_{31}) + a_{13}(a_{21}a_{32} - a_{22}a_{31})$$
3. **Sign pattern:** $$\begin{bmatrix} + & - & + \\ - & + & - \\ + & - & + \end{bmatrix}$$ The cofactor is $C_{ij} = (-1)^{i+j} M_{ij}$, where the minor $M_{ij}$ is the determinant left after deleting row $i$ and column $j$.
4. **$4\times4$:** expand along the row or column with the **most zeros**. Each term becomes $(\text{entry}) \times (\text{sign}) \times (3\times3 \text{ minor})$. Then "combine the result", as the note says.

💡 A zero entry kills its whole term, so choosing the row or column with the most zeros saves a lot of work.

### Class examples

**Class example (HW):** Evaluate $$D = \begin{vmatrix} 2 & 1 & 4 & 9 \\ 3 & 5 & -2 & 0 \\ 9 & 2 & 8 & 5 \\ 5 & 8 & 2 & 0 \end{vmatrix}$$

1. Column 4 holds $9, 0, 5, 0$: two zeros, so expand along column 4.
2. Signs: position $(1,4)$ has $(-1)^{1+4} = -1$, and position $(3,4)$ has $(-1)^{3+4} = -1$. So $$D = -9\begin{vmatrix} 3 & 5 & -2 \\ 9 & 2 & 8 \\ 5 & 8 & 2 \end{vmatrix} - 5\begin{vmatrix} 2 & 1 & 4 \\ 3 & 5 & -2 \\ 5 & 8 & 2 \end{vmatrix}$$
3. First minor (delete row 1, column 4): $$3(4 - 64) - 5(18 - 40) + (-2)(72 - 10) = -180 + 110 - 124 = -194$$
4. Second minor (delete row 3, column 4): $$2(10 + 16) - 1(6 + 10) + 4(24 - 25) = 52 - 16 - 4 = 32$$
5. Combine: $$D = -9(-194) - 5(32) = 1746 - 160 = 1586$$

**Answer:** $D = 1586$ ✓

⚠️ One copy of the note shows the top-right entry as $3$ instead of $9$. With $3$ the answer would be $422$. The HW page shows $9$, so $1586$ is right.

📝 **Practice:** (1) Set A Q1 (the class HW above, redo it without looking). (2) Evaluate $\begin{vmatrix} 2 & 1 & 4 \\ 3 & 5 & -2 \\ 9 & 2 & 8 \end{vmatrix}$ (you should get $-110$). (3) Evaluate the $4\times4$ HW again, this time expanding along row 2 or row 4, and check you still get $1586$.

## 1.2 Systems of Equations & Augmented Matrix

### Key idea

A system of linear equations can be written in matrix form $AX = B$:
- $A$ = the **coefficient matrix**,
- $X$ = the column of unknowns,
- $B$ = the column of constants.

The **augmented matrix** $[A \mid B]$ writes the coefficients and the constants together, with a bar before the constants.

### Formula / Method

1. Line up the variables in the same order in every equation ($x, y, z, \dots$). Put $0$ where a variable is missing.
2. Copy the coefficients row by row into $A$.
3. Copy the right-hand sides into $B$.
4. Augmented matrix: put $B$ as an extra column after a bar.
5. Matrix form: write $AX = B$ with all three matrices shown.
6. To solve, use the inverse (1.3), Cramer's rule (1.4), or row reduction of $[A \mid B]$ (Gaussian elimination, 1.7).

### Class examples

**Class example 1 (3 variables):** $2x + y + 4z = 9$, $3x + 5y - 2z = 3$, $9x + 2y + 8z = 15$.

- Augmented matrix: $$[A \mid B] = \left[\begin{array}{ccc|c} 2 & 1 & 4 & 9 \\ 3 & 5 & -2 & 3 \\ 9 & 2 & 8 & 15 \end{array}\right]$$
- Matrix form $AX = B$: $$\begin{bmatrix} 2 & 1 & 4 \\ 3 & 5 & -2 \\ 9 & 2 & 8 \end{bmatrix}\begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 9 \\ 3 \\ 15 \end{bmatrix}$$
- Determinant: $$\lvert A \rvert = 2(40 + 4) - 1(24 + 18) + 4(6 - 45) = 88 - 42 - 156 = -110$$
- Solution: $x = -\dfrac{3}{5}$, $y = \dfrac{9}{5}$, $z = \dfrac{21}{10}$.

⚠️ These are not whole numbers. Check the constants in your copy of the note; an exam question would usually give whole numbers.

**Class example 2 (4 variables):** $2x + 9y + 5z + 3w = 8$, $x + 2y + 3z + 9w = 2$, $9x + 4z = 0$, $5y + 2w = 5$.

- Missing variables get $0$: the third equation is $9x + 0y + 4z + 0w = 0$, the fourth is $0x + 5y + 0z + 2w = 5$.
- Augmented matrix: $$\left[\begin{array}{cccc|c} 2 & 9 & 5 & 3 & 8 \\ 1 & 2 & 3 & 9 & 2 \\ 9 & 0 & 4 & 0 & 0 \\ 0 & 5 & 0 & 2 & 5 \end{array}\right]$$

⚠️ **Mistake in the note:** it writes $-5$ in the last row. From the equation $5y + 2w = 5$, it should be $+5$.

📝 **Practice:** (1) Set A Q2. (2) Write the augmented matrix and matrix form of $x + y + z = 6$, $2x - y + z = 3$, $x + 2y - z = 2$. (3) Write the augmented matrix of $x - 2z = 4$, $3y + z = 1$, $x + y = 0$ (watch the zeros).

## 1.7 Gaussian Elimination

### Key idea

The class note says "Solve using Gaussian Elimination". Write the system as the augmented matrix $[A \mid B]$. Use row operations to make every entry **below the diagonal zero** (upper-triangular, or echelon, form). Then solve from the bottom row up (**back-substitution**). Row operations do not change the solution, so the simple system at the end has the same answer as the original one.

### Formula / Method

**Allowed row operations:**
1. Swap two rows: $R_i \leftrightarrow R_j$.
2. Multiply a row by a non-zero number: $R_i' = kR_i$, with $k \neq 0$.
3. Add a multiple of another row: $R_i' = R_i + kR_j$. The teacher also uses the combined form $R_i' = aR_i + bR_j$ with $a \neq 0$.

**Steps:**
1. Write the augmented matrix $[A \mid B]$.
2. Pick a good pivot row for column 1 (the teacher circles it as "better"). Use it to make the entries below it in column 1 **zero**.
3. Use row 2 to make the entry below it in column 2 zero. Now the matrix is upper-triangular: $$\left[\begin{array}{ccc|c} * & * & * & * \\ 0 & * & * & * \\ 0 & 0 & * & * \end{array}\right]$$
4. Turn the rows back into equations. Solve the last one for $z$, then the middle one for $y$, then the first one for $x$.
5. ✓ Check by putting the answer into every original equation.

💡 Choose multipliers that avoid fractions, like the teacher's $R_2' = 2R_2 + 3R_1$.

⚠️ Apply each operation to the **whole row**, including the constant after the bar.

### Class examples

**Class example:** Solve using Gaussian elimination: $2x + y - z = 8$, $-3x - y + 2z = -11$, $-2x + y + 2z = -3$.

1. Augmented matrix: $$\left[\begin{array}{ccc|c} 2 & 1 & -1 & 8 \\ -3 & -1 & 2 & -11 \\ -2 & 1 & 2 & -3 \end{array}\right]$$ Row 1 is the pivot row. Make the $-3$ and the $-2$ in column 1 zero.
2. $R_2' = 2R_2 + 3R_1$: $2(-3, -1, 2, -11) + 3(2, 1, -1, 8) = (0, 1, 1, 2)$.
3. $R_3' = R_1 + R_3$: $(2, 1, -1, 8) + (-2, 1, 2, -3) = (0, 2, 1, 5)$. $$\left[\begin{array}{ccc|c} 2 & 1 & -1 & 8 \\ 0 & 1 & 1 & 2 \\ 0 & 2 & 1 & 5 \end{array}\right]$$
4. $R_3' = R_3 - 2R_2$: $(0, 2, 1, 5) - 2(0, 1, 1, 2) = (0, 0, -1, 1)$. $$\left[\begin{array}{ccc|c} 2 & 1 & -1 & 8 \\ 0 & 1 & 1 & 2 \\ 0 & 0 & -1 & 1 \end{array}\right]$$
5. Back to equations: $2x + y - z = 8$ (i), $y + z = 2$ (ii), $-z = 1$ (iii).
6. From (iii): $z = -1$. From (ii): $y + (-1) = 2 \Rightarrow y = 3$. From (i): $2x + 3 + 1 = 8 \Rightarrow 2x = 4 \Rightarrow x = 2$.

**Answer:** $x = 2$, $y = 3$, $z = -1$ ✓

✓ Check: $-3(2) - 3 + 2(-1) = -11$ and $-2(2) + 3 + 2(-1) = -3$.

⚠️ The note labels the last step "(iii)", but it uses equation (i).

**Class practice questions** (not solved in the note):

**Q3:** $2x + y - z = 1$, $4x - 6y = -2$, $-2x + 7y + 2z = 9$.
1. $R_2' = R_2 - 2R_1$ and $R_3' = R_3 + R_1$: $$\left[\begin{array}{ccc|c} 2 & 1 & -1 & 1 \\ 0 & -8 & 2 & -4 \\ 0 & 8 & 1 & 10 \end{array}\right]$$
2. $R_3' = R_3 + R_2$: the last row becomes $(0, 0, 3, 6)$, so $z = 2$.
3. $-8y + 2(2) = -4 \Rightarrow y = 1$. Then $2x + 1 - 2 = 1 \Rightarrow x = 1$.

**Answer:** $(x, y, z) = (1, 1, 2)$ ✓

**Q2:** $x + y + z = 6$, $2x + y + z = 14$, $x + 2y + 3z = 14$.

**Answer as written:** $(x, y, z) = (8, -12, 10)$.

⚠️ This answer is odd, so the question was probably miscopied. With $7$ instead of $14$ in the second equation ($2x + y + z = 7$), the echelon form is $$\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & -1 & -1 & -5 \\ 0 & 0 & 1 & 3 \end{array}\right]$$ and the answer is the neat $(1, 2, 3)$. Check your copy.

**Q4:** $x + y + z = 9$, $2x - 3y + 4z = 13$, $3x + 2y - z = 3$.

**Answer as written:** $x = \dfrac{15}{22}$, $y = \dfrac{34}{11}$, $z = \dfrac{115}{22}$ (not whole numbers).

⚠️ Check your copy: a constant is probably miscopied. If the last equation is $3x + 4y + 5z = 40$ (a standard textbook version), the answer is $(1, 3, 5)$.

📝 **Practice:** (1) Redo the class example without looking. (2) Solve Q3 by Gaussian elimination. (3) Solve $x + y + z = 6$, $2x - y + z = 3$, $x + 2y - z = 2$ by Gaussian elimination (the answer must match 1.3: $(1, 2, 3)$).

## 1.3 Inverse Matrix & X = A⁻¹B

### Key idea

**Definition:** $A^{-1}$ is the matrix with $AA^{-1} = A^{-1}A = I$. It exists only if $\lvert A \rvert \neq 0$.

**Formula:** $$A^{-1} = \dfrac{1}{\lvert A \rvert}\,\text{adj}(A), \quad \text{adj}(A) = (\text{matrix of cofactors})^{T}$$

**$2\times2$ shortcut:** $$\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \dfrac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$$

### Formula / Method

The class's way:
1. Find $\lvert A \rvert$. If it is $0$, there is no inverse.
2. Find all 9 cofactors $C_{11}, \dots, C_{33}$. Remember the signs $+\,-\,+$.
3. Write the cofactor matrix and **transpose** it to get $\text{adj}(A)$.
4. $A^{-1} = \dfrac{1}{\lvert A \rvert}\,\text{adj}(A)$.
5. To solve a system $AX = B$: $X = A^{-1}B$.
6. ✓ Check by putting the answer back into the equations.

⚠️ The most common mistake is forgetting to transpose. Row of cofactors $\to$ column of $\text{adj}(A)$.

### Class examples

**Class example 1:** Solve $x + y + z = 6$, $2x - y + z = 3$, $x + 2y - z = 2$.

1. $$A = \begin{bmatrix} 1 & 1 & 1 \\ 2 & -1 & 1 \\ 1 & 2 & -1 \end{bmatrix}, \quad B = \begin{bmatrix} 6 \\ 3 \\ 2 \end{bmatrix}$$
2. $$\lvert A \rvert = 1(1 - 2) - 1(-2 - 1) + 1(4 + 1) = -1 + 3 + 5 = 7$$
3. Cofactors: $C_{11} = -1$, $C_{12} = 3$, $C_{13} = 5$, $C_{21} = 3$, $C_{22} = -2$, $C_{23} = -1$, $C_{31} = 2$, $C_{32} = 1$, $C_{33} = -3$.
4. Transpose: $$\text{adj}(A) = \begin{bmatrix} -1 & 3 & 2 \\ 3 & -2 & 1 \\ 5 & -1 & -3 \end{bmatrix}$$
5. $$X = \dfrac{1}{7}\begin{bmatrix} -1\cdot6 + 3\cdot3 + 2\cdot2 \\ 3\cdot6 - 2\cdot3 + 1\cdot2 \\ 5\cdot6 - 1\cdot3 - 3\cdot2 \end{bmatrix} = \dfrac{1}{7}\begin{bmatrix} 7 \\ 14 \\ 21 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}$$

**Answer:** $x = 1$, $y = 2$, $z = 3$ ✓ (check: $1 + 2 + 3 = 6$)

⚠️ **Mistake in the note:** it writes $31$ in the third row, but $30 - 3 - 6 = 21$. The final answer, $z = 3$, is still right.

**Class example 2:** Solve $2x_1 + x_2 + x_3 = 5$, $3x_1 + 5x_2 + 2x_3 = 15$, $2x_1 + x_2 + 4x_3 = 8$.

1. $$A = \begin{bmatrix} 2 & 1 & 1 \\ 3 & 5 & 2 \\ 2 & 1 & 4 \end{bmatrix}, \quad B = \begin{bmatrix} 5 \\ 15 \\ 8 \end{bmatrix}$$
2. $$\lvert A \rvert = 2(20 - 2) - 1(12 - 4) + 1(3 - 10) = 36 - 8 - 7 = 21$$
3. Cofactors: $C_{11} = 18$, $C_{12} = -8$, $C_{13} = -7$, $C_{21} = -3$, $C_{22} = 6$, $C_{23} = 0$, $C_{31} = -3$, $C_{32} = -1$, $C_{33} = 7$.
4. Transpose: $$\text{adj}(A) = \begin{bmatrix} 18 & -3 & -3 \\ -8 & 6 & -1 \\ -7 & 0 & 7 \end{bmatrix}, \quad A^{-1} = \dfrac{1}{21}\begin{bmatrix} 18 & -3 & -3 \\ -8 & 6 & -1 \\ -7 & 0 & 7 \end{bmatrix}$$
5. $$X = \dfrac{1}{21}\begin{bmatrix} 90 - 45 - 24 \\ -40 + 90 - 8 \\ -35 + 0 + 56 \end{bmatrix} = \dfrac{1}{21}\begin{bmatrix} 21 \\ 42 \\ 21 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix}$$

**Answer:** $x_1 = 1$, $x_2 = 2$, $x_3 = 1$ ✓

⚠️ **Mistake in the note:** one line writes $\frac{1}{25}$. It should be $\frac{1}{21}$.

📝 **Practice:** (1) Set A Q3. (2) Set A Q5. (3) Find the inverse of $\begin{bmatrix} 3 & 2 \\ 7 & 5 \end{bmatrix}$ with the $2\times2$ shortcut.

## 1.4 Cramer's Rule

### Key idea

The note says "cramer করতে হবে", so you must know it. For $AX = B$ with $\lvert A \rvert \neq 0$, each unknown is a ratio of two determinants: $$x = \dfrac{\lvert A_x \rvert}{\lvert A \rvert}, \quad y = \dfrac{\lvert A_y \rvert}{\lvert A \rvert}, \quad z = \dfrac{\lvert A_z \rvert}{\lvert A \rvert}$$
$A_x$ is $A$ with **column 1 replaced by $B$**. $A_y$ replaces column 2, and $A_z$ replaces column 3.

### Formula / Method

1. Write $A$ and $B$. Find $\lvert A \rvert$. If $\lvert A \rvert = 0$, Cramer's rule cannot be used.
2. Build $A_x$: put $B$ in column 1. Find $\lvert A_x \rvert$.
3. Build $A_y$ (column 2) and $A_z$ (column 3) the same way. Find their determinants.
4. Divide each by $\lvert A \rvert$.
5. ✓ **Always check** by putting the answer back into the equations.

### Class examples

**Class example:** the same system as 1.3 example 2: $2x_1 + x_2 + x_3 = 5$, $3x_1 + 5x_2 + 2x_3 = 15$, $2x_1 + x_2 + 4x_3 = 8$.

1. $\lvert A \rvert = 21$ (from 1.3).
2. $$\lvert A_x \rvert = \begin{vmatrix} 5 & 1 & 1 \\ 15 & 5 & 2 \\ 8 & 1 & 4 \end{vmatrix} = 5(20 - 2) - 1(60 - 16) + 1(15 - 40) = 90 - 44 - 25 = 21$$
3. $$\lvert A_y \rvert = \begin{vmatrix} 2 & 5 & 1 \\ 3 & 15 & 2 \\ 2 & 8 & 4 \end{vmatrix} = 2(60 - 16) - 5(12 - 4) + 1(24 - 30) = 88 - 40 - 6 = 42$$
4. $$\lvert A_z \rvert = \begin{vmatrix} 2 & 1 & 5 \\ 3 & 5 & 15 \\ 2 & 1 & 8 \end{vmatrix} = 2(40 - 15) - 1(24 - 30) + 5(3 - 10) = 50 + 6 - 35 = 21$$
5. $$x_1 = \dfrac{21}{21} = 1, \quad x_2 = \dfrac{42}{21} = 2, \quad x_3 = \dfrac{21}{21} = 1$$

**Answer:** $(x_1, x_2, x_3) = (1, 2, 1)$ ✓

✓ Check in equation 2: $3(1) + 5(2) + 2(1) = 15$.

📝 **Practice:** (1) Set A Q4. (2) Solve $x + y + z = 6$, $2x - y + z = 3$, $x + 2y - z = 2$ by Cramer's rule (answer must match 1.3: $(1, 2, 3)$). (3) Solve $2x + 3y = 13$, $x - y = -1$ by Cramer's rule.

## 1.5 Linear Transformation

### Key idea

**Definition (class note):** a linear transformation is a special rule, or function, that maps vectors from one space to another. It keeps the origin fixed, keeps grid lines straight, and preserves two core operations: **vector addition and scalar multiplication**.

**Formal definition:** $T: V \to W$ is linear if, for all vectors $u, v$ and every scalar $c$:
1. $T(u + v) = T(u) + T(v)$ (additivity)
2. $T(cu) = c\,T(u)$ (homogeneity)

This is the boxed suggestion: "transformation হবে কিনা কোনো function দেয়া থাকলে", so expect a "check whether $T$ is linear" question.

### Formula / Method

How to check whether a given function is a linear transformation:
1. Is $T(0) = 0$? If not, $T$ is **not** linear. Stop.
2. Check additivity with $u = (x_1, y_1)$ and $v = (x_2, y_2)$: work out $T(u + v)$ and $T(u) + T(v)$ and compare.
3. Check homogeneity: work out $T(cu)$ and $c\,T(u)$ and compare.
4. If either fails, give one **counter-example with numbers**.

⚠️ Red flags (not linear): a constant term ($x + 1$), $x^2$, $xy$, $\lvert x \rvert$, $\sin x$. Every output must be a plain combination like $ax + by$.

### Class examples

The class note gives the definition. These are the matching suggestion-style questions (Set A Q6).

**Example 1:** Is $T(x, y) = (x + y,\ 2x - y)$ linear?

1. $T(0, 0) = (0, 0)$ ✓
2. Let $u = (x_1, y_1)$, $v = (x_2, y_2)$. $$T(u + v) = \big((x_1 + x_2) + (y_1 + y_2),\ 2(x_1 + x_2) - (y_1 + y_2)\big)$$ $$= (x_1 + y_1,\ 2x_1 - y_1) + (x_2 + y_2,\ 2x_2 - y_2) = T(u) + T(v)$$ ✓
3. $$T(cu) = (cx_1 + cy_1,\ 2cx_1 - cy_1) = c\,(x_1 + y_1,\ 2x_1 - y_1) = c\,T(u)$$ ✓

**Answer:** Yes, $T$ is a linear transformation.

**Example 2:** Is $T(x, y) = (x + 1,\ y)$ linear?

1. $T(0, 0) = (1, 0) \neq (0, 0)$.

**Answer:** No. It does not keep the origin fixed. (Counter-example for additivity: $T(1,0) + T(1,0) = (4, 0)$, but $T(2, 0) = (3, 0)$.)

📝 **Practice:** (1) Set A Q6. (2) Set D Q1(b). (3) Is $T(x, y, z) = (x - z,\ 3y)$ linear? Is $T(x, y) = (\lvert x \rvert,\ y)$ linear?

## 1.6 Eigenvalues & Eigenvectors

### Key idea

⭐⭐ This may be the **big $\lambda$ question**. Learn every step.

**Eigenvalue (class note):** eigenvalues are scalar values linked to a matrix or linear transformation. They show how much an eigenvector is stretched or compressed by the transformation. The eigenvector's direction stays the same, unless the eigenvalue is negative, in which case the direction is simply reversed.

**Eigenvector (class note):** eigenvectors are non-zero vectors that, when multiplied by a matrix, change only in magnitude, not direction.

**Equation:** $$Av = \lambda v$$ where $A$ = square matrix, $v$ = eigenvector ($v \neq 0$), $\lambda$ = eigenvalue.

Why the method works: $Av = \lambda v \Rightarrow (A - \lambda I)v = 0$. A non-zero $v$ exists only when $\det(A - \lambda I) = 0$.

### Formula / Method

1. Write $A - \lambda I$. Subtract $\lambda$ from the **diagonal only**.
2. **Characteristic equation:** $\det(A - \lambda I) = 0$. Solve it for $\lambda$.
3. For each $\lambda$, solve $(A - \lambda I)v = 0$ to get $v$.
4. **The eigenvector can never be the zero vector.** One variable is always free: set it to $1$ or another convenient number.
5. ✓ Check that $Av = \lambda v$.

**Useful checks:**
- Sum of eigenvalues $=$ trace (sum of the diagonal).
- Product of eigenvalues $= \lvert A \rvert$.

💡 For a $3\times3$, expand $\det(A - \lambda I)$ along a row or column with zeros, so a factor like $(6 - \lambda)$ comes out straight away.

### Class examples

**Class example 1 ($2\times2$):** Find the eigenvalues and eigenvectors of $A = \begin{bmatrix} 1 & 2 \\ 5 & 4 \end{bmatrix}$.

1. $$\det(A - \lambda I) = \begin{vmatrix} 1 - \lambda & 2 \\ 5 & 4 - \lambda \end{vmatrix} = (1 - \lambda)(4 - \lambda) - 10$$
2. $$= \lambda^2 - 5\lambda - 6 = (\lambda - 6)(\lambda + 1) = 0 \Rightarrow \lambda = 6, -1$$
3. **$\lambda = 6$:** $$\begin{bmatrix} -5 & 2 \\ 5 & -2 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = 0 \Rightarrow -5x + 2y = 0 \Rightarrow v = \begin{bmatrix} 2 \\ 5 \end{bmatrix}$$
4. **$\lambda = -1$:** $$\begin{bmatrix} 2 & 2 \\ 5 & 5 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = 0 \Rightarrow x + y = 0 \Rightarrow v = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$$
5. ✓ Check: $A\begin{bmatrix} 2 \\ 5 \end{bmatrix} = \begin{bmatrix} 12 \\ 30 \end{bmatrix} = 6\begin{bmatrix} 2 \\ 5 \end{bmatrix}$ and $A\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} -1 \\ 1 \end{bmatrix} = -1\begin{bmatrix} 1 \\ -1 \end{bmatrix}$. Trace: $6 + (-1) = 5 = 1 + 4$. Product: $6 \cdot (-1) = -6 = \lvert A \rvert$.

**Answer:** $\lambda = 6$, $v = (2, 5)$; $\lambda = -1$, $v = (1, -1)$.

**Class example 2 ($3\times3$, big question):** Find the eigenvalues and eigenvectors of $$A = \begin{bmatrix} 5 & 2 & 0 \\ 2 & 5 & 0 \\ -3 & 4 & 6 \end{bmatrix}$$

1. $$A - \lambda I = \begin{bmatrix} 5 - \lambda & 2 & 0 \\ 2 & 5 - \lambda & 0 \\ -3 & 4 & 6 - \lambda \end{bmatrix}$$
2. Expand along column 3 (two zeros): $$\det(A - \lambda I) = (6 - \lambda)\big[(5 - \lambda)^2 - 4\big] = (6 - \lambda)(\lambda^2 - 10\lambda + 21)$$
3. $$= (6 - \lambda)(\lambda - 7)(\lambda - 3) = 0 \Rightarrow \lambda = 6, 7, 3$$
4. **$\lambda = 6$:** $$A - 6I = \begin{bmatrix} -1 & 2 & 0 \\ 2 & -1 & 0 \\ -3 & 4 & 0 \end{bmatrix}$$ Rows 1 and 2: $-x + 2y = 0$ and $2x - y = 0$, so $x = 0$, $y = 0$. Column 3 is all zeros, so **$z$ is free**. Take $z = 1$: $$v_1 = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}$$
5. **$\lambda = 7$:** $$A - 7I = \begin{bmatrix} -2 & 2 & 0 \\ 2 & -2 & 0 \\ -3 & 4 & -1 \end{bmatrix}$$ Row 1: $x = y$. Row 3: $-3x + 4y - z = 0 \Rightarrow -3x + 4x - z = 0 \Rightarrow z = x$. Take $x = 1$: $$v_2 = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$$
6. **$\lambda = 3$:** $$A - 3I = \begin{bmatrix} 2 & 2 & 0 \\ 2 & 2 & 0 \\ -3 & 4 & 3 \end{bmatrix}$$ Row 1: $y = -x$. Row 3: $-3x + 4(-x) + 3z = 0 \Rightarrow -7x + 3z = 0 \Rightarrow z = \dfrac{7x}{3}$. Take $x = 3$: $$v_3 = \begin{bmatrix} 3 \\ -3 \\ 7 \end{bmatrix}$$
7. ✓ Check: $A\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 7 \\ 7 \\ 7 \end{bmatrix}$ and $A\begin{bmatrix} 3 \\ -3 \\ 7 \end{bmatrix} = \begin{bmatrix} 9 \\ -9 \\ 21 \end{bmatrix} = 3\begin{bmatrix} 3 \\ -3 \\ 7 \end{bmatrix}$. Trace: $6 + 7 + 3 = 16 = 5 + 5 + 6$. Product: $6 \cdot 7 \cdot 3 = 126 = \lvert A \rvert$.

**Answer:** $\lambda = 6, 7, 3$ with $v = (0, 0, 1)$, $(1, 1, 1)$, $(3, -3, 7)$.

⚠️ **Mistakes in the note:**
- For $\lambda = 6$ and $\lambda = 3$, the note concludes $v = (0, 0, 0)$. That is impossible for an eigenvector. The note forgot that $z$ is free.
- The note writes $5 - \lambda$ instead of **$6 - \lambda$** in the bottom-right corner of $A - \lambda I$.

**Class HW:** Find the eigenvalues and eigenvectors of $$A = \begin{bmatrix} 2 & 2 & 2 \\ 2 & 2 & 2 \\ 2 & 2 & 2 \end{bmatrix}$$

1. All rows are equal, so the rank is $1$. Two eigenvalues are $0$. The trace is $6$, so the third is $6$. (Full equation: $\det(A - \lambda I) = -\lambda^2(\lambda - 6) = 0$.) So $\lambda = 6, 0, 0$.
2. **$\lambda = 6$:** $$A - 6I = \begin{bmatrix} -4 & 2 & 2 \\ 2 & -4 & 2 \\ 2 & 2 & -4 \end{bmatrix} \Rightarrow x = y = z \Rightarrow v = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$$
3. **$\lambda = 0$:** $Av = 0 \Rightarrow 2x + 2y + 2z = 0 \Rightarrow x + y + z = 0$. Two variables are free, for example $$v = \begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix} \text{ and } \begin{bmatrix} 1 \\ 0 \\ -1 \end{bmatrix}$$
4. ✓ Check: $A(1, 1, 1) = (6, 6, 6)$. Product of eigenvalues $6 \cdot 0 \cdot 0 = 0 = \lvert A \rvert$.

**Answer:** $\lambda = 6$, $v = (1, 1, 1)$; $\lambda = 0$ (twice), $v = (1, -1, 0)$ and $(1, 0, -1)$.

**Unfinished class example:** $A = \begin{bmatrix} 2 & 4 & 1 \\ 3 & 6 & 3 \\ 4 & -2 & 2 \end{bmatrix}$. The characteristic equation is $$\lambda^3 - 10\lambda^2 + 18\lambda - 30 = 0$$ It has no whole-number roots (one real root near $8.26$). ⚠️ Check this matrix with your teacher; an exam question would give whole-number answers.

📝 **Practice:** (1) Set A Q8 (the big question above, from memory). (2) Set D Q1(a). (3) Find the eigenvalues and eigenvectors of $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ and check with the trace and determinant.
