# Model Answers: Set C (Statistics) আর Set D Q4–Q6

## C1

**Q.** $x^3$ এর coefficient বের করো, $(1 + 2x)^5$ এর expansion এ।

**Method:** binomial theorem এর general term use করো।

1. $(a + b)^n$ এর general term এর formula:
$$T_{k+1} = \binom{n}{k} a^{n-k} b^{k}$$
2. এখানে $a = 1$, $b = 2x$, $n = 5$:
$$T_{k+1} = \binom{5}{k} (1)^{5-k} (2x)^{k} = \binom{5}{k} 2^{k} x^{k}$$
3. আমাদের $x^3$ লাগবে, তাই $k = 3$:
$$T_4 = \binom{5}{3} 2^{3} x^{3} = 10 \times 8 \, x^{3} = 80x^{3}$$

⚠️ 2 এর উপরেও power বসাতে ভুলো না: $(2x)^3 = 8x^3$, $2x^3$ না।

**উত্তর:** $x^3$ এর coefficient হলো $80$।

## C2

**Q.** দুইটা dice ছোড়া হলো। $P(\text{sum} = 7)$ আর $P(\text{sum} = 8)$ বের করো।

**Method:** 36 টা equally likely outcome থেকে favourable outcome গুলো গুনে ফেলো।

1. Sample space: প্রতিটা die এর 6 টা face, তাই
$$n(S) = 6 \times 6 = 36$$
2. Sum $= 7$: pair গুলো হলো $(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)$। মানে 6 টা outcome।
$$P(\text{sum} = 7) = \dfrac{6}{36} = \dfrac{1}{6}$$
3. Sum $= 8$: pair গুলো হলো $(2,6), (3,5), (4,4), (5,3), (6,2)$। মানে 5 টা outcome।
$$P(\text{sum} = 8) = \dfrac{5}{36}$$

💡 $(4,4)$ মাত্র একবারই গোনা হয়। এজন্যই 8 এর জন্য 5 টা way, 6 টা না।

**উত্তর:** $P(\text{sum} = 7) = \dfrac{1}{6}$ আর $P(\text{sum} = 8) = \dfrac{5}{36}$।

## C3

**Q.** একটা fair die এর score এর mean আর variance বের করো।

**Method:** $X$ এর value গুলো $1, 2, \dots, 6$, প্রতিটার $p(x) = \frac{1}{6}$।

1. এটা যে pmf, সেটা check করো:
$$\sum p(x) = 6 \times \dfrac{1}{6} = 1 \ ✓$$
2. Mean:
$$E(X) = \sum x\,p(x) = \dfrac{1 + 2 + 3 + 4 + 5 + 6}{6} = \dfrac{21}{6} = 3.5$$
3. Second moment:
$$E(X^2) = \sum x^2 p(x) = \dfrac{1 + 4 + 9 + 16 + 25 + 36}{6} = \dfrac{91}{6}$$
4. Variance:
$$\text{Var}(X) = E(X^2) - [E(X)]^2 = \dfrac{91}{6} - \left(\dfrac{7}{2}\right)^2 = \dfrac{182}{12} - \dfrac{147}{12} = \dfrac{35}{12}$$

⚠️ $\text{Var}(X) = E(X^2) - [E(X)]^2$, $E(X^2) - E(X)$ না।

**উত্তর:** $E(X) = 3.5$ আর $\text{Var}(X) = \dfrac{35}{12} \approx 2.9167$।

## C4

**Q.** একটা fair coin 10 বার toss করা হলো। ঠিক 3 টা head আসার probability বের করো।

**Method:** binomial distribution। Fixed $n$ টা trial, দুইটা outcome, constant $p$, independent trial।

1. Formula:
$$P(X = k) = \binom{n}{k} p^{k} q^{n-k}$$
2. এখানে $n = 10$, $k = 3$, $p = \frac{1}{2}$, $q = 1 - p = \frac{1}{2}$।
3. Value বসাও:
$$P(X = 3) = \binom{10}{3} \left(\dfrac{1}{2}\right)^{3} \left(\dfrac{1}{2}\right)^{7} = \dfrac{120}{2^{10}}$$
4. যেহেতু $\binom{10}{3} = \dfrac{10 \cdot 9 \cdot 8}{3 \cdot 2 \cdot 1} = 120$:
$$P(X = 3) = \dfrac{120}{1024} = \dfrac{15}{128} \approx 0.1172$$

