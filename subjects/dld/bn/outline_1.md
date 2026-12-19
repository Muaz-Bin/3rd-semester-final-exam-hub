# BLOCK 1 (Part 1, Combinational): Multiplexer and Demultiplexer

## 1.1 Multiplexer — মূলনীতি ও মৌলিক ধারণা

### সহজ ভাষায়

টিভির **রিমোটের** কথা ভাবো। একটি তারে অনেকগুলো চ্যানেল টিভিতে আসে, কিন্তু পর্দায় একবারে **একটি** চ্যানেলই দেখা যায়। তুমি যে নম্বর চাপো, সেটিই ঠিক করে কোন চ্যানেল দেখাবে। **Multiplexer (MUX)** ডিজিটাল সংকেত নিয়ে ঠিক এই কাজটাই করে: অনেকগুলো data input আসে, কিন্তু একটি মাত্র output-এ যায় **একটি**ই, আর কোনটি যাবে তা ঠিক করে **select line** (মানে "চ্যানেল নম্বর")।

**Multiplexing মানে সহজভাবে ভাগাভাগি।** অনেকগুলো উৎস একটি তার ভাগ করে ব্যবহার করে। এতে তার আর খরচ দুটোই বাঁচে, বিশেষ করে যখন data অনেক দূরে পাঠাতে হয়। অন্য প্রান্তে **demultiplexer (DEMUX)** উল্টো কাজটি করে: একটি তার থেকে data নিয়ে ঠিক গন্তব্যে পাঠিয়ে দেয়।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 170" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1bnbn_outline_11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="70" y="30" width="70" height="110" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="105" y="89" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<rect x="240" y="30" width="70" height="110" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="275" y="89" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">DEMUX</text>
<path d="M25 48 L70 48" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_11)"/>
<text x="5" y="52" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M310 48 L352 48" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_11)"/>
<text x="356" y="52" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">0</tspan></text>
<path d="M25 73 L70 73" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_11)"/>
<text x="5" y="77" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M310 73 L352 73" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_11)"/>
<text x="356" y="77" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">1</tspan></text>
<path d="M25 98 L70 98" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_11)"/>
<text x="5" y="102" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M310 98 L352 98" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_11)"/>
<text x="356" y="102" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">2</tspan></text>
<path d="M25 123 L70 123" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_11)"/>
<text x="5" y="127" font-size="12" text-anchor="start" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M310 123 L352 123" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_11)"/>
<text x="356" y="127" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">3</tspan></text>
<path d="M140 85 L240 85" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_11)"/>
<text x="190" y="77" font-size="11" text-anchor="middle" fill="#101828">একটি মাত্র লাইন</text>
<path d="M105 165 L105 141" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_11)"/>
<path d="M275 165 L275 141" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_11)"/>
<text x="105" y="22" font-size="11" text-anchor="middle" fill="#101828">Select line</text>
<text x="275" y="22" font-size="11" text-anchor="middle" fill="#101828">Select line</text>
<text x="190" y="160" font-size="12" text-anchor="middle" fill="#101828">S</text>
<path d="M180 156 L112 156" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M200 156 L268 156" stroke="#101828" stroke-width="1.6" fill="none"/>
</svg>
```

*চিত্র: Multiplexing-এর মূলনীতি — অনেক input একটি লাইন ভাগ করে নেয় (MUX), আর DEMUX সেই data আবার অনেক output-এ ভাগ করে দেয়। পথ ঠিক করে select line S।*

দৈনন্দিন উদাহরণ: ক্যাবল টিভি (একটি তারে অনেক চ্যানেল), অনেকগুলো কম্পিউটার মিলে একটি প্রিন্টার ব্যবহার, মাইক্রোকন্ট্রোলারে অনেক সেন্সর মিলে একটি ADC ব্যবহার, আর টেলিফোন এক্সচেঞ্জ।

### সংজ্ঞা (পরীক্ষায় লেখার মতো)

⭐ **Multiplexer (MUX)** হলো এমন একটি **combinational logic circuit**, যার **অনেকগুলো data input ($n$), $m$ টি select line আর একটি output** থাকে। এটি data input-গুলোর মধ্য থেকে **একটিকে** output-এর সাথে যুক্ত করে; কোনটি যুক্ত হবে তা নির্ভর করে select line-এ দেওয়া binary কোডের উপর।

একে **data selector** (বা রাউটার)-ও বলা হয়, কারণ এটি কয়েকটি data input গ্রহণ করে কিন্তু **একবারে শুধু একটিকেই** output-এ যেতে দেয়। এটি **অনেক থেকে এক** নীতিতে কাজ করে।

Data input আর select line-এর সম্পর্ক:

$$2^m = n$$

এখানে $m$ = select line-এর সংখ্যা, $n$ = data input-এর সংখ্যা। তাই MUX-কে **$2^m$-to-1 লাইনের** circuit-ও বলা হয়।

### কীভাবে কাজ করে

**১. ঘোরানো (বহু-অবস্থানের) সুইচ হিসেবে MUX।** MUX হলো ঘোরানো সুইচের ইলেকট্রনিক (সেমিকন্ডাক্টর) রূপ। সুইচের হাতল একবারে একটি মাত্র বিন্দু ছুঁতে পারে। আসল MUX-এ কোনো নড়াচড়ার অংশ নেই: নব ঘোরানোর কাজটা করে select কোড।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 200" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1bnbn_outline_12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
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
<path d="M230 90 L340 90" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_12)"/>
<text x="352" y="94" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
<path d="M195 195 L195 161" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_12)"/>
<text x="205" y="190" font-size="12" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<text x="228" y="190" font-size="12" text-anchor="start" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<text x="270" y="190" font-size="11" text-anchor="start" fill="#101828">= 10 → D2</text>
</svg>
```

*চিত্র: 4-to-1 MUX ঘোরানো সুইচের মতো কাজ করে। এখানে $S_1S_0 = 10$, তাই হাতল $D_2$-কে output Y-এর সাথে যুক্ত করেছে।*

**২. Multiplexer-এর প্রকার।** MUX-এর নাম হয় "input সংখ্যা-to-1" ধরে:

