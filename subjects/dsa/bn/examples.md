# Worked Examples — উদাহরণসহ সমাধান

## 1.1
**Example: এই binary tree-র প্রতিটা অংশের নাম বলো**
```
              50            level 0
            /    \
          30      70        level 1
         /  \       \
       20    40      80     level 2
             /
           35               level 3
```
| Term | এই tree-র জন্য Answer |
|---|---|
| Root | 50 |
| Parent / child | 30 হলো 20 আর 40-এর parent। 40 হলো 30-এর child |
| Leaves | 20, 35, 80 |
| Internal nodes | 50, 30, 70, 40 |
| একটা path | 50 → 30 → 40 → 35 |
| 30-এর subtree | {30, 20, 40, 35} |
| Levels | 50: 0 · 30, 70: 1 · 20, 40, 80: 2 · 35: 3 |
| Tree-র height | 3 (সবচেয়ে লম্বা root-to-leaf path-এ 3টা edge) |
| Keys | যে number গুলো store করা আছে: 50, 30, 70, … |
| Visiting / traversing | Visiting = একটা node process করা (যেমন 40 print করা)। Traversing = কোনো একটা order-এ **সব** node একবার করে visit করা |

**Quick math:** height 3-এর একটা tree-তে সর্বোচ্চ 2⁴ − 1 = **15টা node** থাকতে পারে। এটায় আছে 7টা। 7টা node-এর tree-র height হবে ⌈log₂8⌉ − 1 = **2** থেকে 7 − 1 = **6**-এর মধ্যে।

## 1.2
**Example: একটা BST বানাও, তারপর traverse, search আর delete করো**
50, 30, 70, 20, 40, 60, 80 insert করি:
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

**60 search করি:** 60 > 50 → ডানে গিয়ে 70। 60 < 70 → বামে গিয়ে 60, মাত্র **3টা comparison**-এ পাওয়া গেল (7টা না)।

**30 delete করি** (এর দুইটা child আছে): একে এর **in-order successor** দিয়ে replace করো, মানে right subtree-র সবচেয়ে ছোট key, যেটা হলো **40**। তারপর পুরনো 40 (একটা leaf) সরিয়ে দাও:
```
            50
          /    \
        40      70
       /       /  \
     20       60   80
```

## 2.1
**Example: এই undirected graph-টা পুরোপুরি describe করো**
```
   A ───── B
   │     /
   │   /
   C ───── D
```
- V = {A, B, C, D}, E = {AB, AC, BC, CD} → 4টা vertex, 4টা edge।
- **Degrees:** A = 2, B = 2, C = 3, D = 1। যোগফল = 8 = 2 × 4 edges ✓ (handshaking lemma)।
- **Simple path:** A → B → C → D। **Cycle:** A → B → C → A।
- **Connected?** হ্যাঁ। প্রতিটা vertex থেকে বাকি সবগুলোতে যাওয়া যায়।
- **Complete?** না। K₄-এর জন্য লাগে 4 × 3 / 2 = 6টা edge, কিন্তু AD আর BD নেই।
- **Tree?** না। এতে একটা cycle আছে (আর edge 4টা, n − 1 = 3টা না)। BC সরিয়ে দিলে এটা tree হয়ে যাবে।

**Adjacency matrix আর adjacency list**

| | A | B | C | D |
|---|---|---|---|---|
| **A** | 0 | 1 | 1 | 0 |
| **B** | 1 | 0 | 1 | 0 |
| **C** | 1 | 1 | 0 | 1 |
| **D** | 0 | 0 | 1 | 0 |

List: A → B, C · B → A, C · C → A, B, D · D → C

## 2.2
**Example: একই graph-এ A থেকে BFS আর DFS** (neighbour-গুলো alphabetical order-এ)
```
        A
       / \
      B   C
     / \   \
    D   E ─ F
```
Edges: AB, AC, BD, BE, CF, EF।

**BFS (queue):**

| Dequeue | Queue-তে add | Queue |
|---|---|---|
| A | B, C | B C |
| B | D, E | C D E |
| C | F | D E F |
| D | নেই | E F |
| E | (F আগেই দেখা হয়েছে) | F |
| F | নেই | খালি |

**BFS order: A, B, C, D, E, F।** Levels: A = 0, B আর C = 1, D, E আর F = 2। এগুলোই আবার edge-এর হিসাবে shortest distance।

**DFS (stack / recursion):** A → B → D (dead end, B-তে ফেরত) → E → F → C (A পর্যন্ত back up, শেষ)।
**DFS order: A, B, D, E, F, C।**

খেয়াল করো, DFS F-এ পৌঁছায় E দিয়ে, আর BFS পৌঁছায় C দিয়ে। Graph একই, কিন্তু visit order আলাদা।