**উত্তর:** $P(X = 3) = \dfrac{120}{1024} \approx 0.1172$।

## C5

**Q.** একটা die 5 বার roll করা হলো। ঠিক দুইটা six আসার probability বের করো।

**Method:** binomial। "Success" = একটা six।

1. Formula:
$$P(X = k) = \binom{n}{k} p^{k} q^{n-k}$$
2. এখানে $n = 5$, $k = 2$, $p = \frac{1}{6}$, $q = \frac{5}{6}$।
3. Value বসাও:
$$P(X = 2) = \binom{5}{2} \left(\dfrac{1}{6}\right)^{2} \left(\dfrac{5}{6}\right)^{3} = 10 \times \dfrac{1}{36} \times \dfrac{125}{216}$$
4. Simplify করো:
$$P(X = 2) = \dfrac{1250}{7776} = \dfrac{625}{3888} \approx 0.1608$$

**উত্তর:** $P(X = 2) = \dfrac{1250}{7776} \approx 0.1608$।

## C6

**Q. (Big question)** Poisson distribution define করো। দেখাও যে এর mean আর variance দুটোই $\lambda$ এর সমান।

### 1. Definition
একটা discrete random variable $X$ এর parameter $\lambda > 0$ সহ **Poisson distribution** আছে, যদি
$$P(X = k) = \dfrac{e^{-\lambda} \lambda^{k}}{k!}, \quad k = 0, 1, 2, \dots$$
এটা একটা fixed interval (time, length, area) এ কয়টা event ঘটে সেটা গোনে, যেখানে event গুলো independently একটা average rate $\lambda$ তে ঘটে। আমরা লিখি $X \sim \text{Poisson}(\lambda)$।

### 2. Poisson কখন apply হয়
- Event গুলো **একটা একটা করে** আর **independently** ঘটে।
- পুরো interval জুড়ে **average rate** $\lambda$ constant থাকে।
- দুইটা event একদম একই মুহূর্তে ঘটতে পারে না।
- এটা binomial এর limit, যখন $n \to \infty$, $p \to 0$ আর $np = \lambda$ fixed থাকে (rare event)।

Example: switchboard এ প্রতি মিনিটে call, প্রতি page এ misprint, বড় batch এ defective item।

### 3. এটা যে pmf, সেটা check করো
প্রতিটা $P(X = k) \ge 0$। Series $e^{\lambda} = \sum_{k=0}^{\infty} \frac{\lambda^k}{k!}$ use করো:
$$\sum_{k=0}^{\infty} \dfrac{e^{-\lambda} \lambda^{k}}{k!} = e^{-\lambda} \sum_{k=0}^{\infty} \dfrac{\lambda^{k}}{k!} = e^{-\lambda} e^{\lambda} = 1 \ ✓$$

### 4. Mean যে $\lambda$, তার proof
1. Mean এর definition:
$$E(X) = \sum_{k=0}^{\infty} k \cdot \dfrac{e^{-\lambda} \lambda^{k}}{k!}$$
2. $k = 0$ term টা zero, আর $\frac{k}{k!} = \frac{1}{(k-1)!}$:
$$E(X) = e^{-\lambda} \sum_{k=1}^{\infty} \dfrac{\lambda^{k}}{(k-1)!}$$
3. একটা $\lambda$ বাইরে আনো:
$$E(X) = \lambda e^{-\lambda} \sum_{k=1}^{\infty} \dfrac{\lambda^{k-1}}{(k-1)!}$$
4. $j = k - 1$ বসাও। Sum টা হলো $e^{\lambda}$ এর series:
$$E(X) = \lambda e^{-\lambda} \sum_{j=0}^{\infty} \dfrac{\lambda^{j}}{j!} = \lambda e^{-\lambda} e^{\lambda} = \lambda$$

### 5. Variance যে $\lambda$, তার proof
💡 Trick: আগে $E[X(X-1)]$ বের করো, কারণ $k(k-1)$ সুন্দরভাবে $k!$ এর সাথে cancel হয়।

