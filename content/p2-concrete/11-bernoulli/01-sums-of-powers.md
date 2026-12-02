---
title: Sums of powers
sources: [GKP94, Knu97]
reads_with: [GKP94:6.5]
requires: [P1, P2.2, P2.3, P2.6, P2.8]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Sums of powers

### Statement

Chapter 2 found $\sum k$, $\sum k^2$ and $\sum k^3$ one at a time with the perturbation method. The method does not depend on the exponent, so it treats the sum of the $m$th powers for every $m$ at once: the sum is a polynomial in the upper limit, a recurrence computes it, and a symmetry explains why the polynomials factor as they do.

The limits of the sum differ by one from Chapter 2, so the convention comes first.

**Definition P2.11.1 (the sum of powers).** For integers $m \ge 0$ and $n \ge 0$ let
$$S_m(n) = \sum_{0 \le k < n}k^m,$$
with the rule $0^0 = 1$. So $S_0(n) = n$. The sum stops at $n - 1$, while Chapter 2 sums up to $n$, so its sum is $S_m(n+1)$.

**Example P2.11.2.** $S_1(5) = 0 + 1 + 2 + 3 + 4 = 10$ and $S_2(5) = 0 + 1 + 4 + 9 + 16 = 30$.

**Example P2.11.3.** $S_3(4) = 0 + 1 + 8 + 27 = 36$ and $S_4(5) = 0 + 1 + 16 + 81 + 256 = 354$.

The perturbation method sums $(k+1)^{m+1} - k^{m+1}$ in two ways: it telescopes, and by the binomial theorem it is a combination of powers of $k$, so $S_m$ can be solved for.

**Theorem P2.11.4 (the recurrence for power sums).** For every $m \ge 0$ and $n \ge 0$,
$$(m+1)S_m(n) = n^{m+1} - \sum_{j=0}^{m-1}\binom{m+1}{j}S_j(n).$$

Lean: Mathlib `sum_range_pow` gives the closed form of Section 11.2; the recurrence is not stated by name.

*Proof.* The sum $\sum_{0 \le k < n}\bigl((k+1)^{m+1} - k^{m+1}\bigr)$ telescopes to $n^{m+1} - 0^{m+1} = n^{m+1}$. By the binomial theorem, $(k+1)^{m+1} - k^{m+1} = \sum_{j=0}^{m}\binom{m+1}{j}k^j$, also for $k = 0$ with the rule $0^0 = 1$. Sum over $k$ to get $n^{m+1} = \sum_{j=0}^{m}\binom{m+1}{j}S_j(n)$. The term with $j = m$ is $(m+1)S_m(n)$. Move the other terms to the left side. $\square$

**Example P2.11.5.** For $m = 3$: $4S_3(n) = n^4 - S_0(n) - 4S_1(n) - 6S_2(n)$. With $S_0 = n$, $S_1 = \frac{n(n-1)}{2}$ and $S_2 = \frac{n(n-1)(2n-1)}{6}$ this is $n^4 - n - 2n(n-1) - n(n-1)(2n-1) = n^4 - 2n^3 + n^2 = n^2(n-1)^2$. So $S_3(n) = \frac{n^2(n-1)^2}{4}$. For $n = 4$ this is $\frac{16 \cdot 9}{4} = 36$.

**Example P2.11.6.** For $m = 4$: $5S_4(n) = n^5 - n - 5\frac{n(n-1)}{2} - 10\frac{n(n-1)(2n-1)}{6} - 10\frac{n^2(n-1)^2}{4}$. Expand the right side: it is $n^5 - \frac52n^4 + \frac53n^3 - \frac16n$. So $S_4(n) = \frac{n^5}{5} - \frac{n^4}{2} + \frac{n^3}{3} - \frac{n}{30}$. For $n = 5$ this is $625 - 312.5 + 41.667 - 0.1667 = 354$.

The recurrence also gives the form of the answer.

**Theorem P2.11.7 (power sums are polynomials).** For every $m \ge 0$ there is a polynomial $P_m(x)$ with rational coefficients, of degree $m + 1$ with leading coefficient $\frac1{m+1}$ and with $P_m(0) = 0$, such that $S_m(n) = P_m(n)$ for all integers $n \ge 0$. Also $P_m(x+1) - P_m(x) = x^m$ for all $x$.

