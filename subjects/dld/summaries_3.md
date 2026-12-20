## 3.1

### EN
- A **latch** is a 1-bit memory: its output depends on the inputs and on the previous output.
- NAND latch = two **cross-coupled NAND gates**; outputs Q and $\overline{Q}$.
- Inputs are **active-LOW**: 1,1 hold; SET = 0 → Q = 1; RESET = 0 → Q = 0.
- SET = RESET = 0 is **invalid**: $Q = \overline{Q} = 1$, then an unpredictable state.
- A pulse asking for the state already held has no effect (Example 5-1: Q = 1 at $T_2$, 0 at $T_5$).

### BN
- **Latch** হলো 1-bit-এর memory: এর output নির্ভর করে input আর আগের output দুটোর ওপর।
- NAND latch = দুটি **আড়াআড়ি যুক্ত NAND gate**; output হলো Q আর $\overline{Q}$।
- Input দুটো **active-LOW**: 1,1 হলে আগের মান থাকে; SET = 0 → Q = 1; RESET = 0 → Q = 0।
- SET = RESET = 0 **অবৈধ**: $Q = \overline{Q} = 1$ হয়, পরে অবস্থা অনিশ্চিত।
- যে অবস্থা আগেই আছে সেটা চাইলে কিছুই বদলায় না (উদাহরণ 5-1: $T_2$-এ Q = 1, $T_5$-এ 0)।

## 3.2

### EN
- **Flip-flop** = latch + **clock**; output changes only at a clock edge.
- **PGT** = 0 → 1 (rising edge); **NGT** = 1 → 0 (falling edge).
- Triangle ▷ at CLK = edge-triggered; bubble + ▷ = negative-edge-triggered.
- Latch is level-sensitive (changes any time); FF is edge-triggered (changes in step with the clock).
- Inputs decide **what** the output becomes; the clock edge decides **when**.

### BN
- **Flip-flop** = latch + **clock**; output বদলায় শুধু clock edge-এ।
- **PGT** = 0 → 1 (উঠন্ত edge); **NGT** = 1 → 0 (নামন্ত edge)।
- CLK-এ ত্রিভুজ ▷ = edge-triggered; bubble + ▷ = negative-edge-triggered।
- Latch লেভেলে সাড়া দেয় (যেকোনো সময় বদলায়); FF edge-triggered (clock-এর তালে বদলায়)।
- Input ঠিক করে output **কী** হবে; clock edge ঠিক করে **কখন** হবে।

## 3.3

### EN
- J-K FF at the active edge: 00 no change, 10 set, 01 reset, 11 **toggle**.
- No invalid state (J = K = 1 toggles instead).
- Read J and K just before each active edge; the other edges do nothing.
- Inside: **edge detector** (narrow $\text{CLK}^*$ spike) + **pulse-steering NANDs** + **NAND latch**.
- Feedback: $\overline{Q}$ to the J gate, Q to the K gate — this makes toggling possible.

### BN
- Active edge-এ J-K FF: 00 পরিবর্তন নেই, 10 set, 01 reset, 11 **toggle**।
- কোনো অবৈধ অবস্থা নেই (J = K = 1 হলে toggle হয়)।
- প্রতিটা active edge-এর ঠিক আগের J আর K দেখো; অন্য edge-এ কিছু হয় না।
- ভেতরে: **edge শনাক্তকারী** (সরু $\text{CLK}^*$ pulse) + **pulse চালনা NAND** + **NAND latch**।
- ফিরতি সংযোগ (feedback): $\overline{Q}$ যায় J-এর gate-এ, Q যায় K-এর gate-এ — এজন্যই toggle সম্ভব।

## 3.4

### EN
- **D FF**: at the active edge Q = D; otherwise Q holds.
- **D latch**: EN = 1 → transparent (Q follows D); EN = 0 → latched (Q holds).
- D latch = NAND latch + two steering NANDs + inverter on D; no edge detector.
- Neither has an invalid state because D and $\overline{D}$ are always opposite.
- Same inputs: the D FF changes only at edges, the D latch changes during the whole HIGH level of EN.

### BN
- **D FF**: active edge-এ Q = D; বাকি সময় Q আগের মান ধরে রাখে।
- **D latch**: EN = 1 → স্বচ্ছ (Q, D-কে অনুসরণ করে); EN = 0 → আটকানো (Q ধরে রাখে)।
- D latch = NAND latch + দুটি চালনা NAND + D-তে একটি inverter; কোনো edge শনাক্তকারী নেই।
- কারোরই অবৈধ অবস্থা নেই, কারণ D আর $\overline{D}$ সবসময় উল্টো।
- একই input-এ: D FF বদলায় শুধু edge-এ, D latch বদলায় EN-এর পুরো HIGH সময়জুড়ে।

## 3.5

### EN
- **Register** = a group of FFs, one per bit.
- **Parallel transfer**: all bits copied with one clock pulse ($Y_2 = X_2$, $Y_1 = X_1$, $Y_0 = X_0$).
- **Shift register**: FFs in a chain; each pulse moves every bit one place.
- **Serial transfer**: one bit per pulse; N bits need N pulses but only one wire.
- Example 5-13: X = 101, Y = 000 → after 3 pulses Y = 101; after 6 pulses all FFs = 0.

### BN
- **Register** = কয়েকটি FF-এর দল, প্রতি bit-এর জন্য একটি।
- **Parallel transfer**: এক clock pulse-এই সব bit কপি হয় ($Y_2 = X_2$, $Y_1 = X_1$, $Y_0 = X_0$)।
- **Shift register**: FF-গুলো শিকলের মতো যুক্ত; প্রতি pulse-এ প্রতিটা bit এক ঘর সরে।
- **Serial transfer**: প্রতি pulse-এ একটি bit; N bit-এ N pulse লাগে, কিন্তু তার লাগে একটাই।
- উদাহরণ 5-13: X = 101, Y = 000 → 3 pulse-এর পরে Y = 101; 6 pulse-এর পরে সব FF = 0।

## 3.6

### EN
- The MPU stores data $D_3$–$D_0$ in register X (four D FFs) by a parallel transfer.
- AND 1 detects the address: $A_{15}$–$A_9$ direct, $A_8$ through an inverter.
- Required address code: **11111110**.
- AND 2 lets the inverted $\overline{WR}$ pulse clock the register only when the address is correct.
- Example 5-16(b): $A_8 = 1$ → no clock → X stays **0110**.

### BN
- MPU parallel transfer করে data $D_3$–$D_0$ register X-এ (চারটি D FF) রাখে।
- AND 1 address শনাক্ত করে: $A_{15}$–$A_9$ সরাসরি, $A_8$ একটি inverter হয়ে।
- দরকারি address code: **11111110**।
- Address ঠিক থাকলেই কেবল AND 2 উল্টানো $\overline{WR}$ pulse-কে register-এর clock-এ যেতে দেয়।
- উদাহরণ 5-16(b): $A_8 = 1$ → clock নেই → X থাকে **0110**।
