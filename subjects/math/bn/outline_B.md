# BLOCK 2 (Mon 14 Dec, 13:30–18:30): PART B — COMPLEX ANALYSIS (2 questions)

> এই part-টা পুরো class note থেকে আসে, তাই নিচের class problem-গুলো exam-এ আসার chance অনেক বেশি। Step-গুলো order অনুযায়ী শেখো: প্রতিটা topic-এর জন্য আগেরটা লাগে।

## 2.1 Complex Number Basics

### মূল ধারণা
- একটা complex number হলো $z = x + iy$, যেখানে $i^2 = -1$।
- এর conjugate হলো $\bar{z} = x - iy$।
- একটা complex function দুইটা real function-এ ভাগ হয়: $f(z) = u(x,y) + i\,v(x,y)$। এখানে $u$ হলো **real part** আর $v$ হলো **imaginary part**।

### Formula / Method
1. **Polar form:** $$z = r(\cos\theta + i\sin\theta) = re^{i\theta}$$
2. দুই form-এর মধ্যে সম্পর্ক: $x = r\cos\theta$, $y = r\sin\theta$, $r^2 = x^2 + y^2$।
3. কাজের identity (এগুলো polar answer-কে $x, y$-তে নিয়ে আসে): $$\cos 2\theta = \dfrac{x^2 - y^2}{r^2}, \qquad \sin 2\theta = \dfrac{2xy}{r^2}$$
4. $u$ আর $v$ বের করতে: $z = x + iy$ বসাও, expand করো, তারপর $i$ ছাড়া term-গুলো (এটাই $u$) আর $i$ সহ term-গুলো (এটাই $v$) আলাদা করে collect করো।

### Class-এর problem
এটা একটা prerequisite step। নিচের সব problem-এ এটা লাগে, যেমন $z^2 = (x + iy)^2 = (x^2 - y^2) + i(2xy)$, তাই $u = x^2 - y^2$ আর $v = 2xy$।

📝 **Practice:** (1) $u$ আর $v$ বের করো, যখন $f(z) = z^3$। (2) $z = -1 + i$-কে polar form-এ লেখো। (3) দেখাও যে $z\bar{z} = x^2 + y^2 = r^2$।

## 2.2 Analytic (Holomorphic) Function

### মূল ধারণা
**Definition (class note):** Holomorphic function, যাকে **analytic function**-ও বলে, হলো এমন function যেটা complex plane-এর একটা open subset-এর প্রতিটা point-এ differentiable। একটা function $f(z)$ কোনো region-এ holomorphic হবে যদি ওই region-এর প্রতিটা point-এ এর complex derivative $f'(z)$ থাকে।

💡 "একটা point-এ analytic" মানে ওই point-এর পুরো একটা neighbourhood-এ differentiable, শুধু ওই point-টাতে না।

### Formula / Method
1. Complex derivative হলো $$f'(z_0) = \lim_{\Delta z \to 0} \dfrac{f(z_0 + \Delta z) - f(z_0)}{\Delta z}$$
2. $\Delta z$-এর **সব direction থেকে limit একই** হতে হবে।
3. Practically, analyticity test করো Cauchy–Riemann equations (2.3) দিয়ে।

### Class-এর problem
Definition-টাই class-এর question। Exam-এ সাধারণত এভাবে আসে: "Define holomorphic function." উপরের class-note definition-টা হুবহু লিখে দাও।

📝 **Practice:** (1) Holomorphic function define করো। (2) ব্যাখ্যা করো কেন "একটা point-এ differentiable" হলেই "analytic" হয় না। (3) $f(z) = z^2$ কি পুরো plane-এ holomorphic? কারণ দাও।

## 2.3 Cauchy–Riemann Equations

### মূল ধারণা
**Definition (class note):** যদি $f(z) = u(x,y) + iv(x,y)$ হয়, যেখানে $u$ আর $v$ হলো real variable $x$ আর $y$-এর real-valued function, তাহলে Cauchy–Riemann equations হলো:
$$\dfrac{\partial u}{\partial x} = \dfrac{\partial v}{\partial y} \qquad \text{and} \qquad \dfrac{\partial u}{\partial y} = -\dfrac{\partial v}{\partial x}$$
Short form: $u_x = v_y$ আর $u_y = -v_x$। এগুলো $u$ আর $v$-এর partial derivative-গুলোকে relate করে। **যদি এই condition-গুলো hold করে আর partial derivative-গুলো continuous হয়, তাহলে $f(z)$ ওই point-এ complex-differentiable (analytic)।**

