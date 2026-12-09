---
title: Edge colouring
follows: "7.2.2"
sources: [BoMu08, Knu23]
reads_with: [BoMu08:17]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Edge colouring

### Statement

Vertices of a graph can be coloured so that adjacent ones differ, and the same can be asked of the edges: give each edge a colour so that two edges with a common end differ. The two problems look alike and behave differently. A round-robin tournament is the standard picture. The teams are the vertices, each game is an edge, and a colour is a round, in which no team plays twice. The least number of rounds is the chromatic index. A timetable with teachers, classes and lessons has the same form.

**Definition P8.5.41 (edge colouring, chromatic index).** A *$k$-edge-colouring* of a simple graph $G$ is a map $c : E(G) \to \{1, \dots, k\}$ such that $c(e) \ne c(e')$ whenever $e \ne e'$ have a common end. The *chromatic index* $\chi'(G)$ is the least $k$ for which a $k$-edge-colouring exists, and $\chi'(G) = 0$ for a graph without edges.

Lean: not yet stated in Mathlib.

An edge colour class is a set of edges no two of which share an end, that is, a matching, and an edge colouring is a partition of $E$ into matchings. Chapter 4 studies these sets in their own right. The *line graph* $L(G)$ has the edges of $G$ as vertices, with two of them adjacent when they share an end in $G$, and then an edge colouring of $G$ is a vertex colouring of $L(G)$, so $\chi'(G) = \chi(L(G))$.

**Example P8.5.42.** The star $K_{1,3}$ has three edges at one vertex, so all three need different colours and $\chi' = 3$. Its line graph is $K_3$. The cycle $C_4$ has $\chi' = 2$: colour the edges $12, 23, 34, 41$ with $1, 2, 1, 2$.

**Example P8.5.43.** The cycle $C_5$ has $\chi'(C_5) = 3$. Two colours would have to alternate around the cycle, and an odd cycle cannot be alternated. Three colours do: $1, 2, 1, 2, 3$ around the cycle.

The first bounds are quick. Each vertex of degree $\Delta$ needs $\Delta$ different colours on its edges, so $\chi'(G) \ge \Delta(G)$. An edge $uv$ meets at most $(\deg u - 1) + (\deg v - 1) \le 2\Delta - 2$ other edges, so $\Delta(L(G)) \le 2\Delta(G) - 2$, and Theorem P8.5.7 applied to $L(G)$ gives $\chi'(G) \le 2\Delta(G) - 1$. The main result of the section closes this gap to a single value: $\chi'$ is $\Delta$ or $\Delta + 1$.

**Proposition P8.5.44 (complete graphs).** The chromatic index of $K_n$ is $n - 1$ for even $n \ge 2$ and $n$ for odd $n \ge 3$.

Lean: not yet stated in Mathlib.

The even case is a schedule in which each of $n - 1$ rounds pairs up all the teams. The odd case follows from it by adding a team and counting.

*Proof.* Let $n$ be even and $N = n - 1$, which is odd. Name the vertices $\infty$ and $0, 1, \dots, N - 1$, the residues modulo $N$. Give the edge $\{i, j\}$ the colour $i + j \bmod N$ and the edge $\{\infty, i\}$ the colour $2i \bmod N$. At a vertex $i$ the edges to the vertices $j \ne i$ have the colours $i + j$, which are different for different $j$ and never equal $2i$, since $i + j \equiv 2i$ only for $j = i$. The edge to $\infty$ has the colour $2i$. So the $N$ edges at $i$ have $N$ different colours. At $\infty$ the colours $2i$ are different for different $i$, because $2$ has an inverse modulo the odd number $N$. So this is an edge colouring with $N = n - 1$ colours, and $\chi'(K_n) = n - 1$ since $\Delta = n - 1$.

Let $n \ge 3$ be odd. The graph $K_n$ is a subgraph of $K_{n+1}$, so $\chi'(K_n) \le n$. Each colour class is a matching, which has at most $(n-1)/2$ edges, since each edge uses two of the $n$ vertices and $n$ is odd. A colouring with $k$ colours has at most $k(n-1)/2$ edges, so $\binom n2 = n(n-1)/2 \le k(n-1)/2$ and $k \ge n$. $\square$

**Example P8.5.45.** For $n = 6$ the proof gives $N = 5$ and the colouring of the $15$ edges in the table, with the residues $0, \dots, 4$ as the colours, in which the entry of row $i$ and column $j$ is $i + j \bmod 5$, and the entry of $\infty$ is $2i \bmod 5$:

| | $0$ | $1$ | $2$ | $3$ | $4$ | $\infty$ |
|---|---|---|---|---|---|---|
| $0$ | | 1 | 2 | 3 | 4 | 0 |
| $1$ | 1 | | 3 | 4 | 0 | 2 |
| $2$ | 2 | 3 | | 0 | 1 | 4 |
| $3$ | 3 | 4 | 0 | | 2 | 1 |
| $4$ | 4 | 0 | 1 | 2 | | 3 |

Each row holds the five colours $0, \dots, 4$ once, so each of the six teams plays in each of the five rounds exactly once.

**Example P8.5.46.** The graph $K_5$ has $10$ edges and a matching has at most $2$ of them, so $5$ colours are needed, and $\chi'(K_5) = 5$ while $\Delta = 4$. A regular graph of positive degree with an odd number of vertices needs one colour more than its degree, for the same reason (Exercise 2).

### Bipartite graphs

For a bipartite graph the lower bound $\Delta$ is always the truth. The proof recolours a path, like the exchange of a Kempe chain in Lemma P8.5.36, and the bipartition is what keeps the path from running back to where it started.

**Theorem P8.5.47 (König).** Each bipartite graph $G$ has $\chi'(G) = \Delta(G)$.

Lean: not yet stated in Mathlib.

*Proof.* Let $\Delta = \Delta(G)$. Induction on the number of edges; with no edge nothing is to be shown. Remove an edge $uv$ and colour $G - uv$ with the colours $1, \dots, \Delta$ by the induction hypothesis. Each of $u$ and $v$ has at most $\Delta - 1$ edges in $G - uv$, so a colour $\alpha$ is missing at $u$, and a colour $\beta$ is missing at $v$. If $\alpha$ is also missing at $v$, give $uv$ the colour $\alpha$ and stop. Otherwise $\alpha \ne \beta$, and $v$ has an edge of colour $\alpha$.

Consider the edges coloured $\alpha$ or $\beta$. Each vertex meets at most one of each colour, so these edges form paths and cycles, and $v$ has one edge of colour $\alpha$ and none of colour $\beta$, so it is an end of a path $Q$. Let $A$ and $B$ be the two parts of the bipartition, with $v \in B$ and $u \in A$. Walking along $Q$ from $v$, the first edge has the colour $\alpha$ and leads to $A$, the second has the colour $\beta$ and leads to $B$, and so on, so the edges of colour $\alpha$ are those that are entered at a vertex of $A$. Since $u$ is missing the colour $\alpha$, the path $Q$ does not enter $u$: it could only do so by an edge of colour $\alpha$. So $u$ is not on $Q$. Exchange $\alpha$ and $\beta$ on the edges of $Q$. This keeps the colouring proper, as in Lemma P8.5.36, and now $\alpha$ is missing at both $u$ and $v$, since $v$ lost its edge of colour $\alpha$ and gained none. Give $uv$ the colour $\alpha$. $\square$

**Example P8.5.48.** Take the path with the edges $a_1x_1,\ x_1a_2,\ a_2x_2,\ x_2a_3$, whose edges are inserted in the order $a_1x_1,\ x_1a_2,\ x_2a_3,\ a_2x_2$ with $\Delta = 2$ colours. The first three get $1, 2, 1$. The fourth edge $uv$ with $u = a_2$ and $v = x_2$ has no common free colour: $a_2$ misses $\alpha = 1$ and $x_2$ misses $\beta = 2$. The path $Q$ from $v = x_2$ is the single edge $x_2 a_3$ of colour $1$, and it does not reach $a_2$. Exchanging gives $x_2a_3$ the colour $2$, after which $a_2x_2$ gets the colour $1$. The result $1, 2, 1, 2$ along the path is proper.

**Corollary P8.5.49 (regular bipartite graphs).** The edges of a $\Delta$-regular bipartite graph form $\Delta$ disjoint perfect matchings.

Lean: not yet stated in Mathlib.

*Proof.* Take a $\Delta$-edge-colouring. Each vertex has $\Delta$ edges of $\Delta$ different colours, so it meets each colour once, and each colour class is a perfect matching. $\square$

**Example P8.5.50.** A timetable has teachers $a, b, c$ and classes $x, y, z$, and the lessons are the pairs $ax, ay, az, bx, bz, cy, cz$, as seven edges of a bipartite graph with $\Delta = 3$ (the teacher $a$ and the class $z$ each have three lessons). Three periods suffice: period $1$ holds $ax, bz, cy$, period $2$ holds $ay, bx, cz$ and period $3$ holds $az$.

### The theorem of Vizing

For graphs that are not bipartite $\chi'$ can exceed $\Delta$, as $C_5$ and $K_5$ show, but never by more than one. Vizing proved this in 1964. The proof also tells a way to colour an edge: it recolours a short fan of edges at one vertex and then a path, and the version here is the one that is easy to turn into a program.

Fix a colouring of $G - uv$ with the colours $1, \dots, \Delta + 1$. For a vertex $w$ let $M(w)$ be the set of colours *missing* at $w$, those that no edge at $w$ has. Each vertex has a colour missing, since it has at most $\Delta$ coloured edges and there are $\Delta + 1$ colours. A *fan* at $u$ is a list $x_0 = v, x_1, \dots, x_k$ of different neighbours of $u$ such that the edges $ux_1, \dots, ux_k$ are coloured and the colour of $ux_i$ is in $M(x_{i-1})$ for each $i \ge 1$. The colours of a fan can be *rotated*: give $ux_{i-1}$ the colour of $ux_i$ for $i = 1, \dots, k$, which is allowed because that colour is missing at $x_{i-1}$ and is moved off the edge $ux_i$, after which $ux_k$ is uncoloured.

**Theorem P8.5.51 (Vizing).** Each simple graph $G$ has $\Delta(G) \le \chi'(G) \le \Delta(G) + 1$.

Lean: not yet stated in Mathlib.

The idea is to colour one edge $uv$ at a time without ever using more than $\Delta + 1$ colours. The fan at $u$ gives some freedom to rotate; and if the colour that would finish the rotation is blocked, one path of two colours is exchanged to unblock it.

*Proof.* The lower bound was shown above. For the upper bound let $\Delta = \Delta(G)$ and use induction on the number of edges. Let $uv$ be an edge and let $c$ be an edge colouring of $G - uv$ with the colours $1, \dots, \Delta + 1$. It has to be changed so that $uv$ is coloured too.

Take a fan $x_0 = v, x_1, \dots, x_k$ at $u$ that cannot be made longer; the fan with $k = 0$ exists. Let $\gamma \in M(u)$, which is possible because $u$ has at most $\Delta - 1$ coloured edges, and let $\delta \in M(x_k)$. If $\delta$ is also missing at $u$, give each of $ux_{i-1}$ the colour of $ux_i$ for $i = 1, \dots, k$ and give $ux_k$ the colour $\delta$, which is free at $u$ and at $x_k$. The result is proper. At $x_{i-1}$ the new colour is one that was missing there. At $u$ the colours are the old ones moved around, and the new colour $\delta$ was missing. So assume that $\delta \notin M(u)$ in the rest of the proof; then $\gamma \ne \delta$, since $\gamma \in M(u)$.

Since $\delta$ is not missing at $u$, there is an edge $ux_j$ with the colour $\delta$, for some neighbour $x_j$. It is not $x_0$, since $uv$ is not coloured. It is not outside the fan, because then the list $x_0, \dots, x_k, x_j$ would be a longer fan, as $\delta \in M(x_k)$. It is not $x_k$, since $\delta$ is missing at $x_k$. So $1 \le j \le k - 1$ (and $k \ge 2$), and $\delta \in M(x_{j-1})$ by the definition of a fan.

Let $Q$ be the component of the subgraph of the edges coloured $\gamma$ or $\delta$ that contains $u$. At $u$ there is an edge of colour $\delta$ and none of colour $\gamma$, so $Q$ is a path with $u$ at one end. Exchange $\gamma$ and $\delta$ along $Q$. The result is proper, by the argument of Lemma P8.5.36, and $\delta$ is now missing at $u$, since its edge $ux_j$ became $\gamma$.

The exchange changes which colours are missing only at the two ends of $Q$. The vertices $x_{j-1}$ and $x_k$ both miss $\delta$, so each of them, if it is on $Q$, has just one edge in $Q$ and is the end that is not $u$. They are different vertices, so at most one of them lies on $Q$. Two cases are left.

If $x_{j-1}$ is not on $Q$, then $\delta$ is still missing at $x_{j-1}$. The list $x_0, \dots, x_{j-1}$ is still a fan: for $1 \le i \le j - 1$ the edge $ux_i$ has a colour different from $\gamma$ and $\delta$ (not $\delta$, because $ux_j$ was the only edge at $u$ with that colour, and not $\gamma$, because $\gamma \in M(u)$), so it is unchanged, and an exchange of $\gamma$ and $\delta$ does not alter whether a colour different from these two is missing. Rotate this fan and give $ux_{j-1}$ the colour $\delta$, which is now missing at $u$ and at $x_{j-1}$.

If $x_{j-1}$ is on $Q$, then $x_k$ is not. Then $\delta$ is still missing at $x_k$, and the whole list $x_0, \dots, x_k$ is still a fan. For $i \ne j$ the colour of $ux_i$ is neither $\gamma$ nor $\delta$ and nothing changes. For $i = j$ the edge $ux_j$ now has the colour $\gamma$, and $x_{j-1}$ is the end of $Q$ that had $\delta$ missing and a $\gamma$-edge, so after the exchange it misses $\gamma$ as required. Rotate the whole fan and give $ux_k$ the colour $\delta$, which is missing at $u$ and at $x_k$.

In each case the edge $uv$ is now coloured and the colouring is proper with $\Delta + 1$ colours. $\square$

**Example P8.5.52.** Let $G$ have the edges $23, 13, 14, 34$, a triangle $1, 3, 4$ with the pendant edge $23$, so $\Delta = 3$ and there are $4$ colours. Colour $G - 34$ by $c(23) = 1$, $c(13) = 2$, $c(14) = 3$, and add the edge $34$ with $u = 3$ and $v = 4$. The vertex $4$ misses $\{1, 2, 4\}$ and $c(31) = 2$ is among these, so $x_1 = 1$. The vertex $1$ misses $\{1, 4\}$ and $c(32) = 1$ is among these, so $x_2 = 2$, and the fan $4, 1, 2$ contains all neighbours of $3$. Take $\gamma = 3 \in M(3) = \{3, 4\}$ and $\delta = 2 \in M(2) = \{2, 3, 4\}$. The colour $2$ is present at $3$, on the edge $31$, so $j = 1$. The component $Q$ of the edges coloured $3$ or $2$ that contains $3$ is the path $3, 1, 4$, and its other end is $x_{j-1} = 4$, so the second case of the proof applies. Exchanging the two colours on $Q$ gives $c(13) = 3$ and $c(14) = 2$. The list $4, 1, 2$ is still a fan, since $c(31) = 3$ is missing at $4$ and $c(32) = 1$ is missing at $1$. Rotating gives $c(34) = 3$ and $c(31) = 1$, and the edge $32$ receives the colour $2$, which is missing at $3$ and at $2$. The final colours of $34, 13, 23, 14$ are $3, 1, 2, 2$, and the two edges of colour $2$, namely $23$ and $14$, have no common end.

A graph with $\chi' = \Delta$ is *of class 1* and one with $\chi' = \Delta + 1$ is *of class 2*. All bipartite graphs, and by Proposition P8.5.44 $K_n$ for even $n$, are of class 1; $C_5$ and $K_n$ for odd $n$ are of class 2. The Petersen graph is of class 2 as well (Exercise 6). Deciding the class of a graph is not easy in general: the problem is NP-complete, already for graphs with all degrees $3$.

### Examples

Class 2 is rare among small graphs: of the $21$, $112$ and $853$ connected graphs on $5$, $6$ and $7$ vertices, exactly $4$, $3$ and $32$ are of class 2, a count that an exhaustive search over these graphs settles. For $5$ vertices the four graphs are $C_5$, $K_5$, $K_5$ minus an edge, and the graph of the next example.

**Example P8.5.53.** Let $G$ be the graph on $\{0, 1, 2, 3, 4\}$ obtained from $K_{2,3}$ with parts $\{0, 1\}$ and $\{2, 3, 4\}$ by adding the edge $24$. It has $7$ edges and $\Delta = 3$. A matching of $G$ has at most $2$ edges, since $5$ vertices hold at most two disjoint edges, so $3$ colours cover at most $6$ edges and $\chi'(G) = 4$. This is the counting argument used for $K_5$, and it applies to every graph with $\lfloor n/2 \rfloor \Delta < m$.

**Example P8.5.54.** The graph $K_{3,3}$ has $\Delta = 3$ and is bipartite, so $\chi' = 3$, and the proof of König's theorem finds three perfect matchings. The cyclic shifts $a_i b_{i+s}$ with $i$ and $s$ taken modulo $3$ give them at once.

### Exercises

Exercises 1 to 3 practise the definitions and the bounds, and Exercises 4 and 6 show that some graphs need $\Delta + 1$ colours. Exercises 5 and 7 use the theorem of König, and Exercise 8 shows that its regular case already contains the general one.

1. [10] Find $\chi'$ for $P_n$, $C_n$ and $K_{2,3}$, and say which of these graphs are of class 2.
2. [M20] Let $G$ be a $\Delta$-regular graph with an odd number $n$ of vertices. Prove that $\chi'(G) = \Delta + 1$.
3. [M20] Prove $\chi'(G) = \chi(L(G))$, find $L(K_4)$ and $L(C_n)$, and prove the bound $\chi'(G) \le 2\Delta(G) - 1$.
4. [M25] Prove that a connected cubic graph that has a bridge has $\chi' = 4$. (Hint: in a $3$-edge-colouring each colour class is a perfect matching, and count the vertices on the two sides of the bridge.)
5. [M20] Show that the proof of König's theorem works for bipartite graphs with parallel edges, and find the chromatic index of the bipartite multigraph with two vertices joined by $r$ parallel edges.
6. [M25] The Petersen graph has exactly $6$ perfect matchings, and two of them always have a common edge. Use this to show that $\chi'(\text{Petersen}) = 4$.
7. [M15] Prove that a bipartite graph has a matching that covers every vertex of maximum degree.
8. [M22] Prove that every simple bipartite graph $G$ with $\Delta(G) = \Delta$ is a subgraph of a simple $\Delta$-regular bipartite graph. (Hint: take two copies of $G$ and join each vertex of degree less than $\Delta$ to its copy.) Explain why this reduces Theorem P8.5.47 to the case of regular graphs.

### Lean

Mathlib has colourings of vertices but none of edges, so the chromatic index is not defined in Lean, and neither are the theorem of König nor the theorem of Vizing. The line graph is defined in Mathlib as `SimpleGraph.lineGraph`, and the statement $\chi'(G) = \chi(L(G))$ can be written with it, but it is not proved there. The rounds of a round robin for even $n$ are an explicit computation that Lean can check for any fixed $n$.

### Notes and history

Vizing's theorem is from 1964, and Gupta found it independently in 1966. König proved the bipartite case in 1916. Shannon had shown in 1949 that a multigraph needs at most $\lfloor 3\Delta/2 \rfloor$ colours, and Vizing's argument for simple graphs extends to multigraphs with the bound $\Delta + \mu$, where $\mu$ is the largest number of parallel edges. The question of class 1 or 2 is NP-complete, as Holyer proved in 1981. The colouring of the complete graph in the proof above is the round robin schedule of the early literature on tournaments. `BoMu08` Chapter 17 treats edge colourings.
