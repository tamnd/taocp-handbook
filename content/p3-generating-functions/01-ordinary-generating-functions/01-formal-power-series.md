---
title: Formal power series
sources: [GKP94, Knu97]
reads_with: [GKP94:7.1]
requires: [P2.1, P2.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Formal power series

### Statement

A power series $a_0 + a_1 z + a_2 z^2 + \cdots$ invites the question for which $z$ it converges. Here that is the wrong question, because the aim is to compute with the coefficients, and a coefficient does not care whether the sum converges anywhere. So a series will be nothing but the list of its coefficients, with a sum and a product copied from the rules that polynomials already obey. The numbers $a_n$ lie in $\mathbb{Q}$, $\mathbb{R}$ or $\mathbb{C}$, and nearly all results hold in every commutative ring; the few that divide by an integer say so.

**Definition P3.1.1 (formal power series).** A *formal power series* in the variable $z$ is an infinite sequence $G = (a_0, a_1, a_2, \dots)$ of numbers. It is written $G(z) = \sum_{n \ge 0} a_n z^n$. The number $a_n$ is the *coefficient* of $z^n$ in $G$. Two series are equal if and only if all their coefficients are equal. A polynomial is a series whose coefficients are $0$ from some index on. The *constant term* of $G$ is $a_0$.

Lean: `PowerSeries R` in Mathlib, with the coefficient map `PowerSeries.coeff`; the project writes `TAOCP.ogf a` for the series of a sequence `a : ℕ → R` and proves `TAOCP.S1_2_9.eq1` (proved in the Lean project).

**Example P3.1.2.** The series with $a_n = 1$ for every $n$ is $1 + z + z^2 + \cdots$. The series with $a_n = n$ is $0 + z + 2z^2 + 3z^3 + \cdots$, which has constant term $0$. The polynomial $3 + 2z^2$ is the series $(3, 0, 2, 0, 0, \dots)$.

**Example P3.1.3.** The series $G = 1 + z + z^2 + \cdots$ and $H = 1 + z + z^2 + z^3$ have the same first four coefficients, yet they are different, because they differ at $z^4$. An equation $G = H$ between series is a statement about every coefficient, and agreement of finitely many coefficients proves nothing.

The product is chosen to agree with the product of polynomials, where the coefficient of $z^n$ collects every pair of terms whose exponents add up to $n$.

**Definition P3.1.4 (sum and product).** Let $G(z) = \sum a_n z^n$ and $H(z) = \sum b_n z^n$. The *sum* is $G + H = \sum (a_n + b_n) z^n$. The *product* is
$$G H = \sum_{n \ge 0} c_n z^n, \qquad c_n = \sum_{k=0}^{n} a_k b_{n-k} = \sum_{i + j = n} a_i b_j.$$
For a number $\alpha$, the series $\alpha G = \sum \alpha a_n z^n$. The coefficient $c_n$ is a finite sum, so the product always has a value. The sequence $(c_n)$ is the *convolution* of $(a_n)$ and $(b_n)$.

Lean: the instances of `Mul` and `Add` on `PowerSeries R`; the coefficient of a product is `PowerSeries.coeff_mul`, a sum over `Finset.antidiagonal n` (proved in Mathlib). The project states it as `TAOCP.S1_2_9.eq6` (proved in the Lean project).

**Example P3.1.5.** A series times a polynomial needs only a few terms of each sum. Multiply $G = 1 + z$ by $H = 1 + z + z^2 + \cdots$. Then $c_0 = 1$, and for $n \ge 1$ only $a_0$ and $a_1$ are nonzero, so $c_n = a_0 b_n + a_1 b_{n-1} = 1 + 1 = 2$. Hence $GH = 1 + 2z + 2z^2 + 2z^3 + \cdots$.

**Example P3.1.6.** For two polynomials the sums are finite and the product is a polynomial. Let $G = 1 + 2z + 3z^2$ and $H = 2 - z + z^2$. The coefficients of $GH$ are $c_0 = 2$, $c_1 = 1 \cdot (-1) + 2 \cdot 2 = 3$, $c_2 = 1 \cdot 1 + 2 \cdot (-1) + 3 \cdot 2 = 5$, $c_3 = 2 \cdot 1 + 3 \cdot (-1) = -1$, $c_4 = 3 \cdot 1 = 3$, and $c_n = 0$ for $n \ge 5$. So $GH = 2 + 3z + 5z^2 - z^3 + 3z^4$.

A product is useful only if the usual rules of algebra survive it; otherwise no equation could be rearranged with confidence.

**Theorem P3.1.7 (the ring of series).** The series form a commutative ring with unit. That is, for series $F$, $G$, $H$: the sum and the product are associative and commutative, $F(G + H) = FG + FH$, the series $0 = (0, 0, \dots)$ is neutral for the sum, the series $1 = (1, 0, 0, \dots)$ is neutral for the product, and each $G$ has a negative $-G$.

Lean: `PowerSeries R` is a `CommRing` when `R` is (proved in Mathlib).

From now on the rules of algebra can be used freely. The proof reduces each law to the same fact: a coefficient of a product of three series is a sum over all ways to split the index into three parts, and that sum does not depend on how the factors were bracketed.

Every argument about series ends by comparing coefficients, so the coefficient deserves a notation of its own.

**Definition P3.1.8 (coefficient extraction).** The symbol $[z^n]\, G(z)$ denotes the coefficient of $z^n$ in $G$. For a series $G$ with coefficients $a_n$ it is $a_n$. The notation also applies to an expression: $[z^n] (1+z)^3$ is the coefficient of $z^n$ in the product $(1+z)(1+z)(1+z)$.

Lean: `PowerSeries.coeff` (proved in Mathlib).

**Example P3.1.9.** $[z^2] (1 + z)^3 = 3$, because $(1+z)^3 = 1 + 3z + 3z^2 + z^3$. Also $[z^5] (1 + z)^3 = 0$ and $[z^0] (5 + z^7) = 5$.

**Example P3.1.10.** For $G = 1 + z + z^2 + \cdots$ the rule for a product gives $[z^n] G^2 = \sum_{i + j = n} 1 = n + 1$, because the pairs $(i, j)$ with $i + j = n$ are $n + 1$ in number. So $G^2 = 1 + 2z + 3z^2 + 4z^3 + \cdots$.

Division is the next question. Among polynomials only the nonzero constants have inverses; $1+z$ has none, since a product of nonconstant polynomials over a field has positive degree and so is never $1$. Among series far more have inverses, and the next theorem says exactly which.

**Definition P3.1.11 (inverse).** A series $H$ is an *inverse* of $G$ if $GH = 1$. It is written $1/G$ or $G^{-1}$, and $F/G$ means $F \cdot G^{-1}$. The *order* of a nonzero series is the least $n$ with $a_n \ne 0$.

**Theorem P3.1.12 (inverse of a series).** Let the coefficients lie in a field. A series $G = \sum a_n z^n$ has an inverse if and only if $a_0 \ne 0$. In that case the inverse is unique, and its coefficients are given by $b_0 = 1/a_0$ and
$$b_n = -\frac{1}{a_0} \sum_{k=1}^{n} a_k b_{n-k} \qquad (n \ge 1).$$
When the coefficients lie in a commutative ring, the same holds if the condition is that $a_0$ is invertible in the ring.

Lean: `PowerSeries.invOfUnit` and `PowerSeries.mul_inv_cancel` for series over a field (proved in Mathlib).

A series with zero constant term behaves like the number $0$ or like $z$ among polynomials: every product with it has constant term $0$, so it cannot be inverted. Every other series can be, so division by a series with nonzero constant term is always defined. The recurrence computes each coefficient from the ones before it, as the first example shows.

**Example P3.1.13.** The series $G = 1 - z - z^2$ has $a_0 = 1$, $a_1 = a_2 = -1$. The recurrence gives $b_0 = 1$, $b_1 = b_0 = 1$, $b_2 = b_1 + b_0 = 2$, $b_3 = b_2 + b_1 = 3$, $b_4 = 5$, $b_5 = 8$. These are the Fibonacci numbers $F_{n+1}$ of P2 Chapter 10, so $1/(1 - z - z^2) = 1 + z + 2z^2 + 3z^3 + 5z^4 + 8z^5 + \cdots$.

**Example P3.1.14.** The series $2 + z$ has the inverse $\tfrac12 - \tfrac14 z + \tfrac18 z^2 - \tfrac1{16} z^3 + \cdots$, with $b_n = (-1)^n / 2^{n+1}$. The series $z + z^2$ has constant term $0$ and no inverse. The ring hypothesis matters too: $b_0 = 1/2$, so over the integers the series $2 + z$ has no inverse, because $2$ is not invertible there.

The most important inverse is the simplest one, and the recurrence solves it at sight.

**Theorem P3.1.15 (the geometric series).** For a number $c$, $(1 - cz)^{-1} = \sum_{n \ge 0} c^n z^n$. In particular $1/(1-z) = 1 + z + z^2 + \cdots$.

Lean: `TAOCP.S1_2_9.eq5` for $c = 1$, and `TAOCP.S1_2_9.geom_mul` for general $c$ (proved in the Lean project).

A constant sequence has the generating function $1/(1-z)$, and the substitution $z \to cz$ gives every geometric sequence, so this is the series to know by heart.

**Example P3.1.16.** For $c = 2$: $1/(1 - 2z) = 1 + 2z + 4z^2 + 8z^3 + \cdots$. For $c = -1$: $1/(1 + z) = 1 - z + z^2 - z^3 + \cdots$.

**Example P3.1.17.** Cancellation in a product shows in the coefficients. The product of the series of $1/(1-z)$ and $1/(1+z)$ is $1/(1-z^2) = 1 + z^2 + z^4 + \cdots$. At $z^3$ the coefficient is $\sum_{i + j = 3} (-1)^j = 1 - 1 + 1 - 1 = 0$, and at $z^4$ the sum has five terms and equals $1$.

A product of several geometric series is what counting problems produce, and with equal factors it is a power of $1/(1-z)$, so these powers come next.

**Theorem P3.1.18 (negative powers of $1 - z$).** For each integer $m \ge 1$,
$$\frac{1}{(1-z)^m} = \sum_{n \ge 0} \binom{n + m - 1}{m - 1} z^n.$$

Lean: `TAOCP.S1_2_9.eq20` states the case $m = n + 1$ (proved in the Lean project).

The coefficient $\binom{n+m-1}{m-1}$ is the number of lists $(j_1, \dots, j_m)$ of nonnegative integers with sum $n$, so the theorem is the algebraic form of the argument by stars and bars of P2 Chapter 6.

**Example P3.1.19.** For $m = 3$ the coefficients are $\binom{n+2}{2} = 1, 3, 6, 10, 15, 21, \dots$, and for $m = 4$ they are $\binom{n+3}{3} = 1, 4, 10, 20, 35, 56, 84, \dots$. So $[z^6] (1-z)^{-4} = 84$.

**Example P3.1.20.** For $m = 2$ the coefficients are $n + 1$, which is the series found in Example P3.1.10.

### Proof

The ring laws of Theorem P3.1.7 come first. The idea is to compare coefficients: each law for series becomes the same law for the numbers, applied to a finite sum.

*Proof.* The sum is a sum of sequences term by term, so its laws follow from the laws of the numbers. For the product, the coefficient of $z^n$ in $GH$ is $\sum_{i+j=n} a_i b_j$, and the coefficient in $HG$ is $\sum_{i+j=n} b_i a_j$. Renaming $i \leftrightarrow j$ in the sum shows that they are equal, so the product is commutative. For the unit, $[z^n](G \cdot 1) = \sum_{i+j=n} a_i [j = 0] = a_n$.

The associative law is the only step that needs care, because two brackets must be matched. Let $F = \sum f_n z^n$. The coefficient of $z^n$ in $(FG)H$ is $\sum_{m + k = n} \bigl(\sum_{i + j = m} f_i a_j\bigr) b_k$. By the distributive law of numbers this is $\sum_{i + j + k = n} f_i a_j b_k$, the sum over all triples of nonnegative integers with sum $n$. The coefficient in $F(GH)$ is $\sum_{i + m = n} f_i \bigl(\sum_{j + k = m} a_j b_k\bigr)$, which is the same sum over triples. So the two series are equal.

For the distributive law, the coefficient of $z^n$ in $F(G + H)$ is $\sum_{i+j=n} f_i (a_j + b_j) = \sum_{i+j=n} f_i a_j + \sum_{i+j=n} f_i b_j$, which is the coefficient in $FG + FH$. $\square$

For the inverse of a series, Theorem P3.1.12, the idea is that the equation $GH = 1$ is one equation per coefficient, and the equation for $z^n$ contains $b_n$ only once, multiplied by $a_0$. Necessity comes at once from the constant terms; for sufficiency, each $b_n$ is forced in turn.

*Proof.* Suppose $GH = 1$. The constant term of $GH$ is $a_0 b_0$, so $a_0 b_0 = 1$ and $a_0 \ne 0$.

Now let $a_0 \ne 0$. The condition $GH = 1$ means $[z^n] GH = [n = 0]$ for all $n$. For $n = 0$ it says $a_0 b_0 = 1$, so $b_0 = 1/a_0$ is forced. For $n \ge 1$ it says $a_0 b_n + \sum_{k=1}^{n} a_k b_{n-k} = 0$, so $b_n$ is forced to be the number of the theorem. Hence at most one $H$ exists. Conversely, define $b_0, b_1, \dots$ by these formulas. Each $b_n$ uses only $b_0, \dots, b_{n-1}$, so the definition is a recursion. By construction $[z^n] GH = [n = 0]$ for all $n$, so $GH = 1$. $\square$

The geometric series, Theorem P3.1.15, needs no new idea: guess the inverse, multiply, and appeal to uniqueness.

*Proof.* Let $H = \sum c^n z^n$. Then $[z^n] (1 - cz) H = c^n - c \cdot c^{n-1} = 0$ for $n \ge 1$, and the constant term is $c^0 = 1$. So $(1 - cz) H = 1$. The inverse is unique, so $H = (1 - cz)^{-1}$. $\square$

For the negative powers of $1-z$, Theorem P3.1.18, the key is that multiplying by $1/(1-z)$ adds up coefficients, so the formula follows by induction on $m$ from parallel summation.

*Proof.* Let $c_m(n) = [z^n] (1-z)^{-m}$. For $m = 1$ the coefficients are all $1 = \binom{n}{0}$. Let $m \ge 2$. Then $(1-z)^{-m} = (1-z)^{-(m-1)} \cdot (1-z)^{-1}$, and the product rule gives $c_m(n) = \sum_{k=0}^{n} c_{m-1}(k) \cdot 1$. By induction on $m$, $c_{m-1}(k) = \binom{k+m-2}{m-2}$. The rule of parallel summation of P2 Chapter 6 says $\sum_{k=0}^{n} \binom{k + m - 2}{m - 2} = \binom{n + m - 1}{m - 1}$. This is the claim for $m$. $\square$

### Examples

The three examples below exercise the three tools of the section: the ring laws, the recurrence of the inverse, and a recurrence of a different kind.

**Example P3.1.21 (a product checked in full).** To test the associative law on a case, take $F = 1 + z$, $G = 1 - z$, $H = 1 + z + z^2 + \cdots$. First $FG = 1 - z^2$. Then $(FG)H = (1 - z^2) / (1 - z) = 1 + z$, because $(1 + z)(1 - z) = 1 - z^2$ and the inverse is unique. The other bracket: $GH = 1$, so $F(GH) = 1 + z$. Both agree.

**Example P3.1.22 (the inverse by the recurrence).** Let $G = 1 - 2z + z^3$. Then $a_0 = 1$, $a_1 = -2$, $a_2 = 0$, $a_3 = 1$. The recurrence gives $b_0 = 1$, $b_1 = 2 b_0 = 2$, $b_2 = 2 b_1 = 4$, $b_3 = 2 b_2 - b_0 = 7$, $b_4 = 2 b_3 - b_1 = 12$, $b_5 = 2 b_4 - b_2 = 20$. To check, multiply back: the coefficient of $z^5$ in $GH$ must be $0$, and it is $b_5 - 2 b_4 + b_2 = 20 - 24 + 4 = 0$.

**Example P3.1.23 (a square root).** Polynomials have no square roots in general, but series do. The series $1 + z$ has a series $S$ with $S^2 = 1 + z$ and $s_0 = 1$: from $2 s_1 = 1$ and $2 s_n + \sum_{k=1}^{n-1} s_k s_{n-k} = 0$ for $n \ge 2$ one gets $S = 1 + \tfrac12 z - \tfrac18 z^2 + \tfrac1{16} z^3 - \tfrac5{128} z^4 + \cdots$. Exercise 8 asks for the proof that $S$ exists.

### Exercises

Exercises 1, 2 and 6 drill the product, the recurrence of the inverse and the theorem on negative powers. Exercises 3 and 4 show that orders add in a product, Exercise 5 asks when an inverse keeps integer coefficients, Exercise 7 reads coefficients as counts of multisets, and Exercise 8 extends the recurrence to square roots.

1. [M10] Compute the product $(1 + 2z + 3z^2)(2 - z + z^2)$ coefficient by coefficient, and check the coefficient of $z^2$ by the sum $\sum_{i+j=2} a_i b_j$.
2. [M15] Find the first eight coefficients of $1/(1 - z - 2z^2)$ by the recurrence of the inverse. Guess a formula for the coefficient and prove it by induction.
3. [M20] Let $G$ and $H$ be nonzero series with coefficients in a field. Prove that $GH \ne 0$. Prove that the order of $GH$ is the sum of the orders of $G$ and $H$.
4. [M20] Let $G$ be a series with order $r \ge 1$. Let the coefficients lie in a field. Prove that $G^k$ has order $kr$, and that $[z^n] G^k = 0$ for $n < kr$.
5. [M22] Let $G$ be a series with integer coefficients and $a_0 = \pm 1$. Prove that $1/G$ has integer coefficients.
6. [M20] Use the theorem on negative powers to find $[z^6] (1-z)^{-4}$, and check the value by counting the lists $(j_1, j_2, j_3, j_4)$ of nonnegative integers with sum $6$.
7. [M24] Prove that $[z^n] (1 - z)^{-m}$ is also the number of multisets of size $n$ chosen from $m$ kinds, by the factor $1/(1-z)$ for each kind.
8. [M25] Let $G$ be a series with $a_0 = 1$ and coefficients in $\mathbb{Q}$. Prove that there is exactly one series $S$ with $S^2 = G$ and $s_0 = 1$. Compute the first five coefficients of the square root of $1 + z$.

### Lean

Mathlib supplies the ring of series, the product as a sum over the antidiagonal, and the inverse of a series over a field with nonzero constant coefficient. The project adds the geometric series and the series of $1/(1-z)^{n+1}$. The recurrence of the inverse has no statement of its own: it is the coefficient form of the fact that a series times its inverse is $1$.

### Notes and history

TAOCP defines the generating function of a sequence in eq. 1.2.9(1) and obtains the product rule of eq. 1.2.9(6) from its operation C. This section proves what TAOCP uses without proof, that the product rule makes the series a ring, and gives the criterion for the inverse. Formal power series have been a standard tool since the nineteenth century. The view of a series as a sequence with a product is that of Wilf's *generatingfunctionology* and of Section 7.1 of *Concrete Mathematics*.

A series that is allowed finitely many negative powers is a Laurent series. With coefficients in a field, the series of this section form an integral domain, as Exercise 3 shows. The inverse of a series is what turns a quotient of two polynomials into a series, the subject of Chapter 3.
