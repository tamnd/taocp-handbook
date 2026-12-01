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

Section 2.3.4.4 of TAOCP counts the trees of each kind. Let $a_n$ be the number of oriented trees with $n$ unlabeled vertices, $f_n$ the number of free trees, and $b_n$ the number of binary trees with $n$ nodes. The values are $a_n = 1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842$ and $f_n = 1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235$ for $n = 1, \ldots, 11$. For the binary trees, $b_n = \binom{2n}{n} / (n + 1)$, and an ordered tree with $n$ vertices is counted by $b_{n-1}$. When the vertices carry the labels $1, \ldots, n$, there are $n^{n-1}$ oriented trees, $n^{n-2}$ with a given root. The last count is proved with a code that turns a tree into a list of $n - 1$ numbers, and the code is itself an algorithm. The section ends with a colored form of this count of Raney, which this chapter leaves to the book.

### The ideas

**A tree is a root and a bag of subtrees.** An oriented tree with $n$ vertices is a root with a set of smaller oriented trees. The set may have repeats, and the order does not matter. So the count of the trees with $n$ vertices uses the counts of all smaller sizes, and the generating function $A(z)$ appears on both sides of its own equation.

**A free tree is an oriented tree with a chosen centre.** The free tree has no root, but it has a centre: the centroid, which is a vertex with the smallest of the weights, where the weight of a vertex is the size of its biggest subtree. A free tree has one centroid, or two joined by an edge. Root the tree at its centroid, and the free tree becomes a rooted one. The count of free trees is the count of oriented trees, minus those whose root is not a centroid, plus the correction for the trees with two centroids.

**A binary tree is a pair of binary trees.** The root has a left part and a right part. This gives the recurrence of the Catalan numbers. A second proof counts the preorder strings of the tree and uses the fact that exactly one rotation of a string of the right kind is a tree.

**Labels make the count easy.** With labeled vertices, a tree has a code of $n - 1$ numbers: delete the smallest leaf and write the vertex that it pointed to, and repeat. The code goes back to the tree without loss. So the trees are in bijection with the lists of length $n - 1$ over $n$ symbols.

### Definitions, results and proofs

**Theorem C2.2.3.4.4.1 (the oriented trees, TAOCP eqs. 2.3.4.4(2) to (4)).** Let $a_n$ be the number of oriented trees with $n$ unlabeled vertices, where two trees are the same if one can be turned into the other by a bijection of the vertices that keeps the arcs. Then $a_1 = 1$, the series is $A(z) = \sum_{n \ge 1} a_n z^n = z / \prod_{k \ge 1} (1 - z^k)^{a_k}$, the first values are $1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842$, and for $n > 1$
$$
a_n = \sum_{j_1 + 2 j_2 + \cdots = n - 1} \binom{a_1 + j_1 - 1}{j_1} \binom{a_2 + j_2 - 1}{j_2} \cdots.
$$

Node: 2.3.4.4-res-rooted · Lean: not yet stated

*Explanation.* The sum is over the ways to say how many subtrees of each size the root has: $j_k$ subtrees with $k$ vertices. The binomial coefficient counts the ways to choose $j_k$ of the $a_k$ kinds with repeats. The values of $a_n$ come one after the other, since the right side only uses $a_1, \ldots, a_{n-1}$. The equation for $A(z)$ cannot be solved in closed form, but it gives the series.

*Example.* The oriented trees with four vertices are these four.

```text
  o        o         o          o
  |        |        / \       / | \
  o        o       o   o     o  o  o
  |       / \      |
  o      o   o     o
  |
  o
```

For $n = 5$ the root has four vertices below it. The splits of 4 are: one subtree of 4 vertices, $a_4 = 4$ ways; 3 and 1, $a_3 a_1 = 2$ ways; 2 and 2, a choice of two of the $a_2 = 1$ kinds with repeats, $\binom{2}{2} = 1$ way; 2, 1, 1, $a_2 \binom{a_1 + 1}{2} = 1$ way; 1, 1, 1, 1, one way. The total is $4 + 2 + 1 + 1 + 1 = 9$. A program grows all trees by adding one leaf at a time, merges the trees that are the same, and finds $1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842$ trees for $1$ to $11$ vertices. The recurrence gives the same list.

