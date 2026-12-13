## 3.1

**Find the term independent of $x$ in the expansion of $\left(2x^2 - \dfrac{1}{x}\right)^9$.**

**Method:** write the general term, collect the powers of $x$, set the power to $0$.

1. General term with $a = 2x^2$, $b = -\dfrac{1}{x}$, $n = 9$: $$T_{k+1} = \binom{9}{k} (2x^2)^{9-k} \left(-\dfrac{1}{x}\right)^{k}$$
2. Collect the parts: $$T_{k+1} = \binom{9}{k}\, 2^{9-k} (-1)^k\, x^{18 - 2k}\, x^{-k} = \binom{9}{k}\, 2^{9-k} (-1)^k\, x^{18 - 3k}$$
3. Independent of $x$: $18 - 3k = 0 \Rightarrow k = 6$. So it is the 7th term, $T_7$.
4. $$T_7 = \binom{9}{6}\, 2^{3}\, (-1)^6 = 84 \times 8 \times 1 = 672$$

⚠️ Do not forget $(-1)^k$. Here $k = 6$ is even, so the sign is $+$.

**Answer:** $T_7 = 672$

## 3.2

**Two fair dice are thrown. (a) Find the probability that the sum is a prime number. (b) Given that at least one die shows a six, find the probability that the sum is at least $10$.**

**Method:** count from the two-dice sum table for (a); for (b) count inside the reduced sample space.

1. $n(S) = 36$.
2. (a) Prime sums are $2, 3, 5, 7, 11$. Ways: $1 + 2 + 4 + 6 + 2 = 15$. $$P(\text{prime}) = \dfrac{15}{36} = \dfrac{5}{12}$$
3. (b) Let $B$ = "at least one six". No six: $5 \times 5 = 25$ outcomes, so $n(B) = 36 - 25 = 11$.
4. Let $A$ = "sum $\ge 10$". Outcomes in $A \cap B$: $(4,6), (6,4), (5,6), (6,5), (6,6)$, so $n(A \cap B) = 5$.
5. $$P(A \mid B) = \dfrac{n(A \cap B)}{n(B)} = \dfrac{5}{11}$$
6. ✓ Compare: without the condition, $P(A) = \dfrac{3 + 2 + 1}{36} = \dfrac{1}{6}$. Knowing a six appeared makes a large sum much more likely, so $A$ and $B$ are **not** independent.

**Answer:** (a) $\dfrac{5}{12}$ (b) $\dfrac{5}{11}$

## 3.3

**A discrete random variable has $P(X = x) = kx$ for $x = 1, 2, 3, 4$. Find $k$, $E(X)$, $\text{Var}(X)$ and $P(X \ge 3)$. Hence find the mean and variance of $Y = 2X + 3$.**

**Method:** total probability $= 1$, then $E(X)$, $E(X^2)$, and the linear rules.

1. $\sum p(x) = k(1 + 2 + 3 + 4) = 10k = 1 \Rightarrow k = \dfrac{1}{10}$.
2. pmf: $p(1) = 0.1$, $p(2) = 0.2$, $p(3) = 0.3$, $p(4) = 0.4$.
3. $$E(X) = \sum x\,p(x) = \dfrac{1(1) + 2(2) + 3(3) + 4(4)}{10} = \dfrac{30}{10} = 3$$
4. $$E(X^2) = \sum x^2 p(x) = \dfrac{1 + 8 + 27 + 64}{10} = \dfrac{100}{10} = 10$$
5. $\text{Var}(X) = E(X^2) - [E(X)]^2 = 10 - 9 = 1$.
6. $P(X \ge 3) = 0.3 + 0.4 = 0.7$.
7. $E(Y) = 2E(X) + 3 = 9$. $\text{Var}(Y) = 2^2\,\text{Var}(X) = 4$ (the $+3$ does not change the spread).

**Answer:** $k = \dfrac{1}{10}$, $E(X) = 3$, $\text{Var}(X) = 1$, $P(X \ge 3) = 0.7$, $E(Y) = 9$, $\text{Var}(Y) = 4$

## 3.4

**20% of the bulbs made by a factory are defective. A random sample of 6 bulbs is taken. Find the probability that (a) exactly 2 are defective, (b) at most 1 is defective, (c) at least 2 are defective. Also find the mean and variance of the number of defective bulbs.**

