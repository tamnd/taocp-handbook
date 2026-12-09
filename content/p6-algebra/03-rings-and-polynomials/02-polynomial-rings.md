---
title: Polynomial rings
sources: [Sho09, GaGe13, Knu97b]
reads_with: [Sho09:7]
requires: [P1, P2.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Polynomial rings

### Statement

Polynomials are added and multiplied like integers, and like integers they can be divided with a remainder. Division by $x - c$ gives the theorem of the factor, which bounds the number of roots over a domain; with Chapter 1 the bound shows that a finite subgroup of the multiplicative group of a field is cyclic. Horner's rule, interpolation and the formal derivative are further uses.

A polynomial is defined as the list of its coefficients, not as a function; over $\mathbb{Z}/p$ the two differ, as the end of the section shows.

**Definition P6.3.39 (polynomial ring).** Let $R$ be a ring. A polynomial over $R$ is a sequence $(a_0, a_1, a_2, \dots)$ of elements of $R$ in which only finitely many entries are nonzero, written $f = a_0 + a_1 x + a_2 x^2 + \cdots$. The sum is by entries, and the product is $(fg)_k = \sum_{i + j = k} a_i b_j$. The ring of these polynomials is $R[x]$. The degree $\deg f$ of a nonzero polynomial is the largest $i$ with $a_i \ne 0$, and $a_i$ for this $i$ is the leading coefficient. A polynomial is monic when its leading coefficient is $1$. The polynomial $0$ has the degree $-\infty$.

**Example P6.3.40 (a product over $\mathbb{Z}/5$).** In $\mathbb{Z}/5[x]$, $(x^2 + 2x + 3)(3x + 4) = 3x^3 + (4 + 6) x^2 + (8 + 9) x + 12$, and reduced modulo $5$ this is $3x^3 + 0 x^2 + 2x + 2$. The coefficient $10$ of $x^2$ disappears in the reduction.

**Example P6.3.41 (a product over $\mathbb{Z}$).** In $\mathbb{Z}[x]$, $(x + 1)(x^2 - x + 1) = x^3 + 1$. Over $\mathbb{Z}/2$ the polynomial $x^3 + 1$ equals $(x + 1)(x^2 + x + 1)$, since $-1 = 1$. Factorizations depend on the coefficient ring.

The ring $R$ is the set of the polynomials of degree at most $0$, the constants. The ring $R[x]$ is commutative with the identity $1$.

Over $\mathbb{Z}$ the degree of a product is the sum of the degrees. The next proposition says when this survives, and two examples show what happens when it does not.

**Proposition P6.3.42 (degrees).** Let $f, g \in R[x]$ be nonzero. Then $\deg(f + g) \le \max(\deg f, \deg g)$ and $\deg(fg) \le \deg f + \deg g$. If the product of the leading coefficients is not $0$, then $\deg(fg) = \deg f + \deg g$. If $R$ is a domain, this always holds, $R[x]$ is a domain, and $R[x]^{\times} = R^{\times}$.

*Proof.* Everything comes from the top coefficient of the product. For $\deg f = m$ and $\deg g = n$ the coefficient of $x^{m + n}$ in $fg$ is $a_m b_n$, and the coefficients of higher powers are zero, since a term $a_i b_j$ with $i + j > m + n$ has $i > m$ or $j > n$. This gives the second and third statements. In a domain $a_m b_n \ne 0$, so $fg \ne 0$ and $R[x]$ is a domain. If $fg = 1$, then $\deg f + \deg g = 0$, so both are constants, and they are units of $R$. $\square$

**Example P6.3.43 (the degree can drop).** In $\mathbb{Z}/6[x]$, $(2x + 1)(3x + 1) = 6x^2 + 5x + 1 = 5x + 1$ has the degree $1$, not $2$, since $2 \cdot 3 = 0$ in $\mathbb{Z}/6$.

**Example P6.3.44 (a unit that is not constant).** In $\mathbb{Z}/4[x]$, $(1 + 2x)^2 = 1 + 4x + 4x^2 = 1$. So $1 + 2x$ is a unit of degree $1$. The hypothesis that $R$ is a domain is needed for the last statement of the proposition.

Division of integers subtracts multiples of the divisor until the remainder is small. For polynomials the same works when the leading coefficient of the divisor is invertible, because each step then cancels the top term of what is left.

**Theorem P6.3.45 (division with remainder).** Let $g \in R[x]$ be a polynomial whose leading coefficient is a unit of $R$, for example a monic polynomial. For each $f \in R[x]$ there are unique polynomials $q$ and $r$ with $f = qg + r$ and $\deg r < \deg g$.

Lean: for a monic divisor Mathlib has `Polynomial.modByMonic_add_div`, which states $p \bmod_m q + q (p / _m q) = p$ (proved in Mathlib).

*Proof.* For existence, use induction on $\deg f$. If $\deg f < \deg g$, take $q = 0$ and $r = f$. Otherwise let $f$ have the leading term $a x^m$ and $g$ the leading term $b x^n$ with $m \ge n$ and $b$ a unit. The polynomial $f_1 = f - a b^{-1} x^{m - n} g$ has the degree less than $m$, since the terms of degree $m$ cancel. By induction $f_1 = q_1 g + r$ with $\deg r < n$, so $f = (q_1 + a b^{-1} x^{m - n}) g + r$. For uniqueness, let $qg + r = q'g + r'$. Then $(q - q') g = r' - r$. If $q \ne q'$, the left side has degree $\deg(q - q') + n \ge n$, since the leading coefficient of $g$ is a unit and so not a zero divisor. The right side has degree less than $n$. So $q = q'$ and $r = r'$. $\square$

**Example P6.3.46 (division in $\mathbb{Z}[x]$).** Divide $f = x^4 + 3x^3 - x + 5$ by $g = x^2 + x - 2$. The first term of the quotient is $x^2$, and $f - x^2 g = 2x^3 + 2x^2 - x + 5$. The next term is $2x$, and $2x^3 + 2x^2 - x + 5 - 2x g = 3x + 5$. Now the degree $1$ is below $\deg g = 2$, so the division stops with $q = x^2 + 2x$ and $r = 3x + 5$, and the check $(x^2 + 2x)(x^2 + x - 2) + 3x + 5 = x^4 + 3x^3 - 4x + 3x + 5 = f$ holds.

**Example P6.3.47 (division in $\mathbb{Z}/7[x]$).** Divide $f = 3x^4 + 2x^3 + x + 6$ by $g = x^2 + 5$. The quotient is $3x^2 + 2x + 6$ and the remainder is $5x + 4$. The check: $(3x^2 + 2x + 6)(x^2 + 5) = 3x^4 + 2x^3 + 21 x^2 + 10 x + 30 = 3x^4 + 2x^3 + 3x + 2$ modulo $7$, and adding $5x + 4$ gives $3x^4 + 2x^3 + 8x + 6 = 3x^4 + 2x^3 + x + 6$.

**Example P6.3.48 (a divisor that is not monic).** In $\mathbb{Z}/7[x]$ the leading coefficient $3$ of $g = 3x + 1$ is a unit, with the inverse $5$. Dividing $f = 2x^3 + x^2 + 4x + 1$ by $g$ gives $q = 3x^2 + 4x$ and $r = 1$. In $\mathbb{Z}[x]$ the divisor $3x + 1$ does not divide $2x + 1$ in this way, since $3$ is not a unit of $\mathbb{Z}$.

Division by a linear polynomial is the simplest case, and its remainder turns out to be a value.

**Definition P6.3.49 (evaluation, root).** For $f = \sum a_i x^i \in R[x]$ and $c \in R$, the value of $f$ at $c$ is $f(c) = \sum a_i c^i$. An element $c$ is a root of $f$ when $f(c) = 0$.

**Example P6.3.50 (values).** For $f = x^2 - 2$ over $\mathbb{Z}/7$ the values at $0, 1, \dots, 6$ are $5, 6, 2, 0, 0, 2, 6$. The roots are $3$ and $4$.

**Example P6.3.51 (no roots).** The polynomial $x^2 + 1$ over $\mathbb{Z}/3$ has the values $1, 2, 2$ at $0, 1, 2$, so no root. Over $\mathbb{Z}/5$ it has the roots $2$ and $3$.

Evaluation respects both operations.

**Proposition P6.3.52 (evaluation is a homomorphism).** The map $f \mapsto f(c)$ from $R[x]$ to $R$ is a ring homomorphism, so $(f + g)(c) = f(c) + g(c)$ and $(fg)(c) = f(c) g(c)$.

*Proof.* The sum is clear. For the product, $(fg)(c) = \sum_k \sum_{i + j = k} a_i b_j c^k = (\sum a_i c^i)(\sum b_j c^j)$, since $R$ is commutative. $\square$

**Example P6.3.53 (a product of values).** Over $\mathbb{Z}$, $f = x + 1$ and $g = x^2 - x + 1$ have $f(3) = 4$ and $g(3) = 7$, and $(fg)(3) = 3^3 + 1 = 28 = 4 \cdot 7$.

**Example P6.3.54 (values modulo $5$).** Over $\mathbb{Z}/5$ let $f = x^2 + 2x + 3$ and $g = 3x + 4$. At $c = 2$ the values are $f(2) = 11 = 1$ and $g(2) = 10 = 0$. So $(fg)(2) = 0$. The product $3x^3 + 2x + 2$ at $2$ has the value $24 + 4 + 2 = 30 = 0$.

Dividing by $x - c$ turns a root into a factor.

**Theorem P6.3.55 (the factor theorem).** Let $f \in R[x]$ and $c \in R$. Then $f = (x - c) q + f(c)$ for some $q \in R[x]$. In particular $c$ is a root of $f$ if and only if $x - c$ divides $f$.

Lean: `Polynomial.dvd_iff_isRoot` states that $X - C a$ divides $p$ if and only if $a$ is a root of $p$ (proved in Mathlib).

*Proof.* Divide $f$ by $x - c$. The remainder $r$ has degree less than $1$, so it is a constant. Evaluate $f = (x - c) q + r$ at $c$ with the proposition on evaluation: $f(c) = 0 + r$. $\square$

**Example P6.3.56 (the factor).** The polynomial $x^3 - 1$ has the root $1$, and $x^3 - 1 = (x - 1)(x^2 + x + 1)$. Over $\mathbb{Z}/7$ the polynomial $x^2 + x + 1$ has the roots $2$ and $4$, so $x^3 - 1 = (x - 1)(x - 2)(x - 4)$.

**Example P6.3.57 (Horner's rule).** The remainder of $f = 2x^4 - 3x^3 + x - 5$ divided by $x - 3$ is $f(3)$. The synthetic division writes the coefficients $2, -3, 0, 1, -5$ and builds the numbers $b_0 = 2$, $b_k = 3 b_{k-1} + a_k$: they are $2, 3, 9, 28, 79$. So $q = 2x^3 + 3x^2 + 9x + 28$ and $f(3) = 79$. The check by powers: $2 \cdot 81 - 3 \cdot 27 + 3 - 5 = 162 - 81 - 2 = 79$.

Horner's rule evaluates a polynomial of degree $n$ by $n$ products and $n$ sums, and it gives the quotient of the division by $x - c$ at the same time. TAOCP Section 4.6.4 studies how few operations suffice to evaluate a polynomial.

Each root splits off a linear factor, so over a domain a nonzero polynomial has no more roots than its degree.

**Corollary P6.3.58 (the number of roots).** Let $R$ be a domain and $f \in R[x]$ a nonzero polynomial of degree $d$. Then $f$ has at most $d$ roots in $R$.

Lean: `Polynomial.card_roots'` states that the number of roots of $p$, counted with multiplicity, is at most the degree of $p$ (proved in Mathlib).

*Proof.* Split off one root and count the others in the quotient, by induction on $d$. For $d = 0$ the polynomial is a nonzero constant and has no root. For $d \ge 1$, if $f$ has no root, there is nothing to prove. If $f(c) = 0$, write $f = (x - c) q$ with $\deg q = d - 1$. Let $c' \ne c$ be another root. Then $0 = (c' - c) q(c')$ and $c' - c \ne 0$, so $q(c') = 0$ since $R$ is a domain. So the roots of $f$ other than $c$ are roots of $q$, and by induction there are at most $d - 1$ of them. $\square$

**Example P6.3.59 (the bound over a domain).** The polynomial $x^2 - 1$ over $\mathbb{Z}/7$ has the roots $1$ and $6$ only. The polynomial $x^3 - 1$ has the three roots $1, 2, 4$ over $\mathbb{Z}/7$, and over $\mathbb{Z}/5$ only the root $1$. The bound is attained in the first two cases.

**Example P6.3.60 (the bound fails with zero divisors).** The polynomial $x^2 - 1$ over $\mathbb{Z}/8$ has the four roots $1, 3, 5, 7$, and over $\mathbb{Z}/15$ it has the four roots $1, 4, 11, 14$. The polynomial $x^2 + x = x(x + 1)$ over $\mathbb{Z}/6$ has the four roots $0, 2, 3, 5$. In each ring the step from $(c' - c) q(c') = 0$ to $q(c') = 0$ breaks.

In $\mathbb{Z}/p$ the polynomial $x^{p-1} - 1$ has $p - 1$ roots, the largest number the bound allows, so it must factor completely.

**Theorem P6.3.61 (the fundamental relation over $\mathbb{Z}/p$).** For a prime $p$, in $\mathbb{Z}/p[x]$,
$$x^{p-1} - 1 = \prod_{a = 1}^{p-1} (x - a).$$
Consequently $(p - 1)! \equiv -1 \pmod p$, the theorem of Wilson.

*Proof.* Compare two monic polynomials of degree $p - 1$ and read off the constant terms. By the theorem of Fermat each $a \ne 0$ is a root of $x^{p-1} - 1$. By the factor theorem and the bound on the roots, the product of the $p - 1$ different factors $x - a$ divides the polynomial. Both are monic of degree $p - 1$, so they are equal. The constant term is $-1$ on the left and $(-1)^{p-1} (p-1)!$ on the right. For odd $p$ this gives $(p-1)! = -1$. For $p = 2$, $1! = 1 = -1$ modulo $2$. $\square$

**Example P6.3.62 ($p = 7$).** The product $\prod_{a=1}^{6} (x - a)$ over $\mathbb{Z}/7$ equals $x^6 - 1$, as expansion modulo $7$ confirms. Also $6! = 720 = 102 \cdot 7 + 6 \equiv -1$.

**Example P6.3.63 ($p = 11$).** The value $10! = 3628800$ has the remainder $10$ modulo $11$, which is $-1$.

The bound has a consequence for the group $F^{\times}$: few solutions of $x^d = 1$ for each $d$ make a group cyclic.

**Theorem P6.3.64 (finite subgroups of a field).** Let $F$ be a field, or a domain. Each finite subgroup $G$ of the group $F^{\times}$ is cyclic. In particular, $F^{\times}$ is cyclic when $F$ is a finite field.

Lean: `isCyclic_of_injective_ringHom` in `Mathlib/RingTheory/IntegralDomain.lean` proves that a finite group with an injective homomorphism to a domain is cyclic, and the instance `isCyclic_subgroup_units` gives the case of a finite subgroup of the units (proved in Mathlib).

*Proof.* Let $|G| = n$ and let $d$ divide $n$. Each element $x \in G$ with $x^d = 1$ is a root of $x^d - 1$, which has at most $d$ roots in the domain $F$. So the equation $x^d = e$ has at most $d$ solutions in $G$ for each divisor $d$. By the criterion for cyclic groups of Chapter 1, $G$ is cyclic. $\square$

**Example P6.3.65 (the units modulo a prime).** The group $(\mathbb{Z}/7)^{\times}$ is cyclic with the generator $3$, and $(\mathbb{Z}/13)^{\times}$ is cyclic with the generator $2$, which has the order $12$.

**Example P6.3.66 (roots of unity).** The equation $x^4 = 1$ in $\mathbb{Z}/13$ has the four roots $1, 5, 8, 12$. They form a cyclic subgroup of order $4$ with the generator $5$: $5^2 = 25 = -1$, $5^3 = 125 \equiv 8$ and $5^4 \equiv 1$. The element $12 = -1$ has order $2$. The equation $x^4 = 1$ in $\mathbb{Z}/11$ has only the roots $1$ and $10$, since $4 \nmid 10$. Here the group has order $10$ and $\gcd(4, 10) = 2$.

The root bound also shows that $n$ values fix a polynomial of degree less than $n$.

**Theorem P6.3.67 (interpolation).** Let $F$ be a field and let $c_1, \dots, c_n \in F$ be different. For each $y_1, \dots, y_n \in F$ there is exactly one polynomial $f \in F[x]$ with $\deg f < n$ and $f(c_i) = y_i$ for each $i$. It is
$$f = \sum_{i=1}^{n} y_i \prod_{j \ne i} \frac{x - c_j}{c_i - c_j}.$$

*Proof.* Existence is the formula, built from polynomials that are $1$ at one point and $0$ at the others, and uniqueness is the root bound. Each product for $i$ has the value $1$ at $c_i$ and $0$ at each $c_j$ with $j \ne i$, and it has degree $n - 1$. So the sum has the values $y_i$. If $f$ and $f'$ both fit, then $f - f'$ has degree less than $n$ and the $n$ roots $c_1, \dots, c_n$, so it is $0$ by the bound on the roots. $\square$

**Example P6.3.68 (interpolation over $\mathbb{Z}/7$).** The points $(0, 1)$, $(1, 3)$, $(2, 2)$ give the polynomial $f = 1 + 2x^2$: $f(0) = 1$, $f(1) = 3$, $f(2) = 9 = 2$. No other polynomial of degree at most $2$ fits these three values.

**Example P6.3.69 (interpolation over $\mathbb{Q}$).** The points $(0, 1)$, $(1, 2)$, $(2, 5)$ give $f = x^2 + 1$. The formula gives $1 \cdot \frac{(x-1)(x-2)}{2} + 2 \cdot \frac{x(x-2)}{-1} + 5 \cdot \frac{x(x-1)}{2}$, and the sum is $x^2 + 1$.

A polynomial is not the same as the function that it defines. Over $\mathbb{Z}/p$ the polynomial $x^p - x$ is not zero, but it has the value $0$ at each point by the theorem of Fermat, so the polynomials $x^p$ and $x$ define the same function.

The formal derivative detects repeated roots without any limits.

**Definition P6.3.70 (formal derivative).** The derivative of $f = \sum a_i x^i$ is $f' = \sum i a_i x^{i-1}$, where $i a_i$ means the sum of $i$ copies of $a_i$.

**Example P6.3.71 (derivatives).** In $\mathbb{Z}[x]$, $(x^4 + 3x^3 - x + 5)' = 4x^3 + 9x^2 - 1$. In $\mathbb{Z}/5[x]$, $(x^5 + 1)' = 5x^4 = 0$.

**Example P6.3.72 (the derivative of a power).** For each $n$, $(x^n)' = n x^{n-1}$. In characteristic $p$ the derivative of $x^{p}$ is $0$, and the derivative of $x^{p+1}$ is $x^p$. So in positive characteristic a nonconstant polynomial can have derivative $0$.

**Proposition P6.3.73 (the product rule).** $(f + g)' = f' + g'$ and $(fg)' = f' g + f g'$.

Lean: `Polynomial.derivative_mul` (proved in Mathlib).

*Proof.* The sum rule is clear. Both sides of the product rule are bilinear in $(f, g)$, so it is enough to check it for $f = x^m$ and $g = x^n$. Then $(x^{m + n})' = (m + n) x^{m + n - 1}$ and $f'g + fg' = m x^{m + n - 1} + n x^{m + n - 1}$. $\square$

**Theorem P6.3.74 (multiple roots).** Let $c$ be a root of $f$. Then $(x - c)^2$ divides $f$ if and only if $f'(c) = 0$.

*Proof.* Write $f = (x - c) h$. Then $f' = h + (x - c) h'$, so $f'(c) = h(c)$. The polynomial $(x - c)^2$ divides $f$ if and only if $x - c$ divides $h$, which is $h(c) = 0$ by the factor theorem. $\square$

**Example P6.3.75 (a double root).** Over $\mathbb{Z}/5$ the polynomial $f = (x - 1)^2 (x + 2) = x^3 + 2x + 2$ has the derivative $f' = 3x^2 + 2$. The roots of $f$ are $1$ and $3$, and the roots of $f'$ are $1$ and $4$. Only $1$ is a root of both, and it is the double root.

**Example P6.3.76 (a root of $x^5 - 1$ in characteristic $5$).** Over $\mathbb{Z}/5$ the derivative of $x^5 - 1$ is $0$, and $x^5 - 1 = (x - 1)^5$. The root $1$ is a root of multiplicity $5$, and the derivative vanishes at it.

### Examples

**Example P6.3.77 (the roots of a quartic).** Over $\mathbb{Z}/13$ the polynomial $x^4 - 1$ has the four roots $1, 5, 8, 12$, so $x^4 - 1 = (x - 1)(x - 5)(x - 8)(x - 12)$. Over $\mathbb{Z}/7$ it has the two roots $1$ and $6$, and the factor $x^2 + 1$ has no root, since $-1$ is not a square modulo $7$.

**Example P6.3.78 (one root only).** Let $f = x^3 - 2x + 5$ over $\mathbb{Z}/11$. The values at $0, 1, \dots, 10$ are $5, 4, 9, 4, 6, 10, 0, 4, 6, 1, 6$, so $6$ is the only root. Division by $x - 6$ gives $f = (x - 6)(x^2 + 6x + 1)$. The quadratic factor has the discriminant $36 - 4 = 32 \equiv 10$, and $10$ is not a square modulo $11$, since the squares are $1, 3, 4, 5, 9$. So the quadratic has no root, and $f$ has exactly one.

### Exercises

Exercises 1 to 5 practise the degree rules and the division; Exercise 4 tests the hypothesis on the divisor. Exercises 6 to 10 use the root bound and the derivative, and Exercises 6 and 10 show what fails without a domain. Exercises 11 and 12 lead further.

1. [M15] Compute $(x^2 + 2x + 4)(4x + 3)$ in $\mathbb{Z}/5[x]$, and show that $1 + 3x$ is a unit of $\mathbb{Z}/9[x]$.
2. [M20] Prove that $\deg(fg) = \deg f + \deg g$ over a domain, and that $R[x]^{\times} = R^{\times}$ then. Show by an example that the second statement fails when $R$ is not a domain.
3. [M20] Divide $x^5 - 2x^2 + 7$ by $x^2 - 3x + 1$ in $\mathbb{Z}[x]$, and $2x^4 + 4x^3 + x + 3$ by $x^2 + x + 3$ in $\mathbb{Z}/5[x]$.
4. [M20] Prove that the quotient and the remainder in the division with remainder are unique when the leading coefficient of the divisor is a unit. Give an example in $\mathbb{Z}/6[x]$ with a divisor whose leading coefficient is a zero divisor, where a quotient does not exist or is not unique.
5. [M20] Use Horner's rule to compute $f(2)$ for $f = x^5 - 4x^3 + 6x - 7$, and give the quotient of $f$ by $x - 2$.
6. [M20] Find all roots of $x^2 - 1$ in $\mathbb{Z}/21$ and in $\mathbb{Z}/p$ for a prime $p$, and explain the difference.
7. [M22] Prove the theorem of Wilson for $p = 13$ by the factorization of $x^{12} - 1$, and give a second proof by pairing each $a$ with its inverse.
8. [M22] Find the polynomial of degree at most $2$ over $\mathbb{Z}/11$ through the points $(0, 3)$, $(1, 4)$, $(3, 2)$ by the formula, and prove that a polynomial of degree less than $p$ over $\mathbb{Z}/p$ that is zero at each point is the zero polynomial.
9. [M25] Prove the product rule for the formal derivative, and show that $c$ is a root of multiplicity at least $2$ of $f = (x - 1)^2(x + 2)$ over $\mathbb{Z}/5$ by the derivative.
10. [M20] Find a polynomial of degree $2$ over $\mathbb{Z}/6$ with four roots, and explain why this does not contradict the bound on the number of roots.
11. [M25] Find the solutions of $x^3 = 1$ in $\mathbb{Z}/13$ and a generator of the group that they form. Find the number of solutions of $x^8 = 1$ and of $x^5 = 1$ in $\mathbb{Z}/17$, and of $x^6 = 1$ in $\mathbb{Z}/19$.
12. [M22] Prove that $x^p - x$ is not the zero polynomial in $\mathbb{Z}/p[x]$ although it defines the zero function, and factor $x^9 - x$ over $\mathbb{Z}/3$ into irreducible polynomials.

### Lean

Mathlib defines a polynomial by its coefficients, as here, and proves division by a monic polynomial, the factor theorem, the root bound over a domain, the product rule and the cyclicity of finite groups of units of a domain. The rest is proved on paper only.

### Notes and history

The theorem of the factor is in the Géométrie of Descartes, of 1637. Waring published the theorem of Wilson in 1770, crediting it to Wilson, and Lagrange gave the first published proof in 1771. TAOCP Section 4.6.1 treats the division of polynomials and the pseudo-division for the case of a leading coefficient that is not a unit, and Section 4.6.4 treats the evaluation by Horner's rule and its improvements, and interpolation. `Sho09` develops the same results in the chapter on polynomial arithmetic, and `GaGe13` gives the division with remainder with its cost in Chapter 2.
