# Math Class Tests (Complex Analysis)

## Class Test 03 | Q1 | -
Given that $u(x, y) = x^3 - 3xy^2 + ax$, where $a$ is a real constant, obtain the value of $a$ for which $f(z) = u + iv$ is analytic.
???
**আইডিয়া:** $f = u + iv$ analytic হতে পারে কেবল তখনই, যখন $u$ **harmonic**: $u_{xx} + u_{yy} = 0$।

1. Partial derivative গুলো:
$$u_x = 3x^2 - 3y^2 + a, \qquad u_y = -6xy$$
$$u_{xx} = 6x, \qquad u_{yy} = -6x$$
2. Laplace's equation:
$$u_{xx} + u_{yy} = 6x - 6x = 0$$
এটা $0$ হয় $a$-এর **যেকোনো মানের জন্যই**। $ax$ term-টা linear, তাই এর second derivative গুলো $0$।
3. Confirm করতে $v$ বের করো। C-R অনুযায়ী, $v_y = u_x = 3x^2 - 3y^2 + a$:
$$v = 3x^2y - y^3 + ay + c(x)$$
4. তাহলে $v_x = 6xy + c'(x)$ অবশ্যই $-u_y = 6xy$-এর সমান হতে হবে, তাই $c'(x) = 0$ এবং $c$ একটা constant।
5. সুতরাং
$$f(z) = (x^3 - 3xy^2 + ax) + i(3x^2y - y^3 + ay) = z^3 + az$$
✓ Check: $z^3 = (x^3 - 3xy^2) + i(3x^2y - y^3)$ এবং $az = ax + iay$।

**উত্তর:** $u$ **যেকোনো real** $a$-এর জন্য harmonic, তাই $f(z) = z^3 + az + C$ analytic থাকে $a$-এর সব real মানের জন্যই (আলাদা কোনো special value নেই)।

⚠️ তোমার প্রশ্নের কপিতে যদি অন্য কোনো $u$ থাকে, যেমন $u = x^3 + axy^2$, তাহলে $u_{xx} + u_{yy} = 6x + 2ax = 0$ থেকে $a = -3$ আসে। সবসময় $u_{xx} + u_{yy} = 0$ দিয়ে test করবে।

## Class Test 03 | Q2 | -
Identify the singularity at $z = 0$ and its type for $f(z) = z^2 \cos(1/z)$ and $f(z) = \dfrac{e^{3z} - 1}{z^3}$.
???
**নিয়ম:** $z = 0$-এর চারপাশে expand করো (Laurent series)। কোনো negative power নেই → removable। সবচেয়ে বড় negative power $1/z^n$ → order $n$-এর pole। অসীম সংখ্যক negative power → essential।

**(a)** $f(z) = z^2 \cos(1/z)$
1. $\cos w = 1 - \dfrac{w^2}{2!} + \dfrac{w^4}{4!} - \dfrac{w^6}{6!} + \cdots$ ব্যবহার করো, যেখানে $w = 1/z$:
$$\cos\frac{1}{z} = 1 - \frac{1}{2!\,z^2} + \frac{1}{4!\,z^4} - \frac{1}{6!\,z^6} + \cdots$$
2. $z^2$ দিয়ে গুণ করো:
$$z^2\cos\frac{1}{z} = z^2 - \frac{1}{2} + \frac{1}{24\,z^2} - \frac{1}{720\,z^4} + \cdots$$
3. Negative power গুলো কখনো শেষ হয় না।

**উত্তর (a):** $z = 0$ একটা **essential singularity**।

**(b)** $f(z) = \dfrac{e^{3z} - 1}{z^3}$
1. $e^{3z} = 1 + 3z + \dfrac{9z^2}{2} + \dfrac{27z^3}{6} + \cdots$, তাই $e^{3z} - 1 = 3z + \dfrac{9z^2}{2} + \dfrac{9z^3}{2} + \cdots$
2. $z^3$ দিয়ে ভাগ করো:
$$f(z) = \frac{3}{z^2} + \frac{9}{2z} + \frac{9}{2} + \frac{27z}{8} + \cdots$$
3. সবচেয়ে বড় negative power হলো $1/z^2$ (negative power সীমিত সংখ্যক)।
4. Limit দিয়ে check: $\displaystyle\lim_{z \to 0} z^2 f(z) = \lim_{z \to 0} \frac{e^{3z} - 1}{z} = 3 \neq 0$, finite।

