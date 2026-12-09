---
title: Oriented trees and the matrix-tree theorem
follows: "2.3.4.2"
sources: [BoMu08, Knu97]
reads_with: [BoMu08:2, BoMu08:4]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Oriented trees and the matrix-tree theorem

### Statement

An oriented tree is a tree whose edges all point the same way along the paths to one vertex, the root. It appears as the parent links of a data structure and as the skeleton of an Euler circuit, so counting the oriented trees that span a digraph is a natural question. The answer is a determinant, and its proof follows the idea of Section 2.4 but needs no product of two matrices.

The first task is to say what such a tree is in terms of degrees and reachability, which are the things an algorithm can test.

**Definition P8.3.63 (arborescence).** Let $T$ be a digraph with $n$ vertices and let $r$ be a vertex. $T$ is an *arborescence with root $r$* (an *out-tree*) if $r$ has in-degree $0$, each other vertex has in-degree $1$, and each vertex is reachable from $r$. The digraph obtained by reversing all arcs of an arborescence is an *in-tree with root $r$*. A *spanning arborescence* of a digraph $G$ is a set of arcs of $G$ that forms an arborescence on all vertices of $G$.

Lean: not yet stated in Mathlib. The undirected form is `SimpleGraph.IsTree`.

**Example P8.3.64.** The arcs $r \to a$, $r \to b$, $a \to c$ form an arborescence with root $r$ on $\{r, a, b, c\}$. The in-degrees are $0, 1, 1, 1$ for $r, a, b, c$. Reversed, the arcs $a \to r$, $b \to r$, $c \to a$ form an in-tree. This is the form that TAOCP calls an oriented tree.

| vertex | $r$ | $a$ | $b$ | $c$ |
|---|---|---|---|---|
| out-neighbours | $a, b$ | $c$ | none | none |
| in-degree | 0 | 1 | 1 | 1 |

**Example P8.3.65.** The arcs $1\to2$, $2\to3$, $3\to1$ are not an arborescence for any root: each vertex has in-degree $1$ and no vertex has in-degree $0$. The arcs $1\to3$, $2\to3$ are not one either, since $3$ has in-degree $2$.

Counting arcs can replace one of the conditions.

**Proposition P8.3.66 (forms of an arborescence).** Let $T$ be a digraph with $n \ge 1$ vertices and let $r$ be a vertex. The following are equivalent. (a) $T$ is an arborescence with root $r$. (b) Each vertex is reachable from $r$, and $T$ has $n - 1$ arcs. (c) The underlying graph of $T$ is a tree and each arc points away from $r$.

Lean: not yet stated in Mathlib.

*Proof.* The chain (a), (b), (c), (a) uses the fact that a connected graph with $n - 1$ edges is a tree. For (a) implies (b), the in-degrees sum to the number of arcs, which is $0 + (n-1) = n - 1$. For (b) implies (c), the underlying graph is connected, since each vertex is joined to $r$ by a walk, and it has $n - 1$ edges, so it is a tree by the characterisation of trees in Section 2.1. In particular it has no loop and no parallel edges. For each vertex $x$, a directed walk from $r$ to $x$ contains a directed path from $r$ to $x$, and this is a path of the tree, so it is the unique tree path $P_x$. Take an arc between $u$ and $v$ and let $v$ be the endpoint that is farther from $r$ in the tree. Then $P_v$ ends with the edge $uv$. Since $P_v$ is a directed path, this edge is used from $u$ to $v$, so the arc is $u \to v$, and it points away from $r$. For (c) implies (a), each vertex $v \ne r$ has exactly one edge on the path to $r$, the edge to its parent, and this arc enters $v$. Each other edge at $v$ leads to a child and, pointing away from $r$, leaves $v$. So the in-degree of $v$ is $1$. All edges at $r$ leave it, so the in-degree of $r$ is $0$. The directed path along the tree from $r$ reaches each vertex. $\square$

**Example P8.3.67.** In the arborescence of Example P8.3.64 the number of arcs is $3 = 4 - 1$, and the underlying graph is the tree with the edges $ra$, $rb$, $ac$.

