## 3.1

**Problem (Example 5-1).** The $\overline{SET}$ and $\overline{RESET}$ waveforms below drive a NAND latch. Q = 0 at the start. Find Q.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 174" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><line x1="118.7" y1="8" x2="118.7" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="186.3" y1="8" x2="186.3" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="215.3" y1="8" x2="215.3" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="254" y1="8" x2="254" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="312" y1="8" x2="312" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="333.3" y1="8" x2="333.3" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><text x="66" y="35" font-size="12" text-anchor="end" fill="#101828">SET</text><line x1="44.6" y1="25.2" x2="65.5" y2="25.2" stroke="#101828" stroke-width="1"/><text x="76" y="22" font-size="9" text-anchor="end" fill="#475467">1</text><text x="76" y="43" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="80,18 186.3,18 186.3,40 215.3,40 215.3,18 254,18 254,40 267.5,40 267.5,18 370,18" stroke="#16a34a" stroke-width="2" fill="none"/><text x="66" y="81" font-size="12" text-anchor="end" fill="#101828">RESET</text><line x1="30" y1="71.2" x2="65.5" y2="71.2" stroke="#101828" stroke-width="1"/><text x="76" y="68" font-size="9" text-anchor="end" fill="#475467">1</text><text x="76" y="89" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="80,64 118.7,64 118.7,86 132.2,86 132.2,64 312,64 312,86 333.3,86 333.3,64 370,64" stroke="#16a34a" stroke-width="2" fill="none"/><text x="66" y="127" font-size="12" text-anchor="end" fill="#101828">Q</text><text x="76" y="114" font-size="9" text-anchor="end" fill="#475467">1</text><text x="76" y="135" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="80,132 186.3,132 186.3,110 312,110 312,132 370,132" stroke="#dc2626" stroke-width="2" fill="none"/><text x="118.7" y="168" font-size="11" text-anchor="middle" fill="#101828">T<tspan font-size="9" dy="3">1</tspan></text><text x="186.3" y="168" font-size="11" text-anchor="middle" fill="#101828">T<tspan font-size="9" dy="3">2</tspan></text><text x="215.3" y="168" font-size="11" text-anchor="middle" fill="#101828">T<tspan font-size="9" dy="3">3</tspan></text><text x="254" y="168" font-size="11" text-anchor="middle" fill="#101828">T<tspan font-size="9" dy="3">4</tspan></text><text x="312" y="168" font-size="11" text-anchor="middle" fill="#101828">T<tspan font-size="9" dy="3">5</tspan></text><text x="333.3" y="168" font-size="11" text-anchor="middle" fill="#101828">T<tspan font-size="9" dy="3">6</tspan></text></svg>
```
*Figure: Example 5-1 inputs and the resulting Q waveform.*

**Method:** walk left to right; at each change ask "which input is LOW?" and use the function table (only SET LOW → Q = 1, only RESET LOW → Q = 0, both HIGH → hold).

| Instant | $\overline{SET}$ | $\overline{RESET}$ | Action | Q |
|:-:|:-:|:-:|:-:|:-:|
| Start | 1 | 1 | Hold | 0 |
| $T_1$ | 1 | 0 | Reset (Q already 0) | 0 |
| $T_2$ | 0 | 1 | Set | 1 |
| $T_3$ | 1 | 1 | Hold | 1 |
| $T_4$ | 0 | 1 | Set (Q already 1) | 1 |
| $T_5$ | 1 | 0 | Reset | 0 |
| $T_6$ | 1 | 1 | Hold | 0 |

**Answer:** Q goes HIGH at $T_2$ and stays HIGH until $T_5$, where it goes LOW and stays LOW. The pulses at $T_1$ and $T_4$ have no effect because they ask for the state the latch already holds.

## 3.2

**Problem.** A clock has a period of 1 ms and starts LOW at t = 0, going HIGH at 0.5 ms, 1.5 ms, 2.5 ms … (HIGH for 0.5 ms each time). At which instants in the first 3 ms can (a) a positive-edge-triggered FF and (b) a negative-edge-triggered FF change state?

**Solution.**
1. PGTs (0 → 1) happen when the clock goes HIGH: **0.5 ms, 1.5 ms, 2.5 ms**.
2. NGTs (1 → 0) happen half a period later: **1.0 ms, 2.0 ms, 3.0 ms**.
3. (a) A positive-edge FF can change only at 0.5, 1.5, 2.5 ms. (b) A negative-edge FF can change only at 1.0, 2.0, 3.0 ms.
4. Between these instants both FFs **hold** their outputs, whatever their J/K/D inputs do. A latch, by contrast, could change at any moment its inputs change.

**Answer:** 3 possible change instants each in 3 ms — one per clock period — which is exactly why clocked FFs keep a whole system in step.

## 3.3

**Problem (Fig 5-23).** A positive-edge J-K FF starts with Q = 1. The J and K levels at the PGTs a, c, e, g, i, k are given below. Find Q.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 234" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="j33u" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#2563eb"/></marker></defs><line x1="75.8" y1="8" x2="75.8" y2="202" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="127.3" y1="8" x2="127.3" y2="202" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="178.8" y1="8" x2="178.8" y2="202" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="230.3" y1="8" x2="230.3" y2="202" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="281.8" y1="8" x2="281.8" y2="202" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="333.4" y1="8" x2="333.4" y2="202" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><text x="36" y="35" font-size="12" text-anchor="end" fill="#101828">J</text><text x="46" y="22" font-size="9" text-anchor="end" fill="#475467">1</text><text x="46" y="43" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="50,40 88.6,40 88.6,18 137.6,18 137.6,40 191.7,40 191.7,18 372,18" stroke="#16a34a" stroke-width="2" fill="none"/><text x="36" y="81" font-size="12" text-anchor="end" fill="#101828">K</text><text x="46" y="68" font-size="9" text-anchor="end" fill="#475467">1</text><text x="46" y="89" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="50,86 65.5,86 65.5,64 142.7,64 142.7,86 243.2,86 243.2,64 372,64" stroke="#16a34a" stroke-width="2" fill="none"/><text x="36" y="127" font-size="12" text-anchor="end" fill="#101828">CLK</text><text x="46" y="114" font-size="9" text-anchor="end" fill="#475467">1</text><text x="46" y="135" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="50,132 75.8,132 75.8,110 101.5,110 101.5,132 127.3,132 127.3,110 153,110 153,132 178.8,132 178.8,110 204.6,110 204.6,132 230.3,132 230.3,110 256.1,110 256.1,132 281.8,132 281.8,110 307.6,110 307.6,132 333.4,132 333.4,110 372,110" stroke="#2563eb" stroke-width="2" fill="none"/><text x="36" y="173" font-size="12" text-anchor="end" fill="#101828">Q</text><text x="46" y="160" font-size="9" text-anchor="end" fill="#475467">1</text><text x="46" y="181" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="50,156 75.8,156 75.8,178 127.3,178 127.3,156 281.8,156 281.8,178 333.4,178 333.4,156 372,156" stroke="#dc2626" stroke-width="2" fill="none"/><text x="75.8" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">a</text><text x="101.5" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">b</text><text x="127.3" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">c</text><text x="153" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">d</text><text x="178.8" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">e</text><text x="204.6" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">f</text><text x="230.3" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">g</text><text x="256.1" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">h</text><text x="281.8" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">i</text><text x="307.6" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">j</text><text x="333.4" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">k</text><line x1="75.8" y1="130" x2="75.8" y2="118" stroke="#2563eb" stroke-width="2" marker-end="url(#j33u)"/><line x1="127.3" y1="130" x2="127.3" y2="118" stroke="#2563eb" stroke-width="2" marker-end="url(#j33u)"/><line x1="178.8" y1="130" x2="178.8" y2="118" stroke="#2563eb" stroke-width="2" marker-end="url(#j33u)"/><line x1="230.3" y1="130" x2="230.3" y2="118" stroke="#2563eb" stroke-width="2" marker-end="url(#j33u)"/><line x1="281.8" y1="130" x2="281.8" y2="118" stroke="#2563eb" stroke-width="2" marker-end="url(#j33u)"/><line x1="333.4" y1="130" x2="333.4" y2="118" stroke="#2563eb" stroke-width="2" marker-end="url(#j33u)"/><text x="75.8" y="216" font-size="10" text-anchor="middle" fill="#101828">Reset</text><text x="127.3" y="216" font-size="10" text-anchor="middle" fill="#101828">Toggle</text><text x="178.8" y="216" font-size="10" text-anchor="middle" fill="#101828">No change</text><text x="230.3" y="216" font-size="10" text-anchor="middle" fill="#101828">Set</text><text x="281.8" y="216" font-size="10" text-anchor="middle" fill="#101828">Toggle</text><text x="333.4" y="216" font-size="10" text-anchor="middle" fill="#101828">Toggle</text></svg>
```
*Figure: J, K, CLK and the resulting Q.*

