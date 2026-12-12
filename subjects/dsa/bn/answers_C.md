## C1
**Greedy algorithm** ধাপে ধাপে একটা solution বানায়। প্রতিটা ধাপে সে সেই choice-টা নেয় যেটা **এই মুহূর্তে সবচেয়ে ভালো** মনে হয় (locally optimal choice), আর পরে কখনো ফিরে গিয়ে সেটা বদলায় না।
- **Greedy choice property:** locally optimal choice নিতে নিতেই একটা globally optimal solution-এ পৌঁছানো যায়। মানে, কোনো একটা optimal solution greedy choice দিয়েই শুরু হয়।
- **Optimal substructure:** পুরো problem-এর একটা optimal solution-এর ভেতরে তার sub-problem-গুলোর optimal solution-ও থাকে।

*Example:* **activity selection**। সবসময় সেই activity-টা নাও যেটা সবার আগে শেষ হয় এবং আগেরগুলোর সাথে overlap করে না। আরো কিছু greedy example: Huffman coding, Prim's, Kruskal's, Dijkstra's, fractional knapsack।

## C2
Coins {1, 3, 4} দিয়ে amount 6-এর জন্য **greedy** (সবসময় fit করে এমন সবচেয়ে বড় coin নাও):
6 → **4** নাও (বাকি 2) → **1** নাও (বাকি 1) → **1** নাও → **3 coins (4 + 1 + 1)**।
**Optimal: 3 + 3 = 2 coins।** তাই greedy এখানে **fail করে**। প্রথমে 4 নেওয়াটা best মনে হয়েছিল, কিন্তু সেটাই ভালো answer-টা আটকে দিয়েছে।

**Dynamic programming:** dp[a] = amount a বানাতে সবচেয়ে কম কয়টা coin লাগে = সব coin c-এর উপর min(dp[a − c] + 1)।

| a | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| dp[a] | 0 | 1 | 2 | 1 | 1 | 2 | **2** |

dp[6] = min(dp[5] + 1, dp[3] + 1, dp[2] + 1) = min(3, **2**, 3) = **2 coins (3 + 3)**।

## C3
- **Spanning tree:** এমন একটা subgraph যেটাতে **সব vertex** আছে, connected, কোনো cycle নেই, আর n − 1টা edge আছে।
- **Minimum spanning tree (MST):** সেই spanning tree যার **total edge weight সবচেয়ে কম**।
- **Cut property:** vertex-গুলোকে দুইটা group-এ ভাগ করো (এটাই একটা cut)। **Cut পার হওয়া সবচেয়ে হালকা edge-টা** কোনো না কোনো MST-তে থাকবেই।

**এটা দুইটা algorithm-কেই কীভাবে justify করে:**
- **Prim's:** এখানে cut হলো "tree-র vertex-গুলো vs বাকি সব"। Prim সবসময় ওই cut পার হওয়া সবচেয়ে হালকা edge-টাই যোগ করে, তাই সে যে edge-ই যোগ করে সেটা safe।
- **Kruskal's:** যখন সে দুইটা আলাদা component জোড়া লাগানো সবচেয়ে হালকা edge-টা accept করে, তখন cut ধরো "ওই component-গুলোর একটা vs বাকি সব"। এর চেয়ে হালকা কোনো edge ওই cut পার হয় না, কারণ হালকা সব edge আগেই বিবেচনা করা হয়ে গেছে। তাই ওই edge-টাই সবচেয়ে হালকা crossing edge, এবং সেটা safe।

## C4
Weight অনুযায়ী sort করা edge-গুলো: BC 1, DE 1, AC 2, AB 4, CE 4, BD 5, CD 8।

**a) Kruskal's**

| Edge | Weight | Cycle? | Action | Components |
|---|---|---|---|---|
| BC | 1 | না | **accept** | {B,C} {A} {D} {E} |
| DE | 1 | না | **accept** | {B,C} {D,E} {A} |
| AC | 2 | না | **accept** | {A,B,C} {D,E} |
| AB | 4 | A আর B আগেই জোড়া লেগে আছে | **reject** | |
| CE | 4 | না | **accept** | {A,B,C,D,E} ✓ (4টা edge, stop) |

**MST = {BC, DE, AC, CE}, total weight = 1 + 1 + 2 + 4 = 8।**

**b) A থেকে Prim's**

| এখন পর্যন্ত tree | Crossing edges | Pick |
|---|---|---|
| {A} | AB 4, AC 2 | **AC 2** |
| {A, C} | AB 4, BC 1, CD 8, CE 4 | **BC 1** |
| {A, B, C} | BD 5, CD 8, CE 4 | **CE 4** |
| {A, B, C, E} | BD 5, CD 8, DE 1 | **DE 1** |

Total = 2 + 1 + 4 + 1 = **8**। Weight একই, আর এখানে tree-টাও একই ✓।

## C5
| | Prim's (binary heap) | Prim's (adjacency matrix) | Kruskal's |
|---|---|---|---|
| Time | O(E log V) | O(V²) | O(E log E) (sorting) + প্রায় O(E) union-find |
| Sparse graph | ভালো | খারাপ | **best / ভালো** |
| Dense graph (E ≈ V²) | O(V² log V) | **best: O(V²)** | O(V² log V) |

**V = 10,000, E = 12,000** খুবই **sparse** (E মোটামুটি V-এর সমান)।
- **Kruskal:** 12,000টা edge sort করা ≈ 12,000 × 14 ≈ 170,000 steps।
- Matrix Prim: 10,000² = 100,000,000 steps।

**Kruskal's choose করো** (heap দিয়ে Prim's-ও acceptable, cost প্রায় একই)। তাছাড়া Kruskal সরাসরি edge list থেকেই কাজ করতে পারে।

