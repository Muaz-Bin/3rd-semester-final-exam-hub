# BLOCK 3 (Mon 14 Dec, 19:30–23:00): PART C — STATISTICS (3 questions, big λ question)

> The Statistics class notes are now included (Probability lecture of 29/10/26, distributions, expectation, Poisson and normal). Everything taken from them is marked "(class note)", in the teacher's own wording. Study 3.0 → 3.4, then 3.7, then 3.5 and 3.6: each topic uses the one before it. ⭐ 3.5 (Poisson, $\lambda$) is the most likely big question.

## 3.0 Probability Basics

### Key idea
These are the teacher's definitions from the first Statistics lecture. Short "define ..." questions come from here, so learn the wording.

- **Probability** (class note): "Probability refers to the likelihood of an event occurring. For example, when an event like throwing a ball or picking a card from a deck occurs, there is a certain probability associated with that event, which quantifies the chance of it happening." Always $0 \le P(A) \le 1$.
- **Sample space $S$** (class note): "The set of all possible outcomes of a random experiment." Example: tossing two coins gives $S = \{HH, HT, TH, TT\}$, so $n(S) = 4$.
- **Event** (class note): "A subset of the sample space." Example: getting two heads is the event $A = \{HH\}$, so $P(A) = \frac{1}{4}$.
- **Compound event** (class note): "An event that consists of two or more outcomes." Example: at least one head, $\{HH, HT, TH\}$.
- **Mutually exclusive events** (class note): "Events that cannot happen simultaneously", mathematically $P(A \cap B) = 0$. So $P(A/B) = 0$: if $B$ happens, $A$ cannot. Class examples: one coin toss, heads ($A$) and tails ($B$); one die roll, odd ($A$) and even ($B$) number.
- **Independent events** (class note): "Events where the occurrence of one does not affect the other." Then $P(A \cap B) = P(A) \times P(B)$, $P(A/B) = P(A)$ and $P(B/A) = P(B)$. Class examples: two coin tosses, heads on the first ($A$) and tails on the second ($B$); two dice, a 6 on one ($A$) and a 4 on the other ($B$).
- **Joint probability** (class note): "Joint probability represents the likelihood of two or more events occurring simultaneously. It is denoted as $P(A \cap B)$." If $A$ and $B$ are independent, $P(A \cap B) = P(A) \cdot P(B)$.
- **Marginal probability** (class note): "Marginal probability is the probability of a single event regardless of the outcomes of other events. It is obtained by summing or integrating joint probabilities over all possible values of the other event." $$P(A) = \sum_{B} P(A, B) \quad \text{(discrete)}$$
- **Conditional probability** (class note): "Conditional probability calculates the probability of event A given the event B has already occurred." $$P(A/B) = \dfrac{P(A \cap B)}{P(B)}, \qquad P(B) > 0$$ The teacher writes $P(A/B)$; books write $P(A \mid B)$. Both mean "$A$ given $B$".

### Formula / Method
**Addition rules:**
- General: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$
- Mutually exclusive (class note): $P(A \cup B) = P(A) + P(B)$
- Independent: $P(A \cup B) = P(A) + P(B) - P(A)\,P(B)$

⚠️ **Mistake in the note:** for independent events the note writes $P(A \cup B) = P(A) + P(B) + P(A)P(B)$. The sign is wrong. Correct: $P(A \cup B) = P(A) + P(B) - P(A)P(B)$. Quick check with two coins, $P(A) = P(B) = \frac{1}{2}$: the note's formula gives $\frac{5}{4} > 1$, which is impossible.

**Probability distribution** (class note): "Probability distribution is a statistical function that describes the likelihood of a variable taking each value that it can possibly take."
1. **Discrete distributions:** binomial (3.4), geometric, hypergeometric (3.7), Poisson (3.5).
2. **Continuous distributions:** uniform, normal (3.6), exponential.

💡 The note's discrete list has binomial, geometric and hypergeometric; Poisson is also discrete (the teacher later defines it as "a discrete distribution").

