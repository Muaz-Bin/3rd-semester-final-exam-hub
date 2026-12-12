# BLOCK 3 (Day 3, Dec 10): AVL & RED-BLACK TREES

## 3.1 AVL Tree & Rotations — your item 2

### Basic Theory (বেসিক থিওরি)
- **AVL tree:** এটা একটা self-balancing BST, যেখানে **প্রত্যেকটা** node-এর **balance factor |BF| ≤ 1** হতেই হবে।
- **Balance Factor (BF) = height(left subtree) − height(right subtree)**। Convention: empty tree-এর height = −1 অথবা 0 — exam-এ কোনটা নিচ্ছ সেটা লিখে দিও। Valid value শুধু −1, 0, +1।
- Insertion হুবহু BST-এর মতোই হয়। প্রতিটা insertion-এর পর আমরা **উপরের দিকে (bottom-up)** হাঁটি, আর root পর্যন্ত সব ancestor-এর BF আবার হিসাব করি।
- Insert করা node থেকে bottom-up যেতে যেতে **প্রথম যে node-এ |BF| = 2** পাওয়া যায়, সেটাই unbalanced node — ওটাকেই fix করতে হবে। (CT04 Q1-b ঠিক এটাই জিজ্ঞেস করেছিল।)

📝 **Practice questions (Basic) — প্র্যাকটিস প্রশ্ন:**
1. AVL tree define করো। একটা node-এর balance factor কী, আর কোন কোন value allowed? [3] **[CT04 Q1-a]**
2. দেওয়া unbalanced tree-তে (root 30; left-এ 15, যার children 10 ও 20; right-এ 40; 10-এর left child 18) প্রত্যেকটা node-এর balance factor বের করো। **[CT04 Q1-a]** [3]

### Intermediate Theory — the four rotations (৪টা rotation)
- **LL case (Left-Left):** unbalanced node-এর BF = +2 আর তার left child-এর BF = +1 (বা ≥0) → unbalanced node-এ **single right rotation**।
- **RR case (Right-Right):** BF = −2 আর right child-এর BF = −1 (বা ≤0) → **single left rotation**।
- **LR case (Left-Right):** BF = +2, left child-এর BF = −1 → **আগে left child-কে left-rotate, তারপর unbalanced node-কে right-rotate** (double rotation)।
- **RL case (Right-Left):** BF = −2, right child-এর BF = +1 → **আগে right child-কে right-rotate, তারপর left-rotate** (double rotation)।
- Rotation-এর shortcut: involved তিনটা value-এর মধ্যে যেটা মাঝের, সেটাই নতুন subtree root হয়।

📝 **Practice questions (Intermediate) — প্র্যাকটিস প্রশ্ন:**
1. Left rotation আর right rotation before/after diagram দিয়ে ব্যাখ্যা করো। [4]
2. LL case আর LR case-এর পার্থক্য লেখো। কোনটায় কয়টা rotation লাগে? [4]
3. দেওয়া unbalanced tree-তে bottom-up check করলে কোন node সবার আগে unbalanced হয়, আর কোন rotation type দিয়ে সেটা fix হবে? Balanced হওয়ার পর subtree-টা এঁকে দেখাও। **[CT04 Q1-b, c]** [4]

### Advanced Theory (অ্যাডভান্সড থিওরি)
- **AVL কেন O(log n) guarantee দেয়:** height h-এর একটা AVL tree-তে minimum node সংখ্যা N(h) একটা Fibonacci-টাইপ recurrence মানে: **N(h) = N(h−1) + N(h−2) + 1**। এখান থেকে পাই h ≤ 1.44 log2(n+2)। মানে AVL tree, RB-এর চেয়ে বেশি *strict* (|BF| ≤ 1, যেখানে RB-এর rules অনেক ঢিলা)।
- Rebalancing হয় **শুধু insertion path বরাবর**; path-এর বাইরের কিছুতে হাত পড়ে না। এক বা দুইটা rotation-ই যথেষ্ট (BF update লাগে O(log n))।
- যেখানে **lookup বেশি হয়**, সেখানে AVL ভালো (tight balance-এর কারণে search দ্রুত)। Insertion-heavy কাজে stricter balance-এর খরচটা মেনে নিতে হয়।