*Proof.* The subtrees of the root form a multiset of oriented trees, and an oriented tree is determined by this multiset. Let the multiset have $j_k$ trees with $k$ vertices. The root and its subtrees have $1 + \sum k j_k = n$ vertices. Choose the $j_k$ trees from the $a_k$ kinds with repeats, which is the number $\binom{a_k + j_k - 1}{j_k}$ of multisets. This is the first formula. Since $(1 - z^k)^{-a_k} = \sum_j \binom{a_k + j - 1}{j} z^{kj}$, the product of these series has as the coefficient of $z^{n-1}$ the sum above. So $A(z) = z \prod_k (1 - z^k)^{-a_k}$. $\square$

**Lemma C2.2.3.4.4.2 (the centroids, TAOCP Section 2.3.4.4).** Let $T$ be a free tree with $n$ vertices. For a vertex $X$, the weight of $X$ is the largest number of vertices in a component of $T$ without $X$. (a) If each component of $T$ without $X$ has fewer than $n/2$ vertices, then $X$ is the only centroid. (b) If some component has more than $n/2$ vertices, then $X$ is not a centroid. (c) If some component has exactly $n/2$ vertices, then $X$ and its neighbour $Y$ in this component are the two centroids, and there is no other. A free tree has one centroid, or two that are joined by an edge.

Node: 2.3.4.4-lem-centroid · Lean: not yet stated

*Explanation.* A component of $T$ without $X$ is the same as a subtree of $X$ when $X$ is made the root. A centroid is a vertex of minimum weight. The lemma says how to find the centroid by looking at the sizes of the subtrees. A tree with an even number of vertices can have two centroids; a tree with an odd number has one.

*Example.* The path of 6 vertices $1 - 2 - 3 - 4 - 5 - 6$ has the weights $5, 4, 3, 3, 4, 5$, so the centroids are $3$ and $4$. The path of 5 vertices has the weights $4, 3, 2, 3, 4$ and one centroid. A program that finds the centroids of all free trees with $2$ to $11$ vertices finds one centroid or two adjacent ones each time. The two-centroid trees only occur for even $n$.

*Proof.* Let $s_1, \ldots, s_k$ be the sizes of the components at $X$, with the sum $n - 1$, and $Y_j$ the neighbour of $X$ in component $j$.

(a) Let $Y \ne X$ be in component $j$. When $Y$ is removed, the component that has $X$ contains $X$ and the components $i \ne j$ of $X$, so it has at least $n - s_j > n/2$ vertices. So the weight of $Y$ is more than $n/2$, and the weight of $X$ is less than $n/2$.

(b) Let $s_1 > n/2$. After the removal of $Y_1$, the component with $X$ has $n - s_1$ vertices, and the others are inside component 1 and have at most $s_1 - 1$. So the weight of $Y_1$ is at most $\max(n - s_1, s_1 - 1) < s_1$, which is the weight of $X$.

(c) Let $s_1 = n/2$, so that $n$ is even. The weight of $X$ is $n/2$ since the other components have $n - 1 - s_1 < n/2$ vertices. After the removal of $Y_1$ the component of $X$ has $n/2$ vertices, and the other components have at most $s_1 - 1$, so the weight of $Y_1$ is $n/2$. For another vertex $Y$ in component $j \ne 1$ the component with $X$ has at least $n - s_j \ge n/2 + 1$. For another vertex $Y$ in component $1$ it has at least $n - (s_1 - 1) = n/2 + 1$. So the weight of each other vertex is more than $n/2$.

Now take a vertex of minimum weight. By (b) it has no component with more than $n/2$ vertices, since then the neighbour would have a smaller weight. So it falls under (a) or (c), and the last sentence follows. $\square$

**Theorem C2.2.3.4.4.3 (the free trees, TAOCP eqs. 2.3.4.4(8) and (9)).** Let $f_n$ be the number of free trees with $n$ unlabeled vertices. Then $F(z) = A(z) - \tfrac{1}{2} A(z)^2 + \tfrac{1}{2} A(z^2)$, the first values are $1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235$, and
$$
f_n = a_n - \sum_{1 \le i < n/2} a_i a_{n-i} - [n \text{ even}] \left( a_{n/2}^2 - \binom{a_{n/2} + 1}{2} \right).
$$

Node: 2.3.4.4-res-free · Lean: not yet stated

*Explanation.* The first two terms count the trees with one centroid, and the last term counts the trees with two. The formula of the series is due to Jordan (1869) in the book. Each of the sums uses only the numbers $a_i$ for smaller $i$, so $f_n$ follows from the table of $a_n$.

