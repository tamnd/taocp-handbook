---
title: Balanced trees and their height
follows: "6.2.3"
nodes: ["6.2.3-def-height", "6.2.3-def-balanced", "6.2.3-def-fibonacci-tree", "6.2.3-lem-fibonacci-tree", "6.2.3-lemma-minimum-tree", "Theorem 6.2.3A", "6.2.3-(5)", "6.2.3-table-counts"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Balanced trees and their height

### Overview

To keep a search tree from degenerating into a path, one needs a rule on its shape that is cheap to test, cheap to restore after an insertion, and strong enough to force a height of order $\log N$. The rule of Adelson-Velsky and Landis asks only that at every node the heights of the two subtrees differ by at most $1$. It looks at one node at a time, which makes it easy to maintain, yet it is enough to bound the height. This part defines the rule, finds the tallest trees that obey it, which are the Fibonacci trees, and from them proves the bound on the height. It ends by counting the balanced trees of each height and each size.

### The ideas

The height of a tree is the largest level of an external node. A failed search ends at an external node, so the height is the worst number of comparisons, and it is the quantity to control.

Balance is a local rule. It looks only at the two subtrees of a node, and a node can record the outcome of the test in one of three values, $-1$, $0$, $+1$, which say which subtree is higher.

To bound the height from above, turn the question round. Instead of asking how tall a balanced tree with $N$ nodes can be, ask how few nodes a balanced tree of a given height needs. A thin tree has one subtree of the full height less one and another that is one lower still, and each of them must again be as thin as possible. The sizes therefore obey the rule of the Fibonacci numbers, and the Fibonacci numbers grow exponentially, so the height grows only logarithmically.

The count of balanced trees runs the same way. A balanced tree of height $h+1$ has two subtrees whose heights are $(h,h)$, $(h,h-1)$ or $(h-1,h)$, and this turns the count into a recurrence on the height.

### Definitions, results and proofs

A binary tree is written in bracket form. The empty tree is `.`, a node with the key $k$ and the subtrees $L$ and $R$ is `k(L,R)`, and a node with two empty subtrees is written `k`.

**Definition C6.6.2.3.1 (height and balance factor).** Let $T$ be a binary tree. The external nodes are the empty subtrees. The level of a node is the number of links from the root. The height $h(T)$ is the largest level of an external node. So $h(.)=0$ and $h(k(L,R))=1+\max(h(L),h(R))$. The balance factor of a node with the subtrees $L$ and $R$ is $h(R)-h(L)$.

Node: 6.2.3-def-height · Lean: `TAOCP.S6_2_3.BTree.height`

Consider `30(20(10,25),50(40,70))`, with seven nodes. Each of its four leaves has two empty subtrees, so a leaf has height $1$; the nodes $20$ and $50$ have height $2$, the root has height $3$, and all the balance factors are $0$. The tree `10(.,20(.,30))` is a path of three nodes. The node $30$ has height $1$, the node $20$ has height $2$ and the node $10$ has height $3$, so the balance factors are $0$ for $30$, $+1$ for $20$ and $+2$ for $10$. The second tree shows what the rule is meant to forbid.

**Definition C6.6.2.3.2 (balanced tree).** A binary tree is balanced if every node has a balance factor in $\{-1,0,+1\}$. A balanced tree is also called an AVL tree.

Node: 6.2.3-def-balanced · Lean: `TAOCP.S6_2_3.BTree.IsBalanced`

The tree `40(20(10,.),60(50,70))` is balanced: the node $20$ has the balance factor $-1$, and the nodes $60$ and $40$ have $0$. Its height is $3$. The path `10(.,20(.,30))` is not balanced, because the root has the balance factor $+2$. Balance has to hold at every node, and a single bad node is enough to fail, as the tree `50(30(20,.),70)` shows by passing: it is balanced at $50$, whose subtrees have heights $2$ and $1$, and at $30$, whose subtrees have heights $1$ and $0$.

The tallest balanced trees are built by always making the subtrees as unequal as the rule permits.

**Definition C6.6.2.3.3 (Fibonacci tree).** The Fibonacci tree $T_h$ is defined by $T_0=.$, $T_1$ a single node, and for $h\ge2$ the tree $T_h$ with a root, the subtree $T_{h-1}$ on the left and the subtree $T_{h-2}$ on the right.

Node: 6.2.3-def-fibonacci-tree · Lean: `TAOCP.S6_2_3.BTree.fibTree`

The first trees are $T_2=$ `b(a,.)` and $T_3=$ `c(b(a,.),d)`, with $2$ and $4$ nodes. Then $T_4=$ `e(c(b(a,.),d),g(f,.))` has $7$ nodes and height $4$, and its root has the balance factor $-1$ because its subtrees have heights $3$ and $2$.

**Lemma C6.6.2.3.4 (Fibonacci trees are balanced).** For $h\ge0$ the tree $T_h$ is balanced, has the height $h$, and has exactly $F_{h+2}-1$ nodes, where $F_0=0$, $F_1=1$, $F_{k+2}=F_{k+1}+F_k$.

Node: 6.2.3-lem-fibonacci-tree · Lean: `TAOCP.S6_2_3.fibTree_spec`

*Proof.* The recurrence for the sizes is the recurrence of the Fibonacci numbers shifted by one and decreased by one, so an induction on $h$ with two base cases does it. The claim is clear for $h=0$ ($0$ nodes, $F_2-1=0$) and $h=1$ ($1$ node, $F_3-1=1$). For $h\ge2$, assume it for $h-1$ and $h-2$. The subtrees of the root are balanced and have the heights $h-1$ and $h-2$, so the root has the balance factor $-1$ and the height is $1+(h-1)=h$. The number of nodes is $1+(F_{h+1}-1)+(F_h-1)=F_{h+2}-1$. $\square$

For instance $T_4$ has $F_6-1=7$ nodes, as listed above, and $T_6$ has $F_8-1=20$ nodes: $T_5$ has $12$, $T_4$ has $7$, and $1+12+7=20$.

These trees are balanced, but are they the thinnest? The next lemma says that no balanced tree of the same height has fewer nodes.

**Lemma C6.6.2.3.5 (the fewest nodes for a height, added by C6).** A balanced tree of height $h$ has at least $F_{h+2}-1$ nodes, and the Fibonacci tree $T_h$ has exactly $F_{h+2}-1$ nodes.

Node: 6.2.3-lemma-minimum-tree · Lean: `TAOCP.S6_2_3.theorem_A`

A balanced tree of height $5$ has at least $F_7-1=12$ nodes, so a balanced tree with $11$ nodes has height $4$ at most. The tree `50(30(20,.),70)` has height $3$ and $4=F_5-1$ nodes, the least possible, and its shape is that of $T_3$.

*Proof.* The idea is that in the thinnest tree one subtree must have the height $h-1$, and the other can be only slightly lower. Induct on $h$. The cases $h=0$ and $h=1$ are clear, as in the last lemma. Let $h\ge2$. One subtree of the root has height $h-1$; the second one's height is $h-1$ or $h-2$, because the heights differ by at most $1$ and neither exceeds $h-1$. Both subtrees are balanced. By the induction hypothesis the number of nodes is at least $1+(F_{h+1}-1)+(F_{h'+2}-1)$ with $h'\in\{h-1,h-2\}$. Since $F_{h'+2}\ge F_h$, this is at least $F_{h+1}+F_h-1=F_{h+2}-1$. The last lemma shows that $T_h$ reaches the value. $\square$