1. Definition:
$$E[X(X-1)] = \sum_{k=0}^{\infty} k(k-1) \dfrac{e^{-\lambda} \lambda^{k}}{k!}$$
2. $k = 0$ আর $k = 1$ term দুটো zero, আর $\frac{k(k-1)}{k!} = \frac{1}{(k-2)!}$:
$$E[X(X-1)] = e^{-\lambda} \sum_{k=2}^{\infty} \dfrac{\lambda^{k}}{(k-2)!} = \lambda^{2} e^{-\lambda} \sum_{k=2}^{\infty} \dfrac{\lambda^{k-2}}{(k-2)!}$$
3. $j = k - 2$ বসাও:
$$E[X(X-1)] = \lambda^{2} e^{-\lambda} \sum_{j=0}^{\infty} \dfrac{\lambda^{j}}{j!} = \lambda^{2} e^{-\lambda} e^{\lambda} = \lambda^{2}$$
4. তাহলে second moment:
$$E(X^2) = E[X(X-1)] + E(X) = \lambda^{2} + \lambda$$
5. Variance:
$$\text{Var}(X) = E(X^2) - [E(X)]^2 = \lambda^{2} + \lambda - \lambda^{2} = \lambda$$

✓ Mean $=$ variance $= \lambda$। এটাই Poisson distribution এর special property।

**উত্তর:** $P(X = k) = \dfrac{e^{-\lambda}\lambda^k}{k!}$, আর $E(X) = \text{Var}(X) = \lambda$।

## C7

**Q.** প্রতি মিনিটে $\lambda = 2$ rate এ call আসে। এক মিনিটে $P(\text{no call})$ আর $P(\text{at most 2 calls})$ বের করো।

**Method:** $X \sim \text{Poisson}(2)$, যেখানে $X$ = এক মিনিটে call এর সংখ্যা।

1. Formula:
$$P(X = k) = \dfrac{e^{-\lambda} \lambda^{k}}{k!}$$
2. কোনো call নেই ($k = 0$):
$$P(X = 0) = \dfrac{e^{-2} 2^{0}}{0!} = e^{-2} \approx 0.1353$$
3. একটা call আর দুইটা call:
$$P(X = 1) = \dfrac{e^{-2} 2^{1}}{1!} = 2e^{-2}, \qquad P(X = 2) = \dfrac{e^{-2} 2^{2}}{2!} = 2e^{-2}$$
4. সর্বোচ্চ 2 টা call:
$$P(X \le 2) = e^{-2} + 2e^{-2} + 2e^{-2} = 5e^{-2} \approx 5 \times 0.135335 = 0.6767$$

⚠️ "At most 2" মানে $0, 1, 2$। $k = 0$ বাদ দিও না।

**উত্তর:** $P(X = 0) = e^{-2} \approx 0.1353$ আর $P(X \le 2) = 5e^{-2} \approx 0.6767$।

## C8

**Q.** একটা machine এর বানানো item এর 2% defective। 100 টা item এর একটা sample এ Poisson approximation use করে একটাও defective না হওয়ার probability বের করো।

**Method:** $n$ বড় আর $p$ ছোট, তাই binomial $\approx$ Poisson, যেখানে $\lambda = np$।

1. $\lambda$ বের করো:
$$\lambda = np = 100 \times 0.02 = 2$$
2. $k = 0$ দিয়ে Poisson formula:
$$P(X = 0) = \dfrac{e^{-\lambda} \lambda^{0}}{0!} = e^{-2}$$
3. Value:
$$P(X = 0) = e^{-2} \approx 0.1353$$

💡 Exact binomial value হলো $(0.98)^{100} \approx 0.1326$, তাই approximation টা বেশ কাছাকাছি।

**উত্তর:** $P(\text{none defective}) = e^{-2} \approx 0.1353$।

## C9

**Q.** দেখাও যে Poisson distribution হলো binomial distribution এর একটা limiting case।

**Conditions:** $n \to \infty$, $p \to 0$, আর $np = \lambda$ fixed (finite) থাকে। তাই $p = \dfrac{\lambda}{n}$।

