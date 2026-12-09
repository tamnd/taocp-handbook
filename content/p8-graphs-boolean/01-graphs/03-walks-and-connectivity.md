---
title: Walks, connectivity and bipartite graphs
follows: "2.3.4"
sources: [BoMu08, Knu97]
reads_with: [BoMu08:2, BoMu08:3]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Walks, connectivity and bipartite graphs

### Statement

Many questions on graphs ask whether one can get from one vertex to another along edges, how short the way can be, or how many ways there are. In a simple graph such a way, a walk, is a list of vertices, and this section follows what walks tell about a graph: they split it into components, force a connected graph on $n$ vertices to have at least $n - 1$ edges, decide when the vertices fall into two groups, and are counted by the powers of a matrix.

**Definition P8.1.52 (walk, trail, path, cycle).** A *walk* of length $k \ge 0$ from $u$ to $v$ in a simple graph is a list of vertices $v_0, v_1, \dots, v_k$ with $v_0 = u$, $v_k = v$, and $v_{i-1} v_i$ an edge for $1 \le i \le k$. A walk is *closed* when $u = v$. A *trail* is a walk in which no edge occurs twice. A *path* is a walk in which no vertex occurs twice. A *cycle* is a closed walk of length $k \ge 3$ in which the vertices $v_0, \dots, v_{k-1}$ are different. A cycle of odd length is *odd*.

Lean: Mathlib `SimpleGraph.Walk`, `SimpleGraph.Walk.IsTrail`, `SimpleGraph.Walk.IsPath` and `SimpleGraph.Walk.IsCycle` (defined in Mathlib; the Mathlib walk is a sequence of darts, so a vertex list is its image).

**Example P8.1.53.** In $H$ with the edges $12, 13, 23, 34, 45$ the list $1, 2, 3, 4, 5$ is a path of length $4$. The list $1, 2, 3, 1, 3, 4$ is a walk of length $5$ in which the edge $13$ occurs twice, so it is not a trail. The list $1, 2, 3, 1$ is a cycle of length $3$.

```
      1
     / \
    2---3---4---5
```

**Example P8.1.54.** In $C_5$ with the edges $12, 23, 34, 45, 15$ the list $1, 2, 3, 4, 5, 1$ is a cycle of length $5$, which is odd. The list $1, 2, 1$ is a closed walk of length $2$ and not a cycle.

Most arguments want a walk without detours, and the next lemma shows that cutting them out loses nothing.

**Lemma P8.1.55 (shortening).** If a graph has a walk from $u$ to $v$, it has a path from $u$ to $v$, and each shortest walk from $u$ to $v$ is a path.

Lean: `SimpleGraph.Walk.toPath` and `SimpleGraph.Walk.bypass` (proved in Mathlib).

*Proof.* If a walk repeats a vertex, the part between the two visits can be cut out, and the walk gets shorter; so a walk of least length cannot repeat. Let $W = v_0, \dots, v_k$ be a shortest walk from $u$ to $v$. Suppose $v_i = v_j$ with $i < j$. Then $v_0, \dots, v_i, v_{j+1}, \dots, v_k$ is a walk from $u$ to $v$ of length $k - (j - i) < k$: its one new step, from $v_i$ to $v_{j+1}$, is the edge $v_j v_{j+1}$, and when $j = k$ there is no new step and the walk $v_0, \dots, v_i$ ends at $v_i = v_k = v$. This contradicts the choice of $W$, so no vertex repeats. A walk exists, so a shortest one exists. $\square$

**Example P8.1.56.** In $H$ the walk $1, 2, 3, 1, 3, 4, 5$ of length $6$ has the repeated vertices $1$ and $3$. Cutting the loop $3, 1, 3$ gives $1, 2, 3, 4, 5$, a path of length $4$.

**Example P8.1.57.** In $K_4$ the walk $1, 2, 3, 4, 2, 3$ contains the repetition of $2$, and cutting gives $1, 2, 3$. The shortest walk from $1$ to $3$ has length $1$, the path $1, 3$.

Reachability is a relation between pairs of vertices, and it cuts a graph into pieces.

**Definition P8.1.58 (connected, component).** Two vertices $u$ and $v$ are *linked*, written $u \sim v$, when some walk goes from $u$ to $v$. A graph is *connected* when each two of its vertices are linked. The equivalence classes of $\sim$ are the vertex sets of the *components* of the graph. A component is the subgraph induced by a class.

