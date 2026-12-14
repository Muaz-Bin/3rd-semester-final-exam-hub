# BLOCK 3 (Mon 14 Dec, 19:30–23:00): PART C — STATISTICS (3 questions, big λ question)

> Statistics-এর class note এখন যোগ করা হয়েছে (29/10/26-এর Probability lecture, distribution, expectation, Poisson আর normal)। Note থেকে নেওয়া সবকিছু "(class note)" দিয়ে mark করা, স্যারের নিজের wording-এ। 3.0 → 3.4, তারপর 3.7, তারপর 3.5 আর 3.6 পড়ো: প্রতিটা topic আগের topic-এর ওপর দাঁড়িয়ে আছে। ⭐ 3.5 (Poisson, $\lambda$) থেকেই big question আসার সম্ভাবনা সবচেয়ে বেশি।

## 3.0 Probability Basics

### মূল ধারণা
এগুলো Statistics-এর প্রথম lecture-এ স্যারের দেওয়া definition। ছোট "define ..." টাইপ প্রশ্ন এখান থেকেই আসে, তাই wording-টা মুখস্থ রাখো।

- **Probability** (class note): "Probability refers to the likelihood of an event occurring. For example, when an event like throwing a ball or picking a card from a deck occurs, there is a certain probability associated with that event, which quantifies the chance of it happening." সবসময় $0 \le P(A) \le 1$।
- **Sample space $S$** (class note): "The set of all possible outcomes of a random experiment." উদাহরণ: দুইটা coin toss করলে $S = \{HH, HT, TH, TT\}$, তাই $n(S) = 4$।
- **Event** (class note): "A subset of the sample space." উদাহরণ: দুইটা head পাওয়া হলো event $A = \{HH\}$, তাই $P(A) = \frac{1}{4}$।
- **Compound event** (class note): "An event that consists of two or more outcomes." উদাহরণ: অন্তত একটা head, $\{HH, HT, TH\}$।
- **Mutually exclusive events** (class note): "Events that cannot happen simultaneously", গাণিতিকভাবে $P(A \cap B) = 0$। তাই $P(A/B) = 0$: $B$ ঘটলে $A$ ঘটতে পারে না। Class-এর উদাহরণ: একবার coin toss-এ head ($A$) আর tail ($B$); একবার die roll-এ odd ($A$) আর even ($B$) সংখ্যা।
- **Independent events** (class note): "Events where the occurrence of one does not affect the other." তখন $P(A \cap B) = P(A) \times P(B)$, $P(A/B) = P(A)$ এবং $P(B/A) = P(B)$। Class-এর উদাহরণ: দুইবার coin toss, প্রথমবার head ($A$) আর দ্বিতীয়বার tail ($B$); দুইটা die, একটায় 6 ($A$) আর অন্যটায় 4 ($B$)।
- **Joint probability** (class note): "Joint probability represents the likelihood of two or more events occurring simultaneously. It is denoted as $P(A \cap B)$." $A$ আর $B$ independent হলে $P(A \cap B) = P(A) \cdot P(B)$।
- **Marginal probability** (class note): "Marginal probability is the probability of a single event regardless of the outcomes of other events. It is obtained by summing or integrating joint probabilities over all possible values of the other event." $$P(A) = \sum_{B} P(A, B) \quad \text{(discrete)}$$
- **Conditional probability** (class note): "Conditional probability calculates the probability of event A given the event B has already occurred." $$P(A/B) = \dfrac{P(A \cap B)}{P(B)}, \qquad P(B) > 0$$ স্যার লেখেন $P(A/B)$; বইয়ে লেখা থাকে $P(A \mid B)$। দুটোর মানেই "$A$ given $B$"।

### Formula / পদ্ধতি
**Addition rule:**
- General: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$
- Mutually exclusive (class note): $P(A \cup B) = P(A) + P(B)$
- Independent: $P(A \cup B) = P(A) + P(B) - P(A)\,P(B)$

⚠️ **Note-এ ভুল:** independent event-এর জন্য note-এ লেখা $P(A \cup B) = P(A) + P(B) + P(A)P(B)$। Sign ভুল। সঠিক: $P(A \cup B) = P(A) + P(B) - P(A)P(B)$। দুইটা coin দিয়ে quick check, $P(A) = P(B) = \frac{1}{2}$: note-এর formula দেয় $\frac{5}{4} > 1$, যেটা অসম্ভব।

**Probability distribution** (class note): "Probability distribution is a statistical function that describes the likelihood of a variable taking each value that it can possibly take."
1. **Discrete distribution:** binomial (3.4), geometric, hypergeometric (3.7), Poisson (3.5)।
2. **Continuous distribution:** uniform, normal (3.6), exponential।

💡 Note-এর discrete list-এ আছে binomial, geometric আর hypergeometric; Poisson-ও discrete (স্যার পরে এটাকে "a discrete distribution" বলে define করেছেন)।

⚠️ Mutually exclusive মানে independent **না**: exclusive মানে $P(A \cap B) = 0$, independent মানে $P(A \cap B) = P(A)P(B)$।

### উদাহরণ
**উদাহরণ 1 (class note, দুইটা coin).** দুইটা coin toss করা হলো। $S$ লেখো, আর $P(\text{two heads})$ ও $P(\text{at least one head})$ বের করো।
1. $S = \{HH, HT, TH, TT\}$, $n(S) = 4$।
2. দুইটা head: $A = \{HH\}$, $P(A) = \frac{1}{4}$।
3. অন্তত একটা head (একটা compound event): $\{HH, HT, TH\}$, তাই $P = \frac{3}{4}$।

**উত্তর:** $P(\text{two heads}) = \dfrac{1}{4}$, $P(\text{at least one head}) = \dfrac{3}{4}$

**উদাহরণ 2 (independent event, class-এর উদাহরণ).** দুইবার coin toss: $A$ = প্রথমবার head, $B$ = দ্বিতীয়বার tail। দেখাও $A$, $B$ independent এবং $P(A \cup B)$ বের করো।
1. $A = \{HH, HT\}$, $B = \{HT, TT\}$, তাই $P(A) = P(B) = \frac{1}{2}$।
2. $A \cap B = \{HT\}$, তাই $P(A \cap B) = \frac{1}{4} = \frac{1}{2} \cdot \frac{1}{2} = P(A)P(B)$। Independent।
3. $P(A \cup B) = \frac{1}{2} + \frac{1}{2} - \frac{1}{4} = \frac{3}{4}$। ✓ গুনে দেখো: $A \cup B = \{HH, HT, TT\}$, 4-এর মধ্যে 3।

**উত্তর:** independent; $P(A \cup B) = \dfrac{3}{4}$

**উদাহরণ 3 (joint, marginal, conditional).** দুইটা event-এর joint probability নিচে দেওয়া। $P(A)$, $P(B)$ আর $P(A/B)$ বের করো। $A$ আর $B$ কি independent?

| | $B$ | $B^c$ | Marginal |
|---|---|---|---|
| $A$ | $0.2$ | $0.3$ | $0.5$ |
| $A^c$ | $0.1$ | $0.4$ | $0.5$ |
| Marginal | $0.3$ | $0.7$ | $1$ |

1. Marginal: $P(A) = 0.2 + 0.3 = 0.5$, $P(B) = 0.2 + 0.1 = 0.3$ (joint probability-গুলো যোগ করো)।
2. Conditional: $P(A/B) = \dfrac{0.2}{0.3} = \dfrac{2}{3}$।
3. $P(A)P(B) = 0.15 \ne 0.2 = P(A \cap B)$, তাই independent না।

**উত্তর:** $P(A) = 0.5$, $P(B) = 0.3$, $P(A/B) = \dfrac{2}{3}$; independent না

📝 **Practice:** (1) একটা die roll করা হলো: $A$ = odd, $B$ = even। এরা কি mutually exclusive? Independent? *(উত্তর: mutually exclusive, $P(A \cap B) = 0$; independent না, কারণ $P(A)P(B) = \frac{1}{4} \ne 0$)* (2) $A$, $B$ independent, $P(A) = 0.3$, $P(B) = 0.5$। $P(A \cap B)$ আর $P(A \cup B)$ বের করো। *(উত্তর: $0.15$, $0.65$)* (3) Joint, marginal আর conditional probability define করো, এবং probability distribution-এর classification লেখো।

