## A1
**a)** একটা **graph** G = (V, E) হলো vertex-এর একটা set V আর edge-এর একটা set E, যেখানে প্রতিটি edge এক জোড়া vertex-কে যুক্ত করে।
- **Directed graph:** প্রতিটি edge-এর একটা direction থাকে। u→v মানে কিন্তু v→u না। *Example:* Twitter-এর "follows": A, B-কে follow করে, কিন্তু B হয়তো A-কে follow করে না। Edges: A→B, B→C।
- **Undirected graph:** প্রতিটি edge দুই দিকেই চলে। *Example:* Facebook friendship: A—B মানে দুজনই একে অপরের friend। Edges: A—B, B—C।

**b) Graph vs tree**

| Tree | Graph |
|---|---|
| Connected এবং **acyclic** (কোনো cycle নেই) | Cycle থাকতে পারে |
| ঠিক **n − 1 edges** | যেকোনো সংখ্যক edge, 0 থেকে n(n−1)/2 পর্যন্ত |
| যেকোনো দুই node-এর মধ্যে **ঠিক একটা path** | অনেকগুলো path থাকতে পারে, আবার একটাও না থাকতে পারে (disconnected) |
| একটা **root** আর parent–child hierarchy থাকে | কোনো root নেই, কোনো hierarchy নেই |

*Example:* Tree: A–B, A–C, B–D (4টা vertex, 3টা edge, কোনো cycle নেই)। Graph: A–B, B–C, C–A, C–D (এখানে A–B–C–A cycle আছে, তাই এটা tree **না**)।
**প্রতিটি tree-ই একটা graph, কিন্তু প্রতিটি graph tree না।**

## A2
Edges: E→A, A→B, A→C, A→D, B→C, C→D।
```
 E ──7──► A ──19──► B
          │ \        │
        16│  12     20
          ▼    ▼     ▼
          D ◄─32──── C
```
**a) E থেকে D পর্যন্ত simple path** (কোনো vertex repeat হবে না): **E → A → D** (weight 7 + 16 = 23)। অন্য valid answer: E → A → C → D, অথবা E → A → B → C → D।

**b) Connected:** direction বাদ দিয়ে দেখলে প্রতিটি vertex A-এর সাথে যুক্ত (E–A, A–B, A–C, A–D)। তাই A-এর মাধ্যমে যেকোনো দুই vertex-এর মধ্যে path আছে, মানে graph-টা connected।
*(Extra marks: directed graph হিসেবে এটা শুধু **weakly** connected, strongly connected না। যেমন, কোনো vertex থেকে E-তে পৌঁছানো যায় না, আর D থেকে কোনো outgoing edge নেই।)*

**c) Complete না:** 5টা vertex-এর complete graph-এ **প্রতিটি জোড়ার** মধ্যে edge লাগবে, মানে 5 × 4 / 2 = **10 edges** (directed হলে 20)। এই graph-এ আছে মাত্র **6**টা। যেসব জোড়ার মধ্যে edge নেই তার মধ্যে আছে B–D, B–E, C–E আর D–E।

## A3
Insert 5, 50, 21, 33, 10, 8, 3, 0 (ছোট হলে → left-এ যাও, বড় হলে → right-এ যাও):

| Insert | Comparisons | Placed as (কোথায় বসলো) |
|---|---|---|
| 5 | empty tree | root |
| 50 | 50 > 5 | 5-এর right |
| 21 | > 5, < 50 | 50-এর left |
| 33 | > 5, < 50, > 21 | 21-এর right |
| 10 | > 5, < 50, < 21 | 21-এর left |
| 8 | > 5, < 50, < 21, < 10 | 10-এর left |
| 3 | < 5 | 5-এর left |
| 0 | < 5, < 3 | 3-এর left |

```
          5
        /   \
       3     50
      /     /
     0     21
          /  \
        10    33
        /
       8
```
**In-order check (Left–Root–Right):** 0, 3, 5, 8, 10, 21, 33, 50। এটা **sorted**, তাই BST-টা ঠিক আছে ✓। (Height = 4।)

## A4
Example tree:
```
        A          ← level 0 (root)
       / \
      B   C        ← level 1
     / \    \
    D   E    F     ← level 2 (leaves)
```
- **Path:** edge দিয়ে যুক্ত node-এর একটা sequence, যেমন A → B → E।
- **Root:** সবার উপরের node, যার কোনো parent নেই: **A**।
- **Parent:** যে node থেকে নিচের আরেকটা node-এ edge যায়। B হলো D আর E-এর parent।
- **Leaf:** যে node-এর কোনো child নেই: **D, E, F**।
- **Subtree:** একটা node আর তার সব descendant মিলে। D আর E সহ B হলো A-এর left subtree।
- **Level:** root থেকে দূরত্ব। A আছে level 0-তে, B আর C level 1-এ, D, E আর F level 2-তে।
- **Key:** node-এ যে value store থাকে আর searching বা ordering-এর জন্য ব্যবহার হয়, যেমন node B-তে key 25 store আছে।

