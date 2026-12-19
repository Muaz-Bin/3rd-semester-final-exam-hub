# BLOCK 2 (Part 2, Combinational): Decoder and Encoder

## 2.1 Decoder and the 2-to-4 Decoder

### In simple words

Think of the buttons in a lift. You press a number, and exactly **one** floor light turns on. A **decoder** works the same way: you give it a binary code, and it switches on the **one output line** that matches that code. All the other outputs stay 0.

With 2 input bits there are 4 possible codes (00, 01, 10, 11), so a 2-input decoder has 4 outputs. With n input bits there are $2^n$ codes, so there are $2^n$ outputs.

### Definition (exam-ready)

A **decoder** is a combinational circuit that converts an n-bit binary input code into $2^n$ output lines, such that **only one output is 1** (active) for each input combination — the output whose number equals the input code. It is called an **n-to-$2^n$ decoder** (n-to-m decoder, $m = 2^n$). Each output equals one **minterm** of the n input variables, so a decoder generates all $2^n$ minterms.

### How it works

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 170" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><rect x="120" y="25" width="110" height="120" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="175" y="78" font-size="13" text-anchor="middle" fill="#101828" font-weight="bold">2-to-4</text><text x="175" y="95" font-size="13" text-anchor="middle" fill="#101828" font-weight="bold">Decoder</text><polyline points="60,55 120,55" stroke="#101828" stroke-width="1.6" fill="none"/><text x="54" y="59" font-size="12" text-anchor="end" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="60,95 120,95" stroke="#101828" stroke-width="1.6" fill="none"/><text x="54" y="99" font-size="12" text-anchor="end" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="175,165 175,145" stroke="#101828" stroke-width="1.6" fill="none"/><text x="184" y="162" font-size="11" text-anchor="start" fill="#101828">Enable (E)</text><polyline points="230,40 275,40" stroke="#101828" stroke-width="1.6" fill="none"/><text x="281" y="44" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text><polyline points="230,70 275,70" stroke="#101828" stroke-width="1.6" fill="none"/><text x="281" y="74" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text><polyline points="230,100 275,100" stroke="#101828" stroke-width="1.6" fill="none"/><text x="281" y="104" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text><polyline points="230,130 275,130" stroke="#101828" stroke-width="1.6" fill="none"/><text x="281" y="134" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text><text x="130" y="18" font-size="11" text-anchor="end" fill="#101828">2 inputs</text><text x="300" y="18" font-size="11" text-anchor="middle" fill="#101828">4 outputs</text></svg>
```

*Figure: Block diagram of a 2-to-4 decoder with an enable input.*

**Inputs:** $A_1$ (MSB) and $A_0$ (LSB). **Outputs:** $D_0, D_1, D_2, D_3$.

Truth table (without enable):

| Decimal | $A_1$ | $A_0$ | $D_0$ | $D_1$ | $D_2$ | $D_3$ |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| 2 | 1 | 0 | 0 | 0 | 1 | 0 |
| 3 | 1 | 1 | 0 | 0 | 0 | 1 |

Each output is 1 in only **one** row, so each output is just one minterm:

- $D_0 = \overline{A_1}\,\overline{A_0}$ (minterm $m_0$, input 00)
- $D_1 = \overline{A_1}A_0$ (minterm $m_1$, input 01)
- $D_2 = A_1\overline{A_0}$ (minterm $m_2$, input 10)
- $D_3 = A_1A_0$ (minterm $m_3$, input 11)

So the circuit needs **2 NOT gates** (to make $\overline{A_1}$ and $\overline{A_0}$) and **4 AND gates** (one per minterm).

**The enable input (E).** Most decoders have one extra input called **enable**. It does no logic of its own; it is just an ON/OFF switch for the whole decoder:

1. If **E = 0**, the decoder is OFF: **all outputs are 0**, whatever $A_1A_0$ is.
2. If **E = 1**, the decoder works normally (the table above).

To add enable, simply give **E as a third input to every AND gate**: $D_0 = E\overline{A_1}\,\overline{A_0}$, $D_1 = E\overline{A_1}A_0$, $D_2 = EA_1\overline{A_0}$, $D_3 = EA_1A_0$.

| E | $A_1$ | $A_0$ | $D_0$ | $D_1$ | $D_2$ | $D_3$ |
|---|---|---|---|---|---|---|
| 0 | X | X | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 | 0 | 1 |

X means "don't care": when E = 0 the values of $A_1$ and $A_0$ do not matter. The single X row stands for 4 input combinations.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 315" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><text x="6" y="34" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="26,30 40,30 40,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="30" r="2.5" fill="#101828"/><path d="M 50 19 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="75" cy="30" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="40,30 50,30" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="78,30 90,30 90,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="64" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="26,60 110,60 110,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="60" r="2.5" fill="#101828"/><path d="M 120 49 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="145" cy="60" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="110,60 120,60" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="148,60 160,60 160,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="94" font-size="12" text-anchor="start" fill="#101828">E</text><polyline points="26,90 190,90 190,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="94" y="112" font-size="10" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan><tspan dy="-3">′</tspan></text><text x="164" y="112" font-size="10" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan><tspan dy="-3">′</tspan></text><polyline points="90,127.5 250,127.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="90" cy="127.5" r="2.5" fill="#101828"/><polyline points="160,135 250,135" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="160" cy="135" r="2.5" fill="#101828"/><polyline points="190,142.5 250,142.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="190" cy="142.5" r="2.5" fill="#101828"/><path d="M 250 120 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="283,135 318,135" stroke="#101828" stroke-width="1.6" fill="none"/><text x="323" y="139" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text><polyline points="90,175.5 250,175.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="90" cy="175.5" r="2.5" fill="#101828"/><polyline points="110,183 250,183" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="183" r="2.5" fill="#101828"/><polyline points="190,190.5 250,190.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="190" cy="190.5" r="2.5" fill="#101828"/><path d="M 250 168 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="283,183 318,183" stroke="#101828" stroke-width="1.6" fill="none"/><text x="323" y="187" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text><polyline points="40,223.5 250,223.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="223.5" r="2.5" fill="#101828"/><polyline points="160,231 250,231" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="160" cy="231" r="2.5" fill="#101828"/><polyline points="190,238.5 250,238.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="190" cy="238.5" r="2.5" fill="#101828"/><path d="M 250 216 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="283,231 318,231" stroke="#101828" stroke-width="1.6" fill="none"/><text x="323" y="235" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text><polyline points="40,271.5 250,271.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="271.5" r="2.5" fill="#101828"/><polyline points="110,279 250,279" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="279" r="2.5" fill="#101828"/><polyline points="190,286.5 250,286.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="190" cy="286.5" r="2.5" fill="#101828"/><path d="M 250 264 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="283,279 318,279" stroke="#101828" stroke-width="1.6" fill="none"/><text x="323" y="283" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text></svg>
```

