---
title: Spanning trees and greedy algorithms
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
## Spanning trees and greedy algorithms

### Statement

A connected network with no road to spare is a tree on all the vertices. A spanning tree of a graph is a tree that uses all vertices and some of the edges. A graph has a spanning tree exactly when it is connected, and a connected graph usually has many. How are they related, how many are there, and which one is cheapest? The answers are an exchange of one edge, a recurrence that deletes or contracts an edge, and two greedy methods. In this section a graph may have parallel edges, because contraction creates them. A loop lies in no tree.

**Definition P8.2.19 (spanning tree).** A *spanning tree* of a graph $G$ is a subgraph of $G$ that has all vertices of $G$ and is a tree. The number of spanning trees of $G$ is $\tau(G)$. Two spanning trees are different when their edge sets are different, so parallel edges give different trees.

Lean: the spanning tree is not defined in Mathlib in this form. Mathlib has `SimpleGraph.IsTree` for the tree itself.

**Example P8.2.20.** The cycle $C_4$ with the vertices $1, 2, 3, 4$ has $4$ spanning trees, one for each deleted edge. The graph $D = K_4 - \{34\}$ has the edges $12, 13, 14, 23, 24$. A spanning tree has $3$ edges, so it is a $3$-subset of the $5$ edges, and the only subsets that are not trees are the two triangles $\{12, 13, 23\}$ and $\{12, 14, 24\}$. So $\tau(D) = \binom{5}{3} - 2 = 8$.

**Example P8.2.21.** The star $K_{1,4}$ has one spanning tree, itself. A tree has $\tau = 1$. A disconnected graph has no spanning tree, and $\tau = 0$.

When does a spanning tree exist, and which edges must it use or avoid?

**Proposition P8.2.22 (existence).** A graph has a spanning tree if and only if it is connected. In a connected graph an edge lies in all spanning trees if and only if it is a bridge, and in no spanning tree if and only if it is a loop.

Lean: Mathlib `SimpleGraph.Connected` and `SimpleGraph.IsTree`; the statement itself is not in Mathlib in this form.

*Proof.* A spanning tree reaches every vertex and is connected, so $G$ is connected. Conversely, if $G$ is connected, delete edges of cycles one at a time as in the proof of Theorem P8.2.7, until no cycle is left. The result is a spanning tree. A bridge lies in each spanning tree: without it the vertices of the two sides of the bridge could not be connected. If $e$ is not a bridge, then $G - e$ is connected, and a spanning tree of $G - e$ is a spanning tree of $G$ that avoids $e$. If $e$ is not a loop, then $G / e$ is connected, it has a spanning tree $S$, and $S + e$ is a spanning tree of $G$ that contains $e$, as the proof of Theorem P8.2.28 shows. A loop is a cycle, so it lies in no tree. $\square$

**Example P8.2.23.** In the tree $T$ of Section 2.1 each of the seven edges is a bridge, and $T$ is its only spanning tree. In the graph that consists of a triangle $123$ and a pendant edge $34$ the edge $34$ is in all three spanning trees, and each of $12, 23, 13$ is in two.

**Example P8.2.24.** In $C_4$ no edge is a bridge, and each of the four edges lies in $3$ of the $4$ spanning trees.

Two spanning trees of one graph can be turned into each other one edge at a time.

**Theorem P8.2.25 (exchange).** Let $T$ and $T'$ be spanning trees of $G$ and let $e$ be an edge of $T$ that is not in $T'$. Then there is an edge $f$ of $T'$ that is not in $T$ such that $T - e + f$ is a spanning tree.

Lean: not yet stated in Mathlib.

*Proof.* Removing $e$ cuts $T$ in two, and $T'$ must cross the cut. Since $e$ is a bridge of $T$, the graph $T - e$ has two components $A$ and $B$. The tree $T'$ is connected and has vertices in both $A$ and $B$, so it has an edge $f$ with one end in $A$ and one in $B$. The only edge of $T$ between $A$ and $B$ is $e$, and $f \ne e$ since $e \notin T'$. So $f \notin T$. The graph $T - e + f$ is connected, since $f$ joins the two components, and it has $n - 1$ edges. By Theorem P8.2.7 it is a tree. $\square$

**Example P8.2.26.** In $C_4$ take $T = \{12, 23, 34\}$ and $T' = \{23, 34, 41\}$. The edge $12$ is in $T$ and not in $T'$, and $41$ is the only edge of $T'$ not in $T$. Then $T - 12 + 41 = T'$.