**Method:** fixed $n$, two outcomes, constant $p$, independent: binomial $B(6, 0.2)$.

1. $n = 6$, $p = 0.2$, $q = 0.8$. $$P(X = k) = \binom{6}{k} (0.2)^k (0.8)^{6-k}$$
2. (a) $$P(X = 2) = \binom{6}{2} (0.2)^2 (0.8)^4 = 15 \times 0.04 \times 0.4096 = 0.24576 \approx 0.2458$$
3. (b) $P(X = 0) = (0.8)^6 = 0.262144$ and $P(X = 1) = 6 (0.2)(0.8)^5 = 0.393216$. $$P(X \le 1) = 0.262144 + 0.393216 = 0.65536 \approx 0.6554$$
4. (c) Use the complement: $P(X \ge 2) = 1 - P(X \le 1) = 1 - 0.65536 = 0.34464 \approx 0.3446$.
5. Mean $= np = 6 \times 0.2 = 1.2$. Variance $= npq = 6 \times 0.2 \times 0.8 = 0.96$.

✓ Variance $0.96 <$ mean $1.2$, as it must be for a binomial.

**Answer:** (a) $0.2458$ (b) $0.6554$ (c) $0.3446$; mean $= 1.2$, variance $= 0.96$

## 3.5

**A 500-page book has 300 printing errors spread at random (Poisson). (a) Find $\lambda$, the mean number of errors per page, and state the variance. (b) Find the probability that a page has no error, exactly one error, and at least two errors. (c) Find the probability that 3 pages chosen together have no error at all.**

**Method:** $\lambda$ = average per interval; scale $\lambda$ when the interval changes.

1. (a) $\lambda = \dfrac{300}{500} = 0.6$ errors per page. For a Poisson variable, mean $=$ variance $= \lambda = 0.6$.
2. (b) $$P(X = k) = \dfrac{e^{-0.6}(0.6)^k}{k!}$$
3. $P(X = 0) = e^{-0.6} = 0.5488$.
4. $P(X = 1) = 0.6\,e^{-0.6} = 0.3293$.
5. $$P(X \ge 2) = 1 - P(X = 0) - P(X = 1) = 1 - 1.6\,e^{-0.6} = 1 - 0.8781 = 0.1219$$
6. (c) For 3 pages the interval is 3 times longer, so $\lambda' = 3 \times 0.6 = 1.8$. $$P(Y = 0) = e^{-1.8} = 0.1653$$
7. ✓ Same answer by independence of the pages: $(e^{-0.6})^3 = e^{-1.8}$.

⚠️ Do not use $\lambda = 0.6$ for 3 pages. The rate must match the interval asked.

**Answer:** (a) $\lambda = 0.6$, variance $= 0.6$ (b) $0.5488$, $0.3293$, $0.1219$ (c) $0.1653$

## 3.6

**The length of bolts made by a machine is normally distributed with mean $20$ mm and standard deviation $0.4$ mm. A bolt is rejected if it is shorter than $19.5$ mm or longer than $20.8$ mm. Find the percentage of bolts rejected. In a batch of 1000 bolts, about how many are rejected?**

**Method:** standardise both limits, find the accepted area, then use the complement.

1. $X \sim N(20, 0.4^2)$. Standardise with $Z = \dfrac{X - 20}{0.4}$.
2. $x = 19.5$: $z_1 = \dfrac{19.5 - 20}{0.4} = -1.25$. $x = 20.8$: $z_2 = \dfrac{20.8 - 20}{0.4} = 2$.
3. Accepted: $$P(19.5 < X < 20.8) = \Phi(2) - \Phi(-1.25) = 0.9772 - (1 - 0.8944) = 0.9772 - 0.1056 = 0.8716$$
4. Rejected: $1 - 0.8716 = 0.1284$, i.e. $12.84\%$.
5. In 1000 bolts: $1000 \times 0.1284 = 128.4 \approx 128$ bolts.

✓ Check the two tails separately: $P(Z < -1.25) = 0.1056$ and $P(Z > 2) = 0.0228$; $0.1056 + 0.0228 = 0.1284$.

**Answer:** $12.84\%$ rejected, about $128$ bolts out of 1000
