## 2.1

**Write $z = 1 + i\sqrt{3}$ in polar form and find $z^6$. Also write $\dfrac{2 + 3i}{1 - i}$ in the form $x + iy$.**

**Method:** $r = \sqrt{x^2 + y^2}$, $\theta = \tan^{-1}\dfrac{y}{x}$ (check the quadrant). For powers use De Moivre: $z^n = r^n e^{in\theta}$. For division, multiply top and bottom by the conjugate of the bottom.

1. $r = \sqrt{1^2 + (\sqrt{3})^2} = \sqrt{4} = 2$.
2. $x > 0$, $y > 0$ (first quadrant), so $\theta = \tan^{-1}\sqrt{3} = \dfrac{\pi}{3}$.
3. Polar form: $$z = 2\left(\cos\dfrac{\pi}{3} + i\sin\dfrac{\pi}{3}\right) = 2e^{i\pi/3}$$
4. $z^6 = 2^6 e^{i \cdot 6\pi/3} = 64\,e^{2\pi i} = 64(\cos 2\pi + i\sin 2\pi) = 64$.
5. Division: $$\dfrac{2 + 3i}{1 - i} \cdot \dfrac{1 + i}{1 + i} = \dfrac{2 + 2i + 3i + 3i^2}{1 - i^2} = \dfrac{-1 + 5i}{2}$$

**Answer:** $z = 2e^{i\pi/3}$, $z^6 = 64$, $\dfrac{2 + 3i}{1 - i} = -\dfrac{1}{2} + \dfrac{5}{2}i$

## 2.2

**Using the definition of the derivative, show that $f(z) = \bar{z}$ is not differentiable at any point, so it is not holomorphic anywhere.**

**Method:** a derivative exists only if the limit $\lim_{\Delta z \to 0} \dfrac{f(z + \Delta z) - f(z)}{\Delta z}$ is the same from every direction. Try two directions.

1. $f(z + \Delta z) - f(z) = \overline{z + \Delta z} - \bar{z} = \overline{\Delta z}$.
2. So the difference quotient is $\dfrac{\overline{\Delta z}}{\Delta z}$.
3. Along the real axis, $\Delta z = \Delta x$: $\dfrac{\Delta x}{\Delta x} = 1$.
4. Along the imaginary axis, $\Delta z = i\Delta y$: $\dfrac{-i\Delta y}{i\Delta y} = -1$.
5. $1 \ne -1$, so the limit does not exist, at every point $z$.

**Answer:** $f(z) = \bar{z}$ has no derivative anywhere, so it is not holomorphic in any region.

✓ Check with C-R: $u = x$, $v = -y$, so $u_x = 1$ but $v_y = -1$.

## 2.3

**Show that $f(z) = \sin z$ satisfies the Cauchy–Riemann equations everywhere, and find $f'(z)$.**

**Method:** split into $u$ and $v$, find the four partial derivatives, compare. Then $f'(z) = u_x + i\,v_x$.

1. $\sin(x + iy) = \sin x\cos(iy) + \cos x\sin(iy) = \sin x\cosh y + i\cos x\sinh y$.
2. So $u = \sin x\cosh y$ and $v = \cos x\sinh y$.
3. $u_x = \cos x\cosh y$, $v_y = \cos x\cosh y$. So $u_x = v_y$ ✓.
4. $u_y = \sin x\sinh y$, $v_x = -\sin x\sinh y$. So $u_y = -v_x$ ✓.
5. The partial derivatives are continuous everywhere, so $f$ is analytic everywhere.
6. $f'(z) = u_x + i\,v_x = \cos x\cosh y - i\sin x\sinh y = \cos(x + iy)$.

**Answer:** C-R holds for all $z$, so $\sin z$ is analytic everywhere and $f'(z) = \cos z$.

## 2.4

**Show that $u = e^x(x\cos y - y\sin y)$ is harmonic. Find its harmonic conjugate $v$ and the analytic function $f(z) = u + iv$.**

**Method:** check $u_{xx} + u_{yy} = 0$, find $f$ by Milne–Thomson, then read off $v$.

