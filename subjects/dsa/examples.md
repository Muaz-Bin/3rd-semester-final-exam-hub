# Worked Examples (one section per topic id)

## 1.1
**Example: name every part of this binary tree**
```
              50            level 0
            /    \
          30      70        level 1
         /  \       \
       20    40      80     level 2
             /
           35               level 3
```
| Term | Answer for this tree |
|---|---|
| Root | 50 |
| Parent / child | 30 is the parent of 20 and 40. 40 is a child of 30 |
| Leaves | 20, 35, 80 |
| Internal nodes | 50, 30, 70, 40 |
| A path | 50 → 30 → 40 → 35 |
| Subtree of 30 | {30, 20, 40, 35} |
| Levels | 50: 0 · 30, 70: 1 · 20, 40, 80: 2 · 35: 3 |
| Height of the tree | 3 (the longest root-to-leaf path has 3 edges) |
| Keys | the numbers stored: 50, 30, 70, … |
| Visiting / traversing | Visiting = processing one node (e.g. printing 40). Traversing = visiting **all** nodes once in some order |

**Quick math:** a tree of height 3 holds at most 2⁴ − 1 = **15 nodes**. This one has 7. A tree with 7 nodes has height between ⌈log₂8⌉ − 1 = **2** and 7 − 1 = **6**.

## 1.2
**Example: build a BST, then traverse, search and delete**
Insert 50, 30, 70, 20, 40, 60, 80:
```
            50
          /    \
        30      70
       /  \    /  \
     20   40  60   80
```
| Traversal | Rule | Result |
|---|---|---|
| Pre-order | Root, Left, Right | 50, 30, 20, 40, 70, 60, 80 |
| In-order | Left, Root, Right | 20, 30, 40, 50, 60, 70, 80 (sorted ✓) |
| Post-order | Left, Right, Root | 20, 40, 30, 60, 80, 70, 50 |

**Search 60:** 60 > 50 → go right to 70. 60 < 70 → go left to 60, found in **3 comparisons** (not 7).

**Delete 30** (it has two children): replace it with its **in-order successor**, the smallest key in its right subtree, which is **40**. Then remove the old 40 (a leaf):
```
            50
          /    \
        40      70
       /       /  \
     20       60   80
```

## 2.1
**Example: describe this undirected graph completely**
```
   A ───── B
   │     /
   │   /
   C ───── D
```
- V = {A, B, C, D}, E = {AB, AC, BC, CD} → 4 vertices, 4 edges.
- **Degrees:** A = 2, B = 2, C = 3, D = 1. Sum = 8 = 2 × 4 edges ✓ (handshaking lemma).
- **Simple path:** A → B → C → D. **Cycle:** A → B → C → A.
- **Connected?** Yes. Every vertex can reach every other.
- **Complete?** No. K₄ needs 4 × 3 / 2 = 6 edges, and AD and BD are missing.
- **Tree?** No. It has a cycle (and 4 edges, not n − 1 = 3). Removing BC would make it a tree.

**Adjacency matrix and adjacency list**

| | A | B | C | D |
|---|---|---|---|---|
| **A** | 0 | 1 | 1 | 0 |
| **B** | 1 | 0 | 1 | 0 |
| **C** | 1 | 1 | 0 | 1 |
| **D** | 0 | 0 | 1 | 0 |

List: A → B, C · B → A, C · C → A, B, D · D → C

## 2.2
**Example: BFS and DFS from A on the same graph** (neighbours in alphabetical order)
```
        A
       / \
      B   C
     / \   \
    D   E ─ F
```
Edges: AB, AC, BD, BE, CF, EF.

**BFS (queue):**

| Dequeue | Add to queue | Queue |
|---|---|---|
| A | B, C | B C |
| B | D, E | C D E |
| C | F | D E F |
| D | none | E F |
| E | (F already seen) | F |
| F | none | empty |

**BFS order: A, B, C, D, E, F.** Levels: A = 0, B and C = 1, D, E and F = 2. These are also the shortest distances in edges.

**DFS (stack / recursion):** A → B → D (dead end, back to B) → E → F → C (back up to A, done).
**DFS order: A, B, D, E, F, C.**

Note that DFS reaches F through E, while BFS reaches F through C. Same graph, different visit order.

