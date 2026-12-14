## 0.1

### EN
- Exam pattern: **Linear Algebra 1 + Complex 2 + Statistics 3**, plus Class Test (CT) questions may repeat.
- Linear: inverse matrix, and the definition of a linear transformation + checking if a function is linear.
- Complex: residue, integration, harmonic, conjugate, singularity.
- Statistics: binomial, dice, Gaussian (normal) distribution, and a **big $\lambda$ question**.
- "lemda" may mean Poisson $\lambda$ **or** eigenvalue $\lambda$: prepare both.
- Priority by marks: Statistics > Complex > Linear. Watch the ⚠️ corrections (eigenvectors, Problem 8, Residue Problem 4).

### BN
- Exam pattern: **Linear Algebra 1 + Complex 2 + Statistics 3**, আর Class Test (CT) এর question আবার আসতে পারে।
- Linear: inverse matrix, আর linear transformation এর definition + কোনো function linear কিনা check করা।
- Complex: residue, integration, harmonic, conjugate, singularity।
- Statistics: binomial, dice, Gaussian (normal) distribution, আর একটা **big $\lambda$ question**।
- "lemda" মানে Poisson $\lambda$ **অথবা** eigenvalue $\lambda$ হতে পারে: দুটোই prepare করো।
- Marks অনুযায়ী priority: Statistics > Complex > Linear। ⚠️ correction গুলো খেয়াল রাখো (eigenvectors, Problem 8, Residue Problem 4)।

## 1.1

### EN
- $2\times2$: $\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc$.
- $3\times3$: expand along row 1 with signs $+\,-\,+$.
- Cofactor: $C_{ij} = (-1)^{i+j} M_{ij}$ (delete row $i$, column $j$).
- $4\times4$: expand along the row or column with the **most zeros**, then combine the $3\times3$ minors.
- Class HW: $D = -9(-194) - 5(32) = 1586$.

### BN
- $2\times2$: $\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc$।
- $3\times3$: row 1 ধরে expand করো, sign $+\,-\,+$।
- Cofactor: $C_{ij} = (-1)^{i+j} M_{ij}$ (row $i$, column $j$ বাদ দাও)।
- $4\times4$: যে row বা column এ **সবচেয়ে বেশি zero**, সেটা ধরে expand করো, তারপর $3\times3$ minor গুলো combine করো।
- Class HW: $D = -9(-194) - 5(32) = 1586$।

## 1.2

### EN
- Matrix form: $AX = B$ ($A$ = coefficients, $X$ = unknowns, $B$ = constants).
- Augmented matrix: $[A \mid B]$, constants after the bar.
- Keep the variable order the same; write $0$ for a missing variable.
- Solve with the inverse (1.3), Cramer (1.4) or row reduction.
- Note slip: in the 4-variable example the last constant is $+5$, not $-5$.

### BN
- Matrix form: $AX = B$ ($A$ = coefficient, $X$ = unknown, $B$ = constant)।
- Augmented matrix: $[A \mid B]$, bar এর পরে constant গুলো।
- Variable এর order সব equation এ same রাখো; কোনো variable না থাকলে $0$ লেখো।
- Solve করো inverse (1.3), Cramer (1.4) বা row reduction দিয়ে।
- Note এর ভুল: 4-variable example এ last constant $+5$, $-5$ না।

## 1.7

### EN
- Write $[A \mid B]$, use row operations to make every entry below the diagonal zero, then back-substitute from the bottom row.
- Allowed: swap rows, $R_i' = kR_i$ ($k \neq 0$), $R_i' = R_i + kR_j$. Always change the whole row, constant included.
- Class example: $R_2' = 2R_2 + 3R_1$, $R_3' = R_1 + R_3$, then $R_3' = R_3 - 2R_2$ gives $-z = 1$, so $(x, y, z) = (2, 3, -1)$.
- Practice Q3: $(1, 1, 2)$.
- ⚠️ Q2 as written gives $(8, -12, 10)$; with $2x + y + z = 7$ it gives $(1, 2, 3)$. Q4 as written is not whole numbers; with $3x + 4y + 5z = 40$ it gives $(1, 3, 5)$. Check your copy.

### BN
- $[A \mid B]$ লেখো, row operation দিয়ে diagonal এর নিচের সব entry zero বানাও, তারপর নিচের row থেকে back-substitute করো।
- যা করা যায়: row swap, $R_i' = kR_i$ ($k \neq 0$), $R_i' = R_i + kR_j$। সবসময় পুরো row বদলাও, constant সহ।
- Class example: $R_2' = 2R_2 + 3R_1$, $R_3' = R_1 + R_3$, তারপর $R_3' = R_3 - 2R_2$ থেকে আসে $-z = 1$, তাই $(x, y, z) = (2, 3, -1)$।
- Practice Q3: $(1, 1, 2)$।
- ⚠️ Q2 যেভাবে লেখা সেভাবে $(8, -12, 10)$; $2x + y + z = 7$ নিলে $(1, 2, 3)$। Q4 যেভাবে লেখা সেভাবে whole number আসে না; $3x + 4y + 5z = 40$ নিলে $(1, 3, 5)$। নিজের copy check করো।

