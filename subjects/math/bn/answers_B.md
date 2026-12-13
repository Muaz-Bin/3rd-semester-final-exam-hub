# Model Answers: Set B (Complex Analysis) + Set D Q2, Q3

Exam-এ full marks পেতে এই steps গুলো লেখো। এখানের প্রতিটা number sympy দিয়ে check করা।

---

## B1

**প্রশ্ন:** Cauchy–Riemann equations state করো এবং derive করো।

### Statement
ধরো $f(z) = u(x,y) + i\,v(x,y)$, যেখানে $u$ আর $v$ হলো real variables $x$ আর $y$-এর real-valued function। Cauchy–Riemann (C-R) equations হলো:

$$\dfrac{\partial u}{\partial x} = \dfrac{\partial v}{\partial y} \qquad \text{and} \qquad \dfrac{\partial u}{\partial y} = -\dfrac{\partial v}{\partial x}$$

Short form-এ: $u_x = v_y$ এবং $u_y = -v_x$।

যদি এগুলো hold করে আর partial derivatives $u_x, u_y, v_x, v_y$ **continuous** হয়, তাহলে $f(z)$ ওই point-এ differentiable (analytic)।

### Derivation
1. ধরো $f$, $z_0 = x_0 + iy_0$-এ differentiable। Definition অনুযায়ী:

$$f'(z_0) = \lim_{\Delta z \to 0} \dfrac{f(z_0 + \Delta z) - f(z_0)}{\Delta z}, \qquad \Delta z = \Delta x + i\,\Delta y$$

2. $z_0$-এর দিকে **যেকোনো path ধরে** এই limit একই হতে হবে। আমরা দুইটা path নিই।

3. **Real axis ধরে:** $\Delta y = 0$ বসাও, তাহলে $\Delta z = \Delta x$।

$$f'(z_0) = \lim_{\Delta x \to 0} \left[ \dfrac{u(x_0+\Delta x, y_0) - u(x_0,y_0)}{\Delta x} + i\,\dfrac{v(x_0+\Delta x, y_0) - v(x_0,y_0)}{\Delta x} \right]$$

$$f'(z_0) = \dfrac{\partial u}{\partial x} + i\,\dfrac{\partial v}{\partial x} \quad \cdots (1)$$

4. **Imaginary axis ধরে:** $\Delta x = 0$ বসাও, তাহলে $\Delta z = i\,\Delta y$।

$$f'(z_0) = \lim_{\Delta y \to 0} \left[ \dfrac{u(x_0, y_0+\Delta y) - u(x_0,y_0)}{i\,\Delta y} + i\,\dfrac{v(x_0, y_0+\Delta y) - v(x_0,y_0)}{i\,\Delta y} \right]$$

$\dfrac{1}{i} = -i$ use করো:

$$f'(z_0) = -i\,\dfrac{\partial u}{\partial y} + \dfrac{\partial v}{\partial y} \quad \cdots (2)$$

5. যেহেতু $f'(z_0)$ exist করে, $(1) = (2)$:

$$\dfrac{\partial u}{\partial x} + i\,\dfrac{\partial v}{\partial x} = \dfrac{\partial v}{\partial y} - i\,\dfrac{\partial u}{\partial y}$$

6. Real part আর imaginary part সমান করো:

$$\dfrac{\partial u}{\partial x} = \dfrac{\partial v}{\partial y}, \qquad \dfrac{\partial v}{\partial x} = -\dfrac{\partial u}{\partial y}$$

এগুলোই C-R equations। ✓

⚠️ C-R একটা **necessary** condition। এটা **sufficient** হয় শুধু তখনই যখন $u_x, u_y, v_x, v_y$-ও continuous।

💡 Polar form: $\dfrac{\partial u}{\partial r} = \dfrac{1}{r}\dfrac{\partial v}{\partial \theta}$ এবং $\dfrac{\partial v}{\partial r} = -\dfrac{1}{r}\dfrac{\partial u}{\partial \theta}$।

**উত্তর:** $u_x = v_y$ এবং $u_y = -v_x$, real axis আর imaginary axis ধরে $f'(z_0)$ সমান করে পাওয়া যায়।

---

## B2

