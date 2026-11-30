---
title: The perturbation method
sources: [GKP94, Knu97]
reads_with: [GKP94:2.3]
requires: [P1, P2.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## The perturbation method

### Statement

The perturbation method finds a closed form for a sum $S_n = \sum_{k=0}^{n} a_k$ from one identity. Write $S_{n+1}$ in two ways: split off the last term, and split off the first term. The second way gives a sum of the shifted terms $a_{k+1}$. If $a_{k+1}$ can be written with $a_k$, the identity becomes an equation for $S_n$. This section applies the method to the geometric sum, the arithmetic sum, the sum $\sum k x^k$ and the sums of powers.

In this section $n \ge 0$ is an integer, $x$ is a real or complex number, and $0^0 = 1$.

**Proposition P2.2.19 (perturbation identity).** For every sequence $a_0, a_1, \dots$ and every $n \ge 0$, with $S_n = \sum_{k=0}^{n} a_k$,
$$S_n + a_{n+1} = a_0 + \sum_{k=0}^{n} a_{k+1}.$$

Lean: Mathlib `Finset.sum_range_succ` and `Finset.sum_range_succ'` (proved in Mathlib), the two ways to split off a term of $\sum_{k < n+1}$.

*Proof.* Both sides equal $S_{n+1}$. The left side is the recursive definition of the sum: the last term is split off. For the right side, split the range $0 \le k \le n + 1$ into $k = 0$ and $1 \le k \le n + 1$, and shift the index of the second part with the corollary on shift and reflection of Section 1.2: $\sum_{k=1}^{n+1} a_k = \sum_{k=0}^{n} a_{k+1}$. $\square$

**Theorem P2.2.20 (geometric sum).** For $x \ne 1$ and every number $a$,
$$\sum_{k=0}^{n} a x^k = a\,\frac{1 - x^{n+1}}{1 - x}.$$
For $x = 1$ the sum is $a(n+1)$.

Lean: Mathlib `geom_sum_eq` (proved in Mathlib), in the form $\sum_{i < n} x^i = (x^n - 1)/(x - 1)$ for $x \ne 1$, and `geom_sum_mul` for $(\sum_{i<n} x^i)(x - 1) = x^n - 1$ in every ring.

*Proof.* Let $S_n = \sum_{k=0}^{n} a x^k$. Here $a_{k+1} = x\, a_k$. The perturbation identity and the distributive law give
$$S_n + a x^{n+1} = a + \sum_{k=0}^{n} a x^{k+1} = a + x S_n.$$
So $(1 - x) S_n = a - a x^{n+1}$. Divide by $1 - x \ne 0$. For $x = 1$ all $n + 1$ terms are $a$. $\square$

**Corollary P2.2.21 (infinite geometric sum).** For a real number $x$ with $|x| < 1$, the infinite sum $\sum_{k \ge 0} x^k$ exists and equals $\frac{1}{1 - x}$.

Lean: Mathlib `tsum_geometric_of_lt_one` (proved in Mathlib) for $0 \le x < 1$, and `tsum_geometric_of_abs_lt_one` for $|x| < 1$.

*Proof.* By the theorem, $\sum_{k=0}^{n} x^k = \frac{1}{1 - x} - \frac{x^{n+1}}{1 - x}$. Since $|x| < 1$, $x^{n+1} \to 0$ as $n \to \infty$, so the partial sums tend to $\frac{1}{1-x}$. For the definition of an infinite sum by two limits in Section 1.1 the sum has only nonnegative indices, so this one limit is the whole condition. P5 treats the convergence of such sums in general. $\square$

**Theorem P2.2.22 (arithmetic sum).** For all numbers $a$ and $b$,
$$\sum_{k=0}^{n} (a + b k) = (n+1)\Bigl(a + \frac{b n}{2}\Bigr) = a(n+1) + \frac{b\, n(n+1)}{2}.$$

Lean: Mathlib `Finset.sum_range_id_mul_two` (proved in Mathlib) for the case $a = 0$, $b = 1$; the general case follows with `Finset.sum_add_distrib` and `Finset.mul_sum`.

*Proof.* Let $S$ be the sum. The reflection $k \mapsto n - k$ of Section 1.2 gives $S = \sum_{k=0}^{n} (a + b(n - k))$. Add the two forms term by term, with the law for the sum of two families: $2S = \sum_{k=0}^{n} (2a + b n) = (n+1)(2a + bn)$. Divide by $2$. $\square$

The perturbation identity for $\sum_{k=0}^{n} k$ alone gives $S_n + (n + 1) = 0 + S_n + (n + 1)$, which holds for every $S_n$ and says nothing. The method fails on this sum. The way out is to perturb the sum of the next power. With $Q_n = \sum_{k=0}^{n} k^2$ the identity gives $Q_n + (n+1)^2 = \sum_{k=0}^{n} (k^2 + 2k + 1) = Q_n + 2 \sum_{k=0}^{n} k + (n + 1)$. Now $Q_n$ cancels, and $\sum_{k=0}^{n} k = \frac{(n+1)^2 - (n+1)}{2} = \frac{n(n+1)}{2}$, the case $a = 0$, $b = 1$ of the theorem. The proposition on power sums below makes this trick general.

**Theorem P2.2.23 (the sum $\sum k x^k$).** For $x \ne 1$,
$$\sum_{k=0}^{n} k x^k = \frac{x - (n+1) x^{n+1} + n x^{n+2}}{(1 - x)^2}.$$
For $x = 1$ the sum is $n(n+1)/2$.

Lean: not in Mathlib in this finite form; the infinite form $\sum_{k \ge 0} k x^k = x/(1-x)^2$ for $|x| < 1$ is `tsum_coe_mul_geometric_of_norm_lt_one` (proved in Mathlib).

*Proof.* Let $S_n = \sum_{k=0}^{n} k x^k$. Here $a_{k+1} = (k + 1) x^{k+1} = x \cdot k x^k + x \cdot x^k$. The perturbation identity, the sum of two families and the geometric sum give
$$S_n + (n+1) x^{n+1} = 0 + x S_n + x \sum_{k=0}^{n} x^k = x S_n + \frac{x (1 - x^{n+1})}{1 - x}.$$
So $(1 - x) S_n = \frac{x - x^{n+2}}{1 - x} - (n+1) x^{n+1}$. Put the right side over the denominator $1 - x$: the numerator is $x - x^{n+2} - (n+1) x^{n+1} + (n+1) x^{n+2} = x - (n+1) x^{n+1} + n x^{n+2}$. Divide by $1 - x$ once more. The case $x = 1$ is the arithmetic sum. $\square$

**Theorem P2.2.24 (sum of squares).** For $n \ge 0$,
$$\sum_{k=0}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}.$$