**Example P8.2.27.** The edge $f$ of the theorem need not be unique. In $D$ take $T = \{12, 13, 14\}$ and $T' = \{13, 23, 24\}$ and $e = 12$. The graph $T - 12$ has the components $\{1, 3, 4\}$ and $\{2\}$. The edges of $T'$ between them are $23$ and $24$. Both are not in $T$, and both work: $\{13, 14, 23\}$ and $\{13, 14, 24\}$ are trees.

To count trees, fix one edge and split them by whether they contain it; the count becomes two counts in smaller graphs.

**Theorem P8.2.28 (deletion and contraction).** Let $e$ be an edge of $G$ that is not a loop. The graph $G / e$ is obtained by joining the ends of $e$ into one vertex, deleting $e$, and deleting each loop that this creates, with the other edges kept. Then $\tau(G) = \tau(G - e) + \tau(G / e)$.

Lean: not yet stated in Mathlib.

*Proof.* Split the spanning trees by whether they contain $e$. Those that do not are exactly the spanning trees of $G - e$. It remains to match the trees that contain $e$ with the spanning trees of $G / e$.

Let $T$ be a spanning tree of $G$ with $e \in T$. Then $T - e$ has no cycle and no edge of $T - e$ becomes a loop in $G / e$, since that would give a cycle with $e$. So $T - e$ is a subgraph of $G / e$ with $n - 2$ edges. It is connected in $G / e$, since two vertices have a path in $T$, and the path maps to a walk. By Theorem P8.2.7 it is a spanning tree of $G / e$ on its $n - 1$ vertices.

Conversely, let $S$ be a spanning tree of $G / e$. Then $S + e$ is a subgraph of $G$ with $n - 1$ edges. It is connected: a path of $S$ that passes the merged vertex enters and leaves it by edges that in $G$ end at the two ends of $e$, and $e$ joins them. So $S + e$ is a spanning tree of $G$ that contains $e$. The two maps are inverse to each other. $\square$

**Example P8.2.29.** For $C_4$ with $e = 12$: $C_4 - e$ is a path with $\tau = 1$, and $C_4 / e$ is a triangle with $\tau = 3$. So $\tau(C_4) = 4$.

**Example P8.2.30.** For $K_4$ with $e = 34$: $K_4 - e = D$ has $\tau = 8$, and $K_4 / e$ has the vertices $1, 2, w$ with the edge $12$ and the double edges $1w$ and $2w$. A spanning tree has $2$ of these $5$ edges. The pairs that are not trees are the two pairs of parallel edges, so $\tau(K_4 / e) = \binom{5}{2} - 2 = 8$. So $\tau(K_4) = 16$.

### Proof

Now let each edge carry a number, its weight. The weight of a subgraph is the sum of the weights of its edges. A *minimum spanning tree* is a spanning tree of least weight. Both greedy algorithms below rest on one lemma: a lightest edge leaving a set of vertices can safely be added.

**Lemma P8.2.31 (the cut lemma).** Let $G$ be connected with edge weights. Let $F$ be a set of edges that lies in some minimum spanning tree. Let $S$ be a set of vertices such that no edge of $F$ has exactly one end in $S$, and let $e$ be an edge of least weight among the edges with exactly one end in $S$. Then $F \cup \{e\}$ lies in some minimum spanning tree.

Lean: not yet stated in Mathlib.

*Proof.* The idea is to swap $e$ into a minimum spanning tree that lacks it, at no extra cost. Let $T$ be a minimum spanning tree with $F \subseteq T$. If $e \in T$ the claim holds. Otherwise $T + e$ has a cycle $Z$ through $e$. The cycle crosses between $S$ and its complement at $e$, so it crosses at a second edge $f$, and $f \in T$. Since $f$ crosses, $f \notin F$, and $w(f) \ge w(e)$ by the choice of $e$. The graph $T - f + e$ is a spanning tree, as in the exchange theorem, and its weight is $w(T) - w(f) + w(e) \le w(T)$. So it is a minimum spanning tree, and it contains $F \cup \{e\}$. $\square$

**Example P8.2.32.** Let $G$ be a triangle with $w(12) = 1$, $w(23) = 2$, $w(13) = 3$. Take $F = \emptyset$ and $S = \{1\}$. The edges that leave $S$ are $12$ and $13$, and the lightest is $12$. So $12$ lies in a minimum spanning tree, and indeed $\{12, 23\}$ with weight $3$ is the only one.

