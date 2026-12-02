---
title: Counting the trees
follows: "2.3.4.4"
nodes: [2.3.4.4-res-rooted, 2.3.4.4-(2), 2.3.4.4-(3), 2.3.4.4-(4), 2.3.4.4-lem-centroid, 2.3.4.4-res-free, 2.3.4.4-(8), 2.3.4.4-(9), Theorem 2.3.4.4R, 2.3.4.4-(11), 2.3.4.4-(14), 2.3.4.4-res-ordered, 2.3.4.4-def-code, 2.3.4.4-(16), 2.3.4.4-res-labeled, 2.3.4.4-res-forests, 2.3.4.4-res-egf, 2.3.4.4-(20), 2.3.4.4-(22)]
sources: [Knu97]
reads_with: []
requires: [C2.3.4.2, C1.2.9]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Counting the trees

### Overview

How many trees are there with $n$ vertices? The answer depends on what counts as the same tree, and Section 2.3.4.4 of TAOCP treats each case. Let $a_n$ be the number of oriented trees with $n$ unlabeled vertices, $f_n$ the number of free trees, and $b_n$ the number of binary trees with $n$ nodes. For $n = 1, \ldots, 11$ the values are $a_n = 1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842$ and $f_n = 1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235$. The numbers $a_n$ and $f_n$ have no closed form and come from generating functions, while the binary trees are counted by the Catalan numbers, $b_n = \binom{2n}{n} / (n + 1)$, and an ordered tree with $n$ vertices is counted by $b_{n-1}$. Labels change the picture: when the vertices carry the labels $1, \ldots, n$ there are $n^{n-1}$ oriented trees, $n^{n-2}$ with a given root, and the proof is an algorithm, a code that turns a tree into a list of $n - 1$ numbers and back. The section ends with Raney's colored form of this count, which the chapter leaves to the book.

### The ideas

An oriented tree with $n$ vertices is a root together with a set of smaller oriented trees, in which repeats are allowed and the order does not matter. So the number of trees of size $n$ is a function of the numbers for all smaller sizes, and the generating function $A(z)$ appears on both sides of its own equation. That equation cannot be solved in closed form, but it produces the numbers one after another.

A free tree has no root, and the way to count it is to give it one. The weight of a vertex is the size of the largest piece left when the vertex is removed, and a vertex of smallest weight, a centroid, is a canonical choice: a free tree has one centroid, or two joined by an edge. Rooting at the centroid turns a free tree into an oriented tree, so the count of free trees is the count of oriented trees, less those whose root is not a centroid, with a correction for the trees that have two centroids.

For binary trees, the root has a left part and a right part, and this gives the recurrence of the Catalan numbers at once. A second route to the closed form writes each tree as a string, its preorder, and uses the fact that exactly one rotation of a string with the right numbers of ones and zeros is the preorder of a tree.

Labels make the count easy, because they let a tree be taken apart in a fixed order. Delete the smallest leaf, write down the vertex that it pointed to, and repeat. The $n - 1$ numbers written down determine the tree, so the trees are in one-to-one correspondence with the lists of length $n - 1$ over $n$ symbols.

### Definitions, results and proofs

The first count is the one from which the others are derived, the oriented trees with unlabeled vertices.

**Theorem C2.2.3.4.4.1 (the oriented trees, TAOCP eqs. 2.3.4.4(2) to (4)).** Let $a_n$ be the number of oriented trees with $n$ unlabeled vertices, where two trees are the same if one can be turned into the other by a bijection of the vertices that keeps the arcs. Then $a_1 = 1$, the series is $A(z) = \sum_{n \ge 1} a_n z^n = z / \prod_{k \ge 1} (1 - z^k)^{a_k}$, the first values are $1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842$, and for $n > 1$
$$
a_n = \sum_{j_1 + 2 j_2 + \cdots = n - 1} \binom{a_1 + j_1 - 1}{j_1} \binom{a_2 + j_2 - 1}{j_2} \cdots.
$$

Node: 2.3.4.4-res-rooted · Lean: not yet stated

The sum runs over the ways to say how many subtrees of each size the root has, $j_k$ subtrees with $k$ vertices, and the binomial coefficient counts the ways to choose $j_k$ trees of size $k$ from the $a_k$ kinds, repeats allowed. The right side uses only $a_1, \ldots, a_{n-1}$, so the values come one after the other.

The oriented trees with four vertices are these four.

```text
  o        o         o          o
  |        |        / \       / | \
  o        o       o   o     o  o  o
  |       / \      |
  o      o   o     o
  |
  o
```

