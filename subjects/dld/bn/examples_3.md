## 3.1

**সমস্যা (উদাহরণ 5-1)।** নিচের $\overline{SET}$ আর $\overline{RESET}$ waveform একটি NAND latch-এ দেওয়া হলো। শুরুতে Q = 0। Q বের করো।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 174" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><line x1="118.7" y1="8" x2="118.7" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="186.3" y1="8" x2="186.3" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="215.3" y1="8" x2="215.3" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="254" y1="8" x2="254" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="312" y1="8" x2="312" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="333.3" y1="8" x2="333.3" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><text x="66" y="35" font-size="12" text-anchor="end" fill="#101828">SET</text><line x1="44.6" y1="25.2" x2="65.5" y2="25.2" stroke="#101828" stroke-width="1"/><text x="76" y="22" font-size="9" text-anchor="end" fill="#475467">1</text><text x="76" y="43" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="80,18 186.3,18 186.3,40 215.3,40 215.3,18 254,18 254,40 267.5,40 267.5,18 370,18" stroke="#16a34a" stroke-width="2" fill="none"/><text x="66" y="81" font-size="12" text-anchor="end" fill="#101828">RESET</text><line x1="30" y1="71.2" x2="65.5" y2="71.2" stroke="#101828" stroke-width="1"/><text x="76" y="68" font-size="9" text-anchor="end" fill="#475467">1</text><text x="76" y="89" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="80,64 118.7,64 118.7,86 132.2,86 132.2,64 312,64 312,86 333.3,86 333.3,64 370,64" stroke="#16a34a" stroke-width="2" fill="none"/><text x="66" y="127" font-size="12" text-anchor="end" fill="#101828">Q</text><text x="76" y="114" font-size="9" text-anchor="end" fill="#475467">1</text><text x="76" y="135" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="80,132 186.3,132 186.3,110 312,110 312,132 370,132" stroke="#dc2626" stroke-width="2" fill="none"/><text x="118.7" y="168" font-size="11" text-anchor="middle" fill="#101828">T<tspan font-size="9" dy="3">1</tspan></text><text x="186.3" y="168" font-size="11" text-anchor="middle" fill="#101828">T<tspan font-size="9" dy="3">2</tspan></text><text x="215.3" y="168" font-size="11" text-anchor="middle" fill="#101828">T<tspan font-size="9" dy="3">3</tspan></text><text x="254" y="168" font-size="11" text-anchor="middle" fill="#101828">T<tspan font-size="9" dy="3">4</tspan></text><text x="312" y="168" font-size="11" text-anchor="middle" fill="#101828">T<tspan font-size="9" dy="3">5</tspan></text><text x="333.3" y="168" font-size="11" text-anchor="middle" fill="#101828">T<tspan font-size="9" dy="3">6</tspan></text></svg>
```
*চিত্র: উদাহরণ 5-1-এর input আর ফলাফলের Q waveform।*

**পদ্ধতি:** বাঁ থেকে ডানে এগোও; প্রতিটা পরিবর্তনে জিজ্ঞেস করো "কোন input LOW?" আর function table ব্যবহার করো (শুধু SET LOW → Q = 1, শুধু RESET LOW → Q = 0, দুটোই HIGH → ধরে রাখা)।

| মুহূর্ত | $\overline{SET}$ | $\overline{RESET}$ | কাজ | Q |
|:-:|:-:|:-:|:-:|:-:|
| শুরু | 1 | 1 | ধরে রাখা | 0 |
| $T_1$ | 1 | 0 | Reset (Q আগেই 0) | 0 |
| $T_2$ | 0 | 1 | Set | 1 |
| $T_3$ | 1 | 1 | ধরে রাখা | 1 |
| $T_4$ | 0 | 1 | Set (Q আগেই 1) | 1 |
| $T_5$ | 1 | 0 | Reset | 0 |
| $T_6$ | 1 | 1 | ধরে রাখা | 0 |

**উত্তর:** $T_2$-এ Q HIGH হয় আর $T_5$ পর্যন্ত HIGH থাকে; $T_5$-এ LOW হয়ে LOW-ই থাকে। $T_1$ আর $T_4$-এর pulse-এর কোনো প্রভাব নেই, কারণ latch আগে থেকেই ওই অবস্থায় ছিল।

## 3.2

**সমস্যা।** একটি clock-এর পর্যায়কাল 1 ms; t = 0-তে এটা LOW, আর 0.5 ms, 1.5 ms, 2.5 ms … সময়ে HIGH হয় (প্রতিবার 0.5 ms HIGH থাকে)। প্রথম 3 ms-এ কোন কোন মুহূর্তে (a) একটি positive-edge-triggered FF আর (b) একটি negative-edge-triggered FF অবস্থা বদলাতে পারে?

**সমাধান।**
1. PGT (0 → 1) হয় clock যখন HIGH হয়: **0.5 ms, 1.5 ms, 2.5 ms**।
2. NGT (1 → 0) হয় অর্ধেক পর্যায়কাল পরে: **1.0 ms, 2.0 ms, 3.0 ms**।
3. (a) Positive-edge FF বদলাতে পারে শুধু 0.5, 1.5, 2.5 ms-এ। (b) Negative-edge FF বদলাতে পারে শুধু 1.0, 2.0, 3.0 ms-এ।
4. এই মুহূর্তগুলোর মাঝখানে দুটো FF-ই তাদের output **ধরে রাখে**, J/K/D input যা-ই করুক। অথচ একটি latch input বদলালেই যেকোনো মুহূর্তে বদলাতে পারত।

**উত্তর:** 3 ms-এ প্রত্যেকের 3টি করে সম্ভাব্য পরিবর্তনের মুহূর্ত — প্রতি পর্যায়কালে একটি; ঠিক এজন্যই clock-যুক্ত FF পুরো system-কে তালে তালে চালায়।

## 3.3

**সমস্যা (চিত্র 5-23)।** একটি positive-edge J-K FF-এ শুরুতে Q = 1। PGT a, c, e, g, i, k-তে J আর K-এর মান নিচে দেওয়া। Q বের করো।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 234" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="j33u" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#2563eb"/></marker></defs><line x1="75.8" y1="8" x2="75.8" y2="202" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="127.3" y1="8" x2="127.3" y2="202" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="178.8" y1="8" x2="178.8" y2="202" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="230.3" y1="8" x2="230.3" y2="202" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="281.8" y1="8" x2="281.8" y2="202" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="333.4" y1="8" x2="333.4" y2="202" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><text x="36" y="35" font-size="12" text-anchor="end" fill="#101828">J</text><text x="46" y="22" font-size="9" text-anchor="end" fill="#475467">1</text><text x="46" y="43" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="50,40 88.6,40 88.6,18 137.6,18 137.6,40 191.7,40 191.7,18 372,18" stroke="#16a34a" stroke-width="2" fill="none"/><text x="36" y="81" font-size="12" text-anchor="end" fill="#101828">K</text><text x="46" y="68" font-size="9" text-anchor="end" fill="#475467">1</text><text x="46" y="89" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="50,86 65.5,86 65.5,64 142.7,64 142.7,86 243.2,86 243.2,64 372,64" stroke="#16a34a" stroke-width="2" fill="none"/><text x="36" y="127" font-size="12" text-anchor="end" fill="#101828">CLK</text><text x="46" y="114" font-size="9" text-anchor="end" fill="#475467">1</text><text x="46" y="135" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="50,132 75.8,132 75.8,110 101.5,110 101.5,132 127.3,132 127.3,110 153,110 153,132 178.8,132 178.8,110 204.6,110 204.6,132 230.3,132 230.3,110 256.1,110 256.1,132 281.8,132 281.8,110 307.6,110 307.6,132 333.4,132 333.4,110 372,110" stroke="#2563eb" stroke-width="2" fill="none"/><text x="36" y="173" font-size="12" text-anchor="end" fill="#101828">Q</text><text x="46" y="160" font-size="9" text-anchor="end" fill="#475467">1</text><text x="46" y="181" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="50,156 75.8,156 75.8,178 127.3,178 127.3,156 281.8,156 281.8,178 333.4,178 333.4,156 372,156" stroke="#dc2626" stroke-width="2" fill="none"/><text x="75.8" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">a</text><text x="101.5" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">b</text><text x="127.3" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">c</text><text x="153" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">d</text><text x="178.8" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">e</text><text x="204.6" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">f</text><text x="230.3" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">g</text><text x="256.1" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">h</text><text x="281.8" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">i</text><text x="307.6" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">j</text><text x="333.4" y="145" font-size="10" text-anchor="middle" fill="#101828" font-style="italic">k</text><line x1="75.8" y1="130" x2="75.8" y2="118" stroke="#2563eb" stroke-width="2" marker-end="url(#j33u)"/><line x1="127.3" y1="130" x2="127.3" y2="118" stroke="#2563eb" stroke-width="2" marker-end="url(#j33u)"/><line x1="178.8" y1="130" x2="178.8" y2="118" stroke="#2563eb" stroke-width="2" marker-end="url(#j33u)"/><line x1="230.3" y1="130" x2="230.3" y2="118" stroke="#2563eb" stroke-width="2" marker-end="url(#j33u)"/><line x1="281.8" y1="130" x2="281.8" y2="118" stroke="#2563eb" stroke-width="2" marker-end="url(#j33u)"/><line x1="333.4" y1="130" x2="333.4" y2="118" stroke="#2563eb" stroke-width="2" marker-end="url(#j33u)"/><text x="75.8" y="216" font-size="10" text-anchor="middle" fill="#101828">Reset</text><text x="127.3" y="216" font-size="10" text-anchor="middle" fill="#101828">Toggle</text><text x="178.8" y="216" font-size="10" text-anchor="middle" fill="#101828">পরিবর্তন নেই</text><text x="230.3" y="216" font-size="10" text-anchor="middle" fill="#101828">Set</text><text x="281.8" y="216" font-size="10" text-anchor="middle" fill="#101828">Toggle</text><text x="333.4" y="216" font-size="10" text-anchor="middle" fill="#101828">Toggle</text></svg>
```
*চিত্র: J, K, CLK আর ফলাফলের Q।*

