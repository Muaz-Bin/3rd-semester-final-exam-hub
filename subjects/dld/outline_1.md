# BLOCK 1 (Part 1, Combinational): Multiplexer and Demultiplexer

## 1.1 Multiplexer — Principle and Basics

### In simple words

Think of a **TV remote**. Many channels reach your TV through one cable, but the screen shows only **one** channel at a time. The number you press decides which one. A **multiplexer (MUX)** does the same with digital signals: many data inputs come in, but only **one** of them goes to the single output, and the **select lines** (the "channel number") decide which one.

**Multiplexing simply means sharing.** Many sources share one wire. That saves wires and money, especially when data must travel a long distance. At the far end, a **demultiplexer (DEMUX)** does the opposite job: it takes the data from the one wire and sends it out to the right destination.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 170" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enoutline_11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="70" y="30" width="70" height="110" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="105" y="89" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<rect x="240" y="30" width="70" height="110" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="275" y="89" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">DEMUX</text>
<path d="M25 48 L70 48" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_11)"/>
<text x="5" y="52" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M310 48 L352 48" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_11)"/>
<text x="356" y="52" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">0</tspan></text>
<path d="M25 73 L70 73" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_11)"/>
<text x="5" y="77" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M310 73 L352 73" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_11)"/>
<text x="356" y="77" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">1</tspan></text>
<path d="M25 98 L70 98" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_11)"/>
<text x="5" y="102" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M310 98 L352 98" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_11)"/>
<text x="356" y="102" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">2</tspan></text>
<path d="M25 123 L70 123" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_11)"/>
<text x="5" y="127" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M310 123 L352 123" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_11)"/>
<text x="356" y="127" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">3</tspan></text>
<path d="M140 85 L240 85" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_11)"/>
<text x="190" y="77" font-size="11" text-anchor="middle" fill="#101828">one shared line</text>
<path d="M105 165 L105 141" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_11)"/>
<path d="M275 165 L275 141" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_11)"/>
<text x="105" y="22" font-size="11" text-anchor="middle" fill="#101828">Select lines</text>
<text x="275" y="22" font-size="11" text-anchor="middle" fill="#101828">Select lines</text>
<text x="190" y="160" font-size="12" text-anchor="middle" fill="#101828">S</text>
<path d="M180 156 L112 156" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M200 156 L268 156" stroke="#101828" stroke-width="1.6" fill="none"/>
</svg>
```

*Figure: Principle of multiplexing — many inputs share one line (MUX), and the DEMUX distributes the data back to many outputs. The select lines S decide the route.*

Examples from daily life: cable TV (many channels on one cable), many computers sharing one printer, many sensors sharing one ADC in a microcontroller, and telephone exchanges.

### Definition (exam-ready)

⭐ A **multiplexer (MUX)** is a **combinational logic circuit** that has **many data inputs ($n$), $m$ select lines and one output**. It connects **one** of the data inputs to the output; which input is connected depends on the binary code applied to the select lines.

It is also called a **data selector** (or router), because it accepts several data inputs and allows **only one of them at a time** to get through to the output. It works **many-to-one**.

Relation between data inputs and select lines:

$$2^m = n$$

where $m$ = number of select lines and $n$ = number of data inputs. So a MUX is also called a **$2^m$-to-1 line** circuit.

### How it works

**1. MUX as a rotary (multi-position) switch.** A MUX is the electronic (semiconductor) version of a rotary switch. The switch arm can touch only one contact at a time. In a real MUX there is no moving part: the select code does the job of turning the knob.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 200" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enoutline_12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="80" y="20" width="200" height="140" rx="10" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<path d="M30 45 L140 45" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="8" y="49" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<circle cx="144" cy="45" r="4" fill="#fff" stroke="#101828" stroke-width="1.6"/>
<path d="M30 75 L140 75" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="8" y="79" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<circle cx="144" cy="75" r="4" fill="#fff" stroke="#101828" stroke-width="1.6"/>
<path d="M30 105 L140 105" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="8" y="109" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<circle cx="144" cy="105" r="4" fill="#fff" stroke="#101828" stroke-width="1.6"/>
<path d="M30 135 L140 135" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="8" y="139" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<circle cx="144" cy="135" r="4" fill="#fff" stroke="#101828" stroke-width="1.6"/>
<circle cx="230" cy="90" r="4" fill="#101828"/>
<path d="M230 90 L148 103" stroke="#dc2626" stroke-width="3" fill="none"/>
<path d="M230 90 L340 90" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_12)"/>
<text x="352" y="94" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
<path d="M195 195 L195 161" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_12)"/>
<text x="205" y="190" font-size="12" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<text x="228" y="190" font-size="12" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<text x="270" y="190" font-size="11" text-anchor="start" fill="#101828">= 10 → D2</text>
</svg>
```

*Figure: A 4-to-1 MUX works like a rotary switch. Here $S_1S_0 = 10$, so the arm connects $D_2$ to the output Y.*

**2. Types of multiplexer.** We name a MUX by "inputs-to-1":

