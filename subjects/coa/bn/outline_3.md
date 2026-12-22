# BLOCK 3 (Part 3, CPU): Instruction Cycle, Pipelining, RISC and CISC

## 3.1 Instruction Cycle, Fetch ও Interrupt

### মূল ধারণা
- **Instruction cycle:** একটি instruction সম্পূর্ণ করতে যে কাজগুলো লাগে। মূল রূপ = **fetch cycle + execute cycle**; বাড়তি অংশসহ = fetch → **indirect** → execute → **interrupt** cycle।
- **Fetch cycle:** PC-তে থাকা address থেকে পরের instruction memory থেকে পড়ে IR-এ আনা, তারপর PC বাড়ানো।
- **Indirect cycle:** **instruction যখন indirect addressing ব্যবহার করে** তখন এতে ঢোকে; operand-এর আসল (effective) address পেতে memory আরেকবার পড়া হয়।
- **Execute cycle:** opcode decode করা, operand fetch করা, কাজটি করা, ফল store করা।
- **Interrupt cycle:** একটি instruction শেষে **কোনো interrupt অপেক্ষায় থাকলে** (এবং enabled হলে) এতে ঢোকে; PC সংরক্ষণ করে interrupt handler-এর address PC-তে বসায়।
- **PC** = পরের instruction-এর address; **MAR** = memory-র যে address পড়া/লেখা হবে; **MBR** = memory থেকে পড়া বা memory-তে লেখা data; **IR** = এখন চলমান instruction।
- **Bus:** **address bus** address বহন করে (MAR থেকে), **data bus** data বহন করে (MBR-এ/থেকে), **control bus** READ/WRITE সংকেত বহন করে।

