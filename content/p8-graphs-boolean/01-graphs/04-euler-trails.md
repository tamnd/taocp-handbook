---
title: Euler trails and circuits
follows: "2.3.4"
sources: [BoMu08, Knu97]
reads_with: [BoMu08:3]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Euler trails and circuits

### Statement

Can the edges of a graph be traced in one pass, each exactly once? This is the oldest question of graph theory, and Euler answered it with a test on the degrees alone. Here a graph may have loops and parallel edges, so a walk is a list $v_0, e_1, v_1, \dots, e_k, v_k$ in which the edge $e_i$ has the ends $v_{i-1}$ and $v_i$. A *trail* is a walk in which no edge occurs twice. The results of Sections 1.1 and 1.3 on trails carry over to this form with the same proofs.

**Definition P8.1.85 (Euler trail, Euler circuit).** An *Euler trail* of a graph $G$ is a trail that contains each edge of $G$ exactly once. An *Euler circuit* is a closed Euler trail. A graph with an Euler circuit is *Eulerian*.

Lean: `SimpleGraph.Walk.IsEulerian` for simple graphs (defined in Mathlib).

**Example P8.1.86.** The graph $K_{2,3}$ with the parts $\{a_1, a_2\}$ and $\{b_1, b_2, b_3\}$ has the Euler trail $a_1, b_1, a_2, b_2, a_1, b_3, a_2$. It uses the six edges $a_1b_1, b_1a_2, a_2b_2, b_2a_1, a_1b_3, b_3a_2$, each once. The trail is not closed.

**Example P8.1.87.** The triangle has the Euler circuit $1, 2, 3, 1$, and the cycle $C_n$ has the Euler circuit that goes once around. The path $P_3$ has the Euler trail $1, 2, 3$ and no Euler circuit.

Which graphs have an Euler trail? A closed trail enters each vertex as often as it leaves it, so every degree is even; Euler's theorem says that this is also enough once the edges lie in one component.

**Theorem P8.1.88 (Euler).** Let $G$ be a graph with at least one edge such that all edges lie in one component. Then:

1. $G$ has an Euler circuit if and only if every vertex has even degree.
2. $G$ has an Euler trail that is not closed if and only if exactly two vertices have odd degree. The trail then starts at one of them and ends at the other.

Lean: `SimpleGraph.Walk.IsEulerian.even_degree_iff` and `SimpleGraph.Walk.IsEulerian.card_odd_degree` give the necessary conditions for a simple graph (proved in Mathlib). The sufficiency is not in Mathlib in the form of this theorem.

*Proof.* The proof has three parts. Necessity is a count of edge-ends along a trail, sufficiency in the first claim uses a longest trail, and the second claim reduces to the first by adding an edge.

Necessity. Let $T = v_0, e_1, \dots, e_k, v_k$ be an Euler trail. Each occurrence $e_i$ has an end at $v_{i-1}$ and an end at $v_i$, and since $T$ uses each edge once, every edge-end of $G$ is counted exactly once in this way. A position $j$ with $0 < j < k$ takes the two edge-ends of $e_j$ and $e_{j+1}$ at $v_j$. The positions $0$ and $k$ take one edge-end each. So for each vertex $x$, $d(x) = 2 \cdot \#\{0 < j < k : v_j = x\} + [x = v_0] + [x = v_k]$. If $T$ is closed, $v_0 = v_k$ and the last two terms are $2$ at $v_0$ and $0$ elsewhere, so each degree is even. If $T$ is not closed, the last two terms are $1$ at each of $v_0$ and $v_k$ and $0$ elsewhere, so exactly these two vertices have odd degree.

Sufficiency in the first claim. A trail of greatest length cannot stop early, because an unused edge would extend it; this is the idea, and it is used twice. Let all degrees be even, and among the trails of $G$ take a trail $T$ of the greatest length, from $u$ to $w$. It has at least one edge, since $G$ has an edge.

First, $T$ is closed. Suppose $u \ne w$. By the count of the necessity part, the number of edge-ends of $T$ at $w$ is odd, and $d(w)$ is even, so some edge $f$ at $w$ is not in $T$. Then $T$ followed by $f$ is a longer trail, which is a contradiction. So $u = w$.

Second, $T$ uses all edges. Suppose some edge is not in $T$. Let $S$ be the set of vertices on $T$. If no unused edge has an end in $S$, take an edge $g$ of $T$ and an unused edge $e$. The ends of $g$ and $e$ are in one component, so a walk from an end of $g$ to an end of $e$ exists. If all its edges are in $T$, it ends at an end of $e$ that lies in $S$, which contradicts the assumption. Otherwise follow it until the first edge that is not in $T$. Its first end is reached by edges of $T$, or it is the start, so it lies in $S$. This contradicts the assumption as well. So there is an unused edge $e$ with an end $x \in S$. The trail $T$ is closed, so it can be rotated to start and end at $x$, a closed trail $T'$ of the same length. Then $T'$ followed by $e$ is longer than $T$, a contradiction. So $T$ uses all edges, and it is an Euler circuit.

