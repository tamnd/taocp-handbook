---
title: Solutions to Chapter 2
sources: [BoMu08]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 2: Trees and their counts

### Section 2.1: Characterisations of trees

**Exercise 2.1-1.** Look for a cycle or a break. (a) is the path $P_5$, a tree. (b) has the triangle $1, 2, 3$ and the separate edge $45$, so it is not connected and not acyclic. (c) is a star with centre $5$ and four leaves, a tree. (d) is the cycle $C_5$, which has $5$ edges and a cycle, so it is not a tree. The trees are (a) and (c).

**Exercise 2.1-2.** Count the edges component by component. A tree with $n_i$ vertices has $n_i - 1$ edges by Theorem P8.2.7, and the sum over the components is $n - c$. So a forest with $n$ vertices and $c$ components has $n - c$ edges. For $n = 20$ and $14$ edges, $c = 20 - 14 = 6$.

**Exercise 2.1-3.** The degree sum $2n - 2$ fixes the number of leaves. Let $L$ be the number of leaves, so that $n = 6 + L$. Then $4 \cdot 3 + 2 \cdot 2 + L = 2(5 + L)$, that is $16 + L = 10 + 2L$ and $L = 6$. The tree has $12$ vertices. One tree is the path $1, 2, 3, 4$ of the four vertices of degree $3$, with the vertex $5$ of degree $2$ joined to $2$ and to a leaf $6$, the vertex $7$ of degree $2$ joined to $3$ and to a leaf $8$, two leaves $9, 10$ joined to $1$, and two leaves $11, 12$ joined to $4$. It has $11$ edges and is connected, so it is a tree, with the degrees $3, 3, 3, 3, 2, 2$ and six $1$s.

```
 9   10             11  12
   \ /               \ /
    1 --- 2 --- 3 --- 4
          |     |
          5     7
          |     |
          6     8
```

The edges are $12, 23, 34, 25, 56, 37, 78$ and the four leaf edges $(1, 9)$, $(1, 10)$, $(4, 11)$, $(4, 12)$.

**Exercise 2.1-4.** Let the tree have $n \ge 2$ vertices and exactly two leaves. All other vertices have degree at least $2$. The degrees sum to $2n - 2$, so the $n - 2$ non-leaves sum to $2n - 4$, and each has degree exactly $2$. Start at one leaf and walk: each step leaves the current vertex by the one edge that was not used to enter it. The walk cannot return to a vertex, since that would close a cycle, so it ends, and it ends at a vertex of degree $1$, the other leaf. Since the graph is connected and every vertex has degree at most $2$, no vertex lies off this walk. So the tree is a path.

**Exercise 2.1-5.** Join the long halves of two disjoint longest paths by a connecting path. Let $P$ and $Q$ be longest paths with $\ell$ edges and no common vertex. Among all pairs $(x, y)$ with $x$ on $P$ and $y$ on $Q$, choose one with the shortest path $R$ between $x$ and $y$. Then $R$ has at least one edge, and no inner vertex of $R$ is on $P$ or $Q$. The vertex $x$ cuts $P$ into two parts, one of which has at least $\ell/2$ edges. The same holds for $y$ and $Q$. Join the long part of $P$, the path $R$, and the long part of $Q$. The result is a path, since the three pieces have no common vertex except at $x$ and $y$, and it has more than $\ell/2 + \ell/2 = \ell$ edges. This contradicts the choice of $\ell$.

**Exercise 2.1-6.** The degrees sum to $10$, and the largest degree $\Delta$ decides the case. The six trees are as follows.

| tree | degrees | description |
|---|---|---|
| path | 2,2,2,2,1,1 | $1 - 2 - 3 - 4 - 5 - 6$ |
| star | 5,1,1,1,1,1 | centre with five leaves |
| broom | 4,2,1,1,1,1 | a star $K_{1,4}$ with one edge subdivided |
| double star | 3,3,1,1,1,1 | two adjacent vertices with two leaves each |
| spider A | 3,2,2,1,1,1 | a vertex with three legs of lengths $1, 1, 3$ |
| spider B | 3,2,2,1,1,1 | a vertex with three legs of lengths $1, 2, 2$ |

