---
title: Path length and the Huffman method
follows: "2.3.4.5"
nodes: [2.3.4.5-def-extended, 2.3.4.5-(2), 2.3.4.5-(3), 2.3.4.5-(4), 2.3.4.5-def-complete, 2.3.4.5-(7), 2.3.4.5-def-weighted, 2.3.4.5-res-huffman]
sources: [Knu97]
reads_with: []
requires: [C2.3.4.4]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Path length and the Huffman method

### Overview

A binary tree is extended when each empty subtree is replaced by a square external node. Then each circular internal node has two children and each external node has none. The internal path length $I$ is the sum of the depths of the internal nodes. The external path length $E$ is the sum of the depths of the external nodes. The two are tied by $E = I + 2n$, and $I$ is at least the sum of the first $n$ terms of the series $0, 1, 1, 2, 2, 2, 2, 3, \ldots$. The complete binary tree reaches this lower bound. When the external nodes have weights, the sum of weight times depth is least for the tree that the Huffman method builds.

### The ideas

**Count the edges twice.** An extended tree with $n$ internal nodes has $2n$ edges, one for each child of an internal node. It is also a free tree, so it has one edge less than it has nodes. The number of external nodes is $s$, so $n + s - 1 = 2n$, and $s = n + 1$.

**Take a leaf pair away.** Let $V$ be an internal node at depth $k$ with two external children. Make $V$ external. Then $E$ loses $2(k + 1)$ for the two children and gains $k$ for $V$, a change of $-k - 2$. The value $I$ loses $k$. So $E - I$ loses $2$ and $n$ loses $1$, and $E = I + 2n$ follows by induction.

**Room at each depth.** At depth $d$ there are at most $2^d$ nodes. So the $n$ internal nodes can be no closer to the root than the first $n$ places of the list that has one $0$, two $1$s, four $2$s and so on. A tree that fills each depth before it starts the next reaches this bound.

**Merge the two lightest.** In an optimal tree the two lightest external nodes can be put on the deepest level, as brothers. So they can be joined in a node whose weight is their sum, and the rest of the problem has one weight less.

### Definitions, results and proofs

**Definition C2.2.3.4.5.1 (extended binary tree, path lengths, TAOCP Section 2.3.4.5).** The extension of a binary tree adds an external node in each place where a subtree is empty. For an extended tree with $n$ internal nodes, the internal path length $I$ and the external path length $E$ are the sums of the distances from the root to the internal and to the external nodes.

Node: 2.3.4.5-def-extended · Lean: not yet stated

*Explanation.* The distance is the number of edges on the path. The root has depth $0$. The empty tree has $n = 0$, one external node (the root) and $I = E = 0$.

*Example.* The binary tree with root $a$, left child $b$ and right child $c$, where $b$ has a right child $d$ and $c$ has no children, has $n = 4$ and depths $0, 1, 1, 2$ for $a, b, c, d$. So $I = 4$. The extension has $5$ external nodes: two below $c$ at depth $2$, one left of $b$ at depth $2$, and two below $d$ at depth $3$. So $E = 2 + 2 + 2 + 3 + 3 = 12 = 4 + 2 \cdot 4$.

**Theorem C2.2.3.4.5.2 (external nodes and path length, TAOCP Section 2.3.4.5, eqs. (2) and (3)).** For an extended binary tree with $n$ internal nodes, the number of external nodes is $s = n + 1$ and $E = I + 2n$.

Node: 2.3.4.5-(2) · Lean: not yet stated

*Explanation.* Both facts hold for each binary tree, with no condition on its shape. A program checked them for all $\sum_{n \le 9} C_n = 6\,918$ binary trees with $0$ to $9$ nodes, where $C_n$ is the Catalan number.

*Example.* The tree of the last example has $s = 5 = 4 + 1$. For the chain of $n$ nodes, each one the left child of the next, the depths are $0, 1, \ldots, n - 1$, so $I = n(n-1)/2$. The external nodes are at depths $1, 2, \ldots, n$, and one more at depth $n$, so $E = n(n+1)/2 + n = I + 2n$.