**Example P8.2.33.** In the same triangle take $F = \{12\}$ and $S = \{1, 2\}$. The edges that leave $S$ are $23$ and $13$, and $23$ is the lighter, so $\{12, 23\}$ lies in a minimum spanning tree. The hypothesis on $F$ matters: with $F = \{13\}$ and $S = \{1, 2\}$ the lightest leaving edge is $23$ again, but $F$ has an edge leaving $S$, and $\{13, 23\}$ of weight $5$ is not minimum.

The graph $W$ below is the example for the two algorithms. It has $6$ vertices and $9$ edges with distinct weights.

| edge | 13 | 34 | 12 | 23 | 46 | 45 | 35 | 56 | 24 |
|---|---|---|---|---|---|---|---|---|---|
| weight | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |

Listing the spanning trees of $W$ gives $55$ of them. The least weight is $22$, reached by one tree only.

Kruskal's algorithm considers the edges from the lightest on and keeps each edge that does not close a cycle.

**Algorithm K (Kruskal).** Input: a connected graph with weights. Output: a minimum spanning tree $F$.

K1. Sort the edges by weight, lightest first. Put $F = \emptyset$.

K2. For each edge $uv$ in this order: if $u$ and $v$ are in different components of $(V, F)$, add $uv$ to $F$.

K3. Stop when $F$ has $n - 1$ edges, or when no edge is left.

The proof of correctness keeps the invariant that $F$ lies in some minimum spanning tree. At the start $F = \emptyset$ and the invariant holds. Suppose the edge $e = uv$ is added. Let $S$ be the vertex set of the component of $(V, F)$ that contains $u$. No edge of $F$ leaves $S$. Each edge that leaves $S$ and was seen before $e$ was rejected, which means that its ends were in one component at the time, and components only grow, so it does not leave $S$ now. So all edges that leave $S$ are $e$ or come later in the order, and $e$ has the least weight among them. By the cut lemma the invariant holds after the step. At the end $F$ has no cycle and connects the graph, since a rejected edge has its ends in one component, so $F$ is a spanning tree in a minimum spanning tree, hence equal to it. $\square$

As for the cost, the sort takes $O(m \log m)$ steps. The test in K2 asks whether $u$ and $v$ have the same label in a table of component labels. With the standard union-find structure the $m$ tests and the $n - 1$ merges take $O(m \log n)$ steps in total. So the cost is $O(m \log m)$.

**Example P8.2.34.** On $W$, Algorithm K rejects only the edge $23$, whose ends $2$ and $3$ were joined by the edges $12$ and $13$ two steps earlier.

| step | edge | weight | action | components after |
|---|---|---|---|---|
| 1 | 13 | 2 | add | {1,3} {2} {4} {5} {6} |
| 2 | 34 | 3 | add | {1,3,4} {2} {5} {6} |
| 3 | 12 | 4 | add | {1,2,3,4} {5} {6} |
| 4 | 23 | 5 | reject, 2 and 3 in one component | same |
| 5 | 46 | 6 | add | {1,2,3,4,6} {5} |
| 6 | 45 | 7 | add | {1,2,3,4,5,6} |

Five edges are added, so the algorithm stops. The tree is $\{13, 34, 12, 46, 45\}$ with weight $2 + 3 + 4 + 6 + 7 = 22$.

Prim's algorithm grows one tree instead, from a start vertex, and always takes the lightest edge that leaves it.

**Algorithm P (Prim).** Input: a connected graph with weights and a start vertex $r$. Output: a minimum spanning tree.

P1. Put $S = \{r\}$ and $F = \emptyset$.

P2. While $S$ is not the set of all vertices: choose an edge of least weight with exactly one end in $S$, add it to $F$, and add its new end to $S$.

Here too the invariant is that $F$ lies in a minimum spanning tree, and no edge of $F$ leaves $S$, because $F$ is a tree on $S$. Each step is an instance of the cut lemma. At the end $F$ has $n - 1$ edges and is connected, so it is a spanning tree. $\square$

The cost lies in finding the lightest leaving edge. A naive search takes $O(m)$ steps and is repeated $n - 1$ times. If the best known edge to each vertex outside $S$ is kept in a table, each step takes $O(n)$ steps to scan the table and $O(\deg)$ to update it, so the total is $O(n^2)$. With a priority queue the total is $O(m \log n)$.

**Example P8.2.35.** On $W$ with $r = 1$, Algorithm P grows the tree one vertex at a time.

