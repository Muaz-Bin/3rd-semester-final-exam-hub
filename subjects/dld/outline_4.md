# BLOCK 4 (Part 4, Sequential): Counters

## 4.1 Asynchronous (Ripple) Counter and MOD Number

### In simple words

A **register** is just a row of flip-flops; each flip-flop remembers one bit. A **counter** is a register that steps through a fixed list of numbers, one step for every clock pulse, like a tally counter at a gate that adds 1 every time someone passes.

In a **ripple counter** only the first flip-flop gets the real clock. Its output then acts as the clock for the second flip-flop, the second one clocks the third, and so on. The change passes from one flip-flop to the next like a row of falling dominoes, or a ripple moving across water. That is why it is called a "ripple" counter.

### Definition (exam-ready)

- **Register:** a group of flip-flops used to store a binary word.
- **Counter:** a register that goes through a **predetermined sequence of states** when clock pulses are applied.
- **Asynchronous (ripple) counter:** a counter in which **only the first flip-flop is clocked by the external clock**, and the clock input of every following flip-flop is the **output of the previous flip-flop**. The flip-flops therefore do not change at the same time (no simultaneous clocking).
- **MOD number:** the number of **different states** a counter goes through in one complete cycle before it recycles to its starting state. With $N$ flip-flops: $\text{MOD} = 2^N$.

### How it works

