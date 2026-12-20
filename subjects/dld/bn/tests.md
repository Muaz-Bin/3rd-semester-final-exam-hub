# ডিজিটাল লজিক ডিজাইন — মক টেস্ট

## MOCK TEST — SET A (Multiplexer ও demultiplexer)

প্রতিটা logic symbol, truth table আর circuit পরিষ্কার করে আঁকো। নাম লেখা চিত্রেই বেশিরভাগ নম্বর।

**Q1.** Multiplexer-এর সংজ্ঞা দাও। একে "data selector" বলা হয় কেন? Data input আর select line-এর সংখ্যার সম্পর্কটি লেখো। [3]

**Q2.** 2-to-1 multiplexer-এর logic symbol আর truth table আঁকো। K-map দিয়ে এর Boolean expression বের করো আর logic diagram আঁকো। [5]

**Q3.** একটি 4-to-1 multiplexer ডিজাইন করো: logic symbol, function table, Boolean expression আর logic diagram দাও। [5]

**Q4.** তৈরি করো (ক) 2-to-1 multiplexer দিয়ে একটি 4-to-1 multiplexer, আর (খ) দুটি 4-to-1 multiplexer ও একটি 2-to-1 multiplexer দিয়ে একটি 8-to-1 multiplexer। [5]

**Q5.** একটি 8-to-1 multiplexer দিয়ে full adder-এর sum output, $S(A, B, C) = \sum m(1, 2, 4, 7)$, বাস্তবায়ন করো। [5]

**Q6.** Logic symbol, function table, Boolean expression আর logic diagram সহ একটি 1-to-4 demultiplexer ব্যাখ্যা করো। [5]

**Q7.** Multiplexer আর demultiplexer-এর মধ্যে পার্থক্য লেখো। প্রত্যেকটির চারটি করে ব্যবহার লেখো। [4]

## MOCK TEST — SET B (Decoder ও encoder)

আগে truth table, তারপর expression, তারপর circuit দেখাও।

**Q1.** Decoder কী? Enable input সহ একটি 2-to-4 decoder-এর block diagram, truth table আর logic circuit আঁকো। [5]

**Q2.** Enable input যুক্ত দুটি 2-to-4 decoder দিয়ে একটি 3-to-8 decoder তৈরি করো। এটি কীভাবে কাজ করে ব্যাখ্যা করো। [4]

**Q3.** NAND gate দিয়ে active-LOW enable যুক্ত একটি 2-to-4 decoder ডিজাইন করো। এর truth table দাও। [4]

**Q4.** একটি 3-to-8 decoder আর OR gate দিয়ে full adder বাস্তবায়ন করো। [5]

**Q5.** একটি octal-to-binary (8-to-3) encoder ডিজাইন করো। সাধারণ encoder-এর প্রধান সীমাবদ্ধতাগুলো কী কী? [5]

**Q6.** Valid output V সহ একটি 4-to-2 priority encoder ডিজাইন করো: truth table, K-map, Boolean expression আর circuit। [5]

## MOCK TEST — SET C (Latch ও flip-flop · 🚫 স্যার বাদ দিয়েছেন)

একই সময়-অক্ষে waveform আঁকো, প্রতিটা clock edge-এ ড্যাশ রেখা দাও।

**Q1.** Latch কী? Function table সহ NAND gate latch ব্যাখ্যা করো। SET = RESET = 0 কেন দেওয়া যায় না? [5]

**Q2.** একটি NAND latch-এর input হলো $\overline{SET}$ আর $\overline{RESET}$, শুরুতে Q = 0। $T_1$-এ $\overline{RESET}$ অল্প সময়ের জন্য LOW হয়; $T_2$ থেকে $T_3$ পর্যন্ত আর আবার $T_4$-এ অল্প সময়ের জন্য $\overline{SET}$ LOW হয়; $T_5$ থেকে $T_6$ পর্যন্ত $\overline{RESET}$ আবার LOW হয়। বাকি সময় দুটো input-ই HIGH। Q-এর waveform আঁকো আর প্রতিটা পরিবর্তন ব্যাখ্যা করো। [4]

**Q3.** Latch আর flip-flop-এর পার্থক্য লেখো। চিত্রসহ positive-edge আর negative-edge triggering ব্যাখ্যা করো। [4]

**Q4.** Logic symbol, truth table আর ভেতরের circuit সহ clocked J-K flip-flop ব্যাখ্যা করো। Waveform দিয়ে toggle কাজটি দেখাও। [5]

**Q5.** Function table আর waveform দিয়ে edge-triggered D flip-flop আর D latch (transparent latch)-এর তুলনা করো। [4]

**Q6.** দুটি 3-bit shift register X আর Y পরপর যুক্ত ($X_2 \to X_1 \to X_0 \to Y_2 \to Y_1 \to Y_0$), আর $X_2$-এর D input LOW রাখা আছে। শুরুতে X = 101 আর Y = 000। প্রথম তিনটি shift pulse-এর প্রতিটির পরে আর ষষ্ঠ pulse-এর পরে দুটো register-এ কী থাকবে দেখাও। [5]

## MOCK TEST — SET D (Counter)

অঙ্কের প্রশ্ন: প্রতিটা ধাপ দেখাও।

**Q1.** Asynchronous (ripple) counter কী? Circuit আর waveform সহ একটি 4-bit ripple counter ব্যাখ্যা করো। একে "ripple" counter বলা হয় কেন? [5]

**Q2.** Counter-এর MOD সংখ্যার সংজ্ঞা দাও। একটি কনভেয়র বেল্টে ১০০০টি জিনিস গোনার মতো counter লাগবে। কয়টি flip-flop লাগবে? [3]

**Q3.** একটি MOD-8 counter 101 অবস্থায় আছে। ১৩টি clock pulse-এর পরে এর অবস্থা কী হবে? [2]

**Q4.** একটি ripple counter-এ ছয়টি flip-flop আছে। বের করো (ক) এর MOD সংখ্যা, (খ) input clock 1 MHz হলে শেষ flip-flop-এর frequency, (গ) গণনার অবস্থার সীমা, আর (ঘ) 000000 থেকে শুরু করলে ১২৯টি pulse-এর পরের অবস্থা। [4]

**Q5.** Ripple counter-এর propagation delay সমস্যা ব্যাখ্যা করো। প্রতিটি flip-flop-এ $t_{pd} = 50$ ns হলে, একটি 3-bit ripple counter-এর তৃতীয় flip-flop clock edge-এর কত পরে বদলায়? [4]

**Q6.** Synchronous আর asynchronous counter-এর পার্থক্য লেখো। প্রত্যেকটির দুটি করে ব্যবহার লেখো। [5]

**Q7.** একটি MOD-8 ripple counter-কে clear করে MOD-6 counter ডিজাইন করো। Circuit, গণনার ক্রম আর waveform দেখাও। [5]

**Q8.** Figure 5-50-এর microcomputer circuit-এ, (ক) register X-এ data পাঠাতে MPU-কে কোন address code দিতে হবে? (খ) যদি $X_3$–$X_0$ = 0110, $A_{15}$–$A_8$ = 11111111 আর $D_3$–$D_0$ = 1011 হয়, তাহলে একটি $\overline{WR}$ pulse-এর পরে register X-এ কী থাকবে? [4]
