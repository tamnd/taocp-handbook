---
title: Free trees and the law of Kirchhoff
follows: "2.3.4.1"
nodes: [2.3.4.1-def-graph, 2.3.4.1-def-free-tree, Theorem 2.3.4.1A, 2.3.4.1-lem-leaf, 2.3.4.1-(1), 2.3.4.1-(3), 2.3.4.1-(4), 2.3.4.1-(5), 2.3.4.1-(6), 2.3.4.1-(7), Theorem 2.3.4.1K]
sources: [Knu97]
reads_with: []
requires: [C2.3, C1.3.3]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Free trees and the law of Kirchhoff

### Overview

A graph is a set of vertices with edges between pairs of them. A free tree is a connected graph without a cycle. Section 2.3.4.1 of TAOCP proves that a finite graph with $n$ vertices is a free tree exactly when it is connected and has $n - 1$ edges, or when it has no cycle and $n - 1$ edges, or when any two vertices have one simple path between them, or when it is connected and each edge is a bridge. The second part of the section turns a flow chart into a graph, takes a free tree in it, and shows that the counts of the arrows obey exactly $m - n + 1$ free choices when the chart has $n$ boxes and $m$ arrows. The section uses the trees of Section 2.3 only through the word tree, and the law of Kirchhoff of Section 1.3.3.

### The ideas

**A tree is a graph with no waste.** A connected graph needs at least $n - 1$ edges. A graph with no cycle has at most $n - 1$ edges. A free tree is the case where both are true. So the number $n - 1$ is the exact size, and a tree is the thinnest connected graph and the largest graph without a cycle.

**Each edge outside a tree closes one cycle.** Take a free tree $T$ in a connected graph $G$ and an edge $e$ of $G$ outside $T$. The tree has exactly one simple path between the two ends of $e$. This path and the edge $e$ form one cycle. This is the fundamental cycle of $e$. A connected graph of $n$ vertices and $m$ edges has $m - n + 1$ fundamental cycles.

**Flow around a cycle obeys the law.** In a flow chart, let $E_j$ be the number of times that the arrow $e_j$ is taken. The law of Kirchhoff says that at each box the counts in equal the counts out. A count of $+1$ around a cycle, with the sign $-1$ for an arrow taken against its direction, obeys the law. So does any sum of such cycles.

**A tree carries no flow.** A flow that obeys the law and is $0$ outside a free tree is $0$ everywhere. A leaf of the tree has only one edge, so the law at the leaf gives $0$ on this edge. Remove the leaf and repeat.

**The count of free choices.** The two facts together say: the counts on the edges outside the tree can be chosen freely, and then the counts on the edges of the tree follow. So the law of Kirchhoff has $m - n + 1$ free choices and one condition for the start, the count $E_0 = 1$ of the whole run.

### Definitions, results and proofs

**Definition C2.2.3.4.1.1 (graph, walk, path, cycle, TAOCP Section 2.3.4.1).** A graph is a set of vertices and a set of edges. Each edge joins two different vertices, and two vertices have at most one edge between them. A walk of length $r \ge 0$ from $V$ to $V'$ is a list $V_0 = V, V_1, \ldots, V_r = V'$ where $V_k$ and $V_{k+1}$ are joined by an edge for $0 \le k < r$. A path is a walk with all vertices different. A cycle is a walk with $V_0, \ldots, V_{r-1}$ different, $V_r = V_0$ and $r \ge 3$. A graph is connected if each two vertices have a walk between them.

Node: 2.3.4.1-def-graph · Lean: `SimpleGraph`, `SimpleGraph.Walk`, `SimpleGraph.Connected`, from Mathlib

*Explanation.* The condition $r \ge 3$ excludes the walk that goes along one edge and back. The condition that two vertices have at most one edge removes the double edges, which is the reason why the flow chart below needs a small repair when two arrows join the same two boxes.