**প্রশ্ন:** দেখাও যে $f(z) = z^2 + \bar{z}$ nowhere analytic।

**পদ্ধতি:** $u$ আর $v$ আলাদা করো, চারটা partial বের করো, C-R test করো।

1. $z = x + iy$, $\bar{z} = x - iy$ বসাও:

$$f(z) = (x+iy)^2 + (x - iy) = (x^2 - y^2 + x) + i\,(2xy - y)$$

2. তাহলে:

$$u = x^2 - y^2 + x, \qquad v = 2xy - y$$

3. Partial derivatives:
- $u_x = 2x + 1$
- $u_y = -2y$
- $v_x = 2y$
- $v_y = 2x - 1$

4. প্রথম C-R equation $u_x = v_y$:

$$2x + 1 = 2x - 1 \;\Rightarrow\; 1 = -1$$

এটা প্রতিটা $(x, y)$-এর জন্য **impossible**।

5. (দ্বিতীয় equation $u_y = -v_x$ দেয় $-2y = -2y$, যেটা hold করে, কিন্তু দুইটাই hold করতে হবে।)

6. প্রতিটা point-এ C-R fail করে, তাই $f$ কোথাও differentiable না।

**উত্তর:** প্রতিটা point-এ $u_x \ne v_y$, তাই $f(z) = z^2 + \bar{z}$ **nowhere analytic**।

---

## B3

**প্রশ্ন:** Prove করো যে $f(z) = x^2 + y^2$ nowhere analytic।

1. Real আর imaginary part আলাদা করো:

$$u = x^2 + y^2, \qquad v = 0$$

2. Partial derivatives:
- $u_x = 2x$
- $u_y = 2y$
- $v_x = 0$
- $v_y = 0$

3. C-R equations:

$$u_x = v_y \;\Rightarrow\; 2x = 0 \;\Rightarrow\; x = 0$$

$$u_y = -v_x \;\Rightarrow\; 2y = 0 \;\Rightarrow\; y = 0$$

4. দুইটাই hold করে **শুধু একটা single point-এ** $(0, 0)$, মানে $z = 0$।

5. কোনো point-এ analytic হতে হলে ওই point-এর একটা **neighbourhood**-এ (open region) differentiable হতে হয়। $z = 0$-এর চারপাশে এমন কোনো disc নেই যেখানে সব জায়গায় C-R hold করে।

**উত্তর:** C-R শুধু $z = 0$-এ hold করে, এটা একটা point, region না $\Rightarrow$ $f(z) = x^2 + y^2$ **nowhere analytic**।

---

## B4

**প্রশ্ন:** $f(z) = r^2(\cos 2\theta + i \sin 2\theta)$-এর জন্য polar form-এ C-R equations verify করো।

**Polar C-R:**

$$\dfrac{\partial u}{\partial r} = \dfrac{1}{r}\dfrac{\partial v}{\partial \theta}, \qquad \dfrac{\partial v}{\partial r} = -\dfrac{1}{r}\dfrac{\partial u}{\partial \theta}$$

1. আলাদা করো:

$$u = r^2 \cos 2\theta, \qquad v = r^2 \sin 2\theta$$

2. Partial derivatives:
- $u_r = 2r\cos 2\theta$
- $u_\theta = -2r^2 \sin 2\theta$
- $v_r = 2r \sin 2\theta$
- $v_\theta = 2r^2 \cos 2\theta$

3. প্রথম equation:

$$\dfrac{1}{r}\,v_\theta = \dfrac{1}{r}\cdot 2r^2\cos 2\theta = 2r\cos 2\theta = u_r \;\checkmark$$

4. দ্বিতীয় equation:

$$-\dfrac{1}{r}\,u_\theta = -\dfrac{1}{r}\cdot(-2r^2\sin 2\theta) = 2r\sin 2\theta = v_r \;\checkmark$$

5. সব $r$ আর $\theta$-এর জন্য দুইটাই hold করে, আর সব partial continuous, তাই $f$ analytic।

✓ $x, y$-এ check: $f = r^2 e^{2i\theta} = z^2 = (x^2 - y^2) + i(2xy)$। তাহলে $u_x = 2x = v_y$ এবং $u_y = -2y = -v_x$।