Lean: Mathlib `sum_range_pow` (proved in Mathlib) gives every power sum through the Bernoulli numbers; the case of squares then needs a computation with `bernoulli` at $0$, $1$, $2$.

*Proof.* Perturb $C_n = \sum_{k=0}^{n} k^3$. Since $(k+1)^3 = k^3 + 3k^2 + 3k + 1$, the perturbation identity gives
$$C_n + (n+1)^3 = 0 + C_n + 3 \sum_{k=0}^{n} k^2 + 3 \sum_{k=0}^{n} k + (n+1).$$
Cancel $C_n$ and use the arithmetic sum: $3 \sum_{k=0}^{n} k^2 = (n+1)^3 - \frac{3n(n+1)}{2} - (n+1)$. The right side is $(n+1)\bigl(n^2 + 2n + 1 - \frac{3n}{2} - 1\bigr) = (n+1) \frac{2n^2 + n}{2} = \frac{n(n+1)(2n+1)}{2}$. Divide by $3$. $\square$

**Theorem P2.2.25 (sum of cubes).** For $n \ge 0$,
$$\sum_{k=0}^{n} k^3 = \Bigl(\frac{n(n+1)}{2}\Bigr)^2 = (n?)^2.$$

Lean: Mathlib `sum_range_pow` (proved in Mathlib) for the general power sum; the identity for cubes is not stated in Mathlib under its own name.

*Proof.* Perturb $\sum_{k=0}^{n} k^4$. Since $(k+1)^4 = k^4 + 4k^3 + 6k^2 + 4k + 1$, the fourth powers cancel as in the last proof, and
$$(n+1)^4 = 4 \sum_{k=0}^{n} k^3 + 6 \sum_{k=0}^{n} k^2 + 4 \sum_{k=0}^{n} k + (n + 1).$$
By the two theorems above, $6 \sum k^2 + 4 \sum k + (n+1) = n(n+1)(2n+1) + 2n(n+1) + (n+1) = (n+1)(2n^2 + 3n + 1) = (n+1)^2 (2n + 1)$. So $4 \sum_{k=0}^{n} k^3 = (n+1)^2 \bigl((n+1)^2 - (2n+1)\bigr) = (n+1)^2 n^2$. Divide by $4$. $\square$

