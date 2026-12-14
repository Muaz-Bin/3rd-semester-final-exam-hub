# BLOCK 0 (Mon 14 Dec, 02:40–03:15): START HERE

## 0.1 Exam Pattern & Teacher's Suggestion

### স্যারের suggestion (সহজ করে বোঝানো)

এটা এসেছে এক বন্ধুর note থেকে। Class-এ স্যার যা বলেছেন, সেটা ও লিখে রেখেছিল।

| আসল note | মানে কী | কোথায় পড়বে |
|---|---|---|
| Linear (১টা) | Linear Algebra থেকে **১টা question** | Block 1 |
| Inverse Matrix | একটা matrix-এর inverse বের করা | 1.3 |
| Definition → linear transformation (box: "transformation হবে কিনা কোনো function দেয়া থাকলে") | LT-র definition লেখো, আর **কোনো function দেওয়া থাকলে সেটা linear transformation কিনা check করো** | 1.5 |
| CT-র question | Class Test-এর question আবার আসতে পারে। তোমার CT-র খাতা revise করো | সব অংশ |
| complex (২টা) → residue, integration, harmonic, conjugate | Complex Analysis থেকে **২টা question** | Complex অংশ |
| singularity | Singularity-র types | Complex অংশ |
| binomial theory, dice | Binomial theorem, binomial distribution, dice-এর probability | Statistics অংশ |
| cussian (Gaussian), distribution | Normal (Gaussian) distribution | Statistics অংশ |
| stat থেকে ৩টা থাকবে, lemda, big question | Statistics থেকে **৩টা question**, আর **$\lambda$ (lambda) নিয়ে একটা big question** | Poisson $\lambda$ **অথবা** eigenvalue $\lambda$ (1.6) |

> **"lemda" নিয়ে কথা:** Linear Algebra-র note-এ **eigenvalue $\lambda$** নিয়ে অনেক সময় দেওয়া হয়েছে। তাই big $\lambda$ question-টা Poisson না হয়ে eigenvalue-ও হতে পারে। **দুটোই prepare করো:** 1.6 (eigenvalue) আর Statistics-এর Poisson distribution।

### Exam-এর সম্ভাব্য pattern

**Linear Algebra 1 + Complex 2 + Statistics 3 + CT-র question।**

### Class note-এ কী কী আছে

- **Complex Analysis note (30টা ছবি):** একই course-এর দুটো copy। এখানে আছে Cauchy–Riemann equations (definition, derivation, problem 1–6 আর 10), analytic function $f(z)$ বের করা (problem 2, 7, 8, 9), holomorphic function, Taylor series, zeros, singularities (removable, poles, essential), residue আর residue theorem, আর residue problem 1–4।
- **Linear Algebra note (17 পৃষ্ঠা):** system of equations আর augmented matrix, $3\times3$ আর $4\times4$ determinant ($4\times4$ HW-এর answer $1586$), adjoint দিয়ে inverse আর $X = A^{-1}B$, Cramer's rule (note-এ লেখা "cramer করতে হবে", মানে এটা জানতেই হবে), Gaussian elimination (একটা worked example আর ৩টা practice system), linear transformation-এর definition, আর eigenvalue ও eigenvector ($2\times2$, $3\times3$ আর HW)।
- **Statistics note (নতুন):** probability-র basics (sample space, event, compound আর mutually exclusive event), independent, joint, marginal আর conditional probability, probability distribution (binomial, hypergeometric), expectation, variance আর SD (company-profit problem), আর Poisson ও normal distribution (bookstore আর water-consumption problem)। এই site-এর Statistics অংশ এই note থেকেই বানানো।

### Marks অনুযায়ী priority

**Statistics (3) > Complex (2) > Linear (1)।** এখন তিনটা অংশেরই class note আছে, তাই class-এর problem-গুলো আসার chance অনেক বেশি।

### ভুলগুলো কোথায় ঠিক করা আছে

Class note-এ কয়েকটা ভুল আছে। এই site-এ সেগুলো ঠিক করে দেওয়া আছে (⚠️ চিহ্ন খোঁজো):
- **Eigenvector** (1.6): note-এ দুটো eigenvector zero vector এসেছে।
- "Finding the analytic function $f(z)$"-এর **Problem 8** (Complex অংশ)।
- **Residue Problem 4** (Complex অংশ)।
- **Gaussian elimination** (1.7): practice Q2 আর Q4 সম্ভবত ভুল copy হয়েছে।
- 1.2 আর 1.3-এর ছোটখাটো ভুলও mark করা আছে।

# BLOCK 1 (Mon 14 Dec, 09:30–12:30): PART A — LINEAR ALGEBRA (1 question)

## 1.1 Determinants (3×3 and 4×4)

### মূল ধারণা

Determinant হলো একটা square matrix থেকে পাওয়া একটা single number। Inverse (1.3), Cramer's rule (1.4) আর eigenvalue (1.6), সব জায়গায় এটা লাগবে। Class note-এ $3\times3$ আর $4\times4$ determinant করানো হয়েছে।

### Formula / Method

