## B1

**Decoder:** decoder হলো এমন একটা combinational circuit, যা n-bit-এর binary input-কে $2^n$ টা output লাইনে রূপান্তর করে, যাতে প্রতিটা input সংমিশ্রণের জন্য শুধু একটা output — যার নম্বর input কোডের সমান — 1 হয়। প্রতিটা output হলো input-গুলোর একটা minterm। 2-to-4 decoder-এ ২টা input ($A_1$ = MSB, $A_0$ = LSB), ৪টা output $D_0$–$D_3$ আর একটা **enable** input E থাকে, যা পুরো decoder চালু (E = 1) বা বন্ধ (E = 0, সব output 0) করে।

**Block diagram:**

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 170" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><rect x="120" y="25" width="110" height="120" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="175" y="78" font-size="13" text-anchor="middle" fill="#101828" font-weight="bold">2-to-4</text><text x="175" y="95" font-size="13" text-anchor="middle" fill="#101828" font-weight="bold">Decoder</text><polyline points="60,55 120,55" stroke="#101828" stroke-width="1.6" fill="none"/><text x="54" y="59" font-size="12" text-anchor="end" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="60,95 120,95" stroke="#101828" stroke-width="1.6" fill="none"/><text x="54" y="99" font-size="12" text-anchor="end" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="175,165 175,145" stroke="#101828" stroke-width="1.6" fill="none"/><text x="184" y="162" font-size="11" text-anchor="start" fill="#101828">Enable (E)</text><polyline points="230,40 275,40" stroke="#101828" stroke-width="1.6" fill="none"/><text x="281" y="44" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text><polyline points="230,70 275,70" stroke="#101828" stroke-width="1.6" fill="none"/><text x="281" y="74" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text><polyline points="230,100 275,100" stroke="#101828" stroke-width="1.6" fill="none"/><text x="281" y="104" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text><polyline points="230,130 275,130" stroke="#101828" stroke-width="1.6" fill="none"/><text x="281" y="134" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text><text x="130" y="18" font-size="11" text-anchor="end" fill="#101828">২টা input</text><text x="300" y="18" font-size="11" text-anchor="middle" fill="#101828">৪টা output</text></svg>
```

*চিত্র: Enable সহ 2-to-4 decoder।*

**Truth table:**

| E | $A_1$ | $A_0$ | $D_0$ | $D_1$ | $D_2$ | $D_3$ |
|---|---|---|---|---|---|---|
| 0 | X | X | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 | 0 | 1 |

**Boolean expression:**

- $D_0 = E\,\overline{A_1}\,\overline{A_0}$
- $D_1 = E\,\overline{A_1}A_0$
- $D_2 = E\,A_1\overline{A_0}$
- $D_3 = E\,A_1A_0$

**Logic circuit:** দুটো NOT gate বানায় $\overline{A_1}$ আর $\overline{A_0}$; চারটা তিন-input-এর AND gate চারটা minterm বানায়, প্রতিটাতে E-ও যায়।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 315" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><text x="6" y="34" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="26,30 40,30 40,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="30" r="2.5" fill="#101828"/><path d="M 50 19 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="75" cy="30" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="40,30 50,30" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="78,30 90,30 90,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="64" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="26,60 110,60 110,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="60" r="2.5" fill="#101828"/><path d="M 120 49 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="145" cy="60" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="110,60 120,60" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="148,60 160,60 160,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="94" font-size="12" text-anchor="start" fill="#101828">E</text><polyline points="26,90 190,90 190,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="94" y="112" font-size="10" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan><tspan dy="-3">′</tspan></text><text x="164" y="112" font-size="10" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan><tspan dy="-3">′</tspan></text><polyline points="90,127.5 250,127.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="90" cy="127.5" r="2.5" fill="#101828"/><polyline points="160,135 250,135" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="160" cy="135" r="2.5" fill="#101828"/><polyline points="190,142.5 250,142.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="190" cy="142.5" r="2.5" fill="#101828"/><path d="M 250 120 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="283,135 318,135" stroke="#101828" stroke-width="1.6" fill="none"/><text x="323" y="139" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text><polyline points="90,175.5 250,175.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="90" cy="175.5" r="2.5" fill="#101828"/><polyline points="110,183 250,183" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="183" r="2.5" fill="#101828"/><polyline points="190,190.5 250,190.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="190" cy="190.5" r="2.5" fill="#101828"/><path d="M 250 168 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="283,183 318,183" stroke="#101828" stroke-width="1.6" fill="none"/><text x="323" y="187" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text><polyline points="40,223.5 250,223.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="223.5" r="2.5" fill="#101828"/><polyline points="160,231 250,231" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="160" cy="231" r="2.5" fill="#101828"/><polyline points="190,238.5 250,238.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="190" cy="238.5" r="2.5" fill="#101828"/><path d="M 250 216 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="283,231 318,231" stroke="#101828" stroke-width="1.6" fill="none"/><text x="323" y="235" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text><polyline points="40,271.5 250,271.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="271.5" r="2.5" fill="#101828"/><polyline points="110,279 250,279" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="279" r="2.5" fill="#101828"/><polyline points="190,286.5 250,286.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="190" cy="286.5" r="2.5" fill="#101828"/><path d="M 250 264 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="283,279 318,279" stroke="#101828" stroke-width="1.6" fill="none"/><text x="323" y="283" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text></svg>
```

