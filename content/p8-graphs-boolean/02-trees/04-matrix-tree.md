---
title: The matrix-tree theorem
follows: "2.3.4.1"
sources: [BoMu08, Knu97]
reads_with: [BoMu08:4]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The matrix-tree theorem

### Statement

The Prüfer code counts the spanning trees of $K_n$ and no others. The number of spanning trees of any graph is the value of a determinant. The determinant is built from the degrees and the adjacencies, so a combinatorial count becomes linear algebra. Once the theorem is proved, the eigenvalues of the matrix count the spanning trees of the complete graph, of the complete bipartite graph, and of the cycle. The graphs of this section may have parallel edges but no loop. A loop lies in no spanning tree and does not matter. Theorem P8.2.7 holds for such graphs with the same proof, where a pair of parallel edges counts as a cycle.

The matrix is the Laplacian, which records every vertex against its neighbours.

**Definition P8.2.58 (Laplacian matrix).** Let $G$ be a loopless graph on the vertices $1, \dots, n$. Its *Laplacian matrix* is the $n \times n$ matrix $L = D - A$, where $D$ is the diagonal matrix of the degrees and $A$ is the adjacency matrix, with $A_{uv}$ the number of edges between $u$ and $v$.

Lean: Mathlib `SimpleGraph.lapMatrix` is the Laplacian of a simple graph; the definition is in Mathlib.

**Example P8.2.59.** The triangle $K_3$ has
$$L = \begin{pmatrix} 2 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 2 \end{pmatrix}.$$
Each row and each column sums to $0$.

**Example P8.2.60.** The graph $D = K_4 - \{34\}$ of Section 2.2 with the edges $12, 13, 14, 23, 24$ has the degrees $3, 3, 2, 2$ and
$$L = \begin{pmatrix} 3 & -1 & -1 & -1 \\ -1 & 3 & -1 & -1 \\ -1 & -1 & 2 & 0 \\ -1 & -1 & 0 & 2 \end{pmatrix}.$$

To see why the Laplacian knows about trees, factor it through a matrix that records which edge meets which vertex.

**Definition P8.2.61 (incidence matrix).** Orient each edge of $G$ in some way, from one end to the other. The *oriented incidence matrix* $N$ is the $n \times m$ matrix with $N_{ue} = +1$ if $e$ starts at $u$, $N_{ue} = -1$ if $e$ ends at $u$, and $N_{ue} = 0$ otherwise.

Lean: Mathlib `SimpleGraph.incMatrix` is the unoriented incidence matrix; the oriented form is not defined in Mathlib.

**Example P8.2.62.** For the triangle $K_3$ with the edges $e_1 = (1 \to 2)$, $e_2 = (1 \to 3)$, $e_3 = (2 \to 3)$,
$$N = \begin{pmatrix} 1 & 1 & 0 \\ -1 & 0 & 1 \\ 0 & -1 & -1 \end{pmatrix}.$$

**Example P8.2.63.** For the path $1 - 2 - 3$ with $e_1 = (1 \to 2)$ and $e_2 = (2 \to 3)$, $N$ has the rows $(1, 0)$, $(-1, 1)$, $(0, -1)$.

**Lemma P8.2.64.** $L = N N^{T}$ for each orientation.

Lean: `SimpleGraph.lapMatrix_toLinearMap₂'` states a quadratic form that is the same fact in another form (proved in Mathlib).

*Proof.* The entry $(NN^T)_{uv} = \sum_e N_{ue} N_{ve}$. For $u = v$ each edge at $u$ gives $(\pm 1)^2 = 1$, so the entry is $d(u)$. For $u \ne v$ an edge between $u$ and $v$ gives $(+1)(-1) = -1$, and the other edges give $0$. So the entry is minus the number of edges between $u$ and $v$. $\square$

**Example P8.2.65.** For $K_3$ with the $N$ of Example P8.2.62, the product $N N^T$ has the entry $(1,1) = 1 + 1 + 0 = 2$ and the entry $(1,2) = (1)(-1) + (1)(0) + (0)(1) = -1$, as in the Laplacian of Example P8.2.59.

### Proof

The factorisation $L = NN^T$ involves non-square matrices, so the proof needs a determinant formula for their product.

**Theorem P8.2.66 (Cauchy and Binet).** Let $A$ be a $k \times m$ matrix and $B$ an $m \times k$ matrix. For a set $S$ of $k$ indices from $\{1, \dots, m\}$ let $A_S$ be the square matrix of the columns of $A$ in $S$ and $B^S$ the square matrix of the rows of $B$ in $S$. Then
$$\det(AB) = \sum_{|S| = k} \det(A_S)\det(B^S).$$
The sum is empty and the determinant is $0$ if $m < k$.