| প্রকার | Data input ($n$) | Select line ($m$) | ব্যবহৃত select line |
|---|---|---|---|
| 2-to-1 | 2 ($D_0, D_1$) | 1 | $S_0$ |
| 4-to-1 | 4 ($D_0$–$D_3$) | 2 | $S_1, S_0$ |
| 8-to-1 | 8 ($D_0$–$D_7$) | 3 | $S_2, S_1, S_0$ |
| 16-to-1 | 16 ($D_0$–$D_{15}$) | 4 | $S_3, S_2, S_1, S_0$ |

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 190" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1bnbn_outline_13" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="50" y="45" width="65" height="80" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="82.5" y="81" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2-to-1</text>
<text x="82.5" y="97" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M20 71.6667 L50 71.6667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_13)"/>
<text x="18" y="75.6667" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M20 98.3333 L50 98.3333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_13)"/>
<text x="18" y="102.333" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M82.5 151 L82.5 125" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_13)"/>
<text x="82.5" y="163" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M115 85 L145 85" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_13)"/>
<text x="149" y="89" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
<rect x="240" y="20" width="70" height="120" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="275" y="76" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">4-to-1</text>
<text x="275" y="92" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M210 44 L240 44" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_13)"/>
<text x="208" y="48" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M210 68 L240 68" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_13)"/>
<text x="208" y="72" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M210 92 L240 92" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_13)"/>
<text x="208" y="96" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M210 116 L240 116" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_13)"/>
<text x="208" y="120" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M263.333 166 L263.333 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_13)"/>
<text x="263.333" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M286.667 166 L286.667 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_13)"/>
<text x="286.667" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M310 80 L340 80" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_13)"/>
<text x="344" y="84" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
</svg>
```

*চিত্র: 2-to-1 আর 4-to-1 multiplexer-এর logic symbol।*

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 290" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1bnbn_outline_14" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="90" y="15" width="85" height="220" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="132.5" y="121" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">8-to-1</text>
<text x="132.5" y="137" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M60 39.4444 L90 39.4444" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_14)"/>
<text x="58" y="43.4444" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M60 63.8889 L90 63.8889" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_14)"/>
<text x="58" y="67.8889" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M60 88.3333 L90 88.3333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_14)"/>
<text x="58" y="92.3333" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M60 112.778 L90 112.778" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_14)"/>
<text x="58" y="116.778" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M60 137.222 L90 137.222" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_14)"/>
<text x="58" y="141.222" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">4</tspan></text>
<path d="M60 161.667 L90 161.667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_14)"/>
<text x="58" y="165.667" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">5</tspan></text>
<path d="M60 186.111 L90 186.111" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_14)"/>
<text x="58" y="190.111" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">6</tspan></text>
<path d="M60 210.556 L90 210.556" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_14)"/>
<text x="58" y="214.556" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">7</tspan></text>
<path d="M111.25 261 L111.25 235" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_14)"/>
<text x="111.25" y="273" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">2</tspan></text>
<path d="M132.5 261 L132.5 235" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_14)"/>
<text x="132.5" y="273" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M153.75 261 L153.75 235" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_14)"/>
<text x="153.75" y="273" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M175 125 L205 125" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_14)"/>
<text x="209" y="129" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
</svg>
```

*চিত্র: 8-to-1 multiplexer-এর logic symbol। 16-to-1 MUX দেখতে একই রকম, শুধু $D_0$–$D_{15}$ আর চারটি select line $S_3$–$S_0$ থাকে।*

**৩. Select কোড কীভাবে পড়বে।** Select line-গুলোকে একটি binary সংখ্যা হিসেবে পড়ো (সবচেয়ে বড় S হলো MSB)। সংখ্যাটি $k$ হলে output $Y = D_k$। উদাহরণ: 8-to-1 MUX-এ $S_2S_1S_0 = 101 = 5$, তাই $Y = D_5$।

### মনে রাখো

- MUX = **অনেক input → একটি output**, "data selector", "অনেক থেকে এক"।
- $2^m = n$: 1 টি select line → 2 টি input, 2 → 4, 3 → 8, 4 → 16।
- Select কোড (binary) = যে input-এর নম্বর Y-তে পৌঁছায়।
- MUX একটি **combinational** circuit: এতে স্মৃতি বা clock নেই।
- গুলিয়ে ফেলো না: **select line** বেছে নেয়, **data input** তথ্য বহন করে।

## 1.2 2-to-1 Multiplexer — গঠন ও কাজ

### সহজ ভাষায়

সবচেয়ে ছোট MUX-এ মাত্র **দুটি** data input $D_0$ ও $D_1$ আর **একটি** select line $S_0$ থাকে। এটি দুই দিকের সুইচের মতো: $S_0 = 0$ হলে output $D_0$-কে নকল করে, আর $S_0 = 1$ হলে $D_1$-কে নকল করে।

### সংজ্ঞা (পরীক্ষায় লেখার মতো)

⭐ **2-to-1 multiplexer** হলো একটি combinational circuit, যার **দুটি data input** ($D_0$, $D_1$), **একটি select line** ($S_0$) আর **একটি output** (Y) থাকে। $S_0 = 0$ হলে $Y = D_0$; $S_0 = 1$ হলে $Y = D_1$। এর Boolean expression হলো $Y = \overline{S_0}D_0 + S_0D_1$।

### কীভাবে কাজ করে