**উত্তর:** $u_r = \frac{1}{r}v_\theta = 2r\cos 2\theta$ এবং $v_r = -\frac{1}{r}u_\theta = 2r\sin 2\theta$, তাই polar C-R satisfied ($f = z^2$, analytic)।

---

## B5

**প্রশ্ন:** দেওয়া আছে $\dfrac{\partial u}{\partial x} = 2x - y$ এবং $\dfrac{\partial v}{\partial x} = x + 2y$, analytic function $f(z) = u + iv$ বের করো। ⭐ ("must" mark করা)

### Method 1: Milne–Thomson
1. Analytic $f$-এর জন্য:

$$f'(z) = \dfrac{\partial u}{\partial x} + i\,\dfrac{\partial v}{\partial x} = (2x - y) + i\,(x + 2y)$$

2. $x = z$, $y = 0$ বসাও:

$$f'(z) = 2z + iz = (2 + i)\,z$$

3. $z$-এর সাপেক্ষে integrate করো:

$$f(z) = (2+i)\,\dfrac{z^2}{2} + C = \left(1 + \dfrac{i}{2}\right) z^2 + C$$

### Method 2: integrate করে check
1. C-R দিয়ে, $v_y = u_x = 2x - y$। $y$-এর সাপেক্ষে integrate করো:

$$v = 2xy - \dfrac{y^2}{2} + c(x)$$

2. $x$-এর সাপেক্ষে differentiate করো আর দেওয়া $v_x$ use করো:

$$v_x = 2y + c'(x) = x + 2y \;\Rightarrow\; c'(x) = x \;\Rightarrow\; c(x) = \dfrac{x^2}{2}$$

$$v = 2xy + \dfrac{x^2 - y^2}{2}$$

3. C-R দিয়ে, $u_y = -v_x = -x - 2y$। $y$-এর সাপেক্ষে integrate করো:

$$u = -xy - y^2 + d(x)$$

4. দেওয়া $u_x$ use করো:

$$u_x = -y + d'(x) = 2x - y \;\Rightarrow\; d(x) = x^2$$

$$u = x^2 - y^2 - xy$$

5. Method 1-এর সাথে মেলাও। $\left(1 + \frac{i}{2}\right)(x^2 - y^2 + 2ixy)$ expand করো:

$$\left(1 + \dfrac{i}{2}\right)z^2 = (x^2 - y^2 - xy) + i\left(2xy + \dfrac{x^2 - y^2}{2}\right)$$

Real part $= u$ ✓, imaginary part $= v$ ✓।

**উত্তর:** $f(z) = \left(1 + \dfrac{i}{2}\right) z^2 + C = \dfrac{(2+i)}{2}\,z^2 + C$

---

## B6

**প্রশ্ন:** দেখাও যে $u = x^3 - 3xy^2$ harmonic। এর harmonic conjugate $v$ আর analytic function $f(z)$ বের করো।

### Step 1: harmonic check
1. $u_x = 3x^2 - 3y^2$, তাই $u_{xx} = 6x$।
2. $u_y = -6xy$, তাই $u_{yy} = -6x$।
3. Laplace's equation:

$$u_{xx} + u_{yy} = 6x - 6x = 0$$

তাই $u$ **harmonic** ✓।

### Step 2: $v$ বের করো
4. C-R দিয়ে, $v_y = u_x = 3x^2 - 3y^2$। $y$-এর সাপেক্ষে integrate করো:

$$v = 3x^2 y - y^3 + c(x)$$

5. $x$-এর সাপেক্ষে differentiate করো:

$$v_x = 6xy + c'(x)$$

6. C-R দিয়ে, $v_x = -u_y = 6xy$। তাই:

$$6xy + c'(x) = 6xy \;\Rightarrow\; c'(x) = 0 \;\Rightarrow\; c(x) = \text{constant}$$

7. Constant-টা 0 ধরো:

$$v = 3x^2 y - y^3$$

### Step 3: $f(z)$ বের করো
8. $f = u + iv$ লেখো:

$$f = (x^3 - 3xy^2) + i\,(3x^2 y - y^3)$$

9. Binomial expansion-টা চিনে নাও:

$$(x + iy)^3 = x^3 + 3x^2(iy) + 3x(iy)^2 + (iy)^3 = (x^3 - 3xy^2) + i\,(3x^2y - y^3)$$

