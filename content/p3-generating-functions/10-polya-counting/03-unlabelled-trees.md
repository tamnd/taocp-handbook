---
title: Unlabelled trees
follows: "2.3.4.4"
sources: [FlSe09, Knu97]
reads_with: [FlSe09:A.5]
requires: [P3.2, P3.4, P3.5, P6.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Unlabelled trees

### Statement

Cayley's count of labelled trees, $n^{n-2}$ for free trees and $n^{n-1}$ for rooted ones, counts trees whose vertices have names. A tree that is drawn on paper has no names, and two drawings are the same tree when one can be bent into the other. The counts of these unlabelled trees are smaller than the labelled ones, by an amount that is not a simple factor, because a tree with symmetry has fewer distinct labellings than a tree without. This is exactly the situation of the cycle index: the labelled trees are the objects, relabelling is a group action, and the unlabelled trees are the orbits.

The first structure is the rooted tree, where one vertex is marked, and its recursive description makes the counting almost mechanical: a rooted tree is a root together with a collection of smaller rooted trees, and the collection has no order.

**Definition P3.10.38 (rooted tree).** A rooted tree is a tree with one vertex, the root, marked, and two rooted trees are the same when an isomorphism of the trees carries the root to the root. Equivalently, a rooted tree is a root together with a finite multiset of rooted trees, its subtrees, which are the trees that hang from the children of the root. The size of a rooted tree is its number of vertices, and $t_n$ is the number of rooted trees of size $n$.

Lean: no statement in the project (not yet stated). Mathlib has `SimpleGraph.IsTree` for free trees on a fixed vertex type.

Write a rooted tree as the list of its subtrees in square brackets, so that $[\,]$ is a single vertex, $[[\,]]$ is a root with one child, and $[[\,][\,]]$ is a root with two leaves.

**Example P3.10.39.** There are four rooted trees with four vertices: $[[\,][\,][\,]]$, a root with three leaves; $[[\,][[\,]]]$, a root with a leaf and a path of length $1$; $[[[\,][\,]]]$, a root with one child that has two leaves; and $[[[[\,]]]]$, a path. So $t_4 = 4$, and $t_1, t_2, t_3 = 1, 1, 2$ with the trees $[\,]$, $[[\,]]$, $[[\,][\,]]$ and $[[[\,]]]$.

**Example P3.10.40.** The two ordered trees $[[\,][[\,]]]$ and $[[[\,]][\,]]$, which differ in the order of the children, are one rooted tree. The ordered trees with $n$ vertices, whose children are in a fixed left-to-right order, number $\frac1n\binom{2n-2}{n-1}$ (Chapter 8), $1, 1, 2, 5, 14, 42$ for $n = 1, \ldots, 6$, and the rooted trees number $1, 1, 2, 4, 9, 20$: the two counts part at $n = 4$, where the two ordered trees above make one rooted tree.

The multiset of subtrees is the ingredient that needs care. Chapter 5 found the series of all the multisets of a class (Definition P3.5.11, Theorems P3.5.29 and P3.5.33) by choosing, size by size, how many copies of each object to take. That argument does not see the number of members, and the trees in which every vertex has at most two or exactly three children need it. A multiset of $m$ objects is a sequence of length $m$ in which the order is forgotten, so it is an orbit of $S_m$, and the cycle index gives its series directly.

**Definition P3.10.41 (multisets of a class).** Let $\mathcal A$ be a set of objects with a size, in which there are $a_m$ objects of size $m$ for each $m \ge 1$ and none of size $0$, and let $A(z) = \sum_{m \ge 1} a_m z^m$. A multiset of $\mathcal A$ is a finite collection of objects in which an object may occur several times, and the order does not matter, as in Definition P3.5.11; its size is the sum of the sizes of its members, counted with their multiplicities. The series of the multisets is
$$\operatorname{MSET}[A](z) = \sum_{n \ge 0} (\text{the number of multisets of size } n)\, z^n,$$
where the empty multiset has size $0$.

Lean: no statement in the project (not yet stated).

**Example P3.10.42.** Let $\mathcal A$ have one object of each size $m \ge 1$ (a part of size $m$). A multiset of $\mathcal A$ of size $n$ is a multiset of positive integers that add to $n$, that is, a partition of $n$. So $\operatorname{MSET}[z/(1-z)](z) = \sum_n p(n)z^n$, with $p(n) = 1, 1, 2, 3, 5, 7, 11$ for $n = 0, \ldots, 6$.

**Example P3.10.43.** Let $\mathcal A$ have two objects, both of size $1$, called $a$ and $b$. A multiset of size $n$ has $i$ copies of $a$ and $n - i$ copies of $b$, so there are $n + 1$ of them, and $\operatorname{MSET}[2z] = 1/(1-z)^2$.

**Theorem P3.10.44 (the multiset construction).** With $A$ as above, the multisets of exactly $m$ objects of $\mathcal A$ have the series $Z(S_m;\ A(z), A(z^2), \ldots, A(z^m))$, and
$$\operatorname{MSET}[A](z) = \exp\Bigl(\sum_{k \ge 1} \frac{A(z^k)}{k}\Bigr) = \prod_{m \ge 1} \frac{1}{(1 - z^m)^{a_m}}.$$

Lean: no statement in the project (not yet stated).

The first formula says that the series of multisets with $m$ members is the cycle index of $S_m$ with $x_k$ replaced by $A(z^k)$, which is what the theorem of Pólya predicts when the colours are the objects and the weight of a colour is its size. The second and third are the identities for the sum over all $m$, which Chapter 5 proved as Theorems P3.5.33 and P3.5.29 and which come out here a second way; the third is the form in which one computes, since it needs only the numbers $a_m$.

**Example P3.10.45.** For $m = 2$ the multisets of two objects have the series $\frac12\bigl(A(z)^2 + A(z^2)\bigr)$: the first term counts ordered pairs, and the second corrects for the pairs that are $(x, x)$. A multiset $\{x, y\}$ with $x \ne y$ comes from the two ordered pairs $(x, y)$ and $(y, x)$ and gets $\frac12 + \frac12$ from the first term; a multiset $\{x, x\}$ comes from one ordered pair, gets only $\frac12$ from the first term, and the missing $\frac12$ comes from $A(z^2)$. For the partition objects, $A = z/(1-z)$, the coefficient of $z^6$ is $\frac12\bigl(\sum_{i+j=6}1 + [\,3 \text{ is a size}\,]\bigr) = \frac12(5 + 1) = 3$, the partitions of $6$ into exactly two parts, $5+1$, $4+2$, $3+3$.

**Example P3.10.46.** For $a_1 = 1$ and $a_2 = 1$ (an object of size $1$ and an object of size $2$), the product is $\frac{1}{(1-z)(1-z^2)} = 1 + z + 2z^2 + 2z^3 + 3z^4 + \cdots$: the multisets of size $4$ are $1111, 112, 22$.

Now the trees. A rooted tree of size $n$ is a root and a multiset of rooted trees of total size $n - 1$, and no other data, so its series is $z$ times the series of multisets of rooted trees.

**Theorem P3.10.47 (rooted trees).** The series $T(z) = \sum_{n \ge 1} t_n z^n$ of the rooted trees satisfies
$$T(z) = z \exp\Bigl(\sum_{k \ge 1} \frac{T(z^k)}{k}\Bigr) = z\prod_{m \ge 1}\frac{1}{(1 - z^m)^{t_m}},$$
and the numbers $t_n$ obey $t_1 = 1$ and
$$n\, t_{n+1} = \sum_{k=1}^{n} s_k\, t_{n+1-k}, \qquad s_k = \sum_{d \mid k} d\, t_d.$$
They are $t_1, \ldots, t_{13} = 1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842, 4766, 12486$.

Lean: no statement in the project (not yet stated).

The equation fixes $T$ because the coefficient of $z^n$ on the right depends only on $t_1, \ldots, t_{n-1}$; the recurrence is the same equation with the exponential removed by a logarithmic derivative, and it is the form that TAOCP uses to compute the table.

**Example P3.10.48.** The recurrence for $n = 4$ needs $s_1 = 1$, $s_2 = 1 + 2 \cdot 1 = 3$, $s_3 = 1 + 3 \cdot 2 = 7$ and $s_4 = 1 + 2 \cdot 1 + 4 \cdot 4 = 19$, and gives $4t_5 = s_1t_4 + s_2t_3 + s_3t_2 + s_4t_1 = 4 + 6 + 7 + 19 = 36$, so $t_5 = 9$.

**Example P3.10.49.** The product form gives the same numbers. Up to $z^4$, $T = z + z^2 + 2z^3 + 4z^4 + \cdots$ and $z\prod(1-z^m)^{-t_m} = z \cdot \frac{1}{(1-z)(1-z^2)(1-z^3)^2(1-z^4)^4\cdots}$, whose first coefficients are $1, 1, 2, 4$ by the expansion $\frac{1}{(1-z)(1-z^2)} = 1 + z + 2z^2 + 2z^3 + \cdots$ and the factor $(1-z^3)^{-2} = 1 + 2z^3 + \cdots$: the coefficient of $z^3$ is $2 + 2 = 4$, which is $t_4$.

A rooted tree remembers a vertex, and when the vertex is forgotten the tree is a free tree. The free trees are fewer than the rooted trees, and the next theorem finds them from the rooted ones with an identity that is special to trees.

**Definition P3.10.50 (free tree, automorphism).** A free tree is a tree up to isomorphism: two trees are the same when a bijection of the vertices preserves the edges. An automorphism of a tree is an isomorphism of the tree with itself; the automorphisms form a group $\operatorname{Aut}(T)$ that acts on the vertices and on the edges. Write $f_n$ for the number of free trees with $n$ vertices.

Lean: no statement in the project (not yet stated). Mathlib has `SimpleGraph.IsTree`, and the automorphisms of a graph as `SimpleGraph.Iso`.

**Example P3.10.51.** The free trees with $4$ vertices are the path and the star, so $f_4 = 2$. The path has $\operatorname{Aut}$ of order $2$ (reversal), which swaps the two leaves and the two middle vertices; the star has $\operatorname{Aut} = S_3$ on its leaves.

**Example P3.10.52.** The free trees with $5$ vertices are the path, the star, and the tree with a vertex of degree $3$ one of whose legs has length $2$; so $f_5 = 3$, while $t_5 = 9$. The nine rooted trees are the choices of an orbit of vertices of these three trees: $3$ for the path, $2$ for the star, $4$ for the third.

**Theorem P3.10.53 (Otter's formula).** The series $F(z) = \sum_{n \ge 1} f_n z^n$ of the free trees is
$$F(z) = T(z) - \tfrac12\bigl(T(z)^2 - T(z^2)\bigr),$$
and $f_1, \ldots, f_{12} = 1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551$.

Lean: no statement in the project (not yet stated).

The formula says that a free tree is a rooted tree, less an unordered pair of rooted trees, plus a correction for symmetric pairs. Where does the pair come from? From the edges: cutting an edge leaves two rooted trees, and the proof will be a count of vertices minus a count of edges, both up to symmetry, which for a tree is almost always $1$.

**Example P3.10.54.** The coefficient of $z^6$: $t_6 = 20$; $[z^6]T^2 = 2(t_1t_5 + t_2t_4) + t_3^2 = 2(9 + 4) + 4 = 30$; $[z^6]T(z^2) = t_3 = 2$; so $f_6 = 20 - \frac12(30 - 2) = 6$.

**Example P3.10.55.** For odd $n$ the correction vanishes: $f_7 = t_7 - \frac12[z^7]T^2 = 48 - \frac12 \cdot 2(t_1t_6 + t_2t_5 + t_3t_4) = 48 - (20 + 9 + 8) = 11$.

### Proof

The theorem on multisets is the theorem of Pólya read for trees: the objects are the colours, the weight of a colour is its size, and the series of multisets of $m$ objects is the sum of the weights of the orbits of $S_m$ on the $m$-tuples.

*Proof of the multiset construction.* The coefficient of $z^n$ involves only the objects of size at most $n$, finitely many, so take $R$ to be the finite set of objects of size at most $n$ and give each $r \in R$ the variable $y_r = z^{\text{size}(r)}$. A multiset of $m$ objects is an orbit of $S_m$ on the colourings $R^{\{1, \ldots, m\}}$, which are the $m$-tuples, since two tuples are rearrangements of each other exactly when they have the same multiset. The weight of a tuple is $z^{\text{the total size}}$, and the power sum is $p_k = \sum_{r} z^{k\,\text{size}(r)} = A(z^k)$ up to terms of order above $n$. The theorem of Pólya says that the series of the multisets of $m$ objects is $Z(S_m; A(z), \ldots, A(z^m))$.

Each monomial $\prod x_k^{c_k}$ of $Z(S_m)$ has $\sum_k kc_k = m$, and $A(z^k)$ has no term of order below $k$, so the term in $z$ has order at least $m$. So the sum over $m$ converges, and by the identity $\sum_m Z(S_m)u^m = \exp(\sum_k x_ku^k/k)$ of Section 10.2 at $u = 1$, $\operatorname{MSET}[A] = \exp\bigl(\sum_k A(z^k)/k\bigr)$. For the product, $\sum_k A(z^k)/k = \sum_m a_m \sum_k z^{km}/k = \sum_m a_m \ln\frac{1}{1 - z^m}$, and $\exp$ turns the sum into the product of $\exp(a_m\ln\frac1{1-z^m}) = (1-z^m)^{-a_m}$; the infinite product converges because the $m$-th factor is $1 + O(z^m)$. $\square$

For the trees, the one fact to see is that a rooted tree and its multiset of subtrees determine each other.

*Proof of the theorem on rooted trees.* A rooted tree of size $n \ge 1$ is a root with the multiset of its subtrees, of total size $n - 1$, and every multiset of rooted trees occurs, exactly once, because two rooted trees with the same multiset of subtrees are isomorphic, by an isomorphism that matches the equal subtrees in pairs, and the multiset determines the tree. So $T(z) = z\operatorname{MSET}[T](z)$ and the first claim is the multiset construction with $A = T$. The coefficient of $z^n$ in $\operatorname{MSET}[T]$ involves $t_m$ only for $m \le n$, so the coefficient of $z^{n+1}$ in $z\operatorname{MSET}[T]$ involves $t_m$ for $m \le n$, and the equation determines $t_{n+1}$.

For the recurrence, put $S(z) = \sum_{k \ge 1} T(z^k)/k$, so that $T = ze^{S}$. Differentiating, $T' = e^S + zS'e^S = (1 + zS')\,T/z$, hence $zT' = (1 + zS')T$, using $(e^S)' = S'e^S$. Now $zS'(z) = \sum_k z^k T'(z^k)$ is $\sum_k \sum_m m t_m z^{km}$, because $z T'(z) = \sum_m m t_m z^m$ and the substitution $z \mapsto z^k$ turns $\sum_m m t_m z^m$ into $\sum_m m t_m z^{km}$. The coefficient of $z^N$ is $s_N = \sum_{d \mid N} d\,t_d$. So $zT' = T + T\sum_{k \ge 1}s_kz^k$, and comparing the coefficients of $z^{n+1}$ gives $(n+1)t_{n+1} = t_{n+1} + \sum_{k=1}^n s_kt_{n+1-k}$, which is the recurrence. $\square$

The proof of Otter's formula needs two facts about trees. The first is that a free tree has a centre that no symmetry can move.

**Lemma P3.10.56 (the centre).** Every free tree $T$ has a centre, a single vertex or a single edge, that is mapped to itself by every automorphism of $T$.

Lean: no statement in the project (not yet stated).

*Proof.* A tree with one vertex has that vertex as its centre, and a tree with two vertices has its edge. Let $T$ have $n \ge 3$ vertices and let $T'$ be the tree obtained by removing all leaves. It is connected: a path between two vertices that are not leaves has all its inner vertices of degree at least $2$, so it does not use a leaf. It has no cycles, being part of $T$, and it has at least one vertex, since a tree with $n \ge 3$ vertices has a vertex that is not a leaf. It has fewer vertices than $T$. An automorphism of $T$ maps leaves to leaves, so it restricts to an automorphism of $T'$. Repeat with $T'$; the process stops at a tree with one vertex or with two, which is the centre, and each automorphism of $T$ restricts at each stage, so it maps the centre to itself. $\square$

The second fact is the identity that counts vertices and edges up to symmetry.

**Lemma P3.10.57 (vertices and edges).** Let $T$ be a free tree, let $v(T)$ and $e(T)$ be the numbers of orbits of $\operatorname{Aut}(T)$ on the vertices and on the edges, and let $\phi(T) = 1$ if the centre of $T$ is an edge whose two ends are exchanged by some automorphism, and $\phi(T) = 0$ otherwise. Then $v(T) - e(T) + \phi(T) = 1$.

Lean: no statement in the project (not yet stated).


*Proof.* Let $c$ be the centre of $T$. Every automorphism fixes $c$ as a set, hence preserves the distance of each vertex from $c$.

Suppose first that $c$ is a vertex. Each vertex $u \ne c$ has a parent $\pi(u)$, the next vertex on the unique path from $u$ to $c$, and $\pi(u)$ is nearer to $c$ than $u$ by one step. Send $u$ to the edge $\{u, \pi(u)\}$. This map from the vertices other than $c$ to the edges is one to one, because the edge $\{u, \pi(u)\}$ has $u$ as its end farther from $c$, so it determines $u$. It is onto: for an edge $\{u, u'\}$, the path from $u$ to $c$ either begins with the step to $u'$, and then $u' = \pi(u)$, or it does not, and then $u'$ followed by that path is a path from $u'$ to $c$, the only one, so $u = \pi(u')$. An automorphism $\alpha$ fixes $c$ and maps paths to paths, so $\pi(\alpha u) = \alpha\pi(u)$, and the bijection commutes with the automorphisms. Hence it carries orbits to orbits, and the orbits of edges correspond one to one to the orbits of vertices other than $c$. The vertex $c$ is an orbit by itself, so $e = v - 1$, and $\phi = 0$ because the centre is not an edge. So $v - e + \phi = 1$.

Suppose now that the centre is an edge $\{a, b\}$. Removing it leaves two trees, one containing $a$ and one containing $b$; give each vertex $u \notin \{a, b\}$ the parent $\pi(u)$, the next vertex on its path to $a$ or to $b$, whichever lies in its own part. The argument of the first case, applied in each part, gives a bijection $u \mapsto \{u, \pi(u)\}$ from the vertices other than $a$ and $b$ to the edges other than $\{a, b\}$, and it commutes with the automorphisms, because they map the edge $\{a, b\}$ to itself and so map the two parts to the two parts. The edge $\{a, b\}$ is an orbit by itself. The vertices $a$ and $b$ make one orbit if some automorphism exchanges them, which is the case $\phi = 1$, and two orbits otherwise, so they make $2 - \phi$ orbits, and the other vertices make $v - 2 + \phi$. Hence $e = 1 + (v - 2 + \phi)$, that is, $v - e + \phi = 1$. $\square$

*Proof of Otter's formula.* Sum the identity $v(T) - e(T) + \phi(T) = 1$ over the free trees $T$ with $n$ vertices; the left side gives $f_n$. Each of the three sums is a count of rooted structures.

A pair $(T, \text{an orbit of vertices})$ is a rooted tree of size $n$ up to isomorphism, and every rooted tree arises once, so $\sum_T v(T) = t_n$.

A pair $(T, \text{an orbit of edges})$ is determined by cutting the edge, which leaves two rooted trees (rooted at the ends of the edge) with $n$ vertices in all, and two edges lie in one orbit exactly when the two unordered pairs of rooted trees are isomorphic: an automorphism that carries one edge to the other carries the two parts of the first to the two parts of the second, root to root, and conversely isomorphisms of the parts, matched in either order, fit together into an automorphism of $T$, because each of the two edges joins the two roots of its parts. Conversely every unordered pair $\{R_1, R_2\}$ of rooted trees of total size $n$ comes from the tree obtained by joining the roots. The number of such unordered pairs is $\frac12\bigl([z^n]T^2 + [z^n]T(z^2)\bigr)$: the ordered pairs number $[z^n]T^2$, those with $R_1 = R_2$ number $[z^n]T(z^2)$, and each unordered pair with $R_1 \ne R_2$ comes from two ordered pairs. So $\sum_T e(T) = \frac12\bigl([z^n]T^2 + [z^n]T(z^2)\bigr)$.

Finally $\phi(T) = 1$ means that the centre edge is exchanged by an automorphism, and then cutting it leaves two isomorphic rooted trees. Conversely, join the roots of two copies of a rooted tree $R$: the exchange of the copies is an automorphism, it fixes no vertex, so the centre of this tree, which it must fix, is an edge, and the only edge it fixes is the joining edge. So the trees with $\phi = 1$ correspond to the rooted trees $R$ with $2|R| = n$, and $\sum_T\phi(T) = [z^n]T(z^2)$. Therefore
$$f_n = t_n - \tfrac12[z^n]T^2 - \tfrac12[z^n]T(z^2) + [z^n]T(z^2) = [z^n]\Bigl(T - \tfrac12\bigl(T^2 - T(z^2)\bigr)\Bigr).$$
The values follow from the values of $t_n$. $\square$

### Examples

**Example P3.10.58.** The path with $4$ vertices has the centre edge $\{2, 3\}$, which reversal swaps, so $\phi = 1$; it has $2$ orbits of vertices and $2$ of edges ($\{12, 34\}$ and $\{23\}$): $2 - 2 + 1 = 1$. The star with $4$ vertices has centre the middle vertex, $\phi = 0$, $2$ orbits of vertices and $1$ of edges: $2 - 1 + 0 = 1$.

**Example P3.10.59.** The tree on $5$ vertices with degrees $3, 2, 1, 1, 1$ loses its three leaves in the first round of the proof of Lemma P3.10.56, and what remains is the edge between the vertex of degree $3$ and the vertex of degree $2$. So the centre is that edge, and $\phi = 0$ because no automorphism can exchange two vertices of different degrees. Its vertices fall into $4$ orbits (the centre, the two short leaves together, the middle vertex of the long leg, its end), and its edges into $3$ (the two short edges together, the edge to the middle vertex, the last edge): $4 - 3 + 0 = 1$.

The two lemmas fit together by the following count, for the trees with $6$ vertices, which exhibits all the terms of Otter's formula at once.

**Example P3.10.60 (the six free trees with six vertices).** The six free trees on $6$ vertices are the path, the star with $5$ leaves, the tree with a vertex of degree $4$ and a leg of length $2$, the tree with a vertex of degree $3$ and legs of lengths $1, 1, 3$, the tree with a vertex of degree $3$ and legs $1, 2, 2$, and the tree with two adjacent vertices of degree $3$ (the double star). Their numbers $(v, e, \phi)$ are $(3, 3, 1)$, $(2, 1, 0)$, $(4, 3, 0)$, $(5, 4, 0)$, $(4, 3, 0)$ and $(2, 2, 1)$, each with $v - e + \phi = 1$, and the sums are $\sum v = 20 = t_6$, $\sum e = 16 = \frac12([z^6]T^2 + t_3) = \frac12(30 + 2)$ and $\sum \phi = 2 = t_3$. So $6 = 20 - 16 + 2$.

**Example P3.10.61 (labelled and unlabelled).** A tree with $n$ labelled vertices and a root is a rooted tree together with a labelling by $1, \ldots, n$, and two labellings of a rooted tree $R$ give the same labelled tree exactly when they differ by an automorphism. So $R$ has $n!/|\operatorname{Aut}(R)|$ labellings, and $\sum_R n!/|\operatorname{Aut}(R)|$ is the number $n^{n-1}$ of rooted labelled trees. For $n = 4$ the automorphism groups of the four rooted trees have the orders $6$ for $[[\,][\,][\,]]$, $1$ for $[[\,][[\,]]]$, $2$ for $[[[\,][\,]]]$ and $1$ for $[[[[\,]]]]$, and $4 + 24 + 12 + 24 = 64 = 4^3$. A rooted tree with no symmetry has $n!$ labellings, one with symmetry fewer, so the labelled count is always at most $n!$ times the unlabelled one.

**Example P3.10.62 (the numbers).** A table of the three sequences, for $n = 1, \ldots, 12$, shows how fast the symmetry matters. The labelled free trees are $n^{n-2}$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $t_n$ | 1 | 1 | 2 | 4 | 9 | 20 | 48 | 115 | 286 | 719 | 1842 | 4766 |
| $f_n$ | 1 | 1 | 1 | 2 | 3 | 6 | 11 | 23 | 47 | 106 | 235 | 551 |

A tree with no symmetry has $n$ distinct vertex orbits, so it contributes $n$ rooted trees, and if no tree had a symmetry then $t_n$ would equal $nf_n$. The table shows that it is less: at $n = 12$, $f_n/t_n$ is about $0.116$ while $1/n$ is about $0.083$, and the gap is the effect of symmetry. Listing the rooted trees with at most $11$ vertices as multisets of smaller ones, and the free trees with at most $14$ vertices by adding a leaf in every possible way, gives the counts of the table for these sizes.

### Exercises

Exercises 1, 2 and 6 run the recurrence and Otter's formula by hand, and Exercise 7 tests the link between labelled and unlabelled counts in Example P3.10.61. Exercises 3, 4, 5 and 9 change the rule for the children of a vertex and ask for the new functional equation, which is the real skill of the section; Exercise 4, where repetition is forbidden, needs sets in place of multisets. Exercise 8 compares rooted trees with ordered ones.

1. [10] Write the nine rooted trees with $5$ vertices in the bracket notation, and check with the recurrence that there are no others.
2. [M20] Compute $t_6$ and $t_7$ from the recurrence $n\,t_{n+1} = \sum_k s_kt_{n+1-k}$, and check $t_6$ against the product $z\prod (1 - z^m)^{-t_m}$.
3. [M25] Let $b_n$ be the number of rooted trees with $n$ vertices in which every vertex has at most two children. Show that $B(z) = z\bigl(1 + B(z) + \frac12(B(z)^2 + B(z^2))\bigr)$. Find $b_1, \ldots, b_7$, and list the $b_5 = 6$ trees.
4. [M28] Let $d_n$ be the number of rooted trees with $n$ vertices in which no vertex has two isomorphic subtrees. Show that $D(z) = z\exp\bigl(\sum_{k \ge 1}(-1)^{k-1}D(z^k)/k\bigr)$, and compute $d_1, \ldots, d_6$.
5. [M22] Show that the number of rooted trees with $n$ vertices in which every vertex is at distance at most $2$ from the root is $p(n-1)$, the number of partitions of $n - 1$.
6. [M22] Compute $f_8$ from the series $T$, using $t_1, \ldots, t_8 = 1, 1, 2, 4, 9, 20, 48, 115$.
7. [M22] Find $\sum_R 5!/|\operatorname{Aut}(R)|$ over the nine rooted trees of five vertices, and check it against $5^4$.
8. [M25] Show that $t_n \le \frac1n\binom{2n-2}{n-1}$ and find for which $n$ the two numbers are equal.
9. [M25] Show that the series of the rooted trees whose root has exactly three children is $\frac z6\bigl(T(z)^3 + 3T(z)T(z^2) + 2T(z^3)\bigr)$, and find the number of such trees with $7$ vertices.

### Lean

Mathlib has trees as graphs, `SimpleGraph.IsTree`, the isomorphisms of graphs, and the Catalan numbers, but no count of unlabelled trees, no multiset construction and no theorem of Otter. The project states none of the results of this section. The recursive description of a rooted tree as a multiset of rooted trees would be the natural definition for a formal statement, with the isomorphism of rooted trees defined by the same recursion, and the counts $t_n$ could then be checked for small $n$ by evaluation.

### Notes and history

TAOCP counts unlabelled trees in Section 2.3.4.4, with the same generating function $T(z) = z\exp(T(z) + T(z^2)/2 + \cdots)$, and free trees in Section 2.3.4.1. Cayley counted the rooted trees of small size in 1857 by a direct argument, and Pólya derived the functional equation as one of the applications of his theorem in 1937. Otter published the formula of the free trees, and the asymptotic form of the numbers $t_n$ and $f_n$, in 1948. Chapter 8 counts the trees whose children are ordered, and the comparison of the two counts is the comparison of orbits with objects. Chapter 9 counts labelled trees by Lagrange inversion (Theorem P3.9.30); Exercise 7 here and the example above connect it with the unlabelled count by the sizes of the automorphism groups.