Now the bound on the height follows by inverting $N\ge F_{h+2}-1$.

**Theorem C6.6.2.3.6 (height of a balanced tree, TAOCP Theorem 6.2.3A).** Let a balanced tree have $N$ internal nodes and the height $h$. Then
$$\lg(N+1)\le h<1.4405\,\lg(N+2)-0.3277.$$

Node: Theorem 6.2.3A · Lean: `TAOCP.S6_2_3.height_lt_logb`

A balanced tree is never much taller than the complete tree: the factor $1.4405$ says that a search makes at most about $44$ percent more comparisons than in the best tree, up to a small constant. With $N=12$ the lower bound is $h\ge\lg13=3.70$, so $h\ge4$, and the upper bound is $h<1.4405\cdot\lg14-0.3277=5.15$, so $h\le5$. Both values occur, since $T_5$ has $12$ nodes and height $5$. With $N=7$ the heights $3$ and $4$ occur: the complete tree has height $3$ and $T_4$ has height $4$, while height $5$ needs $F_7-1=12$ nodes.

*Proof.* The lower bound is a count of external nodes, the upper bound is the Fibonacci lemma turned into an inequality for $h$. For the lower bound, a binary tree of height $h$ has at most $2^h$ external nodes: for $h=0$ there is one, and for $h\ge1$ each of the two subtrees has height at most $h-1$ and so has at most $2^{h-1}$ external nodes. A binary tree with $N$ internal nodes has $N+1$ external nodes. So $N+1\le2^h$ and $h\ge\lg(N+1)$.