| PGT | J | K | নিয়ম | আগে Q | পরে Q |
|:-:|:-:|:-:|:-:|:-:|:-:|
| a | 0 | 1 | Reset | 1 | 0 |
| c | 1 | 1 | Toggle | 0 | 1 |
| e | 0 | 0 | পরিবর্তন নেই | 1 | 1 |
| g | 1 | 0 | Set | 1 | 1 |
| i | 1 | 1 | Toggle | 1 | 0 |
| k | 1 | 1 | Toggle | 0 | 1 |

**ধাপ:** প্রতিটা PGT-এর **ঠিক আগের** J আর K পড়ো; NGT b, d, f, h, j আর দুই edge-এর মাঝে J বা K-এর পরিবর্তন উপেক্ষা করো (যেমন c-এর ঠিক পরে J LOW হয় — e আসার আগে এর কোনো গুরুত্ব নেই)।

**উত্তর:** Q = 1 → 0 (a) → 1 (c) → 1 (e) → 1 (g) → 0 (i) → 1 (k)।

## 3.4

**সমস্যা (চিত্র 5-26)।** একটি positive-edge D FF-এ শুরুতে Q = 1। D হলো a-তে 0, b-তে 1, c-তে 0, d আর e-তে 1, f আর g-তে 0। Q আঁকো।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 174" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="d34u" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#2563eb"/></marker></defs><line x1="78.8" y1="8" x2="78.8" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="120.4" y1="8" x2="120.4" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="162" y1="8" x2="162" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="203.6" y1="8" x2="203.6" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="245.2" y1="8" x2="245.2" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="286.8" y1="8" x2="286.8" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><line x1="328.4" y1="8" x2="328.4" y2="156" stroke="#94a3b8" stroke-width="1" stroke-dasharray="4 3"/><text x="44" y="35" font-size="12" text-anchor="end" fill="#101828">D</text><text x="54" y="22" font-size="9" text-anchor="end" fill="#475467">1</text><text x="54" y="43" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="58,40 102.7,40 102.7,18 146.4,18 146.4,40 190.1,40 190.1,18 271.2,18 271.2,40 354.4,40 354.4,18 370,18" stroke="#16a34a" stroke-width="2" fill="none"/><text x="44" y="81" font-size="12" text-anchor="end" fill="#101828">CLK</text><text x="54" y="68" font-size="9" text-anchor="end" fill="#475467">1</text><text x="54" y="89" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="58,86 78.8,86 78.8,64 93.4,64 93.4,86 120.4,86 120.4,64 135,64 135,86 162,86 162,64 176.6,64 176.6,86 203.6,86 203.6,64 218.2,64 218.2,86 245.2,86 245.2,64 259.8,64 259.8,86 286.8,86 286.8,64 301.4,64 301.4,86 328.4,86 328.4,64 343,64 343,86 370,86" stroke="#2563eb" stroke-width="2" fill="none"/><text x="44" y="127" font-size="12" text-anchor="end" fill="#101828">Q</text><text x="54" y="114" font-size="9" text-anchor="end" fill="#475467">1</text><text x="54" y="135" font-size="9" text-anchor="end" fill="#475467">0</text><polyline points="58,110 78.8,110 78.8,132 120.4,132 120.4,110 162,110 162,132 203.6,132 203.6,110 286.8,110 286.8,132 370,132" stroke="#dc2626" stroke-width="2" fill="none"/><text x="78.8" y="168" font-size="11" text-anchor="middle" fill="#101828">a</text><text x="120.4" y="168" font-size="11" text-anchor="middle" fill="#101828">b</text><text x="162" y="168" font-size="11" text-anchor="middle" fill="#101828">c</text><text x="203.6" y="168" font-size="11" text-anchor="middle" fill="#101828">d</text><text x="245.2" y="168" font-size="11" text-anchor="middle" fill="#101828">e</text><text x="286.8" y="168" font-size="11" text-anchor="middle" fill="#101828">f</text><text x="328.4" y="168" font-size="11" text-anchor="middle" fill="#101828">g</text><line x1="78.8" y1="84" x2="78.8" y2="72" stroke="#2563eb" stroke-width="2" marker-end="url(#d34u)"/><line x1="120.4" y1="84" x2="120.4" y2="72" stroke="#2563eb" stroke-width="2" marker-end="url(#d34u)"/><line x1="162" y1="84" x2="162" y2="72" stroke="#2563eb" stroke-width="2" marker-end="url(#d34u)"/><line x1="203.6" y1="84" x2="203.6" y2="72" stroke="#2563eb" stroke-width="2" marker-end="url(#d34u)"/><line x1="245.2" y1="84" x2="245.2" y2="72" stroke="#2563eb" stroke-width="2" marker-end="url(#d34u)"/><line x1="286.8" y1="84" x2="286.8" y2="72" stroke="#2563eb" stroke-width="2" marker-end="url(#d34u)"/><line x1="328.4" y1="84" x2="328.4" y2="72" stroke="#2563eb" stroke-width="2" marker-end="url(#d34u)"/></svg>
```
*চিত্র: D flip-flop-এর D, CLK আর Q।*

| PGT | a | b | c | d | e | f | g |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Edge-এ D | 0 | 1 | 0 | 1 | 1 | 0 | 0 |
| পরে Q | 0 | 1 | 0 | 1 | 1 | 0 | 0 |

**উত্তর:** প্রতিটা PGT-তে Q শুধু D-কে কপি করে আর মাঝখানে ধরে রাখে। e-তে চোখে পড়ার মতো কিছু হয় না (D আর Q দুটোই 1), g-তেও একই (দুটোই 0)।

**পরের প্রশ্ন (D latch, উদাহরণ 5-8):** একই যন্ত্রটা D latch হলে EN = 1 থাকার সময় Q, D-এর প্রতিটা পরিবর্তন অনুসরণ করত — পাঠের waveform দেখো: $T_1$ থেকে $T_2$ পর্যন্ত Q = 1, $T_3$ পর্যন্ত 1-এ আটকানো, তারপর $T_4$ পর্যন্ত D-কে কপি করে (1 → 0 → 1 → 0), এরপর 0-তেই থাকে।

## 3.5

**সমস্যা (উদাহরণ 5-13)।** চিত্র 5-46-এ X = 101 আর Y = 000, আর $X_2$-এর serial input 0। 6 নম্বর pulse পর্যন্ত প্রতিটা pulse-এর পরে register-এ কী থাকবে বের করো।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 150" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><rect x="26" y="30" width="46" height="52" rx="5" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="30" y="49" font-size="11" text-anchor="start" fill="#101828">D</text><text x="69" y="49" font-size="11" text-anchor="end" fill="#101828">X<tspan font-size="9" dy="3">2</tspan></text><polyline points="43,82 49,74 55,82" stroke="#101828" stroke-width="1.3" fill="none"/><text x="49" y="71" font-size="8" text-anchor="middle" fill="#101828">CLK</text><circle cx="49" cy="85.5" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="49,89 49,112" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="72,45 82,45" stroke="#101828" stroke-width="1.6" fill="none"/><rect x="82" y="30" width="46" height="52" rx="5" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="86" y="49" font-size="11" text-anchor="start" fill="#101828">D</text><text x="125" y="49" font-size="11" text-anchor="end" fill="#101828">X<tspan font-size="9" dy="3">1</tspan></text><polyline points="99,82 105,74 111,82" stroke="#101828" stroke-width="1.3" fill="none"/><text x="105" y="71" font-size="8" text-anchor="middle" fill="#101828">CLK</text><circle cx="105" cy="85.5" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="105,89 105,112" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="105" cy="112" r="2.5" fill="#101828"/><polyline points="128,45 138,45" stroke="#101828" stroke-width="1.6" fill="none"/><rect x="138" y="30" width="46" height="52" rx="5" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="142" y="49" font-size="11" text-anchor="start" fill="#101828">D</text><text x="181" y="49" font-size="11" text-anchor="end" fill="#101828">X<tspan font-size="9" dy="3">0</tspan></text><polyline points="155,82 161,74 167,82" stroke="#101828" stroke-width="1.3" fill="none"/><text x="161" y="71" font-size="8" text-anchor="middle" fill="#101828">CLK</text><circle cx="161" cy="85.5" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="161,89 161,112" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="161" cy="112" r="2.5" fill="#101828"/><polyline points="184,45 194,45" stroke="#101828" stroke-width="1.6" fill="none"/><rect x="194" y="30" width="46" height="52" rx="5" fill="#fde68a" stroke="#92400e" stroke-width="1.6"/><text x="198" y="49" font-size="11" text-anchor="start" fill="#101828">D</text><text x="237" y="49" font-size="11" text-anchor="end" fill="#101828">Y<tspan font-size="9" dy="3">2</tspan></text><polyline points="211,82 217,74 223,82" stroke="#101828" stroke-width="1.3" fill="none"/><text x="217" y="71" font-size="8" text-anchor="middle" fill="#101828">CLK</text><circle cx="217" cy="85.5" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="217,89 217,112" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="217" cy="112" r="2.5" fill="#101828"/><polyline points="240,45 250,45" stroke="#101828" stroke-width="1.6" fill="none"/><rect x="250" y="30" width="46" height="52" rx="5" fill="#fde68a" stroke="#92400e" stroke-width="1.6"/><text x="254" y="49" font-size="11" text-anchor="start" fill="#101828">D</text><text x="293" y="49" font-size="11" text-anchor="end" fill="#101828">Y<tspan font-size="9" dy="3">1</tspan></text><polyline points="267,82 273,74 279,82" stroke="#101828" stroke-width="1.3" fill="none"/><text x="273" y="71" font-size="8" text-anchor="middle" fill="#101828">CLK</text><circle cx="273" cy="85.5" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="273,89 273,112" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="273" cy="112" r="2.5" fill="#101828"/><polyline points="296,45 306,45" stroke="#101828" stroke-width="1.6" fill="none"/><rect x="306" y="30" width="46" height="52" rx="5" fill="#fde68a" stroke="#92400e" stroke-width="1.6"/><text x="310" y="49" font-size="11" text-anchor="start" fill="#101828">D</text><text x="349" y="49" font-size="11" text-anchor="end" fill="#101828">Y<tspan font-size="9" dy="3">0</tspan></text><polyline points="323,82 329,74 335,82" stroke="#101828" stroke-width="1.3" fill="none"/><text x="329" y="71" font-size="8" text-anchor="middle" fill="#101828">CLK</text><circle cx="329" cy="85.5" r="3.5" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.6"/><polyline points="329,89 329,112" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="329" cy="112" r="2.5" fill="#101828"/><polyline points="352,45 376,45" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="8,45 26,45" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="8" cy="45" r="3" fill="#101828"/><text x="8" y="35" font-size="11" text-anchor="start" fill="#101828">0</text><polyline points="49,112 329,112" stroke="#101828" stroke-width="1.6" fill="none"/><polyline points="49,112 49,126 130,126" stroke="#101828" stroke-width="1.6" fill="none"/><circle cx="130" cy="126" r="3" fill="#101828"/><text x="136" y="130" font-size="10" text-anchor="start" fill="#101828">Shift pulse (NGT)</text><text x="105" y="16" font-size="11" text-anchor="middle" fill="#101828">X register</text><text x="273" y="16" font-size="11" text-anchor="middle" fill="#101828">Y register</text><polyline points="26,22 184,22" stroke="#475467" stroke-width="1" fill="none"/><polyline points="194,22 352,22" stroke="#475467" stroke-width="1" fill="none"/></svg>
```
*চিত্র: পরপর যুক্ত দুটি 3-bit shift register।*

