# 📝 DSA Final Exam — Mock Test Papers (Theory, 40 marks each)
**Format modeled on your Class Tests:** short questions of 3–4 marks — definitions with examples, small worked calculations, draw-the-tree tasks, and conceptual comparisons. No coding anywhere.

---

## MOCK TEST — SET A (Graphs + Trees focus)

**Q1.** a) Define graph. Distinguish between a directed graph and an undirected graph with one example each. [3]
b) Make a difference between a graph and a tree with example. [3] *(CT03 Q1 pattern)*

**Q2.** A weighted directed graph has vertices A, B, C, D, E and edges: B→C (20), A→B (19), A→C (12), C→D (32), A→D (16), E→A (7). [4]
a) Give one example of a simple path from E to D.
b) Explain why this graph is connected.
c) Discuss why this graph is not a complete graph. *(CT03 Q2 pattern)*

**Q3.** Given the values: 5, 50, 21, 33, 10, 8, 3, 0. [4]
Show the different steps to create a binary search tree with these values. Verify your tree using in-order traversal. *(CT03 Q3 pattern)*

**Q4.** Define the following binary tree terms with a small example for each: path, root, parent, leaf, subtree, level, key. [4]

**Q5.** a) Define BFS and DFS. Which auxiliary data structure does each use? [3]
b) Run a BFS starting from vertex A on the graph of Q2 and list the visit order. [4]

**Q6.** Insert the strictly increasing sequence [10, 20, 30, 40, 50] one by one into an empty BST. Draw the resulting tree and state its height. What problem does this reveal about plain BSTs? [4]

**Q7.** An undirected graph has 6 vertices with degrees 4, 3, 3, 2, 2, x. Find x and the number of edges. How many edges does a complete graph on 6 vertices have? [4]

**Q8.** Compare adjacency matrix and adjacency list representations. For a graph with 1000 vertices and 2000 edges, which representation is better and why? [4]

**Q9.** Explain why in-order traversal of a BST always produces sorted output. Support your answer with a 5-node example. [4]

**Q10.** Define spanning tree. A connected graph has 8 vertices — how many edges does any of its spanning trees have? [3]

**Total: 40 marks**

---

## MOCK TEST — SET B (AVL + Red-Black + BST focus)

**Q1.** Look at the unbalanced tree shown (30 is root; left child 15 with children 10 and 20; right child 40; node 10 has left child 18). [4]
a) Calculate the Balance Factor for every single node.
b) Identify the exact node where the imbalance is first detected during a bottom-up check.
c) Determine the precise type of rotation needed to fix it, and draw the resulting balanced subtree. *(CT04 Q1 pattern)*

**Q2.** Insert the strictly increasing sequence [10, 20, 30, 40, 50] into a standard AVL tree and a standard Red-Black tree. [4]
a) Count and compare the total number of structural rotations that occurred during the construction of both trees.
b) Explain conceptually why one required fewer structural changes than the other. *(CT04 Q2 pattern)*

**Q3.** Suppose you insert a sorted sequence of numbers [1, 2, 3, 4, 5] into a standard binary search tree one by one in the exact order. [4]
a) Draw what the resulting tree looks like.
b) Run a pre-order DFS on this tree. Investigate what sequence you get and how does it compare to the original input sequence? Explain why. *(CT04 Q3 pattern)*

**Q4.** State the five properties of a Red-Black tree (node color, root property, red node property, black node property, leaf property). [4]

**Q5.** Distinguish between the LL, RR, LR and RL cases in an AVL tree. For each, state exactly how many rotations are required and of which type. [4]

**Q6.** Why is a newly inserted node in a Red-Black tree always colored red? Describe the three fix-up cases (recolor, triangle rotate, line rotate) in words. [4]

**Q7.** Using N(h) = N(h−1) + N(h−2) + 1, compute the minimum number of nodes in an AVL tree of height 0, 1, 2, 3, 4. What upper bound on height does this imply for 54 nodes? [4]

**Q8.** Insert the values 15, 10, 20, 8, 12 into an empty AVL tree, drawing the tree after each insertion. State the rotation type used at any step where one occurs. [4]

**Q9.** When would you prefer an AVL tree over a Red-Black tree, and when the opposite? Justify using balance strictness vs update cost. [4]

**Q10.** In any binary tree, leaves L and two-child internal nodes I satisfy L = I + 1. Verify this formula on a strict binary tree of your own drawing with 5 internal nodes. [4]

**Total: 40 marks**

---

## MOCK TEST — SET C (Greedy + MST + Shortest Path + Huffman focus)

**Q1.** Define greedy algorithm. What are the greedy choice property and optimal substructure? Give one example of a problem solvable greedily. [4]

**Q2.** With coins of values 1, 3, 4 and amount 6, show that the greedy coin algorithm fails. What solution does dynamic programming give? [4]

**Q3.** Define spanning tree and minimum spanning tree. State the cut property and explain how it justifies both Prim's and Kruskal's algorithms. [4]

**Q4.** A connected weighted graph has vertices A, B, C, D, E with edges: AB=4, AC=2, BC=1, BD=5, CD=8, CE=4, DE=1. [4]
a) Run Kruskal's algorithm: list edges in the order they are accepted and give the total MST weight.
b) Run Prim's algorithm starting from A and show the MST obtained has the same weight.

**Q5.** Compare Prim's and Kruskal's time complexities for sparse and dense graphs. Which algorithm do you choose for a graph with 10,000 vertices and 12,000 edges, and why? [4]

**Q6.** What problem does Dijkstra's algorithm solve? State its restriction on edge weights and define edge relaxation. [3]

**Q7.** Run Dijkstra's algorithm from source A on this graph: edges AB=1, AC=4, BC=2, BD=5, CD=1. Tabulate the distance of every vertex after each finalization step. [4]

**Q8.** Give a small counterexample proving that Dijkstra's algorithm fails when a negative-weight edge exists, and explain *why* it fails (finalized vertices are never revisited). [4]

**Q9.** Characters a–f have frequencies 5, 9, 12, 13, 16, 45. [4]
a) Build the Huffman tree showing every merge step.
b) Give the code of each character and compute the total encoded bits for 100 symbols. Compare with fixed-length 3-bit coding.

**Q10.** What is a prefix code? Why does the prefix property guarantee unambiguous decoding? Decode the bitstring 0110 using your Huffman tree from Q9. [4]

**Total: 40 marks**

---

## ✅ Answer-key checkpoints (self-marking)
- Set A: Q2c → 5-vertex complete graph needs 10 edges; given graph has 6 → not complete. Q3 → in-order must read 0,3,5,8,10,21,33,50. Q7 → x=2, E=8, K6 has 15 edges.
- Set B: Q1 → BF(30)=+2, first unbalanced node bottom-up = 30, LL case → single right rotation, 15 becomes subtree root. Q2 → AVL: 3 left rotations; RB: fewer structural changes (recoloring preferred). Q3 → pre-order = 1,2,3,4,5 = input order, because each new value goes to the right chain. Q7 → 1,2,4,7,12; 54 nodes fit in height ≤ 5.
- Set C: Q4a → accept BC(1), DE(1), AC(2), AB(4) → weight 8. Q7 → dist: B=1, C=3, D=4. Q9 → total bits = 224 vs 300 → 25% saving.
