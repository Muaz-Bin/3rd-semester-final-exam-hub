# Model Answers: Set C (Statistics) and Set D Q4–Q6

## C1

**Q.** Find the coefficient of $x^3$ in the expansion of $(1 + 2x)^5$.

**Method:** use the general term of the binomial theorem.

1. Formula for the general term of $(a + b)^n$:
$$T_{k+1} = \binom{n}{k} a^{n-k} b^{k}$$
2. Here $a = 1$, $b = 2x$, $n = 5$:
$$T_{k+1} = \binom{5}{k} (1)^{5-k} (2x)^{k} = \binom{5}{k} 2^{k} x^{k}$$
3. We need $x^3$, so $k = 3$:
$$T_4 = \binom{5}{3} 2^{3} x^{3} = 10 \times 8 \, x^{3} = 80x^{3}$$

⚠️ Do not forget to raise the 2 to the power too: $(2x)^3 = 8x^3$, not $2x^3$.

**Answer:** the coefficient of $x^3$ is $80$.

## C2

**Q.** Two dice are thrown. Find $P(\text{sum} = 7)$ and $P(\text{sum} = 8)$.

**Method:** count favourable outcomes out of the 36 equally likely outcomes.

1. Sample space: each die has 6 faces, so
$$n(S) = 6 \times 6 = 36$$
2. Sum $= 7$: the pairs are $(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)$. That is 6 outcomes.
$$P(\text{sum} = 7) = \dfrac{6}{36} = \dfrac{1}{6}$$
3. Sum $= 8$: the pairs are $(2,6), (3,5), (4,4), (5,3), (6,2)$. That is 5 outcomes.
$$P(\text{sum} = 8) = \dfrac{5}{36}$$

💡 $(4,4)$ is counted once only. That is why 8 has 5 ways, not 6.

**Answer:** $P(\text{sum} = 7) = \dfrac{1}{6}$ and $P(\text{sum} = 8) = \dfrac{5}{36}$.

## C3

**Q.** Find the mean and variance of the score on one fair die.

**Method:** $X$ takes the values $1, 2, \dots, 6$, each with $p(x) = \frac{1}{6}$.

1. Check it is a pmf:
$$\sum p(x) = 6 \times \dfrac{1}{6} = 1 \ ✓$$
2. Mean:
$$E(X) = \sum x\,p(x) = \dfrac{1 + 2 + 3 + 4 + 5 + 6}{6} = \dfrac{21}{6} = 3.5$$
3. Second moment:
$$E(X^2) = \sum x^2 p(x) = \dfrac{1 + 4 + 9 + 16 + 25 + 36}{6} = \dfrac{91}{6}$$
4. Variance:
$$\text{Var}(X) = E(X^2) - [E(X)]^2 = \dfrac{91}{6} - \left(\dfrac{7}{2}\right)^2 = \dfrac{182}{12} - \dfrac{147}{12} = \dfrac{35}{12}$$

⚠️ $\text{Var}(X) = E(X^2) - [E(X)]^2$, not $E(X^2) - E(X)$.

**Answer:** $E(X) = 3.5$ and $\text{Var}(X) = \dfrac{35}{12} \approx 2.9167$.

## C4

**Q.** A fair coin is tossed 10 times. Find the probability of exactly 3 heads.

**Method:** binomial distribution. Fixed $n$ trials, two outcomes, constant $p$, independent trials.

1. Formula:
$$P(X = k) = \binom{n}{k} p^{k} q^{n-k}$$
2. Here $n = 10$, $k = 3$, $p = \frac{1}{2}$, $q = 1 - p = \frac{1}{2}$.
3. Substitute:
$$P(X = 3) = \binom{10}{3} \left(\dfrac{1}{2}\right)^{3} \left(\dfrac{1}{2}\right)^{7} = \dfrac{120}{2^{10}}$$
4. Since $\binom{10}{3} = \dfrac{10 \cdot 9 \cdot 8}{3 \cdot 2 \cdot 1} = 120$:
$$P(X = 3) = \dfrac{120}{1024} = \dfrac{15}{128} \approx 0.1172$$

**Answer:** $P(X = 3) = \dfrac{120}{1024} \approx 0.1172$.

## C5

**Q.** A die is rolled 5 times. Find the probability of exactly two sixes.

**Method:** binomial. "Success" = a six.