For $n = 5$ the root has four vertices below it, and the splits of 4 give the counts that the formula adds. One subtree of 4 vertices: $a_4 = 4$ ways. Subtrees of 3 and 1: $a_3 a_1 = 2$ ways. Two subtrees of 2, chosen from the $a_2 = 1$ kind with repeats: $\binom{2}{2} = 1$ way. Subtrees of 2, 1, 1: $a_2 \binom{a_1 + 1}{2} = 1$ way. Four subtrees of 1: one way. The total is $4 + 2 + 1 + 1 + 1 = 9 = a_5$. Continuing in the same way gives the whole list $1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842$ for 1 to 11 vertices. Growing all trees by adding one leaf at a time and merging the trees that are the same gives the same list, so for every size up to 11 the recurrence and the direct count agree.

*Proof.* The subtrees of the root form a multiset of oriented trees, and an oriented tree is determined by this multiset. Let the multiset have $j_k$ trees with $k$ vertices. The root and its subtrees have $1 + \sum k j_k = n$ vertices. Choose the $j_k$ trees from the $a_k$ kinds with repeats, which is the number $\binom{a_k + j_k - 1}{j_k}$ of multisets. This is the first formula. Since $(1 - z^k)^{-a_k} = \sum_j \binom{a_k + j - 1}{j} z^{kj}$, the product of these series has as the coefficient of $z^{n-1}$ the sum above. So $A(z) = z \prod_k (1 - z^k)^{-a_k}$. $\square$

To count free trees the next step is to root them, and for that each free tree needs a vertex that it singles out for itself.

**Lemma C2.2.3.4.4.2 (the centroids, TAOCP Section 2.3.4.4).** Let $T$ be a free tree with $n$ vertices. For a vertex $X$, the weight of $X$ is the largest number of vertices in a component of $T$ without $X$. (a) If each component of $T$ without $X$ has fewer than $n/2$ vertices, then $X$ is the only centroid. (b) If some component has more than $n/2$ vertices, then $X$ is not a centroid. (c) If some component has exactly $n/2$ vertices, then $X$ and its neighbour $Y$ in this component are the two centroids, and there is no other. A free tree has one centroid, or two that are joined by an edge.

Node: 2.3.4.4-lem-centroid · Lean: not yet stated

A component of $T$ without $X$ is a subtree of $X$ when $X$ is made the root, and a centroid is a vertex of minimum weight. The lemma finds the centroid from the sizes of these subtrees. A tree with an odd number of vertices has one centroid, since (c) needs $n/2$ to be a whole number, and a tree with an even number may have two. Finding the centroids of every free tree with $2$ to $11$ vertices gives one centroid or two adjacent ones each time, and two only when $n$ is even.

The path of 6 vertices $1 - 2 - 3 - 4 - 5 - 6$ has the weights $5, 4, 3, 3, 4, 5$, so its centroids are $3$ and $4$, joined by an edge. The path of 5 vertices has the weights $4, 3, 2, 3, 4$ and one centroid, the middle vertex.

The proof compares a vertex with its neighbours: moving from $X$ toward a big component lowers the weight, and moving away raises it.

*Proof.* Let $s_1, \ldots, s_k$ be the sizes of the components at $X$, with the sum $n - 1$, and $Y_j$ the neighbour of $X$ in component $j$.

(a) Let $Y \ne X$ be in component $j$. When $Y$ is removed, the component that has $X$ contains $X$ and the components $i \ne j$ of $X$, so it has at least $n - s_j > n/2$ vertices. So the weight of $Y$ is more than $n/2$, and the weight of $X$ is less than $n/2$.

(b) Let $s_1 > n/2$. After the removal of $Y_1$, the component with $X$ has $n - s_1$ vertices, and the others are inside component 1 and have at most $s_1 - 1$. So the weight of $Y_1$ is at most $\max(n - s_1, s_1 - 1) < s_1$, which is the weight of $X$.

(c) Let $s_1 = n/2$, so that $n$ is even. The weight of $X$ is $n/2$ since the other components have $n - 1 - s_1 < n/2$ vertices. After the removal of $Y_1$ the component of $X$ has $n/2$ vertices, and the other components have at most $s_1 - 1$, so the weight of $Y_1$ is $n/2$. For another vertex $Y$ in component $j \ne 1$ the component with $X$ has at least $n - s_j \ge n/2 + 1$. For another vertex $Y$ in component $1$ it has at least $n - (s_1 - 1) = n/2 + 1$. So the weight of each other vertex is more than $n/2$.

Now take a vertex of minimum weight. By (b) it has no component with more than $n/2$ vertices, since then the neighbour would have a smaller weight. So it falls under (a) or (c), and the last sentence follows. $\square$

With the centroid as a canonical root, the free trees can be counted from the oriented ones.

