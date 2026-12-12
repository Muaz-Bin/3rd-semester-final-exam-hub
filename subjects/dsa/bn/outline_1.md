# 📖 DSA Final Exam — বিস্তারিত স্টাডি আউটলাইন
**এই outline-এর নিয়ম:** শুধু Theory, কোনো code নেই (তোমার exam theory-based)।
প্রতিটা topic-এ ৪টা category আছে: **Basic Theory → Intermediate Theory → Advanced Theory → Math & Worked Examples**। এরপর আছে practice question, একদম তোমার Class Test-এর style-এ (3–4 marks, ছোট theory + ছোট drawing/calculation)।

---

# BLOCK 1 (Day 1, Dec 8): TREES & BINARY SEARCH TREE

## 1.1 Binary Tree — Terminology (your item 11.1)

### Basic Theory (মূল ধারণা)
- **Tree:** কিছু node-এর একটা hierarchical collection, যেগুলো edge দিয়ে যুক্ত। এতে একটাই root থাকে এবং কোনো cycle থাকে না।
- **Root:** সবচেয়ে উপরের একমাত্র node, যার কোনো parent নেই। প্রতিটা non-empty tree-তে ঠিক একটাই root থাকে।
- **Parent / Child:** যদি একটা edge node *u* থেকে নিচে node *v*-তে যায়, তাহলে *u* হলো *v*-এর parent, আর *v* হলো *u*-এর child। Root ছাড়া প্রতিটা node-এর ঠিক একটা parent থাকে।
- **Leaf:** যে node-এর কোনো child নেই (একে external বা terminal node-ও বলে)।
- **Internal node:** যে node-এর অন্তত একটা child আছে।
- **Path:** node-এর একটা sequence, যেখানে পরপর প্রতিটা জোড়া node একটা edge দিয়ে যুক্ত।
- **Sub tree:** যেকোনো node আর তার সব descendant মিলে একটা subtree তৈরি করে। প্রতিটা node তার নিজের subtree-এর root।
- **Visiting:** একটা node-এর data process বা access করা (মানে node-এ গিয়ে "কিছু একটা করা")।
- **Traversing:** একটা নির্দিষ্ট systematic order-এ পুরো tree ঘুরে আসা, যেখানে প্রতিটা node ঠিক একবার visit হয়।
- **Levels:** Root থাকে level 0-তে। Level-*i*-এর node-গুলোর children থাকে level *i+1*-এ।
- **Keys:** node-এ রাখা data value, যেগুলো দিয়ে searching/ordering করা হয়।

📝 **Practice questions (Basic) — প্র্যাকটিস প্রশ্ন:**
1. Tree আর root define করো। একটা ছোট example দিয়ে parent আর child node-এর পার্থক্য দেখাও। [3]
2. Leaf node কী? একটা ছোট binary tree এঁকে একটা root, একটা internal node আর সব leaf label করো। [3]
3. Define করো: path, subtree, visiting, traversing। [3]

### Intermediate Theory (মাঝারি লেভেলের ধারণা)
- **Binary tree** হলো এমন tree যেখানে প্রতিটা node-এর **সর্বোচ্চ 2টা child** থাকে (left আর right)।
- **Strict (full) binary tree:** প্রতিটা node-এর হয় 0টা, নয়তো 2টা child থাকে।
- **Complete binary tree:** শেষ level ছাড়া সব level পুরো ভরা থাকে। শেষ level-টা (না ভরা থাকলে) left থেকে right-এ ভরা হয়।
- **Node-এর height** = ওই node থেকে নিচে কোনো leaf পর্যন্ত সবচেয়ে লম্বা path-এর length। **Node-এর depth** = root থেকে ওই node পর্যন্ত path-এর length। Tree-এর height = root-এর height।
- যেকোনো binary tree-তে leaf-এর সংখ্যা L আর 2টা child-ওয়ালা internal node-এর সংখ্যা I হলে **L = I + 1** (strict binary tree-তে leaves = internal + 1)।
- Representation দুই রকম: **linked representation** (প্রতিটা node-এ data + left/right pointer থাকে) আর **array representation** (index i-এর node-এর children থাকে 2i+1 আর 2i+2-এ। এটা শুধু complete tree-এর জন্য space-efficient)।