1. Formula:
$$P(X = k) = \binom{n}{k} p^{k} q^{n-k}$$
2. Here $n = 5$, $k = 2$, $p = \frac{1}{6}$, $q = \frac{5}{6}$.
3. Substitute:
$$P(X = 2) = \binom{5}{2} \left(\dfrac{1}{6}\right)^{2} \left(\dfrac{5}{6}\right)^{3} = 10 \times \dfrac{1}{36} \times \dfrac{125}{216}$$
4. Simplify:
$$P(X = 2) = \dfrac{1250}{7776} = \dfrac{625}{3888} \approx 0.1608$$

**Answer:** $P(X = 2) = \dfrac{1250}{7776} \approx 0.1608$.

## C6

**Q. (Big question)** Define the Poisson distribution. Show that its mean and variance are both equal to $\lambda$.

### 1. Definition
A discrete random variable $X$ has a **Poisson distribution** with parameter $\lambda > 0$ if
$$P(X = k) = \dfrac{e^{-\lambda} \lambda^{k}}{k!}, \quad k = 0, 1, 2, \dots$$
It counts the number of events in a fixed interval (of time, length, area), where events happen independently at an average rate $\lambda$. We write $X \sim \text{Poisson}(\lambda)$.

### 2. When Poisson applies
- Events happen **one at a time** and **independently**.
- The **average rate** $\lambda$ is constant over the interval.
- Two events cannot happen at exactly the same instant.
- It is the limit of the binomial when $n \to \infty$, $p \to 0$ and $np = \lambda$ stays fixed (rare events).

Examples: calls per minute at a switchboard, misprints per page, defective items in a large batch.

### 3. Check that it is a pmf
Every $P(X = k) \ge 0$. Use the series $e^{\lambda} = \sum_{k=0}^{\infty} \frac{\lambda^k}{k!}$:
$$\sum_{k=0}^{\infty} \dfrac{e^{-\lambda} \lambda^{k}}{k!} = e^{-\lambda} \sum_{k=0}^{\infty} \dfrac{\lambda^{k}}{k!} = e^{-\lambda} e^{\lambda} = 1 \ ✓$$

### 4. Proof that the mean is $\lambda$
1. Definition of the mean:
$$E(X) = \sum_{k=0}^{\infty} k \cdot \dfrac{e^{-\lambda} \lambda^{k}}{k!}$$
2. The $k = 0$ term is zero, and $\frac{k}{k!} = \frac{1}{(k-1)!}$:
$$E(X) = e^{-\lambda} \sum_{k=1}^{\infty} \dfrac{\lambda^{k}}{(k-1)!}$$
3. Take one $\lambda$ out:
$$E(X) = \lambda e^{-\lambda} \sum_{k=1}^{\infty} \dfrac{\lambda^{k-1}}{(k-1)!}$$
4. Put $j = k - 1$. The sum is the series for $e^{\lambda}$:
$$E(X) = \lambda e^{-\lambda} \sum_{j=0}^{\infty} \dfrac{\lambda^{j}}{j!} = \lambda e^{-\lambda} e^{\lambda} = \lambda$$

### 5. Proof that the variance is $\lambda$
💡 Trick: find $E[X(X-1)]$ first, because $k(k-1)$ cancels nicely with $k!$.

1. Definition:
$$E[X(X-1)] = \sum_{k=0}^{\infty} k(k-1) \dfrac{e^{-\lambda} \lambda^{k}}{k!}$$
2. The $k = 0$ and $k = 1$ terms are zero, and $\frac{k(k-1)}{k!} = \frac{1}{(k-2)!}$:
$$E[X(X-1)] = e^{-\lambda} \sum_{k=2}^{\infty} \dfrac{\lambda^{k}}{(k-2)!} = \lambda^{2} e^{-\lambda} \sum_{k=2}^{\infty} \dfrac{\lambda^{k-2}}{(k-2)!}$$
3. Put $j = k - 2$:
$$E[X(X-1)] = \lambda^{2} e^{-\lambda} \sum_{j=0}^{\infty} \dfrac{\lambda^{j}}{j!} = \lambda^{2} e^{-\lambda} e^{\lambda} = \lambda^{2}$$
4. So the second moment is:
$$E(X^2) = E[X(X-1)] + E(X) = \lambda^{2} + \lambda$$
5. Variance:
$$\text{Var}(X) = E(X^2) - [E(X)]^2 = \lambda^{2} + \lambda - \lambda^{2} = \lambda$$