1. **$2\times2$:** $$\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc$$
2. **$3\times3$ (row 1 ধরে expand):** $$\lvert A \rvert = a_{11}(a_{22}a_{33} - a_{23}a_{32}) - a_{12}(a_{21}a_{33} - a_{23}a_{31}) + a_{13}(a_{21}a_{32} - a_{22}a_{31})$$
3. **Sign pattern:** $$\begin{bmatrix} + & - & + \\ - & + & - \\ + & - & + \end{bmatrix}$$ Cofactor হলো $C_{ij} = (-1)^{i+j} M_{ij}$, যেখানে minor $M_{ij}$ মানে row $i$ আর column $j$ কেটে দেওয়ার পর যা থাকে তার determinant।
4. **$4\times4$:** সবচেয়ে বেশি **zero** যে row বা column-এ, সেটা ধরে expand করো। প্রতিটা term হবে $(\text{entry}) \times (\text{sign}) \times (3\times3 \text{ minor})$। তারপর note-এর ভাষায় "combine the result"।

💡 একটা zero entry তার পুরো term-টাই শেষ করে দেয়। তাই সবচেয়ে বেশি zero-ওয়ালা row বা column বাছলে অনেক কাজ বাঁচে।

### Class-এর উদাহরণ

**Class example (HW):** মান বের করো $$D = \begin{vmatrix} 2 & 1 & 4 & 9 \\ 3 & 5 & -2 & 0 \\ 9 & 2 & 8 & 5 \\ 5 & 8 & 2 & 0 \end{vmatrix}$$

1. Column 4-এ আছে $9, 0, 5, 0$: দুটো zero, তাই column 4 ধরে expand করো।
2. Sign: position $(1,4)$-এ $(-1)^{1+4} = -1$, আর position $(3,4)$-এ $(-1)^{3+4} = -1$। তাই $$D = -9\begin{vmatrix} 3 & 5 & -2 \\ 9 & 2 & 8 \\ 5 & 8 & 2 \end{vmatrix} - 5\begin{vmatrix} 2 & 1 & 4 \\ 3 & 5 & -2 \\ 5 & 8 & 2 \end{vmatrix}$$
3. প্রথম minor (row 1, column 4 বাদ): $$3(4 - 64) - 5(18 - 40) + (-2)(72 - 10) = -180 + 110 - 124 = -194$$
4. দ্বিতীয় minor (row 3, column 4 বাদ): $$2(10 + 16) - 1(6 + 10) + 4(24 - 25) = 52 - 16 - 4 = 32$$
5. Combine করো: $$D = -9(-194) - 5(32) = 1746 - 160 = 1586$$

**উত্তর:** $D = 1586$ ✓

⚠️ Note-এর একটা copy-তে উপরের ডান কোণের entry দেখাচ্ছে $3$, যেটা আসলে হওয়ার কথা $9$। $3$ নিলে answer হতো $422$। HW পৃষ্ঠায় $9$ আছে, তাই $1586$-ই ঠিক।

📝 **Practice:** (1) Set A Q1 (উপরের class HW, না দেখে আবার করো)। (2) মান বের করো $\begin{vmatrix} 2 & 1 & 4 \\ 3 & 5 & -2 \\ 9 & 2 & 8 \end{vmatrix}$ (তোমার আসা উচিত $-110$)। (3) $4\times4$ HW-টা আবার করো, এবার row 2 বা row 4 ধরে expand করে, আর check করো এখনো $1586$ আসছে কিনা।

## 1.2 Systems of Equations & Augmented Matrix

### মূল ধারণা

একটা system of linear equations-কে matrix form $AX = B$-এ লেখা যায়:
- $A$ = **coefficient matrix**,
- $X$ = unknown-গুলোর column,
- $B$ = constant-গুলোর column।

**Augmented matrix** $[A \mid B]$-এ coefficient আর constant একসাথে লেখা হয়, constant-গুলোর আগে একটা দাগ (bar) দিয়ে।

### Formula / Method

1. প্রতিটা equation-এ variable-গুলো একই order-এ সাজাও ($x, y, z, \dots$)। কোনো variable না থাকলে সেখানে $0$ বসাও।
2. Coefficient-গুলো row ধরে ধরে $A$-তে copy করো।
3. ডান পাশের মানগুলো $B$-তে copy করো।
4. Augmented matrix: একটা bar-এর পরে $B$-কে extra column হিসেবে বসাও।
5. Matrix form: তিনটা matrix দেখিয়ে $AX = B$ লেখো।
6. Solve করতে inverse (1.3), Cramer's rule (1.4), অথবা $[A \mid B]$-এর row reduction (Gaussian elimination, 1.7) ব্যবহার করো।

### Class-এর উদাহরণ

**Class example 1 (3 variable):** $2x + y + 4z = 9$, $3x + 5y - 2z = 3$, $9x + 2y + 8z = 15$।

