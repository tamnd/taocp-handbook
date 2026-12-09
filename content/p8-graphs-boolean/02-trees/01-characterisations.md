---
title: Characterisations of trees
follows: "2.3.4.1"
sources: [BoMu08, Knu97]
reads_with: [BoMu08:4]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Characterisations of trees

### Statement

A tree is a connected graph without a cycle, and checking both conditions on a large graph is tedious. A count of edges can replace either one: a graph with $n$ vertices is a tree exactly when it is connected and has $n - 1$ edges, and also exactly when it has no cycle and has $n - 1$ edges. The section proves this, then shows that a tree has two leaves, that two vertices are joined by a unique path, and that every tree has a centre of one or two vertices. In this chapter all graphs are simple, except in Sections 2.2 and 2.4, and $n$ is the number of vertices.

**Definition P8.2.1 (tree and forest).** A *forest* is a graph without a cycle. A *tree* is a connected forest. A *leaf* of a tree is a vertex of degree $1$. A *bridge* of a graph is an edge whose removal increases the number of components.

Lean: Mathlib `SimpleGraph.IsAcyclic` and `SimpleGraph.IsTree` (defined in Mathlib).

**Example P8.2.2.** The path $P_5$ with the edges $12, 23, 34, 45$ is a tree. Its leaves are $1$ and $5$. The star $K_{1,4}$ with centre $0$ and the edges $01, 02, 03, 04$ is a tree with four leaves.

**Example P8.2.3.** The cycle $C_4$ is connected but has a cycle, so it is not a tree. The graph on $\{1, \dots, 5\}$ with the edges $12, 23, 45$ has no cycle, so it is a forest, but $\{1, 2, 3\}$ and $\{4, 5\}$ are its two components, so it is not a tree.

The tree $T$ below on eight vertices returns in every section of this chapter.

```
    1   2   3
     \  |  /
       4
       |
       5
       |
       6
      / \
     7   8
```

| vertex | neighbours | degree |
|---|---|---|
| 1 | 4 | 1 |
| 2 | 4 | 1 |
| 3 | 4 | 1 |
| 4 | 1, 2, 3, 5 | 4 |
| 5 | 4, 6 | 2 |
| 6 | 5, 7, 8 | 3 |
| 7 | 6 | 1 |
| 8 | 6 | 1 |

Most proofs about trees are inductions that remove a leaf. That needs two facts: a leaf exists, and what is left is still a tree.

**Lemma P8.2.4 (two leaves).** A tree with $n \ge 2$ vertices has at least two leaves. A tree with a deleted leaf is a tree.

Lean: not yet stated in this form. The nearest result in Mathlib is `SimpleGraph.IsTree.card_edgeFinset`.

*Proof.* The ends of a longest path are leaves, since otherwise the path could grow or a cycle would close. With $n \ge 2$ vertices the tree has an edge, so paths exist. Take a path $v_0, v_1, \dots, v_k$ with the largest number of edges, $k \ge 1$. A neighbour of $v_0$ outside the path would extend the path, and a neighbour $v_i$ with $i \ge 2$ would close the cycle $v_0, v_1, \dots, v_i, v_0$. So $v_0$ has the only neighbour $v_1$, and it is a leaf. The same holds for $v_k$, and $v_0 \ne v_k$.

For the second claim, let $\ell$ be a leaf and $T' = T - \ell$. The graph $T'$ has no cycle, since such a cycle would lie in $T$. A path in $T$ between two vertices of $T'$ does not pass through $\ell$, since an inner vertex of a path has two neighbours on the path. So the path lies in $T'$ and $T'$ is connected. $\square$

**Example P8.2.5.** The tree $T$ has the five leaves $1, 2, 3, 7, 8$. Delete $1$: the rest is a tree on seven vertices, with the leaves $2, 3, 7, 8$.

**Example P8.2.6.** The bound of two in the lemma is sharp. A path has exactly two leaves, its ends, while a star $K_{1,r}$ has $r$ leaves, so for $n \ge 3$ the number of leaves ranges from $2$ to $n - 1$. Exercise 2.1-4 shows that a tree with exactly two leaves is a path.

The lemma gives the edge count, and the edge count in turn ties the definition to four other descriptions.

**Theorem P8.2.7 (the forms of a tree).** Let $G$ be a graph with $n \ge 1$ vertices. The following statements are equivalent.

(a) $G$ is a tree.

(b) $G$ is connected and has $n - 1$ edges.

(c) $G$ has no cycle and has $n - 1$ edges.

(d) For each two vertices $u, v$ there is exactly one path from $u$ to $v$.

(e) $G$ is connected and each edge is a bridge.

Lean: `SimpleGraph.isTree_iff_connected_and_card`, `SimpleGraph.isTree_iff_existsUnique_path`, `SimpleGraph.IsTree.card_edgeFinset`, `SimpleGraph.isAcyclic_iff_forall_adj_isBridge` and `SimpleGraph.isTree_iff_isAcyclic_and_ncard_edgeSet_add_one_eq_card` (proved in Mathlib).