**Proposition P2.2.26 (power sums).** For $m \ge 0$ let $S_m(n) = \sum_{k=0}^{n} k^m$, with $S_0(n) = n + 1$. Then
$$(n+1)^{m+1} = \sum_{j=0}^{m} \binom{m+1}{j} S_j(n).$$
So $S_m(n)$ is a polynomial in $n$ of degree $m + 1$ with leading coefficient $\frac{1}{m+1}$, with rational coefficients.

Lean: Mathlib `sum_range_pow` (proved in Mathlib), Faulhaber's formula for $\sum_{k < n} k^p$ with the Bernoulli numbers `bernoulli`; the binomial theorem is `add_pow`.

*Proof.* Perturb $S_{m+1}(n)$. By the binomial theorem of P1, $(k + 1)^{m+1} = \sum_{j=0}^{m+1} \binom{m+1}{j} k^j$, so the perturbation identity and the interchange of two finite sums give
$$S_{m+1}(n) + (n+1)^{m+1} = 0^{m+1} + \sum_{j=0}^{m+1} \binom{m+1}{j} S_j(n).$$
Here $0^{m+1} = 0$, and the term $j = m + 1$ on the right is $S_{m+1}(n)$, which cancels. This proves the identity. For the second claim use strong induction on $m$. For $m = 0$, $S_0(n) = n + 1$ has degree $1$ and leading coefficient $1$. For $m \ge 1$, the identity gives $(m+1) S_m(n) = (n+1)^{m+1} - \sum_{j=0}^{m-1} \binom{m+1}{j} S_j(n)$. By the induction hypothesis each $S_j(n)$ with $j < m$ has degree $j + 1 \le m$. So the right side has degree $m + 1$ with leading coefficient $1$, and $S_m(n)$ has degree $m + 1$ with leading coefficient $\frac{1}{m+1}$. $\square$

### Proof

Every proof of this section has three steps. First, apply the perturbation identity to a sum. Second, write the shifted term $a_{k+1}$ as a combination of terms whose sums are known, and of the sum itself. Third, solve the resulting linear equation for the unknown sum. The method works when the sum itself appears on the right with a coefficient other than $1$, as in the geometric sum with the coefficient $x$. When the coefficient is $1$, the sum cancels; then the identity gives a lower sum instead, and the right move is to perturb a higher sum, as in the proofs for the squares, the cubes and the power sums.

The arithmetic sum has a second proof by reflection. Both proofs are short, and the reflection proof shows a fact that the perturbation hides: the terms $a + bk$ and $a + b(n - k)$ have the same average for every $k$, so the sum is the number of terms times the average of the first and the last term.

### Examples

**Example P2.2.27 (a sum with halves).** Take $x = \frac12$ in the theorem on $\sum k x^k$. Then $(1 - x)^2 = \frac14$, and
$$\sum_{k=0}^{n} \frac{k}{2^k} = 4 \Bigl(\frac12 - \frac{n+1}{2^{n+1}} + \frac{n}{2^{n+2}}\Bigr) = 2 - \frac{2(n+1)}{2^{n}} + \frac{n}{2^{n}} = 2 - \frac{n + 2}{2^n}.$$
For $n = 4$ the sum is $0 + \frac12 + \frac24 + \frac38 + \frac4{16} = \frac{13}{8}$, and $2 - \frac{6}{16} = \frac{13}{8}$. As $n \to \infty$ the sum tends to $2$. The limit $2$ is the expected number of trials up to and including the first success, when each trial succeeds with probability $\frac12$, because that number is $k$ with probability $2^{-k}$.

**Example P2.2.28 (alternating signs).** Take $x = -1$ and $a = 1$ in the geometric sum: $\sum_{k=0}^{n} (-1)^k = \frac{1 - (-1)^{n+1}}{2}$. This is $1$ for even $n$ and $0$ for odd $n$, so the sum is the bracket $[n \text{ even}]$ of Section 1.1.

**Example P2.2.29 (binary numbers).** Take $x = 2$: $\sum_{k=0}^{n} 2^k = 2^{n+1} - 1$. The binary number with $n + 1$ ones is one less than the next power of $2$. So a counter with $n + 1$ bits holds at most $2^{n+1} - 1$, and a binary tree in which every level $0$ to $n$ is full has $2^{n+1} - 1$ nodes.

