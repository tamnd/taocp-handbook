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

A directed graph has vertices and arcs, and each arc goes from one vertex to another. An oriented tree is a directed graph with one root, in which each other vertex has exactly one arc out of it and the arcs lead to the root. It is the free tree of Section 2.3.4.1 after a choice of the root, and the trees of Section 2.3 are the oriented trees in which the order of the children is also kept. Section 2.3.4.2 of TAOCP then asks when a directed graph has an Eulerian trail, a closed walk that uses each arc once. The answer of Good is that the graph must be connected and balanced, and the oriented trees give both a way to build the trail and a way to count the trails.

### The ideas

A root turns a free tree into an oriented tree. Take a free tree and pick a vertex $R$. Each other vertex has one simple path to $R$, and the first edge of this path is the arc out of the vertex. No choice is left, so the root alone fixes all the directions. The three kinds of tree differ in how much the reader keeps: the ordered tree keeps the root and the order of the children, the oriented tree keeps the root, and the free tree keeps neither.

For trails, one obstacle is obvious. A closed walk enters a vertex as often as it leaves it, so an Eulerian trail needs the in-degree to equal the out-degree at each vertex. The theorem of Good says that, once the graph is connected, this is the only obstacle.

Where does a tree come from, in a graph that has a trail? Take an Eulerian trail that ends at its starting vertex $R$, and for each other vertex mark the arc by which the trail leaves it for the last time. After this arc the trail never comes back to the vertex, so the marked arcs lead to later and later positions of the trail and cannot close a cycle. They form an oriented tree with root $R$.

The converse is the theorem of van Aardenne-Ehrenfest and de Bruijn. Take any oriented tree of a balanced graph, walk along the arcs, and keep the tree arc of each vertex for the very last. The walk cannot get stuck before all arcs are used. A trail is therefore a tree together with an order for the other arcs out of each vertex, and counting these pairs counts the trails.

A game of patience gives the tree a use outside graph theory. In the game of clock, 52 cards are dealt in 13 piles of four. Make a directed graph on the 13 piles: each of the 12 outer piles gets one arc, to the pile whose number is the face value of its bottom card, and the centre pile (the kings) gets no arc. The game is won exactly when this graph is an oriented tree with the centre pile as the root (exercise 16). In 200000 random deals the result of play agrees with this test every time, and 7.7 percent of the deals are won, close to $1/13$.

### Definitions, results and proofs

The examples of this chapter use one directed graph $D$. It has the vertices $a, b, c, d$ and the seven arcs $ab$, $bc$, $ca$, $bd$, $db$, $cd$, $dc$, where $xy$ is the arc from $x$ to $y$. The out-lists are these.

```text
a : b
b : c  d
c : a  d
d : b  c
```

Each vertex has as many arcs in as out, the out-degrees of $a, b, c, d$ being $1, 2, 2, 2$, and this balance is what the theorems on trails below will need.

The graphs of Section 2.3.4.1 forbid loops and double edges, but for flow charts and for trails both must be allowed, so the definition of a walk has to be made again for arcs.

**Definition C2.2.3.4.2.1 (directed graph, walk, path, cycle, TAOCP Section 2.3.4.2).** A directed graph consists of vertices and arcs. To each arc $e$ belong two vertices, the initial one $\operatorname{init}(e)$ and the final one $\operatorname{fin}(e)$. These can be equal (a loop), and two arcs can have the same two ends. The out-degree of $V$ counts the arcs that start at $V$, and the in-degree counts the arcs that end at $V$. An oriented walk is a list of arcs $e_1, \ldots, e_n$ with $\operatorname{fin}(e_k) = \operatorname{init}(e_{k+1})$. It is simple if the initial vertices are different and the final vertices are different. A simple walk is an oriented cycle if $\operatorname{fin}(e_n) = \operatorname{init}(e_1)$, and an oriented path if not. A graph is balanced if each vertex has equal in-degree and out-degree.

