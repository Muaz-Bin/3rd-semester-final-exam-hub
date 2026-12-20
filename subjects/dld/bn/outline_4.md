# BLOCK 4 (Part 4, Sequential): Counters

## 4.1 Asynchronous (Ripple) Counter ও MOD সংখ্যা

### সহজ ভাষায়

**Register** মানে কয়েকটি flip-flop পাশাপাশি রাখা; প্রতিটি flip-flop একটি bit মনে রাখে। **Counter** হলো এমন একটি register যা প্রতিটি clock pulse-এ একটি নির্দিষ্ট তালিকার পরের সংখ্যায় যায়, ঠিক গেটের সেই গোনার যন্ত্রের মতো, যেটায় কেউ ঢুকলেই ১ যোগ হয়।

**Ripple counter**-এ শুধু প্রথম flip-flop আসল clock পায়। তার output দ্বিতীয় flip-flop-এর clock হয়, দ্বিতীয়টির output তৃতীয়টির clock হয়, এভাবে চলে। পরিবর্তনটা এক flip-flop থেকে পরেরটায় যায় সারি করে দাঁড় করানো ডমিনোর মতো, বা পানিতে ঢেউ ছড়ানোর মতো। তাই একে "ripple" counter বলে।

### সংজ্ঞা (পরীক্ষায় লেখার মতো)

- **Register:** একটি binary সংখ্যা জমা রাখার জন্য কয়েকটি flip-flop-এর দল।
- **Counter:** এমন একটি register যা clock pulse দিলে **আগে থেকে ঠিক করা একটি ক্রমে অবস্থা বদলায়**।
- **Asynchronous (ripple) counter:** এমন counter যেখানে **শুধু প্রথম flip-flop বাইরের clock পায়**, আর পরের প্রতিটি flip-flop-এর clock input হলো **আগের flip-flop-এর output**। তাই flip-flop গুলো একসাথে বদলায় না।
- **MOD সংখ্যা:** একটি পূর্ণ চক্রে, শুরুর অবস্থায় ফেরার আগে, counter যতগুলো **আলাদা অবস্থা** পার হয়। $N$টি flip-flop থাকলে: $\text{MOD} = 2^N$।

### কীভাবে কাজ করে

**4-bit ripple counter (চিত্র 7-1)।** চারটি J-K flip-flop A, B, C, D; সবগুলোর $J = K = 1$, তাই প্রতিটি তার CLK input-এর **নেগেটিভ edge**-এ (HIGH → LOW) **toggle** করে (উল্টো অবস্থায় যায়)।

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
<text x="190" y="144" font-size="11" fill="#101828" text-anchor="middle">সব J = K = 1 (toggle)</text>
</svg>
```

*চিত্র: 4-bit asynchronous (ripple) counter। Clock শুধু A-তে যায়; A দেয় B-এর clock, B দেয় C-এর, C দেয় D-এর। (স্লাইডে একই circuit ডান থেকে বামে D C B A হিসেবে আঁকা।)*

ধাপে ধাপে:

1. Clock-এর **প্রতিটি** নামা edge-এ A toggle করে।
2. **A যখন 1 থেকে 0 হয়**, তখন B toggle করে।
3. **B নামলে** C toggle করে; **C নামলে** D toggle করে।
4. DCBA পড়লে (D = MSB, A = LSB) binary গণনা পাই: 0000, 0001, 0010 … 1111।
5. ১৬তম pulse-এ চারটিই 0 হয়ে যায়: counter আবার 0000-তে **ফিরে আসে** আর নতুন করে শুরু করে।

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
<text x="4" y="200" font-size="10" fill="#101828" font-weight="bold">গণনা</text>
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
<text x="333" y="214" font-size="10" fill="#7c2d12" text-anchor="end">↑ ১৬তম pulse: আবার 0000</text>
</svg>
```

*চিত্র: 4-bit ripple counter-এর waveform। A বদলায় clock-এর প্রতিটি নামা edge-এ, B বদলায় A-এর প্রতিটি নামা edge-এ, এভাবে।*

