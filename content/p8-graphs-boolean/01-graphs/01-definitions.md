---
title: Graphs, subgraphs and isomorphism
follows: "2.3.4"
sources: [BoMu08, Knu97]
reads_with: [BoMu08:1, BoMu08:2]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Graphs, subgraphs and isomorphism

### Statement

A drawing of dots and lines leaves open what exactly is drawn: may two lines join the same pair of dots, may a line join a dot to itself? Every later count depends on the answer, so the definition settles it once. All sets in P8 are finite.

**Definition P8.1.1 (graph).** A *graph* $G$ has a finite set $V$ of *vertices*, a finite set $E$ of *edges*, and for each edge $e$ a set $\operatorname{ends}(e)$ of one or two vertices, the *ends* of $e$. An edge with one end is a *loop*. Two edges with the same ends are *parallel*. A graph with no loop and no parallel edges is *simple*. In a simple graph an edge is determined by its two ends, so a simple graph is a pair $(V, E)$ where $E$ is a set of two-element subsets of $V$. The edge with ends $u$ and $v$ is written $uv$. The numbers $n = |V|$ and $m = |E|$ are the *order* and the *size* of $G$.

Lean: Mathlib `SimpleGraph V` for simple graphs, with `SimpleGraph.edgeSet`; a graph with loops and parallel edges has no standard form in Mathlib (the type `Quiver` has parallel edges but directed ones).

Two small graphs serve for the whole chapter: $M$ shows what the general definition allows, and $H$ is the simple graph on which most later examples run.

**Example P8.1.2.** The graph $M$ has vertices $a, b, c$ and edges $e_1, e_2, e_3, e_4$ with $\operatorname{ends}(e_1) = \operatorname{ends}(e_2) = \{a, b\}$, $\operatorname{ends}(e_3) = \{b, c\}$ and $\operatorname{ends}(e_4) = \{c\}$. It is not simple: $e_1$ and $e_2$ are parallel and $e_4$ is a loop. Its order is $3$ and its size is $4$.

```
        e1
   a ======== b ------- c (e4)
        e2        e3
```

**Example P8.1.3.** The graph $H$ has $V = \{1, 2, 3, 4, 5\}$ and $E = \{12, 13, 23, 34, 45\}$. It is simple, of order $5$ and size $5$: a triangle with a tail of two edges.

```
      1
     / \
    2---3---4---5
```

Local questions, such as how many edges meet a vertex, need words for the relation between a vertex and the edges and vertices near it.

**Definition P8.1.4 (adjacent, incident, neighbour).** An edge $e$ is *incident* with each of its ends. Two vertices $u \ne v$ are *adjacent* when some edge has the ends $u$ and $v$. Then $v$ is a *neighbour* of $u$. The set of the neighbours of $u$ is $N(u)$.

**Example P8.1.5.** In $H$ the neighbours are $N(1) = \{2, 3\}$, $N(3) = \{1, 2, 4\}$ and $N(5) = \{4\}$. The vertices $1$ and $4$ are not adjacent.

**Example P8.1.6.** Adjacency ignores multiplicity and loops. In $M$ the vertex $a$ has one neighbour, $b$, although two edges join them. The vertex $c$ is not its own neighbour in the sense of this definition, because the loop $e_4$ has one end only and the definition asks for $u \ne v$.

Proofs often delete part of a graph and look at what is left, and the next definition names the parts that can be kept.

**Definition P8.1.7 (subgraph).** A graph $G'$ is a *subgraph* of $G$ when $V(G') \subseteq V(G)$, $E(G') \subseteq E(G)$, and each edge of $G'$ has the same ends in $G'$ as in $G$. The subgraph is *spanning* when $V(G') = V(G)$. For a set $S \subseteq V$ the subgraph *induced* by $S$, written $G[S]$, has the vertex set $S$ and all the edges of $G$ whose ends are all in $S$. For a set $F \subseteq E$ of edges, $G - F$ is the spanning subgraph with the edge set $E \setminus F$. For a vertex $v$, $G - v$ is $G[V \setminus \{v\}]$.

A subgraph may leave out edges that join vertices it keeps, and an induced subgraph may not; the first example shows the difference.

**Example P8.1.8.** Take $S = \{1, 2, 3\}$ in $H$. The induced subgraph $H[S]$ has the edges $12, 13, 23$, a triangle. The graph with $V = \{1, 2, 3\}$ and $E = \{12, 13\}$ is a subgraph of $H$ but it is not induced, because $23$ is an edge of $H$ with both ends in $S$.