Lean: Mathlib `sum_range_pow` states the polynomial in closed form (proved in Mathlib).

*Proof.* Induct on $m$, since the recurrence expresses $S_m$ through earlier sums. For $m = 0$, $P_0(x) = x$. Let $m \ge 1$ and assume the claim for all $j < m$. The right side of the recurrence is $n^{m+1}$ minus a combination of polynomials of degree at most $m$. It is a polynomial of degree $m + 1$ with leading coefficient $1$, and the division by $m + 1$ gives the leading coefficient $\frac1{m+1}$. It is $0$ at $n = 0$ since every $S_j(0)$ is an empty sum. The identity $S_m(n+1) - S_m(n) = n^m$ holds for all integers $n \ge 0$. Both sides are polynomials in $n$, and a polynomial that is zero at infinitely many points is zero. So the identity holds for all $x$. $\square$

From now on $S_m(x)$ means the polynomial $P_m(x)$, for every real or complex $x$.

**Example P2.11.8.** The table lists the first polynomials with their factored forms, which the symmetry below explains.
$$\begin{array}{c|l|l} m & S_m(n) & \text{factored} \\ \hline 0 & n & n \\ 1 & \frac12n^2 - \frac12n & \frac12n(n-1) \\ 2 & \frac13n^3 - \frac12n^2 + \frac16n & \frac16n(n-1)(2n-1) \\ 3 & \frac14n^4 - \frac12n^3 + \frac14n^2 & \frac14n^2(n-1)^2 \\ 4 & \frac15n^5 - \frac12n^4 + \frac13n^3 - \frac1{30}n & \frac1{30}n(n-1)(2n-1)(3n^2 - 3n - 1) \\ 5 & \frac16n^6 - \frac12n^5 + \frac5{12}n^4 - \frac1{12}n^2 & \frac1{12}n^2(n-1)^2(2n^2 - 2n - 1) \\ 6 & \frac17n^7 - \frac12n^6 + \frac12n^5 - \frac16n^3 + \frac1{42}n & \frac1{42}n(n-1)(2n-1)(3n^4 - 6n^3 + 3n + 1) \end{array}$$
For example, $1^2 + \cdots + 100^2 = S_2(101) = \frac{101 \cdot 100 \cdot 201}{6} = 338350$ and $1^3 + \cdots + 100^3 = S_3(101) = \frac{101^2 \cdot 100^2}{4} = 25502500 = 5050^2$.

Falling powers give a second route, through Chapters 3 and 8.

**Theorem P2.11.9 (power sums by falling powers).** For every $m \ge 0$,
$$S_m(n) = \sum_{j=0}^{m}{m \brace j}\frac{n^{\underline{j+1}}}{j+1}.$$

Lean: Mathlib `Nat.pow_eq_sum_stirlingSecond_mul_descFactorial` for the first step (proved in Mathlib).

*Proof.* By the theorem on powers in falling powers of Section 8.1, $k^m = \sum_j{m \brace j}k^{\underline j}$. By the fundamental theorem of finite calculus of Chapter 3, $\sum_{0 \le k < n}k^{\underline j} = \frac{n^{\underline{j+1}}}{j+1}$. Sum the first equation over $0 \le k < n$. $\square$

**Example P2.11.10.** For $m = 2$ the numbers ${2 \brace 1} = {2 \brace 2} = 1$ give $S_2(n) = \frac{n(n-1)}{2} + \frac{n(n-1)(n-2)}{3} = \frac{n(n-1)(3 + 2n - 4)}{6} = \frac{n(n-1)(2n-1)}{6}$.

**Example P2.11.11.** For $m = 4$ the numbers ${4 \brace j}$ for $j = 1, 2, 3, 4$ are $1, 7, 6, 1$. So $S_4(n) = \frac{n^{\underline2}}{2} + \frac{7n^{\underline3}}{3} + \frac{6n^{\underline4}}{4} + \frac{n^{\underline5}}{5}$. At $n = 5$ the falling powers are $5^{\underline2} = 20$, $5^{\underline3} = 60$, $5^{\underline4} = 120$ and $5^{\underline5} = 120$, so the sum is $10 + 140 + 180 + 24 = 354$.

The same formula shows the top of the polynomial, since only the last two falling powers reach degree $m$.

