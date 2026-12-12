# 📖 DSA Final Exam — Detailed Study Outline
**Rule for this outline:** Theory only — NO code (your exam is theory).
Each topic has 4 categories: **Basic Theory → Intermediate Theory → Advanced Theory → Math & Worked Examples**, followed by practice questions in the exact style of your Class Tests (3–4 marks, short theory + small drawings/calculations).

---

# BLOCK 1 (Day 1, Dec 8): TREES & BINARY SEARCH TREE

## 1.1 Binary Tree — Terminology (your item 11.1)

### Basic Theory
- **Tree:** A hierarchical collection of nodes connected by edges, with one root and no cycles.
- **Root:** The single topmost node with no parent. Every non-empty tree has exactly one.
- **Parent / Child:** If an edge connects node *u* down to node *v*, then *u* is the parent of *v*, and *v* is a child of *u*. Every node except the root has exactly one parent.
- **Leaf:** A node with no children (also called external/terminal node).
- **Internal node:** A node with at least one child.
- **Path:** A sequence of nodes where each consecutive pair is connected by an edge.
- **Sub tree:** Any node together with all its descendants forms a subtree; every node is the root of its own subtree.
- **Visiting:** Processing/accessing a node's data (the act of "doing something" at the node).
- **Traversing:** Passing through the tree visiting each node exactly once in some systematic order.
- **Levels:** The root is at level 0; children of level-*i* nodes are at level *i+1*.
- **Keys:** The data values stored in nodes used for searching/ordering.

📝 **Practice questions (Basic):**
1. Define tree and root. Distinguish between a parent and a child node with a small example. [3]
2. What is a leaf node? Draw a small binary tree and label one root, one internal node, and all leaves. [3]
3. Define: path, subtree, visiting, traversing. [3]

### Intermediate Theory
- A **binary tree** is a tree where every node has **at most 2 children** (left and right).
- **Strict (full) binary tree:** every node has 0 or 2 children.
- **Complete binary tree:** all levels filled except possibly the last, which is filled left to right.
- **Height of a node** = length of longest path down to a leaf; **depth of a node** = length of path up from root. Height of tree = height of root.
- In any binary tree: number of leaves L and internal nodes I with 2 children satisfy **L = I + 1** (in a strict binary tree, leaves = internal + 1).
- Representations: **linked representation** (each node stores data + left/right pointers) vs **array representation** (node at index i has children at 2i+1 and 2i+2 — only space-efficient for complete trees).

📝 **Practice questions (Intermediate):**
1. What is the difference between a strict binary tree and a complete binary tree? Give one example of each. [4]
2. In a strict binary tree there are 8 internal nodes. How many leaf nodes are there? Show your reasoning. [3]
3. Explain linked vs array representation of a binary tree. When is the array representation wasteful? [4]

### Advanced Theory
- Why the **left/right distinction matters**: (left-child, right-child) ordered pairs make two trees with the same nodes but different child placement *different* binary trees — counting trees (Catalan numbers) depends on this.
- Linked representation supports dynamic growth; array representation gives O(1) parent/child computation via index arithmetic but can waste up to half the array in skewed trees.
- The concepts visiting/traversing/levels/keys are exactly what the traversal algorithms (in/pre/post order, BFS/DFS) operate on.

📝 **Practice questions (Advanced):**
1. Two binary trees contain the same set of keys but differ in which child is left vs right. Are they the same binary tree? Justify. [3]
2. A nearly-empty array of size 2^h is used for a skewed tree of height h. Comment on space efficiency vs the linked representation. [3]

### Math & Worked Examples
- Max nodes at level i = **2^i**; max nodes in a tree of height h = **2^(h+1) − 1**; min nodes in a tree of height h = **h + 1** (a chain).
- For n nodes: minimum possible height = **⌈log2(n+1)⌉ − 1**; maximum = **n − 1**.
- Worked example: a complete binary tree of height 3 holds 2^4 − 1 = **15** nodes; a chain of 7 nodes has height 6.