তাই $f(z) = z^3$।

✓ Milne–Thomson check: $f'(z) = u_x - i\,u_y = 3x^2 - 3y^2 + 6ixy$। $x = z, y = 0$ বসাও: $f'(z) = 3z^2$, তাই $f = z^3$।

**উত্তর:** $u$ harmonic, $v = 3x^2 y - y^3$, এবং $f(z) = z^3 + C$।

---

## B7

**প্রশ্ন:** Holomorphic function আর singularity define করো। $\dfrac{\sin z}{z}$, $\dfrac{1}{(z-5)^3}$ এবং $\sin\dfrac{1}{z-a}$-এর singularities classify করো।

### Definitions (class-note wording)
- **Holomorphic function:** Holomorphic function, যাকে analytic function-ও বলে, হলো এমন function যেটা complex plane-এর একটা open subset-এর প্রতিটা point-এ differentiable। কোনো region-এ $f(z)$ holomorphic যদি ওই region-এর প্রতিটা point-এ এর complex derivative $f'(z)$ থাকে।
- **Singularity:** যে point-এ একটা function $f(z)$ আর holomorphic (analytic) থাকে না।
- **Types:**
  1. *Removable:* ওই point-এ $f$-কে redefine করে holomorphic বানানো যায় (Laurent series-এ কোনো negative power নেই)।
  2. *Pole of order $n$:* $\lim_{z \to c} (z-c)^n f(z)$ finite এবং non-zero (finite সংখ্যক negative power, সবচেয়ে বড়টা $\frac{1}{(z-c)^n}$)।
  3. *Essential:* Laurent series-এ infinitely many negative power থাকে।

### (i) $\dfrac{\sin z}{z}$ at $z = 0$
1. $\sin z$ expand করো:

$$\dfrac{\sin z}{z} = \dfrac{1}{z}\left(z - \dfrac{z^3}{3!} + \dfrac{z^5}{5!} - \cdots\right) = 1 - \dfrac{z^2}{3!} + \dfrac{z^4}{5!} - \cdots$$

2. কোনো negative power নেই। $z \to 0$ হলে limit হলো 1 (finite)।
3. $f(0) = 1$ define করো, তাহলে $f$ holomorphic হয়ে যায়।

তাই $z = 0$ একটা **removable singularity**।

### (ii) $\dfrac{1}{(z-5)^3}$ at $z = 5$
1. $n = 3$ দিয়ে test করো:

$$\lim_{z \to 5} (z-5)^3 \cdot \dfrac{1}{(z-5)^3} = 1 \ne 0$$

2. Limit finite এবং non-zero।

তাই $z = 5$ একটা **pole of order 3**।

### (iii) $\sin\dfrac{1}{z-a}$ at $z = a$
1. $w = \frac{1}{z-a}$ বসাও $\sin w = w - \frac{w^3}{3!} + \frac{w^5}{5!} - \cdots$-এ:

$$\sin\dfrac{1}{z-a} = \dfrac{1}{z-a} - \dfrac{1}{3!\,(z-a)^3} + \dfrac{1}{5!\,(z-a)^5} - \cdots$$

2. $(z - a)$-এর **infinitely many** negative power আছে।

তাই $z = a$ একটা **essential singularity**।

**উত্তর:** $\dfrac{\sin z}{z}$: $z = 0$-এ removable; $\dfrac{1}{(z-5)^3}$: $z = 5$-এ pole of order 3; $\sin\dfrac{1}{z-a}$: $z = a$-এ essential singularity।

---

## B8

**প্রশ্ন:** Order of a zero define করো। দেখাও যে $z \sin(z^2)$-এর $z = 0$-এ একটা order 3-এর zero আছে।

### Definition
- একটা analytic function $f(z)$-এর **zero** হলো এমন value $z = z_0$ যেখানে $f(z_0) = 0$।
- $f$-এর **order $k$**-এর zero আছে $z = a$-এ, যদি

$$f(a) = f'(a) = \cdots = f^{(k-1)}(a) = 0 \quad \text{but} \quad f^{(k)}(a) \ne 0$$

- Order 1-এর zero-কে বলে **simple zero**।

