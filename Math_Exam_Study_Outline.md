# Math Exam: Study Outline (teacher's suggestion + all class notes in this folder)

> Made from the teacher's suggestion (a friend's note) **and** all 30 note images in this folder. Topics are grouped and put in learning order: study each part from top to bottom, because each step needs the one before it.

---

## 0. Where everything comes from

### 0.1 The teacher's suggestion (decoded)

| Original note | Meaning | Goes to |
|---|---|---|
| Linear (১টা) | **1 question** from Linear Algebra | Part A |
| Inverse Matrix | Finding the inverse of a matrix | Part A, Step A2 |
| Definition → linear transformation (box: "transformation হবে কিনা কোনো function দেয়া থাকলে") | Definition of LT, and **checking whether a given function is a linear transformation** | Part A, Step A3 |
| CT-র question | Questions from the **Class Test** may come again. Revise your CT paper | All parts |
| complex (২টা) → residue, integration, harmonic, conjugate | **2 questions** from Complex Analysis | Part B |
| singularity | Types of singularity | Part B, Step B7 |
| binomial theory, dice | Binomial theorem, binomial distribution, dice probability | Part C |
| cussian (Gaussian), distribution | Normal / Gaussian distribution | Part C |
| stat থেকে ৩টা থাকবে, lemda, big question | **3 questions** from Statistics, and a **big question on λ (lambda)** | Part C (Poisson λ) **or** Part A6 (eigenvalue λ) |

> **About "lemda":** your Linear Algebra notes (`new/` folder) spend a lot of time on **eigenvalues λ**, so the big λ question may be eigenvalues rather than Poisson. **Prepare both:** A6 (eigenvalues) and C4b (Poisson).

**Expected exam pattern: Linear Algebra 1 + Complex 2 + Statistics 3 + CT questions.**

### 0.2 What the class notes in this folder cover

All 30 images are **Complex Analysis only**: two copies of the same course (`2.jpeg`–`21.jpeg` and the `WhatsApp Image …` files). `WhatsApp Image 2026-11-07…` is the same page as `4.jpeg`.

| Class-note topic | Images | Goes to |
|---|---|---|
| Cauchy–Riemann equations: definition and derivation | 2, 6 | B3 |
| C-R problems 1–6, 10 (verify / "nowhere analytic" / polar form) | 3, 4, 5, 7, 8, WA 10.10.35–36, WA 12.00.14 | B3 |
| Finding the analytic function f(z): problems 2, 7, 8, 9 | 4, 9, 10, WA 10.10.32–34, WA 12.00.14 | B4 |
| Holomorphic function: definition | 10, WA 12.00.14 | B2 |
| Taylor series for a complex function | WA 12.00.27 | B5 |
| Zeros of a complex function | 13, WA 12.00.20 | B6 |
| Singularities (removable, poles, essential) and examples | 10, 11, 14, WA 12.00.17, WA 12.00.23 | B7 |
| Residue: definition, formulas, residue theorem | 15, 16 | B8, B9 |
| Residue problems 1–4 (contour integrals) | 17, 18, 19, 20, 21 | B9 |

### 0.3 Linear Algebra notes (`new/` folder, 17 pages)

| Class-note topic | Images (`new/photo_N…`) | Goes to |
|---|---|---|
| System of linear equations, augmented matrix, AX = B | 5 | A2 |
| 3×3 and 4×4 determinants (4×4 HW = 1586) | 11, 7, 16 | A1 |
| Inverse matrix by adjoint (cofactors), X = A⁻¹B | 6, 4, 13, 9 | A3 |
| Cramer's rule (note says "cramer করতে হবে", so you must know it) | 8, 2, 13 | A4 |
| Linear transformation: definition | 3 | A5 |
| Eigenvalues and eigenvectors: definitions, 2×2 and 3×3 examples, HW | 3, 17, 1, 14, 10, 12, 15 | A6 |

> ⚠️ **There are still no class notes for Statistics.** Part C comes from the teacher's suggestion and standard textbook content.

> ⚠️ **Mistakes in the notes are corrected below:** eigenvectors (A6), Problem 8 (B4) and Residue Problem 4 (B9).

**Priority by marks:** Statistics (3) > Complex (2) > Linear (1). Complex and Linear both have full class notes, so their class problems are very likely to appear. Statistics has no notes yet.

---

# PART A: Linear Algebra (1 question), from your class notes in `new/`