For the upper bound, let $\varphi=(1+\sqrt5)/2$ and $\hat\varphi=(1-\sqrt5)/2$. Then $F_k=(\varphi^k-\hat\varphi^k)/\sqrt5$ and $|\hat\varphi^k|/\sqrt5<1$, so $F_k>\varphi^k/\sqrt5-1$. By the lemma on the fewest nodes, $N+1\ge F_{h+2}$, and this gives $N+2>\varphi^{h+2}/\sqrt5$, that is $h+2<\log_\varphi(\sqrt5\,(N+2))$. Now $1/\lg\varphi=1.44042\ldots$ and $\log_\varphi\sqrt5-2=-0.32772\ldots$. So $h<1.44042\lg(N+2)-0.32772$, which is below the stated bound. $\square$

The table shows how close the two bounds come in practice. For each $N$ the least height is $\lceil\lg(N+1)\rceil$ and the largest height is the largest $h$ with $F_{h+2}-1\le N$; the last column is the bound of the theorem.

**Table (the bounds for given $N$).**

| $N$ | least $h$ | largest $h$ | $1.4405\lg(N+2)-0.3277$ |
|---|---|---|---|
| 10 | 4 | 4 | 4.84 |
| 100 | 7 | 9 | 9.28 |
| 1000 | 10 | 14 | 14.03 |
| 10000 | 14 | 18 | 18.81 |
| 100000 | 17 | 23 | 23.60 |
| 1000000 | 20 | 28 | 28.38 |

Even in the worst case a balanced tree of a million nodes needs $28$ levels against the $20$ of the complete tree. The bound is not exact, because $F_{h+2}-1$ jumps: for $N=1000$ the Fibonacci tree $T_{14}$ has $F_{16}-1=986$ nodes, and $T_{15}$ needs $F_{17}-1=1596$.

The sizes of balanced trees of height $h$ fill the range from $F_{h+2}-1$ to $2^h-1$. How many balanced trees are there? The last column of the next table is the answer $B_h$, which the theorem after it explains.

**Table (the extreme sizes).**

| $h$ | $F_{h+2}-1$ | $2^h-1$ | $B_h$ |
|---|---|---|---|
| 0 | 0 | 0 | 1 |
| 1 | 1 | 1 | 1 |
| 2 | 2 | 3 | 3 |
| 3 | 4 | 7 | 15 |
| 4 | 7 | 15 | 315 |
| 5 | 12 | 31 | 108675 |
| 6 | 20 | 63 | 11878720875 |
| 7 | 33 | 127 | 141106591466142946875 |

**Theorem C6.6.2.3.7 (counting by height, TAOCP eqs. 6.2.3-(5) and 6.2.3-(7)).** Let $B_h(z)=\sum_{n\ge0}B_{h,n}z^n$, where $B_{h,n}$ counts balanced trees having height $h$ and exactly $n$ internal nodes. Then
$$B_0(z)=1,\quad B_1(z)=z,\quad B_{h+1}(z)=z\,B_h(z)\bigl(B_h(z)+2B_{h-1}(z)\bigr)\quad(h\ge1).$$

Node: 6.2.3-(5) · Lean: not yet stated

The number $B_h=B_h(1)$ of balanced trees of height $h$ satisfies $B_0=B_1=1$ and $B_{h+1}=B_h^2+2B_hB_{h-1}$. The factor $z$ counts the root, and the terms $B_h^2$ and $2B_hB_{h-1}$ are the three ways to choose the heights of the two subtrees.

For instance $B_2(z)=z\cdot z\,(z+2)=2z^2+z^3$, which lists the trees `b(a,.)`, `a(.,b)` and `b(a,c)`, so $B_2=3$. Next, $B_3(z)=z\,B_2\,(B_2+2z)=4z^4+6z^5+4z^6+z^7$, and $B_3=15$. The coefficient of $z^7$ is the complete tree. The coefficient $4$ of $z^4$ counts the trees of height $3$ with four nodes: such a tree has a subtree of one node on one side and a subtree of two nodes on the other, the two-node subtree has $2$ shapes and the two sides give $2$ choices, so there are $4$ trees.

