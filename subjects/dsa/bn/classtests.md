# Class Test Questions & Answers
Format: "## <Test> | <Question id> | <marks>", then the question, then a line "???", then the answer.
"{{A3}}" pulls in that mock answer from answers.md (same question).

## Class Test 03 | Q1 | 3
Define Graph. Make a difference between a graph and a tree with example.
???
**Graph:** একটা graph G = (V, E) হলো non-linear data structure, যেটা একটা **vertices (nodes) V**-এর set আর একটা **edges E**-এর set দিয়ে তৈরি। প্রতিটা edge এক জোড়া vertex-কে connect করে। Edge directed বা undirected হতে পারে, আবার weighted বা unweighted-ও হতে পারে।
*Example:* শহরগুলো (vertices) রাস্তা (edges) দিয়ে যুক্ত।

| Tree | Graph |
|---|---|
| একটা special graph যেটা **connected আর acyclic** | **Cycle** থাকতে পারে, **disconnected**-ও হতে পারে |
| n টা node-এর জন্য ঠিক **n − 1 টা edge** | যেকোনো সংখ্যক edge (0 থেকে n(n−1)/2) |
| যেকোনো দুটো node-এর মধ্যে **শুধু একটা path** | দুটো node-এর মধ্যে **অনেক path** থাকতে পারে |
| একটা **root** আর parent–child hierarchy থাকে | কোনো root নেই, কোনো hierarchy নেই |
| যেমন family tree, file-folder structure | যেমন road map, social network |

*Example:*
```
 Tree (4 nodes, 3 edges)        Graph (cycle A-B-C-A)
        A                          A ─── B
       / \                          \   /
      B   C                           C ─── D
      |
      D
```
**প্রতিটা tree-ই একটা graph, কিন্তু প্রতিটা graph tree না।**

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
*(Weight-গুলো paper-এর ছবি থেকে পড়া। তোমার copy-তে কোনো arrow উল্টো দিকে থাকলেও নিচের reasoning বদলাবে না।)*

**i) Simple path:** এমন path যেখানে **কোনো vertex repeat হয় না**। Example: **E → A → C → D** (cost 7 + 12 + 32 = 51)। আরেকটা: E → A → D।

**ii) Connected:** একটা graph connected হয় যদি **প্রতিটা vertex-জোড়ার মধ্যে path থাকে**। এখানে প্রতিটা vertex A-এর সাথে linked: E–A, A–B, A–C আর A–D। তাই যেকোনো দুটো vertex A-এর মাধ্যমে একে অপরের কাছে পৌঁছাতে পারে (যেমন E থেকে C: E–A–C, B থেকে D: B–A–D)। কোনো vertex বা vertex-group আলাদা হয়ে নেই, তাই **graph-টা connected**।
*(Extra point: arrow-এর direction ধরলে এটা **weakly connected**, কারণ arrow follow করে কিছু vertex-এ পৌঁছানো যায় না, যেমন E-এর দিকে কোনো arrow আসে না।)*

**iii) Complete না:** complete graph-এ **প্রতিটা distinct vertex-জোড়া সরাসরি একটা edge দিয়ে যুক্ত থাকে**। n = 5 হলে দরকার n(n−1)/2 = 5 × 4 / 2 = **10 টা edge**। এই graph-এ আছে মাত্র **6 টা edge**। যেমন **B আর D**, **B আর E**, **C আর E** আর **D আর E**-এর মধ্যে কোনো direct edge নেই। তাই এটা **complete graph না**।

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
