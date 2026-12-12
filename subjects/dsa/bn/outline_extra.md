# BLOCK 6 (Teacher's list, added Dec 12): HEAP & LCS

## 6.1 Heap — Min Heap & Max Heap

### Basic Theory (বেসিক থিওরি)
- **Heap:** একটা **complete binary tree** যেটা **heap property** মেনে চলে।
- **Max heap:** প্রতিটি parent তার children-এর চেয়ে **≥**, তাই **root-এ থাকে সবচেয়ে বড় value (maximum)**।
- **Min heap:** প্রতিটি parent তার children-এর চেয়ে **≤**, তাই **root-এ থাকে সবচেয়ে ছোট value (minimum)**।
- **Complete binary tree:** শেষ level ছাড়া বাকি সব level পুরো ভরা থাকে, আর শেষ level ভরা হয় **বাম থেকে ডানে**। এই কারণেই heap কোনো gap ছাড়া একদম ঠিকঠাক একটা **array**-তে বসে যায়।
- **Array representation (0-based):** index i-এর node-এর জন্য left child = **2i + 1**, right child = **2i + 2**, parent = **⌊(i − 1) / 2⌋**। (1-based হলে: children 2i আর 2i + 1, parent ⌊i/2⌋।)

📝 **Practice questions (Basic) — প্র্যাকটিস প্রশ্ন:**
1. Heap-এর সংজ্ঞা দাও। একটা করে example দিয়ে min heap আর max heap-এর পার্থক্য দেখাও। [4]
2. Heap-কে কেন complete binary tree হতেই হবে? Heap কীভাবে array-তে store করা হয়? [3]

### Intermediate Theory (ইন্টারমিডিয়েট থিওরি)
- **Insertion (heapify-up / sift-up):** নতুন key-টা **পরের খালি position-এ** (array-এর শেষে) বসাও। যতক্ষণ সে তার parent-এর সাথে heap property ভাঙছে, ততক্ষণ **parent-এর সাথে swap করো**। Cost: **O(log n)**।
- **Root-এর deletion (heapify-down / sift-down):** root সরিয়ে দাও, **শেষ element-টাকে root-এ নিয়ে আসো**। তারপর order ঠিক না হওয়া পর্যন্ত বারবার **বড় child-এর সাথে** (max heap) বা **ছোট child-এর সাথে** (min heap) swap করো। Cost: **O(log n)**।
- **Find max (max heap) / find min (min heap):** শুধু root পড়লেই হলো, **O(1)**।
- **Heap vs BST:**

| Heap | BST |
|---|---|
| Order শুধু **parent আর child-এর মধ্যে** | **প্রতিটি** node-এ Left < root < right |
| সবসময় **complete**, তাই height = ⌊log₂ n⌋ | Skewed হয়ে যেতে পারে (height n − 1 পর্যন্ত) |
| Min/max **O(1)**-এ | Min/max O(h)-এ |
| যেকোনো key search করা **O(n)** | Search হলো O(h) |
| **Priority queue** আর heap sort-এ ব্যবহার হয় | Sorted data আর searching-এ ব্যবহার হয় |

📝 **Practice questions (Intermediate) — প্র্যাকটিস প্রশ্ন:**
1. একটা খালি max heap-এ 35, 33, 42, 10, 14, 19, 27, 44 insert করো, প্রতিটি swap দেখিয়ে। [5]
2. তোমার heap থেকে root delete করো আর heap কীভাবে আবার ঠিক হয় দেখাও। [3]
3. Heap আর binary search tree-এর তুলনা করো। [4]