**Example P8.3.68.** The digraph with the arcs $1\to2$, $2\to3$, $1\to3$ has $3$ arcs on $3$ vertices, so it is not an arborescence. Its subsets $\{1\to2, 1\to3\}$ and $\{1\to2, 2\to3\}$ are arborescences with the root $1$.

How many are there? The count is a determinant of a matrix that records in-degrees and arcs, which the next definition names.

**Definition P8.3.69 (Laplacian of a digraph).** Let $G$ be a digraph on the vertices $1, \dots, n$. Its *Laplacian* $L$ is the $n \times n$ matrix with $L_{vv}$ equal to the number of arcs into $v$ that are not loops, and $L_{vu} = -(\text{the number of arcs } u \to v)$ for $u \ne v$. Let $\tau(G; r)$ be the number of spanning arborescences of $G$ with the root $r$. Parallel arcs count separately.

Lean: Mathlib `SimpleGraph.lapMatrix` is the Laplacian of a simple graph; the digraph form is not defined.

**Example P8.3.70.** The digraph $G$ of Example P8.3.3 has the arcs $1\to2$, $1\to3$, $2\to3$, $3\to2$, $2\to4$, $3\to4$, $4\to1$. Its Laplacian has the in-degrees $1, 2, 2, 2$ on the diagonal.

$$L = \begin{pmatrix} 1 & 0 & 0 & -1 \\ -1 & 2 & -1 & 0 \\ -1 & -1 & 2 & 0 \\ 0 & -1 & -1 & 2 \end{pmatrix}$$

Entry $L_{vu}$ is $-1$ when there is an arc $u \to v$. The sum of each row is $0$, since each arc into $v$ adds $1$ to the diagonal entry and $-1$ to an entry off it.

**Example P8.3.71.** The directed triangle $1\to2\to3\to1$ has $L = \begin{pmatrix} 1 & 0 & -1 \\ -1 & 1 & 0 \\ 0 & -1 & 1 \end{pmatrix}$. Here the columns sum to $0$ as well, which is a special feature of balanced digraphs (Corollary P8.3.85).

### Proof

Because every row of $L$ sums to $0$, its determinant is $0$, and the count has to come from a minor. The proof expands that minor row by row into a sum over the ways to choose one arc into each vertex other than the root. A choice that forms an arborescence contributes $1$, and any other choice closes a cycle, which makes its rows dependent.

**Theorem P8.3.72 (matrix-tree theorem for digraphs).** Let $G$ be a digraph and let $r$ be a vertex. Then $\tau(G; r)$ equals the determinant of the matrix obtained from $L$ by deleting the row $r$ and the column $r$.

Lean: not yet stated in Mathlib. For simple graphs Mathlib has the Laplacian `SimpleGraph.lapMatrix`; the matrix-tree theorem is not in Lean yet.

*Proof.* The determinant splits by linearity, and then an arborescence contributes $1$ and any other choice $0$.

Step 1, the expansion. Let $V'$ be the set of vertices other than $r$ and let $M$ be the matrix in the claim, with rows and columns indexed by $V'$. For an arc $a$ with the head $v \in V'$ and the tail $t$, let $x_a$ be the row vector in $\mathbb{Z}^{V'}$ that has $1$ at $v$ and $-1$ at $t$, where an entry at $r$ is dropped, and where $x_a = 0$ if $a$ is a loop. Row $v$ of $M$ is the sum of $x_a$ over all arcs $a$ with the head $v$. By linearity of the determinant in each row, $\det M$ is the sum, over all choices of one arc $a_v$ into $v$ for each $v \in V'$, of $\det M_f$, where $M_f$ has the rows $x_{a_v}$. A vertex without in-arcs gives an empty sum and then $\det M = 0 = \tau(G; r)$, which is the claim. Fix a choice $f = (a_v)_{v \in V'}$ and let $p(v)$ be the tail of $a_v$. The next two steps show that $\det M_f = 1$ if the arcs $a_v$ form a spanning arborescence with the root $r$, and $\det M_f = 0$ otherwise.

