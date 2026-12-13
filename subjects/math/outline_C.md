# BLOCK 3 (Mon 14 Dec, 19:30–23:00): PART C — STATISTICS (3 questions, big λ question)

> No class notes exist for Statistics, so this block is written to be complete on its own. Study 3.1 → 3.6 in order: each topic uses the one before it. ⭐ 3.5 (Poisson, $\lambda$) is the most likely big question.

## 3.1 Binomial Theorem

### Key idea
The binomial theorem expands a power of a two-term expression, $(a + b)^n$, without multiplying it out. The coefficients are the binomial coefficients $\binom{n}{k}$, the same numbers that count "choose $k$ from $n$". This is also the counting tool behind the binomial distribution (3.4).

### Formula / Method
$$(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^{k}, \qquad \binom{n}{k} = \dfrac{n!}{k!\,(n-k)!}$$

- **General term** (the $(k+1)$-th term): $$T_{k+1} = \binom{n}{k} a^{n-k} b^{k}$$
- There are $n + 1$ terms. The powers of $a$ go down from $n$ to $0$; the powers of $b$ go up from $0$ to $n$.
- Symmetry: $\binom{n}{k} = \binom{n}{n-k}$. Sum of all coefficients: put $a = b = 1$, so $\sum_{k=0}^{n} \binom{n}{k} = 2^n$.
- **Middle term:** if $n$ is even, there is one middle term, $T_{\frac{n}{2}+1}$. If $n$ is odd, there are two: $T_{\frac{n+1}{2}}$ and $T_{\frac{n+3}{2}}$.

**Method for "find the coefficient of $x^r$" or "term independent of $x$":**
1. Write the general term $T_{k+1}$.
2. Collect all powers of $x$ into one power $x^{(\dots)}$.
3. Set that power equal to $r$ (or to $0$ for the term independent of $x$) and solve for $k$.
4. Put $k$ back into $T_{k+1}$.

⚠️ Keep the sign: in $(a - b)^n$ use $b \to -b$, so the term carries $(-1)^k$.

### Worked examples
**Example 1 (class mock).** Find the coefficient of $x^3$ in $(1 + 2x)^5$.
1. $T_{k+1} = \binom{5}{k} 1^{5-k} (2x)^k = \binom{5}{k} 2^k x^k$.
2. Power of $x$ is $k$, so $k = 3$.
3. Coefficient $= \binom{5}{3} \cdot 2^3 = 10 \cdot 8 = 80$.

**Answer:** $80$

**Example 2.** Expand $(1 + x)^4$.
$$(1 + x)^4 = \binom{4}{0} + \binom{4}{1}x + \binom{4}{2}x^2 + \binom{4}{3}x^3 + \binom{4}{4}x^4 = 1 + 4x + 6x^2 + 4x^3 + x^4$$
✓ Sum of coefficients $= 16 = 2^4$.

**Example 3.** Find the term independent of $x$ in $\left(x^2 - \dfrac{2}{x}\right)^6$.
1. $T_{k+1} = \binom{6}{k} (x^2)^{6-k} \left(-\dfrac{2}{x}\right)^k = \binom{6}{k} (-2)^k x^{12 - 3k}$.
2. Independent of $x$: $12 - 3k = 0 \Rightarrow k = 4$.
3. $T_5 = \binom{6}{4} (-2)^4 = 15 \cdot 16 = 240$.

**Answer:** $240$

📝 **Practice:** (1) Find the coefficient of $x^5$ in $(1 - x)^8$. *(Ans: $-56$)* (2) Find the middle term of $(x + 2)^8$. *(Ans: $T_5 = 1120x^4$)* (3) Find the term independent of $x$ in $\left(x + \dfrac{1}{x}\right)^6$. *(Ans: $20$)*

## 3.2 Probability with Dice

### Key idea
A **random experiment** has outcomes we cannot predict exactly (throwing a die). The **sample space** $S$ is the set of all possible outcomes. An **event** is a subset of $S$. When all outcomes are equally likely, probability is just counting.

- One die: $S = \{1, 2, 3, 4, 5, 6\}$, so $n(S) = 6$.
- Two dice: $S = \{(i, j) : i, j = 1, \dots, 6\}$, so $n(S) = 6 \times 6 = 36$. The pair is ordered: $(1, 2)$ and $(2, 1)$ are different outcomes.

### Formula / Method
- **Classical probability:** $$P(A) = \dfrac{n(A)}{n(S)} = \dfrac{\text{favourable outcomes}}{\text{total outcomes}}, \qquad 0 \le P(A) \le 1$$
- **Complement:** $P(A^c) = 1 - P(A)$. Use it for "at least one".
- **Addition rule:** $P(A \cup B) = P(A) + P(B) - P(A \cap B)$. If $A$, $B$ are mutually exclusive ($A \cap B = \emptyset$): $P(A \cup B) = P(A) + P(B)$.
- **Conditional probability** (probability of $A$ when we know $B$ happened): $$P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}, \qquad P(B) > 0$$ With dice, simply count inside the reduced sample space $B$: $P(A \mid B) = \dfrac{n(A \cap B)}{n(B)}$.
- **Multiplication rule:** $P(A \cap B) = P(B)\,P(A \mid B)$.
- **Independent events:** $A$ and $B$ are independent if $$P(A \cap B) = P(A)\,P(B)$$ (equivalently $P(A \mid B) = P(A)$). Separate throws of a die are independent.

