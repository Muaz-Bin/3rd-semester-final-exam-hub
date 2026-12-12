# 1-minute summaries (EN + BN), one section per topic id

## 1.1
### EN
- A **tree** is a set of nodes joined by edges with **one root** and **no cycles**.
- **Root** = the top node (no parent). **Leaf** = a node with no children. **Internal node** = has at least one child.
- **Parent → child**: every node except the root has exactly one parent.
- **Level** starts at 0 at the root. **Height** = the longest root-to-leaf path (in edges).
- **Binary tree**: at most 2 children (left, right). Max nodes at height h = **2ʰ⁺¹ − 1**.
- In a strict binary tree, **leaves = internal nodes + 1**.
### BN
- **Tree** হলো এমন কিছু node-এর সমষ্টি যেগুলো edge দিয়ে যুক্ত, যেখানে **একটাই root** আর কোনো **cycle নেই**।
- **Root** = সবার উপরের node (এর কোনো parent নেই)। **Leaf** = যে node-এর কোনো child নেই।
- Root ছাড়া প্রতিটি node-এর ঠিক **একটা parent** থাকে।
- **Level** root থেকে 0 দিয়ে শুরু। **Height** = root থেকে সবচেয়ে দূরের leaf পর্যন্ত edge-এর সংখ্যা।
- **Binary tree**-তে প্রতিটি node-এর সর্বোচ্চ ২টা child (left, right)। Height h হলে সর্বোচ্চ node = **2ʰ⁺¹ − 1**।
- Strict binary tree-তে **leaf = internal node + 1**।

## 1.2
### EN
- **BST rule:** left subtree < node < right subtree, at **every** node.
- **Insert / search:** compare with the root, go left if smaller, right if larger.
- **In-order traversal of a BST gives sorted output.** This is the most-asked fact.
- Pre-order = Root-Left-Right · In-order = Left-Root-Right · Post-order = Left-Right-Root.
- **Delete:** leaf → just remove · one child → replace with the child · two children → replace with the **in-order successor** (smallest key in the right subtree).
- Sorted input → **skewed tree** (like a linked list) → search becomes O(n).
### BN
- **BST-এর নিয়ম:** প্রতিটি node-এ left subtree-এর সব মান ছোট, right subtree-এর সব মান বড়।
- **Insert / search:** root-এর সাথে তুলনা করো। ছোট হলে বামে যাও, বড় হলে ডানে যাও।
- **BST-এর in-order traversal সবসময় sorted (ছোট থেকে বড়) ক্রমে আসে।** এটাই সবচেয়ে বেশি আসে।
- Pre-order = Root-Left-Right · In-order = Left-Root-Right · Post-order = Left-Right-Root।
- **Delete:** leaf হলে সরাসরি মুছে ফেলো · একটা child থাকলে child দিয়ে replace করো · দুইটা child থাকলে **in-order successor** (right subtree-এর সবচেয়ে ছোট মান) দিয়ে replace করো।
- Sorted ক্রমে insert করলে tree **skewed** হয়ে linked list-এর মতো হয়ে যায়, তখন search O(n)।

## 6.1
### EN
- A **heap** is a **complete binary tree** with the heap property.
- **Max heap:** parent ≥ children → the root is the **largest**. **Min heap:** parent ≤ children → the root is the **smallest**.
- Stored in an **array**: children of index i are at **2i+1** and **2i+2**, parent at **⌊(i−1)/2⌋**.
- **Insert:** add at the end, then **swap up** with the parent while the order is wrong. O(log n).
- **Delete root:** move the last element to the root, then **swap down** with the larger child (max heap) or smaller child (min heap). O(log n).
- **Heap sort:** build a max heap, swap root ↔ last, shrink, heapify. O(n log n).
### BN
- **Heap** হলো একটা **complete binary tree**, যেটা heap property মেনে চলে।
- **Max heap:** parent ≥ child, তাই root-এ থাকে **সবচেয়ে বড়** মান। **Min heap:** parent ≤ child, তাই root-এ থাকে **সবচেয়ে ছোট** মান।
- Heap **array**-তে রাখা হয়: index i-এর child থাকে **2i+1** ও **2i+2**-তে, parent থাকে **⌊(i−1)/2⌋**-তে।
- **Insert:** নতুন মান শেষে বসাও, তারপর parent-এর সাথে তুলনা করে দরকার হলে **উপরে swap** করো। O(log n)।
- **Root delete:** শেষের element-কে root-এ আনো, তারপর বড় child (max heap) বা ছোট child (min heap)-এর সাথে **নিচে swap** করো। O(log n)।
- **Heap sort:** max heap বানাও → root আর শেষের element swap করো → heap ছোট করো → আবার heapify করো। O(n log n)।

