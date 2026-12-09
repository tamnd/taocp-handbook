---
title: Degrees and degree sequences
follows: "2.3.4"
sources: [BoMu08, Knu97]
reads_with: [BoMu08:1]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Degrees and degree sequences

### Statement

Count, at each vertex, the edges that meet it. Adding these numbers over all vertices counts every edge twice, once at each end, and many of the first results of graph theory follow from this. The count also raises a converse: given a list of numbers, is there a simple graph with exactly these degrees?

**Definition P8.1.27 (degree).** The *degree* $d(v)$ of a vertex $v$ of a graph is the number of edges incident with $v$, where a loop counts twice. A vertex of degree $0$ is *isolated*, and a vertex of degree $1$ is a *leaf*. The *minimum degree* is $\delta(G)$ and the *maximum degree* is $\Delta(G)$. In a simple graph $d(v) = |N(v)|$.

Lean: Mathlib `SimpleGraph.degree`, `SimpleGraph.minDegree` and `SimpleGraph.maxDegree` (defined in Mathlib).

A loop counts twice so that the double count of the next theorem holds without exception, as the second example shows.

**Example P8.1.28.** In $H$ of Section 1.1, with the edges $12, 13, 23, 34, 45$, the degrees are $d(1) = 2$, $d(2) = 2$, $d(3) = 3$, $d(4) = 2$ and $d(5) = 1$. So $\delta(H) = 1$ and $\Delta(H) = 3$, and $5$ is a leaf.

**Example P8.1.29.** In the graph $M$ of Section 1.1, the vertex $a$ has the edges $e_1, e_2$, so $d(a) = 2$. The vertex $b$ has $e_1, e_2, e_3$, so $d(b) = 3$. The vertex $c$ has $e_3$ and the loop $e_4$, which counts twice, so $d(c) = 3$. The sum is $8 = 2 \cdot 4$.

In both graphs the degrees add up to twice the number of edges. This holds for every graph, and it has a consequence about parity that restricts which lists can be degree lists.

**Theorem P8.1.30 (the handshake lemma).** For each graph $G$ with $m$ edges, $\sum_{v \in V} d(v) = 2m$. So the number of vertices of odd degree is even.

Lean: `SimpleGraph.sum_degrees_eq_twice_card_edges` and `SimpleGraph.even_card_odd_degree_vertices` (proved in Mathlib).

*Proof.* The idea is to count the pairs $(v, e)$ with $v$ an end of $e$, where a loop is counted with multiplicity two, in two ways. For a fixed vertex $v$ the number of pairs is $d(v)$ by the definition, so the total is $\sum_v d(v)$. For a fixed edge $e$ the number is $2$: an edge with two ends has two pairs, and a loop has one end with multiplicity two. So the total is $2m$. For the second claim let $A$ be the set of vertices of odd degree and $B$ the others. Then $\sum_{v \in A} d(v) = 2m - \sum_{v \in B} d(v)$ is even. A sum of $|A|$ odd numbers has the parity of $|A|$, so $|A|$ is even. $\square$

**Example P8.1.31.** The graph $K_{2,3}$ has the degrees $3, 3$ on the side of two and $2, 2, 2$ on the side of three. The sum is $12 = 2 \cdot 6$, and the six edges agree with $mn = 6$. No vertex has odd degree except the two of degree $3$, an even number.

The lemma is a necessary condition on a list of degrees. The next example shows that it is not sufficient.

**Example P8.1.32.** No simple graph has the degrees $(3, 3, 3, 1)$. The sum is $10$, even, so the lemma allows it, but three vertices of degree $3$ in a graph of four vertices are adjacent to all others, so the fourth vertex has degree at least $3$. A graph with degrees $(3, 2, 2)$ does not exist, since the sum is $7$, odd.

To speak of the list of degrees of a graph without regard to the order of its vertices, sort it.

**Definition P8.1.33 (degree sequence).** The *degree sequence* of a graph with $n$ vertices is the list of its degrees in non-increasing order, $d_1 \ge d_2 \ge \dots \ge d_n$. A list of non-negative integers is *graphical* when it is the degree sequence of a simple graph.

**Example P8.1.34.** The degree sequence of $H$ is $(3, 2, 2, 2, 1)$. The degree sequence of $K_{2,3}$ is $(3, 3, 2, 2, 2)$.

**Example P8.1.35.** The list $(3, 3, 2, 2, 2)$ is graphical, and $K_{2,3}$ shows it. The list $(2, 2, 1)$ is not graphical, since its sum is odd. The list $(4, 1, 1, 1, 1)$ is graphical, with the star $K_{1,4}$.

A graphical list is constrained further: the degrees cannot all be different.

**Proposition P8.1.36 (two equal degrees).** A simple graph with at least two vertices has two vertices of the same degree.