*চিত্র: Enable সহ 2-to-4 decoder-এর logic circuit।*

**কাজ:** E = 0 হলে প্রতিটা AND gate-এ একটা input 0, তাই সব output 0। E = 1 হলে input $A_1A_0$ একটা output বেছে নেয়; যেমন $A_1A_0 = 10$ দিলে শুধু $D_2 = 1$।

## B2

3-to-8 decoder-এ ৩টা input ($A_2A_1A_0$) আর ৮টা output লাগে। Enable input থাকা দুটো 2-to-4 decoder এভাবে যুক্ত করা হয়:

1. নিচের দুটো bit $A_1$ আর $A_0$ **দুটো** decoder-এই যুক্ত।
2. MSB $A_2$ যুক্ত **নিচের** decoder-এর enable-এ।
3. $\overline{A_2}$ (NOT gate দিয়ে) যুক্ত **উপরের** decoder-এর enable-এ।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 345" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><rect x="150" y="30" width="100" height="115" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="200" y="80" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">2-to-4</text><text x="200" y="96" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">Decoder</text><text x="200" y="114" font-size="10" text-anchor="middle" fill="#101828">(উপরেরটা)</text><text x="156" y="59" font-size="10" text-anchor="start" fill="#101828">A1</text><text x="156" y="124" font-size="10" text-anchor="start" fill="#101828">A0</text><text x="200" y="139" font-size="10" text-anchor="middle" fill="#101828">E</text><polyline points="250,50 285,50" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="54" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text><polyline points="250,75 285,75" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="79" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text><polyline points="250,100 285,100" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="104" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text><polyline points="250,125 285,125" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="129" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text><text x="340" y="90" font-size="10" text-anchor="middle" fill="#101828">m0–m3</text><rect x="150" y="185" width="100" height="115" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="200" y="235" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">2-to-4</text><text x="200" y="251" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">Decoder</text><text x="200" y="269" font-size="10" text-anchor="middle" fill="#101828">(নিচেরটা)</text><text x="156" y="214" font-size="10" text-anchor="start" fill="#101828">A1</text><text x="156" y="279" font-size="10" text-anchor="start" fill="#101828">A0</text><text x="200" y="294" font-size="10" text-anchor="middle" fill="#101828">E</text><polyline points="250,205 285,205" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="209" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">4</tspan></text><polyline points="250,230 285,230" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="234" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">5</tspan></text><polyline points="250,255 285,255" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="259" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">6</tspan></text><polyline points="250,280 285,280" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="284" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">7</tspan></text><text x="340" y="245" font-size="10" text-anchor="middle" fill="#101828">m4–m7</text><text x="6" y="59" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="26,55 150,55" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="60" cy="55" r="2.5" fill="#101828"/><polyline points="60,55 60,210 150,210" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="124" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="26,120 150,120" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="85" cy="120" r="2.5" fill="#101828"/><polyline points="85,120 85,275 150,275" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="334" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">2</tspan></text><polyline points="26,330 200,330 200,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="115" cy="330" r="2.5" fill="#101828"/><polyline points="115,330 115,165" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="115,165 125,165" stroke="#101828" stroke-width="1.6" fill="none"/><path d="M 125 154 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="150" cy="165" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="153,165 200,165 200,145" stroke="#101828" stroke-width="1.6" fill="none"/><text x="170" y="160" font-size="10" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">2</tspan><tspan dy="-3">′</tspan></text></svg>
```

*চিত্র: দুটো 2-to-4 decoder দিয়ে 3-to-8 decoder।*

**কাজ:**

| $A_2$ | উপরের E | নিচের E | চালু decoder | Output |
|---|---|---|---|---|
| 0 | 1 | 0 | উপরেরটা | $D_0$–$D_3$ ($A_1A_0$ দিয়ে বাছা) |
| 1 | 0 | 1 | নিচেরটা | $D_4$–$D_7$ ($A_1A_0$ দিয়ে বাছা) |

- $A_2 = 0$ হলে উপরের decoder চালু আর নিচেরটা বন্ধ, তাই উপরের output-গুলো দেয় minterm $D_0$–$D_3$।
- $A_2 = 1$ হলে নিচের decoder চালু আর উপরেরটা বন্ধ, তাই নিচের output-গুলো দেয় $D_4$–$D_7$।

উদাহরণ: $A_2A_1A_0 = 101$ → নিচের decoder চালু, $A_1A_0 = 01$ → তার দ্বিতীয় output **$D_5$** = 1। ৮টা output-এর মধ্যে সবসময় শুধু একটাই 1 হয়, ঠিক একক 3-to-8 decoder-এর মতো। (একইভাবে চারটা 4-to-16 decoder আর একটা 2-to-4 decoder দিয়ে 6-to-64 decoder বানানো যায়।)

## B3

NAND gate-এর decoder-এ বেছে নেওয়া output-টা ছাড়া সব output 1, আর বেছে নেওয়াটা 0 (active-LOW output)। Enable $\overline{E}$-ও active-LOW: শুধু $\overline{E} = 0$ হলেই decoder কাজ করে।

**Truth table:**

| $\overline{E}$ | $A_1$ | $A_0$ | $\overline{D_0}$ | $\overline{D_1}$ | $\overline{D_2}$ | $\overline{D_3}$ |
|---|---|---|---|---|---|---|
| 1 | X | X | 1 | 1 | 1 | 1 |
| 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 0 | 0 | 1 | 1 | 0 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 0 | 1 | 1 | 1 | 1 | 1 | 0 |

(⚠️ PDF-এর table-এ দশমিক 2-এর জন্য 11 লেখা; সঠিক input হলো 10।)

**Expression** ($\overline{E}$-এর NOT gate-এর output হলো E):

- $\overline{D_0} = \overline{E\,\overline{A_1}\,\overline{A_0}}$, $\overline{D_1} = \overline{E\,\overline{A_1}A_0}$
- $\overline{D_2} = \overline{E\,A_1\overline{A_0}}$, $\overline{D_3} = \overline{E\,A_1A_0}$

**Circuit:** তিনটা NOT gate ($A_1 → \overline{A_1}$, $A_0 → \overline{A_0}$, $\overline{E} → E$) আর চারটা তিন-input-এর NAND gate।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 315" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><text x="6" y="34" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="26,30 40,30 40,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="30" r="2.5" fill="#101828"/><path d="M 50 19 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="75" cy="30" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="40,30 50,30" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="78,30 90,30 90,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="64" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="26,60 110,60 110,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="60" r="2.5" fill="#101828"/><path d="M 120 49 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="145" cy="60" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="110,60 120,60" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="148,60 160,60 160,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="94" font-size="12" text-anchor="start" fill="#101828">E′</text><polyline points="26,90 30,90" stroke="#101828" stroke-width="1.6" fill="none"/><path d="M 30 79 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="55" cy="90" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="58,90 200,90 200,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="94" y="112" font-size="10" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan><tspan dy="-3">′</tspan></text><text x="164" y="112" font-size="10" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan><tspan dy="-3">′</tspan></text><text x="204" y="112" font-size="10" text-anchor="start" fill="#101828">E</text><polyline points="90,127.5 250,127.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="90" cy="127.5" r="2.5" fill="#101828"/><polyline points="160,135 250,135" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="160" cy="135" r="2.5" fill="#101828"/><polyline points="200,142.5 250,142.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="200" cy="142.5" r="2.5" fill="#101828"/><path d="M 250 120 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="286.5" cy="135" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="290,135 325,135" stroke="#101828" stroke-width="1.6" fill="none"/><text x="330" y="139" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan><tspan dy="-3">′</tspan></text><polyline points="90,175.5 250,175.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="90" cy="175.5" r="2.5" fill="#101828"/><polyline points="110,183 250,183" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="183" r="2.5" fill="#101828"/><polyline points="200,190.5 250,190.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="200" cy="190.5" r="2.5" fill="#101828"/><path d="M 250 168 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="286.5" cy="183" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="290,183 325,183" stroke="#101828" stroke-width="1.6" fill="none"/><text x="330" y="187" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan><tspan dy="-3">′</tspan></text><polyline points="40,223.5 250,223.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="223.5" r="2.5" fill="#101828"/><polyline points="160,231 250,231" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="160" cy="231" r="2.5" fill="#101828"/><polyline points="200,238.5 250,238.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="200" cy="238.5" r="2.5" fill="#101828"/><path d="M 250 216 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="286.5" cy="231" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="290,231 325,231" stroke="#101828" stroke-width="1.6" fill="none"/><text x="330" y="235" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan><tspan dy="-3">′</tspan></text><polyline points="40,271.5 250,271.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="271.5" r="2.5" fill="#101828"/><polyline points="110,279 250,279" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="279" r="2.5" fill="#101828"/><polyline points="200,286.5 250,286.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="200" cy="286.5" r="2.5" fill="#101828"/><path d="M 250 264 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="286.5" cy="279" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="290,279 325,279" stroke="#101828" stroke-width="1.6" fill="none"/><text x="330" y="283" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan><tspan dy="-3">′</tspan></text></svg>
```

