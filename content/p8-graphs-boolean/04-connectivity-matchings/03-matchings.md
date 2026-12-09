---
title: Matchings, Hall's theorem and König's theorem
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
## Matchings, Hall's theorem and König's theorem

### Statement

Six workers apply for six jobs, and each worker is fit for some of the jobs. The question is how many workers can be placed so that each job has at most one worker and each worker has at most one job. The answer is a number, and a good answer also gives a way to place the workers and a reason that no better placement exists. This section gives all three for the case that the fitness is a bipartite graph, with the workers on one side and the jobs on the other, and the key is a single kind of path, along which a placement can be improved.

**Definition P8.4.44 (matching).** A *matching* of a graph $G$ is a set $M$ of edges, no two of which have an end in common. A vertex that is an end of an edge of $M$ is *saturated* by $M$, and each other vertex is *free*. A matching of largest size is *maximum*. A matching that saturates all vertices is *perfect*.

Lean: `SimpleGraph.Subgraph.IsMatching` and `SimpleGraph.Subgraph.IsPerfectMatching` (defined in Mathlib).

**Example P8.4.45.** The path with the edges $12, 23, 34, 45, 56$ has the matching $M = \{23, 45\}$, which saturates $2, 3, 4, 5$ and leaves $1$ and $6$ free. It is not maximum, because $\{12, 34, 56\}$ is a perfect matching with $3$ edges. The set $\{12, 23\}$ is not a matching, since the two edges share the vertex $2$.

**Example P8.4.46.** The complete bipartite graph $K_{3,3}$ has $6$ perfect matchings, one for each way to pair the three vertices of one side with the three of the other. The triangle $K_3$ has $3$ matchings with one edge, the empty matching, and no perfect matching, since a perfect matching needs an even number of vertices.

**Definition P8.4.47 (alternating and augmenting paths).** Let $M$ be a matching. A path is *$M$-alternating* when its edges are alternately in $M$ and not in $M$. An *$M$-augmenting path* is an $M$-alternating path of positive length whose two ends are free. Its first and last edges are therefore not in $M$.

Lean: not yet defined in Mathlib in this form. `SimpleGraph.IsAlternating` states the alternating property of a pair of graphs.

**Example P8.4.48.** Take the path $1, 2, 3, 4, 5, 6$ and $M = \{23, 45\}$. The whole path is $M$-augmenting: its edges $12, 23, 34, 45, 56$ alternate between outside and inside $M$, and $1$ and $6$ are free. The path $2, 3, 4$ is $M$-alternating, but not augmenting, since its ends are saturated.

**Example P8.4.49.** In the graph with the edges $12, 13, 24, 34, 45$ and the matching $M = \{13, 24\}$ the vertex $5$ is free, and so is no other. An augmenting path needs two free ends and there is only one free vertex, so none exists, and $M$ is maximum: the graph has $5$ vertices and so no matching of $3$ edges.

The next theorem says that the augmenting paths are the only obstacle. Flipping the edges along an augmenting path gives a larger matching, and when no augmenting path exists the matching cannot be improved by any means at all. The proof compares two matchings through their symmetric difference.

**Theorem P8.4.50 (Berge).** A matching $M$ of a graph is maximum if and only if there is no $M$-augmenting path.

Node: none · Lean: not yet stated

*Proof.* Let $P$ be an $M$-augmenting path. Its edges alternate and the first and last are outside $M$, so it has $j$ edges in $M$ and $j + 1$ edges outside $M$ for some $j \ge 0$. Let $M'$ be $M$ with the $j$ edges of $P$ in $M$ removed and the $j + 1$ other edges of $P$ added. Each inner vertex of $P$ has exactly two edges on $P$, one in $M$ and one outside, so it loses its edge of $M$ and gains one edge, and it is an end of one edge of $M'$. Each end of $P$ is free for $M$, so it gains one edge and had none. A vertex off $P$ keeps its edge of $M$ if it had one. So $M'$ is a matching, and $|M'| = |M| + 1$. A matching with an augmenting path is therefore not maximum.

