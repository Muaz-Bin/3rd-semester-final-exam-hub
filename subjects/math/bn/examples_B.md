## 2.1

**$z = 1 + i\sqrt{3}$-কে polar form-এ লেখো আর $z^6$ বের করো। এছাড়া $\dfrac{2 + 3i}{1 - i}$-কে $x + iy$ form-এ লেখো।**

**Method:** $r = \sqrt{x^2 + y^2}$, $\theta = \tan^{-1}\dfrac{y}{x}$ (quadrant check করো)। Power-এর জন্য De Moivre use করো: $z^n = r^n e^{in\theta}$। Division-এর জন্য, ওপর আর নিচ দুইটাকেই নিচের-টার conjugate দিয়ে গুণ করো।

1. $r = \sqrt{1^2 + (\sqrt{3})^2} = \sqrt{4} = 2$।
2. $x > 0$, $y > 0$ (first quadrant), তাই $\theta = \tan^{-1}\sqrt{3} = \dfrac{\pi}{3}$।
3. Polar form: $$z = 2\left(\cos\dfrac{\pi}{3} + i\sin\dfrac{\pi}{3}\right) = 2e^{i\pi/3}$$
4. $z^6 = 2^6 e^{i \cdot 6\pi/3} = 64\,e^{2\pi i} = 64(\cos 2\pi + i\sin 2\pi) = 64$।
5. Division: $$\dfrac{2 + 3i}{1 - i} \cdot \dfrac{1 + i}{1 + i} = \dfrac{2 + 2i + 3i + 3i^2}{1 - i^2} = \dfrac{-1 + 5i}{2}$$

**উত্তর:** $z = 2e^{i\pi/3}$, $z^6 = 64$, $\dfrac{2 + 3i}{1 - i} = -\dfrac{1}{2} + \dfrac{5}{2}i$

## 2.2

**Derivative-এর definition use করে দেখাও যে $f(z) = \bar{z}$ কোনো point-এই differentiable না, তাই এটা কোথাও holomorphic না।**

**Method:** derivative তখনই exist করে যখন limit $\lim_{\Delta z \to 0} \dfrac{f(z + \Delta z) - f(z)}{\Delta z}$ সব direction থেকে একই হয়। দুইটা direction try করো।

1. $f(z + \Delta z) - f(z) = \overline{z + \Delta z} - \bar{z} = \overline{\Delta z}$।
2. তাই difference quotient হলো $\dfrac{\overline{\Delta z}}{\Delta z}$।
3. Real axis বরাবর, $\Delta z = \Delta x$: $\dfrac{\Delta x}{\Delta x} = 1$।
4. Imaginary axis বরাবর, $\Delta z = i\Delta y$: $\dfrac{-i\Delta y}{i\Delta y} = -1$।
5. $1 \ne -1$, তাই limit exist করে না, প্রতিটা point $z$-এ।

**উত্তর:** $f(z) = \bar{z}$-এর কোথাও derivative নেই, তাই এটা কোনো region-এ holomorphic না।

✓ C-R দিয়ে check: $u = x$, $v = -y$, তাই $u_x = 1$ কিন্তু $v_y = -1$।

## 2.3

**দেখাও যে $f(z) = \sin z$ সব জায়গায় Cauchy–Riemann equations satisfy করে, আর $f'(z)$ বের করো।**

**Method:** $u$ আর $v$-এ ভাগ করো, চারটা partial derivative বের করো, compare করো। তারপর $f'(z) = u_x + i\,v_x$।

1. $\sin(x + iy) = \sin x\cos(iy) + \cos x\sin(iy) = \sin x\cosh y + i\cos x\sinh y$।
2. তাই $u = \sin x\cosh y$ আর $v = \cos x\sinh y$।
3. $u_x = \cos x\cosh y$, $v_y = \cos x\cosh y$। তাই $u_x = v_y$ ✓।
4. $u_y = \sin x\sinh y$, $v_x = -\sin x\sinh y$। তাই $u_y = -v_x$ ✓।
5. Partial derivative-গুলো সব জায়গায় continuous, তাই $f$ সব জায়গায় analytic।
6. $f'(z) = u_x + i\,v_x = \cos x\cosh y - i\sin x\sinh y = \cos(x + iy)$।

**উত্তর:** সব $z$-এর জন্য C-R hold করে, তাই $\sin z$ সব জায়গায় analytic আর $f'(z) = \cos z$।

## 2.4

**দেখাও যে $u = e^x(x\cos y - y\sin y)$ harmonic। এর harmonic conjugate $v$ আর analytic function $f(z) = u + iv$ বের করো।**

**Method:** $u_{xx} + u_{yy} = 0$ check করো, Milne–Thomson দিয়ে $f$ বের করো, তারপর $v$ পড়ে নাও।