### Advanced Theory (অ্যাডভান্সড থিওরি)
- **Build heap (bottom-up heapify):** একটা array-কে heap বানাতে index **⌊n/2⌋ − 1 থেকে 0 পর্যন্ত** (নিচে নামতে নামতে) প্রতিটি internal node-এ heapify-down call করো। মোট cost **O(n)**, যেটা n বার আলাদা insertion (O(n log n))-এর চেয়ে ভালো।
- **Heap sort:** (1) একটা max heap build করো; (2) **root (max)-কে শেষ element-এর সাথে swap করো**, heap-এর size এক কমাও, আর নতুন root-এ heapify-down করো; (3) repeat করো। Time সব case-এ **O(n log n)**, **in-place** (O(1) extra space), **stable না**।
- **Priority queue:** priority queue implement করার standard উপায় হলো heap। **Dijkstra's**, **Prim's** আর **Huffman coding** — সবাই সবচেয়ে ছোট item দ্রুত বের করতে **min heap** ব্যবহার করে।

📝 **Practice questions (Advanced) — প্র্যাকটিস প্রশ্ন:**
1. Bottom-up heapify দিয়ে array [9, 4, 7, 1, 8, 2] থেকে একটা min heap build করো। [4]
2. Heap sort দিয়ে [12, 11, 13, 5, 6, 7] sort করো, প্রতিটি step-এর পর array দেখিয়ে। [5]
3. Bottom-up heap build করা কেন O(n), অথচ একটা একটা করে insert করলে কেন O(n log n)? [3]

### Math & Worked Examples (ম্যাথ ও সমাধান করা উদাহরণ)
- n টা node-এর heap-এর height = **⌊log₂ n⌋**। Example: n = 10 → height 3।
- Height h-এর একটা heap-এ node থাকে **2ʰ** থেকে **2ʰ⁺¹ − 1**-এর মধ্যে। Leaves = **⌈n/2⌉**। Internal nodes = ⌊n/2⌋।
- Array [44, 42, 35, 33, 14, 19, 27, 10]-এ index 1 (42)-এর children আছে index 3 আর 4-এ, যেখানে আছে 33 আর 14। Index 7 (10)-এর parent হলো index ⌊6/2⌋ = 3, যেখানে আছে 33।

📝 **Practice questions (Math) — প্র্যাকটিস প্রশ্ন:**
1. একটা heap-এ 100 টা element আছে। এর height কত, আর leaves কয়টা? [3]
2. একটা 0-based heap array-তে index 6-এর children আর parent-এর index কত? [2]

---

## 6.2 Longest Common Subsequence (LCS)

### Basic Theory (বেসিক থিওরি)
- **Subsequence:** বাকি character-গুলোর **ক্রম ঠিক রেখে শূন্য বা তার বেশি character বাদ দিয়ে** যে sequence পাওয়া যায়। Character-গুলোর পাশাপাশি থাকার **দরকার নেই**। "ABCDE"-এর জন্য "ACE" একটা subsequence; "AEC" না।
- **Substring:** character-গুলোকে **অবশ্যই পাশাপাশি (contiguous) থাকতে হবে**। "BCD" হলো "ABCDE"-এর substring, কিন্তু "ACE" না।
- **Common subsequence:** এমন subsequence যেটা **দুইটা** string-এরই subsequence। **LCS:** এরকম subsequence-এর মধ্যে **সবচেয়ে লম্বাটা**। (একাধিক LCS থাকতে পারে, সবগুলোর length একই।)
- *Example:* X = ABCBDAB, Y = BDCABA → LCS length **4**, যেমন **BCBA** (BDAB, BCAB-ও হয়)।

📝 **Practice questions (Basic) — প্র্যাকটিস প্রশ্ন:**
1. Subsequence আর LCS-এর সংজ্ঞা দাও। Subsequence আর substring-এর পার্থক্য কী? [3]
2. "ABCB" আর "BDCAB"-এর একটা LCS দাও। [2]

### Intermediate Theory — the DP solution (DP দিয়ে সমাধান)
- ধরো **c[i][j]** = X-এর প্রথম i টা character আর Y-এর প্রথম j টা character-এর LCS-এর length।
- **Recurrence:**
  - c[i][j] = **0** যদি i = 0 বা j = 0 হয়
  - c[i][j] = **c[i−1][j−1] + 1** যদি **xᵢ = yⱼ** হয় (character match করলে → **↖ diagonal**)
  - c[i][j] = **max(c[i−1][j], c[i][j−1])** যদি xᵢ ≠ yⱼ হয় (**↑ up** আর **← left**-এর মধ্যে যেটা বড় সেটা নাও)