*Figure: Logic circuit of a 2-to-4 decoder with enable (2 NOT gates + 4 three-input AND gates). Remove the E line to get the decoder without enable.*

### Remember

- n inputs → $2^n$ outputs; at any time **only one** output is 1.
- Output $D_i$ = minterm $m_i$; a decoder is a **minterm generator**.
- Circuit = n NOT gates + $2^n$ AND gates (each AND has n inputs, or n + 1 with enable).
- E = 0 → all outputs 0 (decoder disabled); E = 1 → normal working.
- $A_1$ is the MSB: input 10 means decimal 2, so $D_2$ goes HIGH.

## 2.2 3-to-8 Decoder and Decoder Expansion

### In simple words

A 3-to-8 decoder is the same idea as the 2-to-4 decoder, just bigger: 3 input bits give 8 codes (000 to 111), so there are 8 output lines, and exactly one of them is 1. If you only have small decoders, you can **join them** to make a bigger one, the way you can join two small extension boards to get more sockets.

### Definition (exam-ready)

A **3-to-8 decoder** has three inputs $A_2A_1A_0$ ($A_2$ = MSB) and eight outputs $D_0$–$D_7$. For each input combination exactly one output, the one whose number equals the binary input, becomes 1; each output is one minterm of $A_2, A_1, A_0$. **Decoder expansion** means building a larger decoder from smaller decoders that have enable inputs.

### How it works

| Dec. | $A_2$ | $A_1$ | $A_0$ | $D_0$ | $D_1$ | $D_2$ | $D_3$ | $D_4$ | $D_5$ | $D_6$ | $D_7$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| 5 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 6 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 7 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |

The eight output expressions (one minterm each):

- $D_0 = \overline{A_2}\,\overline{A_1}\,\overline{A_0}$, $D_1 = \overline{A_2}\,\overline{A_1}A_0$, $D_2 = \overline{A_2}A_1\overline{A_0}$, $D_3 = \overline{A_2}A_1A_0$
- $D_4 = A_2\overline{A_1}\,\overline{A_0}$, $D_5 = A_2\overline{A_1}A_0$, $D_6 = A_2A_1\overline{A_0}$, $D_7 = A_2A_1A_0$

