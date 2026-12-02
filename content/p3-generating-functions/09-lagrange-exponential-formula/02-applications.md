---
title: Counting trees with Lagrange's formula
sources: [GKP94, Knu97]
reads_with: [GKP94:5.4]
requires: [P3.1, P3.2, P3.3, P3.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Counting trees with Lagrange's formula

### Statement

Every tree has a root with smaller trees hanging from it, so a count of trees is an equation in which the series appears on both sides: $T = z\varphi(T)$, with $z$ for the root and $\varphi$ for what hangs from it. That is the shape of Lagrange's theorem, and the theorem turns the equation into a coefficient without any recursion. Section 3.3 reached the Catalan numbers by solving a quadratic equation, and said that Lagrange's formula would handle the equations of higher degree. The first application settles that, for trees in which every internal node has $m$ children.

**Definition P3.9.17 (plane $m$-ary tree).** Fix $m \ge 1$. A *plane $m$-ary tree* is either a single leaf, or a root together with an ordered list of exactly $m$ plane $m$-ary trees, its subtrees. The *size* of a tree is its number of internal nodes, that is, the nodes that are not leaves.

Lean: no statement in the project (not yet stated).

The order of the subtrees matters: two trees are the same only if their subtrees agree in each position. Binary trees are the case $m = 2$ and ternary trees the case $m = 3$.

**Example P3.9.18.** For $m = 2$ and size $3$ there are $5$ trees. The two subtrees of the root have sizes that add to $2$, so the sizes are $(2,0)$, $(1,1)$ or $(0,2)$. A tree of size $2$ has $2$ shapes, so the splits $(2,0)$ and $(0,2)$ give $2$ trees each, and the split $(1,1)$ gives $1$.

**Example P3.9.19.** For $m = 3$ and size $2$ there are $3$ trees: the root has three subtrees, one of which has one internal node and the other two are leaves, and the internal subtree can be in any of three positions.

The number $a_n$ of trees of size $n$ satisfies an equation that comes straight from the definition.

**Theorem P3.9.20 (the equation of the $m$-ary trees).** Let $a_n$ be the number of plane $m$-ary trees of size $n$ and $A(z) = \sum a_nz^n$. Then $A = 1 + zA^m$.

Lean: no statement in the project (not yet stated).

The equation is a root (the factor $z$) and $m$ subtrees (the factor $A^m$), with $1$ for the leaf. The equation is not yet solved. A quadratic has a solution formula, as in Section 3.3, but a cubic is not so easy, and this is where Lagrange's theorem helps. Put $T = A - 1$. Then $T = z(1+T)^m$, which is the equation $T = z\varphi(T)$ with $\varphi = (1+z)^m$. Lagrange's theorem gives more than the coefficients of the solution: it gives those of every power of it, with any integer exponent, and the extra generality costs nothing.

**Theorem P3.9.21 (powers of the series $B_t$).** Let $t \ge 1$ be an integer. The equation $B = 1 + zB^t$ has exactly one series solution $B_t$. For every integer $r$ (positive, zero or negative) and every $n \ge 1$,
$$[z^n]\,B_t(z)^r = \frac rn\binom{tn+r-1}{n-1},$$
and $[z^0]B_t^r = 1$. For $r \ge 1$ this equals $\dfrac{r}{tn+r}\dbinom{tn+r}{n}$.

Lean: no statement in the project (not yet stated).

The series $B_t$ is the generalized binomial series of TAOCP Section 1.2.9, and $B_2$ is the Catalan series of Section 3.3. The theorem says that all its powers have coefficients of the same shape, with the exponent $r$ as a factor.

**Example P3.9.22.** For $t = 2$ and $r = 1$ the formula gives $[z^n]B_2 = \frac1n\binom{2n}{n-1}$, which is $1, 2, 5, 14$ for $n = 1, \dots, 4$. For $r = 2$ it gives $[z^n]B_2^2 = \frac2n\binom{2n+1}{n-1}$, which is $2, 5, 14$ for $n = 1, 2, 3$, so that $B_2^2 = 1 + 2z + 5z^2 + 14z^3 + \cdots$, the Catalan series shifted by one place. That is no accident: from $B = 1 + zB^2$ it follows that $B^2 = (B-1)/z$.

**Example P3.9.23.** A negative exponent works the same way. For $t = 3$ and $r = -1$ the formula is $[z^n]B_3^{-1} = -\frac1n\binom{3n-2}{n-1}$, with the values $-1$, $-\frac12\binom41 = -2$ and $-\frac13\binom72 = -7$ at $n = 1, 2, 3$, so $B_3^{-1} = 1 - z - 2z^2 - 7z^3 - \cdots$. A direct check: $B = 1 + zB^3$ gives $1 = B^{-1} + zB^2$, so $B^{-1} = 1 - zB^2$, and $B_3^2 = 1 + 2z + 7z^2 + \cdots$ gives the same coefficients.

Setting $r = 1$ closes the account of Section 3.3.

**Corollary P3.9.24 (counts of $m$-ary trees).** The number of plane $m$-ary trees of size $n$ is
$$a_n = \frac{1}{(m-1)n+1}\binom{mn}{n}.$$
In particular the Catalan numbers are $C_n = \frac1{n+1}\binom{2n}n$, and the number of ternary trees of size $n$ is $\frac1{2n+1}\binom{3n}{n}$, with values $1, 1, 3, 12, 55, 273, 1428$ for $n = 0, \dots, 6$.

Lean: Mathlib has `catalan_eq_centralBinom_div` for the case $m = 2$ (proved in Mathlib); the project does not state the general count.

**Example P3.9.25.** For $m = 3$ and $n = 3$ the formula gives $\binom93/7 = 84/7 = 12$. By hand, the root has three subtrees whose sizes add to $2$. The sizes $(2,0,0)$ in any of $3$ positions, with $3$ trees of size $2$, give $9$; the sizes $(1,1,0)$ in any of $3$ positions give $3$. The total is $12$.

**Example P3.9.26.** For $m = 4$ and $n = 3$ the formula gives $\binom{12}3/10 = 22$, and Exercise 1 checks this by shapes.

Lagrange's formula applies in the same way to labelled trees. A *tree* on a finite set $S$ of labels is a graph with vertex set $S$ that is connected and has no cycle. It is *rooted* when one of its vertices is marked as the root. A *rooted forest* on $S$ is a set of rooted trees on disjoint sets of labels whose union is $S$; it is the same as a graph with vertex set $S$ without cycles in which each component has a marked root.

**Definition P3.9.27 (labelled trees and forests).** Let $\tau_n$ be the number of trees on $\{1, \dots, n\}$ and $r_n$ the number of rooted trees on this set, with $r_0 = 0$. Let $R(z) = \sum r_nz^n/n!$.

Lean: Mathlib has `SimpleGraph.IsTree` and the count of edges of a tree, `SimpleGraph.IsTree.card_edgeFinset` (proved in Mathlib); the project does not state the number of trees.

**Example P3.9.28.** On $\{1,2,3\}$ there are $3$ trees, the paths with the middle vertex $1$, $2$ or $3$. Each has $3$ possible roots, so $r_3 = 9$, and $\tau_3 = 3$.

**Example P3.9.29.** On $\{1,2,3,4\}$ there are $16$ trees: $4$ stars, in which one vertex is joined to the other three, and $12$ paths, since a path is one of the $4!$ orderings of the vertices read in either direction. So $r_4 = 64$.

A rooted tree is a root together with a set of rooted trees, one for each neighbour of the root. That is exactly the shape of the equation $T = z\varphi(T)$ with $\varphi = e^z$, the exponential of Section 4.2.

**Theorem P3.9.30 (Cayley).** The series $R$ satisfies $R = ze^{R}$. Hence
$$r_n = n^{n-1}, \qquad \tau_n = n^{n-2}\quad(n \ge 1).$$

Lean: no statement in the project (not yet stated).

The first equation is the structure: a rooted tree is a root plus a set of rooted trees. The second is the formula $[z^n]T = n^{n-1}/n!$ of the example in Section 9.1.

**Example P3.9.31.** For $n = 5$: $r_5 = 5^4 = 625$ and $\tau_5 = 125$. For $n = 6$: $\tau_6 = 1296$, and for $n = 7$ it is $16807$. A direct count of the edge sets of the complete graph that form a tree gives these three values.

The same equation counts forests, because $R^k$ is the series of $k$ rooted trees.

**Theorem P3.9.32 (rooted forests).** For $1 \le k \le n$:

1. The number of rooted forests on $\{1, \dots, n\}$ with $k$ trees is $\dbinom{n-1}{k-1}n^{n-k}$.
2. For each set $S$ of $k$ labels, the number of rooted forests whose roots are exactly the vertices of $S$ is $k\,n^{n-k-1}$.
3. The number of rooted forests with any number of trees is $(n+1)^{n-1}$.

Lean: no statement in the project (not yet stated).

The first part counts a forest whatever its roots are, and the second prescribes the roots.

**Example P3.9.33.** For $n = 4$ the numbers of forests with $k = 1, 2, 3, 4$ trees are $64, 48, 12, 1$, which add to $125 = 5^3$. For $k = 3$ the forest has one edge, and there are $6$ edges and $2$ choices of the root of the edge, so $12$. With the roots prescribed as $\{1,2,3\}$ the count is $3\cdot 4^0 = 3$, one for each of the three roots from which vertex $4$ can hang.

**Example P3.9.34.** Take $n = 3$ and $k = 2$. The forests have one edge, so there are $3$ edges, each with $2$ choices of the root of the edge, so $6 = \binom21 3^1$. With roots $\{1, 2\}$ the count is $2 \cdot 3^0 = 2$: vertex $3$ hangs from $1$ or from $2$.

Part 4 of Lagrange's theorem earns its place on the sequences of rooted trees: part 2 leads there to a sum, and part 4 to a single term.

**Theorem P3.9.35 (sequences of rooted trees).** The series $1/(1 - R)$ has the coefficients $[z^n]\frac{1}{1-R(z)} = \dfrac{n^n}{n!}$. Hence the number of sequences of rooted trees on disjoint label sets with union $\{1, \dots, n\}$ is $n^n$.

Lean: no statement in the project (not yet stated).

The number $n^n$ is the number of functions from $\{1,\dots,n\}$ to itself, so the theorem says that a function and a sequence of rooted trees are equinumerous. Section 9.3 explains why: a function splits into connected pieces, each a cycle of rooted trees.

**Example P3.9.36.** For $n = 3$: sequences of one rooted tree number $9$; sequences of two rooted trees number $2 \cdot 6 = 12$ (the forests with two trees, in either order); sequences of three single vertices number $3! = 6$. The total is $9 + 12 + 6 = 27 = 3^3$.

**Example P3.9.37.** For $n = 2$: one rooted tree on $\{1,2\}$ in $2$ ways, and two single vertices in $2$ orders, so $4 = 2^2$.

### Proof

*Proof of the equation of the $m$-ary trees.* A tree of size $n \ge 1$ is a root, which is one internal node, and an ordered list of $m$ subtrees whose sizes add to $n - 1$; a tree of size $0$ is the single leaf. So $a_0 = 1$ and $a_n = \sum a_{n_1}\cdots a_{n_m}$ over the lists $(n_1, \dots, n_m)$ of nonnegative integers with sum $n - 1$. This sum is $[z^{n-1}]A^m$, so $A = 1 + zA^m$. $\square$

*Proof of the theorem on powers.* The equation $B = 1 + zB^t$ forces $B(0) = 1$. Put $T = B - 1$; then $T(0) = 0$ and $T = z(1+T)^t$, which is the equation of Lagrange's theorem with $\varphi = (1+z)^t$ and $\varphi(0) = 1 \ne 0$. By part 1 of the theorem the equation has exactly one solution, so $B_t$ exists and is unique. For an integer $r$ let $F = (1+z)^r$, which is a series because $1 + z$ is invertible, with $F' = r(1+z)^{r-1}$ by the power rule. Then $F(T) = (1+T)^r = B^r$, and part 2 of Lagrange's theorem gives, for $n \ge 1$,
$$[z^n]B^r = \frac1n[z^{n-1}]\,r(1+z)^{r-1}(1+z)^{tn} = \frac rn[z^{n-1}](1+z)^{tn+r-1} = \frac rn\binom{tn+r-1}{n-1}.$$
The last step uses the binomial series $(1+z)^m = \sum_j\binom mjz^j$ for an integer $m$ of either sign (Definition P3.2.42). For $r \ge 1$ the identity $\binom{tn+r}{n} = \frac{tn+r}{n}\binom{tn+r-1}{n-1}$ turns the right side into $\frac r{tn+r}\binom{tn+r}{n}$. $\square$

*Proof of the corollary.* The series $A$ of the $m$-ary trees solves $A = 1 + zA^m$, and $B_m$ is the only solution, so $A = B_m$. Put $t = m$ and $r = 1$ in the theorem: $a_n = \frac1{mn+1}\binom{mn+1}{n}$. Since $\binom{mn+1}{n} = \frac{mn+1}{(m-1)n+1}\binom{mn}{n}$, this is $\frac1{(m-1)n+1}\binom{mn}n$. For $m = 2$ it is $\frac{1}{n+1}\binom{2n}{n}$, and for $m = 3$ it is $\frac1{2n+1}\binom{3n}n$. $\square$

The idea of the proof of Cayley's theorem is to read the equation off the structure first, and to let Lagrange's theorem solve it.

*Proof of Cayley's theorem.* Let $f_m$ be the number of sets of rooted trees on label sets that partition an $m$-set, with $f_0 = 1$ for the empty set. Each such set is made from the tree that contains the smallest label, a rooted tree on its label set, and a set of rooted trees on the remaining labels, in exactly one way. So the method of the first block (Theorem P3.4.33) applies with $\mathcal A$ the class of rooted trees, which has no structure on the empty set, and gives $\sum f_mz^m/m! = e^{R}$.

A rooted tree on $\{1, \dots, n\}$ is determined by its root $v$, one of $n$ vertices, and a set of rooted trees on the remaining $n - 1$ labels: remove $v$, and each component of what remains is a tree that is rooted at its unique vertex adjacent to $v$. Conversely, a root $v$ and a set of rooted trees on the other labels give a rooted tree by joining $v$ to the root of each tree of the set, and the two constructions are inverse to each other. Hence $r_n = nf_{n-1}$ for $n \ge 1$, that is $\frac{r_n}{n!} = \frac{f_{n-1}}{(n-1)!}$, and so $R = z\sum_m f_mz^m/m! = ze^{R}$.

Since $R(0) = 0$, the series $R$ is the series $T$ of Lagrange's theorem for $\varphi = e^z$, and by uniqueness there is no other. Part 2 with $F = z$ gives
$$\frac{r_n}{n!} = \frac1n[z^{n-1}]e^{nz} = \frac1n\cdot\frac{n^{n-1}}{(n-1)!} = \frac{n^{n-1}}{n!},$$
so $r_n = n^{n-1}$. A tree on $n \ge 1$ vertices has exactly $n$ rootings, so $r_n = n\tau_n$ and $\tau_n = n^{n-2}$. $\square$

*Proof of the theorem on forests.* An ordered list of $k$ rooted trees on disjoint label sets with union $\{1, \dots, n\}$ has the series $R^k$, by the labelled product (Theorem P3.4.24) applied $k - 1$ times. A rooted forest with $k$ trees corresponds to exactly $k!$ such lists, since its trees are non-empty and disjoint and so can be put in order in $k!$ ways. So the number of forests is $n![z^n]R^k/k!$. Part 3 of Lagrange's theorem with $\varphi = e^z$ gives $[z^n]R^k = \frac kn[z^{n-k}]e^{nz} = \frac kn\cdot\frac{n^{n-k}}{(n-k)!}$, so the number of forests is
$$\frac{n!}{k!}\cdot\frac kn\cdot\frac{n^{n-k}}{(n-k)!} = \binom nk\frac kn\,n^{n-k} = \binom{n-1}{k-1}n^{n-k},$$
since $\binom nk\frac kn = \binom{n-1}{k-1}$. This is part 1.

For part 2, relabelling the vertices by a permutation $\sigma$ of $\{1, \dots, n\}$ carries the forests with the root set $S$ one to one onto those with the root set $\sigma(S)$. So all $\binom nk$ sets of $k$ roots have the same number of forests, and it is $\binom{n-1}{k-1}n^{n-k}\big/\binom nk = \frac kn\,n^{n-k} = k\,n^{n-k-1}$.

For part 3, sum part 1 over $k$ and use the binomial theorem with $j = k - 1$:
$$\sum_{k=1}^n\binom{n-1}{k-1}n^{n-k} = \sum_{j=0}^{n-1}\binom{n-1}{j}n^{n-1-j}1^j = (n+1)^{n-1}.\ \square$$

*Proof of the theorem on sequences.* The class of sequences of rooted trees on disjoint label sets is the class of ordered blocks of Theorem P3.4.36 with $\widehat A = R$, which has $a_0 = 0$, so its series is $1/(1 - R)$. Take $F(z) = 1/(1-z)$ in part 4 of Lagrange's theorem with $\varphi = e^z$. Here $\varphi - z\varphi' = (1 - z)e^z$ and $\varphi^{n-1} = e^{(n-1)z}$, so
$$[z^n]\frac1{1-R} = [z^n]\,\frac{1}{1-z}\,e^{(n-1)z}(1-z)e^z = [z^n]e^{nz} = \frac{n^n}{n!}.\ \square$$

### Examples

The first form of Lagrange's theorem also gives the number of sequences of rooted trees, but less directly. With $F = 1/(1-z)$ and $F' = 1/(1-z)^2$ it says $[z^n]\frac1{1-R} = \frac1n[z^{n-1}]\frac{e^{nz}}{(1-z)^2} = \frac1n\sum_{j=0}^{n-1}(n-j)\frac{n^j}{j!}$, so the two forms together prove that $\sum_{j=0}^{n-1}(n-j)\frac{n^j}{j!} = \frac{n^n}{(n-1)!}$. For $n = 3$ the sum is $3 + 2\cdot3 + \frac92 = \frac{27}2$ and $\frac{27}{2!} = \frac{27}2$. The second form absorbs the factor $1-z$ and leaves a single coefficient, which is why it is the better tool here.

A last example shows how a restriction on the trees changes only $\varphi$. Rooted labelled trees in which every vertex has at most $2$ children have $\varphi = 1 + z + z^2/2$, a root with a set of at most two subtrees, and Lagrange's formula then gives $[z^n]T = \frac1n[z^{n-1}](1 + z + z^2/2)^n$. For $n = 3$ this is $\frac13\bigl(3\cdot\frac12 + 3\bigr) = \frac32$, so there are $3!\cdot\frac32 = 9$ such trees, and they are all $9$ rooted trees on $3$ labels, since no vertex of a $3$-vertex tree has $3$ children. For $n = 4$ Exercise 3 finds $60$, which is $64 - 4$: the $4$ stars rooted at their centre are the only ones excluded.

### Exercises

Exercises 1 and 2 check the formulas on small cases by listing. Exercises 3 to 5 apply Cayley's theorem and Lagrange's formula to variants of the counts, and Exercise 6 turns the theorem on sequences into an identity that has no obvious proof. Exercises 7 and 8 return to the Catalan numbers: the first is the convolution identity for all the series $B_t$, and the second counts plane trees.

1. [10] Count the plane $4$-ary trees of size $3$ by the sizes of the four subtrees of the root, and compare with $22$.
2. [M20] For $n = 4$ and the root set $\{1, 2\}$, list the rooted forests and compare with $k\,n^{n-k-1}$ for $k = 2$.
3. [M22] A rooted tree is *at most binary* if every vertex has at most two children. Show that the series of the labelled rooted at-most-binary trees satisfies $T = z(1 + T + T^2/2)$, and find the number of them on $4$ labels. Check the answer by counting the rooted trees on $4$ labels that have a vertex with $3$ children.
4. [M22] The series of the unrooted labelled trees is $U(z) = \sum_{n \ge 1}\tau_nz^n/n!$. Show that $U = R - R^2/2$, and deduce $\tau_n = n^{n-2}$ again from part 3 of Lagrange's theorem.
5. [M22] Let $d \ge 1$ and $n \ge d + 1$. Show that the number of trees on $\{1, \dots, n\}$ in which vertex $1$ has degree $d$ is $\binom{n-2}{d-1}(n-1)^{n-1-d}$. Check that the sum over $d$ is $n^{n-2}$ for $n = 4$.
6. [M25] Deduce from the theorem on sequences that $\sum_{k=1}^n k!\binom{n-1}{k-1}n^{n-k} = n^n$, and check the case $n = 4$.
7. [M25] Prove that $\sum_{k=0}^n\frac{r}{tk+r}\binom{tk+r}{k}\frac{s}{t(n-k)+s}\binom{t(n-k)+s}{n-k} = \frac{r+s}{tn+r+s}\binom{tn+r+s}{n}$ for integers $t, r, s \ge 1$ and $n \ge 0$, and find what it says for $t = 2$ and $r = s = 1$.
8. [M20] A *plane tree* is a root with an ordered list of subtrees, with any number of subtrees allowed. Show that the number of plane trees with $n$ nodes is $C_{n-1}$ by the equation $P = z/(1 - P)$ and Lagrange's formula, and list the five plane trees with four nodes.

### Lean

The project states none of the tree counts. Mathlib has `catalan` with its closed form `catalan_eq_centralBinom_div`, and it has trees as acyclic connected graphs with the edge count of a tree, `SimpleGraph.IsTree.card_edgeFinset`, but it has neither Cayley's count of labelled trees nor the number of $m$-ary trees. A formal derivation would need the composition of series with the exponential, the first-block theorem and Lagrange's theorem, and the project states none of these.

### Notes and history

The formula $n^{n-2}$ for the number of labelled trees is due to Cayley, who stated it in 1889, and it has many proofs; the one here by Lagrange's theorem is of the kind that TAOCP Section 2.3.4.4 uses. The coding of a tree by a sequence of $n - 2$ labels, due to Prüfer, gives a bijective proof. The formula $k\,n^{n-k-1}$ for the forests with prescribed roots is also classical and has a bijective proof.

The numbers $\frac1{(m-1)n+1}\binom{mn}n$ are the Fuss-Catalan numbers, and the series $B_t$ is the generalized binomial series. Chapter 8 counts binary trees and plane trees directly and gives the bijections between them and the other objects of the Catalan family; the two chapters meet in the formula $C_n = \frac1{n+1}\binom{2n}{n}$, which is derived here without a quadratic equation.
