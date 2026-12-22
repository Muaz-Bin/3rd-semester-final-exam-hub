## B8
চারটি উপাদান: **opcode, source operand reference, result operand reference, next instruction reference।**

| উপাদান | ADD R3, R1, R2-তে |
|---|---|
| Opcode | **ADD** |
| Source operand reference | **R1, R2** |
| Result operand reference | **R3** |
| Next instruction reference | **অন্তর্নিহিত (PC)**: ক্রম অনুযায়ী পরের instruction |

## B9
**(a) Three-address — 3টি instruction**
```
ADD X, A, B    ; X ← A + B
MUL X, X, C    ; X ← X × C
SUB X, X, D    ; X ← X − D
```
**(b) Two-address — 4টি instruction**
```
MOV X, A       ; X ← A
ADD X, B       ; X ← X + B
MUL X, C       ; X ← X × C
SUB X, D       ; X ← X − D
```
**(c) One-address (accumulator) — 5টি instruction**
```
LOAD A         ; AC ← A
ADD B          ; AC ← AC + B
MUL C          ; AC ← AC × C
SUB D          ; AC ← AC − D
STORE X        ; X ← AC
```
**(d) Zero-address (stack) — 8টি instruction**
```
PUSH A         ; stack: A
PUSH B         ; stack: A, B
ADD            ; stack: A+B
PUSH C         ; stack: A+B, C
MUL            ; stack: (A+B)×C
PUSH D         ; stack: (A+B)×C, D
SUB            ; stack: (A+B)×C − D
POP X          ; X ← top
```
**সংখ্যা: 3, 4, 5, 8** — প্রতি instruction-এ address যত কম, instruction তত বেশি।

## B10
**(a)** 6-bit opcode → $2^6$ = **64টি opcode**।

**(b)** বাকি bit = 24 − 6 = 18। দুটো address → 18 / 2 = **প্রতিটি 9 bit** → $2^9$ = **512টি ঘর**।

**(c)** তিনটি address → 18 / 3 = **প্রতিটি 6 bit** → $2^6$ = **64টি ঘর**।

## B11
| # | Instruction | Operation-এর শ্রেণি |
|---|---|---|
| 1 | MOV R1, R2 | **Data transfer** |
| 2 | NEG R1 | **Arithmetic** |
| 3 | NOT R3 | **Logical** |
| 4 | CALL SUB1 | **Transfer of control** (procedure call) |
| 5 | IN R1, PORT3 | **I/O** |
| 6 | শুধু OS-এর instruction যা interrupt বন্ধ করে | **System control** |

## B12
Trace: ADD → R1 = −2 → branch; ADD → R1 = −1 → branch; ADD → R1 = 0 → BRANCH skip → HALT।

**(a)** ADD A execute হয় **3 বার**।
**(b)** শেষে R1 = **0**।
**(c)** দুটোই **transfer of control** instruction: ISZ হলো **skip**, BRANCH হলো **branch (jump)**।

## B13
| # | Register / বিষয় | User-visible নাকি user-invisible? | ভূমিকা |
|---|---|---|---|
| (i) | PC | **User-invisible** (control) | পরের instruction-এর address রাখে |
| (ii) | LOAD R2, #7-এর R2 | **User-visible** (general purpose / data) | data মান 7 রাখে (immediate operand) |
| (iii) | MAR | **User-invisible** (control) | যে memory address read/write হবে তা রাখে |
| (iv) | SUB R1, #5-এর পর Z flag (R1 = 5) | **User-visible** (condition code) | ফলাফল 0 বলে Z = 1; branch এটা পরীক্ষা করে |
| (v) | IR | **User-invisible** (control) | এখন execute হওয়া instruction রাখে |
| (vi) | LOAD R1, [R2]-এর R2 (R2 = 500) | **User-visible** (address register) | address 500 রাখে (register indirect); R1 ← Memory[500] |

## B14
| Instruction-এর পর | R1 | R2 | Z | N |
|---|---|---|---|---|
| শুরু | ? | ? | 0 | 0 |
| LOAD R2, #500 | ? | 500 | 0 | 0 |
| LOAD R1, [R2] | 25 | 500 | 0 | 0 |
| ADD R1, #10 | 35 | 500 | 0 | 0 |
| SUB R1, #35 | **0** | 500 | **1** | **0** |

- LOAD R2, #500: immediate → R2 = 500। LOAD R1, [R2]: register indirect → R1 = Memory[500] = 25 (LOAD flag বদলায় না)।
- ADD: 25 + 10 = 35 (শূন্য নয়, ধনাত্মক → Z = 0, N = 0)। SUB: 35 − 35 = 0 → **Z = 1, N = 0**।