**Two-dice sum table** (number of ways out of 36):

| Sum | 2 | 3 | 4 | 5 | 6 | **7** | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ways | 1 | 2 | 3 | 4 | 5 | **6** | 5 | 4 | 3 | 2 | 1 |

💡 Ways $= 6 - \lvert s - 7 \rvert$ for sum $s$. The table is symmetric about $7$, the most likely sum. ✓ Total $= 36$.

⚠️ Mutually exclusive is **not** the same as independent. Two exclusive events with non-zero probability can never be independent.

### Worked examples
**Example 1 (class mock).** Two dice are thrown. Find $P(\text{sum} = 7)$ and $P(\text{sum} = 8)$.
1. Sum $7$: $(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)$, so 6 ways. $P = \frac{6}{36} = \frac{1}{6}$.
2. Sum $8$: $(2,6), (3,5), (4,4), (5,3), (6,2)$, so 5 ways. $P = \frac{5}{36}$.

**Answer:** $P(\text{sum} = 7) = \dfrac{1}{6}$, $P(\text{sum} = 8) = \dfrac{5}{36}$

**Example 2 (complement + conditional).** Two dice are thrown. (a) Find $P(\text{at least one six})$. (b) Given that the sum is $8$, find the probability that one die shows $3$.
1. (a) No six on either die: $5 \times 5 = 25$ outcomes. $P(\text{at least one six}) = 1 - \frac{25}{36} = \frac{11}{36}$.
2. (b) Reduced space $B = \{\text{sum } 8\}$ has 5 outcomes. Those with a $3$: $(3,5), (5,3)$, so 2. $P = \frac{2}{5}$.

**Answer:** (a) $\dfrac{11}{36}$ (b) $\dfrac{2}{5}$

**Example 3 (independence).** $A$ = "first die is even", $B$ = "sum is $7$". Are $A$ and $B$ independent?
1. $P(A) = \frac{18}{36} = \frac{1}{2}$, $P(B) = \frac{1}{6}$.
2. $A \cap B = \{(2,5), (4,3), (6,1)\}$, so $P(A \cap B) = \frac{3}{36} = \frac{1}{12}$.
3. $P(A)\,P(B) = \frac{1}{2} \cdot \frac{1}{6} = \frac{1}{12} = P(A \cap B)$.

**Answer:** Yes, $A$ and $B$ are independent.

📝 **Practice:** (1) Two dice: find $P(\text{sum} \le 4)$ and $P(\text{product is even})$. *(Ans: $\frac{1}{6}$, $\frac{3}{4}$)* (2) Three dice are thrown. Find the probability that all three show different numbers. *(Ans: $\frac{120}{216} = \frac{5}{9}$)* (3) A die is thrown 3 times. Find $P(\text{at least one six})$. *(Ans: $1 - \left(\frac{5}{6}\right)^3 = \frac{91}{216}$)*

## 3.3 Random Variables, Mean & Variance