*Example.* Take the graph $G$ with the six vertices $a, b, c, d, e, f$ and the seven edges $ab$, $bc$, $ac$, $cd$, $de$, $ef$, $df$. It is a triangle $abc$, a triangle $def$, and the edge $cd$ between them.

```text
   a           e
  / \         / \
 b---c-------d   f      (edges: ab bc ac cd de ef df; the second
                         triangle is d, e, f)
```

The walks of length $3$ from $a$ to $d$ are $(a, b, c, d)$ only, and it is a path. The paths from $a$ to $d$ are $(a, c, d)$ and $(a, b, c, d)$. The only cycles are $(a, b, c, a)$ and $(d, e, f, d)$, up to the choice of the start and the direction, as a search on all lists of distinct vertices shows. The graph is connected.

**Definition C2.2.3.4.1.2 (free tree).** A free tree is a connected graph with no cycle.

Node: 2.3.4.1-def-free-tree · Lean: `SimpleGraph.IsTree`, from Mathlib

*Explanation.* A free tree has no root and no order. The trees of Section 2.3 are free trees with a chosen root and an order of the children. Any vertex of a free tree can be the root, and then the result is an oriented tree (Section 2.3.4.2). The definition also allows an infinite graph, but the rest of the chapter is on finite graphs.

*Example.* Delete the edges $ac$ and $df$ from $G$. The graph with the edges $ab, bc, cd, de, ef$ is a path of six vertices, and it is a free tree. Delete $bc$ and $de$ instead. The edges $ab, ac, cd, ef, df$ also form a free tree. The graph $G$ has $3 \times 3 = 9$ free trees that use all six vertices, since each triangle loses one of its three edges and the edge $cd$ must stay. A search on all sets of five edges finds these $9$.

**Lemma C2.2.3.4.1.3 (a tree with an edge has a leaf, TAOCP Section 2.3.4.1).** A finite graph without cycles and with at least one edge has a vertex that is joined to exactly one other vertex.

Node: 2.3.4.1-lem-leaf · Lean: `SimpleGraph.IsAcyclic`, from Mathlib; the lemma itself not yet stated

*Explanation.* This vertex is a leaf. The lemma is the tool of the proof of Theorem A: remove a leaf and use induction. The book finds the leaf by walking until the walk stops. The handbook takes a longest path, which gives the same result with a shorter argument.

*Example.* The path $a, b, c, d, e, f$ has the leaves $a$ and $f$. The tree with the edges $ab, ac, cd, ef, df$ has the leaves $b$ and $e$, since $a$, $c$, $d$ and $f$ each have two edges.

*Proof.* Take a path $V_0, V_1, \ldots, V_k$ of the greatest length in the graph. Since there is an edge, $k \ge 1$. Let $W$ be a vertex joined to $V_0$, with $W \ne V_1$. If $W$ is not on the path, then $W, V_0, \ldots, V_k$ is a longer path, which contradicts the choice. If $W = V_i$ with $i \ge 2$, then $V_0, V_1, \ldots, V_i, V_0$ is a cycle, which is not possible. So $V_0$ is joined only to $V_1$. $\square$

**Theorem C2.2.3.4.1.4 (five conditions for a free tree, TAOCP Theorem 2.3.4.1A).** For a graph $G$ these conditions are equivalent. (a) $G$ is a free tree. (b) $G$ is connected, and the deletion of any edge gives a graph that is not connected. (c) For two different vertices there is exactly one simple path between them. If $G$ is finite with $n > 0$ vertices, these are also equivalent to: (d) $G$ has no cycle and has $n - 1$ edges. (e) $G$ is connected and has $n - 1$ edges.

Node: Theorem 2.3.4.1A · Lean: `SimpleGraph.isTree_iff_existsUnique_path`, `SimpleGraph.isTree_iff_isAcyclic_and_ncard_edgeSet_add_one_eq_card`, `SimpleGraph.isTree_iff_connected_and_card`, `SimpleGraph.isTree_iff_minimal_connected` and `SimpleGraph.isAcyclic_iff_forall_isBridge`, from Mathlib