⚠️ Mutually exclusive is **not** independent: exclusive means $P(A \cap B) = 0$, independent means $P(A \cap B) = P(A)P(B)$.

### Worked examples
**Example 1 (class note, two coins).** Two coins are tossed. Write $S$, and find $P(\text{two heads})$ and $P(\text{at least one head})$.
1. $S = \{HH, HT, TH, TT\}$, $n(S) = 4$.
2. Two heads: $A = \{HH\}$, $P(A) = \frac{1}{4}$.
3. At least one head (a compound event): $\{HH, HT, TH\}$, so $P = \frac{3}{4}$.

**Answer:** $P(\text{two heads}) = \dfrac{1}{4}$, $P(\text{at least one head}) = \dfrac{3}{4}$

**Example 2 (independent events, class example).** Two coin tosses: $A$ = heads on the first, $B$ = tails on the second. Show $A$, $B$ are independent and find $P(A \cup B)$.
1. $A = \{HH, HT\}$, $B = \{HT, TT\}$, so $P(A) = P(B) = \frac{1}{2}$.
2. $A \cap B = \{HT\}$, so $P(A \cap B) = \frac{1}{4} = \frac{1}{2} \cdot \frac{1}{2} = P(A)P(B)$. Independent.
3. $P(A \cup B) = \frac{1}{2} + \frac{1}{2} - \frac{1}{4} = \frac{3}{4}$. ✓ Counting: $A \cup B = \{HH, HT, TT\}$, 3 of 4.

**Answer:** independent; $P(A \cup B) = \dfrac{3}{4}$

**Example 3 (joint, marginal, conditional).** The joint probabilities of two events are given below. Find $P(A)$, $P(B)$ and $P(A/B)$. Are $A$ and $B$ independent?

| | $B$ | $B^c$ | Marginal |
|---|---|---|---|
| $A$ | $0.2$ | $0.3$ | $0.5$ |
| $A^c$ | $0.1$ | $0.4$ | $0.5$ |
| Marginal | $0.3$ | $0.7$ | $1$ |

1. Marginal: $P(A) = 0.2 + 0.3 = 0.5$, $P(B) = 0.2 + 0.1 = 0.3$ (sum the joint probabilities).
2. Conditional: $P(A/B) = \dfrac{0.2}{0.3} = \dfrac{2}{3}$.
3. $P(A)P(B) = 0.15 \ne 0.2 = P(A \cap B)$, so not independent.

**Answer:** $P(A) = 0.5$, $P(B) = 0.3$, $P(A/B) = \dfrac{2}{3}$; not independent

📝 **Practice:** (1) One die is rolled: $A$ = odd, $B$ = even. Are they mutually exclusive? Independent? *(Ans: mutually exclusive, $P(A \cap B) = 0$; not independent, since $P(A)P(B) = \frac{1}{4} \ne 0$)* (2) $A$, $B$ independent with $P(A) = 0.3$, $P(B) = 0.5$. Find $P(A \cap B)$ and $P(A \cup B)$. *(Ans: $0.15$, $0.65$)* (3) Define joint, marginal and conditional probability, and classify probability distributions.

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

**Teacher's definitions (class note):**
- **PMF:** "The probability function of a discrete random variable x is called a pmf and is denoted by $p(x)$."
- **PDF:** "The probability distribution function of a continuous random variable x is called a PDF and is denoted by $f(x)$."
- **Expectation:** "For a discrete random variable x with PMF $p(x)$, the mathematical expectation of x is" $\mu = E(X) = \sum_x x\,p(x)$. "For a continuous random variable x with PDF $f(x)$" it is $\mu = E(X) = \int x f(x)\,dx$.
- "Mathematical expectation is also known as **population mean or expected value**."

### Formula / Method