Lean: `SimpleGraph.Reachable`, `SimpleGraph.Connected` and `SimpleGraph.ConnectedComponent` (defined in Mathlib).

That these are classes needs a proof.

**Theorem P8.1.59 (components).** The relation $\sim$ is an equivalence relation. Each edge has both ends in one class. So the number of components $c(G)$ is well defined, and the classes partition $V$.

Lean: `SimpleGraph.Reachable.refl`, `SimpleGraph.Reachable.symm` and `SimpleGraph.Reachable.trans` give the three laws, and `SimpleGraph.reachableSetoid` is the equivalence relation (proved in Mathlib).

*Proof.* The three laws come from three operations on walks. The one-vertex list $v$ is a walk of length $0$, so $v \sim v$. The reverse of a walk from $u$ to $v$ is a walk from $v$ to $u$. If $W$ goes from $u$ to $v$ and $W'$ goes from $v$ to $w$, then $W$ followed by $W'$, with the common vertex $v$ written once, goes from $u$ to $w$. So $\sim$ is reflexive, symmetric and transitive. If $uv$ is an edge, the list $u, v$ is a walk, so $u \sim v$. $\square$

**Example P8.1.60.** The graph $T$ of two disjoint triangles $\{1, 2, 3\}$ and $\{4, 5, 6\}$ has the two classes $\{1, 2, 3\}$ and $\{4, 5, 6\}$, so $c(T) = 2$. The graph $C_6$ has $c = 1$.

```
 T:   1                4
     / \              / \
    2---3            5---6
```

**Example P8.1.61.** The graph with $V = \{1, 2, 3, 4, 5, 6\}$ and $E = \{12, 23, 45\}$ has the classes $\{1, 2, 3\}$, $\{4, 5\}$ and $\{6\}$, so $c = 3$. The vertex $6$ is a component of its own.

Joining vertices into pieces costs edges, and the next theorem counts the cost.

**Theorem P8.1.62 (edges and components).** A simple graph with $n$ vertices, $m$ edges and $c$ components satisfies $m \ge n - c$. In particular a connected graph has at least $n - 1$ edges.

Lean: `SimpleGraph.Connected.card_vert_le_card_edgeSet_add_one` for the connected case (proved in Mathlib).

*Proof.* The idea is to build $G$ edge by edge, starting from the graph on $V$ with no edge, which has $c = n$, and to watch the number of components. Adding one edge $uv$ lowers it by at most $1$. If $u \sim v$ before, no walk is new: a walk in the new graph that uses $uv$ can use the old walk from $u$ to $v$ instead, so the classes stay the same. If $u \not\sim v$ before, the classes of $u$ and of $v$ merge into one class, since each vertex of one class is linked to $u$ and each of the other to $v$, and no other classes change. So $c$ drops by $1$. After $m$ edges, $c \ge n - m$. $\square$

**Example P8.1.63.** $H$ has $n = 5$, $m = 5$ and $c = 1$, and $5 \ge 5 - 1$. Here the bound is slack, but a path $P_5$ has $m = 4 = n - 1$ and meets it.

**Example P8.1.64.** Listing all graphs on $\{1, \dots, n\}$ and testing whether the vertex $1$ is linked to all the others gives the counts of connected graphs.

| $n$ | graphs | connected graphs |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 2 | 1 |
| 3 | 8 | 4 |
| 4 | 64 | 38 |
| 5 | 1024 | 728 |
| 6 | 32768 | 26704 |

For $n = 3$ the four connected graphs are the three labelled paths $P_3$ (the middle vertex may be $1$, $2$ or $3$) and the triangle. Each of them has at least $n - 1 = 2$ edges, as the theorem says.

A path has a leaf at each end, so a graph in which every vertex has two edges must contain a cycle. The next proposition bounds its length.

**Proposition P8.1.65 (a cycle from the minimum degree).** A simple graph with $\delta(G) \ge 2$ has a cycle of length at least $\delta(G) + 1$.

Lean: not yet stated in Mathlib in this form.