**Example P2.2.30 (odd numbers).** The arithmetic sum with $a = 1$ and $b = 2$ gives $\sum_{k=0}^{n-1} (2k + 1) = n(1 + (n-1)) = n^2$. So the first $n$ odd numbers add up to $n^2$. The picture is a square of $n^2$ points, cut into $n$ L-shaped layers of $1, 3, 5, \dots$ points.

### Exercises

1. [M10] Find $\sum_{k=0}^{n} 3^k$ in closed form.
2. [M20] Prove that $\sum_{k=0}^{n} k\, 3^k = \frac{(2n - 1)\, 3^{n+1} + 3}{4}$.
3. [M20] Prove that $\sum_{k=0}^{n} (-1)^k k = \frac{(2n+1)(-1)^n - 1}{4}$.
4. [M25] Use the perturbation method on $\sum_{k=0}^{n} k^2 x^k$ to prove that for $x \ne 1$ it equals $\frac{x\bigl(1 + x - (n+1)^2 x^n + (2n^2 + 2n - 1) x^{n+1} - n^2 x^{n+2}\bigr)}{(1 - x)^3}$.
5. [M20] Prove that $\sum_{k=1}^{n} (2k - 1)^2 = \frac{n(2n - 1)(2n + 1)}{3}$.
6. [M25] Use the proposition on power sums with $m = 4$ to prove that $\sum_{k=0}^{n} k^4 = \frac{n(n+1)(2n+1)(3n^2 + 3n - 1)}{30}$.
7. [M15] Prove the theorem on the sum of cubes by induction on $n$, without perturbation.
8. [HM22] Prove that $\sum_{k \ge 0} k x^k = \frac{x}{(1-x)^2}$ for real $x$ with $|x| < 1$.
9. [M22] Let $H_k = \sum_{j=1}^{k} 1/j$, with $H_0 = 0$. Show that perturbation of $\sum_{k=0}^{n} H_k$ gives nothing, and that perturbation of $\sum_{k=0}^{n} k H_k$ gives $\sum_{k=0}^{n} H_k = (n+1) H_n - n$.
10. [M22] Let $M_n = \sum_{i=1}^{n} \sum_{j=1}^{n} i j$. Prove that $M_n = (n?)^2$. Then prove that the terms with $\max(i, j) = k$ add up to $k^3$, and deduce the theorem on the sum of cubes a second time.

### Lean

Mathlib states the geometric sum as `geom_sum_eq`, over a division ring: for $x \ne 1$, $\sum_{i \in \mathrm{range}\, n} x^i = (x^n - 1)/(x - 1)$. The form without division, `geom_sum_mul`, holds in every ring and gives the identity $(\sum_{i<n} x^i)(x - 1) = x^n - 1$, which is the second step of the perturbation proof. Partial sums over an interval $m \le i < n$ are `geom_sum_Ico`. The infinite sums are `tsum_geometric_of_lt_one` and `tsum_coe_mul_geometric_of_norm_lt_one`.

The perturbation identity is the pair `Finset.sum_range_succ` and `Finset.sum_range_succ'`: the first splits off the last term of $\sum_{i < n+1} f(i)$, and the second splits off the first term and shifts the rest. A Lean proof of the theorem on $\sum k x^k$ follows the text: rewrite the sum for $n + 1$ in both ways, then close the linear equation with `field_simp` and `ring`.

For the power sums, Mathlib proves Faulhaber's formula `sum_range_pow` with the Bernoulli numbers `bernoulli`, a topic of Chapter 11. The proposition on power sums of this section is the recurrence behind it. The sum of squares and the sum of cubes have no own names in Mathlib, and a proof by `Finset.sum_range_succ`, induction and `ring` is three lines.

### Notes and history

TAOCP states the geometric sum as eq. 1.2.3(14) and the arithmetic sum as eq. 1.2.3(15), and proves both by manipulation of sums. The sum of squares is eq. 1.2.6(12) in the form of a sum of binomial coefficients, and Chapter 3 gives a third proof with finite calculus. Section 1.2.3 of TAOCP and its exercises also treat $\sum k x^k$.

The name *perturbation method* is from the spine text `GKP94`. The sums of squares and of cubes are very old. Aryabhata stated both around the year 500, and al-Karaji and Ibn al-Haytham gave proofs for cubes and for fourth powers. Jacob Bernoulli gave a rule for all power sums in his book of 1713, and the coefficients of his rule are the numbers now named after him. The identity $\sum k^3 = (\sum k)^2$ is attributed to Nicomachus of Gerasa, who noted that the cubes are sums of consecutive odd numbers.
