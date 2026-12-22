# Computer Organization and Architecture — Suggestion Questions (Assignment 02, Batch 252)

## MOCK TEST — SET A (Computer arithmetic)

Questions 1–7 of the 30 suggested questions. Marks are as given in the assignment.

**Q1.** Represent −45 in 8 bits using (a) sign-magnitude and (b) two's complement. Show the steps of your two's complement conversion. [0.75]

**Q2.** (a) What decimal values do the 8-bit two's complement patterns 10110100 and 01111111 represent? (b) What range of integers can an 8-bit two's complement number represent? Write the bit patterns of both extremes. [0.75]

**Q3.** The 8-bit two's complement pattern of −18 is 11101110. (a) Write −18 as a 16-bit two's complement number. (b) What decimal value results if the 8-bit pattern is wrongly padded with eight leading zeros? [0.5]

**Q4.** Compute 37 − 59 using 8-bit two's complement addition. Show the two's complement of the subtrahend, the addition, and verify the sign and magnitude of the result. [1]

**Q5.** Add 100 and 50 using 8-bit two's complement numbers. Does overflow occur? Show how overflow is detected. [1]

**Q6.** Draw a labelled block diagram of the hardware used for two's complement addition and subtraction (registers, adder, complementer, add/subtract control signal and overflow flag). Explain how the same hardware performs both A + B and A − B. [1.25]

**Q7.** Multiply the unsigned numbers M = 1011 (multiplicand) and Q = 1101 (multiplier) using the shift-and-add method.
(a) Write the partial products and the final product, and explain why the result needs double length.
(b) Using the register-based flowchart (registers C, A, Q, M: if Q0 = 1 then A = A + M; then shift C, A, Q right together), complete the table below. [2]

| Step | C | A | Q | Operation |
|---|---|---|---|---|
| Initial | 0 | 0000 | 1101 | M = 1011 |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |

## MOCK TEST — SET B (Instruction sets and registers)

Questions 8–14.

**Q8.** List the four elements of a machine instruction. Identify each element in the instruction ADD R3, R1, R2 (R3 = R1 + R2). [0.75]

**Q9.** Write the instruction sequence to evaluate X = (A + B) × C − D, where A, B, C, D and X are memory locations, using (a) three-address, (b) two-address (OP dst, src, where dst = dst OP src), (c) one-address (accumulator) and (d) zero-address (stack) instructions. State the number of instructions in each case. [2]

**Q10.** A machine has a 24-bit instruction word with a 6-bit opcode; the remaining bits are divided equally among the address fields.
(a) How many distinct opcodes can it have?
(b) For a two-address format, how wide is each address field and how many memory locations can it address?
(c) If the format is changed to three addresses, how wide is each address field and how many locations can it address? [1.25]

**Q11.** Name the category of operation (data transfer, arithmetic, logical, conversion, I/O, system control or transfer of control) for each instruction in the table below. [0.75]

| # | Instruction | Category of operation |
|---|---|---|
| 1 | MOV R1, R2 | |
| 2 | NEG R1 | |
| 3 | NOT R3 | |
| 4 | CALL SUB1 | |
| 5 | IN R1, PORT3 | |
| 6 | An operating-system-only instruction that disables interrupts | |

**Q12.** The following program runs with R1 = −3. The instruction ISZ R1 increments R1 by 1 and skips the next instruction if the result is zero.
`200: ADD A` · `201: ISZ R1` · `202: BRANCH 200` · `203: HALT`
(a) How many times is ADD A executed? (b) What is the final value of R1? (c) Which category of instruction are ISZ and BRANCH? [0.75]

**Q13.** Classify each item in the table below as a user-visible or user-invisible register and state its role. [1]

| # | Register / item | User-visible or user-invisible? | Role |
|---|---|---|---|
| (i) | PC | | |
| (ii) | R2 in LOAD R2, #7 | | |
| (iii) | MAR | | |
| (iv) | Z flag after SUB R1, #5 when R1 = 5 | | |
| (v) | IR | | |
| (vi) | R2 in LOAD R1, [R2] when R2 = 500 | | |

**Q14.** Memory location 500 contains 25. Trace the following program and complete the table (assume only ADD and SUB change the flags, and initially Z = 0, N = 0).
`LOAD R2, #500` · `LOAD R1, [R2]` · `ADD R1, #10` · `SUB R1, #35` [1]

| After instruction | R1 | R2 | Z | N |
|---|---|---|---|---|
| Initial | ? | ? | 0 | 0 |
| LOAD R2, #500 | | | | |
| LOAD R1, [R2] | | | | |
| ADD R1, #10 | | | | |
| SUB R1, #35 | | | | |