| Type | Data inputs ($n$) | Select lines ($m$) | Select lines used |
|---|---|---|---|
| 2-to-1 | 2 ($D_0, D_1$) | 1 | $S_0$ |
| 4-to-1 | 4 ($D_0$–$D_3$) | 2 | $S_1, S_0$ |
| 8-to-1 | 8 ($D_0$–$D_7$) | 3 | $S_2, S_1, S_0$ |
| 16-to-1 | 16 ($D_0$–$D_{15}$) | 4 | $S_3, S_2, S_1, S_0$ |

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 190" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enoutline_13" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="50" y="45" width="65" height="80" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="82.5" y="81" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2-to-1</text>
<text x="82.5" y="97" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M20 71.6667 L50 71.6667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_13)"/>
<text x="18" y="75.6667" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M20 98.3333 L50 98.3333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_13)"/>
<text x="18" y="102.333" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M82.5 151 L82.5 125" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_13)"/>
<text x="82.5" y="163" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M115 85 L145 85" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_13)"/>
<text x="149" y="89" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
<rect x="240" y="20" width="70" height="120" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="275" y="76" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">4-to-1</text>
<text x="275" y="92" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M210 44 L240 44" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_13)"/>
<text x="208" y="48" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M210 68 L240 68" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_13)"/>
<text x="208" y="72" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M210 92 L240 92" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_13)"/>
<text x="208" y="96" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M210 116 L240 116" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_13)"/>
<text x="208" y="120" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M263.333 166 L263.333 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_13)"/>
<text x="263.333" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M286.667 166 L286.667 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_13)"/>
<text x="286.667" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M310 80 L340 80" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_13)"/>
<text x="344" y="84" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
</svg>
```

*Figure: Logic symbols of a 2-to-1 and a 4-to-1 multiplexer.*

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 290" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enoutline_14" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="90" y="15" width="85" height="220" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="132.5" y="121" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">8-to-1</text>
<text x="132.5" y="137" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M60 39.4444 L90 39.4444" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_14)"/>
<text x="58" y="43.4444" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M60 63.8889 L90 63.8889" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_14)"/>
<text x="58" y="67.8889" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M60 88.3333 L90 88.3333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_14)"/>
<text x="58" y="92.3333" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M60 112.778 L90 112.778" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_14)"/>
<text x="58" y="116.778" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M60 137.222 L90 137.222" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_14)"/>
<text x="58" y="141.222" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">4</tspan></text>
<path d="M60 161.667 L90 161.667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_14)"/>
<text x="58" y="165.667" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">5</tspan></text>
<path d="M60 186.111 L90 186.111" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_14)"/>
<text x="58" y="190.111" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">6</tspan></text>
<path d="M60 210.556 L90 210.556" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_14)"/>
<text x="58" y="214.556" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">7</tspan></text>
<path d="M111.25 261 L111.25 235" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_14)"/>
<text x="111.25" y="273" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">2</tspan></text>
<path d="M132.5 261 L132.5 235" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_14)"/>
<text x="132.5" y="273" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M153.75 261 L153.75 235" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_14)"/>
<text x="153.75" y="273" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M175 125 L205 125" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_14)"/>
<text x="209" y="129" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
</svg>
```

*Figure: Logic symbol of an 8-to-1 multiplexer. A 16-to-1 MUX looks the same with $D_0$–$D_{15}$ and four select lines $S_3$–$S_0$.*

**3. How to read the select code.** Read the select lines as a binary number (the highest S is the MSB). If the number is $k$, then output $Y = D_k$. Example: in an 8-to-1 MUX, $S_2S_1S_0 = 101 = 5$, so $Y = D_5$.

### Remember

- MUX = **many inputs → one output**, "data selector", "many-to-one".
- $2^m = n$: 1 select line → 2 inputs, 2 → 4, 3 → 8, 4 → 16.
- Select code (binary) = number of the input that reaches Y.
- A MUX is a **combinational** circuit: no memory, no clock.
- Do not confuse: the **select lines** choose, the **data inputs** carry the information.

## 1.2 2-to-1 Multiplexer

### In simple words

The smallest MUX has just **two** data inputs, $D_0$ and $D_1$, and **one** select line $S_0$. It is like a two-way switch: when $S_0 = 0$ the output copies $D_0$, and when $S_0 = 1$ the output copies $D_1$.

### Definition (exam-ready)

⭐ A **2-to-1 multiplexer** is a combinational circuit with **two data inputs** ($D_0$, $D_1$), **one select line** ($S_0$) and **one output** (Y). When $S_0 = 0$, $Y = D_0$; when $S_0 = 1$, $Y = D_1$. Its Boolean expression is $Y = \overline{S_0}D_0 + S_0D_1$.

### How it works

**Step 1 — Logic symbol.**

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 250 150" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enoutline_15" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="80" y="20" width="80" height="80" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="120" y="56" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2-to-1</text>
<text x="120" y="72" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M50 46.6667 L80 46.6667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_15)"/>
<text x="48" y="50.6667" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M50 73.3333 L80 73.3333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_15)"/>
<text x="48" y="77.3333" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M120 126 L120 100" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_15)"/>
<text x="120" y="138" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M160 60 L190 60" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_15)"/>
<text x="194" y="64" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
</svg>
```

*Figure: Logic symbol of a 2-to-1 multiplexer.*

**Step 2 — Function table** (short form):

| Select input $S_0$ | Output Y |
|---|---|
| 0 | $D_0$ |
| 1 | $D_1$ |

**Step 3 — Full truth table.** Inputs are $S_0$, $D_1$, $D_0$ (3 variables → 8 rows). Look: in the top half Y copies $D_0$; in the bottom half Y copies $D_1$.

| $S_0$ | $D_1$ | $D_0$ | Y |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 |

So $Y = \sum m(1, 3, 6, 7)$.

**Step 4 — K-map.** Rows = $S_0$, columns = $D_1D_0$ in Gray-code order (00, 01, 11, 10).

| $S_0$ ↓ / $D_1D_0$ → | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 | 0 | **1** (m1) | **1** (m3) | 0 |
| 1 | 0 | 0 | **1** (m7) | **1** (m6) |

- **Pair 1** (row $S_0 = 0$, columns 01 and 11): $D_1$ changes, so it drops out → $\overline{S_0}D_0$.
- **Pair 2** (row $S_0 = 1$, columns 11 and 10): $D_0$ changes, so it drops out → $S_0D_1$.

$$Y = \overline{S_0}D_0 + S_0D_1$$

⚠️ The PDF prints this as "Y = S0 D0 + S0 D1" because the bar over the first $S_0$ was lost. The first term must have $\overline{S_0}$.

**Step 5 — Logic diagram.** One NOT gate makes $\overline{S_0}$, two 2-input AND gates make the two product terms, and one OR gate adds them.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 200" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enoutline_16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<path d="M200 40 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M200 130 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M30 48 L200 48" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="8" y="52" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M30 152 L200 152" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="8" y="156" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M30 100 L60 100" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="8" y="104" font-size="12" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<circle cx="60" cy="100" r="2.5" fill="#101828"/>
<path d="M60 100 L60 62 L100 62" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M100 51 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<circle cx="125" cy="62" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M128 62 L200 62" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="160" y="58" font-size="11" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<line x1="160" y1="48" x2="172.32" y2="48" stroke="#101828" stroke-width="1.2"/>
<path d="M60 100 L60 138 L200 138" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="160" y="134" font-size="11" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M270 85 q10 15 0 30 q24 0 38 -15 q-14 -15 -38 -15 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M233 55 L250 55 L250 92 L273.6 92" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M233 145 L250 145 L250 108 L273.6 108" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M308 100 L350 100" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="354" y="104" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
<text x="205" y="30" font-size="10" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<line x1="205" y1="21" x2="216.7" y2="21" stroke="#101828" stroke-width="1.2"/>
<text x="222" y="30" font-size="10" text-anchor="start" fill="#101828">D</text>
<text x="229" y="33" font-size="8" fill="#101828">0</text>
<text x="205" y="178" font-size="10" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<text x="222" y="178" font-size="10" text-anchor="start" fill="#101828">D</text>
<text x="229" y="181" font-size="8" fill="#101828">1</text>
</svg>
```