📝 **Practice questions (Advanced) — প্র্যাকটিস প্রশ্ন:**
1. Height h-এর AVL tree-তে minimum node সংখ্যার recurrence derive করো (অথবা state করে justify করো)। এটা height-এর উপর কী bound দেয়? [4]
2. একটা AVL insertion-এ সর্বোচ্চ দুইটা rotation কেন লাগে? Bottom-up check দিয়ে ব্যাখ্যা করো। [3]

### Math & Worked Examples (ম্যাথ ও worked example)
- **CT04 Q1-এর worked solution (এই pattern-টা মুখস্থ রাখো):**
  - Tree: 30 (root), left child 15 (যার children 10, 20), right child 40, আর 10-এর left child 18। Empty height = −1।
  - BF(18) = 0; BF(10) = +1; BF(20) = 0; BF(15) = +1; BF(40) = 0; BF(30) = +2 → **bottom-up-এ প্রথম unbalanced node = 30** (Q1-b-এর উত্তর)। Case = **30-এ Left-Left → single right rotation**। Result: 15 ওই subtree-র root হয়ে যায়; নিচে ঝোলে 10 (তার left child 18 সহ) আর 30 (right child 40 আর left child 20 সহ)। (Q1-c-এর উত্তর)
- Sorted insertion [10,20,30,40,50] AVL-এ: যেখানে imbalance হয় সেখানে RR case → single left rotation। মোট **2টা left rotation** (30 insert করার পর আর 50 insert করার পর; 40 insert করলে কোনো rotation লাগে না)।
- তুলনা করো: একই sorted sequence plain BST-তে দিলে height 4-এর একটা chain হয়, rotation 0টা (কোনো self-balancing নেই) — এটাই CT04 Q2-এর conceptual point।

📝 **Practice questions (Math) — প্র্যাকটিস প্রশ্ন:**
1. একটা empty AVL tree-তে 10, 20, 30, 40, 50 insert করো; প্রতিটা insertion-এর পর tree এঁকে মোট rotation গুনে দেখাও। **[CT04 Q2, AVL half]** [4]
2. N(h)=N(h−1)+N(h−2)+1 ব্যবহার করে height 1, 2, 3, 4-এর জন্য AVL tree-র সম্ভাব্য minimum node সংখ্যা হিসাব করো। [3]

---

## 3.2 Red-Black Tree — your item 1

### Basic Theory — the five properties (৫টা property)
1. **Node color:** প্রত্যেকটা node হয় **red নয়তো black**।
2. **Root property:** **Root সবসময় black** হবে।
3. **Red node property:** **পাশাপাশি দুইটা red node থাকতে পারবে না** (red node-এর parent বা child red হতে পারবে না)।
4. **Black node property:** **Root থেকে যেকোনো leaf পর্যন্ত প্রত্যেকটা path-এ black node-এর সংখ্যা সমান** (সমান "black-height")।
5. **Leaf property:** প্রত্যেকটা leaf (NIL/null) **black**।

📝 **Practice questions (Basic) — প্র্যাকটিস প্রশ্ন:**
1. Red-Black tree-র পাঁচটা property-ই লেখো। [4] **[CT-linked — your item 1 verbatim]**
2. Red-Black tree-র root কি red হতে পারে? পরপর দুইটা red node থাকতে পারে? Property দিয়ে justify করো। [3]

### Intermediate Theory (ইন্টারমিডিয়েট থিওরি)
- **Insertion algorithm (outline, code ছাড়া):** BST-এর মতো insert করো, নতুন node-কে **red** রং দাও, তারপর repair করো:
  - Case 1: uncle red → **recolor** (parent আর uncle black, grandparent red, তারপর উপরের দিকে চালিয়ে যাও)।
  - Case 2: uncle black + triangle shape → parent-এ **rotate** করে line-টা সোজা করো।
  - Case 3: uncle black + line shape → **parent/grandparent recolor + grandparent-এ rotate**।