Step 2, an arborescence gives $1$. Let the arcs $a_v$ form an arborescence. Each vertex has a depth, the length of the path from $r$. The parent $p(v)$ has depth one less than $v$. Order the vertices of $V'$ by depth. In this order, row $v$ of $M_f$ has $1$ at the column $v$, it may have $-1$ at the column $p(v)$, which comes earlier, and it has no other entry. So $M_f$ is lower triangular with the diagonal $1$ and $\det M_f = 1$. (Listing rows and columns in the same order does not change the determinant.)

Step 3, any other choice gives $0$. Let the arcs not form an arborescence. The function $p$ on $V'$ maps a vertex to a vertex of $V' \cup \{r\}$. If following $p$ from each vertex of $V'$ reached $r$, the arcs $a_v$ would have in-degree $1$ at each vertex of $V'$, in-degree $0$ at $r$, and each vertex would be reachable from $r$ backward along $p$, so they would form an arborescence. So some vertex $v_1$ never reaches $r$. Then the sequence $v_1, p(v_1), p(p(v_1)), \dots$ stays in $V'$ and so repeats, and it contains a cycle $u_1, \dots, u_k$ with $p(u_i) = u_{i+1}$ and $p(u_k) = u_1$, where $k \ge 1$ and $k = 1$ is a loop. The sum of the rows $x_{a_{u_i}}$ for $i = 1, \dots, k$ is $\sum_i (e_{u_i} - e_{u_{i+1}}) = 0$. The rows are dependent and $\det M_f = 0$.

Each spanning arborescence with root $r$ has exactly one arc into each vertex of $V'$, so it comes from exactly one choice $f$. Hence $\det M = \tau(G; r)$. $\square$

**Example P8.3.73.** For $G$ of Example P8.3.70, delete the row and column $1$: the matrix $\begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & 0 \\ -1 & -1 & 2 \end{pmatrix}$ has the determinant $2 \cdot (4 - 1) = 6$. So $\tau(G; 1) = 6$. Delete the row and column $4$: the matrix $\begin{pmatrix} 1 & 0 & 0 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{pmatrix}$ has the determinant $1 \cdot (4 - 1) = 3$, so $\tau(G; 4) = 3$. Also $\tau(G; 2) = \tau(G; 3) = 3$. The numbers depend on the root, since $G$ is not balanced: the vertex $1$ has out-degree $2$ and in-degree $1$.

Parallel arcs are counted separately.

**Example P8.3.74.** The digraph $H$ has the arcs $1\to2$ twice, $2\to3$, $3\to1$, and it has the Laplacian $\begin{pmatrix} 1 & 0 & -1 \\ -2 & 2 & 0 \\ 0 & -1 & 1 \end{pmatrix}$. Deleting row and column $1$, $2$, $3$ in turn gives the determinants $2, 1, 2$. The root $1$ has the two arborescences $\{1\to2, 2\to3\}$ with either of the parallel arcs. The root $2$ has the one arborescence $\{2\to3, 3\to1\}$. The root $3$ has $\{3\to1\}$ with one of two parallel arcs $1\to2$.

Reversing all arcs turns arborescences into in-trees, so the same theorem counts those.

**Corollary P8.3.75 (in-trees).** The number of spanning in-trees with the root $r$ equals the determinant of the matrix obtained from $L'$ by deleting the row $r$ and the column $r$, where $L'$ has $d^+(v)$ on the diagonal (loops excluded) and $L'_{uv} = -(\text{the number of arcs } u \to v)$.

Lean: not yet stated in Mathlib.

*Proof.* The in-trees of $G$ with root $r$ are the reversals of the arborescences with root $r$ of the digraph $G^{\mathrm{rev}}$ that has all arcs reversed. The Laplacian of $G^{\mathrm{rev}}$ is $L'$. $\square$

**Example P8.3.76.** For $G$ of Example P8.3.70 the in-trees with the root $4$ are $6$ in number and with each of the roots $1, 2, 3$ there are $3$.

**Example P8.3.77.** For the directed triangle of Example P8.3.71 both counts are $1$ for each root, as the determinant of each $2 \times 2$ minor is $1$.

Replacing each edge of a graph by two opposite arcs makes the theorem count spanning trees, which links this section to Section 2.4.