Node: 2.3.4.2-def-digraph · Lean: `Digraph`, from Mathlib; the arcs with a name and the walks not yet stated

Because loops and pairs of opposite arcs are allowed, an oriented cycle may consist of only one or two arcs, whereas the cycles of Section 2.3.4.1 have length 3 or more. The `Digraph` of Mathlib has at most one arc for each pair of vertices, which is less than this definition allows. In $D$ the list $(ab, bd, dc, ca)$ is a simple oriented walk and an oriented cycle of length 4, and the list $(bd, db)$ is an oriented cycle of length 2. The list $(bc, cd, db, bd)$ is a walk of length 4 that is not simple, since $b$ is the initial vertex of two arcs.

**Definition C2.2.3.4.2.2 (oriented tree, TAOCP Section 2.3.4.2).** A finite directed graph with a vertex $R$ is an oriented tree with root $R$ if (a) exactly one arc starts at each vertex $V \ne R$, and it is named $e[V]$, (b) no arc starts at $R$, and (c) from each vertex $V \ne R$ there is an oriented path to $R$.

Node: 2.3.4.2-def-oriented-tree · Lean: not yet stated

An oriented tree on $n$ vertices has $n - 1$ arcs, one for each vertex except the root. The path of (c) is unique, because it must start with $e[V]$ and then continue with the arc of the next vertex, so following the arcs from any vertex leads to $R$, and there is no oriented cycle. The parent table of Section 2.3.3 is the list of the final vertices of the arcs $e[V]$.

The arcs $bc$, $ca$, $db$ of $D$ form an oriented tree with root $a$, a chain, since each vertex has one arc out and one arc in, except the ends.

```text
d ---> b ---> c ---> a
```

The arcs $bc$, $ca$, $dc$ form another one with root $a$, in which both $b$ and $d$ point to $c$, and the arcs $bd$, $ca$, $dc$ form a third. There are no more, and the count is short. The vertex $c$ must take the arc $ca$, because $cd$ leads to $d$ and from $d$ the arcs return to $c$ or pass through $b$, which closes a cycle in each case. Then $b$ and $d$ choose freely among two arcs each, and of these four choices only $(bd, db)$ fails, since it is an oriented cycle. So $D$ has exactly $3$ oriented trees with root $a$. The other roots are quicker, because $a$ has only the arc $ab$: for each of the roots $b$, $c$ and $d$ there are $2 \times 2 = 4$ choices for the two remaining vertices, and exactly one of them closes a cycle, namely $(cd, dc)$, $(bd, db)$ and $(bc, ca)$ with $ab$. So every root of $D$ has exactly $3$ oriented trees, as Theorem C2.2.3.4.2.5 below says it must.

Condition (c) can be replaced by the absence of cycles, which is easier to check.

**Lemma C2.2.3.4.2.3 (no cycle is enough, TAOCP exercise 2.3.4.2-7).** Let a finite directed graph satisfy (a) and (b) of the definition of an oriented tree, with root $R$, and let it have no oriented cycle. Then it is an oriented tree.

Node: 2.3.4.2-res-root · Lean: not yet stated

Condition (c) is not needed when the cycles are excluded, and the lemma is the tool for showing that a set of arcs is a tree; the proof of Lemma E uses it. In $D$ take the choice $bd$, $ca$, $db$ for $b, c, d$. The vertices $b$ and $d$ form the oriented cycle $(bd, db)$, so the lemma does not apply, and the graph is not a tree: from $b$ one never reaches $a$. With $bd$, $ca$, $dc$ instead there is no oriented cycle, and the lemma says that it is a tree, which agrees with the list above.