**ফ্রিকোয়েন্সি ভাগ।** Waveform দেখো: A-এর ফ্রিকোয়েন্সি clock-এর অর্ধেক, B-এর এক-চতুর্থাংশ, C-এর এক-অষ্টমাংশ, D-এর এক-ষোড়শাংশ। অর্থাৎ প্রতিটি flip-flop ফ্রিকোয়েন্সিকে 2 দিয়ে ভাগ করে, আর শেষ flip-flop দেয় $f_{out} = \dfrac{f_{clock}}{\text{MOD}}$।

| Output | A | B | C | D |
|---|---|---|---|---|
| ফ্রিকোয়েন্সি | $f/2$ | $f/4$ | $f/8$ | $f/16$ |

**3-bit MOD-8 counter (চিত্র 5-47) ও তার অবস্থা-পরিবর্তন চিত্র।** তিনটি flip-flop ($Q_0, Q_1, Q_2$) থাকলে গণনা চলে 000 → 001 → … → 111 → 000। মোট $2^3 = 8$টি অবস্থা, তাই এটি **MOD-8 counter**। $Q_0$ দেয় $f/2$, $Q_1$ দেয় $f/4$, $Q_2$ দেয় $f/8$। **অবস্থা-পরিবর্তন চিত্রে** প্রতিটি অবস্থা একটি বৃত্ত; প্রতিটি তীর একটি clock pulse।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 280" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12">
<defs><marker id="s41b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<path d="M 211.2 48.8 Q 230.7 41.7 238.5 60.1" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#s41b)"/>
<path d="M 269.5 90.5 Q 288.3 99.3 280.8 117.8" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#s41b)"/>
<path d="M 281.2 161.2 Q 288.3 180.7 269.9 188.5" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#s41b)"/>
<path d="M 239.5 219.5 Q 230.7 238.3 212.2 230.8" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#s41b)"/>
<path d="M 168.8 231.2 Q 149.3 238.3 141.5 219.9" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#s41b)"/>
<path d="M 110.5 189.5 Q 91.7 180.7 99.2 162.2" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#s41b)"/>
<path d="M 98.8 118.8 Q 91.7 99.3 110.1 91.5" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#s41b)"/>
<path d="M 140.5 60.5 Q 149.3 41.7 167.8 49.2" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#s41b)"/>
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
<text x="190" y="154" font-size="10" fill="#101828" text-anchor="middle">১টি তীর = ১টি clock pulse</text>
</svg>
```

*চিত্র: MOD-8 counter-এর অবস্থা-পরিবর্তন চিত্র। ৮টি pulse-এর পরে তুমি আবার শুরুর জায়গায়।*

**MOD সংখ্যার কিছু তথ্য।**

| Flip-flop সংখ্যা $N$ | MOD $= 2^N$ | গণনা শুরু | শেষ $2^N - 1$ |
|---|---|---|---|
| 3 | 8 | 000 | 111 (7) |
| 4 | 16 | 0000 | 1111 (15) |
| 6 | 64 | 000000 | 111111 (63) |
| 10 | 1024 | 0 | 1023 |

**উদাহরণ 7-1।** একটি 4-bit counter 0000 থেকে শুরু করে পরে 0011 দেখাচ্ছে। কয়টি pulse এসেছে? উত্তর 3 হতে পারে, কিন্তু counter হয়তো এক বা একাধিকবার ঘুরে এসেছে। তাই 3, 19 (16 + 3), 35 (32 + 3), 51 … যেকোনোটা হতে পারে। সাধারণভাবে $3 + 16k$।

**উদাহরণ 7-2।** ১০০০টি জিনিস গুনতে হলে লাগবে $2^N \ge 1000$। $2^9 = 512$ যথেষ্ট নয়; $2^{10} = 1024$ যথেষ্ট। তাই **১০টি flip-flop** (সর্বোচ্চ গোনে $1111111111_2 = 1023$)।

**উদাহরণ 5-14।** একটি MOD-8 counter 101 অবস্থায় আছে। ১৩টি pulse-এর পরে: ৮টি pulse-এ আবার 101, আরও ৫টিতে 101 → 110 → 111 → 000 → 001 → **010**। (সংক্ষেপে: $(5 + 13) \bmod 8 = 2 = 010$।)

**উদাহরণ 5-15।** ছয়টি flip-flop: MOD $= 2^6 = 64$; 1 MHz clock হলে শেষ flip-flop-এ $1\text{ MHz}/64 = 15.625$ kHz; গোনে 0 থেকে 63; 000000 থেকে ১২৯টি pulse-এর পরে: $129 \bmod 64 = 1$, তাই **000001**।

**Ripple counter-এর ব্যবহার (স্লাইড থেকে):** ফ্রিকোয়েন্সি ভাগ করা (N দিয়ে ভাগ করার counter), কম শক্তি আর কম নয়েজের circuit, asynchronous ডেকেড counter, রিং counter আর জনসন counter।

### মনে রাখো

- শুধু **প্রথম** flip-flop বাইরের clock পায়; বাকিরা আগেরটির output থেকে clock পায়।
- $J = K = 1$ → toggle; নেগেটিভ edge clock → HIGH → LOW edge-এ বদল।
- $\text{MOD} = 2^N$, গোনে $0$ থেকে $2^N - 1$, শেষ flip-flop-এর ফ্রিকোয়েন্সি $= f/\text{MOD}$।
- $p$টি pulse-এর পরের অবস্থা $= (\text{শুরু} + p) \bmod \text{MOD}$।
- "কয়টি flip-flop লাগবে?" প্রশ্নে সবচেয়ে ছোট $N$ নাও যাতে $2^N \ge$ দরকারি সংখ্যা।

## 4.2 Ripple Counter-এ Propagation Delay

### সহজ ভাষায়

কোনো flip-flop সাথে সাথে সাড়া দেয় না। Clock edge-এর পরে output বদলাতে তার একটু সময় লাগে, এটাই **propagation delay** $t_{pd}$। Ripple counter-এ B-কে অপেক্ষা করতে হয় A-এর output বদলানো পর্যন্ত, C-কে B-এর জন্য, এভাবে। Delay গুলো **যোগ হতে থাকে**, লাইনে দাঁড়ানো মানুষের মতো, যেখানে প্রত্যেকে সামনের জনের জন্য অপেক্ষা করে। Clock খুব দ্রুত হলে এক গণনা শেষ হওয়ার আগেই পরের pulse চলে আসে।

### সংজ্ঞা (পরীক্ষায় লেখার মতো)

**Propagation delay ($t_{pd}$)** হলো সক্রিয় clock edge থেকে flip-flop-এর output বদলানো পর্যন্ত সময়। Ripple counter-এ প্রতিটি flip-flop আগেরটির output দিয়ে চালু হয়, তাই delay **জমতে থাকে**: দ্বিতীয় flip-flop প্রথমটির $t_{pd}$ পরে বদলায়, আর **$N$তম flip-flop clock edge-এর $N \times t_{pd}$ সময় পরের আগে বদলাতে পারে না**।

### কীভাবে কাজ করে

চিত্র 7-4: একটি 3-bit ripple counter, clock-এর পর্যায়কাল $T = 1000$ ns, প্রতিটি flip-flop-এর $t_{pd} = 50$ ns।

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
<text x="190" y="220" font-size="10" fill="#475569" text-anchor="middle">(দেখার সুবিধার জন্য delay বড় করে আঁকা)</text>
</svg>
```