## 3.1 Binomial Theorem

### মূল ধারণা
Binomial theorem দিয়ে দুই-পদের একটা expression-এর power, $(a + b)^n$, গুণ না করেই expand করা যায়। Coefficient-গুলো হলো binomial coefficient $\binom{n}{k}$, মানে "choose $k$ from $n$"-এর সেই একই counting সংখ্যাগুলো। Binomial distribution (3.4)-এর পেছনেও এই counting tool-টাই কাজ করে।

### Formula / পদ্ধতি
$$(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^{k}, \qquad \binom{n}{k} = \dfrac{n!}{k!\,(n-k)!}$$

- **General term** ($(k+1)$-তম term): $$T_{k+1} = \binom{n}{k} a^{n-k} b^{k}$$
- মোট term আছে $n + 1$ টা। $a$-এর power $n$ থেকে কমে $0$ পর্যন্ত যায়; $b$-এর power $0$ থেকে বেড়ে $n$ পর্যন্ত যায়।
- Symmetry: $\binom{n}{k} = \binom{n}{n-k}$। সব coefficient-এর যোগফল: $a = b = 1$ বসাও, তাহলে $\sum_{k=0}^{n} \binom{n}{k} = 2^n$।
- **Middle term:** $n$ জোড় হলে middle term একটা, $T_{\frac{n}{2}+1}$। $n$ বিজোড় হলে দুইটা: $T_{\frac{n+1}{2}}$ এবং $T_{\frac{n+3}{2}}$।

**"$x^r$-এর coefficient বের করো" বা "term independent of $x$" টাইপ প্রশ্নের পদ্ধতি:**
1. General term $T_{k+1}$ লেখো।
2. $x$-এর সব power একসাথে করে একটা power $x^{(\dots)}$ বানাও।
3. ওই power-কে $r$-এর সমান ধরো (অথবা $0$-এর সমান, যদি term independent of $x$ চায়) এবং $k$ বের করো।
4. $k$-এর মান $T_{k+1}$-এ বসাও।

⚠️ Sign ঠিক রাখো: $(a - b)^n$-এ $b \to -b$ ধরো, তাই term-এ $(-1)^k$ থাকবে।

### উদাহরণ
**উদাহরণ 1 (class mock).** $x^3$-এর coefficient বের করো, $(1 + 2x)^5$-এ।
1. $T_{k+1} = \binom{5}{k} 1^{5-k} (2x)^k = \binom{5}{k} 2^k x^k$।
2. $x$-এর power হলো $k$, তাই $k = 3$।
3. Coefficient $= \binom{5}{3} \cdot 2^3 = 10 \cdot 8 = 80$।

**উত্তর:** $80$

**উদাহরণ 2.** $(1 + x)^4$ expand করো।
$$(1 + x)^4 = \binom{4}{0} + \binom{4}{1}x + \binom{4}{2}x^2 + \binom{4}{3}x^3 + \binom{4}{4}x^4 = 1 + 4x + 6x^2 + 4x^3 + x^4$$
✓ Coefficient-গুলোর যোগফল $= 16 = 2^4$।

**উদাহরণ 3.** Term independent of $x$ বের করো, $\left(x^2 - \dfrac{2}{x}\right)^6$-এ।
1. $T_{k+1} = \binom{6}{k} (x^2)^{6-k} \left(-\dfrac{2}{x}\right)^k = \binom{6}{k} (-2)^k x^{12 - 3k}$।
2. $x$-বর্জিত হতে হলে: $12 - 3k = 0 \Rightarrow k = 4$।
3. $T_5 = \binom{6}{4} (-2)^4 = 15 \cdot 16 = 240$।

**উত্তর:** $240$

📝 **Practice:** (1) $x^5$-এর coefficient বের করো, $(1 - x)^8$-এ। *(উত্তর: $-56$)* (2) $(x + 2)^8$-এর middle term বের করো। *(উত্তর: $T_5 = 1120x^4$)* (3) Term independent of $x$ বের করো, $\left(x + \dfrac{1}{x}\right)^6$-এ। *(উত্তর: $20$)*

## 3.2 Probability with Dice

### মূল ধারণা
**Random experiment** হলো এমন experiment যার outcome আগে থেকে ঠিকঠাক বলা যায় না (যেমন ছক্কা/die ছোড়া)। **Sample space** $S$ হলো সব সম্ভাব্য outcome-এর set। **Event** হলো $S$-এর একটা subset। সব outcome সমান সম্ভাব্য হলে probability মানে শুধু গোনা।

- একটা die: $S = \{1, 2, 3, 4, 5, 6\}$, তাই $n(S) = 6$।
- দুইটা die: $S = \{(i, j) : i, j = 1, \dots, 6\}$, তাই $n(S) = 6 \times 6 = 36$। Pair-টা ordered: $(1, 2)$ আর $(2, 1)$ আলাদা outcome।

### Formula / পদ্ধতি
- **Classical probability:** $$P(A) = \dfrac{n(A)}{n(S)} = \dfrac{\text{favourable outcomes}}{\text{total outcomes}}, \qquad 0 \le P(A) \le 1$$
- **Complement:** $P(A^c) = 1 - P(A)$। "অন্তত একটা (at least one)" টাইপ প্রশ্নে এটা ব্যবহার করো।
- **Addition rule:** $P(A \cup B) = P(A) + P(B) - P(A \cap B)$। $A$, $B$ যদি mutually exclusive হয় ($A \cap B = \emptyset$): $P(A \cup B) = P(A) + P(B)$।
- **Conditional probability** ($A$-এর probability, যখন জানি $B$ ঘটেছে): $$P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}, \qquad P(B) > 0$$ Dice-এর প্রশ্নে শুধু reduced sample space $B$-এর ভেতরে গোনো: $P(A \mid B) = \dfrac{n(A \cap B)}{n(B)}$।
- **Multiplication rule:** $P(A \cap B) = P(B)\,P(A \mid B)$।
- **Independent events:** $A$ আর $B$ independent হবে যদি $$P(A \cap B) = P(A)\,P(B)$$ (একইভাবে $P(A \mid B) = P(A)$)। একটা die-এর আলাদা আলাদা throw independent।

**দুই die-এর sum table** (36-এর মধ্যে কত উপায়ে):

| Sum | 2 | 3 | 4 | 5 | 6 | **7** | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| উপায় | 1 | 2 | 3 | 4 | 5 | **6** | 5 | 4 | 3 | 2 | 1 |

💡 উপায় $= 6 - \lvert s - 7 \rvert$, যেখানে sum হলো $s$। Table-টা $7$-এর দুই পাশে symmetric, আর এটাই সবচেয়ে সম্ভাব্য sum। ✓ মোট $= 36$।

⚠️ Mutually exclusive আর independent এক জিনিস **না**। Non-zero probability-র দুইটা exclusive event কখনো independent হতে পারে না।

### উদাহরণ
**উদাহরণ 1 (class mock).** দুইটা die ছোড়া হলো। $P(\text{sum} = 7)$ এবং $P(\text{sum} = 8)$ বের করো।
1. Sum $7$: $(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)$, তাই 6 উপায়। $P = \frac{6}{36} = \frac{1}{6}$।
2. Sum $8$: $(2,6), (3,5), (4,4), (5,3), (6,2)$, তাই 5 উপায়। $P = \frac{5}{36}$।

**উত্তর:** $P(\text{sum} = 7) = \dfrac{1}{6}$, $P(\text{sum} = 8) = \dfrac{5}{36}$

**উদাহরণ 2 (complement + conditional).** দুইটা die ছোড়া হলো। (a) $P(\text{at least one six})$ বের করো। (b) Sum $8$ দেওয়া থাকলে, একটা die-এ $3$ আসার probability বের করো।
1. (a) কোনো die-এই six নেই: $5 \times 5 = 25$ টা outcome। $P(\text{at least one six}) = 1 - \frac{25}{36} = \frac{11}{36}$।
2. (b) Reduced space $B = \{\text{sum } 8\}$-এ 5 টা outcome। এর মধ্যে $3$ আছে: $(3,5), (5,3)$, তাই 2 টা। $P = \frac{2}{5}$।

