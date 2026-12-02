---
title: Bernoulli numbers
sources: [GKP94, Knu97]
reads_with: [GKP94:6.5]
requires: [P1, P2.1, P2.6, P2.8]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Bernoulli numbers

### Statement

The polynomials $S_m(n)$ of Section 11.1 were found one after another by a recurrence, and their coefficients $\frac16$, $-\frac1{30}$, $\frac1{42}$ look irregular. One sequence of rational numbers produces all of them, and a generating function defines that sequence independently of $m$. This section defines the numbers, derives a recurrence that computes them, shows that the odd ones after the first vanish, and proves Faulhaber's formula for $S_m(n)$.

The work is done in formal power series in $z$ with rational coefficients, with the usual sum and product. A series with a nonzero constant term has an inverse, and $e^z = \sum_{n \ge 0}z^n/n!$ satisfies $e^{az}e^{bz} = e^{(a+b)z}$ for rational $a$ and $b$.

**Definition P2.11.19 (the Bernoulli numbers, TAOCP eq. 1.2.11.2(4)).** The series $\frac{e^z - 1}{z} = \sum_{n \ge 0}\frac{z^n}{(n+1)!}$ has the constant term $1$, so it has an inverse. The Bernoulli numbers $B_0, B_1, B_2, \dots$ are the rational numbers with
$$\frac{z}{e^z - 1} = \sum_{n \ge 0}B_n\frac{z^n}{n!}.$$

Lean: Mathlib `bernoulli : ℕ → ℚ` with `bernoulliPowerSeries` and `bernoulliPowerSeries_mul_exp_sub_one`, which says that the series of $B_n/n!$ times $e^z - 1$ is $z$ (proved in Mathlib). The Mathlib number `bernoulli 1` is $-\frac12$.

**Example P2.11.20.** Inverting the first terms of $\frac{e^z - 1}{z} = 1 + \frac z2 + \frac{z^2}{6} + \cdots$ gives $1 - \frac z2 + \frac{z^2}{12} + \cdots$, so $B_0 = 1$, $B_1 = -\frac12$ and $B_2 = 2! \cdot \frac1{12} = \frac16$. Check: $(1 + \frac z2 + \frac{z^2}6)(1 - \frac z2 + \frac{z^2}{12}) = 1 + (\frac12 - \frac12)z + (\frac16 - \frac14 + \frac1{12})z^2 = 1 + 0z + 0z^2$.

**Example P2.11.21.** The sign of $B_1$ depends on the convention. Some authors use $\frac{z e^z}{e^z - 1} = \frac{z}{1 - e^{-z}}$, which has $B_1 = +\frac12$ and is the same series with $z$ replaced by $-z$. This chapter always uses $B_1 = -\frac12$, as TAOCP does.

Comparing coefficients in $\bigl(\sum_jB_jz^j/j!\bigr)(e^z - 1) = z$ turns the definition into a recurrence.

**Theorem P2.11.22 (the recurrence, TAOCP eq. 1.2.11.2(7)).** For every $n \ge 1$,
$$\sum_{j=0}^{n-1}\binom nj B_j = \begin{cases}1 & n = 1,\\ 0 & n \ge 2.\end{cases}$$
So $B_0 = 1$ and, for $m \ge 1$, $B_m = -\frac1{m+1}\sum_{j=0}^{m-1}\binom{m+1}{j}B_j$.

Lean: Mathlib `sum_bernoulli (n : ℕ) : ∑ k ∈ range n, (n.choose k : ℚ) * bernoulli k = if n = 1 then 1 else 0` (proved in Mathlib).

*Proof.* Compare the coefficient of $z^n$ on the two sides of $\bigl(\sum_jB_jz^j/j!\bigr)(e^z - 1) = z$. In the product it is $\sum_{j=0}^{n-1}\frac{B_j}{j!}\cdot\frac1{(n-j)!}$, since $e^z - 1$ has no constant term. In $z$ it is $1$ for $n = 1$ and $0$ otherwise. Multiply by $n!$ and use $\frac{n!}{j!(n-j)!} = \binom nj$. For the second form take $n = m + 1$ and solve for $B_m$, whose coefficient is $\binom{m+1}{m} = m + 1$. $\square$