## 2.1
### EN
- **Graph G = (V, E):** vertices joined by edges. It can be **directed or undirected**, **weighted or unweighted**.
- **Simple path:** no vertex repeats. **Cycle:** a path that returns to its start.
- **Connected:** there is a path between **every pair** of vertices.
- **Complete:** **every pair** of vertices has a direct edge → n(n−1)/2 edges.
- **Tree vs graph:** a tree is a connected graph with **no cycles** and exactly **n − 1 edges**.
- Sum of all degrees = **2 × edges**. Use an **adjacency list** for sparse graphs and a **matrix** for dense ones.
### BN
- **Graph G = (V, E):** কিছু vertex আর সেগুলোকে যুক্ত করা edge। Graph **directed / undirected** এবং **weighted / unweighted** হতে পারে।
- **Simple path:** যে path-এ কোনো vertex একবারের বেশি আসে না। **Cycle:** যে path শুরুর vertex-এ ফিরে আসে।
- **Connected:** **যেকোনো দুইটা** vertex-এর মধ্যে path আছে।
- **Complete:** **প্রতিটি জোড়া** vertex-এর মধ্যে সরাসরি edge আছে, মোট n(n−1)/2টা edge।
- **Tree বনাম graph:** tree হলো এমন connected graph যেখানে **কোনো cycle নেই** আর ঠিক **n − 1টা edge** থাকে।
- সব degree-এর যোগফল = **2 × edge সংখ্যা**। Sparse graph-এর জন্য **adjacency list**, dense graph-এর জন্য **matrix** ভালো।

## 2.2
### EN
- **BFS** explores **level by level** using a **queue**. It gives the shortest path (fewest edges) in unweighted graphs.
- **DFS** goes **as deep as possible**, then backtracks, using a **stack** or recursion.
- Both visit every reachable vertex once: **O(V + E)**.
- Pre-order traversal of a tree **is** a DFS.
- Always say which neighbour order you used (usually alphabetical).
### BN
- **BFS** একটা একটা **level** করে এগোয় এবং **queue** ব্যবহার করে। Unweighted graph-এ shortest path (সবচেয়ে কম edge) দেয়।
- **DFS** একটা পথে **যতদূর সম্ভব গভীরে** যায়, তারপর ফিরে আসে (backtrack)। এটা **stack** বা recursion ব্যবহার করে।
- দুটোই প্রতিটি vertex একবার visit করে: **O(V + E)**।
- Tree-এর pre-order traversal আসলে একটা DFS।
- উত্তরে লিখে দিও কোন ক্রমে neighbour নিয়েছ (সাধারণত alphabetical)।