*চিত্র: 3-bit ripple counter-এ propagation delay-এর প্রভাব (T = 1000 ns, $t_{pd}$ = 50 ns)।*

1. **Pulse #1:** A বদলায় 0 → 1, **50 ns** পরে।
2. **Pulse #2:** A নামে 50 ns-এ; সেই নামা edge B-কে clock দেয়, তাই B ওঠে আরও 50 ns পরে, অর্থাৎ clock edge-এর **100 ns** পরে।
3. **Pulse #4:** A নামে (50 ns), তারপর B নামে (100 ns), তারপর C ওঠে **150 ns**-এ।

তাই $N$-bit ripple counter-এর সবচেয়ে বেশি মোট delay হলো $N \times t_{pd}$:

| Flip-flop | Clock edge-এর কত পরে বদলায় |
|---|---|
| A (১ম) | $1 \times 50 = 50$ ns |
| B (২য়) | $2 \times 50 = 100$ ns |
| C (৩য়) | $3 \times 50 = 150$ ns |

**এটা সমস্যা কেন।**

- **ভুল (ক্ষণস্থায়ী) অবস্থা:** পরিবর্তন ছড়ানোর সময় counter অল্প সময়ের জন্য ভুল সংখ্যা দেখায়। যেমন 011 থেকে 100-এ যেতে পথে আসে 011 → 010 → 000 → 100। এই সময়ে কোনো circuit (যেমন decoder) গণনা পড়লে ভুল output দিতে পারে।
- **গতির সীমা:** পরের clock edge আসার আগেই সব flip-flop-কে স্থির হতে হবে। সহজ নিয়ম: পর্যায়কাল $T > N \times t_{pd}$, তাই $f_{max} < \dfrac{1}{N \times t_{pd}}$। চিত্র 7-4-এ $150 \text{ ns} \ll 1000 \text{ ns}$, তাই ঠিকঠাক কাজ করে। কিন্তু $t_{pd} = 50$ ns-এর 3-bit counter পর্যায়কাল 100 ns হলে কাজ করবে না, কারণ C বদলাবে 150 ns-এ, তার আগেই পরের pulse এসে যাবে।
- Flip-flop যত বেশি, মোট delay তত বেশি, তাই বড় $N$-এ ripple counter **ধীর**। সমাধান হলো **synchronous counter** (বিষয় 4.3)।