📝 **Practice questions (Math):**
1. What is the maximum number of nodes in a binary tree of height 5? What is the minimum? [3]
2. A binary tree has 100 nodes. What are its minimum and maximum possible heights? [4]

---

## 1.2 Binary Search Tree (BST) — your item 11.2

### Basic Theory
- **Definition:** A binary tree where for every node, **all keys in the left subtree < node's key < all keys in the right subtree**.
- This ordering property holds **recursively** at every node — not just the root.
- **Search idea:** compare target with root; go left if smaller, right if larger — at each step the problem halves.
- **Insertion idea:** search for the key's correct position as a leaf; attach new node there.

📝 **Practice questions (Basic):**
1. Define a binary search tree. State its ordering property. [3]
2. In a BST with root 20, which subtree must 15 go to, and why? [3]

### Intermediate Theory
- **In-order traversal of a BST produces keys in ascending (sorted) order** — the single most-tested BST fact.
- Minimum = leftmost node; maximum = rightmost node.
- **Deletion cases:** (i) leaf — just remove; (ii) one child — replace node by its child; (iii) two children — replace by in-order successor (minimum of right subtree) and delete that successor.
- **Pre-order (root–left–right), in-order (left–root–right), post-order (left–right–root)** — know what each sequence means on a drawn tree.

📝 **Practice questions (Intermediate):**
1. Why does in-order traversal of a BST give sorted output? Explain with a 5-node example. [4]
2. A BST node with two children is to be deleted. Which node replaces it and why? [4]
3. Write the pre-order, in-order and post-order of a given small BST. [3]

### Advanced Theory
- **Degenerate/skewed BST:** inserting sorted input (1,2,3,4,5) one by one produces a chain — BST becomes a linked list. Search/insert become O(n). *This is the exact motivation for AVL and Red-Black trees.* (Your CT04 Q3 investigates precisely this!)
- Pre-order DFS output of a skewed BST from sorted input reproduces the **input order** — explain why (each new node is greater than all before, so it always goes right; pre-order visits root then right chain).
- Self-balancing trees (AVL, RB) exist to guarantee O(log n) by preventing skew.

📝 **Practice questions (Advanced):**
1. Insert 1, 2, 3, 4, 5 one by one into an empty BST. Draw the result. What does the pre-order DFS sequence look like, and how does it compare to the input sequence? Explain the cause. **[CT04 Q3 — study this]** [4]
2. Why is a skewed BST as bad as a linked list? What design idea fixes it? [3]

### Math & Worked Examples
- **Search complexity:** best O(1) (root hit), average O(log n) for random insertion, worst O(n) for sorted input.
- Height of balanced BST with n nodes: h ≈ **⌊log2 n⌋**.
- Worked example (CT03 Q3 style): insert **5, 50, 21, 33, 10, 8, 3, 0** step by step → root 5; left child 3 (with left child 0); right child 50; 21 is the left child of 50; 21 has left child 10 (whose left child is 8) and right child 33. In-order = 0,3,5,8,10,21,33,50 ✓ sorted.
- Number of edges = n − 1 for any tree.

📝 **Practice questions (Math):**
1. Insert the values 5, 50, 21, 33, 10, 8, 3, 0 into an empty BST showing each step. Verify your tree with an in-order traversal. **[CT03 Q3]** [4]
2. A BST has height 10. Give the best-case and worst-case number of comparisons to search a key. [3]

---
---

# BLOCK 2 (Day 2, Dec 9): GRAPHS, BFS, DFS

## 2.1 Graph — your item 8

### Basic Theory
- **Definition:** A graph G = (V, E): a set of **vertices (nodes)** and a set of **edges** connecting pairs of vertices.
- **Directed graph:** edges have direction (u→v ≠ v→u). **Undirected:** edges are two-way.
- **Weighted graph:** each edge carries a number (cost/length). **Unweighted:** all edges equal.
- **Path:** a sequence of vertices connected by edges. **Simple path:** no repeated vertices. (CT03 Q2-i asks exactly this.)
- **Connected graph:** there is a path between **every pair** of vertices. (CT03 Q2-ii.)
- **Complete graph:** every pair of distinct vertices is joined by an edge. (CT03 Q2-iii asks why a given graph is *not* complete.)
- **Degree** of a vertex = number of edges touching it. Directed graphs have in-degree and out-degree.