**4-bit ripple counter (Figure 7-1).** Four J-K flip-flops A, B, C, D, all with $J = K = 1$, so each one **toggles** (changes to the opposite state) on the **negative edge** (HIGH → LOW) at its CLK input.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 150" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12">
<rect x="40" y="40" width="52" height="70" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="44" y="59" font-size="11" fill="#101828">J</text>
<text x="44" y="99" font-size="11" fill="#101828">K</text>
<path d="M 40 70 l7 5 l-7 5" fill="none" stroke="#92400e" stroke-width="1.3"/>
<text x="50" y="79" font-size="9" fill="#101828">CLK</text>
<circle cx="36" cy="75" r="4" fill="#fff" stroke="#101828" stroke-width="1.4"/>
<text x="87" y="59" font-size="13" fill="#101828" text-anchor="end" font-weight="bold">A</text>
<text x="87" y="99" font-size="12" fill="#101828" text-anchor="end">A</text>
<line x1="78" y1="87" x2="87" y2="87" stroke="#101828" stroke-width="1"/>
<rect x="125" y="40" width="52" height="70" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="129" y="59" font-size="11" fill="#101828">J</text>
<text x="129" y="99" font-size="11" fill="#101828">K</text>
<path d="M 125 70 l7 5 l-7 5" fill="none" stroke="#92400e" stroke-width="1.3"/>
<text x="135" y="79" font-size="9" fill="#101828">CLK</text>
<circle cx="121" cy="75" r="4" fill="#fff" stroke="#101828" stroke-width="1.4"/>
<text x="172" y="59" font-size="13" fill="#101828" text-anchor="end" font-weight="bold">B</text>
<text x="172" y="99" font-size="12" fill="#101828" text-anchor="end">B</text>
<line x1="163" y1="87" x2="172" y2="87" stroke="#101828" stroke-width="1"/>
<rect x="210" y="40" width="52" height="70" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="214" y="59" font-size="11" fill="#101828">J</text>
<text x="214" y="99" font-size="11" fill="#101828">K</text>
<path d="M 210 70 l7 5 l-7 5" fill="none" stroke="#92400e" stroke-width="1.3"/>
<text x="220" y="79" font-size="9" fill="#101828">CLK</text>
<circle cx="206" cy="75" r="4" fill="#fff" stroke="#101828" stroke-width="1.4"/>
<text x="257" y="59" font-size="13" fill="#101828" text-anchor="end" font-weight="bold">C</text>
<text x="257" y="99" font-size="12" fill="#101828" text-anchor="end">C</text>
<line x1="248" y1="87" x2="257" y2="87" stroke="#101828" stroke-width="1"/>
<rect x="295" y="40" width="52" height="70" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="299" y="59" font-size="11" fill="#101828">J</text>
<text x="299" y="99" font-size="11" fill="#101828">K</text>
<path d="M 295 70 l7 5 l-7 5" fill="none" stroke="#92400e" stroke-width="1.3"/>
<text x="305" y="79" font-size="9" fill="#101828">CLK</text>
<circle cx="291" cy="75" r="4" fill="#fff" stroke="#101828" stroke-width="1.4"/>
<text x="342" y="59" font-size="13" fill="#101828" text-anchor="end" font-weight="bold">D</text>
<text x="342" y="99" font-size="12" fill="#101828" text-anchor="end">D</text>
<line x1="333" y1="87" x2="342" y2="87" stroke="#101828" stroke-width="1"/>
<polyline points="6,75 32,75" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="6" y="70" font-size="10" fill="#101828">CLK</text>
<polyline points="28,26 283,26" stroke="#101828" stroke-width="1.6" fill="none"/>
<polyline points="28,124 283,124" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="10" y="30" font-size="12" fill="#101828" font-weight="bold">1</text>
<text x="10" y="128" font-size="12" fill="#101828" font-weight="bold">1</text>
<polyline points="40,55 28,55 28,26" stroke="#101828" stroke-width="1.6" fill="none"/>
<polyline points="40,95 28,95 28,124" stroke="#101828" stroke-width="1.6" fill="none"/>
<polyline points="92,55 106,55 106,75 117,75" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="99" y="51" font-size="11" fill="#101828" text-anchor="middle" font-weight="bold">A</text>
<polyline points="125,55 113,55 113,26" stroke="#101828" stroke-width="1.6" fill="none"/>
<polyline points="125,95 113,95 113,124" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="113" cy="26" r="2.5" fill="#101828"/>
<circle cx="113" cy="124" r="2.5" fill="#101828"/>
<polyline points="177,55 191,55 191,75 202,75" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="184" y="51" font-size="11" fill="#101828" text-anchor="middle" font-weight="bold">B</text>
<polyline points="210,55 198,55 198,26" stroke="#101828" stroke-width="1.6" fill="none"/>
<polyline points="210,95 198,95 198,124" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="198" cy="26" r="2.5" fill="#101828"/>
<circle cx="198" cy="124" r="2.5" fill="#101828"/>
<polyline points="262,55 276,55 276,75 287,75" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="269" y="51" font-size="11" fill="#101828" text-anchor="middle" font-weight="bold">C</text>
<polyline points="295,55 283,55 283,26" stroke="#101828" stroke-width="1.6" fill="none"/>
<polyline points="295,95 283,95 283,124" stroke="#101828" stroke-width="1.6" fill="none"/>
<polyline points="347,55 369,55" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="371" y="59" font-size="11" fill="#101828" font-weight="bold">D</text>
<text x="66" y="144" font-size="10" fill="#101828" text-anchor="middle">LSB</text>
<text x="321" y="144" font-size="10" fill="#101828" text-anchor="middle">MSB</text>
<text x="190" y="144" font-size="11" fill="#101828" text-anchor="middle">all J = K = 1 (toggle)</text>
</svg>
```

*Figure: 4-bit asynchronous (ripple) counter. The clock goes only to A; A clocks B, B clocks C, C clocks D. (The slide draws the same circuit right-to-left as D C B A.)*

Step by step:

1. A toggles on **every** falling edge of the clock.
2. B toggles every time **A falls** from 1 to 0.
3. C toggles every time **B falls**; D toggles every time **C falls**.
4. Reading DCBA (D = MSB, A = LSB) gives the binary count 0000, 0001, 0010 … 1111.
5. On the 16th pulse all four go back to 0: the counter **recycles** to 0000 and starts again.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 220" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12">
<line x1="61" y1="16" x2="61" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="79" y1="16" x2="79" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="97" y1="16" x2="97" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="115" y1="16" x2="115" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="133" y1="16" x2="133" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="151" y1="16" x2="151" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="169" y1="16" x2="169" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="187" y1="16" x2="187" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="205" y1="16" x2="205" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="223" y1="16" x2="223" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="241" y1="16" x2="241" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="259" y1="16" x2="259" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="277" y1="16" x2="277" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="295" y1="16" x2="295" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="313" y1="16" x2="313" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="331" y1="16" x2="331" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="349" y1="16" x2="349" y2="190" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<text x="61" y="12" font-size="9" fill="#101828" text-anchor="middle">1</text>
<text x="79" y="12" font-size="9" fill="#101828" text-anchor="middle">2</text>
<text x="97" y="12" font-size="9" fill="#101828" text-anchor="middle">3</text>
<text x="115" y="12" font-size="9" fill="#101828" text-anchor="middle">4</text>
<text x="133" y="12" font-size="9" fill="#101828" text-anchor="middle">5</text>
<text x="151" y="12" font-size="9" fill="#101828" text-anchor="middle">6</text>
<text x="169" y="12" font-size="9" fill="#101828" text-anchor="middle">7</text>
<text x="187" y="12" font-size="9" fill="#101828" text-anchor="middle">8</text>
<text x="205" y="12" font-size="9" fill="#101828" text-anchor="middle">9</text>
<text x="223" y="12" font-size="9" fill="#101828" text-anchor="middle">10</text>
<text x="241" y="12" font-size="9" fill="#101828" text-anchor="middle">11</text>
<text x="259" y="12" font-size="9" fill="#101828" text-anchor="middle">12</text>
<text x="277" y="12" font-size="9" fill="#101828" text-anchor="middle">13</text>
<text x="295" y="12" font-size="9" fill="#101828" text-anchor="middle">14</text>
<text x="313" y="12" font-size="9" fill="#101828" text-anchor="middle">15</text>
<text x="331" y="12" font-size="9" fill="#101828" text-anchor="middle">16</text>
<text x="349" y="12" font-size="9" fill="#101828" text-anchor="middle">17</text>
<text x="4" y="36" font-size="12" fill="#101828" font-weight="bold">CLK</text>
<polyline points="52,42 52,42 52,23 61,23 61,42 70,42 70,23 79,23 79,42 88,42 88,23 97,23 97,42 106,42 106,23 115,23 115,42 124,42 124,23 133,23 133,42 142,42 142,23 151,23 151,42 160,42 160,23 169,23 169,42 178,42 178,23 187,23 187,42 196,42 196,23 205,23 205,42 214,42 214,23 223,23 223,42 232,42 232,23 241,23 241,42 250,42 250,23 259,23 259,42 268,42 268,23 277,23 277,42 286,42 286,23 295,23 295,42 304,42 304,23 313,23 313,42 322,42 322,23 331,23 331,42 340,42 340,23 349,23 349,42 358,42" fill="none" stroke="#2563eb" stroke-width="2"/>
<text x="4" y="70" font-size="12" fill="#101828" font-weight="bold">A</text>
<text x="4" y="82" font-size="9" fill="#475569">f/2</text>
<polyline points="52,76 61,76 61,57 79,57 79,76 97,76 97,57 115,57 115,76 133,76 133,57 151,57 151,76 169,76 169,57 187,57 187,76 205,76 205,57 223,57 223,76 241,76 241,57 259,57 259,76 277,76 277,57 295,57 295,76 313,76 313,57 331,57 331,76 349,76 349,57 358,57" fill="none" stroke="#dc2626" stroke-width="2"/>
<text x="4" y="104" font-size="12" fill="#101828" font-weight="bold">B</text>
<text x="4" y="116" font-size="9" fill="#475569">f/4</text>
<polyline points="52,110 61,110 61,110 79,110 79,91 97,91 97,91 115,91 115,110 133,110 133,110 151,110 151,91 169,91 169,91 187,91 187,110 205,110 205,110 223,110 223,91 241,91 241,91 259,91 259,110 277,110 277,110 295,110 295,91 313,91 313,91 331,91 331,110 349,110 349,110 358,110" fill="none" stroke="#dc2626" stroke-width="2"/>
<text x="4" y="138" font-size="12" fill="#101828" font-weight="bold">C</text>
<text x="4" y="150" font-size="9" fill="#475569">f/8</text>
<polyline points="52,144 61,144 61,144 79,144 79,144 97,144 97,144 115,144 115,125 133,125 133,125 151,125 151,125 169,125 169,125 187,125 187,144 205,144 205,144 223,144 223,144 241,144 241,144 259,144 259,125 277,125 277,125 295,125 295,125 313,125 313,125 331,125 331,144 349,144 349,144 358,144" fill="none" stroke="#dc2626" stroke-width="2"/>
<text x="4" y="172" font-size="12" fill="#101828" font-weight="bold">D</text>
<text x="4" y="184" font-size="9" fill="#475569">f/16</text>
<polyline points="52,178 61,178 61,178 79,178 79,178 97,178 97,178 115,178 115,178 133,178 133,178 151,178 151,178 169,178 169,178 187,178 187,159 205,159 205,159 223,159 223,159 241,159 241,159 259,159 259,159 277,159 277,159 295,159 295,159 313,159 313,159 331,159 331,178 349,178 349,178 358,178" fill="none" stroke="#dc2626" stroke-width="2"/>
<text x="4" y="200" font-size="10" fill="#101828" font-weight="bold">Count</text>
<text x="56.5" y="200" font-size="9" fill="#101828" text-anchor="middle">0</text>
<text x="70" y="200" font-size="9" fill="#101828" text-anchor="middle">1</text>
<text x="88" y="200" font-size="9" fill="#101828" text-anchor="middle">2</text>
<text x="106" y="200" font-size="9" fill="#101828" text-anchor="middle">3</text>
<text x="124" y="200" font-size="9" fill="#101828" text-anchor="middle">4</text>
<text x="142" y="200" font-size="9" fill="#101828" text-anchor="middle">5</text>
<text x="160" y="200" font-size="9" fill="#101828" text-anchor="middle">6</text>
<text x="178" y="200" font-size="9" fill="#101828" text-anchor="middle">7</text>
<text x="196" y="200" font-size="9" fill="#101828" text-anchor="middle">8</text>
<text x="214" y="200" font-size="9" fill="#101828" text-anchor="middle">9</text>
<text x="232" y="200" font-size="9" fill="#101828" text-anchor="middle">10</text>
<text x="250" y="200" font-size="9" fill="#101828" text-anchor="middle">11</text>
<text x="268" y="200" font-size="9" fill="#101828" text-anchor="middle">12</text>
<text x="286" y="200" font-size="9" fill="#101828" text-anchor="middle">13</text>
<text x="304" y="200" font-size="9" fill="#101828" text-anchor="middle">14</text>
<text x="322" y="200" font-size="9" fill="#101828" text-anchor="middle">15</text>
<text x="340" y="200" font-size="9" fill="#101828" text-anchor="middle">0</text>
<text x="353.5" y="200" font-size="9" fill="#101828" text-anchor="middle">1</text>
<text x="333" y="214" font-size="10" fill="#7c2d12" text-anchor="end">↑ 16th pulse: recycle to 0000</text>
</svg>
```

