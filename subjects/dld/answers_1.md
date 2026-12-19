## A1

**Definition.** A **multiplexer (MUX)** is a combinational logic circuit with **many data inputs**, a few **select lines** and **one output**. The binary code on the select lines connects **one** chosen data input to the output. It works **many-to-one**, like a rotary switch.

**Why "data selector"?** It accepts several data inputs but lets **only one of them** pass to the output at a time; the select lines *select* which data goes through. So it is called a data selector (or router).

**Relation:** if $n$ = number of data inputs and $m$ = number of select lines,

$$2^m = n$$

| Select lines $m$ | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Data inputs $n$ | 2 | 4 | 8 | 16 |

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 200" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enanswers_11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="80" y="20" width="85" height="120" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="122.5" y="76" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">4-to-1</text>
<text x="122.5" y="92" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M50 44 L80 44" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_11)"/>
<text x="48" y="48" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M50 68 L80 68" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_11)"/>
<text x="48" y="72" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M50 92 L80 92" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_11)"/>
<text x="48" y="96" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M50 116 L80 116" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_11)"/>
<text x="48" y="120" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M108.333 166 L108.333 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_11)"/>
<text x="108.333" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M136.667 166 L136.667 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_11)"/>
<text x="136.667" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M165 80 L195 80" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_11)"/>
<text x="199" y="84" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
</svg>
```

*Figure: A 4-to-1 MUX: $n = 4$ data inputs need $m = 2$ select lines.*

## A2

**Logic symbol.**

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 250 150" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enanswers_12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="80" y="20" width="80" height="80" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="120" y="56" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2-to-1</text>
<text x="120" y="72" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M50 46.6667 L80 46.6667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_12)"/>
<text x="48" y="50.6667" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M50 73.3333 L80 73.3333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_12)"/>
<text x="48" y="77.3333" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M120 126 L120 100" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_12)"/>
<text x="120" y="138" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M160 60 L190 60" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_12)"/>
<text x="194" y="64" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
</svg>
```

*Figure: Logic symbol of a 2-to-1 multiplexer.*

**Function table:** $S_0 = 0 \Rightarrow Y = D_0$; $S_0 = 1 \Rightarrow Y = D_1$.

**Truth table** (inputs $S_0$, $D_1$, $D_0$):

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

$Y = \sum m(1, 3, 6, 7)$.

**K-map** (rows $S_0$, columns $D_1D_0$):

| $S_0$ ↓ / $D_1D_0$ → | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 | 0 | **1** | **1** | 0 |
| 1 | 0 | 0 | **1** | **1** |

- Pair in row 0 (cells 01, 11): $D_1$ changes → $\overline{S_0}D_0$.
- Pair in row 1 (cells 11, 10): $D_0$ changes → $S_0D_1$.

$$Y = \overline{S_0}D_0 + S_0D_1$$

**Logic diagram:** 1 NOT gate gives $\overline{S_0}$, 2 AND gates make $\overline{S_0}D_0$ and $S_0D_1$, and 1 OR gate adds them.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 200" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enanswers_13" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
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

*Figure: Logic diagram of a 2-to-1 multiplexer.*

When $S_0 = 0$ only the upper AND gate is enabled, so $Y = D_0$; when $S_0 = 1$ only the lower one is enabled, so $Y = D_1$.

## A3

A 4-to-1 MUX has 4 data inputs $D_0$–$D_3$, so it needs $m = 2$ select lines ($2^2 = 4$): $S_1$ (MSB) and $S_0$.