*Proof.* Each form is compared with (a), and the edge count, which comes from removing a leaf, does most of the work.

(a) implies (b): induction on $n$. For $n = 1$ the tree has no edge. For $n \ge 2$ delete a leaf, which exists by the lemma. The result is a tree on $n - 1$ vertices with $n - 2$ edges by induction, so $G$ has $n - 1$ edges.

(b) implies (a): suppose $G$ is connected with $n - 1$ edges and has a cycle. Delete one edge of a cycle. The graph stays connected, because a walk that used the edge can go around the rest of the cycle. Repeat while a cycle remains. The process stops with a connected graph without a cycle, a tree, which has fewer than $n - 1$ edges. This contradicts (a) implies (b). So $G$ has no cycle.

(a) implies (c): by (b). (c) implies (a): let $G$ have no cycle and $c$ components. Each component is connected and has no cycle, so it is a tree, and by (b) it has one edge less than it has vertices. Summing over the components, the number of edges is $n - c$. Since it is $n - 1$, $c = 1$.

(a) implies (d): a path exists since $G$ is connected. Let $P$ and $Q$ be two different paths from $u$ to $v$. Follow both from $u$ up to the first vertex $x$ after which they differ. Follow $P$ onward until the first vertex $y$ that lies again on $Q$ after $x$. The part of $P$ from $x$ to $y$, and the part of $Q$ from $y$ back to $x$, form a cycle. This is impossible.

(d) implies (a): $G$ is connected. If $G$ had a cycle, two adjacent vertices $u, v$ on it would be joined by the path $u, v$ and by the path that goes around the rest of the cycle, two paths.

(a) implies (e): let $uv$ be an edge. If $G - uv$ still had a path $P$ from $u$ to $v$, then $P$ with the edge $uv$ would be a cycle. So $G - uv$ is disconnected and $uv$ is a bridge.

(e) implies (a): if $G$ had a cycle, an edge of the cycle would not be a bridge, since the rest of the cycle connects its ends. $\square$

Applied component by component, the edge count also covers forests.

**Corollary P8.2.8 (forests).** A forest with $n$ vertices and $c$ components has $n - c$ edges. In a tree the degrees sum to $2n - 2$.

Lean: `SimpleGraph.IsAcyclic.ncard_edgeSet_add_card_connectedComponent` (proved in Mathlib).

*Proof.* Each component is a tree, so the number of edges is the sum of $n_i - 1$ over the components, which is $n - c$. For a tree the handshake lemma gives $2(n - 1)$. $\square$

**Example P8.2.9.** A forest with $20$ vertices and $14$ edges has $20 - 14 = 6$ components. A tree with $8$ vertices has $7$ edges: in $T$ the degrees $1, 1, 1, 4, 2, 3, 1, 1$ sum to $14$.

Both halves of statements (b) and (c) are needed, as the next example shows.

**Example P8.2.10.** Take $5$ vertices and the $4$ edges $12, 23, 31, 45$. The graph has $n - 1$ edges and is not a tree: it is not connected, and it has a cycle. So (b) cannot drop "connected", and (c) cannot drop "no cycle".

### Proof

Peeling off all leaves at once shrinks a tree toward its middle, and Theorem P8.2.14 shows that this middle is the centre defined next.

**Definition P8.2.11 (eccentricity and centre).** In a connected graph $G$ the *distance* $d(u, v)$ is the number of edges of a shortest path from $u$ to $v$. The *eccentricity* $e(v)$ is the largest distance from $v$ to a vertex. The *centre* is the set of vertices with the smallest eccentricity, and this smallest value is the *radius*.

Lean: Mathlib `SimpleGraph.dist` and `SimpleGraph.diam`; the eccentricity and the centre are not defined in Mathlib in this form.

**Example P8.2.12.** In the path $P_5$ the eccentricities of $1, \dots, 5$ are $4, 3, 2, 3, 4$. The centre is $\{3\}$ and the radius is $2$.

**Example P8.2.13.** In $P_6$ with the vertices $1, \dots, 6$ the eccentricities are $5, 4, 3, 3, 4, 5$. The centre is $\{3, 4\}$, two adjacent vertices.

**Theorem P8.2.14 (Jordan).** The centre of a tree is a single vertex or two adjacent vertices.

Lean: not yet stated in Mathlib.

