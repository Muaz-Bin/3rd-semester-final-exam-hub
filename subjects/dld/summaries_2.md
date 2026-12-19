## 2.1

### EN

- A **decoder** turns an n-bit code into $2^n$ outputs; only the output whose number equals the code is 1.
- Each output is one **minterm**: $D_0 = \overline{A_1}\,\overline{A_0}$, $D_1 = \overline{A_1}A_0$, $D_2 = A_1\overline{A_0}$, $D_3 = A_1A_0$.
- 2-to-4 circuit = 2 NOT gates + 4 AND gates.
- **Enable E**: E = 0 → all outputs 0; E = 1 → normal working. Add E as an extra input to every AND gate.
- Like lift buttons: one code → one light on.

### BN

- **Decoder** একটা n-bit কোড-কে $2^n$ টা output-এ ভাঙে; যে output-এর নম্বর কোডের সমান, শুধু সেটাই 1 হয়।
- প্রতিটা output একটা করে **minterm**: $D_0 = \overline{A_1}\,\overline{A_0}$, $D_1 = \overline{A_1}A_0$, $D_2 = A_1\overline{A_0}$, $D_3 = A_1A_0$।
- 2-to-4 circuit = ২টা NOT gate + ৪টা AND gate।
- **Enable E**: E = 0 হলে সব output 0; E = 1 হলে স্বাভাবিক কাজ। প্রতিটা AND gate-এ E একটা বাড়তি input হিসেবে দাও।
- লিফটের বোতামের মতো: একটা কোড দিলে একটাই বাতি জ্বলে।

## 2.2

### EN

- 3-to-8 decoder: inputs $A_2A_1A_0$ ($A_2$ = MSB), outputs $D_0$–$D_7$, one minterm each.
- Circuit = 3 NOT gates + 8 three-input AND gates; e.g. $D_5 = A_2\overline{A_1}A_0$.
- Bigger decoders are built from smaller ones **with enable** (decoder expansion).
- 3-to-8 from two 2-to-4: $A_1, A_0$ to both; $\overline{A_2}$ → upper E ($D_0$–$D_3$); $A_2$ → lower E ($D_4$–$D_7$).
- 6-to-64 = four 4-to-16 decoders + one 2-to-4 decoder.

### BN

- 3-to-8 decoder: input $A_2A_1A_0$ ($A_2$ = MSB), output $D_0$–$D_7$, প্রতিটা একটা করে minterm।
- Circuit = ৩টা NOT gate + ৮টা তিন-input-এর AND gate; যেমন $D_5 = A_2\overline{A_1}A_0$।
- Enable থাকা ছোট decoder জুড়ে বড় decoder বানানো যায় (decoder expansion)।
- দুটো 2-to-4 দিয়ে 3-to-8: $A_1, A_0$ দুটোতেই; $\overline{A_2}$ → উপরেরটার E ($D_0$–$D_3$); $A_2$ → নিচেরটার E ($D_4$–$D_7$)।
- 6-to-64 = চারটা 4-to-16 decoder + একটা 2-to-4 decoder।

## 2.3

### EN

- NAND-gate decoder: selected output = **0**, all other outputs = 1 (**active-LOW** outputs).
- Outputs are complemented minterms: $\overline{D_0} = \overline{E\overline{A_1}\,\overline{A_0}}$ … $\overline{D_3} = \overline{EA_1A_0}$.
- Enable is also active-LOW: works when $\overline{E} = 0$; when $\overline{E} = 1$ all outputs are 1.
- Circuit: 3 NOT gates ($A_1$, $A_0$, $\overline{E}$) + 4 three-input NAND gates.
- ⚠️ PDF Table 4/5 typo: decimal 2 is input **10**, not 11.

### BN

- NAND gate-এর decoder: বেছে নেওয়া output = **0**, বাকি সব output = 1 (**active-LOW** output)।
- Output-গুলো উল্টানো minterm: $\overline{D_0} = \overline{E\overline{A_1}\,\overline{A_0}}$ … $\overline{D_3} = \overline{EA_1A_0}$।
- Enable-ও active-LOW: $\overline{E} = 0$ হলে কাজ করে; $\overline{E} = 1$ হলে সব output 1।
- Circuit: ৩টা NOT gate ($A_1$, $A_0$, $\overline{E}$) + ৪টা তিন-input-এর NAND gate।
- ⚠️ PDF-এর ৪ ও ৫ নম্বর table-এ ভুল: দশমিক 2-এর input **10**, 11 না।