### Key idea
A **random variable** $X$ is a rule that gives a number to each outcome of an experiment (e.g. $X$ = score on a die, or number of heads).
- **Discrete** $X$ takes separate values ($0, 1, 2, \dots$). It is described by a **probability mass function (pmf)** $p(x) = P(X = x)$.
- **Continuous** $X$ takes any value in an interval. It is described by a **probability density function (pdf)** $f(x)$, and probabilities are areas: $P(a < X < b) = \int_a^b f(x)\,dx$. For continuous $X$, $P(X = a) = 0$.

The **mean** (expectation) $E(X) = \mu$ is the long-run average. The **variance** $\text{Var}(X) = \sigma^2$ measures the spread about the mean; $\sigma$ is the standard deviation.

### Formula / Method

| | Discrete (pmf) | Continuous (pdf) |
|---|---|---|
| Conditions | $p(x) \ge 0$, $\sum p(x) = 1$ | $f(x) \ge 0$, $\int_{-\infty}^{\infty} f(x)\,dx = 1$ |
| Mean $E(X)$ | $\sum x\,p(x)$ | $\int x\,f(x)\,dx$ |
| $E(X^2)$ | $\sum x^2\,p(x)$ | $\int x^2 f(x)\,dx$ |

$$\text{Var}(X) = E\big[(X - \mu)^2\big] = E(X^2) - [E(X)]^2, \qquad \sigma = \sqrt{\text{Var}(X)}$$

- Linear rules: $E(aX + b) = a\,E(X) + b$ and $\text{Var}(aX + b) = a^2\,\text{Var}(X)$ (adding a constant does not change the spread).
- For independent $X, Y$: $E(X + Y) = E(X) + E(Y)$ and $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y)$.

**Method:** (1) find any unknown constant from "total probability $= 1$"; (2) compute $E(X)$; (3) compute $E(X^2)$; (4) $\text{Var} = E(X^2) - [E(X)]^2$.

⚠️ $E(X^2) \ne [E(X)]^2$. Variance is never negative; if you get a negative value, recheck.

### Worked examples
**Example 1 (class mock).** Find the mean and variance of the score $X$ on one fair die.
1. $p(x) = \frac{1}{6}$ for $x = 1, \dots, 6$.
2. $E(X) = \dfrac{1 + 2 + 3 + 4 + 5 + 6}{6} = \dfrac{21}{6} = 3.5$.
3. $E(X^2) = \dfrac{1 + 4 + 9 + 16 + 25 + 36}{6} = \dfrac{91}{6}$.
4. $\text{Var}(X) = \dfrac{91}{6} - \left(\dfrac{7}{2}\right)^2 = \dfrac{182 - 147}{12} = \dfrac{35}{12}$.

**Answer:** $E(X) = 3.5$, $\text{Var}(X) = \dfrac{35}{12} \approx 2.9167$

**Example 2.** A coin is tossed 3 times; $X$ = number of heads. Find the pmf, mean and variance.
1. pmf: $P(X = 0) = \frac{1}{8}$, $P(X = 1) = \frac{3}{8}$, $P(X = 2) = \frac{3}{8}$, $P(X = 3) = \frac{1}{8}$. ✓ Sum $= 1$.
2. $E(X) = 0 + \frac{3}{8} + \frac{6}{8} + \frac{3}{8} = \frac{12}{8} = 1.5$.
3. $E(X^2) = 0 + \frac{3}{8} + \frac{12}{8} + \frac{9}{8} = 3$.
4. $\text{Var}(X) = 3 - 1.5^2 = 0.75$.

**Answer:** $E(X) = 1.5$, $\text{Var}(X) = 0.75$

**Example 3 (pdf).** $f(x) = kx$ for $0 \le x \le 2$, and $0$ otherwise. Find $k$, $E(X)$ and $\text{Var}(X)$.
1. $\int_0^2 kx\,dx = 2k = 1 \Rightarrow k = \frac{1}{2}$.
2. $E(X) = \int_0^2 x \cdot \frac{x}{2}\,dx = \left[\frac{x^3}{6}\right]_0^2 = \frac{4}{3}$.
3. $E(X^2) = \int_0^2 \frac{x^3}{2}\,dx = \left[\frac{x^4}{8}\right]_0^2 = 2$.
4. $\text{Var}(X) = 2 - \frac{16}{9} = \frac{2}{9}$.

