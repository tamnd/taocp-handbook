---
title: Difference tables and Newton's formula
sources: [GKP94, Knu97]
reads_with: [GKP94:5.3, GKP94:2.6]
requires: [P1, P2.1, P2.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Difference tables and Newton's formula

### Statement

An arbitrary polynomial such as $k^4$ is not among the functions whose indefinite sums Sections 3.1 and 3.2 recognize. Calculus rewrites a function through its derivatives at one point, by Taylor's formula; the discrete analogue rewrites it through its repeated differences at one point. The values $f(0), f(1), f(2), \dots$ with their repeated differences form a triangle of numbers, the difference table. Its left edge, the numbers $\Delta^k f(0)$, determines $f$ at every nonnegative integer, and for a polynomial it determines $f$ everywhere. The result is Newton's forward formula, which turns the sum of any polynomial into a sum of binomial coefficients, and Section 3.1 can do that sum.

**Definition P2.3.45 (difference table).** Let $f$ be a function on the integers $x \ge 0$. The *difference table* of $f$ is the array whose row $j$, for $j = 0, 1, 2, \dots$, is the sequence $\Delta^j f(0), \Delta^j f(1), \Delta^j f(2), \dots$. Row $0$ is the sequence of values of $f$. Each entry of row $j + 1$ is the entry above it on the right minus the entry above it on the left. The *left edge* of the table is the sequence $\Delta^0 f(0), \Delta^1 f(0), \Delta^2 f(0), \dots$.

Lean: Mathlib `Δ_[1]^[j] f x`, the iterate of `fwdDiff 1`.

**Example P2.3.46.** The cube is the model case: its table ends in a row of constants. The table of $f(x) = x^3$ for $0 \le x \le 5$ is

| row | | | | | | |
|---|---|---|---|---|---|---|
| $f$ | $0$ | $1$ | $8$ | $27$ | $64$ | $125$ |
| $\Delta f$ | $1$ | $7$ | $19$ | $37$ | $61$ | |
| $\Delta^2 f$ | $6$ | $12$ | $18$ | $24$ | | |
| $\Delta^3 f$ | $6$ | $6$ | $6$ | | | |
| $\Delta^4 f$ | $0$ | $0$ | | | | |

The third row is constant and equal to $3! = 6$, and the fourth row is $0$. The left edge is $0, 1, 6, 6, 0, \dots$.

**Example P2.3.47.** Two functions that are not polynomials show what the table looks like when it never ends. The table of $f(x) = 2^x$ has every row equal to $1, 2, 4, 8, \dots$, since $\Delta 2^x = 2^x$, and its left edge is $1, 1, 1, \dots$. The table of $f(x) = (-1)^x$ has row $j$ equal to $(-2)^j (-1)^x$, since $\Delta (-1)^x = -2 (-1)^x$, so the rows grow and never become $0$.

Repeated differences have a closed form in the values, and values have one in the differences; both are binomial expansions.

**Theorem P2.3.48 (powers of the difference and shift operators).** Let $f$ be a function, $x$ a point of its domain and $n \ge 0$ an integer. Then

$$\Delta^n f(x) = \sum_{0 \le k \le n} \binom{n}{k} (-1)^{n-k} f(x+k), \qquad f(x+n) = \sum_{0 \le k \le n} \binom{n}{k} \Delta^k f(x).$$

Lean: Mathlib `fwdDiff_iter_eq_sum_shift` and `shift_eq_sum_fwdDiff_iter` (proved in Mathlib).

*Proof.* Both formulas are proved by induction on $n$, and the step is Pascal's rule: one more difference or shift splits every term into two, and equal terms are collected. Both formulas hold for $n = 0$. Suppose the second holds for $n$, at every point. Then $f(x + n + 1)$ is the formula for $n$ at the point $x + 1$:

$$f(x+1+n) = \sum_{k} \binom{n}{k} \Delta^k f(x+1) = \sum_k \binom{n}{k} \bigl(\Delta^k f(x) + \Delta^{k+1} f(x)\bigr),$$

since $\Delta^k f(x+1) = \Delta^k f(x) + \Delta \Delta^k f(x)$. Collect the terms with $\Delta^k f(x)$: the coefficient is $\binom{n}{k} + \binom{n}{k-1} = \binom{n+1}{k}$, by Pascal's rule (Section 3.1). This is the formula for $n + 1$. The first formula has the same proof: suppose it holds for $n$, and write $\Delta^{n+1} f(x) = \Delta^n f(x+1) - \Delta^n f(x)$. The formula for $n$ at the two points gives $\sum_k \binom{n}{k} (-1)^{n-k} f(x+1+k) - \sum_k \binom{n}{k} (-1)^{n-k} f(x+k)$. The coefficient of $f(x+k)$ is $\binom{n}{k-1} (-1)^{n-k+1} + \binom{n}{k} (-1)^{n+1-k} = \binom{n+1}{k} (-1)^{n+1-k}$. $\square$

In operator form the theorem says $\Delta^n = (E - I)^n$ and $E^n = (I + \Delta)^n$, expanded by the binomial theorem. That is legal because $E$ and $I$ commute, and the proof above checks it without the language of operators.

To see what the table of a polynomial looks like, use the basis of falling powers, on which $\Delta$ acts as $d/dx$ acts on ordinary powers.

**Lemma P2.3.49 (falling powers form a basis).** Let $f$ be a polynomial of degree $d \ge 0$ with leading coefficient $a$. There are unique numbers $c_0, \dots, c_d$ with

$$f(x) = \sum_{0 \le j \le d} c_j \, x^{\underline{j}},$$

and $c_d = a$.

Lean: not yet stated in this form; Mathlib proves that `descPochhammer R j` is monic of degree $j$ (`monic_descPochhammer`, `descPochhammer_natDegree`).

*Proof.* The idea is that the falling power $x^{\underline{j}}$ has degree exactly $j$ and leading coefficient $1$, so subtracting a multiple of it removes the top term, as in the division of polynomials. Use induction on $d$. For $d = 0$, $f = a = a \, x^{\underline{0}}$. For $d \ge 1$, the polynomial $x^{\underline{d}}$ has degree $d$ and leading coefficient $1$. So $f - a \, x^{\underline{d}}$ has degree less than $d$ (or is $0$), and the induction hypothesis writes it in falling powers of degree less than $d$. For uniqueness, suppose $\sum_{j \le d} c_j x^{\underline{j}} = 0$ with some $c_j \ne 0$, and let $j_0$ be the largest such $j$. The left side has degree $j_0$ and leading coefficient $c_{j_0} \ne 0$, which is impossible. $\square$

**Theorem P2.3.50 ($n$th difference of a polynomial).** Let $f$ be a polynomial of degree $d \ge 1$ with leading coefficient $a$. Then $\Delta f$ is a polynomial of degree $d - 1$ with leading coefficient $d a$. So $\Delta^d f$ is the constant $d! \, a$, and $\Delta^n f = 0$ for $n > d$.

Lean: Mathlib `Polynomial.fwdDiff_iter_degree_eq_factorial`, `Polynomial.fwdDiff_iter_eq_zero_of_degree_lt`, `fwdDiff_iter_eq_factorial` and `fwdDiff_iter_pow_eq_zero_of_lt` (proved in Mathlib).

*Proof.* Each difference lowers the degree by one, because $\Delta$ lowers every falling power by one and multiplies it by its exponent. Write $f = \sum_{j \le d} c_j x^{\underline{j}}$ with $c_d = a$, by the lemma. By the theorem on the difference of a falling power, $\Delta f = \sum_{1 \le j \le d} j c_j x^{\underline{j-1}}$. Its term of highest degree is $d a \, x^{\underline{d-1}}$, so $\Delta f$ has degree $d - 1$ and leading coefficient $d a$. Apply this $d$ times: $\Delta^d f$ has degree $0$ and leading coefficient $d! \, a$, so it is that constant. One more difference gives $0$. $\square$

**Corollary P2.3.51 (alternating sums of a polynomial).** Let $n \ge 0$ and let $f(x) = b_0 + b_1 x + \cdots + b_n x^n$ be a polynomial of degree at most $n$. Then

$$\sum_{0 \le k \le n} \binom{n}{k} (-1)^{n-k} f(k) = n! \, b_n.$$

In particular, $\sum_{k} \binom{n}{k} (-1)^k k^j = 0$ for $0 \le j < n$. This is equation 1.2.6(34).

Lean: Mathlib `fwdDiff_iter_sum_mul_pow_eq_zero` (the case $b_n = 0$) and `Polynomial.fwdDiff_iter_degree_eq_factorial`, with `fwdDiff_iter_eq_sum_shift` (proved in Mathlib).

*Proof.* The claim is the theorem on the $n$th difference, since by the theorem on powers of the difference operator, the left side is $\Delta^n f(0)$. If $b_n \ne 0$, then $f$ has degree $n$ and the last theorem gives $\Delta^n f = n! \, b_n$ (for $n = 0$ both sides are $b_0$). If $b_n = 0$, then $f$ has degree less than $n$ and $\Delta^n f = 0 = n! \, b_n$. $\square$

For a polynomial the edge is finite, and the expansion of the values in the edge then holds at every number $x$, not only at the integers.

**Theorem P2.3.52 (Newton's forward formula).** Let $f$ be a function on the integers $x \ge 0$. Then for each integer $n \ge 0$,

$$f(n) = \sum_{0 \le k \le n} \Delta^k f(0) \binom{n}{k}.$$

If $f$ is a polynomial of degree at most $d$, then $f(x) = \sum_{0 \le k \le d} \Delta^k f(0) \binom{x}{k}$ for every number $x$.

Lean: Mathlib `shift_eq_sum_fwdDiff_iter` (the first statement, proved in Mathlib); the identity of polynomials is not yet stated.

*Proof.* The first statement is the theorem on powers of the shift operator at $x = 0$. The second needs an extra idea: two polynomials of degree at most $d$ that agree at infinitely many points are equal. For the second statement, let $g(x) = \sum_{k \le d} \Delta^k f(0) \binom{x}{k}$. This is a polynomial of degree at most $d$. For $n \ge 0$, the first statement gives $f(n) = \sum_{k \le n} \Delta^k f(0) \binom{n}{k}$. The terms with $k > d$ vanish because $\Delta^k f = 0$ for $k > d$, and the terms with $n < k \le d$ vanish because $\binom{n}{k} = 0$. So $f(n) = g(n)$ for every integer $n \ge 0$. The polynomial $f - g$ has degree at most $d$ and infinitely many roots, so it is $0$. $\square$

The formula is the discrete form of Taylor's formula $f(x) = \sum_k f^{(k)}(0) \frac{x^k}{k!}$. In finite calculus the role of $\frac{x^k}{k!}$ is played by $\frac{x^{\underline{k}}}{k!} = \binom{x}{k}$, and the role of the derivatives is played by the differences.

Newton's formula expresses a function in binomial coefficients, whose indefinite sums Section 3.1 knows, so it yields a formula for sums that needs only the edge of the table.

**Corollary P2.3.53 (Newton's formula for sums).** Let $f$ be a function on the integers $x \ge 0$. Then for each integer $n \ge 0$,

$$\sum_{0 \le k < n} f(k) = \sum_{0 \le j < n} \binom{n}{j+1} \Delta^j f(0).$$

Lean: Mathlib `sum_range_shift_eq_sum_fwdDiff_iter` (proved in Mathlib).

*Proof.* The proof substitutes Newton's formula into the sum and exchanges the two sums, so that the sum over $k$ comes first and is a sum of binomial coefficients over the upper index. Put Newton's formula into the sum and change the order of summation:

$$\sum_{0 \le k < n} f(k) = \sum_{0 \le k < n} \sum_{0 \le j \le k} \Delta^j f(0) \binom{k}{j} = \sum_{0 \le j < n} \Delta^j f(0) \sum_{j \le k < n} \binom{k}{j}.$$

The inner sum is $\sum_{0 \le k < n} \binom{k}{j} = \binom{n}{j+1}$, by the corollary on sums over the upper index (Section 3.1), since the terms with $k < j$ are $0$. $\square$

The proof shows the method of the chapter in full: table, edge, falling powers, sum.

**Theorem P2.3.54 (sums of squares and cubes).** For each integer $n \ge 0$,

$$\sum_{0 \le k < n} k^2 = \frac{n(n-1)(2n-1)}{6}, \qquad \sum_{0 \le k < n} k^3 = \Bigl(\frac{n(n-1)}{2}\Bigr)^2.$$

Equivalently, $\sum_{1 \le k \le n} k^2 = \frac{1}{3} n \bigl(n + \frac{1}{2}\bigr)(n+1)$, which is equation 1.2.6(12).

Lean: Mathlib `Finset.sum_range_id_mul_two` for the first powers; the sums of squares and cubes are not yet stated in this form.

*Proof.* First express $x^2$ and $x^3$ in falling powers, from the left edges of their tables, then sum with the corollary on sums of falling powers. The difference table of $x^2$ at $0, 1, 2$ is $0, 1, 4$; $1, 3$; $2$, with left edge $0, 1, 2$. Newton's formula gives $x^2 = \binom{x}{1} + 2\binom{x}{2} = x^{\underline{1}} + x^{\underline{2}}$. The table of Example P2.3.46 has left edge $0, 1, 6, 6$ for $x^3$, so $x^3 = \binom{x}{1} + 6\binom{x}{2} + 6\binom{x}{3} = x^{\underline{1}} + 3 x^{\underline{2}} + x^{\underline{3}}$. Summing term by term then gives

$$\sum_{0 \le k < n} k^2 = \frac{n^{\underline{2}}}{2} + \frac{n^{\underline{3}}}{3} = \frac{n(n-1)}{6}\bigl(3 + 2(n-2)\bigr) = \frac{n(n-1)(2n-1)}{6},$$

$$\sum_{0 \le k < n} k^3 = \frac{n^{\underline{2}}}{2} + n^{\underline{3}} + \frac{n^{\underline{4}}}{4} = \frac{n(n-1)}{4}\bigl(2 + 4(n-2) + (n-2)(n-3)\bigr) = \frac{n^2 (n-1)^2}{4}.$$

For the second form of the squares, replace $n$ by $n + 1$: $\frac{(n+1) n (2n+1)}{6} = \frac{1}{3} n (n + \frac{1}{2})(n+1)$. $\square$

The same method sums $k^m$ for any $m$: find the left edge of the table of $x^m$, write $x^m$ in falling powers and sum. The coefficients that appear are the Stirling numbers of the second kind, $x^m = \sum_k {m \brace k} x^{\underline{k}}$, and Chapter 8 develops them with the general change between ordinary and falling powers. Chapter 11 gives the closed forms of $\sum k^m$ with the Bernoulli numbers.

### Proof

The section has one idea: the left edge of the difference table is a complete description of a function on the nonnegative integers. The theorem on powers of the shift operator says how to rebuild each value from the edge, and the theorem on powers of the difference operator says how to compute the edge from the values. The two formulas are inverse to each other, and both are the binomial theorem for $E = I + \Delta$.

For polynomials the edge is finite: the theorem on the $n$th difference shows that a polynomial of degree $d$ has $\Delta^k f = 0$ for $k > d$. The proof uses the basis of falling powers, on which $\Delta$ acts as the derivative acts on ordinary powers. Then Newton's formula holds at every integer, and the rule that a nonzero polynomial has only finitely many roots extends it to every number. That last step is the reason that the conclusion for all $x$ needs $f$ to be a polynomial: the function $f(x) = \sin \pi x$ is $0$ at every integer, so its whole table is $0$, but $f$ is not $0$.

### Examples

**Example P2.3.55.** A few values do not determine a sequence unless the kind of function is known. A sequence starts $1, 2, 4, 8, 16$. Suppose it comes from a polynomial of degree at most $4$. Its table has left edge $1, 1, 1, 1, 1$, since the first five values of $2^x$ give the same edge as $2^x$ itself. Newton's formula gives $f(x) = \binom{x}{0} + \binom{x}{1} + \binom{x}{2} + \binom{x}{3} + \binom{x}{4}$, and $f(5) = 1 + 5 + 10 + 10 + 5 = 31$, not $32$. The next value is $f(6) = 57$. This polynomial counts the regions into which $x$ hyperplanes in general position cut space of dimension $4$, and $f(x - 1)$ counts the regions of a disk cut by all chords between $x$ points in general position on its circle. The polynomial agrees with $2^x$ at five points and then departs from it.

**Example P2.3.56.** Find $\sum_{0 \le k < n} (2k+1)^2$. The values of $f(k) = (2k+1)^2$ at $0, 1, 2$ are $1, 9, 25$, with differences $8, 16$ and second difference $8$. The left edge is $1, 8, 8$. Newton's formula for sums gives

$$\sum_{0 \le k < n} (2k+1)^2 = \binom{n}{1} + 8\binom{n}{2} + 8\binom{n}{3} = n + 4n(n-1) + \frac{4n(n-1)(n-2)}{3} = \frac{n(4n^2 - 1)}{3}.$$

Check $n = 3$: $1 + 9 + 25 = 35$ and $3 \cdot 35/3 = 35$.

**Example P2.3.57.** The corollary on alternating sums with $f(x) = x^3$ and $n = 3$ says that $\binom{3}{3} 3^3 - \binom{3}{2} 2^3 + \binom{3}{1} 1^3 - \binom{3}{0} 0^3 = 3! = 6$. Indeed $27 - 24 + 3 - 0 = 6$. With $f(x) = x^2$ and $n = 3$ it says that $9 - 12 + 3 - 0 = 0$.

**Example P2.3.58.** Newton's formula applies to functions that are not polynomials too, at the integers. Take $f(x) = c^x$ with $c$ a number. Since $\Delta^k c^x = (c-1)^k c^x$, the edge is $(c-1)^k$, and the formula gives $c^n = \sum_k \binom{n}{k} (c-1)^k$. With $c = 1 + y$ this is the binomial theorem $(1+y)^n = \sum_k \binom{n}{k} y^k$. So the binomial theorem is a special case of Newton's formula.

**Example P2.3.59.** The theorem on powers of the difference operator, checked against negative falling powers, with $f(x) = \frac{1}{x}$ and $x = 1$, $n = 2$: $\Delta^2 f(1) = f(3) - 2f(2) + f(1) = \frac{1}{3} - 1 + 1 = \frac{1}{3}$. On the other side, $\frac{1}{x} = (x - 1)^{\underline{-1}}$, so $\Delta^2 \frac{1}{x} = (-1)(-2)(x-1)^{\underline{-3}} = \frac{2}{x(x+1)(x+2)}$, which is $\frac{2}{6} = \frac{1}{3}$ at $x = 1$.

### Exercises

Exercises 1 to 3 are the method of the section on concrete polynomials: build a table, read the edge, then write the polynomial or sum it. Exercises 4 and 5 apply the theorem on powers of the difference operator to $1/x$ and to an exponential, and Exercises 7 and 8 use the same formula to evaluate an alternating sum. Exercises 6 and 9 test the proofs: the first asks what integer values at $0, \dots, d$ force, and the second asks for the converse of Theorem P2.3.50 for functions on all of $\mathbb{Z}$. Exercise 10 gives the shape of $\sum k^m$ in general, and Exercise 11 carries Newton's formula to the harmonic numbers.

1. [10] Write the difference table of $f(x) = x^4$ for $0 \le x \le 5$. Use its left edge to write $x^4$ as a combination of falling powers.
2. [M15] Use Exercise 1 to find $\sum_{0 \le k < n} k^4$ as a polynomial in $n$, and factor it.
3. [M18] A polynomial $p$ of degree at most $3$ has $p(0) = 1$, $p(1) = 0$, $p(2) = 3$ and $p(3) = 16$. Find $p(4)$ from the difference table, and find $p(x)$.
4. [M22] Let $n \ge 0$ and let $x$ be a number that is not $0, -1, \dots, -n$. Show that $\sum_{0 \le k \le n} \binom{n}{k} \frac{(-1)^k}{x+k} = \frac{n!}{x(x+1)\cdots(x+n)}$.
5. [M15] Show that $\Delta^n c^x = (c-1)^n c^x$, and use the theorem on powers of the difference operator to find $\sum_k \binom{n}{k} (-1)^{n-k} c^k$.
6. [M22] Let $p$ be a polynomial of degree $d$ such that $p(0), p(1), \dots, p(d)$ are integers. Show that $p(n)$ is an integer for every integer $n$, also for $n < 0$. Give such a $p$ of degree $2$ whose coefficients are not all integers.
7. [M20] Let $q$ be the polynomial of degree at most $n$ with $q(k) = 2^k$ for $0 \le k \le n$. Show that $q(n+1) = 2^{n+1} - 1$.
8. [M23] Show that $\sum_{0 \le k \le n} \binom{n}{k} (-1)^{n-k} k^{n+1} = n! \binom{n+1}{2}$.
9. [M20] Let $f: \mathbb{Z} \to \mathbb{C}$ satisfy $\Delta^{d+1} f(x) = 0$ for every integer $x$. Show that there is a polynomial $p$ of degree at most $d$ with $f(x) = p(x)$ for every integer $x$, also for $x < 0$.
10. [M20] Let $m \ge 0$. Show that $S_m(n) = \sum_{0 \le k < n} k^m$ is a polynomial in $n$ of degree $m + 1$, with leading coefficient $\frac{1}{m+1}$ and constant term $0$.
11. [M24] Find $\Delta^k H_x$ at $x = 0$ for $k \ge 1$, and deduce from Newton's formula that $H_n = \sum_{1 \le k \le n} \binom{n}{k} \frac{(-1)^{k-1}}{k}$.

### Lean

Mathlib's file on forward differences contains most of this section, all of it proved. It has the two binomial expansions of Theorem P2.3.48, Newton's formula for sums, and the $n$th difference of a polynomial, both as a constant $n!$ times the leading coefficient at the degree and as zero beyond it. It has the same facts for powers of the variable and for binomial coefficients, so the alternating sums of Corollary P2.3.51 are covered.

Three things have no Lean statement. Newton's formula as an identity of polynomials at every number $x$, the sums of squares and cubes in the form of equation 1.2.6(12), and the basis of falling powers are missing, although Mathlib proves the two facts that the basis rests on: the falling power $x^{\underline{j}}$ is a monic polynomial of degree $j$.

### Notes and history

Newton found the forward formula in the 1670s and published it in the *Principia* (1687), Book III, Lemma 5, as a method to pass a curve through given points. James Gregory had found it a few years before him, in 1670. The formula was the main tool of numerical interpolation for three centuries; tables of logarithms and of the positions of planets were filled in with it. Example P2.3.55 is a classic warning about interpolation: the numbers of regions of a circle cut by the chords between $n$ points in general position are $1, 2, 4, 8, 16, 31$, and the doubling stops at the sixth term.

The difference table of $x^m$ and the change of basis to falling powers lead to the Stirling numbers, which Stirling introduced in 1730 for this purpose. Chapter 8 treats them, and Chapter 11 treats the sums of powers in general.

The equations of TAOCP 1.2 that belong to this chapter are found in the results below.

| TAOCP 1.2 | Result of P2 |
|---|---|
| 1.2.5(18), 1.2.5(19) | Definition P2.3.5 |
| 1.2.5(20), 1.2.5(21) | Proposition P2.3.8 |
| 1.2.6(10), 1.2.6(11) | Corollary P2.3.23 |
| 1.2.6(12) | Theorem P2.3.54 |
| 1.2.6(34) | Corollary P2.3.51 |
| 1.2.7(8) | Theorem P2.3.37 |
| 1.2.7(9) | Theorem P2.3.38 |
