# BLOCK 3 (Part 3, CPU): Instruction Cycle, Pipelining, RISC and CISC

## 3.1 Instruction Cycle, Fetch and Interrupts

### Key ideas
- **Instruction cycle:** the processing needed for one instruction. Basic form = **fetch cycle + execute cycle**; with extras = fetch → **indirect** → execute → **interrupt** cycle.
- **Fetch cycle:** read the next instruction from memory (address in PC) into IR, then increment PC.
- **Indirect cycle:** entered **when the instruction uses indirect addressing**; it reads memory once more to get the operand's real (effective) address.
- **Execute cycle:** decode the opcode, fetch operands, do the operation, store the result.
- **Interrupt cycle:** entered at the end of an instruction **if an interrupt is pending** (and enabled); it saves the PC and loads the address of the interrupt handler into the PC.
- **PC** = address of next instruction; **MAR** = address to read/write in memory; **MBR** = data word read from / written to memory; **IR** = the instruction being executed.
- **Buses:** **address bus** carries the address (from MAR), **data bus** carries the word (to/from MBR), **control bus** carries the READ/WRITE signal.

### Formulas
- Memory accesses to get an operand: **direct = 1 + 1 = 2**, **indirect = 1 + 2 = 3** (instruction fetch + operand accesses).
- Fetch micro-steps: $MAR \leftarrow PC$; $MBR \leftarrow M[MAR]$, $PC \leftarrow PC + 1$; $IR \leftarrow MBR$.
- Interrupt micro-steps: $MBR \leftarrow PC$; $MAR \leftarrow$ save address (SP), $PC \leftarrow$ handler address; $M[MAR] \leftarrow MBR$.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 392" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="o31en" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs><rect x="24" y="12" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="28.0" font-size="11" text-anchor="middle" fill="#101828">Instruction address calculation</text><polyline points="117.0,36 117.0,50" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31en)"/><rect x="24" y="50" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="66.0" font-size="11" text-anchor="middle" fill="#101828">Instruction fetch</text><polyline points="117.0,74 117.0,88" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31en)"/><rect x="24" y="88" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="104.0" font-size="11" text-anchor="middle" fill="#101828">Instruction operation decoding</text><polyline points="117.0,112 117.0,126" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31en)"/><rect x="24" y="126" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="142.0" font-size="11" text-anchor="middle" fill="#101828">Operand address calculation</text><polyline points="117.0,150 117.0,164" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31en)"/><rect x="24" y="164" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="180.0" font-size="11" text-anchor="middle" fill="#101828">Operand fetch</text><polyline points="117.0,188 117.0,202" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31en)"/><rect x="24" y="202" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="218.0" font-size="11" text-anchor="middle" fill="#101828">Data operation</text><polyline points="117.0,226 117.0,240" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31en)"/><rect x="24" y="240" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="256.0" font-size="11" text-anchor="middle" fill="#101828">Operand address calculation</text><polyline points="117.0,264 117.0,278" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31en)"/><rect x="24" y="278" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="294.0" font-size="11" text-anchor="middle" fill="#101828">Operand store</text><polyline points="117.0,302 117.0,316" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31en)"/><rect x="24" y="316" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="117.0" y="332.0" font-size="11" text-anchor="middle" fill="#101828">Interrupt check</text><rect x="24" y="354" width="186" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5" stroke-dasharray="4 3"/><text x="117.0" y="370.0" font-size="11" text-anchor="middle" fill="#101828">Interrupt</text><polyline points="117.0,340 117.0,354" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31en)"/><text x="126.0" y="350" font-size="9" text-anchor="start" fill="#92400e">interrupt</text><rect x="244" y="145.0" width="104" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5" stroke-dasharray="4 3"/><text x="296.0" y="161.0" font-size="11" text-anchor="middle" fill="#101828">Indirection</text><polyline points="210,138.0 244,151.0" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31en)"/><polyline points="244,163.0 210,176.0" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31en)"/><rect x="244" y="259.0" width="104" height="24" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5" stroke-dasharray="4 3"/><text x="296.0" y="275.0" font-size="11" text-anchor="middle" fill="#101828">Indirection</text><polyline points="210,252.0 244,265.0" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31en)"/><polyline points="244,277.0 210,290.0" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31en)"/><polyline points="24,328.0 9,328.0 9,24.0 24,24.0" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31en)"/><text x="6" y="176.0" font-size="9" text-anchor="middle" fill="#92400e" transform="rotate(-90 6 176.0)">no interrupt: next instruction</text><polyline points="210,366.0 366,366.0 366,24.0 210,24.0" stroke="#101828" stroke-width="1.4" fill="none" marker-end="url(#o31en)"/><text x="374" y="195.0" font-size="9" text-anchor="middle" fill="#92400e" transform="rotate(90 374 195.0)">after interrupt: next instruction</text><text x="296.0" y="66.0" font-size="10" text-anchor="middle" fill="#1e3a8a">fetch cycle</text><text x="296.0" y="218.0" font-size="10" text-anchor="middle" fill="#1e3a8a">execute cycle</text><text x="296.0" y="362.0" font-size="10" text-anchor="middle" fill="#1e3a8a">interrupt cycle</text></svg>
```
*Figure: Instruction cycle state diagram with indirect (dashed) and interrupt states.*

## 3.2 Pipelining and Hazards

### Key ideas
- **Pipelining:** splitting instruction execution into stages so that several instructions are in different stages at the same time (like an assembly line).
- **6 stages (Stallings):** **FI** fetch instruction, **DI** decode instruction, **CO** calculate operands (effective address), **FO** fetch operands, **EI** execute instruction, **WO** write operand.
- **Speed-up:** ratio of time without pipeline to time with pipeline; the ideal maximum is **k** (number of stages).
- **Branch penalty:** cycles wasted when a taken branch makes the already-fetched instructions useless; they are flushed.
- **Hazard:** a situation that stops the next instruction from executing in its planned clock cycle (pipeline **stall**/bubble).
- **Data hazard (RAW):** an instruction needs a result that an earlier instruction has not yet written. Fix: **forwarding (bypassing)** or stall/NOP.
- **Control (branch) hazard:** the next instruction to fetch is not known until the branch is resolved. Fix: **branch prediction**, delayed branch, prefetch branch target.
- **Structural (resource) hazard:** two instructions need the same hardware (e.g. one memory port) in the same cycle. Fix: **separate instruction and data memory/cache**, or stall.

### Formulas
| Quantity | Formula |
|---|---|
| Cycles with pipeline | $k + n - 1$ |
| Cycles without pipeline | $n \times k$ |
| Speed-up | $\dfrac{nk}{k + n - 1}$ |
| Branch penalty (outcome known after stage $s$) | $s - 1$ cycles (EI is stage 5 → 4 cycles) |

## 3.3 Exceptions, Interrupts and RISC vs CISC

### Key ideas
- **Exception (trap):** an **internal, synchronous** event caused by the instruction being executed, e.g. divide by zero, invalid opcode, page fault.
- **Interrupt:** an **external, asynchronous** signal from a device or timer, not caused by the current instruction (e.g. I/O complete).
- **Handling:** save the state (PC, flags/PSW) → jump to the **handler** (address from the vector table) → handle it, then resume or terminate the program.
- **RISC (Reduced Instruction Set Computer):** few, simple, **fixed-length** instructions, mostly one cycle each, **load/store** architecture, many registers, **hardwired** control. Examples: ARM, MIPS, RISC-V.
- **CISC (Complex Instruction Set Computer):** many complex, **variable-length** instructions, many addressing modes, memory operands allowed in most instructions, **microprogrammed** control. Example: Intel x86.
- RISC programs have more instructions but each is fast and easy to **pipeline**; CISC programs are shorter.