*Figure: Logic diagram of a 2-to-1 multiplexer: 1 NOT, 2 AND and 1 OR gate.*

How it selects: if $S_0 = 0$, the top AND gate gets $\overline{S_0} = 1$, so it passes $D_0$; the bottom AND gate gets $S_0 = 0$, so its output is 0. The OR gate then gives $Y = D_0$. If $S_0 = 1$ the roles swap and $Y = D_1$.

### Remember

- $Y = \overline{S_0}D_0 + S_0D_1$ (the bar is on the $S_0$ that goes with $D_0$).
- Gates: **1 NOT + 2 AND + 1 OR**.
- The K-map has 3 variables ($S_0, D_1, D_0$) and two pairs.
- An AND gate works like a "gate keeper": a 1 on the select side opens it, a 0 closes it.

## 1.3 4-to-1 Multiplexer and Enable Input

### In simple words

Now there are **four** data inputs, so we need **two** select lines ($2^2 = 4$). The two select bits $S_1S_0$ form a 2-bit number 0, 1, 2 or 3, and that number tells which input reaches the output. It is like a 4-position knob.

### Definition (exam-ready)

⭐ A **4-to-1 multiplexer** has **four data inputs** ($D_0$–$D_3$), **two select lines** ($S_1$ = MSB, $S_0$ = LSB) and **one output** Y. The 2-bit select code $S_1S_0$ connects the matching input to the output: 00 → $D_0$, 01 → $D_1$, 10 → $D_2$, 11 → $D_3$.

### How it works

**Step 1 — Logic symbol.**

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 200" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enoutline_17" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="80" y="20" width="85" height="120" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="122.5" y="76" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">4-to-1</text>
<text x="122.5" y="92" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M50 44 L80 44" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_17)"/>
<text x="48" y="48" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M50 68 L80 68" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_17)"/>
<text x="48" y="72" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M50 92 L80 92" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_17)"/>
<text x="48" y="96" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M50 116 L80 116" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_17)"/>
<text x="48" y="120" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M108.333 166 L108.333 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_17)"/>
<text x="108.333" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M136.667 166 L136.667 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_17)"/>
<text x="136.667" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M165 80 L195 80" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_17)"/>
<text x="199" y="84" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
</svg>
```

*Figure: Logic symbol of a 4-to-1 multiplexer.*

**Step 2 — Function table.**

| $S_1$ | $S_0$ | Output Y |
|---|---|---|
| 0 | 0 | $D_0$ |
| 0 | 1 | $D_1$ |
| 1 | 0 | $D_2$ |
| 1 | 1 | $D_3$ |

**Step 3 — Boolean expression (SOP).** Each row gives one product term: the select bits (with a bar if the bit is 0) ANDed with that row's data input.

$$Y = \overline{S_1}\,\overline{S_0}D_0 + \overline{S_1}S_0D_1 + S_1\overline{S_0}D_2 + S_1S_0D_3$$

**Step 4 — Logic diagram.** We need:

1. **2 NOT gates** to make $\overline{S_1}$ and $\overline{S_0}$.
2. **4 three-input AND gates**, one for each product term. Each AND gate gets one data input plus the correct form of $S_1$ and $S_0$.
3. **1 four-input OR gate** to add the four terms.

| AND gate | Inputs | Passes data when |
|---|---|---|
| 1 | $D_0$, $\overline{S_1}$, $\overline{S_0}$ | $S_1S_0 = 00$ |
| 2 | $D_1$, $\overline{S_1}$, $S_0$ | $S_1S_0 = 01$ |
| 3 | $D_2$, $S_1$, $\overline{S_0}$ | $S_1S_0 = 10$ |
| 4 | $D_3$, $S_1$, $S_0$ | $S_1S_0 = 11$ |

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 375" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enoutline_18" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<path d="M25 30 L116 30" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="5" y="34" font-size="12" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<circle cx="100" cy="30" r="2.5" fill="#101828"/>
<path d="M116 19 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<circle cx="141" cy="30" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M144 30 L140 30 L140 185" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M25 60 L196 60" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="5" y="64" font-size="12" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<circle cx="180" cy="60" r="2.5" fill="#101828"/>
<path d="M196 49 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<circle cx="221" cy="60" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M224 60 L220 60 L220 274" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M100 30 L100 345" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M180 60 L180 354" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="104" y="80" font-size="10" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<text x="144" y="80" font-size="10" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<line x1="144" y1="71" x2="155.7" y2="71" stroke="#101828" stroke-width="1.2"/>
<text x="184" y="80" font-size="10" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<text x="224" y="80" font-size="10" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<line x1="224" y1="71" x2="235.7" y2="71" stroke="#101828" stroke-width="1.2"/>
<path d="M255 90 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M140 105 L255 105" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="140" cy="105" r="2.5" fill="#101828"/>
<path d="M220 114 L255 114" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="220" cy="114" r="2.5" fill="#101828"/>
<path d="M25 96 L255 96" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="5" y="100" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M255 170 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M140 185 L255 185" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="140" cy="185" r="2.5" fill="#101828"/>
<path d="M180 194 L255 194" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="180" cy="194" r="2.5" fill="#101828"/>
<path d="M25 176 L255 176" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="5" y="180" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M255 250 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M100 265 L255 265" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="100" cy="265" r="2.5" fill="#101828"/>
<path d="M220 274 L255 274" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="220" cy="274" r="2.5" fill="#101828"/>
<path d="M25 256 L255 256" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="5" y="260" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M255 330 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M100 345 L255 345" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="100" cy="345" r="2.5" fill="#101828"/>
<path d="M180 354 L255 354" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="180" cy="354" r="2.5" fill="#101828"/>
<path d="M25 336 L255 336" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="5" y="340" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M318 185 q12.3 40 0 80 q24 0 38 -40 q-14 -40 -38 -40 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M288 105 L310 105 L310 197 L321.1 197" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M288 185 L300 185 L300 215 L323.8 215" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M288 265 L300 265 L300 235 L323.8 235" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M288 345 L310 345 L310 253 L321.1 253" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M356 225 L372 225" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="362" y="219" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
</svg>
```