Example: input $A_2A_1A_0 = 001$ makes only $D_1 = 1$.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 405" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><text x="6" y="28" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">2</tspan></text><polyline points="26,24 40,24 40,392" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="24" r="2.5" fill="#101828"/><path d="M 50 13 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="75" cy="24" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="40,24 50,24" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="78,24 85,24 85,392" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="58" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="26,54 105,54 105,392" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="54" r="2.5" fill="#101828"/><path d="M 115 43 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="140" cy="54" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="105,54 115,54" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="143,54 150,54 150,392" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="88" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="26,84 170,84 170,392" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="170" cy="84" r="2.5" fill="#101828"/><path d="M 180 73 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="205" cy="84" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="170,84 180,84" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="208,84 215,84 215,392" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="85,107.5 255,107.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="85" cy="107.5" r="2.5" fill="#101828"/><polyline points="150,115 255,115" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="150" cy="115" r="2.5" fill="#101828"/><polyline points="215,122.5 255,122.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="215" cy="122.5" r="2.5" fill="#101828"/><path d="M 255 100 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="288,115 310,115" stroke="#101828" stroke-width="1.6" fill="none"/><text x="314" y="119" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text><text x="366" y="119" font-size="10" text-anchor="end" fill="#101828">m0</text><polyline points="85,144.5 255,144.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="85" cy="144.5" r="2.5" fill="#101828"/><polyline points="150,152 255,152" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="150" cy="152" r="2.5" fill="#101828"/><polyline points="170,159.5 255,159.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="170" cy="159.5" r="2.5" fill="#101828"/><path d="M 255 137 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="288,152 310,152" stroke="#101828" stroke-width="1.6" fill="none"/><text x="314" y="156" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text><text x="366" y="156" font-size="10" text-anchor="end" fill="#101828">m1</text><polyline points="85,181.5 255,181.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="85" cy="181.5" r="2.5" fill="#101828"/><polyline points="105,189 255,189" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="189" r="2.5" fill="#101828"/><polyline points="215,196.5 255,196.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="215" cy="196.5" r="2.5" fill="#101828"/><path d="M 255 174 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="288,189 310,189" stroke="#101828" stroke-width="1.6" fill="none"/><text x="314" y="193" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text><text x="366" y="193" font-size="10" text-anchor="end" fill="#101828">m2</text><polyline points="85,218.5 255,218.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="85" cy="218.5" r="2.5" fill="#101828"/><polyline points="105,226 255,226" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="226" r="2.5" fill="#101828"/><polyline points="170,233.5 255,233.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="170" cy="233.5" r="2.5" fill="#101828"/><path d="M 255 211 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="288,226 310,226" stroke="#101828" stroke-width="1.6" fill="none"/><text x="314" y="230" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text><text x="366" y="230" font-size="10" text-anchor="end" fill="#101828">m3</text><polyline points="40,255.5 255,255.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="255.5" r="2.5" fill="#101828"/><polyline points="150,263 255,263" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="150" cy="263" r="2.5" fill="#101828"/><polyline points="215,270.5 255,270.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="215" cy="270.5" r="2.5" fill="#101828"/><path d="M 255 248 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="288,263 310,263" stroke="#101828" stroke-width="1.6" fill="none"/><text x="314" y="267" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">4</tspan></text><text x="366" y="267" font-size="10" text-anchor="end" fill="#101828">m4</text><polyline points="40,292.5 255,292.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="292.5" r="2.5" fill="#101828"/><polyline points="150,300 255,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="150" cy="300" r="2.5" fill="#101828"/><polyline points="170,307.5 255,307.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="170" cy="307.5" r="2.5" fill="#101828"/><path d="M 255 285 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="288,300 310,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="314" y="304" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">5</tspan></text><text x="366" y="304" font-size="10" text-anchor="end" fill="#101828">m5</text><polyline points="40,329.5 255,329.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="329.5" r="2.5" fill="#101828"/><polyline points="105,337 255,337" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="337" r="2.5" fill="#101828"/><polyline points="215,344.5 255,344.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="215" cy="344.5" r="2.5" fill="#101828"/><path d="M 255 322 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="288,337 310,337" stroke="#101828" stroke-width="1.6" fill="none"/><text x="314" y="341" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">6</tspan></text><text x="366" y="341" font-size="10" text-anchor="end" fill="#101828">m6</text><polyline points="40,366.5 255,366.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="366.5" r="2.5" fill="#101828"/><polyline points="105,374 255,374" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="374" r="2.5" fill="#101828"/><polyline points="170,381.5 255,381.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="170" cy="381.5" r="2.5" fill="#101828"/><path d="M 255 359 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="288,374 310,374" stroke="#101828" stroke-width="1.6" fill="none"/><text x="314" y="378" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">7</tspan></text><text x="366" y="378" font-size="10" text-anchor="end" fill="#101828">m7</text></svg>
```

*Figure: 3-to-8 decoder: 3 NOT gates give the complements, and 8 three-input AND gates each make one minterm.*

**Building a 3-to-8 decoder from two 2-to-4 decoders (with enable):**

1. Connect the two low bits $A_1$ and $A_0$ to **both** decoders.
2. Connect the MSB $A_2$ to the **enable** of the lower decoder, and $\overline{A_2}$ (through a NOT gate) to the enable of the upper decoder.
3. When $A_2 = 0$: the upper decoder is enabled, the lower one is off → the upper outputs give $D_0$–$D_3$.
4. When $A_2 = 1$: the upper decoder is off, the lower one is enabled → the lower outputs give $D_4$–$D_7$.

So the MSB decides **which** small decoder works, and the low bits decide **which output** of that decoder is 1.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 345" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><rect x="150" y="30" width="100" height="115" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="200" y="80" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">2-to-4</text><text x="200" y="96" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">Decoder</text><text x="200" y="114" font-size="10" text-anchor="middle" fill="#101828">(upper)</text><text x="156" y="59" font-size="10" text-anchor="start" fill="#101828">A1</text><text x="156" y="124" font-size="10" text-anchor="start" fill="#101828">A0</text><text x="200" y="139" font-size="10" text-anchor="middle" fill="#101828">E</text><polyline points="250,50 285,50" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="54" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text><polyline points="250,75 285,75" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="79" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text><polyline points="250,100 285,100" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="104" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text><polyline points="250,125 285,125" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="129" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text><text x="340" y="90" font-size="10" text-anchor="middle" fill="#101828">m0–m3</text><rect x="150" y="185" width="100" height="115" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="200" y="235" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">2-to-4</text><text x="200" y="251" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">Decoder</text><text x="200" y="269" font-size="10" text-anchor="middle" fill="#101828">(lower)</text><text x="156" y="214" font-size="10" text-anchor="start" fill="#101828">A1</text><text x="156" y="279" font-size="10" text-anchor="start" fill="#101828">A0</text><text x="200" y="294" font-size="10" text-anchor="middle" fill="#101828">E</text><polyline points="250,205 285,205" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="209" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">4</tspan></text><polyline points="250,230 285,230" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="234" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">5</tspan></text><polyline points="250,255 285,255" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="259" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">6</tspan></text><polyline points="250,280 285,280" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="284" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">7</tspan></text><text x="340" y="245" font-size="10" text-anchor="middle" fill="#101828">m4–m7</text><text x="6" y="59" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="26,55 150,55" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="60" cy="55" r="2.5" fill="#101828"/><polyline points="60,55 60,210 150,210" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="124" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="26,120 150,120" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="85" cy="120" r="2.5" fill="#101828"/><polyline points="85,120 85,275 150,275" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="334" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">2</tspan></text><polyline points="26,330 200,330 200,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="115" cy="330" r="2.5" fill="#101828"/><polyline points="115,330 115,165" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="115,165 125,165" stroke="#101828" stroke-width="1.6" fill="none"/><path d="M 125 154 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="150" cy="165" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="153,165 200,165 200,145" stroke="#101828" stroke-width="1.6" fill="none"/><text x="170" y="160" font-size="10" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">2</tspan><tspan dy="-3">′</tspan></text></svg>
```