*Proof.* The idea is that a longest path has all neighbours of its end on the path, and the farthest of them closes a long cycle. Let $P = v_0, v_1, \dots, v_k$ be a path of the largest length in $G$. All neighbours of $v_0$ lie on $P$: a neighbour $w$ not on $P$ would give the longer path $w, v_0, \dots, v_k$. The vertex $v_0$ has at least $\delta$ neighbours among $v_1, \dots, v_k$. Let $v_i$ be the neighbour with the largest index $i$. Then $i \ge \delta$, since $v_0$ has $\delta$ different neighbours with indices in $\{1, \dots, i\}$. The list $v_0, v_1, \dots, v_i, v_0$ is a closed walk with the distinct vertices $v_0, \dots, v_i$ and length $i + 1 \ge \delta + 1 \ge 3$. So it is a cycle of length at least $\delta + 1$. $\square$

**Example P8.1.66.** In $K_4$ the minimum degree is $3$, and the proposition gives a cycle of length at least $4$: the cycle $1, 2, 3, 4, 1$.

**Example P8.1.67.** In $C_7$ the minimum degree is $2$, and the only cycle has length $7 \ge 3$. In $K_{3,3}$ the minimum degree is $3$ and the longest cycle has length $6 \ge 4$.

Even cycles split into two groups of vertices so that every edge joins the groups, and odd cycles do not. The definition isolates the graphs that split.

**Definition P8.1.68 (bipartite graph).** A simple graph is *bipartite* when its vertex set splits into two sets $A$ and $B$, with $A \cap B = \emptyset$, such that each edge has one end in $A$ and one end in $B$. The pair $(A, B)$ is a *bipartition*.

Lean: `SimpleGraph.IsBipartite` and `SimpleGraph.IsBipartiteWith` (defined in Mathlib).

**Example P8.1.69.** $K_{m,n}$ is bipartite with the parts of its definition. $C_6$ is bipartite with $A = \{1, 3, 5\}$ and $B = \{2, 4, 6\}$. Each path $P_n$ is bipartite, with the odd and the even vertices as parts.

**Example P8.1.70.** $C_5$ is not bipartite. If $1 \in A$, then $2 \in B$, $3 \in A$, $4 \in B$, $5 \in A$, and the edge $15$ joins two vertices of $A$. The triangle is not bipartite either.

```
 C6, bipartite:  1(A) 2(B) 3(A) 4(B) 5(A) 6(B), edges 12 23 34 45 56 61
 C5, not:        1(A) 2(B) 3(A) 4(B) 5(A), and the edge 51 joins A to A
```

The test for bipartite graphs needs one step from closed walks to cycles.

**Lemma P8.1.71 (odd closed walk).** If a simple graph has a closed walk of odd length, it has an odd cycle.

Lean: not yet stated in Mathlib in this form; `SimpleGraph.isBipartite_iff_forall_walk_even_length` below contains it.

*Proof.* A closed walk of least odd length cannot repeat a vertex, since a repetition splits it into two shorter closed walks, one of them odd. Take a closed walk $W = v_0, v_1, \dots, v_k = v_0$ of the least odd length $k$. The length $k$ is at least $3$, since a closed walk of length $1$ would need the loop $v_0 v_0$. Suppose $v_i = v_j$ for some $0 \le i < j \le k - 1$. The walk splits into the two closed walks $v_i, \dots, v_j$ of length $j - i$ and $v_0, \dots, v_i, v_{j+1}, \dots, v_k$ of length $k - (j - i)$. Their lengths add to $k$, which is odd, so one is odd. Both are shorter than $k$, because $0 < j - i < k$. This contradicts the choice of $k$. So $v_0, \dots, v_{k-1}$ are different, and $W$ is an odd cycle. $\square$

**Theorem P8.1.72 (bipartite graphs).** A simple graph is bipartite if and only if it has no odd cycle.

Lean: `SimpleGraph.isBipartite_iff_forall_walk_even_length`, for the form with closed walks (proved in Mathlib; the older name `two_colorable_iff_forall_loop_even` is deprecated there).

*Proof.* Parity does the work both ways: each step of a walk changes the part, and conversely the parity of the distance from a root defines the parts. For the first direction, let $(A, B)$ be a bipartition and let $v_0, \dots, v_k = v_0$ be a closed walk. Each step changes the part, so $v_i$ is in the same part as $v_0$ exactly when $i$ is even. Since $v_k = v_0$ the number $k$ is even. So no closed walk of odd length exists, and no odd cycle.