## 3.1
**Example 1: 3টা node দিয়ে চারটা rotation case**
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
**Example 2: 50, 40, 30, 35, 33 insert করো**
- 50, 40, 30 → 50-এ LL → **right rotation** → 40(30, 50)।
- 35 → 30-এর right child → BF(30) = −1, BF(40) = +1। ঠিক আছে।
- 33 → 35-এর left child। তখন BF(35) = +1, BF(30) = −2। এটা **30-এ RL case**: আগে 35-এ right-rotate, তারপর 30-এ left-rotate → 33(30, 35)।
```
        40
       /  \
     33    50
    /  \
  30    35
```
মোট: 3টা rotation (1টা single + 1টা double)। BF check: 33 = 0, 40 = +1, 50 = 0 ✓।

## 3.2
**Example: একটা Red-Black tree-তে 10, 20, 30, 15 insert করো** (B = black, R = red)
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
**Final tree-তে 5টা property-ই check করো:**
1. প্রতিটা node হয় red, নয় black ✓
2. Root 20 black ✓
3. একমাত্র red node 15-এর children black (NIL) ✓
4. NIL পর্যন্ত প্রতিটা path-এ black node: 20–10–NIL = 2, 20–10–15–NIL = 2, 20–30–NIL = 2 ✓
5. NIL leaves black ✓

Rotations: 1। Recolouring steps: 1।

## 4.1
**Example 1: activity selection (greedy কাজ করে)**

| Activity | A1 | A2 | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|---|
| Start | 1 | 3 | 0 | 5 | 8 | 5 |
| Finish | 2 | 4 | 6 | 7 | 9 | 9 |

Finish time অনুযায়ী sort করো, তারপর সবসময় এমন পরের activity নাও যেটা শেষ বাছাই করা activity শেষ হওয়ার পরে শুরু হয়:
A1 (1–2) ✓ → A2 (3–4) ✓ → A3 শুরু 0-তে ✗ → A4 (5–7) ✓ → A5 (8–9) ✓ → A6 শুরু 5-এ ✗।
**Answer: 4টা activity {A1, A2, A4, A5}।**

**Example 2: fractional knapsack (greedy কাজ করে)।** Capacity 50। Items (value, weight): I1 (60, 10), I2 (100, 20), I3 (120, 30)।
প্রতি kg-তে value: I1 = 6, I2 = 5, I3 = 4। I1 পুরোটা নাও (10 kg), I2 পুরোটা (20 kg), তারপর I3-এর 20/30 অংশ। Value = 60 + 100 + 80 = **240**।

**Example 3: coin change।** Coins {1, 5, 10, 25}, amount 63 → greedy দেয় 25 + 25 + 10 + 1 + 1 + 1 = **6 coins**, যেটা optimal। কিন্তু {1, 3, 4} আর amount 6 হলে greedy fail করে (mock Set C, Q2 দেখো)।

## 4.2
**Example: দুইটা algorithm দিয়েই একটা MST**
```
   A ────1──── B
   │ ╲       ╱ │
   4   3   5   2
   │     ╳     │
   D ────6──── C
   (AC = 3 and BD = 5 are the diagonals)
```
Edges: AB = 1, BC = 2, AC = 3, AD = 4, BD = 5, CD = 6 (4টা vertex → MST-তে **3টা edge** থাকবে)।

**Kruskal's** (sorted: AB 1, BC 2, AC 3, AD 4, BD 5, CD 6)

| Edge | Decision |
|---|---|
| AB 1 | accept |
| BC 2 | accept |
| AC 3 | **reject**: A আর C আগেই যুক্ত (A–B–C) |
| AD 4 | accept → 3টা edge হয়ে গেছে, stop |

MST = {AB, BC, AD}, **weight 7**।

**A থেকে Prim's**

| Tree | সবচেয়ে সস্তা crossing edge |
|---|---|
| {A} | AB 1 |
| {A, B} | BC 2 (বাকিগুলো: AC 3, AD 4, BD 5) |
| {A, B, C} | AD 4 (বাকিগুলো: BD 5, CD 6) |

একই MST, **weight 7** ✓।

## 5.1
**Example: 5-vertex-এর একটা directed graph-এ S থেকে Dijkstra**
Edges: S→T 10, S→Y 5, T→X 1, T→Y 2, Y→T 3, Y→X 9, Y→Z 2, X→Z 4, Z→X 6, Z→S 7।

| Step | Finalize | S | T | X | Y | Z |
|---|---|---|---|---|---|---|
| start | – | 0 | ∞ | ∞ | ∞ | ∞ |
| 1 | S (0) | 0 | 10 | ∞ | **5** | ∞ |
| 2 | Y (5) | 0 | 8 | 14 | 5 | **7** |
| 3 | Z (7) | 0 | **8** | 13 | 5 | 7 |
| 4 | T (8) | 0 | 8 | **9** | 5 | 7 |
| 5 | X (9) | 0 | 8 | 9 | 5 | 7 |