$\Delta = 5$ gives the star. $\Delta = 2$ gives a tree with two leaves, the path, by Exercise 2.1-4. $\Delta = 4$: the vertex $u$ of degree $4$ has four neighbours, and the sixth vertex is joined to one of them, since it cannot be joined to $u$. This is the broom, unique. $\Delta = 3$ with the degrees $(3, 3, 1, 1, 1, 1)$: two vertices of degree $3$ that are not adjacent have at most one common neighbour, since two common neighbours give a $4$-cycle. Then the two vertices and their neighbours are at least $2 + 3 + 3 - 1 = 7 > 6$ vertices. So they are adjacent, and each has two leaves: the double star. $\Delta = 3$ with the degrees $(3, 2, 2, 1, 1, 1)$: delete the three leaves. The remaining three vertices, $u$ of degree $3$ and $x, y$ of degree $2$, form a tree on three vertices, a path. If $u$ is the middle of the path, then $x$ and $y$ have one leaf each and $u$ has one: legs $1, 2, 2$. If $u$ is an end, say the path is $u, x, y$, then $x$ has no leaf, $y$ has one, and $u$ has two: legs $1, 1, 3$. The sequences $(3, 3, 2, \dots)$ and others do not sum to $10$. So there are exactly $6$ classes.

**Exercise 2.1-7.** Induction on $n$, building the tree by adding a leaf. For $n = 2$ the degrees are $(1, 1)$ and the tree is one edge. Let $n \ge 3$. Since the sum is $2n - 2 < 2n$, some $d_i = 1$. Since the sum is larger than $n$, some $d_j \ge 2$. Delete $d_i$ and replace $d_j$ by $d_j - 1$. The $n - 1$ numbers are positive and sum to $2n - 2 - 2 = 2(n - 1) - 2$. By induction a tree $T'$ has these degrees. Add a new vertex $i$ joined to $j$. The result is a tree with the degrees $d_1, \dots, d_n$.

**Exercise 2.1-8.** Let $G$ be connected with $n$ vertices and $n$ edges. Take a spanning tree $T$ of $G$, with $n - 1$ edges. Then $G = T + e$ for one edge $e = uv$. Each cycle of $G$ contains $e$, since $T$ has no cycle. A cycle through $e$ is $e$ together with a path of $T$ from $v$ to $u$, and this path is unique by Theorem P8.2.7(d). So $G$ has exactly one cycle.

### Section 2.2: Spanning trees and greedy algorithms

**Exercise 2.2-1.** $H$ has $5$ vertices and $6$ edges, so a spanning tree is obtained by deleting $2$ edges, and the pair of deleted edges must meet every cycle of $H$. The cycles are the triangle $\{12, 25, 15\}$, the square $\{12, 23, 34, 41\}$ and the pentagon $\{15, 25, 23, 34, 41\}$. If $12$ is deleted, it meets the triangle and the square, and the second edge must meet the pentagon: $5$ choices. If $12$ is not deleted, one deleted edge is in $\{15, 25\}$ for the triangle and the other in $\{23, 34, 41\}$ for the square, and then the pentagon is met too: $2 \cdot 3 = 6$ choices. Total $11$.

**Exercise 2.2-2.** The graph $\theta(a, b, c)$ is three paths of $a$, $b$, $c$ edges between $u$ and $v$, and a spanning tree of $\theta(a, b, c)$ has $n - 1$ edges, where $n = a + b + c - 1$ and $m = a + b + c$, so two edges are deleted. If both are on the same path, the inner vertices between them are cut off. If they are on two different paths, the graph that is left is connected, since one path is intact and joins $u$ and $v$ and the others are attached by their pieces to $u$ or to $v$. The number of choices is $ab + ac + bc$. The graph $H$ has the paths $12$, $1\text{-}5\text{-}2$ and $1\text{-}4\text{-}3\text{-}2$ between $1$ and $2$, so $(a, b, c) = (1, 2, 3)$ and $\tau = 2 + 6 + 3 = 11$. For $(1,2,3)$, $(2,2,2)$, $(1,3,4)$ and $(2,3,3)$ the formula gives $11, 12, 19, 21$, the values of the matrix-tree determinant.

