# BLOCK 2 (Part 2, Combinational): Decoder and Encoder

## 2.1 Decoder ও 2-to-4 Decoder

### সহজ ভাষায়

লিফটের বোতামগুলোর কথা ভাবো। তুমি একটা নম্বর চাপলে ঠিক **একটা** তলার বাতি জ্বলে। **Decoder** ঠিক এভাবেই কাজ করে: তুমি একটা binary কোড দাও, আর সেই কোডের সাথে মেলে এমন **একটা output লাইন** চালু হয়। বাকি সব output 0 থাকে।

২টা input bit থাকলে ৪টা কোড হয় (00, 01, 10, 11), তাই ২-input-এর decoder-এ ৪টা output। n টা input bit থাকলে $2^n$ টা কোড, তাই $2^n$ টা output।

### সংজ্ঞা (পরীক্ষায় লেখার মতো)

**Decoder** হলো এমন একটা combinational circuit, যা n-bit-এর binary input কোডকে $2^n$ টা output লাইনে রূপান্তর করে, যাতে প্রতিটা input সংমিশ্রণের জন্য **শুধু একটা output 1** (সক্রিয়) হয় — যে output-এর নম্বর input কোডের সমান। একে **n-to-$2^n$ decoder** (n-to-m decoder, $m = 2^n$) বলে। প্রতিটা output হলো n টা input চলকের একটা **minterm**, তাই decoder সবগুলো $2^n$ টা minterm তৈরি করে।

### কীভাবে কাজ করে

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 170" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><rect x="120" y="25" width="110" height="120" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="175" y="78" font-size="13" text-anchor="middle" fill="#101828" font-weight="bold">2-to-4</text><text x="175" y="95" font-size="13" text-anchor="middle" fill="#101828" font-weight="bold">Decoder</text><polyline points="60,55 120,55" stroke="#101828" stroke-width="1.6" fill="none"/><text x="54" y="59" font-size="12" text-anchor="end" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="60,95 120,95" stroke="#101828" stroke-width="1.6" fill="none"/><text x="54" y="99" font-size="12" text-anchor="end" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="175,165 175,145" stroke="#101828" stroke-width="1.6" fill="none"/><text x="184" y="162" font-size="11" text-anchor="start" fill="#101828">Enable (E)</text><polyline points="230,40 275,40" stroke="#101828" stroke-width="1.6" fill="none"/><text x="281" y="44" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text><polyline points="230,70 275,70" stroke="#101828" stroke-width="1.6" fill="none"/><text x="281" y="74" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text><polyline points="230,100 275,100" stroke="#101828" stroke-width="1.6" fill="none"/><text x="281" y="104" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text><polyline points="230,130 275,130" stroke="#101828" stroke-width="1.6" fill="none"/><text x="281" y="134" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text><text x="130" y="18" font-size="11" text-anchor="end" fill="#101828">২টা input</text><text x="300" y="18" font-size="11" text-anchor="middle" fill="#101828">৪টা output</text></svg>
```

*চিত্র: Enable input সহ 2-to-4 decoder-এর block diagram।*

**Input:** $A_1$ (MSB) আর $A_0$ (LSB)। **Output:** $D_0, D_1, D_2, D_3$।

Truth table (enable ছাড়া):

| দশমিক | $A_1$ | $A_0$ | $D_0$ | $D_1$ | $D_2$ | $D_3$ |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| 2 | 1 | 0 | 0 | 0 | 1 | 0 |
| 3 | 1 | 1 | 0 | 0 | 0 | 1 |

প্রতিটা output মাত্র **একটা** সারিতে 1, তাই প্রতিটা output একটা করে minterm:

- $D_0 = \overline{A_1}\,\overline{A_0}$ (minterm $m_0$, input 00)
- $D_1 = \overline{A_1}A_0$ (minterm $m_1$, input 01)
- $D_2 = A_1\overline{A_0}$ (minterm $m_2$, input 10)
- $D_3 = A_1A_0$ (minterm $m_3$, input 11)

তাই circuit-এ লাগে **২টা NOT gate** ($\overline{A_1}$ আর $\overline{A_0}$ বানাতে) আর **৪টা AND gate** (প্রতি minterm-এর জন্য একটা)।

**Enable input (E)।** বেশিরভাগ decoder-এ **enable** নামে একটা বাড়তি input থাকে। এটা নিজে কোনো লজিক করে না; এটা শুধু পুরো decoder-এর চালু/বন্ধ সুইচ:

1. **E = 0** হলে decoder বন্ধ: $A_1A_0$ যা-ই হোক, **সব output 0**।
2. **E = 1** হলে decoder স্বাভাবিকভাবে কাজ করে (উপরের table)।

Enable যোগ করতে **প্রতিটা AND gate-এ E-কে তৃতীয় input হিসেবে দাও**: $D_0 = E\overline{A_1}\,\overline{A_0}$, $D_1 = E\overline{A_1}A_0$, $D_2 = EA_1\overline{A_0}$, $D_3 = EA_1A_0$।

| E | $A_1$ | $A_0$ | $D_0$ | $D_1$ | $D_2$ | $D_3$ |
|---|---|---|---|---|---|---|
| 0 | X | X | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 | 0 | 1 |

X মানে "কিছু যায় আসে না": E = 0 হলে $A_1$ আর $A_0$-এর মান গুরুত্বহীন। এই একটা X সারি ৪টা input সংমিশ্রণকে বোঝায়।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 315" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><text x="6" y="34" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="26,30 40,30 40,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="30" r="2.5" fill="#101828"/><path d="M 50 19 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="75" cy="30" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="40,30 50,30" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="78,30 90,30 90,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="64" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="26,60 110,60 110,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="60" r="2.5" fill="#101828"/><path d="M 120 49 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="145" cy="60" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="110,60 120,60" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="148,60 160,60 160,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="94" font-size="12" text-anchor="start" fill="#101828">E</text><polyline points="26,90 190,90 190,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="94" y="112" font-size="10" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan><tspan dy="-3">′</tspan></text><text x="164" y="112" font-size="10" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan><tspan dy="-3">′</tspan></text><polyline points="90,127.5 250,127.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="90" cy="127.5" r="2.5" fill="#101828"/><polyline points="160,135 250,135" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="160" cy="135" r="2.5" fill="#101828"/><polyline points="190,142.5 250,142.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="190" cy="142.5" r="2.5" fill="#101828"/><path d="M 250 120 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="283,135 318,135" stroke="#101828" stroke-width="1.6" fill="none"/><text x="323" y="139" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text><polyline points="90,175.5 250,175.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="90" cy="175.5" r="2.5" fill="#101828"/><polyline points="110,183 250,183" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="183" r="2.5" fill="#101828"/><polyline points="190,190.5 250,190.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="190" cy="190.5" r="2.5" fill="#101828"/><path d="M 250 168 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="283,183 318,183" stroke="#101828" stroke-width="1.6" fill="none"/><text x="323" y="187" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text><polyline points="40,223.5 250,223.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="223.5" r="2.5" fill="#101828"/><polyline points="160,231 250,231" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="160" cy="231" r="2.5" fill="#101828"/><polyline points="190,238.5 250,238.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="190" cy="238.5" r="2.5" fill="#101828"/><path d="M 250 216 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="283,231 318,231" stroke="#101828" stroke-width="1.6" fill="none"/><text x="323" y="235" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text><polyline points="40,271.5 250,271.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="271.5" r="2.5" fill="#101828"/><polyline points="110,279 250,279" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="279" r="2.5" fill="#101828"/><polyline points="190,286.5 250,286.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="190" cy="286.5" r="2.5" fill="#101828"/><path d="M 250 264 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="283,279 318,279" stroke="#101828" stroke-width="1.6" fill="none"/><text x="323" y="283" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text></svg>
```