*Example.* For $n = 6$ the numbers are $a_1, \ldots, a_5 = 1, 1, 2, 4, 9$ and $a_6 = 20$. The sum for $i < 3$ is $a_1 a_5 + a_2 a_4 = 9 + 4 = 13$. For $n$ even, $a_3^2 = 4$ and $\binom{a_3 + 1}{2} = 3$. So $f_6 = 20 - 13 - 4 + 3 = 6$. The six trees are the path, the star, and four others, and a search that builds all free trees and merges the equal ones finds six. Three of them have one centroid and three have two.

*Proof.* Root each free tree at a centroid. A free tree with one centroid becomes an oriented tree in which each subtree of the root has fewer than $n/2$ vertices, by (a) of the lemma, and each such oriented tree comes from exactly one free tree. So the number of such trees is $a_n$ minus the number of oriented trees that have a subtree with at least $n/2$ vertices. Such a subtree is unique, since two would have at least $n$ vertices. Cut it off. It is an oriented tree with $s \ge n/2$ vertices, and the rest, the root with the other subtrees, is an oriented tree with $n - s$ vertices. The pair of these two trees determines the tree. So the number to subtract is $\sum_{n/2 \le s < n} a_s a_{n-s}$, which is the sum in the formula, with the term $a_{n/2}^2$ for $s = n/2$.

A free tree with two centroids has $n = 2m$ vertices, and by (c) it consists of two components of $m$ vertices that are joined by the edge between the centroids. Root each at its centroid. The tree is an unordered pair of oriented trees of size $m$, which can be equal, and there are $\binom{a_m + 1}{2}$ pairs. Adding the two parts gives the formula for $f_n$.

For the series, the coefficient of $z^n$ in $A(z)^2$ is $\sum_{i + j = n} a_i a_j = 2 \sum_{i < n/2} a_i a_{n-i} + [n \text{ even}] a_{n/2}^2$, and the coefficient of $z^n$ in $A(z^2)$ is $[n \text{ even}] a_{n/2}$. So $a_n - \tfrac{1}{2}[z^n]A^2 + \tfrac{1}{2}[z^n] A(z^2)$ is the formula above, since $a_{n/2}^2 - \binom{a_{n/2} + 1}{2} = \tfrac{1}{2} (a_{n/2}^2 - a_{n/2})$. $\square$

**Theorem R (the Catalan numbers by a rotation, TAOCP eqs. 2.3.4.4(11) to (14)).** The number $b_n$ of binary trees with $n$ nodes is $b_0 = 1$, $b_n = \sum_{k=0}^{n-1} b_k b_{n-1-k}$ for $n \ge 1$, and $b_n = \binom{2n}{n} / (n + 1)$.

Node: Theorem 2.3.4.4R · Lean: `catalan`, `catalan_succ`, `catalan_eq_centralBinom_div`, from Mathlib

*Explanation.* The recurrence says that a binary tree is a root with a left part and a right part. The book solves it by the generating function $B(z)$ with $z B(z)^2 = B(z) - 1$. The proof here takes another way: it counts strings, and one rotation of a string is the tree. The numbers are $1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796$ for $n = 0$ to $10$.

*Example.* Write each binary tree in preorder, with $1$ for a node and $0$ for an empty place where a subtree could be. A tree with $n$ nodes gives a string of $n$ ones and $n + 1$ zeros. A root with a left child only gives $11000$. A root with a right child only gives $10100$. These are the two binary trees with two nodes. There are $\binom{5}{2} = 10$ strings with two ones and three zeros, in two classes of $5$ rotations, and $10 / 5 = 2 = b_2$. A program checks, for $n \le 7$, that the strings that are preorders of binary trees are exactly the strings of the form described in the proof, and that each string of $n$ ones and $n + 1$ zeros has exactly one such rotation.

*Proof.* The recurrence follows by the size of the left part. For the formula, count the preorder strings. Replace $1$ by $+1$ and $0$ by $-1$. A string is the preorder of a binary tree exactly when all its proper prefixes have a sum of at least $0$ and the whole string has the sum $-1$: at each point the sum plus one is the number of empty places still to be described. The sum is $-1$ for the first time at the end.