*Figure: Waveforms of the 4-bit ripple counter. A changes on each falling clock edge, B on each falling edge of A, and so on.*

**Frequency division.** Look at the waveforms: A has half the clock frequency, B a quarter, C an eighth, D a sixteenth. So each flip-flop divides the frequency by 2, and the last flip-flop gives $f_{out} = \dfrac{f_{clock}}{\text{MOD number}}$.

| Output | A | B | C | D |
|---|---|---|---|---|
| Frequency | $f/2$ | $f/4$ | $f/8$ | $f/16$ |

**3-bit MOD-8 counter (Figure 5-47) and its state-transition diagram.** With three flip-flops ($Q_0, Q_1, Q_2$) the count goes 000 → 001 → … → 111 → 000. That is $2^3 = 8$ states, so it is a **MOD-8 counter**. $Q_0$ gives $f/2$, $Q_1$ gives $f/4$ and $Q_2$ gives $f/8$. A **state-transition diagram** shows each state as a circle; each arrow is one clock pulse.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 280" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12">
<defs><marker id="s41o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<path d="M 211.2 48.8 Q 230.7 41.7 238.5 60.1" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#s41o)"/>
<path d="M 269.5 90.5 Q 288.3 99.3 280.8 117.8" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#s41o)"/>
<path d="M 281.2 161.2 Q 288.3 180.7 269.9 188.5" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#s41o)"/>
<path d="M 239.5 219.5 Q 230.7 238.3 212.2 230.8" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#s41o)"/>
<path d="M 168.8 231.2 Q 149.3 238.3 141.5 219.9" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#s41o)"/>
<path d="M 110.5 189.5 Q 91.7 180.7 99.2 162.2" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#s41o)"/>
<path d="M 98.8 118.8 Q 91.7 99.3 110.1 91.5" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#s41o)"/>
<path d="M 140.5 60.5 Q 149.3 41.7 167.8 49.2" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#s41o)"/>
<circle cx="190" cy="40" r="21" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="190" y="44" font-size="12" fill="#101828" text-anchor="middle" font-weight="bold">000</text>
<circle cx="260.7" cy="69.3" r="21" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="260.7" y="73.3" font-size="12" fill="#101828" text-anchor="middle" font-weight="bold">001</text>
<circle cx="290" cy="140" r="21" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="290" y="144" font-size="12" fill="#101828" text-anchor="middle" font-weight="bold">010</text>
<circle cx="260.7" cy="210.7" r="21" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="260.7" y="214.7" font-size="12" fill="#101828" text-anchor="middle" font-weight="bold">011</text>
<circle cx="190" cy="240" r="21" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="190" y="244" font-size="12" fill="#101828" text-anchor="middle" font-weight="bold">100</text>
<circle cx="119.3" cy="210.7" r="21" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="119.3" y="214.7" font-size="12" fill="#101828" text-anchor="middle" font-weight="bold">101</text>
<circle cx="90" cy="140" r="21" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="90" y="144" font-size="12" fill="#101828" text-anchor="middle" font-weight="bold">110</text>
<circle cx="119.3" cy="69.3" r="21" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="119.3" y="73.3" font-size="12" fill="#101828" text-anchor="middle" font-weight="bold">111</text>
<text x="190" y="136" font-size="14" fill="#101828" text-anchor="middle" font-weight="bold">MOD-8</text>
<text x="190" y="154" font-size="10" fill="#101828" text-anchor="middle">1 arrow = 1 clock pulse</text>
</svg>
```

*Figure: State-transition diagram of a MOD-8 counter. After 8 pulses you are back where you started.*

**MOD number facts.**

| Flip-flops $N$ | MOD $= 2^N$ | Counts from | to $2^N - 1$ |
|---|---|---|---|
| 3 | 8 | 000 | 111 (7) |
| 4 | 16 | 0000 | 1111 (15) |
| 6 | 64 | 000000 | 111111 (63) |
| 10 | 1024 | 0 | 1023 |

**Example 7-1.** A 4-bit counter starts at 0000 and later reads 0011. How many pulses came? It may be 3, but the counter may have recycled. So it could be 3, 19 (16 + 3), 35 (32 + 3), 51 … pulses. In general $3 + 16k$.

**Example 7-2.** To count up to 1000 items we need $2^N \ge 1000$. $2^9 = 512$ is too small; $2^{10} = 1024$ is enough. So **10 flip-flops** (it can count up to $1111111111_2 = 1023$).

**Example 5-14.** A MOD-8 counter is in state 101. After 13 pulses: 8 pulses bring it back to 101, 5 more give 101 → 110 → 111 → 000 → 001 → **010**. (Short cut: $(5 + 13) \bmod 8 = 2 = 010$.)

**Example 5-15.** Six flip-flops: MOD $= 2^6 = 64$; with a 1 MHz clock, last FF $= 1\text{ MHz}/64 = 15.625$ kHz; counts 0 to 63; after 129 pulses from 000000: $129 \bmod 64 = 1$, so **000001**.

**Uses of ripple counters (from the slide):** frequency dividers (divide-by-N counters), low-power and low-noise circuits, asynchronous decade counters, ring counters and Johnson counters.

### Remember

- Only the **first** flip-flop gets the external clock; the rest are clocked by the previous output.
- $J = K = 1$ → toggle; negative-edge clock → change on the HIGH → LOW edge.
- $\text{MOD} = 2^N$, counts $0$ to $2^N - 1$, last FF frequency $= f/\text{MOD}$.
- State after $p$ pulses $= (\text{start} + p) \bmod \text{MOD}$.
- For "how many flip-flops?" choose the smallest $N$ with $2^N \ge$ the number needed.

## 4.2 Propagation Delay in Ripple Counters

### In simple words

No flip-flop reacts instantly. After its clock edge it needs a tiny time, the **propagation delay** $t_{pd}$, before its output changes. In a ripple counter, flip-flop B must wait for A's output to change, C must wait for B, and so on. The delays **add up**, like a queue where every person waits for the one in front. If the clock is too fast, the counter has not finished one count before the next pulse comes.

### Definition (exam-ready)

**Propagation delay ($t_{pd}$)** is the time between the active clock edge and the change of a flip-flop's output. In a ripple counter each flip-flop is triggered by the output of the previous one, so the delays **accumulate**: the 2nd flip-flop changes $t_{pd}$ after the 1st, and the **$N$th flip-flop cannot change until $N \times t_{pd}$ after the clock edge**.

### How it works

Figure 7-4: a 3-bit ripple counter, clock period $T = 1000$ ns, each flip-flop $t_{pd} = 50$ ns.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 228" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12">
<rect x="87" y="20" width="9" height="184" fill="#fde68a" opacity="0.6"/>
<rect x="161" y="20" width="18" height="184" fill="#fde68a" opacity="0.6"/>
<rect x="235" y="20" width="9" height="184" fill="#fde68a" opacity="0.6"/>
<rect x="309" y="20" width="27" height="184" fill="#fde68a" opacity="0.6"/>
<line x1="87" y1="16" x2="87" y2="206" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="161" y1="16" x2="161" y2="206" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="235" y1="16" x2="235" y2="206" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="309" y1="16" x2="309" y2="206" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<text x="87" y="12" font-size="10" fill="#101828" text-anchor="middle">#1</text>
<text x="161" y="12" font-size="10" fill="#101828" text-anchor="middle">#2</text>
<text x="235" y="12" font-size="10" fill="#101828" text-anchor="middle">#3</text>
<text x="309" y="12" font-size="10" fill="#101828" text-anchor="middle">#4</text>
<text x="4" y="40" font-size="12" fill="#101828" font-weight="bold">CLK</text>
<polyline points="50,46 50,46 50,27 87,27 87,46 124,46 124,27 161,27 161,46 198,46 198,27 235,27 235,46 272,46 272,27 309,27 309,46 360,46" fill="none" stroke="#2563eb" stroke-width="2"/>
<text x="4" y="86" font-size="12" fill="#101828" font-weight="bold">A</text>
<polyline points="50,92 96,92 96,73 170,73 170,92 244,92 244,73 318,73 318,92 360,92" fill="none" stroke="#dc2626" stroke-width="2"/>
<text x="4" y="132" font-size="12" fill="#101828" font-weight="bold">B</text>
<polyline points="50,138 105,138 105,138 179,138 179,119 253,119 253,119 327,119 327,138 360,138" fill="none" stroke="#dc2626" stroke-width="2"/>
<text x="4" y="178" font-size="12" fill="#101828" font-weight="bold">C</text>
<polyline points="50,184 114,184 114,184 188,184 188,184 262,184 262,184 336,184 336,165 360,165" fill="none" stroke="#dc2626" stroke-width="2"/>
<text x="99" y="108" font-size="10" fill="#7c2d12">50 ns</text>
<text x="182" y="154" font-size="10" fill="#7c2d12">100 ns</text>
<text x="339" y="200" font-size="10" fill="#7c2d12">150 ns</text>
<polyline points="87,58 161,58" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="124" y="55" font-size="10" fill="#101828" text-anchor="middle">T = 1000 ns</text>
<text x="190" y="220" font-size="10" fill="#475569" text-anchor="middle">(delays drawn bigger than real, so you can see them)</text>
</svg>
```