**Answer:** $k = \dfrac{1}{2}$, $E(X) = \dfrac{4}{3}$, $\text{Var}(X) = \dfrac{2}{9}$

📝 **Practice:** (1) Find the mean and variance of the sum of two dice. *(Ans: $7$, $\frac{35}{6}$)* (2) $f(x) = 3x^2$ on $[0, 1]$: find $E(X)$ and $\text{Var}(X)$. *(Ans: $\frac{3}{4}$, $\frac{3}{80}$)* (3) If $E(X) = 3.5$ and $\text{Var}(X) = \frac{35}{12}$, find $E(2X + 1)$ and $\text{Var}(2X + 1)$. *(Ans: $8$, $\frac{35}{3}$)*

## 3.4 Binomial Distribution

### Key idea
The binomial distribution counts the number of **successes** in $n$ repeated trials. It applies when (Bernoulli trials):
1. The number of trials $n$ is fixed.
2. Each trial has only two outcomes: success or failure.
3. The probability of success $p$ is the same in every trial ($q = 1 - p$).
4. The trials are independent.

Then $X$ = number of successes follows $X \sim B(n, p)$.

### Formula / Method
$$P(X = k) = \binom{n}{k} p^{k} q^{\,n-k}, \qquad k = 0, 1, \dots, n, \quad q = 1 - p$$

- ✓ Total probability: $\sum_{k=0}^{n} \binom{n}{k} p^k q^{n-k} = (q + p)^n = 1^n = 1$ by the binomial theorem (3.1). This is why it is called "binomial".
- **Mean** $= np$, **Variance** $= npq$, **SD** $= \sqrt{npq}$.

**Proof of the mean** (short). Use $k\binom{n}{k} = n\binom{n-1}{k-1}$:
$$E(X) = \sum_{k=1}^{n} k\binom{n}{k} p^k q^{n-k} = np \sum_{k=1}^{n} \binom{n-1}{k-1} p^{k-1} q^{n-k} = np\,(p + q)^{n-1} = np$$
Similarly $E[X(X-1)] = n(n-1)p^2$, so $\text{Var}(X) = n(n-1)p^2 + np - n^2p^2 = np(1 - p) = npq$.

**Method:** (1) identify $n$, $p$, $q$ and what "success" is; (2) write the event in terms of $k$; (3) use the complement for "at least": $P(X \ge 1) = 1 - q^n$.

⚠️ Variance is always less than the mean for a binomial ($npq < np$). "Mean 4, variance 5" is impossible.

### Worked examples
**Example 1 (class mock).** A fair coin is tossed 10 times. Find $P(\text{exactly 3 heads})$.
1. $n = 10$, $p = q = \frac{1}{2}$, $k = 3$.
2. $P(X = 3) = \binom{10}{3} \left(\frac{1}{2}\right)^{10} = \dfrac{120}{1024}$.

**Answer:** $\dfrac{120}{1024} = \dfrac{15}{128} \approx 0.1172$

**Example 2 (class mock).** A die is rolled 5 times. Find $P(\text{exactly two sixes})$.
1. $n = 5$, $p = \frac{1}{6}$, $q = \frac{5}{6}$, $k = 2$.
2. $P(X = 2) = \binom{5}{2} \left(\frac{1}{6}\right)^2 \left(\frac{5}{6}\right)^3 = 10 \cdot \dfrac{125}{7776} = \dfrac{1250}{7776}$.

**Answer:** $\dfrac{1250}{7776} \approx 0.1608$

**Example 3 (mean and variance).** A die is thrown 30 times. Find the mean and variance of the number of sixes.
1. $n = 30$, $p = \frac{1}{6}$, $q = \frac{5}{6}$.
2. Mean $= np = 5$. Variance $= npq = 30 \cdot \frac{1}{6} \cdot \frac{5}{6} = \frac{25}{6}$.

**Answer:** Mean $= 5$, Variance $= \dfrac{25}{6} \approx 4.1667$

