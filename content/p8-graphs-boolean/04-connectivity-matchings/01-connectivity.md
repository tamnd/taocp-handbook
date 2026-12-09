---
title: Cut vertices, blocks and connectivity
follows: "2.3.4.2"
sources: [BoMu08, Knu97]
reads_with: [BoMu08:5, BoMu08:9]
requires: [P1, P8.1, P8.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Cut vertices, blocks and connectivity

### Statement

A path falls into two pieces when one inner vertex is removed, a tree when one edge is removed, but a cycle survives the loss of any single vertex or edge. Being connected is therefore a yes or no property that hides a measure: how much of the graph must fail before it breaks. This section finds the vertices that break a graph, the pieces, called blocks, that are left when such vertices are taken as joints, and the two numbers that measure the damage needed, one counting vertices and one counting edges. All graphs in this section are simple. For a set $S$ of vertices, $G - S$ is the graph $G[V \setminus S]$, and for a set $F$ of edges, $G - F$ keeps all vertices and removes the edges of $F$, as in Definition P8.1.7.

**Definition P8.4.1 (cut vertex).** A vertex $v$ of a graph $G$ is a *cut vertex* when $G - v$ has more components than $G$. In a connected graph this says that $G - v$ is disconnected. An edge with the same property, whose removal increases the number of components, is a bridge (Section 2.2).

Lean: not yet stated in Mathlib for vertices. For edges Mathlib has `SimpleGraph.IsBridge`.

**Example P8.4.2.** In the path $1 - 2 - 3 - 4$ the vertices $2$ and $3$ are cut vertices and the ends $1$ and $4$ are not. In the star $K_{1,3}$ the centre is the only cut vertex. A cycle and a complete graph have no cut vertex.

**Example P8.4.3.** The graph $B$ on the vertices $1, \dots, 9$ has the eleven edges below. Its cut vertices are $3$, $4$ and $6$: removing $3$ separates $\{1, 2\}$ from the rest, removing $4$ separates $\{1, 2, 3\}$ from $\{5, 6, 7, 8, 9\}$, and removing $6$ separates $\{8, 9\}$ from the rest. No other vertex is one.

| vertex | neighbours |
|---|---|
| 1 | 2, 3 |
| 2 | 1, 3 |
| 3 | 1, 2, 4 |
| 4 | 3, 5, 7 |
| 5 | 4, 6 |
| 6 | 5, 7, 8, 9 |
| 7 | 4, 6 |
| 8 | 6, 9 |
| 9 | 6, 8 |

The definition says what a cut vertex does to the graph. The next statement says what it does to the paths, which is the form in which it is used.

**Lemma P8.4.4 (cut vertices and paths).** Let $G$ be connected and let $v$ be a vertex of $G$. Then $v$ is a cut vertex if and only if there are vertices $x \ne v$ and $y \ne v$ such that every path from $x$ to $y$ in $G$ passes through $v$.

Node: none · Lean: not yet stated

*Proof.* Let $v$ be a cut vertex and let $x$ and $y$ lie in different components of $G - v$. A path from $x$ to $y$ in $G$ that avoids $v$ would be a path in $G - v$, which has none. So each path from $x$ to $y$ in $G$ passes through $v$. Conversely, if each path from $x$ to $y$ passes through $v$, then $G - v$ has no path from $x$ to $y$, so $x$ and $y$ are in different components of $G - v$, and $G - v$ is disconnected. $\square$

**Example P8.4.5.** In the graph $B$ every path from $1$ to $5$ passes through $3$ and through $4$, which shows again that these two are cut vertices. No vertex lies on all paths from $5$ to $7$, since $5, 4, 7$ and $5, 6, 7$ share only their ends.

Cut vertices are the joints of a graph. Break the graph at all of them and the pieces left have none, so the pieces are the natural units of connectivity.

**Definition P8.4.6 (block).** A graph with at least one vertex is *nonseparable* when it is connected and has no cut vertex. A *block* of a graph $G$ is a nonseparable subgraph of $G$ that is not contained in a larger nonseparable subgraph of $G$.

Lean: not yet stated in Mathlib.

**Example P8.4.7.** The graphs $K_1$ and $K_2$, the cycles and the complete graphs are nonseparable. A path with three or more vertices is not, because its inner vertices are cut vertices. So the blocks of a path are its edges, and the blocks of a tree are its edges.

**Example P8.4.8.** The blocks of the graph $B$ are the triangle on $\{1, 2, 3\}$, the edge $34$, the $4$-cycle $4, 5, 6, 7$ and the triangle on $\{6, 8, 9\}$. Each edge of $B$ lies in exactly one of them, and the cut vertices $3$, $4$, $6$ are the vertices that lie in two.

That last observation holds for every graph, and the proof of it is the first task.

### Proof

Three facts describe how blocks fit together: two blocks meet in at most one vertex, each edge lies in exactly one block, and the vertices that lie in two blocks are the cut vertices. The idea behind all three is that a union of two nonseparable graphs with two vertices in common is again nonseparable, so it cannot be a union of two different maximal ones.

**Theorem P8.4.9 (blocks).** Let $G$ be a graph.

1. Two different blocks of $G$ have at most one vertex in common.
2. Each edge of $G$ lies in exactly one block.
3. If $G$ is connected and has at least two vertices, a vertex is a cut vertex if and only if it lies in at least two blocks.

Node: none · Lean: not yet stated

*Proof.* A vertex $z$ of a nonseparable graph $B$ with at least two vertices leaves $B - z$ connected and not empty. This is the property that is used throughout.

For claim 1, suppose the blocks $B_1$ and $B_2$ have at least two common vertices, and let $H = B_1 \cup B_2$. It is connected, since the blocks share a vertex. Let $z$ be a vertex of $H$. For $i = 1, 2$ the graph $B_i - z$ is either $B_i$ itself, when $z$ is not in $B_i$, or connected by the property above. Two common vertices are in $B_1 \cap B_2$, so at least one of them, $w$, differs from $z$, and $w$ is in both $B_1 - z$ and $B_2 - z$. Two connected graphs with a common vertex have a connected union, so $H - z = (B_1 - z) \cup (B_2 - z)$ is connected. So $H$ is nonseparable. It contains $B_1$ and $B_2$, and the maximality of both gives $B_1 = H = B_2$, which contradicts that they are different.

For claim 2, an edge $uv$ with its two ends is a copy of $K_2$, which is nonseparable. Among the nonseparable subgraphs of $G$ that contain it, which are finite in number, one is maximal under inclusion, and it is a block. If two blocks contain $uv$, they have the two vertices $u$ and $v$ in common, so they are equal by claim 1.

For claim 3, take $G$ connected with at least two vertices. Each vertex lies on an edge, so each block has at least two vertices, since a one-vertex block would lie in a $K_2$ that contains it. Let $v$ be in two different blocks $B_1$ and $B_2$, and suppose that $v$ is not a cut vertex, so that $G - v$ is connected. By claim 1 the blocks share only $v$. Choose $x \ne v$ in $B_1$ and $y \ne v$ in $B_2$; they exist, and $y$ is not in $B_1$. Take a path $P$ from $x$ to $y$ in $G - v$ and let $H = B_1 \cup B_2 \cup P$. Then $H$ is connected, and $H - z$ is connected for each vertex $z$ of $H$, as the two cases show. If $z = v$, the graphs $B_1 - v$ and $B_2 - v$ are connected and contain $x$ and $y$ respectively, and $P$ lies in $G - v$ and joins them. If $z \ne v$, the graphs $B_1 - z$ and $B_2 - z$ are connected and both contain $v$. Removing $z$ from $P$ leaves at most two segments, and each contains $x$ or $y$, so each is attached to $B_1 - z$ or to $B_2 - z$, and $H - z$ is connected. So $H$ is nonseparable. It contains $B_1$ and also $y \notin B_1$, which contradicts the maximality of $B_1$. So $v$ is a cut vertex.

Conversely, let $v$ be a cut vertex, and let $C_1$ and $C_2$ be two different components of $G - v$. As $G$ is connected, $v$ has a neighbour $x_1$ in $C_1$ and a neighbour $x_2$ in $C_2$. The edges $vx_1$ and $vx_2$ lie in blocks $B_1$ and $B_2$ by claim 2. If $B_1 = B_2 = B$, then $B$ has at least three vertices $v, x_1, x_2$, so $B - v$ is connected, it lies in $G - v$, and it contains $x_1$ and $x_2$ from different components of $G - v$. That is impossible, so $B_1 \ne B_2$ and $v$ lies in two blocks. $\square$

**Example P8.4.10.** For the graph $B$ the theorem gives the blocks listed above. The cut vertex $3$ lies in the blocks $\{1,2,3\}$ and $\{3,4\}$, the cut vertex $4$ in $\{3,4\}$ and $\{4,5,6,7\}$, and the cut vertex $6$ in $\{4,5,6,7\}$ and $\{6,8,9\}$. The vertices $1, 2, 5, 7, 8, 9$ each lie in exactly one block. The three claims were checked on all $33867$ labelled graphs with at most $6$ vertices.

The blocks of a connected graph are arranged like the edges of a tree, with the cut vertices as the joints; Exercise 4.1-4 asks for the proof. Blocks describe where a graph can break. The numbers below describe how hard it is to break.

**Definition P8.4.11 (connectivity).** The *vertex connectivity* $\kappa(G)$ of a simple graph $G$ is the least size of a set $S$ of vertices such that $G - S$ is disconnected or has exactly one vertex. The *edge connectivity* $\lambda(G)$ is the least size of a set $F$ of edges such that $G - F$ is disconnected or $G$ has one vertex. A graph is *$k$-connected* when $\kappa(G) \ge k$, and *$k$-edge-connected* when $\lambda(G) \ge k$.

Lean: Mathlib has `SimpleGraph.IsEdgeConnected`, which says that two vertices stay reachable after any fewer than $k$ edges are removed. Vertex connectivity is not defined in Mathlib.

The clause "or has exactly one vertex" makes $\kappa(K_n) = n - 1$, which is the largest value that a graph on $n$ vertices can have, because $n - 1$ vertices can always be removed. With it, a graph is connected exactly when $\kappa \ge 1$ and $\lambda \ge 1$, and a disconnected graph has $\kappa = \lambda = 0$.

**Example P8.4.12.** The complete graph $K_n$ has $\kappa = n - 1$ and $\lambda = n - 1$: each vertex has degree $n - 1$, and a set of fewer than $n - 1$ vertices or edges cannot cut off any vertex from the others, since each other vertex $w$ is joined to the cut-off vertex $v$ by the edge $vw$ and by the $n - 2$ paths $v, u, w$ that have different inner vertices $u$. The cycle $C_n$ has $\kappa = \lambda = 2$ for $n \ge 3$, and each tree with at least two vertices has $\lambda = 1$ and $\kappa = 1$.

**Example P8.4.13.** For $1 \le m \le n$ the complete bipartite graph $K_{m,n}$ has $\kappa = \lambda = m$. Removing the $m$ vertices of the smaller side leaves $n$ vertices with no edge between them, which is disconnected for $n \ge 2$ and a single vertex for $m = n = 1$, so $\kappa \le m$. Removing fewer than $m$ vertices leaves a vertex on each side, and these two sides are completely joined, so the rest is connected.

Both numbers are at most the smallest degree, and the vertex number is at most the edge number.

**Theorem P8.4.14 (Whitney).** For each simple graph $G$ on $n \ge 2$ vertices, $\kappa(G) \le \lambda(G) \le \delta(G)$.

Node: none · Lean: `SimpleGraph.IsEdgeConnected.le_degree` states that a $k$-edge-connected graph has minimum degree at least $k$, from Mathlib; the inequality $\kappa \le \lambda$ is not stated.

The two inequalities come from different ideas. Removing all edges at a vertex of least degree disconnects the graph. To compare the two numbers, start from a smallest set of edges that disconnects the graph and replace each edge by one of its ends, which costs no more vertices than edges and cuts the same paths.

*Proof.* If $G$ is disconnected, then $\kappa = \lambda = 0 \le \delta$. Let $G$ be connected.

For $\lambda \le \delta$, let $v$ be a vertex of degree $\delta$ and let $F$ be the set of the $\delta$ edges at $v$. In $G - F$ the vertex $v$ has no neighbour, and there is another vertex since $n \ge 2$, so $G - F$ is disconnected and $\lambda \le \delta$.

For $\kappa \le \lambda$, let $F$ be a set of $\lambda$ edges with $G - F$ disconnected. Let $X$ be the vertex set of one component of $G - F$ and $Y = V \setminus X$, which is not empty. No edge of $G - F$ joins $X$ to $Y$, so each edge between $X$ and $Y$ is in $F$. Also each edge of $F$ joins $X$ to $Y$: if some edge of $F$ had both ends in $X$ or both in $Y$, then $G$ minus the other $\lambda - 1$ edges of $F$ would still be disconnected, because the same sets $X$ and $Y$ are still not joined, and this contradicts the minimality of $\lambda$. So $F$ is exactly the set of edges between $X$ and $Y$.

Suppose first that each vertex of $X$ is adjacent to each vertex of $Y$. Then $\lambda = |F| = |X||Y|$, and $(|X| - 1)(|Y| - 1) \ge 0$ gives $|X||Y| \ge |X| + |Y| - 1 = n - 1 \ge \kappa$, because removing $n - 1$ vertices always leaves one vertex.

Now suppose that $x \in X$ and $y \in Y$ are not adjacent. Build a set $S$ with one vertex for each edge $ab$ of $F$, where $a \in X$ and $b \in Y$: take $a$ if $a \ne x$, and take $b$ if $a = x$. Then $|S| \le |F|$. The set $S$ does not contain $x$ or $y$: a chosen $a$ differs from $x$ by the rule, and a chosen $b$ is a neighbour of $x$, so it differs from $y$. Each path from $x$ to $y$ starts in $X$ and ends in $Y$, so it has a first edge $ab$ with $a \in X$ and $b \in Y$, and this edge is in $F$. If $a \ne x$ the path contains $a \in S$, and if $a = x$ it contains $b \in S$. So $G - S$ has no path from $x$ to $y$ and is disconnected, and $\kappa \le |S| \le |F| = \lambda$. $\square$

**Example P8.4.15.** For the graph $B$ above, $\kappa = 1$, $\lambda = 1$ and $\delta = 2$. The two inequalities can both be strict, though not on few vertices. Take two disjoint copies of $K_4$ on $\{1,2,3,4\}$ and $\{5,6,7,8\}$ and a ninth vertex $0$ adjacent to $1, 2, 5, 6$. Then $\delta = 3$ because each vertex of a $K_4$ has three neighbours in it, $\lambda = 2$ because the two edges $01$ and $02$ cut off the first copy, and $\kappa = 1$ because removing the vertex $0$ disconnects the graph. No graph with at most $7$ vertices has $\kappa < \lambda < \delta$, and the example has $9$.

### Examples

The numbers $\kappa$ of all labelled graphs on a few vertices show how quickly high connectivity becomes rare. The table lists, for $n = 4, 5, 6$, the number of the $2^{\binom n2}$ labelled graphs on $n$ vertices with each value of $\kappa$.

| $n$ | $\kappa=0$ | $\kappa=1$ | $\kappa=2$ | $\kappa=3$ | $\kappa=4$ | $\kappa=5$ | all |
|---|---|---|---|---|---|---|---|
| 4 | 26 | 28 | 9 | 1 | | | 64 |
| 5 | 296 | 490 | 212 | 25 | 1 | | 1024 |
| 6 | 6064 | 15336 | 9600 | 1692 | 75 | 1 | 32768 |

The last entry of each row is the complete graph, the only graph with $\kappa = n - 1$. The first entries are the disconnected graphs: of the $64$ labelled graphs on four vertices, $38$ are connected, so $64 - 38 = 26$ are not. The graphs with $\kappa \ge 2$ are the $2$-connected ones, and their numbers $10$, $238$, $11368$ for $n = 4, 5, 6$ are the sums of the last entries of each row. By Whitney's theorem each of these graphs is also $2$-edge-connected, and by Exercise 4.1-3 it has no bridge.

Whitney's inequalities were checked on all $1251$ graphs with $2$ to $7$ vertices, listed up to isomorphism. All satisfy $\kappa \le \lambda \le \delta$, and none has $\kappa < \lambda < \delta$.

### Exercises

1. [10] The graph $E$ has the vertices $1, \dots, 8$ and the edges $12, 23, 34, 41, 24, 45, 56, 67, 75, 78$. Find its cut vertices, its bridges and its blocks.
2. [M15] Show that each vertex of degree at least $2$ in a tree is a cut vertex, and that a connected graph all of whose blocks are copies of $K_2$ is a tree.
3. [M20] Let $e$ be an edge of a connected graph $G$. Show that $e$ is a bridge if and only if $e$ lies on no cycle, and if and only if the block of $G$ that contains $e$ is a copy of $K_2$.
4. [M25] Let $G$ be connected, let $\mathcal{B}$ be its set of blocks and $\mathcal{C}$ its set of cut vertices. Form the bipartite graph $T$ with the vertex set $\mathcal{B} \cup \mathcal{C}$ in which a block is adjacent to the cut vertices that it contains. Show that $T$ is a tree.
5. [M20] Compute $\kappa$ and $\lambda$ for $K_{m,n}$ with $1 \le m \le n$ and for the cube $Q_3$, whose vertices are the eight words of three bits and whose edges join words that differ in one place.
6. [M20] Show that a simple graph with $\delta(G) \ge (n - 1)/2$ is connected, and that the bound cannot be lowered for any even $n$.
7. [M15] Show that a connected graph with $n \ge 2$ vertices has at least two vertices that are not cut vertices. Hint: use a spanning tree.
8. [M30] Show that a connected simple graph in which any two vertices are at distance at most $2$ has $\lambda(G) = \delta(G)$.

### Lean

Mathlib defines bridges of a simple graph and $k$-edge-connectivity, and proves that a $k$-edge-connected graph has minimum degree at least $k$, which is the inequality $\lambda \le \delta$ of Whitney's theorem in one direction. It also proves that a graph is $2$-edge-connected if and only if it has no bridge. Cut vertices, blocks and the vertex connectivity are not defined in Lean, and neither is the inequality $\kappa \le \lambda$. The reader who formalises them will find that the definition of $\kappa$ needs the clause for a graph with one vertex that is written above, because the complete graphs are the one case where no set of vertices disconnects the graph.

### Notes and history

The inequality of the theorem is due to Whitney, from 1932, who introduced the two numbers. The decomposition of a graph into blocks is a classical tool in the study of networks and is described in `BoMu08` Chapter 5, and the tree of blocks and cut vertices of Exercise 4.1-4 is the form in which programs for finding blocks, the algorithms of Hopcroft and Tarjan from the 1970s that use one depth-first search, represent the result. TAOCP Section 2.3.4.2 uses the cuts and cycles of a graph as a basis for the study of networks.