**Logic symbol.**

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 200" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enanswers_14" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="80" y="20" width="85" height="120" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="122.5" y="76" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">4-to-1</text>
<text x="122.5" y="92" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M50 44 L80 44" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_14)"/>
<text x="48" y="48" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M50 68 L80 68" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_14)"/>
<text x="48" y="72" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M50 92 L80 92" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_14)"/>
<text x="48" y="96" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M50 116 L80 116" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_14)"/>
<text x="48" y="120" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M108.333 166 L108.333 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_14)"/>
<text x="108.333" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M136.667 166 L136.667 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_14)"/>
<text x="136.667" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M165 80 L195 80" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_14)"/>
<text x="199" y="84" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
</svg>
```

*Figure: Logic symbol of a 4-to-1 multiplexer.*

**Function table.**

| $S_1$ | $S_0$ | Y |
|---|---|---|
| 0 | 0 | $D_0$ |
| 0 | 1 | $D_1$ |
| 1 | 0 | $D_2$ |
| 1 | 1 | $D_3$ |

**Boolean expression** (one product term per row, SOP form):

$$Y = \overline{S_1}\,\overline{S_0}D_0 + \overline{S_1}S_0D_1 + S_1\overline{S_0}D_2 + S_1S_0D_3$$

**Logic diagram.** 2 NOT gates make $\overline{S_1}$ and $\overline{S_0}$. Four 3-input AND gates make the four terms: AND1 ($D_0, \overline{S_1}, \overline{S_0}$), AND2 ($D_1, \overline{S_1}, S_0$), AND3 ($D_2, S_1, \overline{S_0}$), AND4 ($D_3, S_1, S_0$). A 4-input OR gate adds them to give Y.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 375" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enanswers_15" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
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

*Figure: Logic diagram of a 4-to-1 multiplexer (2 NOT, 4 AND, 1 OR). Dots show joined wires.*

**Working:** for each select code exactly one AND gate gets 1 on both select inputs, so only its data input passes; the other AND outputs are 0. Example: $S_1S_0 = 10$ opens AND3, so $Y = D_2$.

## A4

**(a) 4-to-1 MUX using 2-to-1 MUXes** (three are needed).

1. MUX 1 receives $D_0$, $D_1$; MUX 2 receives $D_2$, $D_3$. Both are driven by $S_0$.
2. Outputs of MUX 1 and MUX 2 go to the two inputs of MUX 3, driven by $S_1$.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 260" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enanswers_16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="90" y="20" width="70" height="70" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="125" y="51" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2:1</text>
<text x="125" y="67" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M60 43.3333 L90 43.3333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_16)"/>
<text x="58" y="47.3333" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M60 66.6667 L90 66.6667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_16)"/>
<text x="58" y="70.6667" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M125 116 L125 90" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_16)"/>
<text x="125" y="128" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M160 55 L190 55" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_16)"/>
<rect x="90" y="150" width="70" height="70" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="125" y="181" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2:1</text>
<text x="125" y="197" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M60 173.333 L90 173.333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_16)"/>
<text x="58" y="177.333" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M60 196.667 L90 196.667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_16)"/>
<text x="58" y="200.667" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M125 246 L125 220" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_16)"/>
<text x="125" y="258" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M160 185 L190 185" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_16)"/>
<rect x="250" y="85" width="70" height="70" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="285" y="116" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2:1</text>
<text x="285" y="132" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M220 108.333 L250 108.333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_16)"/>
<path d="M220 131.667 L250 131.667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_16)"/>
<path d="M285 181 L285 155" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_16)"/>
<text x="285" y="193" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M320 120 L350 120" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_16)"/>
<text x="354" y="124" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
<path d="M190 55 L215 55 L215 108.333 L220 108.333" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M190 185 L215 185 L215 131.667 L220 131.667" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="196" y="48" font-size="10" text-anchor="start" fill="#101828">D0 or D1</text>
<text x="196" y="204" font-size="10" text-anchor="start" fill="#101828">D2 or D3</text>
</svg>
```

*Figure: 4-to-1 multiplexer from three 2-to-1 multiplexers.*

| $S_1$ | $S_0$ | MUX 1 | MUX 2 | Y |
|---|---|---|---|---|
| 0 | 0 | $D_0$ | $D_2$ | $D_0$ |
| 0 | 1 | $D_1$ | $D_3$ | $D_1$ |
| 1 | 0 | $D_0$ | $D_2$ | $D_2$ |
| 1 | 1 | $D_1$ | $D_3$ | $D_3$ |

**(b) 8-to-1 MUX using two 4-to-1 MUXes and one 2-to-1 MUX.**