| | Discrete (pmf) | Continuous (pdf) |
|---|---|---|
| Conditions | $p(x) \ge 0$, $\sum p(x) = 1$ | $f(x) \ge 0$, $\int_{-\infty}^{\infty} f(x)\,dx = 1$ |
| Mean $E(X)$ | $\sum x\,p(x)$ | $\int x\,f(x)\,dx$ |
| $E(X^2)$ | $\sum x^2\,p(x)$ | $\int x^2 f(x)\,dx$ |

⭐ **Variance** (class note, starred by the teacher):
$$\sigma^2 = \text{Var}(X) = E[X - E(X)]^2 = E(X^2) - [E(X)]^2 = E(X^2) - \mu^2$$

⭐ **Standard deviation** (class note, starred by the teacher):
$$\sigma = \sqrt{\text{Var}(X)} = \sqrt{E(X^2) - \mu^2}$$

- Linear rules: $E(aX + b) = a\,E(X) + b$ and $\text{Var}(aX + b) = a^2\,\text{Var}(X)$ (adding a constant does not change the spread).
- For independent $X, Y$: $E(X + Y) = E(X) + E(Y)$ and $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y)$.

**Properties of mathematical expectation** (class note): "Let c is a constant number, X and Y are two independent random variable."
1. $E(c) = c$
2. $E(cX) = c\,E(X)$
3. $E(c + X) = c + E(X)$
4. $E(X \pm Y) = E(X) \pm E(Y)$
5. $E(XY) = E(X) \cdot E(Y)$
6. $\text{Var}(c) = 0$
7. $\text{Var}(cX) = c^2\,\text{Var}(X)$
8. $\text{Var}(X + c) = \text{Var}(X)$
9. $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y)$
10. $\text{Var}(X - Y) = \text{Var}(X) + \text{Var}(Y)$

⚠️ Property 10 has a **plus**: variances always add. Properties 5, 9 and 10 need $X$ and $Y$ independent; property 4 is always true.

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

**Example 4 (class note, company profit).** A company launches a new product. First-year net profit is Rs. 3 million if "successful", Rs. 1 million if "moderately successful", and a loss of Rs. 1 million if "unsuccessful", with probabilities $0.25$, $0.40$ and $0.35$. Find the expected value and standard deviation of the first-year net profit. Also find the expected net profit if there is a fixed cost of Rs. 0.2 million, whatever the success status.

Let $X$ = net profit in the first year (Rs. million).

| $x$ | $3$ | $1$ | $-1$ |
|---|---|---|---|
| $p(x)$ | $0.25$ | $0.40$ | $0.35$ |

1. ✓ $0.25 + 0.40 + 0.35 = 1$.
2. $E(X) = \sum x\,p(x) = 3(0.25) + 1(0.40) + (-1)(0.35) = 0.75 + 0.40 - 0.35 = 0.8$ million.
3. $E(X^2) = \sum x^2 p(x) = 9(0.25) + 1(0.40) + 1(0.35) = 2.25 + 0.40 + 0.35 = 3$.
4. $\text{Var}(X) = E(X^2) - [E(X)]^2 = 3 - (0.8)^2 = 3 - 0.64 = 2.36$.
5. $SD = \sqrt{2.36} \approx 1.54$ million.
6. Fixed cost: by property 3, $E(X - 0.2) = E(X) - 0.2 = 0.8 - 0.2 = 0.6$ million. (By property 8 the SD does not change.)

**Answer:** $E(X) = 0.8$ million, $\text{Var}(X) = 2.36$, $SD \approx 1.54$ million; with the fixed cost, expected net profit $= 0.6$ million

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
- Teacher's notation (class note): $P(X = x) = \binom{n}{x} p^x q^{n-x}$, the same formula with $x$ in place of $k$.
- Teacher's method (class note): for "find the probability distribution of $X$", list every value $x = 0, 1, \dots, n$, find each $P(X = x)$, put them in a table and check $\sum P(x) = 1$.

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