- নতুন red node শুধু red-red rule-টাই ভাঙতে পারে। Recolor করলে সমস্যাটা উপরে উঠে যায়; শেষে root-কে আবার black করে দিলেই শেষ (root property)।

📝 **Practice questions (Intermediate) — প্র্যাকটিস প্রশ্ন:**
1. Red-Black tree-র তিনটা insertion fix-up case (recolor vs rotate) কথায় বর্ণনা করো। [4]
2. নতুন insert করা node-কে সবসময় red রং কেন দেওয়া হয়? [3]

### Advanced Theory — AVL vs Red-Black (CT04 Q2 core) (AVL বনাম Red-Black)
- RB tree-তে balance **একটু ঢিলা**: height ≤ **2·log2(n+1)** (black-height h হলে মোট height সর্বোচ্চ 2h), যেখানে AVL-এ 1.44·log n। Search একটু slow, কিন্তু insertion-এ সাধারণত **কম rotation** — recoloring-কেই (structure বদলায় না) prefer করা হয়।
- Sorted input [10,20,30,40,50]-এর result: AVL-এ লাগে **2টা left rotation**; standard RB insertion-এও লাগে **2টা rotation + 1টা recoloring**। মানে এই 5টা key-তে দুইটা সমান! RB কম rotation নেয় শুধু লম্বা sequence-এ — যেমন 1…7: AVL 4টা, RB 3টা। *Conceptually, RB একটু search depth ছেড়ে দিয়ে update অনেক সস্তা করে।*
- Real-world use: C++ `map`/`set`, Java `TreeMap`, Linux scheduler-এ RB — যেখানে insertion/deletion বেশি।

📝 **Practice questions (Advanced) — প্র্যাকটিস প্রশ্ন:**
1. একটা empty Red-Black tree-তে 10, 20, 30, 40, 50 insert করো, প্রতিটা step-এর পর color দেখাও। তারপর একই sequence-এর AVL result-এর সাথে মোট structural rotation তুলনা করো, আর conceptually ব্যাখ্যা করো কেন একটা tree-তে কম structural change লাগে। **[CT04 Q2 full question]** [4]
2. n node-এর একটা Red-Black tree-র height সর্বোচ্চ 2·log2(n+1) কেন — prove বা explain করো। [4]
3. কখন Red-Black tree-র বদলে AVL tree নেবে, আর কখন উল্টোটা? [3]

### Math & Worked Examples (ম্যাথ ও worked example)
- Height bound: n ≥ 2^h − 1 যেখানে h = black-height → height ≤ 2 log2(n+1)। Worked: n = 15 → AVL height ≤ 1.44·log2(17) ≈ 5.8 → ≤5; RB ≤ 2·log2(16) = 8।
- Rotation count তুলনা (sorted input [10,20,30,40,50]): AVL 2টা rotation; RB 2টা rotation + 1টা recoloring (এখানে সমান; লম্বা sequence-এ RB কম নেয়, যেমন 1…7: AVL 4, RB 3)।

📝 **Practice questions (Math) — প্র্যাকটিস প্রশ্ন:**
1. একটা Red-Black tree-র black-height 3। সম্ভাব্য minimum আর maximum node সংখ্যা কত? Maximum height কত? [4]
2. 10, 20, 30 sequence-টা RB-তে পুরোপুরি insert করলে কয়টা recoloring আর কয়টা rotation হয় গুনো, আর structurally AVL-এর সাথে তুলনা করো। [4]

---
---

# BLOCK 4 (Day 4, Dec 11): GREEDY ALGORITHM, PRIM'S, KRUSKAL'S

## 4.1 Greedy Algorithm — your item 4

