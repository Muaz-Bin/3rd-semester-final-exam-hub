# কম্পিউটার অর্গানাইজেশন ও আর্কিটেকচার — সাজেশন প্রশ্ন

## MOCK TEST — SET A (কম্পিউটারের গাণিতিক কাজ)

৩০টি সাজেশন প্রশ্নের ১–৭ নম্বর প্রশ্ন। নম্বর assignment অনুযায়ী দেওয়া।

**Q1.** −45-কে 8 bit-এ (a) sign-magnitude এবং (b) two's complement পদ্ধতিতে লেখো। তোমার two's complement রূপান্তরের ধাপগুলো দেখাও। [0.75]

**Q2.** (a) 8-bit two's complement pattern 10110100 ও 01111111 কোন দশমিক মান বোঝায়? (b) একটি 8-bit two's complement সংখ্যা কোন সীমার পূর্ণসংখ্যা প্রকাশ করতে পারে? দুই প্রান্তের bit pattern লেখো। [0.75]

**Q3.** −18-এর 8-bit two's complement pattern হলো 11101110। (a) −18-কে 16-bit two's complement সংখ্যা হিসেবে লেখো। (b) 8-bit pattern-টির আগে ভুল করে আটটি 0 বসালে কোন দশমিক মান পাওয়া যায়? [0.5]

**Q4.** 8-bit two's complement যোগ ব্যবহার করে 37 − 59 নির্ণয় করো। বিয়োজ্যের two's complement, যোগ, এবং ফলাফলের চিহ্ন ও মান যাচাই দেখাও। [1]

**Q5.** 8-bit two's complement সংখ্যা ব্যবহার করে 100 ও 50 যোগ করো। Overflow হয় কি? Overflow কীভাবে শনাক্ত করা হয় দেখাও। [1]

**Q6.** Two's complement যোগ ও বিয়োগের জন্য ব্যবহৃত hardware-এর একটি চিহ্নিত block diagram আঁকো (register, adder, complementer, যোগ/বিয়োগ নিয়ন্ত্রণ signal ও overflow flag)। একই hardware কীভাবে A + B ও A − B দুটোই করে ব্যাখ্যা করো। [1.25]

**Q7.** Shift-and-add পদ্ধতিতে unsigned সংখ্যা M = 1011 (multiplicand) ও Q = 1101 (multiplier) গুণ করো।
(a) আংশিক গুণফলগুলো ও চূড়ান্ত গুণফল লেখো, এবং ফলাফলের কেন দ্বিগুণ দৈর্ঘ্য লাগে ব্যাখ্যা করো।
(b) Register-ভিত্তিক flowchart (register C, A, Q, M: $Q_0$ = 1 হলে A = A + M; তারপর C, A, Q একসাথে ডানে shift) ব্যবহার করে নিচের table পূরণ করো। [2]

| ধাপ | C | A | Q | কাজ |
|---|---|---|---|---|
| শুরু | 0 | 0000 | 1101 | M = 1011 |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |

## MOCK TEST — SET B (Instruction set ও register)

৭–১৪ নম্বর প্রশ্ন।

**Q8.** একটি machine instruction-এর চারটি উপাদানের নাম লেখো। ADD R3, R1, R2 (R3 = R1 + R2) instruction-এ প্রতিটি উপাদান চিহ্নিত করো। [0.75]

**Q9.** X = (A + B) × C − D নির্ণয়ের instruction ক্রম লেখো, যেখানে A, B, C, D ও X memory-র ঘর; ব্যবহার করো (a) three-address, (b) two-address (OP dst, src, যেখানে dst = dst OP src), (c) one-address (accumulator) এবং (d) zero-address (stack) instruction। প্রতিটি ক্ষেত্রে instruction সংখ্যা বলো। [2]

**Q10.** একটি machine-এর instruction word 24 bit, opcode 6 bit; বাকি bit-গুলো address field-গুলোর মধ্যে সমানভাবে ভাগ করা।
(a) এটি কতগুলো ভিন্ন opcode রাখতে পারে?
(b) Two-address format-এ প্রতিটি address field কত bit চওড়া এবং এটি কতগুলো memory ঘর address করতে পারে?
(c) Format বদলে three-address করলে প্রতিটি address field কত bit চওড়া হবে এবং কতগুলো ঘর address করা যাবে? [1.25]

**Q11.** নিচের table-এর প্রতিটি instruction-এর operation-এর শ্রেণি (data transfer, arithmetic, logical, conversion, I/O, system control বা transfer of control) লেখো। [0.75]

| # | Instruction | Operation-এর শ্রেণি |
|---|---|---|
| 1 | MOV R1, R2 | |
| 2 | NEG R1 | |
| 3 | NOT R3 | |
| 4 | CALL SUB1 | |
| 5 | IN R1, PORT3 | |
| 6 | শুধু OS-এর একটি instruction যা interrupt বন্ধ করে | |

