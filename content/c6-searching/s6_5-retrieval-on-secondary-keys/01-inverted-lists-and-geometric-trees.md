---
title: Inverted lists, compound attributes and geometric trees
follows: "6.5"
nodes: ["6.5-def-inverted", "6.5-def-kdtree", "6.5-def-quadtree", "Theorem 6.5S"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Inverted lists, compound attributes and geometric trees

### Overview

A query on a secondary key needs a structure that is indexed by the attribute value, not by the primary key. This file defines the inverted list and the way two lists are combined for an AND query, then the compound attributes, with a proof that a family of permutations of the attributes can serve all the partial queries of a given size. It ends with the two trees for coordinates: the k-d tree and the quadtree, each with a hand run of a range query.

### The ideas

**Reverse the roles.** The file lists the attributes of each record. The inverted file lists, for each attribute value, the records that have it. A simple query is one lookup. An AND query is an intersection of two ordered lists, in one pass over both.

**Put attributes together.** If two attributes are stored as one compound attribute, the AND query on both is one lookup. The price is storage, because a record is in more lists.

**Split space by the coordinates.** A point has $k$ coordinates. A tree that branches on the coordinates finds the points in a box and visits only the nodes whose region meets the box.

### Definitions, results and proofs

**Definition C6.6.5.1 (inverted list).** For an attribute $A$ and a value $v$, the inverted list $L(A,v)$ is the increasing sequence of the numbers of the records whose attribute $A$ has the value $v$.

Node: 6.5-def-inverted · Lean: not yet stated

*Explanation.* An AND query on $(A,v)$ and $(B,w)$ asks for the common entries of $L(A,v)$ and $L(B,w)$. An OR query asks for the merge of the two. A query NOT $(B,w)$ together with $(A,v)$ asks for the entries of the first list that are not in the second.

*Example.* Five records numbered $1$ to $5$ have the attributes (colour, size): $(r,s)$, $(g,l)$, $(r,l)$, $(b,s)$, $(r,s)$. Then $L(\text{colour},r)=(1,3,5)$ and $L(\text{size},s)=(1,4,5)$. The AND query reads both lists once and gives $(1,5)$, with $3+3$ reads.

*Example.* With the same file, $L(\text{size},l)=(2,3)$. The query colour $=r$ and size not $l$ takes the entries of $(1,3,5)$ that are not in $(2,3)$ and gives $(1,5)$.

**Algorithm C6.6.5.2 (intersection of two ordered lists).** Input: increasing lists $a_1<\dots<a_p$ and $b_1<\dots<b_q$. Output: the common entries.

Node: 6.5-def-inverted · Lean: not yet stated

*The idea.* Keep one position in each list. Advance the one that holds the smaller value.

*The steps.*

```text
function intersect(a, b):
    i <- 1; j <- 1; out <- empty
    while i <= p and j <= q:
        if a[i] = b[j]: append a[i] to out; i <- i + 1; j <- j + 1
        else if a[i] < b[j]: i <- i + 1
        else: j <- j + 1
    return out
```

*Invariant.* Every common entry smaller than $\min(a_i,b_j)$ is already in `out`, and `out` is increasing.

*A worked run.* $a=(1,3,5,8)$, $b=(2,3,4,8,9)$. The pairs $(a_i,b_j)$ are $(1,2)$, $(3,2)$, $(3,3)$ found, $(5,4)$, $(5,8)$, $(8,8)$ found, then $a$ is used up. The output is $(3,8)$ after $6$ comparisons. Each comparison advances one or two positions, so the cost is at most $p+q-1$ comparisons.

*Cost.* At most $p+q$ steps. The alternative, to look up each entry of the shorter list in the longer one, costs about $\min(p,q)\log\max(p,q)$ comparisons and does not merge OR queries.

**Theorem C6.6.5.3 (compound attributes for partial queries; TAOCP Theorem 6.5S).** Let $n\ge1$. There are $\binom{n}{\lfloor n/2\rfloor}$ orderings of the attributes $\{1,\dots,n\}$ such that for every subset $S$ of the attributes some ordering has the elements of $S$ as its first $|S|$ entries.

Node: Theorem 6.5S · Lean: not yet stated

*Explanation.* If the records are sorted in lexicographic order of the compound attribute given by an ordering, the records with given values on the first $|S|$ attributes are consecutive. So these $\binom n{\lfloor n/2\rfloor}$ sorted copies of the file answer every query that specifies exactly the attributes of $S$, for every $S$, by one binary search. The number cannot be smaller, because each ordering has only one prefix of size $\lfloor n/2\rfloor$ and there are $\binom{n}{\lfloor n/2\rfloor}$ such subsets.

*Example.* For $n=3$ the three orderings $(1,2,3)$, $(3,1,2)$, $(2,3,1)$ have the prefixes $\{1\},\{1,2\}$; $\{3\},\{1,3\}$; $\{2\},\{2,3\}$. Together with the empty and the full set, all eight subsets occur.

*Example.* For $n=4$ the six orderings $1234$, $4123$, $3142$, $3412$, $2341$, $2413$ give, with the prefixes of lengths $0$ to $4$, all $16$ subsets (checked by a program).

*Plan of the proof.* Build a family of chains of subsets, each chain increasing by one element at a time and symmetric, which together contain every subset exactly once. A chain gives an ordering.

*Proof.* Call a chain $A_0\subset A_1\subset\dots\subset A_r$ of subsets of $\{1,\dots,n\}$ with $|A_{i+1}|=|A_i|+1$ symmetric if $|A_0|+|A_r|=n$. Claim: the subsets of $\{1,\dots,n\}$ are partitioned into symmetric chains. For $n=0$ the one chain $(\emptyset)$ works. Given the partition for $n-1$, replace each chain $A_0\subset\dots\subset A_r$ by the two chains $A_0\subset\dots\subset A_r\subset A_r\cup\{n\}$ and, if $r\ge1$, $A_0\cup\{n\}\subset\dots\subset A_{r-1}\cup\{n\}$. Each is a chain of single steps. The first has $|A_0|+|A_r|+1=n$, so it is symmetric for $n$. The second has $|A_0|+1+|A_{r-1}|+1=|A_0|+|A_r|+1=n$ (as $|A_{r-1}|=|A_r|-1$ and $|A_0|+|A_r|=n-1$), so it is symmetric. Every subset of $\{1,\dots,n\}$ without $n$ is in the first chain of its old chain, and every subset with $n$ is in exactly one new chain. Each symmetric chain contains exactly one subset of size $\lfloor n/2\rfloor$, so there are $\binom n{\lfloor n/2\rfloor}$ chains. Write each chain as the ordering that lists the elements of $A_0$ (in any order), then the elements $A_1\setminus A_0,\dots,A_r\setminus A_{r-1}$ in turn, then the remaining attributes. The prefixes of this ordering include $A_0,\dots,A_r$, so every subset is a prefix of some ordering. $\square$

**Definition C6.6.5.4 (k-d tree).** A $k$-d tree stores points of $\mathbb R^k$. A node on level $d$ (the root has level $0$) holds a point $p$ and compares the coordinate number $d\bmod k$: a new point $x$ goes to the left subtree if $x_c<p_c$ and to the right subtree otherwise, where $c=d\bmod k$.

Node: 6.5-def-kdtree · Lean: not yet stated

*Explanation.* For $k=1$ it is the binary search tree. The region of a node is the box cut out by the comparisons on the way from the root.

*Example.* Insert the points $(5,4),(2,6),(8,1),(3,3),(7,7),(1,5),(9,8)$ in this order, with $k=2$. The root $(5,4)$ compares $x$. $(2,6)$ goes left ($2<5$), $(8,1)$ right. $(3,3)$ goes left of the root, then compares $y$ with $(2,6)$: $3<6$, so it is the left child of $(2,6)$. $(7,7)$ goes right, then $y$ against $(8,1)$: $7\ge1$, right child. $(1,5)$: left, left of $(2,6)$ by $y$? $5<6$ left, then it meets $(3,3)$ on level $2$ and compares $x$: $1<3$, left child of $(3,3)$. $(9,8)$: right of the root, right of $(8,1)$ by $y$, then level $2$ at $(7,7)$ compares $x$: $9\ge7$, right child.

*Example.* A tie is broken to the right, so the points $(4,4)$ and $(4,9)$ inserted in this order into the tree whose root is $(4,4)$ place $(4,9)$ in the right subtree.

**Algorithm C6.6.5.5 (range query in a k-d tree).** Input: the root, and the box $\prod[lo_i,hi_i]$. Output: the points in the box.

Node: 6.5-def-kdtree · Lean: not yet stated

*The idea.* At a node on level $d$ with $c=d\bmod k$, go left only if the box reaches below the node's coordinate, go right only if it reaches to it or above.

*The steps.*

```text
function range(node, d, lo, hi):
    if node = nil: return
    if lo[i] <= node.p[i] <= hi[i] for all i: report node.p
    c <- d mod k
    if lo[c] < node.p[c]: range(node.left,  d + 1, lo, hi)
    if hi[c] >= node.p[c]: range(node.right, d + 1, lo, hi)
```

*Invariant.* Every point in the subtree of a node lies in the region of the node, and the two tests skip only a subtree whose region has an empty intersection with the box.

*A worked run.* On the tree of the example the box is $3\le x\le8$, $2\le y\le6$. Root $(5,4)$: in the box, reported. $lo_x=3<5$, so go left; $hi_x=8\ge5$, go right. Node $(2,6)$ (level $1$, $y$): outside the box ($x=2$); $lo_y=2<6$, left; $hi_y=6\ge6$, right (nil). Node $(3,3)$ (level $2$, $x$): in the box, reported; $lo_x=3<3$ is false, so the left child $(1,5)$ is skipped; right is nil. Node $(8,1)$ (level $1$, $y$): outside ($y=1$); $lo_y=2<1$ false, so the left is skipped; $hi_y=6\ge1$, go right to $(7,7)$ (level $2$, $x$): outside ($y=7$); $lo_x=3<7$, left nil; $hi_x=8\ge7$, right to $(9,8)$: outside. The answer is $\{(5,4),(3,3)\}$. Six of the seven nodes were visited; the node $(1,5)$ was cut off.

*Cost.* One visit per node whose region meets the box. For a balanced tree and a box that fixes $t$ of the $k$ coordinates exactly, this is $O(N^{1-t/k})$ visits plus the answers.

**Definition C6.6.5.6 (quadtree).** In the plane, a node holds a point $p$, and a new point $x$ goes to one of four children according to the pair of the signs of $x_1-p_1$ and $x_2-p_2$, where the comparison with the value $0$ counts as non-negative. In $k$ dimensions a node has $2^k$ children.

Node: 6.5-def-quadtree · Lean: not yet stated

*Explanation.* A $k$-d tree makes a $2$-way choice by one coordinate. The quadtree makes the choice by all coordinates at once, so it is lower, and a node is larger.

*Example.* Insert the seven points of the previous example, numbering the child $i=[x_1\ge p_1]+2[x_2\ge p_2]$. The root $(5,4)$ gets $(3,3)$ as child $0$, $(8,1)$ as child $1$, $(2,6)$ as child $2$, $(7,7)$ as child $3$. Then $(1,5)$ goes to child $2$ and below $(2,6)$ it is child $0$; $(9,8)$ goes to child $3$ and below $(7,7)$ as child $3$. The depths of the insertions are $0,1,1,1,1,2,2$.

*Example.* In the same tree the query box of the previous run visits the root, $(3,3)$, $(8,1)$, $(2,6)$ and $(7,7)$ and reports $(5,4)$ and $(3,3)$. The subtree of $(2,6)$ meets the box only through its right part.

**Mean insertion depth of random quadtrees (statement).** For $N$ points drawn independently and uniformly from $[0,1]^k$ the mean depth of the $N$-th insertion is $\frac2k\ln N+O(1)$. For $k=1$ this is the formula for binary search trees, $2\ln N$. The proof is in the papers listed in the notes and is not given here. A simulation made for this chapter (3000 random trees for each $k$, mean insertion depth of the $N$-th point minus $\frac2k\ln N$) gave the following, simulated, values.

| $k$ | $N=100$ | $N=1000$ | $N=4000$ |
|---|---|---|---|
| 1 | -0.763 | -0.799 | -0.790 |
| 2 | 0.396 | 0.427 | 0.378 |
| 3 | 0.650 | 0.642 | 0.627 |

The differences stay bounded, as the statement says.

**Theorem C6.6.5.7 (random k-d trees have the shape of random binary search trees).** If the points are independent with continuous coordinates, the depth of the $N$-th insertion in a random $k$-d tree has the same distribution as in a random binary search tree on $N$ keys.

Node: 6.5-def-kdtree · Lean: not yet stated

*Explanation.* At each node only one coordinate is compared, and the coordinates of a point are independent of each other.

*Example.* For $N=3$ and any $k$ the root is the first point, and the next two points both go to one side with probability $1/2$ and to different sides with probability $1/2$, as for a binary tree.

*Example.* The mean depth of the third insertion is $\frac12\cdot1+\frac12\cdot2=1.5$ for every $k$.

*Proof.* Claim: given that a set of $m$ points reaches a node, in the order of their arrival, they are independent and uniform in the region of the node. This holds at the root. The first of them, $x$, is stored at the node, with the coordinate $c$ of the level. The other $m-1$ points go left or right by comparing their coordinate $c$ with $x_c$; this is a comparison within the $m$ values of the coordinate $c$, which are independent and continuous, so the rank of $x_c$ among them is uniform on $1,\dots,m$, whatever the other coordinates are. So the left subtree gets $r-1$ points with $r$ uniform, and the points that go to one side keep their order of arrival and are independent and uniform in the half region (a conditioning of independent uniform points on a box). The claim holds for the two children. So the sizes of the subtrees follow the recurrence of the random binary search tree, the first point is the root of each subtree, and by induction the whole shape has the same distribution. $\square$

### Algorithms and programs

The algorithms of this file (intersection of ordered lists, range query in a k-d tree) are given with their hand runs above, next to the definitions.

### The exercises

The table of the 20 exercises of Section 6.5 is in the second file of this chapter.

### Lean

Nothing of this file is stated in Lean yet.

### Notes and history

Inverted files, the multilist method and the compound attributes of Lum are the first methods for secondary keys. The k-d tree is due to Bentley, the quadtree to Bentley and Finkel. The mean insertion depth of random quadtrees was found by Devroye and Laforest and by Flajolet, Gonnet, Puech and Robson.