*Figure: A 3-to-8 decoder made from two 2-to-4 decoders. $A_2$ drives the lower enable directly and the upper enable through a NOT gate.*

**Bigger example:** a **6-to-64 decoder** can be built from **four 4-to-16 decoders and one 2-to-4 decoder**. The two MSBs go into the 2-to-4 decoder, whose four outputs drive the enables of the four 4-to-16 decoders; the four low bits go to all four 4-to-16 decoders.

### Remember

- 3-to-8 decoder: 3 NOT + 8 AND gates (3-input); $A_2$ is the MSB.
- Only one of $D_0$–$D_7$ is 1 at any time.
- Expansion needs decoders **with enable**.
- 3-to-8 from two 2-to-4: $A_1, A_0$ to both; $\overline{A_2}$ → upper E ($D_0$–$D_3$), $A_2$ → lower E ($D_4$–$D_7$).
- 6-to-64 = four 4-to-16 + one 2-to-4.

## 2.3 Decoder with NAND Gates (Active-LOW Outputs)

### In simple words

Some decoders are built with **NAND** gates instead of AND gates. Then everything is upside down: the outputs are normally **1**, and the selected output goes **0**. Imagine a classroom where everyone stands, and the one student whose roll number is called **sits down**. This is called an **active-LOW** output: "0 means selected".

### Definition (exam-ready)

A **NAND-gate decoder** (active-LOW decoder) is a decoder in which all outputs are 1 except the one that matches the input code, which is 0. Its outputs are the **complemented minterms** $\overline{D_0}, \overline{D_1}, \dots$ Its enable is usually also **active-LOW** ($\overline{E}$): the decoder works only when $\overline{E} = 0$.

### How it works

Without enable (2-to-4, NAND gates):

| Decimal | $A_1$ | $A_0$ | $\overline{D_0}$ | $\overline{D_1}$ | $\overline{D_2}$ | $\overline{D_3}$ |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 | 0 | 1 | 1 |
| 2 | 1 | 0 | 1 | 1 | 0 | 1 |
| 3 | 1 | 1 | 1 | 1 | 1 | 0 |

⚠️ **PDF correction:** in Table 4 of the PDF the row for decimal 2 shows input 11. It must be **$A_1A_0 = 10$** (the same slip appears in Table 5).

With active-LOW enable $\overline{E}$ (written E′ in the PDF):

| $\overline{E}$ | $A_1$ | $A_0$ | $\overline{D_0}$ | $\overline{D_1}$ | $\overline{D_2}$ | $\overline{D_3}$ |
|---|---|---|---|---|---|---|
| 1 | X | X | 1 | 1 | 1 | 1 |
| 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 0 | 0 | 1 | 1 | 0 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 0 | 1 | 1 | 1 | 1 | 1 | 0 |

How the circuit is made:

1. The enable pin receives $\overline{E}$. A NOT gate turns it into $E$ (so E = 1 when $\overline{E} = 0$).
2. Two NOT gates make $\overline{A_1}$ and $\overline{A_0}$.
3. Four 3-input **NAND** gates each get E plus one input combination.

Expressions:

- $\overline{D_0} = \overline{E\,\overline{A_1}\,\overline{A_0}}$, $\overline{D_1} = \overline{E\,\overline{A_1}A_0}$
- $\overline{D_2} = \overline{E\,A_1\overline{A_0}}$, $\overline{D_3} = \overline{E\,A_1A_0}$

