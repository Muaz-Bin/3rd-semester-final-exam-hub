## 2.1

### EN
- $z = x + iy$, $\bar{z} = x - iy$, $i^2 = -1$.
- Polar form: $z = r(\cos\theta + i\sin\theta) = re^{i\theta}$, with $x = r\cos\theta$, $y = r\sin\theta$, $r^2 = x^2 + y^2$.
- $f(z) = u(x,y) + i\,v(x,y)$: $u$ is the real part, $v$ is the imaginary part.
- $\cos 2\theta = \dfrac{x^2 - y^2}{r^2}$ and $\sin 2\theta = \dfrac{2xy}{r^2}$ convert polar answers to $x, y$.
- To get $u, v$: put $z = x + iy$, expand, split terms with and without $i$.

### BN
- $z = x + iy$, $\bar{z} = x - iy$, $i^2 = -1$।
- Polar form: $z = r(\cos\theta + i\sin\theta) = re^{i\theta}$, যেখানে $x = r\cos\theta$, $y = r\sin\theta$, $r^2 = x^2 + y^2$।
- $f(z) = u(x,y) + i\,v(x,y)$: $u$ হলো real part, $v$ হলো imaginary part।
- $\cos 2\theta = \dfrac{x^2 - y^2}{r^2}$ আর $\sin 2\theta = \dfrac{2xy}{r^2}$ দিয়ে polar answer কে $x, y$ তে আনা যায়।
- $u, v$ বের করতে: $z = x + iy$ বসাও, expand করো, $i$ ছাড়া আর $i$ সহ term আলাদা করো।

## 2.2

### EN
- Holomorphic = analytic: differentiable at every point of an open subset of the complex plane.
- $f$ is holomorphic in a region if $f'(z)$ exists at every point of that region.
- $f'(z_0) = \lim_{\Delta z \to 0} \dfrac{f(z_0 + \Delta z) - f(z_0)}{\Delta z}$, and the limit must be the same from every direction.
- Analytic needs a whole region; one point or one line is not enough.
- Test it in practice with the C-R equations.

### BN
- Holomorphic মানেই analytic: complex plane এর একটা open subset এর প্রতিটা point এ differentiable।
- কোনো region এর প্রতিটা point এ $f'(z)$ থাকলে $f$ ওই region এ holomorphic।
- $f'(z_0) = \lim_{\Delta z \to 0} \dfrac{f(z_0 + \Delta z) - f(z_0)}{\Delta z}$, আর limit টা সব direction থেকে same হতে হবে।
- Analytic হতে পুরো একটা region লাগে; শুধু একটা point বা একটা line এ হলে চলবে না।
- Practically C-R equation দিয়ে check করো।

## 2.3

### EN
- C-R: $u_x = v_y$ and $u_y = -v_x$; with continuous partials, $f$ is analytic.
- Derivation: real axis gives $f' = u_x + i\,v_x$, imaginary axis gives $f' = -i\,u_y + v_y$; equate them.
- Polar C-R: $u_r = \dfrac{1}{r}v_\theta$ and $v_r = -\dfrac{1}{r}u_\theta$.
- C-R only at a point or on a line, or never: **nowhere analytic** (e.g. $x^2 + y^2$, $z^2 + \bar{z}$).
- Analytic examples: $z^2$, $r^2(\cos 2\theta + i\sin 2\theta)$. Not analytic: $i\bar{z}^2$, $\dfrac{z}{\bar{z}}$.

### BN
- C-R: $u_x = v_y$ আর $u_y = -v_x$; partial derivative গুলো continuous হলে $f$ analytic।
- Derivation: real axis দিয়ে $f' = u_x + i\,v_x$, imaginary axis দিয়ে $f' = -i\,u_y + v_y$; দুইটা equal করো।
- Polar C-R: $u_r = \dfrac{1}{r}v_\theta$ আর $v_r = -\dfrac{1}{r}u_\theta$।
- C-R শুধু একটা point বা line এ খাটলে, বা কখনোই না খাটলে: **nowhere analytic** (যেমন $x^2 + y^2$, $z^2 + \bar{z}$)।
- Analytic example: $z^2$, $r^2(\cos 2\theta + i\sin 2\theta)$। Analytic না: $i\bar{z}^2$, $\dfrac{z}{\bar{z}}$।

## 2.4

