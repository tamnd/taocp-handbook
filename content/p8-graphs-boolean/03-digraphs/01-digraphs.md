---
title: Digraphs and tournaments
follows: "2.3.4.2"
sources: [BoMu08, Knu97]
reads_with: [BoMu08:1, BoMu08:2]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Digraphs and tournaments

### Statement

Once the edges of a graph carry directions, the questions of Chapter 1 return in a harder form: which vertices can be reached from which, and when can every vertex be reached from every other? Reachability is no longer symmetric, so the answer is a structure: the strong components, inside which everything reaches everything, fit together in an acyclic pattern. In a tournament, with one arc between each two vertices, a directed path through all the vertices always exists.

**Definition P8.3.1 (digraph).** A *digraph* $G$ is a finite set $V$ of vertices and a finite family of arcs. Each arc $a$ has a *tail* $t(a)$ and a *head* $h(a)$ in $V$, and it is drawn as an arrow from the tail to the head. Several arcs may have the same tail and head (parallel arcs), and a *loop* is an arc with the tail equal to the head. The *out-degree* $d^+(v)$ is the number of arcs with the tail $v$, and the *in-degree* $d^-(v)$ is the number of arcs with the head $v$. A loop counts once in each.

Lean: Mathlib `Digraph` (defined in Mathlib) is a digraph without parallel arcs; `Quiver` allows parallel arcs.

Two digraphs serve throughout the chapter. The first is not strongly connected, and its table of out-neighbours is the form in which the algorithms of Section 3.2 read a digraph.

**Example P8.3.2.** The digraph $E$ has the vertices $1, \dots, 7$ and the nine arcs $1\to2$, $2\to3$, $3\to1$, $3\to4$, $4\to5$, $5\to6$, $6\to4$, $6\to7$, $1\to7$.

| vertex | out-neighbours | $d^+$ | $d^-$ |
|---|---|---|---|
| 1 | 2, 7 | 2 | 1 |
| 2 | 3 | 1 | 1 |
| 3 | 1, 4 | 2 | 1 |
| 4 | 5 | 1 | 2 |
| 5 | 6 | 1 | 1 |
| 6 | 4, 7 | 2 | 1 |
| 7 | none | 0 | 2 |

**Example P8.3.3.** The digraph $G$ has the vertices $1, 2, 3, 4$ and the arcs $1\to2$, $1\to3$, $2\to3$, $3\to2$, $2\to4$, $3\to4$, $4\to1$. The arcs $2\to3$ and $3\to2$ are antiparallel, which is allowed.

| vertex | out-neighbours | $d^+$ | $d^-$ |
|---|---|---|---|
| 1 | 2, 3 | 2 | 1 |
| 2 | 3, 4 | 2 | 2 |
| 3 | 2, 4 | 2 | 2 |
| 4 | 1 | 1 | 2 |

The columns of both tables obey one rule.

**Proposition P8.3.4 (degree sums).** In each digraph with $m$ arcs, $\sum_v d^+(v) = \sum_v d^-(v) = m$.

Lean: not yet stated in Mathlib in this form.

*Proof.* Each arc has one tail, so it adds $1$ to exactly one out-degree, and one head, so it adds $1$ to exactly one in-degree. $\square$

**Example P8.3.5.** In $E$ the out-degrees $2, 1, 2, 1, 1, 2, 0$ and the in-degrees $1, 1, 1, 2, 1, 1, 2$ both sum to $9$, the number of arcs.

**Example P8.3.6.** In $G$ both sums are $7$, the number of arcs.

Degrees see only the neighbourhood of a vertex, but the questions of this chapter are about travelling along arcs.

**Definition P8.3.7 (directed walk, reachability, connectivity).** A *directed walk* is a sequence $v_0, a_1, v_1, \dots, a_k, v_k$ in which $a_i$ is an arc with the tail $v_{i-1}$ and the head $v_i$. A directed walk with no repeated vertex is a *directed path*, and one with $v_k = v_0$, $k \ge 1$ and no other repeated vertex is a *directed cycle*. The vertex $v$ is *reachable* from $u$ if there is a directed walk from $u$ to $v$, where the walk of length $0$ is allowed. The digraph is *strongly connected* if each vertex is reachable from each other, and *weakly connected* if its underlying graph, which forgets the directions, is connected.