*Figure: Effect of propagation delay in a 3-bit ripple counter (T = 1000 ns, $t_{pd}$ = 50 ns).*

1. **Pulse #1:** A changes 0 → 1 after **50 ns**.
2. **Pulse #2:** A falls after 50 ns; that falling edge clocks B, so B rises after another 50 ns, i.e. **100 ns** after the clock edge.
3. **Pulse #4:** A falls (50 ns), then B falls (100 ns), then C rises at **150 ns**.

So the worst-case total delay of an $N$-bit ripple counter is $N \times t_{pd}$:

| Flip-flop | Changes after the clock edge |
|---|---|
| A (1st) | $1 \times 50 = 50$ ns |
| B (2nd) | $2 \times 50 = 100$ ns |
| C (3rd) | $3 \times 50 = 150$ ns |

**Why it is a problem.**

- **False (temporary) states:** while the change ripples through, the counter shows wrong numbers for a short time. Example: going from 011 to 100, it passes 011 → 010 → 000 → 100. A circuit that reads the count during this time (for example a decoder) can give a wrong output (a "glitch").
- **Speed limit:** all flip-flops must settle before the next clock edge. Simple rule: clock period $T > N \times t_{pd}$, so $f_{max} < \dfrac{1}{N \times t_{pd}}$. In Figure 7-4, $150 \text{ ns} \ll 1000 \text{ ns}$, so it works fine. But a 3-bit counter with $t_{pd} = 50$ ns could not work if the period were 100 ns, because C would change only at 150 ns, after the next pulse had already come.
- The more flip-flops, the bigger the total delay, so ripple counters are **slow** for large $N$. The cure is the **synchronous counter** (topic 4.3).

### Remember

- Delay of the $N$th flip-flop $= N \times t_{pd}$.
- Fig 7-4: 50 ns, 100 ns, 150 ns.
- Rule: $T_{clock} > N \times t_{pd}$ (or $f_{max} < 1/(N t_{pd})$).
- Ripple counters are the simplest (fewest parts) but slow and give short wrong states.

## 4.3 Synchronous Counter

### In simple words