*চিত্র: NAND gate দিয়ে active-LOW enable সহ 2-to-4 decoder।*

**কাজ:** $\overline{E} = 1$ হলে E = 0, তাই প্রতিটা NAND-এর output 1 — decoder বন্ধ, কোনো minterm বাছা হয় না। $\overline{E} = 0$ হলে যে NAND gate-এর সব input 1, সেটা 0 দেয়; ওই LOW output-ই $A_1A_0$-এর বেছে নেওয়া minterm।

## B4

**মূল ভাবনা:** একটা 3-to-8 decoder তার ৩টা input-এর সব ৮টা minterm তৈরি করে। যেকোনো function হলো কিছু minterm-এর যোগফল, তাই প্রতিটা output-এর জন্য শুধু একটা OR gate লাগে, যা তার minterm-গুলো জড়ো করে। সরল করার দরকার নেই।

**Full adder-এর truth table** (input X, Y, Z; output যোগফল S, হাতে-থাকা C):

| X | Y | Z | S | C |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 | 1 |

**Minterm-এর যোগফল:**

- $S(X,Y,Z) = \sum m(1,2,4,7)$
- $C(X,Y,Z) = \sum m(3,5,6,7)$

**বাস্তবায়ন:**

1. 3-to-8 decoder-এর MSB input ($2^2$)-এ X, $2^1$-এ Y আর LSB ($2^0$)-এ Z যুক্ত করো।
2. Decoder-এর 1, 2, 4, 7 নম্বর output OR করো → **S**।
3. Decoder-এর 3, 5, 6, 7 নম্বর output OR করো → **C**।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 345" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><rect x="80" y="25" width="80" height="305" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="120" y="168" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">3-to-8</text><text x="120" y="184" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">Decoder</text><polyline points="26,60 80,60" stroke="#101828" stroke-width="1.6" fill="none"/><text x="10" y="64" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">X</text><text x="85" y="64" font-size="10" text-anchor="start" fill="#101828">2²</text><polyline points="26,95 80,95" stroke="#101828" stroke-width="1.6" fill="none"/><text x="10" y="99" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text><text x="85" y="99" font-size="10" text-anchor="start" fill="#101828">2¹</text><polyline points="26,130 80,130" stroke="#101828" stroke-width="1.6" fill="none"/><text x="10" y="134" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Z</text><text x="85" y="134" font-size="10" text-anchor="start" fill="#101828">2⁰</text><text x="85" y="38" font-size="9" text-anchor="start" fill="#101828">MSB</text><polyline points="160,42 172,42" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="46" font-size="11" text-anchor="end" fill="#101828">0</text><polyline points="160,80 172,80" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="84" font-size="11" text-anchor="end" fill="#101828">1</text><polyline points="160,118 172,118" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="122" font-size="11" text-anchor="end" fill="#101828">2</text><polyline points="160,156 172,156" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="160" font-size="11" text-anchor="end" fill="#101828">3</text><polyline points="160,194 172,194" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="198" font-size="11" text-anchor="end" fill="#101828">4</text><polyline points="160,232 172,232" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="236" font-size="11" text-anchor="end" fill="#101828">5</text><polyline points="160,270 172,270" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="274" font-size="11" text-anchor="end" fill="#101828">6</text><polyline points="160,308 172,308" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="312" font-size="11" text-anchor="end" fill="#101828">7</text><polyline points="172,80 200,80 200,76 289.5,76" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,118 212,118 212,88 293.5,88" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,194 224,194 224,100 293.5,100" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,308 236,308 236,112 289.5,112" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,156 262,156 262,241 289.5,241" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,232 250,232 250,253 293.5,253" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,270 274,270 274,265 293.5,265" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="236" cy="277" r="2.5" fill="#101828"/><polyline points="236,277 289.5,277" stroke="#101828" stroke-width="1.6" fill="none"/><path d="M 285 70 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><path d="M 285 235 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="345.8,94 350,94" stroke="#101828" stroke-width="1.6" fill="none"/><text x="354" y="99" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">S</text><polyline points="345.8,259 350,259" stroke="#101828" stroke-width="1.6" fill="none"/><text x="354" y="264" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">C</text><text x="300" y="62" font-size="10" text-anchor="middle" fill="#101828">Σm(1,2,4,7)</text><text x="300" y="227" font-size="10" text-anchor="middle" fill="#101828">Σm(3,5,6,7)</text></svg>
```

*চিত্র: 3-to-8 decoder আর দুটো চার-input-এর OR gate দিয়ে full adder।*

**যাচাই:** X = 0, Y = 1, Z = 1 → output 3 HIGH → শুধু C gate 1 পায় → S = 0, C = 1 (0 + 1 + 1 = 10₂)। ✔ Output 7 দুটো OR gate-এই যায়; output 0 কাজে লাগে না।

## B5

**Encoder:** decoder-এর উল্টো; এতে $2^n$ টা input আর n টা output, একসাথে শুধু একটা input 1 থাকে, আর output সেই input-এর binary কোড দেয়। Octal-to-binary encoder-এ ৮টা input $E_0$–$E_7$ আর ৩টা output $A_2A_1A_0$।

**Truth table** (শুধু বৈধ input):

| সক্রিয় input | $A_2$ | $A_1$ | $A_0$ |
|---|---|---|---|
| $E_0$ | 0 | 0 | 0 |
| $E_1$ | 0 | 0 | 1 |
| $E_2$ | 0 | 1 | 0 |
| $E_3$ | 0 | 1 | 1 |
| $E_4$ | 1 | 0 | 0 |
| $E_5$ | 1 | 0 | 1 |
| $E_6$ | 1 | 1 | 0 |
| $E_7$ | 1 | 1 | 1 |

**Expression** (সরাসরি পড়া; ৮টা চলকের জন্য K-map চলে না):

- $A_0 = E_1 + E_3 + E_5 + E_7$
- $A_1 = E_2 + E_3 + E_6 + E_7$
- $A_2 = E_4 + E_5 + E_6 + E_7$

**Circuit:** তিনটা চার-input-এর OR gate।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 300" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><text x="30" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">0</tspan></text><polyline points="30,30 30,50" stroke="#101828" stroke-width="1.6" fill="none"/><text x="55" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">1</tspan></text><polyline points="55,30 55,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="80" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">2</tspan></text><polyline points="80,30 80,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="105" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">3</tspan></text><polyline points="105,30 105,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="130" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">4</tspan></text><polyline points="130,30 130,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">5</tspan></text><polyline points="155,30 155,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="180" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">6</tspan></text><polyline points="180,30 180,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="205" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">7</tspan></text><polyline points="205,30 205,285" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="55,51 274.5,51" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="55" cy="51" r="2.5" fill="#101828"/><polyline points="105,63 278.5,63" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="63" r="2.5" fill="#101828"/><polyline points="155,75 278.5,75" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="155" cy="75" r="2.5" fill="#101828"/><polyline points="205,87 274.5,87" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="205" cy="87" r="2.5" fill="#101828"/><path d="M 270 45 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="330.8,69 345,69" stroke="#101828" stroke-width="1.6" fill="none"/><text x="349" y="73" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="80,131 274.5,131" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="80" cy="131" r="2.5" fill="#101828"/><polyline points="105,143 278.5,143" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="143" r="2.5" fill="#101828"/><polyline points="180,155 278.5,155" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="180" cy="155" r="2.5" fill="#101828"/><polyline points="205,167 274.5,167" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="205" cy="167" r="2.5" fill="#101828"/><path d="M 270 125 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="330.8,149 345,149" stroke="#101828" stroke-width="1.6" fill="none"/><text x="349" y="153" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="130,211 274.5,211" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="130" cy="211" r="2.5" fill="#101828"/><polyline points="155,223 278.5,223" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="155" cy="223" r="2.5" fill="#101828"/><polyline points="180,235 278.5,235" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="180" cy="235" r="2.5" fill="#101828"/><polyline points="205,247 274.5,247" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="205" cy="247" r="2.5" fill="#101828"/><path d="M 270 205 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="330.8,229 345,229" stroke="#101828" stroke-width="1.6" fill="none"/><text x="349" y="233" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">2</tspan></text></svg>
```