**উত্তর (b):** $z = 0$ একটা **order 2-এর pole** (এর residue, মানে $1/z$-এর coefficient, হলো $\tfrac{9}{2}$)।

## Class Test 03 | Q3 | -
Verify if the function $f(z) = \ln(x^2 - y^2) + i\tan^{-1}(y/x)$ satisfies the Cauchy–Riemann equations.
???
**C-R equations:** $u_x = v_y$ এবং $u_y = -v_x$।

1. আলাদা করো: $u = \ln(x^2 - y^2)$, $v = \tan^{-1}\dfrac{y}{x}$।
2. $u$-এর derivative:
$$u_x = \frac{2x}{x^2 - y^2}, \qquad u_y = \frac{-2y}{x^2 - y^2}$$
3. $v$-এর derivative ($\dfrac{d}{dt}\tan^{-1}t = \dfrac{1}{1 + t^2}$ ব্যবহার করো):
$$v_x = \frac{1}{1 + y^2/x^2}\cdot\left(-\frac{y}{x^2}\right) = \frac{-y}{x^2 + y^2}, \qquad v_y = \frac{1}{1 + y^2/x^2}\cdot\frac{1}{x} = \frac{x}{x^2 + y^2}$$
4. তুলনা করো:
$$u_x = \frac{2x}{x^2 - y^2} \neq \frac{x}{x^2 + y^2} = v_y$$
$$u_y = \frac{-2y}{x^2 - y^2} \neq \frac{y}{x^2 + y^2} = -v_x$$
5. এগুলো সমান হতে পারে কেবল যেখানে $x(x^2 + 3y^2) = 0$, আর সেখানে $\ln(x^2 - y^2)$ defined না। তাই **কোনো** point-এই এগুলো খাটে না।

**উত্তর:** $f$ Cauchy–Riemann equations satisfy **করে না**, তাই এটা analytic না।

💡 পরিচিত textbook version-টা হলো $f(z) = \tfrac{1}{2}\ln(x^2 + y^2) + i\tan^{-1}(y/x) = \log z$। সেখানে $u_x = \dfrac{x}{x^2 + y^2} = v_y$ এবং $u_y = \dfrac{y}{x^2 + y^2} = -v_x$, তাই C-R satisfy **হয়** ($z \neq 0$-এর জন্য)। তোমার teacher যদি এই version বুঝিয়ে থাকেন, তাহলে এই method লিখবে আর বলবে "C-R satisfied"।

## Class Test 04 | Q1 | -
State the Residue Theorem. Evaluate the contour integral $\oint_C \dfrac{1}{z^2 + 1}\,dz$, where $C$ is the positively oriented circle given by $|z - i| = 1$.
???
**Residue Theorem:** যদি $f(z)$ একটা simple closed curve $C$ (positively oriented)-এর ভেতরে ও উপরে analytic হয়, শুধু সীমিত সংখ্যক singular point $z_1, z_2, \dots, z_n$ বাদে যেগুলো $C$-এর ভেতরে আছে, তাহলে
$$\oint_C f(z)\,dz = 2\pi i \sum_{k=1}^{n} \text{Res}(f, z_k)$$

**Evaluation:**
1. Singularity: $z^2 + 1 = 0 \Rightarrow z = i, \ -i$ (simple pole)।
2. কোনগুলো $C$-এর ভেতরে: centre $i$, radius $1$।
   - $z = i$: দূরত্ব $|i - i| = 0 < 1$ → **ভেতরে**।
   - $z = -i$: দূরত্ব $|-i - i| = 2 > 1$ → বাইরে।
