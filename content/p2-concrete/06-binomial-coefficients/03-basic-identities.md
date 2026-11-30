---
title: The basic identities
sources: [GKP94, Knu97]
reads_with: [GKP94:5.1, GKP94:5.2]
requires: [P1, P2.1, P2.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## The basic identities

### Statement

This section proves the identities that TAOCP lists as eqs. 1.2.6(7) to 1.2.6(14) and 1.2.6(17) to 1.2.6(20). Most of them hold for every real upper index $r$ and every integer lower index $k$. The proofs work with the definition of Section 6.2,
$$\binom{r}{k} = \frac{r^{\underline{k}}}{k!} \quad (k \ge 0), \qquad \binom{r}{k} = 0 \quad (k < 0),$$
and with the rule $r^{\underline{k+1}} = r^{\underline{k}}(r - k) = r\,(r - 1)^{\underline{k}}$ of Section 3.1. Each theorem states the range of its variables. A reader who applies an identity outside that range can get a false result.

**Theorem P2.6.33 (absorption).** For every real $r$ and every integer $k \ne 0$,
$$\binom{r}{k} = \frac{r}{k} \binom{r - 1}{k - 1}.$$
This is eq. 1.2.6(7). The form $k \binom{r}{k} = r \binom{r - 1}{k - 1}$ holds for all integers $k$, also for $k = 0$.

Lean: `Nat.add_one_mul_choose_eq` in Mathlib, the case of natural numbers in the form $(n + 1)\binom{n}{k} = \binom{n+1}{k+1}(k + 1)$.

*Proof.* If $k < 0$, both sides are $0$. If $k \ge 1$, then $r^{\underline{k}} = r\,(r - 1)^{\underline{k-1}}$ and $k! = k\,(k - 1)!$, so $\binom{r}{k} = r\,(r - 1)^{\underline{k-1}}/(k\,(k - 1)!) = (r/k)\binom{r-1}{k-1}$. For the second form and $k = 0$, both sides are $0$. $\square$

**Corollary P2.6.34 (absorption at the other end).** For every real $r$ and every integer $k$ with $k \ne r$,
$$\binom{r}{k} = \frac{r}{r - k} \binom{r - 1}{k}.$$
This is eq. 1.2.6(8). The form $(r - k)\binom{r}{k} = r\binom{r - 1}{k}$ holds for all integers $k$.

Lean: `Nat.choose_mul_succ_eq` in Mathlib, in the form $\binom{n}{k}(n + 1) = \binom{n+1}{k}(n + 1 - k)$ for natural numbers.

*Proof.* If $k < 0$, both sides of the second form are $0$. If $k \ge 0$, then $(r - k)\,r^{\underline{k}} = r^{\underline{k+1}} = r\,(r - 1)^{\underline{k}}$. Divide by $k!$. If $k \ne r$, divide by $r - k$. $\square$

**Theorem P2.6.35 (addition formula).** For every real $r$ and every integer $k$,
$$\binom{r}{k} = \binom{r - 1}{k} + \binom{r - 1}{k - 1}.$$
This is eq. 1.2.6(9).

Lean: `Nat.choose_succ_succ'` (natural numbers) and `Ring.choose_succ_succ` (a binomial ring, natural $k$) in Mathlib.

*Proof.* If $k < 0$, all three terms are $0$. If $k = 0$, the equation is $1 = 1 + 0$. Let $k \ge 1$ and put $P = (r - 1)^{\underline{k-1}}$. Then $(r - 1)^{\underline{k}} = P\,(r - k)$ and $k! = k\,(k - 1)!$, so
$$\binom{r - 1}{k} + \binom{r - 1}{k - 1} = \frac{P\,(r - k)}{k!} + \frac{P\,k}{k!} = \frac{r\,P}{k!} = \frac{r^{\underline{k}}}{k!} = \binom{r}{k}. \;\square$$

**Theorem P2.6.36 (parallel summation).** For every real $r$ and every integer $n \ge 0$,
$$\sum_{k=0}^{n} \binom{r + k}{k} = \binom{r + n + 1}{n}.$$
This is eq. 1.2.6(10).

Lean: `Nat.sum_range_add_choose` in Mathlib, for natural $r$, in the form $\sum_{i=0}^{n}\binom{i+k}{k} = \binom{n+k+1}{k+1}$, which is the same identity after symmetry.

*Proof.* See the Proof part. $\square$

**Theorem P2.6.37 (upper summation).** For all integers $m \ge 0$ and $n \ge 0$,
$$\sum_{k=0}^{n} \binom{k}{m} = \binom{n + 1}{m + 1}.$$
This is eq. 1.2.6(11).

Lean: `Nat.sum_Icc_choose` in Mathlib, where the sum starts at $k = m$; the terms with $k < m$ are $0$.

*Proof.* See the Proof part. $\square$

**Corollary P2.6.38 (sum of squares).** For every integer $n \ge 0$,
$$\sum_{k=0}^{n} k^2 = 2\binom{n + 1}{3} + \binom{n + 1}{2}.$$
This is eq. 1.2.6(12). Section 2.2 finds the same sum by other means.

Lean: not yet stated in this form; Mathlib has `Finset.sum_range_id_mul_two` for the sum of $k$, and the square case follows from `Nat.sum_Icc_choose`.

*Proof.* For every integer $k$, $k^2 = 2\binom{k}{2} + \binom{k}{1}$, since $2 \cdot k(k - 1)/2 + k = k^2$. Sum over $0 \le k \le n$ and use upper summation with $m = 2$ and $m = 1$. $\square$

**Theorem P2.6.39 (binomial theorem).** For every integer $n \ge 0$ and all $x$ and $y$ in a commutative ring,
$$(x + y)^n = \sum_{k=0}^{n} \binom{n}{k} x^k y^{n-k}.$$
This is eq. 1.2.6(13). The sum can run over all integers $k$, since the other terms are $0$. The rule $x^0 = 1$ holds for every $x$, also for $x = 0$; this is eq. 1.2.6(14), and it is needed for $x = 0$ or $y = 0$.

Lean: `add_pow` (commutative semiring) and `Commute.add_pow` (two elements that commute) in Mathlib.

*Proof.* See the Proof part. $\square$

**Corollary P2.6.40 (row sums).** For every integer $n \ge 0$,
$$\sum_{k=0}^{n} \binom{n}{k} = 2^n, \qquad \sum_{k=0}^{n} (-1)^k \binom{n}{k} = [n = 0].$$

Lean: `Nat.sum_range_choose` and `Int.alternating_sum_range_choose` in Mathlib.

*Proof.* Put $x = y = 1$ in the binomial theorem, and then $x = -1$, $y = 1$. For $n = 0$ the second sum is $(-1 + 1)^0 = 0^0 = 1$, by eq. 1.2.6(14). $\square$

**Theorem P2.6.41 (negating the upper index).** For every real $r$ and every integer $k$,
$$\binom{r}{k} = (-1)^k \binom{k - r - 1}{k}.$$
This is eq. 1.2.6(17).

Lean: `Ring.choose_neg` in Mathlib, in the form $\binom{-r}{n} = (-1)^n \binom{r + n - 1}{n}$ for natural $n$.

*Proof.* If $k < 0$, both sides are $0$. If $k \ge 0$, change the sign of each of the $k$ factors of the falling power:
$$r(r - 1) \cdots (r - k + 1) = (-1)^k (-r)(1 - r) \cdots (k - 1 - r).$$
The product on the right has the factors $k - r - 1$ down to $-r$, so it is $(k - r - 1)^{\underline{k}}$. Divide by $k!$. $\square$

**Corollary P2.6.42 (the form for integers).** For every integer $n \ge 0$ and every integer $m$,
$$\binom{n}{m} = (-1)^{n-m} \binom{-(m + 1)}{n - m}.$$
This is eq. 1.2.6(19).

Lean: not yet stated; it follows from `TAOCP.binom` and the theorem above with $k = n - m$.

*Proof.* By symmetry, $\binom{n}{m} = \binom{n}{n - m}$. Apply the negation theorem with $k = n - m$: the new upper index is $(n - m) - n - 1 = -(m + 1)$. $\square$

**Theorem P2.6.43 (alternating partial sums).** For every real $r$ and every integer $n$,
$$\sum_{k \le n} (-1)^k \binom{r}{k} = (-1)^n \binom{r - 1}{n}.$$
This is eq. 1.2.6(18). The sum is finite, since the terms with $k < 0$ are $0$.

Lean: `Int.alternating_sum_range_choose_eq_choose` in Mathlib, for $r = n' + 1$ with natural $n'$.

*Proof.* If $n < 0$, both sides are $0$. For $n \ge 0$, use induction. For $n = 0$, both sides are $1$. The step from $n - 1$ to $n$ adds $(-1)^n \binom{r}{n}$ to the left side. On the right, by the addition formula,
$$(-1)^{n-1}\binom{r - 1}{n - 1} + (-1)^n \binom{r}{n} = (-1)^n \left( \binom{r}{n} - \binom{r - 1}{n - 1} \right) = (-1)^n \binom{r - 1}{n}. \;\square$$

**Theorem P2.6.44 (trinomial revision).** For every real $r$ and all integers $m$ and $k$,
$$\binom{r}{m}\binom{m}{k} = \binom{r}{k}\binom{r - k}{m - k}.$$
This is eq. 1.2.6(20).

Lean: `Nat.choose_mul` in Mathlib, for natural numbers $s \le k$ in the form $\binom{n}{k}\binom{k}{s} = \binom{n}{s}\binom{n-s}{k-s}$.

*Proof.* See the Proof part. $\square$

### Proof

**Parallel summation.** Use induction on $n$. For $n = 0$, both sides are $\binom{r}{0} = 1$. Assume the identity for $n - 1$. Then
$$\sum_{k=0}^{n} \binom{r + k}{k} = \binom{r + n}{n - 1} + \binom{r + n}{n} = \binom{r + n + 1}{n},$$
by the addition formula with upper index $r + n + 1$. The identity is true for every real $r$, because the addition formula is. A second way to read it: the sum on the left adds the entries of a diagonal of Pascal's triangle, and the result is the entry just below the last one.

**Upper summation.** Use induction on $n$. For $n = 0$ the left side is $\binom{0}{m}$, which is $1$ for $m = 0$ and $0$ for $m \ge 1$, and so is $\binom{1}{m+1}$. Assume the identity for $n - 1$. Then
$$\sum_{k=0}^{n} \binom{k}{m} = \binom{n}{m + 1} + \binom{n}{m} = \binom{n + 1}{m + 1}.$$
A counting proof: a $(m + 1)$-subset of $\{0, 1, \dots, n\}$ has a largest element $k$, and the other $m$ elements form an $m$-subset of $\{0, \dots, k - 1\}$. There are $\binom{k}{m}$ such subsets for each $k$. The hypothesis $m \ge 0$ is needed: for $m = -1$ the left side is $0$ and the right side is $\binom{n+1}{0} = 1$.

Upper summation also follows from parallel summation. Put $r = m$ and sum $\binom{m + j}{j} = \binom{m + j}{m}$ for $0 \le j \le n - m$; by symmetry, this is the sum of $\binom{k}{m}$ for $m \le k \le n$.

**The binomial theorem.** Use induction on $n$. For $n = 0$ both sides are $1$, by the rule $x^0 = y^0 = 1$. Assume the theorem for $n - 1$. Then
$$(x + y)^n = (x + y)\sum_{k} \binom{n - 1}{k} x^k y^{n-1-k} = \sum_{k} \binom{n - 1}{k - 1} x^k y^{n-k} + \sum_{k} \binom{n - 1}{k} x^k y^{n-k}.$$
In the first sum the index was shifted from $k$ to $k - 1$. By the addition formula, the two coefficients of $x^k y^{n-k}$ add up to $\binom{n}{k}$. The sums run over all integers $k$; only $0 \le k \le n$ give nonzero terms, so no term $y^{-1}$ occurs. The proof uses $xy = yx$. That is why Mathlib has the separate form `Commute.add_pow` for rings that are not commutative.

A counting proof: expand the product of $n$ factors $(x + y)$. Each term picks $x$ from some of the factors and $y$ from the others. The terms with $x$ from exactly $k$ factors give $x^k y^{n-k}$, and there are $\binom{n}{k}$ ways to choose those $k$ factors.

**Trinomial revision.** If $k < 0$, both sides are $0$, since $\binom{m}{k} = \binom{r}{k} = 0$. If $m < k$, then $m - k < 0$, so the right side is $0$. The left side is $0$ too: if $m < 0$, then $\binom{r}{m} = 0$; if $0 \le m < k$, then $\binom{m}{k} = 0$. Now let $0 \le k \le m$. The factors $m^{\underline{k}}$ and $k!$ give $\binom{m}{k} = m!/(k!(m - k)!)$. Also $r^{\underline{m}} = r^{\underline{k}}\,(r - k)^{\underline{m-k}}$, since the first $k$ factors of $r^{\underline{m}}$ form $r^{\underline{k}}$ and the next $m - k$ factors start at $r - k$. So
$$\binom{r}{m}\binom{m}{k} = \frac{r^{\underline{m}}}{m!}\cdot\frac{m!}{k!\,(m - k)!} = \frac{r^{\underline{k}}}{k!}\cdot\frac{(r - k)^{\underline{m-k}}}{(m - k)!} = \binom{r}{k}\binom{r - k}{m - k}.$$
For natural $r$ there is a counting proof. Both sides count pairs $(A, B)$ with $B \subseteq A \subseteq S$, $|S| = r$, $|A| = m$ and $|B| = k$. The left side chooses $A$ first and then $B$ inside $A$. The right side chooses $B$ first and then the $m - k$ other elements of $A$ outside $B$.

### Examples

**Example P2.6.45.** A sum with absorption. Since $k\binom{5}{k} = 5\binom{4}{k-1}$,
$$\sum_{k} k \binom{5}{k} = 5 \sum_{k} \binom{4}{k - 1} = 5 \cdot 2^4 = 80.$$
Directly: $0 + 5 + 20 + 30 + 20 + 5 = 80$.

**Example P2.6.46.** Upper summation with $m = 2$ and $n = 6$ gives $\binom{2}{2} + \binom{3}{2} + \dots + \binom{6}{2} = 1 + 3 + 6 + 10 + 15 = 35 = \binom{7}{3}$. Parallel summation with $r = 3$ and $n = 4$ gives $\binom{3}{0} + \binom{4}{1} + \binom{5}{2} + \binom{6}{3} + \binom{7}{4} = 1 + 4 + 10 + 20 + 35 = 70 = \binom{8}{4}$.

**Example P2.6.47.** The sum of squares for $n = 10$ is $2\binom{11}{3} + \binom{11}{2} = 2 \cdot 165 + 55 = 385$, which agrees with $1 + 4 + 9 + \dots + 100 = 385$.

**Example P2.6.48.** Negation. With $r = -2$ and $k = 3$, the theorem gives $\binom{-2}{3} = (-1)^3\binom{4}{3} = -4$. Directly: $(-2)(-3)(-4)/6 = -4$. With eq. 1.2.6(19), $\binom{5}{2} = (-1)^3\binom{-3}{3} = -(-3)(-4)(-5)/6 = 10$.

**Example P2.6.49.** Alternating partial sums. With $r = 5$ and $n = 2$, the left side is $1 - 5 + 10 = 6$, and the right side is $\binom{4}{2} = 6$. For $n \ge r$ with natural $r \ge 1$ the right side is $0$; this is the second row sum of the corollary.

**Example P2.6.50.** Trinomial revision with $r = 6$, $m = 3$ and $k = 1$: $\binom{6}{3}\binom{3}{1} = 20 \cdot 3 = 60$, and $\binom{6}{1}\binom{5}{2} = 6 \cdot 10 = 60$. The left side counts the committees of $3$ out of $6$ people with a chair; the right side chooses the chair first.

### Exercises

1. [M12] Evaluate $\sum_{k} k\binom{8}{k}$ by absorption, and check the result against the direct sum.
2. [M10] Evaluate $\sum_{k=0}^{10} \binom{k}{3}$ in closed form.
3. [10] Expand $(2x - 3)^4$ with the binomial theorem.
4. [M20] Find integers $a$, $b$, $c$ with $k^3 = a\binom{k}{3} + b\binom{k}{2} + c\binom{k}{1}$ for all integers $k$, and deduce a closed form of $\sum_{k=0}^{n} k^3$ in terms of binomial coefficients.
5. [M18] Prove that $\sum_{k} (-1)^k k \binom{n}{k} = 0$ for every integer $n \ge 2$. What is the value for $n = 1$?
6. [M12] Evaluate $\sum_{k=0}^{5} (-1)^k \binom{7}{k}$ with eq. 1.2.6(18), and check it directly.
7. [M22] A group of $n$ people chooses a committee, and the committee chooses a subcommittee of $k$ members. Prove that $\sum_{m} \binom{n}{m}\binom{m}{k} = \binom{n}{k} 2^{n-k}$ for integers $n, k \ge 0$, once with trinomial revision and once by counting.
8. [M15] Compute $\binom{-3}{4}$ from the definition and with the negation theorem.

### Lean

The natural number versions of all identities of this section are in Mathlib: `Nat.add_one_mul_choose_eq` and `Nat.choose_mul_succ_eq` (absorption), `Nat.choose_succ_succ'` (addition formula), `Nat.sum_range_add_choose` (parallel summation), `Nat.sum_Icc_choose` (upper summation), `add_pow` and `Commute.add_pow` (binomial theorem), `Nat.sum_range_choose` and `Int.alternating_sum_range_choose` (row sums), `Int.alternating_sum_range_choose_eq_choose` (alternating partial sums for a natural upper index) and `Nat.choose_mul` (trinomial revision). For a general upper index, `Ring.choose_succ_succ` and `Ring.choose_neg` cover the addition formula and the negation of the upper index, with a natural lower index.

For TAOCP's symbol `TAOCP.binom` in TAOCP/Notation (tamnd/taocp-lean main), with an integer lower index, the identities of this section are not yet stated. The plan is to prove each one for $k \ge 0$ by the same algebra as above, with `descPochhammer` and its rule `descPochhammer_succ_right`, and to dispose of $k < 0$ with `TAOCP.binom_of_neg`.

### Notes and history

Upper summation and parallel summation are old: special cases, such as sums of triangular numbers, appear in Greek and Indian arithmetic. Pascal's treatise of 1654 proves several of them by induction, and it is one of the first texts to state induction as a method of proof. The name trinomial revision is from GKP94. The binomial theorem for natural exponents was known in the Islamic world and in China long before Isaac Newton, who extended it to fractional exponents around 1665; Section 6.4 treats that extension.

The table of identities in Section 1.2.6 of TAOCP is meant to be used as a toolbox. GKP94 Section 5.2 gives guidance on which tool to try first. A good rule is to bring the lower index to a simple form with symmetry or negation, to move factors out with absorption, and only then to sum.