## 4.2
### EN
- **Spanning tree:** includes **all vertices**, has **no cycle**, and has **n − 1 edges**. An **MST** has the minimum total weight.
- **Kruskal:** sort all edges, then take the next lightest edge **if it does not make a cycle**. Stop at n − 1 edges.
- **Prim:** start from one vertex and keep adding the **cheapest edge leaving the tree**.
- Both are **greedy** and both give the **same total weight**.
- Prim suits **dense** graphs. Kruskal suits **sparse** graphs or an edge list.
- K₄ has 4² = **16** spanning trees (Cayley: nⁿ⁻²).
### BN
- **Spanning tree:** graph-এর **সব vertex** থাকবে, **কোনো cycle থাকবে না**, edge থাকবে **n − 1টা**। **MST** হলো যে spanning tree-এর মোট weight সবচেয়ে কম।
- **Kruskal:** সব edge weight অনুযায়ী sort করো, তারপর সবচেয়ে হালকা edge নাও, **যদি cycle না হয়**। n − 1টা edge হলে থামো।
- **Prim:** একটা vertex থেকে শুরু করো, প্রতিবার **tree থেকে বের হওয়া সবচেয়ে সস্তা edge** যোগ করো।
- দুটোই **greedy** algorithm, আর দুটোতেই MST-এর **মোট weight একই** আসে।
- **Dense** graph-এ Prim ভালো, **sparse** graph-এ Kruskal ভালো।
- K₄-এর spanning tree আছে 4² = **16টা** (Cayley-এর সূত্র nⁿ⁻²)।

## 5.2
### EN
- Huffman coding gives **short codes to frequent characters** and long codes to rare ones.
- **Rule:** repeatedly **merge the two smallest frequencies** into a new node until one node (the root) is left.
- Label left edges **0** and right edges **1**. A character's code is the path from the root to it.
- It is a **prefix code**: no code is the start of another, so decoding is never ambiguous.
- **Total bits = Σ (frequency × code length).** Compare with fixed length (⌈log₂ k⌉ bits each).
### BN
- Huffman coding-এ **যে character বেশি আসে তার code ছোট**, কম আসে এমন character-এর code বড়।
- **নিয়ম:** বারবার **সবচেয়ে ছোট দুইটা frequency যোগ করে** নতুন node বানাও, যতক্ষণ না একটা node (root) থাকে।
- বাম edge = **0**, ডান edge = **1**। Root থেকে character পর্যন্ত path-ই তার code।
- এটা **prefix code**: কোনো code অন্য code-এর শুরুর অংশ না, তাই decode করায় কোনো দ্বিধা থাকে না।
- **মোট bit = Σ (frequency × code length)।** তারপর fixed length coding-এর সাথে তুলনা করো।

## 6.2
### EN
- **Subsequence:** keeps the order but **can skip characters** (ACE in ABCDE). A **substring** must be contiguous.
- **LCS** = the longest subsequence common to both strings.
- **Table rule:** match → **diagonal + 1 (↖)**. No match → **max(up, left)** (↑ or ←). Row 0 and column 0 are all 0.
- The answer (the length) is in the **bottom-right cell**. **Trace back** along the ↖ cells to get the string (read it in reverse).
- DP takes **O(m × n)**. Brute force is exponential (2ᵐ).
- Expected as a **5–6 mark** question: draw the full table neatly.
### BN
- **Subsequence:** ক্রম ঠিক রেখে **মাঝখান থেকে character বাদ দেওয়া যায়** (ABCDE থেকে ACE)। **Substring** হলে character পাশাপাশি থাকতে হবে।
- **LCS** = দুই string-এর মধ্যে সবচেয়ে লম্বা common subsequence।
- **Table-এর নিয়ম:** character মিললে **diagonal + 1 (↖)**। না মিললে **max(উপর, বাম)** (↑ বা ←)। Row 0 আর column 0 সব 0।
- উত্তর (দৈর্ঘ্য) থাকে **নিচের ডান কোণের ঘরে**। ↖ ঘরগুলো ধরে **traceback** করলে string পাওয়া যায় (উল্টো দিক থেকে পড়তে হবে)।
- DP-তে লাগে **O(m × n)**, brute force-এ exponential (2ᵐ)।
- **৫–৬ নম্বরের** প্রশ্ন হিসেবে আসতে পারে: পুরো table পরিষ্কার করে আঁকবে।