*Proof.* The edges: each of the $n$ internal nodes has two children, so there are $2n$ edges. The extended tree is connected and has no cycle, so it has $n + s - 1$ edges. Hence $s = n + 1$. For the second part use induction on $n$. For $n = 0$ both sides are $0$. For $n \ge 1$ some internal node $V$ has two external children (a deepest internal node has this property). Let $k$ be its depth. Make $V$ external and drop its children. The new tree has $n - 1$ internal nodes, $I' = I - k$ and $E' = E - 2(k + 1) + k = E - k - 2$. By the induction hypothesis $E' = I' + 2(n - 1)$, which gives $E - k - 2 = I - k + 2n - 2$, that is $E = I + 2n$. $\square$

**Theorem C2.2.3.4.5.3 (the least internal path length, TAOCP Section 2.3.4.5, eq. (4)).** A binary tree with $n$ nodes has $I \ge \sum_{k=1}^{n} \lfloor \lg k \rfloor$. The bound is reached, and it is $n \lg n + O(n)$. With $q = \lfloor \lg (n + 1) \rfloor$ the sum is
$$(n + 1) q - 2^{q+1} + 2.$$

Node: 2.3.4.5-(4) · Lean: not yet stated

*Explanation.* The sum is the same as the sum of the depths of the nodes of the complete tree below, since node $k$ of the complete tree is at depth $\lfloor \lg k \rfloor$. A program has compared the formula with the least $I$ over all binary trees of $n \le 9$ nodes, with equality each time.

*Example.* For $n = 12$ we have $q = \lfloor \lg 13 \rfloor = 3$, and the value is $13 \cdot 3 - 16 + 2 = 25$. The depths are $0, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 3$, with sum $25$. The path length of the complete tree is $25$ and $E = 25 + 24 = 49$. The value $25$ is reached by $56$ different binary trees with $12$ nodes, as a count by dynamic programming and a count by listing all $208\,012$ trees both find. So the complete tree is one of several optimal trees.

*Proof.* The nodes of a tree with $n$ nodes can be listed in the order of their depth. At most $2^d$ nodes have depth $d$. So the node in place $k$ of the list has depth at least the depth that place $k$ has when each level is full, and this depth is $\lfloor \lg k \rfloor$ (the levels $0, 1, 2, \ldots$ have $1, 2, 4, \ldots$ places, and place $k$ is in level $d$ when $2^d \le k < 2^{d+1}$). Add over $k$. The sum is $\sum_{d=0}^{q-1} d 2^d + q (n + 1 - 2^q)$, which is $(q - 2) 2^q + 2 + q(n + 1) - q 2^q = (n+1) q - 2^{q+1} + 2$. The tree with the nodes $1, \ldots, n$, where $k$ has the children $2k$ and $2k + 1$ when they are at most $n$, has node $k$ at depth $\lfloor \lg k \rfloor$ and reaches the bound. Since $q = \lg n + O(1)$, the value is $n \lg n + O(n)$. $\square$

**Definition C2.2.3.4.5.4 (complete t-ary tree, TAOCP Section 2.3.4.5).** A $t$-ary tree is either empty or a root with $t$ ordered $t$-ary subtrees. The complete $t$-ary tree with $n$ internal nodes has them numbered $1, \ldots, n$ level by level and from left to right. The parent of node $k > 1$ is $\lceil (k - 1) / t \rceil = \lfloor (k + t - 2) / t \rfloor$. The children of node $k$ are the numbers $t(k - 1) + 2, \ldots, tk + 1$ that are at most $n$. The numbers above $n$ in this range, up to $(t-1)n + 1$, are the external nodes.

Node: 2.3.4.5-def-complete · Lean: not yet stated

*Explanation.* For $t = 2$ the parent is $\lfloor k / 2 \rfloor$ and the children are $2k$ and $2k + 1$. A complete tree needs no links, since the address of a relative is computed from the number $k$. This is the arrangement of a heap in an array.

*Example.* For $t = 3$ and $n = 12$ the children of $1$ are $2, 3, 4$, of $2$ are $5, 6, 7$, of $3$ are $8, 9, 10$ and of $4$ are $11, 12, 13$. The number $13$ is above $n$, so it is external. Then the nodes at depth $0, 1, 2$ are $1$, then $2$ to $4$, then $5$ to $12$.

```text
depth 0:  1
depth 1:  2 3 4
depth 2:  5 6 7 | 8 9 10 | 11 12 [13]      ([13] is external)
```

