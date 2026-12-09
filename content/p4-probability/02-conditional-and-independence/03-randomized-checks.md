---
title: Randomized checks
sources: [GKP94, MiUp17, Knu97]
reads_with: [MiUp17:1.3, GKP94:8.1]
requires: [P2.1, P2.6, P4.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Randomized checks

### Statement

A check that uses random bits can be much cheaper than a full computation, at the price of a small probability of a wrong answer, and Sections 2.1 and 2.2 are what bound that probability. Two checks show the idea. The first tests whether $AB = C$ for three $n \times n$ matrices without computing $AB$; the second tests whether two polynomials are equal by evaluating them at a random point. Neither ever rejects a true statement, and independent repetition makes the chance of accepting a false one as small as needed.

Both checks make errors of one kind only.

**Definition P4.2.32 (one-sided error).** A randomized check of a statement has one-sided error at most $\varepsilon$ if it always accepts when the statement is true, and accepts with probability at most $\varepsilon$ when the statement is false.

The definition says little unless $\varepsilon$ is well below $1$.

**Example P4.2.33.** The statement is "$n$ is even". A check draws a random bit and accepts when $n$ is even, or when the bit is $1$. It accepts every true statement. On a false statement it accepts with probability $\frac12$. It has one-sided error at most $\frac12$, and it is useless.

**Example P4.2.34.** The statement is "the list $a_1, \dots, a_n$ is sorted". A check picks a random index $i < n$ and accepts when $a_i \le a_{i+1}$. It accepts every sorted list. On the list $2, 1$ it accepts with probability $0$. On a list with one descent among $n - 1$ pairs it accepts with probability $\frac{n-2}{n-1}$, so this check has a large error and needs many repetitions.

The matrix check below has the same bound for every input. It reduces to one row: if $d$ is not zero, a random $0/1$ vector rarely satisfies $d \cdot x = 0$, and the proof pairs each vector with its partner in one coordinate.

**Lemma P4.2.35 (a nonzero row).** Let $d = (d_1, \dots, d_n)$ be a row of integers and not all zero. Let $x$ be a uniform vector in $\{0, 1\}^n$. Then $\Pr(d_1 x_1 + \cdots + d_n x_n = 0) \le \frac12$.

*Proof.* The idea is that flipping a coordinate with $d_j \ne 0$ changes the sum, so a vector and its partner cannot both give $0$. Choose an index $j$ with $d_j \ne 0$. Pair each vector $x$ with the vector $x'$ that differs from $x$ only in the position $j$. The pairs, of two members each, cover all $2^n$ vectors. The sums $d \cdot x$ and $d \cdot x'$ differ by $\pm d_j \ne 0$, so at most one of them is $0$. So at most half of the vectors give the sum $0$. $\square$

**Theorem P4.2.36 (the check of a matrix product).** Let $A$, $B$, $C$ be $n \times n$ integer matrices with $AB \ne C$. Let $x$ be a uniform vector in $\{0, 1\}^n$. Then $\Pr(A(Bx) = Cx) \le \frac12$. If $AB = C$, the equation holds for every $x$.

*Proof.* Put $D = AB - C$. The equation $A(Bx) = Cx$ says $Dx = 0$, by the associativity of the product. If $D = 0$ it holds for all $x$. If $D \ne 0$, some row $d$ of $D$ is not zero. The event $Dx = 0$ is contained in the event $d \cdot x = 0$, which has probability at most $\frac12$ by Lemma P4.2.35. $\square$

The check needs three products of a matrix by a vector, $Bx$, then $A(Bx)$, and $Cx$, so about $3n^2$ multiplications instead of the $n^3$ of the schoolbook product.

**Example P4.2.37.** Let $A = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$, $B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ and $C = \begin{pmatrix} 2 & 1 \\ 4 & 4 \end{pmatrix}$. The product is $AB = \begin{pmatrix} 2 & 1 \\ 4 & 3 \end{pmatrix}$, so $D = \begin{pmatrix} 0 & 0 \\ 0 & -1 \end{pmatrix}$ and $Dx = (0, -x_2)$. The four vectors $x$ give: $(0, 0)$ and $(1, 0)$ accept, and $(0, 1)$ and $(1, 1)$ reject. The error probability is $\frac12$, so the bound of the theorem is reached.

The bound $\frac12$ is a worst case over rows.

**Example P4.2.38.** If a row of $D$ is $(1, 1)$, then $d \cdot x = 0$ only for $x = (0, 0)$, so the error probability for this row is $\frac14$. If the row is $(1, -1)$, then $d \cdot x = 0$ for $(0, 0)$ and $(1, 1)$, so the probability is $\frac12$. For a row of $n$ ones the probability is $2^{-n}$, since only $x = 0$ gives a zero sum.

One check may err half the time, so repeat it; independence makes the errors multiply.

**Corollary P4.2.39 (repetition).** Let $x^{(1)}, \dots, x^{(k)}$ be independent uniform vectors in $\{0, 1\}^n$. If $AB \ne C$, the probability that all $k$ checks accept is at most $2^{-k}$.

*Proof.* The $k$ vectors form a uniform vector in the product space, so the events "check $i$ accepts" are independent. Each has probability at most $\frac12$ by the theorem. The product of $k$ such numbers is at most $2^{-k}$. $\square$

**Example P4.2.40.** For $k = 30$ the bound is $2^{-30} \approx 9.3 \cdot 10^{-10}$. For $k = 29$ it is $1.86 \cdot 10^{-9}$. So $30$ vectors give an error below $10^{-9}$. The cost is $30 \cdot 3n^2 = 90 n^2$ multiplications.

**Example P4.2.41.** For $A$, $B$, $C$ of Example P4.2.37, two independent checks accept a false product with probability $\frac12 \cdot \frac12 = \frac14$, so the bound $\left(\frac12\right)^2$ is reached.

The second check has the same shape. The difference of two different polynomials is a nonzero polynomial, and a nonzero polynomial has few roots, which the proof divides out one at a time.

**Lemma P4.2.42 (roots of a polynomial).** A nonzero polynomial $f$ of degree $d$ with real or integer coefficients has at most $d$ roots.

*Proof.* The proof is by induction on $d$. A polynomial of degree $0$ is a nonzero constant and has no root. Let $d \ge 1$. If $f$ has no root, the claim holds. Otherwise let $r$ be a root. Division by $x - r$ gives $f(x) = (x - r) g(x) + c$ with $c$ a constant, and $x = r$ shows $c = 0$. The polynomial $g$ has degree $d - 1$. A root $r' \ne r$ of $f$ makes $(r' - r) g(r') = 0$ with $r' - r \ne 0$, so $g(r') = 0$. By the induction hypothesis $g$ has at most $d - 1$ roots, so $f$ has at most $d$. $\square$

**Theorem P4.2.43 (the check of a polynomial identity).** Let $f$ and $g$ be different polynomials with integer coefficients and degree at most $d$. Let $S$ be a finite set of $s$ integers and let $r$ be uniform in $S$. Then $\Pr(f(r) = g(r)) \le \frac{d}{s}$.

*Proof.* The polynomial $f - g$ is not zero and has degree at most $d$. By Lemma P4.2.42 it has at most $d$ roots. The event $f(r) = g(r)$ means that $r$ is a root of $f - g$ in $S$, so at most $d$ of the $s$ values of $r$ give it. $\square$

The bound is attained when the difference has $d$ roots in $S$, and not otherwise.

**Example P4.2.44.** Let $f = (x - 1)(x - 2)(x - 3)$, which equals $x^3 - 6x^2 + 11x - 6$, and let $h = x^3 - 6x^2 + 10x - 6$. Then $f - h = x$, with the one root $0$. For $S = \{0, \dots, 9\}$ the check accepts the false identity $f = h$ only for $r = 0$, with probability $\frac1{10}$. The bound is $\frac3{10}$.

**Example P4.2.45.** The check "$f = 0$" for $f = (x - 1)(x - 2)(x - 3)$ and $S = \{0, \dots, 9\}$ accepts for $r \in \{1, 2, 3\}$, so with probability $\frac3{10}$, equal to the bound $\frac ds$. The polynomial with $d$ distinct roots in $S$ shows that the bound is sharp for all $d \le s$.

### Proof

In both checks a difference ($D$ or $f - g$) is nonzero when the statement is false, and a random choice exposes it with probability at least $1 - \varepsilon$, because the bad choices form a small set: the vectors with $d \cdot x = 0$, or the roots of a polynomial. Lemma P4.2.35 bounds the bad set by a pairing of the vectors, and Lemma P4.2.42 bounds it by the degree. Independent repetition multiplies the errors (Section 2.2). The check of a polynomial identity generalizes to polynomials in several variables with the bound $\frac{d}{s}$ for the total degree $d$, and Exercise 2.3-4 proves a linear case of it by the same pairing.

### Examples

**Example P4.2.46 (a count for three coordinates).** Take all $124$ nonzero rows $d$ with entries in $\{-2, \dots, 2\}$ and $n = 3$. A count over the $8$ vectors $x \in \{0, 1\}^3$ gives the largest value of $\Pr(d \cdot x = 0)$ equal to $\frac12$, for example for $d = (1, 0, 0)$. No row gives more than $\frac12$, as the lemma says.

**Example P4.2.47 (a larger set of values).** With $x$ uniform in $\{0, 1, 2\}^3$ and the same $124$ rows, the largest probability of $d \cdot x = 0$ is $\frac13$, and with $x$ uniform in $\{0, 1, 2, 3\}^3$ it is $\frac14$. Exercise 2.3-4 proves this in general.

### Exercises

Exercises 1, 3 and 5 run the checks on small cases, and Exercises 2 and 6 ask how many repetitions an error of $10^{-9}$ needs. Exercise 4 extends the pairing to more values, Exercise 7 counts for one row, and Exercise 8 attains the bound of Theorem P4.2.43.

1. [M10] Let $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, $B = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ and $C = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$. Find the vectors $x \in \{0, 1\}^2$ for which the check accepts $AB = C$.
2. [M15] How many independent vectors does the check of $AB = C$ need for the error to be at most $10^{-9}$? Give the least number and the bound that it gives.
3. [M20] For each $n \ge 1$ give matrices $A$, $B$, $C$ with $AB \ne C$ so that the check accepts for exactly half of the vectors $x \in \{0, 1\}^n$.
4. [M22] Let $x$ be uniform in $\{0, 1, \dots, s - 1\}^n$ and $d$ a nonzero row of integers. Prove that $\Pr(d \cdot x = 0) \le \frac1s$.
5. [M20] Let $f = (x - 1)(x - 2)(x - 3)$ and $g = (x - 1)(x - 2)(x - 4)$. Find $\Pr(f(r) = g(r))$ for $r$ uniform in $\{0, \dots, 9\}$, and compare with the bound of Theorem P4.2.43.
6. [M25] The check of a polynomial identity with $d = 3$ and $s = 10$ is repeated with independent points. Find the least number of points that gives the error at most $10^{-9}$.
7. [M25] For $n = 4$ and $d = (1, -1, 1, -1)$, find $\Pr(d \cdot x = 0)$ for $x$ uniform in $\{0, 1\}^4$ by a count. Generalize to $n = 2m$ with the alternating signs.
8. [M25] Prove that for all $d \ge 1$ and $s \ge d$ there are polynomials $f \ne g$ of degree at most $d$ and a set $S$ of $s$ integers with $\Pr(f(r) = g(r)) = \frac ds$.

### Lean

Mathlib proves Lemma P4.2.42 for polynomials over any integral domain (proved in Mathlib). The two checks themselves are not stated in Lean. A statement for the matrix check would take all vectors of $n$ bits as a uniform space and prove that the fraction of them with $Dx = 0$ is at most $\frac12$ for a nonzero $D$, by the pairing used above.

### Notes and history

The check of a matrix product by a random vector is due to Freivalds (1977). The check of a polynomial identity by evaluation is a special case of the lemma that Schwartz and Zippel proved in 1979 and 1980 for polynomials in several variables. Both are early examples of a fast algorithm that is sometimes wrong and is made reliable by repetition. `MiUp17` Section 1.3 treats both checks; the matrices and polynomials here are new. The evaluation of a polynomial at a point, which is the check step here, is the subject of TAOCP Section 4.6.1.