1. Binomial pmf থেকে শুরু করো:
$$P(X = k) = \binom{n}{k} p^{k} (1 - p)^{n-k} = \dfrac{n!}{k!\,(n-k)!} p^{k} (1-p)^{n-k}$$
2. $p = \dfrac{\lambda}{n}$ বসাও:
$$P(X = k) = \dfrac{n(n-1)(n-2)\cdots(n-k+1)}{k!} \cdot \dfrac{\lambda^{k}}{n^{k}} \left(1 - \dfrac{\lambda}{n}\right)^{n-k}$$
3. $n^k$ কে উপরের $k$ টা factor এর মধ্যে ভাগ করে দাও:
$$P(X = k) = \dfrac{\lambda^{k}}{k!} \cdot \dfrac{n}{n} \cdot \dfrac{n-1}{n} \cdots \dfrac{n-k+1}{n} \cdot \left(1 - \dfrac{\lambda}{n}\right)^{n} \left(1 - \dfrac{\lambda}{n}\right)^{-k}$$
4. Fraction গুলো আবার লেখো:
$$P(X = k) = \dfrac{\lambda^{k}}{k!} \cdot 1 \cdot \left(1 - \dfrac{1}{n}\right) \left(1 - \dfrac{2}{n}\right) \cdots \left(1 - \dfrac{k-1}{n}\right) \cdot \left(1 - \dfrac{\lambda}{n}\right)^{n} \left(1 - \dfrac{\lambda}{n}\right)^{-k}$$
5. এবার $n \to \infty$ করো ($k$ আর $\lambda$ fixed)। প্রতিটা bracket $\left(1 - \frac{r}{n}\right) \to 1$, আর এরকম মাত্র $k - 1$ টা bracket আছে:
$$\lim_{n \to \infty} \left(1 - \dfrac{1}{n}\right) \cdots \left(1 - \dfrac{k-1}{n}\right) = 1$$
6. Power $-k$ fixed, তাই:
$$\lim_{n \to \infty} \left(1 - \dfrac{\lambda}{n}\right)^{-k} = 1^{-k} = 1$$
7. **Key limit.** দেখাও $\left(1 - \frac{\lambda}{n}\right)^{n} \to e^{-\lambda}$। Log নাও আর $t = \frac{\lambda}{n} \to 0$ বসাও:
$$\ln\left(1 - \dfrac{\lambda}{n}\right)^{n} = n \ln\left(1 - \dfrac{\lambda}{n}\right) = -\lambda \cdot \dfrac{\ln(1 - t)}{-t}$$
8. যেহেতু $\ln(1 - t) = -t - \frac{t^2}{2} - \cdots$, তাই $\dfrac{\ln(1-t)}{-t} \to 1$ হয়, যখন $t \to 0$। সুতরাং:
$$\lim_{n \to \infty} n \ln\left(1 - \dfrac{\lambda}{n}\right) = -\lambda \ \Rightarrow \ \lim_{n \to \infty} \left(1 - \dfrac{\lambda}{n}\right)^{n} = e^{-\lambda}$$
(এটা standard limit $\lim_{n \to \infty} \left(1 + \frac{x}{n}\right)^{n} = e^{x}$, যেখানে $x = -\lambda$।)
9. সব limit একসাথে বসাও:
$$\lim_{n \to \infty} P(X = k) = \dfrac{\lambda^{k}}{k!} \cdot 1 \cdot e^{-\lambda} \cdot 1 = \dfrac{e^{-\lambda} \lambda^{k}}{k!}, \quad k = 0, 1, 2, \dots$$

✓ এটা একদম parameter $\lambda = np$ সহ Poisson pmf।

**উত্তর:** $n \to \infty$, $p \to 0$ আর $np = \lambda$ হলে, $\binom{n}{k} p^k q^{n-k} \to \dfrac{e^{-\lambda}\lambda^k}{k!}$, তাই Poisson হলো binomial এর limit।

## C10

**Q.** $X \sim N(50, 10^2)$। $P(40 < X < 60)$ আর $P(X > 70)$ বের করো।

**Method:** $Z = \dfrac{X - \mu}{\sigma}$ দিয়ে standardise করো, তারপর normal table use করো। এখানে $\mu = 50$, $\sigma = 10$।

যে table value গুলো লাগবে: $\Phi(1) = 0.8413$, $\Phi(2) = 0.9772$।

