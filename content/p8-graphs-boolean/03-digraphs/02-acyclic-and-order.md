---
title: Acyclic digraphs and order
follows: "2.2.3"
sources: [BoMu08, Knu97]
reads_with: [BoMu08:2]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Acyclic digraphs and order

### Statement

A digraph without a directed cycle describes a set of tasks in which each arc says "this task comes before that one". The main fact is that the tasks can always be listed so that all arcs go forward, and the proof is an algorithm: take a task that nothing precedes, and repeat.

**Definition P8.3.29 (acyclic digraph).** A digraph is *acyclic* if it has no directed cycle. A loop is a directed cycle of length $1$, so an acyclic digraph has no loop. A vertex with in-degree $0$ is a *source*, and a vertex with out-degree $0$ is a *sink*.

Lean: not yet stated in Mathlib.

**Example P8.3.30.** The digraph $D$ has the vertices $1, \dots, 7$ and the arcs $3\to1$, $6\to1$, $6\to7$, $1\to2$, $7\to2$, $7\to4$, $2\to5$, $4\to5$. It is acyclic. Its sources are $3$ and $6$, and its only sink is $5$.

| vertex | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| out-neighbours | 2 | 5 | 1 | 5 | none | 1, 7 | 2, 4 |
| in-degree | 2 | 2 | 0 | 1 | 2 | 0 | 1 |

**Example P8.3.31.** Each tree with its edges directed away from a chosen vertex is acyclic. The digraph with the arcs $1\to2$, $2\to3$, $3\to1$ is not, and the digraph with the single arc $4\to4$ is not.

Such a list must begin with a vertex that no arc enters, so the first fact needed is that one exists.

**Lemma P8.3.32 (sources and sinks).** A finite acyclic digraph with at least one vertex has a source and a sink.

Lean: not yet stated in Mathlib.

*Proof.* The idea is to take a longest directed path and show that it cannot be extended. A directed path has no repeated vertex, so it has at most $n$ vertices, and a path of greatest length exists. Let $v_0, \dots, v_k$ be such a path. Suppose that $v_k$ has an out-arc to $u$. If $u = v_i$ for some $i$, the arc closes a directed cycle. Otherwise $v_0, \dots, v_k, u$ is a longer path. Both cases are impossible, so $v_k$ is a sink. The same argument applied to arcs entering $v_0$ shows that $v_0$ is a source. $\square$

**Example P8.3.33.** In $D$ the longest directed paths have the form $3, 1, 2, 5$ (length $3$) and $6, 7, 4, 5$ (length $3$). They start at a source and end at the sink $5$.

**Example P8.3.34.** In a directed path $1\to2\to3$ the only longest path is the whole digraph, with the source $1$ and the sink $3$.

The list of tasks has a name.

**Definition P8.3.35 (topological order).** A *topological order* of a digraph is a list of all its vertices, each once, such that every arc goes from an earlier vertex to a later one.

Lean: not yet stated in Mathlib.

**Example P8.3.36.** The list $3, 6, 1, 7, 2, 4, 5$ is a topological order of $D$. The list $3, 1, 6, 7, 2, 4, 5$ is another one. The list $1, 3, 6, 7, 2, 4, 5$ is not, since the arc $3\to1$ goes backward.

**Example P8.3.37.** A digraph with a directed cycle has no topological order: on the cycle $a \to b \to c \to a$ the arc $c \to a$ would need $c$ before $a$, while the other arcs force $a$ before $c$.

So a cycle is an obstruction, and the theorem says that it is the only one.

**Theorem P8.3.38 (Existence of a topological order).** A finite digraph has a topological order if and only if it is acyclic.

Lean: not yet stated in Mathlib.