**ধাপ ১ — Logic symbol।**

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 250 150" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1bnbn_outline_15" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="80" y="20" width="80" height="80" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="120" y="56" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2-to-1</text>
<text x="120" y="72" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M50 46.6667 L80 46.6667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_15)"/>
<text x="48" y="50.6667" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M50 73.3333 L80 73.3333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_15)"/>
<text x="48" y="77.3333" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M120 126 L120 100" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_15)"/>
<text x="120" y="138" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M160 60 L190 60" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_15)"/>
<text x="194" y="64" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
</svg>
```

*চিত্র: 2-to-1 multiplexer-এর logic symbol।*

**ধাপ ২ — Function table** (সংক্ষিপ্ত রূপ):

| Select input $S_0$ | Output Y |
|---|---|
| 0 | $D_0$ |
| 1 | $D_1$ |

**ধাপ ৩ — পূর্ণ truth table।** Input হলো $S_0$, $D_1$, $D_0$ (3 টি চলক → 8 টি সারি)। খেয়াল করো: উপরের অর্ধেকে Y শুধু $D_0$-কে নকল করে; নিচের অর্ধেকে Y শুধু $D_1$-কে নকল করে।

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

তাই $Y = \sum m(1, 3, 6, 7)$।

**ধাপ ৪ — K-map।** সারি = $S_0$, কলাম = $D_1D_0$, গ্রে কোডের ক্রমে (00, 01, 11, 10)।

| $S_0$ ↓ / $D_1D_0$ → | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 | 0 | **1** (m1) | **1** (m3) | 0 |
| 1 | 0 | 0 | **1** (m7) | **1** (m6) |

- **জোড়া ১** (সারি $S_0 = 0$, কলাম 01 ও 11): $D_1$ বদলায়, তাই এটি বাদ যায় → $\overline{S_0}D_0$।
- **জোড়া ২** (সারি $S_0 = 1$, কলাম 11 ও 10): $D_0$ বদলায়, তাই এটি বাদ যায় → $S_0D_1$।

$$Y = \overline{S_0}D_0 + S_0D_1$$

⚠️ পিডিএফে এটি "Y = S0 D0 + S0 D1" ছাপা হয়েছে, কারণ প্রথম $S_0$-এর উপরের দাগটি হারিয়ে গেছে। প্রথম পদে অবশ্যই $\overline{S_0}$ হবে।

**ধাপ ৫ — Logic diagram।** একটি NOT gate $\overline{S_0}$ বানায়, 2-input-এর দুটি AND gate দুটি গুণফল পদ বানায়, আর একটি OR gate সেগুলো যোগ করে।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 200" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1bnbn_outline_16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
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

*চিত্র: 2-to-1 multiplexer-এর logic diagram: 1 টি NOT, 2 টি AND আর 1 টি OR gate।*

কীভাবে বাছাই করে: $S_0 = 0$ হলে উপরের AND gate পায় $\overline{S_0} = 1$, তাই সে $D_0$-কে যেতে দেয়; নিচের AND gate পায় $S_0 = 0$, তাই তার output 0। ফলে OR gate দেয় $Y = D_0$। $S_0 = 1$ হলে ভূমিকা উল্টে যায় আর $Y = D_1$।

### মনে রাখো

- $Y = \overline{S_0}D_0 + S_0D_1$ (দাগটি থাকে $D_0$-এর সাথের $S_0$-এর উপর)।
- Gate: **1 টি NOT + 2 টি AND + 1 টি OR**।
- K-map-এ 3 টি চলক ($S_0, D_1, D_0$) আর দুটি জোড়া।
- AND gate দারোয়ানের মতো: select দিকে 1 এলে দরজা খোলে, 0 এলে বন্ধ।

## 1.3 4-to-1 Multiplexer ও Enable input

### সহজ ভাষায়

এবার **চারটি** data input, তাই লাগবে **দুটি** select line ($2^2 = 4$)। দুটি select bit $S_1S_0$ মিলে 0, 1, 2 বা 3 — এরকম একটি 2-bit সংখ্যা বানায়, আর সেই সংখ্যাই বলে দেয় কোন input output-এ যাবে। এটি চার অবস্থানের একটি নবের মতো।

### সংজ্ঞা (পরীক্ষায় লেখার মতো)

⭐ **4-to-1 multiplexer**-এ **চারটি data input** ($D_0$–$D_3$), **দুটি select line** ($S_1$ = MSB, $S_0$ = LSB) আর **একটি output** Y থাকে। 2-bit select কোড $S_1S_0$ মিলে যাওয়া input-টিকে output-এ যুক্ত করে: 00 → $D_0$, 01 → $D_1$, 10 → $D_2$, 11 → $D_3$।

### কীভাবে কাজ করে

**ধাপ ১ — Logic symbol।**

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 200" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1bnbn_outline_17" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="80" y="20" width="85" height="120" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="122.5" y="76" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">4-to-1</text>
<text x="122.5" y="92" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M50 44 L80 44" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_17)"/>
<text x="48" y="48" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M50 68 L80 68" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_17)"/>
<text x="48" y="72" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M50 92 L80 92" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_17)"/>
<text x="48" y="96" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M50 116 L80 116" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_17)"/>
<text x="48" y="120" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M108.333 166 L108.333 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_17)"/>
<text x="108.333" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M136.667 166 L136.667 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_17)"/>
<text x="136.667" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M165 80 L195 80" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_17)"/>
<text x="199" y="84" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
</svg>
```

*চিত্র: 4-to-1 multiplexer-এর logic symbol।*

**ধাপ ২ — Function table।**

| $S_1$ | $S_0$ | Output Y |
|---|---|---|
| 0 | 0 | $D_0$ |
| 0 | 1 | $D_1$ |
| 1 | 0 | $D_2$ |
| 1 | 1 | $D_3$ |

**ধাপ ৩ — Boolean expression (গুণফলের যোগফল, SOP)।** প্রতিটি সারি থেকে একটি গুণফল পদ আসে: select bit-গুলো (bit 0 হলে উপরে দাগ দিয়ে) আর ওই সারির data input একসাথে AND করা।

$$Y = \overline{S_1}\,\overline{S_0}D_0 + \overline{S_1}S_0D_1 + S_1\overline{S_0}D_2 + S_1S_0D_3$$

**ধাপ ৪ — Logic diagram।** আমাদের লাগবে:

1. $\overline{S_1}$ আর $\overline{S_0}$ বানাতে **2 টি NOT gate**।
2. প্রতিটি গুণফল পদের জন্য একটি করে, মোট **3-input-এর 4 টি AND gate**। প্রতিটি AND gate একটি data input আর $S_1$ ও $S_0$-এর সঠিক রূপ পায়।
3. চারটি পদ যোগ করতে **4-input-এর 1 টি OR gate**।

| AND gate | Input | কখন data যেতে দেয় |
|---|---|---|
| 1 | $D_0$, $\overline{S_1}$, $\overline{S_0}$ | $S_1S_0 = 00$ |
| 2 | $D_1$, $\overline{S_1}$, $S_0$ | $S_1S_0 = 01$ |
| 3 | $D_2$, $S_1$, $\overline{S_0}$ | $S_1S_0 = 10$ |
| 4 | $D_3$, $S_1$, $S_0$ | $S_1S_0 = 11$ |

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 375" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1bnbn_outline_18" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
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

*চিত্র: 4-to-1 multiplexer-এর logic diagram: 2 টি NOT, 3-input-এর 4 টি AND আর 4-input-এর 1 টি OR gate। বিন্দু মানে তার দুটি জোড়া লাগানো; বিন্দু ছাড়া একে অপরকে কাটা তার যুক্ত নয়।*

যেকোনো select কোডের জন্য ঠিক **একটি** AND gate-এর দুটি select input-ই 1 হয়, তাই শুধু সেই gate তার data যেতে দেয়। বাকি তিনটি 0 দেয়, আর OR gate বেছে নেওয়া data-টি output-এ দেয়।

**8-to-1 আর 16-to-1।** একই নিয়মে বানানো হয়। 8-to-1 MUX-এ লাগে 3 টি select line, 4-input-এর 8 টি AND gate (data + 3 টি select bit) আর 8-input-এর একটি OR gate। 16-to-1 MUX-এ লাগে 4 টি select line।