*চিত্র: OR gate দিয়ে 8-to-3 encoder ($E_0$ যুক্ত নয়)।*

**প্রধান সীমাবদ্ধতা:**

1. শুধু একটা input সক্রিয় থাকতে পারে। দুটো সক্রিয় হলে output ভুল আসে: $E_3 = E_6 = 1$ দিলে $A_2A_1A_0 = 111$ (7), যা 3-ও না, 6-ও না।
2. $E_0 = 1$ হলেও, আবার সব input 0 হলেও output 000 আসে, তাই এই দুই অবস্থা আলাদা করা যায় না।

**প্রতিকার:** **priority encoder** (বড় নম্বরের input জেতে) আর একটা বাড়তি **valid output V** (কোনো input সক্রিয় না থাকলে V = 0)।

## B6

4-to-2 priority encoder-এর input $E_3$–$E_0$ ($E_3$-এর অগ্রাধিকার সবচেয়ে বেশি), output $A_1A_0$, আর একটা valid output V (যেকোনো input 1 হলে V = 1)।

**Truth table (ছোট আকারে):**

| $E_3$ | $E_2$ | $E_1$ | $E_0$ | $A_1$ | $A_0$ | V |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | X | X | 0 |
| 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| 0 | 0 | 1 | X | 0 | 1 | 1 |
| 0 | 1 | X | X | 1 | 0 | 1 |
| 1 | X | X | X | 1 | 1 | 1 |