📝 **Practice:** (1) A die is thrown 4 times. Find $P(\text{at least one six})$. *(Ans: $1 - \left(\frac{5}{6}\right)^4 = \frac{671}{1296} \approx 0.5177$)* (2) A binomial variable has mean $4$ and variance $3$. Find $n$ and $p$. *(Ans: $q = \frac{3}{4}$, $p = \frac{1}{4}$, $n = 16$)* (3) A coin is tossed 4 times. Find $P(\text{at least one head})$. *(Ans: $\frac{15}{16}$)*

## 3.5 Poisson Distribution (λ)

⭐⭐ **Most likely BIG question.** Learn the definition, the conditions, both proofs and the limit derivation word for word.

### Key idea
The Poisson distribution gives the probability of a number of events happening in a fixed interval (of time, length, area or volume), when the events happen independently and at a constant average rate $\lambda$. Examples: calls per minute at a switchboard, accidents per week, printing errors per page, defective items in a large batch.

**Definition.** A discrete random variable $X$ taking values $0, 1, 2, \dots$ follows a Poisson distribution with parameter $\lambda > 0$, written $X \sim P(\lambda)$, if
$$P(X = k) = \dfrac{e^{-\lambda} \lambda^{k}}{k!}, \qquad k = 0, 1, 2, \dots$$

**Conditions (when to use it):**
1. Events happen one at a time and independently of each other.
2. The average rate $\lambda$ per interval is constant.
3. The probability of an event in a very small interval is proportional to its length; two events at exactly the same instant are impossible.
4. In practice: binomial with $n$ large and $p$ small (rare events), with $\lambda = np$.

### Formula / Method
- **pmf:** $P(X = k) = \dfrac{e^{-\lambda}\lambda^k}{k!}$. **Mean $= \lambda$, Variance $= \lambda$, SD $= \sqrt{\lambda}$.**
- Useful values: $P(X = 0) = e^{-\lambda}$, $P(X = 1) = \lambda e^{-\lambda}$, $P(X = 2) = \dfrac{\lambda^2}{2} e^{-\lambda}$.
- **Recurrence:** $P(X = k + 1) = \dfrac{\lambda}{k + 1}\,P(X = k)$.
- **Rate scaling:** if the rate is $\lambda$ per minute, then over $t$ minutes use $\lambda t$.
- "At least" questions: $P(X \ge 2) = 1 - P(X = 0) - P(X = 1)$.

**✓ It is a valid pmf.** Each term is $\ge 0$, and using $e^{\lambda} = \sum_{k=0}^{\infty} \dfrac{\lambda^k}{k!}$:
$$\sum_{k=0}^{\infty} \dfrac{e^{-\lambda}\lambda^k}{k!} = e^{-\lambda} \sum_{k=0}^{\infty} \dfrac{\lambda^k}{k!} = e^{-\lambda} e^{\lambda} = 1$$

**Proof 1: Mean $= \lambda$.**
1. By definition, $E(X) = \sum_{k=0}^{\infty} k \cdot \dfrac{e^{-\lambda}\lambda^k}{k!}$. The $k = 0$ term is $0$, so start at $k = 1$.
2. For $k \ge 1$, $\dfrac{k}{k!} = \dfrac{1}{(k-1)!}$. So $$E(X) = e^{-\lambda} \sum_{k=1}^{\infty} \dfrac{\lambda^k}{(k-1)!} = \lambda e^{-\lambda} \sum_{k=1}^{\infty} \dfrac{\lambda^{k-1}}{(k-1)!}$$
3. Put $m = k - 1$: $\sum_{m=0}^{\infty} \dfrac{\lambda^m}{m!} = e^{\lambda}$.
4. $$E(X) = \lambda e^{-\lambda} e^{\lambda} = \lambda$$

**Proof 2: Variance $= \lambda$** (via $E[X(X-1)]$, which cancels the factorial neatly).
1. $$E[X(X-1)] = \sum_{k=0}^{\infty} k(k-1) \dfrac{e^{-\lambda}\lambda^k}{k!}$$ The $k = 0$ and $k = 1$ terms are $0$, so start at $k = 2$.
2. For $k \ge 2$, $\dfrac{k(k-1)}{k!} = \dfrac{1}{(k-2)!}$. So $$E[X(X-1)] = \lambda^2 e^{-\lambda} \sum_{k=2}^{\infty} \dfrac{\lambda^{k-2}}{(k-2)!} = \lambda^2 e^{-\lambda} e^{\lambda} = \lambda^2$$
3. $E(X^2) = E[X(X-1)] + E(X) = \lambda^2 + \lambda$.
4. $$\text{Var}(X) = E(X^2) - [E(X)]^2 = \lambda^2 + \lambda - \lambda^2 = \lambda$$

