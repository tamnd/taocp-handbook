---
title: Multinomials, partial sums and q-binomials
sources: [GKP94, Knu97]
reads_with: [GKP94:5.5, GKP94:5.7]
requires: [P1, P2.3, P2.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Multinomials, partial sums and q-binomials

### Statement

The binomial coefficient counts words in two letters, and four questions go beyond it. How many words use more than two letters? Which partial sums of a row of Pascal's triangle have a closed form, given that the full row sums to $2^n$ but a partial row usually does not? Is there a polynomial in $q$ that counts subsets with a weight and becomes $\binom nk$ at $q=1$? And is there one notation that covers nearly every sum of this chapter? The answers are the multinomial coefficients, two special partial sums, the $q$-binomial coefficients and the hypergeometric series.

**Definition P2.7.58 (multinomial coefficient).** Let $m \ge 1$ and let $k_1, \dots, k_m$ be nonnegative integers with the sum $n = k_1 + \cdots + k_m$. The *multinomial coefficient* is
$$\binom{n}{k_1, k_2, \dots, k_m} = \frac{n!}{k_1!\,k_2! \cdots k_m!}.$$
For $m = 2$ it is the binomial coefficient: $\binom{n}{k, n-k} = \binom{n}{k}$.

**Example P2.7.59.** The word AABC has $n = 4$ letters, with $k_1 = 2$ letters A, $k_2 = 1$ letter B and $k_3 = 1$ letter C. The multinomial coefficient is $\frac{4!}{2!\,1!\,1!} = 12$, and it counts the words with these letters: AABC, AACB, ABAC, ABCA, ACAB, ACBA, BAAC, BACA, BCAA, CAAB, CABA and CBAA.

**Example P2.7.60.** The word BOOKKEEPER has $10$ letters: one B, two O, two K, three E, one P and one R. The number of words with the same letters is $\frac{10!}{2!\,2!\,3!} = \frac{3628800}{24} = 151200$.

The proof is the usual trick for counting with repetitions: tell identical letters apart, count all arrangements, and divide by the number of ways to permute the labels.

**Theorem P2.7.61 (words with given letters).** Let $k_1, \dots, k_m$ be nonnegative integers with the sum $n$. The number of words of length $n$ with $k_i$ letters equal to $i$, for each $i$, is $\binom{n}{k_1, \dots, k_m}$.

Lean: Mathlib `Nat.multinomial`, with the defining equation `Nat.multinomial_spec` (proved in Mathlib).

*Proof.* Give the $k_i$ copies of the letter $i$ the distinct labels $1, \dots, k_i$. Then the $n$ labeled letters are distinct, and there are $n!$ ways to put them in a row (Section 6.1). Each word arises from exactly $k_1!\,k_2! \cdots k_m!$ rows, one for each way to order the labels of each letter among themselves. So the number of words is $n!/(k_1! \cdots k_m!)$. $\square$

A multinomial coefficient is also a product of ordinary binomials, which is how to compute one by hand: place the letters one kind at a time.

**Theorem P2.7.62 (product form).** Let $k_1, \dots, k_m$ be nonnegative integers and let $s_j = k_1 + \cdots + k_j$. Then
$$\binom{s_m}{k_1, \dots, k_m} = \binom{s_2}{s_1}\binom{s_3}{s_2}\cdots\binom{s_m}{s_{m-1}}.$$

Lean: Mathlib `Nat.multinomial_insert`, and `List.multinomial_cons` for a list (proved in Mathlib).

*Proof.* Since $0 \le s_{j-1} \le s_j$, the factorial form gives $\binom{s_j}{s_{j-1}} = \frac{s_j!}{s_{j-1}!\,k_j!}$. In the product the factor $s_j!$ in the numerator of one term cancels with the factor $s_j!$ in the denominator of the next term. What remains is $\frac{s_m!}{s_1!\,k_2! \cdots k_m!}$, and $s_1 = k_1$. $\square$

Expanding a power of a sum is the same counting problem, so the binomial theorem generalizes with these coefficients.

**Theorem P2.7.63 (multinomial theorem).** For all real $x_1, \dots, x_m$ and every integer $n \ge 0$,
$$(x_1 + \cdots + x_m)^n = \sum_{\substack{k_1 + \cdots + k_m = n \\ k_1, \dots, k_m \ge 0}} \binom{n}{k_1, \dots, k_m} x_1^{k_1} \cdots x_m^{k_m}.$$

Lean: Mathlib `Finset.sum_pow_eq_sum_piAntidiag` (proved in Mathlib).

*Proof.* The left side is a product of $n$ factors $x_1 + \cdots + x_m$. When the product is expanded, each term picks one $x_{i_j}$ from factor $j$, for $j = 1, \dots, n$. So the terms are in one to one correspondence with the words $i_1 i_2 \cdots i_n$ over the letters $1, \dots, m$. A word with $k_i$ letters $i$ gives the term $x_1^{k_1} \cdots x_m^{k_m}$. By the theorem on words, there are $\binom{n}{k_1, \dots, k_m}$ such words. $\square$

Two families of partial sums can be found. In the first the upper index is $-2$, which makes the terms alternate, and pairing them gives the sum.

**Theorem P2.7.64 (alternating partial sum).** For every integer $n \ge 0$, $\sum_{k \le n}\binom{-2}{k} = (-1)^n\left\lceil \frac{n+1}{2}\right\rceil$.

Lean: not in Mathlib.

*Proof.* Negation of the upper index gives $\binom{-2}{k} = (-1)^k\binom{k+1}{k} = (-1)^k(k+1)$ for $k \ge 0$, and the terms with $k < 0$ are zero. So the sum is $1 - 2 + 3 - 4 + \cdots + (-1)^n(n+1)$. For odd $n = 2j + 1$, group the terms in $j + 1$ pairs $(2i - 1) - 2i = -1$; the sum is $-(j + 1) = -\frac{n+1}{2}$. For even $n = 2j$, the sum is the sum for $2j - 1$, which is $-j$, plus $2j + 1$, so it is $j + 1 = \left\lceil\frac{2j+1}{2}\right\rceil$. In both cases this is the right side. $\square$

In the second a linear factor $k-\frac m2$ makes the terms telescope.

**Theorem P2.7.65 (a partial sum with a linear factor).** For every real $m$ and every integer $n$,
$$\sum_{k \le n}\binom{m}{k}\Bigl(k - \frac{m}{2}\Bigr) = -\frac{m}{2}\binom{m-1}{n}.$$

Lean: not in Mathlib.

*Proof.* For $n < 0$ both sides are zero. Absorption gives $k\binom{m}{k} = m\binom{m-1}{k-1}$, and the addition formula gives $\binom{m}{k} = \binom{m-1}{k} + \binom{m-1}{k-1}$, for every integer $k$. So
$$\binom{m}{k}\Bigl(k - \frac{m}{2}\Bigr) = m\binom{m-1}{k-1} - \frac{m}{2}\binom{m-1}{k} - \frac{m}{2}\binom{m-1}{k-1} = \frac{m}{2}\left(\binom{m-1}{k-1} - \binom{m-1}{k}\right).$$
The sum over $0 \le k \le n$ telescopes to $\frac{m}{2}\left(\binom{m-1}{-1} - \binom{m-1}{n}\right) = -\frac{m}{2}\binom{m-1}{n}$. $\square$

Symmetry gives a third case: half of a row of odd length.

**Corollary P2.7.66 (half of an odd row).** For every integer $n \ge 0$, $\sum_{k=0}^{n}\binom{2n+1}{k} = 4^n$.

Lean: Mathlib `Nat.sum_range_choose_halfway` (proved in Mathlib).

*Proof.* By symmetry, $\binom{2n+1}{k} = \binom{2n+1}{2n+1-k}$, and $k \mapsto 2n + 1 - k$ maps $\{0, \dots, n\}$ onto $\{n+1, \dots, 2n+1\}$. So the two halves of the row have the same sum. The full row has the sum $2^{2n+1}$, so each half has the sum $2^{2n} = 4^n$. $\square$

**Remark P2.7.67 (partial sums in general).** For general $m$ and $n$ the partial sum $\sum_{k \le n}\binom{m}{k}$ has no closed form of the kind of this chapter. The two theorems above work because a linear factor, or the special upper index $-2$, makes the terms telescope or pair up. GKP94 Section 5.7 gives an algorithm that decides whether a partial sum of this kind telescopes.

For the third question, replace each integer $j$ in the factorial form by $1+q+\cdots+q^{j-1}$, which equals $(1-q^j)/(1-q)$. The result is a rational function that turns out to be a polynomial.

**Definition P2.7.68 (q-binomial coefficient).** Let $n \ge 0$ and $k$ be integers. For $0 \le k \le n$ the *$q$-binomial coefficient* is the rational function of $q$
$$\binom{n}{k}_q = \frac{(1 - q^n)(1 - q^{n-1})\cdots(1 - q^{n-k+1})}{(1 - q)(1 - q^2)\cdots(1 - q^k)},$$
and $\binom{n}{k}_q = 0$ for $k < 0$ and for $k > n$. In particular $\binom{n}{0}_q = \binom{n}{n}_q = 1$.

**Example P2.7.69.** For $k = 1$ the definition gives $\binom{n}{1}_q = \frac{1 - q^n}{1 - q} = 1 + q + \cdots + q^{n-1}$. Its value at $q = 1$ is $n = \binom{n}{1}$.

**Example P2.7.70.** For $n = 4$ and $k = 2$ the definition gives
$$\binom{4}{2}_q = \frac{(1 - q^4)(1 - q^3)}{(1 - q)(1 - q^2)} = (1 + q^2)(1 + q + q^2) = 1 + q + 2q^2 + q^3 + q^4.$$
The sum of the coefficients is $6 = \binom42$, and the coefficients read the same in both directions.

The two $q$-Pascal rules show that these rational functions are polynomials with nonnegative coefficients; the proof is a calculation on the defining quotients.

**Theorem P2.7.71 (q-Pascal rules).** For every integer $n \ge 1$ and every integer $k$,
$$\binom{n}{k}_q = \binom{n-1}{k-1}_q + q^k\binom{n-1}{k}_q = q^{n-k}\binom{n-1}{k-1}_q + \binom{n-1}{k}_q.$$
So each $\binom{n}{k}_q$ is a polynomial in $q$ with nonnegative integer coefficients, and its value at $q = 1$ is $\binom{n}{k}$.

Lean: not in Mathlib; Mathlib lists the $q$-binomials as future work in `RingTheory/Polynomial/Pochhammer`.

*Proof.* If $k < 0$ or $k > n$ all terms are zero. If $k = 0$ or $k = n$ one term on each side is $1$ and the other terms are zero, since $q^0 = 1$. Let $1 \le k \le n - 1$. The definition gives $\binom{n-1}{k}_q = \binom{n-1}{k-1}_q \cdot \frac{1 - q^{n-k}}{1 - q^k}$ and $\binom{n}{k}_q = \binom{n-1}{k-1}_q \cdot \frac{1 - q^n}{1 - q^k}$. So
$$\binom{n}{k}_q - \binom{n-1}{k-1}_q = \binom{n-1}{k-1}_q\,\frac{q^k - q^n}{1 - q^k} = q^k\binom{n-1}{k-1}_q\,\frac{1 - q^{n-k}}{1 - q^k} = q^k\binom{n-1}{k}_q.$$
The second rule follows in the same way. The definition gives $\binom{n}{k}_q = \binom{n-1}{k}_q\,\frac{1 - q^n}{1 - q^{n-k}}$ and $\binom{n-1}{k-1}_q = \binom{n-1}{k}_q\,\frac{1 - q^k}{1 - q^{n-k}}$, so $\binom{n}{k}_q - \binom{n-1}{k}_q = \binom{n-1}{k}_q\,\frac{q^{n-k}(1 - q^k)}{1 - q^{n-k}} = q^{n-k}\binom{n-1}{k-1}_q$. The rules build each $\binom{n}{k}_q$ from the row $n - 1$ with sums and products by powers of $q$, so induction on $n$ gives a polynomial with nonnegative integer coefficients. At $q = 1$ the rules become the addition formula, and induction gives the value $\binom{n}{k}$. $\square$

The coefficients count subsets weighted by element sum, measured from the smallest possible sum $\binom{k+1}{2}$, and the second $q$-Pascal rule is the split by whether $n$ belongs to the subset.

**Theorem P2.7.72 (q-binomials count subset sums).** Let $0 \le k \le n$. The coefficient of $q^j$ in $\binom{n}{k}_q$ is the number of $k$-element subsets of $\{1, \dots, n\}$ whose elements have the sum $j + \binom{k+1}{2}$.

Lean: not in Mathlib.

*Proof.* For a $k$-element subset $S$ let $w(S) = \sum_{s \in S} s - \binom{k+1}{2}$, and let $P_{n,k}(q) = \sum_S q^{w(S)}$ over the $k$-element subsets of $\{1, \dots, n\}$. The claim is $P_{n,k} = \binom{n}{k}_q$. For $k = 0$ or $k = n$ there is one subset, with $w = 0$, so $P = 1$. Let $1 \le k \le n - 1$. A subset that does not contain $n$ is a subset of $\{1, \dots, n-1\}$. A subset that contains $n$ is $S' \cup \{n\}$ for a $(k-1)$-element subset $S'$ of $\{1, \dots, n-1\}$, and $w(S' \cup \{n\}) = w(S') + \binom{k}{2} + n - \binom{k+1}{2} = w(S') + n - k$. So $P_{n,k} = P_{n-1,k} + q^{n-k}P_{n-1,k-1}$. This is the second $q$-Pascal rule, so induction on $n$ gives $P_{n,k} = \binom{n}{k}_q$. $\square$

The $q$-binomials also generalize the binomial theorem to a product expansion; multiplying in one more factor is again the $q$-Pascal rule.

**Theorem P2.7.73 (q-binomial theorem).** For every integer $n \ge 0$ and all real $q$ and $x$,
$$\prod_{j=0}^{n-1}(1 + q^j x) = \sum_k \binom{n}{k}_q\, q^{\binom{k}{2}}\, x^k.$$

Lean: not in Mathlib.

*Proof.* Induction on $n$. For $n = 0$ both sides are $1$. Assume the identity for $n$ and multiply both sides by $1 + q^n x$. The coefficient of $x^k$ on the right becomes $\binom{n}{k}_q q^{\binom{k}{2}} + q^n\binom{n}{k-1}_q q^{\binom{k-1}{2}}$. Since $\binom{k-1}{2} = \binom{k}{2} - (k - 1)$, this is $q^{\binom{k}{2}}\left(\binom{n}{k}_q + q^{n+1-k}\binom{n}{k-1}_q\right)$, and the second $q$-Pascal rule for $n + 1$ makes it $q^{\binom{k}{2}}\binom{n+1}{k}_q$. $\square$

For the fourth question, note that the ratio of consecutive terms in most sums of this chapter is a rational function of $k$. Such a series is called hypergeometric, and rising powers put all of them in one notation.

**Definition P2.7.74 (hypergeometric series).** Let $a$, $b$, $c$ and $z$ be real, and let $c$ be such that $c^{\overline{k}} \ne 0$ for the values of $k$ that occur. The *hypergeometric series* is
$$F(a, b; c; z) = \sum_{k \ge 0}\frac{a^{\overline{k}}\, b^{\overline{k}}}{c^{\overline{k}}}\,\frac{z^k}{k!},$$
with the rising powers $x^{\overline{k}} = x(x+1)\cdots(x+k-1)$ of Chapter 3. If $a = -n$ for an integer $n \ge 0$, then $a^{\overline{k}} = 0$ for $k > n$, the series is a finite sum, and only $c^{\overline{n}} \ne 0$ is needed. Otherwise the series is infinite, and P5 treats its convergence.

**Example P2.7.75.** Since $1^{\overline{k}} = k!$, the definition gives $F(1, 1; 1; z) = \sum_{k \ge 0} z^k$, the geometric series, which converges to $\frac{1}{1 - z}$ for $|z| < 1$.

**Example P2.7.76.** For an integer $n \ge 0$, $(-n)^{\overline{k}} = (-1)^k n^{\underline{k}}$, so $\frac{(-n)^{\overline{k}}}{k!} = (-1)^k\binom{n}{k}$. With $b = c$ this gives $F(-n, b; b; -z) = \sum_k \binom{n}{k}z^k = (1 + z)^n$, the binomial theorem.

Vandermonde's convolution then evaluates a hypergeometric sum at $z=1$; the proof converts rising powers to binomial coefficients with a real upper index and applies Section 7.1.

**Theorem P2.7.77 (Vandermonde in hypergeometric form).** Let $n \ge 0$ be an integer, and let $b$ and $c$ be real with $c^{\overline{n}} \ne 0$. Then
$$F(-n, b; c; 1) = \frac{(c - b)^{\overline{n}}}{c^{\overline{n}}}.$$

Lean: not in Mathlib.

*Proof.* The term $k$ of the left side is $(-1)^k n^{\underline{k}}\, b^{\overline{k}}/(c^{\overline{k}}\, k!)$, because $(-n)^{\overline{k}} = (-1)^k n^{\underline{k}}$. Multiply it by $c^{\overline{n}}/n!$. Since $c^{\overline{n}} = c^{\overline{k}}(c + k)^{\overline{n-k}}$ and $n^{\underline{k}}/n! = 1/(n-k)!$, the result is
$$(-1)^k\frac{b^{\overline{k}}}{k!}\cdot\frac{(c + k)^{\overline{n-k}}}{(n-k)!} = \binom{-b}{k}\binom{c + n - 1}{n - k}.$$
Here both factors come from the rule $x^{\overline{j}}/j! = \binom{x + j - 1}{j}$ and the negation of the upper index, $(-1)^k\binom{b + k - 1}{k} = \binom{-b}{k}$. Vandermonde's convolution gives $\sum_k \binom{-b}{k}\binom{c+n-1}{n-k} = \binom{c - b + n - 1}{n} = (c - b)^{\overline{n}}/n!$. Divide by $c^{\overline{n}}/n!$. $\square$

### Proof

The multinomial coefficient is proved by a count with labels, its product form by cancellation, the two partial sums by pairing and by telescoping, and the $q$-binomials by the $q$-Pascal rules, which reduce every question to an induction on $n$. The hypergeometric form of Vandermonde's convolution needs only a translation between rising powers and binomial coefficients.

### Examples

**Example P2.7.78.** The coefficient of $x^2y^3z^4$ in $(x + y + z)^9$ is $\binom{9}{2, 3, 4} = \frac{9!}{2!\,3!\,4!} = 1260$. The product form gives the same number as $\binom{5}{2}\binom{9}{5} = 10 \cdot 126$.

**Example P2.7.79.** The theorem with a linear factor, for $m = 4$ and $n = 1$, reads $\binom40(0 - 2) + \binom41(1 - 2) = -2\binom31$, that is, $-2 - 4 = -6$. For $m = -1$ it gives $\sum_{k \le n}(-1)^k\left(k + \frac12\right) = \frac12\binom{-2}{n} = \frac12(-1)^n(n+1)$.

**Example P2.7.80.** The $3$-element subsets of $\{1, \dots, 5\}$ have the sums $6, 7, 8, 8, 9, 9, 10, 10, 11, 12$. After the shift by $\binom42 = 6$ they give the polynomial $1 + q + 2q^2 + 2q^3 + 2q^4 + q^5 + q^6 = \binom{5}{3}_q$, and this is also $\binom52_q$. The reason is that the definition is the quotient of $(1-q)(1-q^2)\cdots(1-q^n)$ by the two products for $k$ and for $n - k$, and this form is symmetric in $k$ and $n - k$.

**Example P2.7.81.** The $q$-binomial theorem for $n = 2$ reads $(1 + x)(1 + qx) = 1 + (1 + q)x + q x^2$, with $\binom21_q = 1 + q$ and $q^{\binom22} = q$.

**Example P2.7.82.** The theorem on hypergeometric series with $n = 2$, $b = \frac12$ and $c = \frac32$ gives the three terms $1$, $\frac{(-2)(1/2)}{3/2} = -\frac23$ and $\frac{(-2)(-1)(1/2)(3/2)}{(3/2)(5/2) \cdot 2!} = \frac15$ on the left side, with the sum $\frac{8}{15}$, and $\frac{1^{\overline{2}}}{(3/2)^{\overline{2}}} = \frac{2}{15/4} = \frac{8}{15}$ for the right side.

### Exercises

Exercises 1 and 2 count words and read off a coefficient, and Exercises 3 and 4 prove general facts about multinomials. Exercises 5 and 6 use the partial sums, and Exercise 6 combines one with the half row. Exercises 7 and 8 work with the $q$-binomials, a computation and a symmetry proved through subsets, and Exercise 9 asks for one hypergeometric value in two ways.

1. [10] How many words can be formed with all the letters of COMMITTEE?
2. [M15] Find the coefficient of $x^2y^3z^4$ in $(2x - y + z)^9$.
3. [M15] Prove that the sum of $\binom{n}{k_1, \dots, k_m}$ over all $k_1 + \cdots + k_m = n$ is $m^n$.
4. [M20] Prove that $\binom{n}{k_1, \dots, k_m} = \sum_i \binom{n-1}{k_1, \dots, k_i - 1, \dots, k_m}$ for $n \ge 1$, where the sum is over the $i$ with $k_i \ge 1$.
5. [M20] Prove that $\sum_{k \le n}\binom{-3}{k} = (-1)^n\left\lfloor\frac{(n+2)^2}{4}\right\rfloor$ for every integer $n \ge 0$.
6. [M20] Use the theorem with a linear factor and the corollary on half of an odd row to find $\sum_{k=0}^{n} k\binom{2n+1}{k}$ in closed form.
7. [M15] Compute $\binom52_q$ from a $q$-Pascal rule, and check its value at $q = 1$.
8. [M20] Prove that $q^{k(n-k)}\binom{n}{k}_{1/q} = \binom{n}{k}_q$ for $0 \le k \le n$, so the coefficients of $\binom{n}{k}_q$ read the same in both directions. Use the subsets of $\{1, \dots, n\}$ and the map $s \mapsto n + 1 - s$.
9. [M22] Prove that $F(-n, -n; 1; 1) = \binom{2n}{n}$ in two ways: by the theorem of this section, and by the sum of the squares of a row from Section 7.1.

### Lean

Mathlib defines the multinomial coefficient and proves the product form (as the step that adds one part), the multinomial theorem and the half row of an odd row, so Theorems P2.7.61 to P2.7.63 and Corollary P2.7.66 are available there.

Mathlib defines the hypergeometric series but does not prove the value of $F(-n, b; c; 1)$, and it has neither the $q$-binomial coefficients nor the partial sums with a negative upper index. Those partial sums need the book's coefficient over the reals, because the upper index is negative or real.

### Notes and history

Leibniz found the multinomial theorem near the end of the seventeenth century, and Abraham de Moivre published a proof in 1697. The $q$-binomial coefficients are due to Gauss (1808), who used them to evaluate quadratic Gauss sums, and they are also called Gaussian polynomials. The coefficient of $q^j$ in $\binom{n}{k}_q$ also counts the words with $k$ letters $1$ and $n - k$ letters $0$ that have exactly $j$ inversions, that is, $j$ pairs of a $1$ before a $0$; Volume 3 uses this fact for the inversions of permutations of a multiset. Gauss studied the hypergeometric series in a long paper of 1812, and the theorem on $F(-n, b; c; 1)$ is the finite case of his evaluation of $F(a, b; c; 1)$. GKP94 Sections 5.5 and 5.6 show that almost every identity of this chapter is a hypergeometric identity, and P3 continues that point of view.

TAOCP states the partial sums as eqs. 1.2.6(36) to 1.2.6(38), the hypergeometric series as eq. 1.2.6(39), the $q$-binomials as eq. 1.2.6(40) and the multinomial coefficients as eqs. 1.2.6(41) to 1.2.6(43). The table closes the chapter: it gives the item of P2 that matches each equation of TAOCP 1.2 which the outline assigns to this chapter.

| TAOCP 1.2 | Result of P2 |
|---|---|
| 1.2.6(16) | Theorem P2.7.44 (Abel's identity) |
| 1.2.6(21) | Theorem P2.7.5 (Vandermonde's convolution) |
| 1.2.6(22) | Corollary P2.7.7 (indices running together) |
| 1.2.6(23) | Corollary P2.7.8 (negated form) |
| 1.2.6(24) | Corollary P2.7.9 (a sum with two limits) |
| 1.2.6(25) | Corollary P2.7.10 (upper indices running) |
| 1.2.6(26) | Theorem P2.7.52 (convolution of A and B) |
| 1.2.6(27) to 1.2.6(29) | Examples P2.7.53 to P2.7.55 |
| 1.2.6(30) | Theorem P2.7.50 (convolution of A) |
| 1.2.6(31), 1.2.6(32) | Corollary P2.7.34 (factorials in falling powers) |
| 1.2.6(33) | Theorem P2.7.18 (orthogonality) |
| 1.2.6(34) | Theorem P2.7.28 (difference of a polynomial) |
| 1.2.6(35) | Corollary P2.7.29 (a sum with a free step) |
| 1.2.6(36) | Remark P2.7.67 (partial sums in general) |
| 1.2.6(37) | Theorem P2.7.64 (alternating partial sum) |
| 1.2.6(38) | Theorem P2.7.65 (a partial sum with a linear factor) |
| 1.2.6(39) | Definition P2.7.74 (hypergeometric series), Theorem P2.7.77 (Vandermonde in hypergeometric form) |
| 1.2.6(40) | Definition P2.7.68 (q-binomial coefficient), Theorem P2.7.71 (q-Pascal rules) |
| 1.2.6(41) | Definition P2.7.58 (multinomial coefficient) |
| 1.2.6(42) | Theorem P2.7.63 (multinomial theorem) |
| 1.2.6(43) | Theorem P2.7.62 (product form) |