*Proof.* One direction is a position count, and the other removes a source and uses induction. Let a topological order exist, and let $v_0 \to v_1 \to \dots \to v_k = v_0$ be a directed cycle. Each arc goes to a later position, so the position of $v_0$ is smaller than the position of $v_k = v_0$, which is absurd. So the digraph is acyclic. Conversely, let $G$ be acyclic with $n$ vertices. Induct on $n$. For $n = 0$ the empty list works. For $n \ge 1$ the digraph has a source $s$ by Lemma P8.3.32. The digraph $G - s$ is acyclic with $n - 1$ vertices, so it has a topological order. Put $s$ in front of it. Each arc of $G$ either has the tail $s$ and goes to a later position, or lies in $G - s$ and goes forward there, and no arc has the head $s$. $\square$

**Example P8.3.39.** The proof applied to $D$ removes the source $3$, then the source $6$ of $D - 3$, then the source $1$, and so on, and it gives $3, 6, 1, 7, 2, 4, 5$.

**Example P8.3.40.** A digraph may have many topological orders. The digraph with the vertices $1, 2, 3$ and no arcs has all $6$ lists. The digraph with the arcs $1\to2$, $2\to3$ has one.

### Proof

The proof of Theorem P8.3.38 removes sources one at a time, and rebuilding the digraph after each removal would be wasteful. The algorithm below keeps for each vertex $v$ a counter $c_v$, the number of arcs into $v$ that have not been used yet, and a queue $Q$ of the vertices whose counter is $0$. The input is a digraph on the vertices $1, \dots, n$ with its lists of out-neighbours, and each pass of the `while` loop is one round.

```text
SourceRemoval(G):                    -- vertices 1..n, out-neighbour lists
  for v := 1 to n: c[v] := in-degree of v
  Q := the v with c[v] = 0, in increasing order
  k := 0
  while Q is not empty
    v := remove the front of Q
    k := k + 1; out[k] := v
    for each arc v -> u
      c[u] := c[u] - 1
      if c[u] = 0: put u at the end of Q
  if k = n: return out               -- a topological order
  else: report a directed cycle
```

**Example P8.3.41.** On $D$ the run starts with $c = (2, 2, 0, 1, 2, 0, 1)$ for the vertices $1, \dots, 7$ and $Q = [3, 6]$.

| round | output $v$ | arcs examined | $Q$ after |
|---|---|---|---|
| 1 | 3 | $3\to1$: $c_1 = 1$ | 6 |
| 2 | 6 | $6\to1$: $c_1 = 0$; $6\to7$: $c_7 = 0$ | 1, 7 |
| 3 | 1 | $1\to2$: $c_2 = 1$ | 7 |
| 4 | 7 | $7\to2$: $c_2 = 0$; $7\to4$: $c_4 = 0$ | 2, 4 |
| 5 | 2 | $2\to5$: $c_5 = 1$ | 4 |
| 6 | 4 | $4\to5$: $c_5 = 0$ | 5 |
| 7 | 5 | none | empty |

The output is $3, 6, 1, 7, 2, 4, 5$ and $k = 7 = n$. Vertex $1$ waits in the first round because it still has an unused arc into it, and enters $Q$ only when the second arc has been examined.

**Example P8.3.42.** On the digraph with the arcs $1\to2$, $2\to3$, $3\to2$ the run starts with $c = (0, 2, 1)$ and $Q = [1]$. The first round outputs $1$ and sets $c_2 = 1$, and $Q$ is empty. Then $k = 1 < 3$, and the algorithm reports a cycle. The vertices $2, 3$ are the ones that remain: each waits for the other.

**Theorem P8.3.43 (source-removal algorithm).** The source-removal algorithm terminates after $O(n + m)$ steps for a digraph with $n$ vertices and $m$ arcs. If the digraph is acyclic, the output is a topological order. If not, the algorithm ends with $k < n$.

Lean: not yet stated in Mathlib.

*Proof.* There are two things to show, the cost and the correctness, and the second rests on an invariant for the counters.

The cost is one visit per vertex and per arc. Each vertex enters $Q$ at most once, since it enters when $c$ reaches $0$ or at the start, and $c$ only decreases. Each arc is examined once, when its tail is removed. So the cost is the set-up of the counters, which reads each list once in $O(n + m)$ steps, plus at most $n$ removals plus $m$ examinations.