*চিত্র: Enable সহ 2-to-4 decoder-এর logic circuit (২টা NOT gate + ৪টা তিন-input-এর AND gate)। E লাইনটা বাদ দিলে enable ছাড়া decoder পাবে।*

### মনে রাখো

- n টা input → $2^n$ টা output; যেকোনো সময় **শুধু একটা** output 1।
- Output $D_i$ = minterm $m_i$; decoder হলো একটা **minterm তৈরির যন্ত্র**।
- Circuit = n টা NOT gate + $2^n$ টা AND gate (প্রতিটা AND-এ n টা input, enable থাকলে n + 1 টা)।
- E = 0 → সব output 0 (decoder বন্ধ); E = 1 → স্বাভাবিক কাজ।
- $A_1$ হলো MSB: input 10 মানে দশমিক 2, তাই $D_2$ HIGH হয়।

## 2.2 3-to-8 Decoder ও Decoder Expansion

### সহজ ভাষায়

3-to-8 decoder হলো 2-to-4 decoder-এরই বড় রূপ: ৩টা input bit-এ ৮টা কোড হয় (000 থেকে 111), তাই ৮টা output লাইন, আর তার ঠিক একটা 1 হয়। হাতে শুধু ছোট decoder থাকলে সেগুলো **জোড়া লাগিয়ে** বড় decoder বানানো যায়, যেমন দুটো ছোট মাল্টিপ্লাগ জুড়ে বেশি সকেট পাওয়া যায়।

### সংজ্ঞা (পরীক্ষায় লেখার মতো)

**3-to-8 decoder**-এ তিনটা input $A_2A_1A_0$ ($A_2$ = MSB) আর আটটা output $D_0$–$D_7$ থাকে। প্রতিটা input সংমিশ্রণের জন্য ঠিক একটা output — যার নম্বর binary input-এর সমান — 1 হয়; প্রতিটা output হলো $A_2, A_1, A_0$-এর একটা minterm। **Decoder expansion** মানে enable input থাকা ছোট decoder দিয়ে বড় decoder তৈরি করা।

### কীভাবে কাজ করে

| দশমিক | $A_2$ | $A_1$ | $A_0$ | $D_0$ | $D_1$ | $D_2$ | $D_3$ | $D_4$ | $D_5$ | $D_6$ | $D_7$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| 5 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 6 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| 7 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |

আটটা output-এর expression (প্রতিটা একটা minterm):

- $D_0 = \overline{A_2}\,\overline{A_1}\,\overline{A_0}$, $D_1 = \overline{A_2}\,\overline{A_1}A_0$, $D_2 = \overline{A_2}A_1\overline{A_0}$, $D_3 = \overline{A_2}A_1A_0$
- $D_4 = A_2\overline{A_1}\,\overline{A_0}$, $D_5 = A_2\overline{A_1}A_0$, $D_6 = A_2A_1\overline{A_0}$, $D_7 = A_2A_1A_0$