*Explanation.* Each condition tells how to recognize a tree in a different way. Condition (e) is the cheapest to check by count, and (d) is the same by a search for a cycle. Condition (c) is the one that the proofs of trees on a computer use most: to go from one vertex to another there is no choice.

*Example.* Let $T$ be the graph on $\{1, \ldots, 5\}$ with the edges $12, 23, 24, 45$. The condition (e): it is connected and has $4 = 5 - 1$ edges. The condition (d): no cycle and $4$ edges. The condition (c): the path from $1$ to $5$ is $(1, 2, 4, 5)$ and no other path exists. The condition (b): delete $24$ and the vertices $4, 5$ are cut off from $1, 2, 3$. Now the graph $G$ of the first example has $6$ vertices and $7$ edges. It is connected, but $7 \ne 5$, so (e) fails. It also has two paths from $a$ to $d$, so (c) fails, and the deletion of $ab$ leaves it connected, so (b) fails. A program that tests the conditions (a), (d) and (e) on all graphs with up to $7$ vertices ($2^{21}$ graphs for $7$ vertices), and all five conditions on all graphs with up to $6$ vertices, finds no graph where they give different answers. For $n = 1, \ldots, 7$ the number of graphs on labeled vertices that satisfy them is $1, 1, 3, 16, 125, 1296, 16807$, which is $n^{n-2}$. (Section 2.3.4.4 proves this count.)

*Proof.* The handbook proves (a) $\Rightarrow$ (c) $\Rightarrow$ (b) $\Rightarrow$ (a), then (a) $\Rightarrow$ (d) $\Rightarrow$ (e) $\Rightarrow$ (a).

(a) $\Rightarrow$ (c). Let $G$ be a free tree and $V \ne V'$. There is a path, since $G$ is connected and a shortest walk is a path. Suppose that there are two different paths $P = (V_0, V_1, \ldots)$ and $P' = (V'_0, V'_1, \ldots)$ from $V$ to $V'$. Let $k$ be the first index with $V_k \ne V'_k$, so that $V_{k-1} = V'_{k-1}$. Let $i \ge k$ be the smallest index such that $V_i$ is the vertex $V'_j$ of $P'$ for some $j \ge k$. The index $i$ exists, since the last vertex $V'$ of $P$ is on $P'$. Then $V_{k-1}, V_k, \ldots, V_i = V'_j, V'_{j-1}, \ldots, V'_{k-1}$ is a closed walk. Its vertices are different, except the first and the last: the vertices $V_k, \ldots, V_{i-1}$ are not on $P'$ at an index of $k$ or more by the choice of $i$, and not before, since $P$ is a path. Its length is $(i - k + 1) + (j - k + 1)$. The length is not $2$: that would need $i = j = k$, so $V_k = V'_k$. So the length is at least $3$ and the walk is a cycle, which contradicts (a).

(c) $\Rightarrow$ (b). By (c) the graph is connected. Let $e = UW$ be an edge. The one-edge walk $(U, W)$ is a simple path from $U$ to $W$. If the graph without $e$ were connected, there would be a second simple path from $U$ to $W$, not using $e$. This contradicts (c). So the deletion of $e$ disconnects $G$.

(b) $\Rightarrow$ (a). Suppose that $G$ has a cycle. Delete one of its edges $UW$. The rest of the cycle is a walk from $U$ to $W$, so any walk that used $UW$ can use this walk instead. The graph stays connected, which contradicts (b).

(a) $\Rightarrow$ (d). Induction on $n$. For $n = 1$ the graph has no edge. Let $n > 1$. Since $G$ is connected it has an edge, and by the Lemma it has a leaf $L$ joined to $V$. Delete $L$ and its edge. The new graph $G'$ has no cycle. It is connected, since a path between two other vertices does not pass through $L$ (a vertex inside a path has two neighbors on it). By induction $G'$ has $n - 2$ edges, so $G$ has $n - 1$.