✓ Mean $=$ variance $= \lambda$. This is the special property of the Poisson distribution.

**Answer:** $P(X = k) = \dfrac{e^{-\lambda}\lambda^k}{k!}$, and $E(X) = \text{Var}(X) = \lambda$.

## C7

**Q.** Calls arrive at a rate of $\lambda = 2$ per minute. Find $P(\text{no call})$ and $P(\text{at most 2 calls})$ in one minute.

**Method:** $X \sim \text{Poisson}(2)$, where $X$ = calls in one minute.

1. Formula:
$$P(X = k) = \dfrac{e^{-\lambda} \lambda^{k}}{k!}$$
2. No call ($k = 0$):
$$P(X = 0) = \dfrac{e^{-2} 2^{0}}{0!} = e^{-2} \approx 0.1353$$
3. One call and two calls:
$$P(X = 1) = \dfrac{e^{-2} 2^{1}}{1!} = 2e^{-2}, \qquad P(X = 2) = \dfrac{e^{-2} 2^{2}}{2!} = 2e^{-2}$$
4. At most 2 calls:
$$P(X \le 2) = e^{-2} + 2e^{-2} + 2e^{-2} = 5e^{-2} \approx 5 \times 0.135335 = 0.6767$$

⚠️ "At most 2" means $0, 1, 2$. Do not forget $k = 0$.

**Answer:** $P(X = 0) = e^{-2} \approx 0.1353$ and $P(X \le 2) = 5e^{-2} \approx 0.6767$.

## C8

**Q.** 2% of the items made by a machine are defective. In a sample of 100 items, use the Poisson approximation to find the probability that none are defective.

**Method:** $n$ is large and $p$ is small, so binomial $\approx$ Poisson with $\lambda = np$.

1. Find $\lambda$:
$$\lambda = np = 100 \times 0.02 = 2$$
2. Poisson formula with $k = 0$:
$$P(X = 0) = \dfrac{e^{-\lambda} \lambda^{0}}{0!} = e^{-2}$$
3. Value:
$$P(X = 0) = e^{-2} \approx 0.1353$$

💡 The exact binomial value is $(0.98)^{100} \approx 0.1326$, so the approximation is close.

**Answer:** $P(\text{none defective}) = e^{-2} \approx 0.1353$.

## C9

**Q.** Show that the Poisson distribution is a limiting case of the binomial distribution.

**Conditions:** $n \to \infty$, $p \to 0$, and $np = \lambda$ stays fixed (finite). So $p = \dfrac{\lambda}{n}$.

1. Start from the binomial pmf:
$$P(X = k) = \binom{n}{k} p^{k} (1 - p)^{n-k} = \dfrac{n!}{k!\,(n-k)!} p^{k} (1-p)^{n-k}$$
2. Put $p = \dfrac{\lambda}{n}$:
$$P(X = k) = \dfrac{n(n-1)(n-2)\cdots(n-k+1)}{k!} \cdot \dfrac{\lambda^{k}}{n^{k}} \left(1 - \dfrac{\lambda}{n}\right)^{n-k}$$
3. Share the $n^k$ among the $k$ factors on top:
$$P(X = k) = \dfrac{\lambda^{k}}{k!} \cdot \dfrac{n}{n} \cdot \dfrac{n-1}{n} \cdots \dfrac{n-k+1}{n} \cdot \left(1 - \dfrac{\lambda}{n}\right)^{n} \left(1 - \dfrac{\lambda}{n}\right)^{-k}$$
4. Rewrite the fractions:
$$P(X = k) = \dfrac{\lambda^{k}}{k!} \cdot 1 \cdot \left(1 - \dfrac{1}{n}\right) \left(1 - \dfrac{2}{n}\right) \cdots \left(1 - \dfrac{k-1}{n}\right) \cdot \left(1 - \dfrac{\lambda}{n}\right)^{n} \left(1 - \dfrac{\lambda}{n}\right)^{-k}$$
5. Let $n \to \infty$ ($k$ and $\lambda$ are fixed). Each bracket $\left(1 - \frac{r}{n}\right) \to 1$, and there are only $k - 1$ of them:
$$\lim_{n \to \infty} \left(1 - \dfrac{1}{n}\right) \cdots \left(1 - \dfrac{k-1}{n}\right) = 1$$
6. The power $-k$ is fixed, so:
$$\lim_{n \to \infty} \left(1 - \dfrac{\lambda}{n}\right)^{-k} = 1^{-k} = 1$$
7. **Key limit.** Show $\left(1 - \frac{\lambda}{n}\right)^{n} \to e^{-\lambda}$. Take logs and put $t = \frac{\lambda}{n} \to 0$:
$$\ln\left(1 - \dfrac{\lambda}{n}\right)^{n} = n \ln\left(1 - \dfrac{\lambda}{n}\right) = -\lambda \cdot \dfrac{\ln(1 - t)}{-t}$$
8. Since $\ln(1 - t) = -t - \frac{t^2}{2} - \cdots$, we get $\dfrac{\ln(1-t)}{-t} \to 1$ as $t \to 0$. So:
$$\lim_{n \to \infty} n \ln\left(1 - \dfrac{\lambda}{n}\right) = -\lambda \ \Rightarrow \ \lim_{n \to \infty} \left(1 - \dfrac{\lambda}{n}\right)^{n} = e^{-\lambda}$$
(This is the standard limit $\lim_{n \to \infty} \left(1 + \frac{x}{n}\right)^{n} = e^{x}$ with $x = -\lambda$.)
9. Put the limits together:
$$\lim_{n \to \infty} P(X = k) = \dfrac{\lambda^{k}}{k!} \cdot 1 \cdot e^{-\lambda} \cdot 1 = \dfrac{e^{-\lambda} \lambda^{k}}{k!}, \quad k = 0, 1, 2, \dots$$