**Method (the Bernoulli numbers by the recurrence).** To find $B_0, \dots, B_M$: set $B_0 = 1$, and for $m = 1, \dots, M$ compute $B_m = -\frac1{m+1}\sum_{j<m}\binom{m+1}{j}B_j$. Each $B_m$ comes from the earlier ones, so the loop ends.

Here is the run for $M = 6$.
$$\begin{array}{c|l|c} m & \sum_{j<m}\binom{m+1}jB_j & B_m \\ \hline 1 & 1 & -\frac12 \\ 2 & 1 + 3(-\frac12) = -\frac12 & \frac16 \\ 3 & 1 + 4(-\frac12) + 6 \cdot\frac16 = 0 & 0 \\ 4 & 1 - \frac52 + \frac{10}{6} + 0 = \frac16 & -\frac1{30} \\ 5 & 1 - 3 + \frac{15}6 + 0 - \frac{15}{30} = 0 & 0 \\ 6 & 1 - \frac72 + \frac{21}6 + 0 - \frac{35}{30} + 0 = -\frac16 & \frac1{42} \end{array}$$
In the row $m = 4$, for instance, the sum is $\frac16$, and $-\frac15 \cdot \frac16 = -\frac1{30}$.

**Theorem P2.11.23 (the odd Bernoulli numbers, TAOCP eq. 1.2.11.2(6)).** $B_n = 0$ for every odd $n \ge 3$.

Lean: Mathlib `bernoulli_eq_zero_of_odd`, and `bernoulli'_eq_zero_of_odd` for the numbers with $B_1 = +\frac12$ (proved in Mathlib).

*Proof.* Adding $\frac z2$ removes the one odd term, and what is left is an even series. Let $g(z) = \frac{z}{e^z - 1} + \frac z2$. Replace $z$ by $-z$: $g(-z) = \frac{-z}{e^{-z} - 1} - \frac z2 = \frac{ze^z}{e^z - 1} - \frac z2 = z + \frac{z}{e^z - 1} - \frac z2 = g(z)$. So $g$ is an even series: the coefficients of $z^n$ are $0$ for odd $n$. The coefficient of $z^n$ in $g$ is $B_n/n!$ for $n \ne 1$, and it is $B_1 + \frac12 = 0$ for $n = 1$. $\square$

**Example P2.11.24.** The first Bernoulli numbers are in the table.
$$\begin{array}{c|ccccccccccccc} n & 0 & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 \\ \hline B_n & 1 & -\frac12 & \frac16 & 0 & -\frac1{30} & 0 & \frac1{42} & 0 & -\frac1{30} & 0 & \frac5{66} & 0 & -\frac{691}{2730} \end{array}$$
The next even terms are $B_{14} = \frac76$, $B_{16} = -\frac{3617}{510}$, $B_{18} = \frac{43867}{798}$ and $B_{20} = -\frac{174611}{330}$. The signs of the nonzero terms after $B_1$ alternate, and the size grows fast; Section 11.3 explains both.

The denominators follow a pattern too.

**Example P2.11.25.** The denominator of $B_{12}$ is $2730 = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 13$, and the primes $p$ with $(p-1) \mid 12$ are $2, 3, 5, 7, 13$. The denominator of $B_{10}$ is $66 = 2 \cdot 3 \cdot 11$, and the primes with $(p-1) \mid 10$ are $2, 3, 11$.

**Remark P2.11.26 (the theorem of Clausen and von Staudt).** For every $k \ge 1$ the number $B_{2k} + \sum_{p-1 \mid 2k}\frac1p$, with the sum over the primes $p$ with $(p-1) \mid 2k$, is an integer. So the denominator of $B_{2k}$ is the product of these primes. The theorem is stated here and not proved. For $2k = 12$: $-\frac{691}{2730} + \frac12 + \frac13 + \frac15 + \frac17 + \frac1{13} = 1$.

The numbers were introduced for the sums of powers, and the generating function now gives the formula directly. The idea is that $\sum_{0 \le k < n}e^{kz}$ is a geometric sum whose closed form is a quotient with $e^z - 1$ in the denominator, exactly the series that defines the $B_j$.