**Hence mean $=$ variance $= \lambda$.** (This equality is the fingerprint of the Poisson distribution.)

**Proof 3: Poisson as the limit of the binomial.** Let $X \sim B(n, p)$ with $n \to \infty$, $p \to 0$, and $np = \lambda$ fixed, so $p = \dfrac{\lambda}{n}$.
1. Start from the binomial pmf: $$P(X = k) = \binom{n}{k} p^k (1 - p)^{n-k} = \dfrac{n(n-1)(n-2)\cdots(n-k+1)}{k!} \left(\dfrac{\lambda}{n}\right)^k \left(1 - \dfrac{\lambda}{n}\right)^{n-k}$$
2. Divide each of the $k$ factors on top by one $n$ from $n^k$: $$P(X = k) = \dfrac{\lambda^k}{k!} \cdot \left[1 \cdot \left(1 - \dfrac{1}{n}\right)\left(1 - \dfrac{2}{n}\right)\cdots\left(1 - \dfrac{k-1}{n}\right)\right] \cdot \left(1 - \dfrac{\lambda}{n}\right)^{n} \cdot \left(1 - \dfrac{\lambda}{n}\right)^{-k}$$
3. Take the limit $n \to \infty$ ($k$ and $\lambda$ are fixed):
   - Each bracket factor $\left(1 - \frac{r}{n}\right) \to 1$, and there are only $k$ of them, so the bracket $\to 1$.
   - $\left(1 - \frac{\lambda}{n}\right)^{n} \to e^{-\lambda}$ (standard limit $\lim_{n \to \infty} \left(1 + \frac{x}{n}\right)^n = e^x$ with $x = -\lambda$).
   - $\left(1 - \frac{\lambda}{n}\right)^{-k} \to 1^{-k} = 1$.
4. Therefore $$\lim_{n \to \infty} P(X = k) = \dfrac{\lambda^k}{k!} \cdot 1 \cdot e^{-\lambda} \cdot 1 = \dfrac{e^{-\lambda}\lambda^k}{k!}$$ which is the Poisson pmf. $\blacksquare$

💡 Rule of thumb: use the Poisson approximation when $n \ge 20$ and $p \le 0.05$ (or $n$ large, $np$ moderate).

### Worked examples
**Example 1 (class mock).** Calls arrive at $\lambda = 2$ per minute. Find $P(\text{no call})$ and $P(\text{at most 2 calls})$ in one minute.
1. $P(X = 0) = e^{-2} = 0.1353$.
2. $P(X \le 2) = e^{-2}\left(1 + 2 + \dfrac{2^2}{2!}\right) = 5e^{-2} = 0.6767$.

**Answer:** $P(X = 0) \approx 0.1353$, $P(X \le 2) \approx 0.6767$

**Example 2 (class mock, Poisson approximation).** 2% of items are defective. In a sample of $n = 100$, find $P(\text{none defective})$.
1. $n$ large, $p = 0.02$ small, so use Poisson with $\lambda = np = 100 \times 0.02 = 2$.
2. $P(X = 0) = e^{-2} \approx 0.1353$.
3. ✓ Exact binomial: $(0.98)^{100} \approx 0.1326$, very close.

**Answer:** $e^{-2} \approx 0.1353$

**Example 3 (find $\lambda$).** For a Poisson variable, $P(X = 1) = P(X = 2)$. Find $\lambda$, the mean and the variance.
1. $\lambda e^{-\lambda} = \dfrac{\lambda^2}{2} e^{-\lambda}$.
2. Divide by $\lambda e^{-\lambda}$ ($\lambda > 0$): $1 = \dfrac{\lambda}{2} \Rightarrow \lambda = 2$.

**Answer:** $\lambda = 2$, so mean $=$ variance $= 2$.

