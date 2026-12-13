## 3.1

**Term independent of $x$ বের করো, $\left(2x^2 - \dfrac{1}{x}\right)^9$-এর expansion-এ।**

**পদ্ধতি:** general term লেখো, $x$-এর power-গুলো একসাথে করো, power-কে $0$ ধরো।

1. $a = 2x^2$, $b = -\dfrac{1}{x}$, $n = 9$ নিয়ে general term: $$T_{k+1} = \binom{9}{k} (2x^2)^{9-k} \left(-\dfrac{1}{x}\right)^{k}$$
2. অংশগুলো একসাথে করো: $$T_{k+1} = \binom{9}{k}\, 2^{9-k} (-1)^k\, x^{18 - 2k}\, x^{-k} = \binom{9}{k}\, 2^{9-k} (-1)^k\, x^{18 - 3k}$$
3. $x$-বর্জিত হতে হলে: $18 - 3k = 0 \Rightarrow k = 6$। তাই এটা 7-তম term, $T_7$।
4. $$T_7 = \binom{9}{6}\, 2^{3}\, (-1)^6 = 84 \times 8 \times 1 = 672$$

⚠️ $(-1)^k$ ভুলে যেও না। এখানে $k = 6$ জোড়, তাই sign হলো $+$।

**উত্তর:** $T_7 = 672$

## 3.2

**দুইটা fair die ছোড়া হলো। (a) Sum একটা prime number হওয়ার probability বের করো। (b) অন্তত একটা die-এ six এসেছে জানা থাকলে, sum অন্তত $10$ হওয়ার probability বের করো।**

**পদ্ধতি:** (a)-এর জন্য দুই die-এর sum table থেকে গোনো; (b)-এর জন্য reduced sample space-এর ভেতরে গোনো।

1. $n(S) = 36$।
2. (a) Prime sum হলো $2, 3, 5, 7, 11$। উপায়: $1 + 2 + 4 + 6 + 2 = 15$। $$P(\text{prime}) = \dfrac{15}{36} = \dfrac{5}{12}$$
3. (b) ধরো $B$ = "অন্তত একটা six"। কোনো six নেই: $5 \times 5 = 25$ টা outcome, তাই $n(B) = 36 - 25 = 11$।
4. ধরো $A$ = "sum $\ge 10$"। $A \cap B$-এর outcome: $(4,6), (6,4), (5,6), (6,5), (6,6)$, তাই $n(A \cap B) = 5$।
5. $$P(A \mid B) = \dfrac{n(A \cap B)}{n(B)} = \dfrac{5}{11}$$
6. ✓ তুলনা করো: condition ছাড়া $P(A) = \dfrac{3 + 2 + 1}{36} = \dfrac{1}{6}$। Six এসেছে জানলে বড় sum হওয়ার সম্ভাবনা অনেক বেড়ে যায়, তাই $A$ আর $B$ independent **না**।

**উত্তর:** (a) $\dfrac{5}{12}$ (b) $\dfrac{5}{11}$

## 3.3

**একটা discrete random variable-এর জন্য $P(X = x) = kx$, যেখানে $x = 1, 2, 3, 4$। $k$, $E(X)$, $\text{Var}(X)$ আর $P(X \ge 3)$ বের করো। এরপর $Y = 2X + 3$-এর mean আর variance বের করো।**

**পদ্ধতি:** total probability $= 1$, তারপর $E(X)$, $E(X^2)$, আর linear rule।

1. $\sum p(x) = k(1 + 2 + 3 + 4) = 10k = 1 \Rightarrow k = \dfrac{1}{10}$।
2. pmf: $p(1) = 0.1$, $p(2) = 0.2$, $p(3) = 0.3$, $p(4) = 0.4$।
3. $$E(X) = \sum x\,p(x) = \dfrac{1(1) + 2(2) + 3(3) + 4(4)}{10} = \dfrac{30}{10} = 3$$
4. $$E(X^2) = \sum x^2 p(x) = \dfrac{1 + 8 + 27 + 64}{10} = \dfrac{100}{10} = 10$$
5. $\text{Var}(X) = E(X^2) - [E(X)]^2 = 10 - 9 = 1$।
6. $P(X \ge 3) = 0.3 + 0.4 = 0.7$।
7. $E(Y) = 2E(X) + 3 = 9$। $\text{Var}(Y) = 2^2\,\text{Var}(X) = 4$ ($+3$ spread বদলায় না)।

**উত্তর:** $k = \dfrac{1}{10}$, $E(X) = 3$, $\text{Var}(X) = 1$, $P(X \ge 3) = 0.7$, $E(Y) = 9$, $\text{Var}(Y) = 4$

## 3.4

**একটা factory-র তৈরি bulb-এর 20% defective। Random ভাবে 6 টা bulb-এর একটা sample নেওয়া হলো। Probability বের করো যে (a) ঠিক 2 টা defective, (b) সর্বোচ্চ 1 টা defective, (c) অন্তত 2 টা defective। Defective bulb-এর সংখ্যার mean আর variance-ও বের করো।**