1. The upper 4-to-1 MUX receives $D_0$–$D_3$, the lower one $D_4$–$D_7$; both are driven by $S_1S_0$.
2. Their outputs feed the 2-to-1 MUX, driven by $S_2$: $S_2 = 0$ passes the upper output, $S_2 = 1$ the lower.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 336" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enanswers_17" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="80" y="40" width="75" height="110" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="117.5" y="91" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">4:1</text>
<text x="117.5" y="107" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M50 62 L80 62" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<text x="48" y="66" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M50 84 L80 84" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<text x="48" y="88" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M50 106 L80 106" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<text x="48" y="110" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M50 128 L80 128" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<text x="48" y="132" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M105 14 L105 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<text x="105" y="10" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M130 14 L130 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<text x="130" y="10" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M155 95 L185 95" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<rect x="80" y="180" width="75" height="110" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="117.5" y="231" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">4:1</text>
<text x="117.5" y="247" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M50 202 L80 202" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<text x="48" y="206" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">4</tspan></text>
<path d="M50 224 L80 224" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<text x="48" y="228" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">5</tspan></text>
<path d="M50 246 L80 246" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<text x="48" y="250" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">6</tspan></text>
<path d="M50 268 L80 268" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<text x="48" y="272" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">7</tspan></text>
<path d="M105 316 L105 290" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<text x="105" y="328" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M130 316 L130 290" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<text x="130" y="328" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M155 235 L185 235" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<rect x="260" y="125" width="65" height="80" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="292.5" y="161" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2:1</text>
<text x="292.5" y="177" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M230 151.667 L260 151.667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<path d="M230 178.333 L260 178.333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<path d="M292.5 231 L292.5 205" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<text x="292.5" y="243" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">2</tspan></text>
<path d="M325 165 L355 165" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_17)"/>
<text x="359" y="169" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
<path d="M185 95 L205 95 L205 151.667 L230 151.667" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M185 235 L205 235 L205 178.333 L230 178.333" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="160" y="88" font-size="10" text-anchor="start" fill="#101828">one of D0–D3</text>
<text x="160" y="254" font-size="10" text-anchor="start" fill="#101828">one of D4–D7</text>
</svg>
```

*Figure: 8-to-1 multiplexer from two 4-to-1 multiplexers and one 2-to-1 multiplexer.*

| $S_2$ | $S_1S_0$ | Y |
|---|---|---|
| 0 | 00, 01, 10, 11 | $D_0, D_1, D_2, D_3$ |
| 1 | 00, 01, 10, 11 | $D_4, D_5, D_6, D_7$ |

Rule: lower select bits drive the first stage; the MSB drives the last stage (tree multiplexing).

## A5

**Step 1 — Truth table of SUM** (SUM = 1 for an odd number of 1s):

| A | B | C | SUM | Connect |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | $D_0$ → 0 |
| 0 | 0 | 1 | 1 | $D_1$ → 1 |
| 0 | 1 | 0 | 1 | $D_2$ → 1 |
| 0 | 1 | 1 | 0 | $D_3$ → 0 |
| 1 | 0 | 0 | 1 | $D_4$ → 1 |
| 1 | 0 | 1 | 0 | $D_5$ → 0 |
| 1 | 1 | 0 | 0 | $D_6$ → 0 |
| 1 | 1 | 1 | 1 | $D_7$ → 1 |

$S = \overline{A}\,\overline{B}C + \overline{A}B\overline{C} + A\overline{B}\,\overline{C} + ABC = \sum m(1, 2, 4, 7)$.

**Step 2 — Choose the MUX:** 3 variables → $2^3 = 8$ inputs → 8-to-1 MUX.

**Step 3 — Connections:**

- Select lines: A → $S_2$ (MSB), B → $S_1$, C → $S_0$.
- Minterms 1, 2, 4, 7 present → $D_1, D_2, D_4, D_7$ to **logic 1** (+Vcc).
- Others → $D_0, D_3, D_5, D_6$ to **logic 0** (ground).
- Output Y = SUM.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 300" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enanswers_18" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="200" y="40" width="90" height="225" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="245" y="148.5" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">8-to-1</text>
<text x="245" y="164.5" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M40 30 L40 285" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M100 30 L100 285" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="40" y="22" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">Logic 1 (+Vcc)</text>
<text x="108" y="290" font-size="10" text-anchor="start" fill="#dc2626" font-weight="bold">Logic 0 (GND)</text>
<path d="M100 65 L200 65" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_18)"/>
<circle cx="100" cy="65" r="2.5" fill="#101828"/>
<text x="204" y="69" font-size="10" fill="#92400e">D0</text>
<text x="150" y="61" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M40 90 L200 90" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_18)"/>
<circle cx="40" cy="90" r="2.5" fill="#101828"/>
<text x="204" y="94" font-size="10" fill="#92400e">D1</text>
<text x="150" y="86" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M40 115 L200 115" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_18)"/>
<circle cx="40" cy="115" r="2.5" fill="#101828"/>
<text x="204" y="119" font-size="10" fill="#92400e">D2</text>
<text x="150" y="111" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M100 140 L200 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_18)"/>
<circle cx="100" cy="140" r="2.5" fill="#101828"/>
<text x="204" y="144" font-size="10" fill="#92400e">D3</text>
<text x="150" y="136" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M40 165 L200 165" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_18)"/>
<circle cx="40" cy="165" r="2.5" fill="#101828"/>
<text x="204" y="169" font-size="10" fill="#92400e">D4</text>
<text x="150" y="161" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M100 190 L200 190" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_18)"/>
<circle cx="100" cy="190" r="2.5" fill="#101828"/>
<text x="204" y="194" font-size="10" fill="#92400e">D5</text>
<text x="150" y="186" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M100 215 L200 215" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_18)"/>
<circle cx="100" cy="215" r="2.5" fill="#101828"/>
<text x="204" y="219" font-size="10" fill="#92400e">D6</text>
<text x="150" y="211" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M40 240 L200 240" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_18)"/>
<circle cx="40" cy="240" r="2.5" fill="#101828"/>
<text x="204" y="244" font-size="10" fill="#92400e">D7</text>
<text x="150" y="236" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M222.5 18 L222.5 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_18)"/>
<text x="222.5" y="14" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">A</text>
<path d="M245 18 L245 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_18)"/>
<text x="245" y="14" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">B</text>
<path d="M267.5 18 L267.5 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_18)"/>
<text x="267.5" y="14" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">C</text>
<text x="294" y="30" font-size="9" text-anchor="start" fill="#101828">(S2 S1 S0)</text>
<path d="M290 152.5 L330 152.5" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_18)"/>
<text x="334" y="156.5" font-size="12" text-anchor="start" fill="#101828" font-weight="bold">SUM</text>
</svg>
```