The second claim. Adding one edge reduces it to the first. Let $u$ and $v$ be the two vertices of odd degree. Add a new edge $f$ with the ends $u$ and $v$. In $G + f$ all degrees are even and all edges lie in one component, so $G + f$ has an Euler circuit by the first claim. The edge $f$ occurs once in it. Cut the circuit at $f$: the part that follows $f$ is a trail that starts at one end of $f$, ends at the other end, and contains each edge of $G$ once. It is an Euler trail of $G$ from $u$ to $v$ or from $v$ to $u$. It is not closed, since $u \ne v$. $\square$

**Example P8.1.89.** The graph $K_5$ has all degrees $4$, so it has Euler circuits. Counted as cyclic lists of edges, with a list and its reverse counted as one circuit, they number $132$.

**Example P8.1.90.** The graph of Königsberg, in the form of a multigraph with the four land areas $A, B, C, D$ and the seven bridges $AB, AB, AC, AC, AD, BD, CD$, has the degrees $d(A) = 5$, $d(B) = d(C) = d(D) = 3$. Four vertices have odd degree, so it has no Euler trail, closed or not.

The multigraph has the following table of edges.

| pair | number of edges |
|---|---|
| $AB$ | 2 |
| $AC$ | 2 |
| $AD$ | 1 |
| $BD$ | 1 |
| $CD$ | 1 |

The same theorem says how a graph with all degrees even is built from cycles.

**Corollary P8.1.91 (cycle decomposition).** If every vertex of a graph has even degree, the edges split into edge-disjoint closed trails, and in a simple graph into edge-disjoint cycles. So each edge lies on a cycle.

Lean: not yet stated in Mathlib.

*Proof.* Apply the theorem to each component that has an edge: each has an Euler circuit, a closed trail. For a simple graph, split a closed trail at a repeated vertex into two shorter closed trails, as in the lemma on odd closed walks of Section 1.3, until no vertex repeats. A closed trail of a simple graph has length at least $3$, since it has no loop and uses no edge twice, so a closed trail with distinct vertices is a cycle. $\square$

**Example P8.1.92.** The graph $B$ with the edges $12, 13, 23, 34, 35, 45, 15, 16, 56$ has the degrees $4, 2, 4, 2, 4, 2$. It splits into the cycles $1, 2, 3, 1$ and $3, 4, 5, 3$ and $1, 5, 6, 1$.

The graph $B$ has the following table of neighbours.

| vertex | neighbours | degree |
|---|---|---|
| 1 | 2, 3, 5, 6 | 4 |
| 2 | 1, 3 | 2 |
| 3 | 1, 2, 4, 5 | 4 |
| 4 | 3, 5 | 2 |
| 5 | 1, 3, 4, 6 | 4 |
| 6 | 1, 5 | 2 |

### Proof

The longest-trail argument shows that a circuit exists but not how to find one. The method below builds it in a number of steps proportional to the size of the graph.

**Algorithm P8.1.93 (Euler circuit by splicing).** Input: a graph in which every vertex has even degree and all edges lie in one component, and a vertex $s$ with an edge. Output: an Euler circuit that starts at $s$.

Lean: not yet stated.

1. Let $T$ be the list $(s)$. All edges are unused. Let $p$ be the first position of $T$.
2. While $p$ is a position of $T$: let $x$ be the vertex at $p$. If $x$ has an unused edge, build a closed trail $C$ from $x$ to $x$ as follows: let $y = x$, and repeat: take an unused edge at $y$ to a vertex $z$ (the unused edge with the smallest $z$, to be definite), mark the edge used, and let $y = z$, until $y = x$ again. Replace the one entry $x$ at position $p$ of $T$ by the list $C$. In any case move $p$ to the next position.
3. Output $T$.

The idea is that each pass of step 2 takes a closed trail out of the unused edges and inserts it into the circuit at a vertex that the circuit already visits.

For the graph $B$ above and $s = 1$ the rule takes the smallest neighbour first, and the run is as follows.

| step | position $p$ | vertex $x$ | trail $C$ | the list $T$ after the step |
|---|---|---|---|---|
| 0 | | | | 1 |
| 1 | 1 | 1 | 1, 2, 3, 1 | 1, 2, 3, 1 |
| 2 | 2 | 2 | none, no unused edge | 1, 2, 3, 1 |
| 3 | 3 | 3 | 3, 4, 5, 1, 6, 5, 3 | 1, 2, 3, 4, 5, 1, 6, 5, 3, 1 |
| 4 to 10 | 4 to 10 | | none | 1, 2, 3, 4, 5, 1, 6, 5, 3, 1 |

At step 1 the walk from $1$ takes the edges $12$, $23$ and $31$, and it stops at $1$ for the first time. At step 3 the walk from $3$ takes $34, 45, 51, 16, 65, 53$ and stops at $3$. The result has nine edges, namely $12, 23, 34, 45, 51, 16, 65, 53, 31$, the nine edges of $B$, each once.

The correctness proof rests on an invariant: after each step, every vertex has an even number of unused edges, and $T$ is a closed trail from $s$ that uses the used edges. At the start the claim holds, since all degrees are even and $T$ has no edge.