✓ This is exactly the Poisson pmf with parameter $\lambda = np$.

**Answer:** as $n \to \infty$, $p \to 0$ with $np = \lambda$, $\binom{n}{k} p^k q^{n-k} \to \dfrac{e^{-\lambda}\lambda^k}{k!}$, so Poisson is the limit of the binomial.

## C10

**Q.** $X \sim N(50, 10^2)$. Find $P(40 < X < 60)$ and $P(X > 70)$.

**Method:** standardise with $Z = \dfrac{X - \mu}{\sigma}$, then use the normal table. Here $\mu = 50$, $\sigma = 10$.

Table values used: $\Phi(1) = 0.8413$, $\Phi(2) = 0.9772$.

**Part 1: $P(40 < X < 60)$**
1. Standardise both ends:
$$z_1 = \dfrac{40 - 50}{10} = -1, \qquad z_2 = \dfrac{60 - 50}{10} = 1$$
2. Use symmetry, $\Phi(-z) = 1 - \Phi(z)$:
$$P(-1 < Z < 1) = \Phi(1) - \Phi(-1) = 2\Phi(1) - 1$$
3. Substitute:
$$P(40 < X < 60) = 2(0.8413) - 1 = 0.6826$$

**Part 2: $P(X > 70)$**
1. Standardise:
$$z = \dfrac{70 - 50}{10} = 2$$
2. Use the complement:
$$P(X > 70) = P(Z > 2) = 1 - \Phi(2) = 1 - 0.9772 = 0.0228$$

✓ Matches the empirical rule: about 68% within $1\sigma$, and about 2.3% above $2\sigma$.

**Answer:** $P(40 < X < 60) = 0.6826$ and $P(X > 70) = 0.0228$.

## C11

**Q.** An urn contains 4 red and 6 black balls. Three balls are drawn at random one by one without replacement. Let $X$ be the number of red balls drawn. Find the probability distribution of $X$. Why is this not a binomial distribution?

**Why not binomial:** the balls are drawn **without replacement**, so after each draw the urn changes. The probability of red is not the same on every draw and the draws are not independent. The teacher's remark (class note): "not binomial, because a selection process comes in, so hypergeometric".

**Method:** hypergeometric with $N = 10$, $K = 4$ red, $N - K = 6$ black, $n = 3$:
$$P(X = x) = \dfrac{{}^4C_x \cdot {}^6C_{3-x}}{{}^{10}C_3}, \qquad x = 0, 1, 2, 3$$

1. Total ways to choose 3 balls from 10:
$${}^{10}C_3 = \dfrac{10!}{3!\,(10-3)!} = 120$$
2. $x = 0$: $P(X = 0) = \dfrac{{}^4C_0 \cdot {}^6C_3}{120} = \dfrac{1 \cdot 20}{120} = \dfrac{1}{6}$
3. $x = 1$: $P(X = 1) = \dfrac{{}^4C_1 \cdot {}^6C_2}{120} = \dfrac{4 \cdot 15}{120} = \dfrac{1}{2}$
4. $x = 2$: $P(X = 2) = \dfrac{{}^4C_2 \cdot {}^6C_1}{120} = \dfrac{6 \cdot 6}{120} = \dfrac{3}{10}$
5. $x = 3$: $P(X = 3) = \dfrac{{}^4C_3 \cdot {}^6C_0}{120} = \dfrac{4 \cdot 1}{120} = \dfrac{1}{30}$