### Basic Theory (বেসিক থিওরি)
- **Definition:** এটা একটা algorithmic paradigm, যেটা solution টুকরো টুকরো করে বানায়। প্রতিটা step-এ সবসময় **locally optimal (সবচেয়ে "লোভী") option-টা** বেছে নেয়, এই আশায় যে শেষে global optimum পাওয়া যাবে।
- Correct হওয়ার জন্য দুইটা জিনিস লাগে: **greedy choice property** (local greedy pick করে করেই global optimum-এ পৌঁছানো যায়) আর **optimal substructure** (একটা optimal solution-এর ভেতরের subsolution-গুলোও optimal)।
- Classic example: coin change (সবচেয়ে বড় coin আগে নাও), activity/interval selection (যে compatible activity সবার আগে শেষ হয় সেটা নাও)।

📝 **Practice questions (Basic) — প্র্যাকটিস প্রশ্ন:**
1. Greedy algorithm define করো। Greedy choice property আর optimal substructure কী? [4]
2. Activity-selection-এর greedy rule বর্ণনা করো, আর earliest finishing time কেন optimal সেটা বলো। [4]

### Intermediate Theory (ইন্টারমিডিয়েট থিওরি)
- **Greedy vs Dynamic Programming:** greedy প্রতি step-এ একটা irrevocable choice নেয় (আর কখনো ফিরে দেখে না); DP সব choice explore করে আর overlapping subproblem-গুলো জোড়া দেয়।
- **Greedy কখন fail করে:** classic counterexample — coin {1, 3, 4} দিয়ে amount 6: greedy দেয় 4+1+1 = 3টা coin, কিন্তু optimum হলো 3+3 = 2টা coin। (0/1 knapsack-এ greedy-by-value/weight-ও fail করে।)
- কোন problem greedy দিয়ে solve হয় সেটা চেনা: matroid/greedy-choice proof দিয়ে।

📝 **Practice questions (Intermediate) — প্র্যাকটিস প্রশ্ন:**
1. 1, 3, 4 value-র coin দিয়ে দেখাও যে amount 6-এর জন্য greedy algorithm fail করে। DP কী দেয়? [4]
2. Greedy আর dynamic programming paradigm একটা করে example দিয়ে তুলনা করো। [4]

### Advanced Theory (অ্যাডভান্সড থিওরি)
- **Correctness proof sketch (greedy choice + induction):** দেখাও যে এমন একটা optimal solution আছে যেটা প্রথম greedy choice-টাই নেয়; তারপর বাকি অংশে induction।
- Greedy algorithm সাধারণত একটা **sorting step**-এর পরে চলে → মূল খরচ প্রায়ই O(n log n)।

📝 **Practice questions (Advanced) — প্র্যাকটিস প্রশ্ন:**
1. Earliest-finish activity selection যে optimal, তার একটা proof sketch দাও (exchange argument)। [4]

### Math & Worked Examples (ম্যাথ ও worked example)
- Activity selection: interval (1,3),(2,5),(4,7),(6,9),(8,10) → greedy বেছে নেয় (1,3),(4,7),(8,10) = **3টা activity**; sort step O(n log n)।

📝 **Practice questions (Math) — প্র্যাকটিস প্রশ্ন:**
1. Start/finish time সহ ছয়টা activity দেওয়া আছে। Greedy selection apply করো, আর কয়টা activity select হলো বলো। [4]

---

## 4.2 Prim's & Kruskal's (Minimum Spanning Tree) — your items 6, 3, 11.3

### Basic Theory (বেসিক থিওরি)
- **Spanning tree:** এমন একটা subgraph যেটায় **সব vertex** আছে, যেটা **connected আর acyclic**, আর যেটায় ঠিক **n−1টা edge**। **Minimum spanning tree (MST)**-তে মোট edge weight সবচেয়ে কম।
- **Prim's algorithm:** একটা starting vertex থেকে **একটাই tree** বড় করে। বারবার **এমন minimum-weight edge যোগ করে যেটা tree-র একটা vertex-কে tree-র বাইরের একটা vertex-এর সাথে জোড়ে** (cut property গ্যারান্টি দেয় এটা safe)।
- **Kruskal's algorithm:** **সব edge একসাথে (globally)** দেখে। সব edge weight অনুযায়ী sort করে; পরের সবচেয়ে হালকা edge-টা যোগ করে **যদি সেটা cycle না বানায়** (union-find দিয়ে check); n−1টা edge হয়ে গেলে থামে।

