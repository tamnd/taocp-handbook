---
title: Stirling inversion and identities
sources: [GKP94, Knu97]
reads_with: [GKP94:6.1]
requires: [P1, P2.6, P2.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Stirling inversion and identities

### Statement

The two kinds of Stirling numbers change between the same two bases in opposite directions, so the two matrices must be inverse to each other. That is the orthogonality of the first theorem below, and it yields an inversion formula in the way that the orthogonality of binomial coefficients did in Section 7.2. With inversion in hand the section ties the Stirling numbers to the binomial coefficients, shows that ${n \brace n-m}$ and ${n \brack n-m}$ are polynomials in $n$, and extends both kinds to negative arguments, where each turns into the other.

**Theorem P2.8.26 (orthogonality of the Stirling numbers).** For all integers $n \ge 0$ and $m \ge 0$,
$$\sum_k {n \brack k}{k \brace m}(-1)^{n-k} = [m = n], \qquad \sum_k {n \brace k}{k \brack m}(-1)^{n-k} = [m = n].$$

Lean: not in Mathlib.

*Proof.* Going from one basis to the other and back must return the start, so substitute one change of basis into the other and compare coefficients. Put the expansion of Section 8.2 into the expansion of Section 8.1:
$$x^n = \sum_k {n \brace k}x^{\underline{k}} = \sum_k {n \brace k}\sum_m {k \brack m}(-1)^{k-m}x^m = \sum_m \Bigl(\sum_k {n \brace k}{k \brack m}(-1)^{k-m}\Bigr)x^m.$$
Two polynomials that agree for all real $x$ have the same coefficients, so the inner sum is $[m = n]$. The terms with $k$ outside $m \le k \le n$ are zero. If $m = n$ the signs $(-1)^{k-m}$ and $(-1)^{n-k}$ agree, and if $m \ne n$ both sums are zero, so the sign may be written $(-1)^{n-k}$. For the first identity, put the expansion of Section 8.1 into that of Section 8.2 in the same way:
$$x^{\underline{n}} = \sum_k {n \brack k}(-1)^{n-k}\sum_m {k \brace m}x^{\underline{m}}.$$
The falling powers $x^{\underline{0}}, x^{\underline{1}}, \dots$ have the distinct degrees $0, 1, \dots$, so a polynomial has only one expansion in them, and the coefficient of $x^{\underline{m}}$ is $[m = n]$. $\square$

Orthogonality of the matrices is the same as an inversion formula for sequences.

**Theorem P2.8.27 (Stirling inversion).** Let $f$ and $g$ be sequences indexed by the nonnegative integers. Then $g(n) = \sum_k {n \brace k}f(k)$ for every $n \ge 0$ if and only if $f(n) = \sum_k {n \brack k}(-1)^{n-k}g(k)$ for every $n \ge 0$.

Lean: not in Mathlib.

*Proof.* Substitute the first relation into the second and let orthogonality collapse the sum. Assume the first equations. Then
$$\sum_k {n \brack k}(-1)^{n-k}g(k) = \sum_j f(j)\sum_k {n \brack k}{k \brace j}(-1)^{n-k} = \sum_j f(j)[j = n] = f(n),$$
by the first orthogonality relation; the sums are finite, so they may change places. The converse is the same computation with the second relation. $\square$

Next come sums that connect the Stirling numbers with binomial coefficients, which one expects because a partition or a permutation can be built from a chosen subset.

**Theorem P2.8.28 (Stirling and binomial).** For all integers $n \ge 0$ and $m \ge 0$,
$${n+1 \brace m+1} = \sum_k \binom{n}{k}{k \brace m}, \qquad {n+1 \brack m+1} = \sum_k {n \brack k}\binom{k}{m}.$$

Lean: not in Mathlib.

*Proof.* The first identity is a count that sorts partitions by what is left outside the block of $n+1$, and the second uses rising powers. For the first identity, take a partition of $\{1, \dots, n+1\}$ into $m + 1$ blocks, and let $K$ be the set of elements that are not in the block of $n + 1$. Then $K$ is a subset of $\{1, \dots, n\}$, and the other $m$ blocks are a partition of $K$. Conversely, a subset $K$ and a partition of $K$ into $m$ blocks give one such partition, with the block $\{1, \dots, n+1\} \setminus K$. There are $\binom{n}{k}$ subsets with $k$ elements. For the second identity, use the rising powers:
$$x^{\overline{n+1}} = x\,(x+1)^{\overline{n}} = x\sum_k {n \brack k}(x+1)^k = \sum_k {n \brack k}\sum_m \binom{k}{m}x^{m+1}.$$
The coefficient of $x^{m+1}$ on the left is ${n+1 \brack m+1}$ by Section 8.2. $\square$

**Corollary P2.8.29 (the inverse forms).** For all integers $n \ge 0$ and $m \ge 0$,
$${n \brace m} = \sum_k \binom{n}{k}{k+1 \brace m+1}(-1)^{n-k}, \qquad {n \brack m} = \sum_k {n+1 \brack k+1}\binom{k}{m}(-1)^{k-m}.$$

Lean: not in Mathlib.

*Proof.* The first form is a binomial inversion, and the second is orthogonality of binomial coefficients applied to the second sum. For the first identity, fix $m$; the theorem says that $g(n) = {n+1 \brace m+1}$ is the binomial transform of $f(k) = {k \brace m}$. Binomial inversion (Section 7.2) gives the claim. For the second, fix $n$ and let $a_j = {n \brack j}$ and $b_k = {n+1 \brack k+1}$, so that $b_k = \sum_j a_j\binom{j}{k}$. Then
$$\sum_k b_k\binom{k}{m}(-1)^{k-m} = \sum_j a_j\sum_k \binom{j}{k}\binom{k}{m}(-1)^{k-m} = \sum_j a_j(-1)^{j-m}[j = m] = a_m,$$
by the orthogonality of binomial coefficients (Section 7.2), since $(-1)^{k-m} = (-1)^{j-m}(-1)^{j-k}$. $\square$

A sum with both kinds combines the two ideas.

**Theorem P2.8.30 (a mixed sum).** For all integers $n \ge 0$ and $m \ge 0$,
$$\sum_k {n+1 \brace k+1}{k \brack m}(-1)^{k-m} = \binom{n}{m}.$$

Lean: not in Mathlib.

*Proof.* Replace the second-kind number by its binomial form, so that orthogonality applies. Expand ${n+1 \brace k+1}$ by the theorem on Stirling and binomial, and change the order of the finite sums:
$$\sum_k \sum_j \binom{n}{j}{j \brace k}{k \brack m}(-1)^{k-m} = \sum_j \binom{n}{j}\sum_k {j \brace k}{k \brack m}(-1)^{k-m} = \sum_j \binom{n}{j}[j = m].$$
The inner sum is the second orthogonality relation, with the sign $(-1)^{k-m}$ in place of $(-1)^{j-k}$; as in its proof, the two signs agree when the sum is not zero. $\square$

Repeated use of the recurrences gives sums along a column.

**Theorem P2.8.31 (sums along a column).** For all integers $n \ge 0$ and $m \ge 0$,
$${n+1 \brack m+1} = \sum_{k=0}^{n}{k \brack m}\frac{n!}{k!}, \qquad {n+1 \brace m+1} = \sum_{k=0}^{n}{k \brace m}(m+1)^{n-k}.$$

Lean: not in Mathlib.

*Proof.* Each recurrence peels off one term of the sum, so induction on $n$ works. For $n = 0$ the left sides are ${1 \brack m+1} = {1 \brace m+1} = [m = 0]$, and the right sides are ${0 \brack m} = {0 \brace m} = [m = 0]$. For $n \ge 1$ the recurrence of Section 8.2 and the hypothesis for $n - 1$ give
$${n+1 \brack m+1} = {n \brack m} + n{n \brack m+1} = {n \brack m} + n\sum_{k=0}^{n-1}{k \brack m}\frac{(n-1)!}{k!} = \sum_{k=0}^{n}{k \brack m}\frac{n!}{k!}.$$
In the same way the recurrence of Section 8.1 gives ${n+1 \brace m+1} = {n \brace m} + (m+1){n \brace m+1}$, and the factor $m + 1$ raises each power $(m+1)^{n-1-k}$ to $(m+1)^{n-k}$. $\square$

A different question is how ${n \brace n-m}$ depends on $n$ when $m$ is fixed. The number of blocks is then only $m$ short of the maximum, so most elements stand alone, and at most $2m$ elements can be in blocks of size at least two. This makes the dependence polynomial.

**Theorem P2.8.32 (polynomials of degree 2m).** Let $m \ge 0$ be an integer. Let $c_{m,j}$ be the number of partitions of a $j$-element set into $j - m$ blocks with no block of one element, and let $d_{m,j}$ be the number of permutations of a $j$-element set with $j - m$ cycles and no fixed point. Then for every integer $n \ge 0$,
$${n \brace n-m} = \sum_{j=0}^{2m} c_{m,j}\binom{n}{j}, \qquad {n \brack n-m} = \sum_{j=0}^{2m} d_{m,j}\binom{n}{j}.$$
So ${n \brace n-m}$ and ${n \brack n-m}$ are polynomials in $n$ of degree $2m$, with the leading coefficient $\frac{1}{2^m m!}$. In particular
$${n \brace n-2} = \binom{n+1}{4} + 2\binom{n}{4}, \qquad {n \brack n-2} = \binom{n}{4} + 2\binom{n+1}{4}.$$

Lean: not in Mathlib.

*Proof.* The idea is to choose the set $J$ of elements that are not alone, and to count what is on $J$ separately. Take a partition of $\{1, \dots, n\}$ into $n - m$ blocks, and let $J$ be the union of its blocks with at least two elements, with $|J| = j$. The blocks inside $J$ are a partition of $J$ into $(n - m) - (n - j) = j - m$ blocks with no block of one element, and the elements outside $J$ are blocks of one element. Conversely, a set $J$ and such a partition of $J$ give one partition of $\{1, \dots, n\}$ into $n - m$ blocks. So ${n \brace n-m} = \sum_j \binom{n}{j}c_{m,j}$. Each of the $j - m$ blocks inside $J$ has at least two elements, so $j \ge 2(j - m)$, that is, $j \le 2m$. For $j = 2m$ all blocks have two elements, and $c_{m,2m} = \frac{(2m)!}{2^m m!}$: order the $2m$ elements in a row and pair them in order, and each partition into pairs arises from $2^m m!$ rows. Since $\binom{n}{2m}$ has the leading coefficient $\frac{1}{(2m)!}$, the polynomial has the leading coefficient $\frac{1}{2^m m!}$. The same argument with cycles and fixed points gives the second formula; for $j = 2m$ all cycles have two elements, so $d_{m,2m} = c_{m,2m}$.

For $m = 2$ the set $J$ has $j = 3$ or $j = 4$ elements. For $j = 3$ the partition of $J$ is one block of three, so $c_{2,3} = 1$; for $j = 4$ it is two blocks of two, so $c_{2,4} = 3$. So ${n \brace n-2} = \binom{n}{3} + 3\binom{n}{4}$. For cycles, a cycle of three elements can be written in $2$ ways and two cycles of two in $3$ ways, so ${n \brack n-2} = 2\binom{n}{3} + 3\binom{n}{4}$. The addition formula $\binom{n+1}{4} = \binom{n}{4} + \binom{n}{3}$ turns these into the forms of the theorem. $\square$

**Remark P2.8.33 (a sum with both kinds).** For integers $n \ge m \ge 0$ there is also the identity
$$\sum_k \binom{m-n}{m+k}\binom{m+n}{n+k}{m+k \brace k} = {n \brack n-m},$$
and the same identity with ${m+k \brack k}$ on the left and ${n \brace n-m}$ on the right. It expresses ${n \brack n-m}$ by the numbers ${m+k \brace k}$ of the theorem on polynomials. Its proof needs more of the theory of these polynomials than this chapter gives, and Exercise 4 checks the case $m = 1$.

Both recurrences can be run backward into negative arguments, and there the two kinds trade places: each becomes the other with its arguments negated and exchanged. The definition below takes this as its rule, and the theorem after it shows that the recurrences still hold.

**Definition P2.8.34 (extended Stirling numbers).** For all integers $n$ and $k$, define ${n \brace k}$ and ${n \brack k}$ as follows. For $n \ge 0$ and $k \ge 0$ they are the numbers of Sections 8.1 and 8.2. For $n \le 0$ and $k \le 0$ let ${n \brace k} = {-k \brack -n}$ and ${n \brack k} = {-k \brace -n}$. In all other cases both are $0$. At $n = k = 0$ the two rules give the same value $1$, and on the rest of the axes they give $0$.

**Example P2.8.35.** Reading the definition off, it gives ${-1 \brace -1} = {1 \brack 1} = 1$, ${-1 \brace -3} = {3 \brack 1} = 2$ and ${-2 \brace -4} = {4 \brack 2} = 11$. In the other direction, ${-2 \brack -4} = {4 \brace 2} = 7$.

**Example P2.8.36.** The values of ${n \brace k}$ for $-4 \le n \le -1$ and $-5 \le k \le -1$ form the table of ${n \brack k}$ of Section 8.2, reflected, so the second kind at negative arguments is the first kind turned around:
$$\begin{array}{c|ccccc} n & k=-1 & -2 & -3 & -4 & -5 \\ \hline -1 & 1 & 1 & 2 & 6 & 24 \\ -2 & 0 & 1 & 3 & 11 & 50 \\ -3 & 0 & 0 & 1 & 6 & 35 \\ -4 & 0 & 0 & 0 & 1 & 10 \end{array}$$

**Theorem P2.8.37 (extension and duality).** The extended numbers satisfy the recurrences
$${n \brace k} = k{n-1 \brace k} + {n-1 \brace k-1}, \qquad {n \brack k} = (n-1){n-1 \brack k} + {n-1 \brack k-1}$$
for all integers $n$ and $k$. They are the only functions on pairs of integers that satisfy these recurrences for all $n$ and $k$ together with the conditions ${0 \brace k} = {0 \brack k} = [k = 0]$ and ${n \brace 0} = {n \brack 0} = [n = 0]$. For all integers $n$ and $m$,
$${n \brace m} = {-m \brack -n}.$$

Lean: not in Mathlib.

*Proof.* The duality is the definition: for $n, m \ge 0$ it is the rule for ${-m \brack -n}$ with nonpositive arguments, for $n, m \le 0$ it is the rule for ${n \brace m}$, and in the other cases both sides are $0$.

For the recurrence of ${n \brace k}$, consider four cases. If $n \ge 1$ and $k \ge 1$, all three terms have nonnegative arguments, and this is Section 8.1. If $n \le 0$ and $k \le 0$, put $a = -k$ and $b = -n$; the three terms are ${a \brack b}$, ${a \brack b+1}$ and ${a+1 \brack b+1}$, and the recurrence reads ${a+1 \brack b+1} = a{a \brack b+1} + {a \brack b}$, which is Section 8.2. If $n \ge 1$ and $k \le 0$, the left side is $0$, and each term on the right is $0$: a term with first argument $n - 1 \ge 0$ and second argument $k$ or $k - 1$ can be nonzero only at $(0, 0)$, and $(n - 1, k - 1) \ne (0, 0)$, while the term $k{n-1 \brace k}$ at $(0, 0)$ has the factor $k = 0$. If $n \le 0$ and $k \ge 1$, the left side is $0$; the terms on the right have the first argument $n - 1 < 0$, and they can be nonzero only if the second argument is $\le 0$, that is, only the term ${n-1 \brace 0}$ for $k = 1$; it is ${0 \brack 1-n} = 0$ since $1 - n \ge 1$. The recurrence of ${n \brack k}$ follows in the same way, with the roles of the two kinds exchanged. The conditions on the axes hold by the definition.

For the uniqueness, the idea is that the difference of two solutions vanishes row by row. Let $D$ be the difference of two solutions of the recurrence of the second kind with the same conditions. Then $D$ satisfies the recurrence and is $0$ on both axes. For $n \ge 1$, the recurrence gives row $n$ of $D$ from row $n - 1$, so $D = 0$ on the rows $n \ge 0$. Assume that row $n \le 0$ of $D$ is zero. The recurrence at $(n, k+1)$ gives $(k+1)D(n-1, k+1) + D(n-1, k) = 0$ for every $k$. From $D(n-1, 0) = 0$ this gives $D(n-1, k) = 0$ for $k \ge 1$ step by step upward, and, with $k = -1$, $D(n-1, -1) = 0$; then $D(n-1, k) = -(k+1)D(n-1, k+1) = 0$ for $k \le -2$ step by step downward. So row $n - 1$ is zero. For the first kind the same argument uses $(n-1)D(n-1, k) + D(n-1, k-1) = 0$ with $n - 1 \ne 0$. $\square$

**Remark P2.8.38 (real upper arguments).** The polynomial dependence on $n$ allows real arguments. By the theorem on polynomials of degree $2m$, the numbers ${n \brace n-m}$ and ${n \brack n-m}$ are values of polynomials in $n$, so they have a meaning for every real $n$. TAOCP uses this to define ${r \brace r-m}$ and ${r \brack r-m}$ for real $r$, and to write them as sums of binomial coefficients with $r$ in the upper index. GKP94 Section 6.2 writes the same polynomials as sums with the second order Eulerian numbers.

### Proof

Orthogonality comes from the two changes of basis: going from powers to falling powers and back is the identity, so the two matrices of Stirling numbers, with signs, are inverse. Inversion then follows as in Section 7.2. The sums with binomial coefficients have one counting proof and one proof with rising powers, their inverse forms follow from binomial inversion, and the mixed sum combines both. The sums along a column unfold the recurrence. The polynomial theorem sorts partitions and permutations by the elements that are not alone. The extension to negative arguments is a definition followed by a check of four cases, so the duality is a property of the definition, and the uniqueness shows that no other extension satisfies the same recurrences.

### Examples

**Example P2.8.39.** The first relation with $n = 3$ and $m = 1$ has the terms $k = 1, 2, 3$: ${3 \brack 1}{1 \brace 1} - {3 \brack 2}{2 \brace 1} + {3 \brack 3}{3 \brace 1} = 2 - 3 + 1 = 0$.

**Example P2.8.40.** The theorem on Stirling and binomial with $n = 4$ and $m = 1$ gives ${5 \brace 2} = \binom41{1 \brace 1} + \binom42{2 \brace 1} + \binom43{3 \brace 1} + \binom44{4 \brace 1} = 4 + 6 + 4 + 1 = 15$. This is $2^4 - 1$, the value that Section 8.1 gives for ${5\brace2}$.

**Example P2.8.41.** The mixed sum with $n = 3$ and $m = 1$ has the same pattern of signs, and it is ${4 \brace 2}{1 \brack 1} - {4 \brace 3}{2 \brack 1} + {4 \brace 4}{3 \brack 1} = 7 - 6 + 2 = 3 = \binom31$.

**Example P2.8.42.** The polynomial formulas give ${6 \brace 4} = \binom74 + 2\binom64 = 35 + 30 = 65$ and ${6 \brack 4} = \binom64 + 2\binom74 = 15 + 70 = 85$, which are entries of the tables.

**Example P2.8.43.** The extended recurrence is a check on the extended table. At $n = -1$ and $k = -2$ it reads ${-1 \brace -2} = -2{-2 \brace -2} + {-2 \brace -3}$, that is, $1 = -2 \cdot 1 + 3$.

### Exercises

1. [M15] Check the second orthogonality relation for $n = 4$ and $m = 2$.
2. [M20] Find all sequences $f$ with $\sum_k {n \brace k}f(k) = 1$ for every $n \ge 0$.
3. [M15] Compute ${6 \brace 3}$ with the sums along a column.
4. [M18] Check the remark on a sum with both kinds for $m = 1$ and every $n \ge 1$.
5. [M15] Compute ${-3 \brace -5}$ and ${-2 \brack -4}$, and check the second with the recurrence of the first kind at $n = -1$, $k = -3$.
6. [M20] Use the sums along a column with $m = 1$ to prove ${n+1 \brack 2} = n!\,H_n$ again.
7. [M25] The *Lah numbers* are $L(n, k) = \sum_j {n \brack j}{j \brace k}$. Prove that $x^{\overline{n}} = \sum_k L(n, k)x^{\underline{k}}$, and that $L(n, k) = \binom{n-1}{k-1}\frac{n!}{k!}$ for $n \ge 1$.

### Lean

None of the identities of this section is proved in Lean. Each is a statement about the two Stirling functions of Mathlib, with finite sums and signs in the integers. Orthogonality is the main step, and the other identities follow from it, from the recurrences and from the facts on binomial coefficients that Mathlib has. The extended numbers need new definitions on pairs of integers, because the Mathlib functions take natural numbers.

### Notes and history

Stirling's book of 1730 has the tables of both kinds of numbers. The orthogonality relations and the inversion formula follow from those tables, but it is not clear how much of them Stirling stated. GKP94 Section 6.1 shows the extended table and the duality ${n \brace m} = {-m \brack -n}$, and Knuth's paper "Two notes on notation" (1992) explains why the notation with brackets and braces makes such identities easy to see. GKP94 Section 6.2 relates the polynomials of degree $2m$ to the second order Eulerian numbers.

In TAOCP the orthogonality relations are eq. 1.2.6(47), the theorem on Stirling and binomial with its inverse forms is eqs. 1.2.6(51) and 1.2.6(52), the mixed sum is eq. 1.2.6(55), the sums along a column are eq. 1.2.6(56), the case $m = 2$ of the polynomial theorem is eq. 1.2.6(57), the duality is eq. 1.2.6(58) and the forms for real arguments are eqs. 1.2.6(59) and 1.2.6(60). The sum with both kinds of the remark is eq. 1.2.6(54).