| $x$ | $0$ | $1$ | $2$ | $3$ |
|---|---|---|---|---|
| $P(X = x)$ | $\frac{1}{6}$ | $\frac{1}{2}$ | $\frac{3}{10}$ | $\frac{1}{30}$ |

✓ $\dfrac{20 + 60 + 36 + 4}{120} = 1$. ✓ Mean $= \dfrac{nK}{N} = \dfrac{3 \cdot 4}{10} = 1.2$, and $0 \cdot \frac{1}{6} + 1 \cdot \frac{1}{2} + 2 \cdot \frac{3}{10} + 3 \cdot \frac{1}{30} = 1.2$.

**Answer:** $P(X = 0) = \dfrac{1}{6}$, $P(X = 1) = \dfrac{1}{2}$, $P(X = 2) = \dfrac{3}{10}$, $P(X = 3) = \dfrac{1}{30}$ (hypergeometric, because the draws are without replacement).

## C12

**Q.** A company estimates the first-year net profit on a new product as Rs. 3 million if "successful", Rs. 1 million if "moderately successful" and a loss of Rs. 1 million if "unsuccessful", with probabilities $0.25$, $0.40$ and $0.35$. Find the expected value, the variance and the standard deviation of the first-year net profit. Also find the expected net profit if there is a fixed cost of Rs. 0.2 million.

**Method:** let $X$ = first-year net profit (Rs. million). Use $E(X) = \sum x\,p(x)$, $\text{Var}(X) = E(X^2) - [E(X)]^2$, and the property $E(X - c) = E(X) - c$.

| $x$ | $3$ | $1$ | $-1$ |
|---|---|---|---|
| $p(x)$ | $0.25$ | $0.40$ | $0.35$ |

1. ✓ $0.25 + 0.40 + 0.35 = 1$.
2. Expected value:
$$E(X) = 3(0.25) + 1(0.40) + (-1)(0.35) = 0.75 + 0.40 - 0.35 = 0.8$$
3. Second moment:
$$E(X^2) = 3^2(0.25) + 1^2(0.40) + (-1)^2(0.35) = 2.25 + 0.40 + 0.35 = 3$$
4. Variance:
$$\text{Var}(X) = E(X^2) - [E(X)]^2 = 3 - (0.8)^2 = 3 - 0.64 = 2.36$$
5. Standard deviation:
$$SD = \sqrt{2.36} \approx 1.54$$
6. With the fixed cost (property $E(X - c) = E(X) - c$):
$$E(X - 0.2) = E(X) - 0.2 = 0.8 - 0.2 = 0.6$$

💡 The fixed cost does not change the spread: $\text{Var}(X - 0.2) = \text{Var}(X)$.

**Answer:** $E(X) = 0.8$ million, $\text{Var}(X) = 2.36$, $SD \approx 1.54$ million; with the fixed cost, expected net profit $= 0.6$ million.

## C13

**Q.** $X \sim N(500, 50^2)$ is the daily water consumption (litres). Find $P(X > 575)$.

**Method:** standardise with $Z = \dfrac{X - \mu}{\sigma}$, then use the normal table. Here $\mu = 500$, $\sigma = 50$.

Table value used: $\Phi(1.5) = 0.9332$.

1. Standardise:
$$z = \dfrac{575 - 500}{50} = \dfrac{75}{50} = 1.5$$
2. Use the complement (area to the right):
$$P(X > 575) = P(Z > 1.5) = 1 - \Phi(1.5) = 1 - 0.9332 = 0.0668$$

⚠️ The class note puts $x = 575$ into the pdf formula. That gives $f(575) \approx 0.0026$, the **height** of the curve, not a probability. For a continuous variable $P(X = a) = 0$; a probability is an area, read from the Z table.

✓ $575$ is $1.5\sigma$ above the mean, so the tail must be smaller than $0.1587$ (the area above $1\sigma$).

**Answer:** $P(X > 575) = 0.0668$, about $6.68\%$ of days.

## D4