📝 **Practice questions (Basic) — প্র্যাকটিস প্রশ্ন:**
1. Spanning tree আর minimum spanning tree define করো। n vertex-এর graph-এর spanning tree-তে কয়টা edge থাকে? [3]
2. Prim's আর Kruskal's algorithm কীভাবে MST বড় করে, প্রত্যেকটা এক বাক্যে বলো। [4]

### Intermediate Theory (ইন্টারমিডিয়েট থিওরি)
- দুইটাই **greedy**, আর দুইটাই **cut property** দিয়ে correct: এখন পর্যন্ত বানানো set-কে respect করে এমন যেকোনো cut-এর উপর দিয়ে যাওয়া সবচেয়ে হালকা edge কোনো না কোনো MST-তে থাকে।
- Prim-এর জন্য connected graph লাগে (একটা tree দেয়); disconnected graph-এ Kruskal নিজে থেকেই একটা **minimum spanning forest** দেয়।
- Prim frontier edge-গুলোর জন্য **priority queue** ব্যবহার করে; Kruskal cycle detect করতে **union-find (disjoint sets)** ব্যবহার করে।

📝 **Practice questions (Intermediate) — প্র্যাকটিস প্রশ্ন:**
1. Cut property ব্যাখ্যা করো, আর এটা কীভাবে Prim's আর Kruskal's দুইটারই greedy choice justify করে সেটা বলো। [4]
2. Disconnected graph-এ Kruskal's algorithm কী output দেয়? কেন? [3]
3. দেওয়া ছোট একটা weighted graph-এ Kruskal's চালাও; যে order-এ edge accept হলো সেটা list করো আর MST weight বলো। [4]

### Advanced Theory (অ্যাডভান্সড থিওরি)
- **Complexity:** binary heap সহ Prim = **O(E log V)** (sparse graph, adjacency list-এ ভালো); Kruskal = **O(E log E)**, যেখানে sorting-ই মূল খরচ; union by rank + path compression দিলে union-find অংশটা প্রায় O(E α(V)) ≈ O(E)।
- **কোনটা নেবে:** dense graph / adjacency matrix → Prim; sparse graph / edge-list দেওয়া থাকলে → Kruskal। MST weight সবসময় একই হবে, তবে সমান weight-এর edge থাকলে tree আলাদা হতে পারে।

📝 **Practice questions (Advanced) — প্র্যাকটিস প্রশ্ন:**
1. Sparse আর dense graph-এর জন্য Prim's আর Kruskal's-এর time complexity তুলনা করো। 10,000 vertex আর 12,000 edge-এর graph-এ কোনটা নেবে? [4]
2. একই graph-এ Prim's আর Kruskal's কি আলাদা MST দিতে পারে? কোন condition-এ? [3]

### Math & Worked Examples (ম্যাথ ও worked example)
- Worked example (typical 4-mark প্রশ্ন): vertex A–E, edge AB=4, AC=2, BC=1, BD=5, CD=8, DE=1, CE=4 → Kruskal-এ weight অনুযায়ী order:
  - BC(1) accept, DE(1) accept, AC(2) accept।
  - AB(4) **reject (cycle A–C–B)** — A আর B আগেই C দিয়ে connected।
  - CE(4) accept → এখন 4টা edge, তাই থামো (BD(5), CD(8) আর দেখার দরকার নেই)।
  - MST = {BC, DE, AC, CE}, weight = 1+1+2+4 = 8।
- MST edge count check: 5টা vertex → 4টা edge ✓।

📝 **Practice questions (Math) — প্র্যাকটিস প্রশ্ন:**
1. দেওয়া edge weight-এর একটা graph-এ Prim's (vertex A থেকে) আর Kruskal's দুইটাই চালাও; দেখাও যে দুই MST-এর weight সমান। [4]
2. একটা connected weighted graph-এ 7টা vertex আর 12টা edge। এর MST-তে কয়টা edge থাকবে, আর প্রতিটা algorithm-এর running time big-O কত? [4]