**Theorem C2.2.3.4.4.3 (the free trees, TAOCP eqs. 2.3.4.4(8) and (9)).** Let $f_n$ be the number of free trees with $n$ unlabeled vertices. Then $F(z) = A(z) - \tfrac{1}{2} A(z)^2 + \tfrac{1}{2} A(z^2)$, the first values are $1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235$, and
$$
f_n = a_n - \sum_{1 \le i < n/2} a_i a_{n-i} - [n \text{ even}] \left( a_{n/2}^2 - \binom{a_{n/2} + 1}{2} \right).
$$

Node: 2.3.4.4-res-free · Lean: not yet stated

The first two terms count the free trees that have one centroid, and the last term counts those with two. The series is due to Jordan (1869). Each sum uses only $a_i$ for $i < n$, so the table of the $a_n$ gives the $f_n$.

For $n = 6$ the numbers are $a_1, \ldots, a_5 = 1, 1, 2, 4, 9$ and $a_6 = 20$. The sum over $i < 3$ is $a_1 a_5 + a_2 a_4 = 9 + 4 = 13$. For $n$ even, $a_3^2 = 4$ and $\binom{a_3 + 1}{2} = 3$. So $f_6 = 20 - 13 - 4 + 3 = 6$. Building all free trees with six vertices and merging the equal ones gives six. Of them, three have two centroids, which is the number $\binom{a_3 + 1}{2} = 3$ of unordered pairs of oriented trees with three vertices that the proof counts, and three have one.

The idea of the proof is to subtract from the oriented trees those that are not rooted at a centroid, and then to restore the trees with two centroids, which have been subtracted once too often.

*Proof.* Root each free tree at a centroid. A free tree with one centroid becomes an oriented tree in which each subtree of the root has fewer than $n/2$ vertices, by (a) of the lemma, and each such oriented tree comes from exactly one free tree. So the number of such trees is $a_n$ minus the number of oriented trees that have a subtree with at least $n/2$ vertices. Such a subtree is unique, since two would have at least $n$ vertices. Cut it off. It is an oriented tree with $s \ge n/2$ vertices, and the rest, the root with the other subtrees, is an oriented tree with $n - s$ vertices. The pair of these two trees determines the tree. So the number to subtract is $\sum_{n/2 \le s < n} a_s a_{n-s}$, which is the sum in the formula, with the term $a_{n/2}^2$ for $s = n/2$.

A free tree with two centroids has $n = 2m$ vertices, and by (c) it consists of two components of $m$ vertices that are joined by the edge between the centroids. Root each at its centroid. The tree is an unordered pair of oriented trees of size $m$, which can be equal, and there are $\binom{a_m + 1}{2}$ pairs. Adding the two parts gives the formula for $f_n$.

For the series, the coefficient of $z^n$ in $A(z)^2$ is $\sum_{i + j = n} a_i a_j = 2 \sum_{i < n/2} a_i a_{n-i} + [n \text{ even}] a_{n/2}^2$, and the coefficient of $z^n$ in $A(z^2)$ is $[n \text{ even}] a_{n/2}$. So $a_n - \tfrac{1}{2}[z^n]A^2 + \tfrac{1}{2}[z^n] A(z^2)$ is the formula above, since $a_{n/2}^2 - \binom{a_{n/2} + 1}{2} = \tfrac{1}{2} (a_{n/2}^2 - a_{n/2})$. $\square$

Binary trees need no centroid, because their root is already given, and their count has a closed form.

**Theorem R (the Catalan numbers by a rotation, TAOCP eqs. 2.3.4.4(11) to (14)).** The number $b_n$ of binary trees with $n$ nodes is $b_0 = 1$, $b_n = \sum_{k=0}^{n-1} b_k b_{n-1-k}$ for $n \ge 1$, and $b_n = \binom{2n}{n} / (n + 1)$.

Node: Theorem 2.3.4.4R · Lean: `catalan`, `catalan_succ`, `catalan_eq_centralBinom_div`, from Mathlib

The recurrence says that a binary tree is a root with a left part and a right part. The generating function $B(z)$ with $z B(z)^2 = B(z) - 1$ solves it, and that is the usual route. The proof below goes another way: it counts strings, and one rotation of a string is the tree. The numbers are $1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796$ for $n = 0$ to $10$.

Write each binary tree in preorder, with $1$ for a node and $0$ for an empty place where a subtree could be. A tree with $n$ nodes gives a string of $n$ ones and $n + 1$ zeros. A root with a left child only gives $11000$, and a root with a right child only gives $10100$; these are the two binary trees with two nodes. There are $\binom{5}{2} = 10$ strings with two ones and three zeros, falling into two classes of $5$ rotations each, one class containing $11000$ and the other $10100$, and $10 / 5 = 2 = b_2$. So exactly one string in each class is a preorder, which is the content of the proof. For every $n \le 7$ the strings that are preorders of binary trees are exactly the strings of the form described in the proof, and each string of $n$ ones and $n + 1$ zeros has exactly one such rotation.