**Part 1: $P(40 < X < 60)$**
1. দুই end ই standardise করো:
$$z_1 = \dfrac{40 - 50}{10} = -1, \qquad z_2 = \dfrac{60 - 50}{10} = 1$$
2. Symmetry use করো, $\Phi(-z) = 1 - \Phi(z)$:
$$P(-1 < Z < 1) = \Phi(1) - \Phi(-1) = 2\Phi(1) - 1$$
3. Value বসাও:
$$P(40 < X < 60) = 2(0.8413) - 1 = 0.6826$$

**Part 2: $P(X > 70)$**
1. Standardise করো:
$$z = \dfrac{70 - 50}{10} = 2$$
2. Complement use করো:
$$P(X > 70) = P(Z > 2) = 1 - \Phi(2) = 1 - 0.9772 = 0.0228$$

✓ Empirical rule এর সাথে মিলে যায়: মোটামুটি 68% থাকে $1\sigma$ এর মধ্যে, আর মোটামুটি 2.3% থাকে $2\sigma$ এর উপরে।

**উত্তর:** $P(40 < X < 60) = 0.6826$ আর $P(X > 70) = 0.0228$।

## C11

**Q.** একটা urn-এ 4 টা লাল আর 6 টা কালো ball আছে। Random-ভাবে একটা একটা করে without replacement তিনটা ball টানা হলো। $X$ = লাল ball-এর সংখ্যা। $X$-এর probability distribution বের করো। এটা কেন binomial distribution না?

**কেন binomial না:** ball-গুলো **without replacement** টানা হচ্ছে, তাই প্রতিবার টানার পর urn বদলে যায়। লাল আসার probability প্রতিবার একই থাকে না আর draw-গুলো independent না। স্যারের remark (class note): "Binomial না কারণ Selection Process চলে আসে, তাই Hyper geometric"।

**Method:** hypergeometric, $N = 10$, $K = 4$ লাল, $N - K = 6$ কালো, $n = 3$:
$$P(X = x) = \dfrac{{}^4C_x \cdot {}^6C_{3-x}}{{}^{10}C_3}, \qquad x = 0, 1, 2, 3$$

1. 10 টা থেকে 3 টা ball বাছার মোট উপায়:
$${}^{10}C_3 = \dfrac{10!}{3!\,(10-3)!} = 120$$
2. $x = 0$: $P(X = 0) = \dfrac{{}^4C_0 \cdot {}^6C_3}{120} = \dfrac{1 \cdot 20}{120} = \dfrac{1}{6}$
3. $x = 1$: $P(X = 1) = \dfrac{{}^4C_1 \cdot {}^6C_2}{120} = \dfrac{4 \cdot 15}{120} = \dfrac{1}{2}$
4. $x = 2$: $P(X = 2) = \dfrac{{}^4C_2 \cdot {}^6C_1}{120} = \dfrac{6 \cdot 6}{120} = \dfrac{3}{10}$
5. $x = 3$: $P(X = 3) = \dfrac{{}^4C_3 \cdot {}^6C_0}{120} = \dfrac{4 \cdot 1}{120} = \dfrac{1}{30}$

| $x$ | $0$ | $1$ | $2$ | $3$ |
|---|---|---|---|---|
| $P(X = x)$ | $\frac{1}{6}$ | $\frac{1}{2}$ | $\frac{3}{10}$ | $\frac{1}{30}$ |

✓ $\dfrac{20 + 60 + 36 + 4}{120} = 1$। ✓ Mean $= \dfrac{nK}{N} = \dfrac{3 \cdot 4}{10} = 1.2$, আর $0 \cdot \frac{1}{6} + 1 \cdot \frac{1}{2} + 2 \cdot \frac{3}{10} + 3 \cdot \frac{1}{30} = 1.2$।

**উত্তর:** $P(X = 0) = \dfrac{1}{6}$, $P(X = 1) = \dfrac{1}{2}$, $P(X = 2) = \dfrac{3}{10}$, $P(X = 3) = \dfrac{1}{30}$ (hypergeometric, কারণ draw-গুলো without replacement)।

## C12

**Q.** একটা company নতুন product-এর প্রথম বছরের net profit ধরেছে "successful" হলে Rs. 3 million, "moderately successful" হলে Rs. 1 million আর "unsuccessful" হলে Rs. 1 million loss; probability যথাক্রমে $0.25$, $0.40$ আর $0.35$। প্রথম বছরের net profit-এর expected value, variance আর standard deviation বের করো। Rs. 0.2 million fixed cost থাকলে expected net profit কত, সেটাও বের করো।

