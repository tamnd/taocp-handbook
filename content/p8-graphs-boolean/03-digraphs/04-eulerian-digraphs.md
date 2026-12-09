---
title: Eulerian digraphs and de Bruijn cycles
follows: "2.3.4.2"
sources: [BoMu08, Knu97]
reads_with: [BoMu08:2, BoMu08:6]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Eulerian digraphs and de Bruijn cycles

### Statement

For a graph, an Euler circuit exists when every degree is even; for a digraph the condition is a balance: a circuit enters each vertex as often as it leaves it. Balance settles whether a circuit exists. How many there are is a deeper question, and its answer ties this section to the last one: the number of Euler circuits is a product of the number of oriented trees and some factorials, so the matrix-tree theorem counts circuits. Applied to the digraph of words of a fixed length, the count gives the cycles of de Bruijn.

**Definition P8.3.90 (Euler circuit).** An *Euler circuit* of a digraph is a closed directed walk that uses each arc exactly once. Two circuits are the same if one is a rotation of the other, that is, if they have the same cyclic sequence of arcs. Parallel arcs are different arcs. Let $\mathrm{ec}(G)$ be the number of Euler circuits of $G$.

Lean: not yet stated in Mathlib.

Parallel arcs matter in the count, as the second digraph below shows: two arcs each way between two vertices already give two circuits.

**Example P8.3.91.** The digraph with the vertices $1, 2, 3$ and the arcs $1\to2$, $2\to3$, $3\to1$ has one Euler circuit, the triangle. The digraph with the vertices $1, 2$ and the arcs $1\to2$ (called $a$ and $b$) and $2\to1$ (called $c$ and $d$) has two Euler circuits: $a, c, b, d$ and $a, d, b, c$.

| arc | tail | head |
|---|---|---|
| $a$ | 1 | 2 |
| $b$ | 1 | 2 |
| $c$ | 2 | 1 |
| $d$ | 2 | 1 |

**Example P8.3.92.** The digraph $G$ of Example P8.3.3 has no Euler circuit, since vertex $1$ has out-degree $2$ and in-degree $1$.

Balance is necessary, and it is nearly sufficient: a balanced digraph may still fall apart into pieces, and that is the only obstruction.

**Lemma P8.3.93 (balanced and connected).** Let $G$ be a balanced digraph. If $G$ is weakly connected, it is strongly connected.

Lean: not yet stated in Mathlib.

*Proof.* The idea is to count arc ends in the set $S$ of vertices reachable from a vertex $u$. No arc leaves $S$ by the definition of $S$, and balance will show that no arc enters it either. The sum of $d^+(v)$ over $v \in S$ equals the number of arcs with the tail in $S$, which is the number of arcs inside $S$. The sum of $d^-(v)$ over $v \in S$ is the number of arcs inside $S$ plus the number of arcs that enter $S$. By balance the two sums are equal, so no arc enters $S$. With no arc leaving or entering, $S$ is a union of weak components, and as $G$ is weakly connected, $S = V$. $\square$

**Example P8.3.94.** The directed triangle is balanced and weakly connected, and it is strongly connected. The digraph with the arcs $1\to2$, $2\to1$, $3\to4$, $4\to3$ is balanced and not weakly connected, so the hypothesis of connection cannot be dropped.

**Example P8.3.95.** The digraph with the arcs $1\to2$, $1\to3$, $2\to3$ is weakly connected and not strongly connected, and it is not balanced, so balance cannot be dropped either.

The count also needs a first in-tree, so that the formula is not a product with a zero factor.

**Lemma P8.3.96 (in-trees exist).** Let $G$ be strongly connected and let $w$ be a vertex. Then $G$ has a spanning in-tree with root $w$.

Lean: not yet stated in Mathlib.

*Proof.* Let each vertex step along a shortest path towards $w$. For each vertex $v \ne w$ choose a shortest directed path from $v$ to $w$ and let $a_v$ be its first arc. The head of $a_v$ is nearer to $w$ by one step, since the rest of a shortest path is a shortest path. So following the arcs $a_v$ from any vertex ends at $w$ after $\mathrm{dist}(v, w)$ steps. The arcs $a_v$ have one out-arc at each $v \ne w$, none at $w$, and reach $w$ from everywhere. Reversed, they are an arborescence with root $w$ by Proposition P8.3.66. $\square$