**উত্তর:** (a) $\dfrac{11}{36}$ (b) $\dfrac{2}{5}$

**উদাহরণ 3 (independence).** $A$ = "প্রথম die জোড়", $B$ = "sum $7$"। $A$ আর $B$ কি independent?
1. $P(A) = \frac{18}{36} = \frac{1}{2}$, $P(B) = \frac{1}{6}$।
2. $A \cap B = \{(2,5), (4,3), (6,1)\}$, তাই $P(A \cap B) = \frac{3}{36} = \frac{1}{12}$।
3. $P(A)\,P(B) = \frac{1}{2} \cdot \frac{1}{6} = \frac{1}{12} = P(A \cap B)$।

**উত্তর:** হ্যাঁ, $A$ আর $B$ independent।

📝 **Practice:** (1) দুইটা die: $P(\text{sum} \le 4)$ এবং $P(\text{product is even})$ বের করো। *(উত্তর: $\frac{1}{6}$, $\frac{3}{4}$)* (2) তিনটা die ছোড়া হলো। তিনটাতেই আলাদা সংখ্যা আসার probability বের করো। *(উত্তর: $\frac{120}{216} = \frac{5}{9}$)* (3) একটা die 3 বার ছোড়া হলো। $P(\text{at least one six})$ বের করো। *(উত্তর: $1 - \left(\frac{5}{6}\right)^3 = \frac{91}{216}$)*

## 3.3 Random Variables, Mean & Variance

### মূল ধারণা
**Random variable** $X$ হলো একটা rule যেটা experiment-এর প্রতিটা outcome-কে একটা সংখ্যা দেয় (যেমন $X$ = die-এর score, বা head-এর সংখ্যা)।
- **Discrete** $X$ আলাদা আলাদা value নেয় ($0, 1, 2, \dots$)। এটাকে describe করে **probability mass function (pmf)** $p(x) = P(X = x)$।
- **Continuous** $X$ একটা interval-এর যেকোনো value নিতে পারে। এটাকে describe করে **probability density function (pdf)** $f(x)$, আর probability মানে area: $P(a < X < b) = \int_a^b f(x)\,dx$। Continuous $X$-এর জন্য $P(X = a) = 0$।

**Mean** (expectation) $E(X) = \mu$ হলো long-run average। **Variance** $\text{Var}(X) = \sigma^2$ মাপে mean-এর চারপাশে কতটা ছড়ানো (spread); $\sigma$ হলো standard deviation।

**স্যারের definition (class note):**
- **PMF:** "The probability function of a discrete random variable x is called a pmf and is denoted by $p(x)$."
- **PDF:** "The probability distribution function of a continuous random variable x is called a PDF and is denoted by $f(x)$."
- **Expectation:** "For a discrete random variable x with PMF $p(x)$, the mathematical expectation of x is" $\mu = E(X) = \sum_x x\,p(x)$। "For a continuous random variable x with PDF $f(x)$" হলে এটা $\mu = E(X) = \int x f(x)\,dx$।
- "Mathematical expectation is also known as **population mean or expected value**."

### Formula / পদ্ধতি

| | Discrete (pmf) | Continuous (pdf) |
|---|---|---|
| শর্ত | $p(x) \ge 0$, $\sum p(x) = 1$ | $f(x) \ge 0$, $\int_{-\infty}^{\infty} f(x)\,dx = 1$ |
| Mean $E(X)$ | $\sum x\,p(x)$ | $\int x\,f(x)\,dx$ |
| $E(X^2)$ | $\sum x^2\,p(x)$ | $\int x^2 f(x)\,dx$ |

⭐ **Variance** (class note, স্যার star দিয়েছেন):
$$\sigma^2 = \text{Var}(X) = E[X - E(X)]^2 = E(X^2) - [E(X)]^2 = E(X^2) - \mu^2$$

⭐ **Standard deviation** (class note, স্যার star দিয়েছেন):
$$\sigma = \sqrt{\text{Var}(X)} = \sqrt{E(X^2) - \mu^2}$$

- Linear rule: $E(aX + b) = a\,E(X) + b$ এবং $\text{Var}(aX + b) = a^2\,\text{Var}(X)$ (constant যোগ করলে spread বদলায় না)।
- Independent $X, Y$-এর জন্য: $E(X + Y) = E(X) + E(Y)$ এবং $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y)$।

**Mathematical expectation-এর property** (class note): "Let c is a constant number, X and Y are two independent random variable."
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

⚠️ Property 10-এ **plus**: variance সবসময় যোগ হয়। Property 5, 9 আর 10-এর জন্য $X$ আর $Y$ independent হতে হবে; property 4 সবসময় সত্য।

**পদ্ধতি:** (1) অজানা constant থাকলে "total probability $= 1$" দিয়ে বের করো; (2) $E(X)$ বের করো; (3) $E(X^2)$ বের করো; (4) $\text{Var} = E(X^2) - [E(X)]^2$।

⚠️ $E(X^2) \ne [E(X)]^2$। Variance কখনো negative হয় না; negative আসলে আবার check করো।

### উদাহরণ
**উদাহরণ 1 (class mock).** একটা fair die-এর score $X$-এর mean আর variance বের করো।
1. $p(x) = \frac{1}{6}$, যেখানে $x = 1, \dots, 6$।
2. $E(X) = \dfrac{1 + 2 + 3 + 4 + 5 + 6}{6} = \dfrac{21}{6} = 3.5$।
3. $E(X^2) = \dfrac{1 + 4 + 9 + 16 + 25 + 36}{6} = \dfrac{91}{6}$।
4. $\text{Var}(X) = \dfrac{91}{6} - \left(\dfrac{7}{2}\right)^2 = \dfrac{182 - 147}{12} = \dfrac{35}{12}$।

**উত্তর:** $E(X) = 3.5$, $\text{Var}(X) = \dfrac{35}{12} \approx 2.9167$

**উদাহরণ 2.** একটা coin 3 বার toss করা হলো; $X$ = head-এর সংখ্যা। pmf, mean আর variance বের করো।
1. pmf: $P(X = 0) = \frac{1}{8}$, $P(X = 1) = \frac{3}{8}$, $P(X = 2) = \frac{3}{8}$, $P(X = 3) = \frac{1}{8}$। ✓ যোগফল $= 1$।
2. $E(X) = 0 + \frac{3}{8} + \frac{6}{8} + \frac{3}{8} = \frac{12}{8} = 1.5$।
3. $E(X^2) = 0 + \frac{3}{8} + \frac{12}{8} + \frac{9}{8} = 3$।
4. $\text{Var}(X) = 3 - 1.5^2 = 0.75$।

**উত্তর:** $E(X) = 1.5$, $\text{Var}(X) = 0.75$

**উদাহরণ 3 (pdf).** $f(x) = kx$ যখন $0 \le x \le 2$, অন্যথায় $0$। $k$, $E(X)$ আর $\text{Var}(X)$ বের করো।
1. $\int_0^2 kx\,dx = 2k = 1 \Rightarrow k = \frac{1}{2}$।
2. $E(X) = \int_0^2 x \cdot \frac{x}{2}\,dx = \left[\frac{x^3}{6}\right]_0^2 = \frac{4}{3}$।
3. $E(X^2) = \int_0^2 \frac{x^3}{2}\,dx = \left[\frac{x^4}{8}\right]_0^2 = 2$।
4. $\text{Var}(X) = 2 - \frac{16}{9} = \frac{2}{9}$।

**উত্তর:** $k = \dfrac{1}{2}$, $E(X) = \dfrac{4}{3}$, $\text{Var}(X) = \dfrac{2}{9}$

**উদাহরণ 4 (class note, company profit).** একটা company নতুন product launch করছে। প্রথম বছরের net profit "successful" হলে Rs. 3 million, "moderately successful" হলে Rs. 1 million, আর "unsuccessful" হলে Rs. 1 million loss; probability যথাক্রমে $0.25$, $0.40$ আর $0.35$। প্রথম বছরের net profit-এর expected value আর standard deviation বের করো। Success status যা-ই হোক, Rs. 0.2 million fixed cost থাকলে expected net profit কত, সেটাও বের করো।