Lean: Mathlib has strong connectivity of a quiver as `Quiver.IsStronglyConnected`.

The two kinds of connectivity differ when directions matter, and $E$ and $G$ fall on opposite sides.

**Example P8.3.8.** In $E$ the vertex $7$ is reachable from $1$ by $1, 7$ and by $1, 2, 3, 4, 5, 6, 7$. The vertex $1$ is not reachable from $7$, since $7$ has no out-arc. So $E$ is weakly connected and not strongly connected.

**Example P8.3.9.** The digraph $G$ is strongly connected: $1\to2\to4\to1$ reaches $1, 2, 4$ in a cycle, and $1\to3$, $3\to 4$ add $3$. The directed cycle on $n$ vertices is strongly connected, and the directed path on $n \ge 2$ vertices is not.

Proving strong connectivity directly means exhibiting $n(n-1)$ walks. A test on subsets looks for a way out of each set instead, and the same proposition shows that mutual reachability cuts the vertices into classes.

**Proposition P8.3.10 (strong components).** The relation "$u$ is reachable from $v$ and $v$ is reachable from $u$" is an equivalence relation on the vertices. Its classes are the *strong components*. A digraph is strongly connected if and only if each non-empty proper subset $S$ of the vertices has an arc that leaves $S$, that is, with the tail in $S$ and the head outside.

Lean: Mathlib has this relation as `Quiver.stronglyConnectedSetoid` and its classes as `Quiver.StronglyConnectedComponent`. The test by leaving arcs is not in Lean yet.

*Proof.* The relation is reflexive by the walk of length $0$, symmetric by its definition, and transitive since two walks join. For the second claim, a walk from inside $S$ to outside must cross the boundary, and the set of vertices reachable from $u$ has no arc leaving it. Let $G$ be strongly connected and $S$ a proper non-empty subset. Take $u \in S$ and $v \notin S$. A directed walk from $u$ to $v$ starts in $S$ and ends outside, so some arc of it leaves $S$. Conversely, suppose that every such $S$ has a leaving arc and fix a vertex $u$. Let $S$ be the set of vertices reachable from $u$. No arc leaves $S$, since its head would be reachable too. So $S$ is not a proper subset, and $S = V$. So $u$ reaches all vertices, and this holds for each $u$. $\square$

**Example P8.3.11.** The strong components of $E$ are $\{1, 2, 3\}$, $\{4, 5, 6\}$ and $\{7\}$. In the first two sets the vertices lie on a directed cycle,.

**Example P8.3.12.** In $G$ take $S = \{4\}$: the arc $4\to1$ leaves it. Take $S = \{1, 2, 3\}$: the arcs $2\to4$ and $3\to4$ leave it. For each proper subset a leaving arc exists, and so $G$ is strongly connected. In $E$ the test fails for $S = \{7\}$, which has no arc out,.

### Proof

Shrink each strong component to a point. The arcs between the points can never lead back, because a cycle of components would let one walk from any of them to any other, and they would be one component.

**Definition P8.3.13 (condensation).** The *condensation* of $G$ has one vertex for each strong component. It has an arc from the component $C$ to the component $C'$ if $C \ne C'$ and some arc of $G$ has its tail in $C$ and its head in $C'$.

**Example P8.3.14.** The condensation of $E$ has the three vertices $A = \{1,2,3\}$, $B = \{4,5,6\}$, $C = \{7\}$ and the arcs $A \to B$ (from $3\to4$), $B \to C$ (from $6\to7$), $A \to C$ (from $1\to7$).

**Example P8.3.15.** The condensation of a strongly connected digraph is a single vertex without arcs. The condensation of a digraph without directed cycle is the digraph itself, since each vertex is its own component.

**Theorem P8.3.16 (condensation).** The condensation of a digraph has no directed cycle.

Lean: not yet stated in Mathlib.

The proof turns a cycle of components into a cycle of vertices; inside a component the vertices can be joined freely.

*Proof.* Suppose that $C_0 \to C_1 \to \dots \to C_k = C_0$ is a directed cycle of the condensation, with $k \ge 2$ since the definition has no loops. For each $i$ some arc of $G$ goes from a vertex $x_i \in C_i$ to a vertex $y_{i+1} \in C_{i+1}$, with indices taken modulo $k$. Inside one component each vertex reaches each other. So from $y_1$ one reaches $x_1$, then $y_2$ by the arc, then $x_2$, and so on, around the cycle, and back to $x_0$ and $y_1$. Hence $y_1 \in C_1$ reaches $x_0 \in C_0$, and $x_0$ reaches $y_1$ by the arc $x_0 \to y_1$. So $C_0$ and $C_1$ contain mutually reachable vertices, they are one strong component, and this contradicts $C_0 \ne C_1$. $\square$

