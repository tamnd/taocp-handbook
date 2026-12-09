---
title: Vertex colouring
follows: "7.2.2"
sources: [BoMu08, Knu23]
reads_with: [BoMu08:14]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Vertex colouring

### Statement

Suppose that examinations are to be scheduled, and that two examinations conflict when some student sits both. Each examination gets a time slot, and conflicting examinations must get different slots. The least number of slots is a property of the conflict graph, and it is the central number of this chapter. The same question appears whenever a resource, such as a register, a frequency or a memory cell, has to be shared among objects that must not share it.

**Definition P8.5.1 (colouring, chromatic number).** Let $k \ge 1$. A *$k$-colouring* of a simple graph $G$ is a map $c : V(G) \to \{1, \dots, k\}$ with $c(u) \ne c(v)$ whenever $uv$ is an edge. The graph is *$k$-colourable* if it has a $k$-colouring. The *chromatic number* $\chi(G)$ is the least $k$ for which $G$ is $k$-colourable. A graph with no vertex has $\chi = 0$.

Lean: Mathlib `SimpleGraph.Coloring`, `SimpleGraph.Colorable` and `SimpleGraph.chromaticNumber` (defined in Mathlib; the Mathlib colouring is a homomorphism into a complete graph, and the chromatic number takes values in the extended natural numbers).

The set of vertices with one colour is *independent*: it contains no edge. So a colouring is a partition of $V$ into independent sets, called its *colour classes*, and the colour names do not matter. This is also the form in which Volume 4 meets colouring, as a covering problem: the next proposition says that $\chi(G)$ is the least number of independent sets that cover $V$, where a cover may overlap and a partition may not.

**Example P8.5.2.** The cycle $C_5$ with the edges $12, 23, 34, 45, 51$ is not $2$-colourable. With two colours, the colours must alternate along the path $1, 2, 3, 4, 5$, so $1$ and $5$ get the same colour, since four steps lead from one to the other; but $15$ is an edge. A $3$-colouring is $c(1), \dots, c(5) = 1, 2, 1, 2, 3$. So $\chi(C_5) = 3$.

**Example P8.5.3.** In $K_n$ all vertices are adjacent, so $\chi(K_n) = n$. In the complete bipartite graph $K_{m,n}$ the two parts are independent, so $\chi(K_{m,n}) = 2$ for $m, n \ge 1$. In general $\chi(G) \le 2$ exactly when $G$ is bipartite, since a $2$-colouring is the same as a division into two independent parts, and Theorem P8.1.72 tells when that exists: $G$ has no odd cycle.

The next facts bound $\chi$ from below and from above by easy counting. The lower bounds say what a colouring cannot do, and the upper bound is the first sign of an algorithm.

**Proposition P8.5.4 (first bounds).** Let $G$ be a simple graph with $n \ge 1$ vertices. Let $\omega(G)$ be the largest number of pairwise adjacent vertices (the *clique number*) and $\alpha(G)$ the largest size of an independent set. Then

(a) $\omega(G) \le \chi(G)$ and $\chi(G) \ge n / \alpha(G)$;

(b) $\chi(H) \le \chi(G)$ for each subgraph $H$ of $G$;

(c) $\chi(G)$ is the largest of $\chi$ over the components of $G$;

(d) $\chi(G)$ is the least number of independent sets whose union is $V$.

Lean: `SimpleGraph.IsClique.card_le_chromaticNumber` for (a) (proved in Mathlib); (b) is `SimpleGraph.chromaticNumber_mono`.

*Proof.* (a) Pairwise adjacent vertices need pairwise different colours, so a clique with $\omega$ vertices needs $\omega$ colours. Each colour class has at most $\alpha$ vertices, so $\chi$ classes cover at most $\chi \alpha$ vertices, and $n \le \chi\alpha$. (b) The restriction of a colouring of $G$ to $V(H)$ is a colouring of $H$, because the edges of $H$ are edges of $G$. (c) A map is a colouring of $G$ exactly when its restriction to each component is a colouring, since each edge lies inside a component (Theorem P8.1.59). With the same colours available in every component, $k$ colours suffice for $G$ if and only if they suffice for each component. (d) The colour classes of a $\chi$-colouring are $\chi$ independent sets with union $V$. Conversely let $I_1, \dots, I_k$ be independent sets with union $V$. Give each vertex the least index $i$ with $v \in I_i$. An edge $uv$ with $c(u) = c(v) = i$ would lie inside $I_i$, which is impossible, so $c$ is a $k$-colouring. $\square$