📝 **Practice questions (Intermediate) — প্র্যাকটিস প্রশ্ন:**
1. Strict binary tree আর complete binary tree-এর পার্থক্য কী? প্রতিটার একটা করে example দাও। [4]
2. একটা strict binary tree-তে 8টা internal node আছে। Leaf node কয়টা? Reasoning দেখাও। [3]
3. Binary tree-এর linked vs array representation ব্যাখ্যা করো। Array representation কখন wasteful হয়? [4]

### Advanced Theory (অ্যাডভান্সড ধারণা)
- **Left/right পার্থক্য কেন গুরুত্বপূর্ণ:** (left-child, right-child) হলো ordered pair। তাই একই node দিয়ে বানানো দুইটা tree-তে child-এর জায়গা আলাদা হলে ওরা *আলাদা* binary tree। Tree গোনা (Catalan numbers) এই পার্থক্যের উপর নির্ভর করে।
- Linked representation dynamic growth support করে। Array representation index arithmetic দিয়ে O(1)-এ parent/child বের করতে দেয়, কিন্তু skewed tree-তে array-এর প্রায় অর্ধেক পর্যন্ত নষ্ট হতে পারে।
- Visiting/traversing/levels/keys, এই concept-গুলোর উপরেই traversal algorithm-গুলো (in/pre/post order, BFS/DFS) কাজ করে।

📝 **Practice questions (Advanced) — প্র্যাকটিস প্রশ্ন:**
1. দুইটা binary tree-তে একই set-এর key আছে, কিন্তু কোন child left আর কোনটা right সেটা আলাদা। এরা কি একই binary tree? Justify করো। [3]
2. Height h-এর একটা skewed tree-এর জন্য size 2^h-এর একটা প্রায় খালি array ব্যবহার করা হলো। Linked representation-এর তুলনায় space efficiency নিয়ে মন্তব্য করো। [3]

### Math & Worked Examples (ম্যাথ ও সমাধান করা উদাহরণ)
- Level i-তে সর্বোচ্চ node = **2^i**; height h-এর tree-তে সর্বোচ্চ node = **2^(h+1) − 1**; height h-এর tree-তে সর্বনিম্ন node = **h + 1** (একটা chain)।
- n টা node-এর জন্য: সর্বনিম্ন সম্ভাব্য height = **⌈log2(n+1)⌉ − 1**; সর্বোচ্চ = **n − 1**।
- Worked example: height 3-এর একটা complete binary tree-তে থাকে 2^4 − 1 = **15**টা node; 7টা node-এর একটা chain-এর height 6।

📝 **Practice questions (Math) — প্র্যাকটিস প্রশ্ন:**
1. Height 5-এর binary tree-তে সর্বোচ্চ কয়টা node থাকতে পারে? সর্বনিম্ন কয়টা? [3]
2. একটা binary tree-তে 100টা node আছে। এর সর্বনিম্ন আর সর্বোচ্চ সম্ভাব্য height কত? [4]

---

## 1.2 Binary Search Tree (BST) — your item 11.2

### Basic Theory (মূল ধারণা)
- **Definition:** এমন একটা binary tree যেখানে প্রতিটা node-এর জন্য **left subtree-এর সব key < node-এর key < right subtree-এর সব key**।
- এই ordering property প্রতিটা node-এ **recursively** খাটে, শুধু root-এ না।
- **Search-এর আইডিয়া:** target-কে root-এর সাথে compare করো। ছোট হলে left-এ যাও, বড় হলে right-এ। প্রতি step-এ problem অর্ধেক হয়ে যায়।
- **Insertion-এর আইডিয়া:** key-টার সঠিক জায়গা একটা leaf হিসেবে search করে বের করো। সেখানে নতুন node জুড়ে দাও।

📝 **Practice questions (Basic) — প্র্যাকটিস প্রশ্ন:**
1. Binary search tree define করো। এর ordering property লেখো। [3]
2. Root 20 এমন একটা BST-তে 15 কোন subtree-তে যাবে, এবং কেন? [3]

### Intermediate Theory (মাঝারি লেভেলের ধারণা)
- **BST-এর in-order traversal করলে key-গুলো ছোট থেকে বড় (sorted) ক্রমে আসে।** BST-এর সবচেয়ে বেশি পরীক্ষায় আসা fact এটাই।
- Minimum = সবচেয়ে বামের (leftmost) node; maximum = সবচেয়ে ডানের (rightmost) node।
- **Deletion-এর case-গুলো:** (i) leaf: শুধু remove করে দাও; (ii) one child: node-টাকে তার child দিয়ে replace করো; (iii) two children: in-order successor (right subtree-এর minimum) দিয়ে replace করো, তারপর ওই successor-কে delete করো।
- **Pre-order (root–left–right), in-order (left–root–right), post-order (left–right–root)**: আঁকা tree-তে প্রতিটা sequence কী বোঝায় সেটা জানতে হবে।