ধরো $X$ = প্রথম বছরের net profit (Rs. million)।

| $x$ | $3$ | $1$ | $-1$ |
|---|---|---|---|
| $p(x)$ | $0.25$ | $0.40$ | $0.35$ |

1. ✓ $0.25 + 0.40 + 0.35 = 1$।
2. $E(X) = \sum x\,p(x) = 3(0.25) + 1(0.40) + (-1)(0.35) = 0.75 + 0.40 - 0.35 = 0.8$ million।
3. $E(X^2) = \sum x^2 p(x) = 9(0.25) + 1(0.40) + 1(0.35) = 2.25 + 0.40 + 0.35 = 3$।
4. $\text{Var}(X) = E(X^2) - [E(X)]^2 = 3 - (0.8)^2 = 3 - 0.64 = 2.36$।
5. $SD = \sqrt{2.36} \approx 1.54$ million।
6. Fixed cost: property 3 দিয়ে, $E(X - 0.2) = E(X) - 0.2 = 0.8 - 0.2 = 0.6$ million। (Property 8 অনুযায়ী SD বদলায় না।)

**উত্তর:** $E(X) = 0.8$ million, $\text{Var}(X) = 2.36$, $SD \approx 1.54$ million; fixed cost সহ expected net profit $= 0.6$ million

📝 **Practice:** (1) দুইটা die-এর sum-এর mean আর variance বের করো। *(উত্তর: $7$, $\frac{35}{6}$)* (2) $f(x) = 3x^2$, $[0, 1]$-এ: $E(X)$ আর $\text{Var}(X)$ বের করো। *(উত্তর: $\frac{3}{4}$, $\frac{3}{80}$)* (3) যদি $E(X) = 3.5$ এবং $\text{Var}(X) = \frac{35}{12}$ হয়, তাহলে $E(2X + 1)$ আর $\text{Var}(2X + 1)$ বের করো। *(উত্তর: $8$, $\frac{35}{3}$)*

## 3.4 Binomial Distribution

### মূল ধারণা
Binomial distribution গোনে $n$ বার repeated trial-এ কতবার **success** হলো। এটা খাটে যখন (Bernoulli trials):
1. Trial-এর সংখ্যা $n$ fixed।
2. প্রতিটা trial-এর মাত্র দুইটা outcome: success অথবা failure।
3. Success-এর probability $p$ প্রতিটা trial-এ একই ($q = 1 - p$)।
4. Trial-গুলো independent।

তখন $X$ = success-এর সংখ্যা, আর $X \sim B(n, p)$।

### Formula / পদ্ধতি
$$P(X = k) = \binom{n}{k} p^{k} q^{\,n-k}, \qquad k = 0, 1, \dots, n, \quad q = 1 - p$$

- ✓ Total probability: binomial theorem (3.1) দিয়ে $\sum_{k=0}^{n} \binom{n}{k} p^k q^{n-k} = (q + p)^n = 1^n = 1$। এজন্যই এর নাম "binomial"।
- **Mean** $= np$, **Variance** $= npq$, **SD** $= \sqrt{npq}$।
- স্যারের notation (class note): $P(X = x) = \binom{n}{x} p^x q^{n-x}$, একই formula, শুধু $x$ বসেছে $k$-এর জায়গায়।
- স্যারের পদ্ধতি (class note): "find the probability distribution of $X$" এলে সব value $x = 0, 1, \dots, n$ লেখো, প্রতিটার $P(X = x)$ বের করো, একটা table-এ বসাও আর check করো $\sum P(x) = 1$।

**Mean-এর proof** (সংক্ষেপে)। $k\binom{n}{k} = n\binom{n-1}{k-1}$ ব্যবহার করো:
$$E(X) = \sum_{k=1}^{n} k\binom{n}{k} p^k q^{n-k} = np \sum_{k=1}^{n} \binom{n-1}{k-1} p^{k-1} q^{n-k} = np\,(p + q)^{n-1} = np$$
একইভাবে $E[X(X-1)] = n(n-1)p^2$, তাই $\text{Var}(X) = n(n-1)p^2 + np - n^2p^2 = np(1 - p) = npq$।

**পদ্ধতি:** (1) $n$, $p$, $q$ আর "success" কী সেটা ঠিক করো; (2) event-টা $k$ দিয়ে লেখো; (3) "at least" হলে complement নাও: $P(X \ge 1) = 1 - q^n$।

⚠️ Binomial-এ variance সবসময় mean-এর চেয়ে ছোট ($npq < np$)। "Mean 4, variance 5" অসম্ভব।

### উদাহরণ
**উদাহরণ 1 (class mock).** একটা fair coin 10 বার toss করা হলো। $P(\text{exactly 3 heads})$ বের করো।
1. $n = 10$, $p = q = \frac{1}{2}$, $k = 3$।
2. $P(X = 3) = \binom{10}{3} \left(\frac{1}{2}\right)^{10} = \dfrac{120}{1024}$।

**উত্তর:** $\dfrac{120}{1024} = \dfrac{15}{128} \approx 0.1172$

**উদাহরণ 2 (class mock).** একটা die 5 বার roll করা হলো। $P(\text{exactly two sixes})$ বের করো।
1. $n = 5$, $p = \frac{1}{6}$, $q = \frac{5}{6}$, $k = 2$।
2. $P(X = 2) = \binom{5}{2} \left(\frac{1}{6}\right)^2 \left(\frac{5}{6}\right)^3 = 10 \cdot \dfrac{125}{7776} = \dfrac{1250}{7776}$।

**উত্তর:** $\dfrac{1250}{7776} \approx 0.1608$

**উদাহরণ 3 (mean আর variance).** একটা die 30 বার ছোড়া হলো। Six-এর সংখ্যার mean আর variance বের করো।
1. $n = 30$, $p = \frac{1}{6}$, $q = \frac{5}{6}$।
2. Mean $= np = 5$। Variance $= npq = 30 \cdot \frac{1}{6} \cdot \frac{5}{6} = \frac{25}{6}$।

**উত্তর:** Mean $= 5$, Variance $= \dfrac{25}{6} \approx 4.1667$

**উদাহরণ 4 (class note, Problem 1).** ভালোভাবে shuffle করা 52 card-এর deck থেকে **with replacement** একটার পর একটা দুইটা card টানা হলো। $X$ = ace-এর সংখ্যা, এর probability distribution বের করো।
1. With replacement, তাই draw-গুলো independent: binomial, $n = 2$, $p = \frac{4}{52}$, $q = \frac{48}{52}$। Value $x = 0, 1, 2$।
2. $x = 0$ (দুইটাই non-ace): $P(X = 0) = q \cdot q = \left(\frac{48}{52}\right)^2 = \frac{144}{169}$।
3. $x = 1$ (আগে ace পরে non-ace, অথবা আগে non-ace পরে ace): $P(X = 1) = pq + qp = 2pq = 2 \cdot \frac{4}{52} \cdot \frac{48}{52} = \frac{24}{169}$।
4. $x = 2$: $P(X = 2) = p \cdot p = \left(\frac{4}{52}\right)^2 = \frac{1}{169}$।

| $x$ | $0$ | $1$ | $2$ |
|---|---|---|---|
| $P(X = x)$ | $\frac{144}{169} \approx 0.8521$ | $\frac{24}{169} \approx 0.1420$ | $\frac{1}{169} \approx 0.0059$ |

✓ $\sum P(x) = \frac{144 + 24 + 1}{169} = 1$।

**উত্তর:** $P(X = 0) = \dfrac{144}{169}$, $P(X = 1) = \dfrac{24}{169}$, $P(X = 2) = \dfrac{1}{169}$

**উদাহরণ 5 (class note, Problem 2).** একটা fair six-sided die 2 বার roll করা হলো। $X$ = কতবার 6 আসে। $X$-এর probability distribution বের করো।
1. $n = 2$, $p = \frac{1}{6}$, $q = 1 - \frac{1}{6} = \frac{5}{6}$। Value $x = 0, 1, 2$।
2. $P(X = 0) = \binom{2}{0}\left(\frac{1}{6}\right)^0\left(\frac{5}{6}\right)^2 = 1 \cdot 1 \cdot \frac{25}{36} = \frac{25}{36}$।
3. $P(X = 1) = \binom{2}{1}\left(\frac{1}{6}\right)^1\left(\frac{5}{6}\right)^{1} = 2 \cdot \frac{1}{6} \cdot \frac{5}{6} = \frac{10}{36} = \frac{5}{18}$।
4. $P(X = 2) = \binom{2}{2}\left(\frac{1}{6}\right)^2\left(\frac{5}{6}\right)^0 = \frac{1}{36}$।