### Formula / Method
**Derivation (class note, outline-টা শেখো):**
1. শুরু করো $f'(z_0) = \lim_{\Delta z \to 0} \dfrac{f(z_0 + \Delta z) - f(z_0)}{\Delta z}$ থেকে। সব direction থেকে limit একই হতে হবে।
2. Real axis বরাবর ($\Delta z = \Delta x$): $$f'(z_0) = \dfrac{\partial u}{\partial x} + i\,\dfrac{\partial v}{\partial x} \quad \text{(i)}$$
3. Imaginary axis বরাবর ($\Delta z = i\Delta y$): $$f'(z_0) = -i\,\dfrac{\partial u}{\partial y} + \dfrac{\partial v}{\partial y} \quad \text{(ii)}$$
4. Differentiable হতে হলে (i) = (ii)। Real part সমান করলে পাই $u_x = v_y$। Imaginary part সমান করলে পাই $v_x = -u_y$, মানে $u_y = -v_x$।

**C-R-এর polar form:**
$$\dfrac{\partial u}{\partial r} = \dfrac{1}{r}\,\dfrac{\partial v}{\partial \theta} \qquad \text{and} \qquad \dfrac{\partial v}{\partial r} = -\dfrac{1}{r}\,\dfrac{\partial u}{\partial \theta}$$

**Method: C-R verify করা / analyticity test করা**
1. $f$-কে $x$ আর $y$ দিয়ে লেখো, তারপর $u$ আর $v$ আলাদা করো।
2. $u_x$, $u_y$, $v_x$ আর $v_y$ বের করো।
3. দুইটা equation-ই check করো।
4. যদি সব জায়গায় hold করে, $f$ analytic। যদি শুধু একটা point-এ বা একটা line বরাবর hold করে, তাহলে $f$ **nowhere analytic**, কারণ analytic হতে পুরো একটা region লাগে। যদি কখনোই hold না করে, $f$ nowhere analytic।

### Class-এর problem

**Problem 1:** $f(z) = x^2 - y^2 + i\,2xy$। C-R equations verify করো।
1. $u = x^2 - y^2$, $v = 2xy$।
2. $u_x = 2x$, $v_y = 2x$, তাই $u_x = v_y$ ✓।
3. $u_y = -2y$, $v_x = 2y$, তাই $u_y = -v_x$ ✓।

**উত্তর:** C-R সব জায়গায় satisfied। আসলে $f = (x + iy)^2 = z^2$।

**Problem 3:** Prove করো যে $f(z) = x^2 + y^2$ nowhere analytic।
1. $u = x^2 + y^2$, $v = 0$।
2. $u_x = 2x$, $v_y = 0$। তাই $u_x = v_y$ থেকে পাই $2x = 0$।
3. $u_y = 2y$, $v_x = 0$। তাই $u_y = -v_x$ থেকে পাই $2y = 0$।
4. C-R শুধু একটা single point $(0,0)$-এ hold করে, কোনো region-এ না।

**উত্তর:** $f$ nowhere analytic।

**Problem 4:** $f(z) = z^2 + \bar{z}$ কোথায় analytic সেটা determine করো।
1. $f = (x^2 - y^2 + 2ixy) + (x - iy)$, তাই $u = x^2 - y^2 + x$ আর $v = 2xy - y$।
2. $u_x = 2x + 1$, $v_y = 2x - 1$।
3. $u_x = v_y$ হতে হলে লাগবে $2x + 1 = 2x - 1$, মানে $1 = -1$। এটা impossible।

**উত্তর:** C-R কখনোই hold করে না, তাই $f$ **nowhere analytic**।

**Problem 5:** $f(z) = r^2(\cos 2\theta + i\sin 2\theta)$-এর জন্য polar form-এ C-R equations verify করো।
1. Polar part: $u = r^2\cos 2\theta$, $v = r^2\sin 2\theta$।
2. $u_r = 2r\cos 2\theta$ আর $\dfrac{1}{r}v_\theta = \dfrac{1}{r}\cdot 2r^2\cos 2\theta = 2r\cos 2\theta$। সমান ✓।
3. $v_r = 2r\sin 2\theta$ আর $-\dfrac{1}{r}u_\theta = -\dfrac{1}{r}\cdot(-2r^2\sin 2\theta) = 2r\sin 2\theta$। সমান ✓।
4. $x, y$ form-এ check: $f = (x^2 - y^2) + i(2xy) = z^2$। তাহলে $u_x = 2x = v_y$ আর $u_y = -2y = -v_x$ ✓।

**উত্তর:** C-R satisfied আর $f$ সব জায়গায় analytic।

**স্যারের method (class note, 1/10/26):** আগে $x, y$-তে convert করো, তারপর সাধারণ (Cartesian) C-R equations check করো।
1. $x = r\cos\theta$, $y = r\sin\theta$, $r^2 = x^2 + y^2$, তাই $\cos 2\theta = \dfrac{x^2 - y^2}{x^2 + y^2}$ আর $\sin 2\theta = \dfrac{2xy}{x^2 + y^2}$।
2. $f = (x^2 + y^2)\left\{\dfrac{x^2 - y^2}{x^2 + y^2} + i\,\dfrac{2xy}{x^2 + y^2}\right\} = (x^2 - y^2) + i\,2xy$।
3. $u = x^2 - y^2$, $v = 2xy$: $u_x = 2x = v_y$ আর $u_y = -2y = -v_x$ ✓।