**পদ্ধতি:** fixed $n$, দুইটা outcome, constant $p$, independent: binomial $B(6, 0.2)$।

1. $n = 6$, $p = 0.2$, $q = 0.8$। $$P(X = k) = \binom{6}{k} (0.2)^k (0.8)^{6-k}$$
2. (a) $$P(X = 2) = \binom{6}{2} (0.2)^2 (0.8)^4 = 15 \times 0.04 \times 0.4096 = 0.24576 \approx 0.2458$$
3. (b) $P(X = 0) = (0.8)^6 = 0.262144$ এবং $P(X = 1) = 6 (0.2)(0.8)^5 = 0.393216$। $$P(X \le 1) = 0.262144 + 0.393216 = 0.65536 \approx 0.6554$$
4. (c) Complement নাও: $P(X \ge 2) = 1 - P(X \le 1) = 1 - 0.65536 = 0.34464 \approx 0.3446$।
5. Mean $= np = 6 \times 0.2 = 1.2$। Variance $= npq = 6 \times 0.2 \times 0.8 = 0.96$।

✓ Variance $0.96 <$ mean $1.2$, binomial-এ ঠিক এমনটাই হওয়ার কথা।

**উত্তর:** (a) $0.2458$ (b) $0.6554$ (c) $0.3446$; mean $= 1.2$, variance $= 0.96$

## 3.5

**500 page-এর একটা বইয়ে 300 টা printing error random ভাবে ছড়ানো (Poisson)। (a) প্রতি page-এ গড় error সংখ্যা $\lambda$ বের করো, এবং variance বলো। (b) একটা page-এ কোনো error নেই, ঠিক একটা error, আর অন্তত দুইটা error থাকার probability বের করো। (c) একসাথে বেছে নেওয়া 3 টা page-এ একটাও error না থাকার probability বের করো।**

**পদ্ধতি:** $\lambda$ = প্রতি interval-এ গড়; interval বদলালে $\lambda$-ও scale করো।

1. (a) $\lambda = \dfrac{300}{500} = 0.6$ টা error প্রতি page-এ। Poisson variable-এর জন্য mean $=$ variance $= \lambda = 0.6$।
2. (b) $$P(X = k) = \dfrac{e^{-0.6}(0.6)^k}{k!}$$
3. $P(X = 0) = e^{-0.6} = 0.5488$।
4. $P(X = 1) = 0.6\,e^{-0.6} = 0.3293$।
5. $$P(X \ge 2) = 1 - P(X = 0) - P(X = 1) = 1 - 1.6\,e^{-0.6} = 1 - 0.8781 = 0.1219$$
6. (c) 3 page-এর জন্য interval 3 গুণ বড়, তাই $\lambda' = 3 \times 0.6 = 1.8$। $$P(Y = 0) = e^{-1.8} = 0.1653$$
7. ✓ Page-গুলো independent ধরেও একই উত্তর: $(e^{-0.6})^3 = e^{-1.8}$।

⚠️ 3 page-এর জন্য $\lambda = 0.6$ নিও না। প্রশ্নে যে interval চাওয়া হয়েছে, rate-কে সেটার সাথে মেলাতে হবে।

**উত্তর:** (a) $\lambda = 0.6$, variance $= 0.6$ (b) $0.5488$, $0.3293$, $0.1219$ (c) $0.1653$

## 3.6

**একটা machine-এর তৈরি bolt-এর দৈর্ঘ্য normally distributed, mean $20$ mm আর standard deviation $0.4$ mm। Bolt $19.5$ mm-এর চেয়ে ছোট বা $20.8$ mm-এর চেয়ে বড় হলে reject হয়। কত শতাংশ bolt reject হয় বের করো। 1000 টা bolt-এর একটা batch-এ মোটামুটি কয়টা reject হবে?**

**পদ্ধতি:** দুইটা limit-ই standardise করো, accepted area বের করো, তারপর complement নাও।

1. $X \sim N(20, 0.4^2)$। $Z = \dfrac{X - 20}{0.4}$ দিয়ে standardise করো।
2. $x = 19.5$: $z_1 = \dfrac{19.5 - 20}{0.4} = -1.25$। $x = 20.8$: $z_2 = \dfrac{20.8 - 20}{0.4} = 2$।
3. Accepted: $$P(19.5 < X < 20.8) = \Phi(2) - \Phi(-1.25) = 0.9772 - (1 - 0.8944) = 0.9772 - 0.1056 = 0.8716$$
4. Rejected: $1 - 0.8716 = 0.1284$, মানে $12.84\%$।
5. 1000 টা bolt-এ: $1000 \times 0.1284 = 128.4 \approx 128$ টা bolt।

✓ দুই tail আলাদাভাবে check করো: $P(Z < -1.25) = 0.1056$ এবং $P(Z > 2) = 0.0228$; $0.1056 + 0.0228 = 0.1284$।

**উত্তর:** $12.84\%$ reject, 1000-এর মধ্যে প্রায় $128$ টা bolt
