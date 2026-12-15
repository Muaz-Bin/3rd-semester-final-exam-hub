# 📒 Class Notes — Theory Only

Class notes এর theory, ছোট করে: শুধু definition, statement, formula আর rule। ⭐ = teacher যেটায় জোর দিয়েছেন।

## Part A — Linear Algebra

### 1.1 Determinants
- $2\times2$: $\begin{vmatrix} a & b \\ c & d \end{vmatrix} = ad - bc$.
- **Minor** $M_{ij}$: row $i$ আর column $j$ বাদ দিলে যে determinant থাকে। **Cofactor**: $C_{ij} = (-1)^{i+j} M_{ij}$.
- Sign pattern: $\begin{bmatrix} + & - & + \\ - & + & - \\ + & - & + \end{bmatrix}$.
- Row 1 ধরে expansion: $\lvert A \rvert = a_{11}C_{11} + a_{12}C_{12} + a_{13}C_{13}$.
- $4\times4$: যে row বা column এ **সবচেয়ে বেশি zero**, সেটা ধরে expand করো; প্রতিটা term একটা $3\times3$ determinant.
- $\lvert A \rvert = 0$: singular (inverse নেই)। $\lvert A \rvert \ne 0$: non-singular.
- Properties: $\lvert A^T \rvert = \lvert A \rvert$; দুইটা row swap করলে sign বদলায়; একটা zero row বা দুইটা সমান row থাকলে $0$ হয়; $\lvert AB \rvert = \lvert A \rvert\,\lvert B \rvert$.

### 1.2 System of Linear Equations
- Matrix form: $AX = B$, যেখানে $A$ = coefficient matrix, $X$ = unknowns, $B$ = constants.
- **Augmented matrix**: coefficient আর constant একসাথে, $[A \mid B]$.
- **কীভাবে decide করবে** ($n$ টা unknown):
  - $\text{rank}(A) = \text{rank}[A \mid B] = n$: unique solution ($\lvert A \rvert \ne 0$ এর মতোই)।
  - $\text{rank}(A) = \text{rank}[A \mid B] < n$: infinitely many solutions.
  - $\text{rank}(A) \ne \text{rank}[A \mid B]$: no solution (inconsistent)।
- Homogeneous $AX = 0$: সবসময় $X = 0$ solution আছে; non-zero solution থাকবে শুধু যদি $\lvert A \rvert = 0$ হয়।