**Example 4 (big-question style).** A shop gets on average 4 customers per hour (Poisson). Find $P(X = 0)$, $P(X = 2)$ and $P(X \ge 2)$ in one hour.
1. $P(X = 0) = e^{-4} = 0.0183$.
2. $P(X = 2) = \dfrac{4^2}{2!} e^{-4} = 8e^{-4} = 0.1465$.
3. $P(X \ge 2) = 1 - e^{-4}(1 + 4) = 1 - 5e^{-4} = 0.9084$.

**Answer:** $0.0183$, $0.1465$, $0.9084$

**Comparison of the three distributions:**

| Distribution | Type | pmf / pdf | Mean | Variance | Use when |
|---|---|---|---|---|---|
| Binomial $B(n, p)$ | Discrete, $k = 0, \dots, n$ | $\binom{n}{k}p^k q^{n-k}$ | $np$ | $npq$ | Fixed $n$ trials, two outcomes |
| Poisson $P(\lambda)$ | Discrete, $k = 0, 1, 2, \dots$ | $\dfrac{e^{-\lambda}\lambda^k}{k!}$ | $\lambda$ | $\lambda$ | Rare events in an interval |
| Normal $N(\mu, \sigma^2)$ | Continuous, $-\infty < x < \infty$ | $\dfrac{1}{\sigma\sqrt{2\pi}}e^{-\frac{(x-\mu)^2}{2\sigma^2}}$ | $\mu$ | $\sigma^2$ | Measurements (heights, marks, errors) |

📝 **Practice:** (1) For a Poisson variable $P(X = 2) = P(X = 3)$. Find $\lambda$ and $P(X = 0)$. *(Ans: $\lambda = 3$, $e^{-3} \approx 0.0498$)* (2) Accidents happen at $1.5$ per week. Find $P(\text{at most one accident in a week})$. *(Ans: $2.5e^{-1.5} \approx 0.5578$)* (3) Show that the Poisson probabilities add up to $1$, and derive the recurrence $P(X = k+1) = \frac{\lambda}{k+1}P(X = k)$.

## 3.6 Normal (Gaussian) Distribution

### Key idea
The normal (Gaussian) distribution is the most important **continuous** distribution. Many measurements (heights, exam marks, measurement errors) follow it, and it is the limit of many other distributions (binomial for large $n$). Its graph is the bell curve.

### Formula / Method
**pdf** of $X \sim N(\mu, \sigma^2)$:
$$f(x) = \dfrac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{(x - \mu)^2}{2\sigma^2}}, \qquad -\infty < x < \infty$$

**Properties:**
1. Bell-shaped and symmetric about $x = \mu$.
2. Mean $=$ median $=$ mode $= \mu$. Variance $= \sigma^2$.
3. Total area under the curve $= 1$; the curve never touches the $x$-axis (asymptotic).
4. Maximum height $f(\mu) = \dfrac{1}{\sigma\sqrt{2\pi}}$. Larger $\sigma$ gives a flatter, wider curve.
5. Points of inflection at $x = \mu \pm \sigma$.

**Standardising.** Every normal variable becomes the standard normal $Z \sim N(0, 1)$:
$$Z = \dfrac{X - \mu}{\sigma}, \qquad \phi(z) = \dfrac{1}{\sqrt{2\pi}} e^{-z^2/2}$$
The table gives $\Phi(z) = P(Z \le z)$ (area to the left of $z$).

**Table rules:**
- $P(Z > a) = 1 - \Phi(a)$
- $P(Z < -a) = 1 - \Phi(a)$ (symmetry)
- $P(a < Z < b) = \Phi(b) - \Phi(a)$
- $P(-a < Z < a) = 2\Phi(a) - 1$

Table values to use: $\Phi(1) = 0.8413$, $\Phi(1.25) = 0.8944$, $\Phi(2) = 0.9772$, $\Phi(3) = 0.99865$.

**Empirical rule (68–95–99.7):**

| Interval | Probability |
|---|---|
| $\mu \pm \sigma$ | $68.27\%$ |
| $\mu \pm 2\sigma$ | $95.45\%$ |
| $\mu \pm 3\sigma$ | $99.73\%$ |