**Example P8.1.9.** $H - 3$ has the vertices $1, 2, 4, 5$ and the edges $12$ and $45$. $H - \{13, 23\}$ is a spanning subgraph with the edges $12, 34, 45$. It is a path $3, 4, 5$ and an edge $12$.

Four families of simple graphs serve as test cases throughout.

**Definition P8.1.10 (some families of simple graphs).** For $n \ge 1$ let $K_n$, the *complete graph*, have the vertices $1, \dots, n$ and all the $\binom{n}{2}$ edges $ij$ with $i < j$. For $n \ge 1$ let the *path* $P_n$ have the vertices $1, \dots, n$ and the edges $i(i+1)$ for $1 \le i < n$. For $n \ge 3$ let the *cycle* $C_n$ have the edges of $P_n$ and the edge $1n$. For $m, n \ge 1$ let the *complete bipartite graph* $K_{m,n}$ have the vertices $a_1, \dots, a_m, b_1, \dots, b_n$ and all the edges $a_i b_j$.

Lean: Mathlib `SimpleGraph.completeGraph`, written `⊤`, `SimpleGraph.pathGraph n`, `SimpleGraph.cycleGraph n` and `SimpleGraph.completeBipartiteGraph V W` (defined in Mathlib).

**Example P8.1.11.** $K_4$, $C_5$ and $K_{2,3}$ are the following graphs.

```
   K4          C5          K2,3

 1-----2         1         a1      a2
 | \ / |        / \        | \   / |
 |  X  |       5   2       |  \ /  |
 | / \ |       |   |       |   X   |
 4-----3       4---3       b1  b2  b3
```

The drawing of $K_{2,3}$ shows only some of the six edges, so here is its table. The vertex $a_1$ is adjacent to $b_1, b_2, b_3$, and so is $a_2$. The edges of $K_4$ are $12, 13, 14, 23, 24, 34$, and the edges of $C_5$ are $12, 23, 34, 45, 15$.

**Example P8.1.12.** $P_1$ is one vertex with no edge, $P_2$ is one edge and $P_3$ is the path $1, 2, 3$. $C_3 = K_3$ is the triangle. Each $K_{1,n}$, called a *star*, has a centre $a_1$ joined to $n$ other vertices.

The first use of these families is to count their edges; the last count, of all simple graphs on a vertex set, leads to the question of isomorphism.

**Proposition P8.1.13 (sizes).** The graph $K_n$ has $\binom{n}{2}$ edges, $P_n$ has $n - 1$, $C_n$ has $n$ and $K_{m,n}$ has $mn$. The number of simple graphs on the vertex set $\{1, \dots, n\}$ is $2^{\binom{n}{2}}$.

Lean: `SimpleGraph.card_edgeFinset_top_eq_card_choose_two` for the first claim, and `SimpleGraph.card_edgeFinset_le_card_choose_two` for the bound $m \le \binom{n}{2}$ of a simple graph (proved in Mathlib).

*Proof.* Each count is a count of subsets or pairs. An edge of $K_n$ is a two-element subset of $\{1, \dots, n\}$, and there are $\binom{n}{2}$ of them. The path has the edges $i(i+1)$ for $i = 1, \dots, n-1$. The cycle $C_n$ has one more edge, $1n$, which is not an edge of $P_n$ when $n \ge 3$. The edges of $K_{m,n}$ are the pairs $(a_i, b_j)$, which are $m \cdot n$ in number. A simple graph on the set $\{1, \dots, n\}$ is a subset of the set of the $\binom{n}{2}$ pairs, and a set with $N$ elements has $2^N$ subsets. $\square$

**Example P8.1.14.** $K_5$ has $10$ edges. There are $2^{10} = 1024$ simple graphs on $\{1, 2, 3, 4, 5\}$.

**Example P8.1.15.** $K_{3,4}$ has $12$ edges. On the set $\{1, 2, 3\}$ there are $2^3 = 8$ simple graphs: the empty graph, three graphs with one edge, three with two edges, and the triangle.

The number $2^{\binom n2}$ counts graphs with named vertices, and it overcounts: two graphs may differ only in the names of their vertices. Isomorphism makes this precise. The complement, defined first, will help to tell graphs apart.