*Proof.* The recurrence follows by the size of the left part. For the formula, count the preorder strings. Replace $1$ by $+1$ and $0$ by $-1$. A string is the preorder of a binary tree exactly when all its proper prefixes have a sum of at least $0$ and the whole string has the sum $-1$: at each point the sum plus one is the number of empty places still to be described. The sum is $-1$ for the first time at the end.

A string of $n$ times $+1$ and $n + 1$ times $-1$ has length $2n + 1$, and its $2n + 1$ rotations are all different, since a rotation that gives the same string would give a period that divides both $2n + 1$ and the count $n$ of the ones, so it is $1$. Let $S_i$ be the sum of the first $i$ terms, for $0 \le i \le 2n + 1$, so that $S_0 = 0$ and $S_{2n+1} = -1$. Let $L = 2n + 1$. The rotation that starts after the $i$-th term is good exactly when $S_j \ge S_i$ for $i < j < L$ and $S_k \ge S_i + 1$ for $k < i$: the second condition is the first one for the part of the string that wraps around, where the sums drop by $1$. These two conditions hold for exactly one $i$ in $\{0, \ldots, L - 1\}$, the first place where $S_0, \ldots, S_{L-1}$ reach their smallest value. (This is the cycle lemma.) So the number of good strings is $\binom{2n+1}{n} / (2n + 1) = \binom{2n}{n} / (n + 1)$. $\square$

Ordered trees follow from the binary trees by a correspondence that Section 2.3.2 already built.

**Theorem C2.2.3.4.4.4 (the ordered trees, TAOCP Section 2.3.4.4).** The number of ordered trees with $n \ge 1$ vertices is $b_{n-1}$.

Node: 2.3.4.4-res-ordered · Lean: not yet stated

A tree minus its root is a forest, and Section 2.3.2 has a bijection between forests with $m$ nodes and binary trees with $m$ nodes: the left link goes to the first child, and the right link goes to the next brother. So an ordered tree with $n$ vertices has the same count as a forest with $n - 1$ vertices.

There are five ordered trees with four vertices, since $b_3 = 5$: the path, the star (a root with three children), a root with two children where the first child has a child, the same where the second child has the child, and a root with one child that has two children. As oriented trees there are only four, because the third and the fourth of these are the same oriented tree, which shows how much the order of the children adds. Counting the ordered trees by the recursion on forests gives, for $n = 1, \ldots, 10$, the numbers $b_0, \ldots, b_9 = 1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862$.

*Proof.* The bijection of Section 2.3.2 maps the forests of $n - 1$ vertices to the binary trees of $n - 1$ nodes. A tree with $n$ vertices is a root and a forest of $n - 1$ vertices, so the counts are equal. $\square$

Labels bring a different kind of count, and its key is a way to write a labeled tree as a list.

**Definition C2.2.3.4.4.5 (the code of an oriented tree, TAOCP eq. 2.3.4.4(16)).** Let an oriented tree have the vertices $1, \ldots, n$. Let a vertex be childless if no arc comes into it. The code is made in $n - 1$ steps. In each step take the smallest childless vertex that is not the root, write the vertex that its arc leads to, and delete the vertex and its arc.

Node: 2.3.4.4-def-code · Lean: not yet stated

The root is never deleted, since for $n > 1$ it has a child, and the last remaining vertex is the root. The code is a list $x_1, \ldots, x_{n-1}$ with $1 \le x_j \le n$. A vertex appears in the list exactly when it has a child in the tree, and the last entry $x_{n-1}$ is the root, since the last step deletes a child of the only vertex that is left.

Take the tree on the vertices $1, \ldots, 8$ where $1$ is the root and the arcs lead $2 \to 1$, $3 \to 1$, $4 \to 3$, $5 \to 3$, $6 \to 3$, $7 \to 5$, $8 \to 2$.

```text
        1
       / \
      2   3
      |  /|\
      8 4 5 6
          |
          7
```

The childless vertices are $4, 6, 7, 8$. Deleting $4$ writes $3$, deleting $6$ writes $3$, deleting $7$ writes $5$, and now $5$ is childless and is the smallest, so deleting it writes $3$, then $3$ writes $1$, $8$ writes $2$, and $2$ writes $1$. The code is $3, 3, 5, 3, 1, 2, 1$, and Algorithm C below tabulates the same steps.

The code loses no information, and that is what gives the count.

**Theorem C2.2.3.4.4.6 (the labeled oriented trees, TAOCP Section 2.3.4.4).** The code is a bijection between the oriented trees on $\{1, \ldots, n\}$ and the lists of $n - 1$ numbers from $\{1, \ldots, n\}$. So there are $n^{n-1}$ labeled oriented trees, and $n^{n-2}$ with a given root. The number of labeled free trees is $n^{n-2}$.