(d) $\Rightarrow$ (e). Induction on $n$. For $n = 1$ the graph is one vertex. For $n > 1$ it has $n - 1 \ge 1$ edges and no cycle, so it has a leaf $L$ joined to $V$. The graph $G'$ without $L$ has no cycle and $n - 2$ edges, so it is connected by induction. The vertex $L$ is joined to $V$ in $G'$, so $G$ is connected.

(e) $\Rightarrow$ (a). Suppose that $G$ is connected with $n - 1$ edges and has a cycle. Delete an edge of a cycle: the graph stays connected, as in (b) $\Rightarrow$ (a). Repeat while a cycle exists. The process ends, since the number of edges falls. It ends with a connected graph without a cycle and with fewer than $n - 1$ edges. This is a free tree, so by (a) $\Rightarrow$ (d) it has exactly $n - 1$ edges. This is a contradiction, so $G$ had no cycle at the start. $\square$

**Definition C2.2.3.4.1.5 (the law of Kirchhoff for a flow chart, TAOCP eq. 2.3.4.1(1)).** Let the arrows of a flow chart be $e_1, \ldots, e_m$ and let $E_j$ be the number of times that $e_j$ is taken in one run. At each box the sum of the $E_j$ of the arrows into the box is equal to the number of times that the box is performed, and this is the sum of the $E_j$ of the arrows out of the box.

Node: 2.3.4.1-(1) · Lean: not yet stated

*Explanation.* The law holds for each run, since each time the run enters a box it also leaves it. The Start box has no arrow into it, and the Stop box has none out of it. An extra arrow $e_0$ from Stop to Start repairs this. With $e_0$ the law holds in all boxes, and the run is a walk around a closed circuit once, so $E_0 = 1$. This is the condition (7) of the book.

*Example.* The flow chart of this chapter has six boxes: Start $S$, the four inner boxes $A$, $B$, $C$, $D$ and Stop $T$. The boxes $A$, $B$ and $D$ have two exits each, and $C$ has one. Its arrows are $e_1: S \to A$, $e_2: A \to B$, $e_3: A \to C$, $e_4: B \to D$, $e_5: C \to D$, $e_6: D \to A$, $e_7: D \to T$ and $e_8: B \to C$. No two arrows join the same two boxes. The arrow $e_0: T \to S$ closes the circuit.

```text
        e1        e2        e4        e7
   S ------> A ------> B ------> D ------> T
             |         |         ^  |
             | e3      | e8      |  | e6 (from D back to A)
             |         v         |  |
             +-------> C --------+
                           e5
```

In the picture the arrow $e_6$ goes from $D$ back to $A$, and $e_0$ goes from $T$ back to $S$. At the box $B$ the law reads $E_2 = E_4 + E_8$. At the box $C$ it reads $E_3 + E_8 = E_5$. At the box $A$ it reads $E_1 + E_6 = E_2 + E_3$.

**Definition C2.2.3.4.1.6 (the fundamental cycles, TAOCP eq. 2.3.4.1(3)).** Let $G$ be the connected graph of the chart with the arrow $e_0$, and let $T$ be a free tree that contains all vertices of $G$ and does not contain $e_0$. For each arrow $e_j$ outside $T$, the fundamental cycle $C_j$ is the arrow $e_j$ and the path in $T$ from the head of $e_j$ back to its tail. Write it as a sum of arrows, with $+$ for an arrow taken along its direction and $-$ for an arrow taken against it.

Node: 2.3.4.1-(3) · Lean: not yet stated

*Explanation.* The tree exists, since by (b) of Theorem A one can delete edges of a connected graph, one at a time, from a cycle, until none is left. The graph of a flow chart can lose $e_0$ first, since $e_0$ lies on a cycle (the run itself). The cycle $C_0$ of $e_0$ is a path from Start to Stop and the arrow $e_0$. The other cycles are the true cycles of the chart.

