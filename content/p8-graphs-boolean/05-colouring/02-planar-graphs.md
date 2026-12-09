---
title: Planar graphs and the five colour theorem
follows: "7.2.2"
sources: [BoMu08, Knu23]
reads_with: [BoMu08:10, BoMu08:11]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Planar graphs and the five colour theorem

### Statement

A graph is an abstract object, but it is usually met as a drawing, and some graphs can be drawn on a sheet of paper without two edges crossing while others cannot. A circuit board with one layer of copper is a drawing of this kind. The question has a surprising link with colouring: a map of countries is a drawing, two countries that share a border are adjacent, and colouring the map so that neighbours differ is colouring a graph. This section finds out which graphs can be drawn without crossings, in the sense of a count that every such graph must satisfy, and then colours them with few colours.

The proofs use the topology of the plane, and this section takes that topology as an input: it does not prove the Jordan curve theorem, nor the three facts about cycles and faces that are stated below, and each proof that rests on one of them says so. Everything else is counting and the arguments of the previous section.

**Definition P8.5.25 (plane graph, face).** A *plane graph* is a drawing of a simple graph in the plane: the vertices are distinct points, the edges are simple arcs between the points of their ends, and two arcs meet only at a common end. A graph is *planar* if it has such a drawing. The *faces* of a plane graph are the connected regions of the plane that remain when the points and arcs of the drawing are removed. Exactly one face is unbounded. The *degree* $\deg(F)$ of a face $F$ is the number of edge sides on its boundary: an edge that has $F$ on both sides counts twice.

Lean: not yet stated in Mathlib.

**Example P8.5.26.** The graph $K_4$ has a drawing with vertex $4$ in the middle of the triangle $123$.

```
         1
        /|\
       / | \
      /  4  \
     / /   \ \
    2---------3
```

It has $4$ vertices, $6$ edges and $4$ faces: the three triangles $124$, $134$, $234$ and the outer face bounded by $123$. Each face has degree $3$, and the face degrees add to $12 = 2 \cdot 6$.

**Example P8.5.27.** A path with $m$ edges is a plane graph with one face, the whole plane minus the path, and that face has degree $2m$, because each edge has the face on both sides. The same graph $K_4$ can also be drawn with two crossing edges, for instance as the square $1, 2, 3, 4$ with both diagonals inside; that drawing is not a plane graph, but $K_4$ is planar all the same. Planarity is a property of the graph, and a plane graph is a drawing that proves it.

The *Jordan curve theorem* says that a simple closed curve in the plane divides the rest of the plane into exactly two connected regions, a bounded inside and an unbounded outside, and that every point of the curve lies on the boundary of both. Its proof belongs to topology. The three facts below follow from it, and like the theorem itself they are used without proof.

(T1) A cycle of a plane graph divides the rest of the plane into two regions, an inside and an outside. Any arc that joins a point of one region to a point of the other meets the cycle. Near any point of the cycle, the two sides of the cycle lie in different regions.

(T2) Let $G$ be a connected plane graph. If $e$ is an edge on a cycle, then the two sides of $e$ lie on two different faces, and $G - e$ has one face fewer than $G$. If $G$ has a vertex $v$ of degree $1$, then $G - v$ has the same number of faces as $G$, since the face around the pendant edge only gets smaller.

(T3) Each side of each edge lies on exactly one face, so the face degrees of a plane graph add to $2m$. The boundary of a face of a connected plane graph with at least $2$ edges is traced by a closed walk of length $\deg(F)$. If $G$ has a cycle, then this walk contains a cycle of $G$.

