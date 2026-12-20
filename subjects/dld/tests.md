# Digital Logic Design — Mock Tests

## MOCK TEST — SET A (Multiplexer and demultiplexer)

Draw every logic symbol, truth table and circuit neatly. A labelled diagram earns most of the marks.

**Q1.** Define a multiplexer. Why is it called a "data selector"? Write the relation between the number of data inputs and select lines. [3]

**Q2.** Draw the logic symbol and truth table of a 2-to-1 multiplexer. Derive its Boolean expression using a K-map and draw the logic diagram. [5]

**Q3.** Design a 4-to-1 multiplexer: give the logic symbol, function table, Boolean expression and logic diagram. [5]

**Q4.** Construct (a) a 4-to-1 multiplexer using 2-to-1 multiplexers, and (b) an 8-to-1 multiplexer using two 4-to-1 multiplexers and one 2-to-1 multiplexer. [5]

**Q5.** Implement the sum output of a full adder, $S(A, B, C) = \sum m(1, 2, 4, 7)$, using an 8-to-1 multiplexer. [5]

**Q6.** Explain a 1-to-4 demultiplexer with its logic symbol, function table, Boolean expressions and logic diagram. [5]

**Q7.** Distinguish between a multiplexer and a demultiplexer. Write four applications of each. [4]

## MOCK TEST — SET B (Decoder and encoder)

Show the truth table first, then the expressions, then the circuit.

**Q1.** What is a decoder? Draw the block diagram, truth table and logic circuit of a 2-to-4 decoder with an enable input. [5]

**Q2.** Construct a 3-to-8 decoder using two 2-to-4 decoders with enable inputs. Explain how it works. [4]

**Q3.** Design a 2-to-4 decoder with an active-LOW enable using NAND gates. Give its truth table. [4]

**Q4.** Implement a full adder using a 3-to-8 decoder and OR gates. [5]

**Q5.** Design an octal-to-binary (8-to-3) encoder. What are the major limitations of an ordinary encoder? [5]

**Q6.** Design a 4-to-2 priority encoder with a valid output V: truth table, K-maps, Boolean expressions and circuit. [5]

## MOCK TEST — SET C (Latches and flip-flops · 🚫 excluded by sir)

Draw waveforms on a common time axis with dashed lines at each clock edge.

**Q1.** What is a latch? Explain the NAND-gate latch with its function table. Why is SET = RESET = 0 not allowed? [5]

**Q2.** The inputs of a NAND latch are $\overline{SET}$ and $\overline{RESET}$, and Q = 0 at the start. $\overline{RESET}$ goes LOW briefly at $T_1$; $\overline{SET}$ goes LOW from $T_2$ to $T_3$ and again briefly at $T_4$; $\overline{RESET}$ goes LOW again from $T_5$ to $T_6$. At all other times both inputs are HIGH. Draw the Q waveform and explain each change. [4]

**Q3.** Distinguish between a latch and a flip-flop. Explain positive-edge and negative-edge triggering with a diagram. [4]

**Q4.** Explain the clocked J-K flip-flop with its logic symbol, truth table and internal circuit. Show the toggle operation with a waveform. [5]

**Q5.** Compare an edge-triggered D flip-flop with a D latch (transparent latch), using their function tables and waveforms. [4]

**Q6.** Two 3-bit shift registers X and Y are connected in series ($X_2 \to X_1 \to X_0 \to Y_2 \to Y_1 \to Y_0$), and the D input of $X_2$ is held LOW. At the start X = 101 and Y = 000. Show the contents of both registers after each of the first three shift pulses, and after the sixth pulse. [5]

## MOCK TEST — SET D (Counters)

Numerical questions: show every step.

**Q1.** What is an asynchronous (ripple) counter? Explain a 4-bit ripple counter with its circuit and waveforms. Why is it called a "ripple" counter? [5]

**Q2.** Define the MOD number of a counter. A counter must count up to 1000 items on a conveyor belt. How many flip-flops are required? [3]

**Q3.** A MOD-8 counter is in the 101 state. What will its state be after 13 clock pulses? [2]

**Q4.** A ripple counter has six flip-flops. Find (a) its MOD number, (b) the frequency at the last flip-flop when the input clock is 1 MHz, (c) its range of counting states, and (d) its state after 129 pulses, starting from 000000. [4]

**Q5.** Explain the propagation delay problem in ripple counters. With $t_{pd} = 50$ ns per flip-flop, how long after the clock edge does the third flip-flop of a 3-bit ripple counter change? [4]

**Q6.** Distinguish between synchronous and asynchronous counters. Write two applications of each. [5]

**Q7.** Design a MOD-6 counter by clearing a MOD-8 ripple counter. Show the circuit, the counting sequence and the waveforms. [5]

**Q8.** In the microcomputer circuit of Figure 5-50, (a) what address code must the MPU put out for data to be transferred into register X? (b) If $X_3$–$X_0$ = 0110, $A_{15}$–$A_8$ = 11111111 and $D_3$–$D_0$ = 1011, what will register X hold after a $\overline{WR}$ pulse? [4]