**Final: S 0, Y 5, Z 7, T 8, X 9।**
Relaxation-এর example: step 2-তে T কমে 10 থেকে 5 + 3 = 8 হয় (Y দিয়ে)। Step 4-এ X কমে 13 থেকে 8 + 1 = 9 হয় (T দিয়ে)।
X-এ shortest path: S → Y → T → X (5 + 3 + 1 = 9)।

## 5.2
**Example: "ABRACADABRA" শব্দের জন্য Huffman code**
Counts: A 5, B 2, R 2, C 1, D 1 (মোট 11টা letter)।

| Step | সবচেয়ে ছোট দুইটা merge | New node |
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

**Cost:** 5 × 1 + (1 + 1 + 2 + 2) × 3 = 5 + 18 = **23 bits**। Fixed 3-bit coding-এ লাগত 11 × 3 = **33 bits**।
**"ABRA" encode করি:** 0 · 110 · 111 · 0 = **01101110**। আবার **decode** করি: 0 → A, 110 → B, 111 → R, 0 → A ✓। কোনো ambiguity নেই, কারণ কোনো code অন্য কোনো code-এর prefix না।

## 6.1
**Example 1: max heap। 10, 20, 15, 30, 40 insert করো, তারপর max delete করো**

| Insert | Heapify-up swaps | Array |
|---|---|---|
| 10 | নেই | [10] |
| 20 | 20 ↔ 10 | [20, 10] |
| 15 | নেই | [20, 10, 15] |
| 30 | 30 ↔ 10, 30 ↔ 20 | [30, 20, 15, 10] |
| 40 | 40 ↔ 20, 40 ↔ 30 | [40, 30, 15, 10, 20] |

```
       40                 delete 40 → move 20 to root     30
      /  \                → 20 < 30, swap                /  \
    30    15                                           20    15
   /  \                                               /
  10   20                                           10
```
Max delete করার পর: **[30, 20, 15, 10]**।

**Example 2: min heap। 50, 30, 40, 10, 20 insert করো, তারপর min delete করো**

| Insert | Heapify-up swaps | Array |
|---|---|---|
| 50 | নেই | [50] |
| 30 | 30 ↔ 50 | [30, 50] |
| 40 | নেই | [30, 50, 40] |
| 10 | 10 ↔ 50, 10 ↔ 30 | [10, 30, 40, 50] |
| 20 | 20 ↔ 30 | [10, 20, 40, 50, 30] |

Min (10) delete করি: 30-কে root-এ আনো → [30, 20, 40, 50] → ছোট child 20-এর সাথে swap → **[20, 30, 40, 50]**।

**Example 3: [4, 10, 3, 5, 1] থেকে max heap build করো (bottom-up)**
- i = 1 (10): children 5, 1, কোনো change নেই।
- i = 0 (4): 10-এর সাথে swap → [10, 4, 3, 5, 1], তারপর 4 vs 5, 1 → 5-এর সাথে swap → **[10, 5, 3, 4, 1]**।

**[10, 5, 3, 4, 1]-এর heap sort:** [5, 4, 3, 1 | 10] → [4, 1, 3 | 5, 10] → [3, 1 | 4, 5, 10] → [1 | 3, 4, 5, 10] → **[1, 3, 4, 5, 10]**।

## 6.2
**Example: X = "ABCB" আর Y = "BDCAB"-এর LCS**

| | | **B** | **D** | **C** | **A** | **B** |
|---|---|---|---|---|---|---|
| | 0 | 0 | 0 | 0 | 0 | 0 |
| **A** | 0 | ↑0 | ↑0 | ↑0 | ↖1 | ←1 |
| **B** | 0 | **↖1** | ←1 | ←1 | ↑1 | ↖2 |
| **C** | 0 | ↑1 | ↑1 | **↖2** | ←2 | ↑2 |
| **B** | 0 | ↖1 | ↑1 | ↑2 | ↑2 | **↖3** |

Cell গুলো কীভাবে fill হলো:
- Row 2-এর cell (B, B): B = B → diagonal 0 + 1 = **1 ↖**।
- Cell (C, C): C = C → diagonal 1 + 1 = **2 ↖**।
- Row 1-এর cell (A, B): A ≠ B → max(up 0, left 1) = **1 ←**।

**Length = 3।** Bottom-right থেকে traceback: B ↖ → উপরে row C-তে উঠে, তারপর বামে column C-তে: C ↖ → উপরে-বামে row B, column B-তে: B ↖।
উল্টো করে পড়লে: **LCS = "BCB"** ✓।

**বড় exam-style example:** X = ABCBDAB, Y = BDCABA → LCS length **4**, যেমন **"BCBA"** (BDAB আর BCAB-ও valid answer)। একাধিক answer থাকলে যেকোনো একটা লিখলেই full marks।
