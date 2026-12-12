# BLOCK 6 (Teacher's list, added Dec 12): HEAP & LCS

## 6.1 Heap — Min Heap & Max Heap

### Basic Theory
- **Heap:** a **complete binary tree** that satisfies the **heap property**.
- **Max heap:** every parent is **≥** its children, so the **root holds the maximum**.
- **Min heap:** every parent is **≤** its children, so the **root holds the minimum**.
- **Complete binary tree:** every level is full except possibly the last, which is filled **from left to right**. That is why a heap fits perfectly in an **array** with no gaps.
- **Array representation (0-based):** for the node at index i, left child = **2i + 1**, right child = **2i + 2**, parent = **⌊(i − 1) / 2⌋**. (1-based: children 2i and 2i + 1, parent ⌊i/2⌋.)

📝 **Practice questions (Basic):**
1. Define heap. Distinguish between a min heap and a max heap with one example each. [4]
2. Why must a heap be a complete binary tree? How is a heap stored in an array? [3]

### Intermediate Theory
- **Insertion (heapify-up / sift-up):** put the new key in the **next free position** (the end of the array). While it breaks the heap property with its parent, **swap it with the parent**. Cost: **O(log n)**.
- **Deletion of the root (heapify-down / sift-down):** remove the root, **move the last element to the root**, then repeatedly **swap it with the larger child** (max heap) or the **smaller child** (min heap) until the order is correct. Cost: **O(log n)**.
- **Find max (max heap) / find min (min heap):** just read the root, **O(1)**.
- **Heap vs BST:**

| Heap | BST |
|---|---|
| Order only between **parent and child** | Left < root < right at **every** node |
| Always **complete**, so height = ⌊log₂ n⌋ | Can become skewed (height up to n − 1) |
| Min/max in **O(1)** | Min/max in O(h) |
| Searching for any key is **O(n)** | Search is O(h) |
| Used for **priority queues** and heap sort | Used for sorted data, searching |

📝 **Practice questions (Intermediate):**
1. Insert 35, 33, 42, 10, 14, 19, 27, 44 into an empty max heap, showing every swap. [5]
2. Delete the root from your heap and show how the heap is restored. [3]
3. Compare a heap and a binary search tree. [4]

### Advanced Theory
- **Build heap (bottom-up heapify):** to turn an array into a heap, call heapify-down on every internal node from index **⌊n/2⌋ − 1 down to 0**. Total cost is **O(n)**, which beats n separate insertions (O(n log n)).
- **Heap sort:** (1) build a max heap; (2) **swap the root (max) with the last element**, shrink the heap by one, and heapify-down the new root; (3) repeat. Time **O(n log n)** in every case, **in-place** (O(1) extra space), **not stable**.
- **Priority queue:** a heap is the standard priority-queue implementation. **Dijkstra's**, **Prim's** and **Huffman coding** all use a **min heap** to pick the smallest item quickly.

📝 **Practice questions (Advanced):**
1. Build a min heap from the array [9, 4, 7, 1, 8, 2] using bottom-up heapify. [4]
2. Sort [12, 11, 13, 5, 6, 7] using heap sort, showing the array after each step. [5]
3. Why is building a heap bottom-up O(n), while inserting one by one is O(n log n)? [3]

### Math & Worked Examples
- Height of a heap with n nodes = **⌊log₂ n⌋**. Example: n = 10 → height 3.
- A heap of height h has between **2ʰ** and **2ʰ⁺¹ − 1** nodes. Leaves = **⌈n/2⌉**. Internal nodes = ⌊n/2⌋.
- In the array [44, 42, 35, 33, 14, 19, 27, 10], the children of index 1 (42) are at indices 3 and 4, which hold 33 and 14. The parent of index 7 (10) is index ⌊6/2⌋ = 3, which holds 33.

📝 **Practice questions (Math):**
1. A heap has 100 elements. What is its height, and how many leaves does it have? [3]
2. In a 0-based heap array, what are the indices of the children and the parent of index 6? [2]