When $\overline{E} = 1$, E = 0, so every NAND gate outputs 1: the decoder is **disabled** and no minterm is selected. When $\overline{E} = 0$, exactly one output is 0 — the minterm chosen by $A_1A_0$.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 315" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><text x="6" y="34" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="26,30 40,30 40,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="30" r="2.5" fill="#101828"/><path d="M 50 19 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="75" cy="30" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="40,30 50,30" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="78,30 90,30 90,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="64" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="26,60 110,60 110,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="60" r="2.5" fill="#101828"/><path d="M 120 49 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="145" cy="60" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="110,60 120,60" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="148,60 160,60 160,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="94" font-size="12" text-anchor="start" fill="#101828">E′</text><polyline points="26,90 30,90" stroke="#101828" stroke-width="1.6" fill="none"/><path d="M 30 79 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="55" cy="90" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="58,90 200,90 200,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="94" y="112" font-size="10" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan><tspan dy="-3">′</tspan></text><text x="164" y="112" font-size="10" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan><tspan dy="-3">′</tspan></text><text x="204" y="112" font-size="10" text-anchor="start" fill="#101828">E</text><polyline points="90,127.5 250,127.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="90" cy="127.5" r="2.5" fill="#101828"/><polyline points="160,135 250,135" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="160" cy="135" r="2.5" fill="#101828"/><polyline points="200,142.5 250,142.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="200" cy="142.5" r="2.5" fill="#101828"/><path d="M 250 120 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="286.5" cy="135" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="290,135 325,135" stroke="#101828" stroke-width="1.6" fill="none"/><text x="330" y="139" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan><tspan dy="-3">′</tspan></text><polyline points="90,175.5 250,175.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="90" cy="175.5" r="2.5" fill="#101828"/><polyline points="110,183 250,183" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="183" r="2.5" fill="#101828"/><polyline points="200,190.5 250,190.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="200" cy="190.5" r="2.5" fill="#101828"/><path d="M 250 168 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="286.5" cy="183" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="290,183 325,183" stroke="#101828" stroke-width="1.6" fill="none"/><text x="330" y="187" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan><tspan dy="-3">′</tspan></text><polyline points="40,223.5 250,223.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="223.5" r="2.5" fill="#101828"/><polyline points="160,231 250,231" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="160" cy="231" r="2.5" fill="#101828"/><polyline points="200,238.5 250,238.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="200" cy="238.5" r="2.5" fill="#101828"/><path d="M 250 216 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="286.5" cy="231" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="290,231 325,231" stroke="#101828" stroke-width="1.6" fill="none"/><text x="330" y="235" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan><tspan dy="-3">′</tspan></text><polyline points="40,271.5 250,271.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="271.5" r="2.5" fill="#101828"/><polyline points="110,279 250,279" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="279" r="2.5" fill="#101828"/><polyline points="200,286.5 250,286.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="200" cy="286.5" r="2.5" fill="#101828"/><path d="M 250 264 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="286.5" cy="279" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="290,279 325,279" stroke="#101828" stroke-width="1.6" fill="none"/><text x="330" y="283" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan><tspan dy="-3">′</tspan></text></svg>
```

*Figure: 2-to-4 decoder with active-LOW enable using NAND gates. The output that goes LOW is the selected one.*

### Remember

- NAND decoder: selected output = **0**, all others = 1 (active-LOW outputs).
- Outputs are complemented minterms, e.g. $\overline{D_2} = \overline{EA_1\overline{A_0}}$.
- Active-LOW enable: works when $\overline{E} = 0$; when $\overline{E} = 1$ all outputs are 1.
- Row 2 of the table is input **10**, not 11 (PDF typo).

## 2.4 Implementing a Combinational Circuit (Full Adder) with a Decoder

### In simple words

A decoder already gives you **every minterm** of its inputs. Any Boolean function is just a sum (OR) of some minterms. So to build a function, you only have to **pick the right decoder outputs and OR them together**. It is like a buffet: the decoder puts all the dishes on the table, and each OR gate takes only the dishes its function needs.

### Definition (exam-ready)

Any combinational circuit with n inputs and m outputs can be implemented with **one n-to-$2^n$ decoder and m OR gates**: write each output as a sum of minterms, and connect the decoder outputs of those minterms to an OR gate. The function **need not be simplified**, because the decoder implements minterms, not simplified product terms. One decoder can serve any number of outputs, as long as they are functions of the same input variables.

### How it works

**Full adder:** adds three bits X, Y, Z and gives Sum S and Carry C.

| Decimal | X | Y | Z | S | C |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 | 0 |
| 2 | 0 | 1 | 0 | 1 | 0 |
| 3 | 0 | 1 | 1 | 0 | 1 |
| 4 | 1 | 0 | 0 | 1 | 0 |
| 5 | 1 | 0 | 1 | 0 | 1 |
| 6 | 1 | 1 | 0 | 0 | 1 |
| 7 | 1 | 1 | 1 | 1 | 1 |

Steps:

1. Read the rows where the output is 1: $S(X,Y,Z) = \sum m(1,2,4,7)$ and $C(X,Y,Z) = \sum m(3,5,6,7)$.
2. There are 3 inputs → use a **3-to-8 decoder**. Connect X to the MSB input ($2^2$), Y to $2^1$, Z to $2^0$ (LSB).
3. Draw a 4-input OR gate for S and connect decoder outputs **1, 2, 4, 7** to it.
4. Draw another 4-input OR gate for C and connect outputs **3, 5, 6, 7**.
5. Output 7 goes to both OR gates (shown by a junction dot). Output 0 is not used.

Check: X = 1, Y = 1, Z = 0 → decoder output 6 is HIGH → it feeds only the C gate → S = 0, C = 1 (1 + 1 + 0 = 10 in binary). ✔

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 345" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><rect x="80" y="25" width="80" height="305" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="120" y="168" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">3-to-8</text><text x="120" y="184" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">Decoder</text><polyline points="26,60 80,60" stroke="#101828" stroke-width="1.6" fill="none"/><text x="10" y="64" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">X</text><text x="85" y="64" font-size="10" text-anchor="start" fill="#101828">2²</text><polyline points="26,95 80,95" stroke="#101828" stroke-width="1.6" fill="none"/><text x="10" y="99" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text><text x="85" y="99" font-size="10" text-anchor="start" fill="#101828">2¹</text><polyline points="26,130 80,130" stroke="#101828" stroke-width="1.6" fill="none"/><text x="10" y="134" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Z</text><text x="85" y="134" font-size="10" text-anchor="start" fill="#101828">2⁰</text><text x="85" y="38" font-size="9" text-anchor="start" fill="#101828">MSB</text><polyline points="160,42 172,42" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="46" font-size="11" text-anchor="end" fill="#101828">0</text><polyline points="160,80 172,80" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="84" font-size="11" text-anchor="end" fill="#101828">1</text><polyline points="160,118 172,118" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="122" font-size="11" text-anchor="end" fill="#101828">2</text><polyline points="160,156 172,156" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="160" font-size="11" text-anchor="end" fill="#101828">3</text><polyline points="160,194 172,194" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="198" font-size="11" text-anchor="end" fill="#101828">4</text><polyline points="160,232 172,232" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="236" font-size="11" text-anchor="end" fill="#101828">5</text><polyline points="160,270 172,270" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="274" font-size="11" text-anchor="end" fill="#101828">6</text><polyline points="160,308 172,308" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="312" font-size="11" text-anchor="end" fill="#101828">7</text><polyline points="172,80 200,80 200,76 289.5,76" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,118 212,118 212,88 293.5,88" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,194 224,194 224,100 293.5,100" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,308 236,308 236,112 289.5,112" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,156 262,156 262,241 289.5,241" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,232 250,232 250,253 293.5,253" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,270 274,270 274,265 293.5,265" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="236" cy="277" r="2.5" fill="#101828"/><polyline points="236,277 289.5,277" stroke="#101828" stroke-width="1.6" fill="none"/><path d="M 285 70 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><path d="M 285 235 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="345.8,94 350,94" stroke="#101828" stroke-width="1.6" fill="none"/><text x="354" y="99" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">S</text><polyline points="345.8,259 350,259" stroke="#101828" stroke-width="1.6" fill="none"/><text x="354" y="264" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">C</text><text x="300" y="62" font-size="10" text-anchor="middle" fill="#101828">Σm(1,2,4,7)</text><text x="300" y="227" font-size="10" text-anchor="middle" fill="#101828">Σm(3,5,6,7)</text></svg>
```