**নিয়ম:** প্রতিটা pulse-এ প্রতিটা FF তার বাঁ পাশের FF-এর মান নেয়: $X_2 \leftarrow 0$, $X_1 \leftarrow X_2$, $X_0 \leftarrow X_1$, $Y_2 \leftarrow X_0$, $Y_1 \leftarrow Y_2$, $Y_0 \leftarrow Y_1$।

| Pulse | $X_2X_1X_0$ | $Y_2Y_1Y_0$ |
|:-:|:-:|:-:|
| 0 | 101 | 000 |
| 1 | 010 | 100 |
| 2 | 001 | 010 |
| 3 | 000 | 101 |
| 4 | 000 | 010 |
| 5 | 000 | 001 |
| 6 | 000 | 000 |

**উত্তর:** 3 pulse-এর পরে Y = 101 (data পৌঁছে গেছে); 6 নম্বর pulse-এর পরে **ছয়টি FF-ই 0** — 0-গুলো data-কে ঠেলে $Y_0$ দিয়ে বের করে দিয়েছে।

## 3.6

**সমস্যা (উদাহরণ 5-16)।** চিত্র 5-50-এ: (a) X-এ data রাখতে MPU-কে কোন address দিতে হবে? (b) X = 0110, $A_{15}$–$A_8$ = 11111111, $D_3$–$D_0$ = 1011; একটি $\overline{WR}$ pulse-এর পরে X-এ কী থাকবে?

**(a)** AND 1 = 1 হলে তবেই AND 2 write pulse পার করে। AND 1-এ $A_{15}$–$A_9$ সরাসরি আর $A_8$ একটি inverter হয়ে আসে, তাই দরকার $A_{15}\ldots A_9 = 1$ আর $A_8 = 0$:

| $A_{15}$ | $A_{14}$ | $A_{13}$ | $A_{12}$ | $A_{11}$ | $A_{10}$ | $A_9$ | $A_8$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |

Address code = **11111110** (hex-এ FE)।

**(b)** এখানে $A_8 = 1$ → inverter-এর output 0 → AND 1 = 0 → AND 2-এর output 0-ই থাকে → FF-গুলোতে কোনো clock edge পৌঁছায় না। **X থাকে 0110**; data 1011 জমা হয় না।