উদাহরণ: input $A_2A_1A_0 = 001$ দিলে শুধু $D_1 = 1$ হয়।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 405" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><text x="6" y="28" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">2</tspan></text><polyline points="26,24 40,24 40,392" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="24" r="2.5" fill="#101828"/><path d="M 50 13 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="75" cy="24" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="40,24 50,24" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="78,24 85,24 85,392" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="58" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="26,54 105,54 105,392" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="54" r="2.5" fill="#101828"/><path d="M 115 43 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="140" cy="54" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="105,54 115,54" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="143,54 150,54 150,392" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="88" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="26,84 170,84 170,392" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="170" cy="84" r="2.5" fill="#101828"/><path d="M 180 73 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="205" cy="84" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="170,84 180,84" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="208,84 215,84 215,392" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="85,107.5 255,107.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="85" cy="107.5" r="2.5" fill="#101828"/><polyline points="150,115 255,115" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="150" cy="115" r="2.5" fill="#101828"/><polyline points="215,122.5 255,122.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="215" cy="122.5" r="2.5" fill="#101828"/><path d="M 255 100 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="288,115 310,115" stroke="#101828" stroke-width="1.6" fill="none"/><text x="314" y="119" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text><text x="366" y="119" font-size="10" text-anchor="end" fill="#101828">m0</text><polyline points="85,144.5 255,144.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="85" cy="144.5" r="2.5" fill="#101828"/><polyline points="150,152 255,152" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="150" cy="152" r="2.5" fill="#101828"/><polyline points="170,159.5 255,159.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="170" cy="159.5" r="2.5" fill="#101828"/><path d="M 255 137 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="288,152 310,152" stroke="#101828" stroke-width="1.6" fill="none"/><text x="314" y="156" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text><text x="366" y="156" font-size="10" text-anchor="end" fill="#101828">m1</text><polyline points="85,181.5 255,181.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="85" cy="181.5" r="2.5" fill="#101828"/><polyline points="105,189 255,189" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="189" r="2.5" fill="#101828"/><polyline points="215,196.5 255,196.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="215" cy="196.5" r="2.5" fill="#101828"/><path d="M 255 174 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="288,189 310,189" stroke="#101828" stroke-width="1.6" fill="none"/><text x="314" y="193" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text><text x="366" y="193" font-size="10" text-anchor="end" fill="#101828">m2</text><polyline points="85,218.5 255,218.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="85" cy="218.5" r="2.5" fill="#101828"/><polyline points="105,226 255,226" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="226" r="2.5" fill="#101828"/><polyline points="170,233.5 255,233.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="170" cy="233.5" r="2.5" fill="#101828"/><path d="M 255 211 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="288,226 310,226" stroke="#101828" stroke-width="1.6" fill="none"/><text x="314" y="230" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text><text x="366" y="230" font-size="10" text-anchor="end" fill="#101828">m3</text><polyline points="40,255.5 255,255.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="255.5" r="2.5" fill="#101828"/><polyline points="150,263 255,263" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="150" cy="263" r="2.5" fill="#101828"/><polyline points="215,270.5 255,270.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="215" cy="270.5" r="2.5" fill="#101828"/><path d="M 255 248 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="288,263 310,263" stroke="#101828" stroke-width="1.6" fill="none"/><text x="314" y="267" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">4</tspan></text><text x="366" y="267" font-size="10" text-anchor="end" fill="#101828">m4</text><polyline points="40,292.5 255,292.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="292.5" r="2.5" fill="#101828"/><polyline points="150,300 255,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="150" cy="300" r="2.5" fill="#101828"/><polyline points="170,307.5 255,307.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="170" cy="307.5" r="2.5" fill="#101828"/><path d="M 255 285 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="288,300 310,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="314" y="304" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">5</tspan></text><text x="366" y="304" font-size="10" text-anchor="end" fill="#101828">m5</text><polyline points="40,329.5 255,329.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="329.5" r="2.5" fill="#101828"/><polyline points="105,337 255,337" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="337" r="2.5" fill="#101828"/><polyline points="215,344.5 255,344.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="215" cy="344.5" r="2.5" fill="#101828"/><path d="M 255 322 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="288,337 310,337" stroke="#101828" stroke-width="1.6" fill="none"/><text x="314" y="341" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">6</tspan></text><text x="366" y="341" font-size="10" text-anchor="end" fill="#101828">m6</text><polyline points="40,366.5 255,366.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="366.5" r="2.5" fill="#101828"/><polyline points="105,374 255,374" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="374" r="2.5" fill="#101828"/><polyline points="170,381.5 255,381.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="170" cy="381.5" r="2.5" fill="#101828"/><path d="M 255 359 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="288,374 310,374" stroke="#101828" stroke-width="1.6" fill="none"/><text x="314" y="378" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">7</tspan></text><text x="366" y="378" font-size="10" text-anchor="end" fill="#101828">m7</text></svg>
```

*চিত্র: 3-to-8 decoder: ৩টা NOT gate উল্টানো মান দেয়, আর ৮টা তিন-input-এর AND gate প্রতিটা একটা করে minterm বানায়।*

**দুটো 2-to-4 decoder (enable সহ) দিয়ে 3-to-8 decoder বানানো:**

1. নিচের দুটো bit $A_1$ আর $A_0$ **দুটো** decoder-এই যুক্ত করো।
2. MSB $A_2$ যুক্ত করো নিচের decoder-এর **enable**-এ, আর $\overline{A_2}$ (NOT gate দিয়ে) যুক্ত করো উপরের decoder-এর enable-এ।
3. $A_2 = 0$ হলে: উপরের decoder চালু, নিচেরটা বন্ধ → উপরের output-গুলো দেয় $D_0$–$D_3$।
4. $A_2 = 1$ হলে: উপরেরটা বন্ধ, নিচেরটা চালু → নিচের output-গুলো দেয় $D_4$–$D_7$।

অর্থাৎ MSB ঠিক করে **কোন** ছোট decoder কাজ করবে, আর নিচের bit দুটো ঠিক করে সেই decoder-এর **কোন output** 1 হবে।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 345" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><rect x="150" y="30" width="100" height="115" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="200" y="80" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">2-to-4</text><text x="200" y="96" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">Decoder</text><text x="200" y="114" font-size="10" text-anchor="middle" fill="#101828">(উপরেরটা)</text><text x="156" y="59" font-size="10" text-anchor="start" fill="#101828">A1</text><text x="156" y="124" font-size="10" text-anchor="start" fill="#101828">A0</text><text x="200" y="139" font-size="10" text-anchor="middle" fill="#101828">E</text><polyline points="250,50 285,50" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="54" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text><polyline points="250,75 285,75" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="79" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text><polyline points="250,100 285,100" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="104" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text><polyline points="250,125 285,125" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="129" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text><text x="340" y="90" font-size="10" text-anchor="middle" fill="#101828">m0–m3</text><rect x="150" y="185" width="100" height="115" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="200" y="235" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">2-to-4</text><text x="200" y="251" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">Decoder</text><text x="200" y="269" font-size="10" text-anchor="middle" fill="#101828">(নিচেরটা)</text><text x="156" y="214" font-size="10" text-anchor="start" fill="#101828">A1</text><text x="156" y="279" font-size="10" text-anchor="start" fill="#101828">A0</text><text x="200" y="294" font-size="10" text-anchor="middle" fill="#101828">E</text><polyline points="250,205 285,205" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="209" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">4</tspan></text><polyline points="250,230 285,230" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="234" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">5</tspan></text><polyline points="250,255 285,255" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="259" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">6</tspan></text><polyline points="250,280 285,280" stroke="#101828" stroke-width="1.6" fill="none"/><text x="290" y="284" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">7</tspan></text><text x="340" y="245" font-size="10" text-anchor="middle" fill="#101828">m4–m7</text><text x="6" y="59" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="26,55 150,55" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="60" cy="55" r="2.5" fill="#101828"/><polyline points="60,55 60,210 150,210" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="124" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="26,120 150,120" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="85" cy="120" r="2.5" fill="#101828"/><polyline points="85,120 85,275 150,275" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="334" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">2</tspan></text><polyline points="26,330 200,330 200,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="115" cy="330" r="2.5" fill="#101828"/><polyline points="115,330 115,165" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="115,165 125,165" stroke="#101828" stroke-width="1.6" fill="none"/><path d="M 125 154 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="150" cy="165" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="153,165 200,165 200,145" stroke="#101828" stroke-width="1.6" fill="none"/><text x="170" y="160" font-size="10" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">2</tspan><tspan dy="-3">′</tspan></text></svg>
```