3. $z = i$-তে residue (simple pole, $p/q'$ rule):
$$\text{Res}(f, i) = \frac{1}{2z}\Big|_{z = i} = \frac{1}{2i}$$
4. Theorem apply করো:
$$\oint_C \frac{dz}{z^2 + 1} = 2\pi i \cdot \frac{1}{2i} = \pi$$

**উত্তর:** $\pi$

## Class Test 04 | Q2 | -
Verify that $u(x, y) = x^3 - 3xy^2$ is harmonic, and find its harmonic conjugate $v(x, y)$ such that $f(z) = u + iv$ is analytic with $f(0) = 0$.
???
1. Harmonic check:
$$u_x = 3x^2 - 3y^2, \quad u_{xx} = 6x, \qquad u_y = -6xy, \quad u_{yy} = -6x$$
$$u_{xx} + u_{yy} = 6x - 6x = 0 \ \Rightarrow \ u \text{ is harmonic } ✓$$
2. C-R: $v_y = u_x = 3x^2 - 3y^2$। $y$-এর সাপেক্ষে integrate করো:
$$v = 3x^2y - y^3 + c(x)$$
3. C-R: $v_x = -u_y$:
$$6xy + c'(x) = 6xy \Rightarrow c'(x) = 0 \Rightarrow c(x) = C$$
4. তাই $v = 3x^2y - y^3 + C$ এবং
$$f(z) = (x^3 - 3xy^2) + i(3x^2y - y^3) + iC = z^3 + iC$$
5. শর্ত $f(0) = 0$: $0 + iC = 0 \Rightarrow C = 0$।

**উত্তর:** $v(x, y) = 3x^2y - y^3$ এবং $f(z) = z^3$।

## Class Test 04 | Q3 | -
Find the residue of $f(z) = \dfrac{e^z}{(z - 1)^3}$ at its singularity $z = 1$.
???
1. $z = 1$ একটা **order 3-এর pole** (numerator $e^1 \neq 0$)।
2. Order $n$-এর pole-এর formula:
$$\text{Res}(f, z_0) = \frac{1}{(n - 1)!}\lim_{z \to z_0}\frac{d^{\,n-1}}{dz^{\,n-1}}\left[(z - z_0)^n f(z)\right]$$
3. এখানে $n = 3$ এবং $(z - 1)^3 f(z) = e^z$:
$$\text{Res}(f, 1) = \frac{1}{2!}\lim_{z \to 1}\frac{d^2}{dz^2}e^z = \frac{1}{2}e^1$$
4. ✓ Series দিয়ে check: $e^z = e \cdot e^{z-1} = e\left(1 + (z-1) + \dfrac{(z-1)^2}{2!} + \cdots\right)$, তাই $\dfrac{1}{z-1}$-এর coefficient (যা $f$-এ আছে) হলো $\dfrac{e}{2}$।

**উত্তর:** $\text{Res}(f, 1) = \dfrac{e}{2}$

## Class Test 04 | Q4 | -
Evaluate $\displaystyle\int_{-\infty}^{\infty} \frac{1}{x^2 + 4}\,dx$.
???
**Method (residue দিয়ে):** real line-টাকে upper half-plane-এ একটা বড় semicircle দিয়ে close করো। Semicircle-এর উপর integral $0$-এর দিকে যায় (denominator-এর degree numerator-এর চেয়ে 2 বেশি), তাই
$$\int_{-\infty}^{\infty} f(x)\,dx = 2\pi i \sum \text{Res}(f(z)) \text{ at poles in the upper half-plane}$$
1. $\dfrac{1}{z^2 + 4}$-এর pole: $z^2 = -4 \Rightarrow z = 2i, \ -2i$। শুধু $z = 2i$ upper half-plane-এ আছে।
2. $z = 2i$-তে residue:
$$\text{Res}(f, 2i) = \frac{1}{2z}\Big|_{z = 2i} = \frac{1}{4i}$$
3. সুতরাং
$$\int_{-\infty}^{\infty}\frac{dx}{x^2 + 4} = 2\pi i \cdot \frac{1}{4i} = \frac{\pi}{2}$$
4. ✓ Calculus দিয়ে check: $\displaystyle\int \frac{dx}{x^2 + 4} = \frac{1}{2}\tan^{-1}\frac{x}{2}$, তাই মান হলো $\dfrac{1}{2}\left(\dfrac{\pi}{2} + \dfrac{\pi}{2}\right) = \dfrac{\pi}{2}$।

**উত্তর:** $\dfrac{\pi}{2}$