1. $u_x = e^x(x\cos y - y\sin y + \cos y)$।
2. $u_{xx} = e^x(x\cos y - y\sin y + 2\cos y)$।
3. $u_y = e^x(-x\sin y - \sin y - y\cos y)$।
4. $u_{yy} = e^x(-x\cos y - 2\cos y + y\sin y)$।
5. $u_{xx} + u_{yy} = 0$, তাই $u$ harmonic ✓।
6. Milne–Thomson: $f'(z) = u_x - i\,u_y$। $x = z$, $y = 0$ বসাও: $u_x \to e^z(z + 1)$, $u_y \to 0$। তাই $f'(z) = (z + 1)e^z$।
7. Integrate করো (by parts): $\int (z + 1)e^z\,dz = (z + 1)e^z - e^z = ze^z$। তাই $f(z) = ze^z + C$।
8. Expand করো: $ze^z = (x + iy)e^x(\cos y + i\sin y) = e^x(x\cos y - y\sin y) + i\,e^x(x\sin y + y\cos y)$।

**উত্তর:** $v = e^x(x\sin y + y\cos y)$, $f(z) = ze^z + C$

✓ Check: $v_y = e^x(x\cos y + \cos y - y\sin y) = u_x$ আর $v_x = e^x(x\sin y + \sin y + y\cos y) = -u_y$।

## 2.5

**$f(z) = \dfrac{1}{z - 3}$-এর Taylor series $z = 1$-এর চারপাশে বের করো, আর এর radius of convergence-ও।**

**Method:** $f^{(n)}(1)$ বের করো, তারপর $a_n = \dfrac{f^{(n)}(1)}{n!}$, তারপর $R = \lim \left\lvert \dfrac{a_n}{a_{n+1}} \right\rvert$।

1. $f(z) = (z - 3)^{-1}$, $f'(z) = -(z - 3)^{-2}$, $f''(z) = 2(z - 3)^{-3}$। General-ভাবে $f^{(n)}(z) = \dfrac{(-1)^n n!}{(z - 3)^{n+1}}$।
2. $z = 1$-এ: $f^{(n)}(1) = \dfrac{(-1)^n n!}{(-2)^{n+1}} = -\dfrac{n!}{2^{n+1}}$।
3. $a_n = \dfrac{f^{(n)}(1)}{n!} = -\dfrac{1}{2^{n+1}}$।
4. Series: $$\dfrac{1}{z - 3} = -\sum_{n=0}^{\infty} \dfrac{(z - 1)^n}{2^{n+1}} = -\dfrac{1}{2} - \dfrac{z - 1}{4} - \dfrac{(z - 1)^2}{8} - \cdots$$
5. $R = \lim \left\lvert \dfrac{2^{-(n+1)}}{2^{-(n+2)}} \right\rvert = 2$।

**উত্তর:** $\dfrac{1}{z - 3} = -\sum_{n=0}^{\infty} \dfrac{(z - 1)^n}{2^{n+1}}$, valid যখন $\lvert z - 1 \rvert < 2$

💡 $R = 2$ হলো center $z = 1$ থেকে singularity $z = 3$ পর্যন্ত distance।

## 2.6

**$f(z) = z(1 - \cos z)$-এর zero-র order বের করো $z = 0$-তে আর $z = 2\pi$-তে।**

**Method:** differentiate করতে থাকো যতক্ষণ না point-টাতে derivative $0$ না হয়।

1. $f'(z) = (1 - \cos z) + z\sin z$।
2. $f''(z) = 2\sin z + z\cos z$।
3. $f'''(z) = 3\cos z - z\sin z$।
4. $z = 0$-তে: $f(0) = 0$, $f'(0) = 0$, $f''(0) = 0$, $f'''(0) = 3 \ne 0$। তাই order 3।
5. $z = 2\pi$-তে: $f(2\pi) = 2\pi(1 - 1) = 0$, $f'(2\pi) = 0 + 2\pi\sin 2\pi = 0$, $f''(2\pi) = 0 + 2\pi\cos 2\pi = 2\pi \ne 0$। তাই order 2।

**উত্তর:** $z = 0$-তে order 3-এর zero; $z = 2\pi$-তে order 2-এর zero।

✓ $z = 0$-তে shortcut: $z(1 - \cos z) = z\left(\dfrac{z^2}{2!} - \dfrac{z^4}{4!} + \cdots\right) = \dfrac{z^3}{2} - \dfrac{z^5}{24} + \cdots$। সবচেয়ে ছোট power হলো $z^3$।

## 2.7

**প্রতিটা function-এর singularity classify করো: (a) $\dfrac{1 - \cos z}{z^2}$, $z = 0$-তে; (b) $\dfrac{e^z}{(z - 1)^2(z + 2)}$; (c) $z^2 e^{1/z}$, $z = 0$-তে।**

**Method:** Laurent series-এ expand করো, অথবা pole limit test use করো: $\lim_{z \to c} (z - c)^n f(z)$ finite আর non-zero।