### EN
- Harmonic: $u_{xx} + u_{yy} = 0$. Check this first; if it fails, no analytic $f$ exists.
- Method A: $v = \int u_x\,dy + c(x)$, then $v_x = -u_y$ gives $c(x)$.
- Method B (Milne–Thomson): $f'(z) = u_x - i\,u_y = u_x + i\,v_x$, put $x = z$, $y = 0$, integrate.
- Must question ⭐⭐: $u_x = 2x - y$, $v_x = x + 2y$ gives $f(z) = \left(1 + \dfrac{i}{2}\right)z^2 + C$.
- $u = x^3 - 3xy^2 \Rightarrow f = z^3$; $u = e^x\cos y \Rightarrow f = e^z$.
- ⚠️ Problem 8 as written is not harmonic ($12x \ne 0$); the fixed version gives $f = (1 + i)z^3 + C$.

### BN
- Harmonic: $u_{xx} + u_{yy} = 0$। আগে এটা check করো; না মিললে কোনো analytic $f$ নাই।
- Method A: $v = \int u_x\,dy + c(x)$, তারপর $v_x = -u_y$ দিয়ে $c(x)$ বের করো।
- Method B (Milne–Thomson): $f'(z) = u_x - i\,u_y = u_x + i\,v_x$, $x = z$, $y = 0$ বসাও, integrate করো।
- Must question ⭐⭐: $u_x = 2x - y$, $v_x = x + 2y$ হলে $f(z) = \left(1 + \dfrac{i}{2}\right)z^2 + C$।
- $u = x^3 - 3xy^2 \Rightarrow f = z^3$; $u = e^x\cos y \Rightarrow f = e^z$।
- ⚠️ Note এর Problem 8 যেভাবে লেখা সেটা harmonic না ($12x \ne 0$); ঠিক version এ $f = (1 + i)z^3 + C$।

## 2.5

### EN
- If $f$ is analytic in $\lvert z - z_0 \rvert < R$: $f(z) = \sum_{n=0}^{\infty} a_n (z - z_0)^n$ with $a_n = \dfrac{f^{(n)}(z_0)}{n!}$.
- The series converges to $f$ inside the open disk.
- Radius: $R = \lim \left\lvert \dfrac{a_n}{a_{n+1}} \right\rvert$; it can be $0$, finite, or $\infty$.
- Memorise $\sin z$, $\cos z$, $e^z$ series.
- Laurent series = Taylor plus negative powers; needed for singularities and residues.

### BN
- $\lvert z - z_0 \rvert < R$ এ $f$ analytic হলে: $f(z) = \sum_{n=0}^{\infty} a_n (z - z_0)^n$, যেখানে $a_n = \dfrac{f^{(n)}(z_0)}{n!}$।
- Open disk এর ভিতরে series টা $f$ এ converge করে।
- Radius: $R = \lim \left\lvert \dfrac{a_n}{a_{n+1}} \right\rvert$; এটা $0$, finite, বা $\infty$ হতে পারে।
- $\sin z$, $\cos z$, $e^z$ এর series মুখস্থ রাখো।
- Laurent series = Taylor + negative power; singularity আর residue তে লাগে।

## 2.6

### EN
- Zero: a point $z_0$ in the domain with $f(z_0) = 0$.
- Order $k$: $f(a) = \cdots = f^{(k-1)}(a) = 0$ but $f^{(k)}(a) \ne 0$.
- Order 1 = simple zero.
- Shortcut: the lowest power in the series gives the order.
- Class example: $z\sin(z^2) = z^3 - \dfrac{z^7}{3!} + \cdots$, order 3 at $z = 0$ ($f'''(0) = 6$).

### BN
- Zero: domain এর এমন point $z_0$ যেখানে $f(z_0) = 0$।
- Order $k$: $f(a) = \cdots = f^{(k-1)}(a) = 0$ কিন্তু $f^{(k)}(a) \ne 0$।
- Order 1 মানে simple zero।
- Shortcut: series এর সবচেয়ে ছোট power টাই order।
- Class example: $z\sin(z^2) = z^3 - \dfrac{z^7}{3!} + \cdots$, $z = 0$ তে order 3 ($f'''(0) = 6$)।

## 2.7

### EN
- Singularity: a point where $f$ stops being holomorphic.
- Removable: no negative powers; redefine to fix it. Example $\dfrac{\sin z}{z}$ at $0$ (limit $1$).
- Pole of order $n$: $\lim_{z \to c} (z - c)^n f(z)$ finite and non-zero. Example $\dfrac{1}{(z - 5)^3}$, order 3 at $z = 5$.
- Essential: infinitely many negative powers. Examples $e^{1/z}$ at $0$, $\sin\dfrac{1}{z - a}$ at $a$.
- Classify by the Laurent series around the point.