**Example P8.5.5.** Let $G$ be $C_5$. Here $\omega = 2$ and $\alpha = 2$, so (a) gives $\chi \ge \max(2, 5/2)$, that is $\chi \ge 3$, in agreement with the direct argument above. Both bounds in (a) can be far from the truth, and the Mycielski graph of $C_5$ on $11$ vertices is a small witness: it has $\omega = 2$ but $\chi = 4$ (Exercise 7).

**Example P8.5.6.** The *Petersen graph* will serve as a test case in every section of this chapter. Its vertices are the ten $2$-element subsets of $\{1, \dots, 5\}$, written $12, 13, \dots, 45$, and two of them are adjacent when they are disjoint. Each pair is disjoint from exactly the three pairs of the other three elements, so the graph is $3$-regular with $15$ edges:

| vertex | neighbours | vertex | neighbours |
|---|---|---|---|
| $12$ | $34, 35, 45$ | $24$ | $13, 15, 35$ |
| $13$ | $24, 25, 45$ | $25$ | $13, 14, 34$ |
| $14$ | $23, 25, 35$ | $34$ | $12, 15, 25$ |
| $15$ | $23, 24, 34$ | $35$ | $12, 14, 24$ |
| $23$ | $14, 15, 45$ | $45$ | $12, 13, 23$ |

An independent set is a family of pairs that meet each other. Such a family either has an element common to all its pairs, and then it has at most $4$ pairs, or it is a triangle $ab, ac, bc$ with $3$ pairs. So $\alpha = 4$, and (a) gives $\chi \ge 10/4$, that is $\chi \ge 3$. Theorem P8.5.15 (Brooks) shows that $3$ colours suffice, so $\chi = 3$.

### The greedy bound

Now an upper bound. List the vertices in some order $v_1, \dots, v_n$, and give $v_i$ the least colour not used on its neighbours among $v_1, \dots, v_{i-1}$. The only vertices that can block a colour of $v_i$ are its earlier neighbours, and there are not many of them.

**Theorem P8.5.7 (greedy colouring).** Let $G$ be a simple graph and $v_1, \dots, v_n$ an ordering of its vertices. For each $i$ let $b_i$ be the number of neighbours of $v_i$ among $v_1, \dots, v_{i-1}$. The greedy method colours $G$ with at most $1 + \max_i b_i$ colours. In particular $\chi(G) \le \Delta(G) + 1$, where $\Delta(G)$ is the largest degree.

Lean: not yet stated in Mathlib.

*Proof.* The proof is by induction on $i$: each $v_i$ receives a colour at most $b_i + 1$, and no edge joins two equal colours among $v_1, \dots, v_i$. Suppose $v_1, \dots, v_{i-1}$ are coloured, with no edge between two vertices of the same colour. The earlier neighbours of $v_i$ use at most $b_i$ different colours, so one of the colours $1, \dots, b_i + 1$ is not among them. The method picks the least free colour, which is at most $b_i + 1$, and no edge from $v_i$ to an earlier vertex joins two equal colours. After $n$ steps the map is a colouring, with colours at most $1 + \max b_i$. Since $b_i \le \deg(v_i) \le \Delta$, this is at most $\Delta + 1$. $\square$

**Example P8.5.8.** Take the roof graph with the edges $12, 23, 34, 41, 15, 25$, a square with a triangle on the edge $12$, and the order $1, 2, 3, 4, 5$. Then $b = (0, 1, 1, 2, 2)$. The colours are $1, 2, 1, 2$ for the first four vertices, and vertex $5$ is adjacent to $1$ and $2$, so it gets the colour $3$. The bound $1 + \max b_i = 3$ is reached, and $\Delta + 1 = 4$ is not. The triangle $1, 2, 5$ shows that $3$ colours are necessary, so $\chi = 3$.

The order matters a great deal. Let $G$ be the *crown graph* on $a_1, \dots, a_n$ and $b_1, \dots, b_n$ with $a_i b_j$ an edge exactly when $i \ne j$. It is bipartite, so $\chi = 2$. Colour in the order $a_1, b_1, a_2, b_2, \dots$. The vertex $a_i$ is adjacent to $b_1, \dots, b_{i-1}$, and $b_i$ is adjacent to $a_1, \dots, a_{i-1}$. If $a_j$ and $b_j$ have received the colour $j$ for each $j < i$, then both $a_i$ and $b_i$ see the colours $1, \dots, i - 1$ and take the colour $i$. So the greedy method uses $n$ colours on a graph that needs two, and the order is worth some thought. The next corollary finds a good one.