### Step A1. Determinants (3×3 and 4×4) ⭐ *(class notes)*
- **2×2:** |a b; c d| = ad − bc
- **3×3 (expand along row 1):** |A| = a₁₁(a₂₂a₃₃ − a₂₃a₃₂) − a₁₂(a₂₁a₃₃ − a₂₃a₃₁) + a₁₃(a₂₁a₃₂ − a₂₂a₃₁)
- **Sign pattern:** + − + / − + − / + − +. The cofactor is C_ij = (−1)^(i+j) × minor M_ij.
- **4×4:** expand along the row or column with the **most zeros**. Each term becomes a 3×3 determinant. Then "combine the result", as the note says.

**Class example (HW):** D = |2 1 4 9; 3 5 −2 0; 9 2 8 5; 5 8 2 0|
Expand along column 4, which holds 9, 0, 5, 0:
- D = −9·|3 5 −2; 9 2 8; 5 8 2| − 5·|2 1 4; 3 5 −2; 5 8 2|
- The first minor is 3(4−64) − 5(18−40) − 2(72−10) = −180 + 110 − 124 = −194
- The second minor is 2(10+16) − 1(6+10) + 4(24−25) = 52 − 16 − 4 = 32
- D = −9(−194) − 5(32) = 1746 − 160 = **1586** ✓ (checked)

*(One copy of the note shows the top-right entry as 3. With 3, the answer would be 422. The HW page shows 9, so 1586 is right.)*

### Step A2. System of linear equations, augmented matrix, AX = B *(class note)*
- **System:** 2x + y + 4z = 9, 3x + 5y − 2z = 3, 9x + 2y + 8z = 15
- **Augmented matrix:** write the coefficients and constants together, [A | B] = [2 1 4 | 9; 3 5 −2 | 3; 9 2 8 | 15]
- **Matrix form:** AX = B, with A = coefficient matrix, X = [x; y; z], B = [9; 3; 15]
- The class also did a 4-variable example: 2x + 9y + 5z + 3w = 8, x + 2y + 3z + 9w = 2, 9x + 4z = 0, 5y + 2w = 5. Its augmented matrix is [2 9 5 3 | 8; 1 2 3 9 | 2; 9 0 4 0 | 0; 0 5 0 2 | 5]. *(The note writes −5 in the last row. From the equation, it should be +5.)*
- For the 3×3 system above: |A| = −110, and the solution is x = −3/5, y = 9/5, z = 21/10. *(These are not whole numbers, so check the constants in your copy.)*

### Step A3. Inverse matrix, and solving with X = A⁻¹B ⭐ *(class notes)*
**Definition:** A⁻¹ satisfies AA⁻¹ = A⁻¹A = I. It exists only if |A| ≠ 0.
**Formula:** **A⁻¹ = (1/|A|) · adj(A)**, where adj(A) = (matrix of cofactors)ᵀ