**Theorem P8.5.28 (Euler's formula).** Let a connected plane graph have $n$ vertices, $m$ edges and $f$ faces. Then $n - m + f = 2$.

Lean: not yet stated in Mathlib.

The proof removes edges until a tree is left. A tree has one face and $n - 1$ edges, so the formula holds for it; and removing an edge of a cycle lowers $m$ and $f$ by one each, so the alternating sum does not change.

*Proof.* Induction on $m$. If $G$ has no cycle, it is a tree (Theorem P8.2.7) with $m = n - 1$. Removing leaves one at a time down to a single vertex does not change the number of faces by (T2), and a single vertex has one face, so $f = 1$ and $n - m + f = n - (n - 1) + 1 = 2$. If $G$ has a cycle, let $e$ be an edge of it. The graph $G - e$ is still connected, since $e$ lies on a cycle, and has $m - 1$ edges and $f - 1$ faces by (T2). By induction $n - (m - 1) + (f - 1) = 2$, which is $n - m + f = 2$. $\square$

**Example P8.5.29.** For $K_4$ above, $4 - 6 + 4 = 2$. The cube drawn as two squares joined at the corners has $8$ vertices, $12$ edges and $6$ faces, namely the inner square, the four trapezoids and the outer square:

```
  1-------------2
  |\           /|
  | 5---------6 |
  | |         | |
  | 8---------7 |
  |/           \|
  4-------------3
```

and $8 - 12 + 6 = 2$.

**Example P8.5.30.** The graph $K_5$ with one edge deleted has $5$ vertices and $9$ edges, and it is planar (Exercise 1 asks for a drawing). In a plane drawing the formula gives $f = 2 - 5 + 9 = 6$ faces, and since the degrees add to $18$ each of the six faces has degree $3$. No more edges can be added: the next result shows that $K_5$ itself cannot be drawn.

A formula that connects $n$, $m$ and $f$ gives a bound on $m$ once the faces are known to have a minimum size. In a simple graph with a cycle the boundary of a face contains a cycle, by (T3), so a face is at least as long as the shortest cycle.

**Theorem P8.5.31 (edges of a planar graph).** Let $G$ be a connected simple planar graph with $n \ge 3$ vertices. If $G$ has a cycle and its shortest cycle has length $g$ (the *girth*), then
$$m \le \frac{g}{g-2}\,(n - 2).$$
In particular $m \le 3n - 6$ always, and $m \le 2n - 4$ if $G$ has no triangle.

Lean: not yet stated in Mathlib.

*Proof.* Take a plane drawing. By (T3) the boundary of each face is a closed walk that contains a cycle, so $\deg(F) \ge g$ for each face. The degrees add to $2m$, again by (T3), so $g f \le 2m$. Euler's formula gives $f = 2 - n + m$, hence $g(2 - n + m) \le 2m$, that is $m(g - 2) \le g(n - 2)$. Since $g \ge 3$, dividing by $g - 2 > 0$ gives the bound. For $g = 3$ it is $m \le 3(n-2)$, and for $g = 4$ it is $m \le 2(n-2)$; and the bound for $g = 3$ holds for every $g \ge 3$, since $g/(g-2)$ decreases in $g$. If $G$ has no cycle it is a tree with $m = n - 1$, and $n - 1 \le 2n - 4$ holds for $n \ge 3$, so both bounds hold. $\square$

The two bounds $m \le 3n - 6$ and $m \le 2n - 4$ hold for a planar graph that is not connected as well, as long as $n \ge 3$. Add them up over the components: a component with $n_i \ge 3$ vertices has at most $3n_i - 6$ edges, and one with $n_i \le 2$ vertices has $n_i - 1 \le 3n_i - 3$ edges at most. If some component has $3$ vertices or more, the sum is at most $3n - 6$. If none has, then $m \le n/2$, which is at most $2n - 4$ for $n \ge 3$. The same sums, with $2n_i - 4$ and $n_i - 1 \le 2n_i - 2$, give $m \le 2n - 4$ without triangles.

**Example P8.5.32.** The graph $K_5$ has $n = 5$ and $m = 10 > 9 = 3 \cdot 5 - 6$, so it is not planar. The graph $K_{3,3}$ has no triangle, because it is bipartite, and $m = 9 > 8 = 2 \cdot 6 - 4$, so it is not planar either. Among the graphs that cannot be drawn in the plane, $K_5$ has the fewest vertices and $K_{3,3}$ the fewest edges, and Kuratowski's theorem says that every non-planar graph contains a subdivision of one of them.

**Example P8.5.33.** The Petersen graph of Example P8.5.6 has $10$ vertices, $15$ edges and girth $5$ (Exercise 5). The theorem gives $m \le \tfrac53 \cdot 8 = 13\tfrac13$, which $15$ violates, so the Petersen graph is not planar, although it has no triangle and no $4$-cycle and the other two bounds are satisfied ($15 \le 24$ and $15 \le 16$).

The bound is also attained: $K_4$, $K_5 - e$ and the octahedron have $m = 3n - 6$, and the cube has $m = 12 = 2n - 4$ and no triangle. A drawing with $m = 3n - 6$ has all its faces triangles.

**Corollary P8.5.34 (a vertex of small degree).** Each simple planar graph has a vertex of degree at most $5$.

Lean: not yet stated in Mathlib.

*Proof.* It suffices to look at one component $C$ with $n_C$ vertices, which is a connected simple planar graph. If $n_C \le 6$, every degree in $C$ is at most $5$. Otherwise the theorem gives at most $3n_C - 6$ edges, so the degrees add to at most $6n_C - 12 < 6 n_C$, and some degree is less than $6$. $\square$

### Colouring the planar graphs

The corollary says that a planar graph is $5$-degenerate in the sense of Definition P8.5.9. Its subgraphs are planar again, so each of them also has a vertex of degree at most $5$. Corollary P8.5.12 then gives a first colour bound at once.

**Theorem P8.5.35 (six colours).** Each simple planar graph has $\chi(G) \le 6$.

Lean: not yet stated in Mathlib.

*Proof.* Each subgraph $H$ of a planar graph is planar, with the restriction of the drawing, so $\delta(H) \le 5$ by Corollary P8.5.34. Hence the degeneracy is at most $5$, and Corollary P8.5.12 gives $\chi(G) \le 6$. $\square$

Through Corollary P8.5.34 and Theorem P8.5.31 this bound, and the five colour theorem below, rest on the topological facts (T2) and (T3).

To save one colour a vertex $v$ of degree $5$ with five differently coloured neighbours has to be recoloured. The idea of Kempe, from 1879, is to exchange two colours along a connected piece of the graph. Take colours $i \ne j$. The vertices coloured $i$ or $j$ induce a subgraph; a component $K$ of it is a *Kempe chain*.

**Lemma P8.5.36 (Kempe chains).** Let $c$ be a colouring of $G$, let $i \ne j$ be two colours and let $K$ be a component of the subgraph induced by the vertices coloured $i$ or $j$. Exchanging $i$ and $j$ on the vertices of $K$ gives a colouring of $G$.

Lean: not yet stated in Mathlib.

*Proof.* Let $c'$ be the new map. Take an edge $uv$. If neither end is in $K$, nothing changed. If both ends are in $K$, then their colours $i$ and $j$ differ and were both exchanged, so they still differ. If $u$ is in $K$ and $v$ is not, then $c(v)$ is not $i$ or $j$, since $v$ would then be a neighbour of $u$ among the vertices coloured $i$ or $j$, and so in $K$. So $c'(v) = c(v) \notin \{i, j\}$, while $c'(u) \in \{i, j\}$. $\square$

**Example P8.5.37.** Let $G$ be the wheel with hub $v$ and rim $1, \dots, 5$ (the cycle $12345$), and colour $G - v$ by $c(k) = k$, so that the five neighbours of $v$ use all five colours and $v$ has none left. The vertices of colours $1$ and $3$ are $1$ and $3$, which are not adjacent, so $K = \{1\}$ is a chain. Exchanging colours on it gives vertex $1$ the colour $3$, and the colouring remains proper. The neighbours of $v$ now have the colours $3, 2, 3, 4, 5$, so colour $1$ is free for $v$.

**Theorem P8.5.38 (five colours).** Each simple planar graph has $\chi(G) \le 5$.

Lean: not yet stated in Mathlib.

The proof removes a vertex $v$ of degree at most $5$ and colours the rest by induction. The trouble is only a vertex $v$ of degree exactly $5$ whose neighbours carry five different colours. Then one of two colour exchanges frees a colour, and planarity is used to show that they cannot both fail: a chain from the first neighbour to the third separates the second neighbour from the fourth.

*Proof.* Induction on the number $n$ of vertices. If $n \le 5$, give every vertex its own colour. Let $n \ge 6$. By Corollary P8.5.34 choose a vertex $v$ of degree at most $5$. The graph $G - v$ is planar, so it has a colouring with $5$ colours by induction. If the neighbours of $v$ use at most $4$ colours, give $v$ a fifth colour and stop. Otherwise $\deg(v) = 5$ and the neighbours have five different colours.

Fix a plane drawing of $G$ and call the neighbours $v_1, \dots, v_5$ in the order in which the edges $vv_1, \dots, vv_5$ leave $v$ around it. Rename the colours so that $c(v_i) = i$. Let $H_{ij}$ be the subgraph of $G - v$ induced by the vertices coloured $i$ or $j$.

If $v_1$ and $v_3$ lie in different components of $H_{13}$, exchange colours $1$ and $3$ on the component of $v_1$. By Lemma P8.5.36 the result is a colouring of $G - v$. Now $v_1$ has colour $3$, the vertices $v_2, v_4, v_5$ have the colours $2, 4, 5$ as before, and $v_3$ still has colour $3$, since it is not in the exchanged component. So no neighbour of $v$ has colour $1$, and $v$ gets colour $1$.

Otherwise $H_{13}$ contains a path $P$ from $v_1$ to $v_3$. The path $P$ together with the edges $vv_1$ and $vv_3$ is a cycle $C$ of $G$ through $v$. Near $v$, the edges $vv_1$ and $vv_3$ divide a small disc around $v$ into two sectors. One sector contains the beginning of the edge $vv_2$, the other contains the beginnings of $vv_4$ and $vv_5$, by the choice of the order. By (T1) the two sectors lie in different regions of $C$. The arc $vv_2$ meets $C$ only at $v$, because two arcs of a plane graph meet only at a common end and $v_2$, of colour $2$, is not on $C$; so the whole arc beyond $v$, and $v_2$ with it, lies in the region of the sector where the arc begins. The same holds for $vv_4$, so $v_2$ is on one side of $C$ and $v_4$ is on the other. A path from $v_2$ to $v_4$ in $G - v$ must meet $C$ by (T1), and it can only meet it at a vertex of $P$, since it avoids $v$. All vertices of $P$ have colour $1$ or $3$. Hence no path in $G - v$ joins $v_2$ to $v_4$ through vertices of colours $2$ and $4$ only: the vertices $v_2$ and $v_4$ lie in different components of $H_{24}$. Exchange colours $2$ and $4$ on the component of $v_2$. Now $v_2$ has colour $4$ and the other neighbours keep the colours $1, 3, 4, 5$, so colour $2$ is free, and $v$ gets colour $2$. In every case $G$ has a $5$-colouring. $\square$

**Example P8.5.39.** Let $G$ have the wheel above, with hub $h$ and rim $1, \dots, 5$, and in addition two vertices $x, y$ with the edges $1x$, $xy$, $y3$, drawn outside the pentagon so that $x$ and $y$ lie between $1$ and $3$ on the side of vertex $2$. Colour $G - h$ by $c(1), \dots, c(5) = 1, 2, 3, 4, 5$ and $c(x) = 3$, $c(y) = 1$.

| vertex | $1$ | $2$ | $3$ | $4$ | $5$ | $x$ | $y$ |
|---|---|---|---|---|---|---|---|
| colour | $1$ | $2$ | $3$ | $4$ | $5$ | $3$ | $1$ |

Now $H_{13}$ contains the path $1, x, y, 3$, so the first exchange is useless. The cycle $h, 1, x, y, 3$ has vertex $2$ inside and vertices $4, 5$ outside, and $H_{24}$ consists of the two isolated vertices $2$ and $4$. Exchanging on $\{2\}$ gives vertex $2$ the colour $4$, which is proper because its neighbours have the colours $1$ and $3$, and $h$ may take colour $2$.

The five colour theorem was proved by Heawood in 1890, who found the gap in Kempe's attempt to do the same with four colours; the argument above is his. The four colour theorem is true, but its proof is of a different kind.

**Theorem P8.5.40 (four colours).** Each simple planar graph has $\chi(G) \le 4$.

Lean: not yet stated in Mathlib.

This theorem is stated here and not proved. Appel and Haken proved it in 1976 by finding a large list of configurations such that every planar graph contains one of them and each of them can be reduced to a smaller case, and by checking the list with a computer; Robertson, Sanders, Seymour and Thomas gave a shorter proof of the same kind in 1997. No proof that a person can check by hand is known. The bound is sharp, since $K_4$ is planar with $\chi = 4$.

### Examples

The four colour theorem, which has no proof here, can at least be tested on small graphs: an exhaustive search shows that every planar graph on at most seven vertices has $\chi \le 4$. At that size most connected graphs are planar. Of the $21$ connected graphs on five vertices only $K_5$ is not, of the $112$ on six vertices $99$ are planar, and of the $853$ on seven vertices $646$ are.

The edge bound can show that a graph is not planar, but it can fail to do so. Attach one pendant vertex to $K_{3,3}$. The new graph has $7$ vertices and $10$ edges, so it satisfies $m \le 3n - 6 = 15$ and $m \le 2n - 4 = 10$, but it is not planar since it contains $K_{3,3}$. So the count is a test that a graph may pass without being planar, and it is decisive only in tight cases such as $K_5$ and $K_{3,3}$.

On the other side, $K_{3,3}$ with one edge deleted is planar although it has $m = 8 = 2n - 4$ edges, the greatest number that the bound allows. Draw the hexagon $a_1 b_1 a_2 b_2 a_3 b_3$ and add the chord $a_1 b_2$ inside it and the chord $a_2 b_3$ outside it. The deleted edge $a_3 b_1$ would cross the chord $a_1 b_2$ if drawn inside and the chord $a_2 b_3$ if drawn outside, so this drawing cannot be extended to a drawing of $K_{3,3}$.

### Exercises

Exercises 1 to 3 compute with plane graphs, and Exercises 4 to 6 use the edge bound. Exercise 7 applies the edge bound to graphs with all vertices on one face, and Exercise 8 counts the vertices of degree $5$ in a planar graph of minimum degree $5$.

1. [10] Draw $K_5$ minus an edge in the plane, list the face degrees and check $n - m + f = 2$ and $\sum \deg F = 2m$.
2. [M22] Let a plane graph have $n$ vertices, $m$ edges, $f$ faces and $c$ components. Prove that $n - m + f = 1 + c$, using Euler's formula for the components and the fact that the plane graph of each component lies in one face of the others.
3. [M20] Show that a connected simple planar graph with $n \ge 3$ has $m = 3n - 6$ if and only if each face has degree $3$.
4. [M20] Prove that, if $n \ge 11$, then $G$ and $\overline{G}$ cannot both be planar.
5. [M20] Prove that the Petersen graph has girth $5$ and is not planar.
6. [M22] Prove that each simple planar graph without triangles has a vertex of degree at most $3$, and conclude that it has $\chi \le 4$.
7. [M25] A graph is *outerplanar* if it has a plane drawing with every vertex on the outer face. Add one new vertex in the outer face, adjacent to all vertices, to prove that an outerplanar graph with $n \ge 2$ vertices has at most $2n - 3$ edges, and that neither $K_4$ nor $K_{2,3}$ is outerplanar.
8. [M20] Prove that a simple planar graph with minimum degree $5$ has at least $12$ vertices of degree $5$. (The icosahedron has $12$ vertices, all of degree $5$, and $30$ edges.)

### Lean

Mathlib has no definition of a plane graph, of a face or of a planar graph, so none of the results of this section is stated in Lean. The proofs here depend on the Jordan curve theorem, which Mathlib does not have either, so a formal proof of Euler's formula would first need a combinatorial model of drawings, such as rotation systems. Only the chromatic numbers of small graphs can be stated: Mathlib knows that $\chi(K_n) = n$ and the chromatic number of cycles.

### Notes and history

Euler found his formula for polyhedra around 1750. Kuratowski characterised the planar graphs in 1930 by the two forbidden graphs $K_5$ and $K_{3,3}$. The four colour question was asked in 1852 and Kempe published a proof in 1879 that Heawood showed to be wrong in 1890; he kept the part of the argument that gives five colours. The proof of Appel and Haken was the first big proof that depended on a computer. `BoMu08` Chapter 10 treats planar graphs and Chapter 11 the four colour problem, and TAOCP Section 7.2.2 uses the colouring of planar maps as an example of a constraint problem.