*Example.* Take $T = \{e_1, e_2, e_3, e_4, e_7\}$, the arrows $S \to A$, $A \to B$, $A \to C$, $B \to D$, $D \to T$. They join the six boxes with five edges and have no cycle, so $T$ is a free tree. The arrows outside it are $e_0$, $e_5$, $e_6$ and $e_8$. A program that follows the unique path in $T$ gets:

$$C_0 = e_0 + e_1 + e_2 + e_4 + e_7, \quad C_5 = e_5 + e_3 - e_2 - e_4,$$
$$C_6 = e_6 + e_2 + e_4, \quad C_8 = e_8 + e_2 - e_3.$$

For $C_5$: the arrow $e_5$ goes from $C$ to $D$. The path in $T$ from $D$ back to $C$ is $D, B, A, C$, which goes against $e_4$, against $e_2$ and along $e_3$. The chart has $n = 6$ boxes and $m = 8$ arrows, so $m - n + 1 = 3$ fundamental cycles $C_5, C_6, C_8$, and the fundamental path $C_0$ without $e_0$.

**Theorem C2.2.3.4.1.7 (the independent counts, TAOCP eqs. 2.3.4.1(4) and (5)).** Let the counts $E_j$ for $e_j$ outside $T$ be any real numbers $x_j$. Then there is exactly one solution of the law of Kirchhoff with $E_j = x_j$ for all $e_j$ outside $T$. It is $\sum_j x_j C_j$, where each cycle $C_j$ is seen as the flow that has $+1$ or $-1$ on its arrows.

Node: 2.3.4.1-(4) · Lean: not yet stated

*Explanation.* The existence is the fact that a flow around a cycle obeys the law, and that the law is linear. The uniqueness is the fact that a flow on a tree is zero. The two together give the form (5) of the book, that the values on $T$ depend on the free values on the other edges.

*Example.* Let $x_5 = 1$ and all other $x_j = 0$ except $x_0 = 1$. The solution is $C_0 + C_5 = e_0 + e_1 + e_7 + e_5 + e_3 + (e_2 - e_2) + (e_4 - e_4)$, that is $E_0 = E_1 = E_7 = E_5 = E_3 = 1$ and $E_2 = E_4 = E_6 = E_8 = 0$. This is the run $S, A, C, D, T$.

*Proof.* Existence. For a cycle, the travel enters each box of the cycle once and leaves it once. An arrow taken against its direction carries the flow $-1$, and $-1$ on an arrow out of a box counts as $+1$ into the box. So the net flow into each box equals the net flow out, and the law holds. The law is linear in $E$, so $\sum x_j C_j$ obeys it, and $E_j = x_j$ outside $T$, since the cycle $C_j$ is the only one that contains $e_j$. Uniqueness. Let $E$ and $E'$ be two solutions with the same values outside $T$. Their difference $D$ obeys the law and is $0$ outside $T$. Suppose that $D$ is not zero. The arrows of $T$ with $D \ne 0$ form a graph without a cycle, and it has an edge, so by the Lemma it has a leaf $L$. Exactly one arrow at the box $L$ has $D \ne 0$. The law at $L$ says that the sum of $D$ into $L$ equals the sum out of $L$, and only one of the two sums has a term that is not zero. So that term is $0$, which is a contradiction. $\square$

**Definition C2.2.3.4.1.8 (the solution in terms of the free counts, TAOCP eq. 2.3.4.1(6)).** For each arrow $e_t$ of the tree, $E_t$ is the sum of $\pm E_j$ over the cycles $C_j$ that contain $e_t$, with the sign of $e_t$ in $C_j$.

Node: 2.3.4.1-(6) · Lean: not yet stated

*Explanation.* The matrix of the coefficients is the transpose of the matrix of the fundamental cycles, which is the matrix that lists, for each cycle, its arrows with signs.

