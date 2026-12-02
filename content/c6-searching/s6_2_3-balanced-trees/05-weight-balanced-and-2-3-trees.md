---
title: Weight-balanced trees and 2-3 trees
follows: "6.2.3"
nodes: ["6.2.3-note-weight", "6.2.3-thm-weight-height", "6.2.3-def-two-three", "6.2.3-thm-two-three-height", "6.2.3-alg-insert-two-three"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Weight-balanced trees and 2-3 trees

### Overview

Balancing the heights of subtrees is one way to keep a search tree shallow, but it is not the only one, and the others show what the height rule is really doing. The weight-balanced tree bounds the ratio of the sizes of the two subtrees at each node and ignores their heights. The 2-3 tree gives up the binary shape: a node holds one or two keys and has two or three children, and all leaves lie at the same depth, so the tree grows only at the root. Each has its own bound on the height and its own repair after an insertion. The part ends with the table of the exercises of Section 6.2.3.

### The ideas

The weight-balanced rule counts nodes instead of levels: at each node, the number of external nodes on the left must be neither much smaller nor much larger than on the right. A node of such a tree gives each child only a fraction of its external nodes, and a bound on the height follows by repeated division.

The 2-3 tree attacks the problem from the other side. It never makes one leaf deeper than another. A full leaf splits and sends its middle key to its parent, and a new level appears only when the root splits, which moves every leaf down by one level together.

The three rules store different things. The height-balanced tree stores a factor in each node, the weight-balanced tree needs the sizes of the subtrees, and the 2-3 tree stores one or two keys in a node and no factor at all.

### Definitions, results and proofs

**Definition C6.6.2.3.26 (weight-balanced tree).** For a node with a left subtree of $l$ nodes and a right subtree of $r$ nodes, write $l'=l+1$ and $r'=r+1$ for the numbers of external nodes. The node is weight-balanced if
$$\sqrt2-1<\frac{l'}{r'}<\sqrt2+1.$$

Node: 6.2.3-note-weight · Lean: not yet stated

A tree is weight-balanced if every node is weight-balanced. The empty tree is weight-balanced. The condition is symmetric: if $l'/r'$ lies in the interval, so does $r'/l'$, because $(\sqrt2-1)(\sqrt2+1)=1$. The ratio $1$ lies in the interval, so a perfect tree is weight-balanced.

The tree `2(1,4(3,.))` has four nodes. At the root $l'=2$ and $r'=3$, and $2/3$ lies between $0.414$ and $2.414$. At the node $4$ the numbers are $l'=2$ and $r'=1$, and the ratio $2$ is less than $2.414$, and the nodes $1$ and $3$ have the ratio $1$, so the tree is weight-balanced. The tree `1(.,2(.,3))` is not: at the root $l'=1$ and $r'=3$, and $1/3<0.414$. The same tree is not height-balanced either, but the two rules do not always agree, as the table below shows.

**Theorem C6.6.2.3.27 (height of a weight-balanced tree, added by C6).** A weight-balanced tree with $N\ge1$ internal nodes has the height $h\le2\lg(N+1)-1$.

Node: 6.2.3-thm-weight-height · Lean: not yet stated

Each step down keeps less than $1/\sqrt2$ of the external nodes, so two steps at least halve them. This gives a bound weaker than the bound $1.4405\lg(N+2)$ of the height-balanced tree. For $N=1$ the tree has the height $1=2\lg2-1$, so the bound is reached. In general it is far from sharp. The largest height of a weight-balanced tree with $N$ nodes, found by a recurrence over the size of the left subtree, is $17$ for $N=1000$, below the bound $18.93$, and for every $N$ with $2\le N<3000$ the ratio of the largest height to $\lg(N+1)$ stays below $1.79$.

*Proof.* The idea is that each node hands less than a fixed fraction of its external nodes to either child, and a path of length $h-1$ must then end in a subtree that is too small to exist. Let a node have $l'$ external nodes on the left and $r'$ on the right. From $l'/r'<\sqrt2+1$ follows $l'/(l'+r')<(\sqrt2+1)/(\sqrt2+2)=1/\sqrt2$. The same holds for $r'$, by the symmetry of the condition. So each child has less than $1/\sqrt2$ of the external nodes of its parent. The root has $N+1$ external nodes. Let $h\ge2$ and take an internal node $v$ on the level $h-1$, counting the root as level $0$. It exists because the height is $h$, and its subtree has at least $2$ external nodes. Going down $h-1$ steps from the root gives $2<(N+1)\,2^{-(h-1)/2}$. So $2^{(h+1)/2}<N+1$ and $h<2\lg(N+1)-1$. For $h=1$ the tree has $N=1$ and the bound holds with equality. $\square$

Height balance and weight balance give different families of trees, and counting the trees of each family for $N$ nodes shows how different. A height-balanced tree is counted if every node has subtrees whose heights differ by at most $1$, and both counts come from a recurrence over the size of the left subtree, evaluated in exact integers.

| $N$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| height-balanced | 1 | 1 | 2 | 1 | 4 | 6 | 4 | 17 | 32 | 44 | 60 | 70 | 184 | 476 | 872 |
| weight-balanced | 1 | 1 | 2 | 1 | 4 | 6 | 4 | 17 | 32 | 44 | 56 | 102 | 248 | 476 | 872 |

The two rows agree up to $N=9$, differ at $N=10,11,12$, and agree again at $N=13,14$. The count for $N=3$ is $1$ in both rows, because the path of three nodes is in neither family and the full tree is in both.

The 2-3 tree is a different kind of object, and its definition has to say what the balance is.

**Definition C6.6.2.3.28 (2-3 tree).** A 2-3 tree is either empty, or a tree in which every internal node has either one key and two children (a 2-node), or two keys and three children (a 3-node), and all the leaves are at the same depth. The keys of a node are in increasing order, and the keys of each child lie between the keys that surround it in the parent. A leaf has one or two keys and no children. The height is the number of levels, so the empty tree has height $0$ and a single leaf has height $1$.

Node: 6.2.3-def-two-three · Lean: not yet stated

The tree `[40]{[20],[60]}` has a 2-node as root with two leaf children, so its height is $2$ and it has $3$ keys. The tree `[20 40]{[10],[30],[50 60]}` has a 3-node as root and three leaves, so its height is $2$ and it has $6$ keys. A tree whose root is a 2-node with one leaf and one 2-node child is not a 2-3 tree, because the leaves would lie at different depths.

All the leaves are on one level, so the number of keys is squeezed between a binary and a ternary tree.

**Theorem C6.6.2.3.29 (height of a 2-3 tree).** A 2-3 tree of height $h$ has between $2^h-1$ and $3^h-1$ keys. So a 2-3 tree with $N$ keys has $\log_3(N+1)\le h\le\lg(N+1)$.

Node: 6.2.3-thm-two-three-height · Lean: not yet stated

The tree is as shallow as a ternary tree at best and as deep as a binary tree at worst, and never worse than $\lg(N+1)$. For $h=3$ the bounds are $7$ and $26$ keys: the tree with $7$ keys has only 2-nodes, and the tree with $26$ keys has only 3-nodes. The tree `[40]{[20 30]{[5 10],[22 25],[35]},[60]{[50],[70]}}` of the run below has height $3$ and $11$ keys, and $7\le11\le26$.

| $h$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| fewest keys $2^h-1$ | 0 | 1 | 3 | 7 | 15 | 31 |
| most keys $3^h-1$ | 0 | 2 | 8 | 26 | 80 | 242 |

*Proof.* The idea is to count the nodes level by level, since every level is full in the sense that every inner node has two or three children. Count the levels from the root, which is level $1$. All the leaves lie at level $h$, so every node of the levels $1$ to $h-1$ has two or three children. The level $1$ has one node. If level $j$ has $n_j$ nodes and $j<h$, then level $j+1$ has between $2n_j$ and $3n_j$ nodes. By induction on $j$, level $j$ has at least $2^{j-1}$ and at most $3^{j-1}$ nodes. Each node holds one or two keys, so level $j$ holds at least $2^{j-1}$ and at most $2\cdot3^{j-1}$ keys. The sum over $j=1,\ldots,h$ is at least $\sum2^{j-1}=2^h-1$ and at most $\sum2\cdot3^{j-1}=3^h-1$. For $N$ keys, $2^h-1\le N$ gives $h\le\lg(N+1)$, and $N\le3^h-1$ gives $h\ge\log_3(N+1)$. $\square$

### Algorithms and programs

The height bound would be useless if the shape could not be kept after an insertion. The algorithm shows that it can, and that the only moment the height changes is a split of the root.

**Algorithm C6.6.2.3.30 (insertion into a 2-3 tree by splitting).** Input: a 2-3 tree and a new key $K$ not in it. Output: a 2-3 tree with the keys of the old tree and $K$.

Node: 6.2.3-alg-insert-two-three · Lean: not yet stated

Go down to a leaf and put $K$ in it. If the leaf has now three keys, split it into two leaves with the smallest and the largest key, and send the middle key up to the parent. The parent may now have three keys, so split it in the same way. If the root splits, make a new root with the middle key.

```text
function insert_23(root, K):
    if root = nil: return leaf([K])
    path <- [];  X <- root
    while X has children:
        i <- number of keys of X smaller than K
        push (X, i) on path;  X <- child i of X
    insert K into the key list of X, in order
    while X has 3 keys (k1, k2, k3):
        L <- node with key k1 and the first two children of X
        R <- node with key k3 and the last two children of X
        # a leaf has no children
        if path is empty: return new node with key k2 and children L, R
        (Y, i) <- pop path
        in Y: replace child i by L, R, and insert k2 as key number i
        X <- Y
    return root
```

At the top of the loop all nodes except $X$ have one or two keys, $X$ has one to three keys, all leaves are at the same depth, and the order is correct.

Insert $40,20,60,10,30,50,70,25,35,5,22$ in this order into the empty tree.

| key | tree after the insertion | height |
|---|---|---|
| 40 | `[40]` | 1 |
| 20 | `[20 40]` | 1 |
| 60 | `[40]{[20],[60]}` | 2 |
| 10 | `[40]{[10 20],[60]}` | 2 |
| 30 | `[20 40]{[10],[30],[60]}` | 2 |
| 50 | `[20 40]{[10],[30],[50 60]}` | 2 |
| 70 | `[40]{[20]{[10],[30]},[60]{[50],[70]}}` | 3 |
| 25 | `[40]{[20]{[10],[25 30]},[60]{[50],[70]}}` | 3 |
| 35 | `[40]{[20 30]{[10],[25],[35]},[60]{[50],[70]}}` | 3 |
| 5 | `[40]{[20 30]{[5 10],[25],[35]},[60]{[50],[70]}}` | 3 |
| 22 | `[40]{[20 30]{[5 10],[22 25],[35]},[60]{[50],[70]}}` | 3 |

The insertion of $60$ makes the root leaf `[20 40 60]`. It splits, the path is empty, and the new root is `[40]`. The insertion of $70$ is the longest chain: the leaf `[50 60 70]` splits and sends $60$ up, the parent `[20 40 60]` is now too full and sends $40$ up, and since this is the root, a new root appears and the height grows from $2$ to $3$. The insertion of $35$ is a short one: it splits the leaf `[25 30 35]` and sends $30$ up, and the parent `[20]` takes $30$ without a split.

A split replaces a node of three keys by two nodes of one key and sends one key up, so each part has one key and, for an inner node, two children. The parent gains one child and one key: if it had one key it now has two and three children, and if it had two keys it is overfull and splits in turn. The leaves stay at the same depth, because the depth changes only when the root splits, and then every leaf moves down by one level. The descent visits $h\le\lg(N+1)$ nodes and the splits go back up the same path, so the cost is $O(\log N)$.

### The exercises

Most of the exercises of Section 6.2.3 belong to the earlier files, on the height, the rotations, deletion and lists. Exercise 6.2.3-24 asks about a stronger weight condition, and it is the one that belongs to this part: it is a good test of the proof of Theorem C6.6.2.3.27, because it shows how little room the condition leaves.

| Exercise | Rating | Markers | Solution |
|---|---|---|---|
| 6.2.3-1 | 01 |  | X3, Exercise 6.2.3-1 |
| 6.2.3-2 | 16 |  | X3, Exercise 6.2.3-2 |
| 6.2.3-3 | 25 | ▶ M | X3, Exercise 6.2.3-3 |
| 6.2.3-4 | 22 | M | X3, Exercise 6.2.3-4 |
| 6.2.3-5 | 25 | ▶ M | X3, Exercise 6.2.3-5 |
| 6.2.3-6 | 21 | M | X3, Exercise 6.2.3-6 |
| 6.2.3-7 | 27 | M | X3, Exercise 6.2.3-7 |
| 6.2.3-8 | 24 | M | X3, Exercise 6.2.3-8 |
| 6.2.3-9 | 44 | HM | X3, Exercise 6.2.3-9 |
| 6.2.3-10 | 27 | ▶ | X3, Exercise 6.2.3-10 |
| 6.2.3-11 | 24 | M | X3, Exercise 6.2.3-11 |
| 6.2.3-12 | 24 | ▶ | X3, Exercise 6.2.3-12 |
| 6.2.3-13 | 05 |  | X3, Exercise 6.2.3-13 |
| 6.2.3-14 | 11 |  | X3, Exercise 6.2.3-14 |
| 6.2.3-15 | 18 |  | X3, Exercise 6.2.3-15 |
| 6.2.3-16 | 20 | ▶ | X3, Exercise 6.2.3-16 |
| 6.2.3-17 | 21 | ▶ | X3, Exercise 6.2.3-17 |
| 6.2.3-18 | 22 |  | X3, Exercise 6.2.3-18 |
| 6.2.3-19 | 26 | ▶ | X3, Exercise 6.2.3-19 |
| 6.2.3-20 | 40 |  | X3, Exercise 6.2.3-20 |
| 6.2.3-21 | 30 | ▶ | X3, Exercise 6.2.3-21 |
| 6.2.3-22 | 20 | M | X3, Exercise 6.2.3-22 |
| 6.2.3-23 | 20 | M | X3, Exercise 6.2.3-23 |
| 6.2.3-24 | 22 | M | X3, Exercise 6.2.3-24 |
| 6.2.3-25 | 27 |  | X3, Exercise 6.2.3-25 |
| 6.2.3-26 | 40 |  | X3, Exercise 6.2.3-26 |
| 6.2.3-27 | 23 | ▶ M | X3, Exercise 6.2.3-27 |
| 6.2.3-28 | 41 |  | X3, Exercise 6.2.3-28 |
| 6.2.3-29 | 47 | M | X3, Exercise 6.2.3-29 |
| 6.2.3-30 | 26 |  | X3, Exercise 6.2.3-30 |
| 6.2.3-31 | 34 |  | X3, Exercise 6.2.3-31 |
| 6.2.3-32 | 27 | M | X3, Exercise 6.2.3-32 |
| 6.2.3-33 | 25 | ▶ | X3, Exercise 6.2.3-33 |

### Lean

Lean defines the weight of a tree as its number of external nodes, and it states the strengthened condition of Exercise 6.2.3-24 and proves that only perfect trees satisfy it. The weight-balanced trees of the definition above, their height and the 2-3 trees are not formalized, so the bounds of this part rest on the proofs in the text.

### Notes and history

The height-balanced tree is due to G. M. Adelson-Velsky and E. M. Landis (1962). The weight-balanced trees were studied by J. Nievergelt, E. M. Reingold and C. K. Wong. Section 6.2.3 of TAOCP notes that the single and the double rotations also keep the weight balance under insertion, although one insertion may need several of them, and that the rank field already holds the left weight. The 2-3 trees were introduced by J. E. Hopcroft in 1970 and are described in Chapter 4 of the book of Aho, Hopcroft and Ullman (1974). R. Bayer (1971) represented a 2-3 tree as a binary tree with one bit per node, and the later red-black trees grew from this idea (R. Bayer 1972, L. J. Guibas and R. Sedgewick 1978).