| $x$ | $0$ | $1$ | $2$ |
|---|---|---|---|
| $P(X = x)$ | $\frac{25}{36} \approx 0.6944$ | $\frac{5}{18} \approx 0.2778$ | $\frac{1}{36} \approx 0.0278$ |

✓ $\sum P(x) = \frac{25 + 10 + 1}{36} = 1$।

⚠️ Note-এ $x = 1$-এর coefficient দেখতে $\binom{2}{2}$-এর মতো; এটা হবে $\binom{2}{1} = 2$ (note পরে 2-ই ব্যবহার করেছে, তাই উত্তর ঠিক আছে)।

**উত্তর:** $P(X = 0) = \dfrac{25}{36}$, $P(X = 1) = \dfrac{5}{18}$, $P(X = 2) = \dfrac{1}{36}$

📝 **Practice:** (1) একটা die 4 বার ছোড়া হলো। $P(\text{at least one six})$ বের করো। *(উত্তর: $1 - \left(\frac{5}{6}\right)^4 = \frac{671}{1296} \approx 0.5177$)* (2) একটা binomial variable-এর mean $4$ আর variance $3$। $n$ আর $p$ বের করো। *(উত্তর: $q = \frac{3}{4}$, $p = \frac{1}{4}$, $n = 16$)* (3) একটা coin 4 বার toss করা হলো। $P(\text{at least one head})$ বের করো। *(উত্তর: $\frac{15}{16}$)*

## 3.7 Hypergeometric Distribution

### মূল ধারণা
Hypergeometric distribution success গোনে যখন আমরা দুই ধরনের item থাকা একটা ছোট, finite population থেকে **without replacement** টানি (লাল আর কালো ball, ভালো আর defective item)। প্রতিবার টানার পর population বদলে যায়, তাই $p$ constant থাকে না আর draw-গুলো independent না। Binomial-এর condition 3 আর 4 fail করে।

> স্যারের remark (class note, urn problem): "Binomial না কারণ Selection Process চলে আসে, তাই Hyper geometric", মানে *selection process চলে আসে বলে binomial না, তাই hypergeometric*।

Set-up: $N$ টা item-এর একটা population-এ $K$ টা success আর $N - K$ টা failure। আমরা without replacement $n$ টা item টানি; $X$ = যতগুলো success উঠল।

### Formula / পদ্ধতি
$$P(X = x) = \dfrac{\binom{K}{x}\binom{N-K}{n-x}}{\binom{N}{n}}$$

- স্যার লেখেন ${}^nC_r$, মানে $\binom{n}{r}$। Urn problem-এর জন্য (class note): $$P(X = x) = \dfrac{{}^4C_x \cdot {}^6C_{3-x}}{{}^{10}C_3}, \qquad x = 0, 1, 2, 3$$
- কেন কাজ করে: $x$ টা success বাছো $K$ থেকে আর $n - x$ টা failure বাছো $N - K$ থেকে, তারপর ভাগ করো $n$ টা item $N$ থেকে বাছার সব উপায় দিয়ে।
- **Mean** $= \dfrac{nK}{N}$ ($p = \frac{K}{N}$ নিলে binomial-এর মতোই)। Variance $= n\,\dfrac{K}{N}\,\dfrac{N-K}{N}\,\dfrac{N-n}{N-1}$ (binomial-এর চেয়ে ছোট)।

**পদ্ধতি:** (1) $N$, $K$, $N - K$, $n$ আর সম্ভাব্য $x$ বের করো; (2) মোট উপায় ${}^NC_n$; (3) প্রতিটা $x$-এর জন্য উপায় $= {}^KC_x \cdot {}^{N-K}C_{n-x}$; (4) table বানাও আর check করো $\sum P(x) = 1$।

⚠️ Urn problem-এ $x = 3$-এর জন্য দ্বিতীয় factor হলো ${}^6C_0$ (index $3 - x = 0$)। Note-এ এটা দেখতে ${}^6C_6$-এর মতো; value দুইভাবেই 1, কিন্তু লেখো ${}^6C_0$।

### উদাহরণ
**উদাহরণ 1 (class note, Problem 3).** একটা urn-এ 4 টা লাল আর 6 টা কালো ball (মোট 10 টা)। Random-ভাবে একটা একটা করে **without replacement** তিনটা ball টানা হলো। $X$ = লাল ball-এর সংখ্যা। $X$-এর probability distribution বের করো।
1. $N = 10$, $K = 4$ লাল, $N - K = 6$ কালো, $n = 3$, তাই $X = 0, 1, 2, 3$। Without replacement, তাই hypergeometric, binomial না।
2. মোট উপায়: ${}^{10}C_3 = \dfrac{10!}{3!\,(10-3)!} = 120$।
3. প্রতিটা value:

| $x$ | উপায় ${}^4C_x \cdot {}^6C_{3-x}$ | $P(X = x)$ |
|---|---|---|
| $0$ | $1 \cdot 20 = 20$ | $\frac{20}{120} = \frac{1}{6}$ |
| $1$ | $4 \cdot 15 = 60$ | $\frac{60}{120} = \frac{1}{2}$ |
| $2$ | $6 \cdot 6 = 36$ | $\frac{36}{120} = \frac{3}{10}$ |
| $3$ | $4 \cdot 1 = 4$ | $\frac{4}{120} = \frac{1}{30}$ |

4. ✓ $\sum P(x) = \frac{20 + 60 + 36 + 4}{120} = 1$।
5. Mean: $E(X) = \frac{nK}{N} = \frac{3 \cdot 4}{10} = 1.2$। ✓ $0 \cdot \frac{1}{6} + 1 \cdot \frac{1}{2} + 2 \cdot \frac{3}{10} + 3 \cdot \frac{1}{30} = 1.2$।

**উত্তর:** $P(X = 0) = \dfrac{1}{6}$, $P(X = 1) = \dfrac{1}{2}$, $P(X = 2) = \dfrac{3}{10}$, $P(X = 3) = \dfrac{1}{30}$

**উদাহরণ 2 (তুলনা).** একই urn, কিন্তু **with replacement**। এখন প্রতিটা draw-এ $p = \frac{4}{10} = 0.4$ আর draw-গুলো independent, তাই $X \sim B(3, 0.4)$:
$$P(X = 0, 1, 2, 3) = 0.216,\ 0.432,\ 0.288,\ 0.064$$
Mean এখনো $np = 1.2$, কিন্তু probability-গুলো উদাহরণ 1 থেকে আলাদা।

**Binomial বনাম hypergeometric:**

| | Binomial | Hypergeometric |
|---|---|---|
| Draw | With replacement (independent trial) | Without replacement |
| প্রতি draw-এ $p$ | Constant | প্রতিবার টানার পর বদলায় |
| pmf | $\binom{n}{x}p^x q^{n-x}$ | $\dfrac{\binom{K}{x}\binom{N-K}{n-x}}{\binom{N}{n}}$ |
| Mean | $np$ | $\dfrac{nK}{N}$ |
| Class-এর উদাহরণ | With replacement দুইটা card, ace | Urn, without replacement 3 টা ball |

💡 $N$ যদি $n$-এর চেয়ে অনেক বড় হয়, কয়েকটা item সরালে $p$ প্রায় বদলায় না, তাই hypergeometric তখন $p = \frac{K}{N}$-সহ binomial-এর খুব কাছাকাছি।

📝 **Practice:** (1) একটা box-এ 5 টা ভালো আর 3 টা defective bulb। Without replacement দুইটা টানা হলো। $X$ = defective bulb-এর সংখ্যা, এর distribution বের করো। *(উত্তর: $\frac{5}{14}$, $\frac{15}{28}$, $\frac{3}{28}$)* (2) Urn problem-এ $P(\text{at least one red})$ বের করো। *(উত্তর: $1 - \frac{1}{6} = \frac{5}{6}$)* (3) Without replacement টানলে কেন binomial হয় না, ব্যাখ্যা করো।