*চিত্র: দুটো 2-to-4 decoder দিয়ে বানানো 3-to-8 decoder। $A_2$ সরাসরি নিচেরটার enable-এ যায়, আর NOT gate হয়ে উপরেরটার enable-এ যায়।*

**আরও বড় উদাহরণ:** একটা **6-to-64 decoder** বানানো যায় **চারটা 4-to-16 decoder আর একটা 2-to-4 decoder** দিয়ে। উপরের দুটো bit (MSB দিকের) যায় 2-to-4 decoder-এ, যার চারটা output চারটা 4-to-16 decoder-এর enable চালায়; নিচের চারটা bit যায় চারটা 4-to-16 decoder-এই।

### মনে রাখো

- 3-to-8 decoder: ৩টা NOT + ৮টা AND gate (তিন-input-এর); $A_2$ হলো MSB।
- $D_0$–$D_7$-এর মধ্যে যেকোনো সময় শুধু একটা 1।
- Expansion-এর জন্য **enable থাকা** decoder লাগে।
- দুটো 2-to-4 দিয়ে 3-to-8: $A_1, A_0$ দুটোতেই; $\overline{A_2}$ → উপরের E ($D_0$–$D_3$), $A_2$ → নিচের E ($D_4$–$D_7$)।
- 6-to-64 = চারটা 4-to-16 + একটা 2-to-4।

## 2.3 NAND Gate দিয়ে Decoder (Active-LOW Output)

### সহজ ভাষায়

কিছু decoder AND gate-এর বদলে **NAND** gate দিয়ে বানানো হয়। তখন সবকিছু উল্টে যায়: output-গুলো সাধারণত **1** থাকে, আর বেছে নেওয়া output-টা **0** হয়। ভাবো, ক্লাসে সবাই দাঁড়িয়ে আছে, আর যার রোল নম্বর ডাকা হলো সে **বসে পড়ে**। একে বলে **active-LOW** output: "0 মানে বেছে নেওয়া হয়েছে"।

### সংজ্ঞা (পরীক্ষায় লেখার মতো)

**NAND gate-এর decoder** (active-LOW decoder) হলো এমন decoder, যেখানে input কোডের সাথে মেলা output-টা ছাড়া বাকি সব output 1, আর মেলা output-টা 0। এর output-গুলো হলো **উল্টানো minterm** $\overline{D_0}, \overline{D_1}, \dots$। এর enable-ও সাধারণত **active-LOW** ($\overline{E}$): $\overline{E} = 0$ হলেই শুধু decoder কাজ করে।

### কীভাবে কাজ করে

Enable ছাড়া (2-to-4, NAND gate):

| দশমিক | $A_1$ | $A_0$ | $\overline{D_0}$ | $\overline{D_1}$ | $\overline{D_2}$ | $\overline{D_3}$ |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 | 0 | 1 | 1 |
| 2 | 1 | 0 | 1 | 1 | 0 | 1 |
| 3 | 1 | 1 | 1 | 1 | 1 | 0 |

⚠️ **PDF-এর ভুল সংশোধন:** PDF-এর ৪ নম্বর table-এ দশমিক 2-এর সারিতে input লেখা 11। এটা হবে **$A_1A_0 = 10$** (৫ নম্বর table-এও একই ভুল)।

Active-LOW enable $\overline{E}$ সহ (PDF-এ লেখা E′):

| $\overline{E}$ | $A_1$ | $A_0$ | $\overline{D_0}$ | $\overline{D_1}$ | $\overline{D_2}$ | $\overline{D_3}$ |
|---|---|---|---|---|---|---|
| 1 | X | X | 1 | 1 | 1 | 1 |
| 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 0 | 0 | 1 | 1 | 0 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 0 | 1 | 1 | 1 | 1 | 1 | 0 |

Circuit যেভাবে বানানো:

1. Enable পিনে আসে $\overline{E}$। একটা NOT gate একে $E$ বানায় (তাই $\overline{E} = 0$ হলে E = 1)।
2. দুটো NOT gate বানায় $\overline{A_1}$ আর $\overline{A_0}$।
3. চারটা তিন-input-এর **NAND** gate প্রতিটা E আর একটা করে input সংমিশ্রণ পায়।

Expression:

- $\overline{D_0} = \overline{E\,\overline{A_1}\,\overline{A_0}}$, $\overline{D_1} = \overline{E\,\overline{A_1}A_0}$
- $\overline{D_2} = \overline{E\,A_1\overline{A_0}}$, $\overline{D_3} = \overline{E\,A_1A_0}$