**Example P8.3.17.** In $E$ a cycle of components would need an arc from $C = \{7\}$ back, but $7$ has no out-arc. The three components are in the order $A, B, C$, with all arcs forward.

**Example P8.3.18.** Take the digraph with the arcs $1\to2$, $2\to1$, $2\to3$, $3\to4$, $4\to3$. The components are $\{1,2\}$ and $\{3,4\}$, and the condensation is one arc $\{1,2\} \to \{3,4\}$. Adding the arc $3\to1$ would close a cycle through both and merge the two components into one.

Next come digraphs in which every pair of vertices is joined, as in a round-robin competition, and the question is how much order they must have.

**Definition P8.3.19 (tournament).** A *tournament* on $n$ vertices has exactly one arc between each two vertices, so it is an orientation of $K_n$. The *score* of a vertex is its out-degree. A tournament is *transitive* if $u\to v$ and $v\to w$ always imply $u \to w$.

Lean: not yet defined in Mathlib.

**Example P8.3.20.** The transitive tournament on $\{1, 2, 3, 4\}$ has the arcs $a \to b$ for all $a < b$. Its scores are $3, 2, 1, 0$.

**Example P8.3.21.** The tournament on $\{1, 2, 3\}$ with the arcs $1\to2$, $2\to3$, $3\to1$ is the directed triangle. Its scores are $1, 1, 1$, and it is strongly connected. There are $2^{\binom{n}{2}}$ tournaments on $n$ labelled vertices, which is $8$ for $n = 3$: six of them are transitive and two are directed triangles.

Rédei's theorem says that a path through all vertices never fails to exist. It needs the tournament property: in the digraph with the two arcs $1\to3$ and $2\to3$ no path contains all of $1,2,3$.

**Theorem P8.3.22 (Rédei).** Each tournament has a directed path through all its vertices.

Lean: not yet stated in Mathlib.

The proof inserts one vertex into a path found by induction, and uses the tournament property once: if $x$ does not beat $v_{j-1}$, then $v_{j-1}$ beats $x$.

*Proof.* For $n = 1$ the claim is clear. Let $T$ have $n \ge 2$ vertices, let $x$ be a vertex, and let $v_1 \to v_2 \to \dots \to v_{n-1}$ be a directed path through all vertices of $T - x$. If $x \to v_1$, put $x$ in front. If $v_{n-1} \to x$, put $x$ at the end. Otherwise $v_1 \to x$ and $x \to v_{n-1}$. Let $j$ be the least index with $x \to v_j$. Then $j \ge 2$ since $v_1 \to x$, and $x \to v_{j-1}$ fails, so $v_{j-1} \to x$ by the tournament property. The sequence $v_1, \dots, v_{j-1}, x, v_j, \dots, v_{n-1}$ is a directed path through all vertices. $\square$

**Example P8.3.23.** Take the tournament on $\{1, 2, 3, 4\}$ with the arcs $1\to2$, $2\to3$, $3\to1$, $4\to1$, $2\to4$, $3\to4$. The triangle $1, 2, 3$ has the path $1, 2$, $3$ through the first three vertices. Now insert $x = 4$: the arc $4 \to 1$ shows that $4$ goes in front, and $4, 1, 2, 3$ is a path through all four vertices. Another path is $1, 2, 3, 4$, since $3 \to 4$. The path is not unique here.

**Example P8.3.24.** In a transitive tournament the path is unique: $1, 2, \dots, n$.

Scores sum to a fixed number, and the vertex with the largest score reaches further than its arcs suggest.

**Proposition P8.3.25 (scores and kings).** The scores of a tournament on $n$ vertices sum to $\binom{n}{2}$. A vertex of the largest score reaches each other vertex by a directed path of length at most $2$.

Lean: not yet stated in Mathlib.

