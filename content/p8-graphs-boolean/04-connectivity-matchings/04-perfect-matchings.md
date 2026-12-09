---
title: Perfect matchings and factors
follows: "2.3.4.2"
sources: [BoMu08, Knu97]
reads_with: [BoMu08:16]
requires: [P1, P8.1, P8.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Perfect matchings and factors

### Statement

Hall's condition decides whether the vertices of one side of a bipartite graph can all be matched. For a graph in general there is no sides, and the question is whether all vertices can be paired off at once. A small graph often settles the answer: the star with three leaves has no perfect matching, because two of the three leaves need the one centre. Tutte's theorem says that this obstruction, a set of vertices whose removal leaves too many pieces of odd size, is the only one. Applied to regular graphs, it and Hall's theorem show that the regular graphs break up into simpler regular parts, called factors.

**Definition P8.4.72 (odd component, Tutte violator).** A component of a graph is *odd* when it has an odd number of vertices. Write $o(G)$ for the number of odd components of $G$. A set $S$ of vertices of a graph $G$ is a *Tutte violator* when $o(G - S) > |S|$.

Lean: `SimpleGraph.IsTutteViolator` (defined in Mathlib; it has the form $|S| < $ the number of odd components of $G - S$).

**Example P8.4.73.** In the star $K_{1,3}$ with the centre $c$ and the leaves $1, 2, 3$ the set $S = \{c\}$ is a Tutte violator: $G - S$ has the $3$ components $\{1\}, \{2\}, \{3\}$, all odd, and $3 > 1$. The empty set is not a violator, since $K_{1,3}$ is connected with $4$ vertices, an even number.

**Example P8.4.74.** The path $1, 2, 3, 4$ has no Tutte violator. For $S = \emptyset$ there is one component with $4$ vertices, so $o = 0$. For $S = \{2\}$ the components are $\{1\}$ and $\{3, 4\}$, so $o = 1 \le 1$. For $S = \{1, 4\}$ the component is $\{2, 3\}$, so $o = 0$. The other sets are checked in the same way, and the path has the perfect matching $\{12, 34\}$.

A violator rules out a perfect matching at once. Each odd component of $G - S$ has a vertex that a perfect matching must pair with a vertex of $S$, and the vertices of $S$ can serve at most $|S|$ components. The theorem says that nothing else can go wrong.

**Theorem P8.4.75 (Tutte).** A graph has a perfect matching if and only if it has no Tutte violator, that is, if and only if $o(G - S) \le |S|$ for each set $S$ of vertices.

Node: none · Lean: `SimpleGraph.tutte`, from Mathlib

**Example P8.4.76.** The graph $H$ has the vertex $0$, and for each of three gadgets the five vertices $p_i, u_i, w_i, x_i, y_i$, with $i = 1, 2, 3$. The edges are $0p_i$, $p_iu_i$, $p_iw_i$, $u_ix_i$, $u_iy_i$, $w_ix_i$, $w_iy_i$ and $x_iy_i$ for each $i$. Each of the $16$ vertices has degree $3$. The three edges $0p_i$ are bridges. Removing $S = \{0\}$ leaves the three gadgets as components, each with $5$ vertices, so $o(H - S) = 3 > 1$. So $H$ has no perfect matching, although it is cubic. This was checked by listing all perfect matchings: there are none.

**Example P8.4.77.** The Petersen graph has $10$ vertices, is $3$-regular and has no bridge. It has $6$ perfect matchings, and by the theorem it has no Tutte violator.

### Proof

The easy half has been explained above and it is the first step of the proof. For the converse the proof takes a graph without a perfect matching that satisfies the condition, adds as many edges as possible without creating a perfect matching, and shows that the result is impossible. The argument is due to Lovász.

*Proof.* Let $G$ have a perfect matching $M$ and let $S \subseteq V$. Each odd component $C$ of $G - S$ has a vertex that is not matched inside $C$, since $|C|$ is odd, so its edge of $M$ goes to a vertex of $S$. Different odd components use different vertices of $S$, since each vertex of $S$ has only one edge of $M$. So $o(G - S) \le |S|$.

Now let $G$ satisfy $o(G - S) \le |S|$ for each $S$. Taking $S = \emptyset$ gives $o(G) = 0$, so each component has an even number of vertices and $|V|$ is even. Suppose that $G$ has no perfect matching. Add edges to $G$ one at a time as long as the graph has no perfect matching. This stops with a graph $G^*$ on the same vertex set that has no perfect matching, and such that $G^* + e$ has a perfect matching for each pair $e$ of vertices that is not an edge of $G^*$. The graph $G^*$ also satisfies $o(G^* - S) \le |S|$ for each $S$. Indeed, adding an edge to a graph does not increase the number of odd components: if the edge joins two vertices of one component, the components stay the same, and if it joins two components, the new component has the size of the sum, so two odd components give an even one and an odd and an even component give an odd one, while two even components give an even one. So the condition is kept.

Let $U$ be the set of vertices of $G^*$ that are adjacent to all other vertices.

*Claim: each component of $G^* - U$ is a complete graph.* Suppose that a component $C$ is not complete. Take two vertices of $C$ that are not adjacent, and a shortest path between them. Its first three vertices $a, b, c$ satisfy $ab, bc \in E(G^*)$ and $ac \notin E(G^*)$. The vertex $b$ is not in $U$, so it has a non-neighbour $d \ne b$. Then $d \ne a, c$, since $b$ is adjacent to $a$ and $c$. By the choice of $G^*$ the graph $G^* + ac$ has a perfect matching $M_1$ and $G^* + bd$ has a perfect matching $M_2$. Then $ac \in M_1$ since otherwise $M_1$ is a perfect matching of $G^*$, and in the same way $bd \in M_2$. The edge $ac$ is in neither $G^*$ nor $\{bd\}$, so $ac \notin M_2$, and the edge $bd$ is not in $M_1$ in the same way. Each vertex has one edge in $M_1$ and one in $M_2$, so in the symmetric difference $M_1 \triangle M_2$ each vertex has degree $0$ or $2$, and its components are cycles whose edges alternate between $M_1$ and $M_2$, each of even length. The edges $ac$ and $bd$ lie in cycles of this difference.

Case 1: $ac$ and $bd$ lie on different cycles. Let $C$ be the cycle with $bd$. Take the edges of $M_1$ on $C$ and the edges of $M_2$ off $C$. They form a perfect matching, because on $C$ the edges of $M_1$ cover the vertices of $C$ and off $C$ the matchings $M_1$ and $M_2$ cover the same vertices. It does not contain $bd$, since $bd \in M_2$ and $bd \notin M_1$. It does not contain $ac$, since $ac \in M_1$ lies on a cycle other than $C$ and $ac \notin M_2$. So it is a perfect matching of $G^*$, which does not exist.

Case 2: $ac$ and $bd$ lie on the same cycle. Write this cycle as $p_0 = b, p_1 = d, p_2, \dots, p_{m-1}$, with $m$ even, and $e_j$ for the edge $p_{j-1}p_j$ where $p_m = p_0$. The edge $e_1 = bd$ is in $M_2$, so the edges $e_j$ with $j$ odd are in $M_2$ and those with $j$ even are in $M_1$. The edge $ac$ is one of the $e_j$. Since $d \notin \{a, c\}$, the first of $a, c$ that occurs in the list $p_1, p_2, \dots$ is a vertex $p_k$ with $k \ge 2$, followed by the other one as $p_{k+1}$ with $ac = e_{k+1}$. The edge $ac$ is in $M_1$, so $k + 1$ is even and $k$ is odd, so $k \ge 3$. Also $p_{k+1} \ne p_0$, so $k + 1 \le m - 1$, and as $k + 1$ is even and $m - 1$ is odd, $k + 2 \le m - 1$. The vertex $v = p_k$ is $a$ or $c$, so $vb$ is an edge of $G^*$. Let $M$ be the set that consists of

- the edge $vb$,
- the edges $e_2, e_4, \dots, e_{k-1}$, which are in $M_1$,
- the edges $e_{k+2}, e_{k+4}, \dots, e_{m-1}$, which are in $M_2$,
- the edges of $M_2$ that are not on the cycle.

The edge $e_{2i}$ joins $p_{2i-1}$ and $p_{2i}$, so the second group covers $p_1, \dots, p_{k-1}$ exactly once. The third group joins $p_{k+1}$ with $p_{k+2}$, then $p_{k+3}$ with $p_{k+4}$, and so on to $p_{m-2}$ with $p_{m-1}$, so it covers $p_{k+1}, \dots, p_{m-1}$ exactly once. The edge $vb$ covers $p_k$ and $p_0$. The last group covers the vertices off the cycle. So $M$ is a perfect matching. It does not contain $ac = e_{k+1}$ or $bd = e_1$, and its other edges are edges of $M_1$ or $M_2$ different from $ac$ and $bd$, so they are edges of $G^*$, and $vb$ is an edge of $G^*$. So $G^*$ has a perfect matching, which it does not.

Both cases are impossible, so the claim holds.

Now take the claim and the condition for $S = U$: $o(G^* - U) \le |U|$. Build a perfect matching of $G^*$. Each even component of $G^* - U$ is complete with an even number of vertices, so it has a perfect matching. Each odd component is complete, and the number of odd components is at most $|U|$, so choose for each odd component a different vertex of $U$ and a vertex of the component, and match them, which is possible since the vertices of $U$ are adjacent to all. The rest of the component has an even number of vertices, and it has a perfect matching since it is complete. The remaining vertices of $U$ number $|U| - o(G^* - U)$. The total number $|V| = |U| + \sum |C|$ is even, and it has the parity of $|U| + o(G^* - U)$, so $|U| - o(G^* - U)$ is even. These vertices are adjacent to each other, so they can be paired off. So $G^*$ has a perfect matching, and this contradicts the choice of $G^*$. So $G$ has a perfect matching. $\square$

**Example P8.4.78.** For $K_{1,3}$ Tutte's condition fails for $S = \{c\}$, and the graph has no perfect matching. For $K_4$ no set $S$ is a violator, and $K_4$ has $3$ perfect matchings. The theorem was tested on all labelled graphs with $1$ to $6$ vertices, $33867$ in number, and on the $1252$ graphs with $1$ to $7$ vertices listed up to isomorphism, of which $108$ have a perfect matching: a graph has one exactly when it has no Tutte violator.

**Example P8.4.79.** The graph with $8$ vertices and the edges $12, 23, 24, 45, 56, 57, 58$ has the Tutte violator $S = \{2, 5\}$: removing $2$ and $5$ leaves the six single vertices $1, 3, 4, 6, 7, 8$, and $6 > 2$. So it has no perfect matching.

The first use of Tutte's theorem is for cubic graphs.

**Theorem P8.4.80 (Petersen).** Each bridgeless cubic graph has a perfect matching. Multiple edges are allowed, and loops are not.

Node: none · Lean: not yet stated

*Proof.* Let $S$ be a set of vertices of the graph $G$ and let $C$ be an odd component of $G - S$. Let $e(C, S)$ be the number of edges between $C$ and $S$. The degrees of the vertices of $C$ add up to $3|C|$, which is odd. The edges inside $C$ count twice in this sum and the edges to $S$ once, so $3|C| = 2e(C) + e(C, S)$ and $e(C, S)$ is odd. It is not $1$: if only one edge joined $C$ to the rest of $G$, that edge would be a bridge. So $e(C, S) \ge 3$. Different odd components use different edges, and all of them are among the at most $3|S|$ edges at vertices of $S$. So $3 o(G - S) \le 3|S|$, that is $o(G - S) \le |S|$. By Tutte's theorem, $G$ has a perfect matching. $\square$

**Example P8.4.81.** The Petersen graph is cubic and bridgeless. Its $6$ perfect matchings were found by listing. The graph $H$ above is cubic with bridges and has no perfect matching, so the hypothesis of no bridge cannot be dropped.

**Example P8.4.82.** The cube $Q_3$ is cubic and bridgeless. It has $9$ perfect matchings. The three matchings that consist of the edges in one of the three directions are $3$ of them.

A perfect matching is a $1$-regular spanning subgraph, and the regular graphs can be cut into such parts. A *factor* of a graph is a spanning subgraph, and a *$k$-factor* is a factor that is $k$-regular.

**Definition P8.4.83 (factor, factorisation).** A *$k$-factor* of a graph $G$ is a spanning subgraph in which each vertex has degree $k$. A *factorisation* of $G$ is a partition of the edge set of $G$ into factors.

Lean: not yet defined in Mathlib. A $1$-factor is a perfect matching, `SimpleGraph.Subgraph.IsPerfectMatching`.

**Example P8.4.84.** The cube $Q_3$ has a factorisation into three $1$-factors, the edges in the three directions. The complete graph $K_5$ has a factorisation into two $2$-factors, the two cycles $0, 1, 2, 3, 4$ and $0, 2, 4, 1, 3$, which together use all $5 + 5 = 10$ edges.

**Example P8.4.85.** The Petersen graph has $6$ perfect matchings but no factorisation into three $1$-factors: of the $6$ perfect matchings no $3$ are pairwise disjoint. This was found by listing the possible triples.

In a regular bipartite graph the first part of the theorem is easy, and it gives the whole factorisation.

**Theorem P8.4.86 (regular bipartite graphs).** Let $G$ be a $k$-regular bipartite graph with $k \ge 1$. Multiple edges are allowed. Then $G$ has a perfect matching, and its edges can be partitioned into $k$ perfect matchings.

Node: none · Lean: not yet stated

*Proof.* Let the sides be $X$ and $Y$. Counting the edges from each side, $k|X| = k|Y|$, so $|X| = |Y|$. Let $A \subseteq X$. Exactly $k|A|$ edges leave $A$, and all end in $N(A)$. Each vertex of $N(A)$ is an end of exactly $k$ edges, so at most $k|N(A)|$ edges end in $N(A)$. So $k|A| \le k|N(A)|$ and $|A| \le |N(A)|$. By Hall's theorem there is a matching that saturates $X$, and as $|X| = |Y|$ it is perfect. Remove its edges. The graph that is left is $(k - 1)$-regular and bipartite, and by induction on $k$ its edges split into $k - 1$ perfect matchings. For $k = 1$ the graph is itself a perfect matching. $\square$

**Example P8.4.87.** The graph $K_{3,3}$ is $3$-regular. A perfect matching is $\{a_1b_1, a_2b_2, a_3b_3\}$. Removing it leaves the $6$-cycle $a_1 b_2 a_3 b_1 a_2 b_3$ and back to $a_1$, whose two perfect matchings $\{a_1b_2, a_3b_1, a_2b_3\}$ and $\{b_2a_3, b_1a_2, b_3a_1\}$ finish the factorisation.

**Example P8.4.88.** The cube $Q_3$ is bipartite, with the sides of even and odd weight, and $3$-regular. By the theorem it has a factorisation into three perfect matchings. The count of all of them gives $4$ factorisations into three perfect matchings, among the $9$ perfect matchings.

Regular graphs of even degree need no bipartite structure to be split. An orientation along an Euler circuit makes any such graph into a regular bipartite graph that one can use.

**Theorem P8.4.89 (Petersen's 2-factor theorem).** Let $G$ be a simple graph that is $2k$-regular, with $k \ge 1$. Then $G$ has a $2$-factor, and its edges can be partitioned into $k$ $2$-factors.

Node: none · Lean: not yet stated

*Proof.* It is enough to find one $2$-factor $F$: then $G$ minus the edges of $F$ is $(2k - 2)$-regular, and induction on $k$ finishes the partition. For $k = 1$ the graph is itself a $2$-factor.

Each component of $G$ has all degrees even, so by Euler's theorem (Theorem P8.1.88) it has an Euler circuit. Walk the circuit and orient each edge in the direction of the walk. Each time the circuit passes a vertex it enters along one edge and leaves along another, so each vertex $v$ has equally many arcs in and out, which is $k$ each. Build the bipartite graph $B$ with the sides $X = \{v^+ : v \in V\}$ and $Y = \{v^- : v \in V\}$ that has an edge from $u^+$ to $v^-$ for each arc from $u$ to $v$. In $B$ each vertex $u^+$ has $k$ edges, one for each arc leaving $u$, and each $v^-$ has $k$ edges, one for each arc entering $v$. So $B$ is $k$-regular and bipartite. It has a perfect matching by the theorem on regular bipartite graphs. This is a set of arcs that has for each vertex $u$ exactly one arc that leaves $u$ and exactly one arc that enters $u$. As arcs come from the edges of $G$ one to one, the corresponding edges form a spanning subgraph $F$ of $G$ in which each vertex $v$ is an end of exactly two chosen edges, the one that enters and the one that leaves, which are different since the graph has no loops. So $F$ is a $2$-factor. $\square$

**Example P8.4.90.** The complete graph $K_5$ is $4$-regular. An Euler circuit is $0, 1, 2, 3, 4, 0, 2, 4, 1, 3, 0$. It orients each edge in the order of the walk. The factor found from the matching of $B$ can be any of the possible ones, and one of them is the cycle $0, 1, 2, 3, 4$ with the other $5$ edges forming the cycle $0, 2, 4, 1, 3$.

**Example P8.4.91.** The complete graph $K_7$ is $6$-regular, so by the theorem its edges split into $3$ $2$-factors. The factors that join $i$ to $i + d$ modulo $7$ for $d = 1, 2, 3$ are three Hamilton cycles, since $\gcd(d, 7) = 1$. They contain the $7$ edges $\{i, i + d\}$ each, which together are all $21$ edges.

### Examples

Cubic graphs split in two ways, by the perfect matching and by its complement. If $M$ is a perfect matching of a cubic graph, then the edges that are not in $M$ form a $2$-factor, since each vertex loses one of its three edges. So Petersen's theorem for bridgeless cubic graphs gives a $2$-factor too. In the cube $Q_3$ the complement of the perfect matching of the edges in one direction is two $4$-cycles. In the Petersen graph the complement of a perfect matching is a $2$-factor with two $5$-cycles in the case of each of its $6$ perfect matchings.

The complete graph on $2n$ vertices has a factorisation into $2n - 1$ perfect matchings. Take the vertices $\infty, 0, 1, \dots, 2n - 2$ with numbers modulo $2n - 1$, and let the $i$-th matching be $\{\infty, i\}$ together with $\{i - j, i + j\}$ for $j = 1, \dots, n - 1$. For $n = 3$ the five matchings are $\{\infty 0, 14, 23\}$, $\{\infty 1, 20, 34\}$, $\{\infty 2, 31, 40\}$, $\{\infty 3, 42, 01\}$ and $\{\infty 4, 03, 12\}$. They use each of the $15$ edges of $K_6$ once. The construction was checked by computer for $n = 2, 3, 4, 5$.

### Exercises

1. [10] Show that the graph with the edges $12, 23, 24, 45, 56, 57, 58$ has no perfect matching, and give a set $S$ with $o(G - S) > |S|$.
2. [10] Partition the edges of the cube $Q_3$ into three perfect matchings.
3. [M25] Let $G$ be a graph with $2n$ vertices in which each vertex has degree at least $n$. Show that $G$ has a perfect matching. Hint: if $S$ is a Tutte violator, then $o(G - S) \ge |S| + 2$ by parity, and each component of $G - S$ has at least $n - |S| + 1$ vertices.
4. [M25] Show that the largest size of a matching of a graph $G$ with $n$ vertices is $\frac12 (n - \max_S (o(G - S) - |S|))$, where the maximum is over all subsets $S$ of vertices, including the empty set. Hint: add $d$ new vertices adjacent to all other vertices, where $d$ is the maximum.
5. [M25] Show that $K_{2n}$ has a factorisation into $2n - 1$ perfect matchings. Hint: use the vertices $\infty, 0, \dots, 2n - 2$ with numbers modulo $2n - 1$.
6. [10] Write the edges of $K_7$ as three edge-disjoint Hamilton cycles on $0, \dots, 6$.
7. [M25] Let $G$ be a bipartite graph with largest degree $\Delta$. Show that the edges of $G$ can be partitioned into $\Delta$ matchings. Hint: add vertices and edges to make $G$ $\Delta$-regular, with multiple edges if needed.
8. [M20] Let $G$ be a cubic graph with a perfect matching $M$. Show that the edges not in $M$ form a $2$-factor, and that this $2$-factor is a union of cycles. Show that a bridgeless cubic graph has such a $2$-factor.
9. [M20] Let $G$ be a graph in which $S = \{s\}$ is a single vertex whose removal leaves exactly three odd components. Show that $G$ has no perfect matching, and that if $G$ is cubic then the three edges at $s$ are bridges.

### Lean

Mathlib proves Tutte's theorem as `SimpleGraph.tutte`, which says that a graph has a perfect matching if and only if no set $u$ satisfies `SimpleGraph.IsTutteViolator G u`, that is, if and only if $|u| \ge$ the number of odd components of $G - u$ for each $u$. The matching is a `SimpleGraph.Subgraph` with the property `SimpleGraph.Subgraph.IsPerfectMatching`. The Hall form `SimpleGraph.exists_isPerfectMatching_of_forall_ncard_le` is the theorem for perfect matchings in bipartite graphs, and it gives the first step of the theorem on regular bipartite graphs. Petersen's theorems and the factorisations are not in Mathlib.

### Notes and history

Tutte proved his theorem in 1947, and the proof of this section is the proof of Lovász from 1975. Petersen proved in 1891 that each bridgeless cubic graph has a perfect matching, and that a regular graph of even degree has a $2$-factor, which is one of the first theorems on factors. The theorem for bipartite regular graphs is due to König from 1916. The Petersen graph is the smallest bridgeless cubic graph that has no factorisation into three perfect matchings, which is the same as a proper colouring of its edges with three colours. TAOCP treats matchings in general graphs in Chapter 7, together with the algorithm of Edmonds for a maximum matching, which finds the augmenting paths of Berge's theorem in a graph that is not bipartite by shrinking odd cycles.