**Definition P8.1.16 (complement).** The *complement* $\overline{G}$ of a simple graph $G$ has the same vertices as $G$, and two vertices are adjacent in $\overline{G}$ exactly when they are different and not adjacent in $G$.

**Example P8.1.17.** The complement of $C_5$ is a cycle again: the edges of $\overline{C_5}$ are $13, 14, 24, 25, 35$, and the order $1, 3, 5, 2, 4, 1$ walks around them. The complement of $K_n$ has no edge.

**Example P8.1.18.** The complement of $H$ has the five edges $14, 15, 24, 25, 35$, since $H$ has $5$ of the $10$ pairs.

**Definition P8.1.19 (isomorphism).** Two simple graphs $G$ and $G'$ are *isomorphic*, written $G \cong G'$, when there is a bijection $f$ from $V(G)$ onto $V(G')$ such that $uv$ is an edge of $G$ if and only if $f(u) f(v)$ is an edge of $G'$. The bijection is an *isomorphism*.

Lean: Mathlib `SimpleGraph.Iso`, written `G ≃g G'` (defined in Mathlib).

To show two graphs isomorphic, exhibit the bijection and compare edges.

**Example P8.1.20.** Let $G'$ have the vertices $a, b, c, d, e$ and the edges $ab, ac, bc, ce, ed$. The map $1 \mapsto a$, $2 \mapsto b$, $3 \mapsto c$, $4 \mapsto e$, $5 \mapsto d$ takes the edges $12, 13, 23, 34, 45$ of $H$ to $ab, ac, bc, ce, ed$. So $H \cong G'$.

To show two graphs not isomorphic one needs a property that isomorphic graphs must share. Order and size are the first candidates, but they are not enough.

**Example P8.1.21.** Equal order and equal size do not make two graphs isomorphic. The graph $C_6$ and the graph $T$ with two disjoint triangles $\{1,2,3\}$ and $\{4,5,6\}$ both have $6$ vertices and $6$ edges. They are not isomorphic: $T$ has a triangle and $C_6$ has none, and an isomorphism maps triangles to triangles.

```
    C6                  T
  1-----2           1       4
 /       \         / \     / \
6         3       3---2   6---5
 \       /
  5-----4
```

### Proof

How many graphs are there up to isomorphism? This volume proves no formula. The table comes from computation for $n \le 6$: list all $2^{\binom{n}{2}}$ simple graphs on $\{1, \dots, n\}$ and compute for each the smallest sorted list of edges among its $n!$ relabellings. Two graphs have the same smallest list exactly when they are isomorphic.

| $n$ | graphs on $\{1, \dots, n\}$ | graphs up to isomorphism |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 2 | 2 |
| 3 | 8 | 4 |
| 4 | 64 | 11 |
| 5 | 1024 | 34 |
| 6 | 32768 | 156 |

The columns differ because a relabelling is a permutation of the $n$ vertices, so a class holds up to $n!$ labelled graphs. For $n = 3$ the four classes are the empty graph, one edge, the path $P_3$ and the triangle. The class of the empty graph has one member, and the class of $P_3$ has three, because the middle vertex of the path may be any of the three. Check: $1 + 3 + 3 + 1 = 8$ labelled graphs.

A property that ignores the names of the vertices cannot separate isomorphic graphs; the next proposition proves this for order, size and the complement.

**Proposition P8.1.22 (invariants).** Isomorphic simple graphs have the same order and the same size. If $f$ is an isomorphism from $G$ to $G'$, then $f$ is also an isomorphism from $\overline{G}$ to $\overline{G'}$. So $G \cong G'$ if and only if $\overline{G} \cong \overline{G'}$.

Lean: not yet stated; the isomorphism is `SimpleGraph.Iso`, and the complement of a graph is `Gᶜ` (defined in Mathlib).