$\overline{E} = 1$ হলে E = 0, তাই প্রতিটা NAND gate 1 দেয়: decoder **বন্ধ**, কোনো minterm বাছা হয় না। $\overline{E} = 0$ হলে ঠিক একটা output 0 হয় — $A_1A_0$ যে minterm বেছে নেয় সেটা।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 315" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><text x="6" y="34" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="26,30 40,30 40,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="30" r="2.5" fill="#101828"/><path d="M 50 19 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="75" cy="30" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="40,30 50,30" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="78,30 90,30 90,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="64" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="26,60 110,60 110,300" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="60" r="2.5" fill="#101828"/><path d="M 120 49 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="145" cy="60" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="110,60 120,60" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="148,60 160,60 160,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="94" font-size="12" text-anchor="start" fill="#101828">E′</text><polyline points="26,90 30,90" stroke="#101828" stroke-width="1.6" fill="none"/><path d="M 30 79 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="55" cy="90" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="58,90 200,90 200,300" stroke="#101828" stroke-width="1.6" fill="none"/><text x="94" y="112" font-size="10" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan><tspan dy="-3">′</tspan></text><text x="164" y="112" font-size="10" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan><tspan dy="-3">′</tspan></text><text x="204" y="112" font-size="10" text-anchor="start" fill="#101828">E</text><polyline points="90,127.5 250,127.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="90" cy="127.5" r="2.5" fill="#101828"/><polyline points="160,135 250,135" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="160" cy="135" r="2.5" fill="#101828"/><polyline points="200,142.5 250,142.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="200" cy="142.5" r="2.5" fill="#101828"/><path d="M 250 120 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="286.5" cy="135" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="290,135 325,135" stroke="#101828" stroke-width="1.6" fill="none"/><text x="330" y="139" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan><tspan dy="-3">′</tspan></text><polyline points="90,175.5 250,175.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="90" cy="175.5" r="2.5" fill="#101828"/><polyline points="110,183 250,183" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="183" r="2.5" fill="#101828"/><polyline points="200,190.5 250,190.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="200" cy="190.5" r="2.5" fill="#101828"/><path d="M 250 168 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="286.5" cy="183" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="290,183 325,183" stroke="#101828" stroke-width="1.6" fill="none"/><text x="330" y="187" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan><tspan dy="-3">′</tspan></text><polyline points="40,223.5 250,223.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="223.5" r="2.5" fill="#101828"/><polyline points="160,231 250,231" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="160" cy="231" r="2.5" fill="#101828"/><polyline points="200,238.5 250,238.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="200" cy="238.5" r="2.5" fill="#101828"/><path d="M 250 216 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="286.5" cy="231" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="290,231 325,231" stroke="#101828" stroke-width="1.6" fill="none"/><text x="330" y="235" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan><tspan dy="-3">′</tspan></text><polyline points="40,271.5 250,271.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="271.5" r="2.5" fill="#101828"/><polyline points="110,279 250,279" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="110" cy="279" r="2.5" fill="#101828"/><polyline points="200,286.5 250,286.5" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="200" cy="286.5" r="2.5" fill="#101828"/><path d="M 250 264 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="286.5" cy="279" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="290,279 325,279" stroke="#101828" stroke-width="1.6" fill="none"/><text x="330" y="283" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan><tspan dy="-3">′</tspan></text></svg>
```

*চিত্র: NAND gate দিয়ে active-LOW enable সহ 2-to-4 decoder। যে output LOW হয়, সেটাই বেছে নেওয়া output।*

### মনে রাখো

- NAND decoder: বেছে নেওয়া output = **0**, বাকি সব = 1 (active-LOW output)।
- Output-গুলো উল্টানো minterm, যেমন $\overline{D_2} = \overline{EA_1\overline{A_0}}$।
- Active-LOW enable: $\overline{E} = 0$ হলে কাজ করে; $\overline{E} = 1$ হলে সব output 1।
- Table-এর ২ নম্বর সারির input **10**, 11 না (PDF-এর ছাপার ভুল)।

## 2.4 Decoder দিয়ে Combinational Circuit (Full Adder) বানানো

### সহজ ভাষায়

Decoder আগে থেকেই তার input-গুলোর **সব minterm** দিয়ে দেয়। যেকোনো Boolean function আসলে কিছু minterm-এর যোগফল (OR)। তাই কোনো function বানাতে শুধু **ঠিক decoder output-গুলো বেছে নিয়ে OR করলেই হয়**। এটা বুফে খাবারের মতো: decoder টেবিলে সব খাবার সাজিয়ে রাখে, আর প্রতিটা OR gate শুধু তার function-এর দরকারি খাবারগুলো তুলে নেয়।

### সংজ্ঞা (পরীক্ষায় লেখার মতো)

n টা input আর m টা output-এর যেকোনো combinational circuit বানানো যায় **একটা n-to-$2^n$ decoder আর m টা OR gate** দিয়ে: প্রতিটা output-কে minterm-এর যোগফল হিসেবে লেখো, আর সেই minterm-গুলোর decoder output একটা OR gate-এ যুক্ত করো। Function **সরল করার দরকার নেই**, কারণ decoder minterm দিয়ে কাজ করে, সরল করা গুণফল দিয়ে না। একই input চলকের function হলে একটা decoder দিয়েই যত খুশি output বানানো যায়।

### কীভাবে কাজ করে

**Full adder:** তিনটা bit X, Y, Z যোগ করে যোগফল S (Sum) আর হাতে-থাকা C (Carry) দেয়।

| দশমিক | X | Y | Z | S | C |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 | 0 |
| 2 | 0 | 1 | 0 | 1 | 0 |
| 3 | 0 | 1 | 1 | 0 | 1 |
| 4 | 1 | 0 | 0 | 1 | 0 |
| 5 | 1 | 0 | 1 | 0 | 1 |
| 6 | 1 | 1 | 0 | 0 | 1 |
| 7 | 1 | 1 | 1 | 1 | 1 |

ধাপগুলো:

1. যে সারিতে output 1, সেগুলো পড়ো: $S(X,Y,Z) = \sum m(1,2,4,7)$ আর $C(X,Y,Z) = \sum m(3,5,6,7)$।
2. Input ৩টা → **3-to-8 decoder** নাও। X যুক্ত করো MSB input-এ ($2^2$), Y দাও $2^1$-এ, Z দাও $2^0$-এ (LSB)।
3. S-এর জন্য একটা চার-input-এর OR gate আঁকো, আর decoder-এর **1, 2, 4, 7** নম্বর output তাতে যুক্ত করো।
4. C-এর জন্য আরেকটা চার-input-এর OR gate আঁকো, আর **3, 5, 6, 7** যুক্ত করো।
5. Output 7 দুটো OR gate-এই যায় (সংযোগ বিন্দু দিয়ে দেখানো)। Output 0 কাজে লাগে না।

যাচাই: X = 1, Y = 1, Z = 0 → decoder-এর output 6 HIGH → এটা শুধু C gate-এ যায় → S = 0, C = 1 (1 + 1 + 0 = binary-তে 10)। ✔

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 345" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><rect x="80" y="25" width="80" height="305" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="120" y="168" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">3-to-8</text><text x="120" y="184" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">Decoder</text><polyline points="26,60 80,60" stroke="#101828" stroke-width="1.6" fill="none"/><text x="10" y="64" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">X</text><text x="85" y="64" font-size="10" text-anchor="start" fill="#101828">2²</text><polyline points="26,95 80,95" stroke="#101828" stroke-width="1.6" fill="none"/><text x="10" y="99" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text><text x="85" y="99" font-size="10" text-anchor="start" fill="#101828">2¹</text><polyline points="26,130 80,130" stroke="#101828" stroke-width="1.6" fill="none"/><text x="10" y="134" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Z</text><text x="85" y="134" font-size="10" text-anchor="start" fill="#101828">2⁰</text><text x="85" y="38" font-size="9" text-anchor="start" fill="#101828">MSB</text><polyline points="160,42 172,42" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="46" font-size="11" text-anchor="end" fill="#101828">0</text><polyline points="160,80 172,80" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="84" font-size="11" text-anchor="end" fill="#101828">1</text><polyline points="160,118 172,118" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="122" font-size="11" text-anchor="end" fill="#101828">2</text><polyline points="160,156 172,156" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="160" font-size="11" text-anchor="end" fill="#101828">3</text><polyline points="160,194 172,194" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="198" font-size="11" text-anchor="end" fill="#101828">4</text><polyline points="160,232 172,232" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="236" font-size="11" text-anchor="end" fill="#101828">5</text><polyline points="160,270 172,270" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="274" font-size="11" text-anchor="end" fill="#101828">6</text><polyline points="160,308 172,308" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="312" font-size="11" text-anchor="end" fill="#101828">7</text><polyline points="172,80 200,80 200,76 289.5,76" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,118 212,118 212,88 293.5,88" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,194 224,194 224,100 293.5,100" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,308 236,308 236,112 289.5,112" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,156 262,156 262,241 289.5,241" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,232 250,232 250,253 293.5,253" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="172,270 274,270 274,265 293.5,265" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="236" cy="277" r="2.5" fill="#101828"/><polyline points="236,277 289.5,277" stroke="#101828" stroke-width="1.6" fill="none"/><path d="M 285 70 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><path d="M 285 235 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="345.8,94 350,94" stroke="#101828" stroke-width="1.6" fill="none"/><text x="354" y="99" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">S</text><polyline points="345.8,259 350,259" stroke="#101828" stroke-width="1.6" fill="none"/><text x="354" y="264" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">C</text><text x="300" y="62" font-size="10" text-anchor="middle" fill="#101828">Σm(1,2,4,7)</text><text x="300" y="227" font-size="10" text-anchor="middle" fill="#101828">Σm(3,5,6,7)</text></svg>
```

