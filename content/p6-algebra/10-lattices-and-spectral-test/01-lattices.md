---
title: Lattices
sources: [GaGe13, Knu97b]
reads_with: [GaGe13:16]
requires: [P1, P6.1, P6.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Lattices

### Statement

The pairs $(x, 5x \bmod 17)$ for $x = 1, \dots, 16$ are sixteen points of the plane. Whatever they look like, they are all of the form $(x, y)$ with $y \equiv 5x \pmod{17}$, and the set of all integer pairs with this property is closed under addition and subtraction and has a basis of two vectors. Sets of this kind are the subject of the section, and the first task is to say which subgroups of $\mathbb{R}^n$ deserve the name.

**Definition P6.10.1 (lattice).** Let $b_1, \dots, b_n$ be linearly independent vectors of $\mathbb{R}^n$. The lattice with basis $b_1, \dots, b_n$ is the set $L = \{x_1 b_1 + \cdots + x_n b_n : x_1, \dots, x_n \in \mathbb{Z}\}$. Let $B$ be the matrix with the rows $b_1, \dots, b_n$. The determinant of the lattice is $\det L = |\det B|$.

The determinant is the volume of the box spanned by the basis, so it measures how sparse the lattice is: a lattice of determinant $D$ has about one point in each region of volume $D$. That the number does not depend on the basis chosen is the first theorem of the section.

**Example P6.10.2 (the integer lattice).** The vectors $e_1, \dots, e_n$ of the standard basis generate $\mathbb{Z}^n$, and its determinant is $1$.

**Example P6.10.3 (a lattice of residues).** The rows $(3, 1)$ and $(1, 2)$ are independent, since $3 \cdot 2 - 1 \cdot 1 = 5 \ne 0$, so they generate a lattice $L$ with $\det L = 5$. It is the set $\{(x, y) \in \mathbb{Z}^2 : x \equiv 3y \pmod 5\}$. Both basis vectors lie in this set, because $3 - 3 \cdot 1 = 0$ and $1 - 3 \cdot 2 = -5$. Conversely, solve $(x, y) = k (3, 1) + l (1, 2)$: the inverse of the matrix with rows $(3, 1)$ and $(1, 2)$ is $\frac15 \begin{pmatrix} 2 & -1 \\ -1 & 3 \end{pmatrix}$, so $k = (2x - y)/5$ and $l = (3y - x)/5$. If $x \equiv 3y \pmod 5$ then $2x \equiv 6y \equiv y$ and $3y \equiv x$, so both numbers are integers.

**Example P6.10.4 (a lattice with irrational coordinates).** The vectors $(1, 0)$ and $(\tfrac12, \tfrac{\sqrt3}{2})$ generate the hexagonal lattice, of determinant $\sqrt3/2$. Its six shortest nonzero vectors, of length $1$, are $\pm(1, 0)$, $\pm(\tfrac12, \tfrac{\sqrt3}2)$ and $\pm(\tfrac12, -\tfrac{\sqrt3}2)$. It returns in Section 10.2 as the extreme case of a reduction theorem.

A lattice has many bases. The pair $(7, 4), (4, 3)$ also generates the lattice of the example above, as the next theorem shows, and the rule that relates two bases is the tool for every reduction algorithm of Section 10.2.

**Theorem P6.10.5 (change of basis).** Let $B$ and $C$ be invertible $n \times n$ real matrices with rows $b_i$ and $c_i$. The rows of $B$ and of $C$ generate the same lattice if and only if $C = UB$ for an integer matrix $U$ with $\det U = \pm 1$. In that case $|\det C| = |\det B|$, so $\det L$ does not depend on the basis.

Node: none · Lean: not yet stated

*Proof.* The idea is that each basis is a set of integer combinations of the other, and the two matrices of coefficients are inverse to each other. Suppose that both bases generate $L$. Each row of $C$ lies in $L$, so it is an integer combination of the rows of $B$, which says $C = UB$ with $U$ an integer matrix. In the same way $B = VC$ with $V$ an integer matrix. Then $B = VUB$, and since $B$ is invertible, $VU = I$. So $\det V \det U = 1$ with both determinants integers, and $\det U = \pm 1$.

Conversely let $C = UB$ with $\det U = \pm 1$. Every row of $C$ is an integer combination of the rows of $B$, so the lattice of $C$ lies in that of $B$. The inverse $U^{-1} = \operatorname{adj}(U) / \det U$ has integer entries, and $B = U^{-1} C$, so the rows of $B$ are integer combinations of the rows of $C$, and the two lattices are equal. Finally $\det C = \det U \det B$, so $|\det C| = |\det B|$. $\square$

**Example P6.10.6 (two bases of one lattice).** For the lattice $L$ with basis $(3, 1), (1, 2)$ take $U = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$, of determinant $1$. Then $UB$ has the rows $2 (3, 1) + (1, 2) = (7, 4)$ and $(3, 1) + (1, 2) = (4, 3)$, whose determinant is $21 - 16 = 5$. Both rows satisfy $x \equiv 3y \pmod 5$, since $7 - 12 = -5$ and $4 - 9 = -5$.

**Example P6.10.7 (a basis of a sublattice).** With $U = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ of determinant $-2$ the rows of $UB$ are $(4, 3)$ and $(2, -1)$, and their determinant is $-4 - 6 = -10$. They generate a lattice inside $L$ with determinant $10 = 2 \cdot 5$. Since the determinant does not depend on the basis, a lattice of determinant $10$ cannot be $L$, so the two rows generate a proper sublattice: $(3, 1)$, for one, is not an integer combination of them.

Three operations on a basis are of the form $UB$ with $\det U = \pm 1$, and so they never change the lattice: exchange two vectors, change the sign of a vector, and add an integer multiple of one vector to another. Every algorithm of Section 10.2 uses only these.

The next result says how the lattice sits in space. Every point of $\mathbb{R}^n$ is a lattice point plus a point of a fixed box, and the box has the volume $\det L$. The proof of Minkowski's theorem in Section 10.2 compares volumes inside this box.

**Definition P6.10.8 (fundamental box).** For a basis $b_1, \dots, b_n$ of a lattice $L$ let $P = \{t_1 b_1 + \cdots + t_n b_n : 0 \le t_i < 1\}$.

**Example P6.10.9 (the box of a basis).** For the basis $(3, 1), (1, 2)$ the box is the half-open parallelogram with the corners $(0, 0)$, $(3, 1)$, $(1, 2)$ and $(4, 3)$, and its area is $5$. For the standard basis of $\mathbb{Z}^2$ the box is the unit square $[0, 1)^2$.

**Example P6.10.10 (a box of another basis).** The basis $(7, 4), (4, 3)$ of the same lattice has the box with corners $(0, 0)$, $(7, 4)$, $(4, 3)$ and $(11, 7)$. It is a different set, with the same area $5$.

**Theorem P6.10.11 (tiling).** Every $x \in \mathbb{R}^n$ can be written in exactly one way as $x = v + w$ with $v \in L$ and $w \in P$. Hence the translates $v + P$ for $v \in L$ cover $\mathbb{R}^n$ without overlap, and $P$ has volume $\det L$.

Node: none · Lean: not yet stated

*Proof.* Write the coordinates of $x$ in the basis. Since $B$ is invertible, there is exactly one vector $t = (t_1, \dots, t_n)$ of reals with $x = tB$, namely $t = xB^{-1}$. Put $v = \lfloor t_1 \rfloor b_1 + \cdots + \lfloor t_n \rfloor b_n$ and $w = x - v$. The coordinates of $w$ are the fractional parts $t_i - \lfloor t_i \rfloor \in [0, 1)$, so $w \in P$ and $v \in L$. For the uniqueness, suppose $x = v + w = v' + w'$. Then $v - v' = w' - w$ lies in $L$ and its coordinates are integers, while they are differences of numbers of $[0, 1)$, so they lie in $(-1, 1)$. Hence the coordinates are zero, $v = v'$ and $w = w'$. The volume of $P$ is $|\det B|$, since $P$ is the image of the unit cube under the map $t \mapsto tB$ of determinant $\det B$. $\square$

**Example P6.10.12 (splitting a point).** Let $x = (7, 1)$ and take the basis $(3, 1), (1, 2)$. Then $t = xB^{-1} = (7, 1) \cdot \frac15 \begin{pmatrix} 2 & -1 \\ -1 & 3 \end{pmatrix} = (13/5, -4/5)$. The floors are $2$ and $-1$, so $v = 2 (3, 1) - (1, 2) = (5, 0)$, and $w = (2, 1)$, with the coordinates $3/5$ and $1/5$. Indeed $(5, 0)$ lies in $L$, since $5 \equiv 0$, and $(2, 1) = \frac35 (3, 1) + \frac15 (1, 2)$.

**Example P6.10.13 (a point of the lattice).** For $x = (4, 3) \in L$ the coordinate vector is $t = (1, 1)$, so $v = x$ and $w = 0$. A lattice point has $w = 0$, and $0$ is the only point of the lattice in the box.

Now come the dual lattice and its basis. The idea behind it is the following. A hyperplane $\{x : y \cdot x = k\}$ contains lattice points for several integers $k$ only if $y \cdot x$ is an integer at the lattice points, and the vectors $y$ with that property are the ones that describe the families of parallel hyperplanes of Section 10.3.

**Definition P6.10.14 (dual lattice).** For a lattice $L \subset \mathbb{R}^n$ the dual lattice is $L^* = \{y \in \mathbb{R}^n : y \cdot x \in \mathbb{Z} \text{ for all } x \in L\}$.

**Example P6.10.15 (the dual of the integer lattice).** The dual of $\mathbb{Z}^n$ is $\mathbb{Z}^n$: a vector $y$ with $y \cdot e_i = y_i \in \mathbb{Z}$ for all $i$ has integer entries, and conversely an integer vector has integer dot products with all integer vectors. The dual of $m \mathbb{Z}^n$ is $\frac1m \mathbb{Z}^n$.

**Example P6.10.16 (a dual by definition).** Let $L = \mathbb{Z} \cdot (2, 0) + \mathbb{Z} \cdot (0, 3)$. A vector $(y_1, y_2)$ lies in $L^*$ if and only if $2 y_1 \in \mathbb{Z}$ and $3 y_2 \in \mathbb{Z}$, so $L^* = \frac12 \mathbb{Z} \times \frac13 \mathbb{Z}$. The determinant of $L$ is $6$ and the determinant of $L^*$ is $1/6$.

**Theorem P6.10.17 (the dual basis).** Let $L$ have the basis matrix $B$ with rows $b_1, \dots, b_n$, and let $d_1, \dots, d_n$ be the rows of $D = (B^{-1})^T$, so that $d_j \cdot b_i = \delta_{ij}$. Then $d_1, \dots, d_n$ is a basis of $L^*$. Hence $\det L^* = 1 / \det L$, and $(L^*)^* = L$.

Node: none · Lean: `LinearMap.BilinForm.dualSubmodule_span_of_basis`, from Mathlib

*Proof.* The matrix $D B^T = (B^{-1})^T B^T = (B B^{-1})^T = I$, so $d_j \cdot b_i = \delta_{ij}$. Write an arbitrary $y \in \mathbb{R}^n$ as $y = \sum_j c_j d_j$, which is possible since the rows of $D$ are a basis of $\mathbb{R}^n$. Then $y \cdot b_i = c_i$. The dot product $y \cdot x$ is linear in $x$, so $y \cdot x \in \mathbb{Z}$ for all $x \in L$ if and only if $y \cdot b_i \in \mathbb{Z}$ for the basis vectors, that is, if and only if all $c_i \in \mathbb{Z}$. So $L^*$ is the set of integer combinations of $d_1, \dots, d_n$. Next $\det D = \det (B^{-1})^T = 1 / \det B$. Finally the dual basis of the rows of $D$ is the rows of $(D^{-1})^T = ((B^{-1})^T)^{-T} = B$, so $(L^*)^* = L$. $\square$

**Example P6.10.18 (the dual of a lattice of residues).** For the basis $(3, 1), (1, 2)$ the inverse matrix is $\frac15 \begin{pmatrix} 2 & -1 \\ -1 & 3 \end{pmatrix}$, and the rows of $(B^{-1})^T$ are the columns of $B^{-1}$: $d_1 = \frac15 (2, -1)$ and $d_2 = \frac15 (-1, 3)$. Check: $d_1 \cdot (3, 1) = (6 - 1)/5 = 1$, $d_1 \cdot (1, 2) = (2 - 2)/5 = 0$, $d_2 \cdot (3, 1) = (-3 + 3)/5 = 0$ and $d_2 \cdot (1, 2) = (-1 + 6)/5 = 1$. The determinant of the dual is $(6 - 1)/25 = 1/5$.

**Example P6.10.19 (a lattice and a sublattice).** If $L' \subseteq L$, then each $y \in L^*$ has an integer dot product with all points of $L'$, so $L^* \subseteq L'^*$. For $L = \mathbb{Z}^2$ and $L'$ the lattice $\{(x, y) : x \equiv 3y \pmod 5\}$ of the first example, the dual $\mathbb{Z}^2$ lies inside $L'^*$, and $L'^*$ has determinant $1/5$ while $\mathbb{Z}^2$ has determinant $1$. Passing to a sublattice five times as sparse makes the dual five times as dense.

### Proof

A lattice of integer vectors with determinant $D$ is not far from $\mathbb{Z}^n$: it contains the whole of $D \mathbb{Z}^n$, and the proof is Cramer's rule.

**Lemma P6.10.20 (a multiple of the integer lattice).** Let $L$ be a lattice generated by integer rows $b_1, \dots, b_n$ with $|\det B| = D$. Then $D \mathbb{Z}^n \subseteq L$.

Node: none · Lean: not yet stated

*Proof.* The inverse of $B$ is $\operatorname{adj}(B) / \det B$, and the adjugate of an integer matrix has integer entries. For $i = 1, \dots, n$ the identity $e_i = e_i B^{-1} B = e_i \operatorname{adj}(B) B / \det B$ gives $D e_i = \pm \, e_i \operatorname{adj}(B) \, B$. The vector $e_i \operatorname{adj}(B)$ is an integer row, so $D e_i$ is an integer combination of the rows of $B$. Then $D \mathbb{Z}^n \subseteq L$. $\square$

**Example P6.10.21 (the multiple $5 \mathbb{Z}^2$).** For $L$ with the basis $(3, 1), (1, 2)$ and $D = 5$: $5 e_1 = (5, 0) = 2 (3, 1) - (1, 2)$ and $5 e_2 = (0, 5) = -(3, 1) + 3 (1, 2)$. The coefficients are the entries of $5 B^{-1} = \begin{pmatrix} 2 & -1 \\ -1 & 3 \end{pmatrix}$.

**Example P6.10.22 (a lattice of determinant 1).** If $\det L = 1$, the lemma gives $\mathbb{Z}^n \subseteq L$, and since $L \subseteq \mathbb{Z}^n$, the lattice is $\mathbb{Z}^n$. So the only integer lattice of determinant $1$ is $\mathbb{Z}^n$, and every integer matrix of determinant $\pm 1$ is a change of basis of $\mathbb{Z}^n$.

### Examples

The lattice that matters for the rest of the chapter is built from a multiplier $a$ and a modulus $m$. For $t \ge 2$ let $L_t$ be the set of integer vectors $(x_1, \dots, x_t)$ with $x_j \equiv a^{j-1} x_1 \pmod m$ for $j = 2, \dots, t$.

**Example P6.10.23 (the lattice $L_2$ for $m = 101$ and $a = 12$).** The vectors $(1, 12)$ and $(0, 101)$ form a basis of $L_2$. Indeed $(x_1, x_2) \in L_2$ if and only if $(x_1, x_2) = x_1 (1, 12) + \frac{x_2 - 12 x_1}{101} (0, 101)$ with an integer coefficient in the second place. The determinant is $101$. The dual basis comes from $B^{-1} = \frac1{101} \begin{pmatrix} 101 & -12 \\ 0 & 1 \end{pmatrix}$, whose columns are $(1, 0)$ and $\frac1{101} (-12, 1)$. Multiplying by $101$ gives $(101, 0)$ and $(-12, 1)$, the basis of integer vectors $(s_1, s_2)$ with $s_1 + 12 s_2 \equiv 0 \pmod{101}$. That is the lattice that the spectral test measures.

**Example P6.10.24 (the general basis of $L_t$).** The vectors $v_1 = (1, a, a^2, \dots, a^{t-1})$ and $v_j = m e_j$ for $j = 2, \dots, t$ form a basis of $L_t$, because $x = x_1 v_1 + \sum_{j \ge 2} \frac{x_j - a^{j-1} x_1}{m} \, (m e_j)$ for every $x \in L_t$, with integer coefficients, and every integer combination of the $v_j$ lies in $L_t$. The matrix is triangular with the diagonal $1, m, \dots, m$, so $\det L_t = m^{t-1}$. For $t = 3$, $m = 101$ and $a = 12$ the basis is $(1, 12, 144)$, $(0, 101, 0)$, $(0, 0, 101)$ and $\det L_3 = 101^2 = 10201$.

### Exercises

Exercise 1 and Exercise 2 are hand computations with a basis and its dual. Exercise 3 asks for the matrix of a change of basis. Exercise 4 shows what goes wrong when a subgroup has more generators than the dimension allows. Exercises 5 to 7 prove the facts about integer lattices that Section 10.3 uses: the index, the dual of $L_t$ and the multiples of $\mathbb{Z}^n$.

1. [10] Let $L$ have the basis $(4, 1), (2, 3)$. Find $\det L$ and decide which of $(6, 4)$, $(5, 2)$ and $(8, 12)$ lie in $L$.
2. [M15] Show that $(2, 1)$ and $(1, 4)$ generate the lattice $\{(x, y) \in \mathbb{Z}^2 : 2x + 3y \equiv 0 \pmod 7\}$. Find a basis of its dual lattice and check that the determinants multiply to $1$.
3. [M20] Let $L$ be the lattice with basis $(3, 1), (1, 2)$. For each of the pairs $(8, 1), (5, 0)$ and $(4, 3), (-1, -2)$ and $(6, 2), (1, 2)$ decide whether the pair is a basis of $L$, and when it is, find the integer matrix $U$ with $C = UB$.
4. [M22] Show that no single vector generates the subgroup $\mathbb{Z} + \mathbb{Z} \sqrt2$ of $\mathbb{R}$. More precisely, show that the subgroup has points in every open interval, so that it is not a lattice in $\mathbb{R}^1$.
5. [M25] Let $L \subseteq \mathbb{Z}^2$ be a lattice. Show that $L$ has a basis $(p, q), (0, r)$ with $p, r > 0$ and that $[\mathbb{Z}^2 : L] = pr = \det L$. Compute this basis for $L$ generated by $(6, 2), (1, 2)$ of Exercise 3.
6. [M20] Starting from the basis of $L_3$ for $m = 101$ and $a = 12$, find a basis of $101 L_3^*$ by inverting the matrix, and check that it is the set of integer vectors $s$ with $s_1 + 12 s_2 + 144 s_3 \equiv 0 \pmod{101}$.
7. [M22] Let $L \subseteq \mathbb{Z}^n$ be a lattice of determinant $D$. Prove that the dual lattice $L^*$ contains $\mathbb{Z}^n$ and that $D L^* \subseteq \mathbb{Z}^n$. Check the first claim for the lattice of Exercise 2.

### Lean

Mathlib has the lattices of this section as the class `IsZLattice`: a discrete subgroup of a real vector space that spans it. The theorem `ZLattice.covolume_eq_det` states that the covolume of such a lattice in $\mathbb{R}^n$ equals the absolute value of the determinant of a basis, which is the determinant of this section. The dual lattice appears in a more general form, as the dual submodule of a bilinear form, and `LinearMap.BilinForm.dualSubmodule_span_of_basis` says that it is spanned by the dual basis, which is the first claim of the theorem on the dual basis. Mathlib has no statement of the change of basis by unimodular matrices in the form given here. The definition of this section, by a basis of independent vectors, is narrower than a discrete subgroup, but equivalent for lattices of full rank.

### Notes and history

The geometry of numbers took its name from Minkowski's book Geometrie der Zahlen, of 1896. Hermite had already used the reduction of quadratic forms in 1850. The dual lattice is called the reciprocal lattice in crystallography. `GaGe13` Chapter 16 treats lattices and their reduction, and TAOCP Section 3.3.4 uses the dual lattice as the lattice of the spectral test. Here the dual basis is derived from the inverse transposed, which makes the formula for the determinant and the duality $(L^*)^* = L$ one line.