**Example P8.3.97.** In the directed triangle $1\to2\to3\to1$ the in-tree with root $1$ is $\{2\to3, 3\to1\}$.

**Example P8.3.98.** In $K_3^*$ (all six arcs between three vertices) the vertex $1$ has three in-trees: $\{2\to1, 3\to1\}$, $\{2\to3, 3\to1\}$, $\{3\to2, 2\to1\}$.

Now the count itself. It has a simple shape: choose an in-tree, then order the remaining out-arcs at each vertex.

**Theorem P8.3.99 (BEST).** Let $G$ be a balanced digraph with at least one arc and no isolated vertex, and let $w$ be a vertex. Let $t_w$ be the number of spanning in-trees of $G$ with the root $w$ and $d(v) = d^+(v)$. Then $$\mathrm{ec}(G) = t_w \prod_{v} (d(v) - 1)!.$$ In particular $G$ has an Euler circuit if and only if it is weakly connected.

Lean: not yet stated in Mathlib.

### Proof

Euler circuits correspond to pairs: an in-tree, and an order of the out-arcs at each vertex. The last arc by which a circuit leaves each vertex other than the root forms the in-tree, and conversely an in-tree with such orders tells which arc to take next. The proof builds the two maps in turn and then counts.

*Proof of Theorem P8.3.99.* Fix an arc $e_0$ with the tail $w$. Each Euler circuit has one rotation that starts with $e_0$, so $\mathrm{ec}(G)$ is the number of arc sequences $e_0, e_1, \dots, e_{m-1}$ that are closed directed walks using each arc once. Such a walk starts and ends at $w$. For a vertex $v$, the *exit order* of the walk at $v$ is the list of the arcs with the tail $v$ in the order in which the walk uses them. For $v = w$ it starts with $e_0$.

Step 1, from a walk to a pair. Let $a_v$ be, for $v \ne w$, the last arc of the exit order at $v$. The arcs $a_v$ form a spanning in-tree with root $w$, as follows. Let $s_v$ be the time of the last exit from $v$, that is, the step that uses $a_v$. Let $u$ be the head of $a_v$. If $u \ne w$, the walk is at $u$ after the step $s_v$ and ends at $w \ne u$, so it leaves $u$ later, and $s_u > s_v$. So along $v, u, \dots$ the times strictly increase, the chain cannot repeat a vertex, and it ends at the only vertex without a chosen arc, which is $w$. So each $v$ reaches $w$ along the arcs $a_v$, and these arcs form an in-tree. The exit order at $v \ne w$ has the tree arc last. The other $d(v) - 1$ arcs are in any order, and at $w$ the arcs other than $e_0$ are in any order after $e_0$.

Step 2, from a pair to a walk. Let $T$ be a spanning in-tree with root $w$, and give each vertex an order of its out-arcs, with $e_0$ first at $w$ and the tree arc last at each $v \ne w$. Start at $w$ and repeat: at the current vertex, take the first out-arc that is not yet used, in its order, and move along it. Stop when no such arc exists. Suppose that the walk is stuck at $v \ne w$. Then it has entered $v$ one more time than it left it, so the number of entries is at most $d^-(v) = d^+(v)$ and the number of exits is at most $d^+(v) - 1$, which leaves an unused out-arc. So the walk stops only at $w$, and then all out-arcs of $w$ are used. Since the walk starts and ends at $w$ it entered $w$ as often as it left it, that is $d^+(w) = d^-(w)$ times, so all arcs into $w$ are used.

The claim is that all arcs are used. Suppose that a vertex has an unused out-arc, and choose such a vertex $v$. It is not $w$. In its exit order the tree arc is last, so the tree arc $a_v$ is unused. Its head $u$ then has an unused in-arc. If $u = w$ this contradicts the use of all arcs into $w$. Otherwise $u \ne w$ was entered fewer than $d^-(u)$ times and, as the walk is closed at $w$, it was left as often as entered, so $u$ has an unused out-arc, and the argument repeats at $u$. By the in-tree, the repetition ends at $w$ in a contradiction. So the walk is an Euler circuit starting with $e_0$ and its exit orders are the given ones, and its tree is $T$.