For the converse, let $G$ have no odd cycle. By the lemma it has no closed walk of odd length. In each component choose a vertex $r$, and put a vertex $v$ of the component in $A$ if the shortest walk from $r$ to $v$ has even length and in $B$ if it has odd length. Let $uv$ be an edge, with $u, v$ in the same component of $r$. Let $P$ and $Q$ be shortest walks from $r$ to $u$ and from $r$ to $v$. The closed walk $P$, $uv$, reverse of $Q$ has length $|P| + 1 + |Q|$. This length is even, so $|P|$ and $|Q|$ have different parities, and $u$ and $v$ lie in different parts. Each edge has its ends in one component, so $(A, B)$ is a bipartition. $\square$

**Example P8.1.73.** The graph $C_6$ is bipartite, and the shortest walks from $r = 1$ have the lengths $0, 1, 2, 3, 2, 1$ to $1, 2, 3, 4, 5, 6$. The even vertices $1, 3, 5$ form $A$ and the others $B$, as in the picture.

**Example P8.1.74.** The graph $H$ has the triangle $1, 2, 3$, an odd cycle, so it is not bipartite. Delete the edge $23$ and the graph $H - 23$ with the edges $12, 13, 34, 45$ is the path $2, 1, 3, 4, 5$ and is bipartite, with $A = \{2, 3, 5\}$ and $B = \{1, 4\}$.

The shortest walks used in the proof deserve a name.

**Definition P8.1.75 (distance).** For vertices $u$ and $v$ of a graph, the *distance* $\operatorname{dist}(u, v)$ is the length of a shortest walk from $u$ to $v$, and $\infty$ when no walk exists. The *diameter* is the largest distance between two vertices of a connected graph.

Lean: `SimpleGraph.dist` and `SimpleGraph.diam` (defined in Mathlib).

**Example P8.1.76.** In $H$, $\operatorname{dist}(1, 5) = 3$ by the path $1, 3, 4, 5$, and the diameter of $H$ is $3$. In $K_n$ all distances are $1$.

**Example P8.1.77.** In $C_6$, $\operatorname{dist}(1, 4) = 3$ and the diameter is $3$. In $T$, $\operatorname{dist}(1, 4) = \infty$.

### Proof

The last tool of the section is algebraic: the adjacency matrix counts walks. For a simple graph on $\{1, \dots, n\}$ the *adjacency matrix* $A$ has the entry $A_{uv} = 1$ if $uv$ is an edge and $0$ otherwise.

**Theorem P8.1.78 (counting walks).** For $k \ge 0$ the entry $(A^k)_{uv}$ of the $k$-th power of $A$ is the number of walks of length $k$ from $u$ to $v$.

Lean: `SimpleGraph.adjMatrix_pow_apply_eq_card_walk` (proved in Mathlib).

*Proof.* Induction on $k$ works because a walk of length $k$ is a walk of length $k - 1$ followed by an edge. For $k = 0$ the power $A^0$ is the identity matrix, and there is exactly one walk of length $0$ from $u$ to $u$ and none from $u$ to another vertex. For $k \ge 1$ the matrix product gives $(A^k)_{uv} = \sum_w (A^{k-1})_{uw} A_{wv}$. A walk of length $k$ from $u$ to $v$ is a walk of length $k - 1$ from $u$ to some vertex $w$, followed by the edge $wv$. The term $(A^{k-1})_{uw} A_{wv}$ counts the walks of length $k - 1$ from $u$ to $w$ when $wv$ is an edge and $0$ otherwise. Summing over $w$ counts each walk of length $k$ once, by its last but one vertex. $\square$

Closed walks of length $3$ are the shortest closed walks of a simple graph, so the matrix also counts triangles.

**Corollary P8.1.79 (triangles).** The number of triangles, that is of subgraphs isomorphic to $K_3$, of a simple graph is $\operatorname{tr}(A^3) / 6$.

Lean: not yet stated; the count of walks is `SimpleGraph.adjMatrix_pow_apply_eq_card_walk`.

*Proof.* The trace $\operatorname{tr}(A^3) = \sum_u (A^3)_{uu}$ counts the closed walks of length $3$. In a simple graph such a walk $u, v, w, u$ has $u, v, w$ different, since $uv$, $vw$ and $wu$ are edges and no edge is a loop. So the three vertices form a triangle. A triangle gives $6$ closed walks of length $3$: three choices of the start and two of the direction. Different triangles give different walks. $\square$