*Figure: Logic diagram of a 4-to-1 multiplexer: 2 NOT, 4 three-input AND and 1 four-input OR gate. A dot means the wires are joined; crossing wires without a dot are not joined.*

For any select code, exactly **one** AND gate has both select inputs equal to 1, so only that gate passes its data. The other three give 0, and the OR gate outputs the chosen data.

**8-to-1 and 16-to-1.** Build them the same way. An 8-to-1 MUX needs 3 select lines, 8 four-input AND gates (data + 3 select bits) and an 8-input OR gate. A 16-to-1 MUX needs 4 select lines.

**Step 5 — Enable input.** Many MUX chips have an extra **enable (E)** input, also called a gating input. It works like an ON/OFF switch for the whole MUX. Here E is **active-HIGH**: E = 0 turns the MUX off (Y = 0 whatever the other inputs are), and E = 1 lets it work normally. In the circuit, E simply becomes one more input to every AND gate.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 220" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enoutline_19" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="80" y="50" width="85" height="120" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="122.5" y="106" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">4-to-1</text>
<text x="122.5" y="122" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M50 74 L80 74" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_19)"/>
<text x="48" y="78" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M50 98 L80 98" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_19)"/>
<text x="48" y="102" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M50 122 L80 122" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_19)"/>
<text x="48" y="126" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M50 146 L80 146" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_19)"/>
<text x="48" y="150" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M108.333 196 L108.333 170" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_19)"/>
<text x="108.333" y="208" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M136.667 196 L136.667 170" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_19)"/>
<text x="136.667" y="208" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M122.5 28 L122.5 50" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_19)"/>
<text x="122.5" y="24" font-size="11" text-anchor="middle" fill="#101828">Enable (E)</text>
<path d="M165 110 L195 110" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_19)"/>
<text x="199" y="114" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
</svg>
```

*Figure: 4-to-1 multiplexer with an active-HIGH enable input E.*

| E | $S_1$ | $S_0$ | Y |
|---|---|---|---|
| 0 | X | X | 0 (disabled) |
| 1 | 0 | 0 | $D_0$ |
| 1 | 0 | 1 | $D_1$ |
| 1 | 1 | 0 | $D_2$ |
| 1 | 1 | 1 | $D_3$ |

(X = "don't care": it can be 0 or 1.) With enable: $Y = E(\overline{S_1}\,\overline{S_0}D_0 + \overline{S_1}S_0D_1 + S_1\overline{S_0}D_2 + S_1S_0D_3)$.

### Remember

- 4 inputs → 2 select lines; $S_1$ is the MSB.
- Gates: **2 NOT + 4 AND (3-input) + 1 OR (4-input)**.
- Each AND term = select pattern of its row × its data input.
- Enable: E = 0 → Y = 0 (disabled); E = 1 → normal MUX.
- 8-to-1 needs 3 select lines; 16-to-1 needs 4.

## 1.4 Multiplexer ICs and Cascading

### In simple words

In practice we rarely build a MUX from separate gates. We buy a ready-made **IC** (a chip). But one chip has at most 16 inputs. If we need more inputs, we join small MUXes together like a **knock-out tournament**: the first round picks a winner from each small group, and the final round picks the overall winner. This joining is called **cascading** or **tree multiplexing**.

### Definition (exam-ready)

⭐ **Cascading of multiplexers** (tree multiplexing) is the method of building a **larger multiplexer from smaller ones**: the outputs of the first-stage MUXes go to the data inputs of a next-stage MUX. The lower select bits drive the first stage and the higher select bit(s) drive the last stage.

### How it works

**1. TTL multiplexer ICs** (available as MSI chips):

| IC number | Description | Output |
|---|---|---|
| 74150 | 16-to-1 MUX | Inverted input |
| 74151 | 8-to-1 MUX | Complementary outputs (Y and $\overline{Y}$) |
| 74152 | 8-to-1 MUX | Inverted input |
| 74153 | Dual 4-to-1 MUX | Same as input |
| 74157 | Quad 2-to-1 MUX | Same as input |
| 74158 | Quad 2-to-1 MUX | Inverted input |

("Dual" = two MUXes in one chip, "quad" = four. "Inverted input" means the output gives the complement of the selected input.)

**2. CMOS multiplexer ICs** (popular because they use very little power; many work both as MUX and DEMUX):

| IC number | Description |
|---|---|
| 4051 | 8-channel analog multiplexer/demultiplexer |
| 4052 | Dual 4-channel analog multiplexer/demultiplexer |
| 4053 | Triple 2-channel analog multiplexer/demultiplexer |
| 4067 | 16-channel multiplexer/demultiplexer |
| 4097 | Differential 8-channel analog multiplexer/demultiplexer |

**3. 4-to-1 MUX from three 2-to-1 MUXes.**

1. MUX 1 gets $D_0$, $D_1$; MUX 2 gets $D_2$, $D_3$. Both use the **same** select line $S_0$.
2. Their outputs go to MUX 3, whose select line is $S_1$.
3. $S_0$ picks "$D_0$ or $D_1$" and "$D_2$ or $D_3$"; then $S_1$ picks which of the two reaches Y.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 260" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enoutline_110" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="90" y="20" width="70" height="70" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="125" y="51" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2:1</text>
<text x="125" y="67" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M60 43.3333 L90 43.3333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_110)"/>
<text x="58" y="47.3333" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M60 66.6667 L90 66.6667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_110)"/>
<text x="58" y="70.6667" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M125 116 L125 90" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_110)"/>
<text x="125" y="128" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M160 55 L190 55" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_110)"/>
<rect x="90" y="150" width="70" height="70" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="125" y="181" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2:1</text>
<text x="125" y="197" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M60 173.333 L90 173.333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_110)"/>
<text x="58" y="177.333" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M60 196.667 L90 196.667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_110)"/>
<text x="58" y="200.667" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M125 246 L125 220" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_110)"/>
<text x="125" y="258" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M160 185 L190 185" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_110)"/>
<rect x="250" y="85" width="70" height="70" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="285" y="116" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2:1</text>
<text x="285" y="132" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M220 108.333 L250 108.333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_110)"/>
<path d="M220 131.667 L250 131.667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_110)"/>
<path d="M285 181 L285 155" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_110)"/>
<text x="285" y="193" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M320 120 L350 120" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_110)"/>
<text x="354" y="124" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
<path d="M190 55 L215 55 L215 108.333 L220 108.333" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M190 185 L215 185 L215 131.667 L220 131.667" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="196" y="48" font-size="10" text-anchor="start" fill="#101828">D0 or D1</text>
<text x="196" y="204" font-size="10" text-anchor="start" fill="#101828">D2 or D3</text>
</svg>
```

