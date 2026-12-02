---
title: Stirling numbers and Bernoulli numbers
sources: [GKP94, Knu97]
reads_with: [GKP94:6.1, GKP94:7.2, GKP94:6.5]
requires: [P3.1, P3.2, P4.1, P4.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Stirling numbers and Bernoulli numbers

### Statement

The Stirling numbers count partitions of a set and permutations by their cycles, and the Bernoulli numbers give the sums of powers. Both have exponential generating functions that the product rule and the first-block method can produce. The Stirling numbers come first, as counts.

**Definition P3.4.41 (Stirling numbers).** The *Stirling number of the second kind* ${n \brace k}$ is the number of partitions of an $n$-element set into $k$ non-empty blocks. The *Stirling number of the first kind* $\bigl[{n \atop k}\bigr]$ is the number of permutations of an $n$-element set with exactly $k$ cycles. Both are $0$ for $k > n$, and both are $1$ for $n = k = 0$.

Lean: `Nat.stirlingSecond` and `Nat.stirlingFirst` (proved in Mathlib), with the aliases `TAOCP.stirling2` and `TAOCP.stirling1` of the project. The first kind of Mathlib is the unsigned one, as here.

**Example P3.4.42.** The partitions of $\{1, 2, 3, 4\}$ into two blocks are $1|234$, $2|134$, $3|124$, $4|123$ and $12|34$, $13|24$, $14|23$: seven, so ${4 \brace 2} = 7$.

**Example P3.4.43.** The permutations of $\{1, 2, 3, 4\}$ with two cycles have the cycle types $3 + 1$ and $2 + 2$. There are $4 \cdot 2 = 8$ of the first type (choose the fixed point and one of the two $3$-cycles on the others) and $3$ of the second, so $\bigl[{4 \atop 2}\bigr] = 11$.

Counting by hand does not go far; a recurrence on the last element builds the whole table.

**Theorem P3.4.44 (the recurrences).** For $n, k \ge 0$,
$${n+1 \brace k+1} = (k+1){n \brace k+1} + {n \brace k}, \qquad \Bigl[{n+1 \atop k+1}\Bigr] = n\Bigl[{n \atop k+1}\Bigr] + \Bigl[{n \atop k}\Bigr].$$

Lean: `Nat.stirlingSecond_succ_succ` and `Nat.stirlingFirst_succ_succ` (proved in Mathlib), also `TAOCP.stirling2_succ_succ` and `TAOCP.stirling1_succ_succ`.

Take the last element $n+1$. For set partitions it is alone in its block, which leaves a partition of $n$ elements into $k$ blocks, or it joins one of the $k+1$ blocks of a partition of the others. For permutations it is a fixed point, or it is inserted after one of the $n$ other elements in the cycle form.

**Example P3.4.45.** The first values, from the recurrences, are in the table. The row $n$ lists $k = 0, 1, \dots, n$.

| $n$ | ${n \brace k}$ | $\bigl[{n \atop k}\bigr]$ |
|---|---|---|
| 3 | 0, 1, 3, 1 | 0, 2, 3, 1 |
| 4 | 0, 1, 7, 6, 1 | 0, 6, 11, 6, 1 |
| 5 | 0, 1, 15, 25, 10, 1 | 0, 24, 50, 35, 10, 1 |
| 6 | 0, 1, 31, 90, 65, 15, 1 | 0, 120, 274, 225, 85, 15, 1 |

**Example P3.4.46.** Row $5$ from row $4$: ${5 \brace 3} = 3 \cdot 6 + 7 = 25$ and $\bigl[{5 \atop 3}\bigr] = 4 \cdot 6 + 11 = 35$.

The recurrences give each entry only after the earlier rows; the series give a whole column at once.

**Theorem P3.4.47 (the series of the Stirling numbers).** For each $k \ge 0$,
$$\sum_{n \ge 0} {n \brace k}\frac{z^n}{n!} = \frac{(e^z - 1)^k}{k!}, \qquad \sum_{n \ge 0} \Bigl[{n \atop k}\Bigr]\frac{z^n}{n!} = \frac{1}{k!}\Bigl(\ln\frac{1}{1-z}\Bigr)^k.$$

Lean: `TAOCP.S1_2_9.eq23` and `TAOCP.S1_2_9.eq26` (proved in the Lean project), in the form $(e^z - 1)^k = k!\sum \ldots$ and $(\ln\frac{1}{1-z})^k = k!\sum\ldots$.

The first formula says that a partition into $k$ blocks is an unordered set of $k$ non-empty sets, and the $k!$ in the denominator removes the order of the blocks. The second says that a permutation with $k$ cycles is an unordered set of $k$ cycles. The series $\ln\frac1{1-z} = \sum z^m/m$ is the series of the cycles, since $m$ elements form $(m-1)!$ cycles.

**Example P3.4.48.** For $k = 2$: $\frac12 (e^z - 1)^2 = \frac12 (e^{2z} - 2e^z + 1)$, and the coefficient of $z^n/n!$ is $\frac12 (2^n - 2) = 2^{n-1} - 1$ for $n \ge 1$. So ${n \brace 2} = 2^{n-1} - 1$, with the values $1, 3, 7, 15, 31$ for $n = 2, \dots, 6$.

**Example P3.4.49.** For $k = 2$ in the second formula: $\frac12 \bigl(\sum_{m \ge 1} z^m/m\bigr)^2$ has the coefficient $\frac12 \sum_{j=1}^{n-1}\frac{1}{j(n-j)} = \frac{1}{n}H_{n-1}$ at $z^n$. So $\bigl[{n \atop 2}\bigr] = (n-1)!\,H_{n-1}$. For $n = 5$: $24 \cdot \frac{25}{12} = 50$.

The two kinds of Stirling numbers also express the change of basis between powers of $x$ and the falling factorials $x^{\underline k} = x(x-1)\cdots(x-k+1)$.

**Theorem P3.4.50 (polynomial identities).** For all $n \ge 0$ and all numbers $x$,
$$x^n = \sum_{k} {n \brace k}\,x(x-1)\cdots(x-k+1), \qquad x(x+1)\cdots(x+n-1) = \sum_k \Bigl[{n \atop k}\Bigr] x^k.$$
In particular, $x = 1$ in the second identity gives $\sum_k \bigl[{n \atop k}\bigr] = n!$. The sum $\sum_k {n \brace k}$ is the Bell number $B_n$ of Section 4.1, by the definition of the two numbers.

Lean: `Nat.pow_eq_sum_stirlingSecond_mul_descFactorial` for natural $x$ (proved in Mathlib), and `TAOCP.S1_2_9.eq27` for the second identity, for $x$ in a commutative ring (proved in the Lean project).

The first identity writes a power of $x$ in the basis of the falling factorials, and the second writes a rising factorial in the basis of the powers. Replacing $x$ by $-x$ in the second turns it into $x(x-1)\cdots(x-n+1) = \sum_k (-1)^{n-k}\bigl[{n \atop k}\bigr] x^k$, so the two kinds of Stirling numbers are the coefficients of the changes of basis between the powers and the falling factorials, in the two directions.

**Example P3.4.51.** For $x = 4$ and $n = 5$: the falling factorials $4^{\underline k}$ are $1, 4, 12, 24, 24, 0$ for $k = 0, \dots, 5$, and $\sum_k {5 \brace k} 4^{\underline k} = 4 + 15 \cdot 12 + 25 \cdot 24 + 10 \cdot 24 = 4 + 180 + 600 + 240 = 1024 = 4^5$.

**Example P3.4.52.** For $n = 3$: $x(x+1)(x+2) = x^3 + 3x^2 + 2x = \sum_k \bigl[{3 \atop k}\bigr] x^k$, with the values $2, 3, 1$ of row $3$. For $x = 4$: $4 \cdot 5 \cdot 6 = 120 = 64 + 48 + 8$.

The Bernoulli numbers are defined by a single series, and a product with $e^z - 1$ gives the recurrence that computes them.

**Definition P3.4.53 (Bernoulli numbers).** The *Bernoulli numbers* $B_n$ are the numbers with
$$\frac{z}{e^z - 1} = \sum_{n \ge 0} B_n\frac{z^n}{n!}.$$
The left side is a series: $(e^z - 1)/z = \sum z^n/(n+1)!$ has constant term $1$, so it has an inverse.

Lean: `bernoulli` (proved in Mathlib, with $B_1 = -\tfrac12$ as here), `bernoulliPowerSeries`, `bernoulliPowerSeries_mul_exp_sub_one`, and `TAOCP.S1_2_9.eq29` in the project.

**Example P3.4.54.** $B_0 = 1$, $B_1 = -\tfrac12$, $B_2 = \tfrac16$. Check: $\frac{e^z - 1}{z} = 1 + \frac z2 + \frac{z^2}{6} + \cdots$ and $(1 - \frac z2 + \frac{z^2}{12} + \cdots)(1 + \frac z2 + \frac{z^2}{6} + \cdots) = 1 + 0 \cdot z + (\frac16 - \frac14 + \frac1{12})z^2 + \cdots = 1 + 0 + 0$.

**Example P3.4.55.** The values for $n = 0, \dots, 12$ are
$$1,\ -\tfrac12,\ \tfrac16,\ 0,\ -\tfrac1{30},\ 0,\ \tfrac1{42},\ 0,\ -\tfrac1{30},\ 0,\ \tfrac5{66},\ 0,\ -\tfrac{691}{2730}.$$

After $B_1$ every odd-indexed value is zero. That, the recurrence and the sums of powers are the content of the next theorem.

**Theorem P3.4.56 (properties of the Bernoulli numbers).**

1. $\sum_{k=0}^{n-1}\binom nk B_k = 0$ for $n \ge 2$, and $B_0 = 1$.
2. $B_n = 0$ for odd $n \ge 3$.
3. (Sums of powers.) For $m \ge 0$ and $n \ge 0$,
$$\sum_{k=0}^{n-1} k^m = \frac{1}{m+1}\sum_{j=0}^{m}\binom{m+1}{j} B_j\, n^{m+1-j}.$$

Lean: for rule 1, `sum_bernoulli` (proved in Mathlib), in the form $\sum_{k<n}\binom nk B_k = [n = 1]$. For rule 2, `bernoulli_eq_zero_of_odd` (proved in Mathlib). For rule 3, `sum_range_pow` (proved in Mathlib).

Rule 1 is the recurrence that computes the Bernoulli numbers, and rule 3 is the formula for sums of powers that every course on sums needs, in a form with no table of coefficients.

**Example P3.4.57.** From rule 1 with $n = 9$: $\binom90 + \binom91(-\frac12) + \binom92\frac16 + \binom94(-\frac1{30}) + \binom96\frac1{42} + 9 B_8 = 1 - \frac92 + 6 - \frac{21}{5} + 2 + 9B_8 = \frac{3}{10} + 9B_8 = 0$, so $B_8 = -\frac1{30}$.

**Example P3.4.58.** Rule 3 for $m = 4$: the coefficients are $\binom5j B_j = 1, -\frac52, \frac53, 0, -\frac16$, so $\sum_{k<n}k^4 = \frac15\bigl(n^5 - \frac52 n^4 + \frac53 n^3 - \frac16 n\bigr)$. For $n = 12$: $\frac15(248832 - 51840 + 2880 - 2) = \frac{199870}{5} = 39974$, and the direct sum $0 + 1 + 16 + 81 + \cdots + 11^4$ is $39974$.

### Proof

The recurrences come from removing the last element and counting the ways to put it back. For the second kind, split the partitions of $\{1, \dots, n+1\}$ into $k+1$ blocks by the block of $n+1$. If the block is $\{n+1\}$, the rest is a partition of $n$ elements into $k$ blocks, in ${n \brace k}$ ways. Otherwise remove $n+1$: the rest is a partition of $n$ elements into $k+1$ blocks, and $n+1$ is put back into one of its $k+1$ blocks. The two cases are exclusive and give each partition once. For the first kind, if $n + 1$ is a fixed point, the rest is a permutation of $n$ elements with $k$ cycles. Otherwise delete $n+1$ from its cycle: the rest is a permutation of $n$ elements with $k+1$ cycles, and $n+1$ is put back after one of the $n$ elements, in one of $n$ ways, and each way gives a different permutation. $\square$

For the series of the second kind, the idea is to show that $S_k$ and $(e^z-1)^k/k!$ obey the same differential equation in $k$, and that both start at $0$. Let $S_k = \sum_n {n \brace k} z^n/n!$. The block of $n+1$ has $j$ other elements, $0 \le j \le n$, and the remaining $i = n - j$ elements form a partition into $k - 1$ blocks. Choose them in $\binom ni$ ways. So ${n+1 \brace k} = \sum_{i}\binom ni {i \brace k-1}$ for $k \ge 1$. By the product rule with the sequence $1$, this says $S_k' = e^z S_{k-1}$ for $k \ge 1$. For $k = 0$, $S_0 = 1$. Let $T_k = (e^z-1)^k/k!$. Then $T_0 = 1$, and $T_k' = \frac{k (e^z-1)^{k-1}e^z}{k!} = e^z T_{k-1}$ by the rules of the derivative. Both $S_k$ and $T_k$ have constant term $0$ for $k \ge 1$ (each has the value $0$ at $z = 0$, since ${0 \brace k} = 0$ and $e^z - 1$ has no constant term). A series with a given derivative and a given constant term is determined, and the equations $S_k' = e^zS_{k-1}$ and $T_k' = e^z T_{k-1}$ give $S_k = T_k$ by induction on $k$. $\square$

The first kind goes the same way with the factor $1-z$ in place of $e^z$. Let $C_k = \sum_n \bigl[{n \atop k}\bigr] z^n/n!$ and $L = \ln\frac{1}{1-z}$. The recurrence $\bigl[{n+1 \atop k}\bigr] = n\bigl[{n \atop k}\bigr] + \bigl[{n \atop k-1}\bigr]$ says that the coefficient of $z^n/n!$ in $C_k' - zC_k'$ is $\bigl[{n \atop k-1}\bigr]$. Here $zC_k'$ has the coefficient $n\bigl[{n \atop k}\bigr]/n!$. So $(1-z)C_k' = C_{k-1}$. For $U_k = L^k/k!$, $L' = 1/(1-z)$, so $U_k' = \frac{1}{1-z}U_{k-1}$, that is $(1-z)U_k' = U_{k-1}$. The constant terms are $0$ for $k \ge 1$ and $C_0 = U_0 = 1$. Induction on $k$ gives $C_k = U_k$, since $(1-z)$ is invertible. $\square$

The polynomial identities follow from the series by substituting a natural number $x$, where a binomial power is a finite sum, and then extending to all $x$. Let $x$ be a natural number. In the ring of series, $e^{xz} = (e^z)^x = (1 + (e^z - 1))^x = \sum_k \binom xk (e^z-1)^k$, by the binomial theorem for the natural exponent $x$ (the sum is finite). Use $\binom xk (e^z-1)^k = x^{\underline k}\,(e^z-1)^k/k!$, and the series of the second kind, to get $e^{xz} = \sum_k x^{\underline k}\sum_n {n \brace k}z^n/n!$. The coefficient of $z^n/n!$ on the left is $x^n$, so $x^n = \sum_k {n \brace k}x^{\underline k}$ for all natural $x$. Both sides are polynomials in $x$ and they agree at infinitely many points, so they agree for all $x$. For the second identity, $(1-z)^{-x} = e^{xL}$ for natural $x$ ($e^{L} = 1/(1-z)$, Theorem P3.2.28). Then $e^{xL} = \sum_k x^k L^k/k! = \sum_k x^k\sum_n\bigl[{n \atop k}\bigr]z^n/n!$. On the other side $(1-z)^{-x}$ has the coefficient $\binom{x + n - 1}{n}$ at $z^n$ (Theorem P3.1.18), and $n!\binom{x+n-1}{n} = x(x+1)\cdots(x+n-1)$. Equal for all natural $x$, so equal as polynomials. For the sum of the first kind, $x = 1$ gives $\sum_k \bigl[{n \atop k}\bigr] = 1 \cdot 2 \cdots n = n!$. $\square$

For the Bernoulli numbers, clearing the denominator gives the recurrence, a symmetry kills the odd terms, and a geometric series gives the sums of powers. Rule 1: multiply the definition by $e^z - 1$ to get $\bigl(\sum_k B_k z^k/k!\bigr)\bigl(\sum_{j \ge 1} z^j/j!\bigr) = z$. The coefficient of $z^n/n!$ for $n \ge 2$ is $\sum_{k=0}^{n-1}\binom nk B_k$, and it equals $0$, the coefficient of $z^n$ in $z$. Rule 2: let $f(z) = \frac{z}{e^z-1} + \frac z2$. Then $f(-z) = \frac{-z}{e^{-z}-1} - \frac z2 = \frac{ze^z}{e^z - 1} - \frac z2 = z + \frac{z}{e^z - 1} - \frac z2 = f(z)$. So $f$ is an even series. Its coefficients are $B_n/n!$ for $n \ne 1$ and $0$ for $n = 1$, so $B_n = 0$ for odd $n \ge 3$. Rule 3: for a fixed $n$ the series in $z$ of the sequence $S_m = \sum_{k<n}k^m$ is $\sum_{k<n}e^{kz} = \frac{e^{nz}-1}{e^z-1}$ (the geometric sum). Write this as $\frac{e^{nz}-1}{z}\cdot\frac{z}{e^z-1}$ with $\frac{e^{nz}-1}{z} = \sum_{i \ge 0}n^{i+1}z^i/(i+1)!$. The coefficient of $z^m$ in the product is $\sum_{j=0}^m\frac{B_j}{j!}\cdot\frac{n^{m-j+1}}{(m-j+1)!}$. Multiply by $m!$ and use $\frac{m!}{j!(m-j+1)!} = \frac{1}{m+1}\binom{m+1}{j}$. $\square$

### Examples

**Example P3.4.59 (sum of sixth powers).** Rule 3 with $m = 6$ and the values $B_0, \dots, B_6$ gives $\sum_{k<n}k^6 = \frac17\bigl(n^7 - \frac72n^6 + \frac72n^5 - \frac76n^3 + \frac16 n\bigr)$. The coefficients are $\binom7j B_j$: $1, -\frac72, 21\cdot\frac16 = \frac72, 0, 35\cdot(-\frac1{30}) = -\frac76, 0, 7 \cdot \frac1{42} = \frac16$. For $n = 9$: $\frac17(4782969 - \frac72 \cdot 531441 + \frac72 \cdot 59049 - \frac76 \cdot 729 + \frac{9}{6}) = \frac{1}{7}\cdot 3128748 = 446964$, and the direct sum of $k^6$ for $k < 9$ is $446964$.

**Example P3.4.60 (an ordered partition identity).** The alternating sum $\sum_k (-1)^k k!{n \brace k}$ is $(-1)^n$. In series, $\sum_k (-1)^k (e^z-1)^k = \frac{1}{1 + (e^z - 1)} = e^{-z}$, and the coefficient of $z^n/n!$ in $e^{-z}$ is $(-1)^n$. For $n = 4$: $-1 + 2 \cdot 7 - 6 \cdot 6 + 24 = 1$. For $n = 5$: $-1 + 2\cdot 15 - 6 \cdot 25 + 24 \cdot 10 - 120 = -1$.

### Exercises

Exercises 1 to 3 compute columns of the Stirling table, 4 and 8 use the polynomial identities, and 10 combines the series with the count of Section 4.2. Exercises 5 to 7 apply the Bernoulli recurrence and the sums of powers to small cases, and 9 and 11 prove variants of rule 3.

1. [M15] Prove that ${n \brace 3} = (3^{n-1} - 2^n + 1)/2$ with the series, and check $n = 5$.
2. [M20] Check $\sum_k {6 \brace k} = B_6$ and $\sum_k \bigl[{6 \atop k}\bigr] = 6!$ with the table.
3. [M22] Prove that $\sum_{n}{n \brace k}z^n = \dfrac{z^k}{(1-z)(1-2z)\cdots(1-kz)}$ from the recurrence for ${n \brace k}$ and check ${6 \brace 3}$.
4. [M20] Prove $x(x-1)\cdots(x-n+1) = \sum_k (-1)^{n-k}\bigl[{n \atop k}\bigr]x^k$ from the second polynomial identity, and check $n = 4$ at $x = 5$.
5. [M20] Find $B_{10}$ with rule 1 from the values $B_0, \dots, B_9$.
6. [M22] Find $\sum_{k=0}^{n-1}k^3$ with rule 3 and show it equals $\bigl(n(n-1)/2\bigr)^2$. Check $n = 7$.
7. [M25] Find $\sum_{k=0}^{6}k^5$ with rule 3, and check it by adding.
8. [M22] Prove that $\sum_k k\bigl[{n \atop k}\bigr] = n!\,H_n$ with the second polynomial identity, and check $n = 4$.
9. [M25] Prove that $\sum_{k=1}^{n}k^m = \frac{1}{m+1}\sum_{j=0}^{m}\binom{m+1}{j}B_j^{+}n^{m+1-j}$, where $B_j^{+} = B_j$ except $B_1^{+} = +\tfrac12$. Check $m = 2$, $n = 5$.
10. [M25] Prove that the number of onto functions from an $n$-set to a $k$-set is $k!{n \brace k}$, and check $n = 5$, $k = 4$ with the formula of Section 4.2.
11. [M28] Prove that $\sum_{k=0}^{n-1}k^m = \sum_{j}{m \brace j}\,\dfrac{n^{\underline{j+1}}}{j+1}$ with the first polynomial identity and the sum $\sum_{k<n}\binom kj = \binom{n}{j+1}$. Check $m = 3$, $n = 5$.

### Lean

Mathlib defines both Stirling numbers, in the unsigned form used here, and proves their recurrences and the expansion of a power in falling factorials. It defines the Bernoulli numbers with $B_1 = -\tfrac12$, as here, and proves the recurrence, the vanishing of the odd terms and the formula for sums of powers; the variant with $B_1 = +\tfrac12$ of Exercise 9 is a second definition there. The project states the series of both Stirling kinds, the rising-factorial identity, the series of $z^n/((1-z)\cdots(1-nz))$ and the series of the Bernoulli numbers.
### Notes and history

TAOCP Section 1.2.6 defines the Stirling numbers and Section 1.2.9 proves the series with the same method as here. TAOCP Section 1.2.11.2 has the Bernoulli numbers in the formula of Euler and Maclaurin, with the sign $B_1 = -\tfrac12$ that this volume uses. Rule 3 is called Faulhaber's formula in Mathlib.

In both series proofs the structure is described by a recurrence, and the recurrence is read as a differential equation: $S_k' = e^z S_{k-1}$ for the second kind and $(1-z)C_k' = C_{k-1}$ for the first. Chapter 6 uses the first kind again for the cycles of a permutation, and Chapter 7 uses the second kind for the partitions of a set.
