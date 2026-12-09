---
title: Recurrences of convolution type
sources: [GKP94, Knu97]
reads_with: [GKP94:7.5]
requires: [P2.6, P2.7, P3.1, P3.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Recurrences of convolution type

### Statement

A bracketed product splits at its last multiplication, a binary tree at its root. Counting such objects gives a recurrence in which earlier terms are multiplied together, and since the product of generating functions is a convolution, the generating function satisfies an equation in which it is squared. The model case is the Catalan numbers.

**Definition P3.3.30 (Catalan numbers).** The *Catalan numbers* $C_n$ are defined by $C_0 = 1$ and
$$C_{n+1} = \sum_{k=0}^{n} C_k C_{n-k} \quad (n \ge 0).$$

Lean: Mathlib has `catalan` with `catalan_succ` and `catalan_eq_centralBinom_div` (proved in Mathlib); the project does not state them.

**Example P3.3.31.** $C_1 = C_0 C_0 = 1$, $C_2 = C_0C_1 + C_1C_0 = 2$, $C_3 = 2 + 1 + 2 = 5$, $C_4 = 5 + 2 + 2 + 5 = 14$.

**Example P3.3.32.** $C_5 = C_0C_4 + C_1C_3 + C_2C_2 + C_3C_1 + C_4C_0 = 14 + 5 + 4 + 5 + 14 = 42$.

Computing $C_n$ this way takes about $n$ products for each term, so a formula is worth having. The generating function supplies it.

**Theorem A (the Catalan numbers).** Let $C(z) = \sum C_n z^n$. Then $C = 1 + zC^2$, and
$$C(z) = \frac{1 - \sqrt{1 - 4z}}{2z} = \frac{2}{1 + \sqrt{1 - 4z}}, \qquad C_n = \frac{1}{n+1}\binom{2n}{n},$$
where $\sqrt{1 - 4z}$ is the series with constant term $1$ whose square is $1 - 4z$.

Lean: Mathlib has `catalanSeries` with `catalanSeries_sq_mul_X_add_one`, the equation $C^2 z + 1 = C$ (proved in Mathlib); the closed form with the square root is not stated in the project.

The recurrence says that $C_{n+1}$ is the coefficient of $z^n$ in $C^2$, so $C$ satisfies a quadratic equation. The formula for the root of a quadratic then gives $C$, with the series square root of Exercise P3.1.1-8, and the coefficients come from the central binomial series of Chapter 2.

**Example P3.3.33.** $\binom{2n}{n}/(n+1)$ for $n = 0, \dots, 6$: $1, 1, 2, 5, 14, 42, 132$. For $n = 4$ it is $70/5 = 14$.

**Example P3.3.34.** The coefficient of $z^2$ of $\frac{1 - \sqrt{1-4z}}{2z}$ comes from the series $\sqrt{1-4z} = 1 - 2z - 2z^2 - 4z^3 - 10 z^4 - \cdots$, so $1 - \sqrt{1-4z} = 2z + 2z^2 + 4z^3 + 10z^4 + \cdots$, and division by $2z$ gives $1 + z + 2z^2 + 5z^3$.

The recurrence was found for bracketed products, but the same numbers count other things, and that is why they turn up so often.

**Theorem B (three counts).** Each of the following counts is $C_n$:

1. The *Dyck paths* of length $2n$: sequences of $n$ steps $+1$ and $n$ steps $-1$ such that no partial sum is negative.
2. The triangulations of a convex polygon with $n + 2$ vertices by diagonals that do not cross.
3. The binary trees with $n$ internal nodes, where every node has $0$ or $2$ children.

Lean: no statement in the project (not yet stated).

In each case an object decomposes into two smaller objects of the same kind, with sizes adding to $n - 1$. That is the form of the recurrence, so the three counts give the same series.

**Example P3.3.35.** For $n = 3$ the Dyck paths are $+{+}{+}{-}{-}{-}$, $+{+}{-}{+}{-}{-}$, $+{+}{-}{-}{+}{-}$, $+{-}{+}{+}{-}{-}$ and $+{-}{+}{-}{+}{-}$: five of them. A pentagon has $5$ triangulations, one for each choice of the vertex at which two diagonals meet.

**Example P3.3.36.** A hexagon has $14$ triangulations, and there are $14$ Dyck paths of length $8$, which agrees with $C_4$. There are $5$ binary trees with $3$ internal nodes and $4$ leaves, and $C_3 = 5$.

The algebra of Theorem A does not depend on the particular coefficients, so it solves other path-counting problems too.

**Theorem C (the quadratic method).** Let $p$, $q$ be numbers with $q \ne 0$ and $m \ge 1$ an integer. The equation
$$A = 1 + p z A + q z^m A^2$$
has exactly one series solution, namely $A = \dfrac{2}{1 - pz + R}$, where $R$ is the series with constant term $1$ and $R^2 = (1 - pz)^2 - 4q z^m$.

Lean: no statement in the project (not yet stated).

This is the formula for the roots of a quadratic, with a series for the square root. Of the two roots, only the one with $+R$ in the denominator is a series; the other has a pole at $0$.

**Example P3.3.37.** For $p = 0$, $q = 1$, $m = 1$ this is Theorem A.

**Example P3.3.38.** The *Motzkin numbers* $M_n$ count the paths of $n$ steps $+1$, $0$, $-1$ with no negative partial sum and the sum $0$. Splitting off the first step gives $M_n = M_{n-1} + \sum_{k=0}^{n-2} M_k M_{n-2-k}$, so $M = 1 + zM + z^2M^2$, with $p = 1$, $q = 1$, $m = 2$. Then $R^2 = (1 - z)^2 - 4z^2 = 1 - 2z - 3z^2$, and the terms are $1, 1, 2, 4, 9, 21, 51, 127$.

**Example P3.3.39.** The *large Schröder numbers* $S_n$ satisfy $S = 1 + zS + zS^2$, with $p = q = 1$, $m = 1$ and $R^2 = (1-z)^2 - 4z = 1 - 6z + z^2$. The terms are $1, 2, 6, 22, 90, 394, 1806$.

The closed form also shows how fast the numbers grow.

**Theorem D (growth of the Catalan numbers).** For $n \ge 1$,
$$\frac{4^n}{(n+1)(2n+1)} \le C_n \le \frac{4^n}{n+1}, \qquad \frac{C_{n+1}}{C_n} = \frac{2(2n+1)}{n+2}.$$
In particular $C_{n+1}/C_n \to 4$.

Lean: no statement in the project (not yet stated).

The coefficients grow like $4^n$ up to a power of $n$. The number $4$ is the reciprocal of the branch point $\frac14$ of the square root. P5 studies this link and finds $C_n \sim 4^n/(\sqrt\pi\, n^{3/2})$, which is the precise form of the two bounds.

**Example P3.3.40.** For $n = 6$: $4^6/(7 \cdot 13) = 45.0\ldots \le 132 \le 4^6/7 = 585.1\ldots$, and $C_7/C_6 = 429/132 = 13/4 = 2 \cdot 13/8$. The true value is $2.9$ times the lower bound and $0.23$ times the upper one, so the bounds fix the rate $4^n$ but not the power of $n$.

**Example P3.3.41.** The ratio $C_{n+1}/C_n$ for $n = 0, \dots, 4$ is $1, 2, \frac52, \frac{14}{5}, 3$, which is $2(2n+1)/(n+2)$.

### Proof

Theorem A has two halves. The equation $C = 1 + zC^2$ is the recurrence read coefficient by coefficient. The closed form then follows because $(1-R)/(2z)$ satisfies the same equation, and the equation has only one solution.

First the equation. The coefficient of $z^n$ in $zC^2$ is $\sum_{k=0}^{n-1} C_k C_{n-1-k} = C_n$ for $n \ge 1$, and $0$ for $n = 0$. So $C = 1 + zC^2$.

Next the square root. Use the series $S = \sum \binom{2n}{n} z^n$ of Section 2.3 with $S^2 = 1/(1-4z)$, and let $R = (1 - 4z)S$. Then $R^2 = (1-4z)^2/(1-4z) = 1 - 4z$ and $R$ has constant term $1$, so $R = \sqrt{1-4z}$. The coefficient of $z^n$ in $R$ is $\binom{2n}{n} - 4\binom{2n-2}{n-1}$ for $n \ge 1$.

Then the solution. Let $C^* = (1 - R)/(2z)$; the numerator has no constant term, so $C^*$ is a series. Since $R^2 = 1 - 4z$, $zC^{*2} = \frac{(1-R)^2}{4z} = \frac{1 - 2R + R^2}{4z} = \frac{2 - 2R - 4z}{4z} = C^* - 1$. So $C^*$ satisfies the equation $X = 1 + zX^2$. The equation has only one solution: the coefficient of $z^n$ on the right uses only $X_k$ with $k < n$, and so it determines $X_n$. So $C = C^*$.

Last the coefficients. The coefficient of $z^n$ in $C^*$ is $-\frac12[z^{n+1}]R = \frac12\bigl(4\binom{2n}{n} - \binom{2n+2}{n+1}\bigr)$. Since $\binom{2n+2}{n+1} = \frac{2(2n+1)}{n+1}\binom{2n}{n}$, this is $\frac12\binom{2n}{n}\bigl(4 - \frac{4n+2}{n+1}\bigr) = \frac12\binom{2n}{n}\cdot\frac{2}{n+1} = \frac{1}{n+1}\binom{2n}{n}$. The second form of $C$ follows from $(1 - R)(1 + R) = 1 - R^2 = 4z$. $\square$

For Theorem B the idea is that each of the three counts satisfies the Catalan recurrence with the same start, so the sequences agree. Let $c_n$ be the count of an object. For Dyck paths, the path has the form $+\,P_1\,-\,P_2$ with Dyck paths $P_1$ and $P_2$, where the step $-$ is the first return to $0$. The lengths add to $2n - 2$, so $c_n = \sum_k c_k c_{n-1-k}$. For triangulations of the polygon with the vertices $0, 1, \dots, n+1$ ($n+2$ vertices), the edge from $0$ to $n+1$ lies in exactly one triangle with a third vertex $k+1$, $0 \le k \le n-1$. The vertices $0, \dots, k+1$ form a polygon with $k + 2$ vertices, and the vertices $k+1, \dots, n+1$ form one with $n - k + 1$ vertices, and the triangulation is a pair of triangulations. So $c_n = \sum_k c_k c_{n-1-k}$. For binary trees where every node has $0$ or $2$ children: a tree with $n \ge 1$ internal nodes is a root with a left and a right subtree, and the numbers of internal nodes of the subtrees add to $n - 1$. In each case $c_0 = 1$ (the empty path, the polygon with two vertices that is a segment, the tree with one leaf). The recurrence and $c_0$ determine the sequence. $\square$

Theorem C repeats the argument of Theorem A with general coefficients: construct a series that solves the equation, and show that the solution is unique. Put $B = (1 - pz)$ for short. The series $R$ exists: $B^2 - 4qz^m$ has constant term $1$, and a series with constant term $1$ has a square root with constant term $1$, by Exercise P3.1.1-8, which is unique. Since $(B - R)(B + R) = B^2 - R^2 = 4qz^m$, and $B + R$ has constant term $2$ and an inverse, $B - R = 4qz^m/(B + R)$. Let $A = 2/(B + R) = (B - R)/(2qz^m)$. This is a series. Then $qz^mA^2 = \frac{(B - R)^2}{4qz^m} = \frac{B^2 - 2BR + R^2}{4qz^m} = \frac{2B^2 - 2BR - 4qz^m}{4qz^m} = BA - 1$, so $A = 1 + pzA + qz^mA^2$ since $B A = A - pzA$. For uniqueness, the coefficient of $z^n$ on the right uses only $a_k$ with $k < n$ (because $m \ge 1$), so the equation determines each $a_n$ from the earlier ones. $\square$

Theorem D needs no series: the ratio comes from the formula for $C_n$, and the bounds from the size of the central binomial coefficient in its row. The ratio is $C_{n+1}/C_n = \frac{\binom{2n+2}{n+1}}{\binom{2n}{n}}\cdot\frac{n+1}{n+2} = \frac{2(2n+1)}{n+1}\cdot\frac{n+1}{n+2}$. The upper bound is $\binom{2n}{n} \le \sum_k \binom{2n}{k} = 4^n$. The lower bound: the largest of the $2n+1$ numbers $\binom{2n}{k}$ is $\binom{2n}{n}$ and their sum is $4^n$, so $\binom{2n}{n} \ge 4^n/(2n+1)$. Divide by $n+1$. For the limit, $2(2n+1)/(n+2) \to 4$. $\square$

### Examples

**Example P3.3.42 (parenthesizations).** The number of ways to put parentheses in a product of $n + 1$ factors is $C_n$: the last multiplication splits the factors into a left group of $k + 1$ and a right group of $n - k$, and the recurrence follows. For $4$ factors, the five ways are $((ab)c)d$, $(a(bc))d$, $(ab)(cd)$, $a((bc)d)$ and $a(b(cd))$, and $C_3 = 5$.

**Example P3.3.43 (a different square root).** The series $A$ with $A = z + A^2$ counts the binary trees with $n$ leaves, with the recurrence $a_n = \sum_{k=1}^{n-1} a_k a_{n-k}$ for $n \ge 2$ and $a_1 = 1$. The series $zC$ satisfies it: $(zC)^2 + z = z^2C^2 + z = z(zC^2 + 1) = zC$. So $a_n = C_{n-1}$, and the terms are $0, 1, 1, 2, 5, 14, 42$.

**Example P3.3.44 (the first return).** From $C = 1 + zC^2$ this gives $C(1 - zC) = 1$, that is $C = 1/(1 - zC)$. This is the sequence construction: a Dyck path is a sequence of blocks, and a block is $+\,P\,-$ with a Dyck path $P$, which has the generating function $zC$. The coefficients of $1/(1 - zC)$ are $1, 1, 2, 5, 14, 42$.

### Exercises

Exercises 1 and 2 are hand computations. Exercises 3 and 4 apply the quadratic method to the Motzkin and Schröder numbers, and 5 counts paths by blocks. Exercises 6 to 8 test the proofs of Theorems A and D, and 9 and 10 relate trees and Motzkin paths to the Catalan numbers.

1. [M10] Find $C_6$ by the convolution recurrence and check the value $132$ of $\binom{12}{6}/7$.
2. [M15] Draw the five triangulations of a pentagon and write the five Dyck paths of length $6$, and pair each triangulation with a path.
3. [M20] Derive $M = 1 + zM + z^2M^2$ for the Motzkin numbers, compute $M_5, M_6, M_7$ by the recurrence, and check $M_4 = 9$ by listing the paths.
4. [M22] Derive the generating function of the large Schröder numbers, and find $S_5 = 394$ by the recurrence $S_n = S_{n-1} + \sum_{k=0}^{n-1} S_k S_{n-1-k}$.
5. [M22] Prove that $C = 1/(1 - zC)$ and use it to count the Dyck paths of length $8$ by the number of blocks, where a block is a primitive path with no return to $0$ inside it. The counts for $1, 2, 3, 4$ blocks are $5, 5, 3, 1$.
6. [M24] Prove that $C_n = \binom{2n}{n} - \binom{2n}{n+1}$, and check it for $n = 5$.
7. [M25] Prove that $C_n \ge 2^{n-1}$ for $n \ge 1$ and that $C_n \ge 2^n$ for $n \ge 5$ by the ratio $C_{n+1}/C_n$, and check both for $n = 6$.
8. [M25] Prove that $[z^n] C^2 = C_{n+1}$ and that $[z^n] C^3 = \frac{3}{2n+3}\binom{2n+3}{n}$ for $n \le 4$ by computing the series.
9. [M26] Prove that the number of binary trees with $n$ leaves where every inner node has two children is $C_{n-1}$, and find the number for $n = 5$.
10. [M24] Prove that $M_n = \sum_{k} \binom{n}{2k} C_k$ for the Motzkin numbers, and check it for $n = 4$ and $n = 5$.

### Lean

Mathlib defines the Catalan numbers, proves their recurrence and the formula by the central binomial coefficient, and gives the generating series with its quadratic equation. The closed form of the series and the quadratic method are not stated in Lean.

### Notes and history

TAOCP meets the Catalan numbers in Section 2.3.4.4, where they count the binary trees, and the quadratic equation of the generating function is the method of that section. P3 returns to them in Chapter 5 (the symbolic method), where the equation $C = 1 + zC^2$ is read from the structure of the trees without a recurrence, and in Chapter 9, where the Lagrange formula gives the coefficients of the equations of higher degree, such as $T = 1 + zT^3$ for the ternary trees.

The growth $C_n \sim 4^n/(\sqrt{\pi} n^{3/2})$ is the first example of the method of singularities in P5. The factor $n^{-3/2}$ comes from the square root at the singular point $z = \frac14$, and it distinguishes the trees from the sequences, where the coefficient grows like a pure exponential.