📝 **Practice questions (Intermediate) — প্র্যাকটিস প্রশ্ন:**
1. BST-এর in-order traversal কেন sorted output দেয়? একটা 5-node example দিয়ে ব্যাখ্যা করো। [4]
2. দুইটা child-ওয়ালা একটা BST node delete করতে হবে। কোন node তার জায়গা নেবে এবং কেন? [4]
3. দেওয়া একটা ছোট BST-এর pre-order, in-order আর post-order লেখো। [3]

### Advanced Theory (অ্যাডভান্সড ধারণা)
- **Degenerate/skewed BST:** sorted input (1,2,3,4,5) একটা একটা করে insert করলে একটা chain তৈরি হয়। তখন BST আসলে একটা linked list হয়ে যায়। Search/insert হয়ে যায় O(n)। *ঠিক এই কারণেই AVL আর Red-Black tree আনা হয়েছে।* (তোমার CT04 Q3 ঠিক এটাই investigate করে!)
- Sorted input থেকে বানানো skewed BST-এর pre-order DFS output হুবহু **input order** ফিরিয়ে দেয়। কেন, সেটা ব্যাখ্যা করতে পারতে হবে: প্রতিটা নতুন node আগের সবগুলোর চেয়ে বড়, তাই সবসময় right-এ যায়। আর pre-order আগে root, তারপর right chain visit করে।
- Self-balancing tree (AVL, RB) আছে skew ঠেকিয়ে O(log n) guarantee করার জন্য।

📝 **Practice questions (Advanced) — প্র্যাকটিস প্রশ্ন:**
1. একটা empty BST-তে 1, 2, 3, 4, 5 একটা একটা করে insert করো। Result আঁকো। Pre-order DFS sequence দেখতে কেমন হয়, আর input sequence-এর সাথে তুলনায় কী দাঁড়ায়? কারণ ব্যাখ্যা করো। **[CT04 Q3 — study this]** [4]
2. Skewed BST কেন linked list-এর মতোই খারাপ? কোন design idea এটা ঠিক করে? [3]

### Math & Worked Examples (ম্যাথ ও সমাধান করা উদাহরণ)
- **Search complexity:** best O(1) (root-এই পাওয়া গেলে), random insertion-এ average O(log n), sorted input-এ worst O(n)।
- n টা node-এর balanced BST-এর height: h ≈ **⌊log2 n⌋**।
- Worked example (CT03 Q3 style): **5, 50, 21, 33, 10, 8, 3, 0** step by step insert করো → root 5; 5-এর left child 3 (3-এর left child 0); 5-এর right child 50; 50-এর left child 21; 21-এর left child 10 (10-এর left child 8) আর right child 33। In-order = 0,3,5,8,10,21,33,50 ✓ sorted।
- যেকোনো tree-তে edge-এর সংখ্যা = n − 1।

📝 **Practice questions (Math) — প্র্যাকটিস প্রশ্ন:**
1. একটা empty BST-তে 5, 50, 21, 33, 10, 8, 3, 0 value-গুলো insert করো, প্রতিটা step দেখিয়ে। In-order traversal দিয়ে তোমার tree verify করো। **[CT03 Q3]** [4]
2. একটা BST-এর height 10। একটা key search করতে best-case আর worst-case-এ কয়টা comparison লাগে? [3]

---
---

# BLOCK 2 (Day 2, Dec 9): GRAPHS, BFS, DFS

## 2.1 Graph — your item 8