- **Table fill করা:** (m+1) × (n+1) টা cell নাও। Row 0 আর column 0 সব 0। Row by row, বাম থেকে ডানে fill করো। Answer হলো **c[m][n]** (একদম নিচের-ডানের cell)।
- **Traceback (আসল string-টা বের করতে):** c[m][n] থেকে শুরু করো। **↖** হলে ওই character-টা নাও আর diagonal-এ যাও; **↑** হলে উপরে যাও; **←** হলে বামে যাও। Row 0 বা column 0-তে পৌঁছালে থামো। জমানো character-গুলো **উল্টো দিক থেকে (reverse-এ)** পড়ো।

📝 **Practice questions (Intermediate) — প্র্যাকটিস প্রশ্ন:**
1. LCS-এর recurrence লেখো আর প্রতিটি case ব্যাখ্যা করো। [3]
2. Dynamic programming দিয়ে X = "AGGTAB" আর Y = "GXTXAYB"-এর LCS বের করো। পুরো table আর traceback দেখাও। [6]

### Advanced Theory (অ্যাডভান্সড থিওরি)
- **কেন dynamic programming?** LCS-এ **optimal substructure** আছে (prefix-গুলোর LCS থেকেই পুরো string-এর LCS তৈরি হয়), আর **overlapping subproblems** আছে (সাধারণ recursion একই c[i][j] বহুবার solve করে)।
- **Brute force:** X-এর সব **2ᵐ** টা subsequence Y-এর সাথে check করা → exponential, **O(n · 2ᵐ)**। সাধারণ recursion-ও exponential।
- **DP:** **O(m × n) time** আর **O(m × n) space**। শুধু length লাগলে, দুইটা row রেখে space কমিয়ে **O(min(m, n))** করা যায়।
- **Applications:** `diff` tool আর Git (file-এর version compare করা), **DNA / protein sequence alignment**, plagiarism detection, spell checker।

📝 **Practice questions (Advanced) — প্র্যাকটিস প্রশ্ন:**
1. Brute-force LCS কেন exponential, আর DP কীভাবে এটাকে O(mn)-এ নামিয়ে আনে? [4]
2. LCS-এর দুইটা বাস্তব application দাও। [2]

### Math & Worked Examples (ম্যাথ ও সমাধান করা উদাহরণ)
- m আর n length-এর string-এর জন্য table size = (m + 1) × (n + 1)। Example: length 6 আর 7 → 7 × 8 = 56 টা cell।
- m = 20 হলে brute force → 2²⁰ ≈ **1 million** subsequence। m = n = 20 হলে DP → 20 × 20 = **400** টা cell।
- LCS length সবসময় ≤ min(m, n)।

📝 **Practice questions (Math) — প্র্যাকটিস প্রশ্ন:**
1. দুইটা string-এর length 8 আর 10। DP table-এ কয়টা cell, আর time complexity কত? [2]
2. 5 আর 9 length-এর string-এর LCS length সর্বোচ্চ কত হতে পারে? [1]

---

## 🏁 Final-Check Checklist (teacher's list)
- [ ] Min heap আর max heap দুইটাতেই insert আর delete করতে পারি, প্রতিটি swap দেখিয়ে
- [ ] Bottom-up heap build করতে পারি আর 6 টা number-এ heap sort চালাতে পারি
- [ ] পুরো LCS table fill করতে, traceback করতে আর recurrence লিখতে পারি (5–6 marks)
- [ ] BST থেকে 3 টা case-এই delete করতে পারি (leaf, one child, two children)
- [ ] Spanning tree বের করতে পারি আর ছোট একটা graph-এ Prim আর Kruskal চালাতে পারি
