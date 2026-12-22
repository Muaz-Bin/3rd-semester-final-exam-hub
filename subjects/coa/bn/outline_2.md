# BLOCK 2 (Part 2, Instruction Sets): Instructions, Operations and Registers

## 2.1 Instruction-এর উপাদান ও Address Format

### মূল ধারণা
- **Operation code (opcode):** কোন কাজ করতে হবে তা বলে (ADD, MOV, …)।
- **Source operand reference:** input operand কোথায় আছে (register, memory, I/O, বা immediate)।
- **Result operand reference:** ফলাফল কোথায় রাখতে হবে।
- **Next instruction reference:** পরের instruction কোথা থেকে fetch হবে; সাধারণত **অন্তর্নিহিত** (PC), শুধু branch-এ সরাসরি লেখা থাকে।
- **Three-address:** `OP dst, src1, src2` — program সবচেয়ে ছোট, instruction সবচেয়ে লম্বা।
- **Two-address:** `OP dst, src`, যেখানে dst = dst OP src; একটি operand মুছে যায়, তাই প্রায়ই একটি MOV লাগে।
- **One-address:** দ্বিতীয় operand অন্তর্নিহিতভাবে **accumulator (AC)**: LOAD, ADD, STORE…
- **Zero-address:** সব operand থাকে **stack**-এ (PUSH, POP; ADD দুটো pop করে ফলাফল push করে)।
- কম address → ছোট, সহজ instruction কিন্তু program-এ **বেশি instruction** লাগে।

### সূত্র
$$\text{opcodes} = 2^{k}\ (k = \text{opcode bits}),\quad \text{address field bits} = \frac{\text{word} - k}{\text{no. of addresses}},\quad \text{locations} = 2^{\text{field bits}}$$

| Format | A = B + C-এর উদাহরণ |
|---|---|
| 3-address | ADD A, B, C |
| 2-address | MOV A, B ; ADD A, C |
| 1-address | LOAD B ; ADD C ; STORE A |
| 0-address | PUSH B ; PUSH C ; ADD ; POP A |

## 2.2 Operation-এর প্রকারভেদ

### মূল ধারণা
- **Data transfer:** register/memory-র মধ্যে data কপি করে, যেমন MOV, LOAD, STORE, PUSH, POP।
- **Arithmetic:** ADD, SUB, MUL, DIV, NEG (চিহ্ন উল্টানো), INC, DEC, ABS।
- **Logical:** bit-ভিত্তিক কাজ AND, OR, NOT, XOR, shift, rotate।
- **Conversion:** data-র format বদলায়, যেমন binary ↔ decimal, translate (TR)।
- **I/O:** CPU আর I/O port/যন্ত্রের মধ্যে আদান-প্রদান, যেমন IN, OUT।
- **System control:** বিশেষ অধিকারপ্রাপ্ত, শুধু OS-এর instruction, যেমন interrupt বন্ধ/চালু করা, control register বদলানো।
- **Transfer of control:** execute হওয়ার ক্রম বদলায়: **branch** (jump, শর্তসাপেক্ষ বা শর্তহীন), **skip** (পরের instruction বাদ দেয়, যেমন ISZ = বাড়াও এবং শূন্য হলে skip), **procedure call/return** (CALL ফেরার address সংরক্ষণ করে, RETURN সেখানে ফিরে যায়)।

| Instruction | শ্রেণি |
|---|---|
| MOV R1, R2 | data transfer |
| NEG R1 | arithmetic |
| NOT R3 | logical |
| CALL / BRANCH / ISZ | transfer of control |
| IN R1, PORT3 | I/O |

## 2.3 Register ও Condition Code

### মূল ধারণা
- **User-visible register:** programmer (machine/assembly ভাষায়) এগুলো ব্যবহার করতে পারে:
  - **General purpose** (R0, R1, …): data বা address।
  - **Data register:** শুধু data রাখে।
  - **Address register:** address রাখে (pointer, index, stack pointer, segment)।
  - **Condition code (flag):** কোনো কাজের পর CPU এগুলো set করে; program এগুলো পরীক্ষা করতে (পড়তে) পারে কিন্তু সরাসরি set করতে পারে না।
- **Control ও status register (user-invisible):** CPU নিজে ব্যবহার করে:
  - **PC:** পরের instruction-এর address।
  - **IR:** এখন যে instruction execute হচ্ছে।
  - **MAR:** যে memory ঘর read/write হবে তার address।
  - **MBR:** memory থেকে এইমাত্র পড়া / memory-তে লেখার data।
  - **PSW:** flag (Z, N, C, V…), interrupt enable, mode (user/supervisor) রাখে।
- **Z flag:** ফলাফল শূন্য হলে 1। **N flag:** ফলাফল ঋণাত্মক হলে 1।
- **Immediate addressing (#):** operand নিজেই instruction-এর ভেতরে থাকে: `LOAD R2, #500` → R2 = 500।
- **Register indirect addressing ([R]):** register-এ operand-এর address থাকে: `LOAD R1, [R2]` → R1 = Memory[R2]।