Note-এর শেষ লাইন: "The function satisfies Cauchy-Riemann equation, and is analytic everywhere." 💡 Question-এ "in polar form" লেখা থাকলে polar check-টাও দেখাও (উপরের step 1–3)।

**Problem 6 (HW):** $f(z) = r^2(\sin 2\theta + i\cos 4\theta)$। Class note-এ $\cos 4\theta$-ই confirm করা আছে।
1. $u = r^2\sin 2\theta$, $v = r^2\cos 4\theta$।
2. প্রথম equation: $u_r = 2r\sin 2\theta$, কিন্তু $\dfrac{1}{r}v_\theta = \dfrac{1}{r}(-4r^2\sin 4\theta) = -4r\sin 4\theta$। এরা সমান শুধু যেখানে $\sin 2\theta = -2\sin 4\theta$।
3. দ্বিতীয় equation: $v_r = 2r\cos 4\theta$, কিন্তু $-\dfrac{1}{r}u_\theta = -\dfrac{1}{r}(2r^2\cos 2\theta) = -2r\cos 2\theta$। এরা সমান শুধু যেখানে $\cos 4\theta = -\cos 2\theta$।
4. দুটো একসাথে hold করে শুধু $\theta = \dfrac{\pi}{2}$ আর $\theta = \dfrac{3\pi}{2}$ ray-তে (imaginary axis)। এটা একটা line, কোনো region না।

**উত্তর:** কোনো region-এ C-R satisfied না, তাই $f$ **analytic না**।

💡 **তোমার copy-তে যদি $\cos 2\theta$ থাকে:** $f = r^2(\sin 2\theta + i\cos 2\theta)$। তখন $u_r = 2r\sin 2\theta$ কিন্তু $\dfrac{1}{r}v_\theta = -2r\sin 2\theta$, আর $v_r = 2r\cos 2\theta$ কিন্তু $-\dfrac{1}{r}u_\theta = -2r\cos 2\theta$। দুটোর জন্য একসাথে $\sin 2\theta = 0$ আর $\cos 2\theta = 0$ লাগবে, যেটা কখনো হয় না। তাই এবারও $f$ ($= i\,\bar{z}^2$) **analytic না**।

**Problem 10:** $f(z) = \dfrac{x^2 - y^2}{x^2 + y^2} + i\,\dfrac{2xy}{x^2 + y^2}$ কি $z \ne 0$-এর জন্য C-R satisfy করে?
1. 2.1 use করো: $u = \cos 2\theta$, $v = \sin 2\theta$ (কোনো $r$ নেই)।
2. $u_r = 0$, কিন্তু $\dfrac{1}{r}v_\theta = \dfrac{2\cos 2\theta}{r}$।
3. $v_r = 0$, কিন্তু $-\dfrac{1}{r}u_\theta = \dfrac{2\sin 2\theta}{r}$।
4. দুইটা equation-এর জন্য একসাথে $\cos 2\theta = \sin 2\theta = 0$ লাগবে। এটা impossible।

**উত্তর:** $z \ne 0$-এর জন্য C-R **satisfied না**, তাই $f$ $\left(= \dfrac{z}{\bar{z}}\right)$ analytic না।

📝 **Practice:** (1) দেখাও যে $f(z) = \bar{z}$ nowhere analytic। (2) $f(z) = z^3$-এর জন্য C-R verify করো। (3) $f(z) = r^3(\cos 3\theta + i\sin 3\theta)$-এর জন্য polar C-R equations verify করো।

## 2.4 Analytic Function f(z), Harmonic & Conjugate