Node: 2.3.4.4-res-labeled · Lean: not yet stated

Any list is a code, and Algorithm U below rebuilds the tree from it. The count for a given root is the number of maps $f(2), \ldots, f(n)$ without an oriented cycle when the root is $1$, and the free trees are the oriented trees divided by the $n$ choices of the root (exercise 22).

For $n = 4$ and root $1$ there are $4^2 = 16$ oriented trees. This can be checked by listing the $4^3 = 64$ maps $f$ of $\{1, 2, 3, 4\}$ with $f(1) = 1$ and counting those without a cycle other than the loop at $1$, and it gives $16$ again. The same count for $n = 1, \ldots, 5$ gives $1, 1, 3, 16, 125$, which are the numbers $n^{n-2}$. For every $n \le 6$ the code of each of the $n^{n-1}$ lists of $n - 1$ numbers is a different tree, so the code is a bijection in these cases. The tree of the example above has the code $3, 3, 5, 3, 1, 2, 1$, and Algorithm U builds the tree back from it.

The proof is an induction that removes the smallest childless vertex, which the code does first, and shows that this vertex can be found from the list alone.

*Proof.* By induction on $n$, for any set $S$ of $n$ numbers. A vertex appears in the code exactly when it has a child, by the definition. For $n = 1$ there is one tree and one empty list. Let $n > 1$. Let $T$ be a tree on $S$ with the code $x_1, \ldots, x_{n-1}$ and let $V_1$ be the first deleted vertex, the smallest childless vertex. The vertices without a child are those of $S$ that are not in the list, so $V_1$ is the smallest number of $S$ that is not in the list. The tree $T' = T - V_1$ is an oriented tree on $S \setminus \{V_1\}$ with the code $x_2, \ldots, x_{n-1}$, and $V_1$ is a child of $x_1$. So $T$ is determined by $x$: find $V_1$ as the smallest number not in the list, take $T'$ from the induction with the list $x_2, \ldots, x_{n-1}$ (its entries are in $S \setminus \{V_1\}$ since $V_1$ is not in the list), and attach $V_1$ to $x_1$. Conversely, each list is the code of the tree that this rule builds: $V_1$ is childless in the new tree and it is the smallest childless vertex, since the vertices with a child are the vertices of the list. This gives the bijection.

A permutation of the labels maps the trees with the root $r$ one to one to the trees with the root $r'$, so each root has the same number of trees, $n^{n-1} / n = n^{n-2}$. A free tree gives $n$ different oriented trees, one for each choice of the root, by the theorem on the root in Section 2.3.4.2, and each oriented tree comes from one free tree. So the number of free trees is $n^{n-1} / n = n^{n-2}$. $\square$

The count with a given root generalizes to forests, and the generalization is what produces the generating function of the labeled trees.

**Theorem C2.2.3.4.4.7 (acyclic maps, TAOCP exercise 2.3.4.4-25).** Let $r(n, q)$ be the number of maps $f$ from $\{1, \ldots, q\}$ to $\{1, \ldots, n\}$ with no oriented cycle, that is, with no $x \le q$ such that $f^{[k]}(x) = x$ for some $k \ge 1$. Then $r(n, q) = (n - q) n^{q-1}$ for $q \ge 1$.

Node: 2.3.4.4-res-forests · Lean: not yet stated

For $q = n - 1$ the formula gives $r(n, n-1) = n^{n-2}$, the count of the trees with a given root, and for smaller $q$ it counts the forests of oriented trees whose roots are the $n - q$ vertices without an arc out.

Listing all the maps gives $r(4, q) = 1, 3, 8, 16$ for $q = 0, 1, 2, 3$, and $r(5, q) = 1, 4, 15, 50, 125$ for $q = 0, \ldots, 4$. These agree with $(n-q)n^{q-1}$, which is $3 \cdot 1$, $2 \cdot 4$, $1 \cdot 16$ for $n = 4$ and $4, 15, 50, 125$ for $n = 5$.

The idea is to turn the maps into spanning trees of a graph, so that the matrix tree theorem counts them.

*Proof.* Make a directed graph on the vertices $1, \ldots, q$ and a new vertex $0$. For each $i \le q$ and each $j \le n$ with $j \ne i$ put one arc from $i$ to $j$ if $j \le q$, and one arc from $i$ to $0$ for each $j > q$, so that $n - q$ parallel arcs lead to $0$. A choice of one arc out of each vertex $i \le q$ is a map $f$, and it has no oriented cycle exactly when it is an oriented tree with root $0$. By the matrix tree theorem of Section 2.3.4.2, the number of these trees is the determinant of the matrix with $n - 1$ on the diagonal and $-1$ elsewhere, of size $q \times q$. This matrix is $nI - J$, where $J$ has only ones. Its eigenvalues are $n$ with multiplicity $q - 1$, and $n - q$ once. So the determinant is $n^{q-1} (n - q)$. $\square$