## 3.5 Poisson Distribution (λ)

⭐⭐ **সবচেয়ে সম্ভাব্য BIG question।** Definition, conditions, দুইটা proof আর limit derivation হুবহু শিখে ফেলো।

### মূল ধারণা
Poisson distribution একটা fixed interval-এ (সময়, দৈর্ঘ্য, ক্ষেত্রফল বা আয়তন) কয়টা event ঘটবে তার probability দেয়, যখন event-গুলো independently এবং একটা constant average rate $\lambda$-তে ঘটে। উদাহরণ: switchboard-এ মিনিটে কয়টা call, সপ্তাহে কয়টা accident, প্রতি page-এ কয়টা printing error, বড় batch-এ কয়টা defective item।

**Definition.** একটা discrete random variable $X$, যেটা $0, 1, 2, \dots$ value নেয়, parameter $\lambda > 0$ সহ Poisson distribution follow করে, লেখা হয় $X \sim P(\lambda)$, যদি
$$P(X = k) = \dfrac{e^{-\lambda} \lambda^{k}}{k!}, \qquad k = 0, 1, 2, \dots$$

**স্যারের definition (class note):** "The poisson distribution is a discrete distribution used to model the numbers of occurrences of an event in a fixed interval of time, space, or volume, where,
- events occur independently;
- the average rate $\lambda$ of occurrences is constant."

স্যারের notation (class note): $$P(X = x) = \dfrac{e^{-\lambda}\lambda^x}{x!}, \qquad x = 0, 1, 2, \dots$$ "where $\lambda$ is the mean"; mean $\lambda = E[X]$, variance $\lambda = \text{Var}[X]$। (একই formula; স্যার $x$ লেখেন, এই outline-এ $k$।)

**Conditions (কখন ব্যবহার করবে):**
1. Event-গুলো একটা একটা করে এবং একে অপরের থেকে independently ঘটে।
2. প্রতি interval-এ average rate $\lambda$ constant।
3. খুব ছোট interval-এ একটা event ঘটার probability ওই interval-এর দৈর্ঘ্যের সমানুপাতিক; ঠিক একই মুহূর্তে দুইটা event ঘটা অসম্ভব।
4. বাস্তবে: binomial যেখানে $n$ বড় আর $p$ ছোট (rare event), এবং $\lambda = np$।

### Formula / পদ্ধতি
- **pmf:** $P(X = k) = \dfrac{e^{-\lambda}\lambda^k}{k!}$। **Mean $= \lambda$, Variance $= \lambda$, SD $= \sqrt{\lambda}$।**
- কাজের value: $P(X = 0) = e^{-\lambda}$, $P(X = 1) = \lambda e^{-\lambda}$, $P(X = 2) = \dfrac{\lambda^2}{2} e^{-\lambda}$।
- **Recurrence:** $P(X = k + 1) = \dfrac{\lambda}{k + 1}\,P(X = k)$।
- **Rate scaling:** rate যদি প্রতি মিনিটে $\lambda$ হয়, তাহলে $t$ মিনিটের জন্য $\lambda t$ নাও।
- "At least" প্রশ্ন: $P(X \ge 2) = 1 - P(X = 0) - P(X = 1)$।

**✓ এটা একটা valid pmf।** প্রতিটা term $\ge 0$, আর $e^{\lambda} = \sum_{k=0}^{\infty} \dfrac{\lambda^k}{k!}$ ব্যবহার করে:
$$\sum_{k=0}^{\infty} \dfrac{e^{-\lambda}\lambda^k}{k!} = e^{-\lambda} \sum_{k=0}^{\infty} \dfrac{\lambda^k}{k!} = e^{-\lambda} e^{\lambda} = 1$$

**Proof 1: Mean $= \lambda$।**
1. Definition অনুযায়ী, $E(X) = \sum_{k=0}^{\infty} k \cdot \dfrac{e^{-\lambda}\lambda^k}{k!}$। $k = 0$ term-টা $0$, তাই $k = 1$ থেকে শুরু করো।
2. $k \ge 1$-এর জন্য, $\dfrac{k}{k!} = \dfrac{1}{(k-1)!}$। তাই $$E(X) = e^{-\lambda} \sum_{k=1}^{\infty} \dfrac{\lambda^k}{(k-1)!} = \lambda e^{-\lambda} \sum_{k=1}^{\infty} \dfrac{\lambda^{k-1}}{(k-1)!}$$
3. $m = k - 1$ বসাও: $\sum_{m=0}^{\infty} \dfrac{\lambda^m}{m!} = e^{\lambda}$।
4. $$E(X) = \lambda e^{-\lambda} e^{\lambda} = \lambda$$

**Proof 2: Variance $= \lambda$** ($E[X(X-1)]$ দিয়ে, যেটা factorial-কে সুন্দরভাবে cancel করে)।
1. $$E[X(X-1)] = \sum_{k=0}^{\infty} k(k-1) \dfrac{e^{-\lambda}\lambda^k}{k!}$$ $k = 0$ আর $k = 1$ term দুটো $0$, তাই $k = 2$ থেকে শুরু করো।
2. $k \ge 2$-এর জন্য, $\dfrac{k(k-1)}{k!} = \dfrac{1}{(k-2)!}$। তাই $$E[X(X-1)] = \lambda^2 e^{-\lambda} \sum_{k=2}^{\infty} \dfrac{\lambda^{k-2}}{(k-2)!} = \lambda^2 e^{-\lambda} e^{\lambda} = \lambda^2$$
3. $E(X^2) = E[X(X-1)] + E(X) = \lambda^2 + \lambda$।
4. $$\text{Var}(X) = E(X^2) - [E(X)]^2 = \lambda^2 + \lambda - \lambda^2 = \lambda$$

**অতএব mean $=$ variance $= \lambda$।** (এই সমতাটাই Poisson distribution-এর fingerprint।)

**Proof 3: Binomial-এর limit হিসেবে Poisson।** ধরো $X \sim B(n, p)$, যেখানে $n \to \infty$, $p \to 0$, আর $np = \lambda$ fixed, তাই $p = \dfrac{\lambda}{n}$।
1. Binomial pmf থেকে শুরু করো: $$P(X = k) = \binom{n}{k} p^k (1 - p)^{n-k} = \dfrac{n(n-1)(n-2)\cdots(n-k+1)}{k!} \left(\dfrac{\lambda}{n}\right)^k \left(1 - \dfrac{\lambda}{n}\right)^{n-k}$$
2. ওপরের $k$ টা factor-এর প্রতিটাকে একটা করে $n$ দিয়ে ভাগ করো, $n^k$ থেকে নিয়ে: $$P(X = k) = \dfrac{\lambda^k}{k!} \cdot \left[1 \cdot \left(1 - \dfrac{1}{n}\right)\left(1 - \dfrac{2}{n}\right)\cdots\left(1 - \dfrac{k-1}{n}\right)\right] \cdot \left(1 - \dfrac{\lambda}{n}\right)^{n} \cdot \left(1 - \dfrac{\lambda}{n}\right)^{-k}$$
3. $n \to \infty$ limit নাও ($k$ আর $\lambda$ fixed):
   - Bracket-এর প্রতিটা factor $\left(1 - \frac{r}{n}\right) \to 1$, আর এরকম factor মাত্র $k$ টা, তাই bracket $\to 1$।
   - $\left(1 - \frac{\lambda}{n}\right)^{n} \to e^{-\lambda}$ (standard limit $\lim_{n \to \infty} \left(1 + \frac{x}{n}\right)^n = e^x$, যেখানে $x = -\lambda$)।
   - $\left(1 - \frac{\lambda}{n}\right)^{-k} \to 1^{-k} = 1$।
4. অতএব $$\lim_{n \to \infty} P(X = k) = \dfrac{\lambda^k}{k!} \cdot 1 \cdot e^{-\lambda} \cdot 1 = \dfrac{e^{-\lambda}\lambda^k}{k!}$$ যেটা Poisson pmf। $\blacksquare$