**Example 4 (class note, Problem 1).** Two cards are drawn one after the other **with replacement** from a well-shuffled deck of 52 cards. Find the probability distribution of $X$ = number of aces.
1. With replacement, so the draws are independent: binomial with $n = 2$, $p = \frac{4}{52}$, $q = \frac{48}{52}$. Values $x = 0, 1, 2$.
2. $x = 0$ (both non-aces): $P(X = 0) = q \cdot q = \left(\frac{48}{52}\right)^2 = \frac{144}{169}$.
3. $x = 1$ (ace then non-ace, or non-ace then ace): $P(X = 1) = pq + qp = 2pq = 2 \cdot \frac{4}{52} \cdot \frac{48}{52} = \frac{24}{169}$.
4. $x = 2$: $P(X = 2) = p \cdot p = \left(\frac{4}{52}\right)^2 = \frac{1}{169}$.

| $x$ | $0$ | $1$ | $2$ |
|---|---|---|---|
| $P(X = x)$ | $\frac{144}{169} \approx 0.8521$ | $\frac{24}{169} \approx 0.1420$ | $\frac{1}{169} \approx 0.0059$ |

✓ $\sum P(x) = \frac{144 + 24 + 1}{169} = 1$.

**Answer:** $P(X = 0) = \dfrac{144}{169}$, $P(X = 1) = \dfrac{24}{169}$, $P(X = 2) = \dfrac{1}{169}$

**Example 5 (class note, Problem 2).** A fair six-sided die is rolled 2 times. Let $X$ = number of times a 6 is rolled. Find the probability distribution of $X$.
1. $n = 2$, $p = \frac{1}{6}$, $q = 1 - \frac{1}{6} = \frac{5}{6}$. Values $x = 0, 1, 2$.
2. $P(X = 0) = \binom{2}{0}\left(\frac{1}{6}\right)^0\left(\frac{5}{6}\right)^2 = 1 \cdot 1 \cdot \frac{25}{36} = \frac{25}{36}$.
3. $P(X = 1) = \binom{2}{1}\left(\frac{1}{6}\right)^1\left(\frac{5}{6}\right)^{1} = 2 \cdot \frac{1}{6} \cdot \frac{5}{6} = \frac{10}{36} = \frac{5}{18}$.
4. $P(X = 2) = \binom{2}{2}\left(\frac{1}{6}\right)^2\left(\frac{5}{6}\right)^0 = \frac{1}{36}$.

| $x$ | $0$ | $1$ | $2$ |
|---|---|---|---|
| $P(X = x)$ | $\frac{25}{36} \approx 0.6944$ | $\frac{5}{18} \approx 0.2778$ | $\frac{1}{36} \approx 0.0278$ |

✓ $\sum P(x) = \frac{25 + 10 + 1}{36} = 1$.

⚠️ In the note the coefficient for $x = 1$ looks like $\binom{2}{2}$; it must be $\binom{2}{1} = 2$ (the note then uses 2, so its answer is right).

**Answer:** $P(X = 0) = \dfrac{25}{36}$, $P(X = 1) = \dfrac{5}{18}$, $P(X = 2) = \dfrac{1}{36}$

📝 **Practice:** (1) A die is thrown 4 times. Find $P(\text{at least one six})$. *(Ans: $1 - \left(\frac{5}{6}\right)^4 = \frac{671}{1296} \approx 0.5177$)* (2) A binomial variable has mean $4$ and variance $3$. Find $n$ and $p$. *(Ans: $q = \frac{3}{4}$, $p = \frac{1}{4}$, $n = 16$)* (3) A coin is tossed 4 times. Find $P(\text{at least one head})$. *(Ans: $\frac{15}{16}$)*

## 3.7 Hypergeometric Distribution

### Key idea
The hypergeometric distribution counts successes when we draw **without replacement** from a small, finite population with two kinds of items (red and black balls, good and defective items). After each draw the population changes, so $p$ is not constant and the draws are not independent. Binomial conditions 3 and 4 fail.

