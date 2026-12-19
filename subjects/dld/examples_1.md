## 1.1

**Problem.** A system must send data from 32 sensors to one ADC using a multiplexer. (a) How many select lines are needed? (b) Which input reaches the output when the select code is 10110? (c) How many select lines does a 16-to-1 MUX need?

**Solution.**

1. Use $2^m = n$ with $n = 32$: $2^m = 32 = 2^5$, so $m = 5$ select lines ($S_4$–$S_0$).
2. Select code $S_4S_3S_2S_1S_0 = 10110$. Convert to decimal: $1\cdot16 + 0\cdot8 + 1\cdot4 + 1\cdot2 + 0\cdot1 = 22$. So $Y = D_{22}$.
3. For a 16-to-1 MUX: $2^m = 16 = 2^4$, so $m = 4$.

| Data inputs $n$ | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|
| Select lines $m$ | 1 | 2 | 3 | 4 | 5 |

**Answer:** (a) 5, (b) $D_{22}$, (c) 4.

## 1.2

**Problem.** In a 2-to-1 MUX, $D_0 = 1$ and $D_1 = 0$. Find Y for $S_0 = 0$ and $S_0 = 1$ using the Boolean expression, and check which AND gate is "open".

**Solution.** $Y = \overline{S_0}D_0 + S_0D_1$.

| $S_0$ | $\overline{S_0}$ | Top AND $\overline{S_0}D_0$ | Bottom AND $S_0D_1$ | Y = OR |
|---|---|---|---|---|
| 0 | 1 | $1\cdot1 = 1$ | $0\cdot0 = 0$ | 1 (= $D_0$) |
| 1 | 0 | $0\cdot1 = 0$ | $1\cdot0 = 0$ | 0 (= $D_1$) |

- $S_0 = 0$: the top AND gate is open (gets $\overline{S_0} = 1$), so $D_0 = 1$ passes. Y = 1.
- $S_0 = 1$: the bottom AND gate is open, so $D_1 = 0$ passes. Y = 0.

Both results match the function table: $S_0 = 0 \Rightarrow Y = D_0$, $S_0 = 1 \Rightarrow Y = D_1$.

## 1.3

**Problem.** A 4-to-1 MUX with an active-HIGH enable has $D_0 = 1$, $D_1 = 0$, $D_2 = 1$, $D_3 = 0$. Find Y for: (a) E = 1, $S_1S_0 = 10$; (b) E = 1, $S_1S_0 = 11$; (c) E = 0, $S_1S_0 = 10$.

**Solution.** $Y = E(\overline{S_1}\,\overline{S_0}D_0 + \overline{S_1}S_0D_1 + S_1\overline{S_0}D_2 + S_1S_0D_3)$.

| Case | E | $S_1S_0$ | Open AND gate | Y |
|---|---|---|---|---|
| (a) | 1 | 10 | Gate 3 ($S_1\overline{S_0}D_2$) | $D_2 = 1$ |
| (b) | 1 | 11 | Gate 4 ($S_1S_0D_3$) | $D_3 = 0$ |
| (c) | 0 | 10 | none (disabled) | 0 |

Check (a) term by term: $\overline{S_1}\,\overline{S_0}D_0 = 0\cdot1\cdot1 = 0$, $\overline{S_1}S_0D_1 = 0\cdot0\cdot0 = 0$, $S_1\overline{S_0}D_2 = 1\cdot1\cdot1 = 1$, $S_1S_0D_3 = 1\cdot0\cdot0 = 0$. Sum = 1, times E = 1 → Y = 1.

## 1.4

**Problem.** In the 8-to-1 MUX built from two 4-to-1 MUXes and one 2-to-1 MUX, the select code is $S_2S_1S_0 = 110$. Trace the data path. How many 2-to-1 MUXes would a 16-to-1 tree need?

**Solution.**

1. $S_1S_0 = 10$ goes to both 4-to-1 MUXes. Upper MUX gives $D_2$; lower MUX gives $D_6$ (its third input).
2. $S_2 = 1$ goes to the 2-to-1 MUX, which picks its lower input → $Y = D_6$.
3. Check: $110_2 = 6$, so Y must be $D_6$. ✔

| Stage | Select bits | Output |
|---|---|---|
| Upper 4-to-1 | $S_1S_0 = 10$ | $D_2$ |
| Lower 4-to-1 | $S_1S_0 = 10$ | $D_6$ |
| Final 2-to-1 | $S_2 = 1$ | $D_6$ |

**16-to-1 from 2-to-1 MUXes:** stage 1 = 8, stage 2 = 4, stage 3 = 2, stage 4 = 1, total $8 + 4 + 2 + 1 = 15$ MUXes.

## 1.5

**Problem.** Implement $f(A, B, C) = \overline{A}B\overline{C} + A\overline{B}\,\overline{C} + ABC + AB\overline{C}$ with an 8-to-1 multiplexer.

**Solution.**

1. Find each minterm number (A = MSB): $\overline{A}B\overline{C} = 010 = 2$, $A\overline{B}\,\overline{C} = 100 = 4$, $ABC = 111 = 7$, $AB\overline{C} = 110 = 6$. So $f = \sum m(2, 4, 6, 7)$.
2. 3 variables → 8-to-1 MUX; A → $S_2$, B → $S_1$, C → $S_0$.
3. Connect:

| A | B | C | f | Data input |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | $D_0$ → 0 |
| 0 | 0 | 1 | 0 | $D_1$ → 0 |
| 0 | 1 | 0 | 1 | $D_2$ → 1 |
| 0 | 1 | 1 | 0 | $D_3$ → 0 |
| 1 | 0 | 0 | 1 | $D_4$ → 1 |
| 1 | 0 | 1 | 0 | $D_5$ → 0 |
| 1 | 1 | 0 | 1 | $D_6$ → 1 |
| 1 | 1 | 1 | 1 | $D_7$ → 1 |

**Answer:** $D_2, D_4, D_6, D_7$ to logic 1; $D_0, D_1, D_3, D_5$ to logic 0; output Y = f.

## 1.6

**Problem.** A 1-to-4 DEMUX has data input D = 1. The select code changes $S_1S_0 = 00 \to 11 \to 01$. Write all four outputs each time. What happens if D = 0?

**Solution.** Use $Y_0 = \overline{S_1}\,\overline{S_0}D$, $Y_1 = \overline{S_1}S_0D$, $Y_2 = S_1\overline{S_0}D$, $Y_3 = S_1S_0D$.

| $S_1S_0$ | $Y_0$ | $Y_1$ | $Y_2$ | $Y_3$ | Selected |
|---|---|---|---|---|---|
| 00 | 1 | 0 | 0 | 0 | $Y_0$ |
| 11 | 0 | 0 | 0 | 1 | $Y_3$ |
| 01 | 0 | 1 | 0 | 0 | $Y_1$ |

Only the selected output copies D; the others are 0. If D = 0, all four outputs are 0 whatever the select code, because every AND gate has D as one input. (With D fixed at 1, as here, the DEMUX acts as a 2-to-4 decoder.)