A string of $n$ times $+1$ and $n + 1$ times $-1$ has length $2n + 1$, and its $2n + 1$ rotations are all different, since a rotation that gives the same string would give a period that divides both $2n + 1$ and the count $n$ of the ones, so it is $1$. Let $S_i$ be the sum of the first $i$ terms, for $0 \le i \le 2n + 1$, so that $S_0 = 0$ and $S_{2n+1} = -1$. Let $L = 2n + 1$. The rotation that starts after the $i$-th term is good exactly when $S_j \ge S_i$ for $i < j < L$ and $S_k \ge S_i + 1$ for $k < i$: the second condition is the first one for the part of the string that wraps around, where the sums drop by $1$. These two conditions hold for exactly one $i$ in $\{0, \ldots, L - 1\}$, the first place where $S_0, \ldots, S_{L-1}$ reach their smallest value. (This is the cycle lemma.) So the number of good strings is $\binom{2n+1}{n} / (2n + 1) = \binom{2n}{n} / (n + 1)$. $\square$

**Theorem C2.2.3.4.4.4 (the ordered trees, TAOCP Section 2.3.4.4).** The number of ordered trees with $n \ge 1$ vertices is $b_{n-1}$.

Node: 2.3.4.4-res-ordered · Lean: not yet stated

*Explanation.* A tree minus its root is a forest, and Section 2.3.2 has a bijection between forests with $m$ nodes and binary trees with $m$ nodes: the left link goes to the first child, and the right link goes to the next brother. So an ordered tree with $n$ vertices has the same count as a forest with $n - 1$ vertices.

*Example.* There are five ordered trees with four vertices, since $b_3 = 5$. They are the path, the star (a root with three children), a root with two children where the first child has a child, the same where the second child has the child, and a root with one child that has two children. As oriented trees there are only four, since the third and the fourth of these five are the same oriented tree. A program that counts the ordered trees by the recursion on forests finds $1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862$ for $n = 1, \ldots, 10$.

*Proof.* The bijection of Section 2.3.2 maps the forests of $n - 1$ vertices to the binary trees of $n - 1$ nodes. A tree with $n$ vertices is a root and a forest of $n - 1$ vertices, so the counts are equal. $\square$

**Definition C2.2.3.4.4.5 (the code of an oriented tree, TAOCP eq. 2.3.4.4(16)).** Let an oriented tree have the vertices $1, \ldots, n$. Let a vertex be childless if no arc comes into it. The code is made in $n - 1$ steps. In each step take the smallest childless vertex that is not the root, write the vertex that its arc leads to, and delete the vertex and its arc.

Node: 2.3.4.4-def-code · Lean: not yet stated

*Explanation.* The root is never deleted, since for $n > 1$ it has a child, and the last remaining vertex is the root. The code is a list $x_1, \ldots, x_{n-1}$ with $1 \le x_j \le n$. A vertex appears in the list exactly when it has a child in the tree. The last entry $x_{n-1}$ is the root, since the last step deletes a child of the only vertex that is left.

*Example.* Take the tree on the vertices $1, \ldots, 8$ where $1$ is the root and the arcs lead $2 \to 1$, $3 \to 1$, $4 \to 3$, $5 \to 3$, $6 \to 3$, $7 \to 5$, $8 \to 2$.

```text
        1
       / \
      2   3
      |  /|\
      8 4 5 6
          |
          7
```

The childless vertices are $4, 6, 7, 8$. The code is $3, 3, 5, 3, 1, 2, 1$. The steps are in the run of Algorithm C below.

**Theorem C2.2.3.4.4.6 (the labeled oriented trees, TAOCP Section 2.3.4.4).** The code is a bijection between the oriented trees on $\{1, \ldots, n\}$ and the lists of $n - 1$ numbers from $\{1, \ldots, n\}$. So there are $n^{n-1}$ labeled oriented trees, and $n^{n-2}$ with a given root. The number of labeled free trees is $n^{n-2}$.

Node: 2.3.4.4-res-labeled · Lean: not yet stated

*Explanation.* The list can be any list. The tree is built back by the rule of Algorithm U below. The formula for a given root is the number of $f(2), \ldots, f(n)$ with no oriented cycle. The count of the free trees is the count of the oriented trees divided by the $n$ choices of the root (exercise 22).

*Example.* For $n = 4$ and root $1$ there are $4^2 = 16$ oriented trees, which are the 16 trees of the book. A brute force over all $4^3 = 64$ maps $f$ of $\{1, 2, 3, 4\}$ with $f(1) = 1$ counts the maps without a cycle: $16$. The check for $n \le 5$ gives $1, 1, 3, 16, 125$ rooted trees, which are $n^{n-2}$, and the check of the code on all $n^{n-1}$ lists for $n \le 6$ shows that it is a bijection. The tree of the example above has the code $3, 3, 5, 3, 1, 2, 1$, and Algorithm U builds the tree back from it.