**ধাপ ৫ — Enable input।** অনেক MUX IC-তে একটি বাড়তি **enable (E)** input থাকে, যাকে গেটিং input-ও বলে। এটি পুরো MUX-এর চালু/বন্ধ সুইচের মতো। এখানে E হলো **active-HIGH**: E = 0 হলে MUX বন্ধ থাকে (অন্য input যা-ই হোক, Y = 0), আর E = 1 হলে স্বাভাবিকভাবে কাজ করে। Circuit-এ E শুধু প্রতিটি AND gate-এর একটি বাড়তি input হয়ে যায়।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 220" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1bnbn_outline_19" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="80" y="50" width="85" height="120" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="122.5" y="106" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">4-to-1</text>
<text x="122.5" y="122" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M50 74 L80 74" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_19)"/>
<text x="48" y="78" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M50 98 L80 98" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_19)"/>
<text x="48" y="102" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M50 122 L80 122" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_19)"/>
<text x="48" y="126" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M50 146 L80 146" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_19)"/>
<text x="48" y="150" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M108.333 196 L108.333 170" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_19)"/>
<text x="108.333" y="208" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M136.667 196 L136.667 170" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_19)"/>
<text x="136.667" y="208" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M122.5 28 L122.5 50" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_19)"/>
<text x="122.5" y="24" font-size="11" text-anchor="middle" fill="#101828">Enable (E)</text>
<path d="M165 110 L195 110" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_19)"/>
<text x="199" y="114" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
</svg>
```

*চিত্র: Active-HIGH enable input E সহ 4-to-1 multiplexer।*

| E | $S_1$ | $S_0$ | Y |
|---|---|---|---|
| 0 | X | X | 0 (বন্ধ) |
| 1 | 0 | 0 | $D_0$ |
| 1 | 0 | 1 | $D_1$ |
| 1 | 1 | 0 | $D_2$ |
| 1 | 1 | 1 | $D_3$ |

(X = "যা-ই হোক": 0 বা 1 যেকোনোটি হতে পারে।) Enable সহ: $Y = E(\overline{S_1}\,\overline{S_0}D_0 + \overline{S_1}S_0D_1 + S_1\overline{S_0}D_2 + S_1S_0D_3)$।

### মনে রাখো

- 4 টি input → 2 টি select line; $S_1$ হলো MSB।
- Gate: **2 টি NOT + 4 টি AND (3-input) + 1 টি OR (4-input)**।
- প্রতিটি AND পদ = ওই সারির select ধরন × ওই সারির data input।
- Enable: E = 0 → Y = 0 (বন্ধ); E = 1 → স্বাভাবিক MUX।
- 8-to-1-এ 3 টি select line; 16-to-1-এ 4 টি।

## 1.4 Multiplexer IC ও Cascading

### সহজ ভাষায়

বাস্তবে আমরা আলাদা gate দিয়ে খুব কমই MUX বানাই; তৈরি করা একটি **IC** (চিপ) কিনে নিই। কিন্তু একটি চিপে বড়জোর 16 টি input থাকে। আরও বেশি input লাগলে ছোট MUX-গুলোকে **নকআউট টুর্নামেন্টের** মতো জোড়া দিই: প্রথম রাউন্ডে প্রতিটি ছোট দল থেকে একজন বিজয়ী, আর ফাইনালে সবার মধ্যে একজন বিজয়ী। এভাবে জোড়া দেওয়াকে বলে **cascading** বা **গাছ-আকৃতির multiplexing**।

### সংজ্ঞা (পরীক্ষায় লেখার মতো)

⭐ **Multiplexer-এর cascading** (গাছ-আকৃতির multiplexing) হলো **ছোট multiplexer জুড়ে বড় multiplexer বানানোর** পদ্ধতি: প্রথম ধাপের MUX-গুলোর output পরের ধাপের MUX-এর data input-এ যায়। নিচের দিকের select bit-গুলো প্রথম ধাপ চালায়, আর বড় select bit (গুলো) শেষ ধাপ চালায়।

### কীভাবে কাজ করে

**১. TTL multiplexer IC** (MSI চিপ হিসেবে পাওয়া যায়):

| IC নম্বর | বর্ণনা | Output |
|---|---|---|
| 74150 | 16-to-1 MUX | উল্টানো input |
| 74151 | 8-to-1 MUX | পরিপূরক দুটি output (Y ও $\overline{Y}$) |
| 74152 | 8-to-1 MUX | উল্টানো input |
| 74153 | একটি চিপে দুটি 4-to-1 MUX | input-এর মতোই |
| 74157 | একটি চিপে চারটি 2-to-1 MUX | input-এর মতোই |
| 74158 | একটি চিপে চারটি 2-to-1 MUX | উল্টানো input |

("উল্টানো input" মানে output বেছে নেওয়া input-এর বিপরীত মান দেয়।)

**২. CMOS multiplexer IC** (খুব কম বিদ্যুৎ খরচ করে বলে জনপ্রিয়; অনেকগুলো MUX ও DEMUX দুই কাজই করে):

| IC নম্বর | বর্ণনা |
|---|---|
| 4051 | 8 চ্যানেলের অ্যানালগ multiplexer/demultiplexer |
| 4052 | একটি চিপে দুটি 4 চ্যানেলের অ্যানালগ multiplexer/demultiplexer |
| 4053 | একটি চিপে তিনটি 2 চ্যানেলের অ্যানালগ multiplexer/demultiplexer |
| 4067 | 16 চ্যানেলের multiplexer/demultiplexer |
| 4097 | ডিফারেনশিয়াল 8 চ্যানেলের অ্যানালগ multiplexer/demultiplexer |

**৩. তিনটি 2-to-1 MUX দিয়ে 4-to-1 MUX।**

1. MUX 1 পায় $D_0$, $D_1$; MUX 2 পায় $D_2$, $D_3$। দুটোই **একই** select line $S_0$ ব্যবহার করে।
2. এদের output যায় MUX 3-এ, যার select line হলো $S_1$।
3. $S_0$ বেছে নেয় "$D_0$ বা $D_1$" আর "$D_2$ বা $D_3$"; তারপর $S_1$ ঠিক করে এই দুটির কোনটি Y-তে যাবে।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 260" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1bnbn_outline_110" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="90" y="20" width="70" height="70" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="125" y="51" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2:1</text>
<text x="125" y="67" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M60 43.3333 L90 43.3333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_110)"/>
<text x="58" y="47.3333" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M60 66.6667 L90 66.6667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_110)"/>
<text x="58" y="70.6667" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M125 116 L125 90" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_110)"/>
<text x="125" y="128" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M160 55 L190 55" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_110)"/>
<rect x="90" y="150" width="70" height="70" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="125" y="181" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2:1</text>
<text x="125" y="197" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M60 173.333 L90 173.333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_110)"/>
<text x="58" y="177.333" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M60 196.667 L90 196.667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_110)"/>
<text x="58" y="200.667" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M125 246 L125 220" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_110)"/>
<text x="125" y="258" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M160 185 L190 185" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_110)"/>
<rect x="250" y="85" width="70" height="70" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="285" y="116" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2:1</text>
<text x="285" y="132" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M220 108.333 L250 108.333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_110)"/>
<path d="M220 131.667 L250 131.667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_110)"/>
<path d="M285 181 L285 155" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_110)"/>
<text x="285" y="193" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M320 120 L350 120" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_110)"/>
<text x="354" y="124" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
<path d="M190 55 L215 55 L215 108.333 L220 108.333" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M190 185 L215 185 L215 131.667 L220 131.667" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="196" y="48" font-size="10" text-anchor="start" fill="#101828">D0 বা D1</text>
<text x="196" y="204" font-size="10" text-anchor="start" fill="#101828">D2 বা D3</text>
</svg>
```