- Augmented matrix: $$[A \mid B] = \left[\begin{array}{ccc|c} 2 & 1 & 4 & 9 \\ 3 & 5 & -2 & 3 \\ 9 & 2 & 8 & 15 \end{array}\right]$$
- Matrix form $AX = B$: $$\begin{bmatrix} 2 & 1 & 4 \\ 3 & 5 & -2 \\ 9 & 2 & 8 \end{bmatrix}\begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 9 \\ 3 \\ 15 \end{bmatrix}$$
- Determinant: $$\lvert A \rvert = 2(40 + 4) - 1(24 + 18) + 4(6 - 45) = 88 - 42 - 156 = -110$$
- Solution: $x = -\dfrac{3}{5}$, $y = \dfrac{9}{5}$, $z = \dfrac{21}{10}$।

⚠️ এগুলো whole number না। তোমার note-এর copy-তে constant-গুলো check করো; exam-এর question-এ সাধারণত whole number-ই দেয়।

**Class example 2 (4 variable):** $2x + 9y + 5z + 3w = 8$, $x + 2y + 3z + 9w = 2$, $9x + 4z = 0$, $5y + 2w = 5$।

- যে variable নেই, সেখানে $0$: তৃতীয় equation হবে $9x + 0y + 4z + 0w = 0$, চতুর্থটা $0x + 5y + 0z + 2w = 5$।
- Augmented matrix: $$\left[\begin{array}{cccc|c} 2 & 9 & 5 & 3 & 8 \\ 1 & 2 & 3 & 9 & 2 \\ 9 & 0 & 4 & 0 & 0 \\ 0 & 5 & 0 & 2 & 5 \end{array}\right]$$

⚠️ **Note-এ ভুল:** শেষ row-তে লেখা $-5$। Equation $5y + 2w = 5$ থেকে এটা হওয়া উচিত $+5$।

📝 **Practice:** (1) Set A Q2। (2) $x + y + z = 6$, $2x - y + z = 3$, $x + 2y - z = 2$-এর augmented matrix আর matrix form লেখো। (3) $x - 2z = 4$, $3y + z = 1$, $x + y = 0$-এর augmented matrix লেখো (zero-গুলোর দিকে খেয়াল রাখো)।

## 1.7 Gaussian Elimination

### মূল ধারণা

Class note-এ লেখা "Solve using Gaussian Elimination"। System-টাকে augmented matrix $[A \mid B]$ হিসেবে লেখো। Row operation দিয়ে **diagonal-এর নিচের সব entry zero** বানাও (upper-triangular, বা echelon, form)। তারপর নিচের row থেকে উপরের দিকে solve করো (**back-substitution**)। Row operation solution বদলায় না, তাই শেষের সহজ system-এর answer আর আসল system-এর answer একই।

### Formula / Method

**যে row operation-গুলো করা যায়:**
1. দুটো row swap করো: $R_i \leftrightarrow R_j$।
2. একটা row-কে non-zero সংখ্যা দিয়ে গুণ করো: $R_i' = kR_i$, যেখানে $k \neq 0$।
3. অন্য row-এর multiple যোগ করো: $R_i' = R_i + kR_j$। স্যার combined form-ও use করেন: $R_i' = aR_i + bR_j$, যেখানে $a \neq 0$।

**Steps:**
1. Augmented matrix $[A \mid B]$ লেখো।
2. Column 1-এর জন্য একটা ভালো pivot row বাছো (স্যার এটাকে "better" লিখে circle করেন)। এটা দিয়ে column 1-এ এর নিচের entry-গুলো **zero** বানাও।
3. Row 2 দিয়ে column 2-এ এর নিচের entry zero বানাও। এখন matrix-টা upper-triangular: $$\left[\begin{array}{ccc|c} * & * & * & * \\ 0 & * & * & * \\ 0 & 0 & * & * \end{array}\right]$$
4. Row-গুলোকে আবার equation বানাও। শেষেরটা থেকে $z$, মাঝেরটা থেকে $y$, তারপর প্রথমটা থেকে $x$ বের করো।
5. ✓ Answer-টা আসল প্রতিটা equation-এ বসিয়ে check করো।

💡 এমন multiplier বাছো যাতে fraction না আসে, যেমন স্যারের $R_2' = 2R_2 + 3R_1$।

⚠️ প্রতিটা operation **পুরো row-তে** করো, bar-এর পরের constant-সহ।

### Class-এর উদাহরণ

**Class example:** Gaussian elimination দিয়ে solve করো: $2x + y - z = 8$, $-3x - y + 2z = -11$, $-2x + y + 2z = -3$।

1. Augmented matrix: $$\left[\begin{array}{ccc|c} 2 & 1 & -1 & 8 \\ -3 & -1 & 2 & -11 \\ -2 & 1 & 2 & -3 \end{array}\right]$$ Row 1 হলো pivot row। Column 1-এর $-3$ আর $-2$-কে zero বানাও।
2. $R_2' = 2R_2 + 3R_1$: $2(-3, -1, 2, -11) + 3(2, 1, -1, 8) = (0, 1, 1, 2)$।
3. $R_3' = R_1 + R_3$: $(2, 1, -1, 8) + (-2, 1, 2, -3) = (0, 2, 1, 5)$। $$\left[\begin{array}{ccc|c} 2 & 1 & -1 & 8 \\ 0 & 1 & 1 & 2 \\ 0 & 2 & 1 & 5 \end{array}\right]$$
4. $R_3' = R_3 - 2R_2$: $(0, 2, 1, 5) - 2(0, 1, 1, 2) = (0, 0, -1, 1)$। $$\left[\begin{array}{ccc|c} 2 & 1 & -1 & 8 \\ 0 & 1 & 1 & 2 \\ 0 & 0 & -1 & 1 \end{array}\right]$$
5. আবার equation-এ: $2x + y - z = 8$ (i), $y + z = 2$ (ii), $-z = 1$ (iii)।
6. (iii) থেকে: $z = -1$। (ii) থেকে: $y + (-1) = 2 \Rightarrow y = 3$। (i) থেকে: $2x + 3 + 1 = 8 \Rightarrow 2x = 4 \Rightarrow x = 2$।