*Example.* From the cycles above:
$$E_1 = E_0, \quad E_7 = E_0, \quad E_2 = E_0 - E_5 + E_6 + E_8,$$
$$E_3 = E_5 - E_8, \quad E_4 = E_0 - E_5 + E_6.$$
Check at the box $B$: $E_2 = E_4 + E_8$. The right side is $E_0 - E_5 + E_6 + E_8$, and it equals the left side. Check at $C$: $E_3 + E_8 = E_5$, which is true by the formula for $E_3$. Check at $A$: $E_1 + E_6 = E_0 + E_6$ and $E_2 + E_3 = E_0 - E_5 + E_6 + E_8 + E_5 - E_8 = E_0 + E_6$. All three agree.

**Definition C2.2.3.4.1.9 (the start condition, TAOCP eq. 2.3.4.1(7)).** The run starts once and stops once, so $E_0 = 1$.

Node: 2.3.4.1-(7) · Lean: not yet stated

*Explanation.* With $E_0 = 1$ the fundamental path $C_0$ is in each solution once. The free counts left are $E_5, E_6, E_8$.

*Example.* With $E_0 = 1$ and $(E_5, E_6, E_8) = (0, 1, 0)$ the formulas give $E_1 = 1$, $E_2 = 2$, $E_3 = 0$, $E_4 = 2$, $E_7 = 1$. This is the run $S, A, B, D, A, B, D, T$: the arrow $e_6$ is taken once, and so $A \to B \to D$ is taken twice.