### BN
- Singularity: যে point এ $f$ আর holomorphic থাকে না।
- Removable: কোনো negative power নাই; redefine করলেই ঠিক। Example $\dfrac{\sin z}{z}$, $0$ তে (limit $1$)।
- Order $n$ এর pole: $\lim_{z \to c} (z - c)^n f(z)$ finite আর non-zero। Example $\dfrac{1}{(z - 5)^3}$, $z = 5$ এ order 3।
- Essential: infinitely many negative power। Example $e^{1/z}$ ($0$ তে), $\sin\dfrac{1}{z - a}$ ($a$ তে)।
- Point এর চারপাশে Laurent series লিখে classify করো।

## 2.8

### EN
- Residue = coefficient of $\dfrac{1}{z - z_0}$ in the Laurent series.
- Simple pole: $\operatorname{Res} = \lim_{z \to z_0} (z - z_0)f(z)$.
- $p/q$ rule: $\operatorname{Res} = \dfrac{p(z_0)}{q'(z_0)}$.
- Order $n$: $\operatorname{Res} = \dfrac{1}{(n-1)!}\lim \dfrac{d^{n-1}}{dz^{n-1}}\left[(z - z_0)^n f(z)\right]$.
- Essential singularity: no formula, read it from the Laurent series.

### BN
- Residue = Laurent series এ $\dfrac{1}{z - z_0}$ term এর coefficient।
- Simple pole: $\operatorname{Res} = \lim_{z \to z_0} (z - z_0)f(z)$।
- $p/q$ rule: $\operatorname{Res} = \dfrac{p(z_0)}{q'(z_0)}$।
- Order $n$: $\operatorname{Res} = \dfrac{1}{(n-1)!}\lim \dfrac{d^{n-1}}{dz^{n-1}}\left[(z - z_0)^n f(z)\right]$।
- Essential singularity তে formula নাই, Laurent series থেকে পড়ে নাও।

## 2.9

### EN
- $\oint_C f(z)\,dz = 2\pi i \sum \operatorname{Res}$ (only poles **inside** $C$).
- Steps: denominator $= 0$, keep poles inside, find residues, multiply the sum by $2\pi i$.
- Class answers on $\lvert z \rvert = 2$: $0$, $-\dfrac{2\pi i}{3}$, $10\pi i$, $\dfrac{i\pi^2}{2}$.
- ⚠️ Problem 4: residue is $\dfrac{\pi}{4}$, so the answer is $\dfrac{i\pi^2}{2}$, not the note's $\dfrac{\pi^2(\pi + 1)i}{4}$.
- Cauchy: $\oint_C \dfrac{f(z)}{z - a}\,dz = 2\pi i\,f(a)$ and $\oint_C \dfrac{f(z)}{(z - a)^{n+1}}\,dz = \dfrac{2\pi i}{n!}f^{(n)}(a)$.
- Real integrals: $\int_{-\infty}^{\infty} \dfrac{dx}{x^2 + 1} = \pi$, $\int_0^{2\pi} \dfrac{d\theta}{2 + \cos\theta} = \dfrac{2\pi}{\sqrt{3}}$.

### BN
- $\oint_C f(z)\,dz = 2\pi i \sum \operatorname{Res}$ (শুধু $C$ এর **ভিতরের** pole গুলো)।
- Steps: denominator $= 0$, ভিতরের pole রাখো, residue বের করো, যোগফল কে $2\pi i$ দিয়ে গুণ করো।
- $\lvert z \rvert = 2$ এ class answer: $0$, $-\dfrac{2\pi i}{3}$, $10\pi i$, $\dfrac{i\pi^2}{2}$।
- ⚠️ Problem 4: residue $\dfrac{\pi}{4}$, তাই answer $\dfrac{i\pi^2}{2}$, note এর $\dfrac{\pi^2(\pi + 1)i}{4}$ ভুল।
- Cauchy: $\oint_C \dfrac{f(z)}{z - a}\,dz = 2\pi i\,f(a)$ আর $\oint_C \dfrac{f(z)}{(z - a)^{n+1}}\,dz = \dfrac{2\pi i}{n!}f^{(n)}(a)$।
- Real integral: $\int_{-\infty}^{\infty} \dfrac{dx}{x^2 + 1} = \pi$, $\int_0^{2\pi} \dfrac{d\theta}{2 + \cos\theta} = \dfrac{2\pi}{\sqrt{3}}$।