**Method:** ধরো $X$ = প্রথম বছরের net profit (Rs. million)। ব্যবহার করো $E(X) = \sum x\,p(x)$, $\text{Var}(X) = E(X^2) - [E(X)]^2$, আর property $E(X - c) = E(X) - c$।

| $x$ | $3$ | $1$ | $-1$ |
|---|---|---|---|
| $p(x)$ | $0.25$ | $0.40$ | $0.35$ |

1. ✓ $0.25 + 0.40 + 0.35 = 1$।
2. Expected value:
$$E(X) = 3(0.25) + 1(0.40) + (-1)(0.35) = 0.75 + 0.40 - 0.35 = 0.8$$
3. Second moment:
$$E(X^2) = 3^2(0.25) + 1^2(0.40) + (-1)^2(0.35) = 2.25 + 0.40 + 0.35 = 3$$
4. Variance:
$$\text{Var}(X) = E(X^2) - [E(X)]^2 = 3 - (0.8)^2 = 3 - 0.64 = 2.36$$
5. Standard deviation:
$$SD = \sqrt{2.36} \approx 1.54$$
6. Fixed cost সহ (property $E(X - c) = E(X) - c$):
$$E(X - 0.2) = E(X) - 0.2 = 0.8 - 0.2 = 0.6$$

💡 Fixed cost spread বদলায় না: $\text{Var}(X - 0.2) = \text{Var}(X)$।

**উত্তর:** $E(X) = 0.8$ million, $\text{Var}(X) = 2.36$, $SD \approx 1.54$ million; fixed cost সহ expected net profit $= 0.6$ million।

## C13

**Q.** $X \sim N(500, 50^2)$ হলো দৈনিক পানি খরচ (litre)। $P(X > 575)$ বের করো।

**Method:** $Z = \dfrac{X - \mu}{\sigma}$ দিয়ে standardise করো, তারপর normal table use করো। এখানে $\mu = 500$, $\sigma = 50$।

যে table value লাগবে: $\Phi(1.5) = 0.9332$।

1. Standardise করো:
$$z = \dfrac{575 - 500}{50} = \dfrac{75}{50} = 1.5$$
2. Complement use করো (ডান দিকের area):
$$P(X > 575) = P(Z > 1.5) = 1 - \Phi(1.5) = 1 - 0.9332 = 0.0668$$

⚠️ Class note-এ $x = 575$ সরাসরি pdf formula-তে বসানো হয়েছে। সেটা দেয় $f(575) \approx 0.0026$, মানে curve-এর **উচ্চতা**, probability না। Continuous variable-এর জন্য $P(X = a) = 0$; probability হলো area, Z table থেকে পড়তে হয়।

✓ $575$ হলো mean-এর $1.5\sigma$ ওপরে, তাই tail-টা অবশ্যই $0.1587$-এর চেয়ে ছোট হবে ($1\sigma$-এর ওপরের area)।

**উত্তর:** $P(X > 575) = 0.0668$, মানে প্রায় $6.68\%$ দিন।

## D4

**Q.** দুইটা dice ছোড়া হলো। a) $P(\text{sum} \ge 10)$ বের করো। b) $P(\text{doubles})$ বের করো। c) একটা die 4 বার ছোড়া হলো। অন্তত একটা six পাওয়ার probability বের করো।

**(a) $P(\text{sum} \ge 10)$**
1. মোট outcome: $n(S) = 36$।
2. Favourable outcome:
   - sum 10: $(4,6), (5,5), (6,4)$ → 3 way
   - sum 11: $(5,6), (6,5)$ → 2 way
   - sum 12: $(6,6)$ → 1 way
3. মোট favourable $= 3 + 2 + 1 = 6$:
$$P(\text{sum} \ge 10) = \dfrac{6}{36} = \dfrac{1}{6}$$

**(b) $P(\text{doubles})$**
1. Doubles: $(1,1), (2,2), (3,3), (4,4), (5,5), (6,6)$ → 6 way।
2. তাহলে:
$$P(\text{doubles}) = \dfrac{6}{36} = \dfrac{1}{6}$$