1. (a) $\dfrac{1 - \cos z}{z^2} = \dfrac{1}{z^2}\left(\dfrac{z^2}{2!} - \dfrac{z^4}{4!} + \cdots\right) = \dfrac{1}{2} - \dfrac{z^2}{24} + \cdots$। কোনো negative power নেই, আর limit হলো $\dfrac{1}{2}$। **Removable।**
2. (b) $z = 1$-এ: $\lim_{z \to 1} (z - 1)^2 f(z) = \dfrac{e}{3} \ne 0$। **Order 2-এর pole।**
3. (b) $z = -2$-এ: $\lim_{z \to -2} (z + 2) f(z) = \dfrac{e^{-2}}{9} \ne 0$। **Simple pole।**
4. (c) $z^2 e^{1/z} = z^2\left(1 + \dfrac{1}{z} + \dfrac{1}{2!\,z^2} + \dfrac{1}{3!\,z^3} + \cdots\right) = z^2 + z + \dfrac{1}{2} + \dfrac{1}{6z} + \dfrac{1}{24z^2} + \cdots$। Infinitely many negative power। **Essential।**

**উত্তর:** (a) $z = 0$-তে removable; (b) $z = 1$-এ order 2-এর pole, $z = -2$-এ simple pole; (c) $z = 0$-তে essential।

## 2.8

**$f(z) = \dfrac{z^2}{(z - 1)^2(z + 2)}$-এর সব pole-এ residue বের করো। এছাড়া $z^2 e^{1/z}$-এর residue বের করো $z = 0$-তে।**

**Method:** simple pole: $\lim (z - z_0)f$। Order-2 pole: $\lim \dfrac{d}{dz}\left[(z - z_0)^2 f\right]$। Essential: Laurent series থেকে $\dfrac{1}{z}$-এর coefficient পড়ে নাও।

1. $z = -2$ একটা simple pole: $$\operatorname{Res}(f, -2) = \lim_{z \to -2} \dfrac{z^2}{(z - 1)^2} = \dfrac{4}{9}$$
2. $z = 1$ হলো order 2-এর pole। ধরো $g(z) = (z - 1)^2 f(z) = \dfrac{z^2}{z + 2}$।
3. $g'(z) = \dfrac{2z(z + 2) - z^2}{(z + 2)^2} = \dfrac{z^2 + 4z}{(z + 2)^2}$।
4. $\operatorname{Res}(f, 1) = \dfrac{1}{1!}\,g'(1) = \dfrac{1 + 4}{9} = \dfrac{5}{9}$।
5. $z^2 e^{1/z}$-এর জন্য: 2.7(c) থেকে, Laurent series-এ term আছে $\dfrac{1}{3!}\cdot\dfrac{1}{z} = \dfrac{1}{6z}$।

**উত্তর:** $\operatorname{Res}(f, 1) = \dfrac{5}{9}$, $\operatorname{Res}(f, -2) = \dfrac{4}{9}$; $\operatorname{Res}(z^2 e^{1/z}, 0) = \dfrac{1}{6}$

✓ Check: $\dfrac{5}{9} + \dfrac{4}{9} = 1$। যে rational function-এর ওপরের degree নিচের degree-র চেয়ে এক কম, তার residue-গুলো সবসময় যোগ হয়ে হয় (ওপরের leading coefficient) $\div$ (নিচের leading coefficient), এখানে $\dfrac{1}{1} = 1$।

## 2.9

**(a) $\oint_{\lvert z \rvert = 2} \dfrac{z^2 + 1}{(z - 1)^2(z + 3)}\,dz$ evaluate করো। (b) $\int_{-\infty}^{\infty} \dfrac{dx}{(x^2 + 4)^2}$ evaluate করো।**

**Method:** pole-গুলো বের করো, contour-এর ভেতরের-গুলো রাখো (real integral-এর জন্য: upper half-plane-এর-গুলো), residue-গুলো যোগ করো, $2\pi i$ দিয়ে গুণ করো।

1. (a) Pole: $z = 1$ (order 2) আর $z = -3$। যেহেতু $\lvert -3 \rvert = 3 > 2$, শুধু $z = 1$ ভেতরে।
2. ধরো $g(z) = \dfrac{z^2 + 1}{z + 3}$। তাহলে $g'(z) = \dfrac{2z(z + 3) - (z^2 + 1)}{(z + 3)^2}$।
3. $\operatorname{Res}(1) = g'(1) = \dfrac{2 \cdot 4 - 2}{16} = \dfrac{6}{16} = \dfrac{3}{8}$।
4. Integral $= 2\pi i \cdot \dfrac{3}{8} = \dfrac{3\pi i}{4}$।
5. (b) $\dfrac{1}{(z^2 + 4)^2} = \dfrac{1}{(z - 2i)^2(z + 2i)^2}$। Upper half-plane-এ শুধু $z = 2i$ আছে, order 2-এর একটা pole।
6. $\operatorname{Res}(2i) = \dfrac{d}{dz}(z + 2i)^{-2}\Big\rvert_{z = 2i} = -2(4i)^{-3} = \dfrac{-2}{-64i} = \dfrac{1}{32i}$।
7. Integral $= 2\pi i \cdot \dfrac{1}{32i} = \dfrac{\pi}{16}$।

**উত্তর:** (a) $\dfrac{3\pi i}{4}$; (b) $\dfrac{\pi}{16}$
