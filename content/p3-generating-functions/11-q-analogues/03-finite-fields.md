---
title: Subspaces over a finite field
sources: [GKP94, Knu97]
reads_with: [GKP94:5.1]
requires: [P2.7, P3.1, P6.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Subspaces over a finite field

### Statement

In the first two sections $q$ was a variable. Let it now be a prime power and let $\mathbb{F}_q$ be the field with $q$ elements, which exists for each prime power (P6 Chapter 7). The space $\mathbb{F}_q^n$ of $n$-tuples is a vector space of dimension $n$ with $q^n$ vectors, a subspace of dimension $k$ has $q^k$ vectors, and $k$ independent vectors in a space of dimension $k$ form a basis. These are the facts of linear algebra that the section uses. The question is how many subspaces of dimension $k$ there are. For $k = 1$ the answer is easy to find: each of the $q^n - 1$ nonzero vectors spans a line, and a line contains $q - 1$ nonzero vectors, so there are $\frac{q^n-1}{q-1} = [n]_q$ lines. The general answer is a $q$-binomial coefficient, now with $q$ a number.

**Theorem P3.11.36 (the number of subspaces).** Let $q$ be a prime power and $0 \le k \le n$. The number of subspaces of dimension $k$ of $\mathbb{F}_q^n$ is the value of the $q$-binomial coefficient,
$$\binom nk_q = \frac{(q^n - 1)(q^{n-1}-1)\cdots(q^{n-k+1}-1)}{(q^k-1)(q^{k-1}-1)\cdots(q-1)}.$$

Lean: no statement in the project (not yet stated). Mathlib has the count of linearly independent tuples, `card_linearIndependent`, which is the first step of the proof below.

**Example P3.11.37.** The plane $\mathbb{F}_q^2$ has $[2]_q = q + 1$ lines. For $q = 2$ these are the three lines spanned by $(1,0)$, $(0,1)$ and $(1,1)$, and for $q = 5$ there are six.

**Example P3.11.38.** In $\mathbb{F}_2^4$ the theorem gives $\binom42_2 = \frac{15 \cdot 7}{3 \cdot 1} = 35$ planes. The polynomial $1 + q + 2q^2 + q^3 + q^4$ at $q = 2$ gives $1 + 2 + 8 + 8 + 16 = 35$ as well, and the two ways to evaluate agree because they are one rational function.

The count by independent vectors does not say what the coefficients of the polynomial mean. The second description does: it splits the subspaces by the shape of their echelon form, and the number of subspaces of each shape is a power of $q$.

**Definition P3.11.39 (reduced echelon form).** A $k \times n$ matrix over a field is in *reduced echelon form* if each row has a leading entry equal to $1$, the leading entry of row $i$ is in a column $p_i$ with $p_1 < p_2 < \cdots < p_k$, and the column $p_i$ has $0$ in every other row. The columns $p_1, \dots, p_k$ are the *pivot columns*, and the *pivot word* of the matrix is the binary word of length $n$ with a one in each pivot column and a zero elsewhere.

Lean: no statement in the project (not yet stated).

**Example P3.11.40.** Over $\mathbb{F}_3$ the matrix $\begin{pmatrix}0&1&2&0&1\\0&0&0&1&2\end{pmatrix}$ is in reduced echelon form with pivot columns $2$ and $4$, and its pivot word is $01010$.

**Example P3.11.41.** The matrix $\begin{pmatrix}1&1&0\\0&0&1\end{pmatrix}$ is in reduced echelon form with the pivot word $101$, and $\begin{pmatrix}1&1&1\\0&0&1\end{pmatrix}$ is not, because column $3$ is a pivot column and its first entry is not $0$.

Every subspace $W$ of $\mathbb{F}_q^n$ of dimension $k$ has exactly one basis that, written as the rows of a matrix, is in reduced echelon form. Existence is Gaussian elimination applied to any basis of $W$: the row operations keep the row space and the rank, so they end with $k$ nonzero rows in reduced echelon form that span $W$. For uniqueness, call $c$ a leading column of $W$ if some nonzero vector of $W$ has its first nonzero entry in column $c$. Let $R$ be any reduced echelon basis of $W$, with pivot columns $p_1 < \cdots < p_k$. A nonzero vector $v = \sum_i c_i r_i$ of $W$, with $i_0$ the least index with $c_{i_0} \ne 0$, has entry $c_{i_0}$ in column $p_{i_0}$ and entry $0$ before it, since rows $i \ge i_0$ vanish before $p_{i_0}$ and the other rows have coefficient $0$; so its leading column is $p_{i_0}$. Hence the leading columns of $W$ are exactly $p_1, \dots, p_k$, and they depend only on $W$. Now two reduced echelon bases of $W$ have the same pivot columns, and their rows $i$ both lie in $W$, with entry $1$ in column $p_i$ and $0$ in the other pivot columns. Their difference is a vector of $W$ that is $0$ in every leading column, so it is $0$, since a nonzero vector of $W$ is nonzero in its own leading column. So the two bases agree, and the pivot word of a subspace is well defined.

**Theorem P3.11.42 (subspaces by echelon form).** Let $w$ be a binary word of length $n$ with $k$ ones. The number of $k$-dimensional subspaces of $\mathbb{F}_q^n$ with pivot word $w$ is $q^{\operatorname{inv}(w)}$.

Lean: no statement in the project (not yet stated).

So the polynomial of Section 11.1 is not only a formal device: its exponents are the logarithms to base $q$ of the sizes of the classes into which the echelon form divides the subspaces, and the theorem on the inversions of words, evaluated at a prime power, becomes the count of subspaces a second time.

**Example P3.11.43.** For $n = 4$, $k = 2$ the six pivot words and the sizes of the classes are in the table.

| pivot word | 0011 | 0101 | 0110 | 1001 | 1010 | 1100 |
|---|---|---|---|---|---|---|
| $\operatorname{inv}$ | 0 | 1 | 2 | 2 | 3 | 4 |
| matrices | 1 | $q$ | $q^2$ | $q^2$ | $q^3$ | $q^4$ |

The word $1100$ gives the matrices $\begin{pmatrix}1&0&a&b\\0&1&c&d\end{pmatrix}$, with four free entries, and the word $0011$ gives the single matrix with the rows $(0,0,1,0)$ and $(0,0,0,1)$.

**Example P3.11.44.** For $q = 3$ the six classes have $1, 3, 9, 9, 27, 81$ members, and the total is $130 = \binom42_3$.

Two further counts follow from the theorem on subspaces. Taking all $n$ vectors, an invertible matrix is a basis of the whole space; and a chain of subspaces, one of each dimension, is a complete flag.

**Theorem P3.11.45 (invertible matrices and flags).** For a prime power $q$ and $n \ge 1$:

1. The number of invertible $n \times n$ matrices over $\mathbb{F}_q$ is $\prod_{i=0}^{n-1}(q^n - q^i) = (q-1)^n q^{\binom n2}[n]_q!$.
2. The number of complete flags $0 = V_0 \subset V_1 \subset \cdots \subset V_n = \mathbb{F}_q^n$ with $\dim V_i = i$ is $[n]_q!$.

Lean: `Matrix.card_GL_field` (proved in Mathlib) for the first count in the form $\prod_i (q^n - q^i)$. The second count is not stated in the project (not yet stated).

At $q = 1$ the second count is $n!$, the number of permutations. By the corollary on the inversions of permutations the number of complete flags $[n]_q!$ is also $\sum_\pi q^{\operatorname{inv}(\pi)}$, a sum over the permutations.

**Example P3.11.46.** For $q = 2$ and $n = 3$: $|\mathrm{GL}_3(\mathbb{F}_2)| = (8-1)(8-2)(8-4) = 168$, and $(q-1)^3q^3[3]_q! = 1 \cdot 8 \cdot (1 \cdot 3 \cdot 7) = 168$. There are $[3]_2! = 21$ flags, which is the $7$ lines times the $3$ planes through each line.

**Example P3.11.47.** For $q = 3$ and $n = 2$ there are $(9-1)(9-3) = 48$ invertible matrices, and $4$ flags (a flag in the plane is a line, and there are $[2]_3 = 4$ lines). Each line is the span of $2$ nonzero vectors, and a second vector off the line can be chosen in $q^2 - q = 6$ ways, so a line carries $2 \cdot 6 = 12$ bases, and $4 \cdot 12 = 48$.

### Proof

Both counts of subspaces count the same objects in different ways. The first counts ordered bases, and the second counts matrices in echelon form.

*Proof of the theorem on the number of subspaces.* The first step is to count the ordered lists $(v_1, \dots, v_j)$ of linearly independent vectors in a space $V$ of dimension $d$ over $\mathbb{F}_q$. Choose the vectors one after another. When $v_1, \dots, v_i$ are chosen and independent, their span has dimension $i$, so $q^i$ vectors, and $v_{i+1}$ extends the list to an independent one exactly when it is outside the span. So there are $q^d - q^i$ choices, and the number of lists is $\prod_{i=0}^{j-1}(q^d - q^i)$.

Now count the pairs $(W, (v_1, \dots, v_k))$ in which $W$ is a $k$-dimensional subspace of $\mathbb{F}_q^n$ and the list is a basis of $W$ in an order. Let $N$ be the number of subspaces. Each $W$ is a space of dimension $k$, so it has $\prod_{i=0}^{k-1}(q^k - q^i)$ ordered bases, and the number of pairs is $N\prod_{i=0}^{k-1}(q^k - q^i)$. On the other hand each independent list of length $k$ in $\mathbb{F}_q^n$ is an ordered basis of exactly one subspace, its span, so the number of pairs is also $\prod_{i=0}^{k-1}(q^n - q^i)$. Hence
$$N = \prod_{i=0}^{k-1}\frac{q^n - q^i}{q^k - q^i} = \prod_{i=0}^{k-1}\frac{q^{n-i} - 1}{q^{k-i} - 1},$$
after dividing the numerator and the denominator of each factor by $q^i$. The numerators $q^{n-i} - 1$ for $i = 0, \dots, k-1$ are $q^n - 1, \dots, q^{n-k+1}-1$ and the denominators are $q^k-1, \dots, q - 1$. Writing $q^j - 1 = -(1 - q^j)$ in each of the $k$ numerators and denominators does not change the quotient, and the result is the definition of $\binom nk_q$ in Definition P2.7.68. For $k > n$ the same product has the factor $q^n - q^n = 0$ and the count is $0$. $\square$

The echelon count gives the number of subspaces a second time and explains the exponents.

*Proof of the theorem on subspaces by echelon form.* By the uniqueness of the reduced echelon form, the subspaces with pivot word $w$ correspond one to one to the $k \times n$ matrices in reduced echelon form with pivot columns $p_1 < \cdots < p_k$, the positions of the ones of $w$. Count these matrices row by row. Row $i$ has entry $0$ in columns before $p_i$, entry $1$ in column $p_i$, entry $0$ in the other pivot columns, and an arbitrary entry in each remaining column. The remaining columns are the columns $c > p_i$ that are not pivot columns: of the $n - p_i$ columns after $p_i$, exactly $k - i$ are pivot columns (those of the later rows). So row $i$ has $n - p_i - (k - i)$ free entries, each of which takes $q$ values, and the number of matrices is $q^{\sum_i (n - p_i - k + i)}$. In the word $w$ the $i$th one has $n - p_i$ letters to its right, of which $k - i$ are ones, so it has $n - p_i - (k-i)$ zeros to its right, and the sum is $\operatorname{inv}(w)$, since an inversion is a one followed by a zero. $\square$

Summing the theorem over the $\binom nk$ pivot words gives the number of $k$-dimensional subspaces as $\sum_w q^{\operatorname{inv}(w)}$, which is $\binom nk_q$ by Theorem P3.11.7 with $q$ a prime power; this is the second proof of the count.

*Proof of the theorem on invertible matrices and flags.* An $n \times n$ matrix is invertible exactly when its rows are linearly independent, so the first count is the number of ordered independent lists of length $n$ in $\mathbb{F}_q^n$, which is $\prod_{i=0}^{n-1}(q^n - q^i)$ by the first step of the previous proof. Since $q^n - q^i = q^i(q^{n-i} - 1)$ and $\sum_{i=0}^{n-1} i = \binom n2$, the product is $q^{\binom n2}\prod_{j=1}^{n}(q^j - 1) = q^{\binom n2}(q-1)^n\prod_{j=1}^n[j]_q$, which is the second form.

For the flags, induct on $n$; for $n = 1$ there is one flag and $[1]_q! = 1$. A flag is a hyperplane $V_{n-1}$ together with a flag $V_1 \subset \cdots \subset V_{n-1}$ of subspaces of $V_{n-1}$. By the theorem on the number of subspaces there are $\binom{n}{n-1}_q = [n]_q$ hyperplanes. The hyperplane is a space of dimension $n - 1$, isomorphic to $\mathbb{F}_q^{n-1}$, so it has $[n-1]_q!$ flags by the induction hypothesis, and the total is $[n]_q[n-1]_q! = [n]_q!$. $\square$

### Examples

**Example P3.11.48 (the classes of $\mathbb{F}_3^3$).** For $n = 3$ and $k = 1$ the pivot words $001$, $010$, $100$ have $\operatorname{inv} = 0, 1, 2$, so the lines have $1$, $3$ and $9$ representatives, $13$ in all. Written out: the line spanned by $(0,0,1)$, the three lines $(0,1,a)$ and the nine lines $(1,a,b)$. By duality the same number $13 = \binom32_3$ counts the planes, and the number of subspaces of all dimensions is $1 + 13 + 13 + 1 = 28$.

**Example P3.11.49 (the planes of $\mathbb{F}_2^4$).** The $35$ planes split as $1 + 2 + 4 + 4 + 8 + 16$ over the six classes of the table. The word $0110$ has the pivot columns $2$ and $3$, so its matrices are $\begin{pmatrix}0&1&0&a\\0&0&1&b\end{pmatrix}$ with the free entries $a$ and $b$ in column $4$, which gives $q^2 = 4$ matrices, in agreement with $\operatorname{inv}(0110) = 2$.

**Example P3.11.50 (the Galois numbers).** The number of all subspaces of $\mathbb{F}_2^n$ is $G_n = \sum_k\binom nk_2$, and it takes the values $1, 2, 5, 16, 67, 374, 2825$ for $n = 0, \dots, 6$. The count $67$ for $n = 4$ is $1 + 15 + 35 + 15 + 1$, with the entries $15$ and $35$ from the theorem.

### Exercises

1. [10] How many lines and how many planes does $\mathbb{F}_5^3$ have?
2. [M15] Find the number of invertible $3 \times 3$ matrices over $\mathbb{F}_3$ in the two forms of the theorem.
3. [M20] Write $\binom42_q$ as a polynomial from the table of pivot words and find the number of planes of $\mathbb{F}_3^4$.
4. [M25] Count the pairs $V \subset W$ of subspaces of $\mathbb{F}_q^n$ with $\dim V = j$ and $\dim W = k$ in two ways, and deduce $\binom nk_q\binom kj_q = \binom nj_q\binom{n-j}{k-j}_q$ for prime powers $q$. (The subspaces of $\mathbb{F}_q^n$ that contain $V$ correspond to the subspaces of the quotient $\mathbb{F}_q^n/V$, which has dimension $n - j$.)
5. [M25] Prove that the number of $m \times n$ matrices of rank $r$ over $\mathbb{F}_q$ is $\binom nr_q\prod_{i=0}^{r-1}(q^m - q^i)$, and check that the numbers for $m = 2$, $n = 3$, $q = 2$ add up to $2^6$.
6. [M25] Let $U \subset \mathbb{F}_q^n$ be the subspace of vectors with first $k$ entries $0$. Show that the number of $k$-dimensional subspaces $W$ with $W \cap U = 0$ is $q^{k(n-k)}$, and say which pivot word these subspaces have.
7. [M28] Let $G_n(q) = \sum_k\binom nk_q$. Prove $G_{n+1} = 2G_n + (q^n - 1)G_{n-1}$ for $n \ge 1$, and compute $G_2, \dots, G_5$ at $q = 2$.
8. [M28] Prove the $q$-Vandermonde identity $\binom{m+n}{k}_q = \sum_j q^{(k-j)(m-j)}\binom n{k-j}_q\binom mj_q$ for prime powers $q$, by counting the $k$-dimensional subspaces $W$ of $\mathbb{F}_q^{n} \oplus \mathbb{F}_q^{m}$ according to the dimension $j$ of $W \cap (0 \oplus \mathbb{F}_q^m)$.

### Lean

Mathlib has the two counts that come from the first step of the proof: the number of linearly independent tuples in a finite-dimensional space over a finite field (`card_linearIndependent`) and the order of the general linear group (`Matrix.card_GL_field`). It does not count the subspaces of a given dimension, and the project has no statement about subspaces, echelon forms or flags. So the formal version of the theorem on the number of subspaces would divide the count of independent tuples by the number of bases of a subspace, as the proof here does, and it would need the correspondence between subspaces and their ordered bases, which is not in Mathlib in this form. The echelon-form theorem needs the uniqueness of the reduced echelon form, which is also not stated there.

### Notes and history

The count of subspaces by independent vectors is classical and belongs to the nineteenth century, in the work on the order of the linear groups over finite fields. The echelon-form count is the counting form of the Schubert cells of a Grassmannian, and over the complex numbers the same cells give a decomposition whose cell dimensions are, in the same way, the numbers of inversions. This is why a $q$-binomial coefficient is the Poincare polynomial of a Grassmannian with $q$ replaced by the square of a variable, and why $[n]_q!$ is the same for the flag variety. A flag is determined up to the action of the Borel subgroup by a permutation, and the number of flags in the class of the permutation $\pi$ is $q^{\operatorname{inv}(\pi)}$; summing over the permutations gives $[n]_q!$ a second time. The statement is the same as the corollary on the inversions of permutations of Section 11.1, with the count of flags on one side.

The numbers $G_n(q)$ of Exercise 7 are called the Galois numbers. Many identities of the theory of the $q$-binomial coefficients have a proof by counting subspaces, as the two proofs above and Exercise 8 show; the proofs by words and by subspaces are two models of the same identity, and one often finds one of the two easier. The expression "the field with one element" refers to the observation that the formulas of this section become the formulas for finite sets at $q = 1$: a subspace becomes a subset, a flag becomes a permutation, and $\binom nk_q$ becomes $\binom nk$.
