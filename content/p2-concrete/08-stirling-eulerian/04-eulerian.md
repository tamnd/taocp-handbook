---
title: Eulerian numbers
sources: [GKP94, Knu97]
reads_with: [GKP94:6.2]
requires: [P1, P2.6, P2.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Eulerian numbers

### Statement

A permutation written as a list goes up at some places and down at others, and the number of places where it goes up is a natural statistic. The permutations with a given number of ascents are counted by the Eulerian numbers, which turn out to describe $x^n$ once more, this time in binomial coefficients whose upper index is $x+k$, and to be tied to the Stirling numbers of the second kind by a pair of inverse sums. TAOCP uses them in Section 5.1.3 for the runs of a permutation, and this section prepares that use.

**Definition P2.8.44 (ascent and Eulerian number).** Let $a_1 a_2 \dots a_n$ be a permutation of $\{1, \dots, n\}$ written as a list. An *ascent* is an index $j$ with $1 \le j < n$ and $a_j < a_{j+1}$, and a *descent* is an index $j$ with $1 \le j < n$ and $a_j > a_{j+1}$. For integers $n \ge 0$ and $k$, the *Eulerian number* $\left\langle {n \atop k} \right\rangle$ is the number of permutations of $\{1, \dots, n\}$ with exactly $k$ ascents.

**Example P2.8.45.** For $n = 3$ the permutation $123$ has $2$ ascents, $321$ has none, and each of $132$, $213$, $231$ and $312$ has exactly one. So $\left\langle {3 \atop 0} \right\rangle = 1$, $\left\langle {3 \atop 1} \right\rangle = 4$ and $\left\langle {3 \atop 2} \right\rangle = 1$. The empty permutation has no ascent, so $\left\langle {0 \atop 0} \right\rangle = 1$.

**Example P2.8.46.** A permutation of $n \ge 1$ elements has between $0$ and $n - 1$ ascents, so $\left\langle {n \atop k} \right\rangle = 0$ for $k < 0$ and for $k \ge n$. The nonzero part of the rows for $n\le6$ is
$$\begin{array}{c|cccccc} n & k=0 & 1 & 2 & 3 & 4 & 5 \\ \hline 1 & 1 \\ 2 & 1 & 1 \\ 3 & 1 & 4 & 1 \\ 4 & 1 & 11 & 11 & 1 \\ 5 & 1 & 26 & 66 & 26 & 1 \\ 6 & 1 & 57 & 302 & 302 & 57 & 1 \end{array}$$

Bigger rows need a recurrence, found as for the Stirling numbers by inserting the largest element.

**Theorem P2.8.47 (recurrence of the Eulerian numbers).** For every integer $n \ge 1$ and every integer $k$,
$$\left\langle {n \atop k} \right\rangle = (k+1)\left\langle {n-1 \atop k} \right\rangle + (n-k)\left\langle {n-1 \atop k-1} \right\rangle.$$

Lean: `TAOCP.eulerian` of TAOCP/Notation (tamnd/taocp-lean main) is defined by this recurrence, with `TAOCP.eulerian_zero_zero` and `TAOCP.eulerian_succ_zero`; the count of permutations by ascents is not yet stated. Mathlib has no Eulerian numbers.

*Proof.* The idea is to insert $n$ into each gap of a permutation of $\{1, \dots, n-1\}$ and see how the number of ascents changes. For $n = 1$ the left side is $[k = 0]$, and the right side is $(k+1)[k = 0] + (1 - k)[k = 1] = [k = 0]$. Let $n \ge 2$. Every permutation of $\{1, \dots, n\}$ comes from exactly one permutation $b_1 \dots b_{n-1}$ of $\{1, \dots, n-1\}$ by the insertion of $n$ into one of the $n$ gaps: before $b_1$, between two neighbors, or after $b_{n-1}$. Let $b$ have $j$ ascents, and so $n - 2 - j$ descents. Insertion before $b_1$ adds a descent and keeps the number of ascents. Insertion into an ascent $b_i < b_{i+1}$ gives $b_i < n > b_{i+1}$, so the ascent stays and a descent is added. Insertion into a descent $b_i > b_{i+1}$ gives $b_i < n > b_{i+1}$, which adds one ascent. Insertion after $b_{n-1}$ adds one ascent. So $j + 1$ gaps keep $j$ ascents and $n - 1 - j$ gaps give $j + 1$ ascents. A permutation with $k$ ascents comes from $b$ with $j = k$ in $k + 1$ ways and from $b$ with $j = k - 1$ in $n - k$ ways. $\square$

The table is visibly symmetric, and a reflection explains why.

**Theorem P2.8.48 (symmetry and row sum).** For every integer $n \ge 1$ and every integer $k$, $\left\langle {n \atop k} \right\rangle = \left\langle {n \atop n-1-k} \right\rangle$, and $\sum_k \left\langle {n \atop k} \right\rangle = n!$.

Lean: not in Mathlib.

*Proof.* Complementing each entry turns ascents into descents. The map $a_1 \dots a_n \mapsto (n+1-a_1) \dots (n+1-a_n)$ is a one to one map of the permutations onto themselves, and it turns each ascent into a descent and each descent into an ascent. A permutation has $n - 1$ indices that are ascents or descents, so $k$ ascents become $n - 1 - k$ ascents. Each permutation has some number of ascents, so the row sum is $n!$. $\square$

The link with $x^n$ needs one identity between binomial coefficients, which carries the inductive step of the theorem after it.

**Lemma P2.8.49 (a step for Worpitzky).** For every real $x$ and all integers $n \ge 0$ and $k$,
$$x\binom{x+k}{n} = (n-k)\binom{x+k+1}{n+1} + (k+1)\binom{x+k}{n+1}.$$

Lean: not in Mathlib.

*Proof.* Both sides reduce to a multiple of $\binom{y}{n}$. Let $y = x + k$. The addition formula gives $\binom{y+1}{n+1} = \binom{y}{n+1} + \binom{y}{n}$, so the right side is $(n-k)\binom{y}{n} + (n+1)\binom{y}{n+1}$. The factorial form gives $(n+1)\binom{y}{n+1} = (y - n)\binom{y}{n}$. So the right side is $(n - k + y - n)\binom{y}{n} = (y - k)\binom{y}{n} = x\binom{x+k}{n}$. $\square$

This is exactly what multiplying by $x$ needs, and it gives the third expansion of $x^n$.

**Theorem P2.8.50 (Worpitzky's identity).** For every real $x$ and every integer $n \ge 0$,
$$x^n = \sum_k \left\langle {n \atop k} \right\rangle\binom{x+k}{n}.$$

Lean: not in Mathlib.

*Proof.* Multiplication by $x$ should reproduce the recurrence of the Eulerian numbers on the coefficients, and the lemma shows that it does. Use induction on $n$. For $n = 0$ the sum is $\left\langle {0 \atop 0} \right\rangle\binom{x}{0} = 1$. Assume the identity for $n$, multiply it by $x$ and use the lemma:
$$x^{n+1} = \sum_k \left\langle {n \atop k} \right\rangle\left((n-k)\binom{x+k+1}{n+1} + (k+1)\binom{x+k}{n+1}\right).$$
In the first part change $k$ to $k - 1$. The coefficient of $\binom{x+k}{n+1}$ becomes $(n+1-k)\left\langle {n \atop k-1} \right\rangle + (k+1)\left\langle {n \atop k} \right\rangle$, which is $\left\langle {n+1 \atop k} \right\rangle$ by the recurrence. $\square$

Worpitzky's identity can be inverted to give the numbers themselves as an alternating sum.

**Theorem P2.8.51 (explicit formula for the Eulerian numbers).** For all integers $n \ge 0$ and $k \ge 0$,
$$\left\langle {n \atop k} \right\rangle = \sum_{j=0}^{k}(-1)^j\binom{n+1}{j}(k+1-j)^n.$$

Lean: not in Mathlib.

*Proof.* Substitute Worpitzky's identity for the powers $m^n$, and Vandermonde's convolution collapses the double sum to one term. For $n = 0$ the right side is $1$ for $k = 0$ and $1 - 1 = 0$ for $k \ge 1$, as it should be. Let $n \ge 1$, and let $m \ge 1$ be an integer. Worpitzky's identity at $x = m$, with the symmetry and the change $j = n - 1 - k$, gives
$$m^n = \sum_j \left\langle {n \atop j} \right\rangle\binom{m+n-1-j}{n} = \sum_{j=0}^{m-1}\left\langle {n \atop j} \right\rangle\binom{m-1-j+n}{n},$$
because for $j \ge m$ the upper index $m + n - 1 - j$ lies between $0$ and $n - 1$. Put this with $m = k + 1 - i$ into the right side of the theorem:
$$\sum_{i=0}^{k}(-1)^i\binom{n+1}{i}\sum_{j=0}^{k-i}\left\langle {n \atop j} \right\rangle\binom{k-i-j+n}{n} = \sum_{j=0}^{k}\left\langle {n \atop j} \right\rangle\sum_{i=0}^{k-j}(-1)^i\binom{n+1}{i}\binom{k-j-i+n}{n}.$$
Let $p = k - j \ge 0$. For $0 \le i \le p$, negation of the upper index gives $\binom{p-i+n}{n} = \binom{p-i+n}{p-i} = (-1)^{p-i}\binom{-n-1}{p-i}$, and the right side is $0$ for $i > p$. So the inner sum is $(-1)^p\sum_i \binom{n+1}{i}\binom{-n-1}{p-i} = (-1)^p\binom{0}{p} = [p = 0]$ by Vandermonde's convolution. Only $j = k$ remains, and the result is $\left\langle {n \atop k} \right\rangle$. $\square$

Since both Worpitzky's identity and Section 8.1 expand $x^n$, comparing them links the Eulerian numbers to the Stirling numbers.

**Theorem P2.8.52 (Eulerian and Stirling).** For all integers $n \ge 0$ and $m \ge 0$,
$$m!{n \brace m} = \sum_k \left\langle {n \atop k} \right\rangle\binom{k}{n-m}, \qquad \left\langle {n \atop k} \right\rangle = \sum_m m!{n \brace m}\binom{n-m}{k}(-1)^{n-m-k}.$$

Lean: not in Mathlib.

*Proof.* Expand $x^n$ in falling powers in two ways and compare coefficients. Vandermonde's convolution gives $\binom{x+k}{n} = \sum_m \binom{x}{m}\binom{k}{n-m}$. Put this into Worpitzky's identity:
$$x^n = \sum_m \frac{x^{\underline{m}}}{m!}\sum_k \left\langle {n \atop k} \right\rangle\binom{k}{n-m}.$$
By Section 8.1, also $x^n = \sum_m {n \brace m}x^{\underline{m}}$. A polynomial has only one expansion in falling powers, so the coefficients of $x^{\underline{m}}$ agree, and this is the first identity. For the second, fix $n$ and let $b_j = (n-j)!{n \brace n-j}$ for $0 \le j \le n$, $b_j = 0$ for $j > n$, and $a_k = \left\langle {n \atop k} \right\rangle$. The first identity with $m = n - j$ says $b_j = \sum_k a_k\binom{k}{j}$. The computation in the proof of the inverse forms in Section 8.3, which uses the orthogonality of binomial coefficients, gives $a_k = \sum_j b_j\binom{j}{k}(-1)^{j-k}$. With $j = n - m$ this is the second identity. $\square$

Finally, Worpitzky's identity sums over $x$ in closed form.

**Corollary P2.8.53 (sums of powers).** For all integers $n \ge 0$ and $N \ge 0$,
$$\sum_{0 \le x < N} x^n = \sum_k \left\langle {n \atop k} \right\rangle\binom{N+k}{n+1}.$$

Lean: not in Mathlib.

*Proof.* Each term of Worpitzky's identity is a binomial coefficient in $x$, so the sum on the upper index applies. Sum Worpitzky's identity over $0 \le x < N$. The sum on the upper index (Section 6.3) gives $\sum_{0 \le x < N}\binom{x+k}{n} = \binom{N+k}{n+1} - \binom{k}{n+1}$. For the terms with $\left\langle {n \atop k} \right\rangle \ne 0$ the index satisfies $0 \le k \le \max(n-1, 0)$, so $\binom{k}{n+1} = 0$. $\square$

### Proof

The recurrence comes from the insertion of the largest element, as for both kinds of Stirling numbers, and the symmetry from the reflection $a \mapsto n + 1 - a$. Worpitzky's identity is an induction whose step is the lemma, a fact about one binomial coefficient. Everything else follows from Worpitzky's identity with tools of Chapter 7: the explicit formula from Vandermonde's convolution in the negated form, the link with Stirling numbers from the convolution and the uniqueness of the expansion in falling powers, and the inverse link from binomial inversion. The sums of powers follow from the sum on the upper index.

### Examples

**Example P2.8.54.** For $n = 3$ Worpitzky's identity is $x^3 = \binom{x}{3} + 4\binom{x+1}{3} + \binom{x+2}{3}$. At $x = 2$ it reads $8 = 0 + 4 \cdot 1 + 4$, and at $x = 3$ it reads $27 = 1 + 4 \cdot 4 + 10$.

**Example P2.8.55.** The alternating sum has few terms for small $k$. With $n = 4$ and $k = 1$ it gives $2^4 - \binom51 \cdot 1^4 = 16 - 5 = 11$, and with $k = 2$ it gives $3^4 - 5 \cdot 2^4 + 10 \cdot 1 = 81 - 80 + 10 = 11$.

**Example P2.8.56.** For $n = 3$ and $m = 2$ the link with Stirling numbers reads $2!{3 \brace 2} = \left\langle {3 \atop 0} \right\rangle\binom01 + \left\langle {3 \atop 1} \right\rangle\binom11 + \left\langle {3 \atop 2} \right\rangle\binom21 = 0 + 4 + 2 = 6$, and indeed $2 \cdot 3 = 6$.

**Example P2.8.57.** For $n = 3$ the corollary on sums of powers gives $\sum_{0 \le x < N}x^3 = \binom{N}{4} + 4\binom{N+1}{4} + \binom{N+2}{4}$. For $N = 4$ the right side is $1 + 20 + 15 = 36$, the value found in Section 8.1 by falling powers.

**Example P2.8.58.** One step of the recurrence turns the row $n = 4$, which is $1, 11, 11, 1$, into entries of the row $n = 5$: $\left\langle {5 \atop 1} \right\rangle = 2 \cdot 11 + 4 \cdot 1 = 26$ and $\left\langle {5 \atop 2} \right\rangle = 3 \cdot 11 + 3 \cdot 11 = 66$.

### Exercises

1. [10] Compute the row $n = 6$ of the Eulerian numbers with the recurrence, and check its sum.
2. [M15] List the permutations of $\{1, 2, 3, 4\}$ with exactly one ascent.
3. [M15] Prove that $\left\langle {n \atop 1} \right\rangle = 2^n - n - 1$ for every $n \ge 1$.
4. [M20] Use the corollary on sums of powers to find $\sum_{0 \le x < N}x^2$, and check that it equals $\frac{(N-1)N(2N-1)}{6}$.
5. [M15] A *run* of a permutation is a maximal block of consecutive entries $a_i < a_{i+1} < \cdots < a_j$. Prove that the number of permutations of $\{1, \dots, n\}$ with exactly $r$ runs is $\left\langle {n \atop r-1} \right\rangle$ for $n \ge 1$.
6. [M20] Prove that $\sum_k k\left\langle {n \atop k} \right\rangle = \frac{n!\,(n-1)}{2}$ for every $n \ge 1$. What is the mean number of ascents of a permutation?
7. [M20] Use the second identity of the theorem on Eulerian and Stirling numbers to compute $\left\langle {4 \atop 1} \right\rangle$ from the numbers ${4 \brace m}$.

### Lean

In Lean the Eulerian numbers are defined on the natural numbers by the recurrence of this section, with $n+1$ and $k+1$ in place of $n$ and $k$. The factor $n-k$ is then cut off at $0$, which never changes a value, because for $k > n$ the number it multiplies is $0$. Mathlib has no Eulerian numbers of this kind; its Eulerian names concern paths in graphs. Only the definition is there: the count by ascents, the symmetry, Worpitzky's identity and the link with the Stirling numbers are not proved.

### Notes and history

Euler introduced these numbers in the eighteenth century, in his *Institutiones calculi differentialis* (1755), through the sums $\sum_k k^n z^k$, which are rational functions with the Eulerian numbers in the numerator: $\sum_{k \ge 0}(k+1)^n z^k = \sum_j \left\langle {n \atop j} \right\rangle z^j/(1-z)^{n+1}$. Their meaning as a count of permutations came early in the twentieth century, when Percy MacMahon, in his *Combinatory Analysis* (1915), showed that they count the permutations of $\{1, \dots, n\}$ by their descents; by the symmetry of this section, counting by ascents gives the same numbers. Julius Worpitzky proved his identity in 1883. The notation with angle brackets is the one of TAOCP Section 5.1.3, and GKP94 Section 6.2 uses it as well.

TAOCP does not list the Eulerian numbers among the equations of Section 1.2.6; it uses them in Section 5.1.3, where the runs of a permutation and Worpitzky's identity appear. The table below, which ends the chapter, shows where each equation of Section 1.2.6 on Stirling numbers appears in P2.

| TAOCP 1.2 | Result of P2 |
|---|---|
| 1.2.6(44) | Theorem P2.8.19 (rising and falling powers in powers) |
| 1.2.6(45) | Theorem P2.8.5 (powers in falling powers) |
| 1.2.6(46) | Theorem P2.8.4 (recurrence of the second kind), Theorem P2.8.18 (recurrence of the first kind) |
| 1.2.6(47) | Theorem P2.8.26 (orthogonality of the Stirling numbers) |
| 1.2.6(48) to 1.2.6(50) | Theorem P2.8.7 (special values of the second kind), Theorem P2.8.20 (special values of the first kind) |
| 1.2.6(51) | Theorem P2.8.28 (Stirling and binomial), Corollary P2.8.29 (the inverse forms) |
| 1.2.6(52) | Theorem P2.8.28 (Stirling and binomial), Corollary P2.8.29 (the inverse forms) |
| 1.2.6(53) | Theorem P2.8.6 (explicit formula for the second kind) |
| 1.2.6(54) | Remark P2.8.33 (a sum with both kinds) |
| 1.2.6(55) | Theorem P2.8.30 (a mixed sum) |
| 1.2.6(56) | Theorem P2.8.31 (sums along a column) |
| 1.2.6(57) | Theorem P2.8.32 (polynomials of degree 2m) |
| 1.2.6(58) | Theorem P2.8.37 (extension and duality) |
| 1.2.6(59), 1.2.6(60) | Remark P2.8.38 (real upper arguments) |
