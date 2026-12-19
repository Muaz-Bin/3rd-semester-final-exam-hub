## 1.1

### EN

- **Multiplexing = sharing:** many sources share one line; MUX is **many-to-one**.
- A **MUX** has $n$ data inputs, $m$ select lines and 1 output, with $2^m = n$.
- It is called a **data selector**: only the input chosen by the select code reaches Y.
- Works like a **rotary switch** whose knob is the select code.
- Types: 2-to-1 (1 select), 4-to-1 (2), 8-to-1 (3), 16-to-1 (4).

### BN

- **Multiplexing মানে ভাগাভাগি:** অনেক উৎস একটি লাইন ভাগ করে নেয়; MUX হলো **অনেক থেকে এক**।
- **MUX**-এ $n$ টি data input, $m$ টি select line আর 1 টি output থাকে, যেখানে $2^m = n$।
- একে **data selector** বলে: select কোড যে input বেছে নেয়, শুধু সেটিই Y-তে যায়।
- এটি **ঘোরানো সুইচের** মতো কাজ করে, যার নব হলো select কোড।
- প্রকার: 2-to-1 (1 টি select), 4-to-1 (2 টি), 8-to-1 (3 টি), 16-to-1 (4 টি)।

## 1.2

### EN

- 2-to-1 MUX: inputs $D_0, D_1$, select $S_0$, output Y.
- $S_0 = 0 \Rightarrow Y = D_0$; $S_0 = 1 \Rightarrow Y = D_1$.
- Truth table: $Y = \sum m(1,3,6,7)$ with variables $S_0, D_1, D_0$.
- K-map gives two pairs: $Y = \overline{S_0}D_0 + S_0D_1$.
- Circuit: **1 NOT + 2 AND + 1 OR**.

### BN

- 2-to-1 MUX: input $D_0, D_1$, select $S_0$, output Y।
- $S_0 = 0 \Rightarrow Y = D_0$; $S_0 = 1 \Rightarrow Y = D_1$।
- Truth table থেকে: চলক $S_0, D_1, D_0$ ধরে $Y = \sum m(1,3,6,7)$।
- K-map-এ দুটি জোড়া পাওয়া যায়: $Y = \overline{S_0}D_0 + S_0D_1$।
- Circuit: **1 টি NOT + 2 টি AND + 1 টি OR**।

## 1.3

### EN

- 4-to-1 MUX: $D_0$–$D_3$, select $S_1$ (MSB) and $S_0$.
- $S_1S_0$ = 00, 01, 10, 11 → $Y = D_0, D_1, D_2, D_3$.
- $Y = \overline{S_1}\,\overline{S_0}D_0 + \overline{S_1}S_0D_1 + S_1\overline{S_0}D_2 + S_1S_0D_3$.
- Circuit: **2 NOT + 4 three-input AND + 1 four-input OR**.
- Enable (active-HIGH): E = 0 → Y = 0; E = 1 → normal working.

### BN

- 4-to-1 MUX: $D_0$–$D_3$, select $S_1$ (MSB) আর $S_0$।
- $S_1S_0$ = 00, 01, 10, 11 হলে → $Y = D_0, D_1, D_2, D_3$।
- $Y = \overline{S_1}\,\overline{S_0}D_0 + \overline{S_1}S_0D_1 + S_1\overline{S_0}D_2 + S_1S_0D_3$।
- Circuit: **2 টি NOT + 3-input-এর 4 টি AND + 4-input-এর 1 টি OR**।
- Enable (active-HIGH): E = 0 হলে Y = 0; E = 1 হলে স্বাভাবিক কাজ।

## 1.4

### EN

