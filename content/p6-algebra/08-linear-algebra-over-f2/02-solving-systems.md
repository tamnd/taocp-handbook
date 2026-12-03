---
title: Solving systems
sources: [Sho09, Knu97b]
reads_with: [Sho09:14]
requires: [P1, P6.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solving systems

### Statement

A system of $m$ linear equations in $n$ unknowns over $\mathbb{F}_2$ is a list of $m$ parity conditions on a word $x$ of $n$ bits: the $i$th says that the number of positions where the word $A_i$ and $x$ are both one is even, or odd, as the right-hand side $b_i$ demands. Written with the dot product of Section 8.1 the system is $A_i \cdot x = b_i$ for $i = 1, \dots, m$, and the rows $A_1, \dots, A_m$ are words of $n$ bits. The elimination of Section 8.1 already does most of the work, because adding one equation to another changes neither the row space nor the set of solutions; what is new is to read the solutions off the reduced form, and to count them.

**Definition P6.8.29 (the map of a matrix, the null space).** Let $A$ be a matrix with the rows $A_1, \dots, A_m \in \mathbb{F}_2^n$. The map $x \mapsto Ax$ sends $x \in \mathbb{F}_2^n$ to the word $(A_1 \cdot x, \dots, A_m \cdot x) \in \mathbb{F}_2^m$. The null space of $A$ is $\ker A = \{x : Ax = 0\}$, the image is $\operatorname{im} A = \{Ax\}$, and the column space is the span of the columns of $A$, which are words of $m$ bits. The left null space is the set of the $y \in \mathbb{F}_2^m$ with $y_1 A_1 \oplus \dots \oplus y_m A_m = 0$.

**Example P6.8.30 (a map).** For $A$ with the rows $110$, $011$ and $101$, the map sends $x = 111$ to $(110 \cdot 111, 011 \cdot 111, 101 \cdot 111) = (0, 0, 0)$, so $111 \in \ker A$. It sends $x = 100$ to $(1, 0, 1)$. The image has the four words $000$, $101$, $110$, $011$.

**Example P6.8.31 (a left null vector).** The same matrix has $A_1 \oplus A_2 \oplus A_3 = 110 \oplus 011 \oplus 101 = 000$, so $y = 111$ is in the left null space. The rows are dependent, and the rank is $2$.

The first facts are immediate from the dot product. The map $x \mapsto Ax$ satisfies $A(x \oplus x') = Ax \oplus Ax'$, so $\ker A$ and $\operatorname{im} A$ are subspaces, and the set of solutions of $Ax = b$ is either empty or a coset $x_0 \oplus \ker A$ of the null space: if $Ax_0 = b$ then $Ax = b$ exactly when $A(x \oplus x_0) = 0$. Hence a solvable system has $|\ker A| = 2^{\dim \ker A}$ solutions. The rank decides how many.

The elimination of Section 8.1 changes the rows of $A$ without changing the span, and the following proposition says that the solutions of the system do not change either.

**Proposition P6.8.32 (the null space is the orthogonal complement of the row space).** For each matrix $A$, $\ker A = \{x : s \cdot x = 0 \text{ for all } s \in \langle A_1, \dots, A_m \rangle\}$. So two matrices with the same row space have the same null space.

Node: none · Lean: not yet stated

*Proof.* If $x \in \ker A$ and $s = \bigoplus_{i \in I} A_i$ then $s \cdot x = \bigoplus_{i \in I} A_i \cdot x = 0$. The converse takes $s = A_i$. $\square$

The reduced echelon form is chosen so that its null space can be read off. In the reduced form $R_1, \dots, R_r$ with pivots $p_1 > \dots > p_r$, the equation $R_i \cdot x = 0$ has the bit $p_i$, no other pivot bit, and some bits at free positions, that is, at positions that are not pivots. So it expresses the unknown $x_{p_i}$ through the free unknowns.

**Theorem P6.8.33 (the null space from the reduced form).** Let $R_1, \dots, R_r$ be the reduced echelon form of the row space of $A$, with the pivots $p_1, \dots, p_r$, and let $F$ be the set of the $n - r$ positions that are not pivots. For $f \in F$ put $n_f = e_f \oplus \bigoplus_{i : (R_i)_f = 1} e_{p_i}$. Then $\{n_f : f \in F\}$ is a basis of $\ker A$. In particular $\dim \ker A = n - r$, and a word $x$ is in $\ker A$ if and only if $x = \bigoplus_{f \in F} x_f n_f$.

Node: none · Lean: not yet stated

*Proof.* By the proposition, $x \in \ker A$ exactly when $R_i \cdot x = 0$ for each $i$. Because $R_i$ has a one at the position $p_i$ and zeros at the other pivots, the condition reads $x_{p_i} = \bigoplus_{f \in F} (R_i)_f x_f$. So each choice of the free unknowns $x_f$, $f \in F$, gives exactly one solution, with the pivot unknowns determined, and the solution set has $2^{n-r}$ elements. The word $n_f$ is the solution with $x_f = 1$ and the other free unknowns zero. The sum $\bigoplus_f x_f n_f$ has the free unknowns $x_f$ and satisfies all the equations, so it is the solution with these free values. Hence the $n_f$ span $\ker A$. They are independent, since the only $n_f$ with a one at the position $f$ is $n_f$ itself. $\square$

**Corollary P6.8.34 (rank and nullity).** For a matrix $A$ with $n$ columns, $\operatorname{rank} A + \dim \ker A = n$, and $|\operatorname{im} A| = 2^{\operatorname{rank} A}$. Consequently the rank is also the dimension of the column space, and $\operatorname{rank} A = \operatorname{rank} A^{T}$.

Node: none · Lean: `LinearMap.finrank_range_add_finrank_ker`, from Mathlib

*Proof.* The first claim is $r + (n - r) = n$. The map $x \mapsto Ax$ takes each value of its image on a coset of $\ker A$: if $Ax = Ax'$ then $x \oplus x' \in \ker A$. So the $2^n$ words are divided into $|\operatorname{im} A|$ classes of $2^{\dim \ker A}$ words each, and $|\operatorname{im} A| = 2^{n - (n - r)} = 2^r$. The image is the column space, since $Ax = \bigoplus_j x_j (\text{column } j)$, so the dimension of the column space is $r$, the rank. The rank of $A^T$ is the dimension of the span of the columns of $A$. $\square$

**Example P6.8.35 (null space of a $5 \times 8$ matrix).** Take the five rows $10110100$, $01101001$, $11011101$, $00111010$, $10001011$ of the run in Section 8.1. Their reduced form is $R_1 = 10001011$, $R_2 = 01010011$, $R_3 = 00111010$, $R_4 = 00000101$, with the pivots $7, 6, 5, 2$, so the rank is $4$ and the free positions are $F = \{4, 3, 1, 0\}$. For $f = 4$ the rows with bit $4$ set are $R_2$ and $R_3$, so $n_4 = e_4 \oplus e_6 \oplus e_5 = 01110000$. For $f = 3$, bit $3$ is set in $R_1$ and $R_3$, so $n_3 = e_3 \oplus e_7 \oplus e_5 = 10101000$. For $f = 1$ it is set in $R_1, R_2, R_3$, so $n_1 = 11100010$. For $f = 0$ it is set in $R_1, R_2, R_4$, so $n_0 = 11000101$. The nullity is $4$, and $4 + 4 = 8$. Each $n_f$ has even overlap with every original row: for example $n_4 \cdot 10110100 = \nu(00110000) \bmod 2 = 0$.

**Example P6.8.36 (the rank counts the columns too).** The matrix with the rows $110$, $011$, $101$ has rank $2$ and the null space $\{000, 111\}$, so $2 + 1 = 3$. Its columns are $101$, $110$, $011$, with $101 \oplus 110 \oplus 011 = 000$, so the column space also has dimension $2$.

The corollary is the theorem on rank and nullity, and the row rank equals the column rank. Over a general field the second statement needs its own argument; here it falls out of counting.

The next question is the solution of $Ax = b$ itself. The test for solvability is the one that the elimination finds without effort: carry the right-hand side along as an extra bit.

**Theorem P6.8.37 (solvability).** The system $Ax = b$ has a solution if and only if $b \in \operatorname{im} A$, which holds if and only if $y \cdot b = 0$ for every $y$ in the left null space of $A$. When it is solvable it has $2^{n - \operatorname{rank} A}$ solutions, a coset of $\ker A$.

Node: none · Lean: not yet stated

*Proof.* The first equivalence is the definition of the image. For the second let $L$ be the left null space and let $y \in L$. Then $y \cdot (Ax) = \bigoplus_i y_i (A_i \cdot x) = (\bigoplus_i y_i A_i) \cdot x = 0$, so $\operatorname{im} A \subseteq L^{\perp} = \{b : y \cdot b = 0 \ \forall y \in L\}$. Now $L$ is the null space of the transpose, so $\dim L = m - r$ by the corollary applied to $A^T$ (the rank of $A^T$ is $r$). The set $L^{\perp}$ is the null space of the matrix whose rows are a basis of $L$; that matrix has rank $m - r$ and $m$ columns, so $\dim L^{\perp} = m - (m - r) = r$. Hence $|L^{\perp}| = 2^r = |\operatorname{im} A|$, and the inclusion is an equality. The number of solutions was found above. $\square$

The proof also says how to solve in practice. The elimination must keep track of which rows were added to which, and the usual device is a tag or an extra column.

**Algorithm P6.8.38 (solving $Ax = b$).** The input is a matrix with the rows $A_1, \dots, A_m$ of $n$ bits and a right-hand side $b \in \mathbb{F}_2^m$. The output is a particular solution $x_0$ and a basis of $\ker A$, or the answer that there is no solution.

Node: none · Lean: not yet stated

```text
solve(A, b):
    for i := 1 to m: row[i] := (A_i << 1) | b_i      # n+1 bits, b_i in bit 0
    reduce row[1..m] to reduced echelon form, taking pivots among bits n..1 only
    if some row has bits n..1 all zero and bit 0 equal to 1: return none
    x0 := 0
    for each nonzero row whose pivot is bit c and whose bit 0 is 1: set bit c-1 of x0
    return (x0, the vectors n_f for the positions f that are not pivots)
```

For a run, take the five rows of the previous example and $b = (1, 0, 1, 1, 0)$. The rows with $b$ attached in the lowest bit are $101101001$, $011010010$, $110111011$, $001110101$, $100010110$. The pivots fall in the bits $8, 7, 6, 3$ of the extended rows, which are the positions $7, 6, 5, 2$ of $A$. After each pivot the table shows the rows in their new order, since a pivot row is moved up to the next free place.

| pivot column | the five rows after the step |
|---|---|
| start | $101101001$, $011010010$, $110111011$, $001110101$, $100010110$ |
| 8 | $101101001$, $011010010$, $011010010$, $001110101$, $001111111$ |
| 7 | $101101001$, $011010010$, $000000000$, $001110101$, $001111111$ |
| 6 | $100011100$, $010100111$, $001110101$, $000000000$, $000001010$ |
| 3 | $100010110$, $010100111$, $001110101$, $000001010$, $000000000$ |

No row has zero $A$ part and a final bit $1$, so the system is solvable; the dependency $A_1 \oplus A_2 \oplus A_3 = 0$ from the run of Section 8.1 is consistent, because $b_1 \oplus b_2 \oplus b_3 = 1 \oplus 0 \oplus 1 = 0$. The rows have the final bits $0, 1, 1, 0$ at the pivots $7, 6, 5, 2$, so the particular solution sets $x_6 = x_5 = 1$ and has $x_0 = 01100000$. The general solution is $x_0$ plus any of the $16$ sums of the four vectors $n_4, n_3, n_1, n_0$ of the previous example. Indeed $A x_0 = (1, 0, 1, 1, 0)$ by the dot products of $x_0 = 01100000$ with the rows, and a direct test of all $256$ words $x$ finds exactly $16$ solutions, the ones of this form.

If instead $b = (1, 0, 0, 0, 0)$ then $b_1 \oplus b_2 \oplus b_3 = 1 \ne 0$, and the elimination ends with a row whose $A$ part is $A_1 \oplus A_2 \oplus A_3 = 0$ and whose last bit is $b_1 \oplus b_2 \oplus b_3 = 1$. That row says $0 = 1$, so the system is inconsistent.

*Proof of correctness.* The elimination applies to the extended rows the same operations as to the rows of $A$, so each extended row is $(\bigoplus_{i \in I} A_i, \bigoplus_{i \in I} b_i)$ for the set $I$ of the original equations that were added to give it: a consequence of the system. If a row has zero $A$ part and $\bigoplus_{i \in I} b_i = 1$ then it says $0 = 1$, and no solution exists. Otherwise the reduced rows say $x_{p_i} \oplus \bigoplus_f (R_i)_f x_f = b'_i$. Setting the free unknowns to $0$ gives $x_{p_i} = b'_i$, which solves all of these equations; they have the same solutions as the original system, since the original rows are in turn sums of the reduced ones. The other solutions differ from $x_0$ by an element of $\ker A$. $\square$

The elimination with a tag shows more: the tags of the rows that become zero are a basis of the left null space, and the rows that become zero are the dependencies. This also gives the inverse of a matrix.

**Theorem P6.8.39 (the inverse).** Let $A$ be an $n \times n$ matrix over $\mathbb{F}_2$. The following are equivalent: (a) $\operatorname{rank} A = n$; (b) $\ker A = \{0\}$; (c) $x \mapsto Ax$ is a bijection of $\mathbb{F}_2^n$; (d) there is a matrix $E$ with $EA = AE = I$; (e) the reduced echelon form of the rows of $A$ is $e_{n-1}, \dots, e_0$. The elimination of $(A \mid I)$ with the pivots in the columns of $A$ ends with the rows $(e_{n-1-i} \mid E_i)$, and $E = A^{-1}$.

Node: none · Lean: not yet stated

*Proof.* The equivalence of (a) and (b) is rank and nullity, and (b) says that the map is injective, which on the finite set $\mathbb{F}_2^n$ means that it is a bijection, (c). The inverse of a bijection that satisfies $A(x \oplus x') = Ax \oplus Ax'$ is also additive, and an additive map is the map of the matrix whose columns are the images of $e_{n-1}, \dots, e_0$; so the inverse is $y \mapsto Ey$ for a matrix $E$, which is (d). Conversely (d) gives (c) at once. For (e): if $\operatorname{rank} A = n$ the reduced form has $n$ rows with $n$ different pivots in $\{0, \dots, n-1\}$, so the pivots are all positions and the reduced condition says that the row with the pivot $j$ has no other bit among the pivots, so it is $e_j$; conversely (e) says the rank is $n$.

Attach to the row $A_i$ the tag $\varepsilon_i$, the word with a single one at position $n - i$ (the $i$th row of the identity matrix), and let the elimination act on the pairs. The invariant is that a pair $(s, t)$ satisfies $s = \bigoplus_i t_i A_i$, which is true at the start and is preserved by adding one pair to another. At the end the pairs are $(e_j, t^{(j)})$ for $j = n-1, \dots, 0$, which say $\bigoplus_i t^{(j)}_i A_i = e_j$. In matrix form $E' A = I$, where $E'$ has the rows $t^{(n-1)}, \dots, t^{(0)}$. Since $A$ is invertible by (e), multiplying on the right by $A^{-1}$ gives $E' = A^{-1}$. $\square$

**Example P6.8.40 (inverting a $4 \times 4$ matrix).** Let $A$ have the rows $0101$, $0111$, $1001$, $1111$ and attach the identity. The rows of $(A \mid I)$ are $0101|1000$, $0111|0100$, $1001|0010$, $1111|0001$. The elimination takes the pivots in the bits $3, 2, 1, 0$ of $A$ in turn. The first bit needs a swap, since the first row has a zero there and the third row has the leading one.

| after the pivot in bit | the four rows $(A \mid \text{tag})$ |
|---|---|
| 3 | $1001|0010$, $0111|0100$, $0101|1000$, $0110|0011$ |
| 2 | $1001|0010$, $0111|0100$, $0010|1100$, $0001|0111$ |
| 1 | $1001|0010$, $0101|1000$, $0010|1100$, $0001|0111$ |
| 0 | $1000|0101$, $0100|1111$, $0010|1100$, $0001|0111$ |

The left half is the identity, so the right half is the inverse: $A^{-1}$ has the rows $0101$, $1111$, $1100$, $0111$. The product $A A^{-1}$ is the identity: for example the first row $0101$ of $A$ gives $1111 \oplus 0111 = 1000$ when it is combined with the rows $1111$ and $0111$ of the inverse, and the other rows check in the same way.

**Example P6.8.41 (a singular matrix).** The rows $1101$, $0110$, $1011$, $0111$ give the pivots in the columns $3, 2, 0$ only, so the rank is $3$ and the elimination of $(A \mid I)$ ends with a row $0000|t$. The tag is a left null vector, the dependency among the rows. The matrix has no inverse.

The theorem lets the number of invertible matrices be counted. A square matrix is invertible exactly when its rows are independent, and independent lists of vectors were counted in Section 8.1.

**Theorem P6.8.42 (the number of invertible matrices).** The number of invertible $n \times n$ matrices over $\mathbb{F}_2$ is
$$|GL_n(\mathbb{F}_2)| = \prod_{i=0}^{n-1} (2^n - 2^i).$$
They form a group under the product, the general linear group $GL_n(\mathbb{F}_2)$.

Node: none · Lean: `Matrix.card_GL_field`, from Mathlib

*Proof.* A matrix is invertible if and only if its rank is $n$, that is, if its $n$ rows are independent in $\mathbb{F}_2^n$: they span a space of dimension $n$ if and only if the span has $2^n$ elements, which holds if and only if the rows are independent. Choosing the rows one by one, row $i + 1$ must avoid the $2^i$ words of the span of the first $i$ rows, so there are $2^n - 2^i$ choices. The invertible matrices form a group because the product of two invertible matrices has inverse $B^{-1} A^{-1}$ and the identity is invertible. $\square$

**Example P6.8.43 (small orders).** The product gives $|GL_1| = 1$, $|GL_2| = 3 \cdot 2 = 6$, $|GL_3| = 7 \cdot 6 \cdot 4 = 168$, $|GL_4| = 15 \cdot 14 \cdot 12 \cdot 8 = 20160$, and then $9999360$, $20158709760$, $163849992929280$ and $5348063769211699200$ for $n = 5, \dots, 8$. A direct count of the invertible matrices among all $2^{n^2}$ for $n \le 4$ confirms $1, 6, 168, 20160$. The group $GL_2(\mathbb{F}_2)$ has $6$ elements and permutes the three nonzero vectors of $\mathbb{F}_2^2$ faithfully, so it is a subgroup of order $6$ of $S_3$, that is, the group $S_3$ of Chapter 2.

**Example P6.8.44 (the probability of a singular matrix).** A random $3 \times 3$ matrix has $2^9 = 512$ possibilities, of which $168$ are invertible, a fraction of $0.328$. So a random square matrix is more likely singular than not, which surprises a reader used to the real numbers.

The same count handles any rank.

**Theorem P6.8.45 (the number of matrices of a given rank).** The number of $m \times n$ matrices over $\mathbb{F}_2$ of rank $r$ is
$$N(m, n, r) = \binom{n}{r}_2 \prod_{i=0}^{r-1} (2^m - 2^i).$$
So $\sum_{r} N(m, n, r) = 2^{mn}$.

Node: none · Lean: not yet stated

The idea is to choose the row space first, a subspace of dimension $r$ of $\mathbb{F}_2^n$, and then to count the lists of $m$ rows that span it.

*Proof.* A matrix of rank $r$ determines its row space $S$, of dimension $r$; there are $\binom{n}{r}_2$ choices for $S$ by Section 8.1. Fix $S$ with a basis $b_1, \dots, b_r$. A list of $m$ rows in $S$ is $A_j = \bigoplus_i c_{ij} b_i$ with a unique $r \times m$ matrix $C = (c_{ij})$ of coefficients, and the rows span $S$ if and only if the columns of $C$ span $\mathbb{F}_2^r$, which means that the column space of $C$ has dimension $r$, that is, by the corollary on rank and nullity, the rank of $C$ is $r$, and so its $r$ rows are independent in $\mathbb{F}_2^m$. The number of such $C$ is $\prod_{i=0}^{r-1} (2^m - 2^i)$, as in the proof of the number of subspaces. $\square$

**Example P6.8.46 ($3 \times 3$ matrices by rank).** The formula gives $N(3,3,0) = 1$, $N(3,3,1) = 7 \cdot 7 = 49$, $N(3,3,2) = 7 \cdot 7 \cdot 6 = 294$ and $N(3,3,3) = 1 \cdot 7 \cdot 6 \cdot 4 = 168$. The sum is $512$. The $49$ of rank one are the products of a nonzero column $u$ by a nonzero row $v$, with $7 \cdot 7 = 49$ distinct matrices, in agreement. Direct counts of all matrices over $\mathbb{F}_2$ with $m n \le 20$ agree with the formula for every rank.

**Corollary P6.8.47 (random square matrices).** A uniformly random $n \times n$ matrix over $\mathbb{F}_2$ is invertible with probability $p_n = \prod_{i=1}^{n} (1 - 2^{-i})$. The sequence $p_n$ decreases, and $p_n > 0.28$ for all $n$, with $p_n \to p_\infty = 0.288788\ldots$.

Node: none · Lean: not yet stated

*Proof.* Divide the number of invertible matrices by $2^{n^2}$ and factor $2^n$ out of each term: $\prod_{i=0}^{n-1}(2^n - 2^i)/2^{n^2} = \prod_{i=0}^{n-1} (1 - 2^{i - n}) = \prod_{j=1}^{n} (1 - 2^{-j})$. Each further factor is below $1$, so the sequence decreases. For the bound, $(1 - a)(1 - b) \ge 1 - a - b$ for $a, b \ge 0$ gives $\prod_{j=3}^{n} (1 - 2^{-j}) \ge 1 - \sum_{j \ge 3} 2^{-j} = 1 - \tfrac{1}{4}$, so $p_n \ge \tfrac12 \cdot \tfrac34 \cdot \tfrac34 = 0.28125$. The sequence is bounded below and decreasing, so it converges, and the numerical value of the limit is $0.2887880950\ldots$. $\square$

The first values are $p_1 = 0.5$, $p_2 = 0.375$, $p_3 = 0.328$, $p_4 = 0.308$, $p_5 = 0.298$, $p_6 = 0.2933$, $p_7 = 0.2911$, $p_8 = 0.2899$, and $p_{20} = 0.2887884$, $p_{40} = 0.28878809509$. So a random square system has a unique solution with probability about $29$ percent, whatever the size. Exercise 5 shows that most of the failures lose a single dimension.

**Proposition P6.8.48 (cost of solving and inverting).** Let the rows have $n$ bits and let $w$ be the word size. The solution of a system with $m$ equations by the algorithm needs at most $m \cdot \min(m, n) \lceil (n+1)/w \rceil$ word xors for the reduction to echelon form, and a further $\binom{r}{2} \lceil (n+1)/w \rceil$ for the reduced form. The inverse of an $n \times n$ matrix needs at most $n(n-1) \lceil 2n/w \rceil$ word xors.

Node: none · Lean: not yet stated

*Proof.* The first two bounds are the proposition on the cost of the xor basis of Section 8.1 with $n + 1$ bits per row. For the inverse the rows have $2n$ bits, and each of the $n$ pivots is added to at most $n - 1$ other rows, which is at most $n (n - 1)$ xors of whole rows, plus at most $n$ swaps. $\square$

For $n = 64$ and $w = 64$ this is at most $64 \cdot 63 \cdot 2 = 8064$ word xors for an inverse, where a general field would need about $n^3 = 262144$ field multiplications: the word does $w$ additions at once.

### Examples

**Example P6.8.49 (a system with several solutions).** Solve $x_3 \oplus x_2 \oplus x_0 = 1$, $x_2 \oplus x_1 = 1$, $x_3 \oplus x_1 \oplus x_0 = 0$ for the word $x = x_3 x_2 x_1 x_0$. The rows with the right side are $1101|1$, $0110|1$, $1011|0$. The third row is the sum of the first two, and so is its right side, $1 \oplus 1 = 0$, so the system is consistent and has rank $2$. The reduced form has the pivots $x_3$ and $x_2$ and says $x_3 = x_1 \oplus x_0$, $x_2 = 1 \oplus x_1$. The free unknowns $x_1, x_0$ give $2^{4-2} = 4$ solutions, the words $0100$, $1101$, $1010$ and $0011$ for $(x_1, x_0) = (0,0), (0,1), (1,0), (1,1)$.

**Example P6.8.50 (when the number of equations is the number of unknowns).** For a square invertible matrix the null space is $\{0\}$ and the unique solution of $Ax = b$ is $x = A^{-1} b$. For the $4 \times 4$ matrix inverted above and $b = 0110$, each coordinate of $x$ is the dot product of $b$ with a row of $A^{-1}$, taken from the leftmost coordinate: $0101 \cdot 0110 = 1$, $1111 \cdot 0110 = 0$, $1100 \cdot 0110 = 1$, $0111 \cdot 0110 = 0$. So $x = 1010$, and indeed the rows $0101$, $0111$, $1001$, $1111$ give $0, 1, 1, 0$ on $x = 1010$.

### Exercises

Exercises 1, 2 and 3 are hand runs of the algorithms of this section. Exercises 4, 5 and 6 test the counting theorems, and Exercise 6 asks for the rank counts by hand for $3 \times 3$ matrices. Exercises 7 and 8 are about structure, the rank of a product and the orthogonal complement, which behaves differently from the real case. Exercise 9 prices the inverse in word operations.

1. [M15] Solve the system $A_i \cdot x = b_i$ with the rows $1110$, $0111$, $1001$ and $b = (1, 0, 1)$ over $\mathbb{F}_2$: list all solutions. Then show that the same rows with $b = (1, 0, 0)$ give no solution, and name the combination of the equations that says $0 = 1$.
2. [M20] Let $A$ have the rows $10110$, $01101$, $11011$, $00111$. Find the rank, a basis of $\ker A$ and of the left null space. For $b = (1, 1, 0, 1)$ and $b = (1, 1, 1, 0)$ decide whether $Ax = b$ is solvable, and list the solutions when it is.
3. [M22] Find the inverse of the matrix with the rows $1101$, $0110$, $0011$, $1001$, verify it, and solve $Ax = 1001$.
4. [M20] Show that $GL_2(\mathbb{F}_2)$ is isomorphic to $S_3$: it has $6$ elements, and the action on the three nonzero vectors defines an injective homomorphism into $\operatorname{Sym}$ of those vectors.
5. [M25] Show that $N(n, n, n-1) = |GL_n(\mathbb{F}_2)| \cdot (2^n - 1)/2^{n-1}$, so that a random $n \times n$ matrix has rank $n - 1$ with probability $p_n (2^n - 1)/2^{n-1}$, which tends to $2 p_\infty \approx 0.5776$. Check the formula for $n = 1, 2, 3$.
6. [M20] Count the $3 \times 3$ matrices of each rank by the theorem, and find the $49$ matrices of rank $1$ by choosing a column and a row.
7. [M25] Prove that $\operatorname{rank}(AB) \le \min(\operatorname{rank} A, \operatorname{rank} B)$ and $\operatorname{rank}(AB) \ge \operatorname{rank} A + \operatorname{rank} B - n$ for an $m \times n$ matrix $A$ and an $n \times p$ matrix $B$.
8. [M25] Let $S$ be a subspace of $\mathbb{F}_2^n$ and $S^{\perp} = \{y : y \cdot s = 0 \ \forall s \in S\}$. Show $\dim S + \dim S^{\perp} = n$, and find all $n$ such that $\mathbb{F}_2^n = S \oplus S^{\perp}$, that is, $S \cap S^{\perp} = \{0\}$, for $S = \langle 11\dots1 \rangle$, the span of the all-ones word.
9. [M20] Find the bound of the proposition on the cost of an inverse for $n = 128$, $w = 64$, and for $n = 100$, $w = 32$.

### Lean

Mathlib has rank and nullity as `LinearMap.finrank_range_add_finrank_ker`, the equality of row rank and column rank over a field as `Matrix.rank_transpose`, and the number of invertible matrices over a finite field as `Matrix.card_GL_field`, which is the product of this section with $q = |\mathbb{F}|$. Mathlib states these for every field and proves them by linear algebra with bases. The proofs here count elements of $\mathbb{F}_2^n$ instead, which is special to finite fields. The elimination and its cost are not in the project.

Lean: no statement in the project (not yet stated).

### Notes and history

The elimination of this section is the method of Gauss and Jordan, specialized to a field in which an addition costs one xor. The count of the matrices of a given rank over a finite field is classical, and the constant $0.2887880950\ldots$ is the probability that a large random matrix over $\mathbb{F}_2$ is invertible; it is the value at $t = 1/2$ of Euler's product $\prod_{i \ge 1} (1 - t^{i})$, and over a field of $q$ elements the same limit is its value at $t = 1/q$. TAOCP Section 4.6.2 uses the null space of a matrix over $\mathbb{F}_2$ to factor polynomials, which is the subject of Section 8.3. `Sho09` treats the same material for an arbitrary field in the chapter that is read with this section.