For correctness the claim is that at each moment $c_u$ equals the number of arcs into $u$ whose tail has not yet been output. This holds at the start and each examination keeps it. When $v$ is output, $c_v = 0$, so all tails of arcs into $v$ were output before $v$. Hence in the output, each arc between two output vertices goes forward. Let the algorithm stop with $k = n$. Then every vertex is output, every arc goes forward, and the output is a topological order. By Theorem P8.3.38 the digraph is acyclic.

Now let $k < n$ at the end. The set $U$ of vertices not output is not empty and $Q$ is empty, so each $u \in U$ has $c_u > 0$. Hence each $u \in U$ has an arc into it from a vertex of $U$. Walking backward along such arcs inside $U$ must repeat a vertex, and it gives a directed cycle. So an acyclic digraph always ends with $k = n$. $\square$

**Example P8.3.44.** A digraph with $n = 7$ and $m = 8$, such as $D$, takes $7$ removals and $8$ examinations. The count does not depend on the order of the queue.

**Example P8.3.45.** For the digraph of Example P8.3.42 the set-up gives $3$ counters, and the `while` loop makes one removal and one examination.

A digraph usually has many topological orders, and the number of them is a measure of how little the arcs force. For a poset, which is a transitive acyclic digraph, these orders are the *linear extensions*, and $e(G)$ will denote their number.

**Definition P8.3.46 (linear extension).** A *partial order* on a finite set is a relation $<$ that is irreflexive and transitive. A *linear extension* is a list of the elements in which $a$ comes before $b$ whenever $a < b$. The digraph with an arc $a \to b$ for each pair $a < b$ is acyclic, and its topological orders are the linear extensions.

Lean: Mathlib has `PartialOrder`, and `extend_partialOrder` extends a partial order to a linear order. The count of linear extensions is not in Lean yet.

**Example P8.3.47.** The poset $N$ on $\{1, 2, 3, 4\}$ with $1 < 3$, $2 < 3$, $2 < 4$ has $5$ linear extensions: $1,2,3,4$ and $1,2,4,3$ and $2,1,3,4$ and $2,1,4,3$ and $2,4,1,3$. Each list starts with $1$ or $2$, and $3$ comes after both $1$ and $2$, and $4$ after $2$.

**Example P8.3.48.** For the digraph $D$ of Example P8.3.30 the number is $e(D) = 14$. The last vertex is $5$. For the other six vertices the first must be $3$ or $6$. If it is $3$, then $6$ comes next, and the four vertices $1, 7, 2, 4$ with $1 < 2$, $7 < 2$, $7 < 4$ give $5$ lists, as in the poset $N$ of Example P8.3.47. If the first is $6$, the five vertices $3, 1, 7, 2, 4$ with $3 < 1 < 2$, $7 < 2$, $7 < 4$ give $9$ lists. So $e(D) = 5 + 9 = 14$.

Counting by cases is slow, but for forests there is a closed formula.

**Theorem P8.3.49 (forests).** Let $F$ be a rooted forest on $n$ vertices, with the arcs directed from each vertex to its children, and let $h(v)$ be the number of vertices in the subtree of $v$, including $v$. Then $e(F) = n! / \prod_v h(v)$.

Lean: not yet stated in Mathlib.

*Proof.* Induction on $n$: the root of a single tree comes first, and several trees are shuffled. For $n = 0$ the value is $1$. Let $n \ge 1$. Suppose that $F$ is one tree with the root $r$. Each topological order starts with $r$, and the rest is a topological order of $F - r$, which has $n - 1$ vertices. The values $h(v)$ for $v \ne r$ are the same in $F - r$, and $h(r) = n$. So $e(F) = (n-1)!/\prod_{v \ne r} h(v) = n!/\prod_v h(v)$. Suppose that $F$ has trees $T_1, \dots, T_k$ with $k \ge 2$ and sizes $n_1, \dots, n_k$. A topological order of $F$ is a choice of the positions of the $k$ trees (a shuffle), which can be made in $n!/(n_1! \cdots n_k!)$ ways, followed by a topological order of each tree. So $e(F) = \frac{n!}{\prod n_i!} \prod e(T_i)$. Each $T_i$ has fewer than $n$ vertices, so $e(T_i) = n_i!/\prod_{v \in T_i} h(v)$, and the product gives the claim. $\square$