Lean: not yet stated in this form. The nearest result in Mathlib is `SimpleGraph.degree_lt_card_verts`, which gives the bound $d(v) < n$ for each vertex.

*Proof.* Fewer degrees are possible than it first seems, because $0$ and $n - 1$ cannot both occur. In a simple graph with $n$ vertices each degree is in $\{0, 1, \dots, n-1\}$. A vertex of degree $0$ and a vertex of degree $n - 1$ cannot both be present: the second is adjacent to all others, including the first. So $n$ vertices have degrees in a set of $n - 1$ values, and by the pigeonhole principle two of them agree. $\square$

**Example P8.1.37.** In $H$ the vertices $1$, $2$ and $4$ all have degree $2$. The proposition promises one pair, and here three vertices coincide.

**Example P8.1.38.** One equal pair can be all there is. For $n = 2, \dots, 6$, listing all graphs shows that exactly two classes have only one pair of equal degrees. For $n = 4$ one class is the triangle with a pendant edge, with the degrees $(3, 2, 2, 1)$, and the other is its complement, a path with two edges and an isolated vertex, with the degrees $(2, 1, 1, 0)$. Exercise 1.2-5 asks for a proof.

### Proof

Which lists are graphical? The parity condition is not enough, so a test is needed that decides each list. The one below removes the vertex of largest degree, and so reduces a list of $n$ numbers to a list of $n - 1$ numbers.

**Theorem P8.1.39 (Havel and Hakimi).** Let $n \ge 2$ and let $d_1 \ge \dots \ge d_n \ge 0$ be integers. Let $d_1 \le n - 1$. Let $d'$ be the list of $n - 1$ numbers $d_2 - 1, \dots, d_{d_1 + 1} - 1, d_{d_1 + 2}, \dots, d_n$. Then $(d_1, \dots, d_n)$ is graphical if and only if $d'$ is graphical. If $d_1 > n - 1$ the list is not graphical.

Lean: not yet stated in Mathlib. The nearest result in Mathlib is `SimpleGraph.sum_degrees_eq_twice_card_edges`, which gives the necessary condition of an even sum.

The proof has one idea: a vertex of largest degree may always be joined to the $d_1$ vertices of next largest degree. If a graph with the given degrees lacks this property, an exchange of two edges repairs it, so a graph that comes closest to the property must have it.

*Proof.* If $d_1 > n - 1$ the vertex of degree $d_1$ needs more neighbours than the other $n - 1$ vertices, so the list is not graphical. Let $d_1 \le n - 1$ and let the vertices be $v_1, \dots, v_n$. Put $S = \{v_2, \dots, v_{d_1 + 1}\}$, the $d_1$ vertices of largest degree after $v_1$.

Suppose first that $d'$ is graphical. Let $G'$ be a simple graph on $v_2, \dots, v_n$ with degrees $d'$, so that $v_i$ has degree $d_i - 1$ for $v_i \in S$ and $d_i$ for the others. Add the vertex $v_1$ and the $d_1$ edges from $v_1$ to $S$. The new graph is simple, $v_1$ has degree $d_1$, and each vertex of $S$ has degree $d_i$ again.

Now suppose that the list is graphical. Among all simple graphs on $v_1, \dots, v_n$ with $d(v_i) = d_i$, choose a graph $G$ in which $v_1$ has the most neighbours in $S$. Suppose $N(v_1) \ne S$. Since $|N(v_1)| = d_1 = |S|$, there is a vertex $v_i \in S$ that is not adjacent to $v_1$, and a vertex $v_j \notin S$, $j > d_1 + 1$, that is adjacent to $v_1$. Since $i \le d_1 + 1 < j$, $d_i \ge d_j$.

The exchange needs a vertex $w$ outside $\{v_1, v_i, v_j\}$ that is adjacent to $v_i$ and not to $v_j$. If $v_i$ and $v_j$ are adjacent, then $v_i$ has $d_i - 1$ neighbours other than $v_j$, and $v_j$ has $d_j - 2$ neighbours other than $v_1$ and $v_i$. Since $d_i - 1 > d_j - 2$, some neighbour $w$ of $v_i$ other than $v_j$ is not a neighbour of $v_j$, and $w \ne v_1$ because $v_1$ is not adjacent to $v_i$. If $v_i$ and $v_j$ are not adjacent, then $v_i$ has $d_i$ neighbours, none of them $v_1$, and $v_j$ has $d_j - 1$ neighbours other than $v_1$. Since $d_i > d_j - 1$ again some neighbour $w$ of $v_i$ is not a neighbour of $v_j$, and $w \ne v_j$ since they are not adjacent.