## MOCK TEST — SET C (Instruction cycle, pipelining, RISC and CISC)

Questions 15–23.

**Q15.** Draw the instruction cycle state diagram including the indirect cycle and the interrupt cycle, and state when the indirect cycle is entered. [1]

**Q16.** The PC contains 300 and Memory[300] holds the next instruction. Describe, step by step, how the instruction is fetched, naming the registers (PC, MAR, MBR, IR) and buses involved. What is the value of the PC when the fetch is complete? [1]

**Q17.** The instruction ADD @200 uses indirect addressing, where Memory[200] = 300 and Memory[300] = 12. How many memory accesses are needed (including the instruction fetch) to obtain the operand? How many would the direct-addressing instruction ADD 200 need? Explain. [0.75]

**Q18.** A program is interrupted while PC = 450. List the steps the CPU takes so that the program can resume later and the interrupt handler can start. (Assume the saved PC is written to memory location 2000, given by the stack pointer.) [1]

**Q19.** A 6-stage pipeline has the stages FI, DI, CO, FO, EI and WO, each taking one clock cycle.
(a) Complete the timing table for five instructions I1 to I5 over clock cycles 1–10 (write the stage name in each cell).
(b) How many clock cycles do the five instructions need with pipelining and without pipelining?
(c) Find the speed-up. [1.5]

**Q20.** In the same 6-stage pipeline (one instruction fetched per cycle starting at cycle 1), I3 is a conditional branch that is taken, and the branch outcome is known only after its EI stage.
(a) In which clock cycle does the target instruction start its FI stage?
(b) How many instructions fetched after I3 must be discarded?
(c) How many clock cycles are lost compared with no branch? [1]

**Q21.** Identify the hazard in each case, explain the reason, and suggest one fix (table: Case · Hazard type · Reason · One fix).
(a) I1: ADD R1, R2, R3 followed by I2: SUB R4, R1, R5.
(b) I3: BEQ R4, R0, LABEL (the next instruction to fetch is not known yet).
(c) A LOAD needs the memory in the same cycle in which a later instruction is fetched, and the memory has only one port. [1.25]

**Q22.** A program executes DIV R1, R2 with R2 = 0. (a) Name this event. (b) What three things does the CPU do to handle it? (c) How does an interrupt differ from an exception? [0.5]

**Q23.** Compare RISC and CISC in a table using at least four aspects (for example instruction length, memory access, registers, control unit, program size). [0.75]

## MOCK TEST — SET D (Cloud, virtualization, MapReduce and data centers)

Questions 24–30.

**Q24.** Identify the service model (SaaS, PaaS or IaaS) in each scenario and say who manages what: (a) A student team writes reports in Google Docs and attends meetings on Zoom. (b) A developer deploys an app backend on Firebase without configuring any server. (c) An administrator rents virtual machines on Amazon EC2 and installs her own OS and software. [1]

**Q25.** A university has one physical server and wants to run three isolated lab environments on it. Draw the layered diagram (hardware, hypervisor, virtual machines with guest OS and applications), state the role of the hypervisor, and say whether you would use a Type 1 or a Type 2 hypervisor in a data center. [0.75]

**Q26.** A developer must start 50 isolated application instances within seconds using as little memory as possible. Would you choose virtual machines or containers? Give three differences that support your choice. [0.5]

**Q27.** Use MapReduce to count the words in these three lines: Line 1 = "cat dog cat", Line 2 = "dog bird", Line 3 = "cat bird bird". Show the Map output of each line, the Shuffle (grouped) output and the final Reduce output. Why is MapReduce called a batch processing model? [1.25]

**Q28.** In a heterogeneous cluster, the tasks of one MapReduce job take 10, 12, 11 and 40 minutes on nodes A, B, C and D respectively.
(a) When does the job finish, and what is the slow task called?
(b) Node A is idle, so speculative execution starts a backup copy of D's task on A at minute 12, taking 10 minutes on A. When does the job finish now and how much time is saved?
(c) State one more technique for handling slow machines. [1]

**Q29.** A rack has 40 servers with 1 Gbps links each, connected to a Top-of-Rack switch that has one 10 Gbps uplink to the aggregation layer. (a) Find the oversubscription ratio. (b) If all servers send data out of the rack at the same time, how much bandwidth does each server get? (c) What uplink capacity removes the oversubscription? [0.75]

**Q30.** A 1 GB (1024 MB) file is stored in HDFS with a block size of 128 MB and a replication factor of 3. (a) How many blocks are created? (b) How many block replicas are stored in total? (c) How much raw storage is used? (d) If the three copies of every block are on different machines, how many machines can fail without losing any data? Explain. [1.25]