**Example P8.3.50.** Let the root $1$ have the children $2, 3$, let $2$ have the children $4, 5$, and let $3$ have the child $6$. The sizes of the subtrees are $h = 6, 3, 2, 1, 1, 1$ for the vertices $1, 2, 3, 4, 5, 6$. So $e = 720/36 = 20$.

**Example P8.3.51.** A chain of $n$ vertices has $h = n, n-1, \dots, 1$ and $e = 1$. A forest of $n$ isolated vertices has $h = 1$ for all and $e = n!$. These are the two extremes: the arcs force everything, or nothing.

Section 3.1 asked which vertices can reach which. For a fixed digraph that question is asked many times, and a matrix answers it by a look-up.

**Definition P8.3.52 (reachability matrix).** Let $A$ be the $0$-$1$ matrix with $A_{ij} = 1$ if there is an arc $i \to j$. The *reachability matrix* is the matrix $R$ with $R_{ij} = 1$ if $j$ is reachable from $i$ (and $R_{ii} = 1$ always), and $R_{ij} = 0$ otherwise.

Lean: not yet stated in Mathlib.

**Example P8.3.53.** For the digraph $W$ with the arcs $1\to2$, $2\to3$, $4\to3$, $3\to1$ the matrix $R$ is below. Row $i$ lists the vertices reachable from $i$.

| | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 0 |
| 2 | 1 | 1 | 1 | 0 |
| 3 | 1 | 1 | 1 | 0 |
| 4 | 1 | 1 | 1 | 1 |

**Example P8.3.54.** For an acyclic digraph, $R$ is a partial order together with the diagonal. For the path $1\to2\to3$ the matrix has $1$ on and above the diagonal and $0$ below.

Warshall's method computes $R$ by allowing one more vertex at a time as an inner vertex of the walks. Set $R^{(0)}_{ij} = 1$ if $i = j$ or there is an arc $i \to j$. For $k = 1, \dots, n$ set $R^{(k)}_{ij} = R^{(k-1)}_{ij} \lor (R^{(k-1)}_{ik} \land R^{(k-1)}_{kj})$ for all $i, j$. The theorem says what the matrices mean.

**Theorem P8.3.55 (Warshall).** For $0 \le k \le n$, $R^{(k)}_{ij} = 1$ if and only if there is a directed walk from $i$ to $j$ all of whose inner vertices lie in $\{1, \dots, k\}$. So $R^{(n)} = R$, and the algorithm takes $O(n^3)$ steps.

Lean: not yet stated in Mathlib.

*Proof.* Induction on $k$: a path either avoids $k$ or passes through it once and splits there. A walk can be shortened to a path with the same ends and with inner vertices from the same set, so the claim is the same for paths. For $k = 0$ the paths without inner vertices are the paths of length $0$ and $1$, which are the entries of $R^{(0)}$. Let the claim hold for $k - 1$. Take a path from $i$ to $j$ with inner vertices in $\{1, \dots, k\}$. If $k$ is not an inner vertex, then $R^{(k-1)}_{ij} = 1$. If $k$ is an inner vertex, it occurs once, and it cuts the path into a path from $i$ to $k$ and a path from $k$ to $j$, both with inner vertices in $\{1, \dots, k-1\}$. So $R^{(k-1)}_{ik} = R^{(k-1)}_{kj} = 1$. Conversely, if $R^{(k-1)}_{ij} = 1$, the same path serves. If $R^{(k-1)}_{ik} = R^{(k-1)}_{kj} = 1$, joining the two paths gives a walk from $i$ to $j$ with inner vertices in $\{1, \dots, k\}$. The update is one operation for each of the $n^2$ entries and each of the $n$ values of $k$. $\square$

