---
title: Binary trees drawn uniformly
sources: [GKP94, SeFl13, Knu97, Knu98]
reads_with: [SeFl13:6.1, SeFl13:6.2]
requires: [P2.7, P3.2, P3.3, P4.1, P4.2, P4.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Binary trees drawn uniformly

### Statement

A random binary search tree is a random binary tree, but a random one of a particular kind: a shape with many nodes in a long path is much less likely than a balanced shape of the same size, and the tree is shallow, with depth of order $\log n$. Drawing the shape uniformly among all $C_n$ binary trees with $n$ nodes is the other natural model, and it gives trees that are very different. The depth of a typical node is of order $\sqrt n$. This section computes the exact profile, the total path length and the number of leaves of the uniform model with generating functions, and sets the results beside those of Section 8.1.

**Definition P4.8.60 (uniform binary tree).** A binary tree with $n$ nodes is a tree in the sense of Section 8.1: it is empty, or it has a root with a left and a right subtree that are binary trees. There are $C_n = \frac{1}{n+1}\binom{2n}{n}$ of them, by Theorem P3.8.4, with the closed form of the Catalan numbers from P3 Section 3.3. A uniform binary tree of size $n$ is the outcome of the probability space whose points are the $C_n$ binary trees with $n$ nodes, each with probability $\frac{1}{C_n}$.

**Example P4.8.61 (three nodes).** There are $C_3 = 5$ binary trees with three nodes. Four of them are paths, in which every node has at most one child, and one has a root with two leaf children. In the uniform model each has probability $\frac15$.

**Example P4.8.62 (four nodes).** There are $C_4 = 14$ trees with four nodes, and the uniform model gives each probability $\frac1{14}$. Of them $2^3 = 8$ are paths. The other six have a node with two children.

The binary search tree does not give these probabilities. By the theorem on the shape of Section 8.1 the probability of a shape is the product of $\frac{1}{|T_v|}$ over the nodes $v$, and for three keys this gives $\frac16$ to each path and $\frac13$ to the balanced shape.

**Definition P4.8.63 (profile).** For a binary tree $t$ let $N_k(t)$ be the number of nodes at depth $k$, where the root has depth $0$. For $n \ge 1$ and $k \ge 0$ let $N(n, k)$ be the sum of $N_k(t)$ over all $C_n$ binary trees $t$ with $n$ nodes, the number of pairs of a tree and a node at depth $k$ in it. The mean number of nodes at depth $k$ in a uniform binary tree is $\frac{N(n,k)}{C_n}$.

**Example P4.8.64 (three nodes).** The five trees with three nodes have the profiles $(1,1,1)$ for each of the four paths and $(1,2)$ for the balanced one. So $N(3, 0) = 5$, $N(3,1) = 4 + 2 = 6$ and $N(3,2) = 4$.

**Example P4.8.65 (four nodes).** For $n = 4$ the sums are $N(4, 0) = 14$, $N(4,1) = 18$, $N(4,2) = 16$ and $N(4, 3) = 8$. The last one counts the $8$ paths, since a node at depth $3$ needs a path of four nodes. Each of the $14$ trees has one root, so $N(4,0) = 14$, and $\sum_k N(4,k) = 56 = 4 \cdot 14$.

The uniform tree splits at the root in a different way from the search tree.

**Theorem P4.8.66 (root and subtrees).** In a uniform binary tree of size $n \ge 1$ the left subtree has size $k$ with probability $\frac{C_k C_{n-1-k}}{C_n}$ for $k = 0, \dots, n-1$. Given the sizes $k$ and $n - 1 - k$, the two subtrees are independent uniform binary trees of those sizes.

Lean: no statement in the project (not yet stated). Mathlib has `BinaryTree.treesOfNumNodesEq_card_eq_catalan`, the count of the trees with $n$ nodes as a Catalan number.

*Proof.* A binary tree with $n$ nodes is a choice of the size $k$ of the left subtree, a binary tree with $k$ nodes on the left and one with $n - 1 - k$ nodes on the right, and these choices are made independently. So the number of trees with the left subtree of size $k$ is $C_k C_{n-1-k}$, and the number of these trees with a given pair $(t_L, t_R)$ of subtrees is $1$. Dividing by $C_n$ gives the probability of the size. Given the sizes, each pair has probability $\frac{1}{C_k C_{n-1-k}} = \frac1{C_k}\cdot\frac1{C_{n-1-k}}$, which is the product of the two uniform probabilities. $\square$

**Example P4.8.67 (four nodes).** The probabilities that the left subtree has $0, 1, 2, 3$ nodes are $\frac5{14}, \frac2{14}, \frac2{14}, \frac5{14}$, from $C_0C_3 = 5$, $C_1 C_2 = 2$, $C_2 C_1 = 2$ and $C_3 C_0 = 5$. In the binary search tree each size has probability $\frac14$.

**Example P4.8.68 (an empty subtree).** The probability that the left subtree is empty is $\frac{C_{n-1}}{C_n} = \frac{n+1}{2(2n-1)}$, and this tends to $\frac14$. In the search tree it is $\frac1n$. So in the uniform model the split is very unbalanced with a probability that does not go to zero, and the two sides of the tree grow like independent copies that are often small.

The profile has a closed form that comes from the generating function of the Catalan numbers.

**Theorem P4.8.69 (the profile).** For $n \ge 1$ and $0 \le k \le n - 1$,
$$N(n,k) = \frac{2^k (k+2)}{2n - k}\binom{2n-k}{n-k-1},$$
and $N(n, k) = 0$ for $k \ge n$.

Lean: no statement in the project (not yet stated).

*Proof.* Let $C(z) = \sum_{n \ge 0} C_n z^n$. A pair of a tree with $n$ nodes and a node at depth $k$ in it is made as follows. The path from the root to the node has $k$ steps, each to the left or to the right, so there are $2^k$ choices. The $k$ nodes of the path before the marked node each have one subtree that is off the path, and this is an arbitrary binary tree. The marked node has a left and a right subtree, which are arbitrary binary trees. The number of nodes is $k + 1$ plus the sizes of these $k + 2$ subtrees. So the generating function of the pairs, with $z$ marking the size, is $2^k z^{k+1} C(z)^{k+2}$, and
$$N(n, k) = 2^k \,[z^{n-k-1}]\, C(z)^{k+2}.$$
The numbers $A_m(1, -2) = \frac{1}{2m+1}\binom{2m+1}{m}$ are the Catalan numbers, so $C(z) = \sum_m A_m(1, -2) z^m$. By the convolution of Theorem P2.7.50, $\sum_j A_j(r, -2)A_{m-j}(s, -2) = A_m(r + s, -2)$, and by induction on $r$ the series $C(z)^r$ has the coefficients $A_m(r, -2) = \frac{r}{r + 2m}\binom{r + 2m}{m}$ for every integer $r \ge 1$. With $r = k + 2$ and $m = n - k - 1$ the factor is $\frac{k+2}{2n - k}$ and the binomial is $\binom{2n-k}{n-k-1}$, and this is the claim. For $k \ge n$ the power of $z$ is negative, so there is no term. $\square$

**Example P4.8.70 (a check by the sum).** For $n = 3$ the formula gives $N(3, 0) = \frac{2}{6}\binom{6}{2} = 5$, $N(3,1) = \frac{2\cdot 3}{5}\binom51 = 6$ and $N(3,2) = \frac{4 \cdot 4}{4}\binom{4}{0} = 4$, the values found by listing. Their sum is $15 = 3 \cdot 5$.

**Example P4.8.71 (four nodes).** For $n = 4$ the formula gives $\frac{2}{8}\binom83 = 14$, $\frac{2\cdot3}{7}\binom{7}{2} = 18$, $\frac{4 \cdot 4}{6}\binom{6}{1} = 16$ and $\frac{8\cdot 5}{5}\binom50 = 8$, which agree with the sums of the profiles of the $14$ trees.

The total path length is the sum $\sum_k k N(n,k)$, and the same generating function gives it in closed form. The sum over the trees is Theorem P3.8.101. It is derived again here from the profile, because the derivation shows how the depth of a marked node enters the series, and this is the method of the rest of the section.

**Theorem P4.8.72 (the internal path length).** Let $I(t)$ be the internal path length of the binary tree $t$. The sum of $I(t)$ over all binary trees $t$ with $n$ nodes is $4^n - (3n+1)C_n$. So for a uniform binary tree
$$\mathrm{E}[I_n] = \frac{(n+1)4^n}{\binom{2n}{n}} - (3n+1).$$

Lean: no statement in the project (not yet stated).

*Proof.* Write $s = \sqrt{1 - 4z}$ for the series with constant term $1$, so that $s^2 = 1 - 4z$, and $C = \frac{1 - s}{2z}$ by P3 Section 3.3. Then $2zC = 1 - s$. Since $z = \frac{1 - s^2}{4}$, also $C = \frac{2(1-s)}{1 - s^2} = \frac{2}{1 + s}$.

By the proof of the profile theorem, the sum over the trees of $I(t)$ is $\sum_k k N(n,k)$, and the generating function of these sums is
$$P(z) = \sum_{k \ge 0} k\, 2^k z^{k+1} C^{k+2} = zC^2 \sum_{k \ge 0} k x^k, \qquad x = 2zC = 1 - s.$$
Each coefficient of $P$ involves finitely many terms, because $x$ has no constant term. With $\sum_{k} k x^k = \frac{x}{(1-x)^2}$ this is
$$P = \frac{zC^2 (1 - s)}{s^2} = \frac{(1-s)^2 C}{2 s^2},$$
since $zC = \frac{1-s}{2}$.

Now $\sum_{n \ge 0} 4^n z^n = \frac{1}{1 - 4z} = \frac{1}{s^2}$. For the other part differentiate $C = 1 + zC^2$ to get $C'(1 - 2zC) = C^2$, so $C' = \frac{C^2}{s}$. Then $\sum_n (3n + 1) C_n z^n = 3zC' + C = \frac{3zC^2}{s} + C = \frac{3(C-1)}{s} + C$, because $zC^2 = C - 1$. With $C = \frac{2}{1+s}$ and $C - 1 = \frac{1-s}{1+s}$,
$$\frac{1}{s^2} - \frac{3(C-1)}{s} - C = \frac{(1 + s) - 3s(1 - s) - 2s^2}{s^2 (1+s)} = \frac{(1-s)^2}{s^2(1+s)} = \frac{(1-s)^2 C}{2 s^2} = P.$$
So the coefficient of $z^n$ in $P$ is $4^n - (3n+1)C_n$. Dividing by $C_n$, with $\frac{4^n}{C_n} = \frac{(n+1)4^n}{\binom{2n}{n}}$, gives the mean. $\square$

**Example P4.8.73 (small trees).** For $n = 3$ the sum is $4^3 - 10 \cdot 5 = 14$, which is the sum of the path lengths $3, 3, 3, 3, 2$ of the five trees, and the mean is $\frac{14}5$. For $n = 4$ the sum is $256 - 13 \cdot 14 = 74$ and the mean is $\frac{37}{7}$. For $n = 5$ the sum is $1024 - 16 \cdot 42 = 352$.

**Example P4.8.74 (the same sum from the profile).** For $n = 4$, $\sum_k k N(4, k) = 18 + 32 + 24 = 74$, the value of the theorem.

The asymptotic form of the mean needs the size of the central binomial coefficient.

**Corollary P4.8.75 (the size of the mean).** For a uniform binary tree of size $n$,
$$\mathrm{E}[I_n] = \sqrt\pi\, n^{3/2} - 3n + \frac98\sqrt{\pi n} - 1 + O(n^{-1/2}),$$
so the mean depth of a node is $\frac{\mathrm{E}[I_n]}{n} = \sqrt{\pi n} - 3 + O(n^{-1/2})$.

Lean: no statement in the project (not yet stated).

*Proof.* Stirling's formula with its first correction gives, by Theorem P5.4.54, $\binom{2n}{n} = \frac{4^n}{\sqrt{\pi n}}\bigl(1 - \frac{1}{8n} + O(n^{-2})\bigr)$. So $\frac{4^n}{\binom{2n}{n}} = \sqrt{\pi n}\bigl(1 + \frac{1}{8n} + O(n^{-2})\bigr)$, and
$$\frac{(n+1)4^n}{\binom{2n}{n}} = \sqrt{\pi n}\Bigl(n + 1 + \frac18 + O\bigl(\tfrac1n\bigr)\Bigr) = \sqrt\pi\, n^{3/2} + \frac98 \sqrt{\pi n} + O(n^{-1/2}).$$
Subtracting $3n + 1$ in the theorem gives the claim. $\square$

**Example P4.8.76 (the error term).** The exact mean is $\mathrm{E}[I_n] = 489.790$ for $n = 50$, $1491.418$ for $n = 100$ and $53111.976$ for $n = 1000$. The difference between these values and the four terms of the corollary is $0.0333$, $0.0235$ and $0.00744$. Multiplied by $\sqrt n$ the differences are $0.235$, $0.235$ and $0.235$, so the error is close to $0.235\,n^{-1/2}$.

**Example P4.8.77 (the two models side by side).** For $n = 1000$ the mean depth of a node in a random binary search tree is $\frac{a_{1000}}{1000} \approx 10.99$, from Section 8.1. In a uniform binary tree it is $53.11$, about five times as large, and the ratio grows like $\frac{\sqrt n}{\ln n}$.

The height is of the same order as the mean depth. Flajolet and Odlyzko proved in 1982 that the mean height of a uniform binary tree of size $n$ is $2\sqrt{\pi n} + O(n^{1/4 + \varepsilon})$ for every $\varepsilon > 0$, which is twice the leading term of the mean depth. This is quoted here without proof, and the start of the proof uses the method of this section. Let $B_h(z)$ be the series of the binary trees of height at most $h$. Then $B_0 = 1$ and $B_{h+1} = 1 + zB_h^2$, because a tree of height at most $h + 1$ is empty or has two subtrees of height at most $h$. The number of trees with $n$ nodes and height greater than $h$ is $[z^n](C - B_h)$, so the mean height is $\frac{1}{C_n}\sum_{h \ge 0} [z^n]\bigl(C(z) - B_h(z)\bigr)$. The rest of the proof studies the iteration $y \mapsto 1 + zy^2$ near the singularity $z = \frac14$ of $C$, where it approaches its fixed point $C(z)$ slowly, and turns the local form of the sum into the size of its coefficients by the singularity analysis of P5 Chapter 9.

The number of leaves has an even simpler form.

**Theorem P4.8.78 (the leaves).** The sum over all binary trees with $n \ge 1$ nodes of the number of leaves is $\binom{2n-2}{n-1}$. So the mean number of leaves of a uniform binary tree is
$$\frac{\binom{2n-2}{n-1}}{C_n} = \frac{n(n+1)}{2(2n-1)} = \frac n4 + \frac38 + O\bigl(\tfrac1n\bigr).$$
The number of leaves is one more than the number of nodes with two children.

Lean: no statement in the project (not yet stated).

*Proof.* A pair of a tree with $n$ nodes and a leaf of it is made like the pairs of the profile theorem: a path of $k$ steps, one arbitrary off-path subtree for each of the $k$ nodes before the leaf, and the leaf, which has no subtrees. The generating function is $\sum_k 2^k z^{k+1}C^k = \frac{z}{1 - 2zC} = \frac{z}{s}$. By the series of the central binomial coefficients in P3 Section 2.3, $\frac1s = \sum_m \binom{2m}{m} z^m$, so the coefficient of $z^n$ in $\frac zs$ is $\binom{2n-2}{n-1}$.

For the mean write $C_n = \frac{1}{n+1}\binom{2n}{n}$ and $\binom{2n}{n} = \frac{2n(2n-1)}{n^2}\binom{2n-2}{n-1} = \frac{2(2n-1)}{n}\binom{2n-2}{n-1}$. So $C_n = \frac{2(2n-1)}{n(n+1)}\binom{2n-2}{n-1}$, which gives the quotient. For the expansion, $\frac{n(n+1)}{2(2n-1)} = \frac n4 + \frac38 + \frac{3}{8(2n-1)}$, as the common denominator $8(2n-1)$ shows.

For the last claim, let $\ell$, $a$ and $b$ be the numbers of nodes with no child, one child and two children. Then $n = \ell + a + b$. Every node except the root is the child of exactly one node, so $n - 1 = a + 2b$. Subtracting, $1 = \ell - b$. $\square$

**Example P4.8.79 (three and four nodes).** For $n = 3$ the leaves total $\binom42 = 6$ over five trees: each path has one leaf and the balanced tree has two, so $4 + 2 = 6$. For $n = 4$ the total is $\binom63 = 20$ over $14$ trees, a mean of $\frac{10}7 = \frac{4 \cdot 5}{2 \cdot 7}$.

**Example P4.8.80 (two models).** A binary search tree on $n$ keys has $\frac{n+1}{3}$ leaves in the mean (Exercise 8.1-3), a fraction near $\frac13$ of the nodes, while a uniform binary tree has a fraction near $\frac14$. For $n = 1000$ the means are $333.67$ and $250.38$.

### Proof

The proofs in this section have one idea. A tree with a marked node is a path from the root to the node, with an arbitrary tree hanging off each node of the path, so its generating function is a product that depends only on the depth of the marked node. The sum over the depth is a geometric series in $2zC$, and $1 - 2zC = \sqrt{1-4z}$ is the quantity that makes the coefficients explicit. The search tree has no such decomposition, because the probability of a shape is not a function of the sizes along a path alone.

### Examples

**Example P4.8.81 (a long path).** The probability that a uniform tree of size $n = 10$ is a path is $\frac{2^9}{C_{10}} = \frac{512}{16796} = \frac{128}{4199} \approx 0.0305$, while for the search tree it is $\frac{2^9}{10!} \approx 0.000141$. The uniform model gives a path $216$ times the probability of the search tree.

**Example P4.8.82 (the profile for ten nodes).** The profile formula gives the mean number of nodes at depth $k$ for $n = 10$ as $\frac{N(10,k)}{16796}$. The deepest level $k = 9$ has $N(10, 9) = \frac{2^9 \cdot 11}{11} \binom{11}{0} = 512$, the number of paths.

### Exercises

Exercises 1 and 2 are checks by hand, and the profile of Exercise 2 is easiest to verify through its sum, which must be $n C_n$. Exercises 3 and 4 put the two models side by side: the uniform model counts shapes, the search tree weighs them by the product of the subtree sizes, and the root theorems of the two sections give the sizes of the left subtree. Exercise 5 is a listing that confirms the theorem on leaves. For Exercise 6 the relation between the leaves and the nodes with two children leaves only one unknown. Exercise 7 needs the corollary on the size of the mean and the cost formula of Section 8.1.

1. [10] Draw the five binary trees with three nodes, give the internal path length of each, and find the mean for the uniform model. Compare it with the mean $\frac83$ of the random binary search tree.
2. [M15] Use the profile theorem to find $N(5, k)$ for $k = 0, \dots, 4$, and check that the sum is $5 C_5$ and that $\sum_k k N(5,k) = 352$.
3. [M20] Prove that exactly $2^{n-1}$ binary trees with $n$ nodes are paths, in which no node has two children. Find the probability that a uniform tree of size $n$ is a path and the probability that a random binary search tree is one, and compute both for $n = 10$.
4. [M20] Find the distribution of the size of the left subtree for $n = 5$ in the uniform model and in the search tree model. What is the probability in each that the root has two nonempty subtrees?
5. [M20] List the $14$ binary trees with $4$ nodes by their number of leaves, and check that the total number of leaves is $\binom63 = 20$, as the theorem on leaves says.
6. [M22] Find the mean number of nodes with exactly one child in a uniform binary tree of size $n$, and show that it tends to $\frac n2$. Check it for $n = 4$.
7. [HM20] Estimate the mean depth $\frac{\mathrm{E}[I_n]}{n}$ for $n = 10^6$ with the corollary, and find the ratio to the mean depth $2(1 + \frac1n)H_n - 4$ of a node in a random binary search tree of the same size.

### Lean

The project has no statement about the uniform binary tree, its profile or its path length. Its binary trees of Section 6.2.2 carry keys, and its identity $E = I + 2n$, `TAOCP.S6_2_2.BTree.epl_eq`, holds for every shape. Mathlib has the Catalan numbers as `catalan`, with `catalan_succ` for the recurrence and `catalan_eq_centralBinom_div` for the closed form, and the count of binary trees with $n$ nodes as `BinaryTree.treesOfNumNodesEq_card_eq_catalan`. It also has `BinaryTree.numNodes` and `BinaryTree.height`. The path length, the profile and the generating-function argument are not in Mathlib.

### Notes and history

The number of binary trees was found by Euler and Segner in the 1750s in the problem of the triangulations of a polygon, and Catalan studied the numbers in 1838. The total path length of the binary trees is derived in TAOCP Volume 1, Section 2.3.4.5. The height of random trees was first found by Rényi and Szekeres (1967) for the labelled trees, and by de Bruijn, Knuth and Rice (1972) for the plane trees. Flajolet and Odlyzko (1982) gave the method for the simply generated families, which include the binary trees, and found the mean height $2\sqrt{\pi n}$ quoted in the section. The depth of a random node scaled by $\sqrt n$ has a limit law, which is outside this volume. The variance of the path length is not treated. The treatment of the generating function by marking a node follows `SeFl13` Sections 6.1 and 6.2 in outline, with its own proofs and examples.