**Method (the class's way):**
1. Find |A|.
2. Find all 9 cofactors a₁₁ … a₃₃. Remember the signs + − +.
3. Write the cofactor matrix and **transpose** it to get adj(A).
4. A⁻¹ = adj(A)/|A|.
5. To solve a system: X = A⁻¹B.

**Class example 1:** x + y + z = 6, 2x − y + z = 3, x + 2y − z = 2
- |A| = 1(1−2) − 1(−2−1) + 1(4+1) = **7**
- adj(A) = [−1 3 2; 3 −2 1; 5 −1 −3]
- X = (1/7)[−1·6 + 3·3 + 2·2; 3·6 − 2·3 + 1·2; 5·6 − 1·3 − 3·2] = (1/7)[7; 14; 21] = **[1; 2; 3]**
- *(The note writes 31 in the third row, but 30 − 3 − 6 = 21. The final answer, 3, is still right.)*

**Class example 2:** 2x₁ + x₂ + x₃ = 5, 3x₁ + 5x₂ + 2x₃ = 15, 2x₁ + x₂ + 4x₃ = 8
- |A| = 2(20−2) − 1(12−4) + 1(3−10) = **21**
- adj(A) = [18 −3 −3; −8 6 −1; −7 0 7]
- X = (1/21)[21; 42; 21] = **[1; 2; 1]**
- *(The note writes 1/25 in one line. It should be 1/21.)*

**2×2 shortcut:** for [a b; c d], the inverse is (1/(ad−bc))·[d −b; −c a]

### Step A4. Cramer's rule ⭐ *(class note: "cramer করতে হবে")*
For AX = B with |A| ≠ 0: **x = |Aₓ|/|A|, y = |A_y|/|A|, z = |A_z|/|A|**, where Aₓ is A with **column 1 replaced by B** (column 2 for A_y, column 3 for A_z).

**Class example:** the same system as example 2 (2x₁ + x₂ + x₃ = 5, …)
- |A| = 21
- |Aₓ| = |5 1 1; 15 5 2; 8 1 4| = 5(20−2) − 1(60−16) + 1(15−40) = 21
- |A_y| = |2 5 1; 3 15 2; 2 8 4| = 42
- |A_z| = |2 1 5; 3 5 15; 2 1 8| = 21
- x₁ = 21/21 = 1, x₂ = 42/21 = 2, x₃ = 21/21 = 1, so **(1, 2, 1)** ✓
- **Always check** by putting the answer back into the equations.

### Step A5. Linear transformation ⭐ *(class note + boxed suggestion)*
**Definition (class note):** a linear transformation is a special rule, or function, that maps vectors from one space to another. It keeps the origin fixed, keeps grid lines straight, and preserves two core operations: **vector addition and scalar multiplication**.
**Formal:** T is linear if (1) T(u + v) = T(u) + T(v) and (2) T(cu) = cT(u).

**How to check whether a given function is a linear transformation:**
1. Is T(0) = 0? If not, T is NOT linear.
2. Check additivity with u = (x₁,y₁) and v = (x₂,y₂).
3. Check homogeneity, T(cu) = cT(u).
4. If either fails, give a counter-example. Red flags: a constant term, x², xy, |x|, sin x.

### Step A6. Eigenvalues and eigenvectors ⭐⭐ (λ, a possible "big question") *(class notes)*
**Eigenvalue (class note):** eigenvalues are scalar values linked to a matrix or linear transformation. They show how much an eigenvector is stretched or compressed by the transformation. The eigenvector's direction stays the same, unless the eigenvalue is negative, in which case the direction is simply reversed.
**Eigenvector (class note):** eigenvectors are non-zero vectors that, when multiplied by a matrix, change only in magnitude, not direction.
**Equation:** **Av = λv**, where A = square matrix, v = eigenvector (≠ 0), λ = eigenvalue.

**Method:**
1. Write A − λI. Subtract λ from the **diagonal only**.
2. **Characteristic equation:** det(A − λI) = 0. Solve it for λ.
3. For each λ, solve (A − λI)v = 0 to get v. **The eigenvector can never be the zero vector.** One variable is always free: set it to 1 or another convenient number.
4. Check that Av = λv.

**Class example 1 (2×2):** A = [1 2; 5 4]
- det(A − λI) = (1−λ)(4−λ) − 10 = λ² − 5λ − 6 = (λ − 6)(λ + 1) = 0, so **λ = 6, −1**
- λ = 6: [−5 2; 5 −2]v = 0 gives −5x + 2y = 0, so **v = (2, 5)**
- λ = −1: [2 2; 5 5]v = 0 gives x + y = 0, so **v = (1, −1)**

**Class example 2 (3×3):** A = [5 2 0; 2 5 0; −3 4 6]. Find the eigenvalues and eigenvectors.
- det(A − λI) = (6 − λ)[(5−λ)² − 4] = (6 − λ)(λ² − 10λ + 21) = (6 − λ)(λ − 7)(λ − 3), so **λ = 6, 7, 3**
- **λ = 6:** A − 6I = [−1 2 0; 2 −1 0; −3 4 0]. This gives x = 0 and y = 0, with **z free**, so **v = (0, 0, 1)**
- **λ = 7:** A − 7I = [−2 2 0; 2 −2 0; −3 4 −1]. This gives x = y and −3x + 4y − z = 0, so z = x and **v = (1, 1, 1)**
- **λ = 3:** A − 3I = [2 2 0; 2 2 0; −3 4 3]. This gives y = −x and −3x − 4x + 3z = 0, so z = 7x/3 and **v = (3, −3, 7)**
- ⚠️ **Mistakes in the note:** for λ = 6 and λ = 3, the note concludes v = (0, 0, 0). That is impossible for an eigenvector; the note forgot that z is free. It also writes 5 − λ instead of **6 − λ** in the bottom-right corner. Check: A(1,1,1) = (7,7,7) ✓ and A(3,−3,7) = (9,−9,21) = 3·(3,−3,7) ✓.

**HW:** A = [2 2 2; 2 2 2; 2 2 2]. Find the eigenvalues and eigenvectors.
- The rank is 1 and the trace is 6, so **λ = 6, 0, 0**
- λ = 6: **v = (1, 1, 1)**
- λ = 0: x + y + z = 0, so for example v = (1, −1, 0) and (1, 0, −1)

**Unfinished class example:** A = [2 4 1; 3 6 3; 4 −2 2]. The characteristic equation is λ³ − 10λ² + 18λ − 30 = 0, which has no whole-number roots. Check this matrix with your teacher; an exam question would give whole-number answers.

**Useful checks:** the sum of the eigenvalues = the trace (sum of the diagonal), and the product of the eigenvalues = |A|. Example 2: 6 + 7 + 3 = 16 = 5 + 5 + 6 ✓, and 6·7·3 = 126 = |A| ✓.

### Mock questions: Part A
1. Evaluate |2 1 4 9; 3 5 −2 0; 9 2 8 5; 5 8 2 0|. *Answer:* 1586.
2. Write the augmented matrix and matrix form AX = B for 2x + y + 4z = 9, 3x + 5y − 2z = 3, 9x + 2y + 8z = 15.
3. Solve x + y + z = 6, 2x − y + z = 3, x + 2y − z = 2 by the inverse-matrix method. *Answer:* (1, 2, 3).
4. Solve 2x₁ + x₂ + x₃ = 5, 3x₁ + 5x₂ + 2x₃ = 15, 2x₁ + x₂ + 4x₃ = 8 by **Cramer's rule**. *Answer:* (1, 2, 1).
5. Find the inverse of [2 1 1; 3 5 2; 2 1 4]. *Answer:* (1/21)[18 −3 −3; −8 6 −1; −7 0 7].
6. Define a linear transformation. Is T(x, y) = (x + y, 2x − y) linear? *Answer:* Yes. Is T(x, y) = (x + 1, y) linear? *Answer:* No.
7. Define eigenvalue and eigenvector. Find them for A = [1 2; 5 4]. *Answer:* λ = 6, v = (2,5); λ = −1, v = (1,−1).
8. **(Big question)** Find the eigenvalues and eigenvectors of A = [5 2 0; 2 5 0; −3 4 6]. *Answer:* λ = 6, 7, 3 with v = (0,0,1), (1,1,1), (3,−3,7).
9. Find the eigenvalues and eigenvectors of [2 2 2; 2 2 2; 2 2 2]. *Answer:* λ = 6, 0, 0.

---

# PART B: Complex Analysis (2 questions), the main part of your class notes

### Step B1. Complex number basics (prerequisite)
- z = x + iy, conjugate z̄ = x − iy, i² = −1
- **Polar form:** z = r(cosθ + i sinθ) = re^(iθ), with x = r cosθ, y = r sinθ, r² = x² + y²
- f(z) = u(x,y) + i·v(x,y), where u is the **real part** and v is the **imaginary part**
- Useful: cos2θ = (x² − y²)/r², sin2θ = 2xy/r²

### Step B2. Analytic / Holomorphic function *(class note)*
**Definition:** Holomorphic functions, also known as **analytic functions**, are functions that are differentiable at every point of an open subset of the complex plane. A function f(z) is holomorphic in a region if it has a complex derivative f′(z) at every point in that region.

### Step B3. Cauchy–Riemann equations ⭐ *(class note)*
**Definition:** if f(z) = u(x,y) + iv(x,y), where u and v are real-valued functions of the real variables x and y, the Cauchy–Riemann equations are:

  **∂u/∂x = ∂v/∂y**  and  **∂u/∂y = −∂v/∂x**

These relate the partial derivatives of u and v. **If these conditions hold and the partial derivatives are continuous, f(z) is complex-differentiable (analytic) at that point.**

**Derivation (class note, learn the outline):**
1. f′(z₀) = lim (Δz→0) [f(z₀+Δz) − f(z₀)]/Δz. The limit must be the **same from every direction**.
2. Along the real axis (Δz = Δx): f′(z₀) = ∂u/∂x + i ∂v/∂x … (i)
3. Along the imaginary axis (Δz = iΔy): f′(z₀) = −i ∂u/∂y + ∂v/∂y … (ii)
4. For differentiability, (i) = (ii). Equating the real and imaginary parts gives u_x = v_y and u_y = −v_x.

**Polar form of C-R:**  ∂u/∂r = (1/r)·∂v/∂θ  and  ∂v/∂r = −(1/r)·∂u/∂θ

**Method: verify C-R / test analyticity**
1. Write f in terms of x and y, then separate u and v.
2. Find u_x, u_y, v_x and v_y.
3. Check both equations. If they hold everywhere, f is analytic. If they hold only at a point or along a line, f is **nowhere analytic**, because analytic needs a whole region. If they can never hold, f is nowhere analytic.

**Class problems (B3):**
- **Problem 1:** f(z) = x² − y² + i2xy. Verify the C-R equations.
  *Answer:* u_x = 2x = v_y and u_y = −2y = −v_x. C-R is satisfied (f = z²).
- **Problem 3:** Prove that f(z) = x² + y² is nowhere analytic.
  *Answer:* u = x² + y², v = 0. Then u_x = v_y gives 2x = 0, and u_y = −v_x gives 2y = 0. C-R holds only at (0,0), not in any region, so f is nowhere analytic.
- **Problem 4:** Determine where f(z) = z² + z̄ is analytic.
  *Answer:* u = x² − y² + x, v = 2xy − y. Then u_x = 2x + 1 and v_y = 2x − 1, so u_x = v_y would need 1 = −1, which is impossible. **Nowhere analytic.**
- **Problem 5:** Verify the C-R equations in polar form for f(z) = r²(cos2θ + i sin2θ).
  *Answer:* in x, y form this is (x² − y²) + i(2xy) = z². Then u_x = 2x = v_y and u_y = −2y = −v_x. C-R is satisfied and f is analytic everywhere.
  (Polar check: u_r = 2r cos2θ = (1/r)v_θ ✓)
- **Problem 6 (HW):** f(z) = r²(sin2θ + i cos2θ). *(The note may say cos4θ; check your copy.)*
  *Answer:* u_r = 2r sin2θ, but (1/r)v_θ = −2r sin2θ. These are equal only where sin2θ = 0, so C-R is not satisfied in any region and f is **not analytic**. Here f = i·z̄².
- **Problem 10:** Does f(z) = (x²−y²)/(x²+y²) + i·2xy/(x²+y²) satisfy C-R for z ≠ 0?
  *Answer:* in polar form u = cos2θ and v = sin2θ, so u_r = 0 but (1/r)v_θ = 2cos2θ/r. Also v_r = 0 but −(1/r)u_θ = 2sin2θ/r. Both would need cos2θ = sin2θ = 0, which is impossible. **C-R is NOT satisfied** for z ≠ 0, so f (= z/z̄) is not analytic.

### Step B4. Finding the analytic function f(z) + harmonic functions and conjugates ⭐ *(class notes + teacher's "harmonic, conjugate")*
**Harmonic function:** u is harmonic if u_xx + u_yy = 0 (Laplace's equation). If f = u + iv is analytic, both u and v are harmonic.
**Harmonic conjugate:** v is a harmonic conjugate of u if u + iv is analytic.

**Method A (integrate, as in the class notes):**
1. Check that u is harmonic. If it is not, **no analytic f exists**.
2. Find u_x and u_y.
3. By C-R, v_y = u_x. Integrate with respect to y: v = ∫u_x dy + c(x).
4. Differentiate v with respect to x and set v_x = −u_y. This gives c′(x), so you get c(x).
5. Write f = u + iv and turn it into z: group terms into (x + iy)ⁿ.

**Method B (Milne–Thomson, fastest):** f′(z) = u_x − i·u_y = u_x + i·v_x. Put **x = z, y = 0**, then integrate with respect to z.

**Class problems (B4):**
- **Problem 2 (HW):** u_x = 2x and v_x = 2y are the partial derivatives of an analytic function. Find the function.
  *Answer (class solution):* v_y = u_x = 2x gives v = 2xy. u_y = −v_x = −2y and u_x = 2x give u = x² − y². So f(z) = x² − y² + i2xy = (x+iy)² = **z²**.
- **Problem 7 (HW):** Find the analytic function f(z) = u + iv such that u = x³ − 3xy².
  *Answer:* u_xx + u_yy = 6x − 6x = 0, so u is harmonic. v_y = u_x = 3x² − 3y² gives v = 3x²y − y³ + c(x). Then v_x = 6xy + c′(x) = −u_y = 6xy, so c = const. **v = 3x²y − y³, f(z) = z³.**
- **Problem 8:** u = x³ − 3x²y + 3xy² + y³ (as written in the note).
  ⚠️ **Mistake in the note:** this u is **not harmonic** (u_xx + u_yy = (6x − 6y) + (6x + 6y) = 12x ≠ 0), so no analytic function exists, and the integration in the note fails. The intended question is almost certainly **u = x³ − 3x²y − 3xy² + y³**:
  u_x = 3x² − 6xy − 3y², u_y = −3x² − 6xy + 3y² (harmonic ✓).
  v = ∫u_x dy = 3x²y − 3xy² − y³ + c(x). Then v_x = 6xy − 3y² + c′(x) = −u_y = 3x² + 6xy − 3y², so c′(x) = 3x² and c = x³.
  **v = x³ + 3x²y − 3xy² − y³, so f(z) = (1 + i)z³ + C.** Ask your teacher which version is right.
- **Problem 9 (marked "must question" in the note) ⭐⭐:** Given ∂u/∂x = 2x − y and ∂v/∂x = x + 2y, find the analytic function f(z) = u + iv.
  *Answer:* f′(z) = u_x + i·v_x = (2x − y) + i(x + 2y). Put x = z, y = 0 to get f′(z) = 2z + iz = (2 + i)z.
  **f(z) = (2 + i)z²/2 + C = (1 + i/2)z² + C**
  Check: u = x² − y² − xy, so u_x = 2x − y ✓. v = 2xy + (x² − y²)/2, so v_x = 2y + x ✓.
- **Extra (harmonic conjugate):** u = eˣ cos y, so v = eˣ sin y and f = eᶻ.

### Step B5. Taylor series for a complex function *(class note)*
**Theorem:** suppose f is analytic throughout a disk |z − z₀| < R. Then
  f(z) = Σ (n=0 to ∞) aₙ(z − z₀)ⁿ,  where aₙ = f⁽ⁿ⁾(z₀)/n!, n = 0, 1, 2, …
The series converges to f(z) inside the open disk.
**Radius of convergence:** R = lim |aₙ/aₙ₊₁|. The cases are R = 0, R a finite positive number, or R = ∞.

**Series to memorise:** sin z = z − z³/3! + z⁵/5! − …; cos z = 1 − z²/2! + z⁴/4! − …; eᶻ = 1 + z + z²/2! + …
**Laurent series** (needed for singularities and residues): like a Taylor series but with negative powers too, Σ aₙ(z − z₀)ⁿ for n from −∞ to ∞.

### Step B6. Zeros of a complex function *(class note)*
**Definition:** a zero of an analytic function f(z) is any value z = z₀ in the domain of f where f(z₀) = 0.
**Order of a zero:** f has a zero of **order k** at z = a if f(a) = f′(a) = … = f⁽ᵏ⁻¹⁾(a) = 0 but f⁽ᵏ⁾(a) ≠ 0. A zero of order 1 is a **simple zero**.

**Class example:** f(z) = z sin(z²) = z³ − z⁷/3! + z¹¹/5! − … has a **zero of order 3** at z = 0.
f′(z) = 2z²cos(z²) + sin(z²) gives 0 at z = 0. f″(z) = 6z cos(z²) − 4z³ sin(z²) gives 0. f‴(0) = 6 ≠ 0, so the order is 3.
(Shortcut: the lowest power in the series is z³, so the order is 3.)

### Step B7. Singularities ⭐ *(class note + teacher's "singularity")*
**Definition:** singularities are points where a function f(z) stops being holomorphic (analytic). There are three types:

1. **Removable singularity:** f(z) can be redefined at the point to make it holomorphic.
   *Example:* sin z / z at z = 0. Here sin z / z = 1 − z²/3! + z⁴/5! − …, which tends to 1 as z → 0. So z = 0 is a **removable** singularity.
2. **Pole:** a point where the function goes to infinity.
   - **Simple pole:** if lim (z→c) (z − c)f(z) is finite and non-zero, then z = c is a simple pole.
   - **Pole of order n:** if lim (z→c) (z − c)ⁿ f(z) is finite and non-zero for some integer n ≥ 1, then z = c is a pole of order n.
   *Example:* f(z) = 1/(z − 5)³. Then lim (z→5) (z − 5)³ · 1/(z−5)³ = 1 ≠ 0, so there is a **pole of order 3 at z = 5**.
3. **Essential (isolated) singularity:** the behaviour of the function is chaotic. The Laurent series has **infinitely many** negative powers.
   *Examples:* e^(1/z) at z = 0; sin(1/(z−a)) = 1/(z−a) − 1/(3!(z−a)³) + 1/(5!(z−a)⁵) − … has an **essential singularity at z = a**.

**How to classify:** expand around the point. No negative powers means removable. Finitely many, with the highest being 1/(z−c)ⁿ, means a pole of order n. Infinitely many means essential.

### Step B8. Residues ⭐ *(class note)*
**Definition:** a residue is a complex number proportional to the contour integral of a meromorphic function around an isolated singularity. When a function has a singularity, we evaluate the integral around that point using its Laurent series: **the coefficient of the 1/(z − z₀) term is called the residue.**

**Formulas:**
- **Simple pole:** Res(f, z₀) = lim (z→z₀) (z − z₀) f(z)
- **Simple pole, alternate (p/q rule):** if f = p(z)/q(z), then Res(f, z₀) = p(z₀)/q′(z₀)
- **Pole of order n:** Res(f, z₀) = (1/(n−1)!) · lim (z→z₀) dⁿ⁻¹/dzⁿ⁻¹ [(z − z₀)ⁿ f(z)]

### Step B9. The residue theorem and contour integration ⭐ *(class note + teacher's "integration")*
**Residue theorem:** used to evaluate line integrals of analytic functions over closed curves:
  **∮_C f(z) dz = 2πi · Σ (k=1 to n) Res(f, z_k)**, where the sum is over the residues **inside** the contour C.

**Method:**
1. Set the denominator to 0 to find the singularities.
2. Keep only the ones **inside** C (|z| = 2 means keep those with |z| < 2).
3. Find each residue (p/q rule for simple poles, the derivative formula for order n).
4. Answer = 2πi × (sum of the residues).

**Class problems (B9), C: |z| = 2:**
- **Problem 1:** Find the residues of f(z) = 1/(z² + 1) and evaluate ∮_C f(z) dz on the circle of radius 2 centred at the origin.
  *Answer:* z = ±i, both inside. Res(i) = 1/(2i), Res(−i) = −1/(2i). Integral = 2πi(1/(2i) − 1/(2i)) = **0**.
- **Problem 2:** ∮ eᶻ/(z² − 3z) dz.
  *Answer:* z = 0 and z = 3. Only z = 0 is inside, because 3 is outside radius 2. Res(0) = e⁰/(2·0 − 3) = −1/3. Integral = **−2πi/3**.
- **Problem 3:** ∮ (5z − 2)/(z(z − 1)) dz.
  *Answer:* Res(0) = (−2)/(−1) = 2, Res(1) = 3/1 = 3. Integral = 2πi(2 + 3) = **10πi**.
- **Problem 4:** ∮ sin(πz)/((z − 1)³(z − 3)) dz.
  *Answer:* z = 3 is outside. z = 1 is a pole of order 3. Let g(z) = sin(πz)/(z − 3), so Res = (1/2!)·g″(1).
  At z = 1: sin π = 0, (sin πz)′ = π cos π = −π, (sin πz)″ = −π² sin π = 0, (1/(z−3))′ = −1/4, (1/(z−3))″ = 2/(−2)³ = −1/4.
  g″(1) = 0 + 2(−π)(−1/4) + 0 = π/2, so **Res = π/4** and the integral is 2πi · π/4 = **iπ²/2**.
  ⚠️ **Mistake in the note:** the note's final answer, π²(π+1)i/4, is wrong (an algebra slip in the second derivative). You can confirm it with the Laurent series: near z = 1, the coefficient of 1/(z−1) is π/4.

**Extra (teacher said "integration"; not in the notes yet):**
- **Cauchy's integral formula:** ∮_C f(z)/(z − a) dz = 2πi f(a), and ∮_C f(z)/(z − a)ⁿ⁺¹ dz = (2πi/n!) f⁽ⁿ⁾(a)
- **Real integrals:** ∫₋∞^∞ dx/(x² + 1) = π (use the residue at z = i in the upper half-plane). ∫₀^(2π) dθ/(2 + cosθ) = 2π/√3 (put z = e^(iθ)).

### Mock questions: Part B (mixed, exam style)
1. State the Cauchy–Riemann equations and derive them.
2. Show that f(z) = z² + z̄ is nowhere analytic.
3. Prove that f(z) = x² + y² is nowhere analytic.
4. Verify the C-R equations in polar form for f(z) = r²(cos2θ + i sin2θ).
5. **Given u_x = 2x − y and v_x = x + 2y, find the analytic function f(z).** (marked "must")
6. Show that u = x³ − 3xy² is harmonic and find its harmonic conjugate and f(z).
7. Define holomorphic function and singularity. Classify the singularities of sin z / z, 1/(z−5)³ and sin(1/(z−a)).
8. Define the order of a zero. Show that z sin(z²) has a zero of order 3 at z = 0.
9. State Taylor's theorem for complex functions.
10. Define residue. State the residue theorem.
11. Evaluate ∮ dz/(z² + 1), ∮ eᶻ/(z² − 3z) dz and ∮ (5z−2)/(z(z−1)) dz over |z| = 2.
12. Evaluate ∮_{|z|=2} sin(πz)/((z − 1)³(z − 3)) dz. *Answer:* iπ²/2.

---

# PART C: Statistics and Probability (3 questions, including the big λ question)

*(No class notes in the folder. Taken from the teacher's suggestion.)*

### Step C1. Binomial theorem ("binomial theory")
(a + b)ⁿ = Σ (k=0 to n) C(n,k) a^(n−k) b^k, with C(n,k) = n!/(k!(n−k)!). The general term is T(k+1) = C(n,k) a^(n−k) b^k.

### Step C2. Basic probability (dice) ⭐
- **Sample space S:** all outcomes. One die has 6; two dice have 36.
- **P(A)** = favourable outcomes / total outcomes. P(Aᶜ) = 1 − P(A). P(A∪B) = P(A) + P(B) − P(A∩B)
- **Independent events:** P(A∩B) = P(A)P(B). **Conditional:** P(A|B) = P(A∩B)/P(B)
- **Two-dice sums:** 2→1, 3→2, 4→3, 5→4, 6→5, **7→6**, 8→5, 9→4, 10→3, 11→2, 12→1 ways (out of 36)

### Step C3. Random variables, mean and variance
- pmf: Σp(x) = 1. pdf: ∫f(x)dx = 1
- E(X) = Σ x p(x), Var(X) = E(X²) − [E(X)]²
- One fair die: E = 3.5, Var = 35/12

### Step C4. Distributions
**(a) Binomial** ⭐: P(X = k) = C(n,k) p^k q^(n−k). **Mean np, variance npq.**

**(b) Poisson (λ, "lemda")** ⭐⭐ (likely the BIG question)
- The number of events in a fixed interval, happening independently at an average rate λ.
- P(X = k) = e^(−λ) λ^k / k!, for k = 0, 1, 2, …
- **Mean = Variance = λ**
- **Limit of the binomial:** n → ∞ and p → 0 with np = λ fixed
- **Proof that the mean is λ:** E(X) = Σ k e^(−λ)λ^k/k! = λe^(−λ) Σ λ^(k−1)/(k−1)! = λe^(−λ)e^λ = λ
- **Proof that the variance is λ:** E[X(X−1)] = λ², so Var = λ² + λ − λ² = λ

**(c) Normal (Gaussian)** ⭐
- f(x) = (1/(σ√(2π))) e^(−(x−μ)²/(2σ²)). It is bell-shaped and symmetric, with mean = median = mode = μ.
- Z = (X − μ)/σ. The empirical rule gives 68.27% / 95.45% / 99.73% within 1σ / 2σ / 3σ.

| Distribution | Formula | Mean | Variance |
|---|---|---|---|
| Binomial | C(n,k)p^k q^(n−k) | np | npq |
| Poisson | e^(−λ)λ^k/k! | λ | λ |
| Normal | (1/σ√2π)e^(−(x−μ)²/2σ²) | μ | σ² |

### Mock questions: Part C
1. Find the coefficient of x³ in (1 + 2x)⁵. *Answer:* 80.
2. Two dice are thrown. Find P(sum = 7) and P(sum = 8). *Answer:* 1/6 and 5/36.
3. Find the mean and variance of a fair die. *Answer:* 3.5 and 35/12.
4. A coin is tossed 10 times. Find P(exactly 3 heads). *Answer:* 120/1024 ≈ 0.1172.
5. A die is rolled 5 times. Find P(exactly two sixes). *Answer:* 1250/7776 ≈ 0.1608.
6. **(Big question)** Define the Poisson distribution. Show that its mean = variance = λ.
7. With λ = 2 calls per minute, find P(0 calls) and P(≤ 2 calls). *Answer:* 0.1353 and 0.6767.
8. 2% of items are defective, n = 100. Use the Poisson approximation to find P(none defective). *Answer:* e^(−2) ≈ 0.1353.
9. Show that the Poisson distribution is a limit of the binomial distribution.
10. X ~ N(50, 10²). Find P(40 < X < 60) and P(X > 70). *Answer:* 0.6826 and 0.0228.

---

## Study order checklist

**Part A: Linear Algebra (1 question)**
- [ ] A1 Determinants: 3×3, 4×4 (HW = 1586)
- [ ] A2 Systems of equations, augmented matrix, AX = B
- [ ] A3 Inverse matrix by adjoint, X = A⁻¹B (examples 1 and 2)
- [ ] A4 **Cramer's rule** (the note says you must know it)
- [ ] A5 Linear transformation: definition and the "is it linear?" check
- [ ] A6 **Eigenvalues and eigenvectors** (2×2, 3×3, HW), a possible big λ question

**Part B: Complex Analysis (2 questions)**
- [ ] B1 Complex numbers, polar form
- [ ] B2 Holomorphic / analytic definition
- [ ] B3 C-R equations: statement, derivation, polar form; problems 1, 3, 4, 5, 6, 10
- [ ] B4 Finding f(z), harmonic functions and conjugates; problems 2, 7, 8, **9 (must)**
- [ ] B5 Taylor series (and the idea of the Laurent series)
- [ ] B6 Zeros and their order
- [ ] B7 Singularities: removable, pole, essential
- [ ] B8 Residue formulas
- [ ] B9 Residue theorem; residue problems 1–4

**Part C: Statistics (3 questions)**
- [ ] C1 Binomial theorem
- [ ] C2 Dice probability
- [ ] C3 Mean and variance
- [ ] C4 Binomial, **Poisson (λ, big question)**, Normal

**Final step**
- [ ] Re-solve every **CT question**.