**Theorem C2.2.3.4.1.10 (Kirchhoff's law and the runs, TAOCP Theorem 2.3.4.1K).** Let a flow chart have $n$ boxes, Start and Stop included, and $m$ arrows. A choice of a free tree gives $m - n + 1$ fundamental cycles and one fundamental path from Start to Stop. The edge counts of each run from Start to Stop are the counts of the path taken once plus a unique multiple of each cycle. Conversely, a combination of the path and the cycles whose counts $E_j$ are nonnegative integers, and whose arrows with $E_j > 0$ form a connected graph that contains Start, is the count of some run.

Node: Theorem 2.3.4.1K · Lean: not yet stated

*Explanation.* The first half is the count of the free choices and follows from the previous theorem. The second half says that the law of Kirchhoff, together with nonnegative integer counts and connectedness, tells exactly which count vectors are possible. It is also the reason that the law of Kirchhoff alone is not the whole truth: it allows counts that no run has.

*Example.* In the chart above, take $(E_5, E_6, E_8) = (0, 0, 1)$. Then $E_3 = E_5 - E_8 = -1 < 0$. Each entry into $C$ leaves by $e_5$, so each run has $E_5 = E_3 + E_8 \ge E_8$, and no run takes $e_8$ more often than $e_5$. Now take $(E_5, E_6, E_8) = (2, 1, 1)$, where the formulas give $E_1 = 1$, $E_2 = 1$, $E_3 = 1$, $E_4 = 0$, $E_5 = 2$, $E_6 = 1$, $E_7 = 1$, $E_8 = 1$. All are nonnegative, and the walk $S, A, C, D, A, B, C, D, T$ has these counts: $e_1$ once, $e_3$ once, $e_5$ twice, $e_6$ once, $e_2$ once, $e_8$ once, $e_7$ once, and $e_4$ never. A program that lists all runs of at most $16$ arrows finds $39$ different count vectors. All of them agree with the formulas. A program that tries all $5^3 = 125$ choices $(E_5, E_6, E_8)$ in $\{-1, \ldots, 3\}^3$ finds that $29$ of them have nonnegative counts, that for each of these a run exists, and that for the other ones none exists.

The condition of connection matters in a second chart: $S \to A$, $A \to B$, $A \to T$, $B \to C$, $C \to B$, $B \to T$. The counts $E = (1, 0, 1, 1, 1, 0)$ for these six arrows are nonnegative and obey the law at each box, with $e_0$ added. The cycle $B \to C \to B$ is taken once, but no run reaches $B$, so there is no run with these counts. The arrows with a positive count are $e_1, e_3, e_4, e_5$ and they do not form a connected graph that contains Start and the cycle.

*Proof.* The first half. Choose the tree $T$ without $e_0$ as in the explanation of the fundamental cycles. A run, with the arrow $e_0$ added, has counts that obey the law and have $E_0 = 1$. By the previous theorem the counts are $C_0 + \sum x_j C_j$ with $x_j = E_j$. The number of cycles is the number of arrows outside $T$ other than $e_0$: the graph with $e_0$ has $m + 1$ edges and $n$ vertices, a tree has $n - 1$ edges by (d), so $m + 1 - (n - 1) - 1 = m - n + 1$. The second half. The arrows with their counts form a directed multigraph. The law says that the number of arrows into each box equals the number out of it, and the connected condition says that one component holds all of them. A directed multigraph of this kind has a closed walk that uses each arrow as many times as its count. This is Euler's theorem for directed graphs, and Section 2.3.4.2 proves it. Remove $e_0$ from this closed walk and a run remains. $\square$

### Algorithms and programs

The section has no numbered algorithm. This block gives the use of Algorithm 2.3.3E that exercise 2.3.4.1-6 asks for.

**Algorithm C2.2.3.4.1.11 (a free tree inside a graph, after TAOCP exercise 2.3.4.1-6).** The input is a graph with vertices $1, \ldots, n$ and an ordered list of edges. The output is a set of $n - 1$ edges that join all the vertices without a cycle, or the report that the graph is not connected.

Node: none · Lean: not yet stated

*The idea.* Read the edges one after the other. Keep an edge when its ends are in different classes of the equivalence algorithm of Section 2.3.3, and then join the classes. Drop the edge otherwise, since it would close a cycle.

*The steps.*

```text
PARENT[v] := 0 for all v;  T := empty list
for each edge (a, b) in order:
    r := root of a;  s := root of b       (walk up PARENT)
    if r != s: PARENT[r] := s;  add (a, b) to T
if the list T has n - 1 edges: report T else report: not connected
```

*Invariant.* After each edge, the list $T$ is a free tree on each class (a forest), and the classes are the connected parts of the graph made of the edges read so far.

*Proof.* Each kept edge joins two classes, so it makes no cycle, and the number of classes falls by $1$. The dropped edge has both ends in one class, which is already connected by $T$. At the end, a connected graph has one class and $T$ has $n - 1$ edges, by (e) of Theorem A it is a free tree. If the graph is not connected, the classes are more than one and $T$ has fewer than $n - 1$ edges. $\square$

*Run.* Number the boxes of the flow chart $S = 1$, $A = 2$, $B = 3$, $C = 4$, $D = 5$, $T = 6$, and read the arrows $e_1, \ldots, e_8$ as edges $(1,2)$, $(2,3)$, $(2,4)$, $(3,5)$, $(4,5)$, $(5,2)$, $(5,6)$, $(3,4)$.

| edge | roots found | steps | action | PARENT$[1..6]$ |
|---|---|---|---|---|
| $e_1$ $(1,2)$ | 1, 2 | 0 | keep | 2 0 0 0 0 0 |
| $e_2$ $(2,3)$ | 2, 3 | 0 | keep | 2 3 0 0 0 0 |
| $e_3$ $(2,4)$ | 3, 4 | 1 | keep | 2 3 4 0 0 0 |
| $e_4$ $(3,5)$ | 4, 5 | 1 | keep | 2 3 4 5 0 0 |
| $e_5$ $(4,5)$ | 5, 5 | 1 | drop | 2 3 4 5 0 0 |
| $e_6$ $(5,2)$ | 5, 5 | 3 | drop | 2 3 4 5 0 0 |
| $e_7$ $(5,6)$ | 5, 6 | 0 | keep | 2 3 4 5 6 0 |
| $e_8$ $(3,4)$ | 6, 6 | 5 | drop | 2 3 4 5 6 0 |

The kept edges are $e_1, e_2, e_3, e_4, e_7$, which is the tree $T$ of the example above. The dropped edges are $e_5, e_6, e_8$, which are the three edges outside the tree, one for each fundamental cycle.

*Cost.* The cost is the cost of Algorithm 2.3.3E, one walk of two roots for each edge. The worst case is of the order of $n$ steps for an edge, as shown in Section 2.3.3.

### The exercises

The table has the 13 exercises of Section 2.3.4.1. The Kind column is the kind that X1 gives to its solution.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.3.4.1-1 | 14 |  | K3 | not yet stated | X1, Exercise 2.3.4.1-1 |
| 2.3.4.1-2 | 20 | M | K1 | not yet stated | X1, Exercise 2.3.4.1-2 |
| 2.3.4.1-3 | 15 |  | K3 | not yet stated | X1, Exercise 2.3.4.1-3 |
| 2.3.4.1-4 | 20 | M ▶ | K1 | not yet stated | X1, Exercise 2.3.4.1-4 |
| 2.3.4.1-5 | 20 |  | K3 | not yet stated | X1, Exercise 2.3.4.1-5 |
| 2.3.4.1-6 | 27 | M ▶ | K5 | not yet stated | X1, Exercise 2.3.4.1-6 |
| 2.3.4.1-7 | 22 |  | K3 | not yet stated | X1, Exercise 2.3.4.1-7 |
| 2.3.4.1-8 | 25 | M ▶ | K1 | not yet stated | X1, Exercise 2.3.4.1-8 |
| 2.3.4.1-9 | 22 | M | K1 | not yet stated | X1, Exercise 2.3.4.1-9 |
| 2.3.4.1-10 | 16 |  | K1 | not yet stated | X1, Exercise 2.3.4.1-10 |
| 2.3.4.1-11 | 27 | M | K1 | not yet stated | X1, Exercise 2.3.4.1-11 |
| 2.3.4.1-12 | 29 | ▶ | K5 | not yet stated | X1, Exercise 2.3.4.1-12 |
| 2.3.4.1-13 | 24 | M | K1 | not yet stated | X1, Exercise 2.3.4.1-13 |

Exercises 1 to 4 are on the definitions: the cycles of a small graph, the equivalence of walks and paths, a run that is equivalent to a combination of cycles, and the flow on a tree. Do 2 and 4 first, since the proofs above use them. Exercises 5 and 7 apply the construction to the charts of the book. Exercise 6 is the free tree of the algorithm above, and exercise 12 asks for a fast form of the tree of minimum cost of exercise 11. Exercise 8 builds the chart whose arrows are the boxes, and 9 removes the split of double arrows. Exercises 10 and 13 are on wires and on permutations generated by transpositions, with the count $n - 1$ again.

### Lean

The repository tamnd/taocp-lean has no declaration for Chapter 2. Mathlib has the free tree. `SimpleGraph.IsTree` is a connected graph without a cycle. The lemma `SimpleGraph.isTree_iff_existsUnique_path` gives (c), `SimpleGraph.isTree_iff_isAcyclic_and_ncard_edgeSet_add_one_eq_card` gives (d), `SimpleGraph.isTree_iff_connected_and_card` gives (e), `SimpleGraph.isTree_iff_minimal_connected` is (b) in the form of a minimal connected graph, and `SimpleGraph.isAcyclic_iff_forall_isBridge` says that a graph is acyclic exactly when each of its edges is a bridge. The theorem of Kirchhoff has no Lean statement. A model would take a directed graph on a finite set, a function from the arrows to the integers, and the sum condition at each vertex.

### Notes and history

The book cites the second law of Kirchhoff for circuits (Annalen der Physik und Chemie 64, 1845, pages 497 to 514), the sum of the voltage drops around a fundamental cycle, and notes that this law does not apply to flow charts. The extra condition of Theorem K is the condition of nonnegative integers and connection. The book cites Prim (Bell System Technical Journal 36, 1957) for the method of minimum cost in exercise 11. It also points to the use of these ideas in software that measures programs, by Ball and Larus (ACM Transactions on Programming Languages and Systems 16, 1994). The handbook takes a longest path to find a leaf, and proves Theorem A in the order (a), (c), (b), then (d), (e).