**উত্তর:** $x = 2$, $y = 3$, $z = -1$ ✓

✓ Check: $-3(2) - 3 + 2(-1) = -11$ আর $-2(2) + 3 + 2(-1) = -3$।

⚠️ Note-এ শেষ step-টাকে "(iii)" লেখা, কিন্তু আসলে use করা হয়েছে equation (i)।

**Class-এর practice question** (note-এ solve করা নেই):

**Q3:** $2x + y - z = 1$, $4x - 6y = -2$, $-2x + 7y + 2z = 9$।
1. $R_2' = R_2 - 2R_1$ আর $R_3' = R_3 + R_1$: $$\left[\begin{array}{ccc|c} 2 & 1 & -1 & 1 \\ 0 & -8 & 2 & -4 \\ 0 & 8 & 1 & 10 \end{array}\right]$$
2. $R_3' = R_3 + R_2$: শেষ row হয়ে যায় $(0, 0, 3, 6)$, তাই $z = 2$।
3. $-8y + 2(2) = -4 \Rightarrow y = 1$। তারপর $2x + 1 - 2 = 1 \Rightarrow x = 1$।

**উত্তর:** $(x, y, z) = (1, 1, 2)$ ✓

**Q2:** $x + y + z = 6$, $2x + y + z = 14$, $x + 2y + 3z = 14$।

**যেভাবে লেখা সেভাবে answer:** $(x, y, z) = (8, -12, 10)$।

⚠️ এই answer-টা অদ্ভুত, তাই question-টা সম্ভবত ভুল copy হয়েছে। দ্বিতীয় equation-এ $7$ বসালে ($14$-এর বদলে, মানে $2x + y + z = 7$), echelon form হয় $$\left[\begin{array}{ccc|c} 1 & 1 & 1 & 6 \\ 0 & -1 & -1 & -5 \\ 0 & 0 & 1 & 3 \end{array}\right]$$ আর answer আসে সুন্দর $(1, 2, 3)$। নিজের copy check করো।

**Q4:** $x + y + z = 9$, $2x - 3y + 4z = 13$, $3x + 2y - z = 3$।

**যেভাবে লেখা সেভাবে answer:** $x = \dfrac{15}{22}$, $y = \dfrac{34}{11}$, $z = \dfrac{115}{22}$ (whole number না)।

⚠️ নিজের copy check করো: সম্ভবত কোনো constant ভুল copy হয়েছে। শেষ equation যদি $3x + 4y + 5z = 40$ হয় (একটা standard textbook version), তাহলে answer $(1, 3, 5)$।

📝 **Practice:** (1) Class example-টা না দেখে আবার করো। (2) Gaussian elimination দিয়ে Q3 solve করো। (3) Gaussian elimination দিয়ে $x + y + z = 6$, $2x - y + z = 3$, $x + 2y - z = 2$ solve করো (answer 1.3-এর সাথে মিলতে হবে: $(1, 2, 3)$)।

## 1.3 Inverse Matrix & X = A⁻¹B

### মূল ধারণা

**Definition:** $A^{-1}$ হলো সেই matrix যার জন্য $AA^{-1} = A^{-1}A = I$। এটা থাকবে শুধু তখনই, যখন $\lvert A \rvert \neq 0$।

**Formula:** $$A^{-1} = \dfrac{1}{\lvert A \rvert}\,\text{adj}(A), \quad \text{adj}(A) = (\text{matrix of cofactors})^{T}$$

**$2\times2$ shortcut:** $$\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \dfrac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$$

### Formula / Method

Class-এ যেভাবে করানো হয়েছে:
1. $\lvert A \rvert$ বের করো। এটা $0$ হলে inverse নেই।
2. ৯টা cofactor $C_{11}, \dots, C_{33}$ সব বের করো। Sign $+\,-\,+$ মনে রাখো।
3. Cofactor matrix লেখো, তারপর **transpose** করে $\text{adj}(A)$ পাও।
4. $A^{-1} = \dfrac{1}{\lvert A \rvert}\,\text{adj}(A)$।
5. System $AX = B$ solve করতে: $X = A^{-1}B$।
6. ✓ Answer-টা equation-এ বসিয়ে check করো।

⚠️ সবচেয়ে common ভুল হলো transpose করতে ভুলে যাওয়া। Cofactor-এর row $\to$ $\text{adj}(A)$-এর column।

### Class-এর উদাহরণ

**Class example 1:** Solve করো $x + y + z = 6$, $2x - y + z = 3$, $x + 2y - z = 2$।

