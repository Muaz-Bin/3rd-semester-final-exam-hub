## 2.1

**Problem.** A 2-to-4 decoder with enable has inputs E = 1, $A_1 = 1$, $A_0 = 0$. (a) Which output is HIGH? (b) What happens if E changes to 0? (c) Write the expression of the HIGH output.

**Solution.**

1. With E = 1 the decoder works normally. The input $A_1A_0 = 10$ is decimal **2**.
2. So **$D_2 = 1$** and $D_0 = D_1 = D_3 = 0$.
3. Check with the gate expressions:

| Output | Expression | Value for E=1, $A_1$=1, $A_0$=0 |
|---|---|---|
| $D_0$ | $E\overline{A_1}\,\overline{A_0}$ | 1·0·1 = 0 |
| $D_1$ | $E\overline{A_1}A_0$ | 1·0·0 = 0 |
| $D_2$ | $EA_1\overline{A_0}$ | 1·1·1 = **1** |
| $D_3$ | $EA_1A_0$ | 1·1·0 = 0 |

4. (b) If E = 0, every AND gate has a 0 input, so **all four outputs become 0**, no matter what $A_1A_0$ is.
5. (c) $D_2 = EA_1\overline{A_0}$, which is minterm $m_2$ (when E = 1).

**Answer:** $D_2$ is HIGH; with E = 0 all outputs are 0.

## 2.2

**Problem.** A 3-to-8 decoder is built from two 2-to-4 decoders ($\overline{A_2}$ → upper enable, $A_2$ → lower enable). For input $A_2A_1A_0 = 110$, which decoder is working and which final output is HIGH?

**Solution.**

1. $A_2 = 1$ → lower decoder enable = 1 (ON); upper decoder enable = $\overline{A_2}$ = 0 (OFF). All upper outputs ($D_0$–$D_3$) are 0.
2. The lower decoder sees $A_1A_0 = 10$ = decimal 2, so its output number 2 is HIGH.
3. The lower decoder's outputs are $D_4, D_5, D_6, D_7$, so its output 2 is **$D_6$**.
4. Check: 110 in binary = 6. ✔

| $A_2$ | Upper E | Lower E | Working decoder | Outputs given |
|---|---|---|---|---|
| 0 | 1 | 0 | upper | $D_0$–$D_3$ |
| 1 | 0 | 1 | lower | $D_4$–$D_7$ |

**Answer:** the lower decoder works and **$D_6 = 1$**; all other outputs are 0.

## 2.3

**Problem.** A NAND-gate 2-to-4 decoder has active-LOW enable $\overline{E}$. Find all outputs for (a) $\overline{E} = 0$, $A_1A_0 = 01$ and (b) $\overline{E} = 1$, $A_1A_0 = 01$.

**Solution.**

(a) $\overline{E} = 0$ → E = 1, the decoder is enabled. Input 01 = decimal 1.

| Output | Expression | Value |
|---|---|---|
| $\overline{D_0}$ | $\overline{E\overline{A_1}\,\overline{A_0}}$ | $\overline{1·1·0}$ = 1 |
| $\overline{D_1}$ | $\overline{E\overline{A_1}A_0}$ | $\overline{1·1·1}$ = **0** |
| $\overline{D_2}$ | $\overline{EA_1\overline{A_0}}$ | $\overline{1·0·0}$ = 1 |
| $\overline{D_3}$ | $\overline{EA_1A_0}$ | $\overline{1·0·1}$ = 1 |

Only $\overline{D_1}$ is LOW → minterm 1 is selected.

(b) $\overline{E} = 1$ → E = 0. Every NAND gate has a 0 input, so its output is 1. **All outputs = 1**: the decoder is disabled and no minterm is selected.

**Answer:** (a) 1, 0, 1, 1; (b) 1, 1, 1, 1.

## 2.4