A program checked the formula of the parent against the list of children for $t = 2, 3, 4, 5$ and $k < 60$, and it found no failure.

**Theorem C2.2.3.4.5.5 (t-ary path length, TAOCP Section 2.3.4.5, eq. (7)).** A $t$-ary tree with $n$ internal nodes has $s = (t - 1) n + 1$ external nodes and $E = (t - 1) I + t n$. Its internal path length is at least the value for the complete $t$-ary tree,
$$\left( n + \frac{1}{t - 1} \right) q - \frac{t^{q+1} - t}{(t - 1)^2}, \qquad q = \left\lfloor \log_t \bigl( (t - 1) n + 1 \bigr) \right\rfloor.$$

Node: 2.3.4.5-(7) · Lean: not yet stated

*Explanation.* The same two arguments work for any $t \ge 2$: the count of the edges and the count of the places by depth. The formula for $t = 2$ is the one of the last theorem. The proof of the closed form is the sum of $d \, t^d$, and exercise 2.3.4.5-8 asks for it.

*Example.* For $t = 3$ and $n = 12$ we have $q = \lfloor \log_3 25 \rfloor = 2$ and the value is $12.5 \cdot 2 - 24 / 4 = 19$. The depths of the complete ternary tree above are $0, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2$, with the sum $19$. There are $25$ external nodes and $E = 2 \cdot 19 + 36 = 74$. The program verified the closed form against the sum of the depths for $t = 2, 3, 4, 5$ and each $n < 200$, and the relation between $E$ and $I$ for all ternary trees with up to $6$ nodes.

*Proof.* Each internal node has $t$ children and the tree has $n + s - 1$ edges, so $tn = n + s - 1$ and $s = (t - 1) n + 1$. The sum of the depths of all nodes, internal and external, is $\sum_V t (d_V + 1)$ over the internal nodes $V$, since each internal node of depth $d$ gives $t$ nodes of depth $d + 1$ and each node but the root is a child once. This is $tI + tn$, and it is also $I + E$. So $E = (t - 1) I + tn$. The bound is the argument on room at each depth, with $t^d$ places at depth $d$. The bound is reached by the complete tree, whose node $k$ has depth $\lceil \log_t ((t-1)k + 1) \rceil - 1$. $\square$

**Definition C2.2.3.4.5.6 (weighted path length, TAOCP Section 2.3.4.5).** Let $w_1, \ldots, w_m$ be real numbers. A tree for them is an extended binary tree with $m$ external nodes, together with a way to put the $w_j$ on the external nodes. If $w_j$ is at depth $l_j$, the weighted path length is $\sum_j w_j l_j$.

Node: 2.3.4.5-def-weighted · Lean: not yet stated

*Explanation.* If all $w_j = 1$, the sum is $E$, and the complete tree is best. For other weights a heavy node should be near the root, so the best tree is not balanced. When the weights are probabilities of the outcomes of a test, the sum is the expected number of questions. When they are the lengths of sorted lists, it is the total work of a merge in pairs.

*Example.* Take the weights $3, 4, 6, 10, 15, 22$. The shape with depths $2, 2, 3, 3, 3, 3$ gives, with the heavy weights shallow, $2 \cdot 22 + 2 \cdot 15 + 3 \cdot (10 + 6 + 4 + 3) = 143$. The best tree has the depths $2, 2, 2, 3, 4, 4$ for $22, 15, 10, 6, 4, 3$, and its sum is $44 + 30 + 20 + 18 + 16 + 12 = 140$.

**Theorem C2.2.3.4.5.7 (Huffman, TAOCP Section 2.3.4.5).** Let $w_1 \le w_2 \le \cdots \le w_m$ with $m \ge 2$. A tree of least weighted path length for $w_1, \ldots, w_m$ is got from a tree of least weighted path length for the $m - 1$ weights $w_1 + w_2, w_3, \ldots, w_m$ by replacing the external node of weight $w_1 + w_2$ with an internal node that has two external children of weights $w_1$ and $w_2$.

Node: 2.3.4.5-res-huffman · Lean: not yet stated

*Explanation.* The theorem makes a recursive method: join the two lightest, and solve the smaller problem. The sum $\sum w_j l_j$ of the new tree is larger than the sum of the smaller tree by $w_1 + w_2$. So the weighted path length is the sum of the weights of all internal nodes, where each internal node has the weight of the leaves below it.