**Definition P8.5.9 (degeneracy).** The *degeneracy* $d(G)$ of a simple graph is the largest value, over all subgraphs $H$ of $G$ with at least one vertex, of the least degree $\delta(H)$.

**Example P8.5.10.** A tree has degeneracy $1$: every subgraph is a forest, and a forest with a vertex has a vertex of degree at most $1$ by Lemma P8.2.4 applied to a component. The graph $K_n$ has $d = n - 1$.

**Example P8.5.11.** The cycle $C_n$ has $d = 2$, since $C_n$ itself has minimum degree $2$ and each proper subgraph has a vertex of degree at most $1$. The wheel with a hub joined to the five vertices of $C_5$ has $d = 3$.

**Corollary P8.5.12 (degenerate graphs).** A simple graph $G$ satisfies $\chi(G) \le d(G) + 1$.

Lean: not yet stated in Mathlib.

*Proof.* Choose $v_n$ to be a vertex of least degree in $G$, then $v_{n-1}$ a vertex of least degree in $G - v_n$, and so on, so that $v_i$ has least degree in $G[\{v_1, \dots, v_i\}]$. This subgraph $G_i$ has $\delta(G_i) \le d(G)$. The neighbours of $v_i$ among $v_1, \dots, v_{i-1}$ are all its neighbours in $G_i$, so $b_i = \deg_{G_i}(v_i) = \delta(G_i) \le d(G)$. Theorem P8.5.7 in this order gives $\chi(G) \le d(G) + 1$. $\square$

Since $d(G) \le \Delta(G)$, Corollary P8.5.12 refines the bound $\Delta + 1$, and it is the form that proves the six colour theorem (Theorem P8.5.35). For the wheel above the corollary gives $\chi \le 4$, in place of $\Delta + 1 = 6$.

### The theorem of Brooks

The bound $\Delta + 1$ is reached by two kinds of graph: $K_{\Delta+1}$, and the odd cycles, which have $\Delta = 2$ and $\chi = 3$. Brooks proved in 1941 that these are the only connected graphs that reach it. The proof below is the one found by Lovász in 1975. It is greedy colouring with a well chosen order, and the work is in showing that a good order exists.

The first lemma is the simplest case. If one vertex has fewer than $\Delta$ neighbours, order the vertices by decreasing distance from it.

**Lemma P8.5.13 (a vertex of low degree).** Let $H$ be a connected graph with $\Delta(H) \le \Delta$ and let $r$ be a vertex with $\deg(r) < \Delta$. Then $H$ has a colouring with $\Delta$ colours.

Lean: not yet stated in Mathlib.

*Proof.* List the vertices by non-increasing distance from $r$, with $r$ last. Each vertex $u \ne r$ has a neighbour closer to $r$ (the next vertex on a shortest path to $r$), and that neighbour comes later in the list. So $u$ has at most $\deg(u) - 1 \le \Delta - 1$ earlier neighbours. The vertex $r$ has at most $\deg(r) \le \Delta - 1$ neighbours at all. So $b_i \le \Delta - 1$ for each $i$, and Theorem P8.5.7 gives $\Delta$ colours. $\square$

The second lemma is the heart. When $G$ has no vertex of low degree, it asks for a vertex $x$ whose two neighbours $y$ and $z$ may be coloured alike, because then $x$ is the last vertex and sees only $\Delta - 1$ colours.

A *cut vertex* of a connected graph is a vertex whose removal leaves a disconnected graph.

**Lemma P8.5.14 (two neighbours that can share a colour).** Let $G$ be a connected $\Delta$-regular simple graph with $\Delta \ge 3$, without a cut vertex and not complete. Then $G$ has vertices $x, y, z$ such that $xy$ and $xz$ are edges, $yz$ is not an edge, and $G - y - z$ is connected.

Lean: not yet stated in Mathlib.

*Proof.* First, each vertex $x$ has two non-adjacent neighbours. If the $\Delta$ neighbours of $x$ were pairwise adjacent, then each of them would be adjacent to $x$ and to the other $\Delta - 1$ of them, which is already $\Delta$ neighbours. So the set $N[x]$ of $x$ and its neighbours would have no edge to the outside, and connectedness would give $G = G[N[x]] = K_{\Delta+1}$, contrary to the hypothesis.