📝 **Practice questions (Basic):**
1. Define graph. Give an example of a directed weighted graph from real life. [3] **[CT03 Q1]**
2. What is a simple path? Give one example of a simple path in a drawn graph. **[CT03 Q2-i]** [3]
3. Define connected graph and complete graph. How do they differ? [4] **[CT03 Q2-ii, iii]**

### Intermediate Theory
- **Tree vs Graph (guaranteed exam question, CT03 Q1):** A tree is a *special* graph — connected and acyclic, with exactly n−1 edges, exactly one path between any two nodes, and one root/parent-child hierarchy. A general graph may have cycles, multiple paths, disconnected parts, and no root.
- **Subgraph, cycle, acyclic graph** definitions.
- **Adjacency matrix** (V×V table; good for dense graphs, O(1) edge lookup, O(V²) space) vs **adjacency list** (list per vertex; good for sparse graphs, O(V+E) space).
- In a directed graph: sum of out-degrees = sum of in-degrees = number of edges.

📝 **Practice questions (Intermediate):**
1. "Every tree is a graph, but every graph is not a tree." — justify with at least three differences. [4] **[CT03 Q1]**
2. Compare adjacency matrix and adjacency list representations for a graph of 1000 vertices and 2000 edges. Which do you choose and why? [4]

### Advanced Theory
- **Handshaking lemma & completeness:** sum of all degrees = 2|E|. A complete graph K_n has n(n−1)/2 edges (undirected).
- Minimum edges to keep an undirected graph connected = **n − 1** (a tree). Maximum = n(n−1)/2.
- For the CT03 graph (vertices A,B,C,D,E): it is connected (path exists between every pair, e.g., E→A→C→D) but **not complete** because, e.g., B and D are not adjacent, and E is not adjacent to B, C, or D — a complete graph on 5 vertices needs 10 edges; the given graph has fewer.

📝 **Practice questions (Advanced):**
1. For the graph in CT03 (vertices A,B,C,D,E with edges B→C, A→B, A→C, C→D, A→D, E→A): prove it is connected, and prove it is not complete. **[CT03 Q2-ii, iii]** [4]
2. A complete undirected graph has 45 edges. How many vertices does it have? [3]

### Math & Worked Examples
- K_n edges = n(n−1)/2; sum of degrees = 2E; tree edges = n−1; max degree in simple graph = n−1.
- Worked example: undirected graph with degrees 3,2,2,1 → sum = 8 → E = 4. Check consistency: yes, 4 edges.

📝 **Practice questions (Math):**
1. An undirected graph has 6 vertices and degrees 4,3,3,2,2,x. Find x and the number of edges. [3]
2. How many edges must be added to a tree of 8 vertices to make it complete? [4]

---

## 2.2 BFS & DFS — your items 9, 10

### Basic Theory
- **BFS (Breadth-First Search):** explores level by level using a **queue**. Visits all neighbors of the start vertex before moving deeper.
- **DFS (Depth-First Search):** explores as deep as possible along each branch before backtracking, using a **stack** (or recursion — the call stack acts as the stack).
- Both visit every reachable vertex exactly once; both produce a spanning tree of the explored part.

📝 **Practice questions (Basic):**
1. Define BFS and DFS. What data structure does each use? [3]
2. Run BFS from a given vertex on a small drawn graph and list the visit order. [4]

### Intermediate Theory
- **BFS gives shortest paths (fewest edges) in unweighted graphs** — because it expands in waves of equal distance.
- **DFS applications:** cycle detection, topological sorting, finding connected components, maze solving.
- **Tree traversals are DFS specializations:** pre-order = DFS on trees. (Links back to CT04 Q3 preorder DFS!)
- Visiting order depends on the order neighbors are processed — state your assumed order in answers.

