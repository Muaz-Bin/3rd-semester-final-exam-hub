## B8
Four elements: **opcode, source operand reference, result operand reference, next instruction reference.**

| Element | In ADD R3, R1, R2 |
|---|---|
| Opcode | **ADD** |
| Source operand reference | **R1, R2** |
| Result operand reference | **R3** |
| Next instruction reference | **implicit (PC)**: the next instruction in sequence |

## B9
**(a) Three-address — 3 instructions**
```
ADD X, A, B    ; X ← A + B
MUL X, X, C    ; X ← X × C
SUB X, X, D    ; X ← X − D
```
**(b) Two-address — 4 instructions**
```
MOV X, A       ; X ← A
ADD X, B       ; X ← X + B
MUL X, C       ; X ← X × C
SUB X, D       ; X ← X − D
```
**(c) One-address (accumulator) — 5 instructions**
```
LOAD A         ; AC ← A
ADD B          ; AC ← AC + B
MUL C          ; AC ← AC × C
SUB D          ; AC ← AC − D
STORE X        ; X ← AC
```
**(d) Zero-address (stack) — 8 instructions**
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
**Count: 3, 4, 5, 8** — fewer addresses per instruction means more instructions.

## B10
**(a)** 6-bit opcode → $2^6$ = **64 opcodes**.

**(b)** Bits left = 24 − 6 = 18. Two addresses → 18 / 2 = **9 bits each** → $2^9$ = **512 locations**.

**(c)** Three addresses → 18 / 3 = **6 bits each** → $2^6$ = **64 locations**.

## B11
| # | Instruction | Category of operation |
|---|---|---|
| 1 | MOV R1, R2 | **Data transfer** |
| 2 | NEG R1 | **Arithmetic** |
| 3 | NOT R3 | **Logical** |
| 4 | CALL SUB1 | **Transfer of control** (procedure call) |
| 5 | IN R1, PORT3 | **I/O** |
| 6 | OS-only instruction that disables interrupts | **System control** |

## B12
Trace: ADD → R1 = −2 → branch; ADD → R1 = −1 → branch; ADD → R1 = 0 → skip BRANCH → HALT.

**(a)** ADD A is executed **3 times**.
**(b)** Final R1 = **0**.
**(c)** Both are **transfer of control** instructions: ISZ is a **skip**, BRANCH is a **branch (jump)**.

## B13
| # | Register / item | User-visible or user-invisible? | Role |
|---|---|---|---|
| (i) | PC | **User-invisible** (control) | Holds the address of the next instruction |
| (ii) | R2 in LOAD R2, #7 | **User-visible** (general purpose / data) | Holds the data value 7 (immediate operand) |
| (iii) | MAR | **User-invisible** (control) | Holds the memory address to be read/written |
| (iv) | Z flag after SUB R1, #5 (R1 = 5) | **User-visible** (condition code) | Z = 1 because the result is 0; tested by branches |
| (v) | IR | **User-invisible** (control) | Holds the instruction currently being executed |
| (vi) | R2 in LOAD R1, [R2] (R2 = 500) | **User-visible** (address register) | Holds the address 500 (register indirect); R1 ← Memory[500] |

## B14
| After instruction | R1 | R2 | Z | N |
|---|---|---|---|---|
| Initial | ? | ? | 0 | 0 |
| LOAD R2, #500 | ? | 500 | 0 | 0 |
| LOAD R1, [R2] | 25 | 500 | 0 | 0 |
| ADD R1, #10 | 35 | 500 | 0 | 0 |
| SUB R1, #35 | **0** | 500 | **1** | **0** |

- LOAD R2, #500: immediate → R2 = 500. LOAD R1, [R2]: register indirect → R1 = Memory[500] = 25 (LOADs don't change flags).
- ADD: 25 + 10 = 35 (not zero, positive → Z = 0, N = 0). SUB: 35 − 35 = 0 → **Z = 1, N = 0**.
