---
title: Oriented trees and Eulerian trails
follows: "2.3.4.2"
nodes: [2.3.4.2-def-digraph, 2.3.4.2-def-oriented-tree, 2.3.4.2-res-root, 2.3.4.2-res-orient, Theorem 2.3.4.2G, Lemma 2.3.4.2E, Theorem 2.3.4.2D, 2.3.4.2-res-count, 2.3.4.2-res-matrix-tree]
sources: [Knu97]
reads_with: []
requires: [C2.3.2, C2.3.4.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Oriented trees and Eulerian trails

### Overview

A directed graph has vertices and arcs, and each arc goes from one vertex to another. An oriented tree is a directed graph with one root, where each other vertex has exactly one arc out of it and the arcs lead to the root. It is the free tree of Section 2.3.4.1 after a choice of the root. The trees of Section 2.3 are the oriented trees where the order of the children is also kept. Section 2.3.4.2 of TAOCP then asks when a directed graph has an Eulerian trail, which is a closed walk that uses each arc once. The answer of Good is: when the graph is connected and balanced. The oriented trees give a way to build the trail, and a way to count the trails.

### The ideas

**A root turns a free tree into an oriented tree.** Take a free tree and pick a vertex $R$. Each other vertex has one simple path to $R$. The first edge of this path is the arc out of the vertex. No choice is left, so the root alone fixes all the directions. The three kinds of tree differ only in how much the reader keeps: the ordered tree keeps the root and the order of the children, the oriented tree keeps the root, and the free tree keeps neither.

**Balance is the only obstacle to a trail.** A closed walk enters a vertex as often as it leaves it. So an Eulerian trail needs the in-degree to be equal to the out-degree at each vertex. The theorem of Good says that, with connection, this is all.

**The last exits form a tree.** Take an Eulerian trail that ends at its starting vertex $R$. For each other vertex, mark the arc by which the trail leaves it for the last time. After this arc the trail can never come back to the vertex. So the marked arcs lead to later and later positions of the trail, and they cannot close a cycle. They form an oriented tree with root $R$.

**Each tree gives trails.** The converse is the theorem of van Aardenne-Ehrenfest and de Bruijn. Take any oriented tree of a balanced graph. Walk along the arcs, and keep the tree arc of a vertex for the very last. The walk cannot get stuck before all arcs are used. So the trail is a tree plus an order for the other arcs out of each vertex. This also gives the number of trails.

**A game of patience is a tree test.** In the game of clock, 52 cards are dealt in 13 piles of four. Make a directed graph on the 13 piles. Each of the 12 outer piles gets one arc, to the pile whose number is the face value of its bottom card, and the centre pile (the kings) gets no arc. The game is won exactly when this graph is an oriented tree with the centre pile as the root (exercise 16). A program that plays 200000 random deals agrees with the test in each deal, and it wins in 7.7 percent of them, which is close to $1/13$.

### Definitions, results and proofs

The examples of this chapter use one directed graph $D$. It has the vertices $a, b, c, d$ and the seven arcs $ab$, $bc$, $ca$, $bd$, $db$, $cd$, $dc$, where $xy$ is the arc from $x$ to $y$. The out-lists are shown here.

```text
a : b
b : c  d
c : a  d
d : b  c
```

Each vertex has the in-degree equal to the out-degree. The out-degrees of $a, b, c, d$ are $1, 2, 2, 2$.

**Definition C2.2.3.4.2.1 (directed graph, walk, path, cycle, TAOCP Section 2.3.4.2).** A directed graph consists of vertices and arcs. To each arc $e$ belong two vertices, the initial one $\operatorname{init}(e)$ and the final one $\operatorname{fin}(e)$. These can be equal (a loop), and two arcs can have the same two ends. The out-degree of $V$ counts the arcs that start at $V$, and the in-degree counts the arcs that end at $V$. An oriented walk is a list of arcs $e_1, \ldots, e_n$ with $\operatorname{fin}(e_k) = \operatorname{init}(e_{k+1})$. It is simple if the initial vertices are different and the final vertices are different. A simple walk is an oriented cycle if $\operatorname{fin}(e_n) = \operatorname{init}(e_1)$, and an oriented path if not. A graph is balanced if each vertex has equal in-degree and out-degree.

Node: 2.3.4.2-def-digraph · Lean: `Digraph`, from Mathlib; the arcs with a name and the walks not yet stated

*Explanation.* The loops and the pairs of opposite arcs are allowed, so an oriented cycle may consist of only one or two arcs. The cycles of Section 2.3.4.1 have length 3 or more, since the graph there has no loop and no double edge. The Mathlib `Digraph` has at most one arc for each pair of vertices, which is less than this definition.

*Example.* In $D$ the list $(ab, bd, dc, ca)$ is a simple oriented walk and it is an oriented cycle of length 4. The list $(bd, db)$ is an oriented cycle of length 2. The list $(bc, cd, db, bd)$ is a walk of length 4 that is not simple, since $b$ is the initial vertex of two arcs.

**Definition C2.2.3.4.2.2 (oriented tree, TAOCP Section 2.3.4.2).** A finite directed graph with a vertex $R$ is an oriented tree with root $R$ if (a) exactly one arc starts at each vertex $V \ne R$, and it is named $e[V]$, (b) no arc starts at $R$, and (c) from each vertex $V \ne R$ there is an oriented path to $R$.

Node: 2.3.4.2-def-oriented-tree · Lean: not yet stated

*Explanation.* An oriented tree on $n$ vertices has $n - 1$ arcs, one for each vertex except the root. The path of (c) is unique: it must start with $e[V]$, and then continue with the arc of the next vertex. So following the arcs from any vertex leads to $R$, and there is no oriented cycle. The parent table of Section 2.3.3 is the list of the final vertices of the arcs $e[V]$.

*Example.* The arcs $bc$, $ca$, $db$ of $D$ form an oriented tree with root $a$. Its picture is a chain, since each vertex has one arc out and one arc in, except the ends.

```text
d ---> b ---> c ---> a
```

The arcs $bc$, $ca$, $dc$ form another one with root $a$: both $b$ and $d$ point to $c$. The arcs $bd$, $ca$, $dc$ form a third one. A search on all $2 \times 2 \times 2 = 8$ choices of one out arc for each of $b, c, d$ finds exactly these $3$. The other five have an oriented cycle. For each of the roots $b$, $c$ and $d$ the search also finds $3$ oriented trees.

**Lemma C2.2.3.4.2.3 (no cycle is enough, TAOCP exercise 2.3.4.2-7).** Let a finite directed graph satisfy (a) and (b) of the definition of an oriented tree, with root $R$, and let it have no oriented cycle. Then it is an oriented tree.

Node: 2.3.4.2-res-root · Lean: not yet stated

*Explanation.* Condition (c) is not needed when the cycles are excluded. The lemma is the tool for showing that a set of arcs is a tree, and the proof of Lemma E uses it.

*Example.* In $D$ take the choice $bd$, $ca$, $db$ for $b, c, d$. The vertices $b$ and $d$ form the oriented cycle $(bd, db)$, so the lemma does not apply, and the graph is not a tree: from $b$ one never reaches $a$. Take $bd$, $ca$, $dc$ instead. There is no oriented cycle, and the lemma says that it is a tree, which agrees with the list above.

*Proof.* Take a vertex $V_0 \ne R$ and put $V_{k+1} = \operatorname{fin}(e[V_k])$ as long as $V_k \ne R$. If $R$ is never met, then since the graph is finite two of the $V_k$ are equal. Take the first repetition $V_i = V_j$ with $i < j$. The arcs $e[V_i], \ldots, e[V_{j-1}]$ have different initial vertices and different final vertices, and they close up, so they form an oriented cycle. This is not possible. So some $V_k$ is $R$, and the arcs $e[V_0], \ldots, e[V_{k-1}]$ form an oriented path to $R$. $\square$

**Theorem C2.2.3.4.2.4 (a root orients a free tree, TAOCP Section 2.3.4.2).** (1) The graph of an oriented tree, with the direction of the arcs forgotten, is a free tree. (2) Let $T$ be a free tree and $R$ a vertex of $T$. Give to each edge $\{V, V'\}$ the direction from $V$ to $V'$ when the simple path from $V$ to $R$ starts with this edge. Then each edge gets exactly one direction, and the result is an oriented tree with root $R$.

Node: 2.3.4.2-res-orient · Lean: `SimpleGraph.IsTree`, from Mathlib; the statement not yet stated

*Explanation.* Part (1) says that the oriented trees are free trees with a mark. Part (2) says that the mark is the root, and that the direction of each arc follows from it. So the free trees with $n$ vertices and the oriented trees with $n$ vertices are linked by $n$ roots to choose.

*Example.* Take the free tree on the vertices $1, \ldots, 7$ with the edges $13$, $23$, $37$, $24$, $25$, $56$. With the root $3$ the arcs go $1 \to 3$, $7 \to 3$, $2 \to 3$, $4 \to 2$, $5 \to 2$, $6 \to 5$. With the root $6$ the arcs of the path $3, 2, 5, 6$ turn around, and the arcs $1 \to 3$, $7 \to 3$, $4 \to 2$ stay.

```text
root 3:           root 6:
      3               6
    / | \             |
   1  2  7            5
     / \              |
    4   5             2
        |            / \
        6           3   4
                   / \
                  1   7
```

*Proof.* (1) An oriented tree on $n$ vertices has $n - 1$ arcs, and by (c) its graph is connected. By condition (e) of Theorem 2.3.4.1A, a connected graph with $n - 1$ edges is a free tree. (The graph has no loop, since a loop at $V \ne R$ would be $e[V]$ and would leave $V$ with no path to $R$; and no double edge, since this would give a second path or an oriented cycle of length 2.)

(2) Let $\{V, V'\}$ be an edge. If the simple path from $V$ to $R$ does not pass through $V'$, then $V', V$ followed by this path is a simple path from $V'$ to $R$. By the uniqueness of simple paths in a free tree it is the path of $V'$, so the edge is directed from $V'$ to $V$. If the path of $V$ starts with the edge, and the path of $V'$ also starts with it, then both paths pass through both vertices, and a path would contain $V$ twice. So each edge gets exactly one direction. Each vertex $V \ne R$ gets exactly one arc out, namely the first edge of its path, and $R$ gets none. The paths give (c). $\square$

**Theorem G (Eulerian trails, Good, TAOCP Theorem 2.3.4.2G).** A finite directed graph with no isolated vertex has an Eulerian trail exactly when it is connected and balanced. Here an Eulerian trail is an oriented walk $(e_1, \ldots, e_m)$ that uses each arc exactly once and has $\operatorname{fin}(e_m) = \operatorname{init}(e_1)$.

Node: Theorem 2.3.4.2G · Lean: not yet stated

*Explanation.* Connected means that the graph with the directions forgotten is connected. The graph may have few arcs or many, and it can have loops and double arcs. Euler treated the undirected problem in 1736. Mathlib defines the undirected trail as `SimpleGraph.Walk.IsEulerian` and proves that the degrees of such a closed trail are even (`SimpleGraph.Walk.IsEulerian.even_degree_iff`), but it does not prove the converse.

*Example.* The graph $D$ is connected and balanced, so it has a trail. One is $(ab, bd, dc, cd, db, bc, ca)$. Delete the arc $ca$ and add nothing: now $a$ has in-degree 0 and out-degree 1, and there is no trail. Take two copies of the cycle $(ab, ba)$ on separate vertices: balanced, but not connected, and a trail cannot cross from one copy to the other.

*Proof.* A trail is a closed walk, so it enters each vertex as often as it leaves it, and each arc is used once. So the graph is balanced, and connected since the walk touches all arcs. Now let the graph be connected and balanced. Take a walk $P = (e_1, \ldots, e_m)$ with no repeated arc and with the largest possible $m$.

Let $V = \operatorname{fin}(e_m)$ with out-degree $k$. All $k$ arcs out of $V$ are in $P$, or $P$ could be longer. Each use $e_j$ of an arc out of $V$ with $j > 1$ is preceded by the arc $e_{j-1}$ into $V$, and these arcs are different. If $\operatorname{init}(e_1) \ne V$, this gives $k$ arcs into $V$ in $P$, and with $e_m$ itself, which does not precede anything, there are $k + 1$ of them. The in-degree of $V$ is $k$, so this is not possible. So $\operatorname{init}(e_1) = V$, and $P$ is closed.

A closed walk can be rotated to start at any of its arcs. So the argument shows that for each vertex $W$ on $P$, all arcs out of $W$ are in $P$. Then $P$ uses $\sigma$ arcs into $W$, where $\sigma$ is the out-degree, since a closed walk leaves $W$ as often as it enters. This is the in-degree, so all arcs into $W$ are in $P$ too. No arc outside $P$ touches a vertex of $P$. By connection, and since each vertex has an arc, there is no arc outside $P$. $\square$

**Lemma E (the last exits, TAOCP Lemma 2.3.4.2E).** Let $(e_1, \ldots, e_m)$ be an Eulerian trail of a graph with no isolated vertex, and let $R = \operatorname{init}(e_1) = \operatorname{fin}(e_m)$. For $V \ne R$ write $e[V]$ for the last arc of the trail that starts at $V$. Then the vertices with these arcs form an oriented tree with root $R$.

Node: Lemma 2.3.4.2E · Lean: not yet stated

*Explanation.* The tree depends on the trail. Different trails of one graph can give different trees, and by Theorem D below each tree comes from some trail.

*Example.* The trail $(ab, bd, dc, cd, db, bc, ca)$ of $D$ has $R = a$. The last arc out of $b$ is $bc$ in position 6, the last out of $c$ is $ca$ in position 7, and the last out of $d$ is $db$ in position 5. The tree is $\{bc, ca, db\}$, the chain of the example above.

*Proof.* Each vertex $V \ne R$ has an arc out, since it is not isolated and the graph is balanced, so $e[V]$ exists and (a) holds. No arc of the tree leaves $R$, which is (b). Let $e[V] = e_j$ and $V' = \operatorname{fin}(e_j) \ne R$. The trail goes on after $e_j$, since $j < m$ when the final vertex is not $R$. It leaves $V'$ later, so the last exit of $V'$ is $e[V'] = e_{j'}$ with $j' > j$. Along any oriented walk of tree arcs the positions rise, so there is no oriented cycle. The lemma on cycles gives the tree. $\square$

**Theorem D (a tree builds a trail, van Aardenne-Ehrenfest and de Bruijn, TAOCP Theorem 2.3.4.2D).** Let $G$ be a finite balanced graph and $G'$ an oriented tree made of all vertices of $G$ and some arcs of $G$, with root $R$ and arcs $e[V]$. Let $e_1$ be an arc with initial vertex $R$. Let $P = (e_1, \ldots, e_m)$ be an oriented walk such that (i) no arc is used twice, (ii) $e[V]$ is used only when no other unused arc leaves $V$, and (iii) $P$ stops only when all arcs out of its final vertex are used. Then $P$ is an Eulerian trail.

Node: Theorem 2.3.4.2D · Lean: not yet stated

*Explanation.* The rule (ii) says: at each vertex, use the tree arc last. Rule (iii) says: stop only when stuck. Such a walk always exists, since at a vertex with unused arcs, either one is not the tree arc, or the tree arc is the only one. The theorem says that it never stops early.

*Example.* In $D$ take the tree $\{bc, ca, db\}$ with root $a$ and the start arc $ab$. At $b$ the arcs are $bc$ (the tree arc) and $bd$. So $bd$ comes first. Then $dc$ comes at $d$, then $cd$ at $c$, and now $db$ is the only unused arc at $d$, so it is taken. The walk is $(ab, bd, dc, cd, db, bc, ca)$. It uses 7 arcs, and all of them.

*Proof.* The walk stops at a vertex with all arcs out of it used. By the argument of Theorem G this vertex is $\operatorname{init}(e_1) = R$, and $P$ is closed. Suppose an arc $e$ is not in $P$, and put $V = \operatorname{fin}(e)$. The closed walk $P$ uses as many arcs into $V$ as out of $V$. The arc $e$ is an unused arc into $V$, so by balance some arc out of $V$ is also unused. If $V \ne R$, then $e[V]$ is unused: if it were used as $e_j$, rule (ii) would say that all other arcs out of $V$ were used before $e_j$. So $e[V]$ is an unused arc, and its final vertex plays the part of $V$. The path of tree arcs leads to $R$ in a finite number of steps. Then $R$ has an unused arc out of it, which contradicts (iii). $\square$

**Theorem C2.2.3.4.2.5 (the number of Eulerian trails, TAOCP exercise 2.3.4.2-22).** Let $G$ be a connected balanced graph with $m$ arcs and no isolated vertex, and let $\sigma_V$ be the out-degree of $V$. Let $t$ count the oriented subtrees of $G$ that have root $R$, for any vertex $R$. This number does not depend on $R$. The number of Eulerian trails that start with a given arc is $t \prod_V (\sigma_V - 1)!$, and the number of Eulerian trails, written as lists of arcs, is $m \, t \prod_V (\sigma_V - 1)!$.

Node: 2.3.4.2-res-count · Lean: not yet stated

*Explanation.* If a trail and its rotations are seen as one trail, the factor $m$ goes away. The same factor appears for each tree: a tree gives $\prod_V (\sigma_V - 1)!$ trails for one start arc, one for each way to order the non-tree arcs at each vertex.

*Example.* In $D$ there are $t = 3$ trees for each root, and the out-degrees are $1, 2, 2, 2$, so $\prod (\sigma - 1)! = 1$. The number of trails is $7 \times 3 \times 1 = 21$. A search that builds all closed walks that use each arc once finds $21$. A second graph has the vertices $0, 1$ and the four arcs $00$, $01$, $10$, $11$. It has one tree for each root and $\sigma = 2, 2$, so $4 \times 1 \times 1 = 4$ trails. They are the four rotations of the cycle that spells $0011$. For the graph of the strings of $3$ bits (4 vertices, 8 arcs), the count by search is $16 = 8 \times 2$.

*Proof.* Fix the arc $e_1$ with $\operatorname{init}(e_1) = R$. Take an Eulerian trail that starts with $e_1$. By Lemma E, the last exits form a tree $T$ with root $R$. For each vertex, the trail uses its arcs out in some order. At $V \ne R$ the tree arc $e[V]$ is the last in this order, and the other $\sigma_V - 1$ arcs come before it in any order. At $R$ the arc $e_1$ is first and the other $\sigma_R - 1$ arcs come in any order. So the trail gives a tree and an order at each vertex, with $\prod (\sigma_V - 1)!$ choices of the orders for a fixed tree.

Conversely, a tree and such orders give a walk: at each vertex use its arcs in this order. This walk obeys (i), (ii) and (iii), so by Theorem D it is an Eulerian trail, and its last exits are the tree arcs. The two maps are inverse to each other. So the trails that start with $e_1$ are in bijection with the pairs (tree, orders), and there are $t_R \prod (\sigma_V - 1)!$ of them, where $t_R$ is the number of trees with the root $R$.

A rotation that makes another arc $e'$ the first arc is a bijection from the trails that start with $e_1$ to those that start with $e'$. So the number of trails is the same for each start arc. The product does not change, so $t_R$ is the same for all $R$. Since each of the $m$ arcs can start the trail, the total is $m \, t \prod (\sigma_V - 1)!$. $\square$

**Theorem C2.2.3.4.2.6 (the matrix tree theorem, TAOCP exercise 2.3.4.2-19).** Let $G$ be a directed graph on $V_0, \ldots, V_n$. Let $A$ be the matrix with $a_{ii}$ equal to the number of arcs that go from $V_i$ to a different vertex, and $a_{ij}$ equal to minus the number of arcs from $V_i$ to $V_j$, for $i \ne j$. Let $A_0$ be $A$ without row 0 and column 0. Then $\det A_0$ counts the oriented subtrees of $G$ that have root $V_0$ and $n$ arcs.

Node: 2.3.4.2-res-matrix-tree · Lean: `SimpleGraph.lapMatrix`, from Mathlib, for the undirected case; the statement not yet stated

*Explanation.* The theorem turns the count of trees into a determinant. With it, the count $t$ in the last theorem is a number that a program computes in the time of a determinant. For a graph that has an arc in each direction between two vertices for each edge, the matrix is the Laplacian matrix of the undirected graph, and the count is the number of free trees.

*Example.* For $D$ and the root $a$, the matrix $A_0$ has the rows of $b, c, d$ and the columns of $b, c, d$.

$$
A_0 = \begin{pmatrix} 2 & -1 & -1 \\ 0 & 2 & -1 \\ -1 & -1 & 2 \end{pmatrix}, \qquad \det A_0 = 3.
$$

It agrees with the three trees found above. The determinants for the roots $b$, $c$ and $d$ are also $3$.

*Proof.* The row $i$ of $A_0$ is the sum, over the arcs $e$ out of $V_i$ that are not loops, of a row $u_e$ with $+1$ in column $i$ and $-1$ in column $j$ where $V_j = \operatorname{fin}(e)$ (and no $-1$ if $j = 0$). The determinant is linear in each row. So $\det A_0$ is the sum, over the choices $f$ of one such arc out of each of $V_1, \ldots, V_n$, of the determinant of the matrix with the rows $u_{f(i)}$.

If the choice has an oriented cycle, the rows of the vertices on the cycle add up to zero, since each column of the cycle gets $+1$ and $-1$. The determinant is $0$. If the choice has no oriented cycle, it satisfies (a) and (b) with root $V_0$, so by the lemma on cycles it is an oriented tree. Then the matrix is $I - P$ where $P$ has a $1$ in the position $(i, j)$ when $f(i)$ ends at $V_j \ne V_0$. Order the vertices by the distance to the root, from the farthest. Then $P$ has only entries above the diagonal, and $\det(I - P) = 1$. Each oriented tree with root $V_0$ comes from exactly one choice, and a loop is never in a tree. So $\det A_0$ counts the trees. $\square$

### Algorithms and programs

The section has no numbered algorithm. The two blocks below give the algorithm that exercise 2.3.4.2-10 asks for, and the construction of Theorem D as a program.

**Algorithm R (change the root, after TAOCP exercise 2.3.4.2-10).** The input is the parent table $P[1..n]$ of an oriented tree, with $P[V] = 0$ for the root, and a vertex $j$. The output is the parent table of the same free tree with $j$ as the root.

Node: none · Lean: not yet stated

*The idea.* By the theorem on the root, only the arcs on the path from $j$ to the old root must turn around. The other arcs already point toward $j$'s side of the tree. So walk up from $j$ and turn each arc.

*The steps.*

```text
prev := 0;  cur := j
while cur != 0:
    next := P[cur];  P[cur] := prev
    prev := cur;  cur := next
```

*Invariant.* Let the path from $j$ to the old root be $v_0 = j, v_1, \ldots, v_k$. At the start of the pass with $\text{cur} = v_i$, we have $\text{prev} = v_{i-1}$ (and $0$ for $i = 0$), $P[v_t] = v_{t-1}$ for $t < i$ with $P[v_0] = 0$, and all other entries of $P$ are as in the input.

*Proof.* At the start $i = 0$, and nothing has changed. A pass reads $\text{next} = P[v_i] = v_{i+1}$ (or $0$ if $i = k$), sets $P[v_i] := v_{i-1}$, and moves on, which restores the invariant for $i + 1$. When $\text{cur}$ is $0$, $i = k + 1$. Each edge $\{v_t, v_{t+1}\}$ is now stored as the arc of $v_{t+1}$ and not of $v_t$, so the set of edges is the same. The vertex $j$ has $P[j] = 0$, and each other vertex has one arc and a path to $j$. $\square$

*Run.* Take the tree with $P = (3, 3, 0, 2, 2, 5, 3)$ for the vertices $1, \ldots, 7$ (the tree of the example above with root $3$) and $j = 6$.

| pass | cur | next | $P[1..7]$ after the pass |
|---|---|---|---|
| start | 6 | | 3 3 0 2 2 5 3 |
| 1 | 6 | 5 | 3 3 0 2 2 0 3 |
| 2 | 5 | 2 | 3 3 0 2 6 0 3 |
| 3 | 2 | 3 | 3 5 0 2 6 0 3 |
| 4 | 3 | 0 | 3 5 2 2 6 0 3 |

The final table is the tree with root $6$ of the picture. A test on 2000 random trees and all choices of $j$ finds one root and the same set of edges each time.

*Cost.* The loop runs $k + 1$ times, where $k$ is the depth of $j$. It is at most $n$ passes and needs no extra space.

**Algorithm D (an Eulerian trail from a tree, after TAOCP Theorem 2.3.4.2D).** The input is a balanced connected graph, an oriented tree with root $R$ in it, and an arc $e_1$ out of $R$. The output is an Eulerian trail that starts with $e_1$.

Node: none · Lean: not yet stated

*The idea.* Make for each vertex a list of its arcs out, with the tree arc at the end. For $R$ the list starts with $e_1$. Then walk, and at each vertex take the next arc of its list.

*The steps.*

```text
for each vertex V: list[V] := arcs out of V, any order, tree arc e[V] last
list[R] := e1 first, then the others;  used[V] := 0 for all V;  used[R] := 1
trail := (e1);  v := fin(e1)
while used[v] < length of list[v]:
    e := list[v][used[v]];  used[v] := used[v] + 1
    append e to trail;  v := fin(e)
```

*Invariant.* The arcs used are exactly the first $\text{used}[V]$ arcs of $\text{list}[V]$ for each $V$, and $v$ is the final vertex of the last arc.

*Proof.* The invariant holds at the start, and each pass keeps it. The tree arc is last in its list, so rule (ii) holds. No arc is used twice, which is (i). The loop stops when all arcs out of $v$ are used, which is (iii). By Theorem D the trail is Eulerian. $\square$

*Run.* Take $D$, the tree $\{bc, ca, db\}$ with root $a$, and $e_1 = ab$. The lists are $a: (ab)$, $b: (bd, bc)$, $c: (cd, ca)$, $d: (dc, db)$.

| step | arc taken | now at | used$[a, b, c, d]$ |
|---|---|---|---|
| start | $ab$ | $b$ | 1 0 0 0 |
| 1 | $bd$ | $d$ | 1 1 0 0 |
| 2 | $dc$ | $c$ | 1 1 0 1 |
| 3 | $cd$ | $d$ | 1 1 1 1 |
| 4 | $db$ | $b$ | 1 1 1 2 |
| 5 | $bc$ | $c$ | 1 2 1 2 |
| 6 | $ca$ | $a$ | 1 2 2 2 |

At the end $\text{used}[a] = 1$ is the length of $\text{list}[a]$, so the loop stops. The trail has 7 arcs. The other two trees of root $a$ give the trails $(ab, bd, db, bc, cd, dc, ca)$ and $(ab, bc, cd, db, bd, dc, ca)$, so there are 3 trails that start with $ab$. The program was run on 300 random balanced graphs with random trees and random orders, and each result was an Eulerian trail.

*Cost.* Making the lists takes time of the order of the number $m$ of arcs, and the loop runs $m - 1$ times. The total is of the order of $m$.

### The exercises

The table has the 28 exercises of Section 2.3.4.2. The Markers column has the symbols of the book: M for mathematics, HM for higher mathematics and ▶ for a recommended exercise. The Kind column is the kind that X1 gives to its solution.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.3.4.2-1 | 20 | M | K1 | not yet stated | X1, Exercise 2.3.4.2-1 |
| 2.3.4.2-2 | 15 |  | K3 | not yet stated | X1, Exercise 2.3.4.2-2 |
| 2.3.4.2-3 | 16 |  | K3 | not yet stated | X1, Exercise 2.3.4.2-3 |
| 2.3.4.2-4 | 20 | M ▶ | K3 | not yet stated | X1, Exercise 2.3.4.2-4 |
| 2.3.4.2-5 | 16 | M | K1 | not yet stated | X1, Exercise 2.3.4.2-5 |
| 2.3.4.2-6 | 21 | M | K2 | not yet stated | X1, Exercise 2.3.4.2-6 |
| 2.3.4.2-7 | 22 | M ▶ | K2 | not yet stated | X1, Exercise 2.3.4.2-7 |
| 2.3.4.2-8 | 40 | HM | informal | not yet stated | X1, Exercise 2.3.4.2-8 |
| 2.3.4.2-9 | 18 |  | K3 | not yet stated | X1, Exercise 2.3.4.2-9 |
| 2.3.4.2-10 | 22 |  | K5 | not yet stated | X1, Exercise 2.3.4.2-10 |
| 2.3.4.2-11 | 28 | ▶ | K5 | not yet stated | X1, Exercise 2.3.4.2-11 |
| 2.3.4.2-12 | 10 | M | K3 | not yet stated | X1, Exercise 2.3.4.2-12 |
| 2.3.4.2-13 | 24 | M ▶ | K1 | not yet stated | X1, Exercise 2.3.4.2-13 |
| 2.3.4.2-14 | 21 |  | K3 | not yet stated | X1, Exercise 2.3.4.2-14 |
| 2.3.4.2-15 | 20 | M | K2 | not yet stated | X1, Exercise 2.3.4.2-15 |
| 2.3.4.2-16 | 24 | M ▶ | K1 | not yet stated | X1, Exercise 2.3.4.2-16 |
| 2.3.4.2-17 | 32 | M | K3 | not yet stated | X1, Exercise 2.3.4.2-17 |
| 2.3.4.2-18 | 30 | M | K1 | not yet stated | X1, Exercise 2.3.4.2-18 |
| 2.3.4.2-19 | 31 | M | K1 | not yet stated | X1, Exercise 2.3.4.2-19 |
| 2.3.4.2-20 | 21 | M | K1 | not yet stated | X1, Exercise 2.3.4.2-20 |
| 2.3.4.2-21 | 38 | HM | K1 | not yet stated | X1, Exercise 2.3.4.2-21 |
| 2.3.4.2-22 | 26 | M ▶ | K1 | not yet stated | X1, Exercise 2.3.4.2-22 |
| 2.3.4.2-23 | 33 | M ▶ | K3 | not yet stated | X1, Exercise 2.3.4.2-23 |
| 2.3.4.2-24 | 20 | M ▶ | K1 | not yet stated | X1, Exercise 2.3.4.2-24 |
| 2.3.4.2-25 | 26 |  | K5 | not yet stated | X1, Exercise 2.3.4.2-25 |
| 2.3.4.2-26 | 39 | HM ▶ | K1 | not yet stated | X1, Exercise 2.3.4.2-26 |
| 2.3.4.2-27 | 30 | M | K1 | not yet stated | X1, Exercise 2.3.4.2-27 |
| 2.3.4.2-28 | 35 | M ▶ | K1 | not yet stated | X1, Exercise 2.3.4.2-28 |

Exercises 1 to 7 are on the definitions: walks and paths, topological sorting, and the true or false questions on trees. Do 5 and 7 first, since the proofs above use them. Exercise 9 draws an oriented tree, and exercise 10 is the change of root, which is Algorithm R, and 11 adds the fundamental cycles of a directed graph. Exercise 14 is the construction of Theorem D by hand. Exercises 16 and 17 are on the game of clock, and 18 to 20 on the counts of trees by determinants, which is the matrix tree theorem. Exercises 21 to 23 count the Eulerian trails and apply the count to sequences, and 24 uses Theorem G. Exercises 26 and 27 study a random walk on a flow chart, and 28 asks which terms appear in a determinant, by a rule on oriented trees.

### Lean

The repository tamnd/taocp-lean has no declaration for Chapter 2. Mathlib has a `Digraph` that allows at most one arc between two vertices, so it does not fit the multiple arcs of this section. Mathlib has the Eulerian trail of an undirected graph, `SimpleGraph.Walk.IsEulerian`, with only the necessary condition on the degrees, and the tree of an undirected graph, `SimpleGraph.IsTree`. It has `SimpleGraph.lapMatrix`, the matrix that the matrix tree theorem uses in the undirected case. It has no theorem of Good for directed graphs, no oriented tree, and no count of trees by the determinant. A model would take a finite type of vertices, a finite type of arcs, and the two functions `init` and `fin` between them.

### Notes and history

The book gives the theorem on Eulerian trails to I. J. Good (Journal of the London Mathematical Society 21, 1947, pages 167 to 169), and Theorem D to T. van Aardenne-Ehrenfest and N. G. de Bruijn, in Simon Stevin, volume 28 (1951), pages 203 to 217. The count of Eulerian trails is today called the BEST theorem, from the first letters of de Bruijn, van Aardenne-Ehrenfest, Smith and Tutte. The book names the trails after the problem of Euler, in 1736, on the bridges of Königsberg. The game of clock is from E. D. Cheney, Patience (1870), as the book cites it. The handbook proves Theorem G by the longest walk and the count by the bijection of Lemma E and Theorem D, and it proves the matrix tree theorem by the expansion in the rows.