📝 **Practice questions (Intermediate):**
1. Why does BFS find the shortest path in an unweighted graph but DFS does not guarantee it? [4]
2. Give two applications each of BFS and DFS. [4]
3. How is pre-order traversal of a tree related to DFS? [3]

### Advanced Theory
- **Time complexity of both = O(V + E)** — every vertex enqueued/pushed once, every edge examined once.
- Space: BFS queue can hold an entire level — O(V) worst case; DFS recursion depth = O(h), worst O(V).
- DFS edge classification (tree edges, back edges → cycle exists in undirected graph).

📝 **Practice questions (Advanced):**
1. Compare the time and space complexity of BFS and DFS for a sparse and a dense graph. [4]
2. Explain how DFS detects a cycle in an undirected graph. [3]

### Math & Worked Examples
- Complexity arithmetic: graph with V=1000, E=3000 → BFS time = O(4000) operations.
- BFS levels: vertices at level k are exactly distance k from the source.

📝 **Practice questions (Math):**
1. A graph has 500 vertices and 1000 edges. What is the big-O running time of BFS and DFS? [3]
2. In a BFS from vertex S, vertices X and Y appear at level 2 while W appears at level 4. What do you know about their distances from S? [3]
---

# BLOCK 3 (Day 3, Dec 10): AVL & RED-BLACK TREES

## 3.1 AVL Tree & Rotations — your item 2

### Basic Theory
- **AVL tree:** a self-balancing BST where for **every** node, the **balance factor |BF| ≤ 1**.
- **Balance Factor (BF) = height(left subtree) − height(right subtree)** (convention: height of empty tree = −1 or 0 — state your convention; values −1, 0, +1 are valid).
- Insertion proceeds exactly like BST; after each insertion we walk **upward (bottom-up)** recomputing BF at ancestors until the root.
- The **first node where |BF| = 2** (found moving bottom-up from the inserted node) is the unbalanced node to fix. (CT04 Q1-b asks exactly this.)

📝 **Practice questions (Basic):**
1. Define AVL tree. What is the balance factor of a node and what values are allowed? [3] **[CT04 Q1-a]**
2. In the given unbalanced tree (30 root; left 15 with children 10, 20; right 40; 10 has left child 18), compute the balance factor of every node. **[CT04 Q1-a]** [3]

### Intermediate Theory — the four rotations
- **LL case (Left-Left):** unbalanced node's BF = +2 and its left child's BF = +1 (or ≥0) → **single right rotation** at the unbalanced node.
- **RR case (Right-Right):** BF = −2 and right child's BF = −1 (or ≤0) → **single left rotation**.
- **LR case (Left-Right):** BF = +2, left child's BF = −1 → **left-rotate the left child, then right-rotate the unbalanced node** (double rotation).
- **RL case (Right-Left):** BF = −2, right child's BF = +1 → **right-rotate the right child, then left-rotate** (double rotation).
- Rotation rule of thumb: the middle of the three involved values becomes the new subtree root.

📝 **Practice questions (Intermediate):**
1. Explain left rotation and right rotation with before/after diagrams. [4]
2. Distinguish the LL case from the LR case. How many rotations does each need? [4]
3. In the given unbalanced tree, which node is the first to become unbalanced in the bottom-up check, and which rotation type fixes it? Draw the resulting balanced subtree. **[CT04 Q1-b, c]** [4]

### Advanced Theory
- **Why AVL guarantees O(log n):** minimum number of nodes N(h) in an AVL tree of height h satisfies the Fibonacci-like recurrence **N(h) = N(h−1) + N(h−2) + 1**, giving h ≤ 1.44 log2(n+2) — AVL trees are *stricter* than RB (|BF| ≤ 1 vs looser RB rules).
- Rebalancing happens **only along the insertion path**; everything off that path is untouched; one or two rotations suffice (O(log n) BF updates).
- AVL is preferred when **lookups dominate** (faster search due to tighter balance); insertion-heavy workloads tolerate the stricter balance.