In a synchronous counter **every flip-flop gets the same clock at the same time**, like soldiers who all step when the drummer hits the drum. A flip-flop toggles only when it is told to by its J and K inputs. The J/K inputs are made by AND gates from the lower bits, so all the flip-flops that should change, change **together**, without waiting for each other.

### Definition (exam-ready)

A **synchronous counter** is a counter in which the **clock signal is applied simultaneously to every flip-flop**, so all flip-flops change state at the same time, in step with the input clock.

### How it works

**Synchronous MOD-16 counter (Figure 7-5).** Four J-K flip-flops, all on the same negative-edge clock. In each flip-flop J and K are tied together, so it toggles when $J = K = 1$ and holds when $J = K = 0$.

Rule: **a bit toggles only when all the lower bits are 1** (just like binary counting: 0111 + 1 = 1000).

| Flip-flop | J = K connected to | It toggles when |
|---|---|---|
| A (LSB) | 1 | every pulse |
| B | A | A = 1 |
| C | AB (AND gate) | A = B = 1 |
| D (MSB) | ABC (AND gate) | A = B = C = 1 |

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 250" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12">
<rect x="45" y="120" width="52" height="70" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="49" y="139" font-size="11" fill="#101828">J</text>
<text x="49" y="179" font-size="11" fill="#101828">K</text>
<path d="M 45 150 l7 5 l-7 5" fill="none" stroke="#92400e" stroke-width="1.3"/>
<text x="55" y="159" font-size="9" fill="#101828">CLK</text>
<circle cx="41" cy="155" r="4" fill="#fff" stroke="#101828" stroke-width="1.4"/>
<text x="92" y="139" font-size="13" fill="#101828" text-anchor="end" font-weight="bold">A</text>
<text x="92" y="179" font-size="12" fill="#101828" text-anchor="end">A</text>
<line x1="83" y1="167" x2="92" y2="167" stroke="#101828" stroke-width="1"/>
<polyline points="45,135 33,135 33,175 45,175" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="33" cy="135" r="2.5" fill="#101828"/>
<polyline points="23,222 23,155 37,155" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="23" cy="222" r="2.5" fill="#101828"/>
<rect x="130" y="120" width="52" height="70" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="134" y="139" font-size="11" fill="#101828">J</text>
<text x="134" y="179" font-size="11" fill="#101828">K</text>
<path d="M 130 150 l7 5 l-7 5" fill="none" stroke="#92400e" stroke-width="1.3"/>
<text x="140" y="159" font-size="9" fill="#101828">CLK</text>
<circle cx="126" cy="155" r="4" fill="#fff" stroke="#101828" stroke-width="1.4"/>
<text x="177" y="139" font-size="13" fill="#101828" text-anchor="end" font-weight="bold">B</text>
<text x="177" y="179" font-size="12" fill="#101828" text-anchor="end">B</text>
<line x1="168" y1="167" x2="177" y2="167" stroke="#101828" stroke-width="1"/>
<polyline points="130,135 118,135 118,175 130,175" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="118" cy="135" r="2.5" fill="#101828"/>
<polyline points="108,222 108,155 122,155" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="108" cy="222" r="2.5" fill="#101828"/>
<rect x="215" y="120" width="52" height="70" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="219" y="139" font-size="11" fill="#101828">J</text>
<text x="219" y="179" font-size="11" fill="#101828">K</text>
<path d="M 215 150 l7 5 l-7 5" fill="none" stroke="#92400e" stroke-width="1.3"/>
<text x="225" y="159" font-size="9" fill="#101828">CLK</text>
<circle cx="211" cy="155" r="4" fill="#fff" stroke="#101828" stroke-width="1.4"/>
<text x="262" y="139" font-size="13" fill="#101828" text-anchor="end" font-weight="bold">C</text>
<text x="262" y="179" font-size="12" fill="#101828" text-anchor="end">C</text>
<line x1="253" y1="167" x2="262" y2="167" stroke="#101828" stroke-width="1"/>
<polyline points="215,135 203,135 203,175 215,175" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="203" cy="135" r="2.5" fill="#101828"/>
<polyline points="193,222 193,155 207,155" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="193" cy="222" r="2.5" fill="#101828"/>
<rect x="300" y="120" width="52" height="70" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="304" y="139" font-size="11" fill="#101828">J</text>
<text x="304" y="179" font-size="11" fill="#101828">K</text>
<path d="M 300 150 l7 5 l-7 5" fill="none" stroke="#92400e" stroke-width="1.3"/>
<text x="310" y="159" font-size="9" fill="#101828">CLK</text>
<circle cx="296" cy="155" r="4" fill="#fff" stroke="#101828" stroke-width="1.4"/>
<text x="347" y="139" font-size="13" fill="#101828" text-anchor="end" font-weight="bold">D</text>
<text x="347" y="179" font-size="12" fill="#101828" text-anchor="end">D</text>
<line x1="338" y1="167" x2="347" y2="167" stroke="#101828" stroke-width="1"/>
<polyline points="300,135 288,135 288,175 300,175" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="288" cy="135" r="2.5" fill="#101828"/>
<polyline points="278,222 278,155 292,155" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="278" cy="222" r="2.5" fill="#101828"/>
<polyline points="6,222 278,222" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="4" y="235" font-size="10" fill="#101828">CLK</text>
<polyline points="33,135 33,116" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="33" y="113" font-size="12" fill="#101828" text-anchor="middle" font-weight="bold">1</text>
<polyline points="97,135 118,135" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="107" cy="135" r="2.5" fill="#101828"/>
<polyline points="107,135 107,30 229,30" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="103" y="34" font-size="11" fill="#101828" text-anchor="end" font-weight="bold">A</text>
<path d="M 150 80 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<circle cx="140" cy="30" r="2.5" fill="#101828"/>
<polyline points="140,30 140,88 150,88" stroke="#101828" stroke-width="1.6" fill="none"/>
<polyline points="182,135 189,135 189,45 144,45 144,102 150,102" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="189" cy="45" r="2.5" fill="#101828"/>
<polyline points="189,45 225,45 225,95 235,95" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="193" y="58" font-size="11" fill="#101828" font-weight="bold">B</text>
<polyline points="183,95 203,95 203,135" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="186" y="90" font-size="10" fill="#101828">AB</text>
<path d="M 235 80 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<polyline points="229,30 229,86 235,86" stroke="#101828" stroke-width="1.6" fill="none"/>
<polyline points="267,135 274,135 274,118 230,118 230,104 235,104" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="278" y="128" font-size="11" fill="#101828" font-weight="bold">C</text>
<polyline points="268,95 288,95 288,135" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="270" y="90" font-size="10" fill="#101828">ABC</text>
<polyline points="352,135 372,135" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="360" y="129" font-size="11" fill="#101828" font-weight="bold">D</text>
<text x="200" y="242" font-size="10" fill="#475569" text-anchor="middle">one clock goes to ALL flip-flops at the same time</text>
</svg>
```

*Figure: Synchronous MOD-16 counter. Two AND gates make AB and ABC. Wires crossing without a dot are not joined.*

**Count table (DCBA).**

| Count | D | C | B | A |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 1 |
| 2 | 0 | 0 | 1 | 0 |
| 3 | 0 | 0 | 1 | 1 |
| 4 | 0 | 1 | 0 | 0 |
| 5 | 0 | 1 | 0 | 1 |
| 6 | 0 | 1 | 1 | 0 |
| 7 | 0 | 1 | 1 | 1 |
| 8 | 1 | 0 | 0 | 0 |
| 9 | 1 | 0 | 0 | 1 |
| 10 | 1 | 0 | 1 | 0 |
| 11 | 1 | 0 | 1 | 1 |
| 12 | 1 | 1 | 0 | 0 |
| 13 | 1 | 1 | 0 | 1 |
| 14 | 1 | 1 | 1 | 0 |
| 15 | 1 | 1 | 1 | 1 |
| 0 | 0 | 0 | 0 | 0 |

Example: at count 7 (0111), A = B = C = 1, so J = K = 1 for all four flip-flops; on the next edge all four toggle **at once** → 1000. No ripple, no false states.

**Synchronous vs asynchronous (from the slide).**

| Synchronous counter | Asynchronous (ripple) counter |
|---|---|
| Every flip-flop is triggered by the same clock at the same time. | Only the first flip-flop gets the external clock; it drives the clock of the next flip-flop. |
| All flip-flops change state together, in sync with the clock. | The flip-flops are not driven by the same clock signal. |
| Can work at much higher clock frequencies. | Slower than synchronous counters. |
| Design needs more logic (AND gates) as the number of states grows. | Logic circuit is very simple even for many states. |
| No accumulated propagation delay. | Delay adds up from one flip-flop to the next. |

**Applications.**

- *Synchronous:* alarm clock, AC timer, camera self-timer, flashing indicator lights in cars, car-parking control, counting the time a scheduler gives to a process.
- *Asynchronous:* frequency dividers (divide-by-N), low-power and low-noise circuits, asynchronous decade counter, ring and Johnson counters.

### Remember

- One common clock → all flip-flops change together → fast, no ripple delay.
- $J_A = K_A = 1$, $J_B = K_B = A$, $J_C = K_C = AB$, $J_D = K_D = ABC$.
- A bit toggles only when all lower bits are 1.
- Price: extra AND gates; ripple counter is simpler but slower.

## 4.4 MOD-6 Counter

### In simple words

A 3-bit ripple counter naturally counts 0 to 7 (MOD-8). If we want it to count only 0 to 5 (MOD-6), we watch for the number **6 (110)**. The moment it appears, a NAND gate pushes the "reset button" (CLR) of all flip-flops, so the counter jumps back to 000 at once. It is like a 6-step board game where reaching square 6 sends you straight back to start.

### Definition (exam-ready)

A **MOD-6 counter** goes through **6 states (000 to 101)** and then recycles to 000. It is made by **clearing a MOD-8 ripple counter when the count reaches 110**: a NAND gate detects B = C = 1 and its LOW output drives the active-LOW $\overline{CLR}$ inputs of all flip-flops.

### How it works

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 215" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12">
<rect x="50" y="40" width="52" height="70" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="54" y="59" font-size="11" fill="#101828">J</text>
<text x="54" y="99" font-size="11" fill="#101828">K</text>
<path d="M 50 70 l7 5 l-7 5" fill="none" stroke="#92400e" stroke-width="1.3"/>
<text x="60" y="79" font-size="9" fill="#101828">CLK</text>
<circle cx="46" cy="75" r="4" fill="#fff" stroke="#101828" stroke-width="1.4"/>
<text x="97" y="59" font-size="13" fill="#101828" text-anchor="end" font-weight="bold">A</text>
<text x="97" y="99" font-size="12" fill="#101828" text-anchor="end">A</text>
<line x1="88" y1="87" x2="97" y2="87" stroke="#101828" stroke-width="1"/>
<text x="76" y="105" font-size="9" fill="#101828" text-anchor="middle">CLR</text>
<line x1="67" y1="95" x2="85" y2="95" stroke="#101828" stroke-width="1"/>
<circle cx="76" cy="113.5" r="3.5" fill="#fff" stroke="#101828" stroke-width="1.4"/>
<polyline points="50,55 36,55" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="33" y="59" font-size="11" fill="#101828" text-anchor="end" font-weight="bold">1</text>
<polyline points="50,95 36,95" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="33" y="99" font-size="11" fill="#101828" text-anchor="end" font-weight="bold">1</text>
<polyline points="102,55 120,55 120,75 147,75" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="111" y="51" font-size="11" fill="#101828" text-anchor="middle" font-weight="bold">A</text>
<polyline points="76,117 76,132" stroke="#101828" stroke-width="1.6" fill="none"/>
<rect x="155" y="40" width="52" height="70" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="159" y="59" font-size="11" fill="#101828">J</text>
<text x="159" y="99" font-size="11" fill="#101828">K</text>
<path d="M 155 70 l7 5 l-7 5" fill="none" stroke="#92400e" stroke-width="1.3"/>
<text x="165" y="79" font-size="9" fill="#101828">CLK</text>
<circle cx="151" cy="75" r="4" fill="#fff" stroke="#101828" stroke-width="1.4"/>
<text x="202" y="59" font-size="13" fill="#101828" text-anchor="end" font-weight="bold">B</text>
<text x="202" y="99" font-size="12" fill="#101828" text-anchor="end">B</text>
<line x1="193" y1="87" x2="202" y2="87" stroke="#101828" stroke-width="1"/>
<text x="181" y="105" font-size="9" fill="#101828" text-anchor="middle">CLR</text>
<line x1="172" y1="95" x2="190" y2="95" stroke="#101828" stroke-width="1"/>
<circle cx="181" cy="113.5" r="3.5" fill="#fff" stroke="#101828" stroke-width="1.4"/>
<polyline points="155,55 141,55" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="138" y="59" font-size="11" fill="#101828" text-anchor="end" font-weight="bold">1</text>
<polyline points="155,95 141,95" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="138" y="99" font-size="11" fill="#101828" text-anchor="end" font-weight="bold">1</text>
<polyline points="207,55 225,55 225,75 252,75" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="216" y="51" font-size="11" fill="#101828" text-anchor="middle" font-weight="bold">B</text>
<polyline points="181,117 181,132" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="181" cy="132" r="2.5" fill="#101828"/>
<rect x="260" y="40" width="52" height="70" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/>
<text x="264" y="59" font-size="11" fill="#101828">J</text>
<text x="264" y="99" font-size="11" fill="#101828">K</text>
<path d="M 260 70 l7 5 l-7 5" fill="none" stroke="#92400e" stroke-width="1.3"/>
<text x="270" y="79" font-size="9" fill="#101828">CLK</text>
<circle cx="256" cy="75" r="4" fill="#fff" stroke="#101828" stroke-width="1.4"/>
<text x="307" y="59" font-size="13" fill="#101828" text-anchor="end" font-weight="bold">C</text>
<text x="307" y="99" font-size="12" fill="#101828" text-anchor="end">C</text>
<line x1="298" y1="87" x2="307" y2="87" stroke="#101828" stroke-width="1"/>
<text x="286" y="105" font-size="9" fill="#101828" text-anchor="middle">CLR</text>
<line x1="277" y1="95" x2="295" y2="95" stroke="#101828" stroke-width="1"/>
<circle cx="286" cy="113.5" r="3.5" fill="#fff" stroke="#101828" stroke-width="1.4"/>
<polyline points="260,55 246,55" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="243" y="59" font-size="11" fill="#101828" text-anchor="end" font-weight="bold">1</text>
<polyline points="260,95 246,95" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="243" y="99" font-size="11" fill="#101828" text-anchor="end" font-weight="bold">1</text>
<polyline points="312,55 340,55" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="342" y="59" font-size="11" fill="#101828" font-weight="bold">C</text>
<polyline points="286,117 286,132" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="286" cy="132" r="2.5" fill="#101828"/>
<polyline points="6,75 42,75" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="6" y="70" font-size="10" fill="#101828">CLK</text>
<polyline points="76,132 286,132" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M 150 150 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<circle cx="186.5" cy="165" r="3.5" fill="#fff" stroke="#1e3a8a" stroke-width="1.6"/>
<polyline points="128,158 150,158" stroke="#101828" stroke-width="1.6" fill="none"/>
<polyline points="128,172 150,172" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="128" cy="158" r="2.5" fill="#101828"/>
<circle cx="128" cy="172" r="2.5" fill="#101828"/>
<text x="123" y="162" font-size="11" fill="#101828" text-anchor="end" font-weight="bold">B</text>
<text x="123" y="176" font-size="11" fill="#101828" text-anchor="end" font-weight="bold">C</text>
<polyline points="190,165 220,165 220,132" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="220" cy="132" r="2.5" fill="#101828"/>
<text x="224" y="162" font-size="10" fill="#101828">NAND = CLR</text>
<text x="190" y="205" font-size="10" fill="#475569" text-anchor="middle">when CBA = 110 → NAND = 0 → all flip-flops cleared to 000</text>
</svg>
```