*Proof.* By induction on $n$, for any set $S$ of $n$ numbers. A vertex appears in the code exactly when it has a child, by the definition. For $n = 1$ there is one tree and one empty list. Let $n > 1$. Let $T$ be a tree on $S$ with the code $x_1, \ldots, x_{n-1}$ and let $V_1$ be the first deleted vertex, the smallest childless vertex. The vertices without a child are those of $S$ that are not in the list, so $V_1$ is the smallest number of $S$ that is not in the list. The tree $T' = T - V_1$ is an oriented tree on $S \setminus \{V_1\}$ with the code $x_2, \ldots, x_{n-1}$, and $V_1$ is a child of $x_1$. So $T$ is determined by $x$: find $V_1$ as the smallest number not in the list, take $T'$ from the induction with the list $x_2, \ldots, x_{n-1}$ (its entries are in $S \setminus \{V_1\}$ since $V_1$ is not in the list), and attach $V_1$ to $x_1$. Conversely, each list is the code of the tree that this rule builds: $V_1$ is childless in the new tree and it is the smallest childless vertex, since the vertices with a child are the vertices of the list. This gives the bijection.

A permutation of the labels maps the trees with the root $r$ one to one to the trees with the root $r'$, so each root has the same number of trees, $n^{n-1} / n = n^{n-2}$. A free tree gives $n$ different oriented trees, one for each choice of the root, by the theorem on the root in Section 2.3.4.2, and each oriented tree comes from one free tree. So the number of free trees is $n^{n-1} / n = n^{n-2}$. $\square$

**Theorem C2.2.3.4.4.7 (acyclic maps, TAOCP exercise 2.3.4.4-25).** Let $r(n, q)$ be the number of maps $f$ from $\{1, \ldots, q\}$ to $\{1, \ldots, n\}$ with no oriented cycle, that is, with no $x \le q$ such that $f^{[k]}(x) = x$ for some $k \ge 1$. Then $r(n, q) = (n - q) n^{q-1}$ for $q \ge 1$.

Node: 2.3.4.4-res-forests · Lean: not yet stated

*Explanation.* The book defines $r(n, q)$ for the generating function of the labeled trees, and it states that $r(n, n - 1) = n^{n-2}$. The formula gives this value for $q = n - 1$, and it also counts the forests of oriented trees whose roots are the $n - q$ vertices without an arc out.

*Example.* A brute force finds $r(4, q) = 1, 3, 8, 16$ for $q = 0, 1, 2, 3$ with the formula $1, 3, 8, 16$, and $r(5, q) = 1, 4, 15, 50, 125$ with the formula $1, 4, 15, 50, 125$.

*Proof.* Make a directed graph on the vertices $1, \ldots, q$ and a new vertex $0$. For each $i \le q$ and each $j \le n$ with $j \ne i$ put one arc from $i$ to $j$ if $j \le q$, and one arc from $i$ to $0$ for each $j > q$, so that $n - q$ parallel arcs lead to $0$. A choice of one arc out of each vertex $i \le q$ is a map $f$, and it has no oriented cycle exactly when it is an oriented tree with root $0$. By the matrix tree theorem of Section 2.3.4.2, the number of these trees is the determinant of the matrix with $n - 1$ on the diagonal and $-1$ elsewhere, of size $q \times q$. This matrix is $nI - J$, where $J$ has only ones. Its eigenvalues are $n$ with multiplicity $q - 1$, and $n - q$ once. So the determinant is $n^{q-1} (n - q)$. $\square$

**Theorem C2.2.3.4.4.8 (the series of the rooted labeled trees, TAOCP eqs. 2.3.4.4(20) and (22)).** Let $T(z) = \sum_{n \ge 1} n^{n-1} z^n / n!$. Then $T(z) = z e^{T(z)}$. Equivalently $w = T(z) / z$ is the series with $w = e^{zw}$, and $w = \sum_{n \ge 0} (n + 1)^{n-1} z^n / n!$.

Node: 2.3.4.4-res-egf · Lean: not yet stated