*Proof.* The idea is that $f$ carries edges to edges and non-edges to non-edges. The bijection $f$ gives $|V| = |V'|$. It maps the edge $uv$ to the edge $f(u) f(v)$, and this map on edges is injective because $f$ is, and onto the edges of $G'$ because the inverse of an isomorphism is an isomorphism. So $|E| = |E'|$. For two different vertices $u$ and $v$, $uv$ is an edge of $\overline{G}$ if and only if $uv$ is not an edge of $G$, if and only if $f(u) f(v)$ is not an edge of $G'$, if and only if $f(u) f(v)$ is an edge of $\overline{G'}$ (the vertices $f(u)$ and $f(v)$ are different since $f$ is injective). The converse follows from $\overline{\overline{G}} = G$. $\square$

**Example P8.1.23.** The graphs $C_6$ and $T$ above have the same order and size, so these two invariants cannot tell them apart, but the complements can. Each complement has $15 - 6 = 9$ edges. The complement of $T$ is $K_{3,3}$, which has no triangle, while the complement of $C_6$ contains the triangle $1, 3, 5$. By the proposition, this is a second way to see that $C_6 \not\cong T$.

### Examples

**Example P8.1.24.** Listing the $11$ classes for $n = 4$ gives the numbers of classes with $0, 1, 2, 3, 4, 5, 6$ edges as $1, 1, 2, 3, 2, 1, 1$, with sum $11$. The three classes with $3$ edges are the triangle with an isolated vertex, the path $P_4$ and the star $K_{1,3}$. Complementing maps the classes of size $m$ onto the classes of size $6 - m$, so the list reads the same from both ends.

**Example P8.1.25.** A labelled count ties the classes to the $64$ graphs on $\{1, 2, 3, 4\}$. The class of the star $K_{1,3}$ has $4$ labelled copies, one for each choice of the centre. The class of $P_4$ has $4!/2 = 12$ copies, because reversing the path gives the same labelled graph. The class of the triangle with an isolated vertex has $4$ copies, one for each choice of the isolated vertex. Together the three classes of size $3$ have $4 + 12 + 4 = 20$ labelled graphs, and $\binom{6}{3} = 20$ is the number of subsets of three of the six pairs.

**Example P8.1.26.** Two graphs that look different may be isomorphic. The graph $Q_3$, the 3-cube, has the eight vertices $000, 001, \dots, 111$, and two vertices are adjacent when they differ in one bit. It has $12$ edges. The graph $K_{4,4}$ minus a perfect matching has $16 - 4 = 12$ edges too, and testing all $8! = 40320$ bijections shows that the two graphs are isomorphic. Exercise 1.1-6 asks for an explicit map.

### Exercises

Start with Exercises 1 and 2, which need only the definitions of complement and size. Exercises 3 and 5 turn the labelled counts of the examples into formulas, Exercise 4 proves the table entries for $n = 3$ and $n = 4$ by hand, and Exercise 6 makes the isomorphism of Example P8.1.26 explicit.

1. [10] Draw the complement of $P_4$ and of $K_{1,3}$. Which of the two is isomorphic to its own complement?
2. [M15] A graph $G$ has $n$ vertices. Show that $G$ and $\overline{G}$ have together $\binom{n}{2}$ edges. For which $n$ can a simple graph have as many edges as its complement?
3. [M20] How many simple graphs on the vertex set $\{1, \dots, n\}$ have exactly $m$ edges? Evaluate the count for $n = 5$ and each $m$, and check that the sum is $1024$.
4. [M20] Show that there are exactly $4$ classes of simple graphs with $3$ vertices and $11$ with $4$ vertices, by listing a representative of each class and giving an invariant that separates it from the others.
5. [M22] Show that the number of labelled copies of a graph $G$ on $\{1, \dots, n\}$ is $n!/|\operatorname{Aut}(G)|$, where $\operatorname{Aut}(G)$ is the set of isomorphisms of $G$ onto itself. Find $|\operatorname{Aut}(C_5)|$ and the number of labelled copies of $C_5$.
6. [M25] Show that $Q_3$ is isomorphic to $K_{4,4}$ minus a perfect matching, by an explicit map.

### Lean

In Mathlib a simple graph is a symmetric, irreflexive adjacency relation on a type of vertices, so its edges are unordered pairs. Complements, induced subgraphs and isomorphisms have direct counterparts, and Mathlib proves the size of $K_n$ and the bound $m \le \binom{n}{2}$; the invariants of Proposition P8.1.22 are not stated there.

The graph with loops and parallel edges of the first definition has no counterpart in Mathlib, so it stays on paper.

### Notes and history

TAOCP Section 2.3.4 starts from the definitions of a graph, a path and a cycle that this section gives, with a slightly different form: it allows a multigraph in some places and a simple graph in others. The terms of this chapter follow `BoMu08`, Chapters 1 and 2.