*Figure: Full adder made with a 3-to-8 decoder and two OR gates: S = Σm(1,2,4,7), C = Σm(3,5,6,7).*

### Remember

- Decoder + OR gates can make **any** function: n-to-$2^n$ decoder + one OR gate per output.
- Write each output as $\sum m(\dots)$ from the truth table; **no K-map simplification needed**.
- Full adder: $S = \sum m(1,2,4,7)$, $C = \sum m(3,5,6,7)$.
- Keep X on the MSB ($2^2$) input, or the minterm numbers change.
- A shared minterm (here 7) is wired to both OR gates.

## 2.5 Encoder — Octal-to-Binary (8-to-3)

### In simple words

An **encoder** does the **opposite** of a decoder. Think of a calculator keypad: you press one key (say 5), and the circuit sends out its binary code (101). Many input lines, only **one** of them is pressed, and the output is the binary number of that line.

### Definition (exam-ready)

An **encoder** is a combinational circuit that performs the inverse of a decoder. It has $2^n$ input lines and n output lines; **only one input is 1 (active) at a time**, and the outputs give the binary code of that active input. An **octal-to-binary (8-to-3) encoder** has 8 inputs $E_0$–$E_7$ (one per octal digit) and 3 outputs $A_2A_1A_0$.

### How it works

| $E_7$ | $E_6$ | $E_5$ | $E_4$ | $E_3$ | $E_2$ | $E_1$ | $E_0$ | $A_2$ | $A_1$ | $A_0$ | Code |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 2 |
| 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 3 |
| 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 4 |
| 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 5 |
| 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 6 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 7 |

Only these 8 rows are **valid** (exactly one input is 1). With 8 input variables a K-map is not practical, so we read the expressions straight from the table:

1. $A_0$ is 1 for codes 1, 3, 5, 7 → $A_0 = E_1 + E_3 + E_5 + E_7$
2. $A_1$ is 1 for codes 2, 3, 6, 7 → $A_1 = E_2 + E_3 + E_6 + E_7$
3. $A_2$ is 1 for codes 4, 5, 6, 7 → $A_2 = E_4 + E_5 + E_6 + E_7$