**Example P8.1.80.** Here are the adjacency matrix of $H$, with the rows and columns $1, \dots, 5$, and its square and cube.

```
      A                 A^2                A^3
0 1 1 0 0          2 1 1 1 0          2 3 4 1 1
1 0 1 0 0          1 2 1 1 0          3 2 4 1 1
1 1 0 1 0          1 1 3 0 1          4 4 2 4 0
0 0 1 0 1          1 1 0 2 0          1 1 4 0 2
0 0 0 1 0          0 0 1 0 1          1 1 0 2 0
```

The entry $(A^3)_{13} = 4$ counts the walks $1, 2, 1, 3$ and $1, 3, 1, 3$ and $1, 3, 2, 3$ and $1, 3, 4, 3$. The entry $(A^3)_{15} = 1$ counts the walk $1, 3, 4, 5$. The trace of $A^3$ is $2 + 2 + 2 + 0 + 0 = 6$, so $H$ has one triangle.

**Example P8.1.81.** For $K_4$ the matrix $A$ is $J - I$ with $J$ the matrix of ones. A computation gives $\operatorname{tr}(A^3) = 24$, so $K_4$ has $24 / 6 = 4$ triangles, as $\binom{4}{3} = 4$.

### Examples

**Example P8.1.82.** The graph with the edges $12, 23, 34, 45, 56, 25$ has the walk $1, 2, 3, 4, 5, 2, 5, 6$ of length $7$. The vertex $2$ occurs at the positions $1$ and $5$, so the cut of the shortening lemma removes the part $2, 3, 4, 5, 2$ and leaves the walk $1, 2, 5, 6$. No vertex repeats in it, so it is a path, of length $3$.

**Example P8.1.83.** A graph on $6$ vertices with $c = 2$ components has at least $4$ edges. The graph with the two components $P_3$ and $P_3$ has exactly $4$.

**Example P8.1.84.** Take the graph with the edges $12, 23, 34, 14, 45, 25$ and the root $r = 1$.

```
 vertex    1  2  3  4  5
 dist      0  1  2  1  2
 part      A  B  A  B  A
```

The edges $12, 14$ join $A$ to $B$, the edges $23, 25, 34, 45$ join $B$ to $A$. So the graph is bipartite, and it is $K_{2,3}$ with the parts $\{2, 4\}$ and $\{1, 3, 5\}$.

### Exercises

Start with Exercises 1 and 2, on the definitions. Exercises 3, 4 and 8 practise arguments about connectedness, 5 and 7 about bipartite and 2-regular graphs, and Exercise 6 counts closed walks with the matrix.

1. [10] In $H$, find a trail that is not a path and a closed trail that is not a cycle.
2. [M15] Prove the triangle inequality $\operatorname{dist}(u, w) \le \operatorname{dist}(u, v) + \operatorname{dist}(v, w)$.
3. [M20] Prove that a graph in which exactly two vertices $u$ and $v$ have odd degree has a path from $u$ to $v$.
4. [M22] Prove that for each simple graph $G$ at least one of $G$ and $\overline{G}$ is connected.
5. [M20] Prove that a simple bipartite graph with $n$ vertices has at most $\lfloor n^2 / 4 \rfloor$ edges.
6. [M22] Prove that $K_n$ has $n(n-1)(n-2)$ closed walks of length $3$, and compute the number of closed walks of length $4$ from the matrix $A = J - I$.
7. [M25] Prove that a $2$-regular simple graph is a disjoint union of cycles.
8. [M25] Prove that each connected graph with $n \ge 2$ vertices has a vertex $v$ such that $G - v$ is connected.

### Lean

Mathlib defines walks, trails, paths, cycles and components, and proves the shortening lemma, the equivalence relation, the count of walks by powers of the adjacency matrix, the edge bound for connected graphs, and the bipartite characterisation by closed walks of even length. The cycle from the minimum degree, the lemma on odd closed walks and the triangle count are not stated in Lean.

### Notes and history

The words walk, trail, path and cycle are not the same in every book. TAOCP Section 2.3.4.1 calls a walk of this section a path and a path a simple path, while its cycles and its connected graphs are those of this section; in the tradition of Berge a walk is a chain, a trail a simple chain and a path an elementary chain. The characterisation of bipartite graphs is due to König (1936). `BoMu08` treats walks and connection in Section 3.1.