## A5
**a)**
- **BFS (Breadth-First Search):** আগে একটা vertex-এর সব neighbour visit করে, তারপর পরের level, এভাবে level by level। এটা **queue (FIFO)** ব্যবহার করে।
- **DFS (Depth-First Search):** একটা branch ধরে যতদূর সম্ভব গভীরে যায়, তারপর backtrack করে। এটা **stack (LIFO)** বা recursion ব্যবহার করে।

**b) A থেকে BFS**, Q2-এর graph-এ (directed edges, neighbour-গুলো alphabetical order-এ):

| Step | Dequeue | Enqueue (new neighbours) | Queue after |
|---|---|---|---|
| 1 | A | B, C, D | B, C, D |
| 2 | B | (C আগেই দেখা হয়েছে) | C, D |
| 3 | C | (D আগেই দেখা হয়েছে) | D |
| 4 | D | কিছু না | empty |

**Visit order: A, B, C, D।** E-তে **পৌঁছানো যায় না**, কারণ E-এর একমাত্র edge হলো E→A, আর সেটা A-এর *দিকে* point করে (A-তে ঢোকে)।
*(Graph-টাকে undirected ধরলে order হবে A, B, C, D, E।)*

## A6
Insert 10, 20, 30, 40, 50। প্রতিটি নতুন key আগের সবগুলোর চেয়ে বড়, তাই সেটা সবসময় **right**-এ যায়:
```
10
  \
   20
     \
      30
        \
         40
           \
            50
```
**Height = 4** (5টা level: প্রতি level-এ একটা করে node)।
**Problem:** সাধারণ BST কোনো balancing করে না। Sorted input দিলে একটা **skewed / degenerate tree** তৈরি হয়, যেটা linked list-এর মতো আচরণ করে। তখন search, insert আর delete O(log n)-এর বদলে **O(n)** হয়ে যায়। Self-balancing tree (**AVL, Red-Black**) এই সমস্যা solve করে।

## A7
**Handshaking lemma:** সব degree-এর যোগফল = 2 × (edge-এর সংখ্যা)।
4 + 3 + 3 + 2 + 2 + x = 14 + x = 2E।
14 + x অবশ্যই even হতে হবে, তাই **x even**। Expected answer হলো **x = 2**, যেটা দেয় 16 = 2E, তাই **E = 8 edges**।
*(Strictly বললে, x = 0 বা x = 4-ও even। তবে x = 2-ই expected answer।)*
**Complete graph K₆:** n(n−1)/2 = 6 × 5 / 2 = **15 edges**।

## A8
| | Adjacency matrix | Adjacency list |
|---|---|---|
| Structure | 0/1 (বা weight)-এর V × V table | প্রতিটি vertex-এর জন্য তার neighbour-দের একটা list |
| Space | **O(V²)** | **O(V + E)** |
| u–v edge আছে কি? | **O(1)** | O(degree of u) |
| সব neighbour list করা | O(V) | O(degree) |
| Best for | Dense graphs | Sparse graphs |

**V = 1000, E = 2000:**
- Matrix: 1000 × 1000 = **1,000,000 cells**, আর এর প্রায় সবই 0।
- List: 1000 heads + 2 × 2000 = **প্রায় 5,000 entries** (undirected)।

E, V²-এর চেয়ে অনেক ছোট, তাই graph-টা **sparse**। **Adjacency list** choose করো।

## A9
In-order visit করে **Left subtree → Root → Right subtree** এই order-এ। BST-তে left subtree-এর প্রতিটি key root-এর চেয়ে **ছোট**, আর right subtree-এর প্রতিটি key **বড়**। তাই in-order সবসময় আগে সব ছোট key, তারপর root, তারপর সব বড় key print করে। একই rule প্রতিটি subtree-এর ভেতরেও recursively খাটে, তাই পুরো output ascending order-এ আসে।

*Example:* insert 50, 30, 70, 20, 40:
```
       50
      /  \
    30    70
   /  \
  20   40
```
In-order: 50-এর left visit করো → (30-এর left → **20**), **30**, **40** → **50** → **70** = **20, 30, 40, 50, 70** ✓ sorted।

## A10
একটা connected graph G-এর **spanning tree** হলো এমন একটা subgraph যেটা G-এর **সব vertex include করে**, **connected**, আর এতে **কোনো cycle নেই**।
এতে সবসময় **n − 1 edges** থাকে। 8টা vertex হলে → **7 edges**।