*Figure: 4-to-1 multiplexer made from three 2-to-1 multiplexers. $S_0$ goes to both first-stage MUXes; $S_1$ goes to the last one.*

⚠️ The PDF caption says "using two 2 to 1 multiplexer", but its drawing (and the correct answer) uses **three** 2-to-1 MUXes.

| $S_1$ | $S_0$ | MUX 1 out | MUX 2 out | Y |
|---|---|---|---|---|
| 0 | 0 | $D_0$ | $D_2$ | $D_0$ |
| 0 | 1 | $D_1$ | $D_3$ | $D_1$ |
| 1 | 0 | $D_0$ | $D_2$ | $D_2$ |
| 1 | 1 | $D_1$ | $D_3$ | $D_3$ |

**4. 8-to-1 MUX from two 4-to-1 MUXes and one 2-to-1 MUX.**

1. The upper 4-to-1 MUX gets $D_0$–$D_3$; the lower one gets $D_4$–$D_7$. Both use $S_1S_0$.
2. Their outputs go to a 2-to-1 MUX controlled by $S_2$ (the MSB).
3. $S_2 = 0$ → the answer comes from the upper MUX ($D_0$–$D_3$); $S_2 = 1$ → from the lower MUX ($D_4$–$D_7$).

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 336" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enoutline_111" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="80" y="40" width="75" height="110" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="117.5" y="91" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">4:1</text>
<text x="117.5" y="107" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M50 62 L80 62" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<text x="48" y="66" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M50 84 L80 84" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<text x="48" y="88" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M50 106 L80 106" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<text x="48" y="110" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M50 128 L80 128" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<text x="48" y="132" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M105 14 L105 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<text x="105" y="10" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M130 14 L130 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<text x="130" y="10" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M155 95 L185 95" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<rect x="80" y="180" width="75" height="110" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="117.5" y="231" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">4:1</text>
<text x="117.5" y="247" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M50 202 L80 202" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<text x="48" y="206" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">4</tspan></text>
<path d="M50 224 L80 224" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<text x="48" y="228" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">5</tspan></text>
<path d="M50 246 L80 246" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<text x="48" y="250" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">6</tspan></text>
<path d="M50 268 L80 268" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<text x="48" y="272" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">7</tspan></text>
<path d="M105 316 L105 290" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<text x="105" y="328" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M130 316 L130 290" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<text x="130" y="328" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M155 235 L185 235" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<rect x="260" y="125" width="65" height="80" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="292.5" y="161" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2:1</text>
<text x="292.5" y="177" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M230 151.667 L260 151.667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<path d="M230 178.333 L260 178.333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<path d="M292.5 231 L292.5 205" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<text x="292.5" y="243" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">2</tspan></text>
<path d="M325 165 L355 165" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_111)"/>
<text x="359" y="169" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
<path d="M185 95 L205 95 L205 151.667 L230 151.667" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M185 235 L205 235 L205 178.333 L230 178.333" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="160" y="88" font-size="10" text-anchor="start" fill="#101828">one of D0–D3</text>
<text x="160" y="254" font-size="10" text-anchor="start" fill="#101828">one of D4–D7</text>
</svg>
```

*Figure: 8-to-1 multiplexer made from two 4-to-1 multiplexers and one 2-to-1 multiplexer.*

| $S_2$ | $S_1$ | $S_0$ | Y |
|---|---|---|---|
| 0 | 0 | 0 | $D_0$ |
| 0 | 0 | 1 | $D_1$ |
| 0 | 1 | 0 | $D_2$ |
| 0 | 1 | 1 | $D_3$ |
| 1 | 0 | 0 | $D_4$ |
| 1 | 0 | 1 | $D_5$ |
| 1 | 1 | 0 | $D_6$ |
| 1 | 1 | 1 | $D_7$ |

### Remember

- 74151 = 8-to-1, 74150 = 16-to-1, 74153 = dual 4-to-1, 74157 = quad 2-to-1.
- CMOS 4051 = 8-channel analog MUX/DEMUX (low power).
- Cascading = "tournament": **low select bits → first stage, MSB → last stage**.
- 4-to-1 needs **three** 2-to-1 MUXes; 8-to-1 = two 4-to-1 + one 2-to-1.
- The same select line goes to all MUXes of one stage.

## 1.5 Applications and MUX as a Function Generator

### In simple words

Because a MUX can pick any input, it is very flexible. It can choose which counter is shown on a display, put registers onto a bus, or even **make any logic function**: just tie each data input to 1 or 0 according to the truth table, and use the variables as the select lines. Then the MUX "reads" the right answer from its inputs, like looking up an answer in a table.

### Definition (exam-ready)

⭐ **MUX as a function generator:** any Boolean function of $N$ variables can be made with one $2^N$-to-1 multiplexer. The variables go to the select lines; each data input $D_k$ is connected to **logic 1** if minterm $k$ is in the function and to **logic 0** if it is not. For this reason the multiplexer is called a **universal logic circuit** (it can generate any truth table).

### How it works

**1. Applications of multiplexers** (one line each):

1. **Data routing** — send the data of one chosen source to a destination, e.g. show the count of one of two BCD counters on a common 7-segment display (S = 0 → counter 1, S = 1 → counter 2).
2. **Data bussing** — connect one of several registers (Reg A, B, C, D) to the common data bus of a microprocessor, chosen by $S_1S_0$.
3. **Switch setting comparator** — an 8-to-1 MUX checks whether a 3-bit code matches one of 8 switch positions and gives an "equal" signal.
4. **Function generator** — make any Boolean function without designing a gate circuit (see below).
5. **Parallel-to-serial converter** — put the parallel bits on $D_0$–$D_7$ and count the select lines 000 → 111; the bits come out one after another on Y.
6. **Cable TV signal distribution** — many channels share one cable.
7. **Telephone network** — many calls share one line (time division multiplexing).
8. **Sharing a printer or other resources** — many computers use one printer.

A single MUX can replace several gate ICs, which saves board (PCB) space, wiring, design effort and cost.

**2. Procedure to make a function with a MUX** (for $N$ variables there are $2^{2^N}$ possible functions, and a MUX can make any of them):

1. Write the function in SOP form (as a list of minterms) and choose a MUX with $2^N$ inputs ($N$ = number of variables).
2. For each product term, find its decimal number; that is the data input to use.
3. Connect those data inputs to **logic 1** (+Vcc).
4. Connect all other data inputs to **logic 0** (ground).
5. Apply the variables to the select inputs (first variable = MSB).

**3. Example 1:** $f(A, B, C) = \overline{A}\,\overline{B}C + \overline{A}BC + A\overline{B}C = \sum m(1, 3, 5)$.

- 3 variables → 8-to-1 MUX; A → $S_2$, B → $S_1$, C → $S_0$.
- $D_1 = D_3 = D_5 = 1$; $D_0 = D_2 = D_4 = D_6 = D_7 = 0$.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 300" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enoutline_112" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="200" y="40" width="90" height="225" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="245" y="148.5" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">8-to-1</text>
<text x="245" y="164.5" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M40 30 L40 285" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M100 30 L100 285" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="40" y="22" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">Logic 1 (+Vcc)</text>
<text x="108" y="290" font-size="10" text-anchor="start" fill="#dc2626" font-weight="bold">Logic 0 (GND)</text>
<path d="M100 65 L200 65" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_112)"/>
<circle cx="100" cy="65" r="2.5" fill="#101828"/>
<text x="204" y="69" font-size="10" fill="#92400e">D0</text>
<text x="150" y="61" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M40 90 L200 90" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_112)"/>
<circle cx="40" cy="90" r="2.5" fill="#101828"/>
<text x="204" y="94" font-size="10" fill="#92400e">D1</text>
<text x="150" y="86" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M100 115 L200 115" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_112)"/>
<circle cx="100" cy="115" r="2.5" fill="#101828"/>
<text x="204" y="119" font-size="10" fill="#92400e">D2</text>
<text x="150" y="111" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M40 140 L200 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_112)"/>
<circle cx="40" cy="140" r="2.5" fill="#101828"/>
<text x="204" y="144" font-size="10" fill="#92400e">D3</text>
<text x="150" y="136" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M100 165 L200 165" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_112)"/>
<circle cx="100" cy="165" r="2.5" fill="#101828"/>
<text x="204" y="169" font-size="10" fill="#92400e">D4</text>
<text x="150" y="161" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M40 190 L200 190" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_112)"/>
<circle cx="40" cy="190" r="2.5" fill="#101828"/>
<text x="204" y="194" font-size="10" fill="#92400e">D5</text>
<text x="150" y="186" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M100 215 L200 215" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_112)"/>
<circle cx="100" cy="215" r="2.5" fill="#101828"/>
<text x="204" y="219" font-size="10" fill="#92400e">D6</text>
<text x="150" y="211" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M100 240 L200 240" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_112)"/>
<circle cx="100" cy="240" r="2.5" fill="#101828"/>
<text x="204" y="244" font-size="10" fill="#92400e">D7</text>
<text x="150" y="236" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M222.5 18 L222.5 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_112)"/>
<text x="222.5" y="14" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">A</text>
<path d="M245 18 L245 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_112)"/>
<text x="245" y="14" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">B</text>
<path d="M267.5 18 L267.5 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_112)"/>
<text x="267.5" y="14" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">C</text>
<text x="294" y="30" font-size="9" text-anchor="start" fill="#101828">(S2 S1 S0)</text>
<path d="M290 152.5 L330 152.5" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_112)"/>
<text x="334" y="156.5" font-size="12" text-anchor="start" fill="#101828" font-weight="bold">f</text>
</svg>
```

