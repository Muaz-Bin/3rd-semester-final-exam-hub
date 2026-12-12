# Class Test Questions & Answers
Format: "## <Test> | <Question id> | <marks>", then the question, then a line "???", then the answer.
"{{A3}}" pulls in that mock answer from answers.md (same question).

## Class Test 03 | Q1 | 3
Define Graph. Make a difference between a graph and a tree with example.
???
**Graph:** a graph G = (V, E) is a non-linear data structure made of a set of **vertices (nodes) V** and a set of **edges E**. Each edge connects a pair of vertices. Edges can be directed or undirected, and weighted or unweighted.
*Example:* cities (vertices) joined by roads (edges).

| Tree | Graph |
|---|---|
| A special graph that is **connected and acyclic** | May have **cycles** and may be **disconnected** |
| Exactly **n − 1 edges** for n nodes | Any number of edges (0 to n(n−1)/2) |
| **Only one path** between any two nodes | Can have **many paths** between two nodes |
| Has a **root** and a parent–child hierarchy | No root, no hierarchy |
| e.g. a family tree, a file-folder structure | e.g. a road map, a social network |

*Example:*
```
 Tree (4 nodes, 3 edges)        Graph (cycle A-B-C-A)
        A                          A ─── B
       / \                          \   /
      B   C                           C ─── D
      |
      D
```
**Every tree is a graph, but every graph is not a tree.**

## Class Test 03 | Q2 | 3
(Weighted directed graph with vertices A, B, C, D, E. Edges as read from the paper: A–B 10, A–C 12, B–C 20, A–D 60, C–D 32, E–A 7.)
i) Give an example of a simple path from the graph.
ii) Explain why we can say that this graph is connected.
iii) Discuss why this graph is not a complete graph.
???
```
           B
        10/ ▲
         /   \20
  E ─7─► A ──12──► C
          \       /
         60\     /32
            ▼   ▼
              D
```
*(Weights read from the photo of the paper. If an arrow on your copy points the other way, the reasoning below does not change.)*

**i) Simple path:** a path in which **no vertex is repeated**. Example: **E → A → C → D** (cost 7 + 12 + 32 = 51). Another: E → A → D.

**ii) Connected:** a graph is connected if there is a **path between every pair of vertices**. Here every vertex is linked to A: E–A, A–B, A–C and A–D. Any two vertices can therefore reach each other through A (e.g. E to C: E–A–C, B to D: B–A–D). No vertex or group of vertices is cut off, so **the graph is connected**.
*(Extra point: taking the arrow directions into account, it is **weakly connected**, because some vertices cannot be reached following the arrows, e.g. nothing points into E.)*

**iii) Not complete:** in a complete graph, **every pair of distinct vertices is joined directly by an edge**. With n = 5 that needs n(n−1)/2 = 5 × 4 / 2 = **10 edges**. This graph has only **6 edges**. For example, **B and D**, **B and E**, **C and E** and **D and E** have no direct edge. So it is **not a complete graph**.

## Class Test 03 | Q3 | 4
Given the following values, show the different steps to create a binary search tree with these values: 5, 50, 21, 33, 10, 8, 3, 0.
???
{{A3}}

## Class Test 04 (Set A) | Q1 | 4
Look at the unbalanced tree format: 30 is the root; its left child is 15 and its right child is 40; 15 has children 10 (left) and 20 (right); 10 has a left child 18.
a) Calculate the Balance Factor for every single node.
b) Identify the exact node where the imbalance is first detected during a bottom-up check.
c) Determine the precise type of rotation needed to fix it, and draw the resulting balanced subtree.
???
{{B1}}

## Class Test 04 (Set A) | Q2 | 4
Insert the strictly increasing sequence [10, 20, 30, 40, 50] into a standard AVL tree and a standard Red-Black Tree. Count and compare the total number of structural rotations that occurred during the construction of both trees. Explain conceptually why one required fewer structural changes than the other.
???
{{B2}}

## Class Test 04 (Set A) | Q3 | 4
Suppose you insert a sorted sequence of numbers [1, 2, 3, 4, 5] into a standard binary search tree one by one in the exact order. Draw what the resulting tree looks like. Run a pre-order DFS on this tree. Investigate what sequence you get and how does it compare to the original input sequence.
???
{{B3}}
