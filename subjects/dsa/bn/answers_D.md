## D1
**Heap** হলো এমন একটা **complete binary tree** যেটা **heap property** মেনে চলে।
- **Max heap:** প্রতিটা parent তার children-এর ≥, তাই root-এ থাকে **সবচেয়ে বড়** key।
- **Min heap:** প্রতিটা parent তার children-এর ≤, তাই root-এ থাকে **সবচেয়ে ছোট** key।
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
| Order শুধু parent ↔ child-এর মধ্যে | প্রতিটা node-এ left < root < right |
| সবসময় complete, height ⌊log₂ n⌋ | Skewed হতে পারে, height সর্বোচ্চ n − 1 |
| Min/max পাওয়া যায় O(1)-এ | কোনো key search করতে O(h) লাগে |
| যেকোনো key search করতে O(n) লাগে | In-order দিলে sorted output আসে |
| Priority queue আর heap sort-এ use হয় | Searching আর sorted data-র জন্য use হয় |

## D2
**Insertion** (শেষে add করো, তারপর **child > parent যতক্ষণ, ততক্ষণ উপরে swap করো**):

| Insert | Swaps (heapify-up) | Array after |
|---|---|---|
| 35 | নেই | [35] |
| 33 | নেই (33 < 35) | [35, 33] |
| 42 | 42 ↔ 35 | [42, 33, 35] |
| 10 | নেই | [42, 33, 35, 10] |
| 14 | নেই | [42, 33, 35, 10, 14] |
| 19 | নেই | [42, 33, 35, 10, 14, 19] |
| 27 | নেই | [42, 33, 35, 10, 14, 19, 27] |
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
**Root (44) delete:** শেষ element (10)-কে root-এ আনো → [10, 42, 35, 33, 14, 19, 27]। তারপর heapify-down:
- 10 vs children 42, 35 → **42**-এর সাথে swap → [42, 10, 35, 33, 14, 19, 27]
- 10 vs children 33, 14 → **33**-এর সাথে swap → [42, 33, 35, 10, 14, 19, 27] ✓
```
              42
            /    \
          33      35
         /  \    /  \
       10   14  19   27
```

## D3
Array [9, 4, 7, 1, 8, 2], n = 6। শেষ internal node = index ⌊6/2⌋ − 1 = **2**। Index 2 থেকে 0 পর্যন্ত heapify-down করো, প্রতিবার **ছোট** child-এর সাথে swap:

| Step | Node (index) | Action | Array |
|---|---|---|---|
| start | | | [9, 4, 7, 1, 8, 2] |
| 1 | 7 (i = 2) | child 2 ছোট → swap 7 ↔ 2 | [9, 4, 2, 1, 8, 7] |
| 2 | 4 (i = 1) | children 1, 8 → swap 4 ↔ 1 | [9, 1, 2, 4, 8, 7] |
| 3 | 9 (i = 0) | children 1, 2 → swap 9 ↔ 1 | [1, 9, 2, 4, 8, 7] |
| | 9 (এখন i = 1) | children 4, 8 → swap 9 ↔ 4 | **[1, 4, 2, 9, 8, 7]** |

```
          1
        /   \
       4     2
      / \   /
     9   8 7
```
Check: 1 ≤ 4, 2 · 4 ≤ 9, 8 · 2 ≤ 7 ✓। এটা একটা valid min heap।

## D4
**Step 1: [12, 11, 13, 5, 6, 7] থেকে max heap build করো** (i = 2, 1, 0 heapify):
- i = 2 (13): child 7, কোনো change নেই। i = 1 (11): children 5, 6, কোনো change নেই।
- i = 0 (12): children 11, 13 → swap 12 ↔ 13 → **[13, 11, 12, 5, 6, 7]**

**Step 2: বারবার root-কে heap-এর শেষ element-এর সাথে swap করো, heap ছোট করো, তারপর root heapify করো** (| এর পরের অংশটা sorted):

| Pass | Swap | After heapify |
|---|---|---|
| 1 | 13 ↔ 7 | [12, 11, 7, 5, 6 \| 13] |
| 2 | 12 ↔ 6 | [11, 6, 7, 5 \| 12, 13] |
| 3 | 11 ↔ 5 | [7, 6, 5 \| 11, 12, 13] |
| 4 | 7 ↔ 5 | [6, 5 \| 7, 11, 12, 13] |
| 5 | 6 ↔ 5 | [5 \| 6, 7, 11, 12, 13] |

**Sorted: [5, 6, 7, 11, 12, 13]।** Time O(n log n), in-place।

## D5
X = AGGTAB (rows, m = 6), Y = GXTXAYB (columns, n = 7)। Rule: character match করলে → **↖ diagonal + 1**; না করলে **↑ up আর ← left-এর max** নাও (tie হলে ↑)।