*Figure: $f(A,B,C) = \sum m(1,3,5)$ with an 8-to-1 MUX: $D_1, D_3, D_5$ go to logic 1, the rest to logic 0.*

**4. Example 2 — SUM of a full adder.** SUM = 1 when an odd number of inputs are 1.

| A | B | C | SUM | MUX input |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | $D_0 = 0$ |
| 0 | 0 | 1 | 1 | $D_1 = 1$ |
| 0 | 1 | 0 | 1 | $D_2 = 1$ |
| 0 | 1 | 1 | 0 | $D_3 = 0$ |
| 1 | 0 | 0 | 1 | $D_4 = 1$ |
| 1 | 0 | 1 | 0 | $D_5 = 0$ |
| 1 | 1 | 0 | 0 | $D_6 = 0$ |
| 1 | 1 | 1 | 1 | $D_7 = 1$ |

So $\text{SUM} = \sum m(1, 2, 4, 7) = A \oplus B \oplus C$: connect $D_1, D_2, D_4, D_7$ to 1 and $D_0, D_3, D_5, D_6$ to 0.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 300" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enoutline_113" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="200" y="40" width="90" height="225" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="245" y="148.5" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">8-to-1</text>
<text x="245" y="164.5" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M40 30 L40 285" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M100 30 L100 285" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="40" y="22" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">Logic 1 (+Vcc)</text>
<text x="108" y="290" font-size="10" text-anchor="start" fill="#dc2626" font-weight="bold">Logic 0 (GND)</text>
<path d="M100 65 L200 65" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_113)"/>
<circle cx="100" cy="65" r="2.5" fill="#101828"/>
<text x="204" y="69" font-size="10" fill="#92400e">D0</text>
<text x="150" y="61" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M40 90 L200 90" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_113)"/>
<circle cx="40" cy="90" r="2.5" fill="#101828"/>
<text x="204" y="94" font-size="10" fill="#92400e">D1</text>
<text x="150" y="86" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M40 115 L200 115" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_113)"/>
<circle cx="40" cy="115" r="2.5" fill="#101828"/>
<text x="204" y="119" font-size="10" fill="#92400e">D2</text>
<text x="150" y="111" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M100 140 L200 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_113)"/>
<circle cx="100" cy="140" r="2.5" fill="#101828"/>
<text x="204" y="144" font-size="10" fill="#92400e">D3</text>
<text x="150" y="136" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M40 165 L200 165" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_113)"/>
<circle cx="40" cy="165" r="2.5" fill="#101828"/>
<text x="204" y="169" font-size="10" fill="#92400e">D4</text>
<text x="150" y="161" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M100 190 L200 190" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_113)"/>
<circle cx="100" cy="190" r="2.5" fill="#101828"/>
<text x="204" y="194" font-size="10" fill="#92400e">D5</text>
<text x="150" y="186" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M100 215 L200 215" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_113)"/>
<circle cx="100" cy="215" r="2.5" fill="#101828"/>
<text x="204" y="219" font-size="10" fill="#92400e">D6</text>
<text x="150" y="211" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M40 240 L200 240" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_113)"/>
<circle cx="40" cy="240" r="2.5" fill="#101828"/>
<text x="204" y="244" font-size="10" fill="#92400e">D7</text>
<text x="150" y="236" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M222.5 18 L222.5 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_113)"/>
<text x="222.5" y="14" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">A</text>
<path d="M245 18 L245 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_113)"/>
<text x="245" y="14" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">B</text>
<path d="M267.5 18 L267.5 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_113)"/>
<text x="267.5" y="14" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">C</text>
<text x="294" y="30" font-size="9" text-anchor="start" fill="#101828">(S2 S1 S0)</text>
<path d="M290 152.5 L330 152.5" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_113)"/>
<text x="334" y="156.5" font-size="12" text-anchor="start" fill="#101828" font-weight="bold">SUM</text>
</svg>
```

*Figure: Full adder SUM with an 8-to-1 MUX. A, B, C are the select inputs; the output is SUM.*

### Remember

- Function generator: **minterm present → 1, absent → 0**; variables → select lines.
- MUX = **universal logic circuit** (can make any truth table).
- $f = \sum m(1,3,5)$: $D_1, D_3, D_5 = 1$. SUM $= \sum m(1,2,4,7)$: $D_1, D_2, D_4, D_7 = 1$.
- The first variable (A) is the MSB and goes to $S_2$.
- Key applications: data routing, bussing, comparator, function generator, parallel-to-serial.

## 1.6 Demultiplexer

### In simple words

A **demultiplexer (DEMUX)** is the opposite of a MUX. Think of a **postman**: one bag of letters comes in, and the address on each letter decides which house gets it. A DEMUX has **one data input** and **many outputs**; the select lines are the "address" that decides which output receives the data. All other outputs stay 0.

### Definition (exam-ready)

⭐ A **demultiplexer (DEMUX)** is a combinational circuit that takes data from **one input line** and sends it to **one of $n$ output lines**, chosen by **$m$ select lines**, where $2^m = n$. It works **one-to-many** and reverses the job of a multiplexer, so it is called a **data distributor** (or a $1$-to-$2^m$ line circuit).

### How it works

**Types:** 1-to-2 (1 select line), 1-to-4 (2), 1-to-8 (3), 1-to-16 (4). A DEMUX works like a reverse rotary switch: one input, the arm chooses one of many outputs.

**1. 1-to-2 DEMUX.** Input D, select $S_0$, outputs $Y_0$, $Y_1$.

| $S_0$ | $Y_0$ | $Y_1$ |
|---|---|---|
| 0 | D | 0 |
| 1 | 0 | D |

$$Y_0 = \overline{S_0}D, \quad Y_1 = S_0D$$

Circuit: 1 NOT gate + 2 two-input AND gates.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 210" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enoutline_114" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<path d="M220 40 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M220 130 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M24 190 L150 190 L150 152 L220 152" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="4" y="194" font-size="12" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<circle cx="40" cy="190" r="2.5" fill="#101828"/>
<path d="M40 190 L40 48 L110 48" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M110 37 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<circle cx="135" cy="48" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M138 48 L220 48" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="175" y="44" font-size="10" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<line x1="175" y1="35" x2="186.7" y2="35" stroke="#101828" stroke-width="1.2"/>
<path d="M64 100 L90 100" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="50" y="104" font-size="12" text-anchor="start" fill="#101828" font-weight="bold">D</text>
<circle cx="90" cy="100" r="2.5" fill="#101828"/>
<path d="M90 62 L90 138" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M90 62 L220 62" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M90 138 L220 138" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M253 55 L330 55" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="335" y="59" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">0</tspan></text>
<path d="M253 145 L330 145" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="335" y="149" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">1</tspan></text>
</svg>
```