## 3.1
**Example 1: the four rotation cases on 3 nodes**
```
 LL: insert 30,20,10     RR: insert 10,20,30     LR: insert 30,10,20       RL: insert 10,30,20
      30                  10                          30                    10
     /                      \                        /                        \
    20     right-rotate      20     left-rotate     10      left(10) then      30   right(30) then
   /       at 30  ──►         \     at 10 ──►        \      right(30) ──►     /     left(10) ──►
  10                           30                     20                     20
                 All four end as:     20
                                     /  \
                                   10    30
```
**Example 2: insert 50, 40, 30, 35, 33**
- 50, 40, 30 → LL at 50 → **right rotation** → 40(30, 50).
- 35 → right child of 30 → BF(30) = −1, BF(40) = +1. Fine.
- 33 → left child of 35. Then BF(35) = +1, BF(30) = −2. This is an **RL case at 30**: right-rotate 35, then left-rotate 30 → 33(30, 35).
```
        40
       /  \
     33    50
    /  \
  30    35
```
Total: 3 rotations (1 single + 1 double). BF check: 33 = 0, 40 = +1, 50 = 0 ✓.

## 3.2
**Example: insert 10, 20, 30, 15 into a Red-Black tree** (B = black, R = red)
```
Insert 10:   Insert 20:     Insert 30: red-red, uncle black,      Insert 15: red-red, uncle 30 RED
 10(B)        10(B)         line → left-rotate at 10 + recolour   → recolour 10, 30 black, 20 red,
                 \               20(B)                              then the root goes back to black
                 20(R)          /     \                                  20(B)
                             10(R)   30(R)                              /     \
                                                                     10(B)   30(B)
                                                                        \
                                                                        15(R)
```
**Check all 5 properties on the final tree:**
1. Every node is red or black ✓
2. Root 20 is black ✓
3. The only red node, 15, has black (NIL) children ✓
4. Black nodes on every path to NIL: 20–10–NIL = 2, 20–10–15–NIL = 2, 20–30–NIL = 2 ✓
5. NIL leaves are black ✓

Rotations: 1. Recolouring steps: 1.

## 4.1
**Example 1: activity selection (greedy works)**

| Activity | A1 | A2 | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|---|
| Start | 1 | 3 | 0 | 5 | 8 | 5 |
| Finish | 2 | 4 | 6 | 7 | 9 | 9 |

Sort by finish time and always take the next activity that starts after the last chosen one finishes:
A1 (1–2) ✓ → A2 (3–4) ✓ → A3 starts at 0 ✗ → A4 (5–7) ✓ → A5 (8–9) ✓ → A6 starts at 5 ✗.
**Answer: 4 activities {A1, A2, A4, A5}.**

**Example 2: fractional knapsack (greedy works).** Capacity 50. Items (value, weight): I1 (60, 10), I2 (100, 20), I3 (120, 30).
Value per kg: I1 = 6, I2 = 5, I3 = 4. Take I1 fully (10 kg), I2 fully (20 kg), then 20/30 of I3. Value = 60 + 100 + 80 = **240**.

**Example 3: coin change.** Coins {1, 5, 10, 25}, amount 63 → greedy gives 25 + 25 + 10 + 1 + 1 + 1 = **6 coins**, which is optimal. With {1, 3, 4} and amount 6, greedy fails (see mock Set C, Q2).

## 4.2
**Example: an MST with both algorithms**
```
   A ────1──── B
   │ ╲       ╱ │
   4   3   5   2
   │     ╳     │
   D ────6──── C
   (AC = 3 and BD = 5 are the diagonals)
```
Edges: AB = 1, BC = 2, AC = 3, AD = 4, BD = 5, CD = 6 (4 vertices → the MST has **3 edges**).

**Kruskal's** (sorted: AB 1, BC 2, AC 3, AD 4, BD 5, CD 6)

| Edge | Decision |
|---|---|
| AB 1 | accept |
| BC 2 | accept |
| AC 3 | **reject**: A and C are already joined (A–B–C) |
| AD 4 | accept → 3 edges, stop |

MST = {AB, BC, AD}, **weight 7**.

**Prim's from A**

| Tree | Cheapest crossing edge |
|---|---|
| {A} | AB 1 |
| {A, B} | BC 2 (others: AC 3, AD 4, BD 5) |
| {A, B, C} | AD 4 (others: BD 5, CD 6) |

The same MST, **weight 7** ✓.

## 5.1
**Example: Dijkstra from S on a 5-vertex directed graph**
Edges: S→T 10, S→Y 5, T→X 1, T→Y 2, Y→T 3, Y→X 9, Y→Z 2, X→Z 4, Z→X 6, Z→S 7.

| Step | Finalize | S | T | X | Y | Z |
|---|---|---|---|---|---|---|
| start | – | 0 | ∞ | ∞ | ∞ | ∞ |
| 1 | S (0) | 0 | 10 | ∞ | **5** | ∞ |
| 2 | Y (5) | 0 | 8 | 14 | 5 | **7** |
| 3 | Z (7) | 0 | **8** | 13 | 5 | 7 |
| 4 | T (8) | 0 | 8 | **9** | 5 | 7 |
| 5 | X (9) | 0 | 8 | 9 | 5 | 7 |