*Proof.* The sum is the count of the arcs, which are one for each of the $\binom n2$ pairs. For the second claim, the idea is to compare scores: a vertex that failed to reach some $y$ in two steps would be beaten by $y$ together with all its own out-neighbours, so $y$ would score more. Let $x$ have the largest score $s$ and let $y \ne x$ be a vertex. If $x \to y$, the claim holds with length $1$. Otherwise $y \to x$. Suppose that no out-neighbour $z$ of $x$ has $z \to y$. Then $y \to z$ for each of the $s$ out-neighbours $z$ of $x$, and also $y \to x$, so the score of $y$ is at least $s + 1$. This contradicts the choice of $x$. So some out-neighbour $z$ of $x$ has $z \to y$, and $x \to z \to y$. $\square$

**Example P8.3.26.** In the tournament of Example P8.3.23 the scores of the vertices $1, 2, 3, 4$ are $1, 2, 2, 1$: vertex $2$ beats $3$ and $4$, vertex $3$ beats $1$ and $4$, vertex $1$ beats $2$, vertex $4$ beats $1$. The sum is $6 = \binom42$. Vertex $2$ has the largest score and reaches $1$ by $2 \to 3 \to 1$ in two steps.

### Examples

**Example P8.3.27.** For $n = 3$ a tournament is either transitive, with the scores $0, 1, 2$, or a directed triangle, with the scores $1, 1, 1$. So there are $2$ tournaments on $3$ vertices up to isomorphism, and $2$ sorted score sequences. For $n = 1, \dots, 5$ the numbers of tournaments up to isomorphism are $1, 1, 2, 4, 12$, and for $n = 1, \dots, 6$ the numbers of sorted score sequences are $1, 1, 2, 4, 9, 22$.

**Example P8.3.28.** The number of strongly connected digraphs without loops and parallel arcs on $n$ labelled vertices is $1, 1, 18, 1606$ for $n = 1, 2, 3, 4$. For $n = 3$ there are $2^6 = 64$ digraphs, of which $18$ are strongly connected.

### Exercises

Exercise 1 uses every definition on one small digraph and is the place to start. Exercise 8 tests the proof of the condensation theorem, Exercises 4 to 6 go further into tournaments, and Exercise 7 reproduces the count of Example P8.3.28.

1. [10] Give the in-degree and the out-degree of each vertex of the digraph with the arcs $1\to2$, $1\to3$, $2\to3$, $3\to4$, $4\to2$, $4\to5$. List its strong components and draw the condensation.
2. [M15] Let $n \ge 2$. Show that a digraph with an arc from each vertex to the next one, $v_1\to v_2\to\dots\to v_n$, and an arc $v_n \to v_1$ is strongly connected, and that removing any arc leaves a digraph that is weakly connected and not strongly connected.
3. [M20] Show that a digraph is strongly connected if and only if it has a closed directed walk that passes through every vertex.
4. [M25] The scores $s_1 \le \dots \le s_n$ of a tournament satisfy $\sum_{i \le k} s_i \ge \binom{k}{2}$ for each $k$, with equality for $k = n$. Prove this, and list the sorted score sequences for $n = 4$ that satisfy it.
5. [M20] Show that a tournament is transitive if and only if it has no directed cycle of length $3$, and if and only if its scores are $0, 1, \dots, n - 1$ in some order.
6. [M25] Show that a strongly connected tournament on $n \ge 3$ vertices has a directed cycle of length $3$.
7. [M25] Show that exactly $18$ of the $64$ digraphs without loops and parallel arcs on the labelled vertices $1, 2, 3$ are strongly connected. Hint: a strongly connected digraph on $3$ vertices has a directed cycle through all vertices or two directed $2$-cycles that share a vertex.
8. [M20] Let $G$ be a digraph and $G'$ its condensation. Show that the strong components of $G'$ are single vertices, and that $G'$ has a vertex with in-degree $0$ and a vertex with out-degree $0$.

### Lean

Mathlib defines digraphs, with and without parallel arcs, and for quivers it has strong connectivity and the strong components, so the basic vocabulary can be used in Lean as it stands. The condensation, the theorem of Rédei and the facts about scores have no Lean statement yet.

### Notes and history

The strong components and the condensation are old tools of the theory of automata and of the analysis of programs. The theorem of Rédei is from 1934. The names king and score come from the language of tournaments in which a game is played between each pair of players. TAOCP Section 2.3.4.2 gives the terms of a digraph. `BoMu08` Chapters 1 and 2 treat the digraphs and the tournaments.