*চিত্র: তিনটি 2-to-1 multiplexer দিয়ে বানানো 4-to-1 multiplexer। $S_0$ প্রথম ধাপের দুটি MUX-এই যায়; $S_1$ যায় শেষটিতে।*

⚠️ পিডিএফের ক্যাপশনে "দুটি 2-to-1 multiplexer" লেখা, কিন্তু চিত্রে (এবং সঠিক উত্তরে) **তিনটি** 2-to-1 MUX লাগে।

| $S_1$ | $S_0$ | MUX 1-এর output | MUX 2-এর output | Y |
|---|---|---|---|---|
| 0 | 0 | $D_0$ | $D_2$ | $D_0$ |
| 0 | 1 | $D_1$ | $D_3$ | $D_1$ |
| 1 | 0 | $D_0$ | $D_2$ | $D_2$ |
| 1 | 1 | $D_1$ | $D_3$ | $D_3$ |

**৪. দুটি 4-to-1 MUX আর একটি 2-to-1 MUX দিয়ে 8-to-1 MUX।**

1. উপরের 4-to-1 MUX পায় $D_0$–$D_3$; নিচেরটি পায় $D_4$–$D_7$। দুটোই $S_1S_0$ ব্যবহার করে।
2. এদের output যায় একটি 2-to-1 MUX-এ, যা চালায় $S_2$ (MSB)।
3. $S_2 = 0$ → উত্তর আসে উপরের MUX থেকে ($D_0$–$D_3$); $S_2 = 1$ → নিচের MUX থেকে ($D_4$–$D_7$)।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 336" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1bnbn_outline_111" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="80" y="40" width="75" height="110" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="117.5" y="91" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">4:1</text>
<text x="117.5" y="107" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M50 62 L80 62" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<text x="48" y="66" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">0</tspan></text>
<path d="M50 84 L80 84" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<text x="48" y="88" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">1</tspan></text>
<path d="M50 106 L80 106" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<text x="48" y="110" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">2</tspan></text>
<path d="M50 128 L80 128" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<text x="48" y="132" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">3</tspan></text>
<path d="M105 14 L105 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<text x="105" y="10" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M130 14 L130 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<text x="130" y="10" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M155 95 L185 95" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<rect x="80" y="180" width="75" height="110" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="117.5" y="231" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">4:1</text>
<text x="117.5" y="247" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M50 202 L80 202" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<text x="48" y="206" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">4</tspan></text>
<path d="M50 224 L80 224" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<text x="48" y="228" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">5</tspan></text>
<path d="M50 246 L80 246" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<text x="48" y="250" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">6</tspan></text>
<path d="M50 268 L80 268" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<text x="48" y="272" font-size="12" text-anchor="end" fill="#101828">D<tspan font-size="9" dy="3">7</tspan></text>
<path d="M105 316 L105 290" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<text x="105" y="328" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M130 316 L130 290" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<text x="130" y="328" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
<path d="M155 235 L185 235" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<rect x="260" y="125" width="65" height="80" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="292.5" y="161" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">2:1</text>
<text x="292.5" y="177" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M230 151.667 L260 151.667" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<path d="M230 178.333 L260 178.333" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<path d="M292.5 231 L292.5 205" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<text x="292.5" y="243" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">2</tspan></text>
<path d="M325 165 L355 165" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_111)"/>
<text x="359" y="169" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">Y</text>
<path d="M185 95 L205 95 L205 151.667 L230 151.667" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M185 235 L205 235 L205 178.333 L230 178.333" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="160" y="88" font-size="10" text-anchor="start" fill="#101828">D0–D3 এর একটি</text>
<text x="160" y="254" font-size="10" text-anchor="start" fill="#101828">D4–D7 এর একটি</text>
</svg>
```

*চিত্র: দুটি 4-to-1 multiplexer আর একটি 2-to-1 multiplexer দিয়ে বানানো 8-to-1 multiplexer।*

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

### মনে রাখো

- 74151 = 8-to-1, 74150 = 16-to-1, 74153 = দুটি 4-to-1, 74157 = চারটি 2-to-1।
- CMOS 4051 = 8 চ্যানেলের অ্যানালগ MUX/DEMUX (কম বিদ্যুৎ)।
- Cascading = "টুর্নামেন্ট": **নিচের select bit → প্রথম ধাপ, MSB → শেষ ধাপ**।
- 4-to-1-এ লাগে **তিনটি** 2-to-1 MUX; 8-to-1 = দুটি 4-to-1 + একটি 2-to-1।
- এক ধাপের সব MUX-এ একই select line যায়।

## 1.5 ব্যবহার ও Function generator হিসেবে MUX

### সহজ ভাষায়

MUX যেকোনো input বেছে নিতে পারে বলে এটি খুব কাজের। এটি ঠিক করতে পারে কোন counter ডিসপ্লেতে দেখাবে, register-গুলোকে বাসে বসাতে পারে, এমনকি **যেকোনো logic function বানাতে পারে**: truth table অনুযায়ী প্রতিটি data input-কে 1 বা 0-তে বেঁধে দাও, আর চলকগুলোকে select line হিসেবে দাও। তখন MUX টেবিল দেখে উত্তর বের করার মতো ঠিক input থেকে উত্তরটি "পড়ে" নেয়।

### সংজ্ঞা (পরীক্ষায় লেখার মতো)

⭐ **Function generator হিসেবে MUX:** $N$ টি চলকের যেকোনো Boolean function একটি $2^N$-to-1 multiplexer দিয়ে বানানো যায়। চলকগুলো যায় select line-এ; minterm $k$ যদি function-এ থাকে তবে data input $D_k$ যুক্ত হয় **logic 1**-এ, না থাকলে **logic 0**-তে। এজন্য multiplexer-কে **সর্বজনীন (universal) logic circuit** বলা হয় (এটি যেকোনো truth table বানাতে পারে)।

### কীভাবে কাজ করে

**১. Multiplexer-এর ব্যবহার** (প্রতিটি এক লাইনে):

1. **Data routing (পথ ঠিক করা)** — বেছে নেওয়া একটি উৎসের data গন্তব্যে পাঠানো, যেমন দুটি BCD counter-এর একটির গণনা একটি সাধারণ 7-সেগমেন্ট ডিসপ্লেতে দেখানো (S = 0 → counter 1, S = 1 → counter 2)।
2. **Data bussing** — $S_1S_0$ দিয়ে বেছে নিয়ে কয়েকটি register (Reg A, B, C, D)-এর একটিকে মাইক্রোপ্রসেসরের সাধারণ data বাসে যুক্ত করা।
3. **সুইচ সেটিং তুলনাকারী** — একটি 8-to-1 MUX পরীক্ষা করে 3-bit কোড 8 টি সুইচ অবস্থানের একটির সাথে মেলে কি না, আর "সমান" সংকেত দেয়।
4. **Function generator** — gate circuit ডিজাইন না করেই যেকোনো Boolean function বানানো (নিচে দেখো)।
5. **Parallel থেকে serial রূপান্তর** — parallel bit-গুলো $D_0$–$D_7$-এ দিয়ে select line 000 → 111 গুনে গেলে bit-গুলো একটির পর একটি Y-তে বেরিয়ে আসে।
6. **ক্যাবল টিভি সংকেত বিতরণ** — অনেক চ্যানেল একটি তার ভাগ করে।
7. **টেলিফোন নেটওয়ার্ক** — অনেক কল একটি লাইন ভাগ করে (সময় ভাগ করে multiplexing)।
8. **প্রিন্টার বা অন্য সম্পদ ভাগাভাগি** — অনেক কম্পিউটার একটি প্রিন্টার ব্যবহার করে।

একটি MUX কয়েকটি gate IC-এর জায়গা নিতে পারে, ফলে বোর্ডের জায়গা, তার, ডিজাইনের পরিশ্রম আর খরচ বাঁচে।

**২. MUX দিয়ে function বানানোর পদ্ধতি** ($N$ টি চলকে মোট $2^{2^N}$ টি function সম্ভব, আর MUX যেকোনোটি বানাতে পারে):

1. Function-টি SOP রূপে (minterm-এর তালিকা হিসেবে) লেখো আর $2^N$ input-এর একটি MUX বেছে নাও ($N$ = চলকের সংখ্যা)।
2. প্রতিটি গুণফল পদের দশমিক নম্বর বের করো; সেটিই ব্যবহার করার data input।
3. ওই data input-গুলো **logic 1**-এ (+Vcc) যুক্ত করো।
4. বাকি সব data input **logic 0**-তে (গ্রাউন্ড) যুক্ত করো।
5. চলকগুলো select input-এ দাও (প্রথম চলক = MSB)।

**৩. উদাহরণ ১:** $f(A, B, C) = \overline{A}\,\overline{B}C + \overline{A}BC + A\overline{B}C = \sum m(1, 3, 5)$।

- 3 টি চলক → 8-to-1 MUX; A → $S_2$, B → $S_1$, C → $S_0$।
- $D_1 = D_3 = D_5 = 1$; $D_0 = D_2 = D_4 = D_6 = D_7 = 0$।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 300" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1bnbn_outline_112" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="200" y="40" width="90" height="225" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="245" y="148.5" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">8-to-1</text>
<text x="245" y="164.5" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M40 30 L40 285" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M100 30 L100 285" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="40" y="22" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1 (+Vcc)</text>
<text x="108" y="290" font-size="10" text-anchor="start" fill="#dc2626" font-weight="bold">0 (GND)</text>
<path d="M100 65 L200 65" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_112)"/>
<circle cx="100" cy="65" r="2.5" fill="#101828"/>
<text x="204" y="69" font-size="10" fill="#92400e">D0</text>
<text x="150" y="61" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M40 90 L200 90" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_112)"/>
<circle cx="40" cy="90" r="2.5" fill="#101828"/>
<text x="204" y="94" font-size="10" fill="#92400e">D1</text>
<text x="150" y="86" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M100 115 L200 115" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_112)"/>
<circle cx="100" cy="115" r="2.5" fill="#101828"/>
<text x="204" y="119" font-size="10" fill="#92400e">D2</text>
<text x="150" y="111" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M40 140 L200 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_112)"/>
<circle cx="40" cy="140" r="2.5" fill="#101828"/>
<text x="204" y="144" font-size="10" fill="#92400e">D3</text>
<text x="150" y="136" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M100 165 L200 165" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_112)"/>
<circle cx="100" cy="165" r="2.5" fill="#101828"/>
<text x="204" y="169" font-size="10" fill="#92400e">D4</text>
<text x="150" y="161" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M40 190 L200 190" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_112)"/>
<circle cx="40" cy="190" r="2.5" fill="#101828"/>
<text x="204" y="194" font-size="10" fill="#92400e">D5</text>
<text x="150" y="186" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M100 215 L200 215" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_112)"/>
<circle cx="100" cy="215" r="2.5" fill="#101828"/>
<text x="204" y="219" font-size="10" fill="#92400e">D6</text>
<text x="150" y="211" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M100 240 L200 240" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_112)"/>
<circle cx="100" cy="240" r="2.5" fill="#101828"/>
<text x="204" y="244" font-size="10" fill="#92400e">D7</text>
<text x="150" y="236" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M222.5 18 L222.5 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_112)"/>
<text x="222.5" y="14" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">A</text>
<path d="M245 18 L245 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_112)"/>
<text x="245" y="14" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">B</text>
<path d="M267.5 18 L267.5 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_112)"/>
<text x="267.5" y="14" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">C</text>
<text x="294" y="30" font-size="9" text-anchor="start" fill="#101828">(S2 S1 S0)</text>
<path d="M290 152.5 L330 152.5" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_112)"/>
<text x="334" y="156.5" font-size="12" text-anchor="start" fill="#101828" font-weight="bold">f</text>
</svg>
```