📝 **Practice questions (Advanced):**
1. Derive (or state and justify) the recurrence for the minimum number of nodes in an AVL tree of height h. What bound on height does it imply? [4]
2. Why does one AVL insertion need at most two rotations? Explain using the bottom-up check. [3]

### Math & Worked Examples
- **CT04 Q1 worked solution (memorize this pattern):**
  - Tree: 30 (root), left child 15 (with children 10, 20), right child 40, and 18 as left child of 10. Empty height = −1.
  - BF(18) = 0; BF(10) = +1; BF(20) = 0; BF(15) = +1; BF(40) = 0; BF(30) = +2 → **first unbalanced node bottom-up = 30** (Q1-b answer), case = **Left-Left at 30 → single right rotation**; result: 15 becomes root of that subtree, 10 (with its left child 18) and 30 (with right child 40 and left child 20) hang below. (Q1-c answer)
- Sorted insertion [10,20,30,40,50] into AVL: RR case where imbalance occurs → single left rotation; total **2 left rotations** (after inserting 30 and after inserting 50; inserting 40 causes no rotation).
- Compare: the same sorted sequence into a plain BST gives a chain of height 4 and 0 rotations (no self-balancing) — the CT04 Q2 conceptual point.

📝 **Practice questions (Math):**
1. Insert 10, 20, 30, 40, 50 into an empty AVL tree, drawing the tree after every insertion and counting total rotations. **[CT04 Q2, AVL half]** [4]
2. Compute the height of an AVL tree with the minimum possible number of nodes for heights 1, 2, 3, 4 using N(h)=N(h−1)+N(h−2)+1. [3]

---

## 3.2 Red-Black Tree — your item 1

### Basic Theory — the five properties
1. **Node color:** Every node is either **red or black**.
2. **Root property:** The **root is black**.
3. **Red node property:** **No two red nodes are adjacent** (a red node cannot have a red parent or red child).
4. **Black node property:** **Every root-to-leaf path contains the same number of black nodes** (equal "black-height").
5. **Leaf property:** Every leaf (NIL/null) is **black**.

📝 **Practice questions (Basic):**
1. State all five properties of a Red-Black tree. [4] **[CT-linked — your item 1 verbatim]**
2. Can a Red-Black tree have a red root? Can it have two red nodes in a row? Justify from the properties. [3]

### Intermediate Theory
- **Insertion algorithm (outline, no code):** insert like BST, color the new node **red**, then repair:
  - Case 1: uncle is red → **recolor** (parent and uncle black, grandparent red, continue upward).
  - Case 2: uncle is black + triangle shape → **rotate** parent to straighten line.
  - Case 3: uncle is black + line shape → **recolor parent/grandparent + rotate** grandparent.
- A red new node can violate only the red-red rule; recoloring pushes the problem up; ends by re-blackening the root (root property).

📝 **Practice questions (Intermediate):**
1. Describe the three insertion fix-up cases of a Red-Black tree (recolor vs rotate) in words. [4]
2. Why is a newly inserted node always colored red? [3]

### Advanced Theory — AVL vs Red-Black (CT04 Q2 core)
- RB trees allow **looser balance**: height ≤ **2·log2(n+1)** (black-height h, total height at most 2h), vs AVL's 1.44·log n. Slightly slower search, but **fewer rotations during insertion** — recoloring (no structural change) is preferred.
- Empirical result for sorted input [10,20,30,40,50]: AVL needs **2 left rotations**; a standard RB insertion also needs **2 rotations + 1 recoloring**, so they are equal for these 5 keys. RB needs fewer only on longer sequences (1…7: AVL 4, RB 3) — *conceptually, RB trades a little search depth for much cheaper updates.*
- Real-world use: RB in C++ `map`/`set`, Java `TreeMap`, Linux scheduler — insertion/deletion-heavy workloads.