*Figure: Logic diagram of a 1-to-2 demultiplexer.*

**2. 1-to-4 DEMUX.** Input D, select lines $S_1$ (MSB), $S_0$, outputs $Y_0$–$Y_3$.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 200" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enoutline_115" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="90" y="20" width="80" height="120" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="130" y="76" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">1-to-4</text>
<text x="130" y="92" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">DEMUX</text>
<path d="M40 80 L90 80" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_115)"/>
<text x="30" y="84" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">D</text>
<path d="M170 44 L200 44" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_115)"/>
<text x="204" y="48" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">0</tspan></text>
<path d="M170 68 L200 68" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_115)"/>
<text x="204" y="72" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">1</tspan></text>
<path d="M170 92 L200 92" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_115)"/>
<text x="204" y="96" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">2</tspan></text>
<path d="M170 116 L200 116" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_115)"/>
<text x="204" y="120" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">3</tspan></text>
<path d="M116.667 166 L116.667 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_115)"/>
<text x="116.667" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M143.333 166 L143.333 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enoutline_115)"/>
<text x="143.333" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
</svg>
```

*Figure: Logic symbol of a 1-to-4 demultiplexer.*

| $S_1$ | $S_0$ | $Y_0$ | $Y_1$ | $Y_2$ | $Y_3$ |
|---|---|---|---|---|---|
| 0 | 0 | D | 0 | 0 | 0 |
| 0 | 1 | 0 | D | 0 | 0 |
| 1 | 0 | 0 | 0 | D | 0 |
| 1 | 1 | 0 | 0 | 0 | D |

$$Y_0 = \overline{S_1}\,\overline{S_0}D, \quad Y_1 = \overline{S_1}S_0D, \quad Y_2 = S_1\overline{S_0}D, \quad Y_3 = S_1S_0D$$

Circuit: **2 NOT gates + 4 three-input AND gates** (no OR gate, because there are 4 separate outputs). Every AND gate gets D; the select pattern decides which one is open.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 375" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enoutline_116" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<path d="M25 30 L116 30" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="5" y="34" font-size="12" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<circle cx="100" cy="30" r="2.5" fill="#101828"/>
<path d="M116 19 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<circle cx="141" cy="30" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M144 30 L140 30 L140 185" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M25 60 L196 60" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="5" y="64" font-size="12" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<circle cx="180" cy="60" r="2.5" fill="#101828"/>
<path d="M196 49 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<circle cx="221" cy="60" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M224 60 L220 60 L220 274" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M100 30 L100 345" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M180 60 L180 354" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="104" y="80" font-size="10" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<text x="144" y="80" font-size="10" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<line x1="144" y1="71" x2="155.7" y2="71" stroke="#101828" stroke-width="1.2"/>
<text x="184" y="80" font-size="10" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<text x="224" y="80" font-size="10" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<line x1="224" y1="71" x2="235.7" y2="71" stroke="#101828" stroke-width="1.2"/>
<path d="M255 90 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M140 105 L255 105" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="140" cy="105" r="2.5" fill="#101828"/>
<path d="M220 114 L255 114" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="220" cy="114" r="2.5" fill="#101828"/>
<path d="M60 96 L255 96" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="60" cy="96" r="2.5" fill="#101828"/>
<path d="M255 170 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M140 185 L255 185" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="140" cy="185" r="2.5" fill="#101828"/>
<path d="M180 194 L255 194" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="180" cy="194" r="2.5" fill="#101828"/>
<path d="M60 176 L255 176" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="60" cy="176" r="2.5" fill="#101828"/>
<path d="M255 250 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M100 265 L255 265" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="100" cy="265" r="2.5" fill="#101828"/>
<path d="M220 274 L255 274" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="220" cy="274" r="2.5" fill="#101828"/>
<path d="M60 256 L255 256" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="60" cy="256" r="2.5" fill="#101828"/>
<path d="M255 330 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/>
<path d="M100 345 L255 345" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="100" cy="345" r="2.5" fill="#101828"/>
<path d="M180 354 L255 354" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="180" cy="354" r="2.5" fill="#101828"/>
<path d="M60 336 L255 336" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="60" cy="336" r="2.5" fill="#101828"/>
<path d="M25 120 L60 120" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M60 96 L60 336" stroke="#101828" stroke-width="1.6" fill="none"/>
<circle cx="60" cy="120" r="2.5" fill="#101828"/>
<text x="5" y="124" font-size="12" text-anchor="start" fill="#101828" font-weight="bold">D</text>
<text x="30" y="112" font-size="9" text-anchor="start" fill="#101828">Data input</text>
<path d="M288 105 L340 105" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="345" y="109" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">0</tspan></text>
<path d="M288 185 L340 185" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="345" y="189" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">1</tspan></text>
<path d="M288 265 L340 265" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="345" y="269" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">2</tspan></text>
<path d="M288 345 L340 345" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="345" y="349" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">3</tspan></text>
</svg>
```