1. $$A = \begin{bmatrix} 1 & 1 & 1 \\ 2 & -1 & 1 \\ 1 & 2 & -1 \end{bmatrix}, \quad B = \begin{bmatrix} 6 \\ 3 \\ 2 \end{bmatrix}$$
2. $$\lvert A \rvert = 1(1 - 2) - 1(-2 - 1) + 1(4 + 1) = -1 + 3 + 5 = 7$$
3. Cofactor: $C_{11} = -1$, $C_{12} = 3$, $C_{13} = 5$, $C_{21} = 3$, $C_{22} = -2$, $C_{23} = -1$, $C_{31} = 2$, $C_{32} = 1$, $C_{33} = -3$।
4. Transpose: $$\text{adj}(A) = \begin{bmatrix} -1 & 3 & 2 \\ 3 & -2 & 1 \\ 5 & -1 & -3 \end{bmatrix}$$
5. $$X = \dfrac{1}{7}\begin{bmatrix} -1\cdot6 + 3\cdot3 + 2\cdot2 \\ 3\cdot6 - 2\cdot3 + 1\cdot2 \\ 5\cdot6 - 1\cdot3 - 3\cdot2 \end{bmatrix} = \dfrac{1}{7}\begin{bmatrix} 7 \\ 14 \\ 21 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ 3 \end{bmatrix}$$

**উত্তর:** $x = 1$, $y = 2$, $z = 3$ ✓ (check: $1 + 2 + 3 = 6$)

⚠️ **Note-এ ভুল:** তৃতীয় row-তে লেখা $31$, কিন্তু $30 - 3 - 6 = 21$। Final answer $z = 3$ তবুও ঠিক আছে।

**Class example 2:** Solve করো $2x_1 + x_2 + x_3 = 5$, $3x_1 + 5x_2 + 2x_3 = 15$, $2x_1 + x_2 + 4x_3 = 8$।

1. $$A = \begin{bmatrix} 2 & 1 & 1 \\ 3 & 5 & 2 \\ 2 & 1 & 4 \end{bmatrix}, \quad B = \begin{bmatrix} 5 \\ 15 \\ 8 \end{bmatrix}$$
2. $$\lvert A \rvert = 2(20 - 2) - 1(12 - 4) + 1(3 - 10) = 36 - 8 - 7 = 21$$
3. Cofactor: $C_{11} = 18$, $C_{12} = -8$, $C_{13} = -7$, $C_{21} = -3$, $C_{22} = 6$, $C_{23} = 0$, $C_{31} = -3$, $C_{32} = -1$, $C_{33} = 7$।
4. Transpose: $$\text{adj}(A) = \begin{bmatrix} 18 & -3 & -3 \\ -8 & 6 & -1 \\ -7 & 0 & 7 \end{bmatrix}, \quad A^{-1} = \dfrac{1}{21}\begin{bmatrix} 18 & -3 & -3 \\ -8 & 6 & -1 \\ -7 & 0 & 7 \end{bmatrix}$$
5. $$X = \dfrac{1}{21}\begin{bmatrix} 90 - 45 - 24 \\ -40 + 90 - 8 \\ -35 + 0 + 56 \end{bmatrix} = \dfrac{1}{21}\begin{bmatrix} 21 \\ 42 \\ 21 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \\ 1 \end{bmatrix}$$

**উত্তর:** $x_1 = 1$, $x_2 = 2$, $x_3 = 1$ ✓

⚠️ **Note-এ ভুল:** এক লাইনে লেখা $\frac{1}{25}$। হওয়া উচিত $\frac{1}{21}$।

📝 **Practice:** (1) Set A Q3। (2) Set A Q5। (3) $\begin{bmatrix} 3 & 2 \\ 7 & 5 \end{bmatrix}$-এর inverse বের করো, $2\times2$ shortcut দিয়ে।

## 1.4 Cramer's Rule

### মূল ধারণা

Note-এ লেখা "cramer করতে হবে", মানে এটা জানতেই হবে। $AX = B$-এ যদি $\lvert A \rvert \neq 0$ হয়, তাহলে প্রতিটা unknown দুটো determinant-এর ratio: $$x = \dfrac{\lvert A_x \rvert}{\lvert A \rvert}, \quad y = \dfrac{\lvert A_y \rvert}{\lvert A \rvert}, \quad z = \dfrac{\lvert A_z \rvert}{\lvert A \rvert}$$
$A_x$ মানে $A$-এর **column 1-এর জায়গায় $B$ বসানো**। $A_y$-তে column 2 বদলাও, আর $A_z$-তে column 3।

### Formula / Method

1. $A$ আর $B$ লেখো। $\lvert A \rvert$ বের করো। যদি $\lvert A \rvert = 0$ হয়, Cramer's rule চলবে না।
2. $A_x$ বানাও: column 1-এ $B$ বসাও। $\lvert A_x \rvert$ বের করো।
3. একইভাবে $A_y$ (column 2) আর $A_z$ (column 3) বানাও। এদের determinant বের করো।
4. প্রতিটাকে $\lvert A \rvert$ দিয়ে ভাগ করো।
5. ✓ Answer equation-এ বসিয়ে **সবসময় check করো**।

