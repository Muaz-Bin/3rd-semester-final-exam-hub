## A1
+45 = 00101101

**(a) Sign-magnitude:** sign bit 1 + মান 0101101 → **10101101**

**(b) Two's complement:**

| ধাপ | Bit |
|---|---|
| +45 binary-তে | 00101101 |
| সব bit উল্টাও (1's complement) | 11010010 |
| 1 যোগ করো | **11010011** |

সুতরাং −45 = **11010011**।

## A2
**(a)**
- 10110100: MSB = 1 → ঋণাত্মক। Two's complement: উল্টাও → 01001011, +1 → 01001100 = 76। মান = **−76**।
- 01111111: MSB = 0 → ধনাত্মক = 64+32+16+8+4+2+1 = **+127**।

**(b)** সীমা = $-2^{7}$ থেকে $2^{7}-1$ = **−128 থেকে +127**। সবচেয়ে ছোট = **10000000** (−128), সবচেয়ে বড় = **01111111** (+127)।

## A3
**(a)** Sign extension: নতুন 8টি bit-এ sign bit (1) কপি করো → **11111111 11101110** (এখনো −18)।

**(b)** 00000000 11101110-এর MSB 0, তাই এটা ধনাত্মক পড়া হয়: 128+64+32+8+4+2 = **+238** (ভুল মান)। এ কারণেই ঋণাত্মক সংখ্যাকে sign-extend করতে হয়, 0 দিয়ে ভরানো যায় না।

## A4
37 = 00100101, 59 = 00111011

**59-এর two's complement (= −59):** উল্টাও → 11000100, +1 → **11000101**

**যোগ:**

| | Bit |
|---|---|
| 37 | 00100101 |
| + (−59) | 11000101 |
| যোগফল | **11101010** (কোনো carry বের হয়নি) |

**যাচাই:** MSB = 1 → ঋণাত্মক। 11101010-এর two's complement → 00010101 + 1 = 00010110 = 22। ফলাফল = **−22**, আর 37 − 59 = −22 ✓। Operand দুটোর চিহ্ন ভিন্ন, তাই overflow নেই।

## A5
100 = 01100100, 50 = 00110010

| | Bit |
|---|---|
| 100 | 01100100 |
| + 50 | 00110010 |
| যোগফল | 10010110 |

ফলাফলের MSB 1, তাই এটা **−106** পড়া হয়, অথচ 100 + 50 = 150 > +127। **হ্যাঁ, overflow হয়েছে।**

**শনাক্তকরণ:** দুটো operand-ই ধনাত্মক (চিহ্ন 0) কিন্তু যোগফল ঋণাত্মক (চিহ্ন 1) → overflow। Hardware-এ: MSB-তে ঢোকা carry = 1, MSB থেকে বের হওয়া carry = 0; $1 \oplus 0 = 1$ → **OF = 1**।

## A6
```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 300" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="A6arrbn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs><rect x="20" y="10" width="140" height="32" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="90" y="30" text-anchor="middle" fill="#101828" font-weight="bold">Register A</text><rect x="220" y="10" width="140" height="32" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="290" y="30" text-anchor="middle" fill="#101828" font-weight="bold">Register B</text><rect x="270" y="72" width="100" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="320" y="91" text-anchor="middle" fill="#101828">Complementer</text><rect x="200" y="132" width="150" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="275" y="151" text-anchor="middle" fill="#101828">Switch (MUX)</text><rect x="40" y="196" width="270" height="34" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="175" y="217" text-anchor="middle" fill="#101828" font-weight="bold">Adder</text><rect x="330" y="200" width="44" height="26" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="352" y="217" text-anchor="middle" fill="#101828" font-weight="bold">OF</text><rect x="95" y="262" width="180" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="185" y="281" text-anchor="middle" fill="#101828">ফলাফল → A</text><path d="M290 42 L290 56" stroke="#101828" stroke-width="1.5" fill="none"/><circle cx="290" cy="56" r="2.5" fill="#101828"/><path d="M290 56 L235 56 L235 132" stroke="#101828" stroke-width="1.5" fill="none" marker-end="url(#A6arrbn)"/><path d="M290 56 L320 56 L320 72" stroke="#101828" stroke-width="1.5" fill="none" marker-end="url(#A6arrbn)"/><path d="M320 102 L320 132" stroke="#101828" stroke-width="1.5" fill="none" marker-end="url(#A6arrbn)"/><text x="229" y="95" text-anchor="end" font-size="11" fill="#101828">B</text><text x="326" y="124" text-anchor="start" font-size="11" fill="#101828">B̅ / −B</text><path d="M275 162 L275 196" stroke="#101828" stroke-width="1.5" fill="none" marker-end="url(#A6arrbn)"/><path d="M65 42 L65 196" stroke="#101828" stroke-width="1.5" fill="none" marker-end="url(#A6arrbn)"/><text x="71" y="120" text-anchor="start" font-size="11" fill="#101828">A</text><path d="M175 230 L175 262" stroke="#101828" stroke-width="1.5" fill="none" marker-end="url(#A6arrbn)"/><path d="M310 213 L330 213" stroke="#101828" stroke-width="1.5" fill="none" marker-end="url(#A6arrbn)"/><path d="M186 147 L200 147" stroke="#101828" stroke-width="1.5" fill="none" marker-end="url(#A6arrbn)"/><text x="180" y="142" text-anchor="end" font-size="11" fill="#101828">SW</text><text x="180" y="158" text-anchor="end" font-size="10" fill="#101828">0 = যোগ, 1 = বিয়োগ</text></svg>
```

*চিত্র: Two's complement যোগ ও বিয়োগের hardware।*

- **Register A ও B** দুটো operand রাখে; ফলাফল আবার A-তে যায়।
- **Complementer** B-র two's complement (−B) তৈরি করে।
- **Switch (SW)** হলো যোগ/বিয়োগ নিয়ন্ত্রণ: **SW = 0 হলে B**, **SW = 1 হলে −B** পাঠায়।
- **Adder** A আর বেছে নেওয়া input যোগ করে; overflow হলে **OF** = 1 হয়।

**A + B:** SW = 0 → adder পায় A ও B → A + B।
**A − B:** SW = 1 → adder পায় A ও −B → A + (−B) = **A − B**। তাই $A - B = A + (-B)$ (−B = B-র two's complement) ব্যবহার করে একই adder দুটো কাজই করে।

## A7
**(a) আংশিক গুণফল** (M = 1011 = 11, Q = 1101 = 13):

| Multiplier bit | আংশিক গুণফল |
|---|---|
| $q_0$ = 1 | 1011 |
| $q_1$ = 0 | 0000 (1 ঘর বাঁয়ে) |
| $q_2$ = 1 | 1011 (2 ঘর বাঁয়ে) = 101100 |
| $q_3$ = 1 | 1011 (3 ঘর বাঁয়ে) = 1011000 |
| যোগফল | **10001111** |

1011 + 0 + 101100 + 1011000 = 10001111 = **143** (11 × 13 = 143 ✓)।

**কেন দ্বিগুণ দৈর্ঘ্য:** দুটো n-bit সংখ্যার গুণফলে সর্বোচ্চ 2n bit লাগতে পারে (4 bit-এর সবচেয়ে বড়: 15 × 15 = 225, লাগে 8 bit), তাই গুণফলের জন্য **দ্বিগুণ দৈর্ঘ্যের (2n-bit)** register জোড়া (A, Q) লাগে।

**(b)** প্রতি cycle-এর নিয়ম: $Q_0$ = 1 হলে → যোগ (A ← A + M); তারপর C, A, Q ডানে shift।

| ধাপ | C | A | Q | কাজ |
|---|---|---|---|---|
| শুরু | 0 | 0000 | 1101 | M = 1011 |
| 1 | 0 | 1011 | 1101 | যোগ ($Q_0$ = 1): A ← A + M |
| 1 | 0 | 0101 | 1110 | Shift |
| 2 | 0 | 0010 | 1111 | শুধু shift ($Q_0$ = 0) |
| 3 | 0 | 1101 | 1111 | যোগ ($Q_0$ = 1): A ← A + M |
| 3 | 0 | 0110 | 1111 | Shift |
| 4 | 1 | 0001 | 1111 | যোগ ($Q_0$ = 1): A ← A + M, carry → C |
| 4 | 0 | 1000 | 1111 | Shift |

**গুণফল = A,Q = 1000 1111 = 10001111 = 143।**