1. $u_x = e^x(x\cos y - y\sin y + \cos y)$.
2. $u_{xx} = e^x(x\cos y - y\sin y + 2\cos y)$.
3. $u_y = e^x(-x\sin y - \sin y - y\cos y)$.
4. $u_{yy} = e^x(-x\cos y - 2\cos y + y\sin y)$.
5. $u_{xx} + u_{yy} = 0$, so $u$ is harmonic ✓.
6. Milne–Thomson: $f'(z) = u_x - i\,u_y$. Put $x = z$, $y = 0$: $u_x \to e^z(z + 1)$, $u_y \to 0$. So $f'(z) = (z + 1)e^z$.
7. Integrate (by parts): $\int (z + 1)e^z\,dz = (z + 1)e^z - e^z = ze^z$. So $f(z) = ze^z + C$.
8. Expand: $ze^z = (x + iy)e^x(\cos y + i\sin y) = e^x(x\cos y - y\sin y) + i\,e^x(x\sin y + y\cos y)$.

**Answer:** $v = e^x(x\sin y + y\cos y)$, $f(z) = ze^z + C$

✓ Check: $v_y = e^x(x\cos y + \cos y - y\sin y) = u_x$ and $v_x = e^x(x\sin y + \sin y + y\cos y) = -u_y$.

## 2.5

**Find the Taylor series of $f(z) = \dfrac{1}{z - 3}$ about $z = 1$, and its radius of convergence.**

**Method:** find $f^{(n)}(1)$, then $a_n = \dfrac{f^{(n)}(1)}{n!}$, then $R = \lim \left\lvert \dfrac{a_n}{a_{n+1}} \right\rvert$.

1. $f(z) = (z - 3)^{-1}$, $f'(z) = -(z - 3)^{-2}$, $f''(z) = 2(z - 3)^{-3}$. In general $f^{(n)}(z) = \dfrac{(-1)^n n!}{(z - 3)^{n+1}}$.
2. At $z = 1$: $f^{(n)}(1) = \dfrac{(-1)^n n!}{(-2)^{n+1}} = -\dfrac{n!}{2^{n+1}}$.
3. $a_n = \dfrac{f^{(n)}(1)}{n!} = -\dfrac{1}{2^{n+1}}$.
4. Series: $$\dfrac{1}{z - 3} = -\sum_{n=0}^{\infty} \dfrac{(z - 1)^n}{2^{n+1}} = -\dfrac{1}{2} - \dfrac{z - 1}{4} - \dfrac{(z - 1)^2}{8} - \cdots$$
5. $R = \lim \left\lvert \dfrac{2^{-(n+1)}}{2^{-(n+2)}} \right\rvert = 2$.

**Answer:** $\dfrac{1}{z - 3} = -\sum_{n=0}^{\infty} \dfrac{(z - 1)^n}{2^{n+1}}$, valid for $\lvert z - 1 \rvert < 2$

💡 $R = 2$ is the distance from the centre $z = 1$ to the singularity $z = 3$.

## 2.6

**Find the order of the zero of $f(z) = z(1 - \cos z)$ at $z = 0$ and at $z = 2\pi$.**

**Method:** differentiate until the derivative is not $0$ at the point.

1. $f'(z) = (1 - \cos z) + z\sin z$.
2. $f''(z) = 2\sin z + z\cos z$.
3. $f'''(z) = 3\cos z - z\sin z$.
4. At $z = 0$: $f(0) = 0$, $f'(0) = 0$, $f''(0) = 0$, $f'''(0) = 3 \ne 0$. So the order is 3.
5. At $z = 2\pi$: $f(2\pi) = 2\pi(1 - 1) = 0$, $f'(2\pi) = 0 + 2\pi\sin 2\pi = 0$, $f''(2\pi) = 0 + 2\pi\cos 2\pi = 2\pi \ne 0$. So the order is 2.

**Answer:** zero of order 3 at $z = 0$; zero of order 2 at $z = 2\pi$.

✓ Shortcut at $z = 0$: $z(1 - \cos z) = z\left(\dfrac{z^2}{2!} - \dfrac{z^4}{4!} + \cdots\right) = \dfrac{z^3}{2} - \dfrac{z^5}{24} + \cdots$. The lowest power is $z^3$.

## 2.7

**Classify the singularity of each function: (a) $\dfrac{1 - \cos z}{z^2}$ at $z = 0$; (b) $\dfrac{e^z}{(z - 1)^2(z + 2)}$; (c) $z^2 e^{1/z}$ at $z = 0$.**

**Method:** expand in a Laurent series, or use the pole limit test $\lim_{z \to c} (z - c)^n f(z)$ finite and non-zero.