📝 **Practice questions (Advanced):**
1. Insert 10, 20, 30, 40, 50 into an empty Red-Black tree, showing colors after each step. Then compare total structural rotations with the AVL result from the same sequence and explain conceptually why one tree required fewer structural changes. **[CT04 Q2 full question]** [4]
2. Prove or explain why a Red-Black tree with n nodes has height at most 2·log2(n+1). [4]
3. When would you choose an AVL tree over a Red-Black tree, and vice versa? [3]

### Math & Worked Examples
- Height bound: n ≥ 2^h − 1 where h = black-height → height ≤ 2 log2(n+1). Worked: n = 15 → AVL height ≤ 1.44·log2(17) ≈ 5.8 → ≤5; RB ≤ 2·log2(16) = 8.
- Rotation count comparison (sorted input 10…50): AVL 2 rotations; RB 2 rotations + 1 recoloring.

📝 **Practice questions (Math):**
1. A Red-Black tree has black-height 3. What are the minimum and maximum possible number of nodes? What is the maximum height? [4]
2. Count the recolorings vs rotations in one full RB insertion of the sequence 10, 20, 30 and compare structurally with AVL. [4]

---
---

# BLOCK 4 (Day 4, Dec 11): GREEDY ALGORITHM, PRIM'S, KRUSKAL'S

## 4.1 Greedy Algorithm — your item 4

### Basic Theory
- **Definition:** An algorithmic paradigm that builds a solution piece by piece, always choosing the **locally optimal (greediest) option** at each step, hoping it leads to a global optimum.
- Two required ingredients for correctness: **greedy choice property** (a global optimum can be reached by local greedy picks) and **optimal substructure** (an optimal solution contains optimal subsolutions).
- Classic examples: coin change (greedy by largest coin), activity/interval selection (pick earliest-finishing compatible activity).

📝 **Practice questions (Basic):**
1. Define greedy algorithm. What are the greedy choice property and optimal substructure? [4]
2. Describe the activity-selection greedy rule and why earliest finishing time is optimal. [4]

### Intermediate Theory
- **Greedy vs Dynamic Programming:** greedy makes an irrevocable choice per step (never reconsiders); DP explores all choices and combines overlapping subproblems.
- **When greedy fails:** classic counterexample — coin change with coins {1, 3, 4} for amount 6: greedy gives 4+1+1 = 3 coins, but optimum is 3+3 = 2 coins. (Also 0/1 knapsack greedy-by-value/weight fails.)
- Recognizing greedy-solvable problems: matroid/greedy-choice proofs.

📝 **Practice questions (Intermediate):**
1. With coins of value 1, 3, 4, show that the greedy algorithm fails for amount 6. What does DP give? [4]
2. Compare greedy and dynamic programming paradigms with one example each. [4]

### Advanced Theory
- **Correctness proof sketch (greedy choice + induction):** show an optimal solution exists that makes the first greedy choice; then induction on the remainder.
- Greedy algorithms typically run after a **sorting step** → dominant cost often O(n log n).

📝 **Practice questions (Advanced):**
1. Sketch a proof that earliest-finish activity selection is optimal (exchange argument). [4]

### Math & Worked Examples
- Activity selection: intervals (1,3),(2,5),(4,7),(6,9),(8,10) → greedy picks (1,3),(4,7),(8,10) = **3 activities**; sort step O(n log n).

📝 **Practice questions (Math):**
1. Six activities with start/finish times are given. Apply the greedy selection and state how many activities are chosen. [4]

---

## 4.2 Prim's & Kruskal's (Minimum Spanning Tree) — your items 6, 3, 11.3

### Basic Theory
- **Spanning tree:** a subgraph that includes **all vertices**, is **connected and acyclic**, with exactly **n−1 edges**. A **minimum spanning tree (MST)** has minimum total edge weight.
- **Prim's algorithm:** grows **one tree** from a starting vertex; repeatedly add the **minimum-weight edge that connects a tree vertex to a non-tree vertex** (the cut property guarantees safety).
- **Kruskal's algorithm:** considers **edges globally**; sort all edges by weight; add the next lightest edge **if it does not form a cycle** (union-find); stop after n−1 edges.