*চিত্র: 3-to-8 decoder আর দুটো OR gate দিয়ে full adder: S = Σm(1,2,4,7), C = Σm(3,5,6,7)।*

### মনে রাখো

- Decoder + OR gate দিয়ে **যেকোনো** function বানানো যায়: n-to-$2^n$ decoder + প্রতি output-এ একটা OR gate।
- Truth table থেকে প্রতিটা output-কে $\sum m(\dots)$ আকারে লেখো; **K-map দিয়ে সরল করার দরকার নেই**।
- Full adder: $S = \sum m(1,2,4,7)$, $C = \sum m(3,5,6,7)$।
- X-কে MSB ($2^2$) input-এ রাখো, নইলে minterm-এর নম্বর বদলে যাবে।
- দুই function-এ থাকা minterm (এখানে 7) দুটো OR gate-এই যুক্ত হয়।

## 2.5 Encoder — Octal থেকে Binary (8-to-3)

### সহজ ভাষায়

**Encoder** decoder-এর **উল্টো** কাজ করে। ক্যালকুলেটরের কি-প্যাডের কথা ভাবো: তুমি একটা বোতাম চাপো (ধরো 5), আর circuit তার binary কোড (101) পাঠায়। অনেকগুলো input লাইন, তার মধ্যে **একটাই** চাপা, আর output হলো সেই লাইনের binary নম্বর।

### সংজ্ঞা (পরীক্ষায় লেখার মতো)

**Encoder** হলো এমন combinational circuit, যা decoder-এর উল্টো কাজ করে। এতে $2^n$ টা input লাইন আর n টা output লাইন থাকে; **একসাথে শুধু একটা input 1 (সক্রিয়)** থাকে, আর output সেই সক্রিয় input-এর binary কোড দেয়। **Octal-to-binary (8-to-3) encoder**-এ ৮টা input $E_0$–$E_7$ (প্রতিটা octal অঙ্কের জন্য একটা) আর ৩টা output $A_2A_1A_0$ থাকে।

### কীভাবে কাজ করে

| $E_7$ | $E_6$ | $E_5$ | $E_4$ | $E_3$ | $E_2$ | $E_1$ | $E_0$ | $A_2$ | $A_1$ | $A_0$ | কোড |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 2 |
| 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 3 |
| 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 4 |
| 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 5 |
| 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 6 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 7 |

শুধু এই ৮টা সারিই **বৈধ** (ঠিক একটা input 1)। ৮টা input চলকের জন্য K-map ব্যবহার করা যায় না, তাই expression সরাসরি table থেকে পড়ি:

1. কোড 1, 3, 5, 7-এ $A_0$ = 1 → $A_0 = E_1 + E_3 + E_5 + E_7$
2. কোড 2, 3, 6, 7-এ $A_1$ = 1 → $A_1 = E_2 + E_3 + E_6 + E_7$
3. কোড 4, 5, 6, 7-এ $A_2$ = 1 → $A_2 = E_4 + E_5 + E_6 + E_7$