Suppose first that no two vertices $x, w$ have $G - x - w$ disconnected. Pick any $x$ and non-adjacent neighbours $y, z$ of $x$. Then $G - y - z$ is connected by the assumption.

Now suppose that $G - x - w$ is disconnected for some $x$ and $w$. Since $G$ has no cut vertex, $G - x$ is connected, so $w$ is a cut vertex of $G - x$. Consider all pairs $(w', D)$ with $w'$ a cut vertex of $G - x$ and $D$ a component of $G - x - w'$. Choose a pair $(w, D)$ with $|D|$ least. Let $D_2$ be another component of $G - x - w$, and among all pairs $(w_2, D_3)$ of this kind with $D_3 \subseteq D_2$ (there is at least $(w, D_2)$) choose one with $|D_3|$ least.

The vertex $x$ has a neighbour in $D$: otherwise $D$ would be a component of $G - w$ not containing $x$, and $G - w$ would be disconnected, but $w$ is not a cut vertex of $G$. In the same way $x$ has a neighbour in $D_3$, because $G - w_2$ is connected. Next, no neighbour $y$ of $x$ in $D$ is a cut vertex of $G - x$. If $y$ were, let $D'$ be a component of $G - x - y$ not containing $w$. Since $G - x$ is connected and $D'$ is a component of $G - x - y$, the only vertex outside $D'$ that has a neighbour in $D'$ is $y$. So $D' \cup \{y\}$ is connected, avoids $x$ and $w$, and meets $D$, so it lies inside $D$. Then $|D'| < |D|$ and $(y, D')$ is a pair of the kind considered, contradicting the choice of $D$. The same argument applied to $D_3$, with $w_2$ in place of $w$, shows that no neighbour of $x$ in $D_3$ is a cut vertex of $G - x$, because the smaller component $D'$ would also lie inside $D_2$.

Choose a neighbour $y$ of $x$ in $D$ and a neighbour $z$ of $x$ in $D_3$. They are in different components of $G - x - w$, so $yz$ is not an edge. It remains to show that $G - y - z$ is connected. Each component of $G - x - w$ other than $D$ and $D_2$ is connected to $w$ inside $G - x - y - z$, because $G - x$ is connected. A vertex of $D - y$ is joined to $w$ by a path in $G - x - y$, since $y$ is not a cut vertex of $G - x$, and the part of this path up to its first visit to $w$ stays in $D$, so it avoids $z$. In the same way each vertex of $D_2 - z$ is joined to $w$ in $G - x - z$ by a path that avoids $y$. So $G - x - y - z$ is connected, and $x$ has a neighbour in it, because $\deg(x) \ge 3$. Hence $G - y - z$ is connected. $\square$

**Theorem P8.5.15 (Brooks).** Let $G$ be a connected simple graph that is neither a complete graph nor an odd cycle. Then $\chi(G) \le \Delta(G)$.

Lean: not yet stated in Mathlib.

*Proof.* Write $\Delta = \Delta(G)$. If $\Delta \le 2$, then $G$ is not $K_1$ or $K_2$, so $\Delta = 2$. If $G$ has a cycle, each vertex of the cycle has its two neighbours on the cycle, and connectedness makes $G$ the cycle itself, which is even by hypothesis and has $\chi = 2$. Otherwise $G$ has no cycle, so it has no odd cycle and $\chi \le 2$ by Theorem P8.1.72.

Let $\Delta \ge 3$. If $G$ is not regular, a vertex of degree less than $\Delta$ exists, and Lemma P8.5.13 gives $\Delta$ colours. Let $G$ be regular. If $G$ has a cut vertex $v$, let $C_1, \dots, C_r$ with $r \ge 2$ be the components of $G - v$ and $H_i = G[C_i \cup \{v\}]$. Each $H_i$ is connected, since $G$ is connected, and $v$ has a neighbour in each $C_i$, so $\deg_{H_i}(v) \le \Delta - 1$. By Lemma P8.5.13 each $H_i$ has a colouring with $\Delta$ colours, and permuting the colours of $H_i$ gives $v$ the colour $1$ in all of them. The union of these colourings is a colouring of $G$, since each edge lies in one $H_i$.

Finally let $G$ be regular without a cut vertex. Take $x, y, z$ from Lemma P8.5.14 and give $y$ and $z$ the colour $1$. List the vertices of $H = G - y - z$ by non-increasing distance from $x$ in $H$, with $x$ last, and colour them greedily in this order after $y$ and $z$. A vertex $u \ne x$ of $H$ has a neighbour closer to $x$, which is not yet coloured when $u$ is reached, so at most $\Delta - 1$ neighbours of $u$ are coloured, and a colour among $1, \dots, \Delta$ is free. When $x$ is reached, its neighbours $y$ and $z$ have the same colour, so $x$ sees at most $\Delta - 1$ colours, and a colour among $1, \dots, \Delta$ is free. The result is a colouring with $\Delta$ colours. $\square$

**Example P8.5.16.** The Petersen graph of Example P8.5.6 is connected, $3$-regular and not complete, so Brooks gives the bound $\chi \le 3$ that was promised there; the odd cycle $12, 34, 15, 23, 45$ gives the lower bound a second time. Here the theorem is exact, but it can be far from sharp: $K_{n,n}$ has $\Delta = n$ and $\chi = 2$, so the gap between $\Delta$ and $\chi$ can be as large as one likes.

**Example P8.5.17.** The theorem needs both exceptions. The graph $K_4$ has $\Delta = 3$ and $\chi = 4$, and $C_5$ has $\Delta = 2$ and $\chi = 3$. The wheel with a hub and a $C_5$ is neither complete nor an odd cycle, and indeed $\chi = 4 \le \Delta = 5$.

### The chromatic polynomial

How many colourings are there? Count maps, not classes: let $P(G, k)$ be the number of colourings $c : V \to \{1, \dots, k\}$, where not all $k$ colours need be used. It is $0$ for $k < \chi(G)$, and $\chi(G)$ is the least $k$ with $P(G, k) > 0$. The counting is easier than the existence question because there is a recurrence, built like the one for spanning trees in Theorem P8.2.28.

For an edge $e = uv$ of a simple graph, $G - e$ is the graph without the edge, and $G / e$ is obtained by merging $u$ and $v$ into one vertex, keeping the other edges and merging parallel edges into one. Parallel edges do not change the set of colourings, so nothing is lost by this.

**Definition P8.5.18 (chromatic polynomial).** For a simple graph $G$ and an integer $k \ge 0$ let $P(G, k)$ be the number of maps $c : V(G) \to \{1, \dots, k\}$ with $c(u) \ne c(v)$ for each edge $uv$.

**Example P8.5.19.** For the edgeless graph on $n$ vertices every map is a colouring, so $P = k^n$. For $K_3$ the vertices get $k$, then $k - 1$, then $k - 2$ colours in turn, so $P(K_3, k) = k(k-1)(k-2)$, which is $6$ at $k = 3$: the six permutations of three colours.

**Example P8.5.20.** For a path $P_n$ (Definition P8.1.10) the first vertex has $k$ choices and each later vertex any colour except that of its predecessor, so $P(P_n, k) = k(k-1)^{n-1}$. For $n = 2$ this is $k(k-1)$, and it is $12$ at $k = 4$.

**Theorem P8.5.21 (deletion and contraction).** Let $e$ be an edge of the simple graph $G$. Then
$$P(G, k) = P(G - e, k) - P(G / e, k).$$

Lean: not yet stated in Mathlib.

*Proof.* Let $e = uv$. A map $c : V \to \{1, \dots, k\}$ that is a colouring of $G - e$ is a colouring of $G$ if $c(u) \ne c(v)$, and not if $c(u) = c(v)$. So $P(G, k) = P(G - e, k) - N$, where $N$ is the number of colourings of $G - e$ with $c(u) = c(v)$. Such a colouring is the same thing as a colouring of $G / e$: give the merged vertex the common colour of $u$ and $v$. This is a bijection, because a neighbour of $u$ or $v$ in $G - e$ differs from $c(u) = c(v)$ exactly when the merged vertex, which is adjacent to it in $G / e$, differs from it. So $N = P(G / e, k)$. $\square$

**Example P8.5.22.** Take the roof graph with the edges $12, 23, 34, 41, 15, 25$ and delete the edge $12$. The graph $G - 12$ is the cycle $1, 5, 2, 3, 4$ of length $5$, and in $G / 12$, merging $1$ and $2$ into one vertex $s$ leaves the edges $s3, 34, 4s, s5$, a triangle $s, 3, 4$ with a pendant edge $s5$. So
$$P(G, k) = P(C_5, k) - k(k-1)(k-2)(k-1),$$
with $P(C_5, k) = (k-1)^5 - (k-1)$ from Corollary P8.5.23, and the result is $k(k-1)(k-2)(k^2 - 3k + 3)$. At $k = 3$ it gives $3 \cdot 2 \cdot 1 \cdot 3 = 18$, and at $k = 2$ it gives $0$, so the roof graph has $\chi = 3$.

**Corollary P8.5.23 (properties of the chromatic polynomial).** Let $G$ be a simple graph with $n$ vertices and $m$ edges.

(a) $P(G, k)$ is a polynomial in $k$ of degree $n$, with leading coefficient $1$, and the coefficient of $k^{n-1}$ is $-m$.

(b) If $G$ is the disjoint union of $G_1$ and $G_2$, then $P(G, k) = P(G_1, k) P(G_2, k)$.

(c) $P(K_n, k) = k(k-1)\cdots(k-n+1)$, a tree has $P = k(k-1)^{n-1}$, and $P(C_n, k) = (k-1)^n + (-1)^n (k-1)$ for $n \ge 3$.

Lean: not yet stated in Mathlib.

*Proof.* (a) Induction on $m$. For $m = 0$ the count is $k^n$. For $m \ge 1$ pick an edge $e$. The graph $G - e$ has $n$ vertices and $m - 1$ edges, so by induction its polynomial is $k^n - (m-1) k^{n-1} + \cdots$. The graph $G / e$ has $n - 1$ vertices and fewer than $m$ edges, so its polynomial is $k^{n-1} + \cdots$ of degree $n - 1$. The theorem gives $P(G, k) = k^n - (m-1)k^{n-1} - k^{n-1} + \cdots = k^n - m k^{n-1} + \cdots$.

(b) A colouring of $G$ is a pair of independent colourings of $G_1$ and $G_2$, since no edge joins them.

(c) For $K_n$ colour the vertices in turn: the $j$th vertex avoids the $j - 1$ colours of the earlier ones, which are all different. For a tree use Theorem P8.2.7 and induction on $n$: a tree with $n \ge 2$ vertices has a leaf $v$ with its neighbour $u$, every colouring of $G - v$ extends in $k - 1$ ways, so $P(G, k) = (k-1) P(G - v, k)$; the tree on one vertex has $P = k$. For the cycle use induction on $n$ and the theorem on the edge $e = 1n$: $C_n - e$ is the path $P_n$, with $P = k(k-1)^{n-1}$, and $C_n / e$ is $C_{n-1}$ for $n \ge 4$ and $K_2$ for $n = 3$. For $n = 3$ the result is $k(k-1)^2 - k(k-1) = (k-1)^3 - (k-1)$. For $n \ge 4$ it is
$$k(k-1)^{n-1} - (k-1)^{n-1} - (-1)^{n-1}(k-1) = (k-1)^n + (-1)^n (k-1). \quad \square$$

**Example P8.5.24.** The cycle $C_4$ gives $(k-1)^4 + (k-1) = k(k-1)(k^2 - 3k + 3)$, which is $18$ at $k = 3$ and $2$ at $k = 2$, the two colourings of a $4$-cycle by two colours. The cycle $C_5$ gives $30$ at $k = 3$ and $0$ at $k = 2$.

The polynomial says more than the chromatic number. Two graphs with the same polynomial need not be isomorphic: all trees on $n$ vertices have $k(k-1)^{n-1}$. But the coefficient $-m$ shows that the polynomial remembers the number of edges, and Exercise 6 shows that among connected graphs it recognises the trees.

### Examples

The wheel with hub $0$ and rim $1, \dots, 5$ is a good test of every tool of the section. The hub is adjacent to all five rim vertices, so in a $k$-colouring the rim uses only the $k - 1$ colours that the hub does not have. Hence $P(W, k) = k\,P(C_5, k-1)$, and by the formula for cycles
$$P(W, k) = k\left((k-2)^5 - (k-2)\right) = k(k-1)(k-2)(k-3)(k^2 - 4k + 5).$$
At $k = 3$ this is $0$, because $C_5$ has no $2$-colouring, and at $k = 4$ it is $4 \cdot 3 \cdot 2 \cdot 1 \cdot 5 = 120$. So $\chi(W) = 4$. The bounds meet here: $\omega(W) = 3$ is too small, the degeneracy gives $\chi \le 4$, and the polynomial gives the exact value.

A pendant vertex changes the count in a simple way. Add to the roof graph a vertex $6$ with the single edge $36$. Whatever the colouring of the other five vertices, vertex $6$ may take any colour but that of vertex $3$, so $P = (k-1)\,k(k-1)(k-2)(k^2 - 3k + 3)$. This vanishes at $k = 0, 1, 2$ and not at $3$, so $\chi = 3$ as before, and at $k = 3$ there are $2 \cdot 18 = 36$ colourings.

### Exercises

Exercises 1 and 2 apply the bounds and the recurrence by hand. Exercises 3, 4 and 5 give three more estimates of $\chi$, and Exercise 5 shows that a good order always exists for the greedy method. Exercise 6 asks what the chromatic polynomial remembers, and Exercise 7 builds triangle-free graphs of large chromatic number. Exercise 8 counts colourings by the number of colours used.

1. [10] Find $\chi$ for the wheel with a hub joined to the five vertices of $C_5$, for $K_{3,3}$ with one edge deleted, and for the Petersen graph, and name the bound that you use in each case.
2. [M15] Compute $P(G, k)$ for $K_4$ with one edge deleted in two ways: by the deletion and contraction theorem, and by colouring the two non-adjacent vertices first. Both give $k(k-1)(k-2)^2$.
3. [M20] Prove that a graph with $m$ edges has $\chi(G) \le \tfrac12 + \sqrt{2m + \tfrac14}$. (Hint: in a colouring with $\chi$ colours, how many edges join two given colour classes?)
4. [M20] Let $\overline{G}$ be the complement of $G$ on $n$ vertices. Prove that $\chi(G)\,\chi(\overline{G}) \ge n$, and deduce that $\chi(G) \ge \sqrt n$ or $\chi(\overline{G}) \ge \sqrt n$.
5. [M22] Let $G$ have a colouring with $\chi(G)$ colours. Show that some ordering of the vertices makes the greedy method use exactly $\chi(G)$ colours.
6. [M20] Let $G$ be a connected simple graph with $P(G, k) = k(k-1)^{n-1}$. Prove that $G$ is a tree.
7. [M25] The *Mycielski graph* $M(G)$ of a simple graph $G$ with vertices $v_1, \dots, v_n$ has the $2n + 1$ vertices $v_i$, $u_i$ and $w$, the edges of $G$, the edges $u_i v_j$ and $u_j v_i$ for each edge $v_i v_j$ of $G$, and the edges $u_i w$. Prove that $\chi(M(G)) = \chi(G) + 1$, and that $M(G)$ has a triangle only if $G$ has one. What is $M(K_2)$?
8. [M25] Let $a_j$ be the number of partitions of $V(G)$ into $j$ non-empty independent sets. Prove that $P(G, k) = \sum_{j} a_j\, k(k-1)\cdots(k-j+1)$, and use it to read $\chi(G)$ off the polynomial. Compute $a_j$ for $C_4$.
9. [M22] Order the vertices by non-increasing degree $d_1 \ge d_2 \ge \dots \ge d_n$ and colour greedily. Prove that this gives $\chi(G) \le 1 + \max_i \min(d_i, i - 1)$.

### Lean

Mathlib defines colourings as homomorphisms into a complete graph, and the chromatic number, with the lower bound by a clique, the value for complete graphs, paths and cycles, and the characterisation of $2$-colourable graphs as bipartite graphs. The greedy bound, the degeneracy bound, the theorem of Brooks and the chromatic polynomial are not stated in Lean. The definition of Mathlib counts the least number of colours as a natural number or infinity, which agrees with $\chi$ for the finite graphs of this section.

### Notes and history

Brooks proved his theorem in 1941, and the proof given here, which orders the vertices around a well chosen vertex, is Lovász's of 1975. The chromatic polynomial is due to Birkhoff (1912), who introduced it for planar graphs in the hope of proving the four colour theorem, and Whitney (1932) extended it to all graphs. TAOCP treats colouring as a constraint problem in Section 7.2.2, and as a covering problem in Section 7.2.2.1; the cover form of Proposition (d) is the one that exact cover algorithms use. `BoMu08` Chapter 14 treats vertex colouring.