**Example P8.3.56.** On $W$ the matrices $R^{(0)}$ to $R^{(4)}$ have these rows.

| $k$ | row 1 | row 2 | row 3 | row 4 |
|---|---|---|---|---|
| 0 | 1100 | 0110 | 1010 | 0011 |
| 1 | 1100 | 0110 | 1110 | 0011 |
| 2 | 1110 | 0110 | 1110 | 0011 |
| 3 | 1110 | 1110 | 1110 | 1111 |
| 4 | 1110 | 1110 | 1110 | 1111 |

In the step $k = 1$ only row $3$ changes, since only $3$ has an arc into $1$ and row $1$ is $1100$. In the step $k = 3$ all rows with a $1$ in column $3$ take the row $3$. The step $k = 4$ changes nothing because no vertex has an arc into $4$.

**Example P8.3.57.** The strong components follow from $R$: $u$ and $v$ are in one component when $R_{uv} = R_{vu} = 1$. In Example P8.3.53 this gives $\{1, 2, 3\}$ and $\{4\}$.

Finally the finiteness assumption is dropped. In an infinite digraph the question changes: if infinitely many vertices can be reached from $r$, must an infinite path start at $r$? The answer needs one hypothesis, a finite number of choices at each step.

**Theorem P8.3.58 (infinity lemma).** Let $G$ be a digraph, possibly infinite, in which each vertex has finite out-degree. Let $r$ be a vertex from which infinitely many vertices are reachable. Then $G$ has an infinite directed path $r = v_0 \to v_1 \to v_2 \to \dots$ with distinct vertices.

Lean: Mathlib has an order form, `exists_seq_covby_of_forall_covby_finite` in `Mathlib/Order/KonigLemma.lean`: in a strongly atomic partial order in which each element is covered by finitely many elements, an element with infinitely many elements above it starts an infinite chain of covers. The digraph form is not in Lean yet.

*Proof.* The path is built one vertex at a time, always moving to an out-neighbour from which infinitely many vertices remain reachable. Call a directed path $v_0, \dots, v_i$ *good* if infinitely many vertices can be reached from $v_i$ by directed paths that contain no vertex of $v_0, \dots, v_{i-1}$. The path with the one vertex $r$ is good. Let $P = v_0, \dots, v_i$ be good and let $X$ be the infinite set of vertices $x \ne v_i$ that are reached in this way. Each $x \in X$ is the end of a path $v_i, w, \dots, x$ whose second vertex $w$ is an out-neighbour of $v_i$ that is not in $P$. There are finitely many such $w$ and infinitely many $x$, so some $w$ serves infinitely many $x$. The part of each such path from $w$ on contains no vertex of $v_0, \dots, v_{i-1}$, and it does not contain $v_i$ since a path has no repeated vertex. So $v_0, \dots, v_i, w$ is good. Repeating this step gives good paths of each length, each one extending the one before, and so an infinite directed path with distinct vertices. $\square$

**Example P8.3.59.** Let the vertices be $0, 1, 2, \dots$ and the arcs $i \to i + 1$ and $i \to i + 2$. The out-degree is $2$ and infinitely many vertices are reachable from $0$. The path $0, 1, 2, \dots$ exists. The infinite path $0, 2, 4, \dots$ also exists.

**Example P8.3.60.** The condition on the out-degree is needed: a vertex with infinitely many out-neighbours can reach infinitely many vertices without starting any infinite path. Exercise 3.2-11 asks for such a digraph, and the proof above shows where it breaks, at the pigeonhole step on the finitely many $w$.

### Examples

Counting acyclic digraphs by hand for three vertices uses the number of edges of the underlying graph.