### Method 1: derivatives
ধরো $f(z) = z\sin(z^2)$।

1. $f(0) = 0 \cdot \sin 0 = 0$
2. First derivative (product rule):

$$f'(z) = \sin(z^2) + 2z^2\cos(z^2) \;\Rightarrow\; f'(0) = 0$$

3. Second derivative:

$$f''(z) = 6z\cos(z^2) - 4z^3\sin(z^2) \;\Rightarrow\; f''(0) = 0$$

4. Third derivative:

$$f'''(z) = 6\cos(z^2) - 24z^2\sin(z^2) - 8z^4\cos(z^2) \;\Rightarrow\; f'''(0) = 6 \ne 0$$

5. প্রথম তিনটা value ($f, f', f''$) 0 আর $f'''(0) \ne 0$, তাই $k = 3$।

### Method 2: series (shortcut)
1. $\sin w = w - \frac{w^3}{3!} + \frac{w^5}{5!} - \cdots$, যেখানে $w = z^2$:

$$z\sin(z^2) = z\left(z^2 - \dfrac{z^6}{3!} + \dfrac{z^{10}}{5!} - \cdots\right) = z^3 - \dfrac{z^7}{3!} + \dfrac{z^{11}}{5!} - \cdots$$

2. সবচেয়ে ছোট power হলো $z^3$, তাই zero-টার order 3। ✓

**উত্তর:** $f(0) = f'(0) = f''(0) = 0$ এবং $f'''(0) = 6 \ne 0$, তাই $z\sin(z^2)$-এর $z = 0$-এ একটা **zero of order 3** আছে।

---

## B9

**প্রশ্ন:** Complex function-এর জন্য Taylor's theorem state করো। $e^z$-এর Taylor series লেখো, $z = 0$-এর চারপাশে।

### Taylor's theorem
ধরো $f$ একটা পুরো disc $\lvert z - z_0 \rvert < R$-এ analytic। তাহলে disc-এর প্রতিটা $z$-এর জন্য:

$$f(z) = \sum_{n=0}^{\infty} a_n (z - z_0)^n, \qquad a_n = \dfrac{f^{(n)}(z_0)}{n!}, \quad n = 0, 1, 2, \ldots$$

Open disc-এর ভেতরে series-টা $f(z)$-এ converge করে। খুলে লিখলে:

$$f(z) = f(z_0) + f'(z_0)(z - z_0) + \dfrac{f''(z_0)}{2!}(z - z_0)^2 + \cdots$$

Radius of convergence: $R = \lim_{n \to \infty} \left\lvert \dfrac{a_n}{a_{n+1}} \right\rvert$।

### $e^z$-এর series, $z = 0$-এর চারপাশে
1. $f(z) = e^z$, তাই $f^{(n)}(z) = e^z$, প্রতিটা $n$-এর জন্য।
2. $z_0 = 0$-এ: $f^{(n)}(0) = 1$, তাই $a_n = \dfrac{1}{n!}$।
3. সুতরাং:

$$e^z = \sum_{n=0}^{\infty} \dfrac{z^n}{n!} = 1 + z + \dfrac{z^2}{2!} + \dfrac{z^3}{3!} + \cdots$$

4. Radius: $R = \lim \left\lvert \dfrac{1/n!}{1/(n+1)!} \right\rvert = \lim (n+1) = \infty$, সব $z$-এর জন্য valid।

**উত্তর:** $e^z = \displaystyle\sum_{n=0}^{\infty} \frac{z^n}{n!} = 1 + z + \frac{z^2}{2!} + \cdots$, সব $z$-এর জন্য valid ($R = \infty$)।

---

## B10

**প্রশ্ন:** Residue define করো। Residue theorem state করো।

### Residue (class-note wording)
Residue হলো একটা complex number যেটা একটা isolated singularity-র চারপাশে একটা meromorphic function-এর contour integral-এর proportional। একটা isolated singularity $z_0$-এর কাছে Laurent series লেখো:

$$f(z) = \sum_{n=-\infty}^{\infty} a_n (z - z_0)^n$$

**coefficient $a_{-1}$, মানে $\dfrac{1}{z - z_0}$ term-এর coefficient-ই হলো residue**, লেখা হয় $\text{Res}(f, z_0)$।

**Formulas:**
- Simple pole: $\text{Res}(f, z_0) = \lim_{z \to z_0} (z - z_0) f(z)$
- Simple pole, $f = \frac{p}{q}$: $\text{Res}(f, z_0) = \dfrac{p(z_0)}{q'(z_0)}$
- Pole of order $n$:

$$\text{Res}(f, z_0) = \dfrac{1}{(n-1)!} \lim_{z \to z_0} \dfrac{d^{\,n-1}}{dz^{\,n-1}}\left[(z - z_0)^n f(z)\right]$$

### Residue theorem
ধরো $C$ একটা simple closed curve (anticlockwise)। ধরো $f$ হলো $C$-এর ভেতরে ও উপরে analytic, শুধু finite সংখ্যক isolated singularity $z_1, z_2, \ldots, z_n$ বাদে, যেগুলো $C$-এর **ভেতরে**। তাহলে:

$$\oint_C f(z)\,dz = 2\pi i \sum_{k=1}^{n} \text{Res}(f, z_k)$$

⚠️ শুধু $C$-এর **ভেতরের** singularity গুলো count হবে।

**উত্তর:** Residue = Laurent series-এ $\dfrac{1}{z - z_0}$-এর coefficient; $\oint_C f(z)\,dz = 2\pi i \sum \text{Res}(f, z_k)$, যেখানে sum শুধু $C$-এর ভেতরের singularity গুলোর উপর।

---

## B11

**প্রশ্ন:** $C: \lvert z \rvert = 2$-এর উপর evaluate করো: (a) $\oint_C \dfrac{dz}{z^2 + 1}$ (b) $\oint_C \dfrac{e^z}{z^2 - 3z}\,dz$ (c) $\oint_C \dfrac{5z - 2}{z(z - 1)}\,dz$

**পদ্ধতি:** singularities → ভেতরের গুলো রাখো → প্রতিটার residue → $2\pi i \sum$।

### (a) $\dfrac{1}{z^2 + 1}$
1. Singularities: $z^2 + 1 = 0 \Rightarrow z = i, -i$ (simple poles)।
2. ভেতরে? $\lvert i \rvert = 1 < 2$ এবং $\lvert -i \rvert = 1 < 2$। **দুইটাই ভেতরে।**
3. Residues, $p = 1$, $q = z^2 + 1$, $q' = 2z$:

$$\text{Res}(i) = \dfrac{1}{2i}, \qquad \text{Res}(-i) = \dfrac{1}{-2i} = -\dfrac{1}{2i}$$

4. Integral:

$$\oint_C \dfrac{dz}{z^2+1} = 2\pi i\left(\dfrac{1}{2i} - \dfrac{1}{2i}\right) = 0$$

### (b) $\dfrac{e^z}{z^2 - 3z} = \dfrac{e^z}{z(z-3)}$
1. Singularities: $z = 0$ এবং $z = 3$ (simple poles)।
2. ভেতরে? $\lvert 0 \rvert < 2$ হ্যাঁ। $\lvert 3 \rvert = 3 > 2$ **না, বাইরে**।
3. $z = 0$-এ residue, $p = e^z$, $q = z^2 - 3z$, $q' = 2z - 3$:

$$\text{Res}(0) = \dfrac{e^0}{2(0) - 3} = -\dfrac{1}{3}$$

4. Integral:

$$\oint_C \dfrac{e^z}{z^2 - 3z}\,dz = 2\pi i\left(-\dfrac{1}{3}\right) = -\dfrac{2\pi i}{3}$$

### (c) $\dfrac{5z - 2}{z(z - 1)}$
1. Singularities: $z = 0$ এবং $z = 1$ (simple poles)।
2. ভেতরে? $\lvert 0 \rvert < 2$ এবং $\lvert 1 \rvert < 2$। **দুইটাই ভেতরে।**
3. Limit formula দিয়ে residues:

$$\text{Res}(0) = \lim_{z \to 0} z \cdot \dfrac{5z - 2}{z(z-1)} = \dfrac{-2}{-1} = 2$$

$$\text{Res}(1) = \lim_{z \to 1} (z-1) \cdot \dfrac{5z - 2}{z(z-1)} = \dfrac{3}{1} = 3$$

4. Integral:

$$\oint_C \dfrac{5z-2}{z(z-1)}\,dz = 2\pi i\,(2 + 3) = 10\pi i$$

**উত্তর:** (a) $0$ (b) $-\dfrac{2\pi i}{3}$ (c) $10\pi i$

---

## B12

**প্রশ্ন:** $\oint_{\lvert z \rvert=2} \dfrac{\sin(\pi z)}{(z - 1)^3 (z - 3)}\,dz$ evaluate করো।

1. **Singularities:** $z = 1$ (pole of order 3) এবং $z = 3$ (simple pole)।
2. **ভেতরে?** $\lvert 1 \rvert = 1 < 2$ ভেতরে। $\lvert 3 \rvert = 3 > 2$ বাইরে। শুধু $z = 1$ count হবে।
3. **$z = 1$-এ residue** (order $n = 3$):

$$\text{Res}(1) = \dfrac{1}{2!}\lim_{z \to 1}\dfrac{d^2}{dz^2}\left[(z-1)^3 f(z)\right] = \dfrac{1}{2}\,g''(1), \qquad g(z) = \dfrac{\sin(\pi z)}{z - 3}$$

4. $g = s \cdot h$ লেখো, যেখানে $s = \sin(\pi z)$, $h = \dfrac{1}{z-3}$। তাহলে $g'' = s''h + 2s'h' + sh''$।

5. $z = 1$-এ values:
- $s(1) = \sin\pi = 0$
- $s'(1) = \pi\cos\pi = -\pi$
- $s''(1) = -\pi^2\sin\pi = 0$
- $h'(z) = -\dfrac{1}{(z-3)^2} \Rightarrow h'(1) = -\dfrac{1}{4}$
- $h''(z) = \dfrac{2}{(z-3)^3} \Rightarrow h''(1) = \dfrac{2}{-8} = -\dfrac{1}{4}$

6. তাহলে:

$$g''(1) = 0 + 2(-\pi)\left(-\dfrac{1}{4}\right) + 0 = \dfrac{\pi}{2}$$

$$\text{Res}(1) = \dfrac{1}{2}\cdot\dfrac{\pi}{2} = \dfrac{\pi}{4}$$

7. **Residue theorem:**

$$\oint_{\lvert z \rvert = 2} \dfrac{\sin(\pi z)}{(z-1)^3(z-3)}\,dz = 2\pi i \cdot \dfrac{\pi}{4} = \dfrac{i\pi^2}{2}$$

⚠️ Class note-এর final answer $\frac{\pi^2(\pi+1)i}{4}$ ভুল (second derivative-এ একটা slip আছে)। সঠিক residue হলো $\frac{\pi}{4}$ (sympy confirm করে)।

**উত্তর:** $\dfrac{i\pi^2}{2}$

---

## D2

**প্রশ্ন:** a) দেখাও যে $u = x^2 - y^2 + 2x$ harmonic। এর harmonic conjugate $v$ আর analytic function $f(z) = u + iv$ বের করো।
b) $f(z) = \dfrac{z + 1}{z^2 (z - 2)}$-এর singularities বের করো এবং classify করো।