**Exercise 2.2-3.** Kruskal's algorithm keeps an edge of the sorted list when it joins two components. The sorted order is $13\,(1)$, $23\,(2)$, $12\,(3)$, $14\,(4)$, $24\,(5)$, $34\,(6)$.

| step | edge | weight | action |
|---|---|---|---|
| 1 | 13 | 1 | add |
| 2 | 23 | 2 | add |
| 3 | 12 | 3 | reject, 1 and 2 are in one component |
| 4 | 14 | 4 | add |

Three edges are added, so the algorithm stops. The tree is $\{13, 23, 14\}$ with weight $7$.

**Exercise 2.2-4.** Prim's algorithm grows a tree from $r$ by the lightest leaving edge. With $r = 4$: $S = \{4\}$, the leaving edges are $14\,(4)$, $24\,(5)$, $34\,(6)$, choose $14$. $S = \{1, 4\}$: the leaving edges are $12\,(3)$, $13\,(1)$, $24\,(5)$, $34\,(6)$, choose $13$. $S = \{1, 3, 4\}$: the leaving edges are $12\,(3)$, $23\,(2)$, $24\,(5)$, choose $23$. The tree is $\{14, 13, 23\}$ with weight $7$. It is the same tree as in Exercise 2.2-3, as it must be, since the weights are different (Exercise 2.2-5).

