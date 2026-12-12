# Mock Test Answers
One section per question: "## A1" = Set A, Q1. Code blocks (```) are drawn as diagrams.

## A1
**a)** A **graph** G = (V, E) is a set of vertices V and a set of edges E, where each edge connects a pair of vertices.
- **Directed graph:** every edge has a direction. u→v does not mean v→u. *Example:* Twitter "follows": A follows B, but B may not follow A. Edges: A→B, B→C.
- **Undirected graph:** every edge is two-way. *Example:* Facebook friendship: A—B means both are friends. Edges: A—B, B—C.

**b) Graph vs tree**

| Tree | Graph |
|---|---|
| Connected and **acyclic** (no cycles) | May contain cycles |
| Exactly **n − 1 edges** | Any number of edges, from 0 up to n(n−1)/2 |
| **Exactly one path** between any two nodes | Can have many paths, or none (disconnected) |
| Has a **root** and a parent–child hierarchy | No root, no hierarchy |

*Example:* Tree: A–B, A–C, B–D (4 vertices, 3 edges, no cycle). Graph: A–B, B–C, C–A, C–D (it has the cycle A–B–C–A, so it is **not** a tree).
**Every tree is a graph, but not every graph is a tree.**

## A2
Edges: E→A, A→B, A→C, A→D, B→C, C→D.
```
 E ──7──► A ──19──► B
          │ \        │
        16│  12     20
          ▼    ▼     ▼
          D ◄─32──── C
```
**a) Simple path from E to D** (no vertex repeated): **E → A → D** (weight 7 + 16 = 23). Other valid answers: E → A → C → D, or E → A → B → C → D.

**b) Connected:** ignoring direction, every vertex is joined to A (E–A, A–B, A–C, A–D). So there is a path between every pair of vertices through A, and the graph is connected.
*(Extra marks: as a directed graph it is only **weakly** connected, not strongly connected. For example, nothing can reach E, and D has no outgoing edges.)*

**c) Not complete:** a complete graph on 5 vertices needs an edge between **every pair**, which is 5 × 4 / 2 = **10 edges** (20 if directed). This graph has only **6**. Pairs with no edge include B–D, B–E, C–E and D–E.

## A3
Insert 5, 50, 21, 33, 10, 8, 3, 0 (smaller → go left, larger → go right):

| Insert | Comparisons | Placed as |
|---|---|---|
| 5 | empty tree | root |
| 50 | 50 > 5 | right of 5 |
| 21 | > 5, < 50 | left of 50 |
| 33 | > 5, < 50, > 21 | right of 21 |
| 10 | > 5, < 50, < 21 | left of 21 |
| 8 | > 5, < 50, < 21, < 10 | left of 10 |
| 3 | < 5 | left of 5 |
| 0 | < 5, < 3 | left of 3 |

```
          5
        /   \
       3     50
      /     /
     0     21
          /  \
        10    33
        /
       8
```
**In-order check (Left–Root–Right):** 0, 3, 5, 8, 10, 21, 33, 50. This is **sorted**, so the BST is correct ✓. (Height = 4.)

## A4
Example tree:
```
        A          ← level 0 (root)
       / \
      B   C        ← level 1
     / \    \
    D   E    F     ← level 2 (leaves)
```
- **Path:** a sequence of nodes joined by edges, e.g. A → B → E.
- **Root:** the topmost node with no parent: **A**.
- **Parent:** a node with an edge going down to another node. B is the parent of D and E.
- **Leaf:** a node with no children: **D, E, F**.
- **Subtree:** a node plus all its descendants. B with D and E is the left subtree of A.
- **Level:** distance from the root. A is at level 0, B and C at level 1, D, E and F at level 2.
- **Key:** the value stored in a node and used for searching or ordering, e.g. node B stores key 25.

## A5
**a)**
- **BFS (Breadth-First Search):** visits all neighbours of a vertex first, then the next level, level by level. It uses a **queue (FIFO)**.
- **DFS (Depth-First Search):** goes as deep as possible along one branch, then backtracks. It uses a **stack (LIFO)** or recursion.

**b) BFS from A** on the Q2 graph (directed edges, neighbours in alphabetical order):

| Step | Dequeue | Enqueue (new neighbours) | Queue after |
|---|---|---|---|
| 1 | A | B, C, D | B, C, D |
| 2 | B | (C already seen) | C, D |
| 3 | C | (D already seen) | D |
| 4 | D | none | empty |

**Visit order: A, B, C, D.** E is **not reached**, because the only edge at E is E→A, and that points *into* A.
*(If the graph is treated as undirected, the order is A, B, C, D, E.)*

## A6
Insert 10, 20, 30, 40, 50. Each new key is larger than everything before it, so it always goes to the **right**:
```
10
  \
   20
     \
      30
        \
         40
           \
            50
```
**Height = 4** (5 levels: one node per level).
**Problem:** a plain BST does no balancing. Sorted input gives a **skewed / degenerate tree** that behaves like a linked list. Search, insert and delete become **O(n)** instead of O(log n). Self-balancing trees (**AVL, Red-Black**) solve this.

## A7
**Handshaking lemma:** sum of degrees = 2 × (number of edges).
4 + 3 + 3 + 2 + 2 + x = 14 + x = 2E.
14 + x must be even, so **x is even**. The intended answer is **x = 2**, which gives 16 = 2E, so **E = 8 edges**.
*(Strictly, x = 0 or x = 4 are also even. x = 2 is the expected answer.)*
**Complete graph K₆:** n(n−1)/2 = 6 × 5 / 2 = **15 edges**.

## A8
| | Adjacency matrix | Adjacency list |
|---|---|---|
| Structure | V × V table of 0/1 (or weights) | For each vertex, a list of its neighbours |
| Space | **O(V²)** | **O(V + E)** |
| Is there an edge u–v? | **O(1)** | O(degree of u) |
| List all neighbours | O(V) | O(degree) |
| Best for | Dense graphs | Sparse graphs |

**V = 1000, E = 2000:**
- Matrix: 1000 × 1000 = **1,000,000 cells**, and almost all of them are 0.
- List: 1000 heads + 2 × 2000 = **about 5,000 entries** (undirected).

E is far smaller than V², so the graph is **sparse**. Choose the **adjacency list**.

## A9
In-order visits **Left subtree → Root → Right subtree**. In a BST, every key in the left subtree is **smaller** than the root, and every key in the right subtree is **larger**. So in-order always prints all smaller keys, then the root, then all larger keys. The same rule applies recursively inside every subtree, so the whole output is in ascending order.

*Example:* insert 50, 30, 70, 20, 40:
```
       50
      /  \
    30    70
   /  \
  20   40
```
In-order: visit the left of 50 → (left of 30 → **20**), **30**, **40** → **50** → **70** = **20, 30, 40, 50, 70** ✓ sorted.

## A10
A **spanning tree** of a connected graph G is a subgraph that **includes every vertex** of G, is **connected**, and has **no cycles**.
It always has **n − 1 edges**. With 8 vertices → **7 edges**.

## B1
Convention: height of a leaf = 0, height of an empty subtree = −1. **BF = h(left) − h(right).**
```
          30
         /  \
       15    40
      /  \
    10    20
    /
  18
```
**a) Balance factors**

| Node | h(left) | h(right) | BF |
|---|---|---|---|
| 18 | −1 | −1 | **0** |
| 10 | 0 | −1 | **+1** |
| 20 | −1 | −1 | **0** |
| 15 | 1 | 0 | **+1** |
| 40 | −1 | −1 | **0** |
| 30 | 2 | 0 | **+2** ✗ |

**b)** Checking bottom-up from 18: 18 ✓, 10 ✓, 15 ✓, **30 has BF +2**. Node **30** is the first unbalanced node.

**c)** BF(30) = +2 and its left child 15 has BF = +1 (the same sign). This is the **Left-Left (LL) case**, fixed with a **single right rotation at 30**. 15 moves up, 30 becomes its right child, and 15's old right child 20 becomes 30's left child:
```
          15
         /  \
       10    30
      /     /  \
    18    20    40
```
New BFs: 15 = 0, 10 = +1, 30 = 0, all others 0. The tree is balanced ✓.
*(Side note: 18 as the left child of 10 breaks BST order. The question is only about balance factors, so it is probably meant to be 8. The answer is the same.)*

## B2
**AVL tree:**
```
Insert 10, 20:      Insert 30 → RR at 10      Insert 40:       Insert 50 → RR at 30
10                  → LEFT rotate (1)           20               → LEFT rotate (2)
  \                     20                     /  \                  20
   20                  /  \                  10    30               /  \
                     10    30                        \            10    40
                                                      40                /  \
                                                                      30    50
```
**AVL: 2 rotations** (after inserting 30 and 50; inserting 40 only gives BF −1).

**Red-Black tree** (B = black, R = red; a new node is red):
- 10 → root, coloured **B**.
- 20 → R, right of 10. Fine.
- 30 → R under red 20, and the uncle (NIL) is black. Line case → **left rotate at 10 (1)**, then recolour: 20 B, 10 R, 30 R.
- 40 → R under red 30, and the uncle 10 is **red** → **recolour only**: 10 B, 30 B, 20 R → root forced back to B.
- 50 → R under red 40, and the uncle (NIL) is black. Line case → **left rotate at 30 (2)**, then recolour: 40 B, 30 R, 50 R.
```
          20(B)
         /     \
     10(B)     40(B)
              /     \
          30(R)     50(R)
```
**RB: 2 rotations + 1 recolouring step.**

**a) Comparison:** for these 5 keys the rotation counts are **equal (2 vs 2)**. *(The given answer key says AVL = 3, which is wrong. Inserting 40 causes no rotation.)* The difference appears on longer input: for 1…7, AVL needs 4 rotations and RB needs 3.

**b) Why RB needs fewer structural changes in general:** AVL enforces a **strict** rule (|BF| ≤ 1 at every node), so even a small height difference forces a rotation. RB uses a **looser** rule (the same number of black nodes on every path, no two reds in a row). Many violations can be fixed by **recolouring alone** (as at 40), which changes no links. So RB trades slightly taller trees (slower search) for cheaper inserts and deletes.

## B3
**a)** Insert 1, 2, 3, 4, 5. Each key is larger than all before it, so it becomes the **right child** of the previous one:
```
1
 \
  2
   \
    3
     \
      4
       \
        5
```
**b) Pre-order DFS (Root → Left → Right):** **1, 2, 3, 4, 5**. This is **exactly the same as the input sequence**.
**Why:** every node has only a right child, and that child is the next key inserted. Pre-order prints a node, finds its left side empty, then moves to its right child. So it walks down the chain in the same order the keys were inserted. This shows the tree is **degenerate (a linked list)**, and search becomes O(n).

## B4
1. **Node colour:** every node is either **red or black**.
2. **Root property:** the root is **black**.
3. **Red node property:** a red node cannot have a red child, so **no two reds appear in a row**.
4. **Black node property:** every path from a node down to its NIL leaves has the **same number of black nodes** (the black-height).
5. **Leaf property:** every leaf (NIL / null) is **black**.

Together these guarantee height ≤ 2·log₂(n + 1).

## B5
| Case | How it happens | BF of node / child | Fix | Rotations |
|---|---|---|---|---|
| **LL** | inserted into the **left** subtree of the **left** child | +2 / +1 | **Right** rotation at the node | **1** |
| **RR** | inserted into the **right** subtree of the **right** child | −2 / −1 | **Left** rotation at the node | **1** |
| **LR** | inserted into the **right** subtree of the **left** child | +2 / −1 | **Left** rotate the child, then **right** rotate the node | **2** |
| **RL** | inserted into the **left** subtree of the **right** child | −2 / +1 | **Right** rotate the child, then **left** rotate the node | **2** |

Quick examples: LL = insert 30, 20, 10; RR = 10, 20, 30; LR = 30, 10, 20; RL = 10, 30, 20. In every case the middle value (20) becomes the new root.

## B6
**Why a new node is red:** adding a red node does **not change the black-height** of any path, so property 4 stays true. The only rule that can break is "no two reds in a row" (or a red root), and that is easy to fix. Inserting a black node would break the black-height of one path, which is much harder to repair.

**Fix-up cases** (P = parent, G = grandparent, U = uncle):
1. **Uncle is red → recolour.** P and U become black, G becomes red. Then repeat the check from G, because G may now have a red parent. No rotation.
2. **Uncle is black, triangle shape** (the node is an inner child, e.g. the right child of a left parent) → **rotate at P** to turn the triangle into a line. This always leads to case 3.
3. **Uncle is black, line shape** (left-left or right-right) → **rotate at G** in the opposite direction, then **swap the colours** of P and G.

Finally, colour the root black.

## B7
N(h) = N(h−1) + N(h−2) + 1, with N(0) = 1 (single node) and N(1) = 2.

| h | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| N(h) | 1 | 2 | 4 | 7 | 12 | 20 | 33 | 54 |

N(2) = 2 + 1 + 1 = 4, N(3) = 4 + 2 + 1 = 7, N(4) = 7 + 4 + 1 = 12.
**Bound for 54 nodes:** the sparsest AVL tree of height 7 has exactly N(7) = 54 nodes, and height 8 would need N(8) = 88. So a 54-node AVL tree has **height ≤ 7**. Its **minimum** height is ⌈log₂ 55⌉ − 1 = **5**. So 5 ≤ h ≤ 7.
*(The answer key's "≤ 5" mixes up the minimum and the maximum.)*

## B8
```
Insert 15:   Insert 10:   Insert 20:     Insert 8:        Insert 12:
  15           15            15             15                15
              /             /  \           /  \             /    \
            10            10    20       10    20         10      20
                                        /                /  \
                                       8                8    12
```
Balance factors after each step:
- After 10: BF(15) = +1.
- After 20: BF(15) = 0.
- After 8: BF(10) = +1, BF(15) = +1.
- After 12: BF(10) = 0, BF(15) = +1.

**Every |BF| ≤ 1 at every step, so no rotation is needed.** This sequence never unbalances the tree. (If 5 were inserted next, 15 would get BF +2: an LL case and a right rotation.)

## B9
| | AVL | Red-Black |
|---|---|---|
| Balance rule | Strict: \|BF\| ≤ 1 | Loose: equal black-height, no red-red |
| Height | ≤ 1.44·log₂ n (shorter) | ≤ 2·log₂(n + 1) (taller) |
| Search | **Faster** | Slightly slower |
| Insert / delete | More rotations | **Fewer rotations** (recolouring is often enough) |

- **Choose AVL** when **lookups dominate** and data rarely changes, e.g. a dictionary, an in-memory index, read-heavy databases.
- **Choose Red-Black** when there are **many inserts and deletes**, e.g. the Linux CPU scheduler, C++ `std::map`, Java `TreeMap`.

## B10
Strict binary tree (every node has 0 or 2 children) with **5 internal nodes** (A, B, C, D, E):
```
            A
          /   \
         B     C
        / \   / \
       D   E F   G
      / \ / \
     H  I J  K
```
- Internal nodes I = {A, B, C, D, E} = **5**
- Leaves L = {F, G, H, I, J, K} = **6**
- **L = I + 1 → 6 = 5 + 1 ✓** (total nodes = 2I + 1 = 11)

**Why it works:** each internal node has 2 children, so there are 2I child links. Every node except the root is a child, so 2I = (I + L) − 1, which gives L = I + 1.

## C1
A **greedy algorithm** builds a solution step by step. At each step it makes the choice that looks **best right now** (the locally optimal choice) and never goes back to change it.
- **Greedy choice property:** a globally optimal solution can be reached by making locally optimal choices. Some optimal solution starts with the greedy choice.
- **Optimal substructure:** an optimal solution to the whole problem contains optimal solutions to its sub-problems.

*Example:* **activity selection**. Always pick the activity that finishes earliest and does not overlap. Other greedy examples: Huffman coding, Prim's, Kruskal's, Dijkstra's, fractional knapsack.

## C2
**Greedy** (always take the largest coin that fits) for amount 6 with coins {1, 3, 4}:
6 → take **4** (2 left) → take **1** (1 left) → take **1** → **3 coins (4 + 1 + 1)**.
**Optimal: 3 + 3 = 2 coins.** So greedy **fails**. Taking the 4 first looked best but blocked the better answer.

**Dynamic programming:** dp[a] = the fewest coins for amount a = min(dp[a − c] + 1) over coins c.

| a | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| dp[a] | 0 | 1 | 2 | 1 | 1 | 2 | **2** |

dp[6] = min(dp[5] + 1, dp[3] + 1, dp[2] + 1) = min(3, **2**, 3) = **2 coins (3 + 3)**.

## C3
- **Spanning tree:** a subgraph that contains **all vertices**, is connected, has no cycles, and has n − 1 edges.
- **Minimum spanning tree (MST):** the spanning tree whose **total edge weight is the smallest**.
- **Cut property:** split the vertices into two groups (a cut). The **lightest edge crossing the cut** belongs to some MST.

**How it justifies both algorithms:**
- **Prim's:** the cut is "tree vertices vs the rest". Prim always adds the lightest edge crossing that cut, so every edge it adds is safe.
- **Kruskal's:** when it accepts the lightest edge that joins two different components, take the cut "one of those components vs everything else". No lighter edge crosses that cut, because all lighter edges were already considered. So that edge is the lightest crossing edge, and it is safe.

## C4
Edges sorted by weight: BC 1, DE 1, AC 2, AB 4, CE 4, BD 5, CD 8.

**a) Kruskal's**

| Edge | Weight | Cycle? | Action | Components |
|---|---|---|---|---|
| BC | 1 | no | **accept** | {B,C} {A} {D} {E} |
| DE | 1 | no | **accept** | {B,C} {D,E} {A} |
| AC | 2 | no | **accept** | {A,B,C} {D,E} |
| AB | 4 | A and B are already joined | **reject** | |
| CE | 4 | no | **accept** | {A,B,C,D,E} ✓ (4 edges, stop) |

**MST = {BC, DE, AC, CE}, total weight = 1 + 1 + 2 + 4 = 8.**

**b) Prim's from A**

| Tree so far | Crossing edges | Pick |
|---|---|---|
| {A} | AB 4, AC 2 | **AC 2** |
| {A, C} | AB 4, BC 1, CD 8, CE 4 | **BC 1** |
| {A, B, C} | BD 5, CD 8, CE 4 | **CE 4** |
| {A, B, C, E} | BD 5, CD 8, DE 1 | **DE 1** |

Total = 2 + 1 + 4 + 1 = **8**. This is the same weight, and here also the same tree ✓.

## C5
| | Prim's (binary heap) | Prim's (adjacency matrix) | Kruskal's |
|---|---|---|---|
| Time | O(E log V) | O(V²) | O(E log E) (sorting) + near-O(E) union-find |
| Sparse graph | good | bad | **best / good** |
| Dense graph (E ≈ V²) | O(V² log V) | **best: O(V²)** | O(V² log V) |

**V = 10,000, E = 12,000** is very **sparse** (E is about the same as V).
- **Kruskal:** sort 12,000 edges ≈ 12,000 × 14 ≈ 170,000 steps.
- Matrix Prim: 10,000² = 100,000,000 steps.

**Choose Kruskal's** (Prim's with a heap is also acceptable, at a similar cost). Kruskal also works directly from an edge list.

## C6
**Problem:** Dijkstra's algorithm finds the **shortest path from one source vertex to every other vertex** (single-source shortest paths) in a weighted graph.
**Restriction:** all edge weights must be **non-negative (≥ 0)**.
**Edge relaxation of (u, v):** if dist[u] + w(u, v) < dist[v], then set dist[v] = dist[u] + w(u, v). In words: if going through u gives a shorter way to reach v, use it.
*Example:* dist[B] = 4, dist[A] = 1, w(A, B) = 2. Since 1 + 2 = 3 < 4, update dist[B] = 3.

## C7
Edges: AB 1, AC 4, BC 2, BD 5, CD 1. Source A.

| Step | Finalize | A | B | C | D |
|---|---|---|---|---|---|
| start | – | 0 | ∞ | ∞ | ∞ |
| 1 | **A (0)** | 0 | 1 | 4 | ∞ |
| 2 | **B (1)** | 0 | 1 | min(4, 1+2) = **3** | 1+5 = 6 |
| 3 | **C (3)** | 0 | 1 | 3 | min(6, 3+1) = **4** |
| 4 | **D (4)** | 0 | 1 | 3 | 4 |

**Final: A = 0, B = 1, C = 3, D = 4.**
Shortest paths: B: A→B. C: A→B→C. D: A→B→C→D.

## C8
**Counterexample** (directed): A→B = 2, A→C = 3, C→B = −2.
```
   A ──2──► B
    \       ▲
     3     −2
      ▼   /
        C
```
- Finalize A (0). Relax: B = 2, C = 3.
- Finalize **B (2)**, the smallest. B is now treated as done.
- Finalize C (3). Relax C→B: 3 + (−2) = **1 < 2**, but B is already finalized and never updated.

Dijkstra reports **dist(B) = 2**, but the true shortest path is **A→C→B = 1** ✗.
**Why it fails:** Dijkstra assumes that once a vertex has the smallest tentative distance, no later path can beat it, because adding more edges can only make a path longer. A negative edge breaks that assumption, and finalized vertices are never revisited. (Use **Bellman-Ford** for negative weights.)

## C9
Frequencies: a 5, b 9, c 12, d 13, e 16, f 45. Always merge the **two smallest**.

| Step | Merge | New node | Queue after |
|---|---|---|---|
| 1 | a 5 + b 9 | 14 | c12, d13, 14, e16, f45 |
| 2 | c 12 + d 13 | 25 | 14, e16, 25, f45 |
| 3 | 14 + e 16 | 30 | 25, 30, f45 |
| 4 | 25 + 30 | 55 | f45, 55 |
| 5 | f 45 + 55 | **100 (root)** | |

```
            100
          0/   \1
        f:45    55
              0/  \1
             25     30
           0/ \1  0/  \1
          c:12 d:13 14  e:16
                  0/ \1
                 a:5  b:9
```
**b) Codes and cost**

| Char | Freq | Code | Bits |
|---|---|---|---|
| f | 45 | 0 | 45 × 1 = 45 |
| c | 12 | 100 | 12 × 3 = 36 |
| d | 13 | 101 | 13 × 3 = 39 |
| e | 16 | 111 | 16 × 3 = 48 |
| a | 5 | 1100 | 5 × 4 = 20 |
| b | 9 | 1101 | 9 × 4 = 36 |
| | **100** | | **224 bits** |

Fixed-length coding: 6 characters need 3 bits each → 100 × 3 = **300 bits**. Huffman saves 76 bits, which is **about 25%**.

## C10
A **prefix code** is a code in which **no codeword is the beginning (prefix) of another codeword**. For example, if f = 0, then no other code starts with 0.
**Why decoding is unambiguous:** every character sits at a **leaf** of the code tree. Reading bits from left to right, you follow the edges from the root until you hit a leaf. That leaf is the only possible character, because no codeword continues past another. Then you start again at the root. Separators are never needed.

**Decode 0110** with the C9 tree:
- **0** → leaf **f**. Back to the root.
- **1 → 1 → 0** → arrives at internal node 14, which is **not a leaf**. The bitstring ends before a character is complete.

So 0110 = **"f" + an incomplete code**. It is not a complete valid message for this tree. *(Mention this in the exam.)* If one more bit were added: **01100 = f a**, and **01101 = f b**.

## D1
A **heap** is a **complete binary tree** that satisfies the **heap property**.
- **Max heap:** every parent is ≥ its children, so the root is the **largest** key.
- **Min heap:** every parent is ≤ its children, so the root is the **smallest** key.
```
   Max heap            Min heap
      50                   5
     /  \                /   \
   30    40            10     8
  /  \                /  \
 10   20            20    15
```
**Heap vs BST:**

| Heap | BST |
|---|---|
| Order only parent ↔ child | Left < root < right at every node |
| Always complete, height ⌊log₂ n⌋ | Can be skewed, height up to n − 1 |
| Min/max in O(1) | Searching for a key is O(h) |
| Search for any key is O(n) | In-order gives sorted output |
| Used for priority queues and heap sort | Used for searching and sorted data |

## D2
**Insertion** (add at the end, then **swap up while the child > parent**):

| Insert | Swaps (heapify-up) | Array after |
|---|---|---|
| 35 | none | [35] |
| 33 | none (33 < 35) | [35, 33] |
| 42 | 42 ↔ 35 | [42, 33, 35] |
| 10 | none | [42, 33, 35, 10] |
| 14 | none | [42, 33, 35, 10, 14] |
| 19 | none | [42, 33, 35, 10, 14, 19] |
| 27 | none | [42, 33, 35, 10, 14, 19, 27] |
| 44 | 44 ↔ 10, 44 ↔ 33, 44 ↔ 42 | [44, 42, 35, 33, 14, 19, 27, 10] |

```
              44
            /    \
          42      35
         /  \    /  \
       33   14  19   27
       /
     10
```
**Delete the root (44):** move the last element (10) to the root → [10, 42, 35, 33, 14, 19, 27]. Then heapify-down:
- 10 vs children 42, 35 → swap with **42** → [42, 10, 35, 33, 14, 19, 27]
- 10 vs children 33, 14 → swap with **33** → [42, 33, 35, 10, 14, 19, 27] ✓
```
              42
            /    \
          33      35
         /  \    /  \
       10   14  19   27
```

## D3
Array [9, 4, 7, 1, 8, 2], n = 6. Last internal node = index ⌊6/2⌋ − 1 = **2**. Heapify-down from index 2 to 0, swapping with the **smaller** child:

| Step | Node (index) | Action | Array |
|---|---|---|---|
| start | | | [9, 4, 7, 1, 8, 2] |
| 1 | 7 (i = 2) | child 2 is smaller → swap 7 ↔ 2 | [9, 4, 2, 1, 8, 7] |
| 2 | 4 (i = 1) | children 1, 8 → swap 4 ↔ 1 | [9, 1, 2, 4, 8, 7] |
| 3 | 9 (i = 0) | children 1, 2 → swap 9 ↔ 1 | [1, 9, 2, 4, 8, 7] |
| | 9 (now i = 1) | children 4, 8 → swap 9 ↔ 4 | **[1, 4, 2, 9, 8, 7]** |

```
          1
        /   \
       4     2
      / \   /
     9   8 7
```
Check: 1 ≤ 4, 2 · 4 ≤ 9, 8 · 2 ≤ 7 ✓. This is a valid min heap.

## D4
**Step 1: build a max heap** from [12, 11, 13, 5, 6, 7] (heapify i = 2, 1, 0):
- i = 2 (13): child 7, no change. i = 1 (11): children 5, 6, no change.
- i = 0 (12): children 11, 13 → swap 12 ↔ 13 → **[13, 11, 12, 5, 6, 7]**

**Step 2: repeatedly swap the root with the last element of the heap, shrink the heap, and heapify the root** (the part after | is sorted):

| Pass | Swap | After heapify |
|---|---|---|
| 1 | 13 ↔ 7 | [12, 11, 7, 5, 6 \| 13] |
| 2 | 12 ↔ 6 | [11, 6, 7, 5 \| 12, 13] |
| 3 | 11 ↔ 5 | [7, 6, 5 \| 11, 12, 13] |
| 4 | 7 ↔ 5 | [6, 5 \| 7, 11, 12, 13] |
| 5 | 6 ↔ 5 | [5 \| 6, 7, 11, 12, 13] |

**Sorted: [5, 6, 7, 11, 12, 13].** Time O(n log n), in-place.

## D5
X = AGGTAB (rows, m = 6), Y = GXTXAYB (columns, n = 7). Rule: if the characters match → **↖ diagonal + 1**; otherwise take the **max of ↑ up and ← left** (ties go ↑).

| | | **G** | **X** | **T** | **X** | **A** | **Y** | **B** |
|---|---|---|---|---|---|---|---|---|
| | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **A** | 0 | ↑0 | ↑0 | ↑0 | ↑0 | ↖1 | ←1 | ←1 |
| **G** | 0 | **↖1** | ←1 | ←1 | ←1 | ↑1 | ↑1 | ↑1 |
| **G** | 0 | ↖1 | ↑1 | ↑1 | ↑1 | ↑1 | ↑1 | ↑1 |
| **T** | 0 | ↑1 | ↑1 | **↖2** | ←2 | ←2 | ←2 | ←2 |
| **A** | 0 | ↑1 | ↑1 | ↑2 | ↑2 | **↖3** | ←3 | ←3 |
| **B** | 0 | ↑1 | ↑1 | ↑2 | ↑2 | ↑3 | ↑3 | **↖4** |

**LCS length = c[6][7] = 4.**
**Traceback** from the bottom-right: B ↖ (take **B**) → up/left to A ↖ (take **A**) → T ↖ (take **T**) → G ↖ (take **G**). The bold cells are the matches.
Reading in reverse: **LCS = "GTAB"** ✓ (check: G-T-A-B appears in order in AGGTAB and in GXTXAYB).

## D6
- **Subsequence:** characters kept **in order but not necessarily adjacent** ("ACE" in "ABCDE"). **Substring:** characters must be **contiguous** ("BCD" in "ABCDE").
- **Recurrence:** c[i][j] = 0 if i = 0 or j = 0. c[i][j] = c[i−1][j−1] + 1 if xᵢ = yⱼ. c[i][j] = max(c[i−1][j], c[i][j−1]) otherwise.
- **Why DP:** LCS has **optimal substructure** (the answer is built from answers on shorter prefixes) and **overlapping subproblems** (plain recursion solves the same (i, j) again and again). DP solves each (i, j) **once** and stores it in a table.
- **Complexity:** brute force checks 2ᵐ subsequences, which is **exponential**. DP takes **O(m × n) time and space**.

## D7
A **spanning tree** of a connected graph is a subgraph that contains **all the vertices**, is **connected**, has **no cycle**, and has **n − 1 edges**.
**Number of spanning trees of K₄:** Cayley's formula nⁿ⁻² = 4² = **16**.
Two of them (each has 4 − 1 = 3 edges):
```
 Star at A:          Path A-B-C-D:
  A ── B              A ── B
  │ \                      │
  │   \                    │
  D     C             D ── C
 edges AB, AC, AD     edges AB, BC, CD
```
*(The BFS tree and the DFS tree of a connected graph are also spanning trees.)*

## D8
Frequencies: nl 1, s 3, t 4, a 10, i 12, sp 13, e 15 (total 58). Always merge the two smallest:

| Step | Merge | New node |
|---|---|---|
| 1 | nl 1 + s 3 | 4 |
| 2 | t 4 + (4) | 8 |
| 3 | (8) + a 10 | 18 |
| 4 | i 12 + sp 13 | 25 |
| 5 | e 15 + (18) | 33 |
| 6 | (25) + (33) | **58 (root)** |

| Char | i | sp | e | a | t | s | nl |
|---|---|---|---|---|---|---|---|
| Freq | 12 | 13 | 15 | 10 | 4 | 3 | 1 |
| Code | 00 | 01 | 10 | 111 | 1100 | 11011 | 11010 |
| Bits | 24 | 26 | 30 | 30 | 16 | 15 | 5 |

**Huffman total = 146 bits.** Fixed length: 7 characters need 3 bits each → 58 × 3 = **174 bits**. Huffman saves 28 bits (about 16%).
*(With different tie-breaking the codes may differ, but the total is always 146.)*

## D9
Insert 50, 30, 70, 20, 40, 60, 80:
```
            50
          /    \
        30      70
       /  \    /  \
     20   40  60   80
```
**Delete 20: leaf case.** Just remove it.
```
            50
          /    \
        30      70
          \    /  \
          40  60   80
```
**Delete 30: one-child case.** Replace 30 with its only child, 40.
```
            50
          /    \
        40      70
               /  \
              60   80
```
**Delete 50: two-children case.** Replace it with its **in-order successor** (the smallest key in the right subtree) = **60**, then remove the old 60.
```
            60
          /    \
        40      70
                  \
                   80
```
In-order check: 40, 60, 70, 80, still sorted ✓.