📝 **Practice questions (Basic):**
1. Define spanning tree and minimum spanning tree. How many edges does a spanning tree of a graph with n vertices have? [3]
2. State in one sentence each how Prim's and Kruskal's algorithms grow the MST. [4]

### Intermediate Theory
- Both are **greedy** and both are correct by the **cut property**: the lightest edge crossing any cut that respects the built set belongs to some MST.
- Prim's needs a connected graph (produces a tree); Kruskal's on a disconnected graph naturally produces a **minimum spanning forest**.
- Prim uses a **priority queue** of frontier edges; Kruskal uses **union-find (disjoint sets)** for cycle detection.

📝 **Practice questions (Intermediate):**
1. Explain the cut property and how it justifies both Prim's and Kruskal's greedy choices. [4]
2. What does Kruskal's algorithm output on a disconnected graph? Why? [3]
3. Run Kruskal's on a small given weighted graph; list edges in the order accepted and give the MST weight. [4]

### Advanced Theory
- **Complexity:** Prim with binary heap = **O(E log V)** (good for sparse graphs, adjacency list); Kruskal = **O(E log E)** dominated by sorting; with union by rank + path compression, near O(E α(V)) ≈ O(E).
- **Choosing between them:** dense graph / adjacency matrix → Prim; sparse graph / edge-list given → Kruskal. Same MST weight guaranteed, possibly different trees when equal weights exist.

📝 **Practice questions (Advanced):**
1. Compare the time complexity of Prim's and Kruskal's for a sparse and a dense graph. Which would you pick for a graph with 10,000 vertices and 12,000 edges? [4]
2. Can Prim's and Kruskal's produce different MSTs for the same graph? Under what condition? [3]

### Math & Worked Examples
- Worked example (typical 4-mark question): graph with vertices A–E and edges AB=4, AC=2, BC=1, BD=5, CD=8, DE=1, CE=4 → Kruskal order: BC(1) accept, DE(1) accept, AC(2) accept, AB(4) **reject** (cycle A–C–B), CE(4) accept → 4 edges, stop. MST = {BC, DE, AC, CE}, weight = 1+1+2+4 = **8**.
- MST edge count check: 5 vertices → 4 edges ✓.

📝 **Practice questions (Math):**
1. For a graph with given edge weights, run both Prim's (from vertex A) and Kruskal's; show both MSTs have equal weight. [4]
2. A connected weighted graph has 7 vertices and 12 edges. How many edges does its MST have, and what is the running-time big-O of each algorithm? [4]

---
---

# BLOCK 5 (Day 5, Dec 12): DIJKSTRA & HUFFMAN + REVISION

## 5.1 Dijkstra's Algorithm — your item 5

### Basic Theory
- Single-source **shortest path** algorithm for graphs with **non-negative edge weights**.
- **Greedy:** maintains a set of finalized vertices; repeatedly **relaxes** (improves) distances through the nearest unfinalized vertex.
- **Relaxation of edge (u,v):** if dist[u] + w(u,v) < dist[v], update dist[v].

📝 **Practice questions (Basic):**
1. What problem does Dijkstra's algorithm solve? State its weight restriction. [3]
2. Define edge relaxation with an example. [3]

### Intermediate Theory
- **Why Dijkstra fails with negative weights:** a finalized (greedily settled) vertex can later be improved via a negative edge, but Dijkstra never revisits it. (Bellman-Ford handles negatives.)
- Each step finalizes exactly one vertex → V rounds; with binary heap each round costs O(log V) → **O((V+E) log V)** ≈ O(E log V).
- Unlike BFS, works on **weighted** graphs; BFS is the special case of unit weights.

📝 **Practice questions (Intermediate):**
1. Give a small counterexample showing Dijkstra fails with a negative edge. [4]
2. Compare Dijkstra's algorithm and BFS. When are they equivalent? [4]