**Exercise 2.2-5.** Let $T \ne T'$ be two minimum spanning trees. Among the edges of the symmetric difference choose the edge $e$ of least weight. By the symmetry of the roles let $e \in T \setminus T'$. The graph $T' + e$ has a cycle through $e$, and the cycle is not in $T$, so it has an edge $f \notin T$. Then $f \in T' \setminus T$, $f \ne e$, and $w(f) > w(e)$, since $e$ is the lightest in the symmetric difference and the weights are different. The graph $T' - f + e$ is a spanning tree: it is connected, since $f$ lay on a cycle of $T' + e$, and it has $n - 1$ edges. Its weight is less than $w(T')$, which contradicts the minimality of $T'$.

**Exercise 2.2-6.** Let $T$ be a minimum spanning tree, let its heaviest edge $e$ have weight $b$, and suppose that a spanning tree $T^*$ has all weights less than $b$. The graph $T - e$ has two components $A$ and $B$. The tree $T^*$ connects $A$ to $B$, so it has an edge $f$ between them, with $w(f) < b = w(e)$. Then $T - e + f$ is a spanning tree with less weight than $T$, a contradiction. So no spanning tree has a smaller largest weight than $T$.

**Exercise 2.2-7.** Use induction on $|T \setminus T'|$. If it is $0$, then $T = T'$. Otherwise take $e \in T \setminus T'$. By Theorem P8.2.25 there is $f \in T' \setminus T$ with $T_1 = T - e + f$ a spanning tree. The trees $T$ and $T_1$ are adjacent, and $|T_1 \setminus T'| = |T \setminus T'| - 1$, since $e$ is gone and the new edge $f$ lies in $T'$. By induction there is a path from $T_1$ to $T'$ in the tree graph.

**Exercise 2.2-8.** Theorem P8.2.28 splits the trees into those without $e$ and those with $e$: $\tau(H) = \tau(H - e) + \tau(H / e)$. Take $e = 15$. The graph $H - e$ is the square $1, 2, 3, 4$ with the pendant edge $25$. It has $4$ spanning trees, since the pendant edge is in each of them and the square gives $4$. The graph $H / e$ has the vertices $x$ (for $1$ and $5$), $2$, $3$, $4$ and the edges $x2$ and $x2$ (from $12$ and $25$), $23$, $34$, $4x$ (from $41$). It is a $4$-cycle with one doubled edge. A spanning tree has $3$ of the $5$ edges. There are $\binom{5}{3} = 10$ subsets and the $3$ that contain both parallel edges are not trees, the others are. So $\tau(H / e) = 7$ and $\tau(H) = 4 + 7 = 11$, as in Exercise 2.2-1.

### Section 2.3: The Prüfer code and the formula of Cayley

**Exercise 2.3-1.** In the path $1, \dots, 7$ the smallest leaf is $1$, with neighbour $2$. Then $2$ with neighbour $3$, then $3$ with $4$, then $4$ with $5$, then $5$ with $6$. The code is $2, 3, 4, 5, 6$.

**Exercise 2.3-2.** Decode $4, 4, 2, 6, 6$ with $n = 7$. The counts are $c(4) = 3$, $c(2) = 2$, $c(6) = 3$ and $1$ for $1, 3, 5, 7$.

| step | smallest vertex with $c = 1$ | edge | counts that change |
|---|---|---|---|
| 1 | 1 | 1 4 | $c(4) = 2$ |
| 2 | 3 | 3 4 | $c(4) = 1$ |
| 3 | 4 | 4 2 | $c(2) = 1$ |
| 4 | 2 | 2 6 | $c(6) = 2$ |
| 5 | 5 | 5 6 | $c(6) = 1$ |

The last edge joins $6$ and $7$. The edges are $14, 34, 24, 26, 56, 67$, and the code of this tree is again $4, 4, 2, 6, 6$.

**Exercise 2.3-3.** If all letters equal $v$, then $v$ has degree $1 + (n - 2) = n - 1$ by Lemma P8.2.44, so $v$ is joined to all others and the tree is the star with centre $v$. The code of a star with centre $v$ is $v, \dots, v$, since every deleted leaf has the neighbour $v$. If the $n - 2$ letters are different, then $n - 2$ vertices have degree $2$ and the other two have degree $1$. By Exercise 2.1-4 the tree is a path. Conversely, in a path the vertices of degree $2$ are the letters of the code and each occurs once. So the trees with different letters are exactly the paths.

**Exercise 2.3-4.** Vertex $1$ is a leaf if and only if $1$ does not occur in the code, so the codes are the words over $\{2, \dots, n\}$, which are $(n-1)^{n-2}$. Vertices $1$ and $2$ are both leaves if and only if neither occurs, so the words are over $\{3, \dots, n\}$ and there are $(n-2)^{n-2}$. For $n = 4$ these are the four words $33, 34, 43, 44$, and in Example P8.2.43 they give the trees $\{13, 23, 34\}$, $\{13, 24, 34\}$, $\{14, 23, 34\}$ and $\{14, 24, 34\}$, in which $1$ and $2$ are leaves.

**Exercise 2.3-5.** By Lemma P8.2.44 vertex $1$ has degree $k$ if and only if $1$ occurs $k - 1$ times. Choose the $k - 1$ places of $1$ among the $n - 2$ places in $\binom{n-2}{k-1}$ ways. Fill the other places with letters from $\{2, \dots, n\}$. The number of the other places is $(n - 2) - (k - 1) = n - k - 1$, which gives $(n-1)^{n-k-1}$. For $n = 5$ and $k = 1, 2, 3, 4$: $1 \cdot 64$, $3 \cdot 16$, $3 \cdot 4$, $1 \cdot 1$, that is $64, 48, 12, 1$, and the sum is $125 = 5^3$.

**Exercise 2.3-6.** By Cayley's formula there are $(n - 1) n^{n-2}$ pairs $(e, T)$ with $e$ an edge of the tree $T$. A renaming of the vertices maps trees through $e$ to trees through the image of $e$ and keeps the count, so each of the $\binom{n}{2}$ edges is in the same number $x$ of trees. So $\binom{n}{2} x = (n-1) n^{n-2}$ and $x = 2 n^{n-3}$.

**Exercise 2.3-7.** Add the vertex $0$ and join it to $1, \dots, k$. A forest as in the statement becomes a tree on $\{0, \dots, n\}$ in which $0$ has the neighbours $1, \dots, k$. Conversely, in a tree on $\{0, \dots, n\}$ with $N(0) = \{1, \dots, k\}$ the graph without $0$ is a forest with $k$ components, each containing exactly one neighbour of $0$, since two neighbours in one component would make a cycle through $0$. The two maps are inverse. The trees on $n + 1$ vertices in which $0$ has degree $k$ number $\binom{n-1}{k-1} n^{n-k}$, by Exercise 2.3-5 with $n + 1$ in place of $n$. A permutation of $\{1, \dots, n\}$ maps the trees with $N(0) = I$ to those with $N(0) = I'$ for each two $k$-sets, so each $k$-set has the same count. So the number is $\binom{n-1}{k-1} n^{n-k} / \binom{n}{k} = \frac{k}{n} n^{n-k} = k\,n^{n-k-1}$. For $(n, k) = (4, 2), (5, 2), (5, 3), (6, 2)$ this gives $8, 50, 15, 432$, which a direct count of the forests confirms.

**Exercise 2.3-8.** A labelling of $T$ is a bijection from the vertex set of $T$ onto $\{1, \dots, n\}$, and there are $n!$ of them. Each labelled tree that is isomorphic to $T$ arises from exactly $|\mathrm{Aut}(T)|$ labellings, since two labellings give the same tree exactly when they differ by an automorphism. So the count is $n!/|\mathrm{Aut}(T)|$. The path has the two automorphisms of the identity and the reversal, so $n!/2$ labelled paths. The star has $(n-1)!$ automorphisms, which permute the leaves, so $n$ labelled stars. For $n = 5$ the path gives $60$ and the star $5$. The third shape, with the degrees $(3, 2, 1, 1, 1)$, has the two automorphisms that swap the two leaves at the vertex of degree $3$, so it gives $60$. The sum is $125$.

**Exercise 2.3-9.** Choose a tree in $n^{n-2}$ ways and a root in $n$ ways. So there are $n \cdot n^{n-2} = n^{n-1}$ rooted trees. For $n = 4$ the number is $64$.

### Section 2.4: The matrix-tree theorem

**Exercise 2.4-1.** Delete the row and the column $3$ of the matrix of Example P8.2.60. The rows and columns $1, 2, 4$ remain: $\begin{pmatrix} 3 & -1 & -1 \\ -1 & 3 & -1 \\ -1 & -1 & 2 \end{pmatrix}$. The determinant is $3(6 - 1) - (-1)(-2 - 1) + (-1)(1 + 3) = 15 - 3 - 4 = 8$.

**Exercise 2.4-2.** After the deletion of $a_1$ the matrix has the rows $a_2, b_1, b_2, b_3$: $\begin{pmatrix} 3 & -1 & -1 & -1 \\ -1 & 2 & 0 & 0 \\ -1 & 0 & 2 & 0 \\ -1 & 0 & 0 & 2 \end{pmatrix}$. Add $\frac12$ of each of the last three rows to the first row. The first row becomes $(3 - \frac32, 0, 0, 0) = (\frac32, 0, 0, 0)$, and the matrix is lower triangular with the diagonal $\frac32, 2, 2, 2$. The determinant is $\frac32 \cdot 8 = 12$.

**Exercise 2.4-3.** The idea is that the kernel of $L$ forces the adjugate to be a constant matrix. The rows of $L$ sum to $0$, so $L\mathbf 1 = 0$ and $\det L = 0$. Then $L \operatorname{adj}(L) = \det(L)\, I = 0$, so each column of the adjugate lies in the kernel of $L$. Let $G$ be connected. By Theorem P8.2.72 a principal minor is $\tau(G) > 0$, so the rank of $L$ is at least $n - 1$, and at most $n - 1$ since $L\mathbf 1 = 0$. So the kernel is spanned by $\mathbf 1$, and each column of the adjugate is a constant vector. The matrix $L$ is symmetric, so the adjugate is symmetric. A symmetric matrix with constant columns has all entries equal. The diagonal entries are the principal minors, equal to $\tau(G)$, so all cofactors equal $\tau(G)$. If $G$ is not connected, the indicator vectors of two components are independent vectors of the kernel, so the rank is at most $n - 2$ and all minors of size $n - 1$ vanish.

**Exercise 2.4-4.** The Laplacian is $\begin{pmatrix} 3 & -2 & -1 \\ -2 & 3 & -1 \\ -1 & -1 & 2 \end{pmatrix}$. Delete the first row and column: $\det\begin{pmatrix} 3 & -1 \\ -1 & 2 \end{pmatrix} = 5$. Call the parallel edges $a$ and $a'$, the edge $13$ is $b$ and the edge $23$ is $c$. The spanning trees are the pairs of edges that do not contain both $a$ and $a'$: $ab, ac, a'b, a'c, bc$. That is $5$ trees.

**Exercise 2.4-5.** Let $P$ be the matrix that swaps $1 \leftrightarrow 2$, $3 \leftrightarrow 4$, $5 \leftrightarrow 6$. The adjacency matrix is $A = J - I - P$, the graph is regular of degree $4$, and $L = 4I - A = 5I - J + P$. The all-ones vector has $L\mathbf 1 = 5 - 6 + 1 = 0$. A vector that is constant on each pair and has sum $0$ (a space of dimension $2$) has $Jx = 0$, $Px = x$, so $Lx = 6x$. A vector with $x_{2i} = -x_{2i-1}$ (a space of dimension $3$) has $Jx = 0$ and $Px = -x$, so $Lx = 4x$. These are $1 + 2 + 3 = 6$ independent vectors. The eigenvalues are $0, 4, 4, 4, 6, 6$. By Corollary P8.2.75, $\tau = \frac16 \cdot 4^3 \cdot 6^2 = 384$.

**Exercise 2.4-6.** For $\chi_S(x) = (-1)^{S \cdot x}$ and a neighbour $y = x \oplus e_i$ of $x$, $\chi_S(y) = (-1)^{[i \in S]} \chi_S(x)$. So $(L\chi_S)(x) = 3\chi_S(x) - \sum_{i=1}^{3} (-1)^{[i \in S]} \chi_S(x) = (3 - (3 - 2|S|))\chi_S(x) = 2|S|\,\chi_S(x)$. The eight functions $\chi_S$ are orthogonal, so they are a basis of eigenvectors. The eigenvalues are $0$ once, $2$ three times, $4$ three times and $6$ once. By Corollary P8.2.75, $\tau(Q_3) = \frac18 \cdot 2^3 \cdot 4^3 \cdot 6 = 384$. This is also the number of the octahedron in Exercise 2.4-5, although the two graphs are different.

**Exercise 2.4-7.** After the deletion of the hub the matrix is the circulant $\begin{pmatrix} 3 & -1 & -1 \\ -1 & 3 & -1 \\ -1 & -1 & 3 \end{pmatrix} = 4I - J$. Its eigenvalues are $4 - 3 = 1$ on $\mathbf 1$ and $4$ twice on the vectors with sum $0$. The determinant is $1 \cdot 4 \cdot 4 = 16 = \tau(K_4)$.

**Exercise 2.4-8.** The spanning trees of $K_n - e$ are the spanning trees of $K_n$ that do not contain $e$. By Exercise 2.3-6 the number is $n^{n-2} - 2n^{n-3} = (n - 2) n^{n-3}$. For $n = 4, 5, 6$ the values are $8, 75, 864$, the determinants of the Laplacian.