| | | **G** | **X** | **T** | **X** | **A** | **Y** | **B** |
|---|---|---|---|---|---|---|---|---|
| | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **A** | 0 | ↑0 | ↑0 | ↑0 | ↑0 | ↖1 | ←1 | ←1 |
| **G** | 0 | **↖1** | ←1 | ←1 | ←1 | ↑1 | ↑1 | ↑1 |
| **G** | 0 | ↖1 | ↑1 | ↑1 | ↑1 | ↑1 | ↑1 | ↑1 |
| **T** | 0 | ↑1 | ↑1 | **↖2** | ←2 | ←2 | ←2 | ←2 |
| **A** | 0 | ↑1 | ↑1 | ↑2 | ↑2 | **↖3** | ←3 | ←3 |
| **B** | 0 | ↑1 | ↑1 | ↑2 | ↑2 | ↑3 | ↑3 | **↖4** |

**LCS length = c[6][7] = 4।**
**Traceback** bottom-right থেকে: B ↖ (**B** নাও) → up/left হয়ে A ↖ (**A** নাও) → T ↖ (**T** নাও) → G ↖ (**G** নাও)। Bold cell-গুলোই match।
উল্টো করে পড়লে: **LCS = "GTAB"** ✓ (check: G-T-A-B ক্রম অনুযায়ী AGGTAB আর GXTXAYB দুটোতেই আছে)।

## D6
- **Subsequence:** character-গুলো **order ঠিক থাকে, কিন্তু পাশাপাশি হওয়া লাগে না** ("ABCDE"-তে "ACE")। **Substring:** character-গুলো **contiguous** হতে হবে ("ABCDE"-তে "BCD")।
- **Recurrence:** i = 0 বা j = 0 হলে c[i][j] = 0। xᵢ = yⱼ হলে c[i][j] = c[i−1][j−1] + 1। নাহলে c[i][j] = max(c[i−1][j], c[i][j−1])।
- **কেন DP:** LCS-এর **optimal substructure** আছে (ছোট prefix-গুলোর answer দিয়ে বড় answer বানানো যায়) আর **overlapping subproblems** আছে (সাধারণ recursion একই (i, j) বারবার solve করে)। DP প্রতিটা (i, j) **একবারই** solve করে table-এ store করে রাখে।
- **Complexity:** brute force 2ᵐ টা subsequence check করে, যেটা **exponential**। DP-তে লাগে **O(m × n) time আর space**।

## D7
একটা connected graph-এর **spanning tree** হলো এমন একটা subgraph যেটাতে **সব vertex** আছে, যেটা **connected**, যেটাতে **কোনো cycle নেই**, আর যেটার **n − 1 টা edge** আছে।
**K₄-এর spanning tree-র সংখ্যা:** Cayley's formula nⁿ⁻² = 4² = **16**।
এদের মধ্যে দুটো (প্রতিটায় 4 − 1 = 3 টা edge):
```
 Star at A:          Path A-B-C-D:
  A ── B              A ── B
  │ \                      │
  │   \                    │
  D     C             D ── C
 edges AB, AC, AD     edges AB, BC, CD
```
*(একটা connected graph-এর BFS tree আর DFS tree-ও spanning tree।)*

## D8
Frequencies: nl 1, s 3, t 4, a 10, i 12, sp 13, e 15 (total 58)। সবসময় সবচেয়ে ছোট দুটোকে merge করো:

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

**Huffman total = 146 bits।** Fixed length: 7 টা character-এর জন্য প্রতিটায় 3 bits লাগে → 58 × 3 = **174 bits**। Huffman 28 bits বাঁচায় (প্রায় 16%)।
*(Tie-breaking আলাদা হলে codes আলাদা হতে পারে, কিন্তু total সবসময় 146-ই থাকবে।)*

## D9
50, 30, 70, 20, 40, 60, 80 insert করো:
```
            50
          /    \
        30      70
       /  \    /  \
     20   40  60   80
```
**20 delete: leaf case।** শুধু remove করে দাও।
```
            50
          /    \
        30      70
          \    /  \
          40  60   80
```
**30 delete: one-child case।** 30-কে তার একমাত্র child 40 দিয়ে replace করো।
```
            50
          /    \
        40      70
               /  \
              60   80
```
**50 delete: two-children case।** এটাকে তার **in-order successor** (right subtree-এর সবচেয়ে ছোট key) = **60** দিয়ে replace করো, তারপর পুরনো 60-টা মুছে দাও।
```
            60
          /    \
        40      70
                  \
                   80
```
In-order check: 40, 60, 70, 80, এখনও sorted ✓।