Finally, the count of rooted labeled trees can be put into one equation for a generating function.

**Theorem C2.2.3.4.4.8 (the series of the rooted labeled trees, TAOCP eqs. 2.3.4.4(20) and (22)).** Let $T(z) = \sum_{n \ge 1} n^{n-1} z^n / n!$. Then $T(z) = z e^{T(z)}$. Equivalently $w = T(z) / z$ is the series with $w = e^{zw}$, and $w = \sum_{n \ge 0} (n + 1)^{n-1} z^n / n!$.

Node: 2.3.4.4-res-egf · Lean: not yet stated

The series is exponential because the vertices are labeled, and the equation says that a rooted labeled tree is a root with a set of rooted labeled trees. The first terms are $T(z) = z + z^2 + \tfrac{3}{2} z^3 + \tfrac{8}{3} z^4 + \cdots$, since $2^1 / 2! = 1$, $3^2 / 3! = 3/2$ and $4^3 / 4! = 8/3$. Iterating $T = z e^T$ from $T = z$ with exact fractions gives $T_n \cdot n! = n^{n-1}$ for every $n = 1, \ldots, 12$.

*Proof.* A rooted labeled tree on a set of $n$ labels is a root, with a label, and a set of rooted labeled trees on the other labels. By the rule for exponential generating functions, a set of structures has the series $e^{T}$, and the choice of the root label gives the factor $z$. So $T = z e^T$. Put $\zeta = T$ and $z = \zeta / e^\zeta$. By the formula of Lagrange (Section 4.7 of the book), $[z^n] T = \tfrac{1}{n} [\zeta^{n-1}] e^{n\zeta} = n^{n-1} / n!$. This is the series of the claim. Dividing by $z$ gives $w = e^{zw}$ and $w = \sum (n + 1)^{n-1} z^n / n!$. $\square$

### Algorithms and programs

The section describes the code but has no numbered algorithm. The two blocks below are the two directions of the code of Theorem C2.2.3.4.4.6, and they are the algorithms that exercises 2.3.4.4-13 and 2.3.4.4-16 ask for.

**Algorithm C (the code of a labeled oriented tree, after TAOCP eq. 2.3.4.4(16)).** The input is the table $P[1..n]$ of the parents of an oriented tree on $\{1, \ldots, n\}$ with $P[\text{root}] = 0$. The output is the list $x_1, \ldots, x_{n-1}$.

Node: none · Lean: not yet stated

The algorithm counts the children of each vertex and keeps the childless vertices in a set. In each step it takes the smallest, writes its parent, and cuts it off; if the parent has no child left and is not the root, it joins the set.

```text
c[v] := number of children of v for each v
S := set of the vertices v with c[v] = 0 and P[v] != 0
for j := 1 to n - 1:
    v := smallest element of S;  remove v from S
    x[j] := P[v];  c[P[v]] := c[P[v]] - 1
    if c[P[v]] = 0 and P[P[v]] != 0:  add P[v] to S
```

The invariant is that at the start of step $j$, the set $S$ holds the childless vertices other than the root of the tree that is left, and $c$ holds the numbers of children in that tree.

*Proof.* The statement holds at the start. Step $j$ removes the smallest childless vertex $v$, as the definition asks. The parent of $v$ loses one child, and it becomes childless exactly when its count is $0$. The root is never put in $S$. After $n - 1$ steps, only the root is left. $\square$

Take the tree of the example above, $P = (0, 1, 1, 3, 3, 3, 5, 2)$.

| step | $S$ before | $v$ | $x_j$ | tree that is left |
|---|---|---|---|---|
| 1 | 4 6 7 8 | 4 | 3 | all but 4 |
| 2 | 6 7 8 | 6 | 3 | all but 4 6 |
| 3 | 7 8 | 7 | 5 | all but 4 6 7 |
| 4 | 5 8 | 5 | 3 | 1 2 3 8 |
| 5 | 3 8 | 3 | 1 | 1 2 8 |
| 6 | 8 | 8 | 2 | 1 2 |
| 7 | 2 | 2 | 1 | 1 |

The code is $3, 3, 5, 3, 1, 2, 1$, and the last entry is the root $1$. If $S$ is kept as a heap, the minimum is found in time of the order of $\log n$. The count of children takes $n$ steps, and each of the $n - 1$ steps takes the minimum of $S$ and perhaps makes one insertion, so with a heap the cost is of the order of $n \log n$.