*চিত্র: 8-to-1 MUX দিয়ে $f(A,B,C) = \sum m(1,3,5)$: $D_1, D_3, D_5$ যায় logic 1-এ, বাকিগুলো logic 0-তে।*

**৪. উদাহরণ ২ — full adder-এর SUM।** বিজোড় সংখ্যক input 1 হলে SUM = 1।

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

তাই $\text{SUM} = \sum m(1, 2, 4, 7) = A \oplus B \oplus C$: $D_1, D_2, D_4, D_7$ যুক্ত করো 1-এ আর $D_0, D_3, D_5, D_6$ যুক্ত করো 0-তে।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 300" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1bnbn_outline_113" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="200" y="40" width="90" height="225" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="245" y="148.5" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">8-to-1</text>
<text x="245" y="164.5" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">MUX</text>
<path d="M40 30 L40 285" stroke="#101828" stroke-width="1.6" fill="none"/>
<path d="M100 30 L100 285" stroke="#101828" stroke-width="1.6" fill="none"/>
<text x="40" y="22" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1 (+Vcc)</text>
<text x="108" y="290" font-size="10" text-anchor="start" fill="#dc2626" font-weight="bold">0 (GND)</text>
<path d="M100 65 L200 65" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_113)"/>
<circle cx="100" cy="65" r="2.5" fill="#101828"/>
<text x="204" y="69" font-size="10" fill="#92400e">D0</text>
<text x="150" y="61" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M40 90 L200 90" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_113)"/>
<circle cx="40" cy="90" r="2.5" fill="#101828"/>
<text x="204" y="94" font-size="10" fill="#92400e">D1</text>
<text x="150" y="86" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M40 115 L200 115" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_113)"/>
<circle cx="40" cy="115" r="2.5" fill="#101828"/>
<text x="204" y="119" font-size="10" fill="#92400e">D2</text>
<text x="150" y="111" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M100 140 L200 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_113)"/>
<circle cx="100" cy="140" r="2.5" fill="#101828"/>
<text x="204" y="144" font-size="10" fill="#92400e">D3</text>
<text x="150" y="136" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M40 165 L200 165" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_113)"/>
<circle cx="40" cy="165" r="2.5" fill="#101828"/>
<text x="204" y="169" font-size="10" fill="#92400e">D4</text>
<text x="150" y="161" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M100 190 L200 190" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_113)"/>
<circle cx="100" cy="190" r="2.5" fill="#101828"/>
<text x="204" y="194" font-size="10" fill="#92400e">D5</text>
<text x="150" y="186" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M100 215 L200 215" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_113)"/>
<circle cx="100" cy="215" r="2.5" fill="#101828"/>
<text x="204" y="219" font-size="10" fill="#92400e">D6</text>
<text x="150" y="211" font-size="10" text-anchor="middle" fill="#dc2626" font-weight="bold">0</text>
<path d="M40 240 L200 240" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_113)"/>
<circle cx="40" cy="240" r="2.5" fill="#101828"/>
<text x="204" y="244" font-size="10" fill="#92400e">D7</text>
<text x="150" y="236" font-size="10" text-anchor="middle" fill="#16a34a" font-weight="bold">1</text>
<path d="M222.5 18 L222.5 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_113)"/>
<text x="222.5" y="14" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">A</text>
<path d="M245 18 L245 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_113)"/>
<text x="245" y="14" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">B</text>
<path d="M267.5 18 L267.5 40" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_113)"/>
<text x="267.5" y="14" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">C</text>
<text x="294" y="30" font-size="9" text-anchor="start" fill="#101828">(S2 S1 S0)</text>
<path d="M290 152.5 L330 152.5" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_113)"/>
<text x="334" y="156.5" font-size="12" text-anchor="start" fill="#101828" font-weight="bold">SUM</text>
</svg>
```

*চিত্র: 8-to-1 MUX দিয়ে full adder-এর SUM। A, B, C হলো select input; output হলো SUM।*

### মনে রাখো

- Function generator: **minterm থাকলে → 1, না থাকলে → 0**; চলক → select line।
- MUX = **সর্বজনীন (universal) logic circuit** (যেকোনো truth table বানাতে পারে)।
- $f = \sum m(1,3,5)$: $D_1, D_3, D_5 = 1$। SUM $= \sum m(1,2,4,7)$: $D_1, D_2, D_4, D_7 = 1$।
- প্রথম চলক (A) হলো MSB, এটি যায় $S_2$-এ।
- প্রধান ব্যবহার: data routing, bussing, তুলনাকারী, function generator, parallel থেকে serial।

## 1.6 Demultiplexer — গঠন ও কাজ

### সহজ ভাষায়

**Demultiplexer (DEMUX)** হলো MUX-এর উল্টো। একজন **ডাকপিয়নের** কথা ভাবো: চিঠির একটি ব্যাগ আসে, আর প্রতিটি চিঠির ঠিকানা ঠিক করে কোন বাড়িতে সেটি যাবে। DEMUX-এ থাকে **একটি data input** আর **অনেকগুলো output**; select line হলো সেই "ঠিকানা", যা ঠিক করে কোন output data পাবে। বাকি সব output 0 থাকে।

### সংজ্ঞা (পরীক্ষায় লেখার মতো)

⭐ **Demultiplexer (DEMUX)** হলো এমন একটি combinational circuit, যা **একটি input লাইন** থেকে data নিয়ে **$n$ টি output লাইনের একটিতে** পাঠায়; কোন লাইনে যাবে তা ঠিক করে **$m$ টি select line**, যেখানে $2^m = n$। এটি **এক থেকে অনেক** নীতিতে কাজ করে আর multiplexer-এর কাজকে উল্টে দেয়, তাই একে **data distributor (বিতরণকারী)** বলা হয় (বা $1$-to-$2^m$ লাইনের circuit)।

### কীভাবে কাজ করে

**প্রকার:** 1-to-2 (1 টি select line), 1-to-4 (2 টি), 1-to-8 (3 টি), 1-to-16 (4 টি)। DEMUX উল্টো ঘোরানো সুইচের মতো কাজ করে: একটি input, আর হাতল অনেক output-এর একটিকে বেছে নেয়।

**১. 1-to-2 DEMUX।** Input D, select $S_0$, output $Y_0$, $Y_1$।

| $S_0$ | $Y_0$ | $Y_1$ |
|---|---|---|
| 0 | D | 0 |
| 1 | 0 | D |

$$Y_0 = \overline{S_0}D, \quad Y_1 = S_0D$$

Circuit: 1 টি NOT gate + 2-input-এর 2 টি AND gate।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 210" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1bnbn_outline_114" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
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

*চিত্র: 1-to-2 demultiplexer-এর logic diagram।*

**২. 1-to-4 DEMUX।** Input D, select line $S_1$ (MSB), $S_0$, output $Y_0$–$Y_3$।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 200" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1bnbn_outline_115" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
<rect x="90" y="20" width="80" height="120" rx="8" fill="#fef3c7" stroke="#92400e" stroke-width="1.8"/>
<text x="130" y="76" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">1-to-4</text>
<text x="130" y="92" font-size="13" text-anchor="middle" fill="#92400e" font-weight="bold">DEMUX</text>
<path d="M40 80 L90 80" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_115)"/>
<text x="30" y="84" font-size="13" text-anchor="start" fill="#101828" font-weight="bold">D</text>
<path d="M170 44 L200 44" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_115)"/>
<text x="204" y="48" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">0</tspan></text>
<path d="M170 68 L200 68" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_115)"/>
<text x="204" y="72" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">1</tspan></text>
<path d="M170 92 L200 92" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_115)"/>
<text x="204" y="96" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">2</tspan></text>
<path d="M170 116 L200 116" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_115)"/>
<text x="204" y="120" font-size="12" text-anchor="start" fill="#101828">Y<tspan font-size="9" dy="3">3</tspan></text>
<path d="M116.667 166 L116.667 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_115)"/>
<text x="116.667" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">1</tspan></text>
<path d="M143.333 166 L143.333 140" stroke="#101828" stroke-width="1.6" fill="none" marker-end="url(#d1bnbn_outline_115)"/>
<text x="143.333" y="178" font-size="12" text-anchor="middle" fill="#101828">S<tspan font-size="9" dy="3">0</tspan></text>
</svg>
```