**Example P8.3.61.** Take the digraphs without loops and parallel arcs on the labelled vertices $1, 2, 3$. For $n = 3$ there are $25$ acyclic ones. By the number of edges of the underlying graph: $0$ edges give $1$ digraph. One edge can be chosen in $3$ ways and oriented in $2$, so $6$ digraphs. Two edges can be chosen in $3$ ways and oriented in $4$, so $12$ digraphs. All three edges can be oriented in $8$ ways, and $2$ of these are directed triangles, so $6$ digraphs. Antiparallel pairs are cycles, so they do not occur. The total is $1 + 6 + 12 + 6 = 25$. The numbers for $n = 1, 2, 3, 4$ are $1, 3, 25, 543$.

**Example P8.3.62.** Of the $25$ acyclic digraphs on $\{1, 2, 3\}$, exactly $12$ have a unique topological order: for each of the $6$ lists $a, b, c$ they contain the arcs $a\to b$, $b\to c$, and the arc $a \to c$ may be present or not.

### Exercises

Exercises 1 and 7 run the two algorithms by hand and are the place to start. Exercises 2, 3 and 5 test the proofs of Lemma P8.3.32 and Theorems P8.3.38 and P8.3.43, and Exercise 11 shows why the infinity lemma needs finite out-degrees. Exercise 10 leads furthest.

1. [10] Run the source-removal algorithm on the digraph with the arcs $1\to2$, $1\to3$, $2\to4$, $3\to4$, $4\to5$, $6\to3$ and give the output. How many topological orders does it have?
2. [M20] Show that each finite acyclic digraph with at least one vertex has a source, without using longest paths: walk backward along arcs.
3. [M25] Show that an acyclic digraph has exactly one topological order if and only if it has a directed path through all its vertices.
4. [M22] Show that an acyclic digraph with $n$ vertices and no parallel arcs has at most $\binom n2$ arcs, with equality if and only if it is a transitive tournament.
5. [M15] Show that on an acyclic digraph the source-removal algorithm examines each arc exactly once and that it examines no arc of a digraph in which every vertex lies on a directed cycle.
6. [M20] Let the root $1$ have the children $2, 3, 4$ and let $2$ have the child $5$. Find the number of topological orders of this forest by Theorem P8.3.49 and by direct counting.
7. [M25] Run the closure algorithm on the digraph with the arcs $1\to2$, $2\to3$, $3\to4$, $5\to4$, $4\to2$. Give $R$ and the strong components.
8. [M22] In the closure algorithm the update may be done in place, in one matrix. Show that the result does not change.
9. [M25] Show that the reachability matrix of an acyclic digraph is antisymmetric, and that every finite partial order is the reachability relation of an acyclic digraph.
10. [M30] The poset $C_n$ has the elements $a_1, \dots, a_n, b_1, \dots, b_n$ with $a_1 < a_2 < \dots < a_n$, $b_1 < b_2 < \dots < b_n$ and $a_i < b_i$ for each $i$. Show that the number of its linear extensions is $\frac{1}{n+1}\binom{2n}{n}$ and verify it for $n \le 4$.
11. [M25] Give an infinite digraph with a vertex of infinite out-degree from which infinitely many vertices are reachable, and that has no infinite directed path.
12. [M25] Show that a finite digraph in which each vertex has out-degree at least $1$ has a directed cycle.
13. [M20] Count the acyclic digraphs without loops and parallel arcs on $\{1, 2, 3, 4\}$ that have no arc. Count those that have exactly one arc, and those that have exactly two arcs.

### Lean

Mathlib has partial orders and proves that each partial order extends to a linear order. It also has an order form of the infinity lemma. The acyclic digraph, the topological order, the number of linear extensions and the algorithm of Warshall have no Lean statement yet.

### Notes and history

The topological order is the object of TAOCP Section 2.2.3, and the source-removal algorithm follows the method of that section. The method of Warshall is from 1962. TAOCP Section 2.3.4.3 treats the infinity lemma. `BoMu08` Chapter 2 treats the acyclic digraph.