Now delete the edges $v_1 v_j$ and $v_i w$ and add the edges $v_1 v_i$ and $v_j w$. These two edges are new, since $v_1 v_i$ was absent by choice and $v_j w$ was absent by choice of $w$. Each of the four vertices loses one edge and gains one edge, so all degrees stay the same, and the graph stays simple. But now $v_1$ has one more neighbour in $S$, which contradicts the choice of $G$. So $N(v_1) = S$. Delete $v_1$. The remaining graph is simple on $v_2, \dots, v_n$ and its degrees are $d'$. $\square$

The theorem is an algorithm: sort, delete $d_1$, subtract $1$ from the next $d_1$ entries, repeat. The list is graphical if and only if the process ends with the empty list or a list of zeros, and it is not graphical if an entry becomes negative or if some $d_1 > n - 1$.

**Example P8.1.40.** Take $(3, 3, 2, 2, 2)$. Delete the first $3$ and subtract from the next three: $(2, 1, 1, 2)$, sorted $(2, 2, 1, 1)$. Delete $2$: $(1, 0, 1)$, sorted $(1, 1, 0)$. Delete $1$: $(0, 0)$. The list is graphical. Reading the steps backward builds a graph on the vertices $1, \dots, 5$, named in the order of the list: the first step joins $1$ to $2, 3, 4$, the second joins $2$ to $5$ and $3$, and the third joins $5$ to $4$. The graph has the edges $12, 13, 14, 23, 25, 45$. It has a triangle, so it is not $K_{2,3}$, which also has the degrees $(3, 3, 2, 2, 2)$. A list can have several graphs.

**Example P8.1.41.** Take $(4, 4, 3, 2, 1)$, whose sum $14$ is even, so the parity test passes. Delete $4$ and subtract from the next four: $(3, 2, 1, 0)$. Delete $3$ and subtract from the next three: $(1, 0, -1)$. An entry is negative, so the list is not graphical. Among the non-increasing lists of $n$ entries between $0$ and $n - 1$, for $n = 1, \dots, 7$, the test accepts $1, 2, 4, 11, 31, 102, 342$ lists, and these are exactly the numbers of different degree sequences of simple graphs found by listing all graphs on $n$ vertices.

**Example P8.1.42.** A graph with the degree sequence $(5, 4, 3, 2, 2, 2)$ has the adjacency table below.

| vertex | neighbours | degree |
|---|---|---|
| 1 | 2, 3, 4, 5, 6 | 5 |
| 2 | 1, 3, 5, 6 | 4 |
| 3 | 1, 2, 4 | 3 |
| 4 | 1, 3 | 2 |
| 5 | 1, 2 | 2 |
| 6 | 1, 2 | 2 |

Graphs in which all degrees are equal have the simplest degree sequence and get a name.

**Definition P8.1.43 (regular graph).** A graph is *$k$-regular* when each vertex has degree $k$. A $2$-regular graph is a disjoint union of cycles, which Exercise 1.3-7 proves.

**Example P8.1.44.** $K_n$ is $(n-1)$-regular, $C_n$ is $2$-regular and $K_{n,n}$ is $n$-regular. The graph $Q_3$ is $3$-regular.

**Example P8.1.45.** The numbers of labelled $k$-regular graphs on $\{1, \dots, n\}$ are $3$ for $(n, k) = (4, 2)$, $12$ for $(5, 2)$, $70$ for $(6, 2)$, $1$ for $(4, 3)$, $0$ for $(5, 3)$ and $70$ for $(6, 3)$, found by listing all graphs. The zero for $(5, 3)$ is the one that needs an explanation, and the theorem below gives it: $nk = 15$ is odd.

**Theorem P8.1.46 (existence of regular graphs).** A simple $k$-regular graph on $n$ vertices exists if and only if $0 \le k \le n - 1$ and $nk$ is even.

Lean: not yet stated. The necessary part is `SimpleGraph.sum_degrees_eq_twice_card_edges`, and the existence has a Mathlib form through `SimpleGraph.circulantGraph` for the construction below.

*Proof.* The construction joins each vertex on a circle to its nearest neighbours on both sides, and to the opposite vertex when $k$ is odd. Necessity: $k \le n - 1$ since there are $n - 1$ other vertices, and $nk = 2m$ by the handshake lemma. Sufficiency: take the vertex set $\mathbb{Z}_n$, the integers modulo $n$. Write $k = 2r + s$ with $s \in \{0, 1\}$. If $s = 0$, join $i$ to $i + j$ for $j = \pm 1, \dots, \pm r$. Since $2r = k \le n - 1$, $r < n/2$, so the $2r$ numbers $\pm 1, \dots, \pm r$ are different and nonzero modulo $n$, and each vertex has exactly $2r$ neighbours. If $s = 1$, the number $nk$ is even and $k$ is odd, so $n$ is even. Join $i$ to $i + j$ for $j = \pm 1, \dots, \pm r$ and to $i + n/2$. Since $2r + 1 \le n - 1$, $r \le n/2 - 1 < n/2$, so $n/2$ differs from the numbers $\pm j$, and each vertex has exactly $2r + 1$ neighbours. $\square$