**(c) 4 বার ছুড়ে অন্তত একটা six**
💡 "At least one" → complement use করো: $P(\text{at least one}) = 1 - P(\text{none})$।
1. একবার ছুড়লে $P(\text{not a six}) = \frac{5}{6}$। Throw গুলো independent:
$$P(\text{no six in 4 throws}) = \left(\dfrac{5}{6}\right)^{4} = \dfrac{625}{1296}$$
2. Complement:
$$P(\text{at least one six}) = 1 - \left(\dfrac{5}{6}\right)^{4} = 1 - \dfrac{625}{1296} = \dfrac{671}{1296} \approx 0.5177$$

⚠️ $\frac{1}{6} + \frac{1}{6} + \frac{1}{6} + \frac{1}{6} = \frac{4}{6}$ এভাবে যোগ করা ভুল। Event গুলো overlap করে।

**উত্তর:** (a) $\dfrac{6}{36} = \dfrac{1}{6}$ (b) $\dfrac{1}{6}$ (c) $1 - \left(\dfrac{5}{6}\right)^4 = \dfrac{671}{1296} \approx 0.5177$।

## D5

**Q. (Big λ question)** একটা switchboard এ গড়ে প্রতি মিনিটে 3 টা call আসে, Poisson distribution follow করে। a) $P(X = 0)$, $P(X = 2)$ আর $P(X \ge 2)$ বের করো। b) Mean আর variance লেখো, আর prove করো যে variance $\lambda$ এর সমান।

### (a) Probability গুলো
$X$ = এক মিনিটে call এর সংখ্যা, তাই $X \sim \text{Poisson}(\lambda = 3)$।

1. Formula:
$$P(X = k) = \dfrac{e^{-\lambda} \lambda^{k}}{k!}$$
2. $P(X = 0)$:
$$P(X = 0) = \dfrac{e^{-3} 3^{0}}{0!} = e^{-3} \approx 0.0498$$
3. $P(X = 2)$:
$$P(X = 2) = \dfrac{e^{-3} 3^{2}}{2!} = \dfrac{9}{2} e^{-3} \approx 0.2240$$
4. $P(X \ge 2)$, complement দিয়ে। আগে $P(X = 1)$:
$$P(X = 1) = \dfrac{e^{-3} 3^{1}}{1!} = 3e^{-3}$$
5. তারপর:
$$P(X \ge 2) = 1 - [P(X = 0) + P(X = 1)] = 1 - (e^{-3} + 3e^{-3}) = 1 - 4e^{-3} \approx 0.8009$$

⚠️ $P(X \ge 2)$ এ infinite সংখ্যক term থাকে, তাই সবসময় $1 - P(X \le 1)$ use করো।

### (b) Mean, variance আর proof
**Definition আর conditions.** $X \sim \text{Poisson}(\lambda)$ যদি $P(X = k) = \frac{e^{-\lambda}\lambda^k}{k!}$, $k = 0, 1, 2, \dots$ হয়। এটা একটা fixed interval এ event গোনে, যেখানে event গুলো একটা একটা করে, independently, একটা constant average rate $\lambda$ তে ঘটে। এটা binomial এর limit, যখন $n \to \infty$, $p \to 0$, $np = \lambda$।

**State করো:** এই switchboard এর জন্য,
$$E(X) = \lambda = 3, \qquad \text{Var}(X) = \lambda = 3$$

**$\sum p = 1$ check করো:**
$$\sum_{k=0}^{\infty} \dfrac{e^{-\lambda} \lambda^{k}}{k!} = e^{-\lambda} \sum_{k=0}^{\infty} \dfrac{\lambda^{k}}{k!} = e^{-\lambda} e^{\lambda} = 1 \ ✓$$

**Mean যে $\lambda$, তার proof:**
1. Definition ($k = 0$ term টা zero, আর $\frac{k}{k!} = \frac{1}{(k-1)!}$):
$$E(X) = \sum_{k=0}^{\infty} k \dfrac{e^{-\lambda} \lambda^{k}}{k!} = \lambda e^{-\lambda} \sum_{k=1}^{\infty} \dfrac{\lambda^{k-1}}{(k-1)!}$$
2. $j = k - 1$ বসাও:
$$E(X) = \lambda e^{-\lambda} \sum_{j=0}^{\infty} \dfrac{\lambda^{j}}{j!} = \lambda e^{-\lambda} e^{\lambda} = \lambda$$