**Q.** Two dice are thrown. a) Find $P(\text{sum} \ge 10)$. b) Find $P(\text{doubles})$. c) A die is thrown 4 times. Find the probability of getting at least one six.

**(a) $P(\text{sum} \ge 10)$**
1. Total outcomes: $n(S) = 36$.
2. Favourable outcomes:
   - sum 10: $(4,6), (5,5), (6,4)$ → 3 ways
   - sum 11: $(5,6), (6,5)$ → 2 ways
   - sum 12: $(6,6)$ → 1 way
3. Total favourable $= 3 + 2 + 1 = 6$:
$$P(\text{sum} \ge 10) = \dfrac{6}{36} = \dfrac{1}{6}$$

**(b) $P(\text{doubles})$**
1. Doubles: $(1,1), (2,2), (3,3), (4,4), (5,5), (6,6)$ → 6 ways.
2. So:
$$P(\text{doubles}) = \dfrac{6}{36} = \dfrac{1}{6}$$

**(c) At least one six in 4 throws**
💡 "At least one" → use the complement: $P(\text{at least one}) = 1 - P(\text{none})$.
1. On one throw, $P(\text{not a six}) = \frac{5}{6}$. The throws are independent:
$$P(\text{no six in 4 throws}) = \left(\dfrac{5}{6}\right)^{4} = \dfrac{625}{1296}$$
2. Complement:
$$P(\text{at least one six}) = 1 - \left(\dfrac{5}{6}\right)^{4} = 1 - \dfrac{625}{1296} = \dfrac{671}{1296} \approx 0.5177$$

⚠️ Adding $\frac{1}{6} + \frac{1}{6} + \frac{1}{6} + \frac{1}{6} = \frac{4}{6}$ is wrong. The events overlap.

**Answer:** (a) $\dfrac{6}{36} = \dfrac{1}{6}$ (b) $\dfrac{1}{6}$ (c) $1 - \left(\dfrac{5}{6}\right)^4 = \dfrac{671}{1296} \approx 0.5177$.

## D5

**Q. (Big λ question)** A switchboard receives on average 3 calls per minute, following a Poisson distribution. a) Find $P(X = 0)$, $P(X = 2)$ and $P(X \ge 2)$. b) State the mean and variance, and prove that the variance equals $\lambda$.

### (a) Probabilities
$X$ = calls in one minute, so $X \sim \text{Poisson}(\lambda = 3)$.

1. Formula:
$$P(X = k) = \dfrac{e^{-\lambda} \lambda^{k}}{k!}$$
2. $P(X = 0)$:
$$P(X = 0) = \dfrac{e^{-3} 3^{0}}{0!} = e^{-3} \approx 0.0498$$
3. $P(X = 2)$:
$$P(X = 2) = \dfrac{e^{-3} 3^{2}}{2!} = \dfrac{9}{2} e^{-3} \approx 0.2240$$
4. $P(X \ge 2)$, by the complement. First $P(X = 1)$:
$$P(X = 1) = \dfrac{e^{-3} 3^{1}}{1!} = 3e^{-3}$$
5. Then:
$$P(X \ge 2) = 1 - [P(X = 0) + P(X = 1)] = 1 - (e^{-3} + 3e^{-3}) = 1 - 4e^{-3} \approx 0.8009$$

⚠️ $P(X \ge 2)$ has infinitely many terms, so always use $1 - P(X \le 1)$.

### (b) Mean, variance and proof
**Definition and conditions.** $X \sim \text{Poisson}(\lambda)$ if $P(X = k) = \frac{e^{-\lambda}\lambda^k}{k!}$, $k = 0, 1, 2, \dots$ It counts events in a fixed interval, where events happen one at a time, independently, at a constant average rate $\lambda$. It is the limit of the binomial with $n \to \infty$, $p \to 0$, $np = \lambda$.

**State:** for this switchboard,
$$E(X) = \lambda = 3, \qquad \text{Var}(X) = \lambda = 3$$

**Check $\sum p = 1$:**
$$\sum_{k=0}^{\infty} \dfrac{e^{-\lambda} \lambda^{k}}{k!} = e^{-\lambda} \sum_{k=0}^{\infty} \dfrac{\lambda^{k}}{k!} = e^{-\lambda} e^{\lambda} = 1 \ ✓$$