**Q12.** নিচের program-টি R1 = −3 নিয়ে চলে। ISZ R1 instruction R1-কে 1 বাড়ায় এবং ফলাফল শূন্য হলে পরের instruction skip করে।
`200: ADD A` · `201: ISZ R1` · `202: BRANCH 200` · `203: HALT`
(a) ADD A কতবার execute হয়? (b) R1-এর শেষ মান কত? (c) ISZ ও BRANCH কোন শ্রেণির instruction? [0.75]

**Q13.** নিচের table-এর প্রতিটি বিষয়কে user-visible বা user-invisible register হিসেবে শ্রেণিবদ্ধ করো এবং এর ভূমিকা বলো। [1]

| # | Register / বিষয় | User-visible নাকি user-invisible? | ভূমিকা |
|---|---|---|---|
| (i) | PC | | |
| (ii) | LOAD R2, #7-এর R2 | | |
| (iii) | MAR | | |
| (iv) | R1 = 5 থাকা অবস্থায় SUB R1, #5-এর পর Z flag | | |
| (v) | IR | | |
| (vi) | R2 = 500 থাকা অবস্থায় LOAD R1, [R2]-এর R2 | | |

**Q14.** Memory-র ঘর 500-তে আছে 25। নিচের program trace করো এবং table পূরণ করো (ধরে নাও শুধু ADD ও SUB flag বদলায়, এবং শুরুতে Z = 0, N = 0)।
`LOAD R2, #500` · `LOAD R1, [R2]` · `ADD R1, #10` · `SUB R1, #35` [1]

| Instruction-এর পর | R1 | R2 | Z | N |
|---|---|---|---|---|
| শুরু | ? | ? | 0 | 0 |
| LOAD R2, #500 | | | | |
| LOAD R1, [R2] | | | | |
| ADD R1, #10 | | | | |
| SUB R1, #35 | | | | |

## MOCK TEST — SET C (Instruction cycle, pipelining, RISC ও CISC)

৩০টি সাজেশন প্রশ্নের ১৫–২৩ নম্বর প্রশ্ন।

**Q15.** Indirect cycle ও interrupt cycle-সহ instruction cycle-এর state diagram আঁকো, এবং কখন indirect cycle-এ ঢোকা হয় তা লেখো। [1]

**Q16.** PC-তে 300 আছে এবং Memory[300]-এ পরের instruction আছে। Instruction কীভাবে fetch হয় তা ধাপে ধাপে বর্ণনা করো, এবং ব্যবহৃত register (PC, MAR, MBR, IR) ও bus-এর নাম লেখো। Fetch শেষ হলে PC-র মান কত? [1]

**Q17.** ADD @200 instruction-টি indirect addressing ব্যবহার করে, যেখানে Memory[200] = 300 এবং Memory[300] = 12। Operand পেতে (instruction fetch-সহ) কয়টি memory access লাগে? Direct addressing-এর instruction ADD 200-এ কয়টি লাগত? ব্যাখ্যা করো। [0.75]

**Q18.** PC = 450 থাকা অবস্থায় একটি program-এ interrupt আসে। Program যাতে পরে আবার চালু হতে পারে এবং interrupt handler শুরু হতে পারে, সেজন্য CPU যে ধাপগুলো নেয় তা লেখো। (ধরে নাও, সংরক্ষিত PC লেখা হয় memory location 2000-এ, যা stack pointer দেয়।) [1]

**Q19.** একটি 6-stage pipeline-এর stage-গুলো হলো FI, DI, CO, FO, EI ও WO, প্রতিটি এক clock cycle নেয়।
(a) পাঁচটি instruction I1 থেকে I5-এর জন্য clock cycle 1–10-এর timing table পূরণ করো (প্রতিটি ঘরে stage-এর নাম লেখো)।
(b) Pipelining-সহ ও pipelining ছাড়া পাঁচটি instruction-এর কয়টি clock cycle লাগে?
(c) Speed-up নির্ণয় করো। [1.5]

**Q20.** একই 6-stage pipeline-এ (cycle 1 থেকে প্রতি cycle-এ একটি করে instruction fetch হয়), I3 একটি conditional branch যা নেওয়া হয় (taken), এবং branch-এর ফল জানা যায় শুধু তার EI stage-এর পরে।
(a) Target instruction কোন clock cycle-এ তার FI stage শুরু করে?
(b) I3-এর পরে fetch হওয়া কয়টি instruction বাতিল করতে হয়?
(c) Branch না থাকার তুলনায় কয়টি clock cycle নষ্ট হয়? [1]