### Class-এর উদাহরণ

**Class example:** 1.3-এর example 2-এর একই system: $2x_1 + x_2 + x_3 = 5$, $3x_1 + 5x_2 + 2x_3 = 15$, $2x_1 + x_2 + 4x_3 = 8$।

1. $\lvert A \rvert = 21$ (1.3 থেকে)।
2. $$\lvert A_x \rvert = \begin{vmatrix} 5 & 1 & 1 \\ 15 & 5 & 2 \\ 8 & 1 & 4 \end{vmatrix} = 5(20 - 2) - 1(60 - 16) + 1(15 - 40) = 90 - 44 - 25 = 21$$
3. $$\lvert A_y \rvert = \begin{vmatrix} 2 & 5 & 1 \\ 3 & 15 & 2 \\ 2 & 8 & 4 \end{vmatrix} = 2(60 - 16) - 5(12 - 4) + 1(24 - 30) = 88 - 40 - 6 = 42$$
4. $$\lvert A_z \rvert = \begin{vmatrix} 2 & 1 & 5 \\ 3 & 5 & 15 \\ 2 & 1 & 8 \end{vmatrix} = 2(40 - 15) - 1(24 - 30) + 5(3 - 10) = 50 + 6 - 35 = 21$$
5. $$x_1 = \dfrac{21}{21} = 1, \quad x_2 = \dfrac{42}{21} = 2, \quad x_3 = \dfrac{21}{21} = 1$$

**উত্তর:** $(x_1, x_2, x_3) = (1, 2, 1)$ ✓

✓ Equation 2-এ check: $3(1) + 5(2) + 2(1) = 15$।

📝 **Practice:** (1) Set A Q4। (2) Cramer's rule দিয়ে $x + y + z = 6$, $2x - y + z = 3$, $x + 2y - z = 2$ solve করো (answer 1.3-এর সাথে মিলতে হবে: $(1, 2, 3)$)। (3) Cramer's rule দিয়ে $2x + 3y = 13$, $x - y = -1$ solve করো।

## 1.5 Linear Transformation

### মূল ধারণা

**Definition (class note):** linear transformation হলো একটা special rule বা function, যেটা এক space-এর vector-কে আরেক space-এ নিয়ে যায়। এটা origin-কে fixed রাখে, grid line-গুলো সোজা রাখে, আর দুটো মূল operation ঠিক রাখে: **vector addition আর scalar multiplication**।

**Formal definition:** $T: V \to W$ linear হবে যদি সব vector $u, v$ আর যেকোনো scalar $c$-এর জন্য:
1. $T(u + v) = T(u) + T(v)$ (additivity)
2. $T(cu) = c\,T(u)$ (homogeneity)

এটাই box করা suggestion: "transformation হবে কিনা কোনো function দেয়া থাকলে", তাই "$T$ linear কিনা check করো" ধরনের question আশা করো।

### Formula / Method

কোনো function দেওয়া থাকলে সেটা linear transformation কিনা কীভাবে check করবে:
1. $T(0) = 0$ কি? না হলে $T$ linear **না**। এখানেই শেষ।
2. $u = (x_1, y_1)$ আর $v = (x_2, y_2)$ নিয়ে additivity check করো: $T(u + v)$ আর $T(u) + T(v)$ বের করে মিলিয়ে দেখো।
3. Homogeneity check করো: $T(cu)$ আর $c\,T(u)$ বের করে মিলিয়ে দেখো।
4. কোনো একটা fail করলে, **সংখ্যা দিয়ে একটা counter-example** দাও।

⚠️ Red flag (linear না): constant term ($x + 1$), $x^2$, $xy$, $\lvert x \rvert$, $\sin x$। প্রতিটা output হতে হবে $ax + by$-এর মতো সাধারণ combination।

### Class-এর উদাহরণ

Class note-এ শুধু definition আছে। এগুলো তার সাথে মিলিয়ে suggestion-style question (Set A Q6)।

**Example 1:** $T(x, y) = (x + y,\ 2x - y)$ কি linear?

1. $T(0, 0) = (0, 0)$ ✓
2. ধরো $u = (x_1, y_1)$, $v = (x_2, y_2)$। $$T(u + v) = \big((x_1 + x_2) + (y_1 + y_2),\ 2(x_1 + x_2) - (y_1 + y_2)\big)$$ $$= (x_1 + y_1,\ 2x_1 - y_1) + (x_2 + y_2,\ 2x_2 - y_2) = T(u) + T(v)$$ ✓
3. $$T(cu) = (cx_1 + cy_1,\ 2cx_1 - cy_1) = c\,(x_1 + y_1,\ 2x_1 - y_1) = c\,T(u)$$ ✓

**উত্তর:** হ্যাঁ, $T$ একটা linear transformation।

**Example 2:** $T(x, y) = (x + 1,\ y)$ কি linear?

1. $T(0, 0) = (1, 0) \neq (0, 0)$।

**উত্তর:** না। এটা origin-কে fixed রাখে না। (Additivity-র counter-example: $T(1,0) + T(1,0) = (4, 0)$, কিন্তু $T(2, 0) = (3, 0)$।)