**Theorem P2.11.12 (the first two terms).** For every $m \ge 1$,
$$S_m(n) = \frac{n^{m+1}}{m+1} - \frac{n^m}{2} + (\text{terms of degree at most } m - 1).$$

Lean: not stated.

*Proof.* The term for $j \le m - 2$ has degree $j + 1 \le m - 1$. The term for $j = m$ is $\frac{n^{\underline{m+1}}}{m+1} = \frac{n(n-1)\cdots(n-m)}{m+1}$, and the coefficient of $n^m$ in the product is $-(1 + 2 + \cdots + m) = -\frac{m(m+1)}{2}$. So this term gives $\frac{n^{m+1}}{m+1} - \frac m2n^m + \cdots$. The term for $j = m - 1$ is ${m \brace m-1}\frac{n^{\underline m}}{m}$ with ${m \brace m-1} = \binom m2$, and it gives $\frac{m-1}{2}n^m + \cdots$. The sum of the coefficients of $n^m$ is $-\frac m2 + \frac{m-1}{2} = -\frac12$. $\square$

**Example P2.11.13.** In the table, $S_5(n)$ starts with $\frac16n^6 - \frac12n^5$ and $S_6(n)$ starts with $\frac17n^7 - \frac12n^6$. For $m = 1$ the polynomial $\frac12n^2 - \frac12n$ has no other term.

In the table, the polynomials for odd $m \ge 3$ are polynomials in $n(n-1)$, and those for even $m$ carry the factor $2n - 1$. One symmetry explains both.

**Theorem P2.11.14 (symmetry of the power sums).** For every $m \ge 1$, as polynomials,
$$S_m(1 - x) = (-1)^{m+1}S_m(x).$$

Lean: not stated.

*Proof.* The polynomial $Q(x) = (-1)^{m+1}S_m(1-x)$ satisfies the same difference equation as $S_m$ and vanishes at $0$, and these two conditions fix a polynomial. Write $P = S_m$. The equation $P(y + 1) - P(y) = y^m$ with $y = -x$ gives $P(1 - x) - P(-x) = (-x)^m$. So $Q(x+1) - Q(x) = (-1)^{m+1}\bigl(P(-x) - P(1-x)\bigr) = (-1)^{m+1}\cdot(-1)(-x)^m = x^m$. Then $Q - P$ takes the same value at $x$ and at $x + 1$, for every $x$. A polynomial with this property is constant. At $x = 0$: $P(0) = 0$, and $Q(0) = (-1)^{m+1}P(1) = (-1)^{m+1}0^m = 0$, because $m \ge 1$. So $Q = P$. $\square$

**Corollary P2.11.15 (the factors of the power sums).** Let $m \ge 1$. Then $x(x-1)$ divides $S_m(x)$. If $m$ is even, $2x - 1$ divides $S_m(x)$. If $m$ is odd, $S_m(x) = g(x(x-1))$ for a polynomial $g$.

Lean: not stated.

*Proof.* The symmetry is a reflection about $x = \frac12$: it forces a zero there when it changes the sign, and an even polynomial in $x - \frac12$ when it does not. First, $S_m(0) = 0$ and $S_m(1) = 0^m = 0$. If $m$ is even, the symmetry at $x = \frac12$ gives $S_m(\frac12) = -S_m(\frac12)$, so $S_m(\frac12) = 0$. If $m$ is odd, $S_m(\frac12 + t) = S_m(\frac12 - t)$, so $S_m(\frac12 + t)$ is a polynomial in $t$ with only even powers, that is a polynomial in $t^2 = (x - \frac12)^2 = x(x-1) + \frac14$. $\square$

**Example P2.11.16.** $S_3(x) = \frac14u^2$ and $S_5(x) = \frac1{12}u^2(2u - 1)$ with $u = x(x-1)$. These are the entries of the table. For even $m$, the table has $S_2$ and $S_4$ with the factor $2x - 1$. The values $S_2(-1) = \frac{(-1)(-2)(-3)}{6} = -1$ and $S_2(2) = 1$ satisfy $S_2(1 - 2) = -S_2(2)$.

### Proof

A telescoping sum gives the recurrence and the polynomial, the change of basis of Chapter 8 gives the first terms, and the difference equation $P(x+1) - P(x) = x^m$ with $P(0) = 0$ gives the symmetry. That equation has only one polynomial solution, because the difference of two solutions is a constant that vanishes at $0$. Section 11.2 finds all the coefficients.