*Explanation.* This is the form that the book derives from the counts $r(n, q)$. The series is exponential, since the vertices are labeled. The equation says that a rooted labeled tree is a root with a set of rooted labeled trees.

*Example.* The first terms are $T(z) = z + z^2 + \tfrac{3}{2} z^3 + \tfrac{8}{3} z^4 + \cdots$, since $2^1 / 2! = 1$, $3^2 / 3! = 3/2$, $4^3 / 4! = 8/3$. A program that solves $T = z e^T$ by iteration with exact fractions gives $T_n \cdot n! = n^{n-1}$ for $n = 1, \ldots, 12$.

*Proof.* A rooted labeled tree on a set of $n$ labels is a root, with a label, and a set of rooted labeled trees on the other labels. By the rule for exponential generating functions, a set of structures has the series $e^{T}$, and the choice of the root label gives the factor $z$. So $T = z e^T$. Put $\zeta = T$ and $z = \zeta / e^\zeta$. By the formula of Lagrange (Section 4.7 of the book), $[z^n] T = \tfrac{1}{n} [\zeta^{n-1}] e^{n\zeta} = n^{n-1} / n!$. This is the series of the claim. Dividing by $z$ gives $w = e^{zw}$ and $w = \sum (n + 1)^{n-1} z^n / n!$. $\square$

### Algorithms and programs

The section describes the code but has no numbered algorithm. The two blocks below are the two directions of the code of Theorem on the labeled trees. They are the algorithms that exercises 2.3.4.4-13 and 2.3.4.4-16 ask for.

**Algorithm C (the code of a labeled oriented tree, after TAOCP eq. 2.3.4.4(16)).** The input is the table $P[1..n]$ of the parents of an oriented tree on $\{1, \ldots, n\}$ with $P[\text{root}] = 0$. The output is the list $x_1, \ldots, x_{n-1}$.

Node: none · Lean: not yet stated

*The idea.* Count the children of each vertex. Keep the childless vertices in a set. In each step take the smallest, write its parent, and cut it off. If the parent has no child left and is not the root, it joins the set.

*The steps.*

```text
c[v] := number of children of v for each v
S := set of the vertices v with c[v] = 0 and P[v] != 0
for j := 1 to n - 1:
    v := smallest element of S;  remove v from S
    x[j] := P[v];  c[P[v]] := c[P[v]] - 1
    if c[P[v]] = 0 and P[P[v]] != 0:  add P[v] to S
```

*Invariant.* At the start of step $j$, the set $S$ holds the childless vertices other than the root of the tree that is left, and $c$ holds the numbers of children in that tree.

*Proof.* The statement holds at the start. Step $j$ removes the smallest childless vertex $v$, as the definition asks. The parent of $v$ loses one child, and it becomes childless exactly when its count is $0$. The root is never put in $S$. After $n - 1$ steps, only the root is left. $\square$

*Run.* The tree of the example above, $P = (0, 1, 1, 3, 3, 3, 5, 2)$.

| step | $S$ before | $v$ | $x_j$ | tree that is left |
|---|---|---|---|---|
| 1 | 4 6 7 8 | 4 | 3 | all but 4 |
| 2 | 6 7 8 | 6 | 3 | all but 4 6 |
| 3 | 7 8 | 7 | 5 | all but 4 6 7 |
| 4 | 5 8 | 5 | 3 | 1 2 3 8 |
| 5 | 3 8 | 3 | 1 | 1 2 8 |
| 6 | 8 | 8 | 2 | 1 2 |
| 7 | 2 | 2 | 1 | 1 |

The code is $3, 3, 5, 3, 1, 2, 1$, and the last entry is the root $1$. The set $S$ is a heap in the program, so the minimum is found in a time of the order of $\log n$.

*Cost.* The count of children takes $n$ steps. Each of the $n - 1$ steps takes the minimum of $S$ and maybe one insertion. With a heap the cost is of the order of $n \log n$.

**Algorithm U (the tree of a code, after TAOCP Section 2.3.4.4).** The input is a list $x_1, \ldots, x_{n-1}$ with $1 \le x_j \le n$. The output is the table $P[1..n]$ of the oriented tree that has this code.

Node: none · Lean: not yet stated

*The idea.* A vertex is a leaf of the tree when it is not in the rest of the list. Take the smallest such vertex that was not used, and attach it to the entry. After the entry is passed, it may be a leaf too.

*The steps.*