*চিত্র: 1-to-4 demultiplexer-এর logic symbol।*

| $S_1$ | $S_0$ | $Y_0$ | $Y_1$ | $Y_2$ | $Y_3$ |
|---|---|---|---|---|---|
| 0 | 0 | D | 0 | 0 | 0 |
| 0 | 1 | 0 | D | 0 | 0 |
| 1 | 0 | 0 | 0 | D | 0 |
| 1 | 1 | 0 | 0 | 0 | D |

$$Y_0 = \overline{S_1}\,\overline{S_0}D, \quad Y_1 = \overline{S_1}S_0D, \quad Y_2 = S_1\overline{S_0}D, \quad Y_3 = S_1S_0D$$

Circuit: **2 টি NOT gate + 3-input-এর 4 টি AND gate** (কোনো OR gate নেই, কারণ output চারটি আলাদা)। প্রতিটি AND gate D পায়; select ধরন ঠিক করে কোনটি খোলা থাকবে।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 375" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d1bnbn_outline_116" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs>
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

*চিত্র: 1-to-4 demultiplexer-এর logic diagram: 2 টি NOT আর 3-input-এর 4 টি AND gate।*

⚠️ পিডিএফে "1 to42 demultiplexer" লেখা আর এই circuit-কে "Figure 25" বলা হয়েছে; আসলে এটি 1-to-4 DEMUX-এর logic diagram।