### মূল ধারণা
- **Harmonic function:** $u$ harmonic যদি $u_{xx} + u_{yy} = 0$ হয় (Laplace's equation)।
- যদি $f = u + iv$ analytic হয়, তাহলে $u$ আর $v$ দুইটাই harmonic।
- **Harmonic conjugate:** $v$ হলো $u$-এর harmonic conjugate যদি $u + iv$ analytic হয়।

### Formula / Method
**Method A (integrate করে, class note-এর মতো):**
1. Check করো $u$ harmonic কিনা। যদি না হয়, **কোনো analytic $f$ exist করে না**।
2. $u_x$ আর $u_y$ বের করো।
3. C-R দিয়ে, $v_y = u_x$। $y$-এর respect-এ integrate করো: $v = \int u_x\,dy + c(x)$।
4. $v$-কে $x$-এর respect-এ differentiate করো আর $v_x = -u_y$ বসাও। এতে $c'(x)$ পাবে, তাই $c(x)$ পেয়ে যাবে।
5. $f = u + iv$ লেখো আর $z$-এ convert করো: term-গুলোকে $(x + iy)^n$-এ group করো।

**Method B (Milne–Thomson, সবচেয়ে fast):**
1. $f'(z) = u_x - i\,u_y = u_x + i\,v_x$।
2. $x = z$, $y = 0$ বসাও।
3. $z$-এর respect-এ integrate করো, আর $+\,C$ যোগ করো।

### Class-এর problem

**Problem 2 (HW):** $u_x = 2x$ আর $v_x = 2y$ হলো একটা analytic function-এর partial derivative। Function-টা বের করো।
1. C-R দিয়ে, $v_y = u_x = 2x$। $y$-তে integrate করো: $v = 2xy$ (এতে $v_x = 2y$ ✓-ও মেলে)।
2. C-R দিয়ে, $u_y = -v_x = -2y$। $u_x = 2x$-এর সাথে মিলিয়ে পাই $u = x^2 - y^2$।
3. $f = x^2 - y^2 + i\,2xy = (x + iy)^2$।

**উত্তর:** $f(z) = z^2$

**Problem 7 (HW):** এমন analytic function $f(z) = u + iv$ বের করো যেন $u = x^3 - 3xy^2$।
1. $u_x = 3x^2 - 3y^2$, $u_y = -6xy$।
2. $u_{xx} + u_{yy} = 6x - 6x = 0$, তাই $u$ harmonic ✓।
3. $v_y = u_x = 3x^2 - 3y^2$, তাই $v = 3x^2y - y^3 + c(x)$।
4. $v_x = 6xy + c'(x)$ অবশ্যই $-u_y = 6xy$-এর সমান হবে। তাই $c'(x) = 0$ আর $c$ একটা constant।
5. $f = (x^3 - 3xy^2) + i(3x^2y - y^3) = (x + iy)^3$।

**উত্তর:** $v = 3x^2y - y^3$, $f(z) = z^3$

**Problem 8:** $u = x^3 - 3x^2y + 3xy^2 + y^3$ (note-এ যেভাবে লেখা)।

⚠️ **Note-এ ভুল আছে:** এই $u$ **harmonic না**: $$u_{xx} + u_{yy} = (6x - 6y) + (6x + 6y) = 12x \ne 0$$ তাই কোনো analytic function exist করে না, আর note-এর integration fail করে। Note-এ $v_y$-কে $y$-এর respect-এ integrate করে $c(y)$ যোগ করা হয়েছে, অথচ হওয়ার কথা $c(x)$। এতে আসে $c(y) = -6xy^2 + 3x^2y$ (যেটাতে এখনো $x$ আছে) আর $v = 6x^2y - 9xy^2 + y^3$। এই $v$ C-R fail করে: $v_y - u_x = 3x^2 - 12xy \ne 0$। এটা copy করো না। আসল question প্রায় নিশ্চিতভাবে $u = x^3 - 3x^2y - 3xy^2 + y^3$:
1. $u_x = 3x^2 - 6xy - 3y^2$, $u_y = -3x^2 - 6xy + 3y^2$।
2. $u_{xx} + u_{yy} = (6x - 6y) + (-6x + 6y) = 0$, harmonic ✓।
3. $v = \int u_x\,dy = 3x^2y - 3xy^2 - y^3 + c(x)$।
4. $v_x = 6xy - 3y^2 + c'(x)$ অবশ্যই $-u_y = 3x^2 + 6xy - 3y^2$-এর সমান হবে। তাই $c'(x) = 3x^2$ আর $c = x^3$।
5. $v = x^3 + 3x^2y - 3xy^2 - y^3$।

**উত্তর:** $f(z) = (1 + i)z^3 + C$। কোন version ঠিক সেটা teacher-কে জিজ্ঞেস করো।

**Problem 9 (note-এ "must question" mark করা) ⭐⭐:** দেওয়া আছে $\dfrac{\partial u}{\partial x} = 2x - y$ আর $\dfrac{\partial v}{\partial x} = x + 2y$, analytic function $f(z) = u + iv$ বের করো।
1. Milne–Thomson: $f'(z) = u_x + i\,v_x = (2x - y) + i(x + 2y)$।
2. $x = z$, $y = 0$ বসাও: $f'(z) = 2z + iz = (2 + i)z$।
3. Integrate করো: $f(z) = (2 + i)\dfrac{z^2}{2} + C$।

**উত্তর:** $$f(z) = \dfrac{(2 + i)z^2}{2} + C = \left(1 + \dfrac{i}{2}\right)z^2 + C$$

✓ Check: $u = x^2 - y^2 - xy$, তাই $u_x = 2x - y$ ✓। $v = 2xy + \dfrac{x^2 - y^2}{2}$, তাই $v_x = 2y + x$ ✓।

**Extra (harmonic conjugate):** $u = e^x\cos y$।
1. $u_{xx} + u_{yy} = e^x\cos y - e^x\cos y = 0$, harmonic ✓।
2. $v_y = u_x = e^x\cos y$, তাই $v = e^x\sin y + c(x)$।
3. $v_x = e^x\sin y + c'(x) = -u_y = e^x\sin y$, তাই $c$ একটা constant।

**উত্তর:** $v = e^x\sin y$ আর $f = e^x(\cos y + i\sin y) = e^z$।

📝 **Practice:** (1) দেখাও যে $u = 2xy$ harmonic আর $f(z)$ বের করো। (2) $f(z)$ বের করো যদি $u = x^2 - y^2 - y$ হয়। (3) দেওয়া আছে $u_x = 3x^2 - 3y^2$ আর $v_x = 6xy$, Milne–Thomson দিয়ে $f(z)$ বের করো।

## 2.5 Taylor Series

### মূল ধারণা
**Theorem (class note):** ধরো $f$ একটা disk $\lvert z - z_0 \rvert < R$-এর পুরোটা জুড়ে analytic। তাহলে
$$f(z) = \sum_{n=0}^{\infty} a_n (z - z_0)^n, \qquad a_n = \dfrac{f^{(n)}(z_0)}{n!}, \quad n = 0, 1, 2, \dots$$
Open disk-এর ভেতরে series-টা $f(z)$-তে converge করে।

### Formula / Method
1. $f(z_0), f'(z_0), f''(z_0), \dots$ বের করো আর $f^{(n)}(z_0)$-এর pattern খোঁজো।
2. $a_n = \dfrac{f^{(n)}(z_0)}{n!}$ বসাও আর series-টা লেখো।
3. **Radius of convergence:** $$R = \lim_{n \to \infty} \left\lvert \dfrac{a_n}{a_{n+1}} \right\rvert$$ Case-গুলো হলো $R = 0$, $R$ একটা finite positive number, অথবা $R = \infty$।
   **Class note-এর form:** ধরো $L = \lim_{n \to \infty} \left\lvert \dfrac{a_{n+1}}{a_n} \right\rvert$, তাহলে $R = \dfrac{1}{L}$। মানে $L = \infty$ হলে $R = 0$, finite $L \neq 0$ হলে $R = \dfrac{1}{L}$, আর $L = 0$ হলে $R = \infty$।
4. **যে series-গুলো মুখস্থ রাখবে:** $$\sin z = z - \dfrac{z^3}{3!} + \dfrac{z^5}{5!} - \cdots, \quad \cos z = 1 - \dfrac{z^2}{2!} + \dfrac{z^4}{4!} - \cdots, \quad e^z = 1 + z + \dfrac{z^2}{2!} + \cdots$$
5. **Laurent series** (singularity আর residue-র জন্য লাগে): Taylor series-এর মতোই, কিন্তু negative power-ও থাকে: $$f(z) = \sum_{n=-\infty}^{\infty} a_n (z - z_0)^n$$

### Class-এর problem
**$e^z$-এর Taylor series, $z = 0$-এর চারপাশে:**
1. $f^{(n)}(z) = e^z$, প্রতিটা $n$-এর জন্য, তাই $f^{(n)}(0) = 1$ আর $a_n = \dfrac{1}{n!}$।
2. $e^z = \sum_{n=0}^{\infty} \dfrac{z^n}{n!} = 1 + z + \dfrac{z^2}{2!} + \dfrac{z^3}{3!} + \cdots$
3. $R = \lim \left\lvert \dfrac{1/n!}{1/(n+1)!} \right\rvert = \lim (n + 1) = \infty$। (Class note-এর form: $L = \lim \dfrac{1}{n + 1} = 0$, তাই $R = \infty$।)

**উত্তর:** series-টা প্রতিটা $z$-এর জন্য converge করে ($R = \infty$)।

📝 **Practice:** (1) Complex function-এর জন্য Taylor's theorem state করো। (2) $\dfrac{1}{1 - z}$-এর Taylor series $z = 0$-এর চারপাশে আর এর radius of convergence বের করো। (3) $\sin(2z)$-এর প্রথম তিনটা non-zero term লেখো, $z = 0$-এর চারপাশে।

## 2.6 Zeros of a Complex Function

### মূল ধারণা
**Definition (class note):** একটা analytic function $f(z)$-এর zero হলো যেকোনো value $z = z_0$, যেটা $f$-এর domain-এ আছে আর যেখানে $f(z_0) = 0$।

**Zero-র order:** $f$-এর **order $k$**-এর zero আছে $z = a$-তে যদি $f(a) = f'(a) = \cdots = f^{(k-1)}(a) = 0$ কিন্তু $f^{(k)}(a) \ne 0$। Order 1-এর zero-কে বলে **simple zero**।

### Formula / Method
1. Zero-গুলো বের করতে $f(z) = 0$ solve করো।
2. প্রতিটা zero-তে differentiate করতে থাকো যতক্ষণ না derivative $0$ না হয়। প্রথম non-zero derivative $f^{(k)}$ দেয় order $k$।
3. Shortcut: zero-টার চারপাশে $f$-কে series-এ expand করো। সবচেয়ে ছোট power $(z - a)^k$ দেয় order $k$।

### Class-এর problem
**Class example:** দেখাও যে $f(z) = z\sin(z^2)$-এর $z = 0$-তে order 3-এর zero আছে।
1. $f(0) = 0$।
2. $f'(z) = \sin(z^2) + 2z^2\cos(z^2)$, তাই $f'(0) = 0$।
3. $f''(z) = 6z\cos(z^2) - 4z^3\sin(z^2)$, তাই $f''(0) = 0$।
4. $f'''(0) = 6 \ne 0$।

**উত্তর:** $z = 0$-তে **order 3**-এর zero।

✓ Shortcut: $z\sin(z^2) = z\left(z^2 - \dfrac{z^6}{3!} + \cdots\right) = z^3 - \dfrac{z^7}{3!} + \dfrac{z^{11}}{5!} - \cdots$। সবচেয়ে ছোট power হলো $z^3$, তাই order 3।

📝 **Practice:** (1) Zero-র order define করো। (2) $f(z) = z^2\sin z$-এর zero-র order বের করো $z = 0$-তে। (3) $f(z) = (z - 2)^3(z^2 + 9)$-এর zero-গুলো আর তাদের order বের করো।

## 2.7 Singularities

### মূল ধারণা
**Definition (class note):** singularity হলো সেই point-গুলো যেখানে একটা function $f(z)$ আর holomorphic (analytic) থাকে না। এটা তিন type-এর:
1. **Removable singularity:** point-টাতে $f(z)$-কে নতুন করে define করে holomorphic বানানো যায়।
2. **Pole:** এমন একটা point যেখানে function infinity-তে চলে যায়।
   - **Simple pole:** যদি $\lim_{z \to c} (z - c)f(z)$ finite আর non-zero হয়, তাহলে $z = c$ একটা simple pole।
   - **Multiple poles (order $n$-এর pole):** যদি $\lim_{z \to c} (z - c)^n f(z)$ finite আর non-zero হয় কোনো integer $n > 1$-এর জন্য, তাহলে $z = c$ হলো order $n$-এর pole। Note-এ এগুলোকে বলে **multiple poles**; $n = 1$ হলো simple pole।
3. **Essential (isolated) singularity:** function-এর behaviour chaotic। Laurent series-এ **infinitely many** negative power থাকে।

### Formula / Method
**কীভাবে classify করবে:** point-টার চারপাশে $f$-কে Laurent series-এ expand করো।
1. কোনো negative power নেই: **removable**।
2. Finite সংখ্যক negative power, সবচেয়ে বড়টা $\dfrac{1}{(z - c)^n}$: **order $n$-এর pole**।
3. Infinitely many negative power: **essential**।

**স্যারের box করা pole test:** $$\lim_{z \to a} (z - a)^m f(z) \neq 0 \text{ (and finite)}$$ তাহলে $z = a$ হলো order $m$-এর pole। ঠিক $m$ হলো সেটা, যেটাতে limit finite আর non-zero হয়: ছোট $m$ দিলে আসে $\infty$, বড় $m$ দিলে আসে $0$।

### Class-এর problem
**Example 1 (removable):** $\dfrac{\sin z}{z}$, $z = 0$-তে।
$$\dfrac{\sin z}{z} = 1 - \dfrac{z^2}{3!} + \dfrac{z^4}{5!} - \cdots \to 1 \text{ as } z \to 0$$
**উত্তর:** কোনো negative power নেই, তাই $z = 0$ একটা **removable** singularity ($f(0) = 1$ define করো)।

**Example 2 (pole):** $f(z) = \dfrac{1}{(z - 5)^3}$।
$$\lim_{z \to 5} (z - 5)^3 \cdot \dfrac{1}{(z - 5)^3} = 1 \ne 0$$
**উত্তর:** **$z = 5$-এ order 3-এর pole** ($m = 3$ দিয়ে box করা test)।

**Example 3 (essential):** $e^{1/z}$, $z = 0$-তে, আর $\sin\dfrac{1}{z - a}$, $z = a$-তে।
$$\sin\dfrac{1}{z - a} = \dfrac{1}{z - a} - \dfrac{1}{3!\,(z - a)^3} + \dfrac{1}{5!\,(z - a)^5} - \cdots$$
**উত্তর:** infinitely many negative power, তাই **$z = a$-তে essential singularity** আছে (একইভাবে $e^{1/z} = 1 + \dfrac{1}{z} + \dfrac{1}{2!\,z^2} + \cdots$-এর $z = 0$-তে একটা আছে)।

📝 **Practice:** (1) Singularity define করো আর তিনটা type-এর নাম বলো। (2) $\dfrac{1 - \cos z}{z}$-এর singularity classify করো $z = 0$-তে। (3) $\dfrac{z}{(z - 1)^2(z + 4)}$-এর singularity-গুলো বের করো আর classify করো।

## 2.8 Residues

### মূল ধারণা
**Definition (class note):** residue হলো একটা complex number যেটা একটা isolated singularity-র চারপাশে একটা meromorphic function-এর contour integral-এর proportional। যখন একটা function-এর singularity থাকে, তখন আমরা ওই point-এর চারপাশের integral-টা তার Laurent series দিয়ে evaluate করি: **$\dfrac{1}{z - z_0}$ term-এর coefficient-কে বলে residue।**

### Formula / Method
1. **Simple pole:** $$\operatorname{Res}(f, z_0) = \lim_{z \to z_0} (z - z_0)\,f(z)$$
2. **Simple pole, বিকল্প ($p/q$ rule):** যদি $f = \dfrac{p(z)}{q(z)}$ হয়, তাহলে $$\operatorname{Res}(f, z_0) = \dfrac{p(z_0)}{q'(z_0)}$$
3. **Order $n$-এর pole:** $$\operatorname{Res}(f, z_0) = \dfrac{1}{(n-1)!}\,\lim_{z \to z_0} \dfrac{d^{n-1}}{dz^{n-1}}\left[(z - z_0)^n f(z)\right]$$
4. **Essential singularity:** কোনো formula নেই। Laurent series লেখো আর $\dfrac{1}{z - z_0}$-এর coefficient পড়ে নাও।

### Class-এর problem
Class problem-গুলোর residue 2.9-এ solve করা আছে। Quick value-গুলো:

| Function | Point | Residue |
|---|---|---|
| $\dfrac{1}{z^2 + 1}$ | $z = i$ | $\dfrac{1}{2i}$ |
| $\dfrac{1}{z^2 + 1}$ | $z = -i$ | $-\dfrac{1}{2i}$ |
| $\dfrac{e^z}{z^2 - 3z}$ | $z = 0$ | $-\dfrac{1}{3}$ |
| $\dfrac{5z - 2}{z(z - 1)}$ | $z = 0$ | $2$ |
| $\dfrac{5z - 2}{z(z - 1)}$ | $z = 1$ | $3$ |
| $\dfrac{\sin(\pi z)}{(z - 1)^3(z - 3)}$ | $z = 1$ | $\dfrac{\pi}{4}$ |

📝 **Practice:** (1) Residue define করো। (2) $\dfrac{z + 2}{z(z - 1)}$-এর residue বের করো $z = 1$-এ। (3) $\dfrac{e^z}{z^3}$-এর residue বের করো $z = 0$-তে।

## 2.9 Residue Theorem & Contour Integration

### মূল ধারণা
**Residue theorem (class note):** closed curve-এর ওপর analytic function-এর line integral evaluate করতে use হয়:
$$\oint_C f(z)\,dz = 2\pi i \sum_{k=1}^{n} \operatorname{Res}(f, z_k)$$
Sum-টা হয় contour $C$-এর **ভেতরের** residue-গুলোর ওপর।

### Formula / Method
1. Singularity বের করতে denominator-কে $0$ বসাও।
2. শুধু $C$-এর **ভেতরের**-গুলো রাখো ($\lvert z \rvert = 2$ মানে যাদের $\lvert z \rvert < 2$ সেগুলো রাখো)।
3. প্রতিটা residue বের করো (simple pole-এর জন্য $p/q$ rule, order $n$-এর জন্য derivative formula)।
4. Answer $= 2\pi i \times (\text{sum of the residues})$।

### Class-এর problem
সবগুলো $C: \lvert z \rvert = 2$-এর ওপর।

**Problem 1:** $f(z) = \dfrac{1}{z^2 + 1}$-এর residue-গুলো বের করো আর origin-কে center করে radius 2-এর circle-এর ওপর $\oint_C f(z)\,dz$ evaluate করো।
1. $z^2 + 1 = 0$ থেকে পাই $z = \pm i$। দুইটারই $\lvert z \rvert = 1 < 2$, তাই দুইটাই ভেতরে।
2. $p/q$ rule, $q' = 2z$ দিয়ে: $\operatorname{Res}(i) = \dfrac{1}{2i}$, $\operatorname{Res}(-i) = \dfrac{1}{-2i} = -\dfrac{1}{2i}$।
3. $\oint_C f\,dz = 2\pi i\left(\dfrac{1}{2i} - \dfrac{1}{2i}\right)$।

**উত্তর:** $0$

**Problem 2:** $\oint_C \dfrac{e^z}{z^2 - 3z}\,dz$।
1. $z^2 - 3z = z(z - 3) = 0$ থেকে পাই $z = 0$ আর $z = 3$।
2. শুধু $z = 0$ ভেতরে, কারণ $3$ radius 2-এর বাইরে।
3. $p/q$ rule, $q' = 2z - 3$ দিয়ে: $\operatorname{Res}(0) = \dfrac{e^0}{2 \cdot 0 - 3} = -\dfrac{1}{3}$।
4. Integral $= 2\pi i \cdot \left(-\dfrac{1}{3}\right)$।

**উত্তর:** $-\dfrac{2\pi i}{3}$

⚠️ **Note-এ label-এর ভুল:** লেখা আছে $P(i) = 1$, $q'(i) = -3$, $\operatorname{Res}(f, i) = \dfrac{1}{-3}$। আসলে বোঝানো হয়েছে pole $z = 0$, তাই লেখো $\operatorname{Res}(f, 0) = -\dfrac{1}{3}$। Value ঠিক আছে। $z = 3$-এর জন্য note-এর "radius = 2, so not possible" মানে শুধু এটুকুই যে ওই pole $C$-এর বাইরে।

**Problem 3:** $\oint_C \dfrac{5z - 2}{z(z - 1)}\,dz$।
1. Pole $z = 0$ আর $z = 1$, দুইটাই ভেতরে।
2. $\operatorname{Res}(0) = \lim_{z \to 0} \dfrac{5z - 2}{z - 1} = \dfrac{-2}{-1} = 2$।
3. $\operatorname{Res}(1) = \lim_{z \to 1} \dfrac{5z - 2}{z} = \dfrac{3}{1} = 3$।
4. Integral $= 2\pi i(2 + 3)$।

**উত্তর:** $10\pi i$

**Problem 4:** $\oint_C \dfrac{\sin(\pi z)}{(z - 1)^3(z - 3)}\,dz$।
1. $z = 3$ বাইরে। $z = 1$ হলো order 3-এর pole।
2. ধরো $g(z) = (z - 1)^3 f(z) = \dfrac{\sin(\pi z)}{z - 3}$। তাহলে $\operatorname{Res} = \dfrac{1}{2!}\,g''(1)$।
3. $g = s \cdot h$ লেখো, যেখানে $s = \sin(\pi z)$, $h = \dfrac{1}{z - 3}$। তাহলে $g'' = s''h + 2s'h' + sh''$।
4. $z = 1$-এ: $s = \sin\pi = 0$, $s' = \pi\cos\pi = -\pi$, $s'' = -\pi^2\sin\pi = 0$।
5. $z = 1$-এ: $h' = -\dfrac{1}{(z - 3)^2} = -\dfrac{1}{4}$, $h'' = \dfrac{2}{(z - 3)^3} = \dfrac{2}{(-2)^3} = -\dfrac{1}{4}$।
6. $g''(1) = 0 + 2(-\pi)\left(-\dfrac{1}{4}\right) + 0 = \dfrac{\pi}{2}$, তাই $\operatorname{Res} = \dfrac{\pi}{4}$।
7. Integral $= 2\pi i \cdot \dfrac{\pi}{4}$।

**উত্তর:** $$\oint_C \dfrac{\sin(\pi z)}{(z - 1)^3(z - 3)}\,dz = \dfrac{i\pi^2}{2}$$

⚠️ **Note-এ ভুল আছে:** note-এর final answer, $\dfrac{\pi^2(\pi + 1)i}{4}$, ভুল (second derivative-এ একটা algebra slip)। Laurent series দিয়ে confirm করতে পারো: $z = 1$-এর কাছে $\dfrac{1}{z - 1}$-এর coefficient হলো $\dfrac{\pi}{4}$।

**Extra (teacher "integration" বলেছেন; note-এ এখনো নেই):**
- **Cauchy's integral formula:** $$\oint_C \dfrac{f(z)}{z - a}\,dz = 2\pi i\,f(a), \qquad \oint_C \dfrac{f(z)}{(z - a)^{n+1}}\,dz = \dfrac{2\pi i}{n!}\,f^{(n)}(a)$$ এখানে $f$ হলো $C$-এর ভেতরে আর ওপরে analytic, আর $a$ হলো $C$-এর ভেতরে।
- **Real integral 1:** $$\int_{-\infty}^{\infty} \dfrac{dx}{x^2 + 1} = \pi$$ Upper half-plane-এর একমাত্র pole $z = i$ use করো: $\operatorname{Res}(i) = \dfrac{1}{2i}$, তাই integral হলো $2\pi i \cdot \dfrac{1}{2i} = \pi$।
- **Real integral 2:** $$\int_0^{2\pi} \dfrac{d\theta}{2 + \cos\theta} = \dfrac{2\pi}{\sqrt{3}}$$ $z = e^{i\theta}$ বসাও, তাহলে $\cos\theta = \dfrac{1}{2}\left(z + \dfrac{1}{z}\right)$ আর $d\theta = \dfrac{dz}{iz}$। Integral হয়ে যায় $\oint_{\lvert z \rvert = 1} \dfrac{2\,dz}{i(z^2 + 4z + 1)}$। Pole-গুলো হলো $z = -2 \pm \sqrt{3}$। শুধু $z = -2 + \sqrt{3}$ ভেতরে, যার residue $\dfrac{2}{i \cdot 2\sqrt{3}} = \dfrac{1}{i\sqrt{3}}$। তাই integral হলো $2\pi i \cdot \dfrac{1}{i\sqrt{3}} = \dfrac{2\pi}{\sqrt{3}}$।

📝 **Practice:** (1) $\oint_{\lvert z \rvert = 2} \dfrac{z}{(z - 1)(z + 3)}\,dz$ evaluate করো। (2) Cauchy's integral formula use করে $\oint_{\lvert z \rvert = 1} \dfrac{\cos z}{z}\,dz$ evaluate করো। (3) $\oint_{\lvert z \rvert = 3} \dfrac{e^{2z}}{(z - 1)^2}\,dz$ evaluate করো।