## C6
**Problem:** Dijkstra's algorithm একটা weighted graph-এ **একটা source vertex থেকে বাকি প্রতিটা vertex-এ shortest path** বের করে (single-source shortest paths)।
**Restriction:** সব edge weight অবশ্যই **non-negative (≥ 0)** হতে হবে।
**(u, v)-এর edge relaxation:** যদি dist[u] + w(u, v) < dist[v] হয়, তাহলে dist[v] = dist[u] + w(u, v) set করো। সহজ কথায়: u হয়ে গেলে যদি v-তে পৌঁছানোর ছোট রাস্তা পাওয়া যায়, তাহলে সেটাই নাও।
*Example:* dist[B] = 4, dist[A] = 1, w(A, B) = 2। যেহেতু 1 + 2 = 3 < 4, তাই dist[B] = 3 update করো।

## C7
Edges: AB 1, AC 4, BC 2, BD 5, CD 1। Source A।

| Step | Finalize | A | B | C | D |
|---|---|---|---|---|---|
| start | – | 0 | ∞ | ∞ | ∞ |
| 1 | **A (0)** | 0 | 1 | 4 | ∞ |
| 2 | **B (1)** | 0 | 1 | min(4, 1+2) = **3** | 1+5 = 6 |
| 3 | **C (3)** | 0 | 1 | 3 | min(6, 3+1) = **4** |
| 4 | **D (4)** | 0 | 1 | 3 | 4 |

**Final: A = 0, B = 1, C = 3, D = 4।**
Shortest paths: B: A→B। C: A→B→C। D: A→B→C→D।

## C8
**Counterexample** (directed): A→B = 2, A→C = 3, C→B = −2।
```
   A ──2──► B
    \       ▲
     3     −2
      ▼   /
        C
```
- A (0) finalize করো। Relax: B = 2, C = 3।
- **B (2)** finalize করো, কারণ এটাই সবচেয়ে ছোট। এখন B-কে done ধরা হয়।
- C (3) finalize করো। C→B relax করলে: 3 + (−2) = **1 < 2**, কিন্তু B আগেই finalized, তাই আর কখনো update হয় না।

Dijkstra report করে **dist(B) = 2**, কিন্তু আসল shortest path হলো **A→C→B = 1** ✗।
**কেন fail করে:** Dijkstra ধরে নেয় যে একটা vertex-এর tentative distance সবচেয়ে ছোট হয়ে গেলে পরে আর কোনো path তাকে হারাতে পারবে না, কারণ বেশি edge যোগ করলে path শুধু লম্বাই হয়। Negative edge এই assumption-টা ভেঙে দেয়, আর finalized vertex-গুলো আর কখনো revisit করা হয় না। (Negative weight থাকলে **Bellman-Ford** use করো।)

## C9
Frequencies: a 5, b 9, c 12, d 13, e 16, f 45। সবসময় **সবচেয়ে ছোট দুইটা** merge করো।

| Step | Merge | New node | পরের Queue |
|---|---|---|---|
| 1 | a 5 + b 9 | 14 | c12, d13, 14, e16, f45 |
| 2 | c 12 + d 13 | 25 | 14, e16, 25, f45 |
| 3 | 14 + e 16 | 30 | 25, 30, f45 |
| 4 | 25 + 30 | 55 | f45, 55 |
| 5 | f 45 + 55 | **100 (root)** | |

```
            100
          0/   \1
        f:45    55
              0/  \1
             25     30
           0/ \1  0/  \1
          c:12 d:13 14  e:16
                  0/ \1
                 a:5  b:9
```
**b) Codes আর cost**

| Char | Freq | Code | Bits |
|---|---|---|---|
| f | 45 | 0 | 45 × 1 = 45 |
| c | 12 | 100 | 12 × 3 = 36 |
| d | 13 | 101 | 13 × 3 = 39 |
| e | 16 | 111 | 16 × 3 = 48 |
| a | 5 | 1100 | 5 × 4 = 20 |
| b | 9 | 1101 | 9 × 4 = 36 |
| | **100** | | **224 bits** |

Fixed-length coding: 6টা character-এর প্রতিটায় 3 bits লাগে → 100 × 3 = **300 bits**। Huffman 76 bits বাঁচায়, যেটা **প্রায় 25%**।

## C10
**Prefix code** হলো এমন একটা code যেখানে **কোনো codeword অন্য কোনো codeword-এর শুরু (prefix) না**। যেমন, f = 0 হলে আর কোনো code 0 দিয়ে শুরু হবে না।
**কেন decoding unambiguous:** প্রতিটা character code tree-র একটা **leaf**-এ বসে থাকে। বাম থেকে ডানে bit পড়তে পড়তে তুমি root থেকে edge ধরে নামতে থাকো, যতক্ষণ না একটা leaf-এ পৌঁছাও। ওই leaf-টাই একমাত্র সম্ভাব্য character, কারণ কোনো codeword অন্য codeword-এর পরে আর এগোয় না। তারপর আবার root থেকে শুরু করো। কোনো separator কখনো লাগে না।

C9-এর tree দিয়ে **0110 decode করো**:
- **0** → leaf **f**। আবার root-এ ফেরো।
- **1 → 1 → 0** → internal node 14-এ পৌঁছায়, যেটা **leaf না**। একটা character complete হওয়ার আগেই bitstring শেষ হয়ে যায়।

তাই 0110 = **"f" + একটা incomplete code**। এই tree-র জন্য এটা complete valid message না। *(Exam-এ এটা mention করবে।)* যদি আরেকটা bit যোগ করা হতো: **01100 = f a**, আর **01101 = f b**।