**Corollary P8.3.78 (graphs).** Let $G$ be a graph and let $G^*$ be the digraph that replaces each edge $\{u, v\}$ by the two arcs $u \to v$ and $v \to u$. The spanning trees of $G$ and the spanning arborescences of $G^*$ with root $r$ are in bijection, by orienting each tree away from $r$. So $\tau(G^*; r)$ is the number of spanning trees of $G$.

Lean: not yet stated in Mathlib.

*Proof.* A spanning arborescence of $G^*$ with root $r$ uses at most one of the two arcs of each edge, since its underlying graph is a tree by Proposition P8.3.66 and a tree has no two edges between the same vertices. Dropping the directions gives a spanning tree of $G$. Conversely, orienting a spanning tree away from $r$ gives an arborescence by Proposition P8.3.66. The two maps are inverse. $\square$

**Example P8.3.79.** For the complete graph $K_n$ the digraph $K_n^*$ has the Laplacian $nI - J$, where $J$ is the matrix of ones. Deleting a row and a column leaves $nI_{n-1} - J_{n-1}$ with the eigenvalues $n$ ($n - 2$ times) and $n - (n - 1) = 1$. So $\tau(K_n^*; r) = n^{n-2}$, which is Cayley's formula. For $n = 3$ this is $3$, for $n = 4$ it is $16$, for $n = 5$ it is $125$.

**Example P8.3.80.** The transitive tournament on $\{1, \dots, n\}$ has the arcs $a \to b$ for $a < b$. Then $\tau(T; 1) = (n-1)!$, since each vertex $v \ge 2$ chooses its parent among the $v - 1$ smaller vertices freely, and $\tau(T; r) = 0$ for $r \ge 2$, since $1$ is not reachable from $r$. The determinant agrees: after deleting row and column $1$ the matrix is lower triangular with the diagonal $1, 2, \dots, n - 1$. For $n = 4$ this is $6$.

Examples P8.3.73 and P8.3.80 show that the count depends on the root. For a balanced digraph it does not, and the reason is a property of matrices whose rows and columns both sum to $0$.

**Lemma P8.3.81 (equal cofactors).** Let $M$ be a square matrix in which every row sum and every column sum is $0$. Then all cofactors of $M$ are equal.

Lean: not yet stated in Mathlib.

*Proof.* The adjugate $\mathrm{adj}(M)$ is annihilated by $M$ on both sides, and the kernels of $M$ on both sides are spanned by the vector of ones, so every row and every column of the adjugate is constant. Let $n$ be the order. Each row sum is $0$, so the vector $\mathbf 1$ of ones satisfies $M\mathbf 1 = 0$, and $\det M = 0$. Hence $M\,\mathrm{adj}(M) = \mathrm{adj}(M)\,M = \det(M) I = 0$, where $\mathrm{adj}(M)$ is the transpose of the matrix of cofactors. If $\mathrm{adj}(M) = 0$, all cofactors are $0$ and the claim holds. Otherwise some $(n-1) \times (n-1)$ minor is not $0$, so $M$ has rank $n - 1$, and its kernel is spanned by $\mathbf 1$ and its left kernel by $\mathbf 1^T$. Each column of $\mathrm{adj}(M)$ lies in the kernel of $M$, so it is a multiple of $\mathbf 1$, and each row of $\mathrm{adj}(M)$ lies in the left kernel, so it is a multiple of $\mathbf 1^T$. So the entry $\mathrm{adj}(M)_{ij}$ depends only on $j$, and also only on $i$. Hence all entries are equal. $\square$

**Example P8.3.82.** The matrix $\begin{pmatrix} 1 & -1 & 0 \\ 0 & 1 & -1 \\ -1 & 0 & 1 \end{pmatrix}$ is the Laplacian of the directed triangle $1\to3\to2\to1$. All nine cofactors equal $1$.

**Example P8.3.83.** For $M = \begin{pmatrix} 2 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{pmatrix}$ all cofactors equal $3$.

The hypothesis on the columns is what the next definition provides.

**Definition P8.3.84 (balanced).** A digraph is *balanced* if $d^+(v) = d^-(v)$ for each vertex $v$.

**Corollary P8.3.85 (balanced digraphs).** Let $G$ be a balanced digraph. Then $\tau(G; r)$, and the number of spanning in-trees with root $r$, are the same number $t(G)$ for all $r$.