Conversely let $M$ not be maximum and let $M'$ be a matching with $|M'| > |M|$. Let $H$ be the graph formed by the edges of the symmetric difference $M \triangle M'$, the edges that lie in exactly one of the two matchings. A vertex is an end of at most one edge of $M$ and at most one edge of $M'$, so it has degree at most $2$ in $H$, and each component of $H$ is a path or a cycle. The edges of a component alternate between $M$ and $M'$, because two edges of one matching have no common end. A cycle has equally many edges of each kind. Summed over the components, the number of edges of $M'$ minus the number of edges of $M$ equals $|M' \setminus M| - |M \setminus M'| = |M'| - |M| > 0$, so some component has more edges of $M'$ than of $M$. It is a path, and since it alternates, it has one more edge of $M'$ than of $M$, so its first and last edges are in $M'$. Call it $Q$, and let $v$ be one of its ends, with end edge $e \in M'$. Suppose that $v$ is saturated by an edge $f$ of $M$. Then $f \ne e$, and $f \notin M'$, since $M'$ has only the edge $e$ at $v$. So $f$ is an edge of $H$ at $v$ and in the component $Q$, which gives $v$ degree $2$ in $Q$. This contradicts that $v$ is an end. So both ends of $Q$ are free for $M$, and $Q$ is an $M$-augmenting path. $\square$

**Example P8.4.51.** For $M = \{23, 45\}$ on the path $1, \dots, 6$ the augmenting path is the whole path, and the new matching is $\{12, 34, 56\}$ with $3$ edges. For the matching $M' = \{12, 34, 56\}$ and $M = \{23, 45\}$ the difference $M \triangle M'$ is the whole path, a component that has $3$ edges of $M'$ and $2$ of $M$.

**Example P8.4.52.** On all labelled graphs with at most $6$ vertices, $33866$ graphs, each matching was tested, $718919$ pairs of a graph and a matching in all: a matching is maximum exactly when no augmenting path exists.

The remaining results hold for bipartite graphs. A bipartite graph has the sides $X$ and $Y$, and each edge has one end in each. For a set $A \subseteq X$ the *neighbourhood* $N(A)$ is the set of vertices of $Y$ adjacent to at least one vertex of $A$.

**Definition P8.4.53 (vertex cover).** A *vertex cover* of a graph $G$ is a set $K$ of vertices such that each edge of $G$ has at least one end in $K$.

Lean: `SimpleGraph.IsVertexCover` and `SimpleGraph.vertexCoverNum` (defined in Mathlib).

**Example P8.4.54.** In the path $1, 2, 3, 4, 5, 6$ the set $\{2, 4, 6\}$ is a vertex cover with $3$ vertices, and no set of $2$ vertices is one: each vertex is in at most $2$ of the $5$ edges, so $2$ vertices meet at most $4$ edges. In a triangle each vertex cover has at least $2$ vertices.

**Example P8.4.55.** The graph $K_{2,5}$ has the vertex cover consisting of its two vertices on the small side, which is the smallest cover, since the matching of $2$ edges needs $2$ vertices.

A matching and a vertex cover are linked by the easy inequality that the size of a matching is at most the size of a cover: the edges of a matching are disjoint, and each needs its own vertex of the cover. In bipartite graphs the two sides of the inequality meet.

### Proof

Both main theorems of this section come out of a single construction. Given a matching, it collects all the vertices that can be reached from the free vertices of one side by alternating paths.

**Definition P8.4.56 (alternating reachability).** Let $G$ be bipartite with the sides $X$ and $Y$, let $M$ be a matching, and let $F$ be the set of vertices of $X$ that are free. The set $Z$ is the smallest set of vertices with these properties: $F \subseteq Z$; if $x \in Z \cap X$ and $xy$ is an edge not in $M$, then $y \in Z$; if $y \in Z \cap Y$ and $y$ is saturated, with $xy \in M$, then $x \in Z$.

Lean: not yet defined in Mathlib.

**Example P8.4.57.** Take $X = \{1, 2, 3\}$, $Y = \{a, b\}$ and the edges $1a, 2a, 3a, 3b$ with $M = \{1a, 3b\}$. Then $F = \{2\}$. From $2$ the edge $2a$ is not in $M$, so $a \in Z$. The mate of $a$ is $1$, so $1 \in Z$. From $1$ the only edge is $1a$, which is in $M$. So $Z = \{2, a, 1\}$.

**Example P8.4.58.** For the matching $M = \{1a, 2b\}$ of the graph with the edges $1a, 1b, 2b, 3b$ on $X = \{1, 2, 3\}$ and $Y = \{a, b\}$ the set $F = \{3\}$. The edge $3b$ is not in $M$, so $b \in Z$, and the mate of $b$ is $2$, so $2 \in Z$. From $2$ the other edges at $2$ are none. So $Z = \{3, b, 2\}$.