📝 **Practice:** (1) Set A Q6। (2) Set D Q1(b)। (3) $T(x, y, z) = (x - z,\ 3y)$ কি linear? $T(x, y) = (\lvert x \rvert,\ y)$ কি linear?

## 1.6 Eigenvalues & Eigenvectors

### মূল ধারণা

⭐⭐ এটাই হতে পারে **big $\lambda$ question**। প্রতিটা step শেখো।

**Eigenvalue (class note):** eigenvalue হলো একটা matrix বা linear transformation-এর সাথে যুক্ত scalar value। Transformation-এ একটা eigenvector কতটা stretch বা compress হয়, সেটা এরা দেখায়। Eigenvector-এর direction একই থাকে, শুধু eigenvalue negative হলে direction উল্টে যায়।

**Eigenvector (class note):** eigenvector হলো non-zero vector, যাকে matrix দিয়ে গুণ করলে শুধু magnitude বদলায়, direction না।

**Equation:** $$Av = \lambda v$$ যেখানে $A$ = square matrix, $v$ = eigenvector ($v \neq 0$), $\lambda$ = eigenvalue।

Method কেন কাজ করে: $Av = \lambda v \Rightarrow (A - \lambda I)v = 0$। Non-zero $v$ থাকবে শুধু তখনই, যখন $\det(A - \lambda I) = 0$।

### Formula / Method

1. $A - \lambda I$ লেখো। $\lambda$ শুধু **diagonal থেকে** বিয়োগ করো।
2. **Characteristic equation:** $\det(A - \lambda I) = 0$। এটা solve করে $\lambda$ বের করো।
3. প্রতিটা $\lambda$-এর জন্য $(A - \lambda I)v = 0$ solve করে $v$ বের করো।
4. **Eigenvector কখনো zero vector হতে পারে না।** একটা variable সবসময় free থাকে: সেটাকে $1$ বা সুবিধামতো অন্য সংখ্যা ধরো।
5. ✓ $Av = \lambda v$ হচ্ছে কিনা check করো।

**কাজের check:**
- Eigenvalue-গুলোর যোগফল $=$ trace (diagonal-এর যোগফল)।
- Eigenvalue-গুলোর গুণফল $= \lvert A \rvert$।

💡 $3\times3$-এর ক্ষেত্রে zero-ওয়ালা row বা column ধরে $\det(A - \lambda I)$ expand করো, তাহলে $(6 - \lambda)$-এর মতো factor সাথে সাথে বেরিয়ে আসবে।

### Class-এর উদাহরণ

**Class example 1 ($2\times2$):** $A = \begin{bmatrix} 1 & 2 \\ 5 & 4 \end{bmatrix}$-এর eigenvalue আর eigenvector বের করো।

1. $$\det(A - \lambda I) = \begin{vmatrix} 1 - \lambda & 2 \\ 5 & 4 - \lambda \end{vmatrix} = (1 - \lambda)(4 - \lambda) - 10$$
2. $$= \lambda^2 - 5\lambda - 6 = (\lambda - 6)(\lambda + 1) = 0 \Rightarrow \lambda = 6, -1$$
3. **$\lambda = 6$:** $$\begin{bmatrix} -5 & 2 \\ 5 & -2 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = 0 \Rightarrow -5x + 2y = 0 \Rightarrow v = \begin{bmatrix} 2 \\ 5 \end{bmatrix}$$
4. **$\lambda = -1$:** $$\begin{bmatrix} 2 & 2 \\ 5 & 5 \end{bmatrix}\begin{bmatrix} x \\ y \end{bmatrix} = 0 \Rightarrow x + y = 0 \Rightarrow v = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$$
5. ✓ Check: $A\begin{bmatrix} 2 \\ 5 \end{bmatrix} = \begin{bmatrix} 12 \\ 30 \end{bmatrix} = 6\begin{bmatrix} 2 \\ 5 \end{bmatrix}$ আর $A\begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} -1 \\ 1 \end{bmatrix} = -1\begin{bmatrix} 1 \\ -1 \end{bmatrix}$। Trace: $6 + (-1) = 5 = 1 + 4$। গুণফল: $6 \cdot (-1) = -6 = \lvert A \rvert$।

**উত্তর:** $\lambda = 6$, $v = (2, 5)$; $\lambda = -1$, $v = (1, -1)$।

**Class example 2 ($3\times3$, big question):** eigenvalue আর eigenvector বের করো $$A = \begin{bmatrix} 5 & 2 & 0 \\ 2 & 5 & 0 \\ -3 & 4 & 6 \end{bmatrix}$$