> Teacher's remark (class note, urn problem): "Binomial না কারণ Selection Process চলে আসে, তাই Hyper geometric", meaning *not binomial, because a selection process comes in, so hypergeometric*.

Set-up: a population of $N$ items has $K$ successes and $N - K$ failures. We draw $n$ items without replacement; $X$ = number of successes drawn.

### Formula / Method
$$P(X = x) = \dfrac{\binom{K}{x}\binom{N-K}{n-x}}{\binom{N}{n}}$$

- The teacher writes ${}^nC_r$ for $\binom{n}{r}$. For the urn problem (class note): $$P(X = x) = \dfrac{{}^4C_x \cdot {}^6C_{3-x}}{{}^{10}C_3}, \qquad x = 0, 1, 2, 3$$
- Why it works: choose $x$ successes from $K$ and $n - x$ failures from $N - K$, then divide by all ways to choose $n$ from $N$.
- **Mean** $= \dfrac{nK}{N}$ (same as binomial with $p = \frac{K}{N}$). Variance $= n\,\dfrac{K}{N}\,\dfrac{N-K}{N}\,\dfrac{N-n}{N-1}$ (smaller than binomial).

**Method:** (1) find $N$, $K$, $N - K$, $n$ and the possible $x$; (2) total ways ${}^NC_n$; (3) for each $x$, ways $= {}^KC_x \cdot {}^{N-K}C_{n-x}$; (4) make the table and check $\sum P(x) = 1$.

⚠️ For $x = 3$ in the urn problem the second factor is ${}^6C_0$ (index $3 - x = 0$). In the note it looks like ${}^6C_6$; the value is 1 either way, but write ${}^6C_0$.

### Worked examples
**Example 1 (class note, Problem 3).** An urn contains 4 red and 6 black balls (10 in total). Three balls are drawn at random one by one **without replacement**. Let $X$ = number of red balls drawn. Find the probability distribution of $X$.
1. $N = 10$, $K = 4$ red, $N - K = 6$ black, $n = 3$, so $X = 0, 1, 2, 3$. Without replacement, so hypergeometric, not binomial.
2. Total ways: ${}^{10}C_3 = \dfrac{10!}{3!\,(10-3)!} = 120$.
3. Each value:

| $x$ | Ways ${}^4C_x \cdot {}^6C_{3-x}$ | $P(X = x)$ |
|---|---|---|
| $0$ | $1 \cdot 20 = 20$ | $\frac{20}{120} = \frac{1}{6}$ |
| $1$ | $4 \cdot 15 = 60$ | $\frac{60}{120} = \frac{1}{2}$ |
| $2$ | $6 \cdot 6 = 36$ | $\frac{36}{120} = \frac{3}{10}$ |
| $3$ | $4 \cdot 1 = 4$ | $\frac{4}{120} = \frac{1}{30}$ |

4. ✓ $\sum P(x) = \frac{20 + 60 + 36 + 4}{120} = 1$.
5. Mean: $E(X) = \frac{nK}{N} = \frac{3 \cdot 4}{10} = 1.2$. ✓ $0 \cdot \frac{1}{6} + 1 \cdot \frac{1}{2} + 2 \cdot \frac{3}{10} + 3 \cdot \frac{1}{30} = 1.2$.

**Answer:** $P(X = 0) = \dfrac{1}{6}$, $P(X = 1) = \dfrac{1}{2}$, $P(X = 2) = \dfrac{3}{10}$, $P(X = 3) = \dfrac{1}{30}$

**Example 2 (compare).** Same urn, but **with replacement**. Now each draw has $p = \frac{4}{10} = 0.4$ and the draws are independent, so $X \sim B(3, 0.4)$:
$$P(X = 0, 1, 2, 3) = 0.216,\ 0.432,\ 0.288,\ 0.064$$
The mean is still $np = 1.2$, but the probabilities differ from Example 1.

**Binomial vs hypergeometric:**