*Figure: SUM of a full adder implemented with an 8-to-1 multiplexer.*

**Check:** for A B C = 1 0 1, the select code is $101 = 5$, so Y = $D_5$ = 0, and indeed $1 + 0 + 1$ gives SUM 0 (carry 1). ✔

## A6

**1-to-4 demultiplexer:** one data input D, two select lines $S_1$ (MSB), $S_0$, and four outputs $Y_0$–$Y_3$. The select code decides which output receives D; the other outputs stay 0. It is a **data distributor** (one-to-many).

**Logic symbol.**

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 200" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enanswers_19" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="90" y="20" width="80" height="120" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="130" y="76" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">1-to-4</text>
<text x="130" y="92" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">DEMUX</text>
<path d="M40 80 L90 80" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_19)"/>
<text x="30" y="84" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">D</text>
<path d="M170 44 L200 44" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_19)"/>
<text x="204" y="48" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">0</tspan></text>
<path d="M170 68 L200 68" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_19)"/>
<text x="204" y="72" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">1</tspan></text>
<path d="M170 92 L200 92" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_19)"/>
<text x="204" y="96" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">2</tspan></text>
<path d="M170 116 L200 116" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_19)"/>
<text x="204" y="120" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">3</tspan></text>
<path d="M116.667 166 L116.667 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_19)"/>
<text x="116.667" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M143.333 166 L143.333 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_19)"/>
<text x="143.333" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
</svg>
```

*Figure: Logic symbol of a 1-to-4 demultiplexer.*

**Function table.**

| $S_1$ | $S_0$ | $Y_0$ | $Y_1$ | $Y_2$ | $Y_3$ |
|---|---|---|---|---|---|
| 0 | 0 | D | 0 | 0 | 0 |
| 0 | 1 | 0 | D | 0 | 0 |
| 1 | 0 | 0 | 0 | D | 0 |
| 1 | 1 | 0 | 0 | 0 | D |

**Boolean expressions.**

$$Y_0 = \overline{S_1}\,\overline{S_0}D, \quad Y_1 = \overline{S_1}S_0D, \quad Y_2 = S_1\overline{S_0}D, \quad Y_3 = S_1S_0D$$

**Logic diagram:** 2 NOT gates make $\overline{S_1}$, $\overline{S_0}$; four 3-input AND gates each get D and one select pattern; each AND output is one output line (no OR gate).

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 375" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enanswers_110" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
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

*Figure: Logic diagram of a 1-to-4 demultiplexer.*

**Working:** with $S_1S_0 = 10$ only the third AND gate has $S_1 = 1$ and $\overline{S_0} = 1$, so $Y_2 = D$ and $Y_0 = Y_1 = Y_3 = 0$.

## A7

**Difference between MUX and DEMUX:**

| Point | Multiplexer | Demultiplexer |
|---|---|---|
| Operation | Many-to-one | One-to-many |
| Inputs / outputs | $n$ data inputs, 1 output | 1 data input, $n$ outputs |
| Other name | Data selector | Data distributor |
| Select lines | Choose which **input** goes out | Choose which **output** gets the data |
| Gates (4-line) | 4 AND + 2 NOT + 1 OR | 4 AND + 2 NOT, no OR |
| Position | Transmitting end | Receiving end |
| Conversion | Parallel-to-serial | Serial-to-parallel |
| ICs | 74151, 74153, 74157 | 74138, 74139, 74154 |

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 170" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1enanswers_111" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="70" y="30" width="70" height="110" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="105" y="89" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<rect x="240" y="30" width="70" height="110" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="275" y="89" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">DEMUX</text>
<path d="M25 48 L70 48" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_111)"/>
<text x="5" y="52" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M310 48 L352 48" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_111)"/>
<text x="356" y="52" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">0</tspan></text>
<path d="M25 73 L70 73" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_111)"/>
<text x="5" y="77" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M310 73 L352 73" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_111)"/>
<text x="356" y="77" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">1</tspan></text>
<path d="M25 98 L70 98" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_111)"/>
<text x="5" y="102" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M310 98 L352 98" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_111)"/>
<text x="356" y="102" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">2</tspan></text>
<path d="M25 123 L70 123" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_111)"/>
<text x="5" y="127" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M310 123 L352 123" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_111)"/>
<text x="356" y="127" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">3</tspan></text>
<path d="M140 85 L240 85" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_111)"/>
<text x="190" y="77" font-size="11" text-anchor="middle" fill="#101828">one shared line</text>
<path d="M105 165 L105 141" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_111)"/>
<path d="M275 165 L275 141" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1enanswers_111)"/>
<text x="105" y="22" font-size="11" text-anchor="middle" fill="#101828">Select lines</text>
<text x="275" y="22" font-size="11" text-anchor="middle" fill="#101828">Select lines</text>
<text x="190" y="160" font-size="12" text-anchor="middle" fill="#101828">S</text>
<path d="M180 156 L112 156" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M200 156 L268 156" stroke="#101828" stroke-width="1.6" fill="none"/>
</svg>
```

*Figure: The MUX sends many inputs over one line; the DEMUX distributes them again.*

**Four applications of MUX:** (1) data routing, e.g. showing one of two counters on one display; (2) data bussing in microprocessors; (3) logic function generator; (4) parallel-to-serial conversion (also: cable TV, telephone networks, sharing a printer).

**Four applications of DEMUX:** (1) data demultiplexing at the receiver; (2) memory addressing (selecting one memory chip); (3) clock demultiplexing / four-phase clock generator; (4) serial-to-parallel conversion (also: switch encoding, use as a decoder).