**$A_1$-এর K-map** (সারি $E_3E_2$, কলাম $E_1E_0$):

| $E_3E_2$ ↓ $E_1E_0$ → | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | X | 0 | 0 | 0 |
| 01 | 1 | 1 | 1 | 1 |
| 11 | 1 | 1 | 1 | 1 |
| 10 | 1 | 1 | 1 | 1 |

দল: সারি 11, 10 → $E_3$; সারি 01, 11 → $E_2$। **$A_1 = E_3 + E_2$**

**$A_0$-এর K-map:**

| $E_3E_2$ ↓ $E_1E_0$ → | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | X | 0 | 1 | 1 |
| 01 | 0 | 0 | 0 | 0 |
| 11 | 1 | 1 | 1 | 1 |
| 10 | 1 | 1 | 1 | 1 |

দল: সারি 11, 10 → $E_3$; সারি 00 আর 10-এর কলাম 11, 10 (ঘুরে মেলা ৪ ঘরের দল) → $E_1\overline{E_2}$। **$A_0 = E_3 + E_1\overline{E_2}$** (PDF-এ ভুল করে এর নাম "A2" লেখা)।

**Valid output:** $V = E_3 + E_2 + E_1 + E_0$

**Circuit:**

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 330" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><text x="6" y="30" font-size="12" text-anchor="start" fill="#101828">E<tspan font-size="9" dy="3">3</tspan></text><polyline points="26,26 40,26 40,320" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="56" font-size="12" text-anchor="start" fill="#101828">E<tspan font-size="9" dy="3">2</tspan></text><polyline points="26,52 70,52 70,320" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="82" font-size="12" text-anchor="start" fill="#101828">E<tspan font-size="9" dy="3">1</tspan></text><polyline points="26,78 140,78 140,320" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="108" font-size="12" text-anchor="start" fill="#101828">E<tspan font-size="9" dy="3">0</tspan></text><polyline points="26,104 165,104 165,162" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="40,121 289.5,121" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="121" r="2.5" fill="#101828"/><polyline points="70,133 293.5,133" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="70" cy="133" r="2.5" fill="#101828"/><polyline points="140,145 293.5,145" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="140" cy="145" r="2.5" fill="#101828"/><polyline points="165,157 289.5,157" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="165" cy="157" r="2.5" fill="#101828"/><path d="M 285 115 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="345.8,139 350,139" stroke="#101828" stroke-width="1.6" fill="none"/><text x="354" y="143" font-size="12" text-anchor="start" fill="#101828">V</text><polyline points="40,193 289.9,193" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="193" r="2.5" fill="#101828"/><polyline points="70,207 289.9,207" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="70" cy="207" r="2.5" fill="#101828"/><path d="M 285 185 q10 15 0 30 q24 0 38 -15 q-14 -15 -38 -15 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="323,200 350,200" stroke="#101828" stroke-width="1.6" fill="none"/><text x="354" y="204" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><circle cx="70" cy="235" r="2.5" fill="#101828"/><polyline points="70,235 85,235" stroke="#101828" stroke-width="1.6" fill="none"/><path d="M 85 224 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="110" cy="235" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><text x="118" y="229" font-size="10" text-anchor="start" fill="#101828">E<tspan font-size="9" dy="3">2</tspan><tspan dy="-3">′</tspan></text><polyline points="113,235 180,235 180,260 195,260" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="140,274 195,274" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="140" cy="274" r="2.5" fill="#101828"/><path d="M 195 252 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="40,300 262,300 262,263 289.9,263" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="300" r="2.5" fill="#101828"/><polyline points="228,267 289.9,267" stroke="#101828" stroke-width="1.6" fill="none"/><path d="M 285 255 q10 15 0 30 q24 0 38 -15 q-14 -15 -38 -15 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="323,270 350,270" stroke="#101828" stroke-width="1.6" fill="none"/><text x="354" y="274" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text></svg>
```

*চিত্র: 4-to-2 priority encoder।*

**যাচাই:** input 0110 → $A_1 = 0 + 1 = 1$, $A_0 = 0 + 1·0 = 0$, V = 1 → কোড 10 = $E_2$, সবচেয়ে বড় সক্রিয় input। ✔