**Theorem P2.11.27 (Faulhaber's formula).** For all integers $m \ge 0$ and $n \ge 0$,
$$S_m(n) = \sum_{0 \le k < n}k^m = \frac1{m+1}\sum_{j=0}^{m}\binom{m+1}{j}B_jn^{m+1-j}.$$

Lean: Mathlib `sum_range_pow` (proved in Mathlib), in the form given in Section 11.1.

*Proof.* By the rule $e^{kz} = \sum_mk^mz^m/m!$, with $0^0 = 1$ for $k = 0$,
$$\sum_{m \ge 0}S_m(n)\frac{z^m}{m!} = \sum_{0 \le k < n}e^{kz}.$$
The finite geometric sum satisfies $(e^z - 1)\sum_{0 \le k < n}e^{kz} = e^{nz} - 1$, by telescoping. So the series on the right is $\frac{e^{nz} - 1}{e^z - 1} = \frac{e^{nz} - 1}{z}\cdot\frac{z}{e^z - 1}$. The first factor is $\sum_{i \ge 0}\frac{n^{i+1}z^i}{(i+1)!}$ and the second is $\sum_jB_j\frac{z^j}{j!}$. The coefficient of $z^m$ in the product is $\sum_{j=0}^{m}\frac{B_j}{j!}\cdot\frac{n^{m-j+1}}{(m-j+1)!}$. Multiply by $m!$ and use $\frac{m!}{j!(m+1-j)!} = \frac1{m+1}\binom{m+1}{j}$. $\square$

**Example P2.11.28.** For $m = 4$, with $B_0, \dots, B_4 = 1, -\frac12, \frac16, 0, -\frac1{30}$: $S_4(n) = \frac15\bigl(n^5 - \frac52n^4 + \frac{10}{6}n^3 + 0 - \frac5{30}n\bigr) = \frac{n^5}{5} - \frac{n^4}{2} + \frac{n^3}{3} - \frac{n}{30}$. This is the polynomial of Section 11.1.

**Example P2.11.29.** The sum of the tenth powers shows how much the vanishing of the odd $B_j$ saves. By the theorem, $S_{10}(n) = \frac1{11}\sum_{j=0}^{10}\binom{11}{j}B_jn^{11-j}$. The terms with $j = 3, 5, 7, 9$ are zero, and the others give
$$S_{10}(n) = \frac{n^{11}}{11} - \frac{n^{10}}{2} + \frac{5n^9}{6} - n^7 + n^5 - \frac{n^3}{2} + \frac{5n}{66}.$$
For $n = 101$ this gives $1^{10} + 2^{10} + \cdots + 100^{10} = 959924142434241924250$.

Sums are often written from $1$ to $n$, and then the sign of $B_1$ flips.

**Theorem P2.11.30 (sums over $1 \le k \le n$).** For $m \ge 1$,
$$\sum_{k=1}^{n}k^m = \frac1{m+1}\sum_{j=0}^{m}\binom{m+1}{j}B_j^{+}n^{m+1-j},$$
where $B_j^+ = B_j$ for $j \ne 1$ and $B_1^+ = +\frac12$.

Lean: not stated.

*Proof.* For $m \ge 1$, $\sum_{k=1}^nk^m = S_m(n) + n^m$. In Faulhaber's formula the term with $j = 1$ is $\frac1{m+1}(m+1)(-\frac12)n^m = -\frac12n^m$. Adding $n^m$ changes it to $+\frac12n^m$. $\square$

**Example P2.11.31.** For $m = 2$: $\sum_{k=1}^nk^2 = \frac13n^3 + \frac12n^2 + \frac16n = \frac{n(n+1)(2n+1)}{6}$. For $n = 10$ this is $385$.

### Proof

The three proofs rest on one identity, $\bigl(\sum B_jz^j/j!\bigr)(e^z - 1) = z$. Comparing coefficients gives the recurrence, the symmetry $z \to -z$ kills the odd terms, and the geometric sum gives Faulhaber's formula. The formula also says that the numbers $\frac1{m+1}\binom{m+1}{j}B_j$ are the coefficients of the unique polynomial of Section 11.1 with $P(0) = 0$ and $P(x+1) - P(x) = x^m$.

### Examples

**Example P2.11.32.** The sum $\sum_{k=1}^{10}k^5$ comes from the table of Section 11.1 as $S_5(11) = \frac{11^2 \cdot 10^2 \cdot (2 \cdot 110 - 1)}{12} = \frac{12100 \cdot 219}{12} = 220825$. Direct addition gives the same number.

**Example P2.11.33.** The coefficient of $n$ in $S_m(n)$, for $m \ge 1$, is $\frac1{m+1}\binom{m+1}{m}B_m = B_m$. In the table of Section 11.1 these coefficients are $-\frac12$, $\frac16$, $0$, $-\frac1{30}$, $0$ and $\frac1{42}$ for $m = 1, \dots, 6$. This is why $S_3$ and $S_5$ have the factor $n^2$ and not only $n$.

### Exercises

Exercises 1 and 7 practise the recurrence and Faulhaber's formula, and Exercises 2 and 8 use the form of the theorem on sums over $1 \le k \le n$. Exercises 3 and 5 prove facts about the coefficients and the factors of $S_m$, and Exercise 9 introduces the Bernoulli polynomials, which absorb the sum into a single identity. Exercises 4 and 6 give expansions with the Stirling numbers and with $z\coth z$.

1. [10] Compute $B_7$ and $B_8$ with the recurrence.
2. [M15] Use the formula of the theorem on sums over $1 \le k \le n$ to compute $\sum_{k=1}^{10}k^5$.
3. [M20] Prove that the coefficient of $n^{m-1}$ in $S_m(n)$ is $\frac m{12}$ for $m \ge 2$.
4. [M25] Prove that $B_m = \sum_{j=0}^{m}\frac{(-1)^jj!}{j+1}{m \brace j}$, and check it for $m = 4$.
5. [M25] Prove that $n^2(n-1)^2$ divides $S_m(n)$ for odd $m \ge 3$.
6. [M25] Prove that $z\coth z = \sum_{n \ge 0}\frac{2^{2n}B_{2n}}{(2n)!}z^{2n}$, and check the terms up to $z^4$.
7. [M20] Find $\sum_{k=1}^{20}k^{10}$ from the polynomial $S_{10}(n)$ of the text.
8. [M15] Use the theorem on sums over $1 \le k \le n$ to find $\sum_{k=1}^nk^3$ and $\sum_{k=1}^nk^4$ as polynomials in $n$, and check them for $n = 3$.
9. [M20] The Bernoulli polynomial is $B_m(x) = \sum_{j=0}^{m}\binom mjB_jx^{m-j}$. Prove that $S_m(n) = \frac{B_{m+1}(n) - B_{m+1}}{m+1}$ and that $B_m(x+1) - B_m(x) = mx^{m-1}$ for $m \ge 1$.

### Lean

Mathlib defines the Bernoulli numbers over the rationals with $B_1 = -\frac12$, and it proves the recurrence, the vanishing of the odd terms and Faulhaber's formula in the form of this section. It also proves the defining identity of the generating series. It also has the variant with $B_1 = +\frac12$, with the same vanishing result. The theorem of Clausen and von Staudt and the sums over $1 \le k \le n$ are not stated.

### Notes and history

Jakob Bernoulli computed the first of these numbers in his work on the sums of powers, printed in 1713 after his death in the *Ars conjectandi*. He reported that his rule gave the sum of the tenth powers of the first thousand numbers in a few minutes. Seki Takakazu found the same numbers at about the same time. Euler used them from 1735 on for the sums $\sum k^{-2n}$. Clausen and von Staudt proved the rule of the denominators in 1840, each on his own.

TAOCP defines the numbers in eq. 1.2.11.2(4), gives the values in eq. 1.2.11.2(5), the odd terms in eq. 1.2.11.2(6) and the recurrence in eq. 1.2.11.2(7). It obtains Faulhaber's formula from Euler's summation formula with $f(x) = x^m$, whereas the proofs here use formal power series, in the way of GKP94 Section 6.5. The table of Section 11.3 maps these equations to the items of this chapter.