| | Binomial | Hypergeometric |
|---|---|---|
| Drawing | With replacement (independent trials) | Without replacement |
| $p$ per draw | Constant | Changes after each draw |
| pmf | $\binom{n}{x}p^x q^{n-x}$ | $\dfrac{\binom{K}{x}\binom{N-K}{n-x}}{\binom{N}{n}}$ |
| Mean | $np$ | $\dfrac{nK}{N}$ |
| Class example | Two cards with replacement, aces | Urn, 3 balls without replacement |

💡 If $N$ is much larger than $n$, removing a few items hardly changes $p$, so the hypergeometric is close to the binomial with $p = \frac{K}{N}$.

📝 **Practice:** (1) A box has 5 good and 3 defective bulbs. Two are drawn without replacement. Find the distribution of $X$ = number of defective bulbs. *(Ans: $\frac{5}{14}$, $\frac{15}{28}$, $\frac{3}{28}$)* (2) In the urn problem, find $P(\text{at least one red})$. *(Ans: $1 - \frac{1}{6} = \frac{5}{6}$)* (3) Explain why drawing without replacement is not binomial.

## 3.5 Poisson Distribution (λ)

⭐⭐ **Most likely BIG question.** Learn the definition, the conditions, both proofs and the limit derivation word for word.

### Key idea
The Poisson distribution gives the probability of a number of events happening in a fixed interval (of time, length, area or volume), when the events happen independently and at a constant average rate $\lambda$. Examples: calls per minute at a switchboard, accidents per week, printing errors per page, defective items in a large batch.

**Definition.** A discrete random variable $X$ taking values $0, 1, 2, \dots$ follows a Poisson distribution with parameter $\lambda > 0$, written $X \sim P(\lambda)$, if
$$P(X = k) = \dfrac{e^{-\lambda} \lambda^{k}}{k!}, \qquad k = 0, 1, 2, \dots$$

**Teacher's definition (class note):** "The poisson distribution is a discrete distribution used to model the numbers of occurrences of an event in a fixed interval of time, space, or volume, where,
- events occur independently;
- the average rate $\lambda$ of occurrences is constant."

Teacher's notation (class note): $$P(X = x) = \dfrac{e^{-\lambda}\lambda^x}{x!}, \qquad x = 0, 1, 2, \dots$$ "where $\lambda$ is the mean"; mean $\lambda = E[X]$, variance $\lambda = \text{Var}[X]$. (Same formula; the teacher uses $x$, this outline uses $k$.)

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

**Example 5 (class note).** $\lambda = 3$. Find $P(X = 5)$.
1. $P(X = 5) = \dfrac{e^{-3}\,3^5}{5!} = \dfrac{243\,e^{-3}}{120}$.
2. $e^{-3} = 0.0498$, so $P(X = 5) = 2.025 \times 0.0498 \approx 0.1008$.

**Answer:** $P(X = 5) \approx 0.1008$

**Example 6 (class note, Problem 1, bookstore).** A bookstore sells an average of 3 copies of a particular textbook per day. Assuming the sales follow a Poisson distribution, find the probability that the bookstore sells no copies on a given day.
1. Given $\lambda = 3$, $x = 0$.
2. $P(X = 0) = \dfrac{e^{-\lambda}\lambda^x}{x!} = \dfrac{e^{-3}\,3^0}{0!} = \dfrac{e^{-3} \times 1}{1} = e^{-3}$.

**Answer:** $P(X = 0) = e^{-3} \approx 0.0498$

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

**Teacher's definition (class note):** "The normal distribution is a continuous probability distribution that models many natural and real world phenomena. It is characterized by its symmetric, bell shaped curve, where,
- the highest point (mean) represents the most probable value;
- probabilities decrease as you move away from the mean."

### Formula / Method
**pdf** of $X \sim N(\mu, \sigma^2)$:
$$f(x) = \dfrac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{(x - \mu)^2}{2\sigma^2}}, \qquad -\infty < x < \infty$$

