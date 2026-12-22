# BLOCK 1 (Part 1, Arithmetic): Computer Arithmetic

## 1.1 Integer Representation (Sign-Magnitude and Two's Complement)

### Key ideas
- **Sign bit (MSB):** the leftmost bit; 0 = positive, 1 = negative.
- **Sign-magnitude:** MSB = sign, the other $n-1$ bits = magnitude. −45 = 1 0101101. Drawbacks: two zeros (+0 and −0) and add/subtract need separate sign logic.
- **One's complement:** invert every bit (0 ↔ 1).
- **Two's complement (negation rule):** invert every bit, then add 1. Positive numbers are the same as in unsigned binary.
- **Reading a negative pattern:** if MSB = 1, take the two's complement again to get the magnitude, then put a minus sign. 10110100 → 01001100 = 76 → **−76**.
- **Range (n bits):** $-2^{n-1}$ to $2^{n-1}-1$; for 8 bits **−128 (10000000) to +127 (01111111)**. Only one zero.
- **Sign extension:** to make a number longer, copy the sign bit into all new left positions. −18: 11101110 → 11111111 11101110. Padding a negative number with 0s is wrong (gives a large positive value).

### Formulas
$$\text{value} = -b_{n-1}2^{n-1} + \sum_{i=0}^{n-2} b_i 2^i$$

| Item | Sign-magnitude | Two's complement |
|---|---|---|
| Zero | +0 and −0 | only one 0 |
| 8-bit range | −127 to +127 | −128 to +127 |
| Arithmetic | needs sign logic | ordinary binary addition |

## 1.2 Addition, Subtraction and Overflow

### Key ideas
- **Addition:** add the two n-bit patterns as ordinary binary numbers; the carry out of the MSB is **discarded**.
- **Subtraction rule:** $A - B = A + (\text{two's complement of } B)$, so one adder does both jobs.
- **Overflow:** the true result does not fit in n bits (outside −128…+127 for 8 bits).
- **Overflow rule:** if two numbers with the **same sign** are added and the result has the **opposite sign**, overflow has occurred. Adding numbers of opposite signs never overflows.
- **Hardware check:** overflow = carry into MSB XOR carry out of MSB.
- **Add/subtract hardware:** registers A and B, a **complementer** (gives −B), a **switch (SW)** that selects B or −B, an **adder**, and the **OF** (overflow) flag. SW = 0 → A + B; SW = 1 → A + (−B) = A − B.

### Formulas
$$\text{OF} = C_{in,\,MSB} \oplus C_{out,\,MSB}$$

| Case | Overflow possible? |
|---|---|
| (+) + (+) | yes, if result looks negative |
| (−) + (−) | yes, if result looks positive |
| (+) + (−) | never |

## 1.3 Unsigned Multiplication (Shift-and-Add)

### Key ideas
- **Partial product:** for each multiplier bit, = multiplicand if the bit is 1, = 0 if the bit is 0; each one is shifted one place further left.
- **Product** = sum of all partial products.
- **Double length:** n-bit × n-bit gives up to **2n bits** (1111 × 1111 = 15 × 15 = 225 needs 8 bits), so the result is kept in two registers.
- **Registers:** M = multiplicand, Q = multiplier, A = accumulator (starts at 0), C = 1-bit carry (starts at 0). Product ends up in **A,Q**.
- **Each cycle (n times):** if $Q_0 = 1$ then $A \leftarrow A + M$ (carry goes to C); then **shift C, A, Q right by 1** (C → A's MSB, A's LSB → Q's MSB, $Q_0$ is lost).
- After n cycles the multiplier has been shifted out completely.

### Flowchart (in words)
START → C, A ← 0; M ← multiplicand; Q ← multiplier; count ← n → **is $Q_0$ = 1?** yes: C, A ← A + M → shift right C, A, Q; count ← count − 1 → **count = 0?** no: repeat; yes: END (product in A, Q).