### Advanced Theory
- Correctness by greedy choice + induction: the unfinalized vertex with smallest tentative distance cannot be improved later (non-negativity ensures all later paths are no shorter).
- Variants: with Fibonacci heaps O(E + V log V); A* is Dijkstra + heuristic.

📝 **Practice questions (Advanced):**
1. Explain the invariant "once a vertex is finalized, its distance is optimal" and why non-negative weights are essential to it. [4]

### Math & Worked Examples
- Worked 4-mark example: source A; edges AB=1, AC=4, BC=2, CD=1, BD=5.
  - Finalize A (0). Relax: B=1, C=4.
  - Finalize B (1). Relax via C: C = min(4, 1+2)=3.
  - Finalize C (3). Relax D: D = 3+1 = 4 (vs via B: 1+5=6).
  - Finalize D (4). Distances: A=0, B=1, C=3, D=4 ✓
- Count: V=4 → 4 finalization rounds, E=5 edges relaxed once each → ~9 relaxation checks.

📝 **Practice questions (Math):**
1. Run Dijkstra's from vertex A on a given 5-vertex weighted graph; tabulate distances after each finalization. [4]

---

## 5.2 Huffman Coding — your item 7

### Basic Theory
- **Variable-length prefix coding:** frequent characters get short codes, rare ones long codes; **no code is a prefix of another** (prefix property → unambiguous decoding).
- **Huffman's greedy idea:** repeatedly **merge the two least-frequent nodes** into a new internal node whose frequency is their sum; the resulting binary tree defines the codes (left edge = 0, right = 1).

📝 **Practice questions (Basic):**
1. What is a prefix code? Why is the prefix property necessary for decoding? [3]
2. State Huffman's greedy rule for building the coding tree. [3]

### Intermediate Theory
- **Algorithm steps:** create one leaf node per symbol with its frequency; insert all into a min-priority queue; repeatedly extract two minima, merge, reinsert; when one node remains, it is the root.
- Cost of a code = **Σ frequency × code-length** = weighted external path length; Huffman minimizes it.
- Encoding: walk root→symbol recording 0/1. Decoding: walk the tree consuming bits.

📝 **Practice questions (Intermediate):**
1. Given character frequencies, build the Huffman tree step by step and give the code table. [4]
2. Decode the bitstring 011010 using a given Huffman tree. [3]

### Advanced Theory
- **Optimality:** exchanging any two symbols' depths (deeper one more frequent) never decreases cost → the greedy merge order yields a minimum-cost tree.
- Compression ratio vs fixed-length: fixed length needs ⌈log2 k⌉ bits per symbol; Huffman beats it when frequencies are skewed.

📝 **Practice questions (Advanced):**
1. Explain intuitively (exchange argument) why merging the two least frequent nodes first is optimal. [4]

### Math & Worked Examples
- Frequencies a:5, b:9, c:12, d:13, e:16, f:45 → merges: (5+9)=14 → 12+13=25 → 14+16=30 → 25+30=55 → 45+55=100. Weighted path length = **224 bits** for 100 symbols vs fixed-length 3×100 = 300 bits → **25% saving**.
- Internal nodes = symbols − 1 = 5; total tree nodes = 2n − 1.

📝 **Practice questions (Math):**
1. Compute the total encoded bits for a given frequency table using Huffman coding, and compare with fixed-length coding. [4]

---

## 🏁 Final-Check Checklist (day 5 evening)
- [ ] Can state graph vs tree differences from memory (CT03 Q1)
- [ ] Can compute BF for any small tree and name the rotation case (CT04 Q1)
- [ ] Can insert sorted input into AVL and RB and compare rotations (CT04 Q2)
- [ ] Can explain why preorder of skewed BST = input order (CT04 Q3)
- [ ] Can run Prim/Kruskal/Dijkstra on a small weighted graph by hand
- [ ] Can recite all 5 RB properties and build a small Huffman tree