The inverse direction rebuilds the tree from the list alone, and the invariant of Algorithm C tells how.

**Algorithm U (the tree of a code, after TAOCP Section 2.3.4.4).** The input is a list $x_1, \ldots, x_{n-1}$ with $1 \le x_j \le n$. The output is the table $P[1..n]$ of the oriented tree that has this code.

Node: none · Lean: not yet stated

A vertex is a leaf of the tree when it does not occur in the rest of the list. The algorithm takes the smallest unused vertex that is such a leaf and attaches it to the current entry; once the last occurrence of an entry has been passed, that entry may be a leaf too.

```text
c[v] := number of times that v appears in x, for each v
S := set of the vertices v with c[v] = 0
for j := 1 to n - 1:
    v := smallest element of S;  remove v from S
    P[v] := x[j];  c[x[j]] := c[x[j]] - 1
    if c[x[j]] = 0:  add x[j] to S
the one vertex left in S is the root:  P[root] := 0
```

The invariant is that at the start of step $j$, the vertices of $S$ are the vertices that are not used and that do not appear in $x_j, \ldots, x_{n-1}$.

*Proof.* This is the construction in the proof of Theorem C2.2.3.4.4.6: $V_j$ is the smallest number that is not used and not in $x_j, \ldots, x_{n-1}$. The vertex $x_j$ joins $S$ when its last appearance in the list is passed. A used vertex cannot join $S$ again, since it has no entry in the later list. After $n - 1$ steps one vertex is left, the root. $\square$

Run the algorithm on the list $3, 3, 5, 3, 1, 2, 1$ with $n = 8$.

| step | $S$ before | $v$ | $P[v] := x_j$ | now in $S$ after |
|---|---|---|---|---|
| 1 | 4 6 7 8 | 4 | 3 | 6 7 8 |
| 2 | 6 7 8 | 6 | 3 | 7 8 |
| 3 | 7 8 | 7 | 5 | 5 8 |
| 4 | 5 8 | 5 | 3 | 3 8 |
| 5 | 3 8 | 3 | 1 | 8 |
| 6 | 8 | 8 | 2 | 2 |
| 7 | 2 | 2 | 1 | 1 |

The vertex $1$ is left, and it is the root. The table is $P = (0, 1, 1, 3, 3, 3, 5, 2)$, which is the tree of the example, so Algorithm C and Algorithm U undo each other here, as the bijection of Theorem C2.2.3.4.4.6 says they must in general. In 2000 random lists with $n \le 12$, Algorithm U followed by Algorithm C returns the same list, and for all lists with $n \le 6$ the map from lists to trees is a bijection. The cost is the same as for Algorithm C, of the order of $n \log n$ with a heap.

### The exercises