```text
c[v] := number of times that v appears in x, for each v
S := set of the vertices v with c[v] = 0
for j := 1 to n - 1:
    v := smallest element of S;  remove v from S
    P[v] := x[j];  c[x[j]] := c[x[j]] - 1
    if c[x[j]] = 0:  add x[j] to S
the one vertex left in S is the root:  P[root] := 0
```

*Invariant.* At the start of step $j$, the vertices of $S$ are the vertices that are not used and that do not appear in $x_j, \ldots, x_{n-1}$.

*Proof.* This is the construction in the proof of the theorem on the labeled trees: $V_j$ is the smallest number that is not used and not in $x_j, \ldots, x_{n-1}$. The vertex $x_j$ joins $S$ when its last appearance in the list is passed. A used vertex cannot join $S$ again, since it has no entry in the later list. After $n - 1$ steps one vertex is left, the root. $\square$

*Run.* The list $3, 3, 5, 3, 1, 2, 1$ with $n = 8$.

| step | $S$ before | $v$ | $P[v] := x_j$ | now in $S$ after |
|---|---|---|---|---|
| 1 | 4 6 7 8 | 4 | 3 | 6 7 8 |
| 2 | 6 7 8 | 6 | 3 | 7 8 |
| 3 | 7 8 | 7 | 5 | 5 8 |
| 4 | 5 8 | 5 | 3 | 3 8 |
| 5 | 3 8 | 3 | 1 | 8 |
| 6 | 8 | 8 | 2 | 2 |
| 7 | 2 | 2 | 1 | 1 |

The vertex $1$ is left and it is the root. The table is $P = (0, 1, 1, 3, 3, 3, 5, 2)$, which is the tree of the example. A test on 2000 random lists with $n \le 12$ gives the same list again after Algorithm C, and on all lists with $n \le 6$ the map is a bijection.

*Cost.* The same as Algorithm C: of the order of $n \log n$ with a heap.

### The exercises

The table has the 33 exercises of Section 2.3.4.4. The Kind column is the kind that X1 gives to its solution.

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

Exercises 1 to 4 are on the series of the oriented trees: a nicer form of $A(z)$, the formula of Otter for the numbers, a program for $n \le 100$, and the asymptotic value. Exercises 5 to 7 count other families of trees by the same method. Exercises 8 to 10 are on the centroids, and 11 generalizes Theorem R to trees with $t$ children. Exercises 12 to 16 are on the code: 12 is the count by determinants, 13 and 14 are the hand run of Algorithm U and the question about the last entry, and 16 is the fast algorithm. Exercises 17 to 25 count the labeled trees of various kinds, and 26 to 33 use the colored form of Raney.

### Lean

The repository tamnd/taocp-lean has no declaration for Chapter 2. Mathlib has the Catalan numbers: `catalan` with the recurrence `catalan_succ` of Theorem R, and the formula `catalan_eq_centralBinom_div`. The file with the power series has `PowerSeries.catalanSeries_sq_mul_X_add_one`, which is the quadratic equation of $B(z)$. Mathlib has no count of the trees by the number of vertices, no count of the labeled trees, and no centroid. A statement of the code theorem would take a finite type of $n$ vertices with a linear order, a parent function with a root, and the function of the code to the lists of length $n - 1$.

### Notes and history

The book credits the formula for the free trees to Jordan (1869), and its exercises give the asymptotic value of $a_n$ to Pólya (1937), the formula of the numbers $a_n$ to Otter, and the first count of trees with $n$ leaves to Cayley. The code of the labeled trees is a rooted form of the code of Prüfer (1918). The colored generalization is of Raney (Canadian Journal of Mathematics 16, 1964, pages 755 to 762). Raney's theorem says that the series of vectors $(\mathbf{n}, \mathbf{q})$ counts the colored constructions and solves $w = y_1 e^{z_1 w} + \cdots + y_s e^{z_s w}$. The proof of the book gives it by a code of four parts and the count $r(\mathbf{n}, \mathbf{q}) = \tfrac{n - q}{n} \binom{n}{n_1, \ldots, n_s} \binom{q}{q_1, \ldots, q_s} n_1^{q_1} \cdots n_s^{q_s}$. With one color it gives $r(n, q) = (n - q) n^{q-1}$, the value proved above by determinants. The handbook proves the free tree count by the three cases of the lemma on centroids, Theorem R by the rotation of the strings, and the count of the acyclic maps by the matrix tree theorem of Section 2.3.4.2, which is not the proof of the book.