### (a)
1. $u$-এর partials:
- $u_x = 2x + 2$, $u_{xx} = 2$
- $u_y = -2y$, $u_{yy} = -2$

2. Laplace:

$$u_{xx} + u_{yy} = 2 - 2 = 0$$

তাই $u$ **harmonic** ✓।

3. C-R দিয়ে, $v_y = u_x = 2x + 2$। $y$-এর সাপেক্ষে integrate করো:

$$v = 2xy + 2y + c(x)$$

4. $x$-এর সাপেক্ষে differentiate করো:

$$v_x = 2y + c'(x)$$

5. C-R দিয়ে, $v_x = -u_y = 2y$। তাই $c'(x) = 0$ এবং $c(x) = $ constant (0 ধরো):

$$v = 2xy + 2y$$

6. $f = u + iv$ লেখো আর $z$ আকারে group করো:

$$f = (x^2 - y^2 + 2xy\,i) + 2(x + iy) = (x+iy)^2 + 2(x+iy) = z^2 + 2z$$

✓ Milne–Thomson: $f'(z) = u_x - i\,u_y = (2x + 2) + 2iy$। $x = z, y = 0$ বসাও: $f' = 2z + 2$, তাই $f = z^2 + 2z$।

### (b)
1. Singularities: denominator $z^2(z - 2) = 0 \Rightarrow z = 0, \; z = 2$।
2. **$z = 0$-এ:** সেখানে numerator $z + 1 = 1 \ne 0$। $n = 2$ দিয়ে test করো:

