# BLOCK 2 (Part 2, Instruction Sets): Instructions, Operations and Registers

## 2.1 Elements of an Instruction and Address Formats

### Key ideas
- **Operation code (opcode):** says which operation to perform (ADD, MOV, …).
- **Source operand reference:** where the input operand(s) are (register, memory, I/O, or immediate).
- **Result operand reference:** where to put the result.
- **Next instruction reference:** where to fetch the next instruction; usually **implicit** (PC), explicit only in branches.
- **Three-address:** `OP dst, src1, src2` — shortest programs, longest instructions.
- **Two-address:** `OP dst, src` with dst = dst OP src; one operand is overwritten, so a MOV is often needed.
- **One-address:** the second operand is the **accumulator (AC)** implicitly: LOAD, ADD, STORE…
- **Zero-address:** all operands are on the **stack** (PUSH, POP; ADD pops two, pushes the result).
- Fewer addresses → shorter, simpler instructions but **more instructions** per program.

### Formulas
$$\text{opcodes} = 2^{k}\ (k = \text{opcode bits}),\quad \text{address field bits} = \frac{\text{word} - k}{\text{no. of addresses}},\quad \text{locations} = 2^{\text{field bits}}$$

| Format | Example for A = B + C |
|---|---|
| 3-address | ADD A, B, C |
| 2-address | MOV A, B ; ADD A, C |
| 1-address | LOAD B ; ADD C ; STORE A |
| 0-address | PUSH B ; PUSH C ; ADD ; POP A |

## 2.2 Types of Operations

### Key ideas
- **Data transfer:** copy data between register/memory, e.g. MOV, LOAD, STORE, PUSH, POP.
- **Arithmetic:** ADD, SUB, MUL, DIV, NEG (negate), INC, DEC, ABS.
- **Logical:** bit-wise operations AND, OR, NOT, XOR, shift, rotate.
- **Conversion:** change data format, e.g. binary ↔ decimal, translate (TR).
- **I/O:** transfer between CPU and an I/O port/device, e.g. IN, OUT.
- **System control:** privileged, OS-only instructions, e.g. disable/enable interrupts, change a control register, HALT in kernel mode.
- **Transfer of control:** change the order of execution: **branch** (jump, conditional or unconditional), **skip** (skip the next instruction, e.g. ISZ = increment and skip if zero), **procedure call/return** (CALL saves the return address, RETURN goes back).

| Instruction | Category |
|---|---|
| MOV R1, R2 | data transfer |
| NEG R1 | arithmetic |
| NOT R3 | logical |
| CALL / BRANCH / ISZ | transfer of control |
| IN R1, PORT3 | I/O |

## 2.3 Registers and Condition Codes

### Key ideas
- **User-visible registers:** the programmer (machine/assembly language) can use them:
  - **General purpose** (R0, R1, …): data or addresses.
  - **Data registers:** hold data only.
  - **Address registers:** hold addresses (pointers, index, stack pointer, segment).
  - **Condition codes (flags):** set by the CPU after an operation; the program can test them (read) but not set them directly.
- **Control and status registers (user-invisible):** used by the CPU itself:
  - **PC:** address of the next instruction.
  - **IR:** the instruction being executed.
  - **MAR:** address of the memory location to read/write.
  - **MBR:** data word just read from / to be written to memory.
  - **PSW:** holds the flags (Z, N, C, V…), interrupt enable, mode (user/supervisor).
- **Z flag:** 1 if the result is zero. **N flag:** 1 if the result is negative.
- **Immediate addressing (#):** the operand itself is in the instruction: `LOAD R2, #500` → R2 = 500.
- **Register indirect addressing ([R]):** the register holds the operand's address: `LOAD R1, [R2]` → R1 = Memory[R2].
