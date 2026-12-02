---
title: The perturbation method
sources: [GKP94, Knu97]
reads_with: [GKP94:2.3]
requires: [P1, P2.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The perturbation method

### Statement

Most closed forms for sums are not found by guessing but by a small trick that turns the sum into the solution of an equation. Write the next partial sum $S_{n+1}$ in two ways: once by splitting off its last term, and once by splitting off its first term. The second way produces a sum of shifted terms $a_{k+1}$, and if each $a_{k+1}$ can be expressed through $a_k$, the sum $S_n$ appears on both sides and can be solved for. This is the perturbation method, and the section applies it to the geometric sum, the arithmetic sum, the sum $\sum k x^k$ and the sums of powers.

Throughout, $n \ge 0$ is an integer, $x$ is a real or complex number, and $0^0 = 1$.

The method rests on a single identity, which is just the two ways of cutting a sum written side by side.

**Proposition P2.2.19 (perturbation identity).** For every sequence $a_0, a_1, \dots$ and every $n \ge 0$, with $S_n = \sum_{k=0}^{n} a_k$,
$$S_n + a_{n+1} = a_0 + \sum_{k=0}^{n} a_{k+1}.$$

Lean: Mathlib `Finset.sum_range_succ` and `Finset.sum_range_succ'` (proved in Mathlib), the two ways to split off a term of $\sum_{k < n+1}$.

*Proof.* Both sides equal $S_{n+1}$. The left side is the recursive definition of the sum, which splits off the last term. For the right side, split the range $0 \le k \le n + 1$ into $k = 0$ and $1 \le k \le n + 1$, and shift the index of the second part with the corollary on shift and reflection of Section 1.2: $\sum_{k=1}^{n+1} a_k = \sum_{k=0}^{n} a_{k+1}$. $\square$

The simplest sum for which the shifted term is a multiple of the original is the geometric sum: each term is $x$ times the one before.

**Theorem P2.2.20 (geometric sum).** For $x \ne 1$ and every number $a$,
$$\sum_{k=0}^{n} a x^k = a\,\frac{1 - x^{n+1}}{1 - x}.$$
For $x = 1$ the sum is $a(n+1)$.

Lean: Mathlib `geom_sum_eq` (proved in Mathlib), in the form $\sum_{i < n} x^i = (x^n - 1)/(x - 1)$ for $x \ne 1$, and `geom_sum_mul` for $(\sum_{i<n} x^i)(x - 1) = x^n - 1$ in every ring.

*Proof.* Perturb the sum, and note that the shifted sum is $x$ times the sum itself. Let $S_n = \sum_{k=0}^{n} a x^k$. Here $a_{k+1} = x\, a_k$. The perturbation identity and the distributive law give
$$S_n + a x^{n+1} = a + \sum_{k=0}^{n} a x^{k+1} = a + x S_n.$$
So $(1 - x) S_n = a - a x^{n+1}$. Divide by $1 - x \ne 0$. For $x = 1$ all $n + 1$ terms are $a$. $\square$

**Corollary P2.2.21 (infinite geometric sum).** For a real number $x$ with $|x| < 1$, the infinite sum $\sum_{k \ge 0} x^k$ exists and equals $\frac{1}{1 - x}$.

Lean: Mathlib `tsum_geometric_of_lt_one` (proved in Mathlib) for $0 \le x < 1$, and `tsum_geometric_of_abs_lt_one` for $|x| < 1$.

*Proof.* The partial sums are known exactly, so only the limit has to be taken. By the theorem, $\sum_{k=0}^{n} x^k = \frac{1}{1 - x} - \frac{x^{n+1}}{1 - x}$. Since $|x| < 1$, $x^{n+1} \to 0$ as $n \to \infty$, so the partial sums tend to $\frac{1}{1-x}$. In the definition of an infinite sum by two limits in Section 1.1 this sum has only nonnegative indices, so this one limit is the whole condition. P5 treats the convergence of such sums in general. $\square$

The arithmetic sum, where consecutive terms differ by a constant, does not fit the pattern of a multiple, and a different trick is quicker: add the sum to itself written backwards.

**Theorem P2.2.22 (arithmetic sum).** For all numbers $a$ and $b$,
$$\sum_{k=0}^{n} (a + b k) = (n+1)\Bigl(a + \frac{b n}{2}\Bigr) = a(n+1) + \frac{b\, n(n+1)}{2}.$$

Lean: Mathlib `Finset.sum_range_id_mul_two` (proved in Mathlib) for the case $a = 0$, $b = 1$; the general case follows with `Finset.sum_add_distrib` and `Finset.mul_sum`.

*Proof.* The idea is that a term and its mirror image add up to a constant. Let $S$ be the sum. The reflection $k \mapsto n - k$ of Section 1.2 gives $S = \sum_{k=0}^{n} (a + b(n - k))$. Add the two forms term by term, with the law for the sum of two families: $2S = \sum_{k=0}^{n} (2a + b n) = (n+1)(2a + bn)$. Divide by $2$. $\square$

The perturbation identity does not always help, and the failure points to the right move. For $\sum_{k=0}^{n} k$ alone it gives $S_n + (n + 1) = 0 + S_n + (n + 1)$, which holds for every $S_n$ and says nothing, since the sum cancels from both sides. The way out is to perturb the sum of the next power. With $Q_n = \sum_{k=0}^{n} k^2$ the identity gives $Q_n + (n+1)^2 = \sum_{k=0}^{n} (k^2 + 2k + 1) = Q_n + 2 \sum_{k=0}^{n} k + (n + 1)$. Now $Q_n$ cancels, and what is left is a formula for $\sum_{k=0}^{n} k = \frac{(n+1)^2 - (n+1)}{2} = \frac{n(n+1)}{2}$, the case $a = 0$, $b = 1$ of the theorem. The proposition on power sums below makes this trick general.

Between the two kinds of sums lies $\sum k x^k$, in which the shifted term is a combination of the original term and a geometric term.

**Theorem P2.2.23 (the sum $\sum k x^k$).** For $x \ne 1$,
$$\sum_{k=0}^{n} k x^k = \frac{x - (n+1) x^{n+1} + n x^{n+2}}{(1 - x)^2}.$$
For $x = 1$ the sum is $n(n+1)/2$.

Lean: not in Mathlib in this finite form; the infinite form $\sum_{k \ge 0} k x^k = x/(1-x)^2$ for $|x| < 1$ is `tsum_coe_mul_geometric_of_norm_lt_one` (proved in Mathlib).

*Proof.* The shifted term splits into a multiple of the original term and a geometric term, and the geometric sum is known. Let $S_n = \sum_{k=0}^{n} k x^k$. Here $a_{k+1} = (k + 1) x^{k+1} = x \cdot k x^k + x \cdot x^k$. The perturbation identity, the sum of two families and the geometric sum give
$$S_n + (n+1) x^{n+1} = 0 + x S_n + x \sum_{k=0}^{n} x^k = x S_n + \frac{x (1 - x^{n+1})}{1 - x}.$$
So $(1 - x) S_n = \frac{x - x^{n+2}}{1 - x} - (n+1) x^{n+1}$. Put the right side over the denominator $1 - x$: the numerator is $x - x^{n+2} - (n+1) x^{n+1} + (n+1) x^{n+2} = x - (n+1) x^{n+1} + n x^{n+2}$. Divide by $1 - x$ once more. The case $x = 1$ is the arithmetic sum. $\square$

Now the sums of powers of the index. The sum of squares needs the cubes to be perturbed, as the remark above explained.

**Theorem P2.2.24 (sum of squares).** For $n \ge 0$,
$$\sum_{k=0}^{n} k^2 = \frac{n(n+1)(2n+1)}{6}.$$

Lean: Mathlib `sum_range_pow` (proved in Mathlib) gives every power sum through the Bernoulli numbers; the case of squares then needs a computation with `bernoulli` at $0$, $1$, $2$.

*Proof.* Perturb $C_n = \sum_{k=0}^{n} k^3$, so that the cubes cancel and the squares are left. Since $(k+1)^3 = k^3 + 3k^2 + 3k + 1$, the perturbation identity gives
$$C_n + (n+1)^3 = 0 + C_n + 3 \sum_{k=0}^{n} k^2 + 3 \sum_{k=0}^{n} k + (n+1).$$
Cancel $C_n$ and use the arithmetic sum: $3 \sum_{k=0}^{n} k^2 = (n+1)^3 - \frac{3n(n+1)}{2} - (n+1)$. The right side is $(n+1)\bigl(n^2 + 2n + 1 - \frac{3n}{2} - 1\bigr) = (n+1) \frac{2n^2 + n}{2} = \frac{n(n+1)(2n+1)}{2}$. Divide by $3$. $\square$

**Theorem P2.2.25 (sum of cubes).** For $n \ge 0$,
$$\sum_{k=0}^{n} k^3 = \Bigl(\frac{n(n+1)}{2}\Bigr)^2 = (n?)^2.$$

Lean: Mathlib `sum_range_pow` (proved in Mathlib) for the general power sum; the identity for cubes is not stated in Mathlib under its own name.

*Proof.* Perturb $\sum_{k=0}^{n} k^4$, and use the two previous theorems for the lower powers. Since $(k+1)^4 = k^4 + 4k^3 + 6k^2 + 4k + 1$, the fourth powers cancel as in the last proof, and
$$(n+1)^4 = 4 \sum_{k=0}^{n} k^3 + 6 \sum_{k=0}^{n} k^2 + 4 \sum_{k=0}^{n} k + (n + 1).$$
By the two theorems above, $6 \sum k^2 + 4 \sum k + (n+1) = n(n+1)(2n+1) + 2n(n+1) + (n+1) = (n+1)(2n^2 + 3n + 1) = (n+1)^2 (2n + 1)$. So $4 \sum_{k=0}^{n} k^3 = (n+1)^2 \bigl((n+1)^2 - (2n+1)\bigr) = (n+1)^2 n^2$. Divide by $4$. $\square$

The pattern of the last two proofs is the same for every power, and the next proposition states it once and for all.

**Proposition P2.2.26 (power sums).** For $m \ge 0$ let $S_m(n) = \sum_{k=0}^{n} k^m$, with $S_0(n) = n + 1$. Then
$$(n+1)^{m+1} = \sum_{j=0}^{m} \binom{m+1}{j} S_j(n).$$
So $S_m(n)$ is a polynomial in $n$ of degree $m + 1$ with leading coefficient $\frac{1}{m+1}$, with rational coefficients.

Lean: Mathlib `sum_range_pow` (proved in Mathlib), Faulhaber's formula for $\sum_{k < n} k^p$ with the Bernoulli numbers `bernoulli`; the binomial theorem is `add_pow`.

*Proof.* The identity comes from perturbing $S_{m+1}(n)$ and expanding by the binomial theorem; the statement on degrees then follows by strong induction. By the binomial theorem of P1, $(k + 1)^{m+1} = \sum_{j=0}^{m+1} \binom{m+1}{j} k^j$, so the perturbation identity and the interchange of two finite sums give
$$S_{m+1}(n) + (n+1)^{m+1} = 0^{m+1} + \sum_{j=0}^{m+1} \binom{m+1}{j} S_j(n).$$
Here $0^{m+1} = 0$, and the term $j = m + 1$ on the right is $S_{m+1}(n)$, which cancels. This proves the identity. For the second claim use strong induction on $m$. For $m = 0$, $S_0(n) = n + 1$ has degree $1$ and leading coefficient $1$. For $m \ge 1$, the identity gives $(m+1) S_m(n) = (n+1)^{m+1} - \sum_{j=0}^{m-1} \binom{m+1}{j} S_j(n)$. By the induction hypothesis each $S_j(n)$ with $j < m$ has degree $j + 1 \le m$. So the right side has degree $m + 1$ with leading coefficient $1$, and $S_m(n)$ has degree $m + 1$ with leading coefficient $\frac{1}{m+1}$. $\square$

### Proof

Every proof here applies the perturbation identity, writes the shifted term $a_{k+1}$ through terms whose sums are known and the sum itself, and solves the linear equation for the unknown sum. When the sum appears on the right with a coefficient other than $1$, as in the geometric sum, the equation can be solved at once. When the coefficient is $1$ the sum cancels, so the right move is to perturb a higher sum, as for squares, cubes and power sums. The arithmetic sum also has a proof by reflection: $a + bk$ and $a + b(n - k)$ add up to $2a + bn$ for every $k$, so the sum is the number of terms times the average of the first and the last term.

### Examples

**Example P2.2.27 (a sum with halves).** Take $x = \frac12$ in the theorem on $\sum k x^k$. Then $(1 - x)^2 = \frac14$, and
$$\sum_{k=0}^{n} \frac{k}{2^k} = 4 \Bigl(\frac12 - \frac{n+1}{2^{n+1}} + \frac{n}{2^{n+2}}\Bigr) = 2 - \frac{2(n+1)}{2^{n}} + \frac{n}{2^{n}} = 2 - \frac{n + 2}{2^n}.$$
For $n = 4$ the sum is $0 + \frac12 + \frac24 + \frac38 + \frac4{16} = \frac{13}{8}$, and $2 - \frac{6}{16} = \frac{13}{8}$. As $n \to \infty$ the sum tends to $2$. The limit $2$ is the expected number of trials up to and including the first success, when each trial succeeds with probability $\frac12$, because that number is $k$ with probability $2^{-k}$.

**Example P2.2.28 (alternating signs).** Take $x = -1$ and $a = 1$ in the geometric sum: $\sum_{k=0}^{n} (-1)^k = \frac{1 - (-1)^{n+1}}{2}$. This is $1$ for even $n$ and $0$ for odd $n$, so the sum is the bracket $[n \text{ even}]$ of Section 1.1.

**Example P2.2.29 (binary numbers).** Take $x = 2$: $\sum_{k=0}^{n} 2^k = 2^{n+1} - 1$. The binary number with $n + 1$ ones is one less than the next power of $2$. So a counter with $n + 1$ bits holds at most $2^{n+1} - 1$, and a binary tree in which every level $0$ to $n$ is full has $2^{n+1} - 1$ nodes.

**Example P2.2.30 (odd numbers).** The arithmetic sum with $a = 1$ and $b = 2$ gives $\sum_{k=0}^{n-1} (2k + 1) = n(1 + (n-1)) = n^2$. So the first $n$ odd numbers add up to $n^2$. The picture is a square of $n^2$ points, cut into $n$ L-shaped layers of $1, 3, 5, \dots$ points.

### Exercises

Exercises 1 to 3 are direct applications of the geometric and the $\sum k x^k$ formulas, with Exercise 3 at $x = -1$. Exercises 4 to 6 repeat the perturbation of a higher sum for $k^2 x^k$ and for fourth powers, and Exercise 5 reduces to the cubes and squares. Exercises 7 and 8 give proofs by other means, by induction for the cubes and by limits for the infinite sum. Exercise 9 asks the reader to find which sum to perturb when the terms are harmonic numbers, and Exercise 10 gives a second proof of the sum of cubes by a counting argument on a square.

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

Mathlib states the geometric sum over a division ring and in a division-free form that holds in every ring, which is the step of the perturbation proof just before the division; it also has the sum over an interval of indices and the two infinite sums above. The perturbation identity is the pair of lemmas that split a sum over a range at its last and at its first term, and a Lean proof of the theorem on $\sum k x^k$ follows the text. For power sums Mathlib proves Faulhaber's formula with the Bernoulli numbers, a topic of Chapter 11, and Proposition P2.2.26 is the recurrence behind it. Squares and cubes have no names there; an induction closed by ring arithmetic proves each.

### Notes and history

TAOCP states the geometric sum as eq. 1.2.3(14) and the arithmetic sum as eq. 1.2.3(15), and proves both by manipulation of sums. The sum of squares is eq. 1.2.6(12) in the form of a sum of binomial coefficients, and Chapter 3 gives a third proof with finite calculus. Section 1.2.3 of TAOCP and its exercises also treat $\sum k x^k$.

The name *perturbation method* is from the spine text `GKP94`. The sums of squares and of cubes are very old. Aryabhata stated both around the year 500, and al-Karaji and Ibn al-Haytham gave proofs for cubes and for fourth powers. Jacob Bernoulli gave a rule for all power sums in his book of 1713, and the coefficients of his rule are the numbers now named after him. The identity $\sum k^3 = (\sum k)^2$ is attributed to Nicomachus of Gerasa, who noted that the cubes are sums of consecutive odd numbers.