## 2.4

### EN

- A decoder gives all $2^n$ minterms, so decoder + OR gates can build **any** function.
- n inputs, m outputs → one n-to-$2^n$ decoder + m OR gates.
- **No simplification needed**: just OR the minterm outputs.
- Full adder: $S = \sum m(1,2,4,7)$, $C = \sum m(3,5,6,7)$ with a 3-to-8 decoder and two 4-input OR gates.
- X goes to the MSB input; output 7 feeds both OR gates.

### BN

- Decoder সব $2^n$ টা minterm দেয়, তাই decoder + OR gate দিয়ে **যেকোনো** function বানানো যায়।
- n টা input, m টা output → একটা n-to-$2^n$ decoder + m টা OR gate।
- **সরল করার দরকার নেই**: শুধু minterm-এর output-গুলো OR করো।
- Full adder: 3-to-8 decoder আর দুটো চার-input-এর OR gate দিয়ে $S = \sum m(1,2,4,7)$, $C = \sum m(3,5,6,7)$।
- X যায় MSB input-এ; output 7 দুটো OR gate-এই যায়।

## 2.5

### EN

- **Encoder** = reverse of a decoder: $2^n$ inputs → n outputs; only one input may be 1.
- 8-to-3 (octal-to-binary): $A_0 = E_1+E_3+E_5+E_7$, $A_1 = E_2+E_3+E_6+E_7$, $A_2 = E_4+E_5+E_6+E_7$.
- Circuit = three 4-input OR gates; $E_0$ is not connected.
- Limitation 1: two active inputs give a wrong code ($E_3 = E_6 = 1$ → 111).
- Limitation 2: output 000 for both "$E_0 = 1$" and "no input" → fixed by a priority encoder with valid bit V.

### BN

- **Encoder** = decoder-এর উল্টো: $2^n$ টা input → n টা output; একসাথে শুধু একটা input 1 হতে পারে।
- 8-to-3 (octal থেকে binary): $A_0 = E_1+E_3+E_5+E_7$, $A_1 = E_2+E_3+E_6+E_7$, $A_2 = E_4+E_5+E_6+E_7$।
- Circuit = তিনটা চার-input-এর OR gate; $E_0$ কোথাও যুক্ত না।
- সীমাবদ্ধতা ১: দুটো input একসাথে 1 হলে ভুল কোড আসে ($E_3 = E_6 = 1$ → 111)।
- সীমাবদ্ধতা ২: "$E_0 = 1$" আর "কোনো input নেই" দুই ক্ষেত্রেই output 000 → priority encoder আর বৈধতার bit V দিয়ে সমাধান।

## 2.6

### EN

- **Priority encoder**: if several inputs are 1, the one with the **highest subscript** wins.
- **বৈধতার bit** $V = E_3+E_2+E_1+E_0$; V = 0 means no input is active.
- $A_1 = E_3 + E_2$, $A_0 = E_3 + E_1\overline{E_2}$ (from the K-maps).
- Compact table: 5 rows covering 1 + 1 + 2 + 4 + 8 = 16 combinations.
- ⚠️ The PDF's Figure 12 says "A2"; it is really $A_0$.

### BN

- **Priority encoder**: একাধিক input 1 হলে যার **নম্বর সবচেয়ে বড়**, সে-ই জেতে।
- **বৈধতার bit** $V = E_3+E_2+E_1+E_0$; V = 0 মানে কোনো input চালু নেই।
- $A_1 = E_3 + E_2$, $A_0 = E_3 + E_1\overline{E_2}$ (K-map থেকে)।
- ছোট আকারের table: ৫টা সারি, যা 1 + 1 + 2 + 4 + 8 = 16 টা সংমিশ্রণ ঢাকে।
- ⚠️ PDF-এর ১২ নম্বর চিত্রে লেখা "A2"; আসলে এটা $A_0$।