*Proof.* Deleting all leaves lowers each remaining eccentricity by exactly $1$ and removes no vertex of the centre, so the centre survives and induction on $n$ applies. For $n = 1$ the centre is the vertex, and for $n = 2$ it is both vertices, which are adjacent. Let $n \ge 3$ and let $T'$ be the tree that is left when all leaves of $T$ are deleted. It is a tree: it is acyclic, and it is connected since a path between two vertices of $T'$ has only inner vertices of degree at least $2$. It is not empty, since $n \ge 3$ gives a vertex that is not a leaf. The claim is that $e_T(v) = e_{T'}(v) + 1$ for each vertex $v$ of $T'$, and it falls into two inequalities.

First, $e_T(v) \le e_{T'}(v) + 1$. A vertex $w$ farthest from $v$ in $T$ is a leaf: otherwise $w$ has a neighbour off the shortest path to $v$, and that neighbour is farther. Its only neighbour $p$ is not a leaf, since $T$ is not a single edge, so $p$ lies in $T'$, and $d(v, w) = d(v, p) + 1 \le e_{T'}(v) + 1$.

Second, $e_T(v) \ge e_{T'}(v) + 1$. Let $q$ be a vertex of $T'$ with $d(v, q) = e_{T'}(v)$. If $T'$ has one vertex, then $q = v$ and $T$ is a star, so $v$ has a leaf neighbour. If $T'$ has at least two vertices, the argument of the first step inside $T'$ lets $q$ be a leaf of $T'$. Then $q$ has degree at least $2$ in $T$ and degree $1$ in $T'$, so $q$ has a neighbour that was deleted, a leaf $\ell$ of $T$. The path from $v$ to $q$ and the edge $q\ell$ give $d(v, \ell) = e_{T'}(v) + 1$.

Finally, no leaf is in the centre. A leaf $\ell$ of $T$ with neighbour $p$ has $e_T(\ell) = e_T(p) + 1$, since each path from $\ell$ goes through $p$, and $p$ has another neighbour, so $\ell$ is not in the centre. So the centre of $T$ is the centre of $T'$, and induction gives the claim. $\square$

**Example P8.2.15.** For the tree $T$ the leaves $1, 2, 3, 7, 8$ go first and leave the path $4, 5, 6$. Then $4$ and $6$ go and leave $5$. The centre of $T$ is $\{5\}$ and the radius is $2$. The longest path in $T$ is $1, 4, 5, 6, 7$ with $4$ edges, twice the radius.

**Example P8.2.16.** For $P_6$ the peeling gives $\{1, 6\}$ first, then $\{2, 5\}$, and leaves $\{3, 4\}$, the centre found above.

### Examples

**Example P8.2.17.** Listing all trees on $n$ labelled vertices and sorting them into isomorphism classes gives $1, 1, 1, 2, 3, 6, 11$ classes for $n = 1, \dots, 7$. For $n = 5$ the three classes are the path, the star and the tree with the degrees $(3, 2, 1, 1, 1)$. For $n = 6$ the six classes have the degree sequences $(2,2,2,2,1,1)$, $(3,2,2,1,1,1)$ twice, $(3,3,1,1,1,1)$, $(4,2,1,1,1,1)$ and $(5,1,1,1,1,1)$.

**Example P8.2.18.** A connected graph with $n$ vertices and $n$ edges has exactly one cycle; Exercise 2.1-8 asks for a proof. The triangle with a pendant edge, which has $4$ vertices and $4$ edges, is an example.

### Exercises

Exercises 1 to 3 apply the theorem and its corollary to small cases. Exercises 4 and 5 use the longest-path argument of the lemma, Exercise 6 is a finite classification, and Exercises 7 and 8 reach trees with prescribed degrees and the claim of Example P8.2.18.

1. [10] Which of these graphs on $\{1, \dots, 5\}$ are trees: (a) the edges $12, 23, 34, 45$; (b) the edges $12, 23, 31, 45$; (c) the edges $15, 25, 35, 45$; (d) the edges $12, 23, 34, 45, 51$?
2. [M15] Let $F$ be a forest with $20$ vertices and $14$ edges. How many components does it have? Show that a forest with $n$ vertices and $c$ components has $n - c$ edges.
3. [M20] A tree has four vertices of degree $3$, two vertices of degree $2$, and all other vertices have degree $1$. How many vertices does it have? Draw such a tree.
4. [M20] Show that a tree with exactly two leaves is a path.
5. [M22] Show that two longest paths of a tree have a common vertex.
6. [M20] Make a list of the six trees on six vertices up to isomorphism, with the degree sequence of each, and show that the list is complete.
7. [M25] Let $d_1, \dots, d_n$ with $n \ge 2$ be positive integers with sum $2n - 2$. Show that there is a tree on $n$ vertices whose vertices have these degrees.
8. [M20] Let $G$ be a connected graph with $n$ vertices and $n$ edges. Show that $G$ has exactly one cycle.

### Lean

Mathlib proves the equivalent forms of Theorem P8.2.7 for simple graphs, including the edge count $n - 1$ of a tree, so the heart of this section is available to a formal proof. Three results are missing in this form: the existence of two leaves, Jordan's theorem on the centre and the count of trees up to isomorphism.

### Notes and history

The equivalence of the forms of a tree is classical. The centre of a tree was found by Jordan in 1869, in a paper that also gives the peeling argument. The count of trees up to isomorphism, $1, 1, 1, 2, 3, 6, 11, 23, 47$ for $n = 1, \dots, 9$, has a generating function in TAOCP Section 2.3.4.4. TAOCP Section 2.3.4.1 introduces free trees, and `BoMu08` Chapter 4 proves the forms of a tree.
