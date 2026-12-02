---
title: Vandermonde's convolution
sources: [GKP94, Knu97]
reads_with: [GKP94:5.1, GKP94:5.2]
requires: [P1, P2.1, P2.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Vandermonde's convolution

### Statement

Throughout this chapter $r$, $s$ and $x$ are real numbers unless the text says otherwise, and $k$, $m$ and $n$ are integers. The binomial coefficient $\binom{r}{k}$ is $r^{\underline{k}}/k!$ for $k \ge 0$ and $0$ for $k < 0$ (Section 6.2). A sum $\sum_k$ with no limits runs over all integers $k$; in every sum of this section only finitely many terms are not zero, so it is a finite sum in the sense of Section 1.1.

When a quantity is built in two stages, a sum over all ways to split the total $n$ into $k$ and $n-k$ is called a convolution, and every identity in this section has that shape.

**Definition P2.7.1 (convolution).** Let $(a_k)$ and $(b_k)$ be two sequences of numbers indexed by the integers, with $a_k = b_k = 0$ for every $k < 0$. Their *convolution* is the sequence $(c_n)$ with $c_n = \sum_k a_k b_{n-k}$. The term with index $k$ is zero unless $0 \le k \le n$, so $c_n = a_0 b_n + a_1 b_{n-1} + \cdots + a_n b_0$ for $n \ge 0$, and $c_n = 0$ for $n < 0$.

**Example P2.7.2.** Let $a_k = b_k = 1$ for every $k \ge 0$. Then $c_n$ is a sum of $n + 1$ ones, so $c_n = n + 1$ for $n \ge 0$. The convolution of the constant sequence with itself is $1, 2, 3, 4, \dots$, because every split of $n$ contributes the same amount.

**Example P2.7.3.** Let $a_k = \binom{2}{k}$ and $b_k = \binom{3}{k}$, so the nonzero terms are $1, 2, 1$ and $1, 3, 3, 1$. The convolution has $c_0 = 1$, $c_1 = 3 + 2 = 5$, $c_2 = 3 + 6 + 1 = 10$, $c_3 = 1 + 6 + 3 = 10$, $c_4 = 2 + 3 = 5$ and $c_5 = 1$. These are the numbers $\binom{5}{n}$: the convolution of rows $2$ and $3$ is row $5$, and the theorem below says that this is no accident.

A count settles the theorem for nonnegative integers $r$ and $s$; to reach real numbers it needs the fact that a polynomial is determined by its values on a large enough set. Section 6.4 used this in one variable, where a nonzero polynomial has finitely many roots. The lemma states it for $d$ variables. A polynomial in $d$ variables is a finite sum of terms $c\, x_1^{e_1} \cdots x_d^{e_d}$ with real coefficients $c$ and exponents $e_i \ge 0$.

**Lemma P2.7.4 (polynomial argument).** Let $P(x_1, \dots, x_d)$ be a polynomial with real coefficients, and let $T_1, \dots, T_d$ be infinite sets of real numbers. If $P(a_1, \dots, a_d) = 0$ for every choice of $a_1 \in T_1, \dots, a_d \in T_d$, then every coefficient of $P$ is zero. So $P(a_1, \dots, a_d) = 0$ for all real $a_1, \dots, a_d$.

Lean: Mathlib `MvPolynomial.funext` is the case where every $T_i$ is the whole of an infinite domain, and `MvPolynomial.funext_set` is the case of this lemma with a set for each variable (proved in Mathlib).

*Proof.* The idea is to peel off one variable at a time, using the one-variable fact at each step. Use induction on $d$. For $d = 1$ a nonzero polynomial of degree $e$ has at most $e$ roots (Section 6.4), while $P$ has infinitely many, the elements of $T_1$, so $P$ is the zero polynomial. Now let $d \ge 2$ and assume the lemma for $d - 1$ variables. Collect the terms of $P$ by the power of $x_d$: $P = \sum_{j=0}^{e} p_j(x_1, \dots, x_{d-1})\, x_d^j$, where each $p_j$ is a polynomial in $d - 1$ variables. Fix $a_1 \in T_1, \dots, a_{d-1} \in T_{d-1}$. The polynomial $Q(y) = \sum_j p_j(a_1, \dots, a_{d-1}) y^j$ in one variable vanishes at every $y \in T_d$, an infinite set, so the case $d = 1$ gives $p_j(a_1, \dots, a_{d-1}) = 0$ for each $j$. This holds for every choice of the $a_i$, so the induction hypothesis shows that each $p_j$ has only zero coefficients. The coefficients of $P$ are the coefficients of the $p_j$, so they are all zero. $\square$

Now the main identity.

**Theorem P2.7.5 (Vandermonde's convolution).** For all real $r$ and $s$ and every integer $n$,
$$\sum_k \binom{r}{k} \binom{s}{n-k} = \binom{r+s}{n}.$$

Lean: Mathlib `Nat.add_choose_eq` for natural $r$ and $s$, and `Ring.add_choose_eq` for $r$ and $s$ in a binomial ring, which includes $\mathbb{Q}$ and $\mathbb{R}$ (proved in Mathlib). In the form with `TAOCP.binom` of TAOCP/Notation (tamnd/taocp-lean main), not yet stated.

*Proof.* The idea is to count the same set of subsets in two ways, and then to let the polynomial argument remove the restriction to integers. If $n < 0$, then each term has $k < 0$ or $n - k < 0$, so each term is zero, and the right side is zero too. Let $n \ge 0$. First let $r$ and $s$ be nonnegative integers. Take a set $X$ with $r$ elements and a set $Y$ with $s$ elements, with no element in common. The right side counts the subsets of $X \cup Y$ with $n$ elements. Sort these subsets by $k$, the number of their elements in $X$. A subset with $k$ elements in $X$ is a choice of $k$ elements of $X$ and of $n - k$ elements of $Y$, and the two choices are free. So there are $\binom{r}{k}\binom{s}{n-k}$ such subsets, and the sum over $k$ counts each subset once. The identity holds for all nonnegative integers $r$ and $s$.

Now fix $n \ge 0$. The left side is $\sum_{k=0}^{n} \binom{r}{k}\binom{s}{n-k}$, and each $\binom{r}{k} = r^{\underline{k}}/k!$ is a polynomial in $r$. So the left side is a polynomial in $r$ and $s$, and so is the right side $(r+s)^{\underline{n}}/n!$. Their difference is zero at every point of $T_1 \times T_2$, where $T_1 = T_2$ is the set of nonnegative integers. The lemma shows that the difference is the zero polynomial, so the identity holds for all real $r$ and $s$. $\square$

The convolution has several relatives that look different but follow from it by three moves of Chapter 6: shifting the index, symmetry and negation of the upper index. The first shifts the index.

**Corollary P2.7.6 (shifted indices).** For all real $r$ and $s$ and all integers $m$ and $n$,
$$\sum_k \binom{r}{m+k}\binom{s}{n-k} = \binom{r+s}{m+n}.$$

Lean: not in Mathlib in this form; it follows from `Ring.add_choose_eq` by a change of the index.

*Proof.* Put $j = m + k$. As $k$ runs over all integers, $j$ runs over all integers, each once (Section 1.2). The term becomes $\binom{r}{j}\binom{s}{m+n-j}$, and Vandermonde's convolution with $m + n$ in place of $n$ gives the result. $\square$

In $\sum_k\binom{r}{m+k}\binom{s}{n+k}$ the index $k$ has the same sign in both lower indices, so the sum is not yet a convolution; symmetry fixes this if one upper index is a nonnegative integer.

**Corollary P2.7.7 (indices running together).** Let $r$ be a nonnegative integer. For every real $s$ and all integers $m$ and $n$,
$$\sum_k \binom{r}{m+k}\binom{s}{n+k} = \binom{r+s}{r-m+n}.$$

Lean: not in Mathlib in this form.

*Proof.* For a nonnegative integer $r$ the symmetry $\binom{r}{j} = \binom{r}{r-j}$ holds for every integer $j$ (Section 6.2): for $0 \le j \le r$ it is the factorial form, and for $j < 0$ or $j > r$ both sides are zero. So the term is $\binom{s}{n+k}\binom{r}{(r-m) - k}$. In this form the lower indices have the sum $n + r - m$, which does not depend on $k$. The corollary on shifted indices, with the roles of $r$ and $s$ exchanged, gives $\binom{s+r}{n+r-m}$. $\square$

The condition on $r$ cannot be dropped. For $r = \frac12$ the right side would have the lower index $\frac12 - m + n$, which is not an integer, and the symmetry step fails.

Negation of the upper index brings a variable down to the lower position at the price of a sign, and so produces an alternating sum.

**Corollary P2.7.8 (negated form).** Let $r$ be a nonnegative integer. For every real $s$ and every integer $n$,
$$\sum_k \binom{r}{k}\binom{s+k}{n}(-1)^{r-k} = \binom{s}{n-r}.$$

Lean: not in Mathlib in this form; the case $s = 0$, $n = 0$ is close to `Int.alternating_sum_range_choose` (proved in Mathlib).

*Proof.* The idea is to expand $\binom{s+k}{n}$ by the convolution, swap the two finite sums, and let the binomial theorem kill all but one term of the inner sum. Vandermonde's convolution with upper indices $k$ and $s$ gives $\binom{s+k}{n} = \sum_j \binom{k}{j}\binom{s}{n-j}$. Put this into the left side. The index $k$ runs from $0$ to $r$ and $j$ runs from $0$ to $k$, so both sums are finite and they may change places (Section 1.2):
$$\sum_k \binom{r}{k}\binom{s+k}{n}(-1)^{r-k} = \sum_j \binom{s}{n-j} \sum_k \binom{r}{k}\binom{k}{j}(-1)^{r-k}.$$
Call the inner sum $I_j$. If $j < 0$, each $\binom{k}{j}$ is zero, so $I_j = 0$. If $j > r$, trinomial revision (Section 6.3) gives $\binom{r}{k}\binom{k}{j} = \binom{r}{j}\binom{r-j}{k-j}$, and $\binom{r}{j} = 0$, so $I_j = 0$. If $0 \le j \le r$, the same revision and the index $i = k - j$ give
$$I_j = \binom{r}{j}\sum_i \binom{r-j}{i}(-1)^{r-j-i} = \binom{r}{j}(1 - 1)^{r-j}$$
by the binomial theorem, with $0^0 = 1$. This is $1$ for $j = r$ and $0$ for $j < r$. So $I_j = [j = r]$, and the left side is $\binom{s}{n-r}$. $\square$

In the next relative the upper index $r-k$ shrinks as $k$ grows; negation turns it into the fixed upper index $-m-1$ with a sign that does not depend on $k$, and then the limits can be dropped.

**Corollary P2.7.9 (a sum with two limits).** Let $t$, $r$ and $m$ be nonnegative integers. For every real $s$,
$$\sum_{k=0}^{r} \binom{r-k}{m}\binom{s}{k-t}(-1)^{k-t} = \binom{r-t-s}{r-t-m}.$$

Lean: not in Mathlib in this form.

*Proof.* Let $0 \le k \le r$. Then $r - k$ is a nonnegative integer, so symmetry gives $\binom{r-k}{m} = \binom{r-k}{r-k-m}$. Negation of the upper index, $\binom{x}{j} = (-1)^j\binom{j-x-1}{j}$ for every integer $j$ (Section 6.3), then gives $\binom{r-k}{m} = (-1)^{r-k-m}\binom{-m-1}{r-k-m}$. The sign of the term becomes $(-1)^{r-k-m}(-1)^{k-t} = (-1)^{r-m-t}$, which does not depend on $k$. Now the limits can go. For $k > r$ the lower index $r - k - m$ is negative, so $\binom{-m-1}{r-k-m} = 0$. For $k < 0$ the lower index $k - t$ is negative, so $\binom{s}{k-t} = 0$. So
$$\sum_{k=0}^{r} \binom{r-k}{m}\binom{s}{k-t}(-1)^{k-t} = (-1)^{r-m-t}\sum_k \binom{s}{k-t}\binom{-m-1}{(r-m-t) - (k-t)} = (-1)^{r-m-t}\binom{s-m-1}{r-m-t}$$
by Vandermonde's convolution with the index $k - t$. A second negation gives $\binom{s-m-1}{r-m-t} = (-1)^{r-m-t}\binom{r-t-s}{r-m-t}$, and the two signs cancel. $\square$

When an upper index runs with $k$, a count is again the natural proof: the element of rank $n+1$ in a chosen subset splits it into a part below and a part above.

**Corollary P2.7.10 (upper indices running).** Let $r$, $m$, $n$ and $s$ be integers with $r \ge 0$, $m \ge 0$ and $n \ge s \ge 0$. Then
$$\sum_{k=0}^{r} \binom{r-k}{m}\binom{s+k}{n} = \binom{r+s+1}{m+n+1}.$$

Lean: not in Mathlib in this form; the case $m = 0$, $s = 0$ is `Nat.sum_Icc_choose` (proved in Mathlib).

*Proof.* Let $N = r + s + 1$. The right side counts the subsets $X$ of $\{1, 2, \dots, N\}$ with $m + n + 1$ elements. Sort them by the element $x$ of rank $n + 1$ from below, so that $X$ has $n$ elements below $x$ and $m$ elements above $x$. Write $x = s + k + 1$. Since $x \ge n + 1$ and $n \ge s$, the integer $k = x - s - 1$ is at least $n - s \ge 0$. Since $x \le N - m \le N$, $k \le r$. For a fixed $x$ the set $X$ is a choice of $n$ elements from the $s + k$ numbers below $x$ and of $m$ elements from the $r - k$ numbers above $x$, so there are $\binom{s+k}{n}\binom{r-k}{m}$ sets with this $x$. Each $k$ from $0$ to $r$ appears in the sum, and a value of $k$ that is not possible gives a zero term: for $k < n - s$ the factor $\binom{s+k}{n}$ is zero because $0 \le s + k < n$, and for $k > r - m$ the factor $\binom{r-k}{m}$ is zero because $0 \le r - k < m$. So the sum counts each $X$ once. $\square$

The condition $n \ge s$ is used once: it makes $k \ge 0$ for every set $X$. Exercise 5 shows that the identity is false without it.

The simplest instance reappears constantly.

**Corollary P2.7.11 (sum of squares of a row).** For every integer $n \ge 0$, $\sum_k \binom{n}{k}^2 = \binom{2n}{n}$.

Lean: Mathlib `Nat.sum_range_choose_sq` (proved in Mathlib).

*Proof.* Symmetry gives $\binom{n}{k} = \binom{n}{n-k}$ for every integer $k$, so the sum is $\sum_k \binom{n}{k}\binom{n}{n-k}$, which is $\binom{2n}{n}$ by Vandermonde's convolution. $\square$

### Proof

Everything in this section rests on one counting fact: to choose $n$ things from two disjoint piles, choose some from the first pile and the rest from the second. The polynomial argument then carries the count from whole numbers to real numbers. It works because each binomial coefficient with a fixed lower index is a polynomial in its upper index, so it needs the lower indices to be fixed integers or to run over integers; it never applies to a lower index that leaves the integers.

In the relatives, a change of the summation index shifts the lower indices, symmetry replaces $k$ by $r-k$ in a lower index, which needs an upper index that is a nonnegative integer (hence the conditions on the corollaries), and negation moves a variable between the upper and the lower index at the cost of a sign. The negated form also uses the binomial theorem as $(1 - 1)^{p} = [p = 0]$ for an integer $p \ge 0$, a small fact that is the root of the inversion formulas of Section 7.2.

To use the section on a given sum, look at where the index $k$ appears. If $k$ appears in the two lower indices with opposite signs, as $k$ and $n - k$, the sum is a convolution. If it appears in both lower indices with the same sign, try symmetry on a factor whose upper index is a nonnegative integer. If $k$ appears in an upper index, try negation to bring it down, or try the form with upper indices running. A factor $k$ or $\frac{1}{k+1}$ outside the coefficients goes away by absorption (Section 6.3). After each move, check the conditions of the identity that you plan to use, and test the result on a small case.

### Examples

**Example P2.7.12.** A check by hand. Take $r = 5$, $s = 4$ and $n = 3$. The terms of the convolution are $\binom50\binom43 = 4$, $\binom51\binom42 = 30$, $\binom52\binom41 = 40$ and $\binom53\binom40 = 10$. Their sum is $84$, and $\binom93 = \frac{9 \cdot 8 \cdot 7}{6} = 84$.

**Example P2.7.13.** Take $r = s = \frac12$ and $n = 2$. The coefficients are $\binom{1/2}{0} = 1$, $\binom{1/2}{1} = \frac12$ and $\binom{1/2}{2} = \frac{(1/2)(-1/2)}{2} = -\frac18$. The terms of the convolution are $-\frac18$, $\frac14$ and $-\frac18$, with the sum $0$. The right side is $\binom{1}{2} = 0$, so the identity holds for real upper indices, although no set has half an element.

**Example P2.7.14.** Find $\sum_k k \binom{n}{k}^2$ for an integer $n \ge 1$. The extra factor goes by absorption, which gives $k\binom{n}{k} = n\binom{n-1}{k-1}$ for every integer $k$, and symmetry gives $\binom{n}{k} = \binom{n}{n-k}$. So the sum is $n \sum_k \binom{n-1}{k-1}\binom{n}{n-k}$. The lower indices $k - 1$ and $n - k$ have the constant sum $n - 1$, so the shifted form of the convolution gives $n\binom{2n-1}{n-1}$. For $n = 3$ the terms are $1 \cdot 9$, $2 \cdot 9$ and $3 \cdot 1$, with the sum $30$, and $3\binom52 = 30$.

**Example P2.7.15.** Show that $\sum_{k=0}^{n} \binom{2k}{k}\binom{2n-2k}{n-k} = 4^n$. The upper indices move with $k$, so this is no convolution yet; a real upper index will make it one. Section 6.4 gives $\binom{-1/2}{k} = \left(-\frac14\right)^k\binom{2k}{k}$ for $k \ge 0$. So $\binom{2k}{k} = (-4)^k\binom{-1/2}{k}$, and the sum is
$$\sum_k (-4)^k\binom{-1/2}{k}(-4)^{n-k}\binom{-1/2}{n-k} = (-4)^n\binom{-1}{n} = (-4)^n(-1)^n = 4^n,$$
by the convolution with $r = s = -\frac12$ and the value $\binom{-1}{n} = (-1)^n$. For $n = 2$ the terms are $1 \cdot 6$, $2 \cdot 2$ and $6 \cdot 1$, with the sum $16$. The trick was to move the variable from the upper to the lower index.

**Example P2.7.16.** Find $\sum_k \binom{n}{k}\binom{n}{k+1}$ for an integer $n \ge 1$. The upper index $n$ is a nonnegative integer. The form with indices running together, with $r = n$, $m = 0$ and $1$ in place of $n$, gives $\binom{2n}{n+1} = \binom{2n}{n-1}$. For $n = 3$ the terms are $1 \cdot 3$, $3 \cdot 3$ and $3 \cdot 1$, with the sum $15 = \binom62$.

**Example P2.7.17.** The negated form with $r = 3$, $s = 2$ and $n = 4$ says $\sum_k \binom3k\binom{2+k}{4}(-1)^{3-k} = \binom21 = 2$. The terms for $k = 0, 1, 2, 3$ are $-\binom24 = 0$, $3\binom34 = 0$, $-3\binom44 = -3$ and $\binom54 = 5$. The sum is $2$.

### Exercises

Exercises 1 and 2 practice the convolution itself, and Exercise 7 extends it to three factors. Exercises 3 and 4 use absorption and the real upper indices of Section 6.4, as Examples P2.7.14 and P2.7.15 do, and Exercise 6 is a sum with alternating signs. Exercises 5 and 8 test the hypotheses: which step of a proof fails when a condition is dropped, and why the polynomial argument needs both variables to range over infinite sets.

1. [10] Compute $\sum_k \binom4k\binom3{2-k}$ term by term, and compare the result with Vandermonde's convolution.
2. [M15] Let $m$ and $n$ be nonnegative integers. Show that $\sum_k \binom{m}{k}\binom{n}{k} = \binom{m+n}{m}$. Then show that for an integer $n \ge 0$ and a real $s$, $\sum_k \binom{n}{k}\binom{s}{k} = \binom{n+s}{n}$.
3. [M20] Find a closed form for $\sum_k k^2\binom{n}{k}^2$, where $n \ge 1$ is an integer, and check it for $n = 2$ and $n = 3$.
4. [M22] Use the value of $\binom{1/2}{k}$ from Section 6.4 and the convolution with $r = s = \frac12$ to find $\sum_{k=0}^{n} \frac{\binom{2k}{k}\binom{2n-2k}{n-k}}{(2k-1)(2n-2k-1)}$ for every integer $n \ge 0$.
5. [M15] Show that the identity with upper indices running is false for $r = m = n = 0$ and $s = 1$. Which step of the proof fails?
6. [M20] Let $n \ge 0$ be an integer. Prove that $\sum_k (-1)^k\binom{n}{k}\binom{2n-k}{n} = 1$.
7. [M15] Prove that $\sum_{i+j+k=n}\binom{r}{i}\binom{s}{j}\binom{t}{k} = \binom{r+s+t}{n}$ for all real $r$, $s$, $t$ and every integer $n$, where the sum runs over all triples of integers with sum $n$.
8. [M20] Find a nonzero polynomial $P(x, y)$ with $P(a, b) = 0$ for every integer $a$ and every $b \in \{0, 1\}$. Explain why this does not contradict the polynomial argument, and why the proof of Vandermonde's convolution needs both variables to range over infinite sets.

### Lean

Mathlib proves Vandermonde's convolution in two settings. For natural numbers it sums over the pairs $(i, j)$ with $i + j = k$. For a binomial ring, a ring in which every element has binomial coefficients $\binom{r}{k}$ for natural $k$, it covers real upper indices, because $\mathbb{Q}$ and $\mathbb{R}$ are binomial rings. The sum of squares of a row and the polynomial argument for sets of values are in Mathlib too, so Lemma P2.7.4, Theorem P2.7.5 and Corollary P2.7.11 are proved there.

What is missing is the book's coefficient itself, whose lower index is an integer and may be negative. The notation file of the taocp-lean project defines it over a field, with value zero for a negative lower index, and connects it to the natural-number coefficient. The shifted, running and negated forms need that integer lower index and are not stated in Lean. The distinction matters: with a natural upper index and truncated subtraction, a term such as $\binom{r-k}{m}$ with $k > r$ means something else, so these forms must be stated with the book's coefficient over $\mathbb{Q}$ or $\mathbb{R}$.

### Notes and history

The convolution is named after Alexandre-Théophile Vandermonde, who published it in 1772. Zhu Shijie had it in 1303 in a Chinese text on the arithmetic of series, and Chu Shih-chieh is the older spelling of his name, so the identity is also called the Chu-Vandermonde identity. The proof above, a count followed by the polynomial argument, is the usual modern one. Another proof compares the coefficients of $x^n$ in $(1+x)^r(1+x)^s = (1+x)^{r+s}$, with the binomial series of Section 6.4, and P3 gives that proof with formal power series.

TAOCP states the convolution as eq. 1.2.6(21) and its relatives as eqs. 1.2.6(22) to 1.2.6(25), and proves some of them in the exercises of Section 1.2.6; here each one is proved in the text, and the exercises are new. The convolution is used throughout the later volumes: in the analysis of algorithms of Volume 3, where a sum over the sizes of two subfiles is a convolution, and in the generating functions of Section 1.2.9, where it is the product of two binomial series. GKP94 Section 5.1 has a table of the basic identities, and its Section 5.2 has a long set of worked sums that use the moves of this section.
