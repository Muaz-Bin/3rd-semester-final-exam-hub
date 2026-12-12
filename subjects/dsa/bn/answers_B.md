## B1
Convention: leaf-এর height = 0, empty subtree-এর height = −1। **BF = h(left) − h(right)।**
```
          30
         /  \
       15    40
      /  \
    10    20
    /
  18
```
**a) Balance factors**

| Node | h(left) | h(right) | BF |
|---|---|---|---|
| 18 | −1 | −1 | **0** |
| 10 | 0 | −1 | **+1** |
| 20 | −1 | −1 | **0** |
| 15 | 1 | 0 | **+1** |
| 40 | −1 | −1 | **0** |
| 30 | 2 | 0 | **+2** ✗ |

**b)** 18 থেকে bottom-up check করলে: 18 ✓, 10 ✓, 15 ✓, **30-এর BF +2**। তাই **30** হলো প্রথম unbalanced node।

**c)** BF(30) = +2, আর এর left child 15-এর BF = +1 (একই sign)। এটা **Left-Left (LL) case**, ঠিক করতে হয় **30-এ একটা single right rotation** দিয়ে। 15 উপরে উঠে যায়, 30 হয় এর right child, আর 15-এর আগের right child 20 হয়ে যায় 30-এর left child:
```
          15
         /  \
       10    30
      /     /  \
    18    20    40
```
নতুন BF: 15 = 0, 10 = +1, 30 = 0, বাকি সবগুলো 0। Tree এখন balanced ✓।
*(Side note: 10-এর left child হিসেবে 18 থাকলে BST order ভেঙে যায়। প্রশ্নটা শুধু balance factor নিয়ে, তাই সম্ভবত এটা 8 হওয়ার কথা ছিল। Answer একই থাকে।)*

## B2
**AVL tree:**
```
Insert 10, 20:      Insert 30 → RR at 10      Insert 40:       Insert 50 → RR at 30
10                  → LEFT rotate (1)           20               → LEFT rotate (2)
  \                     20                     /  \                  20
   20                  /  \                  10    30               /  \
                     10    30                        \            10    40
                                                      40                /  \
                                                                      30    50
```
**AVL: 2 rotations** (30 আর 50 insert করার পর; 40 insert করলে শুধু BF −1 হয়)।

**Red-Black tree** (B = black, R = red; নতুন node সবসময় red):
- 10 → root, রং **B**।
- 20 → R, 10-এর right-এ। কোনো সমস্যা নেই।
- 30 → red 20-এর নিচে R, আর uncle (NIL) black। Line case → **10-এ left rotate (1)**, তারপর recolour: 20 B, 10 R, 30 R।
- 40 → red 30-এর নিচে R, আর uncle 10 **red** → **শুধু recolour**: 10 B, 30 B, 20 R → root-কে আবার B করতে হয়।
- 50 → red 40-এর নিচে R, আর uncle (NIL) black। Line case → **30-এ left rotate (2)**, তারপর recolour: 40 B, 30 R, 50 R।
```
          20(B)
         /     \
     10(B)     40(B)
              /     \
          30(R)     50(R)
```
**RB: 2 rotations + 1 recolouring step।**

**a) Comparison:** এই 5টা key-এর জন্য rotation count **সমান (2 vs 2)**। *(দেওয়া answer key-তে AVL = 3 বলা আছে, যেটা ভুল। 40 insert করলে কোনো rotation হয় না।)* পার্থক্যটা বড় input-এ দেখা যায়: 1…7-এর জন্য AVL-এ লাগে 4টা rotation, আর RB-তে লাগে 3টা।

**b) সাধারণভাবে RB-তে কেন কম structural change লাগে:** AVL একটা **strict** rule মানে (প্রতিটা node-এ |BF| ≤ 1), তাই height-এ ছোট একটা পার্থক্য হলেও rotation লাগে। RB একটা **looser** rule মানে (প্রতিটা path-এ black node-এর সংখ্যা সমান, পরপর দুইটা red থাকবে না)। অনেক violation **শুধু recolouring** দিয়েই ঠিক হয়ে যায় (যেমন 40-এ হয়েছে), এতে কোনো link বদলায় না। তাই RB একটু লম্বা tree (slower search) মেনে নিয়ে বিনিময়ে সস্তা insert আর delete পায়।

## B3
**a)** 1, 2, 3, 4, 5 insert করি। প্রতিটা key আগের সবগুলোর চেয়ে বড়, তাই প্রতিটা আগেরটার **right child** হয়:
```
1
 \
  2
   \
    3
     \
      4
       \
        5
```
**b) Pre-order DFS (Root → Left → Right):** **1, 2, 3, 4, 5**। এটা **হুবহু input sequence-এর মতো**।
**কেন:** প্রতিটা node-এর শুধু একটা right child আছে, আর সেই child হলো পরের inserted key। Pre-order একটা node print করে, দেখে left side empty, তারপর right child-এ যায়। তাই key যে order-এ insert হয়েছিল, সেই order-এই chain ধরে নিচে নামে। এতে বোঝা যায় tree-টা **degenerate (একটা linked list)**, আর search হয়ে যায় O(n)।

## B4
1. **Node colour:** প্রতিটা node হয় **red নয়তো black**।
2. **Root property:** root সবসময় **black**।
3. **Red node property:** red node-এর কোনো red child থাকতে পারবে না, অর্থাৎ **পরপর দুইটা red আসবে না**।
4. **Black node property:** যেকোনো node থেকে তার NIL leaf পর্যন্ত প্রতিটা path-এ **black node-এর সংখ্যা সমান** (এটাই black-height)।
5. **Leaf property:** প্রতিটা leaf (NIL / null) **black**।