**Final: S 0, Y 5, Z 7, T 8, X 9.**
Example of relaxation: at step 2, T improves from 10 to 5 + 3 = 8 (via Y). At step 4, X improves from 13 to 8 + 1 = 9 (via T).
Shortest path to X: S → Y → T → X (5 + 3 + 1 = 9).

## 5.2
**Example: Huffman code for the word "ABRACADABRA"**
Counts: A 5, B 2, R 2, C 1, D 1 (11 letters).

| Step | Merge two smallest | New node |
|---|---|---|
| 1 | C 1 + D 1 | 2 |
| 2 | B 2 + R 2 | 4 |
| 3 | (CD) 2 + (BR) 4 | 6 |
| 4 | A 5 + 6 | 11 (root) |

```
            11
          0/  \1
         A:5    6
              0/ \1
              2    4
            0/ \1 0/ \1
           C   D  B   R
```
| Letter | A | C | D | B | R |
|---|---|---|---|---|---|
| Code | 0 | 100 | 101 | 110 | 111 |

**Cost:** 5 × 1 + (1 + 1 + 2 + 2) × 3 = 5 + 18 = **23 bits**. Fixed 3-bit coding: 11 × 3 = **33 bits**.
**Encode "ABRA":** 0 · 110 · 111 · 0 = **01101110**. **Decode** it back: 0 → A, 110 → B, 111 → R, 0 → A ✓. There is no ambiguity because no code is a prefix of another.

## 6.1
**Example 1: max heap. Insert 10, 20, 15, 30, 40, then delete the max**

| Insert | Heapify-up swaps | Array |
|---|---|---|
| 10 | none | [10] |
| 20 | 20 ↔ 10 | [20, 10] |
| 15 | none | [20, 10, 15] |
| 30 | 30 ↔ 10, 30 ↔ 20 | [30, 20, 15, 10] |
| 40 | 40 ↔ 20, 40 ↔ 30 | [40, 30, 15, 10, 20] |

```
       40                 delete 40 → move 20 to root     30
      /  \                → 20 < 30, swap                /  \
    30    15                                           20    15
   /  \                                               /
  10   20                                           10
```
After deleting the max: **[30, 20, 15, 10]**.

**Example 2: min heap. Insert 50, 30, 40, 10, 20, then delete the min**

| Insert | Heapify-up swaps | Array |
|---|---|---|
| 50 | none | [50] |
| 30 | 30 ↔ 50 | [30, 50] |
| 40 | none | [30, 50, 40] |
| 10 | 10 ↔ 50, 10 ↔ 30 | [10, 30, 40, 50] |
| 20 | 20 ↔ 30 | [10, 20, 40, 50, 30] |

Delete the min (10): move 30 to the root → [30, 20, 40, 50] → swap with the smaller child 20 → **[20, 30, 40, 50]**.

**Example 3: build a max heap from [4, 10, 3, 5, 1] (bottom-up)**
- i = 1 (10): children 5, 1, no change.
- i = 0 (4): swap with 10 → [10, 4, 3, 5, 1], then 4 vs 5, 1 → swap with 5 → **[10, 5, 3, 4, 1]**.

**Heap sort of [10, 5, 3, 4, 1]:** [5, 4, 3, 1 | 10] → [4, 1, 3 | 5, 10] → [3, 1 | 4, 5, 10] → [1 | 3, 4, 5, 10] → **[1, 3, 4, 5, 10]**.

## 6.2
**Example: LCS of X = "ABCB" and Y = "BDCAB"**

| | | **B** | **D** | **C** | **A** | **B** |
|---|---|---|---|---|---|---|
| | 0 | 0 | 0 | 0 | 0 | 0 |
| **A** | 0 | ↑0 | ↑0 | ↑0 | ↖1 | ←1 |
| **B** | 0 | **↖1** | ←1 | ←1 | ↑1 | ↖2 |
| **C** | 0 | ↑1 | ↑1 | **↖2** | ←2 | ↑2 |
| **B** | 0 | ↖1 | ↑1 | ↑2 | ↑2 | **↖3** |

How the cells were filled:
- Cell (B, B) in row 2: B = B → diagonal 0 + 1 = **1 ↖**.
- Cell (C, C): C = C → diagonal 1 + 1 = **2 ↖**.
- Cell (A, B) in row 1: A ≠ B → max(up 0, left 1) = **1 ←**.

**Length = 3.** Traceback from the bottom-right: B ↖ → move up to row C, then left to column C: C ↖ → move up and left to row B, column B: B ↖.
Reversed: **LCS = "BCB"** ✓.

**Bigger exam-style example:** X = ABCBDAB, Y = BDCABA → LCS length **4**, e.g. **"BCBA"** (BDAB and BCAB are also valid answers). If several answers exist, any one of them gets full marks.