| PGT | J | K | Rule | Q before | Q after |
|:-:|:-:|:-:|:-:|:-:|:-:|
| a | 0 | 1 | Reset | 1 | 0 |
| c | 1 | 1 | Toggle | 0 | 1 |
| e | 0 | 0 | No change | 1 | 1 |
| g | 1 | 0 | Set | 1 | 1 |
| i | 1 | 1 | Toggle | 1 | 0 |
| k | 1 | 1 | Toggle | 0 | 1 |

**Steps:** read J and K **just before** each PGT; ignore the NGTs b, d, f, h, j and any change of J or K between edges (for example, J goes LOW just after c — that does not matter until e).

**Answer:** Q = 1 → 0 (a) → 1 (c) → 1 (e) → 1 (g) → 0 (i) → 1 (k).

## 3.4

**Problem (Fig 5-26).** A positive-edge D FF starts with Q = 1. D is 0 at a, 1 at b, 0 at c, 1 at d and e, 0 at f and g. Draw Q.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 174" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d34u" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#2563eb"/></marker></defs><line x1="78.8" y1="8" x2="78.8" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="120.4" y1="8" x2="120.4" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="162" y1="8" x2="162" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="203.6" y1="8" x2="203.6" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="245.2" y1="8" x2="245.2" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="286.8" y1="8" x2="286.8" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="328.4" y1="8" x2="328.4" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><text x="44" y="35" font-size="12" text-anchor="end" fill="#101828">D</text><text x="54" y="22" font-size="9" text-anchor="end" fill="#475467">1</text><text x="54" y="43" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="58,40 102.7,40 102.7,18 146.4,18 146.4,40 190.1,40 190.1,18 271.2,18 271.2,40 354.4,40 354.4,18 370,18" stroke="#16a34a" stroke-width="2" fill="none"/><text x="44" y="81" font-size="12" text-anchor="end" fill="#101828">CLK</text><text x="54" y="68" font-size="9" text-anchor="end" fill="#475467">1</text><text x="54" y="89" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="58,86 78.8,86 78.8,64 93.4,64 93.4,86 120.4,86 120.4,64 135,64 135,86 162,86 162,64 176.6,64 176.6,86 203.6,86 203.6,64 218.2,64 218.2,86 245.2,86 245.2,64 259.8,64 259.8,86 286.8,86 286.8,64 301.4,64 301.4,86 328.4,86 328.4,64 343,64 343,86 370,86" stroke="#2563eb" stroke-width="2" fill="none"/><text x="44" y="127" font-size="12" text-anchor="end" fill="#101828">Q</text><text x="54" y="114" font-size="9" text-anchor="end" fill="#475467">1</text><text x="54" y="135" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="58,110 78.8,110 78.8,132 120.4,132 120.4,110 162,110 162,132 203.6,132 203.6,110 286.8,110 286.8,132 370,132" stroke="#dc2626" stroke-width="2" fill="none"/><text x="78.8" y="168" font-size="11" text-anchor="middle" fill="#101828">a</text><text x="120.4" y="168" font-size="11" text-anchor="middle" fill="#101828">b</text><text x="162" y="168" font-size="11" text-anchor="middle" fill="#101828">c</text><text x="203.6" y="168" font-size="11" text-anchor="middle" fill="#101828">d</text><text x="245.2" y="168" font-size="11" text-anchor="middle" fill="#101828">e</text><text x="286.8" y="168" font-size="11" text-anchor="middle" fill="#101828">f</text><text x="328.4" y="168" font-size="11" text-anchor="middle" fill="#101828">g</text><line x1="78.8" y1="84" x2="78.8" y2="72" stroke="#2563eb" stroke-width="2" marker-end="url(#d34u)"/><line x1="120.4" y1="84" x2="120.4" y2="72" stroke="#2563eb" stroke-width="2" marker-end="url(#d34u)"/><line x1="162" y1="84" x2="162" y2="72" stroke="#2563eb" stroke-width="2" marker-end="url(#d34u)"/><line x1="203.6" y1="84" x2="203.6" y2="72" stroke="#2563eb" stroke-width="2" marker-end="url(#d34u)"/><line x1="245.2" y1="84" x2="245.2" y2="72" stroke="#2563eb" stroke-width="2" marker-end="url(#d34u)"/><line x1="286.8" y1="84" x2="286.8" y2="72" stroke="#2563eb" stroke-width="2" marker-end="url(#d34u)"/><line x1="328.4" y1="84" x2="328.4" y2="72" stroke="#2563eb" stroke-width="2" marker-end="url(#d34u)"/></svg>
```
*Figure: D, CLK and Q of the D flip-flop.*

| PGT | a | b | c | d | e | f | g |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| D at edge | 0 | 1 | 0 | 1 | 1 | 0 | 0 |
| Q after | 0 | 1 | 0 | 1 | 1 | 0 | 0 |

**Answer:** Q simply copies D at each PGT and holds in between. At e nothing visible happens (D and Q are both 1), and the same at g (both 0).

**Follow-up (D latch, Example 5-8):** if the same device were a D latch, Q would follow every change of D while EN = 1 — see the waveform in the lesson: Q = 1 from $T_1$ to $T_2$, held at 1 until $T_3$, then copies D (1 → 0 → 1 → 0) until $T_4$, and stays 0.

## 3.5

**Problem (Example 5-13).** In Fig 5-46, X = 101 and Y = 000, and the serial input of $X_2$ is 0. Find the contents after each pulse up to the 6th.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 150" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><rect x="26" y="30" width="46" height="52" rx="5" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="30" y="49" font-size="11" text-anchor="start" fill="#101828">D</text><text x="69" y="49" font-size="11" text-anchor="end" fill="#101828">X<tspan font-size="9" dy="3">2</tspan></text><polyline points="43,82 49,74 55,82" stroke="#101828" stroke-width="1.3" fill="none"/><text x="49" y="71" font-size="8" text-anchor="middle" fill="#101828">CLK</text><circle cx="49" cy="85.5" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="49,89 49,112" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="72,45 82,45" stroke="#101828" stroke-width="1.6" fill="none"/><rect x="82" y="30" width="46" height="52" rx="5" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="86" y="49" font-size="11" text-anchor="start" fill="#101828">D</text><text x="125" y="49" font-size="11" text-anchor="end" fill="#101828">X<tspan font-size="9" dy="3">1</tspan></text><polyline points="99,82 105,74 111,82" stroke="#101828" stroke-width="1.3" fill="none"/><text x="105" y="71" font-size="8" text-anchor="middle" fill="#101828">CLK</text><circle cx="105" cy="85.5" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="105,89 105,112" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="112" r="2.5" fill="#101828"/><polyline points="128,45 138,45" stroke="#101828" stroke-width="1.6" fill="none"/><rect x="138" y="30" width="46" height="52" rx="5" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="142" y="49" font-size="11" text-anchor="start" fill="#101828">D</text><text x="181" y="49" font-size="11" text-anchor="end" fill="#101828">X<tspan font-size="9" dy="3">0</tspan></text><polyline points="155,82 161,74 167,82" stroke="#101828" stroke-width="1.3" fill="none"/><text x="161" y="71" font-size="8" text-anchor="middle" fill="#101828">CLK</text><circle cx="161" cy="85.5" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="161,89 161,112" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="161" cy="112" r="2.5" fill="#101828"/><polyline points="184,45 194,45" stroke="#101828" stroke-width="1.6" fill="none"/><rect x="194" y="30" width="46" height="52" rx="5" fill="#fde68a" stroke="#92400e" stroke-width="1.6"/><text x="198" y="49" font-size="11" text-anchor="start" fill="#101828">D</text><text x="237" y="49" font-size="11" text-anchor="end" fill="#101828">Y<tspan font-size="9" dy="3">2</tspan></text><polyline points="211,82 217,74 223,82" stroke="#101828" stroke-width="1.3" fill="none"/><text x="217" y="71" font-size="8" text-anchor="middle" fill="#101828">CLK</text><circle cx="217" cy="85.5" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="217,89 217,112" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="217" cy="112" r="2.5" fill="#101828"/><polyline points="240,45 250,45" stroke="#101828" stroke-width="1.6" fill="none"/><rect x="250" y="30" width="46" height="52" rx="5" fill="#fde68a" stroke="#92400e" stroke-width="1.6"/><text x="254" y="49" font-size="11" text-anchor="start" fill="#101828">D</text><text x="293" y="49" font-size="11" text-anchor="end" fill="#101828">Y<tspan font-size="9" dy="3">1</tspan></text><polyline points="267,82 273,74 279,82" stroke="#101828" stroke-width="1.3" fill="none"/><text x="273" y="71" font-size="8" text-anchor="middle" fill="#101828">CLK</text><circle cx="273" cy="85.5" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="273,89 273,112" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="273" cy="112" r="2.5" fill="#101828"/><polyline points="296,45 306,45" stroke="#101828" stroke-width="1.6" fill="none"/><rect x="306" y="30" width="46" height="52" rx="5" fill="#fde68a" stroke="#92400e" stroke-width="1.6"/><text x="310" y="49" font-size="11" text-anchor="start" fill="#101828">D</text><text x="349" y="49" font-size="11" text-anchor="end" fill="#101828">Y<tspan font-size="9" dy="3">0</tspan></text><polyline points="323,82 329,74 335,82" stroke="#101828" stroke-width="1.3" fill="none"/><text x="329" y="71" font-size="8" text-anchor="middle" fill="#101828">CLK</text><circle cx="329" cy="85.5" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="329,89 329,112" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="329" cy="112" r="2.5" fill="#101828"/><polyline points="352,45 376,45" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="8,45 26,45" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="8" cy="45" r="3" fill="#101828"/><text x="8" y="35" font-size="11" text-anchor="start" fill="#101828">0</text><polyline points="49,112 329,112" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="49,112 49,126 130,126" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="130" cy="126" r="3" fill="#101828"/><text x="136" y="130" font-size="10" text-anchor="start" fill="#101828">Shift pulses (NGT)</text><text x="105" y="16" font-size="11" text-anchor="middle" fill="#101828">X register</text><text x="273" y="16" font-size="11" text-anchor="middle" fill="#101828">Y register</text><polyline points="26,22 184,22" stroke="#475467" stroke-width="1" fill="none"/><polyline points="194,22 352,22" stroke="#475467" stroke-width="1" fill="none"/></svg>
```
*Figure: Two 3-bit shift registers in series.*