*Example.* A program compared the Huffman cost with the least cost found by a search over all binary trees, by a recursion over the subsets of the weights, for $300$ random lists of $2$ to $8$ weights. The two agree each time. For the list $3, 4, 6, 10, 15, 22$ both give $140$, and the internal weights are $7, 13, 23, 37, 60$ with sum $140$.

*Proof.* The key step is that some optimal tree has two lightest nodes as brothers at the greatest depth. Take an optimal tree and an internal node $V$ at the greatest depth. Its children are external nodes at that depth, with weights $a$ and $b$. If $w_1$ is not at that depth, it is at a depth $l \le l_a$, where $l_a$ is the depth of $a$. The swap of $w_1$ with $a$ changes the sum by $(w_1 - a)(l_a - l)$, which is at most $0$ because $w_1 \le a$ and $l \le l_a$. In the same way $w_2$ can be put at the place of $b$. So an optimal tree has the subtree with $w_1$ and $w_2$ as brothers. Now the trees for $w_1, \ldots, w_m$ with this subtree correspond to the trees for $w_1 + w_2, w_3, \ldots, w_m$ with the subtree contracted, and their sums differ by the constant $w_1 + w_2$. So a tree of the first kind is least if and only if the contracted tree is least. By induction on $m$ the method gives an optimal tree; for $m = 1$ the single node is optimal. $\square$

### Algorithms and programs

The section describes the method of Huffman in words and gives no numbered algorithm. The block below is the form with two queues that the text describes.