অর্থাৎ encoder হলো শুধু **তিনটা চার-input-এর OR gate**। $E_0$ কোনো gate-এ যুক্ত না (কোড 000-তে কোথাও 1 লাগে না)।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 300" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><text x="30" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">0</tspan></text><polyline points="30,30 30,50" stroke="#101828" stroke-width="1.6" fill="none"/><text x="55" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">1</tspan></text><polyline points="55,30 55,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="80" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">2</tspan></text><polyline points="80,30 80,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="105" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">3</tspan></text><polyline points="105,30 105,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="130" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">4</tspan></text><polyline points="130,30 130,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="155" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">5</tspan></text><polyline points="155,30 155,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="180" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">6</tspan></text><polyline points="180,30 180,285" stroke="#101828" stroke-width="1.6" fill="none"/><text x="205" y="20" font-size="11" text-anchor="middle" fill="#101828">E<tspan font-size="9" dy="3">7</tspan></text><polyline points="205,30 205,285" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="55,51 274.5,51" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="55" cy="51" r="2.5" fill="#101828"/><polyline points="105,63 278.5,63" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="63" r="2.5" fill="#101828"/><polyline points="155,75 278.5,75" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="155" cy="75" r="2.5" fill="#101828"/><polyline points="205,87 274.5,87" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="205" cy="87" r="2.5" fill="#101828"/><path d="M 270 45 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="330.8,69 345,69" stroke="#101828" stroke-width="1.6" fill="none"/><text x="349" y="73" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text><polyline points="80,131 274.5,131" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="80" cy="131" r="2.5" fill="#101828"/><polyline points="105,143 278.5,143" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="143" r="2.5" fill="#101828"/><polyline points="180,155 278.5,155" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="180" cy="155" r="2.5" fill="#101828"/><polyline points="205,167 274.5,167" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="205" cy="167" r="2.5" fill="#101828"/><path d="M 270 125 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="330.8,149 345,149" stroke="#101828" stroke-width="1.6" fill="none"/><text x="349" y="153" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><polyline points="130,211 274.5,211" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="130" cy="211" r="2.5" fill="#101828"/><polyline points="155,223 278.5,223" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="155" cy="223" r="2.5" fill="#101828"/><polyline points="180,235 278.5,235" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="180" cy="235" r="2.5" fill="#101828"/><polyline points="205,247 274.5,247" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="205" cy="247" r="2.5" fill="#101828"/><path d="M 270 205 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="330.8,229 345,229" stroke="#101828" stroke-width="1.6" fill="none"/><text x="349" y="233" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">2</tspan></text></svg>
```

*চিত্র: তিনটা চার-input-এর OR gate দিয়ে octal-to-binary (8-to-3) encoder। $E_0$ যুক্ত নয়।*

**সাধারণ encoder-এর প্রধান সীমাবদ্ধতা:**

1. **ঠিক একটা input সক্রিয় থাকতেই হবে।** দুটো input একসাথে 1 হলে output ভুল আসে। উদাহরণ: $E_3 = E_6 = 1$ হলে $A_2A_1A_0 = 111$ (= 7), যা 3-ও না, 6-ও না।
2. **সব-শূন্যের দ্ব্যর্থতা।** Output 000 আসে দুই ক্ষেত্রে: **$E_0 = 1$** হলে, আর **কোনো input 1 না থাকলে**। Output দেখে এই দুটো আলাদা করা যায় না।

সমাধান: (১) **priority encoder** ব্যবহার করো, যা সবচেয়ে বেশি অগ্রাধিকারের সক্রিয় input-এর কোড দেয়; (২) একটা **valid output V** যোগ করো, কোনো input সক্রিয় না থাকলে যা 0 হয় (টপিক 2.6)।

### মনে রাখো

- Encoder: $2^n$ টা input → n টা output; decoder-এর উল্টো।
- $A_0 = E_1+E_3+E_5+E_7$, $A_1 = E_2+E_3+E_6+E_7$, $A_2 = E_4+E_5+E_6+E_7$।
- ৩টা OR gate (প্রতিটা চার-input-এর) দিয়ে বানানো; $E_0$ লাগে না।
- $E_3 = E_6 = 1$ → ভুল output 111।
- 000 মানে হতে পারে "$E_0$ সক্রিয়" অথবা "কিছুই সক্রিয় না"।

## 2.6 Priority Encoder (4-to-2)

### সহজ ভাষায়

কুইজ প্রতিযোগিতায় দুজন একসাথে বাজার চাপলে বিচারককে ঠিক করতে হয় কে আগে। **Priority encoder**-এ এমন একটা নিয়ম থাকে: **যে input-এর নম্বর বড়, সে-ই জেতে**। এতে একটা **valid বাতি V**-ও থাকে: V = 1 মানে "কেউ চেপেছে", V = 0 মানে "কেউ চাপেনি"। এতে সাধারণ encoder-এর দুটো সমস্যাই মিটে যায়।

### সংজ্ঞা (পরীক্ষায় লেখার মতো)

**Priority encoder** হলো এমন encoder, যেখানে একাধিক input 1 হলে **সবচেয়ে বেশি অগ্রাধিকারের** (এখানে সবচেয়ে বড় নম্বরের) input-এর binary কোড output-এ আসে। এতে একটা **valid output V** থাকে, যা অন্তত একটা input 1 হলে 1, আর সব input 0 হলে 0। 4-to-2 priority encoder-এর input $E_3$–$E_0$ ($E_3$-এর অগ্রাধিকার সবচেয়ে বেশি) আর output $A_1$, $A_0$ ও V।

### কীভাবে কাজ করে

পূর্ণ truth table (১৬টা সারি):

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

ছোট আকারের table (input দিকে X = "0 বা 1, কিছু যায় আসে না"):

| সারি | $E_3$ | $E_2$ | $E_1$ | $E_0$ | $A_1$ | $A_0$ | V | কয়টা সংমিশ্রণ |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | X | X | 0 | ১টা (অবৈধ input) |
| 2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | ১টা |
| 3 | 0 | 0 | 1 | X | 0 | 1 | 1 | ২টা |
| 4 | 0 | 1 | X | X | 1 | 0 | 1 | ৪টা |
| 5 | 1 | X | X | X | 1 | 1 | 1 | ৮টা |

1 + 1 + 2 + 4 + 8 = 16, তাই ৫টা সারি সবগুলো ১৬টা সংমিশ্রণ ঢেকে ফেলে।

**$A_1$-এর K-map** (সারি $E_3E_2$, কলাম $E_1E_0$):

| $E_3E_2$ ↓ $E_1E_0$ → | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | X | 0 | 0 | 0 |
| 01 | 1 | 1 | 1 | 1 |
| 11 | 1 | 1 | 1 | 1 |
| 10 | 1 | 1 | 1 | 1 |

দল: সারি 11 + 10 (৮ ঘরের দল) → $E_3$; সারি 01 + 11 (৮ ঘরের দল) → $E_2$। তাই $A_1 = E_3 + E_2$।

**$A_0$-এর K-map:**

| $E_3E_2$ ↓ $E_1E_0$ → | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | X | 0 | 1 | 1 |
| 01 | 0 | 0 | 0 | 0 |
| 11 | 1 | 1 | 1 | 1 |
| 10 | 1 | 1 | 1 | 1 |

দল: সারি 11 + 10 (৮ ঘর) → $E_3$; সারি 00 আর 10-এর কলাম 11 + 10 (৪ ঘরের দল, যা উপরের সারি থেকে নিচের সারিতে ঘুরে মেলে) → $E_1\overline{E_2}$। তাই $A_0 = E_3 + E_1\overline{E_2}$।

⚠️ **PDF-এর ভুল সংশোধন:** PDF-এর ১২ নম্বর চিত্রে এই দ্বিতীয় ফলাফলের নাম লেখা "$A_2$"। 4-to-2 encoder-এ কোনো $A_2$ নেই; এটা **$A_0$**।

**Valid bit:** শুধু সব input 0 হলেই V = 0, তাই $V = E_3 + E_2 + E_1 + E_0$।

দুটো map-এই "কিছু যায় আসে না" ঘর (0000)-কে 0 ধরা হয়েছে; এতে সমস্যা নেই, কারণ V = 0 ওই অবস্থাকে অবৈধ বলে চিহ্নিত করে।

Circuit: V-এর জন্য একটা চার-input-এর OR gate, $A_1$-এর জন্য একটা দুই-input-এর OR gate, আর $A_0$-এর জন্য $E_2$-তে একটা NOT gate, $E_1\overline{E_2}$ বানাতে একটা AND gate, আর $E_3$-এর সাথে একটা দুই-input-এর OR gate।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 370 330" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><text x="6" y="30" font-size="12" text-anchor="start" fill="#101828">E<tspan font-size="9" dy="3">3</tspan></text><polyline points="26,26 40,26 40,320" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="56" font-size="12" text-anchor="start" fill="#101828">E<tspan font-size="9" dy="3">2</tspan></text><polyline points="26,52 70,52 70,320" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="82" font-size="12" text-anchor="start" fill="#101828">E<tspan font-size="9" dy="3">1</tspan></text><polyline points="26,78 140,78 140,320" stroke="#101828" stroke-width="1.6" fill="none"/><text x="6" y="108" font-size="12" text-anchor="start" fill="#101828">E<tspan font-size="9" dy="3">0</tspan></text><polyline points="26,104 165,104 165,162" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="40,121 289.5,121" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="121" r="2.5" fill="#101828"/><polyline points="70,133 293.5,133" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="70" cy="133" r="2.5" fill="#101828"/><polyline points="140,145 293.5,145" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="140" cy="145" r="2.5" fill="#101828"/><polyline points="165,157 289.5,157" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="165" cy="157" r="2.5" fill="#101828"/><path d="M 285 115 q16 24 0 48 q38.4 0 60.8 -24 q-22.4 -24 -60.8 -24 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="345.8,139 350,139" stroke="#101828" stroke-width="1.6" fill="none"/><text x="354" y="143" font-size="12" text-anchor="start" fill="#101828">V</text><polyline points="40,193 289.9,193" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="193" r="2.5" fill="#101828"/><polyline points="70,207 289.9,207" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="70" cy="207" r="2.5" fill="#101828"/><path d="M 285 185 q10 15 0 30 q24 0 38 -15 q-14 -15 -38 -15 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="323,200 350,200" stroke="#101828" stroke-width="1.6" fill="none"/><text x="354" y="204" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">1</tspan></text><circle cx="70" cy="235" r="2.5" fill="#101828"/><polyline points="70,235 85,235" stroke="#101828" stroke-width="1.6" fill="none"/><path d="M 85 224 l22 11 l-22 11 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><circle cx="110" cy="235" r="3" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><text x="118" y="229" font-size="10" text-anchor="start" fill="#101828">E<tspan font-size="9" dy="3">2</tspan><tspan dy="-3">′</tspan></text><polyline points="113,235 180,235 180,260 195,260" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="140,274 195,274" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="140" cy="274" r="2.5" fill="#101828"/><path d="M 195 252 h18 a15 15 0 0 1 0 30 h-18 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="40,300 262,300 262,263 289.9,263" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="40" cy="300" r="2.5" fill="#101828"/><polyline points="228,267 289.9,267" stroke="#101828" stroke-width="1.6" fill="none"/><path d="M 285 255 q10 15 0 30 q24 0 38 -15 q-14 -15 -38 -15 z" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="323,270 350,270" stroke="#101828" stroke-width="1.6" fill="none"/><text x="354" y="274" font-size="12" text-anchor="start" fill="#101828">A<tspan font-size="9" dy="3">0</tspan></text></svg>
```

*চিত্র: 4-to-2 priority encoder: $A_1 = E_3 + E_2$, $A_0 = E_3 + E_1\overline{E_2}$, $V = E_3 + E_2 + E_1 + E_0$।*

উদাহরণ: $E_3E_2E_1E_0 = 0110$ → সবচেয়ে বড় সক্রিয় input $E_2$ → $A_1A_0 = 10$, V = 1।

### মনে রাখো

- নম্বর যত বড়, অগ্রাধিকার তত বেশি; $E_3$ সবাইকে হারায়।
- $A_1 = E_3 + E_2$, $A_0 = E_3 + E_1\overline{E_2}$, $V = E_3+E_2+E_1+E_0$।
- V = 0 মানে "কোনো input সক্রিয় না" → $A_1A_0$-এর মান গুরুত্বহীন।
- ছোট table: ৫টা সারি, যা 1 + 1 + 2 + 4 + 8 = 16 টা সংমিশ্রণ ঢাকে।
- PDF-এর ১২ নম্বর চিত্রের "A2" আসলে $A_0$।
