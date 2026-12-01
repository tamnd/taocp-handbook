---
title: Storage use and variants of the B-tree
follows: "6.2.4"
nodes: ["6.2.4-lem-markov", "6.2.4-thm-ascending", "6.2.4-def-bstar", "6.2.4-thm-bstar", "6.2.4-alg-bstar-insert", "6.2.4-def-leaf-variant", "6.2.4-ex-bstar-run"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Storage use and variants of the B-tree

### Overview

A B-tree wastes space when its nodes are only half full. This part measures the waste for two orders of insertion. A random order is analysed by an exact Markov chain on the shapes of the tree. The ascending order is analysed by a direct count. Then the part defines the B* tree, which keeps every node at least about two thirds full by moving keys to a sibling before it splits, and the variant that keeps all records in the leaves. The last section is the table of the $10$ exercises of 6.2.4.

### The ideas

**Fill and cost.** The fill of a tree is $N/(p(m-1))$ for $N$ keys and $p$ nodes: the part of the room that holds a key. A low fill means more nodes, more pages on the disk, and a taller tree.

**Shapes are enough.** The splits depend only on how many keys each node holds. The key values do not matter. So the tree can be followed as a shape, and a random order of the keys gives a random walk on the shapes.

**Ascending keys leave half-empty nodes.** If the keys come in ascending order, every split happens at the right edge of the tree and the left half stays as it is for ever. So all nodes except those of the right edge keep the number of keys that a split gives them.

**Delay the split.** An overfull node can give a key to a sibling that has room. Only when the sibling is full too, the two nodes and the separator are cut into three nodes of about two thirds each.

### Definitions, results and proofs

**Lemma C6.6.2.4.13 (random insertion is a Markov chain on shapes).** Insert a random permutation of $N+1$ distinct keys into the empty B-tree of order $m$ with the algorithm of the second file. Let $S_N$ be the shape of the tree after $N$ insertions, which is the nesting of the nodes with the number of keys of each node. Then $S_{N+1}$ depends on $S_N$ only. From the shape $S_N$ the new key goes to the bottom node $b$ with the probability $(k_b+1)/(N+1)$, where $k_b$ is the number of keys of $b$. The shape $S_{N+1}$ is the result of the insertion algorithm in $b$.

Node: 6.2.4-lem-markov · Lean: not yet stated

*Proof plan.* The algorithm compares keys and nothing else. So the shape after $N$ insertions is a function of the relative order of the first $N$ keys. The last key has a random rank that is independent of that order. The rank picks one of the $N+1$ gaps, and the gaps are the leaves.

*Explanation.* The lemma turns the average over $(N+1)!$ orders into a sum over shapes with exact fractions. The number of shapes is far smaller than the number of orders, so the computation reaches $N=40$.

*Example.* Order $m=3$ and $N=4$. The shape is a root with $1$ key and two bottom nodes with $2$ keys and $1$ key. The new key falls into the bottom node with $2$ keys with the probability $3/5$, which makes it overfull and splits it, so the root gets a second key and the tree has $4$ nodes. It falls into the other bottom node with the probability $2/5$ and the tree keeps $3$ nodes. The mean number of nodes is $\tfrac35\cdot4+\tfrac25\cdot3=\tfrac{18}{5}$.

*Example.* Order $m=5$ and $N=4$. The tree is one node with $4$ keys, which has $5$ gaps, so the probability is $5/5=1$. The fifth key splits the root and the tree has $3$ nodes with probability $1$.

*Proof.* The test of the algorithm in each node compares the new key with the keys of that node. So if two orders of the first $N$ keys have the same relative order, the two trees have the same shape and corresponding nodes. In a random permutation of $N+1$ keys, the relative order of the first $N$ keys and the rank of the last key among all are independent, and the rank is uniform on $1,\ldots,N+1$. The rank $j$ means that the last key lies in the $j$-th gap of the first $N$ keys in symmetric order. The tree has $N+1$ leaves by the leaves lemma of the first file, and the $j$-th leaf is that gap. A bottom node with $k_b$ keys has $k_b+1$ leaves under it. So the key falls into $b$ with the probability $(k_b+1)/(N+1)$, and the insertion in $b$ gives the new shape as the algorithm says. $\square$

*The exact table.* The expected number of nodes $\bar p_N$ and the expected height $\bar l_N$ are sums over the shapes. By the lemma on the count of splits, the expected number of splits is $\bar p_N-\bar l_N$. The exact values for $m=3$ are these fractions.

| $N$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| nodes | $1$ | $1$ | $3$ | $3$ | $18/5$ | $4$ | $37/7$ | $46/7$ |
| splits | $0$ | $0$ | $1$ | $1$ | $8/5$ | $2$ | $20/7$ | $26/7$ |

The value $46/7$ was checked by building the tree for each of the $8!$ orders. The values for larger $N$ come from the chain, in exact fractions that were rounded to four places. In the last column $p$ is the mean number of nodes, so the column is $N/(\bar p(m-1))$ and not the mean of the fill.

| $m$ | $N$ | nodes | splits | splits per key | fill $N/(p(m-1))$ |
|---|---|---|---|---|---|
| 3 | 10 | 7.7143 | 4.7143 | 0.4714 | 0.6481 |
| 3 | 20 | 15.3898 | 11.6088 | 0.5804 | 0.6498 |
| 3 | 30 | 22.2375 | 18.2375 | 0.6079 | 0.6745 |
| 5 | 10 | 4.0000 | 2.0000 | 0.2000 | 0.6250 |
| 5 | 20 | 7.9606 | 5.3181 | 0.2659 | 0.6281 |
| 5 | 30 | 11.4649 | 8.4649 | 0.2822 | 0.6542 |
| 5 | 40 | 15.0985 | 12.0985 | 0.3025 | 0.6623 |
| 7 | 10 | 3.0000 | 1.0000 | 0.1000 | 0.5556 |
| 7 | 20 | 5.1295 | 3.1295 | 0.1565 | 0.6498 |
| 7 | 30 | 7.1079 | 5.1079 | 0.1703 | 0.7034 |

The splits per key stay below the bound $1/(c-1)$ of the corollary, which is $1$, $1/2$ and $1/3$ for $m=3,5,7$.

*The asymptotic result.* A. Yao proved that for large $N$ and $m$ the mean number of nodes of the tree built from random keys is $N/(m\ln2)+O(N/m^2)$, so the fill tends to $\ln2\approx0.693$ (Acta Informatica 9 (1978), 159 to 170). The proof is long and is not given here. The table shows fills of $0.65$ to $0.70$ for small $m$ and $N$. An experiment with $m=121$ and $N=5000$ random keys without overflow gave $62$ nodes, a fill of $5000/(62\cdot120)\approx0.672$, and the formula gives $5000/(121\ln2)\approx59.6$ nodes.

**Theorem C6.6.2.4.14 (ascending insertion).** Insert $1,2,\ldots,N$ in this order into the empty B-tree of order $m$ with the algorithm of the second file. Let $c=\lceil m/2\rceil$, and let the tree have $p$ nodes and height $l$. Every branch node that is not on the right edge, the path from the root to the rightmost bottom node, has exactly $c-1$ keys. So $N=(c-1)(p-l)+S$, where $S$ is the number of keys on the right edge and $l\le S\le l(m-1)$. The fill tends to $(c-1)/(m-1)$ as $N$ grows.

Node: 6.2.4-thm-ascending · Lean: not yet stated

*Proof plan.* Show that only the right edge is ever changed. A node that leaves the edge was split, and a split leaves its left half with $c-1$ keys. Then count the keys.

*Explanation.* For odd $m$ the limit is $1/2$: the tree is half empty. For even $m$ it is $(m-2)/(2m-2)$, which is lower. The ascending order is the usual order of a file that is sorted before loading, so a loader that inserts one by one wastes half the pages.

*Example.* Order $m=3$ and the keys $1,\ldots,10$: the tree has $8$ nodes and the height $3$, as in the ascending run of the second file. The right edge holds the keys $S=10-1\cdot(8-3)=5$.

*Example.* Order $m=7$ and $N=1000$. Then $c-1=3$ and $p=331$. The height is $5$, and $1000=3\cdot(331-5)+22$, so $S=22$ and $5\le22\le30$.

*Proof.* Claim: at each moment, all changes of the tree during an insertion are in nodes of the right edge. The key to insert is larger than all keys in the tree, so the descent follows the last child at every level and ends in the rightmost bottom node. All the nodes on the path are on the edge. A split of an edge node $x$ gives a left half $x'$ with $c-1$ keys, in the place of $x$, and a right half $y$ that becomes the last child of the parent. So $y$ is on the edge, $x'$ is not, and the parent, which is on the edge, receives the key $K_c$ at its right end. If $x$ is the root, the new root is on the edge, $y$ is its last child, and $x'$ is not on the edge. Hence a node that is not on the edge was the left half of a split and has not been changed since: its key count is $c-1$.

There is exactly one edge node at each level, so $l$ edge nodes and $p-l$ other nodes. The other nodes hold $(c-1)(p-l)$ keys, and the edge holds $S$ keys. Each edge node has at least $1$ key at the end of an insertion, since the root has one and the others have at least $m-c\ge c-1\ge1$, and at most $m-1$, which gives $l\le S\le l(m-1)$. So $p=l+(N-S)/(c-1)$. The height is $l\le1+\log_c\frac{N+1}{2}$ by the height theorem, so $S$ and $l$ are $O(m\log N)$, and $N/(p(m-1))\to(c-1)/(m-1)$. $\square$

The table gives the numbers of nodes of ascending insertion and their fill.

| $m$ | $N$ | nodes | $N/(c-1)$ | fill | $(c-1)/(m-1)$ |
|---|---|---|---|---|---|
| 3 | 10 | 8 | 10 | 0.6250 | 0.5 |
| 3 | 100 | 97 | 100 | 0.5155 | 0.5 |
| 3 | 1000 | 994 | 1000 | 0.5030 | 0.5 |
| 3 | 10000 | 9995 | 10000 | 0.5003 | 0.5 |
| 5 | 10 | 4 | 5 | 0.6250 | 0.5 |
| 5 | 100 | 48 | 50 | 0.5208 | 0.5 |
| 5 | 1000 | 498 | 500 | 0.5020 | 0.5 |
| 5 | 10000 | 4996 | 5000 | 0.5004 | 0.5 |
| 7 | 10 | 3 | 3.33 | 0.5556 | 0.5 |
| 7 | 100 | 32 | 33.3 | 0.5208 | 0.5 |
| 7 | 1000 | 331 | 333.3 | 0.5035 | 0.5 |
| 7 | 10000 | 3332 | 3333.3 | 0.5002 | 0.5 |

**Definition C6.6.2.4.15 (B* tree of order $m$).** Let $m\ge3$ and $r=\lfloor(2m-2)/3\rfloor$. A B* tree of order $m$ is a tree of leaves and branch nodes, with all leaves on one level, with the keys in symmetric order, a branch node with $k$ children having $k-1$ keys, and these sizes. A branch node that is not the root has $r+1\le k\le m$ children, which is $r\le k-1\le m-1$ keys. The root has $2\le k\le2r+1$ children.

Node: 6.2.4-def-bstar · Lean: not yet stated

*Explanation.* The lower limit is about $2m/3$ instead of $m/2$. The root may be larger than the other nodes, up to $2r$ keys, because a root with $2r+1$ keys splits into two nodes of $r$ keys, which are the least size. For $m=3,4,5$ the numbers are $r=1,2,2$. For $m=3$ and $m=5$, $r+1=c$ and $2r+1=m$, so the B* trees of these orders are the B-trees of the same orders. Only the insertion algorithm differs.

*Example.* Order $m=7$, so $r=4$. The root $[40]$ has two children $[10\ 15\ 20\ 25]$ and $[50\ 55\ 60\ 65\ 70]$, with $4$ and $5$ keys, between $r=4$ and $m-1=6$. The height is $2$ and $N=10$.

*Example.* Order $m=7$ again. One node with $8=2r$ keys is a B* tree, with the root as the only node. It is not a B-tree of order $7$, whose root has at most $6$ keys.

**Theorem C6.6.2.4.16 (B* insertion keeps the rules).** Let $T$ be a B* tree of order $m$, and let $K$ be a new key. The algorithm below gives a B* tree of order $m$ with the keys of $T$ and $K$. A B* tree of height $l$ with $N$ keys has $2(r+1)^{l-1}\le N+1\le m^l$.

Node: 6.2.4-thm-bstar · Lean: not yet stated

*Proof plan.* Check the sizes in the three repairs: the shift, the three-way split, and the split of the root. The bound on the height is the proof of the height theorem with $c$ replaced by $r+1$.

*Explanation.* A shift moves keys without changing the number of nodes, and a three-way split replaces two nodes by three. So the number of nodes grows more slowly than in a B-tree.

*Example.* In order $5$, with $r=2$, a node with $5$ keys next to a node with $3$ keys shifts into two nodes of $4$ keys, and next to a node with $4$ keys it makes three nodes of $2,3,3$ keys.

*Example.* In order $7$, with $r=4$, a node with $7$ keys and a full sibling of $6$ keys give $13+1=14$ keys, and the three nodes get $4,4,4$ keys, with two keys moving up to the parent.

*Proof.* At the head of the loop, all nodes obey the rules except the current node $x$, which has $m$ keys if it is not the root, and $2r+1$ keys if it is the root. This holds after the key is put into a bottom node, if the bottom node was full. If $x$ has no excess, the loop stops.

Root. The $2r+1$ keys give two nodes of $r$ keys and one key that goes up to the new root. A node of $r$ keys obeys the rules, and the new root has $2$ children.

Shift. The sibling $y$ has $j$ keys, with $r\le j\le m-2$. The two nodes and the separator hold $m+j+1$ keys. The first $\lfloor(m+j)/2\rfloor$ of these stay on the left, the next one goes up as the new separator, and the last $\lceil(m+j)/2\rceil$ go to the right. Both sizes are at least $\lfloor(m+r)/2\rfloor\ge r$ and at most $\lceil(2m-2)/2\rceil=m-1$. The parent keeps its number of keys, and the loop stops.

Three-way split. The sibling is full, so the two nodes and the separator hold $2m$ keys. Send two of them up and cut the other $2m-2$ into three nodes of $r=\lfloor(2m-2)/3\rfloor$, $\lfloor(2m-1)/3\rfloor$ and $\lfloor2m/3\rfloor$ keys. The sum is $2m-2$, since $\lfloor x\rfloor+\lfloor x+\tfrac13\rfloor+\lfloor x+\tfrac23\rfloor=\lfloor3x\rfloor$ for $x=(2m-2)/3$. The sizes are at least $r$ and at most $\lfloor2m/3\rfloor\le m-1$ for $m\ge3$. The parent gets one key and one child more, so it may have $m$ keys, or $2r+1$ keys if it is the root. This is the invariant with the parent as the current node.

A non-root node has at least $r+1\ge2$ children, and the root has at least $2$, so the sibling exists in each case. The level of $x$ decreases at each pass, so the loop stops. All keys are kept.

The height bound. Let $a_j$ be the number of nodes on level $j$. The root has at least $2$ children and every other branch node at least $r+1$, so $a_j\ge2(r+1)^{j-1}$. The nodes have at most $m$ children, so $a_j\le m^j$. Put $j=l$ and use $a_l=N+1$. $\square$

### Algorithms and programs

**Algorithm C6.6.2.4.17 (insertion into a B* tree).** Input: a B* tree of order $m$ with the root `root`, and a key $K$. Output: the root of the tree with $K$ in it, unchanged if $K$ is present.

Node: 6.2.4-alg-bstar-insert · Lean: not yet stated

*The idea.* Put $K$ into its bottom node as in a B-tree. If a non-root node now has $m$ keys, look at one sibling. If the sibling has room, even the keys of the two nodes out. If not, cut the two nodes and the separator into three nodes. In both cases the parent changes at most by one key, and the repair goes up only when the parent is too large.

*The steps.*

```text
function bstar_insert(K, root, m):
    r <- floor((2m - 2) / 3)
    descend as in btree_search, pushing (x, i) on stack; if K is found: return root
    insert K into the keys of the bottom node x at place i + 1
    loop:
        if x is the root:
            if nkeys[x] <= 2r: return root
            cut x into x' (the first r keys), the key k = key[x][r+1], and y (the last r keys)
            return a new root with key k and children x', y
        if nkeys[x] <= m - 1: return root
        (z, t) <- pop stack                          // x = child[z][t]
        a <- t if t < nkeys[z] else t - 1            // the pair child[z][a], child[z][a+1]
        A <- child[z][a]; B <- child[z][a+1]; s <- key[z][a+1]
        y <- the one of A, B that is not x; j <- nkeys[y]
        pool <- keys(A), s, keys(B), with their children
        if j < m - 1:                                // shift
            L <- floor((m + j) / 2)
            A gets the first L keys of pool; key[z][a+1] <- pool key L + 1; B gets the others
            return root
        s1 <- floor((2m - 1) / 3)                    // three-way split, pool has 2m keys
        A gets the first r keys of pool; u <- pool key r + 1
        N2 gets the next s1 keys; v <- pool key r + s1 + 2
        N3 gets the rest, which is floor(2m / 3) keys
        in z replace A, s, B by A, u, N2, v, N3
        x <- z
```

*Invariant.* At the head of the loop, all nodes obey the rules of the B* tree except $x$, which has one key too many (as in the proof of the theorem). The stack holds the ancestors of $x$.

*Termination.* Each pass pops the stack, and the root ends the loop.

*A worked run.* Order $m=5$, so $r=2$, a node has up to $4$ keys, and the root up to $4$ keys. The tree starts empty and the keys are inserted in this order: $50,20,80,30,60,10,70,40,90,25,35,45,55,65,15,5$. Rows without an event are plain insertions.

| key | event | nodes | tree after the insertion |
|---|---|---|---|
| 50, 20, 80, 30 | none | 1 | `[20 30 50 80]` |
| 60 | the root has $5$ keys, it splits at $50$ | 3 | `[50] / [20 30] [60 80]` |
| 10, 70, 40 | none | 3 | `[50] / [10 20 30 40] [60 70 80]` |
| 90 | none | 3 | `[50] / [10 20 30 40] [60 70 80 90]` |
| 25 | $[10\ 20\ 25\ 30\ 40]$ has $5$ keys and its sibling is full, so a three-way split of the $10$ keys gives sizes $2,3,3$ and the keys $25$ and $60$ go up | 4 | `[25 60] / [10 20] [30 40 50] [70 80 90]` |
| 35 | none | 4 | `[25 60] / [10 20] [30 35 40 50] [70 80 90]` |
| 45 | $[30\ 35\ 40\ 45\ 50]$ has $5$ keys and its right sibling has $3$: a shift leaves $4$ keys on the left and $4$ on the right and sends $50$ up | 4 | `[25 50] / [10 20] [30 35 40 45] [60 70 80 90]` |
| 55 | $[55\ 60\ 70\ 80\ 90]$ has $5$ keys, it has no right sibling and its left sibling is full: three-way split gives $2,3,3$ keys and sends $40$ and $60$ up | 5 | `[25 40 60] / [10 20] [30 35] [45 50 55] [70 80 90]` |
| 65, 15, 5 | none | 5 | `[25 40 60] / [5 10 15 20] [30 35] [45 50 55] [65 70 80 90]` |

The program that checks the rules of the B* tree after each insertion accepts all these trees. The B-tree of order $5$ built by the same keys has $5$ nodes too, because the B* trees of order $5$ are B-trees. For larger orders the difference is clear, as the next table shows.

*Cost.* The descent reads $l$ nodes. Each level that overflows reads one sibling, and the root does not, so at most $2l-1$ nodes are read. Each overflow at a non-root level writes at most $3$ nodes, and the split of the root writes $3$, so at most $3l$ nodes are written. A three-way split writes $3$ nodes where a B-tree split writes $2$, but it happens less often, since the nodes are filled up before a split.

The table gives the number of nodes after ascending insertion of the keys $1,\ldots,N$ into a B tree and into a B* tree of the same order. The fill is $N/(p(m-1))$. The B* fills are close to $r/(m-1)$, which is $2/3$ for $m=7$ and $m=121$, $5/8$ for $m=9$ and $3/5$ for $m=11$.

| $m$ | $N$ | B: nodes | B: fill | B: height | B*: nodes | B*: fill | B*: height |
|---|---|---|---|---|---|---|---|
| 5 | 1000 | 498 | 0.5020 | 6 | 494 | 0.5061 | 6 |
| 7 | 1000 | 331 | 0.5035 | 5 | 249 | 0.6693 | 4 |
| 9 | 1000 | 249 | 0.5020 | 4 | 198 | 0.6313 | 4 |
| 11 | 1000 | 198 | 0.5051 | 4 | 165 | 0.6061 | 4 |
| 121 | 100000 | 1666 | 0.5002 | 3 | 1250 | 0.6667 | 3 |

**Definition C6.6.2.4.18 (the leaf variant of the B-tree).** Let $m\ge3$ and let $M\ge1$. In a tree of the leaf variant, all records stand in leaf pages. A leaf page holds at least $\lceil M/2\rceil$ and at most $M$ keys (the root may be a single leaf page with fewer). The branch nodes form a B-tree skeleton: a branch node with $k$ children has $k-1$ separators, a separator is a copy of the least key of the subtree to its right, and the rules for the number of children are those of the B-tree of order $m$. The search follows the child $i$ where $i$ is the number of separators not larger than $K$, and it ends at a leaf page.

Node: 6.2.4-def-leaf-variant · Lean: not yet stated

*Explanation.* This is the B+-tree. Most systems also link each leaf page to the next one in key order, so that the file can be read in order without the branch nodes. Branch nodes hold only keys, not records, so a branch node can have many children even if records are long. The price is that every search reads a leaf page, and the keys that are separators are stored twice.

*Example.* Take $m=5$, $M=3$ and the keys $2,5,8,11,14,17,20,23$. The leaf pages are $[2\ 5\ 8]$, $[11\ 14]$ and $[17\ 20\ 23]$, and the root has the separators $11$ and $17$. In the search for $14$ only the separator $11$ is not larger than $14$, so $i=1$ and the leaf page is $[11\ 14]$. In the search for $17$ the separators $11$ and $17$ are not larger, so $i=2$ and the page $[17\ 20\ 23]$.

*Example.* Take $m=3$, $M=2$ and the leaf pages $[1\ 2]$, $[4\ 5]$, $[7\ 8]$, $[10\ 11]$. The root has the separator $7$, and its children have the separators $4$ and $10$. The search for $5$ takes the left child, where $i=1$ since $4\le5$, so it reads the page $[4\ 5]$. The search for $9$ takes the right child, where $i=0$, so the page $[7\ 8]$ and the key is absent.

*Height.* If the tree has $L$ leaf pages and $l$ levels of branch nodes, the proof of the height theorem with $a_l=L$ gives $2c^{l-1}\le L\le m^l$. A search reads $l+1$ pages.

### The exercises

The table lists the $10$ exercises of Section 6.2.4. The Solution column names the solutions in X3. Exercises 6.2.4-1 and 6.2.4-2 are insertions into a given tree, without and with the overflow rule. Exercise 6.2.4-3 asks for the first key that raises the height, for ascending keys, in three variants. Exercise 6.2.4-4 asks for insertion in a tree where the nodes are at least three quarters full, and Exercise 6.2.4-5 for the least size of a node with keys of variable length. Exercise 6.2.4-6 is the deletion of the third file, and Exercise 6.2.4-7 asks for concatenation. Exercise 6.2.4-8 is a generating function analysis of a tree with several keys per page. Exercise 6.2.4-9 asks whether the B-tree can find an item by its position, and Exercise 6.2.4-10 concerns many simultaneous users.

| Exercise | Rating | Markers | Solution |
|---|---|---|---|
| 6.2.4-1 | 10 |  | X3, Exercise 6.2.4-1 |
| 6.2.4-2 | 15 |  | X3, Exercise 6.2.4-2 |
| 6.2.4-3 | 23 | ▶ | X3, Exercise 6.2.4-3 |
| 6.2.4-4 | 21 |  | X3, Exercise 6.2.4-4 |
| 6.2.4-5 | 21 | ▶ | X3, Exercise 6.2.4-5 |
| 6.2.4-6 | 23 |  | X3, Exercise 6.2.4-6 |
| 6.2.4-7 | 28 |  | X3, Exercise 6.2.4-7 |
| 6.2.4-8 | 37 | ▶ HM | X3, Exercise 6.2.4-8 |
| 6.2.4-9 | 22 |  | X3, Exercise 6.2.4-9 |
| 6.2.4-10 | 35 | ▶ | X3, Exercise 6.2.4-10 |

### Lean

The Markov chain, the ascending theorem and the B* tree are not stated in Lean yet.

### Notes and history

The B* tree is the form of the overflow idea of Bayer and McCreight with three-way splitting. The experiments of E. McCreight with $10$ page buffers and $m=121$ show the effect of the overflow rule, used there with two-way splitting and not with the three-way split of the B* tree. With ascending keys, $100000$ insertions made a tree of $835$ nodes, which is one more than the least possible number $\lceil100000/120\rceil=834$, with $22$ real reads and $857$ real writes. With $5000$ random keys the tree had $48$ nodes with the overflow rule and $62$ without it, which are fills of $87$ and $67$ percent. A buffer pool that keeps the pages used last makes the top levels cost nothing, so the cost in reads is below the height.

The cost of the fuller nodes of the B* tree is a slower insertion, and B. Zhang and M. Hsu gave an approximate analysis of this trade (Acta Informatica 26 (1989), 421 to 438). In the other direction, T. Johnson and D. Shasha studied trees that let nodes fall below half full when insertions are more frequent than deletions (J. Comput. Syst. Sci. 47 (1993), 45 to 76). Finer analyses of the fill under random insertion than the one of Yao are due to B. Eisenbarth, N. Ziviani, G. H. Gonnet, K. Mehlhorn and D. Wood (Information and Control 55 (1982), 125 to 174) and to R. A. Baeza-Yates (Acta Informatica 26 (1989), 439 to 471).

The splitting rule does not need the same order on every level, so a tree may have its own bounds $m_k$ on each level. T. H. Martin observed that the rule also works for keys of variable length if each node is only required to be about half full of data, as long as no key is very long; exercise 6.2.4-5 measures the risk. S. P. Ghosh and M. E. Senko suggested leaf pages of several consecutive disk pages, searched by interpolation (JACM 16 (1969), 569 to 579). D. Comer surveyed the early B-tree systems, among them the VSAM method of IBM (Computing Surveys 11 (1979), 121 to 137). Two later structures share the name SB-tree: the one of P. E. O'Neil keeps neighbouring records on the same track (Acta Informatica 29 (1992), 241 to 265), and the one of P. Ferragina and R. Grossi puts a Patricia tree of 6.3 in each node to search long strings (STOC 27 (1995), 693 to 702).