**Variance যে $\lambda$, তার proof:**
1. $E[X(X-1)]$ বের করো ($k = 0, 1$ term গুলো zero, আর $\frac{k(k-1)}{k!} = \frac{1}{(k-2)!}$):
$$E[X(X-1)] = \sum_{k=0}^{\infty} k(k-1) \dfrac{e^{-\lambda} \lambda^{k}}{k!} = \lambda^{2} e^{-\lambda} \sum_{k=2}^{\infty} \dfrac{\lambda^{k-2}}{(k-2)!}$$
2. $j = k - 2$ বসাও:
$$E[X(X-1)] = \lambda^{2} e^{-\lambda} \sum_{j=0}^{\infty} \dfrac{\lambda^{j}}{j!} = \lambda^{2} e^{-\lambda} e^{\lambda} = \lambda^{2}$$
3. Second moment:
$$E(X^2) = E[X(X-1)] + E(X) = \lambda^{2} + \lambda$$
4. Variance:
$$\text{Var}(X) = E(X^2) - [E(X)]^2 = \lambda^{2} + \lambda - \lambda^{2} = \lambda$$
5. $\lambda = 3$ বসালে:
$$\text{Var}(X) = 3, \qquad \sigma = \sqrt{3} \approx 1.7321$$

**উত্তর:** (a) $P(X = 0) = e^{-3} \approx 0.0498$, $P(X = 2) = \dfrac{9}{2}e^{-3} \approx 0.2240$, $P(X \ge 2) = 1 - 4e^{-3} \approx 0.8009$। (b) Mean $=$ variance $= \lambda = 3$।

## D6

**Q.** a) Exam এর marks normally distributed, $X \sim N(60, 8^2)$। $P(X > 76)$, $P(52 < X < 68)$ আর $P(X < 50)$ বের করো। b) $x^4$ এর coefficient বের করো $(2 + x)^6$ এ।

### (a) Normal probability গুলো
**Method:** $Z = \dfrac{X - \mu}{\sigma}$ দিয়ে standardise করো, $\mu = 60$, $\sigma = 8$।

যে table value গুলো লাগবে: $\Phi(1) = 0.8413$, $\Phi(2) = 0.9772$, $\Phi(1.25) = 0.8944$।

**1. $P(X > 76)$**
$$z = \dfrac{76 - 60}{8} = \dfrac{16}{8} = 2$$
$$P(X > 76) = P(Z > 2) = 1 - \Phi(2) = 1 - 0.9772 = 0.0228$$

**2. $P(52 < X < 68)$**
$$z_1 = \dfrac{52 - 60}{8} = -1, \qquad z_2 = \dfrac{68 - 60}{8} = 1$$
$$P(-1 < Z < 1) = 2\Phi(1) - 1 = 2(0.8413) - 1 = 0.6826$$

**3. $P(X < 50)$**
$$z = \dfrac{50 - 60}{8} = \dfrac{-10}{8} = -1.25$$
Symmetry দিয়ে, $\Phi(-z) = 1 - \Phi(z)$:
$$P(X < 50) = \Phi(-1.25) = 1 - \Phi(1.25) = 1 - 0.8944 = 0.1056$$

⚠️ Table এ শুধু positive $z$ দেওয়া থাকে। Negative $z$ এর জন্য সবসময় $\Phi(-z) = 1 - \Phi(z)$ use করো।

### (b) $x^4$ এর coefficient, $(2 + x)^6$ এ
1. $a = 2$, $b = x$, $n = 6$ দিয়ে general term:
$$T_{k+1} = \binom{6}{k} 2^{6-k} x^{k}$$
2. $x^4$ এর জন্য $k = 4$ নাও:
$$T_5 = \binom{6}{4} 2^{2} x^{4} = 15 \times 4 \, x^{4} = 60x^{4}$$

⚠️ 2 এর power হলো $6 - 4 = 2$, 4 না।

**উত্তর:** (a) $P(X > 76) = 0.0228$, $P(52 < X < 68) = 0.6826$, $P(X < 50) = 0.1056$। (b) $\binom{6}{4} \cdot 2^2 = 60$।