### Basic Theory (মূল ধারণা)
- **Definition:** একটা graph G = (V, E): একটা **vertices (nodes)**-এর set আর একটা **edges**-এর set, যেগুলো vertex-এর জোড়াগুলোকে যুক্ত করে।
- **Directed graph:** edge-এর direction আছে (u→v ≠ v→u)। **Undirected:** edge দুই দিকেই যায়।
- **Weighted graph:** প্রতিটা edge-এর একটা number থাকে (cost/length)। **Unweighted:** সব edge সমান।
- **Path:** edge দিয়ে যুক্ত vertex-এর একটা sequence। **Simple path:** যেখানে কোনো vertex repeat হয় না। (CT03 Q2-i ঠিক এটাই জিজ্ঞেস করে।)
- **Connected graph:** **প্রতিটা জোড়া** vertex-এর মধ্যে একটা path আছে। (CT03 Q2-ii।)
- **Complete graph:** প্রতিটা জোড়া আলাদা vertex একটা edge দিয়ে সরাসরি যুক্ত। (CT03 Q2-iii জিজ্ঞেস করে দেওয়া graph-টা কেন complete *না*।)
- Vertex-এর **Degree** = তাকে ছুঁয়ে থাকা edge-এর সংখ্যা। Directed graph-এ in-degree আর out-degree থাকে।

📝 **Practice questions (Basic) — প্র্যাকটিস প্রশ্ন:**
1. Graph define করো। বাস্তব জীবন থেকে একটা directed weighted graph-এর example দাও। [3] **[CT03 Q1]**
2. Simple path কী? একটা আঁকা graph-এ simple path-এর একটা example দাও। **[CT03 Q2-i]** [3]
3. Connected graph আর complete graph define করো। এদের পার্থক্য কী? [4] **[CT03 Q2-ii, iii]**

### Intermediate Theory (মাঝারি লেভেলের ধারণা)
- **Tree vs Graph (exam-এ আসবেই, CT03 Q1):** Tree হলো একটা *special* graph: connected আর acyclic, ঠিক n−1টা edge, যেকোনো দুই node-এর মধ্যে ঠিক একটা path, আর একটা root/parent-child hierarchy। সাধারণ graph-এ cycle, একাধিক path, বিচ্ছিন্ন অংশ থাকতে পারে, আর কোনো root থাকে না।
- **Subgraph, cycle, acyclic graph**-এর definition জানতে হবে।
- **Adjacency matrix** (V×V table; dense graph-এর জন্য ভালো, O(1)-এ edge lookup, O(V²) space) vs **adjacency list** (প্রতি vertex-এর জন্য একটা list; sparse graph-এর জন্য ভালো, O(V+E) space)।
- Directed graph-এ: out-degree-এর যোগফল = in-degree-এর যোগফল = edge-এর সংখ্যা।

📝 **Practice questions (Intermediate) — প্র্যাকটিস প্রশ্ন:**
1. "Every tree is a graph, but every graph is not a tree." — অন্তত তিনটা পার্থক্য দিয়ে justify করো। [4] **[CT03 Q1]**
2. 1000টা vertex আর 2000টা edge-ওয়ালা একটা graph-এর জন্য adjacency matrix আর adjacency list representation compare করো। কোনটা বেছে নেবে এবং কেন? [4]

### Advanced Theory (অ্যাডভান্সড ধারণা)
- **Handshaking lemma ও completeness:** সব degree-এর যোগফল = 2|E|। একটা complete graph K_n-এ n(n−1)/2টা edge থাকে (undirected)।
- একটা undirected graph-কে connected রাখতে সর্বনিম্ন edge লাগে **n − 1**টা (একটা tree)। সর্বোচ্চ = n(n−1)/2।
- CT03-এর graph-এর জন্য (vertices A,B,C,D,E): এটা connected (প্রতিটা জোড়ার মধ্যে path আছে, যেমন E→A→C→D), কিন্তু **complete না**। কারণ, যেমন B আর D adjacent না, আর E-ও B, C বা D-এর কোনোটার সাথে adjacent না। 5টা vertex-এর complete graph-এ 10টা edge লাগে; দেওয়া graph-এ তার চেয়ে কম আছে।

📝 **Practice questions (Advanced) — প্র্যাকটিস প্রশ্ন:**
1. CT03-এর graph-টার জন্য (vertices A,B,C,D,E, edges B→C, A→B, A→C, C→D, A→D, E→A): prove করো এটা connected, এবং prove করো এটা complete না। **[CT03 Q2-ii, iii]** [4]
2. একটা complete undirected graph-এ 45টা edge আছে। এতে কয়টা vertex আছে? [3]