Step 3, the count. The two maps are inverse to each other, since a walk is determined by its exit orders. So the circuits correspond to the choices of $T$ and of the orders: the number of trees is $t_w$, each $v \ne w$ has $(d(v) - 1)!$ orders of its non-tree arcs, and $w$ has $(d(w) - 1)!$ orders of the arcs after $e_0$. Hence $\mathrm{ec}(G) = t_w \prod_v (d(v) - 1)!$.

For the last claim, a circuit uses all arcs, so $G$ is weakly connected. Conversely let $G$ be weakly connected. By Lemma P8.3.93 it is strongly connected and by Lemma P8.3.96 it has an in-tree, so $t_w \ge 1$ and $\mathrm{ec}(G) \ge 1$. $\square$

**Example P8.3.100.** For $K_3^*$ the in-degrees and out-degrees are $2$ and $t_1 = 3$ by Example P8.3.98. So $\mathrm{ec} = 3 \cdot (1!)^3 = 3$. The three circuits, written by vertices, are $1, 2, 3, 1, 3, 2$ and $1, 2, 1, 3, 2, 3$ and $1, 3, 1, 2, 3, 2$.

**Example P8.3.101.** For the two-vertex digraph of Example P8.3.91, $t_1 = 2$ (the in-tree is one of the arcs $c$, $d$ from $2$ to $1$), $d(1) = d(2) = 2$, so $\mathrm{ec} = 2 \cdot 1 \cdot 1 = 2$, which agrees with the list of circuits there.

The same two-vertex shape with more parallel arcs gives a formula in one parameter.

**Corollary P8.3.102 (parallel arcs).** Let $G$ have two vertices with $a \ge 1$ arcs from $1$ to $2$ and $a$ arcs from $2$ to $1$. Then $\mathrm{ec}(G) = a!\,(a-1)!$.

Lean: not yet stated in Mathlib.

*Proof.* Both vertices have $d = a$. The in-tree with the root $1$ is one arc from $2$ to $1$, so $t_1 = a$, and $\mathrm{ec} = a \cdot ((a-1)!)^2 = a!\,(a-1)!$. $\square$

**Example P8.3.103.** For $a = 2$ the value is $2$, as in Example P8.3.101. For $a = 3$ it is $3! \cdot 2! = 12$.

**Example P8.3.104.** For $a = 1$ the value is $1$: the two arcs form one circuit.

The most useful balanced digraphs are those of words. Fix $k \ge 2$ letters $0, 1, \dots, k-1$ and $n \ge 2$. A cyclic sequence in which every word of length $n$ appears once as a block is an Euler circuit in disguise, in the digraph defined next.

**Definition P8.3.105 (de Bruijn digraph).** The digraph $B(k, n)$ has the $k^{n-1}$ words of length $n - 1$ as vertices. Each word $x_1 x_2 \dots x_n$ of length $n$ is an arc from the vertex $x_1 \dots x_{n-1}$ to the vertex $x_2 \dots x_n$. A *de Bruijn cycle* is a cyclic sequence of $k^n$ letters in which each word of length $n$ occurs exactly once as a block of $n$ consecutive letters.

Lean: not yet stated in Mathlib.

**Example P8.3.106.** The digraph $B(2, 3)$ has the vertices $00, 01, 10, 11$ and the eight arcs below. Its out-degree and in-degree are $2$ at each vertex.

| arc | from | to |
|---|---|---|
| 000 | 00 | 00 |
| 001 | 00 | 01 |
| 010 | 01 | 10 |
| 011 | 01 | 11 |
| 100 | 10 | 00 |
| 101 | 10 | 01 |
| 110 | 11 | 10 |
| 111 | 11 | 11 |

**Example P8.3.107.** The digraph $B(3, 2)$ has the vertices $0, 1, 2$ and the nine arcs $xy$ from $x$ to $y$ for all $x, y$. It is $K_3^*$ with a loop at each vertex.

**Proposition P8.3.108 (Euler circuits are de Bruijn cycles).** The Euler circuits of $B(k, n)$ correspond one to one to the de Bruijn cycles for the alphabet size $k$ and the block length $n$: the circuit gives the cyclic sequence of the last letters of its arcs, read as a sequence of $k^n$ letters.

Lean: not yet stated in Mathlib.