Lean: not yet stated in Mathlib. The multiplicativity of the determinant is `Matrix.det_mul`.

*Proof.* The idea is to expand the product in the definition of the determinant, and to see that only injective choices of the middle index survive. By the definition of the determinant and the product,
$$\det(AB) = \sum_{\sigma} \operatorname{sgn}\sigma \prod_{i=1}^k \sum_{j=1}^m A_{ij} B_{j\sigma(i)} = \sum_{f} \Bigl(\prod_{i} A_{i f(i)}\Bigr) \sum_{\sigma} \operatorname{sgn}\sigma \prod_i B_{f(i)\sigma(i)},$$
where $\sigma$ runs over the permutations of $\{1, \dots, k\}$ and $f$ over all maps from $\{1, \dots, k\}$ to $\{1, \dots, m\}$. The inner sum is the determinant of the matrix $B_f$ whose row $i$ is row $f(i)$ of $B$. If $f$ is not injective, $B_f$ has two equal rows and its determinant is $0$. An injective $f$ is written in a unique way as $f(i) = s_{\tau(i)}$, where $s_1 < \dots < s_k$ are the elements of $S = f(\{1,\dots,k\})$ and $\tau$ is a permutation. Then $B_f$ is $B^S$ with its rows permuted by $\tau$, so $\det B_f = \operatorname{sgn}\tau \det B^S$. Group the injective $f$ by their image $S$:
$$\det(AB) = \sum_S \det B^S \sum_\tau \operatorname{sgn}\tau \prod_i A_{i s_{\tau(i)}} = \sum_S \det B^S \det A_S. \quad\square$$

**Example P8.2.67.** Let $A = \begin{pmatrix} 1 & 2 & 0 \end{pmatrix}$ and $B = A^T$, with $k = 1$, $m = 3$. Then $\det(AB) = 1 + 4 + 0 = 5$, and the sum over the three sets $S = \{1\}, \{2\}, \{3\}$ is $1 \cdot 1 + 2 \cdot 2 + 0 \cdot 0 = 5$.

**Example P8.2.68.** Let $A = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix}$ and $B = A^T$. Then $AB = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ has the determinant $3$. The three sets give the minors $\det\begin{pmatrix}1&0\\0&1\end{pmatrix} = 1$, $\det\begin{pmatrix}1&1\\0&1\end{pmatrix} = 1$ and $\det\begin{pmatrix}0&1\\1&1\end{pmatrix} = -1$, and the sum of the squares is $3$.

For $A = N_r$ the minors in the sum are determinants of $n - 1$ columns of the incidence matrix, and they are simple.

**Lemma P8.2.69 (minors of the incidence matrix).** Let $r$ be a vertex and let $N_r$ be $N$ without the row $r$. Let $F$ be a set of $n - 1$ edges and let $N_r[F]$ be the square matrix of the columns of $F$. Then $\det N_r[F] = \pm 1$ if $F$ is a spanning tree, and $\det N_r[F] = 0$ otherwise.

Lean: not yet stated in Mathlib.

*Proof.* A dependence among the rows kills the determinant when $F$ is not a tree, and a leaf peels off a factor $\pm 1$ when it is.

Suppose first that $F$ is not a spanning tree. A graph on $n$ vertices with $n - 1$ edges that is connected is a tree, so $(V, F)$ is not connected. Let $C$ be a component that does not contain $r$. Add the rows of $N_r[F]$ that belong to the vertices of $C$. An edge of $F$ with both ends in $C$ gives $+1 - 1 = 0$, and an edge of $F$ with no end in $C$ gives $0$. No edge of $F$ has exactly one end in $C$, since $C$ is a component. So the sum of these rows is the zero row, the rows are dependent, and the determinant is $0$.

Now suppose that $F$ is a spanning tree. Induction on $n$. For $n = 1$ the matrix is empty with determinant $1$. For $n \ge 2$ the tree has two leaves, and one of them, $\ell$, is not $r$. The row of $\ell$ in $N_r[F]$ has exactly one non-zero entry, $\pm 1$, in the column of the edge $e$ at $\ell$. Expand the determinant along this row. The cofactor is the determinant of the matrix of the tree $F - e$ on the vertices without $\ell$, with the row $r$ removed, which is $\pm 1$ by induction. So $\det N_r[F] = \pm 1$. $\square$

**Example P8.2.70.** For $K_3$ and $r = 3$, delete the row $3$ of the $N$ of Example P8.2.62 and take the columns $\{e_1, e_2\}$, a spanning tree: $\det\begin{pmatrix}1&1\\-1&0\end{pmatrix} = 1$. The columns $\{e_1, e_3\}$ give $\det\begin{pmatrix}1&0\\-1&1\end{pmatrix} = 1$, and $\{e_2, e_3\}$ gives $\det\begin{pmatrix}1&0\\0&1\end{pmatrix} = 1$. All three pairs are spanning trees of the triangle.