### মনে রাখো

- $N$তম flip-flop-এর delay $= N \times t_{pd}$।
- চিত্র 7-4: 50 ns, 100 ns, 150 ns।
- নিয়ম: $T_{clock} > N \times t_{pd}$ (বা $f_{max} < 1/(N t_{pd})$)।
- Ripple counter সবচেয়ে সরল (সবচেয়ে কম যন্ত্রাংশ), কিন্তু ধীর আর অল্প সময়ের ভুল অবস্থা দেখায়।

## 4.3 Synchronous Counter

### সহজ ভাষায়

Synchronous counter-এ **প্রতিটি flip-flop একই সময়ে একই clock পায়**, ঠিক সৈন্যদের মতো, যারা ঢোলের বাড়ি পড়লেই একসাথে পা ফেলে। কোনো flip-flop তখনই toggle করে যখন তার J আর K input তাকে বলে। J/K input আসে নিচের bit গুলোর AND gate থেকে, তাই যে flip-flop গুলোর বদলানো দরকার, তারা কারও জন্য অপেক্ষা না করে **একসাথে** বদলায়।

### সংজ্ঞা (পরীক্ষায় লেখার মতো)

**Synchronous counter** হলো এমন counter যেখানে **clock একই সাথে প্রতিটি flip-flop-এ দেওয়া হয়**, ফলে input clock-এর তালে তালে সব flip-flop একই সময়ে অবস্থা বদলায়।

### কীভাবে কাজ করে

**Synchronous MOD-16 counter (চিত্র 7-5)।** চারটি J-K flip-flop, সবগুলো একই নেগেটিভ edge clock-এ। প্রতিটির J আর K একসাথে জোড়া, তাই $J = K = 1$ হলে toggle করে আর $J = K = 0$ হলে আগের অবস্থা ধরে রাখে।

নিয়ম: **কোনো bit তখনই toggle করে যখন তার নিচের সব bit 1** (ঠিক binary গণনার মতো: 0111 + 1 = 1000)।