*Proof.* The idea is that a finite graph with one arc out of each vertex cannot wander forever without repeating a vertex. Take a vertex $V_0 \ne R$ and put $V_{k+1} = \operatorname{fin}(e[V_k])$ as long as $V_k \ne R$. If $R$ is never met, then since the graph is finite two of the $V_k$ are equal. Take the first repetition $V_i = V_j$ with $i < j$. The arcs $e[V_i], \ldots, e[V_{j-1}]$ have different initial vertices and different final vertices, and they close up, so they form an oriented cycle. This is not possible. So some $V_k$ is $R$, and the arcs $e[V_0], \ldots, e[V_{k-1}]$ form an oriented path to $R$. $\square$

How do free trees and oriented trees relate? The next theorem says that they carry the same information, apart from the choice of a root.

**Theorem C2.2.3.4.2.4 (a root orients a free tree, TAOCP Section 2.3.4.2).** (1) The graph of an oriented tree, with the direction of the arcs forgotten, is a free tree. (2) Let $T$ be a free tree and $R$ a vertex of $T$. Give to each edge $\{V, V'\}$ the direction from $V$ to $V'$ when the simple path from $V$ to $R$ starts with this edge. Then each edge gets exactly one direction, and the result is an oriented tree with root $R$.

Node: 2.3.4.2-res-orient · Lean: `SimpleGraph.IsTree`, from Mathlib; the statement not yet stated

Part (1) says that an oriented tree is a free tree with a mark, and part (2) says that the mark is the root and that the direction of each arc follows from it. So the free trees with $n$ vertices and the oriented trees with $n$ vertices differ by the $n$ roots to choose.

Take the free tree on the vertices $1, \ldots, 7$ with the edges $13$, $23$, $37$, $24$, $25$, $56$. With the root $3$ the arcs go $1 \to 3$, $7 \to 3$, $2 \to 3$, $4 \to 2$, $5 \to 2$, $6 \to 5$. With the root $6$ the arcs of the path $3, 2, 5, 6$ turn around, and the arcs $1 \to 3$, $7 \to 3$, $4 \to 2$ stay.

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

*Proof.* Part (1) is a count, and part (2) uses the uniqueness of simple paths in a free tree. (1) An oriented tree on $n$ vertices has $n - 1$ arcs, and by (c) its graph is connected. By condition (e) of Theorem 2.3.4.1A, a connected graph with $n - 1$ edges is a free tree. (The graph has no loop, since a loop at $V \ne R$ would be $e[V]$ and would leave $V$ with no path to $R$; and no double edge, since this would give a second path or an oriented cycle of length 2.)

(2) Let $\{V, V'\}$ be an edge, and let $P$ and $P'$ be the simple paths from $V$ and from $V'$ to $R$. If $P$ passes through $V'$, its part from $V$ to $V'$ is a simple path between the two, so by uniqueness it is the edge itself, and $P$ starts with the edge. If $P$ does not pass through $V'$, then $V'$ followed by $P$ is a simple path from $V'$ to $R$, so by uniqueness it is $P'$, and $P'$ starts with the edge. So at least one of $P$ and $P'$ starts with the edge. Both cannot: if $P'$ began $V', V$, its part from $V$ on would be a simple path from $V$ to $R$ that avoids $V'$, hence equal to $P$, which then could not start with $V'$. So each edge gets exactly one direction. Each vertex $V \ne R$ gets exactly one arc out, namely the first edge of $P$, and $R$ gets none, since its path is empty. For (c), the rest of $P$ after its first edge is a simple path from the next vertex to $R$, hence that vertex's own path, so following the arcs from $V$ traces $P$ and reaches $R$. $\square$

The graph $D$ has trees, so what about trails? The first result is the theorem of Good, which says when a trail exists.

**Theorem G (Eulerian trails, Good, TAOCP Theorem 2.3.4.2G).** A finite directed graph with no isolated vertex has an Eulerian trail exactly when it is connected and balanced. Here an Eulerian trail is an oriented walk $(e_1, \ldots, e_m)$ that uses each arc exactly once and has $\operatorname{fin}(e_m) = \operatorname{init}(e_1)$.

Node: Theorem 2.3.4.2G · Lean: not yet stated

Connected means that the graph with the directions forgotten is connected. The graph may have few arcs or many, and it can have loops and double arcs. Euler treated the undirected problem in 1736. The graph $D$ is connected and balanced, so it has a trail, for instance $(ab, bd, dc, cd, db, bc, ca)$. Delete the arc $ca$: now $a$ has in-degree 0 and out-degree 1, and there is no trail. Take two copies of the cycle $(ab, ba)$ on separate vertices: the graph is balanced but not connected, and a trail cannot cross from one copy to the other.

*Proof.* The necessity is quick, and for sufficiency the idea is to take a longest walk and show that balance forces it to close. A trail is a closed walk, so it enters each vertex as often as it leaves it, and each arc is used once. So the graph is balanced, and connected since the walk touches all arcs. Now let the graph be connected and balanced. Take a walk $P = (e_1, \ldots, e_m)$ with no repeated arc and with the largest possible $m$.

Let $V = \operatorname{fin}(e_m)$ with out-degree $k$. All $k$ arcs out of $V$ are in $P$, or $P$ could be longer. Each use $e_j$ of an arc out of $V$ with $j > 1$ is preceded by the arc $e_{j-1}$ into $V$, and these arcs are different. If $\operatorname{init}(e_1) \ne V$, this gives $k$ arcs into $V$ in $P$, and with $e_m$ itself, which does not precede anything, there are $k + 1$ of them. The in-degree of $V$ is $k$, so this is not possible. So $\operatorname{init}(e_1) = V$, and $P$ is closed.

A closed walk can be rotated to start at any of its arcs. So the argument shows that for each vertex $W$ on $P$, all arcs out of $W$ are in $P$. Then $P$ uses $\sigma$ arcs into $W$, where $\sigma$ is the out-degree, since a closed walk leaves $W$ as often as it enters. This is the in-degree, so all arcs into $W$ are in $P$ too. No arc outside $P$ touches a vertex of $P$. By connection, and since each vertex has an arc, there is no arc outside $P$. $\square$

Theorem G says that a trail exists. To count the trails and to build them, the trail is combined with the tree of its last exits.

**Lemma E (the last exits, TAOCP Lemma 2.3.4.2E).** Let $(e_1, \ldots, e_m)$ be an Eulerian trail of a graph with no isolated vertex, and let $R = \operatorname{init}(e_1) = \operatorname{fin}(e_m)$. For $V \ne R$ write $e[V]$ for the last arc of the trail that starts at $V$. Then the vertices with these arcs form an oriented tree with root $R$.

Node: Lemma 2.3.4.2E · Lean: not yet stated

The tree depends on the trail: different trails of one graph can give different trees, and by Theorem D below each tree comes from some trail. The trail $(ab, bd, dc, cd, db, bc, ca)$ of $D$ has $R = a$. The last arc out of $b$ is $bc$ in position 6, the last out of $c$ is $ca$ in position 7, and the last out of $d$ is $db$ in position 5. The tree is $\{bc, ca, db\}$, the chain of the example above.

*Proof.* The idea is that along tree arcs the position in the trail only increases, which rules out a cycle. Each vertex $V \ne R$ has an arc out, since it is not isolated and the graph is balanced, so $e[V]$ exists and (a) holds. No arc of the tree leaves $R$, which is (b). Let $e[V] = e_j$ and $V' = \operatorname{fin}(e_j) \ne R$. The trail goes on after $e_j$, since $j < m$ when the final vertex is not $R$. It leaves $V'$ later, so the last exit of $V'$ is $e[V'] = e_{j'}$ with $j' > j$. Along any oriented walk of tree arcs the positions rise, so there is no oriented cycle. The lemma on cycles gives the tree. $\square$

Conversely, every tree can be the tree of a trail, and the proof builds the trail.

**Theorem D (a tree builds a trail, van Aardenne-Ehrenfest and de Bruijn, TAOCP Theorem 2.3.4.2D).** Let $G$ be a finite balanced graph and $G'$ an oriented tree made of all vertices of $G$ and some arcs of $G$, with root $R$ and arcs $e[V]$. Let $e_1$ be an arc with initial vertex $R$. Let $P = (e_1, \ldots, e_m)$ be an oriented walk such that (i) no arc is used twice, (ii) $e[V]$ is used only when no other unused arc leaves $V$, and (iii) $P$ stops only when all arcs out of its final vertex are used. Then $P$ is an Eulerian trail.

Node: Theorem 2.3.4.2D · Lean: not yet stated

Rule (ii) says that at each vertex the tree arc is used last, and rule (iii) says that the walk stops only when it is stuck. Such a walk always exists, because at a vertex with unused arcs either one of them is not the tree arc, or the tree arc is the only one left. The theorem says that it never stops early. In $D$ take the tree $\{bc, ca, db\}$ with root $a$ and the start arc $ab$. At $b$ the arcs are $bc$ (the tree arc) and $bd$, so $bd$ comes first. Then $dc$ comes at $d$, then $cd$ at $c$, and now $db$ is the only unused arc at $d$, so it is taken. The walk is $(ab, bd, dc, cd, db, bc, ca)$, and it uses all 7 arcs.

*Proof.* The idea is that an unused arc would lead, along tree arcs, to an unused arc at the root, which the stopping rule forbids. The walk stops at a vertex with all arcs out of it used. By the argument of Theorem G this vertex is $\operatorname{init}(e_1) = R$, and $P$ is closed. Suppose an arc $e$ is not in $P$, and put $V = \operatorname{fin}(e)$. The closed walk $P$ uses as many arcs into $V$ as out of $V$. The arc $e$ is an unused arc into $V$, so by balance some arc out of $V$ is also unused. If $V \ne R$, then $e[V]$ is unused: if it were used as $e_j$, rule (ii) would say that all other arcs out of $V$ were used before $e_j$. So $e[V]$ is an unused arc, and its final vertex plays the part of $V$. The path of tree arcs leads to $R$ in a finite number of steps. Then $R$ has an unused arc out of it, which contradicts (iii). $\square$

Lemma E and Theorem D match trails with trees, so the next question is how many trails there are.

**Theorem C2.2.3.4.2.5 (the number of Eulerian trails, TAOCP exercise 2.3.4.2-22).** Let $G$ be a connected balanced graph with $m$ arcs and no isolated vertex, and let $\sigma_V$ be the out-degree of $V$. Let $t$ count the oriented subtrees of $G$ that have root $R$, for any vertex $R$. This number does not depend on $R$. The number of Eulerian trails that start with a given arc is $t \prod_V (\sigma_V - 1)!$, and the number of Eulerian trails, written as lists of arcs, is $m \, t \prod_V (\sigma_V - 1)!$.

Node: 2.3.4.2-res-count · Lean: not yet stated

If a trail and its rotations are seen as one trail, the factor $m$ goes away. The factor $\prod_V (\sigma_V - 1)!$ appears for each tree: one trail for each way to order the non-tree arcs at each vertex. In $D$ there are $t = 3$ trees for each root, and the out-degrees are $1, 2, 2, 2$, so $\prod (\sigma - 1)! = 1$ and the number of trails is $7 \times 3 \times 1 = 21$. A second graph has the vertices $0, 1$ and the four arcs $00$, $01$, $10$, $11$. It has one tree for each root and $\sigma = 2, 2$, so $4 \times 1 \times 1 = 4$ trails, the four rotations of the cycle that spells $0011$. For the graph of the strings of $3$ bits (4 vertices, 8 arcs) each vertex has $\sigma = 2$ and there are $t = 2$ trees for each root, so the count is $8 \times 2 = 16$: these are the $8$ rotations of each of the two cycles of bits $00010111$ and $00011101$ in which every string of $3$ bits appears once.

*Proof.* The idea is a bijection between trails that start with a fixed arc and pairs of a tree and an order of the arcs at each vertex. Fix the arc $e_1$ with $\operatorname{init}(e_1) = R$. Take an Eulerian trail that starts with $e_1$. By Lemma E, the last exits form a tree $T$ with root $R$. For each vertex, the trail uses its arcs out in some order. At $V \ne R$ the tree arc $e[V]$ is the last in this order, and the other $\sigma_V - 1$ arcs come before it in any order. At $R$ the arc $e_1$ is first and the other $\sigma_R - 1$ arcs come in any order. So the trail gives a tree and an order at each vertex, with $\prod (\sigma_V - 1)!$ choices of the orders for a fixed tree.

Conversely, a tree and such orders give a walk: at each vertex use its arcs in this order. This walk obeys (i), (ii) and (iii), so by Theorem D it is an Eulerian trail, and its last exits are the tree arcs. The two maps are inverse to each other. So the trails that start with $e_1$ are in bijection with the pairs (tree, orders), and there are $t_R \prod (\sigma_V - 1)!$ of them, where $t_R$ is the number of trees with the root $R$.

A rotation that makes another arc $e'$ the first arc is a bijection from the trails that start with $e_1$ to those that start with $e'$. So the number of trails is the same for each start arc. The product does not change, so $t_R$ is the same for all $R$. Since each of the $m$ arcs can start the trail, the total is $m \, t \prod (\sigma_V - 1)!$. $\square$

The count needs the number $t$ of trees, and one more theorem computes it.

**Theorem C2.2.3.4.2.6 (the matrix tree theorem, TAOCP exercise 2.3.4.2-19).** Let $G$ be a directed graph on $V_0, \ldots, V_n$. Let $A$ be the matrix with $a_{ii}$ equal to the number of arcs that go from $V_i$ to a different vertex, and $a_{ij}$ equal to minus the number of arcs from $V_i$ to $V_j$, for $i \ne j$. Let $A_0$ be $A$ without row 0 and column 0. Then $\det A_0$ counts the oriented subtrees of $G$ that have root $V_0$ and $n$ arcs.

Node: 2.3.4.2-res-matrix-tree · Lean: `SimpleGraph.lapMatrix`, from Mathlib, for the undirected case; the statement not yet stated

The theorem turns the count of trees into a determinant, so the count $t$ in the last theorem is a number that a program computes in the time of a determinant. For a graph that has an arc in each direction between two vertices for each edge, the matrix is the Laplacian matrix of the undirected graph, and the count is the number of free trees. For $D$ and the root $a$, the matrix $A_0$ has the rows of $b, c, d$ and the columns of $b, c, d$.

$$
A_0 = \begin{pmatrix} 2 & -1 & -1 \\ 0 & 2 & -1 \\ -1 & -1 & 2 \end{pmatrix}, \qquad \det A_0 = 3.
$$

This agrees with the three trees found above, and the determinants for the roots $b$, $c$ and $d$ are also $3$.

*Proof.* The proof expands the determinant row by row, so that each term is a choice of one arc out of each vertex, and then shows that only the trees survive. The row $i$ of $A_0$ is the sum, over the arcs $e$ out of $V_i$ that are not loops, of a row $u_e$ with $+1$ in column $i$ and $-1$ in column $j$ where $V_j = \operatorname{fin}(e)$ (and no $-1$ if $j = 0$). The determinant is linear in each row. So $\det A_0$ is the sum, over the choices $f$ of one such arc out of each of $V_1, \ldots, V_n$, of the determinant of the matrix with the rows $u_{f(i)}$.

If the choice has an oriented cycle, the rows of the vertices on the cycle add up to zero, since each column of the cycle gets $+1$ and $-1$. The determinant is $0$. If the choice has no oriented cycle, it satisfies (a) and (b) with root $V_0$, so by the lemma on cycles it is an oriented tree. Then the matrix is $I - P$ where $P$ has a $1$ in the position $(i, j)$ when $f(i)$ ends at $V_j \ne V_0$. Order the vertices by the distance to the root, from the farthest. Then $P$ has only entries above the diagonal, and $\det(I - P) = 1$. Each oriented tree with root $V_0$ comes from exactly one choice, and a loop is never in a tree. So $\det A_0$ counts the trees. $\square$

### Algorithms and programs

The section has no numbered algorithm, but two constructions in it are programs in disguise. Exercise 2.3.4.2-10 asks for the change of the root of an oriented tree, and Theorem D is a recipe for a trail that can be written as a loop.

**Algorithm R (change the root, after TAOCP exercise 2.3.4.2-10).** The input is the parent table $P[1..n]$ of an oriented tree, with $P[V] = 0$ for the root, and a vertex $j$. The output is the parent table of the same free tree with $j$ as the root.

Node: none · Lean: not yet stated

By the theorem on the root, only the arcs on the path from $j$ to the old root must turn around, since the other arcs already point toward $j$'s side of the tree. So walk up from $j$ and turn each arc.

```text
prev := 0;  cur := j
while cur != 0:
    next := P[cur];  P[cur] := prev
    prev := cur;  cur := next
```

Let the path from $j$ to the old root be $v_0 = j, v_1, \ldots, v_k$. The invariant is that at the start of the pass with $\text{cur} = v_i$, the values are $\text{prev} = v_{i-1}$ (and $0$ for $i = 0$), $P[v_t] = v_{t-1}$ for $t < i$ with $P[v_0] = 0$, and all other entries of $P$ are as in the input.

*Proof.* At the start $i = 0$, and nothing has changed. A pass reads $\text{next} = P[v_i] = v_{i+1}$ (or $0$ if $i = k$), sets $P[v_i] := v_{i-1}$, and moves on, which restores the invariant for $i + 1$. When $\text{cur}$ is $0$, $i = k + 1$. Each edge $\{v_t, v_{t+1}\}$ is now stored as the arc of $v_{t+1}$ and not of $v_t$, so the set of edges is the same. The vertex $j$ has $P[j] = 0$, and each other vertex $V$ has one arc. Following the arcs from $V$ reaches $j$: if $V = v_t$, the arcs now lead $v_t, v_{t-1}, \ldots, v_0 = j$; if $V$ is off the path, its arcs in the input led to the old root $v_k$, so they first meet the path at some $v_t$, all arcs before that point are unchanged, and from $v_t$ the walk goes on to $j$. So the new table is an oriented tree with root $j$ on the same edges. $\square$

Take the tree with $P = (3, 3, 0, 2, 2, 5, 3)$ for the vertices $1, \ldots, 7$ (the tree of the example above with root $3$) and $j = 6$.

| pass | cur | next | $P[1..7]$ after the pass |
|---|---|---|---|
| start | 6 | | 3 3 0 2 2 5 3 |
| 1 | 6 | 5 | 3 3 0 2 2 0 3 |
| 2 | 5 | 2 | 3 3 0 2 6 0 3 |
| 3 | 2 | 3 | 3 5 0 2 6 0 3 |
| 4 | 3 | 0 | 3 5 2 2 6 0 3 |

The final table is the tree with root $6$ of the picture. The loop runs $k + 1$ times, where $k$ is the depth of $j$, so it makes at most $n$ passes and needs no extra space.

**Algorithm D (an Eulerian trail from a tree, after TAOCP Theorem 2.3.4.2D).** The input is a balanced connected graph, an oriented tree with root $R$ in it, and an arc $e_1$ out of $R$. The output is an Eulerian trail that starts with $e_1$.

Node: none · Lean: not yet stated

Make for each vertex a list of its arcs out, with the tree arc at the end, and for $R$ let the list start with $e_1$. Then walk, and at each vertex take the next arc of its list.

```text
for each vertex V: list[V] := arcs out of V, any order, tree arc e[V] last
list[R] := e1 first, then the others;  used[V] := 0 for all V;  used[R] := 1
trail := (e1);  v := fin(e1)
while used[v] < length of list[v]:
    e := list[v][used[v]];  used[v] := used[v] + 1
    append e to trail;  v := fin(e)
```

The invariant is that the arcs used are exactly the first $\text{used}[V]$ arcs of $\text{list}[V]$ for each $V$, and that $v$ is the final vertex of the last arc.

*Proof.* The invariant holds at the start, and each pass keeps it. The tree arc is last in its list, so rule (ii) holds. No arc is used twice, which is (i). The loop stops when all arcs out of $v$ are used, which is (iii). By Theorem D the trail is Eulerian. $\square$

Take $D$, the tree $\{bc, ca, db\}$ with root $a$, and $e_1 = ab$. The lists are $a: (ab)$, $b: (bd, bc)$, $c: (cd, ca)$, $d: (dc, db)$.

| step | arc taken | now at | used$[a, b, c, d]$ |
|---|---|---|---|
| start | $ab$ | $b$ | 1 0 0 0 |
| 1 | $bd$ | $d$ | 1 1 0 0 |
| 2 | $dc$ | $c$ | 1 1 0 1 |
| 3 | $cd$ | $d$ | 1 1 1 1 |
| 4 | $db$ | $b$ | 1 1 1 2 |
| 5 | $bc$ | $c$ | 1 2 1 2 |
| 6 | $ca$ | $a$ | 1 2 2 2 |

At the end $\text{used}[a] = 1$ is the length of $\text{list}[a]$, so the loop stops, and the trail has 7 arcs. The other two trees of root $a$ give the trails $(ab, bd, db, bc, cd, dc, ca)$ and $(ab, bc, cd, db, bd, dc, ca)$, so there are 3 trails that start with $ab$, in agreement with $t \prod (\sigma - 1)! = 3$.

Making the lists takes time of the order of the number $m$ of arcs, and the loop runs $m - 1$ times, so the total is of the order of $m$.

### The exercises

Exercises 5 and 7 are the first to do, since the proofs above use them; together with Exercises 1 to 4 and 6, on walks and paths, topological sorting and the true or false questions on trees, they test the definitions. Exercise 9 draws an oriented tree, Exercise 10 is the change of root, which is Algorithm R, and Exercise 11 adds the fundamental cycles of a directed graph. Exercise 14 is the construction of Theorem D by hand. Exercises 16 and 17 are on the game of clock, and 18 to 20 count trees by determinants, which is the matrix tree theorem. Exercises 21 to 23 count the Eulerian trails and apply the count to sequences, and Exercise 24 uses Theorem G. Exercises 26 and 27 study a random walk on a flow chart, and Exercise 28 asks which terms appear in a determinant, by a rule on oriented trees.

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

### Lean

Mathlib has the undirected side of this section: the tree of an undirected graph, the Eulerian trail with only the necessary condition on the degrees, and the Laplacian matrix that the matrix tree theorem uses in the undirected case. It does not have what the section needs for directed graphs, namely the theorem of Good, the oriented tree and the count of trees by a determinant. Its directed graph also allows at most one arc between two vertices, so it does not fit the multiple arcs of this section. A model would take a finite type of vertices, a finite type of arcs, and the two functions that give the initial and final vertex of an arc.

### Notes and history

The book gives the theorem on Eulerian trails to I. J. Good (Journal of the London Mathematical Society 21, 1947, pages 167 to 169), and Theorem D to T. van Aardenne-Ehrenfest and N. G. de Bruijn, in Simon Stevin, volume 28 (1951), pages 203 to 217. The count of Eulerian trails is today called the BEST theorem, from the first letters of de Bruijn, van Aardenne-Ehrenfest, Smith and Tutte. The book names the trails after the problem of Euler, in 1736, on the bridges of Königsberg. The game of clock is from E. D. Cheney, Patience (1870), as the book cites it. Here Theorem G is proved by the longest walk, the count by the bijection of Lemma E and Theorem D, and the matrix tree theorem by the expansion in the rows.