**Example P8.2.71.** For the other case, take the graph with the edges $e_1 = (1 \to 2)$ and $e_2 = (1 \to 2)$ in parallel, and a third vertex $3$ joined by $e_3 = (2 \to 3)$, with $r = 3$. The set $F = \{e_1, e_2\}$ is not a tree. The matrix $N_3[F]$ has the rows $(1, 1)$ and $(-1, -1)$ and the determinant $0$.

The three ingredients now combine.

**Theorem P8.2.72 (matrix-tree theorem).** Let $G$ be a loopless graph with the Laplacian $L$ and let $r$ be a vertex. Let $L_r$ be $L$ without the row $r$ and the column $r$. Then $\tau(G) = \det L_r$.

Lean: not yet stated in Mathlib.

*Proof.* The idea is to write $L_r$ as $N_rN_r^T$ and to apply Cauchy and Binet, so that each term is the square of a minor that is $\pm 1$ or $0$. Orient the edges. By Lemma P8.2.64, $L_r = N_r N_r^T$, since deleting the row and the column $r$ of $NN^T$ gives the product of $N_r$ and its transpose. Apply Theorem P8.2.66 with $k = n - 1$:
$$\det L_r = \sum_{|F| = n-1} \det N_r[F] \det\bigl(N_r[F]^T\bigr) = \sum_F \bigl(\det N_r[F]\bigr)^2.$$
By Lemma P8.2.69 each term is $1$ if $F$ is a spanning tree and $0$ otherwise. So the sum is $\tau(G)$. If $m < n - 1$ the sum is empty, $\det L_r = 0$, and $\tau(G) = 0$, as it should be. $\square$

**Example P8.2.73.** For the graph $D$, delete the row and column $1$ of the matrix of Example P8.2.60. The result is $\begin{pmatrix} 3 & -1 & -1 \\ -1 & 2 & 0 \\ -1 & 0 & 2 \end{pmatrix}$, with the determinant $3 \cdot 4 - (-1)(-2) + (-1)(2) = 12 - 2 - 2 = 8$. This agrees with $\tau(D) = 8$ of Section 2.2. In fact all sixteen cofactors $(-1)^{r+s}\det L(r,s)$ equal $8$, as Exercise 2.4-3 asserts for every connected graph.

**Example P8.2.74.** For the complete graph $K_4$, $L = 4I - J$, where $J$ is the all-ones matrix. Delete the row and the column $4$ to get $\begin{pmatrix} 3 & -1 & -1 \\ -1 & 3 & -1 \\ -1 & -1 & 3 \end{pmatrix}$. Its determinant is $3(9 - 1) + 1(-3 - 1) - 1(1 + 3) = 24 - 4 - 4 = 16 = 4^2$, the value of Cayley.

The theorem depends on the choice of $r$ only in appearance, and the eigenvalues remove it.

**Corollary P8.2.75 (eigenvalue form).** Let $\lambda_1, \dots, \lambda_n$ be the eigenvalues of $L$ with multiplicity, and $\lambda_n = 0$. Then $\tau(G) = \dfrac{1}{n}\lambda_1 \cdots \lambda_{n-1}$.

Lean: not yet stated in Mathlib.

*Proof.* The idea is to read the coefficient of $x$ in the characteristic polynomial in two ways. The characteristic polynomial is $\det(xI - L) = \prod (x - \lambda_i)$. The coefficient of $x$ is $(-1)^{n-1}$ times the sum of the principal minors of size $n - 1$ of $L$, and also $(-1)^{n-1}$ times the sum of the products of $n - 1$ of the eigenvalues. The principal minors of size $n - 1$ are the $n$ determinants $\det L_r$, each equal to $\tau(G)$ by the theorem. So $n\tau(G) = \sum_{|I| = n-1} \prod_{i \in I} \lambda_i$. Since $L$ has the eigenvalue $0$ (the all-ones vector has $L\mathbf{1} = 0$), all products that contain $\lambda_n$ vanish and one product remains. $\square$

### Examples

**Example P8.2.76.** The complete graph has $L = nI - J$. The vector $\mathbf 1$ has $L\mathbf 1 = 0$. A vector $x$ with sum $0$ has $Jx = 0$ and $Lx = nx$. These vectors form a space of dimension $n - 1$. So the eigenvalues are $0$ and $n$ with multiplicity $n - 1$, and the corollary gives $\tau(K_n) = n^{n-1}/n = n^{n-2}$. This is a second proof of the formula of Cayley.