### Examples

**Example P2.11.17.** Other sums reduce to the table by expansion, as for the odd squares: $\sum_{k=1}^{n}(2k-1)^2 = \sum_{k=1}^n(4k^2 - 4k + 1) = 4S_2(n+1) - 4S_1(n+1) + n$. With the table, $4S_2(n+1) = \frac{2n(n+1)(2n+1)}{3}$ and $4S_1(n+1) = 2n(n+1)$. The sum is $\frac{2n(n+1)(2n+1)}{3} - 2n(n+1) + n = \frac{n(2n-1)(2n+1)}{3}$. For $n = 3$: $1 + 9 + 25 = 35 = \frac{3 \cdot 5 \cdot 7}{3}$.

**Example P2.11.18.** For large $n$ the first two terms show that $S_m(n)\big/n^{m+1} \to \frac1{m+1}$ and that $\bigl(S_m(n) - \frac{n^{m+1}}{m+1}\bigr)\big/n^m \to -\frac12$. The sum $S_m(n)$ is close to the integral $\int_0^n x^m\,dx = \frac{n^{m+1}}{m+1}$, and the correction $-\frac12n^m$ is minus half of the term $n^m$ that the sum leaves out, as in the trapezoid rule of C1 Section 1.2.11.2.

### Exercises

Exercises 1 and 2 practise the recurrence and the table, Exercises 3 and 7 use the table to prove identities, and Exercises 5 and 8 do the same work with falling powers. Exercise 4 tests the symmetry, Exercise 6 asks for the polynomial $g$ that the corollary only promises, and Exercises 9 and 10 rest on the first two terms and on uniqueness.

1. [10] Compute $S_3(5)$ and $S_4(6)$ by addition and by the table.
2. [M15] Use the recurrence for power sums to find $S_4(n)$ from $S_0, \dots, S_3$.
3. [M20] Prove that $S_3(n) = S_1(n)^2$.
4. [M15] Evaluate $S_2(-1)$, $S_2(-2)$ and $S_2(-3)$, and compare them with $S_2(2)$, $S_2(3)$ and $S_2(4)$ by the symmetry.
5. [M20] Write $S_4(n)$ in falling powers of $n$ and expand it. Check it for $n = 4$.
6. [M20] Find the polynomial $g$ with $S_7(n) = g(n(n-1))$, which exists by the corollary on the factors of the power sums.
7. [M20] Prove that $\sum_{k=1}^n(2k-1)^3 = n^2(2n^2 - 1)$ with the table.
8. [M20] Prove that $\sum_{k=1}^nk(k+1)(k+2) = \frac{n(n+1)(n+2)(n+3)}{4}$ with falling powers.
9. [HM20] Find $\lim_{n\to\infty}S_m(n)/n^{m+1}$ and $\lim_{n\to\infty}\bigl(S_m(n) - \frac{n^{m+1}}{m+1}\bigr)/n^m$.
10. [M20] Prove that there is only one polynomial $P$ with $P(0) = 0$ and $P(x+1) - P(x) = x^m$, and use it to show that $\frac{n^2(n-1)^2}{4}$ is $S_3(n)$ without the recurrence.

### Lean

Mathlib proves Faulhaber's formula for the sum of the $p$th powers of $0, \dots, n-1$, with the Bernoulli numbers as coefficients, which is the closed form of Section 11.2. It also proves the change from powers to falling powers with Stirling numbers, the first step of Theorem P2.11.9. The recurrence of this section, the symmetry and the factors of the polynomials are not stated in Lean.

### Notes and history

The sums of the first powers are very old, and the sum of the cubes is in the work of Aryabhata around the year 500. Johann Faulhaber printed formulas for the sums of the first powers up to a high exponent in 1631, and Jakob Bernoulli gave the rule for every exponent in his *Ars conjectandi* (1713). The method of this section is the perturbation method of Chapter 2. The name *Faulhaber's formula* is now used for the closed form of Section 11.2.

TAOCP does not print the table of the power sums. It obtains the closed form from Euler's summation formula with $f(x) = x^m$. The proofs here follow GKP94 Section 6.5, with the symmetry and the factors added.