**Proof that the mean is $\lambda$:**
1. Definition (the $k = 0$ term is zero, and $\frac{k}{k!} = \frac{1}{(k-1)!}$):
$$E(X) = \sum_{k=0}^{\infty} k \dfrac{e^{-\lambda} \lambda^{k}}{k!} = \lambda e^{-\lambda} \sum_{k=1}^{\infty} \dfrac{\lambda^{k-1}}{(k-1)!}$$
2. Put $j = k - 1$:
$$E(X) = \lambda e^{-\lambda} \sum_{j=0}^{\infty} \dfrac{\lambda^{j}}{j!} = \lambda e^{-\lambda} e^{\lambda} = \lambda$$

**Proof that the variance is $\lambda$:**
1. Find $E[X(X-1)]$ (the $k = 0, 1$ terms are zero, and $\frac{k(k-1)}{k!} = \frac{1}{(k-2)!}$):
$$E[X(X-1)] = \sum_{k=0}^{\infty} k(k-1) \dfrac{e^{-\lambda} \lambda^{k}}{k!} = \lambda^{2} e^{-\lambda} \sum_{k=2}^{\infty} \dfrac{\lambda^{k-2}}{(k-2)!}$$
2. Put $j = k - 2$:
$$E[X(X-1)] = \lambda^{2} e^{-\lambda} \sum_{j=0}^{\infty} \dfrac{\lambda^{j}}{j!} = \lambda^{2} e^{-\lambda} e^{\lambda} = \lambda^{2}$$
3. Second moment:
$$E(X^2) = E[X(X-1)] + E(X) = \lambda^{2} + \lambda$$
4. Variance:
$$\text{Var}(X) = E(X^2) - [E(X)]^2 = \lambda^{2} + \lambda - \lambda^{2} = \lambda$$
5. With $\lambda = 3$:
$$\text{Var}(X) = 3, \qquad \sigma = \sqrt{3} \approx 1.7321$$

**Answer:** (a) $P(X = 0) = e^{-3} \approx 0.0498$, $P(X = 2) = \dfrac{9}{2}e^{-3} \approx 0.2240$, $P(X \ge 2) = 1 - 4e^{-3} \approx 0.8009$. (b) Mean $=$ variance $= \lambda = 3$.

## D6

**Q.** a) Exam marks are normally distributed, $X \sim N(60, 8^2)$. Find $P(X > 76)$, $P(52 < X < 68)$ and $P(X < 50)$. b) Find the coefficient of $x^4$ in $(2 + x)^6$.

### (a) Normal probabilities
**Method:** standardise with $Z = \dfrac{X - \mu}{\sigma}$, $\mu = 60$, $\sigma = 8$.

Table values used: $\Phi(1) = 0.8413$, $\Phi(2) = 0.9772$, $\Phi(1.25) = 0.8944$.

**1. $P(X > 76)$**
$$z = \dfrac{76 - 60}{8} = \dfrac{16}{8} = 2$$
$$P(X > 76) = P(Z > 2) = 1 - \Phi(2) = 1 - 0.9772 = 0.0228$$

**2. $P(52 < X < 68)$**
$$z_1 = \dfrac{52 - 60}{8} = -1, \qquad z_2 = \dfrac{68 - 60}{8} = 1$$
$$P(-1 < Z < 1) = 2\Phi(1) - 1 = 2(0.8413) - 1 = 0.6826$$

**3. $P(X < 50)$**
$$z = \dfrac{50 - 60}{8} = \dfrac{-10}{8} = -1.25$$
By symmetry, $\Phi(-z) = 1 - \Phi(z)$:
$$P(X < 50) = \Phi(-1.25) = 1 - \Phi(1.25) = 1 - 0.8944 = 0.1056$$

⚠️ The table gives only positive $z$. For a negative $z$, always use $\Phi(-z) = 1 - \Phi(z)$.

### (b) Coefficient of $x^4$ in $(2 + x)^6$
1. General term with $a = 2$, $b = x$, $n = 6$:
$$T_{k+1} = \binom{6}{k} 2^{6-k} x^{k}$$
2. For $x^4$, take $k = 4$:
$$T_5 = \binom{6}{4} 2^{2} x^{4} = 15 \times 4 \, x^{4} = 60x^{4}$$

⚠️ The power of 2 is $6 - 4 = 2$, not 4.

**Answer:** (a) $P(X > 76) = 0.0228$, $P(52 < X < 68) = 0.6826$, $P(X < 50) = 0.1056$. (b) $\binom{6}{4} \cdot 2^2 = 60$.