*Figure: MOD-6 counter: a MOD-8 ripple counter (J = K = 1) whose CLR inputs are driven by NAND(B, C).*

1. Count normally: 000, 001, 010, 011, 100, 101.
2. On the 6th pulse the counter goes to **110**. Now B = 1 and C = 1, so the NAND output goes **LOW**.
3. LOW on $\overline{CLR}$ clears all flip-flops → **000** within a few nanoseconds.
4. With 000, B = C = 0, so the NAND output goes HIGH again and counting continues.

Why only B and C? Among 000–101, state 110 is the **first** one with B = C = 1, so A is not needed. (111 is never reached.)

| Pulse | CBA | NAND output |
|---|---|---|
| 0 | 000 | 1 |
| 1 | 001 | 1 |
| 2 | 010 | 1 |
| 3 | 011 | 1 |
| 4 | 100 | 1 |
| 5 | 101 | 1 |
| 6 | 110 → 000 | 0 for a moment, then 1 |

The state 110 is a **temporary state** (it lasts only a few ns), so it is not counted. Counting sequence: 000 → 001 → 010 → 011 → 100 → 101 → (110) → 000.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 212" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12">
<line x1="64" y1="16" x2="64" y2="188" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="88" y1="16" x2="88" y2="188" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="112" y1="16" x2="112" y2="188" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="136" y1="16" x2="136" y2="188" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="160" y1="16" x2="160" y2="188" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="184" y1="16" x2="184" y2="188" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="208" y1="16" x2="208" y2="188" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="232" y1="16" x2="232" y2="188" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="256" y1="16" x2="256" y2="188" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="280" y1="16" x2="280" y2="188" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="304" y1="16" x2="304" y2="188" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="328" y1="16" x2="328" y2="188" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3"/>
<text x="64" y="12" font-size="9" fill="#101828" text-anchor="middle">1</text>
<text x="88" y="12" font-size="9" fill="#101828" text-anchor="middle">2</text>
<text x="112" y="12" font-size="9" fill="#101828" text-anchor="middle">3</text>
<text x="136" y="12" font-size="9" fill="#101828" text-anchor="middle">4</text>
<text x="160" y="12" font-size="9" fill="#101828" text-anchor="middle">5</text>
<text x="184" y="12" font-size="9" fill="#101828" text-anchor="middle">6</text>
<text x="208" y="12" font-size="9" fill="#101828" text-anchor="middle">7</text>
<text x="232" y="12" font-size="9" fill="#101828" text-anchor="middle">8</text>
<text x="256" y="12" font-size="9" fill="#101828" text-anchor="middle">9</text>
<text x="280" y="12" font-size="9" fill="#101828" text-anchor="middle">10</text>
<text x="304" y="12" font-size="9" fill="#101828" text-anchor="middle">11</text>
<text x="328" y="12" font-size="9" fill="#101828" text-anchor="middle">12</text>
<text x="4" y="36" font-size="12" fill="#101828" font-weight="bold">CLK</text>
<polyline points="52,42 52,42 52,23 64,23 64,42 76,42 76,23 88,23 88,42 100,42 100,23 112,23 112,42 124,42 124,23 136,23 136,42 148,42 148,23 160,23 160,42 172,42 172,23 184,23 184,42 196,42 196,23 208,23 208,42 220,42 220,23 232,23 232,42 244,42 244,23 256,23 256,42 268,42 268,23 280,23 280,42 292,42 292,23 304,23 304,42 316,42 316,23 328,23 328,42 348,42" fill="none" stroke="#2563eb" stroke-width="2"/>
<text x="4" y="70" font-size="12" fill="#101828" font-weight="bold">A</text>
<polyline points="52,76 64,76 64,57 88,57 88,76 112,76 112,57 136,57 136,76 160,76 160,57 184,57 184,76 187,76 187,76 208,76 208,57 232,57 232,76 256,76 256,57 280,57 280,76 304,76 304,57 328,57 328,76 331,76 331,76 348,76" fill="none" stroke="#dc2626" stroke-width="2"/>
<text x="4" y="104" font-size="12" fill="#101828" font-weight="bold">B</text>
<polyline points="52,110 64,110 64,110 88,110 88,91 112,91 112,91 136,91 136,110 160,110 160,110 184,110 184,91 187,91 187,110 208,110 208,110 232,110 232,91 256,91 256,91 280,91 280,110 304,110 304,110 328,110 328,91 331,91 331,110 348,110" fill="none" stroke="#dc2626" stroke-width="2"/>
<text x="4" y="138" font-size="12" fill="#101828" font-weight="bold">C</text>
<polyline points="52,144 64,144 64,144 88,144 88,144 112,144 112,144 136,144 136,125 160,125 160,125 184,125 184,125 187,125 187,144 208,144 208,144 232,144 232,144 256,144 256,144 280,144 280,125 304,125 304,125 328,125 328,125 331,125 331,144 348,144" fill="none" stroke="#dc2626" stroke-width="2"/>
<text x="4" y="172" font-size="12" fill="#101828" font-weight="bold">NAND</text>
<polyline points="52,159 184,159 184,178 187,178 187,159 328,159 328,178 331,178 331,159 348,159" fill="none" stroke="#16a34a" stroke-width="2"/>
<text x="4" y="192" font-size="10" fill="#101828" font-weight="bold">Count</text>
<text x="58" y="192" font-size="9" fill="#101828" text-anchor="middle">0</text>
<text x="76" y="192" font-size="9" fill="#101828" text-anchor="middle">1</text>
<text x="100" y="192" font-size="9" fill="#101828" text-anchor="middle">2</text>
<text x="124" y="192" font-size="9" fill="#101828" text-anchor="middle">3</text>
<text x="148" y="192" font-size="9" fill="#101828" text-anchor="middle">4</text>
<text x="172" y="192" font-size="9" fill="#101828" text-anchor="middle">5</text>
<text x="196" y="192" font-size="9" fill="#101828" text-anchor="middle">0</text>
<text x="220" y="192" font-size="9" fill="#101828" text-anchor="middle">1</text>
<text x="244" y="192" font-size="9" fill="#101828" text-anchor="middle">2</text>
<text x="268" y="192" font-size="9" fill="#101828" text-anchor="middle">3</text>
<text x="292" y="192" font-size="9" fill="#101828" text-anchor="middle">4</text>
<text x="316" y="192" font-size="9" fill="#101828" text-anchor="middle">5</text>
<text x="338" y="192" font-size="9" fill="#101828" text-anchor="middle">0</text>
<text x="184" y="206" font-size="10" fill="#7c2d12" text-anchor="middle">↑ 110 lasts only a few ns</text>
</svg>
```

*Figure: MOD-6 waveforms. The thin spike on B and the LOW spike on the NAND output show the short 110 state.*

Note: C is HIGH for 2 of the 6 pulses, so C's frequency is $f/6$ (but it is not a 50 % square wave).

**General method for any MOD-N (with $N < 2^{n}$, $n$ = number of flip-flops):**

1. Choose the smallest $n$ with $2^n \ge N$.
2. Write $N$ in binary. This is the state that must be cleared.
3. Feed the flip-flop outputs that are **1** in that binary number into a NAND gate.
4. Connect the NAND output to all $\overline{CLR}$ inputs.
Example: MOD-10 (decade counter): $10 = 1010$ → NAND of D and B, 4 flip-flops.

### Remember

- MOD-6 = MOD-8 ripple counter + NAND(B, C) → CLR.
- Sequence 000 → 101, then 110 appears for a moment and is cleared.
- $\overline{CLR}$ is active-LOW, so we use NAND (output 0 when all inputs are 1).
- Any MOD-N: NAND the outputs that are 1 in the binary of N.

## 🏁 Final-Check Checklist

- [ ] I can define a **multiplexer** (data selector, many-to-one) and use $2^m = n$ to find select lines (1.1).
- [ ] I can draw the **2-to-1 and 4-to-1 MUX** symbol, function table, expression and gate circuit (1.2, 1.3).
- [ ] I can build a **4-to-1 MUX from 2-to-1s** and an **8-to-1 from two 4-to-1s + one 2-to-1** (1.4).
- [ ] I can implement any function such as $\sum m(1,2,4,7)$ with an **8-to-1 MUX** (data inputs tied to 1 or 0) (1.5).
- [ ] I can draw a **1-to-4 DEMUX** and write MUX vs DEMUX differences (1.6).
- [ ] I can draw a **2-to-4 decoder with enable** and a **3-to-8 from two 2-to-4s** (2.1, 2.2).
- [ ] I can write the **NAND (active-LOW) decoder** table (decimal 2 → input 10) (2.3).
- [ ] I can build a **full adder with a 3-to-8 decoder**: S = Σm(1,2,4,7), C = Σm(3,5,6,7) (2.4).
- [ ] I can write the **octal-to-binary encoder** equations and its two limitations (2.5).
- [ ] I can design the **4-to-2 priority encoder**: A1 = E3 + E2, A0 = E3 + E1E2′, V = E3 + E2 + E1 + E0 (2.6).
- [ ] I can draw the **NAND latch**, its function table, and say why SET = RESET = 0 is invalid (3.1). 🚫 *(excluded)*
- [ ] I can explain **latch vs flip-flop** and **PGT/NGT edge triggering** (3.2). 🚫 *(excluded)*
- [ ] I can write the **J-K table** (no change, reset, set, toggle) and trace a waveform (3.3). 🚫 *(excluded)*
- [ ] I can compare the **D flip-flop and D latch** with waveforms (3.4). 🚫 *(excluded)*
- [ ] I can show **parallel and serial transfer** in a shift-register table (3.5). 🚫 *(excluded)*
- [ ] I can explain the **microcomputer address** 11111110 example (3.6).
- [ ] I can draw a **4-bit ripple counter** with waveforms, and use **MOD = 2^N**, range 0 to 2^N − 1, last-stage frequency f/2^N (4.1).
- [ ] I can calculate **propagation delay** N × $t_{pd}$ (4.2) and compare **synchronous vs asynchronous** counters (4.3).
- [ ] I can draw the **MOD-6 counter** (NAND of B and C to CLR, clears at 110) (4.4).
