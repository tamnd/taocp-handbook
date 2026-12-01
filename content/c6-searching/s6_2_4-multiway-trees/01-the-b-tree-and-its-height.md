---
title: The B-tree and its height
follows: "6.2.4"
nodes: ["6.2.4-def-b-tree", "6.2.4-lem-leaves", "6.2.4-thm-height", "6.2.4-alg-search"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The B-tree and its height

### Overview

A binary tree of $10^6$ keys has at least $20$ levels, and each level costs one read from the disk. The disk reads a page of a few thousand characters in nearly the same time as one character. So a node should fill a page, and the tree should branch in many directions at once. This part defines the B-tree of order $m$, proves that its height is at most about $\log_{m/2}N$, and gives the search. It uses the search trees of 6.2.2 and the two-three trees of 6.2.3, which are the B-trees of order $3$.

### The ideas

**A node is a sorted array with a pointer between keys.** A node with $j$ keys $K_1<\cdots<K_j$ has $j+1$ pointers $P_0,\ldots,P_j$. The pointer $P_i$ leads to the keys between $K_i$ and $K_{i+1}$. The search reads the node, finds the place of the argument among $K_1,\ldots,K_j$, and follows one pointer.

**Every leaf is on one level.** The leaves hold no data. Each stands for a gap between the keys. A search that fails ends at a leaf. If all leaves lie on one level, then all failing searches cost the same number of reads, and the tree cannot lean to one side.

**Every node but the root is at least half full.** This rule bounds the height. A level with $a$ nodes has at least $a\lceil m/2\rceil$ nodes on the next level, so the number of levels is at most a logarithm of $N$ to the base $\lceil m/2\rceil$.

**The page model.** One read costs a fixed time (the move of the arm and the turn of the disk) plus a time proportional to $m$ for the transfer. The number of reads is about $\log_{m/2}N$, so the total time is about $\log_{m/2}N\cdot(a+bm)$ for two constants $a$ and $b$. This function of $m$ has a broad minimum, so the exact size of the page matters little.

### Definitions, results and proofs

**Definition C6.6.2.4.1 (B-tree of order $m$).** Let $m\ge3$ and $c=\lceil m/2\rceil$. A B-tree of order $m$ is a rooted tree whose nodes are leaves and branch nodes, with these properties. (1) A branch node has $k$ children and $k-1$ keys in increasing order; if it is the root, $2\le k\le m$, and if it is not the root, $c\le k\le m$. (2) All leaves are on the same level, and a leaf has no child and holds no key. (3) The keys are in symmetric order: for a branch node with keys $K_1<\cdots<K_{k-1}$ and children $P_0,\ldots,P_{k-1}$, every key in the subtree of $P_i$ is larger than $K_i$ and smaller than $K_{i+1}$, with $K_0=-\infty$ and $K_k=+\infty$.

Node: 6.2.4-def-b-tree · Lean: not yet stated

*Explanation.* A tree with one leaf and no key is also a B-tree, the empty tree. The root is at level $0$. If the leaves are at level $l$, the number $l$ is the height, which is the number of levels of branch nodes. A node holds at most $m-1$ keys. A branch node that is not the root holds at least $c-1$ keys. The root holds at least one key, unless the tree is empty. The keys of the whole tree, read in symmetric order, increase from left to right.

*Example.* Take $m=5$, so $c=3$. The tree below has the height $2$. The root has the keys $44$ and $71$ and three children. The three nodes of level $1$ have $4$, $2$ and $2$ keys, which lie between $c-1=2$ and $m-1=4$. A node with $k-1$ keys has $k$ leaves under it, not drawn. Symmetric order gives $9,17,29,38,44,51,62,71,83,95$.

```text
level 0:                  [ 44   71 ]
level 1:   [ 9 17 29 38 ]   [ 51 62 ]   [ 83 95 ]
level 2:   5 leaves         3 leaves    3 leaves
```

*Example.* Take $m=3$, so $c=2$. This is a two-three tree. The root $[30]$ has two children: $[10\ 20]$ with three leaves and $[40]$ with two leaves. The height is $2$ and the tree stores $N=4$ keys.

```text
level 0:            [ 30 ]
level 1:     [ 10 20 ]     [ 40 ]
level 2:     3 leaves      2 leaves
```

**Lemma C6.6.2.4.2 (leaves and keys).** A B-tree with $N$ keys has $N+1$ leaves.

Node: 6.2.4-lem-leaves · Lean: not yet stated

*Explanation.* Each leaf stands for one gap between the keys in symmetric order, and $N$ keys leave $N+1$ gaps. The proof below counts nodes and does not use the order.

*Example.* The first tree above has $10$ keys and $5+3+3=11$ leaves. The second has $4$ keys and $3+2=5$ leaves.

*Proof.* Let the tree have $p$ branch nodes and $L$ leaves. Every node except the root is the child of exactly one node, so the number of children over all branch nodes is $p+L-1$. A branch node with $k$ children has $k-1$ keys, so the number of keys is the sum of $(k-1)$ over the branch nodes, which is $(p+L-1)-p=L-1$. So $L=N+1$. For the empty tree, $p=0$, $L=1$ and $N=0$. $\square$

**Theorem C6.6.2.4.3 (height of a B-tree).** Let $T$ be a B-tree of order $m$ with $N\ge1$ keys and height $l$, and let $c=\lceil m/2\rceil$. Then $2c^{\,l-1}\le N+1\le m^{\,l}$, so $\log_m(N+1)\le l\le 1+\log_c\frac{N+1}{2}$.

Node: 6.2.4-thm-height · Lean: not yet stated

*Proof plan.* Count the nodes level by level. The root has at least $2$ children, and every other branch node has at least $c$ children, so the levels grow at least by the factor $c$ from level $1$ on. Each branch node has at most $m$ children, so the levels grow at most by the factor $m$. The last level is the level of the leaves, and the lemma gives its size.

*Explanation.* The upper bound on $l$ is the bound for the worst case of a search: no search reads more than $l$ nodes. The lower bound says that no B-tree of order $m$ is lower than $\log_m(N+1)$, as for a complete $m$-ary tree.

*Example.* Take $m=199$, so $c=100$, and $N=1\,999\,998$. Then $N+1=1\,999\,999<2\cdot100^3=2\,000\,000$, so $l-1<3$ and $l\le3$. For $N=1\,999\,999$ the bound allows $l=4$, and the tree with $l=4$ exists: the root has $2$ children and every other branch node has $100$ children.

*Example.* Take $m=5$, so $c=3$, and $N=1000$. Then $1+\log_3(500.5)\approx6.66$, so $l\le6$. Also $\log_5(1001)\approx4.29$, so $l\ge5$. A B-tree of order $5$ with $1000$ keys has height $5$ or $6$.

*Proof.* Let $a_j$ be the number of nodes on level $j$, for $0\le j\le l$. Then $a_0=1$ and $a_l=N+1$ by the lemma. Since $N\ge1$, the root is a branch node, so $l\ge1$.

Lower count. The root has at least $2$ children, so $a_1\ge2$. A branch node on level $j$ with $1\le j\le l-1$ has at least $c$ children, so $a_{j+1}\ge c\,a_j$. By induction on $j$, $a_j\ge2c^{j-1}$ for $1\le j\le l$. For $j=l$ this is $N+1\ge2c^{l-1}$.

Upper count. Every branch node has at most $m$ children, so $a_{j+1}\le m\,a_j$ for $0\le j\le l-1$. By induction $a_j\le m^j$, and for $j=l$ this is $N+1\le m^l$.

Take logarithms. From $2c^{l-1}\le N+1$ get $l-1\le\log_c\frac{N+1}2$. From $N+1\le m^l$ get $l\ge\log_m(N+1)$. $\square$

The bounds are sharp. If the root has $2$ children and every other branch node has exactly $c$ children, then $N+1=2c^{l-1}$. If every branch node has $m$ children, then $N+1=m^l$. The table gives the least and the greatest number of keys of a B-tree of the height $l$, which are $2c^{l-1}-1$ and $m^l-1$. The least value for $l=1$ is $1$, because the root of a non-empty tree holds a key. The table is computed by a program from these two formulas.

| $l$ | $m=5$: least | $m=5$: greatest | $m=7$: least | $m=7$: greatest | $m=199$: least | $m=199$: greatest |
|---|---|---|---|---|---|---|
| 1 | 1 | 4 | 1 | 6 | 1 | 198 |
| 2 | 5 | 24 | 7 | 48 | 199 | 39600 |
| 3 | 17 | 124 | 31 | 342 | 19999 | 7880598 |
| 4 | 53 | 624 | 127 | 2400 | 1999999 | 1568239200 |

### Algorithms and programs

**Algorithm C6.6.2.4.4 (search in a B-tree).** Input: a B-tree of order $m$ with the root `root`, and a key $K$. Output: the pair (node, index) of $K$, or the answer "absent". A node $x$ has `nkeys[x]` $=j$, the keys `key[x][1..j]`, the children `child[x][0..j]`, and a flag `bottom[x]`, which is true when the children are leaves.

Node: 6.2.4-alg-search · Lean: not yet stated

*The idea.* Read a node, find the number $i$ of keys smaller than $K$, and look at the next key. If it equals $K$, stop. Otherwise the subtree of `child[x][i]` is the only place where $K$ can be. If the node is a bottom node, that place is a leaf, and $K$ is absent.

*The steps.*

```text
function btree_search(K, root):
    x <- root
    loop:
        j <- nkeys[x]
        i <- the number of t in 1..j with key[x][t] < K     // sequential or binary search
        if i < j and key[x][i+1] = K:
            return (x, i+1)
        if bottom[x]:
            return absent
        x <- child[x][i]                                    // one read
```

*Invariant.* At the head of the loop, if $K$ is in the tree, then $K$ is in the subtree of $x$. This is true for the root. After the test, $i$ keys of $x$ are smaller than $K$ and, since $K$ is not equal to $key[x][i+1]$, all keys from $i+1$ on are larger. By the rule 3 of the definition, $K$ can be only in the subtree of `child[x][i]`.

*Termination.* The level of $x$ grows by one in each pass, and the loop stops at a bottom node at the latest. So the loop runs at most $l$ times.

*A worked run.* Use the first tree of the examples, with $m=5$.

| argument | node read | keys smaller than $K$ | action |
|---|---|---|---|
| $62$ | root $[44\ 71]$ | $i=1$ | $key[2]=71\ne62$, go to child 1 |
| $62$ | $[51\ 62]$ | $i=1$ | $key[2]=62$, found: return (node, 2) |
| $40$ | root | $i=0$ | $key[1]=44\ne40$, go to child 0 |
| $40$ | $[9\ 17\ 29\ 38]$ | $i=4=j$ | bottom node, absent |
| $100$ | root | $i=2=j$ | go to child 2 |
| $100$ | $[83\ 95]$ | $i=2=j$ | bottom node, absent |

Each search reads $2$ nodes, which is the height. A failing search ends at the leaf in the gap where $K$ would be.

*Cost.* The search reads at most $l$ nodes. In a node with $j\le m-1$ keys, a binary search needs at most $\lfloor\lg j\rfloor+1$ comparisons, so the search makes at most $l(\lfloor\lg(m-1)\rfloor+1)$ comparisons. For $m=199$ and $N\le1\,999\,998$ this is at most $3\cdot8=24$ comparisons and $3$ reads. A sequential search needs up to $m-1$ comparisons per node, which is better for a small $m$. By the theorem, $l\le1+\log_c\frac{N+1}2$ is the worst case, and the mean over a random file is smaller.

### The exercises

The table of the $10$ exercises of Section 6.2.4 is in the fourth file.

### Lean

The B-tree and the search are not stated in Lean yet.

### Notes and history

The B-tree is due to R. Bayer and E. McCreight, who found it in 1970 (Acta Informatica 1, 1972), and M. Kaufman had the idea at about the same time. Authors differ in the meaning of the word order. In the convention of this chapter, the order is the largest number of children. Some authors call a tree of order $d$ a tree whose nodes have between $d$ and $2d$ keys, which has at most $2d+1$ children, so that the order $m=2d+1$ of this chapter is odd. The two-three tree of 6.2.3 is the B-tree of order $3$.

Before the B-tree, W. I. Landauer proposed an $m$-ary tree in which a level must be nearly full before the next level gets a node (IEEE Trans. EC-12 (1963), 863 to 871). Such a tree is very shallow, but an insertion may have to move keys all over the tree, so it suits a file that is searched much more often than it changes. For a file on disk with few changes, the indexed-sequential organization uses a fixed tree of three levels: the cylinder, the track on the cylinder and the record on the track.