*Proof.* Consecutive arcs overlap in $n-1$ letters, so a circuit is a sliding window over a sequence. Let the circuit use the arcs $\alpha_1, \dots, \alpha_N$ in order, with $N = k^n$. The head of $\alpha_i$ is the tail of $\alpha_{i+1}$, so the last $n - 1$ letters of the word $\alpha_i$ are the first $n - 1$ letters of $\alpha_{i+1}$. So $\alpha_{i+1}$ is $\alpha_i$ shifted by one place with a new last letter $c_{i+1}$. Hence the block of $n$ letters ending at the letter $c_i$ in the cyclic sequence $c_1, \dots, c_N$ is $\alpha_i$. Each word occurs once as an arc, so each block occurs once. Conversely, a de Bruijn cycle gives its blocks as a sequence of all arcs in which consecutive arcs are joined, and so a circuit. The maps are inverse. $\square$

**Example P8.3.109.** The circuit $000, 001, 010, 101, 011, 111, 110, 100$ of $B(2, 3)$ gives the letters $0, 1, 0, 1, 1, 1, 0, 0$ and the cyclic sequence $01011100$. Its blocks of three letters, read cyclically, are $010, 101, 011, 111, 110, 100, 000, 001$, all different.

**Example P8.3.110.** The cyclic sequence $001021122$ is a de Bruijn cycle for $k = 3$, $n = 2$. Its cyclic blocks of two letters are $00, 01, 10, 02, 21, 11, 12, 22, 20$, which are all nine words.

With Theorem P8.3.99 and Proposition P8.3.108 the number of de Bruijn cycles is the number of Euler circuits of $B(k, n)$, and only the number of in-trees remains to be found. It can be read off the eigenvalues of the adjacency matrix.

**Theorem P8.3.111 (count of de Bruijn cycles).** For $k \ge 2$ and $n \ge 2$ the number of de Bruijn cycles is $(k!)^{k^{n-1}}/k^n$.

Lean: not yet stated in Mathlib.

*Proof.* The key is that $A^{n-1}$ is the matrix of ones: this fixes the eigenvalues of $A$, hence of the Laplacian, whose characteristic polynomial contains the number of in-trees. Let $N = k^{n-1}$ be the number of vertices. Each vertex of $B(k, n)$ has $d = k$, and the digraph is balanced. Let $t$ be the number of spanning in-trees, and let $A$ be the matrix with $A_{uv}$ the number of arcs from $u$ to $v$.

Step 1, the eigenvalues. A walk of length $n - 1$ from the word $u$ to the word $v$ shifts in one letter at a time, and after $n - 1$ steps the current vertex is $v$ exactly when the letters shifted in are those of $v$. So exactly one such walk exists, and $A^{n-1} = J$, the matrix of ones. The matrix $J$ has the eigenvalue $N$ once and $0$ with multiplicity $N - 1$. The eigenvalues of $A^{n-1}$ are the $(n-1)$-th powers of those of $A$, counted with multiplicity. So $N - 1$ eigenvalues of $A$ are $0$, and the last one $\lambda$ has $\lambda^{n-1} = N = k^{n-1}$. The all-ones vector satisfies $A \mathbf 1 = k \mathbf 1$, so $k$ is an eigenvalue and it is not $0$, hence $\lambda = k$.

Step 2, the number of in-trees. The Laplacian is $L = kI - A^T$ (a loop adds $1$ to $A_{vv}$ and is excluded from $L_{vv}$ in the same way), and $A^T$ has the same eigenvalues as $A$, and $$\det(xI - L) = \det((x - k)I + A^T) = x\,(x - k)^{N-1}.$$ The coefficient of $x$ on the right is $(-k)^{N-1}$. On the left the coefficient of $x$ in $\det(xI - L)$ is $(-1)^{N-1}$ times the sum of the $N$ principal $(N-1) \times (N-1)$ minors of $L$. By Lemma P8.3.81 and Corollary P8.3.85 each of these minors is $t$. So $(-1)^{N-1} N t = (-k)^{N-1}$, and $t = k^{N-1}/N = k^{N - 1 - (n-1)}$. This is an integer, since $N = k^{n-1} \ge 2^{n-1} \ge n$.

Step 3, the circuits. Theorem P8.3.99 gives $\mathrm{ec} = t\,((k-1)!)^N = k^{N-n}\,((k-1)!)^N = (k!)^N / k^n$, since $(k!)^N = k^N ((k-1)!)^N$. The balanced digraph $B(k, n)$ is weakly connected, since the vertex $u$ reaches the vertex $v$ in $n - 1$ steps. Proposition P8.3.108 turns circuits into de Bruijn cycles. $\square$