**Q21.** প্রতিটি ক্ষেত্রে hazard চিহ্নিত করো, কারণ ব্যাখ্যা করো এবং একটি সমাধান দাও (table: ক্ষেত্র · Hazard-এর ধরন · কারণ · একটি সমাধান)।
(a) I1: ADD R1, R2, R3-এর পরে I2: SUB R4, R1, R5।
(b) I3: BEQ R4, R0, LABEL (পরের কোন instruction fetch হবে তা এখনো জানা নেই)।
(c) একটি LOAD-এর memory দরকার ঠিক সেই cycle-এ, যখন পরের একটি instruction fetch হচ্ছে, আর memory-র port মাত্র একটি। [1.25]

**Q22.** একটি program R2 = 0 অবস্থায় DIV R1, R2 চালায়। (a) এই ঘটনার নাম কী? (b) এটি সামলাতে CPU কোন তিনটি কাজ করে? (c) Interrupt আর exception-এর পার্থক্য কী? [0.5]

**Q23.** অন্তত চারটি দিক ব্যবহার করে একটি table-এ RISC ও CISC-এর তুলনা করো (যেমন instruction-এর দৈর্ঘ্য, memory access, register, control unit, program-এর আকার)। [0.75]

## MOCK TEST — SET D (Cloud, virtualization, MapReduce ও data center)

৩০টি সাজেশন প্রশ্নের ২৪–৩০ নম্বর প্রশ্ন।

**Q24.** প্রতিটি পরিস্থিতিতে service model (SaaS, PaaS বা IaaS) চিহ্নিত করো এবং কে কী সামলায় তা লেখো: (a) একদল শিক্ষার্থী Google Docs-এ রিপোর্ট লেখে এবং Zoom-এ মিটিং করে। (b) একজন developer কোনো server configure না করেই Firebase-এ একটি app-এর backend deploy করে। (c) একজন administrator Amazon EC2-তে virtual machine ভাড়া নেয় এবং নিজের OS ও software install করে। [1]

**Q25.** একটি বিশ্ববিদ্যালয়ের একটি মাত্র ভৌত server আছে, আর তারা এতে তিনটি বিচ্ছিন্ন ল্যাব পরিবেশ চালাতে চায়। স্তরভিত্তিক চিত্র আঁকো (hardware, hypervisor, guest OS ও application-সহ virtual machine), hypervisor-এর ভূমিকা লেখো, এবং data center-এ Type 1 না Type 2 hypervisor ব্যবহার করবে তা বলো। [0.75]

**Q26.** একজন developer-কে যত কম সম্ভব memory ব্যবহার করে কয়েক সেকেন্ডের মধ্যে 50টি বিচ্ছিন্ন application instance চালু করতে হবে। তুমি virtual machine নেবে না container? তোমার পছন্দের পক্ষে তিনটি পার্থক্য দাও। [0.5]

**Q27.** এই তিনটি লাইনের শব্দ গুনতে MapReduce ব্যবহার করো: Line 1 = "cat dog cat", Line 2 = "dog bird", Line 3 = "cat bird bird"। প্রতিটি লাইনের Map output, Shuffle (দলবদ্ধ) output এবং চূড়ান্ত Reduce output দেখাও। MapReduce-কে কেন batch processing model বলা হয়? [1.25]

**Q28.** একটি heterogeneous cluster-এ একটি MapReduce job-এর task-গুলো node A, B, C ও D-তে যথাক্রমে 10, 12, 11 ও 40 মিনিট নেয়।
(a) Job কখন শেষ হয়, এবং ধীর task-টিকে কী বলে?
(b) Node A অলস বসে আছে, তাই speculative execution মিনিট 12-এ A-তে D-এর task-এর একটি backup কপি চালু করে, যা A-তে 10 মিনিট নেয়। এখন job কখন শেষ হয় এবং কত সময় বাঁচে?
(c) ধীর machine সামলানোর আরও একটি কৌশল লেখো। [1]

**Q29.** একটি rack-এ 1 Gbps link-সহ 40টি server আছে, যেগুলো একটি Top-of-Rack switch-এ যুক্ত, এবং সেই switch-এর aggregation স্তরে একটি 10 Gbps uplink আছে। (a) Oversubscription ratio নির্ণয় করো। (b) সব server একসাথে rack-এর বাইরে data পাঠালে প্রতিটি server কত bandwidth পায়? (c) কত uplink capacity হলে oversubscription থাকবে না? [0.75]

**Q30.** একটি 1 GB (1024 MB) file HDFS-এ 128 MB block size ও replication factor 3 দিয়ে রাখা হয়েছে। (a) কয়টি block তৈরি হয়? (b) মোট কয়টি block replica রাখা হয়? (c) মোট কত raw storage লাগে? (d) প্রতিটি block-এর তিনটি কপি আলাদা আলাদা machine-এ থাকলে কয়টি machine নষ্ট হলেও কোনো data হারাবে না? ব্যাখ্যা করো। [1.25]