**Problem.** Implement $F_1(A,B,C) = \sum m(0,3,5)$ and $F_2(A,B,C) = \sum m(1,2,3,7)$ with one decoder and OR gates.

**Solution.**

1. Three variables → use a **3-to-8 decoder**. Connect A → MSB ($2^2$), B → $2^1$, C → LSB ($2^0$).
2. No simplification is needed: just use the minterm numbers.
3. $F_1$: a 3-input OR gate fed by decoder outputs **0, 3, 5**.
4. $F_2$: a 4-input OR gate fed by outputs **1, 2, 3, 7**.
5. Output 3 is used by both OR gates; outputs 4 and 6 are not used.

| A | B | C | Active output | $F_1$ | $F_2$ |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 1 | 0 | 1 |
| 0 | 1 | 0 | 2 | 0 | 1 |
| 0 | 1 | 1 | 3 | 1 | 1 |
| 1 | 0 | 0 | 4 | 0 | 0 |
| 1 | 0 | 1 | 5 | 1 | 0 |
| 1 | 1 | 0 | 6 | 0 | 0 |
| 1 | 1 | 1 | 7 | 0 | 1 |

**Answer:** one 3-to-8 decoder + one 3-input OR (0, 3, 5) + one 4-input OR (1, 2, 3, 7). This is the same method as the full adder ($S = \sum m(1,2,4,7)$, $C = \sum m(3,5,6,7)$).

## 2.5

**Problem.** For an 8-to-3 encoder ($A_0 = E_1+E_3+E_5+E_7$, $A_1 = E_2+E_3+E_6+E_7$, $A_2 = E_4+E_5+E_6+E_7$), find the output when (a) only $E_5 = 1$; (b) $E_3 = E_6 = 1$; (c) all inputs are 0.

**Solution.**

| Case | $A_2$ | $A_1$ | $A_0$ | Meaning |
|---|---|---|---|---|
| (a) $E_5$ = 1 | 1 | 0 | 1 | 101 = 5 ✔ correct |
| (b) $E_3$ = $E_6$ = 1 | 1 | 1 | 1 | 111 = 7 ✘ wrong |
| (c) all 0 | 0 | 0 | 0 | 000, same as $E_0$ = 1 ✘ ambiguous |

Working for (b): $A_2 = E_6 = 1$, $A_1 = E_3 + E_6 = 1$, $A_0 = E_3 = 1$ → 111. The OR gates mix the two codes 011 and 110 bit by bit.

**Answer:** (a) 101; (b) 111 — a wrong code, the limitation "only one input may be active"; (c) 000 — cannot be told apart from $E_0 = 1$. A priority encoder with a valid bit V fixes both.

## 2.6

**Problem.** For the 4-to-2 priority encoder, find $A_1$, $A_0$, V for inputs $E_3E_2E_1E_0$ = (a) 0011, (b) 0101, (c) 1010, (d) 0000.

**Solution.** Use $A_1 = E_3 + E_2$, $A_0 = E_3 + E_1\overline{E_2}$, $V = E_3+E_2+E_1+E_0$.

| Input | Highest active | $A_1 = E_3+E_2$ | $A_0 = E_3+E_1\overline{E_2}$ | V |
|---|---|---|---|---|
| 0011 | $E_1$ | 0 | 0 + 1·1 = 1 | 1 |
| 0101 | $E_2$ | 1 | 0 + 0·0 = 0 | 1 |
| 1010 | $E_3$ | 1 | 1 | 1 |
| 0000 | none | 0 | 0 | 0 |

Check: (a) 01 = 1 → $E_1$ ✔; (b) 10 = 2 → $E_2$ ✔ ($E_0$ ignored); (c) 11 = 3 → $E_3$ ✔ ($E_1$ ignored); (d) V = 0 → invalid, so $A_1A_0$ has no meaning.

**Answer:** (a) 01, V=1; (b) 10, V=1; (c) 11, V=1; (d) V = 0 (no valid input).