**Example P8.3.112.** For $k = 2$, $n = 3$ the count is $2^4/8 = 2$. The two cycles are $00010111$ and $00011101$. For $k = 2$, $n = 4$ the count is $2^8/16 = 16$, and $0000100110101111$ is one of them.

**Example P8.3.113.** For $k = 3$, $n = 2$ the count is $6^3/9 = 24$. For $k = 2$, $n = 2$ it is $2^2/4 = 1$, the cycle $0011$.

### Examples

The criterion for a closed circuit has a version for trails that start and end at different vertices.

**Example P8.3.114.** A digraph with no isolated vertex has a directed trail through all arcs that is not closed, from $x$ to $y \ne x$, if and only if it is weakly connected, $d^+(x) = d^-(x) + 1$, $d^-(y) = d^+(y) + 1$, and all other vertices are balanced. The digraph with the arcs $1\to2$, $2\to3$, $3\to1$, $1\to4$ has the trail $1, 2, 3, 1, 4$.

**Example P8.3.115.** For $K_n^*$ with $n \ge 2$ the in-trees number $n^{n-2}$ by Example P8.3.79 and Corollary P8.3.85, and $d = n - 1$, so $\mathrm{ec}(K_n^*) = n^{n-2}\,((n-2)!)^n$. For $n = 3$ this is $3$ and for $n = 4$ it is $16 \cdot 16 = 256$.

### Exercises

Exercises 1 and 8 check the balance test and Theorem P8.3.99 by hand, and Exercise 11 counts circuits without the theorem. Exercises 2 and 10 extend the existence results, Exercise 5 is the key step in the count of de Bruijn cycles, and Exercises 3, 4, 6 and 9 work with the cycles themselves.

1. [10] Which of the digraphs with the arcs (a) $1\to2$, $2\to3$, $3\to1$, $1\to3$, $3\to2$, $2\to1$; (b) $1\to2$, $2\to3$, $3\to4$, $4\to1$, $1\to3$ have an Euler circuit?
2. [M25] Prove the criterion of Example P8.3.114 for Euler trails, by adding one arc from $y$ to $x$.
3. [M22] Show that $001122021$ is a de Bruijn cycle for $k = 3$ and $n = 2$ and write the Euler circuit of $B(3, 2)$ that it gives.
4. [M25] Show that each of the two de Bruijn cycles for $k = 2$ and $n = 3$ is obtained from the other by reversing the sequence, and also by exchanging the letters $0$ and $1$.
5. [M22] Prove that $A^{n-1} = J$ for the matrix $A$ of $B(k, n)$, for $k \ge 1$ and $n \ge 2$.
6. [M25] Find the number of de Bruijn cycles for $k = 2$ and $n = 5$.
7. [M20] Show that $B(k, n)$ is strongly connected and that each vertex reaches each other vertex in at most $n - 1$ steps.
8. [M20] Let $G$ have the vertices $1, \dots, 5$ and the arcs of two directed triangles $1\to2\to3\to1$ and $1\to4\to5\to1$. Find $\mathrm{ec}(G)$ by Theorem P8.3.99 and by hand.
9. [M10] Find the number of de Bruijn cycles for $k = 2$ and $n = 6$.
10. [M25] Show that a balanced weakly connected digraph in which each vertex has out-degree $1$ is a directed cycle, and that it has one Euler circuit.
11. [M25] Count the Euler circuits of the digraph of Corollary P8.3.102 directly, without Theorem P8.3.99, and compare with $a!\,(a-1)!$.

### Lean

Mathlib has walks and the Euler trail results for simple graphs, so the undirected criterion of Section 1.4 is available in Lean. The Euler circuits of a digraph, the BEST theorem and the de Bruijn cycles have no Lean statement yet.

### Notes and history

TAOCP Section 2.3.4.2 treats the Euler circuits of a digraph and their count by oriented trees, and its exercises treat the de Bruijn cycles. The theorem is named after the initials of four authors who proved and extended it. The de Bruijn digraph is used in TAOCP Section 7.2.1.1. `BoMu08` Chapters 2 and 6 treat the digraphs and the Euler circuits.