Lean: not yet stated in Mathlib.

*Proof.* The idea is to check that $L$ meets the hypothesis of Lemma P8.3.81. The row sums of $L$ are $0$. The column $v$ of $L$ has the sum $L_{vv} - \sum_{w \ne v} (\text{the number of arcs } v \to w)$, which is the number of non-loop arcs into $v$ minus the number of non-loop arcs out of $v$. This is $0$ in a balanced digraph, since the loops add the same number to $d^+(v)$ and $d^-(v)$. By Lemma P8.3.81 all cofactors of $L$ are equal, so $\tau(G; r)$ does not depend on $r$. Also $L' = L^T$ when $G$ is balanced, and a matrix and its transpose have equal minors, so the in-tree count equals the arborescence count. $\square$

**Example P8.3.86.** The digraphs $K_n^*$ and the directed triangle are balanced, and $t(K_3^*) = 3$, $t(\text{directed triangle}) = 1$.

**Example P8.3.87.** Without balance the conclusion fails. The digraph $G$ of Example P8.3.70 is not balanced and Example P8.3.73 shows $\tau(G; 1) = 6 \ne 3 = \tau(G; 2)$.

### Examples

**Example P8.3.88.** Let $F$ have the arcs $1\to2$, $2\to3$, $3\to1$, $1\to3$. The vertex $1$ has out-degree $2$ and in-degree $1$. Then $\tau(F; 1) = 2$: the vertex $2$ takes $1\to2$ and the vertex $3$ takes $2\to3$ or $1\to3$. Also $\tau(F; 2) = 1$ and $\tau(F; 3) = 1$.

**Example P8.3.89.** The directed cycle on $n$ vertices has $\tau = 1$ for each root: each vertex $v \ne r$ must take the arc from its unique predecessor, and the result is the path from $r$ around the cycle.

### Exercises

Begin with Exercise 1, which sets a list of arborescences against the determinant. Exercises 2 and 5 test the proof of Theorem P8.3.72, Exercise 4 applies Corollary P8.3.78, and Exercise 8 carries the theorem over to weighted arcs.

1. [10] List all spanning arborescences with root $1$ of the digraph with the arcs $1\to2$, $1\to3$, $2\to3$, $3\to2$, $3\to1$ and compare with the determinant.
2. [M20] Show that $\tau(G; r) = 0$ if and only if some vertex is not reachable from $r$.
3. [M22] Let $G$ be the digraph on $\{1, 2, 3, 4\}$ with the arcs $1\to2$, $2\to3$, $3\to4$, $4\to1$ and $1\to3$. Find $\tau(G; r)$ for each $r$ by the determinant.
4. [M25] For the complete bipartite graph $K_{2,3}$ use Corollary P8.3.78 to show that the digraph $K_{2,3}^*$ has $12$ spanning arborescences with each root, and check with the determinant.
5. [M15] Show that deleting all arcs into $r$ does not change $\tau(G; r)$, once by a direct argument and once by Theorem P8.3.72.
6. [M22] Let $G$ be an acyclic digraph with exactly one source $s$. Show that $\tau(G; s) = \prod_{v \ne s} d^-(v)$.
7. [M20] Let $G$ be the digraph on $\{1, 2, 3\}$ in which each arc of the directed triangle $1\to2\to3\to1$ is doubled. Find $t(G)$ by counting and by the determinant.
8. [M30] Give each arc $a$ a weight $w_a$. Let $L_{vv}$ be the sum of the weights of the non-loop arcs into $v$ and $L_{vu}$ the negative sum of the weights of the arcs $u \to v$. Show that the minor of $L$ at $r$ equals the sum, over the spanning arborescences with root $r$, of the product of the weights of their arcs.

### Lean

Mathlib has the undirected tree and the Laplacian of a simple graph, which is the right setting for the undirected case of Corollary P8.3.78. The arborescence, the digraph Laplacian and the matrix-tree theorem have no Lean statement yet.

### Notes and history

The oriented tree is the structure of TAOCP Section 2.3.4.2, which counts Euler circuits by oriented trees. The proof here expands the determinant row by row and shows that each choice of arcs that contains a cycle contributes $0$. `BoMu08` Chapter 4 gives the undirected case.