| Flip-flop | J = K কোথায় যুক্ত | কখন toggle করে |
|---|---|---|
| A (LSB) | 1 | প্রতিটি pulse-এ |
| B | A | A = 1 হলে |
| C | AB (AND gate) | A = B = 1 হলে |
| D (MSB) | ABC (AND gate) | A = B = C = 1 হলে |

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
<text x="200" y="242" font-size="10" fill="#475569" text-anchor="middle">একই clock একসাথে সব flip-flop-এ যায়</text>
</svg>
```

*চিত্র: Synchronous MOD-16 counter। দুটি AND gate বানায় AB আর ABC। বিন্দু ছাড়া যে তার একে অপরকে কাটে, সেগুলো যুক্ত নয়।*

**গণনার টেবিল (DCBA)।**

| গণনা | D | C | B | A |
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

উদাহরণ: গণনা 7-এ (0111) A = B = C = 1, তাই চারটি flip-flop-এরই J = K = 1; পরের edge-এ চারটিই **একসাথে** toggle করে → 1000। কোনো ripple নেই, কোনো ভুল অবস্থা নেই।

**Synchronous বনাম asynchronous (স্লাইড থেকে)।**

| Synchronous counter | Asynchronous (ripple) counter |
|---|---|
| প্রতিটি flip-flop একই clock দিয়ে একই সময়ে চালু হয়। | শুধু প্রথম flip-flop বাইরের clock পায়; সেটি পরের flip-flop-এর clock চালায়। |
| সব flip-flop clock-এর তালে একসাথে অবস্থা বদলায়। | Flip-flop গুলো একই clock দিয়ে চলে না। |
| অনেক বেশি clock ফ্রিকোয়েন্সিতে কাজ করতে পারে। | Synchronous counter-এর চেয়ে ধীর। |
| অবস্থার সংখ্যা বাড়লে ডিজাইনে বেশি logic (AND gate) লাগে। | অবস্থা অনেক হলেও logic circuit খুব সরল। |
| Propagation delay জমে না। | এক flip-flop থেকে পরেরটায় delay যোগ হতে থাকে। |

**ব্যবহার।**

- *Synchronous:* অ্যালার্ম ঘড়ি, এসি-র টাইমার, ক্যামেরার সেলফ-টাইমার, গাড়ির জ্বলা-নেভা ইন্ডিকেটর বাতি, গাড়ি পার্কিং নিয়ন্ত্রণ, কোনো কাজের জন্য বরাদ্দ সময় গোনা।
- *Asynchronous:* ফ্রিকোয়েন্সি ভাগ করা (N দিয়ে ভাগ), কম শক্তি আর কম নয়েজের circuit, asynchronous ডেকেড counter, রিং আর জনসন counter।

### মনে রাখো

- একটি সাধারণ clock → সব flip-flop একসাথে বদলায় → দ্রুত, ripple delay নেই।
- $J_A = K_A = 1$, $J_B = K_B = A$, $J_C = K_C = AB$, $J_D = K_D = ABC$।
- কোনো bit তখনই toggle করে যখন নিচের সব bit 1।
- দাম: বাড়তি AND gate; ripple counter সরল কিন্তু ধীর।

## 4.4 MOD-6 Counter

### সহজ ভাষায়

একটি 3-bit ripple counter নিজে থেকে 0 থেকে 7 গোনে (MOD-8)। যদি আমরা চাই এটা শুধু 0 থেকে 5 গুনুক (MOD-6), তাহলে আমরা **6 (110)** সংখ্যাটার দিকে নজর রাখি। সেটা দেখা দেওয়া মাত্র একটি NAND gate সব flip-flop-এর "রিসেট বোতাম" (CLR) চেপে দেয়, আর counter সাথে সাথে 000-তে ফিরে যায়। যেন ৬ ঘরের একটা খেলা, যেখানে ৬ নম্বর ঘরে পৌঁছালেই তুমি সোজা শুরুতে ফিরে যাও।

### সংজ্ঞা (পরীক্ষায় লেখার মতো)

**MOD-6 counter** **৬টি অবস্থা (000 থেকে 101)** পার হয়ে আবার 000-তে ফেরে। এটি বানানো হয় **গণনা 110-এ পৌঁছালে একটি MOD-8 ripple counter-কে ক্লিয়ার করে**: একটি NAND gate B = C = 1 শনাক্ত করে, আর তার LOW output সব flip-flop-এর active-LOW $\overline{CLR}$ input চালায়।

### কীভাবে কাজ করে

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
<text x="190" y="205" font-size="10" fill="#475569" text-anchor="middle">CBA = 110 হলেই NAND = 0 → সব flip-flop 000-তে clear</text>
</svg>
```