**Example P8.2.77.** For the complete bipartite graph let the sides have $m$ and $n$ vertices. A vector $(x, 0)$ with the sum of $x$ zero has the eigenvalue $n$, since each vertex of the first side has degree $n$ and no vertex of the second side is affected. So $n$ has multiplicity $m - 1$. In the same way $(0, y)$ gives the eigenvalue $m$ with multiplicity $n - 1$. The vector $(n \mathbf 1_m, -m \mathbf 1_n)$ has the eigenvalue $m + n$, and $\mathbf 1$ has $0$. That makes $m + n$ eigenvalues. So $\tau(K_{m,n}) = \dfrac{1}{m+n} n^{m-1} m^{n-1}(m + n) = m^{n-1} n^{m-1}$. For $K_{2,3}$ this is $12$, and for $K_{3,3}$ it is $81$, and listing the spanning trees confirms both.

**Example P8.2.78.** For the cycle, delete one vertex of $C_n$. The matrix $L_r$ has $2$ on the diagonal, $-1$ on the two next diagonals, and size $n - 1$. Let $D_k$ be the determinant of this matrix of size $k$. Expansion along the first row gives $D_k = 2D_{k-1} - D_{k-2}$, with $D_1 = 2$ and $D_2 = 3$. So $D_k = k + 1$ and $\tau(C_n) = D_{n-1} = n$.

**Example P8.2.79.** In the wheel with four spokes the hub $5$ is joined to the four vertices $1, 2, 3, 4$ of a cycle. Delete the hub: $L_5 = \begin{pmatrix} 3 & -1 & 0 & -1 \\ -1 & 3 & -1 & 0 \\ 0 & -1 & 3 & -1 \\ -1 & 0 & -1 & 3 \end{pmatrix}$. This is a circulant matrix, and its eigenvalues are $3 - 2\cos(\pi k / 2)$ for $k = 0, 1, 2, 3$, that is $1, 3, 5, 3$. So $\tau = 1 \cdot 3 \cdot 5 \cdot 3 = 45$. Listing the subsets of $4$ of the $8$ edges that form a tree also gives $45$.

### Exercises

Exercises 1, 2, 4 and 7 compute $\tau$ from the determinant. Exercise 3 shows that the choice of the deleted vertex does not matter, Exercises 5 and 6 find eigenvalues of the octahedron and of the cube, and Exercise 8 combines the theorem with a count from Section 2.3.

1. [10] Compute $\tau(D)$ for the graph $D$ of Example P8.2.60 by deleting the row and the column $3$.
2. [M15] Compute $\tau(K_{2,3})$ by the determinant, with the vertices $a_1, a_2, b_1, b_2, b_3$ and the row $a_1$ deleted.
3. [M25] Let $G$ be connected. Show that all cofactors of $L$ are equal to $\tau(G)$: $(-1)^{r+s} \det L(r, s) = \tau(G)$ for all $r$ and $s$, where $L(r, s)$ is $L$ without row $r$ and column $s$. Show that if $G$ is not connected, all cofactors are $0$.
4. [M20] The graph has the vertices $1, 2, 3$ and the edges $12$ twice, $13$ and $23$. Compute $\tau$ by the determinant, and list the spanning trees.
5. [M25] The octahedron $K_{2,2,2}$ has the vertices $1, \dots, 6$ and all edges except $12, 34, 56$. Find the eigenvalues of its Laplacian, and compute $\tau$.
6. [M30] The cube $Q_3$ has the vertices $\{0,1\}^3$, with $x \sim y$ when they differ in one coordinate. For $S \subseteq \{1,2,3\}$ let $\chi_S(x) = (-1)^{\sum_{i \in S} x_i}$. Show that $L \chi_S = 2|S| \chi_S$, and compute $\tau(Q_3)$.
7. [M20] The wheel with three spokes is $K_4$. Compute its number of spanning trees by the method of Example P8.2.79: delete the hub and find the eigenvalues of the circulant matrix that is left.
8. [M25] Show that $\tau(K_n - e) = (n - 2) n^{n-3}$ for an edge $e$, by using Exercise 2.3-6.

### Lean

Mathlib defines the Laplacian matrix of a simple graph and proves facts about its quadratic form and its kernel, and it has the multiplicativity of the determinant for square matrices. The formula of Cauchy and Binet, the matrix-tree theorem and the eigenvalue form are not proved there.

### Notes and history

Kirchhoff proved the theorem in 1847, in his work on the currents in an electric network, and the proof by the incidence matrix and the formula of Cauchy and Binet is the usual modern one. Borchardt used a determinant for $K_n$ in 1860. The theorem has a version for directed graphs, with the count of oriented trees, and Chapter 3 proves it. TAOCP Section 2.3.4.1 treats the cycles and the cuts of the spanning trees, and Section 7.2.1.6 enumerates the spanning trees. `BoMu08` Chapter 4 treats trees and the count of spanning trees.