### সূত্র
- Operand পেতে memory access: **direct = 1 + 1 = 2**, **indirect = 1 + 2 = 3** (instruction fetch + operand-এর access)।
- Fetch-এর ধাপ: $MAR \leftarrow PC$; $MBR \leftarrow M[MAR]$, $PC \leftarrow PC + 1$; $IR \leftarrow MBR$।
- Interrupt-এর ধাপ: $MBR \leftarrow PC$; $MAR \leftarrow$ save address (SP), $PC \leftarrow$ handler-এর address; $M[MAR] \leftarrow MBR$।

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 392" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="o31bn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs><rect x="24" y="12" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="28.0" font-size="11" text-anchor="middle" fill="#101828">Instruction-এর address গণনা</text><polyline points="117.0,36 117.0,50" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31bn)"/><rect x="24" y="50" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="66.0" font-size="11" text-anchor="middle" fill="#101828">Instruction fetch</text><polyline points="117.0,74 117.0,88" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31bn)"/><rect x="24" y="88" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="104.0" font-size="11" text-anchor="middle" fill="#101828">Instruction decode</text><polyline points="117.0,112 117.0,126" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31bn)"/><rect x="24" y="126" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="142.0" font-size="11" text-anchor="middle" fill="#101828">Operand-এর address গণনা</text><polyline points="117.0,150 117.0,164" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31bn)"/><rect x="24" y="164" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="180.0" font-size="11" text-anchor="middle" fill="#101828">Operand fetch</text><polyline points="117.0,188 117.0,202" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31bn)"/><rect x="24" y="202" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="218.0" font-size="11" text-anchor="middle" fill="#101828">Data operation</text><polyline points="117.0,226 117.0,240" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31bn)"/><rect x="24" y="240" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="256.0" font-size="11" text-anchor="middle" fill="#101828">ফলের address গণনা</text><polyline points="117.0,264 117.0,278" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31bn)"/><rect x="24" y="278" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="294.0" font-size="11" text-anchor="middle" fill="#101828">Operand store</text><polyline points="117.0,302 117.0,316" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31bn)"/><rect x="24" y="316" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="332.0" font-size="11" text-anchor="middle" fill="#101828">Interrupt আছে কি?</text><rect x="24" y="354" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5" stroke-dasharray="4 3"/><text x="117.0" y="370.0" font-size="11" text-anchor="middle" fill="#101828">Interrupt</text><polyline points="117.0,340 117.0,354" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31bn)"/><text x="126.0" y="350" font-size="9" text-anchor="start" fill="#92400e">আছে</text><rect x="244" y="145.0" width="104" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5" stroke-dasharray="4 3"/><text x="296.0" y="161.0" font-size="11" text-anchor="middle" fill="#101828">Indirection</text><polyline points="210,138.0 244,151.0" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31bn)"/><polyline points="244,163.0 210,176.0" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31bn)"/><rect x="244" y="259.0" width="104" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5" stroke-dasharray="4 3"/><text x="296.0" y="275.0" font-size="11" text-anchor="middle" fill="#101828">Indirection</text><polyline points="210,252.0 244,265.0" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31bn)"/><polyline points="244,277.0 210,290.0" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31bn)"/><polyline points="24,328.0 9,328.0 9,24.0 24,24.0" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31bn)"/><text x="6" y="176.0" font-size="9" text-anchor="middle" fill="#92400e" transform="rotate(-90 6 176.0)">interrupt নেই: পরের instruction</text><polyline points="210,366.0 366,366.0 366,24.0 210,24.0" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31bn)"/><text x="374" y="195.0" font-size="9" text-anchor="middle" fill="#92400e" transform="rotate(90 374 195.0)">interrupt-এর পর: পরের instruction</text><text x="296.0" y="66.0" font-size="10" text-anchor="middle" fill="#1e3a8a">fetch cycle</text><text x="296.0" y="218.0" font-size="10" text-anchor="middle" fill="#1e3a8a">execute cycle</text><text x="296.0" y="362.0" font-size="10" text-anchor="middle" fill="#1e3a8a">interrupt cycle</text></svg>
```
*চিত্র: Indirect (ড্যাশ দেওয়া) ও interrupt অবস্থাসহ instruction cycle-এর state diagram।*

## 3.2 Pipelining ও Hazard

### মূল ধারণা
- **Pipelining:** instruction চালানোর কাজকে কয়েকটি stage-এ ভাগ করা, যাতে একই সময়ে কয়েকটি instruction আলাদা আলাদা stage-এ থাকে (কারখানার উৎপাদন-লাইনের মতো)।
- **৬টি stage (Stallings):** **FI** instruction fetch, **DI** instruction decode, **CO** operand-এর address গণনা, **FO** operand fetch, **EI** instruction execute, **WO** ফল (operand) লেখা।
- **Speed-up:** pipeline ছাড়া সময় ÷ pipeline-সহ সময়; আদর্শ সর্বোচ্চ মান **k** (stage-এর সংখ্যা)।
- **Branch penalty:** branch নেওয়া হলে আগে fetch করা instruction-গুলো বাতিল (flush) হয়; এতে যে cycle নষ্ট হয়।
- **Hazard:** এমন অবস্থা যেখানে পরের instruction তার নির্ধারিত clock cycle-এ চলতে পারে না (pipeline **stall** বা bubble)।
- **Data hazard (RAW):** আগের instruction যে ফল এখনো লেখেনি, পরের instruction তা পড়তে চায়। সমাধান: **forwarding (bypassing)** বা stall/NOP।
- **Control (branch) hazard:** branch-এর ফল না জানা পর্যন্ত কোন instruction fetch হবে জানা যায় না। সমাধান: **branch prediction**, delayed branch, branch target আগে fetch।
- **Structural (resource) hazard:** একই cycle-এ দুটি instruction একই hardware চায় (যেমন memory-র একটি মাত্র port)। সমাধান: **instruction ও data-র জন্য আলাদা memory/cache**, বা stall।

### সূত্র
| রাশি | সূত্র |
|---|---|
| Pipeline-সহ cycle | $k + n - 1$ |
| Pipeline ছাড়া cycle | $n \times k$ |
| Speed-up | $\dfrac{nk}{k + n - 1}$ |
| Branch penalty (stage $s$-এর পর ফল জানা গেলে) | $s - 1$ cycle (EI হলো stage 5 → 4 cycle) |

## 3.3 Exception, Interrupt ও RISC বনাম CISC

### মূল ধারণা
- **Exception (trap):** চলমান instruction-এর কারণে ঘটা **ভেতরের, synchronous** ঘটনা, যেমন শূন্য দিয়ে ভাগ, অবৈধ opcode, page fault।
- **Interrupt:** কোনো device বা timer থেকে আসা **বাইরের, asynchronous** সংকেত, চলমান instruction-এর কারণে নয় (যেমন I/O শেষ হওয়া)।
- **সামলানোর ধাপ:** অবস্থা সংরক্ষণ (PC, flag/PSW) → **handler**-এ যাওয়া (vector table থেকে address) → সমস্যা সামলানো, তারপর program আবার চালু করা বা বন্ধ করা।
- **RISC (Reduced Instruction Set Computer):** অল্প, সরল, **নির্দিষ্ট দৈর্ঘ্যের** instruction, বেশিরভাগ ১ cycle-এ, **load/store** architecture, অনেক register, **hardwired** control। উদাহরণ: ARM, MIPS, RISC-V।
- **CISC (Complex Instruction Set Computer):** অনেক জটিল, **পরিবর্তনশীল দৈর্ঘ্যের** instruction, অনেক addressing mode, বেশিরভাগ instruction memory operand নিতে পারে, **microprogrammed** control। উদাহরণ: Intel x86।
- RISC program-এ instruction বেশি লাগে কিন্তু প্রতিটি দ্রুত ও সহজে **pipeline** করা যায়; CISC program ছোট হয়।