Teacher's notation (class note), the same formula: $$f_X(x) = \dfrac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{1}{2}\left(\frac{x - \mu}{\sigma}\right)^2}$$ with mean $\mu = E[X]$ and variance $\sigma^2 = \text{Var}[X]$. The note calls it a "PMF"; for a continuous variable the right name is **PDF**.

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

Table values to use: $\Phi(1) = 0.8413$, $\Phi(1.25) = 0.8944$, $\Phi(1.5) = 0.9332$, $\Phi(2) = 0.9772$, $\Phi(3) = 0.99865$.

**Empirical rule (68–95–99.7):**

| Interval | Probability |
|---|---|
| $\mu \pm \sigma$ | $68.27\%$ |
| $\mu \pm 2\sigma$ | $95.45\%$ |
| $\mu \pm 3\sigma$ | $99.73\%$ |

**Method:** (1) convert each $x$ to $z = \frac{x - \mu}{\sigma}$; (2) sketch the bell curve and shade the area; (3) use the table rules.

⚠️ In $N(50, 10^2)$, $\sigma = 10$, not $100$. ⚠️ For a continuous variable, $P(X < a) = P(X \le a)$.

> ⚠️ **Mistake in the class note (both normal problems below).** The note puts $x$ into the pdf formula, e.g. $P(X > 85) = \frac{1}{10\sqrt{2\pi}}e^{-\frac{1}{2}\left(\frac{85-70}{10}\right)^2}$. That number is only the **height of the curve** at $x$: $f(85) \approx 0.0130$ and $f(575) \approx 0.0026$. A height is not a probability. For a continuous variable $P(X = a) = 0$; probabilities are **areas** under the curve, and we read them from the Z table. Always: (1) $z = \frac{x - \mu}{\sigma}$; (2) table value $\Phi(z)$; (3) table rules.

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

**Example 4 (class note).** $X$ is normal with $\mu = 70$, $\sigma = 10$. Find $P(X > 85)$.
1. Standardise: $z = \dfrac{85 - 70}{10} = 1.5$.
2. $P(X > 85) = P(Z > 1.5) = 1 - \Phi(1.5) = 1 - 0.9332 = 0.0668$.

**Answer:** $P(X > 85) = 0.0668$ (not $0.0130$, which is the pdf height)

**Example 5 (class note, Problem 2, marked "Important").** The daily water consumption of a university campus is normally distributed with mean 500 litres and standard deviation 50 litres. Find the probability that on a randomly chosen day the consumption exceeds 575 litres.
1. $X \sim N(500, 50^2)$, so $\mu = 500$, $\sigma = 50$.
2. Standardise: $z = \dfrac{575 - 500}{50} = \dfrac{75}{50} = 1.5$.
3. $P(X > 575) = P(Z > 1.5) = 1 - \Phi(1.5) = 1 - 0.9332 = 0.0668$.
4. ✓ Sense check: $575$ is $1.5\sigma$ above the mean, so a small right tail (less than the $0.1587$ above $1\sigma$) is right.

**Answer:** $P(X > 575) = 0.0668$, about $6.68\%$ of days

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
- [ ] C0 Probability basics (class note): definitions, mutually exclusive vs independent, joint, marginal, conditional $P(A/B)$, addition rules (⚠️ minus sign for independent events), list of distributions
- [ ] C1 Binomial theorem
- [ ] C2 Dice probability
- [ ] C3 Mean and variance: ⭐ variance and ⭐ SD, the 10 properties of expectation, the company-profit example
- [ ] C4 Binomial (full distribution tables), Poisson ($\lambda$, big question), Normal
- [ ] C5 Hypergeometric: urn problem, why it is not binomial
- [ ] C6 Normal ⚠️: use $z$ and the table, never the pdf value; $\Phi(1.5) = 0.9332$, water problem $= 0.0668$

**Final step**
- [ ] Re-solve every CT question.
- [ ] Do Set D as a timed paper on the morning of the exam.