---
---

# BLOCK 5 (Day 5, Dec 12): DIJKSTRA & HUFFMAN + REVISION

## 5.1 Dijkstra's Algorithm — your item 5

### Basic Theory (বেসিক থিওরি)
- **Non-negative edge weight** আছে এমন graph-এর জন্য single-source **shortest path** algorithm।
- **Greedy:** finalized vertex-গুলোর একটা set রাখে; বারবার সবচেয়ে কাছের unfinalized vertex দিয়ে distance-গুলো **relax** (improve) করে।
- **Edge (u,v)-এর relaxation:** যদি dist[u] + w(u,v) < dist[v] হয়, তাহলে dist[v] update করো।

📝 **Practice questions (Basic) — প্র্যাকটিস প্রশ্ন:**
1. Dijkstra's algorithm কোন problem solve করে? এর weight restriction কী? [3]
2. একটা example দিয়ে edge relaxation define করো। [3]

### Intermediate Theory (ইন্টারমিডিয়েট থিওরি)
- **Negative weight থাকলে Dijkstra কেন fail করে:** একবার finalize হয়ে যাওয়া (greedily settle করা) vertex-কে পরে negative edge দিয়ে আরও ছোট করা যেতে পারে, কিন্তু Dijkstra আর কখনো সেই vertex-এ ফিরে যায় না। (Negative weight-এর জন্য Bellman-Ford।)
- প্রতি step-এ ঠিক একটা vertex finalize হয় → V round; binary heap দিলে প্রতি round-এ O(log V) → **O((V+E) log V)** ≈ O(E log V)।
- BFS-এর মতো না, এটা **weighted** graph-এ কাজ করে; সব weight 1 হলে BFS হলো এরই special case।

📝 **Practice questions (Intermediate) — প্র্যাকটিস প্রশ্ন:**
1. Negative edge থাকলে Dijkstra যে fail করে, তার একটা ছোট counterexample দাও। [4]
2. Dijkstra's algorithm আর BFS তুলনা করো। কখন দুইটা equivalent? [4]

### Advanced Theory (অ্যাডভান্সড থিওরি)
- Correctness আসে greedy choice + induction থেকে: সবচেয়ে ছোট tentative distance-এর unfinalized vertex-কে পরে আর improve করা যায় না (non-negativity নিশ্চিত করে যে পরের কোনো path ছোট হবে না)।
- Variants: Fibonacci heap দিলে O(E + V log V); A* হলো Dijkstra + heuristic।

📝 **Practice questions (Advanced) — প্র্যাকটিস প্রশ্ন:**
1. "একবার কোনো vertex finalize হলে তার distance optimal" — এই invariant-টা ব্যাখ্যা করো, আর এর জন্য non-negative weight কেন জরুরি বলো। [4]

### Math & Worked Examples (ম্যাথ ও worked example)
- Worked 4-mark example: source A; edge AB=1, AC=4, BC=2, CD=1, BD=5।
  - A finalize (0)। Relax: B=1, C=4।
  - B finalize (1)। C দিয়ে relax: C = min(4, 1+2)=3।
  - C finalize (3)। D relax: D = 3+1 = 4 (B দিয়ে গেলে: 1+5=6)।
  - D finalize (4)। Distance: A=0, B=1, C=3, D=4 ✓
- গণনা: V=4 → 4টা finalization round, E=5টা edge প্রতিটা একবার করে relax → মোট ~9টা relaxation check।

📝 **Practice questions (Math) — প্র্যাকটিস প্রশ্ন:**
1. দেওয়া 5-vertex weighted graph-এ vertex A থেকে Dijkstra's চালাও; প্রতিটা finalization-এর পর distance-গুলো table করে দেখাও। [4]

---

## 5.2 Huffman Coding — your item 7