💡 Rule of thumb: Poisson approximation ব্যবহার করো যখন $n \ge 20$ এবং $p \le 0.05$ (অথবা $n$ বড়, $np$ মাঝারি)।

### উদাহরণ
**উদাহরণ 1 (class mock).** Call আসে $\lambda = 2$ প্রতি মিনিটে। এক মিনিটে $P(\text{no call})$ আর $P(\text{at most 2 calls})$ বের করো।
1. $P(X = 0) = e^{-2} = 0.1353$।
2. $P(X \le 2) = e^{-2}\left(1 + 2 + \dfrac{2^2}{2!}\right) = 5e^{-2} = 0.6767$।

**উত্তর:** $P(X = 0) \approx 0.1353$, $P(X \le 2) \approx 0.6767$

**উদাহরণ 2 (class mock, Poisson approximation).** 2% item defective। $n = 100$-এর একটা sample-এ $P(\text{none defective})$ বের করো।
1. $n$ বড়, $p = 0.02$ ছোট, তাই Poisson নাও, $\lambda = np = 100 \times 0.02 = 2$।
2. $P(X = 0) = e^{-2} \approx 0.1353$।
3. ✓ Exact binomial: $(0.98)^{100} \approx 0.1326$, খুবই কাছাকাছি।

**উত্তর:** $e^{-2} \approx 0.1353$

**উদাহরণ 3 ($\lambda$ বের করো).** একটা Poisson variable-এর জন্য $P(X = 1) = P(X = 2)$। $\lambda$, mean আর variance বের করো।
1. $\lambda e^{-\lambda} = \dfrac{\lambda^2}{2} e^{-\lambda}$।
2. $\lambda e^{-\lambda}$ দিয়ে ভাগ করো ($\lambda > 0$): $1 = \dfrac{\lambda}{2} \Rightarrow \lambda = 2$।

**উত্তর:** $\lambda = 2$, তাই mean $=$ variance $= 2$।

**উদাহরণ 4 (big-question style).** একটা দোকানে ঘণ্টায় গড়ে 4 জন customer আসে (Poisson)। এক ঘণ্টায় $P(X = 0)$, $P(X = 2)$ আর $P(X \ge 2)$ বের করো।
1. $P(X = 0) = e^{-4} = 0.0183$।
2. $P(X = 2) = \dfrac{4^2}{2!} e^{-4} = 8e^{-4} = 0.1465$।
3. $P(X \ge 2) = 1 - e^{-4}(1 + 4) = 1 - 5e^{-4} = 0.9084$।

**উত্তর:** $0.0183$, $0.1465$, $0.9084$

**উদাহরণ 5 (class note).** $\lambda = 3$। $P(X = 5)$ বের করো।
1. $P(X = 5) = \dfrac{e^{-3}\,3^5}{5!} = \dfrac{243\,e^{-3}}{120}$।
2. $e^{-3} = 0.0498$, তাই $P(X = 5) = 2.025 \times 0.0498 \approx 0.1008$।

**উত্তর:** $P(X = 5) \approx 0.1008$

**উদাহরণ 6 (class note, Problem 1, bookstore).** একটা bookstore একটা নির্দিষ্ট textbook দিনে গড়ে 3 কপি বিক্রি করে। বিক্রি Poisson distribution follow করে ধরে নিয়ে, কোনো একদিন একটাও কপি বিক্রি না হওয়ার probability বের করো।
1. দেওয়া আছে $\lambda = 3$, $x = 0$।
2. $P(X = 0) = \dfrac{e^{-\lambda}\lambda^x}{x!} = \dfrac{e^{-3}\,3^0}{0!} = \dfrac{e^{-3} \times 1}{1} = e^{-3}$।

**উত্তর:** $P(X = 0) = e^{-3} \approx 0.0498$

**তিনটা distribution-এর তুলনা:**

| Distribution | ধরন | pmf / pdf | Mean | Variance | কখন ব্যবহার করবে |
|---|---|---|---|---|---|
| Binomial $B(n, p)$ | Discrete, $k = 0, \dots, n$ | $\binom{n}{k}p^k q^{n-k}$ | $np$ | $npq$ | Fixed $n$ টা trial, দুইটা outcome |
| Poisson $P(\lambda)$ | Discrete, $k = 0, 1, 2, \dots$ | $\dfrac{e^{-\lambda}\lambda^k}{k!}$ | $\lambda$ | $\lambda$ | একটা interval-এ rare event |
| Normal $N(\mu, \sigma^2)$ | Continuous, $-\infty < x < \infty$ | $\dfrac{1}{\sigma\sqrt{2\pi}}e^{-\frac{(x-\mu)^2}{2\sigma^2}}$ | $\mu$ | $\sigma^2$ | Measurement (উচ্চতা, নম্বর, error) |

📝 **Practice:** (1) একটা Poisson variable-এর জন্য $P(X = 2) = P(X = 3)$। $\lambda$ আর $P(X = 0)$ বের করো। *(উত্তর: $\lambda = 3$, $e^{-3} \approx 0.0498$)* (2) সপ্তাহে $1.5$ টা করে accident হয়। $P(\text{at most one accident in a week})$ বের করো। *(উত্তর: $2.5e^{-1.5} \approx 0.5578$)* (3) দেখাও যে Poisson probability-গুলোর যোগফল $1$, এবং recurrence $P(X = k+1) = \frac{\lambda}{k+1}P(X = k)$ derive করো।

## 3.6 Normal (Gaussian) Distribution

### মূল ধারণা
Normal (Gaussian) distribution হলো সবচেয়ে গুরুত্বপূর্ণ **continuous** distribution। অনেক measurement (উচ্চতা, exam-এর নম্বর, measurement error) এটা follow করে, আর এটা অনেক distribution-এর limit (বড় $n$-এর জন্য binomial)। এর graph হলো bell curve।

**স্যারের definition (class note):** "The normal distribution is a continuous probability distribution that models many natural and real world phenomena. It is characterized by its symmetric, bell shaped curve, where,
- the highest point (mean) represents the most probable value;
- probabilities decrease as you move away from the mean."

### Formula / পদ্ধতি
$X \sim N(\mu, \sigma^2)$-এর **pdf**:
$$f(x) = \dfrac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{(x - \mu)^2}{2\sigma^2}}, \qquad -\infty < x < \infty$$

স্যারের notation (class note), একই formula: $$f_X(x) = \dfrac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{1}{2}\left(\frac{x - \mu}{\sigma}\right)^2}$$ mean $\mu = E[X]$ আর variance $\sigma^2 = \text{Var}[X]$। Note-এ এটাকে "PMF" বলা হয়েছে; continuous variable-এর জন্য সঠিক নাম **PDF**।

**বৈশিষ্ট্য (Properties):**
1. Bell-shaped এবং $x = \mu$-এর দুই পাশে symmetric।
2. Mean $=$ median $=$ mode $= \mu$। Variance $= \sigma^2$।
3. Curve-এর নিচে মোট area $= 1$; curve কখনো $x$-axis ছোঁয় না (asymptotic)।
4. সর্বোচ্চ উচ্চতা $f(\mu) = \dfrac{1}{\sigma\sqrt{2\pi}}$। $\sigma$ বড় হলে curve আরও চ্যাপ্টা আর চওড়া হয়।
5. Point of inflection $x = \mu \pm \sigma$-তে।

**Standardise করা।** প্রতিটা normal variable-কে standard normal $Z \sim N(0, 1)$ বানানো যায়:
$$Z = \dfrac{X - \mu}{\sigma}, \qquad \phi(z) = \dfrac{1}{\sqrt{2\pi}} e^{-z^2/2}$$
Table দেয় $\Phi(z) = P(Z \le z)$ ($z$-এর বাম দিকের area)।

**Table-এর rule:**
- $P(Z > a) = 1 - \Phi(a)$
- $P(Z < -a) = 1 - \Phi(a)$ (symmetry)
- $P(a < Z < b) = \Phi(b) - \Phi(a)$
- $P(-a < Z < a) = 2\Phi(a) - 1$

যে table value-গুলো লাগবে: $\Phi(1) = 0.8413$, $\Phi(1.25) = 0.8944$, $\Phi(1.5) = 0.9332$, $\Phi(2) = 0.9772$, $\Phi(3) = 0.99865$।