---

## 6.2 Longest Common Subsequence (LCS)

### Basic Theory
- **Subsequence:** a sequence obtained by **deleting zero or more characters without changing the order** of the rest. The characters do **not** have to be next to each other. For "ABCDE", "ACE" is a subsequence; "AEC" is not.
- **Substring:** characters that **must be contiguous**. "BCD" is a substring of "ABCDE", but "ACE" is not.
- **Common subsequence:** a subsequence of **both** strings. **LCS:** the **longest** such subsequence. (There can be more than one LCS, all of the same length.)
- *Example:* X = ABCBDAB, Y = BDCABA → LCS length **4**, e.g. **BCBA** (also BDAB, BCAB).

📝 **Practice questions (Basic):**
1. Define subsequence and LCS. How is a subsequence different from a substring? [3]
2. Give one LCS of "ABCB" and "BDCAB". [2]

### Intermediate Theory — the DP solution
- Let **c[i][j]** = the length of the LCS of the first i characters of X and the first j characters of Y.
- **Recurrence:**
  - c[i][j] = **0** if i = 0 or j = 0
  - c[i][j] = **c[i−1][j−1] + 1** if **xᵢ = yⱼ** (characters match → **↖ diagonal**)
  - c[i][j] = **max(c[i−1][j], c[i][j−1])** if xᵢ ≠ yⱼ (take the larger of **↑ up** or **← left**)
- **Filling the table:** use (m+1) × (n+1) cells. Row 0 and column 0 are all 0. Fill row by row, left to right. The answer is **c[m][n]** (bottom-right cell).
- **Traceback (to get the actual string):** start at c[m][n]. On **↖**, take that character and move diagonally; on **↑**, move up; on **←**, move left. Stop at row 0 or column 0. Read the collected characters **in reverse**.

📝 **Practice questions (Intermediate):**
1. Write the recurrence for LCS and explain each case. [3]
2. Find the LCS of X = "AGGTAB" and Y = "GXTXAYB" using dynamic programming. Show the full table and the traceback. [6]

### Advanced Theory
- **Why dynamic programming?** LCS has **optimal substructure** (the LCS of the prefixes builds the LCS of the whole strings) and **overlapping subproblems** (plain recursion solves the same c[i][j] many times).
- **Brute force:** check all **2ᵐ** subsequences of X against Y → exponential, **O(n · 2ᵐ)**. Plain recursion is also exponential.
- **DP:** **O(m × n) time** and **O(m × n) space**. With only the length needed, space can be cut to **O(min(m, n))** by keeping two rows.
- **Applications:** the `diff` tool and Git (comparing file versions), **DNA / protein sequence alignment**, plagiarism detection, spell checkers.

📝 **Practice questions (Advanced):**
1. Why is the brute-force LCS exponential, and how does DP reduce it to O(mn)? [4]
2. Give two real applications of LCS. [2]

### Math & Worked Examples
- Table size for strings of length m and n = (m + 1) × (n + 1). Example: lengths 6 and 7 → 7 × 8 = 56 cells.
- Brute force for m = 20 → 2²⁰ ≈ **1 million** subsequences. DP for m = n = 20 → 20 × 20 = **400** cells.
- The LCS length is always ≤ min(m, n).

📝 **Practice questions (Math):**
1. Two strings have lengths 8 and 10. How many cells does the DP table have, and what is the time complexity? [2]
2. What is the maximum possible LCS length of strings of length 5 and 9? [1]

---

## 🏁 Final-Check Checklist (teacher's list)
- [ ] Can insert into and delete from both a min heap and a max heap, showing every swap
- [ ] Can build a heap bottom-up and run heap sort on 6 numbers
- [ ] Can fill a full LCS table, trace it back and state the recurrence (5–6 marks)
- [ ] Can delete from a BST in all 3 cases (leaf, one child, two children)
- [ ] Can find a spanning tree and run Prim and Kruskal on a small graph