$$\lim_{z \to 0} z^2 \cdot \dfrac{z+1}{z^2(z-2)} = \dfrac{1}{-2} = -\dfrac{1}{2} \ne 0$$

Finite এবং non-zero, তাই **pole of order 2**।

3. **$z = 2$-এ:** $n = 1$ দিয়ে test করো:

$$\lim_{z \to 2} (z-2)\cdot\dfrac{z+1}{z^2(z-2)} = \dfrac{3}{4} \ne 0$$

তাই **simple pole**।

💡 $z = -1$ numerator-কে 0 করে। এটা $f$-এর একটা zero, singularity না।

**উত্তর:** (a) $u$ harmonic, $v = 2xy + 2y$, $f(z) = z^2 + 2z + C$। (b) $z = 0$: pole of order 2; $z = 2$: simple pole।

---

## D3

**প্রশ্ন:** a) $\oint_{\lvert z \rvert=1} \dfrac{z + 1}{z^2 (z - 2)}\,dz$ evaluate করো। b) $\dfrac{e^z}{(z - 1)^2}$-এর residue বের করো, $z = 1$-এ।

### (a)
1. **Singularities:** $z = 0$ (pole of order 2) এবং $z = 2$ (simple pole)। (D2(b) দেখো।)
2. **$\lvert z \rvert = 1$-এর ভেতরে?** $\lvert 0 \rvert < 1$ ভেতরে। $\lvert 2 \rvert = 2 > 1$ **বাইরে**। শুধু $z = 0$ count হবে।
3. **$z = 0$-এ residue** (order $n = 2$):

