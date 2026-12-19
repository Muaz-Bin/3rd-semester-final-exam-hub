## 4.1

**Problem.** A ripple counter is built from 5 J-K flip-flops ($J = K = 1$). The input clock is 64 kHz. Find (a) the MOD number, (b) the largest count, (c) the frequency at the last flip-flop, (d) the state after 75 pulses if it starts at 00000, (e) how many flip-flops would be needed to count 300 items.

**Solution.**

(a) $\text{MOD} = 2^N = 2^5 = 32$.

(b) Largest count $= 2^5 - 1 = 31 = 11111_2$. It counts 0 to 31 (32 states).

(c) Each flip-flop divides by 2, so the last one divides by 32: $f = \dfrac{64\text{ kHz}}{32} = 2$ kHz.

| FF | 1st | 2nd | 3rd | 4th | 5th |
|---|---|---|---|---|---|
| Frequency | 32 kHz | 16 kHz | 8 kHz | 4 kHz | 2 kHz |

(d) Every 32 pulses the counter returns to 00000. $75 = 2 \times 32 + 11$. So after 64 pulses it is at 00000, and 11 more pulses give $11 = 01011_2$. **State = 01011.**

(e) Need $2^N \ge 300$. $2^8 = 256$ is too small, $2^9 = 512 \ge 300$. **9 flip-flops.**

**Check the idea:** if you only see the final state 01011, you cannot know whether 11, 43, 75 … pulses came (Example 7-1 idea), because the counter recycles.

## 4.2

**Problem.** A 4-bit ripple counter uses flip-flops with $t_{pd} = 20$ ns. (a) How long after the clock edge does the MSB change when the count goes from 0111 to 1000? (b) What wrong states appear on the way? (c) What is the maximum clock frequency?

**Solution.**

(a) From 0111 to 1000 all four bits must change, one after the other: A at 20 ns, B at 40 ns, C at 60 ns, D at **$4 \times 20 = 80$ ns**.

(b) Follow the ripple (DCBA):

| Time after edge | Event | DCBA shown |
|---|---|---|
| 0 ns | clock edge | 0111 (7) |
| 20 ns | A falls | 0110 (6) ✗ |
| 40 ns | B falls | 0100 (4) ✗ |
| 60 ns | C falls | 0000 (0) ✗ |
| 80 ns | D rises | 1000 (8) ✓ |

So for 60 ns the counter shows the false states 6, 4 and 0.

(c) The whole ripple must finish inside one period: $T > N t_{pd} = 80$ ns, so $f_{max} = \dfrac{1}{80\text{ ns}} = 12.5$ MHz.

## 4.3

**Problem.** A synchronous MOD-16 counter (Figure 7-5) is at 1011. Write the J, K values of every flip-flop and find the next state. Then do the same for 1111.

**Solution.** Remember $J_A = K_A = 1$, $J_B = K_B = A$, $J_C = K_C = AB$, $J_D = K_D = ABC$. $J = K = 1$ means toggle, $J = K = 0$ means hold.

State 1011 (D = 1, C = 0, B = 1, A = 1):

| FF | J = K | Action | New value |
|---|---|---|---|
| A | 1 | toggle | 0 |
| B | A = 1 | toggle | 0 |
| C | AB = 1 | toggle | 1 |
| D | ABC = 0 | hold | 1 |

Next state = **1100** (11 → 12). ✓

State 1111: A = B = C = 1, so all J = K = 1 → all toggle at the same edge → **0000** (15 → 0, the counter recycles).

Because all flip-flops share one clock, these changes all happen together, $t_{pd}$ after the edge (not $4 t_{pd}$ as in a ripple counter).

## 4.4

**Problem.** Design a MOD-10 (decade) counter by clearing a ripple counter. Give the number of flip-flops, the NAND inputs and the counting sequence.

**Solution.**

1. Flip-flops: need $2^n \ge 10$: $2^3 = 8$ is too small, $2^4 = 16$ is enough → **4 flip-flops** (A = LSB … D = MSB), all $J = K = 1$, connected as a ripple counter.
2. The state to clear is $10 = 1010_2$ → D = 1, C = 0, B = 1, A = 0.
3. NAND inputs = the outputs that are 1: **D and B**. NAND output → $\overline{CLR}$ of all four flip-flops.
4. Check that no earlier state has D = B = 1: states 0–9 are 0000 … 1001; the only ones with D = 1 are 1000 and 1001, both with B = 0. ✓

| Pulse | DCBA | NAND(D, B) |
|---|---|---|
| 0–7 | 0000 … 0111 | 1 |
| 8 | 1000 | 1 |
| 9 | 1001 | 1 |
| 10 | 1010 → 0000 | 0 (brief) |

Sequence: 0000 → … → 1001 → (1010 temporary) → 0000. MOD = 10. The output of D has frequency $f/10$.