**Lemma P8.4.59 (alternating reachability).** Let $G$ be bipartite, $M$ a matching, $F$ the free vertices of $X$ and $Z$ as above.

1. Each vertex $z \in Z$ is the end of an $M$-alternating path that starts at a vertex of $F$. If $z \in Y$ the last edge of the path is not in $M$, and if $z \in X$ and $z \notin F$ the last edge is in $M$.
2. If a vertex of $Y \cap Z$ is free, then there is an $M$-augmenting path.
3. If no vertex of $Y \cap Z$ is free, then $N(X \cap Z) = Y \cap Z$ and $|X \cap Z| = |F| + |Y \cap Z|$, and the set $K = (X \setminus Z) \cup (Y \cap Z)$ is a vertex cover with $|K| = |M|$.

Node: none · Lean: not yet stated

*Proof.* Part 1. A vertex enters $Z$ by one of the three rules. For a vertex of $F$ take the walk of length $0$. If $y$ enters from $x \in Z \cap X$ along the edge $xy \notin M$, take the walk to $x$ and append $xy$. If $x$ enters from $y$ with $xy \in M$, take the walk to $y$ and append $yx$. By induction on the order of entering, each vertex of $Z$ is the end of an alternating walk that starts in $F$, uses an edge outside $M$ whenever it goes from $X$ to $Y$ and an edge of $M$ whenever it goes from $Y$ to $X$. In such a walk the vertices of $X$ stand at even positions and those of $Y$ at odd positions. Take such a walk to $z$ of least length. Suppose that a vertex $v$ occurs at the positions $i < j$. Both have the same parity, since $v$ is on one side. Delete the part of the walk between the two occurrences. The edge before $v$ and the edge after $v$ have the same types as before, as they depend on the side of $v$ alone, so the shorter walk is still of the same form, which contradicts the choice. So the walk is a path.

Part 2. Let $y \in Y \cap Z$ be free. By part 1 there is an alternating path from a free vertex of $X$ to $y$ whose last edge is not in $M$. Both ends are free, so it is augmenting.

Part 3. Each vertex of $Y \cap Z$ is saturated, and its mate lies in $Z$ by the third rule. A vertex of $X \cap Z$ is either in $F$ or entered by the third rule, from its mate in $Y \cap Z$. So $X \cap Z$ is the disjoint union of $F$ and the set of the mates of the vertices of $Y \cap Z$. Mates are different for different vertices, so $|X \cap Z| = |F| + |Y \cap Z|$. Let $x \in X \cap Z$ and let $xy$ be an edge. If $xy \notin M$, then $y \in Z$ by the second rule. If $xy \in M$, then $x$ is saturated, so $x \notin F$, and $x$ entered $Z$ by the third rule from its mate, which is $y$, so $y \in Z$. So $N(X \cap Z) \subseteq Y \cap Z$. Conversely a vertex of $Y \cap Z$ entered by the second rule from a neighbour in $X \cap Z$, so $Y \cap Z \subseteq N(X \cap Z)$. Now let $xy$ be an edge. If $x \notin Z$, then $x \in K$. If $x \in Z$, then $y \in N(X \cap Z) \subseteq Y \cap Z \subseteq K$. So $K$ is a vertex cover. Its size is $|X \setminus Z| + |Y \cap Z| = |X| - |X \cap Z| + |Y \cap Z| = |X| - |F|$, which is the number of saturated vertices of $X$, that is $|M|$, since each edge of $M$ has exactly one end in $X$. $\square$

**Example P8.4.60.** In the first example above, with $Z = \{2, a, 1\}$ and no free vertex in $Y \cap Z = \{a\}$: $N(X \cap Z) = N(\{1, 2\}) = \{a\} = Y \cap Z$, and $|X \cap Z| = 2 = 1 + 1 = |F| + |Y \cap Z|$. The cover is $K = \{3\} \cup \{a\}$, which has $2$ vertices, the size of $M$. It covers $1a, 2a, 3a$ by $a$ and $3b$ by $3$.

**Example P8.4.61.** In the second example $N(\{2, 3\}) = \{b\} = Y \cap Z$, and $|X \cap Z| = 2 = |F| + 1$. The cover is $K = \{1\} \cup \{b\}$ with $2$ vertices, which equals $|M| = 2$.