### 1.7 Gaussian Elimination
- Idea (class note: "Solve using Gaussian Elimination"): $[A \mid B]$ কে **upper-triangular** form এ আনো, তারপর **back-substitute** করো।
- Row operations: $R_i \leftrightarrow R_j$; $R_i' = kR_i$ ($k \ne 0$); $R_i' = R_i + kR_j$ (teacher $R_i' = aR_i + bR_j$, $a \ne 0$ ও use করেন)।
- একটা "better" pivot row নাও; pivot এর **নিচের** সব entry "zero" বানাও।
- Target shape: $$\left[\begin{array}{ccc|c} * & * & * & * \\ 0 & * & * & * \\ 0 & 0 & * & * \end{array}\right]$$
- শেষ row থেকে $z$ বের করো, তারপর $y$, তারপর $x$.
- Row operation solution বদলায় না।

### 1.3 Inverse Matrix
- ⭐ (teacher's suggestion) $A^{-1}$ এমন যে $AA^{-1} = A^{-1}A = I$; এটা থাকে শুধু যদি $\lvert A \rvert \ne 0$ হয়।
- $$A^{-1} = \dfrac{1}{\lvert A \rvert}\,\text{adj}(A), \qquad \text{adj}(A) = (\text{cofactor matrix})^T$$
- $2\times2$: $\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \dfrac{1}{ad - bc}\begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$.
- System solve করতে: $X = A^{-1}B$.

### 1.4 Cramer's Rule
- ⭐ Class note: "cramer করতে হবে" (এটা জানতেই হবে)।
- $AX = B$ এর জন্য, যখন $\lvert A \rvert \ne 0$: $$x = \dfrac{\lvert A_x \rvert}{\lvert A \rvert}, \quad y = \dfrac{\lvert A_y \rvert}{\lvert A \rvert}, \quad z = \dfrac{\lvert A_z \rvert}{\lvert A \rvert}$$
- $A_x$ = $A$ এর column 1 এর জায়গায় $B$ বসালে যা হয় ($A_y$ এর জন্য column 2, $A_z$ এর জন্য column 3)।
- যদি $\lvert A \rvert = 0$ হয়, Cramer's rule use করা যাবে না।

### 1.5 Linear Transformation
- ⭐ **Definition (class note):** একটা special rule বা function, যেটা vector কে এক space থেকে আরেক space এ map করে। এটা origin fixed রাখে, grid line সোজা রাখে, আর **vector addition ও scalar multiplication** preserve করে।
- Formal: $T(u + v) = T(u) + T(v)$ এবং $T(cu) = c\,T(u)$.
- **কীভাবে decide করবে** কোনো function linear কিনা:
  1. $T(0) = 0$ কি? না হলে linear না।
  2. $T(u + v) = T(u) + T(v)$ check করো।
  3. $T(cu) = c\,T(u)$ check করো।
  4. যেকোনো একটা fail করলে linear না (একটা counter-example দাও)।
- Red flags: constant term, $x^2$, $xy$, $\lvert x \rvert$, $\sin x$.

### 1.6 Eigenvalues & Eigenvectors
- ⭐⭐ Eigenvalue $\lambda$: big question আসতে পারে।
- **Eigenvalue (class note):** একটা matrix বা linear transformation এর সাথে যুক্ত scalar value; এটা দেখায় একটা eigenvector কতটা stretch বা compress হয়। Direction একই থাকে, কিন্তু $\lambda < 0$ হলে উল্টে যায়।
- **Eigenvector (class note):** non-zero vector, যেটাকে matrix দিয়ে multiply করলে শুধু magnitude বদলায়, direction না।
- $$Av = \lambda v, \qquad v \ne 0$$
- Characteristic equation: $\det(A - \lambda I) = 0$ ($\lambda$ শুধু diagonal থেকে বিয়োগ করো)।
- প্রতিটা $\lambda$ এর জন্য $(A - \lambda I)v = 0$ solve করো; একটা variable free থাকবে।
- Checks: $\sum \lambda = \text{trace}(A)$; $\prod \lambda = \lvert A \rvert$.
- ⚠️ Note এ $v = (0,0,0)$ এসেছে কোনো একটা $\lambda$ এর জন্য: eigenvector **কখনো zero হতে পারে না**; free variable = 1 ধরো।

## Part B — Complex Analysis

### 2.1 Complex Numbers
- $z = x + iy$, $i^2 = -1$, conjugate $\bar{z} = x - iy$, modulus $\lvert z \rvert = \sqrt{x^2 + y^2}$.
- Polar: $z = r(\cos\theta + i\sin\theta) = re^{i\theta}$, যেখানে $x = r\cos\theta$, $y = r\sin\theta$, $r^2 = x^2 + y^2$.
- $f(z) = u(x,y) + i\,v(x,y)$: $u$ = real part, $v$ = imaginary part.
- কাজের জিনিস: $\cos 2\theta = \dfrac{x^2 - y^2}{r^2}$, $\sin 2\theta = \dfrac{2xy}{r^2}$.

### 2.2 Analytic / Holomorphic Function
- **Definition (class note):** holomorphic function, যাকে analytic function ও বলে, complex plane এর একটা open subset এর প্রতিটা point এ differentiable।
- $f(z)$ একটা region এ holomorphic, যদি ওই region এর প্রতিটা point এ এর complex derivative $f'(z)$ থাকে।
- শুধু একটা point এ বা শুধু একটা line বরাবর analytic মানে আসলে **nowhere analytic** (পুরো একটা region লাগবে)।

### 2.3 Cauchy–Riemann Equations
- ⭐ $f = u + iv$ এর জন্য ($u$, $v$ হলো $x$, $y$ এর real function): $$\dfrac{\partial u}{\partial x} = \dfrac{\partial v}{\partial y}, \qquad \dfrac{\partial u}{\partial y} = -\dfrac{\partial v}{\partial x}$$
- C-R hold করলে আর partial derivative গুলো continuous হলে, $f$ সেখানে analytic।
- Polar form: $$\dfrac{\partial u}{\partial r} = \dfrac{1}{r}\dfrac{\partial v}{\partial \theta}, \qquad \dfrac{\partial v}{\partial r} = -\dfrac{1}{r}\dfrac{\partial u}{\partial \theta}$$
- **Derivation outline:**
  1. $f'(z) = \lim_{\Delta z \to 0} \dfrac{f(z + \Delta z) - f(z)}{\Delta z}$, সব direction থেকে একই হতে হবে।
  2. $\Delta z = \Delta x$ বরাবর: $f'(z) = u_x + i\,v_x$.
  3. $\Delta z = i\Delta y$ বরাবর: $f'(z) = v_y - i\,u_y$.
  4. Real আর imaginary part সমান ধরো: $u_x = v_y$, $u_y = -v_x$.
- **কীভাবে decide করবে:** $u$, $v$ লেখো → $u_x, u_y, v_x, v_y$ বের করো → একটা region এ দুইটা equation ই check করো।

### 2.4 Harmonic Function & Conjugate
- **Harmonic**: $u_{xx} + u_{yy} = 0$ (Laplace's equation)।
- যদি $f = u + iv$ analytic হয়, তাহলে $u$ আর $v$ দুইটাই harmonic।
- **Harmonic conjugate**: এমন $v$ যাতে $u + iv$ analytic হয়।
- যদি $u$ harmonic না হয়, কোনো analytic $f$ নেই।
- $v$ বের করা: $v = \int u_x\,dy + c(x)$, তারপর $c(x)$ fix করো, $v_x = -u_y$ use করে।
- ⭐ Problem 9 type ("must"): $u_x$ আর $v_x$ দেওয়া থাকলে Milne–Thomson use করো: $$f'(z) = u_x + i\,v_x = u_x - i\,u_y$$ তারপর $x = z$, $y = 0$ বসাও আর $z$ এ integrate করো।

### 2.5 Taylor & Laurent Series
- **Taylor (class note):** যদি $f$ disk $\lvert z - z_0 \rvert < R$ এ analytic হয়, তাহলে $$f(z) = \sum_{n=0}^{\infty} a_n (z - z_0)^n, \qquad a_n = \dfrac{f^{(n)}(z_0)}{n!}$$ আর series টা ওই open disk এ $f(z)$ তে converge করে।
- Radius of convergence: $L = \lim_{n \to \infty}\left\lvert \dfrac{a_{n+1}}{a_n} \right\rvert$, $R = \dfrac{1}{L}$.
  - $L = \infty \Rightarrow R = 0$; $L$ finite, non-zero $\Rightarrow R$ finite; $L = 0 \Rightarrow R = \infty$.
- মুখস্থ রাখো: $e^z = \sum \dfrac{z^n}{n!}$, $\sin z = z - \dfrac{z^3}{3!} + \dfrac{z^5}{5!} - \cdots$, $\cos z = 1 - \dfrac{z^2}{2!} + \dfrac{z^4}{4!} - \cdots$.
- **Laurent**: $f(z) = \sum_{n=-\infty}^{\infty} a_n (z - z_0)^n$, একটা annulus $r < \lvert z - z_0 \rvert < R$ এ। Negative power গুলো = principal part.

### 2.6 Zeros
- ⭐ **Zero (class note):** যেকোনো $z = z_0$, যেটা analytic $f$ এর domain এ আছে আর যেখানে $f(z_0) = 0$.
- **Order $k$**: $f(a) = f'(a) = \cdots = f^{(k-1)}(a) = 0$ কিন্তু $f^{(k)}(a) \ne 0$.
- Order 1 = **simple zero**.
- Shortcut: series এ $(z - a)$ এর সবচেয়ে ছোট power টাই order।

### 2.7 Singularities
- ⭐ **Singularity (class note):** যে point এ $f(z)$ আর holomorphic থাকে না। তিন type:
- **Removable**: point টায় $f$ কে নতুন করে define করে holomorphic বানানো যায় (যেমন $\dfrac{\sin z}{z}$ at $0$; limit হলো $1$)।
- **Pole**: যে point এ $f \to \infty$.
  - Simple pole: $\lim_{z \to c}(z - c)f(z)$ finite আর non-zero।
  - Order $n$ এর pole: $\lim_{z \to c}(z - c)^n f(z)$ finite আর non-zero।
- **Essential**: behaviour chaotic; infinitely many negative power (যেমন $e^{1/z}$ at $0$, $\sin\dfrac{1}{z-a}$ at $z = a$)।
- **কীভাবে decide করবে** (point টায় Laurent series): কোনো negative power নেই → removable; সবচেয়ে বড় negative power $\dfrac{1}{(z-c)^n}$ → order $n$ এর pole; infinitely many → essential.
- ⚠️ Note এ $n > 1$ এর জন্য "multiple poles" বলা আছে: ঠিক আছে, কিন্তু order-$n$ definition টা সব $n \ge 1$ এর জন্য খাটে ($n = 1$ হলো simple), আর limit অবশ্যই **finite এবং** non-zero হতে হবে।

### 2.8 Residues
- **Definition (class note):** একটা complex number, যেটা একটা isolated singularity এর চারপাশে meromorphic function এর contour integral এর proportional; Laurent series এ **$\dfrac{1}{z - z_0}$ এর coefficient**।
- Simple pole: $$\text{Res}(f, z_0) = \lim_{z \to z_0} (z - z_0) f(z)$$
- Simple pole, $f = \dfrac{p(z)}{q(z)}$: $$\text{Res}(f, z_0) = \dfrac{p(z_0)}{q'(z_0)}$$
- Order $n$ এর pole: $$\text{Res}(f, z_0) = \dfrac{1}{(n-1)!}\lim_{z \to z_0} \dfrac{d^{n-1}}{dz^{n-1}}\left[(z - z_0)^n f(z)\right]$$

### 2.9 Residue Theorem & Contour Integration
- **Residue theorem (class note):** closed curve এর উপর analytic function এর line integral evaluate করে: $$\oint_C f(z)\,dz = 2\pi i \sum_{k=1}^{n} \text{Res}(f, z_k)$$ sum টা $C$ এর **ভেতরের** singularity গুলোর উপর।
- Method: denominator $= 0$ → $C$ এর ভেতরের pole গুলো রাখো ($\lvert z \rvert = 2$ এর জন্য $\lvert z_k \rvert < 2$ রাখো) → residue বের করো → sum কে $2\pi i$ দিয়ে গুণ করো।
- Cauchy's integral formula: $\oint_C \dfrac{f(z)}{z - a}\,dz = 2\pi i\,f(a)$, $\;\oint_C \dfrac{f(z)}{(z - a)^{n+1}}\,dz = \dfrac{2\pi i}{n!} f^{(n)}(a)$.
- $C$ এর ভেতরে কোনো singularity নেই → integral $= 0$ (Cauchy's theorem)।

## Part C — Statistics & Probability

### 3.0 Probability Basics
- **Probability (class note):** একটা event ঘটার likelihood; এটা ঘটার chance কে quantify করে। $0 \le P(A) \le 1$.
- **Sample space $S$**: সব possible outcome এর set (দুইটা coin: $S = \{HH, HT, TH, TT\}$)।
- **Event**: sample space এর একটা subset। **Compound event**: দুই বা তার বেশি outcome.
- **Mutually exclusive**: একসাথে ঘটতে পারে না; $P(A \cap B) = 0$, $P(A \cup B) = P(A) + P(B)$, $P(A/B) = 0$.
- **Independent**: একটা ঘটলে আরেকটার উপর effect পড়ে না; $P(A \cap B) = P(A)\,P(B)$, $P(A/B) = P(A)$.
- General addition rule: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.
- ⚠️ Note এ independent event এর জন্য $+P(A)P(B)$ লেখা; সঠিক হলো $P(A \cup B) = P(A) + P(B) - P(A)\,P(B)$.
- **Joint**: $P(A \cap B)$, দুইটা একসাথে। **Marginal**: শুধু একটা event, $P(A) = \sum_B P(A, B)$.
- **Conditional**: $P(A/B) = \dfrac{P(A \cap B)}{P(B)}$, $P(B) > 0$.
- **Probability distribution (class note):** একটা function, যেটা একটা variable যত value নিতে পারে তার প্রতিটার likelihood দেয়।
  - Discrete: Binomial, Geometric, Hypergeometric (Poisson ও)।
  - Continuous: Uniform, Normal, Exponential.

### 3.1 Binomial Theorem
- $$(a + b)^n = \sum_{r=0}^{n} \binom{n}{r} a^{n-r} b^r, \qquad \binom{n}{r} = \dfrac{n!}{r!\,(n-r)!}$$
- General term: $T_{r+1} = \binom{n}{r} a^{n-r} b^r$.
- $n + 1$ টা term; coefficient গুলোর sum $= 2^n$; $\binom{n}{r} = \binom{n}{n-r}$.

### 3.2 Dice & Probability Rules
- $P(A) = \dfrac{\text{favourable outcomes}}{\text{total outcomes}}$; $P(A^c) = 1 - P(A)$.
- একটা die: $n(S) = 6$। দুইটা dice: $n(S) = 36$.
- দুইটা dice এ sum $s$ পাওয়ার উপায়: $6 - \lvert s - 7 \rvert$ (sum $7$ সবচেয়ে likely, $6$ উপায়ে)।
- "At least one": $P = 1 - P(\text{none})$.

### 3.3 Random Variable, Expectation & Variance
- **PMF (class note):** discrete r.v. এর probability function, $p(x)$; $\sum p(x) = 1$.
- **PDF (class note):** continuous r.v. এর probability function, $f(x)$; $\int f(x)\,dx = 1$.
- **Expectation** (population mean / expected value ও বলে): $$\mu = E(X) = \sum x\,p(x) \quad \text{or} \quad \int x f(x)\,dx$$
- $E(X^2) = \sum x^2 p(x)$ অথবা $\int x^2 f(x)\,dx$.
- ⭐ **Variance**: $$\sigma^2 = \text{Var}(X) = E\left[(X - \mu)^2\right] = E(X^2) - \mu^2$$
- ⭐ **Standard deviation**: $\sigma = \sqrt{E(X^2) - \mu^2}$.
- Properties ($c$ constant; $X$, $Y$ independent):
  - $E(c) = c$, $E(cX) = cE(X)$, $E(X + c) = E(X) + c$, $E(X \pm Y) = E(X) \pm E(Y)$, $E(XY) = E(X)E(Y)$.
  - $\text{Var}(c) = 0$, $\text{Var}(cX) = c^2\,\text{Var}(X)$, $\text{Var}(X + c) = \text{Var}(X)$.
  - $\text{Var}(X \pm Y) = \text{Var}(X) + \text{Var}(Y)$ (সবসময় plus)।

### 3.4 Binomial Distribution
- Conditions: $n$ টা fixed trial; দুইটা outcome; constant $p$; independent trial (with replacement)।
- $$P(X = x) = \binom{n}{x} p^x q^{n-x}, \qquad q = 1 - p, \quad x = 0, 1, \dots, n$$
- Mean $= np$, Variance $= npq$.
- "Find the distribution": প্রতিটা $x$ list করো, প্রতিটার $P(X = x)$ বের করো, $\sum P = 1$ check করো।

### 3.7 Hypergeometric Distribution
- **Without replacement** এ draw করলে use করো (class note: "Binomial না কারণ Selection Process চলে আসে, তাই Hyper geometric")।
- $N$ টা item, $K$ টা success, $n$ টা draw: $$P(X = x) = \dfrac{\binom{K}{x}\binom{N-K}{n-x}}{\binom{N}{n}}$$
- Mean $= \dfrac{nK}{N}$.
- **কীভাবে decide করবে**: with replacement / constant $p$ → binomial; without replacement → hypergeometric.

### 3.5 Poisson Distribution
- ⭐⭐ $\lambda$ নিয়ে big question আসতে পারে।
- **Definition (class note):** একটা discrete distribution, যেটা time, space বা volume এর একটা fixed interval এ কোনো event কতবার ঘটে তার জন্য, যেখানে event গুলো independently ঘটে আর average rate $\lambda$ constant থাকে।
- $$P(X = x) = \dfrac{e^{-\lambda}\lambda^x}{x!}, \qquad x = 0, 1, 2, \dots$$
- **Mean = Variance = $\lambda$.**
- Mean outline: $E(X) = \sum x\dfrac{e^{-\lambda}\lambda^x}{x!} = \lambda e^{-\lambda}\sum \dfrac{\lambda^{x-1}}{(x-1)!} = \lambda e^{-\lambda}e^{\lambda} = \lambda$.
- Variance outline: $E[X(X-1)] = \lambda^2$, তাই $E(X^2) = \lambda^2 + \lambda$ আর $\text{Var} = \lambda^2 + \lambda - \lambda^2 = \lambda$.
- Binomial এর limit: $n \to \infty$, $p \to 0$, $np = \lambda$ fixed.

### 3.6 Normal (Gaussian) Distribution
- **Definition (class note):** অনেক natural phenomena র জন্য একটা continuous distribution; symmetric bell-shaped curve; সবচেয়ে উঁচু point (mean) টাই most probable value; mean থেকে দূরে গেলে probability কমে।
- $$f(x) = \dfrac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{1}{2}\left(\frac{x - \mu}{\sigma}\right)^2}, \qquad -\infty < x < \infty$$
- ⚠️ Note এ এটাকে "PMF" বলা হয়েছে; এটা আসলে **PDF** (continuous variable)।
- Mean $= \mu$, Variance $= \sigma^2$; mean = median = mode; total area $= 1$.
- Standardise: $Z = \dfrac{X - \mu}{\sigma} \sim N(0, 1)$; table দেয় $\Phi(z) = P(Z \le z)$.
- ⭐ "Important" problem type: $P(X > a) = 1 - \Phi\!\left(\dfrac{a - \mu}{\sigma}\right)$; $P(a < X < b) = \Phi(z_b) - \Phi(z_a)$; $P(Z < -a) = 1 - \Phi(a)$.
- ⚠️ Note এ $x$ কে $f(x)$ এ বসিয়ে সেটাকে $P$ এর মতো ধরা হয়েছে: ওটা শুধু curve এর height, **probability না**। $z$ আর Z table use করো।
- Empirical rule: $68.27\%$, $95.45\%$, $99.73\%$ data থাকে যথাক্রমে $\mu \pm \sigma$, $\mu \pm 2\sigma$, $\mu \pm 3\sigma$ এর মধ্যে।