### Basic Theory (বেসিক থিওরি)
- **Variable-length prefix coding:** যে character বেশি আসে সে ছোট code পায়, যেটা কম আসে সে লম্বা code পায়; **কোনো code অন্য কোনো code-এর prefix না** (prefix property → decoding-এ কোনো confusion নেই)।
- **Huffman-এর greedy idea:** বারবার **সবচেয়ে কম frequency-র দুইটা node merge করো** একটা নতুন internal node-এ, যার frequency ওদের যোগফল; যে binary tree তৈরি হয় সেটাই code ঠিক করে (left edge = 0, right = 1)।

📝 **Practice questions (Basic) — প্র্যাকটিস প্রশ্ন:**
1. Prefix code কী? Decoding-এর জন্য prefix property কেন দরকার? [3]
2. Coding tree বানানোর জন্য Huffman-এর greedy rule-টা লেখো। [3]

### Intermediate Theory (ইন্টারমিডিয়েট থিওরি)
- **Algorithm steps:** প্রতিটা symbol-এর জন্য তার frequency সহ একটা করে leaf node বানাও; সবগুলো একটা min-priority queue-তে ঢোকাও; বারবার দুইটা minimum বের করো, merge করো, আবার ঢোকাও; একটা node বাকি থাকলে সেটাই root।
- একটা code-এর cost = **Σ frequency × code-length** = weighted external path length; Huffman এটাকে minimize করে।
- Encoding: root→symbol পর্যন্ত হাঁটো আর 0/1 লিখে রাখো। Decoding: bit পড়তে পড়তে tree ধরে হাঁটো।

📝 **Practice questions (Intermediate) — প্র্যাকটিস প্রশ্ন:**
1. Character frequency দেওয়া আছে; step by step Huffman tree বানাও আর code table দাও। [4]
2. দেওয়া Huffman tree দিয়ে bitstring 011010 decode করো। [3]

### Advanced Theory (অ্যাডভান্সড থিওরি)
- **Optimality:** যেকোনো দুইটা symbol-এর depth exchange করলে (যেখানে গভীরেরটা বেশি frequent) cost কখনো কমে না → greedy merge order-ই minimum-cost tree দেয়।
- Fixed-length-এর তুলনায় compression ratio: fixed length-এ প্রতি symbol-এ ⌈log2 k⌉ bit লাগে; frequency skewed (অসমান) হলে Huffman একে হারিয়ে দেয়।

📝 **Practice questions (Advanced) — প্র্যাকটিস প্রশ্ন:**
1. Intuitively (exchange argument দিয়ে) ব্যাখ্যা করো, সবচেয়ে কম frequent দুইটা node আগে merge করা কেন optimal। [4]

### Math & Worked Examples (ম্যাথ ও worked example)
- Frequency a:5, b:9, c:12, d:13, e:16, f:45 → merge: (5+9)=14 → 12+13=25 → 14+16=30 → 25+30=55 → 45+55=100। Weighted path length = 100টা symbol-এর জন্য **224 bits**, যেখানে fixed-length-এ 3×100 = 300 bits → **25% saving**।
- Internal node = symbol − 1 = 5; tree-তে মোট node = 2n − 1।

📝 **Practice questions (Math) — প্র্যাকটিস প্রশ্ন:**
1. দেওয়া frequency table-এর জন্য Huffman coding দিয়ে মোট encoded bit হিসাব করো, আর fixed-length coding-এর সাথে তুলনা করো। [4]

---

## 🏁 Final-Check Checklist (day 5 evening)
- [ ] Graph আর tree-র পার্থক্য মুখস্থ থেকে বলতে পারি (CT03 Q1)
- [ ] যেকোনো ছোট tree-র BF বের করে rotation case-এর নাম বলতে পারি (CT04 Q1)
- [ ] Sorted input AVL আর RB-তে insert করে rotation তুলনা করতে পারি (CT04 Q2)
- [ ] Skewed BST-এর preorder কেন input order-এর সমান, ব্যাখ্যা করতে পারি (CT04 Q3)
- [ ] ছোট একটা weighted graph-এ হাতে Prim/Kruskal/Dijkstra চালাতে পারি
- [ ] RB-এর 5টা property গড়গড় করে বলতে পারি আর একটা ছোট Huffman tree বানাতে পারি