$$\text{Res}(0) = \dfrac{1}{1!}\lim_{z \to 0}\dfrac{d}{dz}\left[z^2 \cdot \dfrac{z+1}{z^2(z-2)}\right] = \lim_{z \to 0}\dfrac{d}{dz}\left[\dfrac{z+1}{z-2}\right]$$

4. Quotient rule:

$$\dfrac{d}{dz}\left[\dfrac{z+1}{z-2}\right] = \dfrac{(z-2) - (z+1)}{(z-2)^2} = \dfrac{-3}{(z-2)^2}$$

5. $z = 0$-এ:

$$\text{Res}(0) = \dfrac{-3}{(-2)^2} = -\dfrac{3}{4}$$

6. **Residue theorem:**

$$\oint_{\lvert z \rvert = 1} \dfrac{z+1}{z^2(z-2)}\,dz = 2\pi i\left(-\dfrac{3}{4}\right) = -\dfrac{3\pi i}{2}$$

⚠️ $\text{Res}(2) = \frac{3}{4}$ যোগ করো না: $z = 2$ হলো $\lvert z \rvert = 1$-এর বাইরে।

### (b)
1. $z = 1$ একটা pole of order 2 ($e^1 \ne 0$)।
2. $n = 2$ নিয়ে formula:

$$\text{Res}(1) = \dfrac{1}{1!}\lim_{z \to 1}\dfrac{d}{dz}\left[(z-1)^2\cdot\dfrac{e^z}{(z-1)^2}\right] = \lim_{z \to 1}\dfrac{d}{dz}\,e^z = e^1$$

✓ Series check: $e^z = e \cdot e^{z-1} = e\left(1 + (z-1) + \cdots\right)$, তাই $\dfrac{e^z}{(z-1)^2} = \dfrac{e}{(z-1)^2} + \dfrac{e}{z-1} + \cdots$। $\frac{1}{z-1}$-এর coefficient হলো $e$।

**উত্তর:** (a) শুধু $z = 0$ ভেতরে, $\text{Res}(0) = -\dfrac{3}{4}$, integral $= -\dfrac{3\pi i}{2}$। (b) $\text{Res} = e$।