### Math & Worked Examples (ম্যাথ ও সমাধান করা উদাহরণ)
- K_n-এর edge = n(n−1)/2; degree-এর যোগফল = 2E; tree-এর edge = n−1; simple graph-এ max degree = n−1।
- Worked example: undirected graph, degree 3,2,2,1 → যোগফল = 8 → E = 4। Consistency check: হ্যাঁ, 4টা edge।

📝 **Practice questions (Math) — প্র্যাকটিস প্রশ্ন:**
1. একটা undirected graph-এ 6টা vertex, degree-গুলো 4,3,3,2,2,x। x আর edge-এর সংখ্যা বের করো। [3]
2. 8 vertex-এর একটা tree-কে complete বানাতে আর কয়টা edge যোগ করতে হবে? [4]

---

## 2.2 BFS & DFS — your items 9, 10

### Basic Theory (মূল ধারণা)
- **BFS (Breadth-First Search):** **queue** ব্যবহার করে level by level explore করে। আরও গভীরে যাওয়ার আগে start vertex-এর সব neighbor visit করে।
- **DFS (Depth-First Search):** backtrack করার আগে প্রতিটা branch ধরে যতটা সম্ভব গভীরে যায়। এটা **stack** ব্যবহার করে (অথবা recursion; তখন call stack-ই stack-এর কাজ করে)।
- দুটোই প্রতিটা reachable vertex ঠিক একবার visit করে। দুটোই explore করা অংশের একটা spanning tree তৈরি করে।

📝 **Practice questions (Basic) — প্র্যাকটিস প্রশ্ন:**
1. BFS আর DFS define করো। প্রতিটা কোন data structure ব্যবহার করে? [3]
2. একটা ছোট আঁকা graph-এ দেওয়া vertex থেকে BFS চালাও এবং visit order লেখো। [4]

### Intermediate Theory (মাঝারি লেভেলের ধারণা)
- **Unweighted graph-এ BFS shortest path (সবচেয়ে কম edge) দেয়।** কারণ এটা সমান দূরত্বের ঢেউ (wave) হিসেবে ছড়ায়।
- **DFS-এর application:** cycle detection, topological sorting, connected component খোঁজা, maze solving।
- **Tree traversal হলো DFS-এরই বিশেষ রূপ:** pre-order = tree-তে DFS। (এটা CT04 Q3-এর preorder DFS-এর সাথে link করে!)
- Visiting order নির্ভর করে neighbor-গুলো কোন order-এ process হচ্ছে তার উপর। Answer-এ তোমার assume করা order লিখে দিও।

📝 **Practice questions (Intermediate) — প্র্যাকটিস প্রশ্ন:**
1. Unweighted graph-এ BFS কেন shortest path খুঁজে পায়, কিন্তু DFS কেন সেটা guarantee করে না? [4]
2. BFS আর DFS-এর প্রতিটার দুইটা করে application দাও। [4]
3. Tree-এর pre-order traversal-এর সাথে DFS-এর সম্পর্ক কী? [3]

### Advanced Theory (অ্যাডভান্সড ধারণা)
- **দুটোরই Time complexity = O(V + E)**: প্রতিটা vertex একবার enqueue/push হয়, প্রতিটা edge একবার examine হয়।
- Space: BFS-এর queue-তে একটা পুরো level থাকতে পারে, worst case-এ O(V)। DFS-এর recursion depth = O(h), worst O(V)।
- DFS edge classification (tree edges, back edges → undirected graph-এ cycle আছে)।

📝 **Practice questions (Advanced) — প্র্যাকটিস প্রশ্ন:**
1. একটা sparse আর একটা dense graph-এর জন্য BFS আর DFS-এর time ও space complexity compare করো। [4]
2. DFS কীভাবে undirected graph-এ cycle detect করে, ব্যাখ্যা করো। [3]

### Math & Worked Examples (ম্যাথ ও সমাধান করা উদাহরণ)
- Complexity-এর হিসাব: V=1000, E=3000-এর graph → BFS time = O(4000) operations।
- BFS levels: level k-এর vertex-গুলো source থেকে ঠিক k দূরত্বে থাকে।

📝 **Practice questions (Math) — প্র্যাকটিস প্রশ্ন:**
1. একটা graph-এ 500টা vertex আর 1000টা edge আছে। BFS আর DFS-এর big-O running time কত? [3]
2. Vertex S থেকে BFS-এ X আর Y আসে level 2-তে, আর W আসে level 4-এ। S থেকে এদের দূরত্ব সম্পর্কে তুমি কী জানো? [3]
---