1. $$A - \lambda I = \begin{bmatrix} 5 - \lambda & 2 & 0 \\ 2 & 5 - \lambda & 0 \\ -3 & 4 & 6 - \lambda \end{bmatrix}$$
2. Column 3 ধরে expand করো (দুটো zero): $$\det(A - \lambda I) = (6 - \lambda)\big[(5 - \lambda)^2 - 4\big] = (6 - \lambda)(\lambda^2 - 10\lambda + 21)$$
3. $$= (6 - \lambda)(\lambda - 7)(\lambda - 3) = 0 \Rightarrow \lambda = 6, 7, 3$$
4. **$\lambda = 6$:** $$A - 6I = \begin{bmatrix} -1 & 2 & 0 \\ 2 & -1 & 0 \\ -3 & 4 & 0 \end{bmatrix}$$ Row 1 আর 2: $-x + 2y = 0$ আর $2x - y = 0$, তাই $x = 0$, $y = 0$। Column 3 পুরোটাই zero, তাই **$z$ free**। $z = 1$ ধরো: $$v_1 = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}$$
5. **$\lambda = 7$:** $$A - 7I = \begin{bmatrix} -2 & 2 & 0 \\ 2 & -2 & 0 \\ -3 & 4 & -1 \end{bmatrix}$$ Row 1: $x = y$। Row 3: $-3x + 4y - z = 0 \Rightarrow -3x + 4x - z = 0 \Rightarrow z = x$। $x = 1$ ধরো: $$v_2 = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$$
6. **$\lambda = 3$:** $$A - 3I = \begin{bmatrix} 2 & 2 & 0 \\ 2 & 2 & 0 \\ -3 & 4 & 3 \end{bmatrix}$$ Row 1: $y = -x$। Row 3: $-3x + 4(-x) + 3z = 0 \Rightarrow -7x + 3z = 0 \Rightarrow z = \dfrac{7x}{3}$। $x = 3$ ধরো: $$v_3 = \begin{bmatrix} 3 \\ -3 \\ 7 \end{bmatrix}$$
7. ✓ Check: $A\begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 7 \\ 7 \\ 7 \end{bmatrix}$ আর $A\begin{bmatrix} 3 \\ -3 \\ 7 \end{bmatrix} = \begin{bmatrix} 9 \\ -9 \\ 21 \end{bmatrix} = 3\begin{bmatrix} 3 \\ -3 \\ 7 \end{bmatrix}$। Trace: $6 + 7 + 3 = 16 = 5 + 5 + 6$। গুণফল: $6 \cdot 7 \cdot 3 = 126 = \lvert A \rvert$।

**উত্তর:** $\lambda = 6, 7, 3$, যথাক্রমে $v = (0, 0, 1)$, $(1, 1, 1)$, $(3, -3, 7)$।

⚠️ **Note-এ ভুল:**
- $\lambda = 6$ আর $\lambda = 3$-এর জন্য note-এ এসেছে $v = (0, 0, 0)$। Eigenvector-এর জন্য এটা অসম্ভব। Note-এ ভুলে যাওয়া হয়েছে যে $z$ free।
- Note-এ লেখা $5 - \lambda$, কিন্তু হওয়া উচিত **$6 - \lambda$**; এটা $A - \lambda I$-এর নিচের ডান কোণে।

**Class HW:** eigenvalue আর eigenvector বের করো $$A = \begin{bmatrix} 2 & 2 & 2 \\ 2 & 2 & 2 \\ 2 & 2 & 2 \end{bmatrix}$$

1. সব row একই, তাই rank $1$। দুটো eigenvalue $0$। Trace $6$, তাই তৃতীয়টা $6$। (পুরো equation: $\det(A - \lambda I) = -\lambda^2(\lambda - 6) = 0$।) তাই $\lambda = 6, 0, 0$।
2. **$\lambda = 6$:** $$A - 6I = \begin{bmatrix} -4 & 2 & 2 \\ 2 & -4 & 2 \\ 2 & 2 & -4 \end{bmatrix} \Rightarrow x = y = z \Rightarrow v = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}$$
3. **$\lambda = 0$:** $Av = 0 \Rightarrow 2x + 2y + 2z = 0 \Rightarrow x + y + z = 0$। দুটো variable free, যেমন $$v = \begin{bmatrix} 1 \\ -1 \\ 0 \end{bmatrix} \text{ and } \begin{bmatrix} 1 \\ 0 \\ -1 \end{bmatrix}$$
4. ✓ Check: $A(1, 1, 1) = (6, 6, 6)$। Eigenvalue-গুলোর গুণফল $6 \cdot 0 \cdot 0 = 0 = \lvert A \rvert$।

**উত্তর:** $\lambda = 6$, $v = (1, 1, 1)$; $\lambda = 0$ (দুবার), $v = (1, -1, 0)$ আর $(1, 0, -1)$।

**অসম্পূর্ণ class example:** $A = \begin{bmatrix} 2 & 4 & 1 \\ 3 & 6 & 3 \\ 4 & -2 & 2 \end{bmatrix}$। Characteristic equation হলো $$\lambda^3 - 10\lambda^2 + 18\lambda - 30 = 0$$ এর কোনো whole-number root নেই (একটা real root প্রায় $8.26$)। ⚠️ এই matrix-টা স্যারের সাথে check করে নাও; exam-এর question-এ whole-number answer-ই দেওয়ার কথা।

📝 **Practice:** (1) Set A Q8 (উপরের big question, মনে থেকে করো)। (2) Set D Q1(a)। (3) $\begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$-এর eigenvalue আর eigenvector বের করো, আর trace ও determinant দিয়ে check করো।