**৩. 1-to-8 আর 1-to-16।** একই ধারণা, শুধু 3 ও 4 টি select line (8 বা 16 টি AND gate)। D-কে 1-এ ধরে রাখলে DEMUX একটি **decoder**-এর মতো কাজ করে (প্রতিটি select কোডে ঠিক একটি output HIGH হয়); এজন্যই এই IC-গুলোকে "demultiplexer/decoder" বলা হয়।

**৪. TTL DEMUX IC:**

| IC নম্বর | বর্ণনা | Output |
|---|---|---|
| 74138 | 1-to-8 DEMUX/decoder | উল্টানো input |
| 74139 | একটি চিপে দুটি 1-to-4 DEMUX/decoder | উল্টানো input |
| 74154 | 1-to-16 DEMUX/decoder | input-এর মতোই |
| 74155 | একটি চিপে দুটি 1-to-4 DEMUX/decoder | পরিপূরক input |
| 74156 | একটি চিপে দুটি 1-to-4 DEMUX/decoder | ওপেন কালেক্টর, পরিপূরক input |
| 74159 | 1-to-16 DEMUX/decoder | ওপেন কালেক্টর, input-এর মতোই |

CMOS চিপ (4051, 4052, 4053…) একটি চিপেই কম বিদ্যুতে MUX ও DEMUX দুটোর কাজ দেয়।

**৫. DEMUX-এর ব্যবহার:** data demultiplexing (ভাগ করা লাইনের data আবার গন্তব্যে পাঠানো), clock demultiplexing, মেমোরি addressing (একটি মেমোরি চিপ বেছে নেওয়া), চার-দশার clock তৈরি, function তৈরি, সুইচ এনকোডিং, serial থেকে parallel রূপান্তর।

**৬. MUX বনাম DEMUX:**

| বিষয় | Multiplexer (MUX) | Demultiplexer (DEMUX) |
|---|---|---|
| কাজ | অনেক থেকে এক | এক থেকে অনেক |
| Input / output | $n$ টি data input, 1 টি output | 1 টি data input, $n$ টি output |
| অন্য নাম | Data selector | Data distributor |
| Select line | $m$ টি, $2^m = n$; **input** বেছে নেয় | $m$ টি, $2^m = n$; **output** বেছে নেয় |
| Gate (4 লাইনের রূপ) | 4 টি AND + 1 টি OR + 2 টি NOT | 4 টি AND + 2 টি NOT (OR নেই) |
| কোথায় ব্যবহৃত | পাঠানোর প্রান্তে | গ্রহণের প্রান্তে |
| রূপান্তর | Parallel থেকে serial | Serial থেকে parallel |
| উদাহরণ IC | 74151, 74153, 74157 | 74138, 74139, 74154 |

### মনে রাখো

- DEMUX = **একটি input → অনেক output-এর একটিতে**, "data distributor"।
- 1-to-4: $Y_k$ = ($k$-এর select ধরন) · D; যেমন $Y_2 = S_1\overline{S_0}D$।
- যে output বাছাই হয়নি, সেটি সবসময় 0।
- D = 1 রাখলে DEMUX **decoder** হিসেবে কাজ করে (74138 = 3-to-8 decoder / 1-to-8 DEMUX)।
- MUX থাকে পাঠানোর প্রান্তে, DEMUX থাকে গ্রহণের প্রান্তে।