| step | $S$ | leaving edges with weights | chosen |
|---|---|---|---|
| 1 | {1} | 12:4, 13:2 | 13 |
| 2 | {1,3} | 12:4, 23:5, 34:3, 35:8 | 34 |
| 3 | {1,3,4} | 12:4, 23:5, 24:10, 35:8, 45:7, 46:6 | 12 |
| 4 | {1,2,3,4} | 35:8, 45:7, 46:6 | 46 |
| 5 | {1,2,3,4,6} | 35:8, 45:7, 56:9 | 45 |

The result is the same tree of weight $22$. The edges are added in a different order, but the tree is the same, as Example P8.2.36 explains.

### Examples

**Example P8.2.36.** If the edge weights are all different, the minimum spanning tree is unique; Exercise 2.2-5 asks for the proof. In $W$ the list of all $55$ trees shows that the tree of weight $22$ is the only one, and the next best trees have weight $23$.

**Example P8.2.37.** Equal weights break uniqueness. In a triangle with three edges of weight $1$ each of the three spanning trees is minimum. Algorithm K returns the one that depends on the sort order of equal edges, and the proof of correctness holds for any order.

A spanning tree also organises the cycles of the graph, since each edge outside the tree closes one cycle.

**Definition P8.2.38 (fundamental cycle).** Let $T$ be a spanning tree of a connected graph $G$ and let $e$ be an edge of $G$ that is not in $T$. The graph $T + e$ is connected with $n$ edges, so by Exercise 2.1-8 it has exactly one cycle. This is the *fundamental cycle* of $e$ with respect to $T$. It consists of $e$ and the path of $T$ between the ends of $e$. The graph $G$ has $m - n + 1$ fundamental cycles for $T$.

Lean: not yet defined in Mathlib.

**Example P8.2.39.** In $C_4$ with $T = \{12, 23, 34\}$ the only edge outside $T$ is $41$, and its fundamental cycle is the whole cycle $1, 2, 3, 4$. Here $m - n + 1 = 1$.

**Example P8.2.40.** In $D$ with $T = \{12, 13, 14\}$ the edges outside $T$ are $23$ and $24$. The fundamental cycle of $23$ is the triangle $2, 3, 1$, and that of $24$ is the triangle $2, 4, 1$. Here $m - n + 1 = 5 - 4 + 1 = 2$.

### Exercises

Exercises 1, 2 and 8 count spanning trees by hand, by a formula and by Theorem P8.2.28. Exercises 3 and 4 run the two algorithms on one weighted graph, and Exercises 5 to 7 prove further facts about minimum spanning trees and exchanges.

1. [10] Count the spanning trees of the graph $H$ with the vertices $1, \dots, 5$ and the edges $12, 23, 34, 41, 15, 25$ (a square with a roof on the edge $12$).
2. [M22] Let $\theta(a, b, c)$ be the graph made of three paths with $a$, $b$ and $c$ edges between two vertices $u$ and $v$, the paths having no other vertex in common. Show that $\tau(\theta(a, b, c)) = ab + bc + ca$. Which $\theta$ is the graph $H$ of Exercise 1?
3. [10] Run Algorithm K on $K_4$ with the weights $w(12) = 3$, $w(13) = 1$, $w(14) = 4$, $w(23) = 2$, $w(24) = 5$, $w(34) = 6$. Give the table and the weight.
4. [M22] Run Algorithm P on the weighted $K_4$ of Exercise 3 with $r = 4$. Is the tree the same as in Exercise 3?
5. [M25] Show that if all edge weights are different, the minimum spanning tree is unique.
6. [M25] A spanning tree is a *bottleneck tree* if the largest edge weight in it is as small as possible among spanning trees. Show that each minimum spanning tree is a bottleneck tree.
7. [M25] Let the *tree graph* of $G$ have the spanning trees of $G$ as vertices, with two of them adjacent when their edge sets differ in one edge, that is $T' = T - e + f$. Show that the tree graph is connected.
8. [M22] Use the recurrence of Theorem P8.2.28 to compute $\tau$ of the graph $H$ of Exercise 1, and compare with the count by the other method.

### Lean

Mathlib defines trees and proves their equivalent forms, which suffices to state that a connected graph has a spanning tree. The exchange theorem, the cut lemma and the correctness of the two algorithms are not proved there.

### Notes and history

Borůvka gave the first algorithm for the minimum spanning tree in 1926, in a paper about an electric network in Moravia. Jarník described the method that is now called after Prim in 1930, and Kruskal and Prim published their methods in 1956 and 1957. The cut lemma is the common reason why the greedy methods work. TAOCP Section 2.3.4.1 treats spanning trees and fundamental cycles. `BoMu08` Chapter 4 treats spanning trees and the minimum spanning tree.