So the encoder is just **three 4-input OR gates**. $E_0$ is not connected to any gate (code 000 needs no 1 anywhere).

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 300" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><text x="30" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">0</tspan></text><polyline points="30,30 30,50" stroke="#101828" stroke-width="1.6" fill="none"/><text x="55" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">1</tspan></text><polyline points="55,30 55,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="80" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">2</tspan></text><polyline points="80,30 80,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="105" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">3</tspan></text><polyline points="105,30 105,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="130" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">4</tspan></text><polyline points="130,30 130,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">5</tspan></text><polyline points="155,30 155,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="180" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">6</tspan></text><polyline points="180,30 180,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="205" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">7</tspan></text><polyline points="205,30 205,285" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="55,51 274.5,51" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="55" cy="51" r="2.5" fill="#101828"/><polyline points="105,63 278.5,63" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="63" r="2.5" fill="#101828"/><polyline points="155,75 278.5,75" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="155" cy="75" r="2.5" fill="#101828"/><polyline points="205,87 274.5,87" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="205" cy="87" r="2.5" fill="#101828"/><path d="M 270 45 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="330.8,69 345,69" stroke="#101828" stroke-width="1.6" fill="none"/><text x="349" y="73" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="80,131 274.5,131" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="80" cy="131" r="2.5" fill="#101828"/><polyline points="105,143 278.5,143" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="143" r="2.5" fill="#101828"/><polyline points="180,155 278.5,155" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="180" cy="155" r="2.5" fill="#101828"/><polyline points="205,167 274.5,167" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="205" cy="167" r="2.5" fill="#101828"/><path d="M 270 125 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="330.8,149 345,149" stroke="#101828" stroke-width="1.6" fill="none"/><text x="349" y="153" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="130,211 274.5,211" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="130" cy="211" r="2.5" fill="#101828"/><polyline points="155,223 278.5,223" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="155" cy="223" r="2.5" fill="#101828"/><polyline points="180,235 278.5,235" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="180" cy="235" r="2.5" fill="#101828"/><polyline points="205,247 274.5,247" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="205" cy="247" r="2.5" fill="#101828"/><path d="M 270 205 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="330.8,229 345,229" stroke="#101828" stroke-width="1.6" fill="none"/><text x="349" y="233" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">2</tspan></text></svg>
```

*Figure: Octal-to-binary (8-to-3) encoder made with three 4-input OR gates. $E_0$ is not connected.*

**Major limitations of an ordinary encoder:**

1. **Exactly one input must be active.** If two inputs are 1 together, the output is wrong. Example: $E_3 = E_6 = 1$ gives $A_2A_1A_0 = 111$ (= 7), which is neither 3 nor 6.
2. **All-zero ambiguity.** Output 000 appears in two cases: when **$E_0 = 1$**, and when **no input is 1**. The output cannot tell these apart.

Solutions: (1) use a **priority encoder**, which outputs the code of the highest-priority active input; (2) add a **valid output V** that is 0 when no input is active (topic 2.6).

### Remember

- Encoder: $2^n$ inputs → n outputs; reverse of a decoder.
- $A_0 = E_1+E_3+E_5+E_7$, $A_1 = E_2+E_3+E_6+E_7$, $A_2 = E_4+E_5+E_6+E_7$.
- Built with 3 OR gates (4-input each); $E_0$ is unused.
- $E_3 = E_6 = 1$ → wrong output 111.
- 000 can mean "$E_0$ active" or "nothing active".

## 2.6 Priority Encoder (4-to-2)

### In simple words

In a quiz contest, if two students press the buzzer together, the judge must decide who goes first. A **priority encoder** has such a rule: **the input with the higher number wins**. It also has a **valid light V**: V = 1 means "someone pressed", V = 0 means "nobody pressed". This fixes both problems of the ordinary encoder.

### Definition (exam-ready)

A **priority encoder** is an encoder that, when more than one input is 1, outputs the binary code of the input with the **highest priority** (here, the highest subscript). It also has a **valid output V**, which is 1 when at least one input is 1 and 0 when all inputs are 0. A 4-to-2 priority encoder has inputs $E_3$–$E_0$ ($E_3$ highest priority) and outputs $A_1$, $A_0$ and V.

### How it works

Full truth table (16 rows):

| $E_3$ | $E_2$ | $E_1$ | $E_0$ | $A_1$ | $A_0$ | V |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | X | X | 0 |
| 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 |
| 0 | 0 | 1 | 1 | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 0 | 1 | 1 | 0 | 1 | 0 | 1 |
| 0 | 1 | 1 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 1 | 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| 1 | 1 | 0 | 0 | 1 | 1 | 1 |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 |
| 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Compact table (X on the input side = "0 or 1, does not matter"):

| Row | $E_3$ | $E_2$ | $E_1$ | $E_0$ | $A_1$ | $A_0$ | V | Covers |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | X | X | 0 | 1 combination (invalid input) |
| 2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 |
| 3 | 0 | 0 | 1 | X | 0 | 1 | 1 | 2 |
| 4 | 0 | 1 | X | X | 1 | 0 | 1 | 4 |
| 5 | 1 | X | X | X | 1 | 1 | 1 | 8 |

1 + 1 + 2 + 4 + 8 = 16, so the 5 rows cover all 16 combinations.

**K-map for $A_1$** (rows $E_3E_2$, columns $E_1E_0$):

| $E_3E_2$ ↓ $E_1E_0$ → | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | X | 0 | 0 | 0 |
| 01 | 1 | 1 | 1 | 1 |
| 11 | 1 | 1 | 1 | 1 |
| 10 | 1 | 1 | 1 | 1 |

Groups: rows 11 + 10 (an 8-cell group) → $E_3$; rows 01 + 11 (an 8-cell group) → $E_2$. So $A_1 = E_3 + E_2$.

**K-map for $A_0$:**

| $E_3E_2$ ↓ $E_1E_0$ → | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | X | 0 | 1 | 1 |
| 01 | 0 | 0 | 0 | 0 |
| 11 | 1 | 1 | 1 | 1 |
| 10 | 1 | 1 | 1 | 1 |

Groups: rows 11 + 10 (8 cells) → $E_3$; columns 11 + 10 in rows 00 and 10 (a 4-cell group that wraps from the top row to the bottom row) → $E_1\overline{E_2}$. So $A_0 = E_3 + E_1\overline{E_2}$.

⚠️ **PDF correction:** Figure 12 labels this second result "$A_2$". A 4-to-2 encoder has no $A_2$; it is **$A_0$**.

**Valid bit:** V = 0 only when all inputs are 0, so $V = E_3 + E_2 + E_1 + E_0$.

The don't-care cell (0000) is taken as 0 in both maps; it does not matter because V = 0 marks that case as invalid.

Circuit: one 4-input OR gate for V, one 2-input OR gate for $A_1$, and for $A_0$ a NOT gate on $E_2$, an AND gate making $E_1\overline{E_2}$, and a 2-input OR gate with $E_3$.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 330" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><text x="6" y="30" font-size="12" text-anchor="start" fill="#101828">E<tspan font-size="9" dy="3">3</tspan></text><polyline points="26,26 40,26 40,320" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="56" font-size="12" text-anchor="start" fill="#101828">E<tspan font-size="9" dy="3">2</tspan></text><polyline points="26,52 70,52 70,320" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="82" font-size="12" text-anchor="start" fill="#101828">E<tspan font-size="9" dy="3">1</tspan></text><polyline points="26,78 140,78 140,320" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="108" font-size="12" text-anchor="start" fill="#101828">E<tspan font-size="9" dy="3">0</tspan></text><polyline points="26,104 165,104 165,162" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="40,121 289.5,121" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="121" r="2.5" fill="#101828"/><polyline points="70,133 293.5,133" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="70" cy="133" r="2.5" fill="#101828"/><polyline points="140,145 293.5,145" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="140" cy="145" r="2.5" fill="#101828"/><polyline points="165,157 289.5,157" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="165" cy="157" r="2.5" fill="#101828"/><path d="M 285 115 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="345.8,139 350,139" stroke="#101828" stroke-width="1.6" fill="none"/><text x="354" y="143" font-size="12" text-anchor="start" fill="#101828">V</text><polyline points="40,193 289.9,193" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="193" r="2.5" fill="#101828"/><polyline points="70,207 289.9,207" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="70" cy="207" r="2.5" fill="#101828"/><path d="M 285 185 q10 15 0 30 q24 0 38 -15 q-14 -15 -38 -15 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="323,200 350,200" stroke="#101828" stroke-width="1.6" fill="none"/><text x="354" y="204" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><circle cx="70" cy="235" r="2.5" fill="#101828"/><polyline points="70,235 85,235" stroke="#101828" stroke-width="1.6" fill="none"/><path d="M 85 224 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="110" cy="235" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><text x="118" y="229" font-size="10" text-anchor="start" fill="#101828">E<tspan font-size="9" dy="3">2</tspan><tspan dy="-3">′</tspan></text><polyline points="113,235 180,235 180,260 195,260" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="140,274 195,274" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="140" cy="274" r="2.5" fill="#101828"/><path d="M 195 252 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="40,300 262,300 262,263 289.9,263" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="300" r="2.5" fill="#101828"/><polyline points="228,267 289.9,267" stroke="#101828" stroke-width="1.6" fill="none"/><path d="M 285 255 q10 15 0 30 q24 0 38 -15 q-14 -15 -38 -15 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="323,270 350,270" stroke="#101828" stroke-width="1.6" fill="none"/><text x="354" y="274" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text></svg>
```

*Figure: 4-to-2 priority encoder: $A_1 = E_3 + E_2$, $A_0 = E_3 + E_1\overline{E_2}$, $V = E_3 + E_2 + E_1 + E_0$.*

Example: $E_3E_2E_1E_0 = 0110$ → $E_2$ is the highest active input → $A_1A_0 = 10$, V = 1.

### Remember

- Higher subscript = higher priority; $E_3$ beats everything.
- $A_1 = E_3 + E_2$, $A_0 = E_3 + E_1\overline{E_2}$, $V = E_3+E_2+E_1+E_0$.
- V = 0 means "no input active" → $A_1A_0$ are don't cares.
- Compact table: 5 rows covering 1 + 1 + 2 + 4 + 8 = 16 combinations.
- The PDF's "A2" in Figure 12 is really $A_0$.