**Algorithm H (Huffman's tree with two queues, after TAOCP Section 2.3.4.5).** The input is the weights $w_1 \le \cdots \le w_m$ in sorted order, with $m \ge 1$. The output is the list of the internal nodes in the order of construction, each as a triple (left weight, right weight, sum). Its total is the least weighted path length.

Node: none · Lean: not yet stated

*The idea.* The sums that the method makes never decrease from one step to the next. So they can be kept in a second queue, and the lightest unused weight is always at the front of one of the two queues. No search and no heap are needed.

*The steps.*

```text
A := the given weights, in order     (queue of original weights)
B := empty                           (queue of sums)
while |A| + |B| > 1:
    x := the smaller of the fronts of A and B, removed from its queue
    y := the smaller of the fronts of A and B, removed from its queue
    append x + y to B
    record (x, y, x + y)
```

When fronts tie, take the front of $A$ first. When one queue is empty, take the front of the other.

*Invariant.* At the start of each pass, each of $A$ and $B$ is in nondecreasing order, and each element of $B$ is at least the largest sum that has already been removed from $B$.

*Proof.* The sums that are made are $x + y$ for two weights taken in turn from the smallest. The step after has $x' \ge x$ and $y' \ge y$, because everything left is at least as big as what was taken first. So $x' + y' \ge x + y$, and appending to the back keeps $B$ sorted. Each pass takes the two smallest of all weights in play, so it makes the same choice as the Huffman method, and the result is optimal by the theorem. Each pass removes two items and adds one, so there are $m - 1$ passes. $\square$

*Run.* The input is $3, 4, 6, 10, 15, 22$. Each row shows the queues before the pass.

| pass | $A$ | $B$ | joined | sum |
|---|---|---|---|---|
| 1 | 3 4 6 10 15 22 | empty | 3 and 4 | 7 |
| 2 | 6 10 15 22 | 7 | 6 and 7 | 13 |
| 3 | 10 15 22 | 13 | 10 and 13 | 23 |
| 4 | 15 22 | 23 | 15 and 22 | 37 |
| 5 | empty | 23 37 | 23 and 37 | 60 |

The sums are $7, 13, 23, 37, 60$, with total $140$. Reading the tree from the root: $60$ splits into $23$ and $37$. The node $23$ is $10$ and $13$, and $13$ is $6$ and $7$, and $7$ is $3$ and $4$. So the depths are $2$ for $10$, $15$ and $22$, $3$ for $6$, and $4$ for $3$ and $4$, and the weighted path length is $20 + 30 + 44 + 18 + 12 + 16 = 140$. The depths satisfy $\sum 2^{-l_j} = 1$, as they must for the external nodes of an extended tree.

*Cost.* There are $m - 1$ passes, and each pass makes at most two comparisons, so fewer than $2m$ comparisons are used, and in this run $6$. Each pass takes constant time, so the work is $O(m)$ after the sort, and $O(m \log m)$ with it. The method with a heap has the same total but needs a heap step per pass.

### The exercises

The table has the 17 exercises of Section 2.3.4.5. The Kind column is the kind that X1 gives to its solution.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.3.4.5-1 | 12 |  | K3 | not yet stated | X1, Exercise 2.3.4.5-1 |
| 2.3.4.5-2 | 17 |  | K8 | not yet stated | X1, Exercise 2.3.4.5-2 |
| 2.3.4.5-3 | 24 | ▶ M | K1 | not yet stated | X1, Exercise 2.3.4.5-3 |
| 2.3.4.5-4 | 25 | ▶ M | K1 | not yet stated | X1, Exercise 2.3.4.5-4 |
| 2.3.4.5-5 | 26 | HM | K1 | not yet stated | X1, Exercise 2.3.4.5-5 |
| 2.3.4.5-6 | 16 |  | K3 | not yet stated | X1, Exercise 2.3.4.5-6 |
| 2.3.4.5-7 | 21 | M | K3 | not yet stated | X1, Exercise 2.3.4.5-7 |
| 2.3.4.5-8 | 23 | M | K1 | not yet stated | X1, Exercise 2.3.4.5-8 |
| 2.3.4.5-9 | 21 | M | K1 | not yet stated | X1, Exercise 2.3.4.5-9 |
| 2.3.4.5-10 | 26 | ▶ M | K5 | not yet stated | X1, Exercise 2.3.4.5-10 |
| 2.3.4.5-11 | 16 |  | K2 | not yet stated | X1, Exercise 2.3.4.5-11 |
| 2.3.4.5-12 | 20 | ▶ M | K1 | not yet stated | X1, Exercise 2.3.4.5-12 |
| 2.3.4.5-13 | 22 |  | K5 | not yet stated | X1, Exercise 2.3.4.5-13 |
| 2.3.4.5-14 | 25 |  | K1 | not yet stated | X1, Exercise 2.3.4.5-14 |
| 2.3.4.5-15 | 25 | M | K1 | not yet stated | X1, Exercise 2.3.4.5-15 |
| 2.3.4.5-16 | 25 | M | K1 | not yet stated | X1, Exercise 2.3.4.5-16 |
| 2.3.4.5-17 | 30 | HM | K1 | not yet stated | X1, Exercise 2.3.4.5-17 |

Exercise 1 asks whether the complete binary tree is the only tree of least path length for $12$ nodes. The count of $56$ above is the answer in numbers. Exercises 6 to 8 are the $t$-ary results of this chapter, and exercise 9 is the sum of the internal weights. Exercises 10, 13 and 15 change the Huffman method (for $t$-ary trees, for negative weights, for other cost functions). Exercise 5 uses the generating function of the binary trees by path length, whose first terms the program above reproduced: for $n = 4$ the numbers of trees with $I = 4, 5, 6$ are $4, 2, 8$. Exercises 14, 16 and 17 are the deeper results on Huffman forests and their sums.

### Lean

The repository tamnd/taocp-lean has no declaration for Chapter 2. Mathlib has the binary trees as `BinaryTree`, with `BinaryTree.numNodes`, `BinaryTree.numLeaves` and `BinaryTree.height`, and it has `Nat.log` and `Nat.clog` for the depth $\lfloor \lg k \rfloor$ in the complete tree. It has no path length of a tree and no Huffman tree that I could find. The statement of $E = I + 2n$ would be an induction on `BinaryTree`.

### Notes and history

The method of Huffman is from D. Huffman, Proceedings of the IRE 40 (1952), pages 1098 to 1101. The book describes the form with two queues for sorted weights, and it points to exercise 13 for weights that can be negative. It also says that, when the method breaks ties in favour of an original weight, the tree has the least $\max l_j$ and the least $\sum l_j$ among all optimal trees, with a citation of E. S. Schwartz (1964) and G. Markowsky (1981). The book points to Sections 5.3.1, 5.4.9, 6.2.2 and 6.3 for the use of path length in sorting, merging and searching. The trees, the formulas and the numbers above were checked by my own program; the weights are my own.
