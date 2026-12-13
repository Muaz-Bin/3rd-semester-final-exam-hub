## 3.1

### EN
- Binomial theorem: $(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k$, with $\binom{n}{k} = \frac{n!}{k!(n-k)!}$.
- General term: $T_{k+1} = \binom{n}{k} a^{n-k} b^k$. There are $n + 1$ terms.
- Coefficient of $x^r$: collect the power of $x$ in $T_{k+1}$, set it to $r$ (or $0$ for "independent of $x$"), solve for $k$.
- Sum of coefficients: $\sum_{k=0}^{n} \binom{n}{k} = 2^n$.
- ⚠️ In $(a - b)^n$ each term has $(-1)^k$.

### BN
- Binomial theorem: $(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k$, যেখানে $\binom{n}{k} = \frac{n!}{k!(n-k)!}$।
- General term: $T_{k+1} = \binom{n}{k} a^{n-k} b^k$। মোট $n + 1$ টা term থাকে।
- $x^r$ এর coefficient: $T_{k+1}$ এ $x$ এর power এক করো, সেটা $r$ (বা "independent of $x$" হলে $0$) ধরে $k$ বের করো।
- সব coefficient এর যোগফল: $\sum_{k=0}^{n} \binom{n}{k} = 2^n$।
- ⚠️ $(a - b)^n$ এ প্রতিটা term এ $(-1)^k$ থাকবে, sign ভুল করো না।

## 3.2

### EN
- One die: $n(S) = 6$. Two dice: $n(S) = 36$ ordered pairs.
- $P(A) = \frac{n(A)}{n(S)}$, $P(A^c) = 1 - P(A)$, $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.
- Conditional: $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$; with dice, count inside $B$ only.
- Independent: $P(A \cap B) = P(A)P(B)$. Separate throws are independent.
- Two-dice sums: ways $= 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1$ for sums $2$ to $12$; $P(7) = \frac{1}{6}$ is the largest.
- "At least one six" in $n$ throws $= 1 - \left(\frac{5}{6}\right)^n$.

### BN
- একটা die: $n(S) = 6$। দুইটা dice: $n(S) = 36$ টা ordered pair।
- $P(A) = \frac{n(A)}{n(S)}$, $P(A^c) = 1 - P(A)$, $P(A \cup B) = P(A) + P(B) - P(A \cap B)$।
- Conditional: $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$; dice এর ক্ষেত্রে শুধু $B$ এর ভিতরে count করো।
- Independent হলে: $P(A \cap B) = P(A)P(B)$। আলাদা আলাদা throw সবসময় independent।
- দুই dice এর sum: $2$ থেকে $12$ পর্যন্ত ways $= 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1$; $P(7) = \frac{1}{6}$ সবচেয়ে বেশি।
- $n$ বার throw এ "অন্তত একটা six" $= 1 - \left(\frac{5}{6}\right)^n$।

## 3.3

### EN
- Discrete: pmf with $\sum p(x) = 1$. Continuous: pdf with $\int f(x)\,dx = 1$.
- $E(X) = \sum x\,p(x)$ or $\int x f(x)\,dx$.
- $\text{Var}(X) = E(X^2) - [E(X)]^2$; find unknown $k$ from total probability $= 1$ first.
- $E(aX + b) = aE(X) + b$, $\text{Var}(aX + b) = a^2\,\text{Var}(X)$.
- Fair die: $E = 3.5$, $\text{Var} = \frac{35}{12}$.

### BN
- Discrete হলে pmf, $\sum p(x) = 1$। Continuous হলে pdf, $\int f(x)\,dx = 1$।
- $E(X) = \sum x\,p(x)$ অথবা $\int x f(x)\,dx$।
- $\text{Var}(X) = E(X^2) - [E(X)]^2$; আগে total probability $= 1$ দিয়ে unknown $k$ বের করো।
- $E(aX + b) = aE(X) + b$, $\text{Var}(aX + b) = a^2\,\text{Var}(X)$।
- Fair die: $E = 3.5$, $\text{Var} = \frac{35}{12}$।

## 3.4

### EN
- Use when: fixed $n$ trials, two outcomes, constant $p$, independent trials.
- $P(X = k) = \binom{n}{k} p^k q^{n-k}$, $q = 1 - p$.
- Mean $= np$, variance $= npq$ (always variance $<$ mean).
- "At least one": $P(X \ge 1) = 1 - q^n$.
- Class answers: 3 heads in 10 tosses $= \frac{120}{1024} \approx 0.1172$; two sixes in 5 rolls $= \frac{1250}{7776} \approx 0.1608$.

### BN
- কখন use করবে: fixed $n$ টা trial, দুইটা outcome, $p$ constant, trial গুলো independent।
- $P(X = k) = \binom{n}{k} p^k q^{n-k}$, $q = 1 - p$।
- Mean $= np$, variance $= npq$ (variance সবসময় mean এর চেয়ে ছোট)।
- "অন্তত একটা": $P(X \ge 1) = 1 - q^n$।
- Class এর answer: 10 বার toss এ 3 টা head $= \frac{120}{1024} \approx 0.1172$; 5 বার roll এ দুইটা six $= \frac{1250}{7776} \approx 0.1608$।

## 3.5

### EN
- ⭐⭐ Big question. Poisson: events in a fixed interval, independent, constant average rate $\lambda$.
- $P(X = k) = \dfrac{e^{-\lambda}\lambda^k}{k!}$, $k = 0, 1, 2, \dots$; mean $=$ variance $= \lambda$.
- Mean proof: $\frac{k}{k!} = \frac{1}{(k-1)!}$ gives $\lambda e^{-\lambda} e^{\lambda} = \lambda$.
- Variance proof: $E[X(X-1)] = \lambda^2$, so $\text{Var} = \lambda^2 + \lambda - \lambda^2 = \lambda$.
- Limit of binomial: $n \to \infty$, $p \to 0$, $np = \lambda$; key step $\left(1 - \frac{\lambda}{n}\right)^n \to e^{-\lambda}$.
- Scale $\lambda$ with the interval; $\lambda = 2$: $P(0) = 0.1353$, $P(X \le 2) = 0.6767$.

### BN
- ⭐⭐ Big question। Poisson: fixed interval এ event, independent, constant average rate $\lambda$।
- $P(X = k) = \dfrac{e^{-\lambda}\lambda^k}{k!}$, $k = 0, 1, 2, \dots$; mean $=$ variance $= \lambda$।
- Mean proof: $\frac{k}{k!} = \frac{1}{(k-1)!}$ বসালে $\lambda e^{-\lambda} e^{\lambda} = \lambda$ আসে।
- Variance proof: $E[X(X-1)] = \lambda^2$, তাই $\text{Var} = \lambda^2 + \lambda - \lambda^2 = \lambda$।
- Binomial এর limit: $n \to \infty$, $p \to 0$, $np = \lambda$; main step $\left(1 - \frac{\lambda}{n}\right)^n \to e^{-\lambda}$।
- Interval বদলালে $\lambda$ ও scale করো; $\lambda = 2$ হলে $P(0) = 0.1353$, $P(X \le 2) = 0.6767$।

## 3.6

### EN
- pdf: $f(x) = \dfrac{1}{\sigma\sqrt{2\pi}} e^{-\frac{(x-\mu)^2}{2\sigma^2}}$; bell-shaped, symmetric, mean $=$ median $=$ mode $= \mu$.
- Standardise: $Z = \dfrac{X - \mu}{\sigma} \sim N(0, 1)$, then use $\Phi(z)$.
- $P(Z > a) = 1 - \Phi(a)$, $P(Z < -a) = 1 - \Phi(a)$, $P(-a < Z < a) = 2\Phi(a) - 1$.
- Empirical rule: $68.27\%$, $95.45\%$, $99.73\%$ within $1\sigma$, $2\sigma$, $3\sigma$.
- Class answer: $N(50, 10^2)$ gives $P(40 < X < 60) = 0.6826$, $P(X > 70) = 0.0228$.

### BN
- pdf: $f(x) = \dfrac{1}{\sigma\sqrt{2\pi}} e^{-\frac{(x-\mu)^2}{2\sigma^2}}$; bell-shaped, symmetric, mean $=$ median $=$ mode $= \mu$।
- Standardise করো: $Z = \dfrac{X - \mu}{\sigma} \sim N(0, 1)$, তারপর table থেকে $\Phi(z)$।
- $P(Z > a) = 1 - \Phi(a)$, $P(Z < -a) = 1 - \Phi(a)$, $P(-a < Z < a) = 2\Phi(a) - 1$।
- Empirical rule: $1\sigma$, $2\sigma$, $3\sigma$ এর মধ্যে যথাক্রমে $68.27\%$, $95.45\%$, $99.73\%$।
- Class এর answer: $N(50, 10^2)$ এ $P(40 < X < 60) = 0.6826$, $P(X > 70) = 0.0228$।