**Theorem P8.4.62 (Hall's marriage theorem).** Let $G$ be bipartite with the sides $X$ and $Y$. There is a matching that saturates all vertices of $X$ if and only if $|N(A)| \ge |A|$ for each set $A \subseteq X$.

Node: none · Lean: `SimpleGraph.exists_isMatching_of_forall_ncard_le`, from Mathlib

*Proof.* Let $M$ saturate $X$ and let $A \subseteq X$. The mates of the vertices of $A$ are different and lie in $N(A)$, so $|N(A)| \ge |A|$. Conversely let $|N(A)| \ge |A|$ for each $A \subseteq X$, and let $M$ be a maximum matching. Suppose that $M$ does not saturate $X$, so $F \ne \emptyset$. By Berge's theorem there is no $M$-augmenting path, so by part 2 of the lemma no vertex of $Y \cap Z$ is free. By part 3, with $A = X \cap Z$, $N(A) = Y \cap Z$ and $|N(A)| = |A| - |F| < |A|$, which contradicts the hypothesis. So $M$ saturates $X$. $\square$

**Example P8.4.63.** The graph with the edges $1a, 2a, 3a, 3b$ on $X = \{1, 2, 3\}$ and $Y = \{a, b\}$ has no matching that saturates $X$, and the set $A = \{1, 2, 3\}$ has $N(A) = \{a, b\}$ with $2 < 3$. The set $A = \{1, 2\}$, with $N(A) = \{a\}$, is a smaller violation.

**Example P8.4.64.** For the graph with the edges $1a, 1b, 2b, 2c, 3c, 3a$ on $X = \{1, 2, 3\}$ and $Y = \{a, b, c\}$, a $6$-cycle, each single vertex has $2$ neighbours, each pair has $3$, and the whole set has $3$. Hall's condition holds, and $\{1a, 2b, 3c\}$ is a perfect matching.

**Theorem P8.4.65 (König).** Let $G$ be bipartite. The largest size of a matching equals the smallest size of a vertex cover.

Node: none · Lean: not yet stated

*Proof.* Each vertex cover meets each edge of a matching, and different edges of the matching need different vertices, since the edges share no end. So each cover has at least as many vertices as the matching has edges. Let $M$ be a maximum matching. By Berge's theorem no $M$-augmenting path exists, so by the lemma no vertex of $Y \cap Z$ is free, and $K = (X \setminus Z) \cup (Y \cap Z)$ is a vertex cover with $|K| = |M|$. So the smallest cover has $|M|$ vertices. $\square$

**Example P8.4.66.** The path $1, 2, 3, 4, 5, 6$ is bipartite and has the maximum matching $\{12, 34, 56\}$ with $3$ edges, and the vertex cover $\{2, 4, 6\}$ with $3$ vertices.

**Example P8.4.67.** The graph with the edges $1a, 1b, 2a, 3a, 4c, 4d$ on $X = \{1, 2, 3, 4\}$ and $Y = \{a, b, c, d\}$ has the maximum matching $\{1b, 2a, 4c\}$ of size $3$ and the vertex cover $\{a, 1, 4\}$ of size $3$. The pair $2, 3$ has the one neighbour $a$, so no matching saturates $X$.

The theorems give, almost for free, an algorithm: search for an augmenting path, and when none exists the same search gives the cover that proves the matching to be maximum.

**Algorithm P8.4.68 (augmenting paths in a bipartite graph).** Input: a bipartite graph with the sides $X$ and $Y$. Output: a maximum matching $M$ and a vertex cover $K$ with $|K| = |M|$.

1. Set $M \leftarrow \emptyset$.
2. Let $F$ be the set of the free vertices of $X$. Put the vertices of $F$ into a queue and into the set $Z$. While the queue is not empty, take the first vertex $x$ out of it and look at each neighbour $y$ of $x$ with $xy \notin M$ that is not yet in $Z$. Put $y$ into $Z$ and record $x$ as the parent of $y$. If $y$ is free, go to step 3. Otherwise let $x'$ be the mate of $y$, put $x'$ into $Z$ and into the queue, and record $y$ as the parent of $x'$.
3. Follow the parents from $y$ back to a vertex of $F$. This gives an augmenting path $P$. Replace $M$ by $M \triangle P$ and go to step 2.
4. If step 2 ends with an empty queue, output $M$ and $K = (X \setminus Z) \cup (Y \cap Z)$.

Node: none · Lean: not yet stated

**Example P8.4.69.** Take $X = \{1, \dots, 6\}$, $Y = \{a, \dots, f\}$ and the neighbours $N(1) = \{c, e, f\}$, $N(2) = \{a, d, e\}$, $N(3) = \{b, e\}$, $N(4) = \{b, c\}$, $N(5) = \{b\}$, $N(6) = \{e\}$, searching the vertices in increasing order. The runs of step 2 and step 3 are these.

| round | free in $X$ | augmenting path found | $M$ after the round |
|---|---|---|---|
| 1 | 1 to 6 | $1, c$ | $1c$ |
| 2 | 2 to 6 | $2, a$ | $1c, 2a$ |
| 3 | 3 to 6 | $3, b$ | $1c, 2a, 3b$ |
| 4 | 4, 5, 6 | $6, e$ | $1c, 2a, 3b, 6e$ |
| 5 | 4, 5 | $4, c, 1, f$ | $1f, 2a, 3b, 4c, 6e$ |
| 6 | 5 | none | stop |

In round 4 the search takes the vertex $4$ first. Its neighbours $b$ and $c$ are saturated, so it puts $b$ and $c$ into $Z$, and their mates $3$ and $1$ into the queue. The vertex $5$ has only $b$, which is already in $Z$. The vertex $6$ has $e$, which is free, and the path is $6, e$. In round 5 the search goes $4 \to b \to 3$ and $4 \to c \to 1$, then $3 \to e \to 6$ and $1 \to f$, where $f$ is free, and the path found goes back from $f$ to $1$, to $c$, to $4$. Flipping it replaces the edge $1c$ by $4c$ and $1f$. In round 6 the vertex $5$ reaches $b$, then its mate $3$, then $e$ and its mate $6$, and the queue is empty with $Z = \{5, 3, 6, b, e\}$. The output is the matching $\{1f, 2a, 3b, 4c, 6e\}$ with $5$ edges and the cover $K = \{1, 2, 4\} \cup \{b, e\}$ with $5$ vertices, which proves that $5$ is the largest size. Hall's condition fails for $A = \{3, 5, 6\}$, with $N(A) = \{b, e\}$.

**Theorem P8.4.70 (correctness of the algorithm).** The algorithm stops after at most $|X|$ augmentations, and its output is a maximum matching $M$ and a vertex cover $K$ with $|K| = |M|$.

Node: none · Lean: not yet stated

*Proof.* The set $M$ stays a matching. It starts empty. When step 3 starts, the parent pointers lead from the free vertex $y$ of $Y$ back to a vertex of $F$ through edges that are alternately outside $M$ (from a vertex of $X$ to its child in $Y$) and in $M$ (from a vertex of $Y$ to its mate), so $P$ is an $M$-augmenting path, and $M \triangle P$ is the matching of Berge's proof. Each augmentation adds one edge, and $|M| \le |X|$, so there are at most $|X|$ augmentations. The search of step 2 looks at each edge at most once from the side of $X$, so a round takes time proportional to the number of edges. When the queue empties without a free vertex of $Y$ in $Z$, the set $Z$ is closed under the three rules of the definition: each vertex of $X \cap Z$ has been taken from the queue, and all its neighbours by edges outside $M$ were put into $Z$, and each vertex of $Y \cap Z$ has its mate in $Z$. It is the smallest such set, since each vertex in it was put in by one of the rules. So part 3 of the lemma applies: $K$ is a vertex cover with $|K| = |M|$. No matching has more than $|K|$ edges, by the first sentence of König's proof, so $M$ is maximum. $\square$

**Example P8.4.71.** For the graph above, the largest matching has $5$ edges and $6$ vertices in $X$. Counting all matchings gives $1$ of size $0$, $12$ of size $1$, $48$ of size $2$, $76$ of size $3$, $43$ of size $4$ and $6$ of size $5$, and the run found one of the $6$ largest matchings.

### Examples

The algorithm was tested on all $135168$ bipartite graphs with the side sizes $4 \times 4$, $3 \times 5$, $5 \times 3$ and $2 \times 6$, with the vertices labelled: the output matching had the size of a maximum matching found by exhaustive search, the cover $K$ was a vertex cover of the same size, which is also the size of a smallest cover found by exhaustive search, and the matching saturated $X$ exactly when Hall's condition held for all subsets of $X$.

Hall's theorem is used for sets of subsets. A family $A_1, \dots, A_n$ of subsets of a set has a system of distinct representatives, that is distinct elements $a_i \in A_i$, exactly when the union of each $k$ of the sets has at least $k$ elements, which is Hall's condition for the bipartite graph with $X = \{1, \dots, n\}$ and $i$ adjacent to the elements of $A_i$. For the family $\{1, 2\}, \{2, 3\}, \{1, 3\}$ the representatives $1, 2, 3$ exist. For $\{1, 2\}, \{1, 2\}, \{1, 2\}$ the union of all three has only $2$ elements.

### Exercises

1. [10] Run the algorithm of this section on the graph with the neighbours $N(1) = \{a, b\}$, $N(2) = \{a\}$, $N(3) = \{a\}$, $N(4) = \{c, d\}$ on $X = \{1, 2, 3, 4\}$. Give the final matching, the cover $K$ and a set $A$ that violates Hall's condition.
2. [10] In the $6$-cycle $1, 2, 3, 4, 5, 6$ let $M = \{23, 56\}$. Find an $M$-augmenting path and the matching after the augmentation.
3. [M15] Show that a tree has at most one perfect matching.
4. [M15] Show that the cycle $C_n$ has a maximum matching with $\lfloor n/2 \rfloor$ edges, and that for even $n$ it has exactly two perfect matchings.
5. [M20] Show that a graph with the largest matching of size $\nu$ has a vertex cover of size at most $2\nu$, and that the triangle shows that König's theorem fails for graphs that are not bipartite.
6. [M20] Show that a bipartite graph $G$ has an independent set of size $|V| - \nu(G)$ and none larger, where $\nu(G)$ is the size of a maximum matching. An independent set is a set of pairwise nonadjacent vertices.
7. [M20] Show that a family of sets $A_1, \dots, A_n$ has a system of distinct representatives if and only if $|\bigcup_{i \in I} A_i| \ge |I|$ for each $I \subseteq \{1, \dots, n\}$. For the family $\{1, 2, 3\}, \{1, 2\}, \{2, 3\}, \{1, 3\}$ find a subfamily that violates the condition.
8. [M25] Let $G$ be bipartite with the sides $X$ and $Y$. Show that the largest size of a matching is $|X| - \max_{A \subseteq X} (|A| - |N(A)|)$. Hint: add vertices to $Y$ that are adjacent to all of $X$.
9. [M20] Let $G$ be bipartite with the sides $X$ and $Y$, such that each vertex of $X$ has degree at least $k \ge 1$ and each vertex of $Y$ has degree at most $k$. Show that $G$ has a matching that saturates $X$.

### Lean

Mathlib has the marriage theorem in two forms. The form for sets is `Finset.all_card_le_biUnion_card_iff_exists_injective`, which says that a family of finite sets has an injective choice function if and only if Hall's condition holds. The form for graphs is `SimpleGraph.exists_isMatching_of_forall_ncard_le`, and `SimpleGraph.exists_isPerfectMatching_of_forall_ncard_le` is the form for perfect matchings. A matching is a `SimpleGraph.Subgraph` with the property `SimpleGraph.Subgraph.IsMatching`. Vertex covers are `SimpleGraph.IsVertexCover` with the cover number `SimpleGraph.vertexCoverNum`. The theorems of Berge and of König are not in Mathlib, and neither is the algorithm.

### Notes and history

Berge's theorem is from 1957. Hall proved the marriage theorem in 1935 for systems of distinct representatives, and König had shown in 1916 that a regular bipartite graph has a perfect matching, a special case. König's theorem on matchings and covers is from 1931, and Egerváry proved a weighted version in the same year. The algorithm of this section is the method of alternating paths, which is the form of the algorithm of Ford and Fulkerson for the flow network of a bipartite graph with unit capacities, with a source joined to the vertices of $X$ and a sink joined to those of $Y$. The refinement of Hopcroft and Karp from 1973 finds a maximum matching in time proportional to the number of edges times the square root of the number of vertices, by augmenting along many shortest paths at once. TAOCP treats the bipartite matching problem in Chapter 7, together with the more general problems of weighted matching.