**Rule:** at each pulse every FF takes the value of the FF on its left: $X_2 \leftarrow 0$, $X_1 \leftarrow X_2$, $X_0 \leftarrow X_1$, $Y_2 \leftarrow X_0$, $Y_1 \leftarrow Y_2$, $Y_0 \leftarrow Y_1$.

| Pulse | $X_2X_1X_0$ | $Y_2Y_1Y_0$ |
|:-:|:-:|:-:|
| 0 | 101 | 000 |
| 1 | 010 | 100 |
| 2 | 001 | 010 |
| 3 | 000 | 101 |
| 4 | 000 | 010 |
| 5 | 000 | 001 |
| 6 | 000 | 000 |

**Answer:** after 3 pulses Y = 101 (the data has arrived); after the 6th pulse **all six FFs are 0** — the zeros have pushed the data out of $Y_0$.

## 3.6

**Problem (Example 5-16).** In Fig 5-50: (a) what address must the MPU output to load X? (b) X = 0110, $A_{15}$–$A_8$ = 11111111, $D_3$–$D_0$ = 1011; what is in X after a $\overline{WR}$ pulse?

**(a)** AND 2 passes the write pulse only if AND 1 = 1. AND 1 has $A_{15}$–$A_9$ directly and $A_8$ through an inverter, so we need $A_{15}\ldots A_9 = 1$ and $A_8 = 0$:

| $A_{15}$ | $A_{14}$ | $A_{13}$ | $A_{12}$ | $A_{11}$ | $A_{10}$ | $A_9$ | $A_8$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |

Address code = **11111110** (FE in hex).

**(b)** Here $A_8 = 1$ → inverter output 0 → AND 1 = 0 → AND 2 output stays 0 → no clock edge reaches the FFs. **X stays 0110**; the data 1011 is not stored.