এগুলো একসাথে guarantee দেয় যে height ≤ 2·log₂(n + 1)।

## B5
| Case | কীভাবে হয় | Node / child-এর BF | Fix | Rotations |
|---|---|---|---|---|
| **LL** | **left** child-এর **left** subtree-তে insert | +2 / +1 | Node-এ **right** rotation | **1** |
| **RR** | **right** child-এর **right** subtree-তে insert | −2 / −1 | Node-এ **left** rotation | **1** |
| **LR** | **left** child-এর **right** subtree-তে insert | +2 / −1 | আগে child-কে **left** rotate, তারপর node-কে **right** rotate | **2** |
| **RL** | **right** child-এর **left** subtree-তে insert | −2 / +1 | আগে child-কে **right** rotate, তারপর node-কে **left** rotate | **2** |

Quick examples: LL = insert 30, 20, 10; RR = 10, 20, 30; LR = 30, 10, 20; RL = 10, 30, 20। প্রতিটা case-এ মাঝের value (20) নতুন root হয়।

## B6
**নতুন node কেন red:** একটা red node যোগ করলে কোনো path-এর **black-height বদলায় না**, তাই property 4 ঠিক থাকে। শুধু "পরপর দুইটা red না" rule-টা (বা red root) ভাঙতে পারে, আর সেটা ঠিক করা সহজ। Black node insert করলে একটা path-এর black-height ভেঙে যেত, যেটা repair করা অনেক কঠিন।

**Fix-up cases** (P = parent, G = grandparent, U = uncle):
1. **Uncle red → recolour।** P আর U হয় black, G হয় red। তারপর G থেকে আবার check করতে হয়, কারণ G-এর parent এখন red হতে পারে। কোনো rotation নেই।
2. **Uncle black, triangle shape** (node-টা inner child, যেমন left parent-এর right child) → **P-তে rotate** করে triangle-কে line বানাও। এটা সবসময় case 3-তে নিয়ে যায়।
3. **Uncle black, line shape** (left-left বা right-right) → **G-তে উল্টো দিকে rotate** করো, তারপর P আর G-এর **colour swap** করো।

শেষে root-কে black করো।

## B7
N(h) = N(h−1) + N(h−2) + 1, যেখানে N(0) = 1 (single node) আর N(1) = 2।

| h | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| N(h) | 1 | 2 | 4 | 7 | 12 | 20 | 33 | 54 |

N(2) = 2 + 1 + 1 = 4, N(3) = 4 + 2 + 1 = 7, N(4) = 7 + 4 + 1 = 12।
**54 node-এর bound:** height 7-এর সবচেয়ে sparse AVL tree-তে ঠিক N(7) = 54টা node থাকে, আর height 8-এর জন্য লাগবে N(8) = 88। তাই 54-node AVL tree-এর **height ≤ 7**। এর **minimum** height হলো ⌈log₂ 55⌉ − 1 = **5**। তাই 5 ≤ h ≤ 7।
*(Answer key-এর "≤ 5" আসলে minimum আর maximum গুলিয়ে ফেলেছে।)*

## B8
```
Insert 15:   Insert 10:   Insert 20:     Insert 8:        Insert 12:
  15           15            15             15                15
              /             /  \           /  \             /    \
            10            10    20       10    20         10      20
                                        /                /  \
                                       8                8    12
```
প্রতিটা step-এর পর balance factor:
- 10-এর পর: BF(15) = +1।
- 20-এর পর: BF(15) = 0।
- 8-এর পর: BF(10) = +1, BF(15) = +1।
- 12-এর পর: BF(10) = 0, BF(15) = +1।

**প্রতিটা step-এ প্রতিটা node-এ |BF| ≤ 1, তাই কোনো rotation লাগে না।** এই sequence কখনো tree-কে unbalanced করে না। (এরপর 5 insert করলে 15-এর BF হতো +2: একটা LL case, লাগত একটা right rotation।)

## B9
| | AVL | Red-Black |
|---|---|---|
| Balance rule | Strict: \|BF\| ≤ 1 | Loose: সমান black-height, red-red নেই |
| Height | ≤ 1.44·log₂ n (খাটো) | ≤ 2·log₂(n + 1) (লম্বা) |
| Search | **Faster** | একটু slower |
| Insert / delete | বেশি rotation | **কম rotation** (প্রায়ই recolouring-ই যথেষ্ট) |

- **AVL নাও** যখন **lookup বেশি** আর data কম বদলায়, যেমন dictionary, in-memory index, read-heavy database।
- **Red-Black নাও** যখন **অনেক insert আর delete** হয়, যেমন Linux CPU scheduler, C++ `std::map`, Java `TreeMap`।

## B10
Strict binary tree (প্রতিটা node-এর 0 বা 2টা child) যেখানে **5টা internal node** (A, B, C, D, E):
```
            A
          /   \
         B     C
        / \   / \
       D   E F   G
      / \ / \
     H  I J  K
```
- Internal nodes I = {A, B, C, D, E} = **5**
- Leaves L = {F, G, H, I, J, K} = **6**
- **L = I + 1 → 6 = 5 + 1 ✓** (মোট node = 2I + 1 = 11)

**কেন কাজ করে:** প্রতিটা internal node-এর 2টা child, তাই মোট 2I-টা child link। Root ছাড়া প্রতিটা node কারো না কারো child, তাই 2I = (I + L) − 1, যেখান থেকে পাই L = I + 1।