*চিত্র: MOD-6 counter: একটি MOD-8 ripple counter (J = K = 1), যার CLR input গুলো NAND(B, C) দিয়ে চলে।*

1. স্বাভাবিকভাবে গোনে: 000, 001, 010, 011, 100, 101।
2. ষষ্ঠ pulse-এ counter যায় **110**-এ। এখন B = 1 আর C = 1, তাই NAND output **LOW** হয়।
3. $\overline{CLR}$-এ LOW পেয়ে সব flip-flop ক্লিয়ার হয় → কয়েক ns-এর মধ্যে **000**।
4. 000 হলে B = C = 0, তাই NAND output আবার HIGH হয় আর গণনা চলতে থাকে।

শুধু B আর C কেন? 000–101 পর্যন্ত কোনো অবস্থায় B = C = 1 নেই; 110-ই **প্রথম** অবস্থা যেখানে B = C = 1, তাই A লাগে না। (111-এ কখনো পৌঁছায় না।)

| Pulse | CBA | NAND output |
|---|---|---|
| 0 | 000 | 1 |
| 1 | 001 | 1 |
| 2 | 010 | 1 |
| 3 | 011 | 1 |
| 4 | 100 | 1 |
| 5 | 101 | 1 |
| 6 | 110 → 000 | মুহূর্তের জন্য 0, তারপর 1 |