**Method:** (1) convert each $x$ to $z = \frac{x - \mu}{\sigma}$; (2) sketch the bell curve and shade the area; (3) use the table rules.

⚠️ In $N(50, 10^2)$, $\sigma = 10$, not $100$. ⚠️ For a continuous variable, $P(X < a) = P(X \le a)$.

### Worked examples
**Example 1 (class mock).** $X \sim N(50, 10^2)$. Find $P(40 < X < 60)$ and $P(X > 70)$.
1. $x = 40 \Rightarrow z = -1$; $x = 60 \Rightarrow z = 1$. $P(-1 < Z < 1) = 2\Phi(1) - 1 = 2(0.8413) - 1 = 0.6826$.
2. $x = 70 \Rightarrow z = \frac{70 - 50}{10} = 2$. $P(Z > 2) = 1 - 0.9772 = 0.0228$.

**Answer:** $P(40 < X < 60) = 0.6826$, $P(X > 70) = 0.0228$

💡 The table gives $0.6826$; the exact value is $0.6827$ (the $68.27\%$ of the empirical rule). Both are correct; write the table value in the exam.

**Example 2 (table lookup, two sides).** Heights are $N(170, 4^2)$ cm. Find $P(X > 175)$ and $P(166 < X < 178)$.
1. $z = \frac{175 - 170}{4} = 1.25$. $P(Z > 1.25) = 1 - 0.8944 = 0.1056$.
2. $z_1 = \frac{166 - 170}{4} = -1$, $z_2 = \frac{178 - 170}{4} = 2$.
3. $P(-1 < Z < 2) = \Phi(2) - \Phi(-1) = 0.9772 - (1 - 0.8413) = 0.9772 - 0.1587 = 0.8185$.

**Answer:** $P(X > 175) = 0.1056$, $P(166 < X < 178) = 0.8185$

**Example 3 (empirical rule).** Marks are $N(60, 5^2)$. Without a table, what percentage lies between $45$ and $75$?
1. $45 = 60 - 3(5)$ and $75 = 60 + 3(5)$, so this is $\mu \pm 3\sigma$.
2. By the empirical rule, about $99.73\%$.

**Answer:** about $99.73\%$

📝 **Practice:** (1) IQ is $N(100, 15^2)$. Find $P(X > 130)$ and $P(85 < X < 115)$. *(Ans: $0.0228$, $0.6826$)* (2) For the same IQ, find $P(X < 81.25)$. *(Ans: $z = -1.25$, $0.1056$)* (3) State five properties of the normal curve and write its pdf.

## 🏁 Final-Check Checklist

**Part A: Linear Algebra (1 question)**
- [ ] A1 Determinants: $3 \times 3$, $4 \times 4$ (HW $= 1586$)
- [ ] A2 Systems of equations, augmented matrix, $AX = B$
- [ ] A3 Inverse matrix by adjoint, $X = A^{-1}B$ (examples 1 and 2)
- [ ] A4 Cramer's rule (the note says you must know it)
- [ ] A5 Linear transformation: definition and the "is it linear?" check
- [ ] A6 Eigenvalues and eigenvectors ($2 \times 2$, $3 \times 3$, HW), a possible big $\lambda$ question

**Part B: Complex Analysis (2 questions)**
- [ ] B1 Complex numbers, polar form
- [ ] B2 Holomorphic / analytic definition
- [ ] B3 C-R equations: statement, derivation, polar form; problems 1, 3, 4, 5, 6, 10
- [ ] B4 Finding $f(z)$, harmonic functions and conjugates; problems 2, 7, 8, 9 (must)
- [ ] B5 Taylor series (and the idea of the Laurent series)
- [ ] B6 Zeros and their order
- [ ] B7 Singularities: removable, pole, essential
- [ ] B8 Residue formulas
- [ ] B9 Residue theorem; residue problems 1–4

**Part C: Statistics (3 questions)**
- [ ] C1 Binomial theorem
- [ ] C2 Dice probability
- [ ] C3 Mean and variance
- [ ] C4 Binomial, Poisson ($\lambda$, big question), Normal

**Final step**
- [ ] Re-solve every CT question.
- [ ] Do Set D as a timed paper on the morning of the exam.