## 1.3

### EN
- $A^{-1}$ exists only if $\lvert A \rvert \neq 0$; $AA^{-1} = I$.
- $A^{-1} = \dfrac{1}{\lvert A \rvert}\,\text{adj}(A)$, with $\text{adj}(A) = (\text{cofactor matrix})^{T}$.
- Steps: $\lvert A \rvert$ → 9 cofactors (signs $+\,-\,+$) → **transpose** → divide by $\lvert A \rvert$.
- Solve a system: $X = A^{-1}B$.
- $2\times2$: $\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \dfrac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$.

### BN
- $A^{-1}$ থাকবে শুধু যদি $\lvert A \rvert \neq 0$ হয়; $AA^{-1} = I$।
- $A^{-1} = \dfrac{1}{\lvert A \rvert}\,\text{adj}(A)$, যেখানে $\text{adj}(A) = (\text{cofactor matrix})^{T}$।
- Steps: $\lvert A \rvert$ → 9টা cofactor (sign $+\,-\,+$) → **transpose** → $\lvert A \rvert$ দিয়ে ভাগ।
- System solve: $X = A^{-1}B$।
- $2\times2$: $\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \dfrac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$।

## 1.4

### EN
- Works only when $\lvert A \rvert \neq 0$.
- $x = \dfrac{\lvert A_x \rvert}{\lvert A \rvert}$, $y = \dfrac{\lvert A_y \rvert}{\lvert A \rvert}$, $z = \dfrac{\lvert A_z \rvert}{\lvert A \rvert}$.
- $A_x$: replace column 1 of $A$ by $B$ ($A_y$: column 2, $A_z$: column 3).
- Class example: $\lvert A \rvert = 21$, $\lvert A_x \rvert = 21$, $\lvert A_y \rvert = 42$, $\lvert A_z \rvert = 21$, so $(1, 2, 1)$.
- Always check by substituting back.

### BN
- শুধু $\lvert A \rvert \neq 0$ হলেই কাজ করে।
- $x = \dfrac{\lvert A_x \rvert}{\lvert A \rvert}$, $y = \dfrac{\lvert A_y \rvert}{\lvert A \rvert}$, $z = \dfrac{\lvert A_z \rvert}{\lvert A \rvert}$।
- $A_x$: $A$ এর column 1 এর জায়গায় $B$ বসাও ($A_y$: column 2, $A_z$: column 3)।
- Class example: $\lvert A \rvert = 21$, $\lvert A_x \rvert = 21$, $\lvert A_y \rvert = 42$, $\lvert A_z \rvert = 21$, তাই $(1, 2, 1)$।
- সবসময় answer বসিয়ে check করো।

## 1.5

### EN
- LT: maps vectors, keeps the origin fixed, keeps grid lines straight, preserves addition and scalar multiplication.
- Rules: $T(u + v) = T(u) + T(v)$ and $T(cu) = c\,T(u)$.
- Test 1: if $T(0) \neq 0$, it is not linear.
- Then check both rules with $u = (x_1, y_1)$, $v = (x_2, y_2)$; if one fails, give a number counter-example.
- Red flags: constant term, $x^2$, $xy$, $\lvert x \rvert$, $\sin x$.

### BN
- LT: vector কে map করে, origin fixed রাখে, grid line সোজা রাখে, addition আর scalar multiplication preserve করে।
- Rules: $T(u + v) = T(u) + T(v)$ আর $T(cu) = c\,T(u)$।
- Test 1: $T(0) \neq 0$ হলে linear না।
- তারপর $u = (x_1, y_1)$, $v = (x_2, y_2)$ নিয়ে দুটো rule check করো; একটা fail করলে সংখ্যা দিয়ে counter-example দাও।
- Red flag: constant term, $x^2$, $xy$, $\lvert x \rvert$, $\sin x$।

## 1.6

### EN
- $Av = \lambda v$, with $v \neq 0$.
- Characteristic equation: $\det(A - \lambda I) = 0$ (subtract $\lambda$ on the diagonal only).
- For each $\lambda$, solve $(A - \lambda I)v = 0$; one variable is free, set it to $1$. Never $v = 0$.
- Checks: sum of $\lambda$ = trace, product of $\lambda$ = $\lvert A \rvert$, and $Av = \lambda v$.
- Big class example: $\lambda = 6, 7, 3$ with $v = (0,0,1), (1,1,1), (3,-3,7)$ (the note wrongly got $v = 0$).

### BN
- $Av = \lambda v$, যেখানে $v \neq 0$।
- Characteristic equation: $\det(A - \lambda I) = 0$ (শুধু diagonal থেকে $\lambda$ বিয়োগ)।
- প্রতিটা $\lambda$ এর জন্য $(A - \lambda I)v = 0$ solve করো; একটা variable free, সেটা $1$ ধরো। $v = 0$ কখনো না।
- Check: $\lambda$ গুলোর sum = trace, product = $\lvert A \rvert$, আর $Av = \lambda v$।
- Big class example: $\lambda = 6, 7, 3$, $v = (0,0,1), (1,1,1), (3,-3,7)$ (note এ ভুল করে $v = 0$ এসেছিল)।