**Example P8.1.47.** For $n = 6$ and $k = 3$, $r = 1$ and $s = 1$. The edges are $i(i \pm 1)$ and $i(i + 3)$ modulo $6$: the cycle $C_6$ and the three diagonals $14, 25, 36$. This graph is $K_{3,3}$ with parts $\{1, 3, 5\}$ and $\{2, 4, 6\}$, since no edge joins two vertices of equal parity.

**Example P8.1.48.** For $n = 7$ and $k = 4$, $r = 2$ and $s = 0$: join $i$ to $i \pm 1$ and $i \pm 2$. The graph has $14$ edges. Its complement joins $i$ to $i \pm 3$, which is a cycle on seven vertices, so the graph is the complement of $C_7$. For $n = 5$ and $k = 3$ the product $15$ is odd, so no graph exists.

### Examples

**Example P8.1.49.** In a bipartite graph the degrees on the two sides have the same sum, because each edge has one end on each side. In $K_{m,n}$ the sum of the degrees on the side of $m$ is $mn$, and on the side of $n$ it is $nm$. For the graph with parts $\{a_1, a_2, a_3\}$, $\{b_1, b_2\}$ and the edges $a_1 b_1, a_2 b_1, a_2 b_2, a_3 b_2$ both sums are $4$.

**Example P8.1.50.** A listing of all graphs shows that the simple graphs on $\{1, \dots, n\}$ with every degree even number $1, 2, 8, 64, 1024$ for $n = 2, \dots, 6$, which is $2^{\binom{n-1}{2}}$. Exercise 1.2-8 proves it.

**Example P8.1.51.** The list $(4, 3, 3, 2, 2, 1, 1)$ has the sum $16$ and seven entries. Delete $4$: $(2, 2, 1, 1, 1, 1)$. Delete $2$: $(1, 0, 1, 1, 1)$, sorted $(1, 1, 1, 1, 0)$. Delete $1$: $(0, 1, 1, 0)$, sorted $(1, 1, 0, 0)$. Delete $1$: $(0, 0, 0)$. The list is graphical, and it has $8$ edges, one for each unit of the deleted entries: $4 + 2 + 1 + 1 = 8$.

### Exercises

Begin with Exercises 1, 3 and 4, on the definitions, the argument of Example P8.1.32 and the test. Exercises 2 and 6 apply the handshake lemma, 5 and 8 prove what the examples only observe, and 7 looks ahead to Section 1.3.

1. [10] Give the degree sequence of $K_{m,n}$ and of the graph $C_n$ with one added chord. Check the handshake lemma for each.
2. [M15] A simple graph has $9$ vertices, each of degree $5$ or $6$. Prove that it has at least five vertices of degree $6$ or at least six vertices of degree $5$.
3. [M20] Show without the test of Havel and Hakimi that $(3, 3, 3, 1)$ is not graphical.
4. [M22] Decide with the test whether $(5, 5, 4, 3, 2, 1)$ and $(4, 4, 2, 2, 2, 2)$ are graphical. Draw a graph for each list that is.
5. [M25] Show that for each $n \ge 2$ there are exactly two graphs on $n$ vertices up to isomorphism that have exactly one pair of vertices of equal degree, and that they are complements of each other.
6. [M20] A graph is bipartite with parts $A$ and $B$ and regular of degree $k \ge 1$. Show that $|A| = |B|$.
7. [M22] Show that a simple graph with $n \ge 2$ vertices and more than $\binom{n-1}{2}$ edges is connected, by bounding the number of edges of a graph that is not connected. (Section 1.3 has the definition.)
8. [M25] Prove that the number of simple graphs on $\{1, \dots, n\}$ in which every vertex has even degree is $2^{\binom{n-1}{2}}$.

### Lean

Mathlib proves the handshake lemma and its corollary, and it has regular graphs and the circulant graphs on the integers modulo $n$ that the construction above uses. It has no test for graphical lists; the theorem of Havel and Hakimi, the existence theorem for regular graphs and Proposition P8.1.36 are not stated in Lean.

### Notes and history

The handshake lemma goes back to Euler's paper on the bridges of Königsberg. The test of this section is due to Havel (1955) and Hakimi (1962). Erdős and Gallai (1960) gave a different test, which states the condition by inequalities on the partial sums of the list. `BoMu08` Chapter 1 treats degree sequences with exercises, and TAOCP uses the degree count at several places in Section 2.3.4.