## 4.1
### EN
- A **greedy** algorithm picks the **best-looking option at each step** and never goes back.
- It works only if the problem has the **greedy choice property** and **optimal substructure**.
- Works: activity selection, fractional knapsack, Huffman, Prim, Kruskal, Dijkstra.
- Fails: coins {1, 3, 4} for amount 6 → greedy gives 4+1+1 (3 coins), but the best is 3+3 (2 coins). Use DP there.
### BN
- **Greedy** algorithm প্রতিটি ধাপে **তখনকার সবচেয়ে ভালো option** বেছে নেয় এবং আর পেছনে ফিরে যায় না।
- এটা তখনই ঠিক উত্তর দেয় যখন সমস্যায় **greedy choice property** আর **optimal substructure** থাকে।
- যেখানে কাজ করে: activity selection, fractional knapsack, Huffman, Prim, Kruskal, Dijkstra।
- যেখানে ব্যর্থ: coin {1, 3, 4} দিয়ে 6 বানাতে greedy দেয় 4+1+1 (৩টা coin), কিন্তু সেরা উত্তর 3+3 (২টা coin)। সেখানে DP লাগে।

## 5.1
### EN
- Finds the **shortest path from one source** to all vertices. **Weights must be non-negative.**
- Repeatedly **finalize the unvisited vertex with the smallest distance**, then **relax** its edges.
- **Relax (u, v):** if dist[u] + w < dist[v], update dist[v].
- It fails with negative edges because finalized vertices are never revisited (use Bellman-Ford).
- With a binary heap: **O((V + E) log V)**.
### BN
- একটা **source vertex থেকে বাকি সব vertex-এ shortest path** বের করে। **Edge weight negative হওয়া যাবে না।**
- প্রতিবার **সবচেয়ে কম distance-এর unvisited vertex** finalize করো, তারপর তার edge-গুলো **relax** করো।
- **Relax (u, v):** যদি dist[u] + w < dist[v] হয়, তাহলে dist[v] update করো।
- Negative edge থাকলে কাজ করে না, কারণ finalize হওয়া vertex আর কখনো update হয় না (তখন Bellman-Ford)।
- Binary heap দিয়ে: **O((V + E) log V)**।

## 3.1
### EN
- An **AVL tree** is a BST where every node has **balance factor = h(left) − h(right) ∈ {−1, 0, +1}**.
- After inserting, check BFs **bottom-up**. The first node with |BF| = 2 is the one to fix.
- **LL → right rotation · RR → left rotation · LR → left then right · RL → right then left.**
- The **middle value** of the three nodes becomes the new subtree root.
- Sorted 10, 20, 30, 40, 50 → **2 left rotations**.
### BN
- **AVL tree** হলো এমন BST যেখানে প্রতিটি node-এর **balance factor = h(left) − h(right)**, আর এর মান −1, 0 বা +1।
- Insert করার পর **নিচ থেকে উপরে** BF দেখো। যে node-এ প্রথম |BF| = 2 পাওয়া যায়, সেখানেই rotation লাগবে।
- **LL → right rotation · RR → left rotation · LR → আগে left তারপর right · RL → আগে right তারপর left।**
- তিনটা node-এর মধ্যে **মাঝের মান** নতুন subtree root হয়।
- Sorted 10, 20, 30, 40, 50 insert করলে **২টা left rotation** লাগে।

## 3.2
### EN
- The 5 rules: every node is **red or black** · the **root is black** · **no two reds in a row** · **same number of blacks** on every path · **NIL leaves are black**.
- A new node is **red** (so the black-height does not change).
- Uncle **red** → **recolour**. Uncle **black** → **rotate** (triangle: rotate the parent first; line: rotate the grandparent and swap colours).
- It is less strictly balanced than AVL → **fewer rotations**, slightly slower search.
### BN
- ৫টা নিয়ম: প্রতিটি node **red বা black** · **root সবসময় black** · **পরপর দুইটা red থাকবে না** · প্রতিটি path-এ **black node-এর সংখ্যা সমান** · **NIL leaf black**।
- নতুন node সবসময় **red** রঙে বসে (এতে black-height বদলায় না)।
- Uncle **red** হলে → শুধু **recolour**। Uncle **black** হলে → **rotation** (triangle হলে আগে parent-এ rotate, line হলে grandparent-এ rotate করে রং অদলবদল)।
- AVL-এর চেয়ে কম কঠোরভাবে balanced, তাই **rotation কম** লাগে, কিন্তু search একটু ধীর।