*Proof.* The idea is to classify a tree by the heights of its two subtrees and multiply, since the subtrees are chosen independently. A tree of height $h+1\ge2$ has a root with two balanced subtrees. The height of the tree is one more than the larger subtree height, so the pair of subtree heights is $(h,h)$, $(h,h-1)$ or $(h-1,h)$, and no other pair is allowed. A tree of $n$ nodes in total has $n-1$ nodes in the subtrees. Summing the products of the generating functions gives $B_{h+1}=z\bigl(B_h^2+2B_hB_{h-1}\bigr)$. Setting $z=1$ gives the recurrence of the numbers. $\square$

The recurrence gives the polynomial of the first height for which the counts by size become interesting:
$$B_4(z)=16z^7+32z^8+44z^9+60z^{10}+70z^{11}+56z^{12}+28z^{13}+8z^{14}+z^{15},$$
with the coefficient sum $315=B_4$. The smallest exponent $7=F_6-1$ is the size of $T_4$, and its coefficient $16$ says that there are $16$ balanced trees of that size and height, not only the Fibonacci tree.

Adding the polynomials of all heights gives the number of balanced trees with $n$ nodes, whatever their height. A tree of height $7$ has at least $F_9-1=33$ nodes, so the heights up to $6$ are enough for $n\le32$, and the values for $0\le n\le20$ are these.

**Table (the number of balanced trees with $n$ nodes).**

Node: 6.2.3-table-counts · Lean: not yet stated

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| balanced | 1 | 1 | 2 | 1 | 4 | 6 | 4 | 17 | 32 | 44 | 60 |

| $n$ | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|
| balanced | 70 | 184 | 476 | 872 | 1553 | 2720 | 4288 | 6312 | 9004 | 16088 |

The sequence is irregular, and some entries can be checked by hand. Only one balanced tree has $3$ nodes, the complete tree `b(a,c)`, because the other four binary trees of $3$ nodes are paths or zigzags with a root of balance factor $\pm2$. The number $17$ for $n=7$ is $1$ complete tree plus the $16$ trees of height $4$.

### Algorithms and programs

The recurrence of the theorem is easy to evaluate on lists of coefficients, which is how the tables of this part are reproduced.

```text
function balanced_counts(hmax):
    G[0] <- [1];  G[1] <- [0, 1]
    for h <- 1 to hmax - 1:
        S <- G[h] + 2 * G[h-1]          # sum of coefficient lists
        G[h+1] <- shift(G[h] * S)       # product of polynomials, times z
    return G
```

After the pass for $h$, the list $G[h+1]$ holds $B_{h+1}(z)$ by the theorem, which is the invariant. The list $G[h]$ has $2^h$ entries, so the product takes $O(4^h)$ operations.

### The exercises

The table of all $33$ exercises of Section 6.2.3 is in the fifth file. Exercises 6.2.3-1 to 6.2.3-9 concern the height, the counts and the Fibonacci tree, and are the ones to try after this part.

### Lean

The Lean file proves, for binary trees with a label at each internal node, that the Fibonacci tree is balanced with $F_{h+2}-1$ nodes, that no balanced tree of height $h$ has fewer, and that $N+1\le2^h$. It also proves the upper bound in the form $h<\log_\varphi(N+2)+\log_\varphi\sqrt5-2$, which is the same inequality as Theorem 6.2.3A before the constants are turned into decimals, so the decimal form $1.4405\lg(N+2)-0.3277$ is the one thing the reader must check by hand. The counting by height and the tables are not formalized. Exercises 6.2.3-3, 4, 5, 10 and 24 are stated in Lean; the proofs of 4 and 24 are complete, and 3, 5 and 10 are only stated. The Lean parts of the later files cover rotations, insertion and weight balance; deletion, rank, concatenation, 2-3 trees, splay trees and treaps are not formalized.

### Notes and history

The balanced tree was invented by G. M. Adelson-Velsky and E. M. Landis in 1962, and the letters AVL come from their names. The height bound with the Fibonacci numbers is their result. Section 6.2.3 of TAOCP says more about the counts: the first and last terms of $B_h(z)$, a product form of $B_h$, its doubly exponential growth, and the mean size of a tree of height $h$.
