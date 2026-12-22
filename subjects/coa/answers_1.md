## A1
+45 = 00101101

**(a) Sign-magnitude:** sign bit 1 + magnitude 0101101 → **10101101**

**(b) Two's complement:**

| Step | Bits |
|---|---|
| +45 in binary | 00101101 |
| Invert all bits (1's complement) | 11010010 |
| Add 1 | **11010011** |

So −45 = **11010011**.

## A2
**(a)**
- 10110100: MSB = 1 → negative. Two's complement: invert → 01001011, +1 → 01001100 = 76. Value = **−76**.
- 01111111: MSB = 0 → positive = 64+32+16+8+4+2+1 = **+127**.

**(b)** Range = $-2^{7}$ to $2^{7}-1$ = **−128 to +127**. Most negative = **10000000** (−128), most positive = **01111111** (+127).

## A3
**(a)** Sign extension: copy the sign bit (1) into the 8 new bits → **11111111 11101110** (still −18).

**(b)** 00000000 11101110 has MSB 0, so it is read as positive: 128+64+32+8+4+2 = **+238** (wrong value). That is why negative numbers must be sign-extended, not zero-padded.

## A4
37 = 00100101, 59 = 00111011

**Two's complement of 59 (= −59):** invert → 11000100, +1 → **11000101**

**Addition:**

| | Bits |
|---|---|
| 37 | 00100101 |
| + (−59) | 11000101 |
| Sum | **11101010** (no carry out) |

**Verify:** MSB = 1 → negative. Two's complement of 11101010 → 00010101 + 1 = 00010110 = 22. Result = **−22**, and 37 − 59 = −22 ✓. Operands had opposite signs, so no overflow.

## A5
100 = 01100100, 50 = 00110010

| | Bits |
|---|---|
| 100 | 01100100 |
| + 50 | 00110010 |
| Sum | 10010110 |

The result's MSB is 1, so it reads as **−106**, but 100 + 50 = 150 > +127. **Yes, overflow occurs.**

**Detection:** both operands are positive (sign 0) but the sum is negative (sign 1) → overflow. In hardware: carry into the MSB = 1, carry out of the MSB = 0; $1 \oplus 0 = 1$ → **OF = 1**.

## A6
```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 300" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><defs><marker id="A6arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#101828"/></marker></defs><rect x="20" y="10" width="140" height="32" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="90" y="30" text-anchor="middle" fill="#101828" font-weight="bold">Register A</text><rect x="220" y="10" width="140" height="32" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="290" y="30" text-anchor="middle" fill="#101828" font-weight="bold">Register B</text><rect x="270" y="72" width="100" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="320" y="91" text-anchor="middle" fill="#101828">Complementer</text><rect x="200" y="132" width="150" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="275" y="151" text-anchor="middle" fill="#101828">Switch (MUX)</text><rect x="40" y="196" width="270" height="34" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="175" y="217" text-anchor="middle" fill="#101828" font-weight="bold">Adder</text><rect x="330" y="200" width="44" height="26" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="352" y="217" text-anchor="middle" fill="#101828" font-weight="bold">OF</text><rect x="95" y="262" width="180" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.6"/><text x="185" y="281" text-anchor="middle" fill="#101828">Result → A</text><path d="M290 42 L290 56" stroke="#101828" stroke-width="1.5" fill="none"/><circle cx="290" cy="56" r="2.5" fill="#101828"/><path d="M290 56 L235 56 L235 132" stroke="#101828" stroke-width="1.5" fill="none" marker-end="url(#A6arr)"/><path d="M290 56 L320 56 L320 72" stroke="#101828" stroke-width="1.5" fill="none" marker-end="url(#A6arr)"/><path d="M320 102 L320 132" stroke="#101828" stroke-width="1.5" fill="none" marker-end="url(#A6arr)"/><text x="229" y="95" text-anchor="end" font-size="11" fill="#101828">B</text><text x="326" y="124" text-anchor="start" font-size="11" fill="#101828">B̅ / −B</text><path d="M275 162 L275 196" stroke="#101828" stroke-width="1.5" fill="none" marker-end="url(#A6arr)"/><path d="M65 42 L65 196" stroke="#101828" stroke-width="1.5" fill="none" marker-end="url(#A6arr)"/><text x="71" y="120" text-anchor="start" font-size="11" fill="#101828">A</text><path d="M175 230 L175 262" stroke="#101828" stroke-width="1.5" fill="none" marker-end="url(#A6arr)"/><path d="M310 213 L330 213" stroke="#101828" stroke-width="1.5" fill="none" marker-end="url(#A6arr)"/><path d="M186 147 L200 147" stroke="#101828" stroke-width="1.5" fill="none" marker-end="url(#A6arr)"/><text x="180" y="142" text-anchor="end" font-size="11" fill="#101828">SW</text><text x="180" y="158" text-anchor="end" font-size="10" fill="#101828">0 = add, 1 = sub</text></svg>
```

*Figure: Hardware for two's complement addition and subtraction.*

- **Registers A and B** hold the two operands; the result goes back to A.
- **Complementer** produces the two's complement of B (−B).
- **Switch (SW)** is the add/subtract control: it passes **B when SW = 0** and **−B when SW = 1**.
- **Adder** adds A and the selected input; **OF** is set to 1 on overflow.

**A + B:** SW = 0 → adder gets A and B → A + B.
**A − B:** SW = 1 → adder gets A and −B → A + (−B) = **A − B**. So the same adder does both, using $A - B = A + (\text{two's complement of } B)$.

## A7
**(a) Partial products** (M = 1011 = 11, Q = 1101 = 13):

| Multiplier bit | Partial product |
|---|---|
| $q_0$ = 1 | 1011 |
| $q_1$ = 0 | 0000 (shifted 1 left) |
| $q_2$ = 1 | 1011 (shifted 2 left) = 101100 |
| $q_3$ = 1 | 1011 (shifted 3 left) = 1011000 |
| Sum | **10001111** |

1011 + 0 + 101100 + 1011000 = 10001111 = **143** (11 × 13 = 143 ✓).

**Why double length:** multiplying two n-bit numbers can give up to 2n bits (largest 4-bit case 15 × 15 = 225 needs 8 bits), so the product needs a **double-length (2n-bit)** register pair (A, Q).

**(b)** Rule per cycle: if $Q_0$ = 1 → Add (A ← A + M); then Shift C, A, Q right.

| Step | C | A | Q | Operation |
|---|---|---|---|---|
| Initial | 0 | 0000 | 1101 | M = 1011 |
| 1 | 0 | 1011 | 1101 | Add ($Q_0$ = 1): A ← A + M |
| 1 | 0 | 0101 | 1110 | Shift |
| 2 | 0 | 0010 | 1111 | Shift only ($Q_0$ = 0) |
| 3 | 0 | 1101 | 1111 | Add ($Q_0$ = 1): A ← A + M |
| 3 | 0 | 0110 | 1111 | Shift |
| 4 | 1 | 0001 | 1111 | Add ($Q_0$ = 1): A ← A + M, carry → C |
| 4 | 0 | 1000 | 1111 | Shift |

**Product = A,Q = 1000 1111 = 10001111 = 143.**