*Figure: Logic diagram of a 1-to-4 demultiplexer: 2 NOT and 4 three-input AND gates.*

⚠️ The PDF writes "1 to42 demultiplexer" and labels this circuit "Figure 25"; it means the 1-to-4 DEMUX logic diagram.

**3. 1-to-8 and 1-to-16.** Same idea with 3 and 4 select lines (8 or 16 AND gates). If D is held at 1, the DEMUX acts as a **decoder** (exactly one output goes HIGH for each select code), which is why the ICs are called "demultiplexer/decoder".

**4. TTL DEMUX ICs:**

| IC number | Description | Output |
|---|---|---|
| 74138 | 1-to-8 DEMUX/decoder | Inverted input |
| 74139 | Dual 1-to-4 DEMUX/decoder | Inverted input |
| 74154 | 1-to-16 DEMUX/decoder | Same as input |
| 74155 | Dual 1-to-4 DEMUX/decoder | Complementary inputs |
| 74156 | Dual 1-to-4 DEMUX/decoder | Open collector, complementary inputs |
| 74159 | 1-to-16 DEMUX/decoder | Open collector, same as input |

CMOS chips (4051, 4052, 4053…) give MUX and DEMUX in one chip with low power.

**5. Applications of DEMUX:** data demultiplexing (sending shared-line data back to its destinations), clock demultiplexing, memory addressing (selecting one memory chip), four-phase clock generator, function generation, switch encoding, serial-to-parallel converter.

**6. MUX vs DEMUX:**

| Point | Multiplexer (MUX) | Demultiplexer (DEMUX) |
|---|---|---|
| Job | Many-to-one | One-to-many |
| Inputs / outputs | $n$ data inputs, 1 output | 1 data input, $n$ outputs |
| Other name | Data selector | Data distributor |
| Select lines | $m$, with $2^m = n$; choose the **input** | $m$, with $2^m = n$; choose the **output** |
| Gates (4-line version) | 4 AND + 1 OR + 2 NOT | 4 AND + 2 NOT (no OR) |
| Used at | Sending end (transmitter) | Receiving end (receiver) |
| Conversion | Parallel-to-serial | Serial-to-parallel |
| Example ICs | 74151, 74153, 74157 | 74138, 74139, 74154 |

### Remember

- DEMUX = **one input → one of many outputs**, "data distributor".
- 1-to-4: $Y_k$ = (select pattern of $k$) · D; e.g. $Y_2 = S_1\overline{S_0}D$.
- Unselected outputs are always 0.
- DEMUX with D = 1 works as a **decoder** (74138 = 3-to-8 decoder / 1-to-8 DEMUX).
- MUX at the sending end, DEMUX at the receiving end.