**Empirical rule (68–95–99.7):**

| Interval | Probability |
|---|---|
| $\mu \pm \sigma$ | $68.27\%$ |
| $\mu \pm 2\sigma$ | $95.45\%$ |
| $\mu \pm 3\sigma$ | $99.73\%$ |

**পদ্ধতি:** (1) প্রতিটা $x$-কে $z = \frac{x - \mu}{\sigma}$-তে convert করো; (2) bell curve আঁকো আর area shade করো; (3) table-এর rule ব্যবহার করো।

⚠️ $N(50, 10^2)$-এ $\sigma = 10$, $100$ না। ⚠️ Continuous variable-এর জন্য $P(X < a) = P(X \le a)$।

> ⚠️ **Class note-এ ভুল (নিচের দুইটা normal problem-এই).** Note-এ $x$-এর মান pdf formula-তে বসানো হয়েছে, যেমন $P(X > 85) = \frac{1}{10\sqrt{2\pi}}e^{-\frac{1}{2}\left(\frac{85-70}{10}\right)^2}$। এই সংখ্যাটা শুধু $x$-এ **curve-এর উচ্চতা**: $f(85) \approx 0.0130$ আর $f(575) \approx 0.0026$। উচ্চতা কোনো probability না। Continuous variable-এর জন্য $P(X = a) = 0$; probability হলো curve-এর নিচের **area**, আর সেটা Z table থেকে পড়ি। সবসময়: (1) $z = \frac{x - \mu}{\sigma}$; (2) table value $\Phi(z)$; (3) table-এর rule।

### উদাহরণ
**উদাহরণ 1 (class mock).** $X \sim N(50, 10^2)$। $P(40 < X < 60)$ আর $P(X > 70)$ বের করো।
1. $x = 40 \Rightarrow z = -1$; $x = 60 \Rightarrow z = 1$। $P(-1 < Z < 1) = 2\Phi(1) - 1 = 2(0.8413) - 1 = 0.6826$।
2. $x = 70 \Rightarrow z = \frac{70 - 50}{10} = 2$। $P(Z > 2) = 1 - 0.9772 = 0.0228$।

**উত্তর:** $P(40 < X < 60) = 0.6826$, $P(X > 70) = 0.0228$

💡 Table দিয়ে আসে $0.6826$; exact value হলো $0.6827$ (empirical rule-এর $68.27\%$)। দুটোই সঠিক; exam-এ table value লেখো।

**উদাহরণ 2 (table lookup, দুই দিক).** উচ্চতা $N(170, 4^2)$ cm। $P(X > 175)$ আর $P(166 < X < 178)$ বের করো।
1. $z = \frac{175 - 170}{4} = 1.25$। $P(Z > 1.25) = 1 - 0.8944 = 0.1056$।
2. $z_1 = \frac{166 - 170}{4} = -1$, $z_2 = \frac{178 - 170}{4} = 2$।
3. $P(-1 < Z < 2) = \Phi(2) - \Phi(-1) = 0.9772 - (1 - 0.8413) = 0.9772 - 0.1587 = 0.8185$।

**উত্তর:** $P(X > 175) = 0.1056$, $P(166 < X < 178) = 0.8185$

**উদাহরণ 3 (empirical rule).** নম্বর $N(60, 5^2)$। Table ছাড়া বলো, $45$ আর $75$-এর মধ্যে কত শতাংশ আছে?
1. $45 = 60 - 3(5)$ এবং $75 = 60 + 3(5)$, তাই এটা $\mu \pm 3\sigma$।
2. Empirical rule অনুযায়ী, প্রায় $99.73\%$।

**উত্তর:** প্রায় $99.73\%$

**উদাহরণ 4 (class note).** $X$ normal, $\mu = 70$, $\sigma = 10$। $P(X > 85)$ বের করো।
1. Standardise করো: $z = \dfrac{85 - 70}{10} = 1.5$।
2. $P(X > 85) = P(Z > 1.5) = 1 - \Phi(1.5) = 1 - 0.9332 = 0.0668$।

**উত্তর:** $P(X > 85) = 0.0668$ ($0.0130$ না, ওটা pdf-এর উচ্চতা)

**উদাহরণ 5 (class note, Problem 2, "Important" mark করা).** একটা university campus-এর দৈনিক পানি খরচ normally distributed, mean 500 litre আর standard deviation 50 litre। Random-ভাবে বাছা একদিনে খরচ 575 litre ছাড়িয়ে যাওয়ার probability বের করো।
1. $X \sim N(500, 50^2)$, তাই $\mu = 500$, $\sigma = 50$।
2. Standardise করো: $z = \dfrac{575 - 500}{50} = \dfrac{75}{50} = 1.5$।
3. $P(X > 575) = P(Z > 1.5) = 1 - \Phi(1.5) = 1 - 0.9332 = 0.0668$।
4. ✓ Sense check: $575$ হলো mean-এর $1.5\sigma$ ওপরে, তাই ছোট একটা right tail হওয়াটাই ঠিক ($0.1587$-এর চেয়ে কম, যেটা $1\sigma$-এর ওপরের area)।

**উত্তর:** $P(X > 575) = 0.0668$, মানে প্রায় $6.68\%$ দিন

📝 **Practice:** (1) IQ হলো $N(100, 15^2)$। $P(X > 130)$ আর $P(85 < X < 115)$ বের করো। *(উত্তর: $0.0228$, $0.6826$)* (2) একই IQ-এর জন্য $P(X < 81.25)$ বের করো। *(উত্তর: $z = -1.25$, $0.1056$)* (3) Normal curve-এর পাঁচটা property বলো এবং এর pdf লেখো।

## 🏁 Final-Check Checklist

**Part A: Linear Algebra (1 টা প্রশ্ন)**
- [ ] A1 Determinant: $3 \times 3$, $4 \times 4$ (HW $= 1586$)
- [ ] A2 System of equations, augmented matrix, $AX = B$
- [ ] A3 Adjoint দিয়ে inverse matrix, $X = A^{-1}B$ (উদাহরণ 1 আর 2)
- [ ] A4 Cramer's rule (note-এ বলা আছে এটা অবশ্যই জানতে হবে)
- [ ] A5 Linear transformation: definition আর "এটা কি linear?" check
- [ ] A6 Eigenvalue আর eigenvector ($2 \times 2$, $3 \times 3$, HW), সম্ভাব্য big $\lambda$ question

**Part B: Complex Analysis (2 টা প্রশ্ন)**
- [ ] B1 Complex number, polar form
- [ ] B2 Holomorphic / analytic-এর definition
- [ ] B3 C-R equation: statement, derivation, polar form; problem 1, 3, 4, 5, 6, 10
- [ ] B4 $f(z)$ বের করা, harmonic function আর conjugate; problem 2, 7, 8, 9 (must)
- [ ] B5 Taylor series (আর Laurent series-এর ধারণা)
- [ ] B6 Zero আর তার order
- [ ] B7 Singularity: removable, pole, essential
- [ ] B8 Residue formula
- [ ] B9 Residue theorem; residue problem 1–4

**Part C: Statistics (3 টা প্রশ্ন)**
- [ ] C0 Probability basics (class note): definition, mutually exclusive বনাম independent, joint, marginal, conditional $P(A/B)$, addition rule (⚠️ independent event-এ minus sign), distribution-এর list
- [ ] C1 Binomial theorem
- [ ] C2 Dice probability
- [ ] C3 Mean আর variance: ⭐ variance আর ⭐ SD, expectation-এর 10 টা property, company-profit উদাহরণ
- [ ] C4 Binomial (পুরো distribution table), Poisson ($\lambda$, big question), Normal
- [ ] C5 Hypergeometric: urn problem, কেন binomial না
- [ ] C6 Normal ⚠️: $z$ আর table ব্যবহার করো, কখনো pdf-এর value না; $\Phi(1.5) = 0.9332$, পানির problem $= 0.0668$

**শেষ ধাপ**
- [ ] প্রতিটা CT question আবার solve করো।
- [ ] Exam-এর দিন সকালে Set D টাইমার ধরে পুরো paper হিসেবে দাও।