- TTL ICs: 74150 (16-to-1), 74151 and 74152 (8-to-1), 74153 (dual 4-to-1), 74157 and 74158 (quad 2-to-1).
- CMOS ICs (low power): 4051, 4052, 4053, 4067, 4097 — analog MUX/DEMUX.
- **Cascading (tree multiplexing)** builds a big MUX from small ones.
- 4-to-1 = **three** 2-to-1 MUXes: $S_0$ to the first stage, $S_1$ to the last.
- 8-to-1 = two 4-to-1 ($S_1S_0$) + one 2-to-1 ($S_2$).

### BN

- TTL IC: 74150 (16-to-1), 74151 ও 74152 (8-to-1), 74153 (একটি চিপে দুটি 4-to-1), 74157 ও 74158 (একটি চিপে চারটি 2-to-1)।
- CMOS IC (কম বিদ্যুৎ খরচ): 4051, 4052, 4053, 4067, 4097 — অ্যানালগ MUX/DEMUX।
- **Cascading (গাছ-আকৃতির multiplexing)** দিয়ে ছোট MUX জুড়ে বড় MUX বানানো হয়।
- 4-to-1 = **তিনটি** 2-to-1 MUX: প্রথম ধাপে $S_0$, শেষ ধাপে $S_1$।
- 8-to-1 = দুটি 4-to-1 ($S_1S_0$) + একটি 2-to-1 ($S_2$)।

## 1.5

### EN

- Applications: data routing, data bussing, switch setting comparator, function generator, parallel-to-serial, cable TV, telephone, sharing a printer.
- Function generator: variables → select lines; minterm present → **1**, absent → **0**.
- $f = \sum m(1,3,5)$: $D_1, D_3, D_5$ = 1, others 0.
- Full adder SUM $= \sum m(1,2,4,7)$: $D_1, D_2, D_4, D_7$ = 1.
- MUX is a **universal logic circuit**: it can make any truth table.

### BN

- ব্যবহার: data routing, data bussing, সুইচ সেটিং তুলনাকারী, function generator, parallel থেকে serial, ক্যাবল টিভি, টেলিফোন, প্রিন্টার ভাগাভাগি।
- Function generator: চলকগুলো → select line; minterm থাকলে **1**, না থাকলে **0**।
- $f = \sum m(1,3,5)$: $D_1, D_3, D_5$ = 1, বাকিগুলো 0।
- Full adder-এর SUM $= \sum m(1,2,4,7)$: $D_1, D_2, D_4, D_7$ = 1।
- MUX একটি **সর্বজনীন (universal) logic circuit**: যেকোনো truth table বানাতে পারে।

## 1.6

### EN

- **DEMUX** = one input → one of $n$ outputs (**one-to-many**), $2^m = n$; called a **data distributor**.
- 1-to-2: $Y_0 = \overline{S_0}D$, $Y_1 = S_0D$ (1 NOT + 2 AND).
- 1-to-4: $Y_0 = \overline{S_1}\,\overline{S_0}D$ … $Y_3 = S_1S_0D$ (2 NOT + 4 AND).
- ICs: 74138 (1-to-8), 74139/74155/74156 (dual 1-to-4), 74154/74159 (1-to-16).
- Uses: data and clock demultiplexing, memory addressing, serial-to-parallel; with D = 1 it is a **decoder**.

### BN

- **DEMUX** = একটি input → $n$ টি output-এর একটিতে (**এক থেকে অনেক**), $2^m = n$; একে **data distributor** বলে।
- 1-to-2: $Y_0 = \overline{S_0}D$, $Y_1 = S_0D$ (1 টি NOT + 2 টি AND)।
- 1-to-4: $Y_0 = \overline{S_1}\,\overline{S_0}D$ … $Y_3 = S_1S_0D$ (2 টি NOT + 4 টি AND)।
- IC: 74138 (1-to-8), 74139/74155/74156 (একটি চিপে দুটি 1-to-4), 74154/74159 (1-to-16)।
- ব্যবহার: data ও clock demultiplexing, মেমোরি addressing, serial থেকে parallel; D = 1 রাখলে এটি **decoder**।