110 একটি **ক্ষণস্থায়ী অবস্থা** (থাকে মাত্র কয়েক ns), তাই এটা গোনা হয় না। গণনার ক্রম: 000 → 001 → 010 → 011 → 100 → 101 → (110) → 000।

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
<text x="4" y="192" font-size="10" fill="#101828" font-weight="bold">গণনা</text>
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
<text x="184" y="206" font-size="10" fill="#7c2d12" text-anchor="middle">↑ 110 থাকে মাত্র কয়েক ns</text>
</svg>
```

*চিত্র: MOD-6 waveform। B-তে সরু খাড়া দাগ আর NAND output-এ নিচের দিকে খাড়া দাগ ক্ষণস্থায়ী 110 অবস্থা দেখায়।*

লক্ষ করো: ৬টি pulse-এর মধ্যে ২টিতে C HIGH থাকে, তাই C-এর ফ্রিকোয়েন্সি $f/6$ (তবে এটি 50 % বর্গ তরঙ্গ নয়)।

**যেকোনো MOD-N-এর সাধারণ নিয়ম ($N < 2^{n}$, $n$ = flip-flop সংখ্যা):**

1. সবচেয়ে ছোট $n$ নাও যাতে $2^n \ge N$।
2. $N$-কে binary-তে লেখো। এই অবস্থাটাকেই ক্লিয়ার করতে হবে।
3. সেই binary সংখ্যায় যে flip-flop output গুলো **1**, সেগুলো একটি NAND gate-এ দাও।
4. NAND output সব $\overline{CLR}$ input-এ যুক্ত করো।
উদাহরণ: MOD-10 (ডেকেড counter): $10 = 1010$ → D আর B-এর NAND, ৪টি flip-flop।

### মনে রাখো

- MOD-6 = MOD-8 ripple counter + NAND(B, C) → CLR।
- ক্রম 000 → 101, তারপর 110 মুহূর্তের জন্য এসে ক্লিয়ার হয়ে যায়।
- $\overline{CLR}$ active-LOW, তাই NAND ব্যবহার করি (সব input 1 হলে output 0)।
- যেকোনো MOD-N: N-এর binary-তে যে output গুলো 1, সেগুলোর NAND নাও।

## 🏁 Final-Check Checklist

- [ ] **Multiplexer**-এর সংজ্ঞা (data selector, অনেক থেকে এক) দিতে পারি আর $2^m = n$ দিয়ে select line বের করতে পারি (১.১)।
- [ ] **2-to-1 আর 4-to-1 MUX**-এর symbol, function table, expression আর gate circuit আঁকতে পারি (১.২, ১.৩)।
- [ ] **2-to-1 দিয়ে 4-to-1 MUX** আর **দুটি 4-to-1 ও একটি 2-to-1 দিয়ে 8-to-1** বানাতে পারি (১.৪)।
- [ ] **8-to-1 MUX** দিয়ে $\sum m(1,2,4,7)$-এর মতো যেকোনো function বানাতে পারি (data input-গুলো 1 বা 0-তে যুক্ত) (১.৫)।
- [ ] **1-to-4 DEMUX** আঁকতে পারি আর MUX ও DEMUX-এর পার্থক্য লিখতে পারি (১.৬)।
- [ ] **Enable সহ 2-to-4 decoder** আর **দুটি 2-to-4 দিয়ে 3-to-8** আঁকতে পারি (২.১, ২.২)।
- [ ] **NAND (active-LOW) decoder**-এর table লিখতে পারি (দশমিক ২ → input 10) (২.৩)।
- [ ] **3-to-8 decoder দিয়ে full adder** বানাতে পারি: S = Σm(1,2,4,7), C = Σm(3,5,6,7) (২.৪)।
- [ ] **Octal-to-binary encoder**-এর সমীকরণ আর এর দুটি সীমাবদ্ধতা লিখতে পারি (২.৫)।
- [ ] **4-to-2 priority encoder** ডিজাইন করতে পারি: A1 = E3 + E2, A0 = E3 + E1E2′, V = E3 + E2 + E1 + E0 (২.৬)।
- [ ] **NAND latch**, এর function table আঁকতে পারি আর SET = RESET = 0 কেন চলে না বলতে পারি (৩.১)। 🚫 *(বাদ)*
- [ ] **Latch আর flip-flop**-এর পার্থক্য আর **PGT/NGT edge triggering** ব্যাখ্যা করতে পারি (৩.২)। 🚫 *(বাদ)*
- [ ] **J-K table** (কোনো পরিবর্তন নেই, reset, set, toggle) লিখতে পারি আর waveform মেলাতে পারি (৩.৩)। 🚫 *(বাদ)*
- [ ] Waveform দিয়ে **D flip-flop আর D latch**-এর তুলনা করতে পারি (৩.৪)। 🚫 *(বাদ)*
- [ ] Shift register-এর table-এ **parallel আর serial transfer** দেখাতে পারি (৩.৫)। 🚫 *(বাদ)*
- [ ] **Microcomputer address** 11111110-এর উদাহরণ বোঝাতে পারি (৩.৬)।
- [ ] Waveform সহ **4-bit ripple counter** আঁকতে পারি, আর **MOD = 2^N**, সীমা 0 থেকে 2^N − 1, শেষ ধাপের frequency f/2^N ব্যবহার করতে পারি (৪.১)।
- [ ] **Propagation delay** N × $t_{pd}$ হিসাব করতে পারি (৪.২) আর **synchronous ও asynchronous** counter-এর তুলনা করতে পারি (৪.৩)।
- [ ] **MOD-6 counter** আঁকতে পারি (B আর C-এর NAND যায় CLR-এ, 110-তে clear হয়) (৪.৪)।