1. (a) $\dfrac{1 - \cos z}{z^2} = \dfrac{1}{z^2}\left(\dfrac{z^2}{2!} - \dfrac{z^4}{4!} + \cdots\right) = \dfrac{1}{2} - \dfrac{z^2}{24} + \cdots$. No negative powers, and the limit is $\dfrac{1}{2}$. **Removable.**
2. (b) At $z = 1$: $\lim_{z \to 1} (z - 1)^2 f(z) = \dfrac{e}{3} \ne 0$. **Pole of order 2.**
3. (b) At $z = -2$: $\lim_{z \to -2} (z + 2) f(z) = \dfrac{e^{-2}}{9} \ne 0$. **Simple pole.**
4. (c) $z^2 e^{1/z} = z^2\left(1 + \dfrac{1}{z} + \dfrac{1}{2!\,z^2} + \dfrac{1}{3!\,z^3} + \cdots\right) = z^2 + z + \dfrac{1}{2} + \dfrac{1}{6z} + \dfrac{1}{24z^2} + \cdots$. Infinitely many negative powers. **Essential.**

**Answer:** (a) removable at $z = 0$; (b) pole of order 2 at $z = 1$, simple pole at $z = -2$; (c) essential at $z = 0$.

## 2.8

**Find the residues of $f(z) = \dfrac{z^2}{(z - 1)^2(z + 2)}$ at all its poles. Also find the residue of $z^2 e^{1/z}$ at $z = 0$.**

**Method:** simple pole: $\lim (z - z_0)f$. Order-2 pole: $\lim \dfrac{d}{dz}\left[(z - z_0)^2 f\right]$. Essential: read the $\dfrac{1}{z}$ coefficient from the Laurent series.

1. $z = -2$ is a simple pole: $$\operatorname{Res}(f, -2) = \lim_{z \to -2} \dfrac{z^2}{(z - 1)^2} = \dfrac{4}{9}$$
2. $z = 1$ is a pole of order 2. Let $g(z) = (z - 1)^2 f(z) = \dfrac{z^2}{z + 2}$.
3. $g'(z) = \dfrac{2z(z + 2) - z^2}{(z + 2)^2} = \dfrac{z^2 + 4z}{(z + 2)^2}$.
4. $\operatorname{Res}(f, 1) = \dfrac{1}{1!}\,g'(1) = \dfrac{1 + 4}{9} = \dfrac{5}{9}$.
5. For $z^2 e^{1/z}$: from 2.7(c), the Laurent series has the term $\dfrac{1}{3!}\cdot\dfrac{1}{z} = \dfrac{1}{6z}$.

**Answer:** $\operatorname{Res}(f, 1) = \dfrac{5}{9}$, $\operatorname{Res}(f, -2) = \dfrac{4}{9}$; $\operatorname{Res}(z^2 e^{1/z}, 0) = \dfrac{1}{6}$

✓ Check: $\dfrac{5}{9} + \dfrac{4}{9} = 1$. For a rational function whose top degree is one less than the bottom degree, the residues always add up to (leading coefficient on top) $\div$ (leading coefficient below), here $\dfrac{1}{1} = 1$.

## 2.9

**(a) Evaluate $\oint_{\lvert z \rvert = 2} \dfrac{z^2 + 1}{(z - 1)^2(z + 3)}\,dz$. (b) Evaluate $\int_{-\infty}^{\infty} \dfrac{dx}{(x^2 + 4)^2}$.**

**Method:** find the poles, keep the ones inside the contour (for a real integral: in the upper half-plane), add the residues, multiply by $2\pi i$.

1. (a) Poles: $z = 1$ (order 2) and $z = -3$. Since $\lvert -3 \rvert = 3 > 2$, only $z = 1$ is inside.
2. Let $g(z) = \dfrac{z^2 + 1}{z + 3}$. Then $g'(z) = \dfrac{2z(z + 3) - (z^2 + 1)}{(z + 3)^2}$.
3. $\operatorname{Res}(1) = g'(1) = \dfrac{2 \cdot 4 - 2}{16} = \dfrac{6}{16} = \dfrac{3}{8}$.
4. Integral $= 2\pi i \cdot \dfrac{3}{8} = \dfrac{3\pi i}{4}$.
5. (b) $\dfrac{1}{(z^2 + 4)^2} = \dfrac{1}{(z - 2i)^2(z + 2i)^2}$. In the upper half-plane there is only $z = 2i$, a pole of order 2.
6. $\operatorname{Res}(2i) = \dfrac{d}{dz}(z + 2i)^{-2}\Big\rvert_{z = 2i} = -2(4i)^{-3} = \dfrac{-2}{-64i} = \dfrac{1}{32i}$.
7. Integral $= 2\pi i \cdot \dfrac{1}{32i} = \dfrac{\pi}{16}$.

**Answer:** (a) $\dfrac{3\pi i}{4}$; (b) $\dfrac{\pi}{16}$