Start with exercises 5, 10 and 11, the recommended ones that stay closest to the text: 5 counts another family of trees by the method of Theorem C2.2.3.4.4.1, 10 is about the centroids, and 11 generalizes Theorem R to trees with $t$ children. Exercises 1 to 4 are on the series of the oriented trees: a nicer form of $A(z)$, the formula of Otter for the numbers, a program for $n \le 100$, and the asymptotic value; exercises 6 and 7 count further families by the same method, and exercises 8 and 9 go with the lemma on centroids. The code has exercises 12 to 16: 12 is the count by determinants, 13 and 14 are the hand run of Algorithm U and the question about the last entry, and 16 is the fast algorithm. Exercises 17 to 25 count labeled trees of various kinds. Exercises 26 to 30 use the colored form of Raney, and 31 to 33 count ordered trees by the degrees of their nodes, so all of these lead beyond the chapter.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.3.4.4-1 | 20 | M | K1 | not yet stated | X1, Exercise 2.3.4.4-1 |
| 2.3.4.4-2 | 24 | HM | K1 | not yet stated | X1, Exercise 2.3.4.4-2 |
| 2.3.4.4-3 | 40 | M | K8 | not yet stated | X1, Exercise 2.3.4.4-3 |
| 2.3.4.4-4 | 39 | ▶ HM | K4 | not yet stated | X1, Exercise 2.3.4.4-4 |
| 2.3.4.4-5 | 25 | ▶ M | K3 | not yet stated | X1, Exercise 2.3.4.4-5 |
| 2.3.4.4-6 | 25 | M | K3 | not yet stated | X1, Exercise 2.3.4.4-6 |
| 2.3.4.4-7 | 40 | HM | K4 | not yet stated | X1, Exercise 2.3.4.4-7 |
| 2.3.4.4-8 | 20 |  | K8 | not yet stated | X1, Exercise 2.3.4.4-8 |
| 2.3.4.4-9 | 20 | M | K1 | not yet stated | X1, Exercise 2.3.4.4-9 |
| 2.3.4.4-10 | 22 | ▶ M | K1 | not yet stated | X1, Exercise 2.3.4.4-10 |
| 2.3.4.4-11 | 28 | ▶ M | K3 | not yet stated | X1, Exercise 2.3.4.4-11 |
| 2.3.4.4-12 | 20 | M | K3 | not yet stated | X1, Exercise 2.3.4.4-12 |
| 2.3.4.4-13 | 15 |  | K8 | not yet stated | X1, Exercise 2.3.4.4-13 |
| 2.3.4.4-14 | 10 |  | K2 | not yet stated | X1, Exercise 2.3.4.4-14 |
| 2.3.4.4-15 | 21 |  | informal | not yet stated | X1, Exercise 2.3.4.4-15 |
| 2.3.4.4-16 | 25 |  | K5 | not yet stated | X1, Exercise 2.3.4.4-16 |
| 2.3.4.4-17 | 26 | ▶ M | K1 | not yet stated | X1, Exercise 2.3.4.4-17 |
| 2.3.4.4-18 | 24 |  | K1 | not yet stated | X1, Exercise 2.3.4.4-18 |
| 2.3.4.4-19 | 24 | M | K3 | not yet stated | X1, Exercise 2.3.4.4-19 |
| 2.3.4.4-20 | 24 | M | K3 | not yet stated | X1, Exercise 2.3.4.4-20 |
| 2.3.4.4-21 | 21 | ▶ M | K3 | not yet stated | X1, Exercise 2.3.4.4-21 |
| 2.3.4.4-22 | 20 | M | K1 | not yet stated | X1, Exercise 2.3.4.4-22 |
| 2.3.4.4-23 | 21 | M | K3 | not yet stated | X1, Exercise 2.3.4.4-23 |
| 2.3.4.4-24 | 16 | M | K3 | not yet stated | X1, Exercise 2.3.4.4-24 |
| 2.3.4.4-25 | 20 | M | K3 | not yet stated | X1, Exercise 2.3.4.4-25 |
| 2.3.4.4-26 | 20 |  | K8 | not yet stated | X1, Exercise 2.3.4.4-26 |
| 2.3.4.4-27 | 28 | ▶ M | K1 | not yet stated | X1, Exercise 2.3.4.4-27 |
| 2.3.4.4-28 | 22 | M | K3 | not yet stated | X1, Exercise 2.3.4.4-28 |
| 2.3.4.4-29 | 26 | HM | K1 | not yet stated | X1, Exercise 2.3.4.4-29 |
| 2.3.4.4-30 | 23 | M | K1 | not yet stated | X1, Exercise 2.3.4.4-30 |
| 2.3.4.4-31 | 24 | M | K3 | not yet stated | X1, Exercise 2.3.4.4-31 |
| 2.3.4.4-32 | 37 | M | K3 | not yet stated | X1, Exercise 2.3.4.4-32 |
| 2.3.4.4-33 | 28 | ▶ M | K3 | not yet stated | X1, Exercise 2.3.4.4-33 |

### Lean

Mathlib has the Catalan numbers, with the recurrence of Theorem R and the closed form $\binom{2n}{n}/(n+1)$, and it has the quadratic equation satisfied by their generating function, so the binary tree count is available there. The repository has no Lean statement for Chapter 2. Mathlib has no count of trees by the number of vertices, no count of the labeled trees, and no centroid. A statement of the code theorem would take a finite type of $n$ vertices with a linear order, a parent function with a root, and the function from codes to lists of length $n - 1$; it would prove that this function is a bijection, which is the content of Theorem C2.2.3.4.4.6.

### Notes and history

The series for the free trees is due to Jordan (1869). The exercises of the section credit the asymptotic value of $a_n$ to Pólya (1937), the formula for the numbers $a_n$ to Otter, and the first count of trees with $n$ leaves to Cayley. The code of the labeled trees is a rooted form of Prüfer's code (1918). The colored generalization, which the chapter leaves to the book, is Raney's (Canadian Journal of Mathematics 16, 1964, pages 755 to 762): the series over vectors $(\mathbf{n}, \mathbf{q})$ counts the colored constructions and solves $w = y_1 e^{z_1 w} + \cdots + y_s e^{z_s w}$, with the count $r(\mathbf{n}, \mathbf{q}) = \tfrac{n - q}{n} \binom{n}{n_1, \ldots, n_s} \binom{q}{q_1, \ldots, q_s} n_1^{q_1} \cdots n_s^{q_s}$, proved by a code of four parts. With one color it gives $r(n, q) = (n - q) n^{q-1}$, which the matrix tree theorem proved above. The proofs here differ from those of the book in three places: the free trees are counted by the three cases of the lemma on centroids, Theorem R by the rotation of strings, and the acyclic maps by the matrix tree theorem of Section 2.3.4.2.