In step 2 let the walk from $x$ run. Suppose it enters a vertex $y \ne x$. The edges used at $y$ by the walk so far are an odd number of edge-ends: two for each earlier pass and one for this entry. The number of unused edges at $y$ was even before the walk, so now it is odd, hence at least $1$, and the walk can leave $y$. So the walk stops only when it returns to $x$, and it stops since there are finitely many edges. It is a closed trail, so it uses an even number of edge-ends at each vertex, and the number of unused edges at each vertex stays even. Replacing one entry $x$ of $T$ by $C$, which starts and ends at $x$, keeps $T$ a closed trail.

It remains to show that no edge is left. When $p$ has passed the end of $T$, the list $T$ has been scanned in full. Let $x$ be a vertex on the final $T$ and look at its last entry in $T$. When $p$ stood at this entry, $x$ had no unused edge: otherwise a closed trail $C$ would have been built, and it would have put a further entry $x$ after the position $p$, since $C$ ends with $x$, and the entry would not be the last. Unused edges never come back, so $x$ has no unused edge at the end. Now suppose an edge is unused at the end. By the argument of the proof of the theorem, some unused edge has an end on $T$, because $T$ is a closed trail and all edges lie in one component. That end has an unused edge, which contradicts the claim just shown. So all edges are used, and $T$ is an Euler circuit.

The cost is linear. Each unused edge is marked once, and each entry of $T$ is visited once by $p$. The list $T$ has $m + 1$ entries at the end, so the loop of step 2 runs $m + 1$ times. With a linked list for $T$ and a pointer for each vertex into its list of neighbours, which moves only forward, the total work is $O(n + m)$.

### Examples

**Example P8.1.94.** With the vertices $1, \dots, 5$ and the smallest-neighbour rule the algorithm builds the circuit $1, 2, 4, 3, 5, 4, 1, 5, 2, 3, 1$ of $10$ edges in three splices: the first trail is $1, 2, 3, 1$, then the trail $2, 4, 1, 5, 2$ is inserted at the entry $2$, then the trail $4, 3, 5, 4$ is inserted at the entry $4$. Every edge of $K_5$ occurs once in it.

**Example P8.1.95.** The graph that consists of $r$ triangles with one common vertex has all degrees even: $2r$ at the common vertex and $2$ elsewhere. For $r = 2$ there are $2$ Euler circuits and for $r = 3$ there are $8$, counted as above. Exercise 1.4-5 asks for the general count.

**Example P8.1.96.** This example carries out the second claim of the theorem. The graph $K_{2,3}$ has the two odd vertices $a_1$ and $a_2$. Add the edge $a_1a_2$. All degrees are now even: $4, 4, 2, 2, 2$. The circuit $a_1, a_2, b_1, a_1, b_2, a_2, b_3, a_1$ uses the new edge first. Cut at it: the rest $a_2, b_1, a_1, b_2, a_2, b_3, a_1$ is an Euler trail of $K_{2,3}$ from $a_2$ to $a_1$.

### Exercises

Do Exercises 1 and 2 first, which apply the degree test, and Exercise 6, which runs the algorithm by hand. Exercise 3 generalises the second claim to $2k$ odd vertices, Exercise 4 uses the circuit to show that there is no bridge, and Exercise 5 counts the circuits of the graphs of Example P8.1.95.

1. [10] For which $n$ does $K_n$ have an Euler circuit? For which $m$ and $n$ does $K_{m,n}$ have one?
2. [M15] A museum has the plan of a $2 \times 3$ block of rooms with a door in each interior wall and one door to the outside from each of the four corner rooms. Decide whether a walk exists that passes each door exactly once, by building the graph of the rooms and the outside.
3. [M25] A connected graph has $2k$ vertices of odd degree, $k \ge 1$. Show that its edges split into $k$ trails and not into fewer.
4. [M20] Show that a connected graph in which all degrees are even has no bridge, an edge whose removal makes the graph disconnected.
5. [M25] Prove that the graph of $r$ triangles with a common vertex has $(r-1)!\, 2^{r-1}$ Euler circuits, where a circuit and its reverse are counted as one.
6. [M15] Run the algorithm of this section on $K_5$ with the rule "largest neighbour first". Give the final list.

### Lean

Mathlib defines an Eulerian walk of a simple graph as a trail through every edge, and proves the necessary half of Euler's theorem: along an Euler trail the odd vertices are exactly its two ends when it is open, and there are none when it is closed. The converse, that these degree conditions suffice, is not stated in Lean, and neither is the splicing algorithm. Mathlib's graphs here are simple, so the loops and parallel edges that this section allows, as in the graph of Königsberg, are outside it.

### Notes and history

Euler solved the problem of the seven bridges of Königsberg in 1736, and he gave the necessity of the degree condition. The sufficiency was announced by him and proved by Hierholzer in a paper of 1873, in the form of the splicing method that this section gives. TAOCP Section 2.3.4.2 uses the Euler circuit of a directed graph, which Chapter 3 treats, and the de Bruijn cycles of Section 7.2.1.1 are Euler circuits of such a graph. `BoMu08` Section 3.3 proves Euler's theorem and gives Fleury's algorithm.
