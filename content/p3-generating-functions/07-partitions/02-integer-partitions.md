---
title: Integer partitions
follows: "7.2.1.4"
sources: [GKP94, Knu97]
reads_with: [GKP94:7.2]
requires: [P3.1, P3.2, P3.3, P3.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Integer partitions

### Statement

A set partition remembers which element is in which block; an integer partition remembers only the sizes. The count is smaller and the generating function is different in kind, since the factorials disappear and the variable is the sum itself.

**Definition P3.7.29 (partition of a number).** A *partition* of a non-negative integer $n$ is a way of writing $n$ as a sum of positive integers when the order of the summands does not matter. It is written as a list $\lambda = (\lambda_1, \lambda_2, \dots, \lambda_k)$ with $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_k \ge 1$ and $\lambda_1 + \dots + \lambda_k = n$. The numbers $\lambda_i$ are the *parts*, and $k$ is the number of parts. The number of partitions of $n$ is $p(n)$, and $p(n, k)$ is the number of partitions of $n$ with exactly $k$ parts. The empty list is the one partition of $0$.

Lean: `Nat.Partition n` (defined in Mathlib), with the parts held as a multiset.

**Example P3.7.30.** The eleven partitions of $6$ are $6$, $51$, $42$, $411$, $33$, $321$, $3111$, $222$, $2211$, $21111$, $111111$, so $p(6) = 11$. Sorted by the number of parts, $k = 1, \dots, 6$, they are $1, 3, 3, 2, 1, 1$ in number, which is the row $p(6, k)$.

**Example P3.7.31.** The values of $p(n)$ for $n = 0, 1, \dots, 12$ are $1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42, 56, 77$. They grow faster than any polynomial but much slower than $2^n$, and the section ends up with a way to compute them without listing.

A sum of parts with unlimited repetition is the setting of the series of Chapter 1, and the right series is a product with one factor for each size of part. The product has infinitely many factors, and an infinite product of series needs a definition before it can be used.

**Definition P3.7.32 (convergent product of series).** A family of series $F_k$ with $k$ in a set $I$ of positive integers is *convergent* if for each $n$ only finitely many of the series $F_k - 1$ have a non-zero coefficient in degree at most $n$. Then $\prod_{k \in I} F_k$ denotes the series whose coefficient of $z^n$ is the coefficient of $z^n$ in $\prod_{k \in J} F_k$, where $J$ is any finite subset of $I$ that contains all the $k$ for which $F_k - 1$ has a non-zero coefficient in degree at most $n$.

Lean: for the topological notion, `HasProd` and `tprod` with the product topology on `PowerSeries` (proved in Mathlib); for the partition series, `Nat.Partition.hasProd_genFun` (proved in Mathlib).

**Example P3.7.33.** The family $F_k = 1/(1 - z^k) = 1 + z^k + z^{2k} + \cdots$ for $k \ge 1$ is convergent, because $F_k - 1$ has order $k$, so only $F_1, \dots, F_n$ matter in degree $n$. In degree at most $4$ the product is $\frac1{1-z}\cdot\frac1{1-z^2}\cdot\frac1{1-z^3}\cdot\frac1{1-z^4} = 1 + z + 2z^2 + 3z^3 + 5z^4 + \cdots$.

**Example P3.7.34.** The family $1 + z^k$ for $k \ge 1$ is convergent for the same reason, and in degree at most $6$ the product is $1 + z + z^2 + 2z^3 + 2z^4 + 3z^5 + 4z^6 + \cdots$. The family with $F_k = 1 + z$ for every $k$ is not convergent, because every $F_k - 1$ has a non-zero coefficient in degree $1$.

The usual rules of products hold for convergent families, with one proof for all of them.

**Lemma P3.7.35 (rules for convergent products).** Let $(F_k)$ and $(G_k)$ be convergent families indexed by $I$. Then $(F_k G_k)$ is convergent and $\prod_k F_k \cdot \prod_k G_k = \prod_k F_k G_k$. If $I = I_1 \cup I_2$ is a disjoint union, then $\prod_{k \in I_1} F_k \cdot \prod_{k \in I_2} F_k = \prod_{k \in I} F_k$. If each $F_k$ has constant term $1$ and $(F_k)$ is convergent, then so is $(F_k^{-1})$ and $\prod F_k^{-1} = (\prod F_k)^{-1}$.

Lean: no statement in the project (not yet stated); the corresponding facts for `HasProd` are in Mathlib.

All three rules say that a product of series can be computed in each degree from a finite product, and the finite products obey the rules.

**Example P3.7.36.** The rule for a disjoint union splits the product of the geometric factors by the parity of $k$: $\prod_{k \ge 1}\frac1{1-z^k} = \prod_{k\ \mathrm{odd}}\frac1{1-z^k}\cdot\prod_{k\ \mathrm{even}}\frac1{1-z^k}$.

**Example P3.7.37.** The rule for products gives $\prod_k (1 + z^k)(1 - z^k) = \prod_k (1 - z^{2k})$. In degree at most $4$ this is $(1 + z)(1 - z)(1 + z^2)(1 - z^2)(1 + z^3)(1 - z^3)(1 + z^4)(1 - z^4) \equiv 1 - z^2 - z^4$, and $\prod_k(1 - z^{2k}) \equiv (1 - z^2)(1 - z^4) \equiv 1 - z^2 - z^4$ as well.

**Theorem P3.7.38 (the series of the partitions).** Let $A$ be a set of positive integers. The number of partitions of $n$ all of whose parts lie in $A$ is the coefficient of $z^n$ in $\prod_{k \in A} (1 - z^k)^{-1}$. The number of partitions of $n$ into distinct parts that lie in $A$ is the coefficient of $z^n$ in $\prod_{k \in A}(1 + z^k)$. In particular
$$\sum_{n \ge 0} p(n) z^n = \prod_{k \ge 1}\frac{1}{1 - z^k}.$$

Lean: for the case $A = \mathbb N^+$, `Nat.Partition.hasProd_genFun` (proved in Mathlib), which says that the series with coefficients $|{\rm Partition}\ n|$ is the product; the project states the same theorem as the solution of Exercise 1.2.9-8. For a restricted set of parts, `Nat.Partition.powerSeriesMk_card_restricted_eq_tprod` (proved in Mathlib).

The proof reads a partition as a list of multiplicities, one for each size of part, and the product as a way to choose a multiplicity for each size.

**Example P3.7.39.** The partitions of $9$ into parts from $A = \{2, 3, 5\}$ have the series $1/((1 - z^2)(1 - z^3)(1 - z^5))$. They are $333$, $522$ and $3222$, so the coefficient of $z^9$ is $3$. In the series, the coefficient of $z^9$ counts the triples $(a, b, c)$ with $2a + 3b + 5c = 9$, namely $(0,3,0)$, $(2,0,1)$ and $(3,1,0)$, and these are the three partitions.

**Example P3.7.40.** The partitions of $8$ into distinct parts are $8$, $71$, $62$, $53$, $521$, $431$, six of them, which is $[z^8]\prod_k(1 + z^k)$.

A partition can be drawn, and the drawing shows symmetries that the product hides.

**Definition P3.7.41 (Ferrers diagram and conjugate).** The *Ferrers diagram* of $\lambda = (\lambda_1, \dots, \lambda_k)$ has $\lambda_i$ cells in row $i$, with the rows left-justified and row $1$ at the top. The *conjugate* partition $\lambda'$ is read off the columns: $\lambda'_j = \#\{i : \lambda_i \ge j\}$ for $1 \le j \le \lambda_1$. It is the diagram reflected in its main diagonal. A partition with $\lambda' = \lambda$ is *self-conjugate*.

Lean: `YoungDiagram` and `YoungDiagram.transpose` (proved in Mathlib), with `YoungDiagram.equivPartition` identifying the diagrams with $n$ cells and the partitions of $n$.

**Example P3.7.42.** The partition $(5, 3, 3, 1)$ of $12$ has the diagram
```
*****
***
***
*
```
whose columns have $4, 3, 3, 1, 1$ cells, so $(5,3,3,1)' = (4,3,3,1,1)$.

**Example P3.7.43.** The partition $(4, 2, 1, 1)$ of $8$ has columns of lengths $4, 2, 1, 1$, so it is self-conjugate. The only other self-conjugate partition of $8$ is $(3, 3, 2)$, and the partition $(5, 2, 1)$ has the conjugate $(3, 2, 1, 1, 1)$.

**Theorem P3.7.44 (conjugation).** The map $\lambda \mapsto \lambda'$ is a partition of the same $n$, and $\lambda'' = \lambda$. The number of parts of $\lambda'$ is the largest part of $\lambda$, and the largest part of $\lambda'$ is the number of parts of $\lambda$. Consequently, for each $k \ge 0$ the number of partitions of $n$ with at most $k$ parts equals the number of partitions of $n$ with all parts at most $k$, and
$$\sum_{n \ge 0}\#\{\text{partitions of } n \text{ with at most } k \text{ parts}\}\, z^n = \prod_{j=1}^{k}\frac{1}{1 - z^j}.$$
Also $p(n, k)$ is the number of partitions of $n - k$ into at most $k$ parts.

Lean: `YoungDiagram.transpose_transpose` (proved in Mathlib); no statement of the series in the project (not yet stated).

The first column of a diagram with $k$ rows has $k$ cells; deleting it removes one cell from every row, and conjugation turns rows into columns, which is where all the statements come from.

**Example P3.7.45.** For $n = 6$ the partitions with at most $2$ parts are $6, 51, 42, 33$ and those with all parts at most $2$ are $222, 2211, 21111, 111111$, four each, and $[z^6]\frac{1}{(1-z)(1-z^2)} = 4$.

**Example P3.7.46.** $p(9, 3) = 7$: the partitions of $9$ with three parts are $711$, $621$, $531$, $522$, $441$, $432$, $333$. Deleting the first column, that is, subtracting $1$ from each part, leaves the partitions of $6$ with at most $3$ parts, and these are seven: $(6)$, $(5,1)$, $(4,2)$, $(4,1,1)$, $(3,3)$, $(3,2,1)$, $(2,2,2)$.

The diagram has a second structure, a largest square in its corner, and cutting along it gives an identity for the whole series $\sum p(n) z^n$.

**Definition P3.7.47 (Durfee square).** The *Durfee square* of a non-empty partition $\lambda$ is the $k \times k$ square at the top left corner of its diagram, where $k$ is the largest integer with $\lambda_k \ge k$. The cells of the diagram to the right of the square form the partition $\alpha = (\lambda_1 - k, \dots, \lambda_k - k)$, and the cells below it form $\beta = (\lambda_{k+1}, \lambda_{k+2}, \dots)$.

Lean: no statement in the project (not yet stated).

**Example P3.7.48.** For $\lambda = (5, 3, 3, 1)$: $\lambda_3 = 3 \ge 3$ and $\lambda_4 = 1 < 4$, so $k = 3$, $\alpha = (2, 0, 0) = (2)$ and $\beta = (1)$.

**Example P3.7.49.** For $\lambda = (4, 4, 4, 4)$: $k = 4$, $\alpha = (0,0,0,0)$ is empty and $\beta$ is empty. For $\lambda = (6)$: $k = 1$, $\alpha = (5)$, $\beta$ is empty.

**Theorem P3.7.50 (the Durfee square series).**
$$\sum_{n \ge 0} p(n) z^n = \sum_{k \ge 0}\frac{z^{k^2}}{\bigl((1 - z)(1 - z^2)\cdots(1 - z^k)\bigr)^2}.$$

Lean: no statement in the project (not yet stated).

Each partition has one Durfee square, and what remains is an arbitrary partition with at most $k$ parts on the right and an arbitrary partition with parts at most $k$ below, with no relation between the two.

**Example P3.7.51.** The coefficient of $z^4$: $k = 0$ gives nothing, $k = 1$ gives $z/(1-z)^2$ with $[z^4] = [z^3]\frac1{(1-z)^2} = 4$, and $k = 2$ gives $z^4/((1-z)(1-z^2))^2$ with $[z^4] = 1$. The total is $5 = p(4)$.

**Example P3.7.52.** The coefficient of $z^6$: $k = 1$ gives $[z^5](1-z)^{-2} = 6$; $k = 2$ gives $[z^2]\bigl((1-z)(1-z^2)\bigr)^{-2}$. Since $\frac{1}{(1-z)(1-z^2)} = 1 + z + 2z^2 + \cdots$, the square has $[z^2] = 2\cdot2 + 1 = 5$. The total is $6 + 5 = 11 = p(6)$, and $k = 3$ would need $z^9$.

The series $\prod(1-z^k)^{-1}$ is the inverse of $\prod(1 - z^k)$, and the second product has a startlingly sparse expansion.

**Theorem P3.7.53 (Euler's pentagonal theorem).**
$$\prod_{k \ge 1}(1 - z^k) = \sum_{k = -\infty}^{\infty}(-1)^k z^{k(3k-1)/2} = 1 - z - z^2 + z^5 + z^7 - z^{12} - z^{15} + z^{22} + z^{26} - \cdots.$$
The exponents $k(3k-1)/2$ for $k = 0, 1, -1, 2, -2, \dots$ are $0, 1, 2, 5, 7, 12, 15, 22, 26, \dots$.

Lean: `PowerSeries.WithPiTopology.tprod_one_sub_X_pow` (proved in Mathlib), which states $\prod'(1 - X^{n+1}) = $ `pentagonalSeries`, with the coefficients in `PowerSeries.coeff_pentagonalSeries_pentagonal`.

The product $\prod(1 - z^k)$ expands into signed sums over partitions with distinct parts, each counted with the sign $(-1)^{\text{number of parts}}$, and Franklin's involution pairs off almost all of them: it changes the parity of the number of parts and keeps the sum.

**Example P3.7.54.** The coefficient of $z^5$ is $+1$: the partitions of $5$ into distinct parts are $5$, $41$, $32$, with the signs $-, +, +$, so the sum is $+1$, and the pentagonal exponent $5 = 2\cdot(3\cdot 2 - 1)/2$ with $k = 2$ has the sign $(-1)^2 = +1$.

**Example P3.7.55.** The coefficient of $z^6$ is $0$: the distinct partitions $6$, $51$, $42$, $321$ have the signs $-, +, +, -$, which add to $0$. And $6$ is not a pentagonal number.

**Corollary P3.7.56 (a recurrence for $p(n)$).** For $n \ge 1$, with $p(m) = 0$ for $m < 0$,
$$p(n) = \sum_{k \ge 1}(-1)^{k+1}\Bigl(p\bigl(n - \tfrac{k(3k-1)}{2}\bigr) + p\bigl(n - \tfrac{k(3k+1)}{2}\bigr)\Bigr).$$

Lean: no statement in the project (not yet stated).

The pentagonal numbers up to $n$ are about $2\sqrt{2n/3}$ in number, so the sum has that many non-zero terms, and $p(n)$ is computed from the earlier values with about $\sqrt n$ additions, where the divisor recurrence of Exercise 7 needs $n$ terms.

**Example P3.7.57.** $p(12) = \bigl(p(11) + p(10)\bigr) - \bigl(p(7) + p(5)\bigr) + p(0) = 56 + 42 - 15 - 7 + 1 = 77$, since the pentagonal numbers at most $12$ are $1, 2, 5, 7, 12$.

**Example P3.7.58.** $p(15) = p(14) + p(13) - p(10) - p(8) + p(3) + p(0) = 135 + 101 - 42 - 22 + 3 + 1 = 176$ with the pentagonal numbers $1, 2, 5, 7, 12, 15$ and signs $+, +, -, -, +, +$.

The diagrams lead in a different direction, too: filling them with numbers gives the Young tableaux that TAOCP Section 5.1.4 uses to count permutations.

**Definition P3.7.59 (standard Young tableau).** A *standard Young tableau* of shape $\lambda \vdash n$ is a filling of the cells of the Ferrers diagram of $\lambda$ with the numbers $1, 2, \dots, n$, each once, so that the entries increase along each row from left to right and down each column. Let $f^\lambda$ be the number of them. The *hook* of the cell in row $i$ and column $j$ consists of that cell, the cells to its right in its row, and the cells below it in its column. Its length is $h(i,j) = (\lambda_i - j) + (\lambda'_j - i) + 1$.

Lean: `TAOCP.S5_1_4.numSYT` and `TAOCP.S5_1_4.hook` (defined in the project; the project proves the counts for shapes with one row, one column and the shape $(2,1)$).

**Example P3.7.60.** The shape $(3, 2)$ has the five tableaux $\begin{smallmatrix}1&2&3\\4&5\end{smallmatrix}$, $\begin{smallmatrix}1&2&4\\3&5\end{smallmatrix}$, $\begin{smallmatrix}1&2&5\\3&4\end{smallmatrix}$, $\begin{smallmatrix}1&3&4\\2&5\end{smallmatrix}$, $\begin{smallmatrix}1&3&5\\2&4\end{smallmatrix}$, so $f^{(3,2)} = 5$. The hook lengths are $4, 3, 1$ in the first row and $2, 1$ in the second.

**Example P3.7.61.** The shape $(2, 1)$ has the two tableaux with rows $12/3$ and $13/2$, and the hook lengths $3, 1$ and $1$. For a single row $(n)$ there is one tableau and for a single column also one.

**Theorem P3.7.62 (recurrence for $f^\lambda$).** For $\lambda \vdash n$ with $n \ge 1$, $f^\lambda = \sum_\mu f^\mu$, where $\mu$ runs over the partitions obtained from $\lambda$ by removing one corner cell, that is, one cell that ends its row and its column. Also $f^{\lambda'} = f^{\lambda}$, and $f^{(1)} = 1$.

Lean: no statement in the project (not yet stated).

The largest entry $n$ of a tableau must sit in a corner, and what is left after removing it is a tableau on a smaller shape.

**Example P3.7.63.** The corners of $(3, 2)$ are the cells at the ends of the rows, $(1,3)$ and $(2,2)$, so $f^{(3,2)} = f^{(2,2)} + f^{(3,1)} = 2 + 3 = 5$.

**Example P3.7.64.** $f^{(2,2)}$ comes from its only corner: $f^{(2,2)} = f^{(2,1)} = 2$. And $f^{(3,1)} = f^{(2,1)} + f^{(3)} = 2 + 1 = 3$.

The recurrence computes $f^\lambda$ but needs every smaller shape on the way. A closed formula exists, and it is stated here without proof: its proof belongs to the theory of tableaux, and C5 gives it in full as Theorem C5.5.1.4.20, in the chapter on TAOCP Section 5.1.4.

**Theorem P3.7.65 (the hook length formula, proved in C5 Section 5.1.4).** For every partition $\lambda$ of $n$,
$$f^\lambda = \frac{n!}{\prod_{(i,j) \in \lambda} h(i,j)}.$$

Lean: `TAOCP.S5_1_4.HookLengthFormula` states the formula as a proposition in the project; it is not proved there or in Mathlib.

No proof of the formula appears in this volume, and no proof here depends on it: the examples below and Exercises 10 to 12 use it only to compute, and every value they compute can also be had from the recurrence of Theorem P3.7.62. The formula is not obvious even for two rows, where it gives the Catalan numbers (Exercise 12).

**Example P3.7.66.** For $\lambda = (3,2)$: $5!/(4\cdot3\cdot1\cdot2\cdot1) = 120/24 = 5$. For $\lambda = (3,2,2)$ of $7$, the hooks are $5,4,1$ in the first row and $3,2$ and $2,1$ below, the product is $5\cdot4\cdot1\cdot3\cdot2\cdot2\cdot1 = 240$, and $f = 5040/240 = 21$.

**Example P3.7.67.** For the staircase $(4,3,2,1)$ of $10$ cells the hook lengths are $7,5,3,1$ in the first row, then $5,3,1$, then $3,1$, then $1$, and the product is $4725$. So $f^{(4,3,2,1)} = 3628800/4725 = 768$.

### Proof

The series of the partitions reads a partition as a choice of multiplicities.

*Proof.* The families $(1 - z^k)^{-1}$ and $1 + z^k$ are convergent (the example above), so the products are defined. Fix $n$. By the lemma it is enough to compute the coefficient of $z^n$ in the finite product over $k \in A$ with $k \le n$ (the other factors are $1$ in degree at most $n$). Expand each factor $(1 - z^k)^{-1} = \sum_{m \ge 0} z^{km}$ and multiply: the coefficient of $z^n$ is the number of families $(m_k)_{k \in A, k \le n}$ of non-negative integers with $\sum_k k\,m_k = n$. A family $(m_k)$ is the same as the partition of $n$ that has $m_k$ parts equal to $k$, with all parts in $A$. For the distinct case the factor $1 + z^k$ allows only $m_k \in \{0, 1\}$. Taking $A$ equal to all positive integers gives the series of $p(n)$. $\square$

The rules of products are proved in each degree by a finite product.

*Proof.* Fix $n$. Choose a finite set $J \subseteq I$ that contains every $k$ for which $F_k - 1$ or $G_k - 1$ has a non-zero coefficient in degree at most $n$. For $k \notin J$ both $F_k \equiv G_k \equiv 1 \pmod{z^{n+1}}$, so $F_k G_k \equiv 1$ too, and the family $(F_kG_k)$ is convergent, with $J$ good for degree $n$. In degree at most $n$ the three products are finite products over $J$, and $\prod_J F_k \cdot \prod_J G_k = \prod_J F_k G_k$ by commutativity. For the disjoint union, take $J = J_1 \cup J_2$ with $J_i \subseteq I_i$ good for degree $n$, and use $\prod_{J_1}\prod_{J_2} = \prod_J$. For inverses, $F_k^{-1} \equiv 1 \pmod {z^{n+1}}$ when $F_k \equiv 1$, since the coefficients of $F_k^{-1}$ in degrees up to $n$ are determined by those of $F_k$ in the same degrees; and $\prod_J F_k^{-1} = (\prod_J F_k)^{-1}$ for a finite set. $\square$

For conjugation, the idea is that the columns of a diagram are the rows of its reflection.

*Proof.* The Ferrers diagram of $\lambda$ is the set of cells $(i, j)$ with $1 \le i \le k$ and $1 \le j \le \lambda_i$. Because $\lambda_i \ge \lambda_{i+1}$, the row $i+1$ is no longer than row $i$, so the diagram is closed under moving up or left: if $(i,j)$ is in it then so are $(i-1, j)$ and $(i, j-1)$. Reflecting, $(i,j) \mapsto (j,i)$, gives another set closed under moving up or left, which is the diagram of a partition whose row $j$ has $\#\{i : (i,j) \in \lambda\} = \#\{i : \lambda_i \ge j\} = \lambda'_j$ cells. So $\lambda'$ is a partition with the same number of cells, and reflecting twice returns the diagram, so $\lambda'' = \lambda$. The number of rows of $\lambda'$ is the number of columns of $\lambda$, namely $\lambda_1$, and the number of columns of $\lambda'$ is $k$, the number of rows of $\lambda$, which is $\lambda'_1$. Since $\lambda \mapsto \lambda'$ is a bijection that exchanges "at most $k$ parts" and "largest part at most $k$", the two counts agree. The right side is a count of partitions with all parts at most $k$: by the theorem on series with $A = \{1, \dots, k\}$ the series is $\prod_{j=1}^{k}(1 - z^j)^{-1}$. Finally, a partition with exactly $k$ parts has $\lambda_k \ge 1$, and removing $1$ from every part leaves a partition of $n - k$ with at most $k$ parts; adding $1$ to each of $k$ parts, with zeros allowed, goes back. $\square$

For the Durfee series the idea is that the three pieces can be chosen independently.

*Proof.* Fix $k \ge 0$ and count the partitions of $n$ whose Durfee square has side $k$. For such a $\lambda$ the right piece $\alpha = (\lambda_1 - k, \dots, \lambda_k - k)$ is a partition with at most $k$ parts, since $\lambda_i \ge \lambda_k \ge k$ makes the entries non-negative and non-increasing. The lower piece $\beta = (\lambda_{k+1}, \dots)$ has all parts at most $k$, because $\lambda_{k+1} < k + 1$ by the maximality of $k$. The map $\lambda \mapsto (\alpha, \beta)$ is injective, since $\lambda$ is rebuilt as $(k + \alpha_1, \dots, k + \alpha_k, \beta_1, \beta_2, \dots)$. It is onto the pairs of a partition $\alpha$ with at most $k$ parts and a partition $\beta$ with parts at most $k$: the list just written is non-increasing because $k + \alpha_k \ge k \ge \beta_1$, it has $\lambda_k = k + \alpha_k \ge k$ and $\lambda_{k+1} = \beta_1 \le k < k+1$, so its Durfee side is exactly $k$. The sum is $n = k^2 + |\alpha| + |\beta|$. By the theorem on conjugation each of the two pieces has the series $\prod_{j \le k}(1 - z^j)^{-1}$, they are independent, and the square contributes $z^{k^2}$. Summing over $k$ gives the series of $p(n)$. The sum is a convergent sum in $z$ since the term for $k$ has order $k^2$. $\square$

Euler's theorem is proved by a combinatorial involution, in which almost every signed partition cancels against another. In the Ferrers diagram of a partition into distinct parts look at two pieces: the bottom row, of $s$ cells, and the slope, the diagonal of the last cells of the top rows as long as each of these rows is one cell shorter than the row above, of $t$ cells. The involution either moves the bottom row to the right edge as a new diagonal of $s$ cells, one cell at the end of each of the top $s$ rows, or takes the slope off and makes it a new bottom row of $t$ cells, whichever the sizes allow; each move changes the number of rows by one, so paired partitions have opposite signs. The whole proof is a check that the two moves undo each other, and that the only partitions where neither move applies are the pentagonal shapes.

*Proof.* By the lemma, the coefficient of $z^n$ in $\prod_k (1 - z^k)$ is the coefficient of $z^n$ in the finite product $\prod_{k \le n}(1 - z^k)$. Expanding it, choose from each factor either $1$ or $-z^k$; a choice that gives $z^n$ is a set of $j$ distinct positive integers with sum $n$, and it contributes $(-1)^j$. So the coefficient is $\sum_\lambda (-1)^{j(\lambda)}$ over the set $\mathcal D_n$ of the partitions $\lambda$ of $n$ into distinct parts, where $j(\lambda)$ is the number of parts.

Let $\lambda = (\lambda_1 > \dots > \lambda_k)$ be in $\mathcal D_n$ with $k \ge 1$. Let $s = \lambda_k$ be its smallest part, and let $t$ be the largest number with $1 \le t \le k$ and $\lambda_i = \lambda_1 - i + 1$ for all $i \le t$, the length of the first run of consecutive parts. Then $s \ge 1$ and $t \ge 1$, and if $t < k$ then $\lambda_t - \lambda_{t+1} \ge 2$, by the maximality of $t$.

*Case A, $s \le t$.* Remove the part $\lambda_k$ and add $1$ to each of $\lambda_1, \dots, \lambda_s$. This needs $s$ parts besides $\lambda_k$, that is $s \le k - 1$. Since $s \le t \le k$, it fails only when $s = t = k$: all parts form one run and the smallest is $k$, so $\lambda = (2k-1, 2k-2, \dots, k)$. Otherwise $k \ge 2$, and the result $\mu = (\lambda_1 + 1, \dots, \lambda_s + 1, \lambda_{s+1}, \dots, \lambda_{k-1})$ has $k - 1 \ge 1$ parts, the same sum, and strictly decreasing parts, because $\lambda_s + 1 > \lambda_s > \lambda_{s+1}$.

*Case B, $s > t$.* Subtract $1$ from each of $\lambda_1, \dots, \lambda_t$ and add a new smallest part $t$. The result $\nu = (\lambda_1 - 1, \dots, \lambda_t - 1, \lambda_{t+1}, \dots, \lambda_k, t)$ has $k + 1$ parts and the same sum. Its parts decrease strictly in the first block, and at the junction $\lambda_t - 1 > \lambda_{t+1}$ when $t < k$, by the gap of $2$ at the end of the run. The last part $t$ must be smaller than the part before it: when $t < k$ that part is $\lambda_k = s > t$, but when $t = k$ it is $\lambda_k - 1 = s - 1$, and $s - 1 > t$ fails exactly when $s = k + 1$. So case B fails only when $t = k$ and $s = k + 1$: $\lambda = (2k, 2k-1, \dots, k+1)$.

Call the empty partition and the partitions on which the rule fails exceptional. The rule maps each non-exceptional partition to a non-exceptional one, and applying it twice gives the identity.

Suppose $\mu$ comes from $\lambda$ by case A, so $\mu$ has $k - 1$ parts. Its first $s$ parts are consecutive, since $\lambda_1, \dots, \lambda_s$ lie in the first run of $\lambda$. If $s < k - 1$ the next part is $\mu_{s+1} = \lambda_{s+1} \le \lambda_s - 1 = \mu_s - 2$, and if $s = k - 1$ there is no next part, so the first run of $\mu$ has length exactly $s$. The smallest part of $\mu$ is larger than $s$: it is $\lambda_{k-1} > \lambda_k = s$ if $s < k - 1$, and $\lambda_{k-1} + 1 \ge s + 2$ if $s = k - 1$. So $\mu$ falls under case B, and it is not the exception of case B: that exception has its first run equal to all its parts, so it would need $s = k - 1$, and then its smallest part would be $s + 1$, while the smallest part of $\mu$ is at least $s + 2$. Case B subtracts $1$ from the first $s$ parts of $\mu$ and appends $s$, which restores $\lambda$.

Suppose $\nu$ comes from $\lambda$ by case B, so $\nu$ has $k + 1$ parts. Its smallest part is $t$, and its first $t$ parts are consecutive, so its first run has length at least $t$, and $\nu$ falls under case A. It is not the exception of case A, which needs the smallest part to equal the number of parts, and $t \le k < k + 1$. Case A removes the part $t$ and adds $1$ to each of the first $t$ parts, which restores $\lambda$.

So the rule is an involution without fixed points on the non-exceptional partitions in $\mathcal D_n$, and it changes the number of parts by $\pm 1$. It pairs partitions of opposite sign, so their contributions cancel, and the signed count over $\mathcal D_n$ equals the signed count over the exceptional partitions of $n$. The exceptional partitions are the empty partition of $0$ (sign $+$), the partitions $(2k-1, \dots, k)$ with $k \ge 1$ parts, of sum $k + (k+1) + \dots + (2k-1) = k(3k-1)/2$, and the partitions $(2k, \dots, k+1)$ with $k \ge 1$ parts, of sum $k(3k+1)/2$; each has the sign $(-1)^k$. The numbers $k(3k-1)/2$ and $k(3k+1)/2$ for $k \ge 1$ together with $0$ increase strictly in the order $0 < 1 < 2 < 5 < 7 < \cdots$, because $k(3k-1)/2 < k(3k+1)/2 < (k+1)(3k+2)/2$. So each $n$ has at most one exceptional partition. Writing $k(3k+1)/2$ as $(-k)(3(-k)-1)/2$, the signed count of exceptional partitions is $\sum_{k \in \mathbb Z}(-1)^k z^{k(3k-1)/2}$. $\square$

The recurrence is the statement that the two products are inverse to each other.

*Proof.* By the lemma $\prod(1 - z^k)\cdot\prod(1 - z^k)^{-1} = 1$. By the theorem of Euler and the series of $p(n)$, $\bigl(\sum_{k \in \mathbb Z}(-1)^k z^{g_k}\bigr)\bigl(\sum_n p(n)z^n\bigr) = 1$, where $g_k = k(3k-1)/2$. The coefficient of $z^n$ for $n \ge 1$ is $\sum_{k \in \mathbb Z}(-1)^k p(n - g_k) = 0$. The term $k = 0$ is $p(n)$, and for $k \ge 1$ the exponents $g_k$ and $g_{-k} = k(3k+1)/2$ give $(-1)^k(p(n - g_k) + p(n - g_{-k}))$. Move these to the other side. $\square$

The recurrence for tableaux is the statement that removing the largest entry is a bijection.

*Proof.* Let $T$ be a standard tableau of shape $\lambda \vdash n$. Entries increase along rows and columns, so the cell holding $n$ has no cell to its right or below it, otherwise that cell would hold a larger entry. So the cell is a corner. Delete it: what remains is a standard tableau of the shape $\mu$ obtained by removing that corner. Conversely, given a corner of $\lambda$ and a tableau of the shape $\mu$ without it, writing $n$ in the corner gives a tableau of shape $\lambda$, since $n$ exceeds every entry in its row and column. The two constructions are inverse, so $f^\lambda$ is the sum of $f^\mu$ over the corners. The conjugation of a tableau, reflecting it in the diagonal, keeps rows and columns increasing and exchanges them, so $f^{\lambda'} = f^\lambda$. $\square$

### Examples

**Example P3.7.68 (the table $p(n, k)$ by a recurrence).** The table of $p(n, k)$ is built fastest by a recurrence, which comes from looking at the smallest part. A partition of $n$ into $k$ parts either has smallest part $1$, and deleting that part leaves a partition of $n - 1$ into $k - 1$ parts, or has all parts at least $2$, and subtracting $1$ from every part leaves a partition of $n - k$ into $k$ parts. Both steps can be undone. So $p(n, k) = p(n-1, k-1) + p(n-k, k)$ for $n \ge k \ge 1$ with $p(0,0) = 1$. For $n = 9$, $k = 3$: $p(9,3) = p(8,2) + p(6,3) = 4 + 3 = 7$. The row $9$ of the table is $1, 4, 7, 6, 5, 3, 2, 1, 1$ and it adds to $30 = p(9)$.

**Example P3.7.69 (change for a dollar).** Let a shop have coins of $1, 5, 10, 25, 50$ cents. The number of ways to pay $n$ cents is the coefficient of $z^n$ in $\prod_{c}(1 - z^c)^{-1}$ over these $c$, by the theorem on series with $A = \{1,5,10,25,50\}$. Computing the finite product degree by degree gives $292$ ways to pay $100$ cents.

**Example P3.7.70 (the pentagonal theorem at $z^{12}$).** The partitions of $12$ into distinct parts number $15$, and $7$ of them have an even number of parts and $8$ an odd number. The difference is $-1$, as the pentagonal theorem says, since $12 = k(3k-1)/2$ for $k = 3$ and $(-1)^3 = -1$. The exceptional partition is $(5, 4, 3)$, with three parts: its smallest part is $s = 3$, its first run has length $t = 3$, and $s = t = k$ leaves case A without a partner.

### Exercises

1. [10] List the fifteen partitions of $7$, write the conjugate of each, and find the self-conjugate ones.
2. [M15] Use $p(n, k) = p(n-1, k-1) + p(n-k, k)$ to build the table of $p(n, k)$ for $n \le 8$, and check that each row adds to $p(n)$.
3. [M20] Prove that the number of partitions of $n$ into parts of size at most $2$ is $\lfloor n/2 \rfloor + 1$. Then find the number with parts at most $3$ as a sum over the number of $3$s, and compute it for $n = 0, \dots, 8$.
4. [M20] Prove that the number of partitions of $n$ with no part equal to $1$ is $p(n) - p(n-1)$ for $n \ge 1$. Check $n = 6$ and $n = 8$ by listing.
5. [M22] Prove that the partitions of $n$ into exactly $k$ distinct parts have the series $z^{k(k+1)/2}\big/\bigl((1-z)\cdots(1-z^k)\bigr)$, and check the case $n = 10$, $k = 3$.
6. [M15] Find the number of ways to pay $30$ cents with coins of $1$, $5$ and $10$ cents, by expanding the series of the theorem. For the coins $1, 5, 10, 25, 50$ and $100$ cents write a short program that gives the number of ways to pay $100$ cents, and compare it with the number of the text.
7. [M25] Prove that $n\,p(n) = \sum_{k=1}^{n}\sigma(k)\,p(n-k)$, where $\sigma(k)$ is the sum of the divisors of $k$. Hint: take the logarithmic derivative of the product modulo $z^{n+1}$. Check $n = 6$.
8. [M20] Use the recurrence of the corollary to compute $p(13)$, $p(14)$ and $p(15)$ from the values $p(0), \dots, p(12)$ of the text.
9. [M25] Prove that $p(n, k)$ has the series $z^k\big/\bigl((1-z)\cdots(1-z^k)\bigr)$ in $n$, and use it to find $p(9, 3)$ as a coefficient.
10. [M20] List the standard tableaux of shape $(2,2,1)$ and check the number against the recurrence and against the hook formula.
11. [M20] The shapes of $5$ are $(5), (4,1), (3,2), (3,1,1), (2,2,1), (2,1,1,1), (1^5)$. Compute $f^\lambda$ for each by the hook formula, and show that the sum of the squares is $120 = 5!$ and the sum is $26$, the number of involutions of $5$ points.
12. [M25] Assuming the hook formula, prove that $f^{(n,n)} = \frac{1}{n+1}\binom{2n}{n}$, and check $f^{(3,3)} = 5$ and $f^{(4,4)} = 14$ with the recurrence.

### Lean

Mathlib defines `Nat.Partition`, and proves that its generating function is the product of the geometric series, in the form of `HasProd` for the topology of coefficientwise convergence; this is a convergent product in the sense used here, so the statement of the series is available in full, for each restriction on the parts. It also proves Euler's pentagonal theorem and has Young diagrams with their transpose. The project states the hook length formula, the two sums over shapes of Exercise 11 and the Catalan count of Exercise 12 as propositions, without proofs, and proves the count of tableaux only for the shapes with one row, one column and the shape $(2,1)$. The recurrence for $p(n)$, the Durfee square series and the recurrence for tableaux have no Lean statement yet.

### Notes and history

The series of the partitions and the pentagonal theorem are due to Euler, who found the second by experiment and proved it later; the involution used here is Franklin's proof. The sparse expansion of the product makes the recurrence of the corollary possible, and it is the reason why $p(n)$ was tabulated far beyond what listing could reach. TAOCP Section 7.2.1.4 generates all partitions of $n$ one after another, and its counting facts, conjugation and the series, are the ones of this section.

Tableaux enter TAOCP in Section 5.1.4, where they count permutations with a given longest increasing subsequence. The two identities of Exercise 11 hold for every $n$: they follow from the correspondence of Robinson and Schensted between permutations and pairs of tableaux of the same shape, which C5 treats in its chapter on Section 5.1.4. The hook length formula was found by Frame, Robinson and Thrall in 1954. Greene, Nijenhuis and Wilf later gave a short probabilistic proof, by a random walk on the hooks that ends at a corner, and C5 derives the formula from the product formula of Frobenius for $f^\lambda$.
