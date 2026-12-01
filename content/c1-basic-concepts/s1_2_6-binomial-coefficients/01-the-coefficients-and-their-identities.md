---
title: The coefficients and their identities
follows: "1.2.6"
nodes: [TAA0HS0JNT, TAGVB6EYV8, TAR88GD350, TARSX7SBQQ, TASM3DCEB1, TA7P7ECNEB, TAPSHK05AG, TAH0TQCS7T, TA32KRG1YP, TAVXNSS0N6, TA9Y0JGGN3, TAVKZESWFB, TAER5MY5KP, TAH396BRK7, TA8N294CZG, TAC6E39R6A, TAZZRHBKEZ, TAZFT7NKQS, TA89F6D5F9, TAJNS2M4G8, TAK5XM05A4, TAP8HSPY9S, TA4BKSTGJG, TA74N9ZXM4, TAP4T67P0P, TA60MA975H, TACZ5TWFFJ, TA530FJH9J, TA9A3TR0GA, TA7WNB4E05]
sources: []
reads_with: []
requires: [P1, P2, C1.1.2.1, C1.1.2.3, C1.1.2.5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The coefficients and their identities

### Overview

Section 1.2.6 of TAOCP starts from a count: how many ways are there to choose $k$ objects out of $n$, when the order of the chosen objects does not matter. The answer is the binomial coefficient $\binom{n}{k}$, and the section turns it into a tool. It extends the coefficient to every real upper index $r$, so that $\binom{r}{k}$ is a polynomial in $r$ of degree $k$. It lists the basic operations on the coefficients, in the order of the letters A to I of the book: the factorial form, the symmetry, the moving of a factor in and out of the coefficient, the addition formula, the sums along a row, a column and a diagonal of Pascal's triangle, the binomial theorem, the negation of the upper index, the products of two coefficients and the sums of such products. Five worked problems then show how the operations combine. This first file of the chapter covers eqs. (1) to (30), that is, the definitions, the basic operations, Vandermonde's convolution and its relatives, Rothe's convolution (26), and the model problems that lead to eqs. (27) to (30). The second file covers the inversion method, the partial sums, the generalizations and the Stirling numbers. The section uses the factorial and the falling power of Section 1.2.5, the sums of Section 1.2.3 and induction from Section 1.2.1.

### The ideas

**Counting by overcounting.** The number of ordered choices of $k$ objects is the falling power $n(n-1)\cdots(n-k+1)$ of Section 1.2.5. Each unordered choice appears in exactly $k!$ of the ordered ones, so the number of unordered choices is the quotient of the two. The same idea, to count a larger set and divide by a known multiplicity, is behind many of the identities below.

**A formula that is a polynomial can be stretched.** For a fixed integer $k \ge 0$ the coefficient $\binom{r}{k}$ is a polynomial in $r$. If two polynomials of degree at most $d$ agree for $d+1$ values of the variable, they are the same polynomial. So an identity that is shown for all positive integers $r$ holds for all real $r$, as long as both sides are polynomials in $r$ for fixed integer indices. This is the way the book gets from combinatorial counting, where $r$ is a natural number, to real $r$, and C1 uses it at each such step.

**Two ways to split a sum, and one way to split a product.** The addition formula (9) splits a coefficient into two. The convolution (21) splits a coefficient $\binom{r+s}{n}$ of a sum of upper indices into a sum of products. The product rule (20) moves an index that appears twice to a single place. Almost every identity of the section is a chain of these three steps, with the symmetry (6) and the negation (17) to turn an upper index into a lower one or the reverse.

**Sums over a diagonal and over a column come from the addition formula alone.** Apply (9) again and again and the terms telescope. This gives (10) and (11) and, with the negation (17), (18).

**A hard sum is made harder on purpose.** In the third model problem the sum has no direct reduction, so the book replaces a coefficient by a sum of simpler ones, swaps the order of the double sum, and applies a known result inside. C1 shows where each condition on the indices is needed.

C1 differs from the book in a few places. It proves the binomial series (15) for real $r$ by a differential equation, and it proves Abel's formula (16) by one calculation that combines the book's two steps of exercises 50 and 51. It proves Rothe's convolution (26) by an induction on $n$ that needs one value of $s$, where the book leaves the argument to exercises 22 to 24. It proves (23) by finite differences and (24) with power series. It uses the forms of the section with the restrictions that the book lists, and it says which restriction each proof uses.

### Definitions, results and proofs

**Example C1.1.2.6.1 (the ten choices of three letters from five, TAOCP eq. 1.2.6(1)).** The combinations of the five letters $a, b, c, d, e$ taken three at a time are $abc, abd, abe, acd, ace, ade, bcd, bce, bde, cde$.

Node: TAA0HS0JNT · Lean: not yet stated

*Explanation.* A combination is a choice of letters in which the order is not recorded, so $abc$ and $cab$ are the same combination. The ten rows are listed in the order of the alphabet, by the first letter, then the second, then the third. The first letter is $a$ in six rows, $b$ in three rows and $c$ in one row, and $6 + 3 + 1 = 10$. The same list in Lean is the finset of the subsets of size $3$ of a five-element type, `Finset.powersetCard 3 s`, from Mathlib.

*Example.* The Python call `list(itertools.combinations('abcde', 3))` returns these ten rows in this order, and `math.comb(5, 3)` gives $10$. The rows that contain the letter $e$ are $abe, ace, ade, bce, bde, cde$, six rows, and the rows without $e$ are the four combinations of $a, b, c, d$ taken three at a time, as the later formula (9) predicts: $\binom{5}{3} = \binom{4}{3} + \binom{4}{2} = 4 + 6$.

*Proof.* The list is complete and has no repeat. A combination of three of the five letters, written in the order of the alphabet, is a word $xyz$ with $x < y < z$. Each such word is in the list once, since the list runs through the words in lexicographic order. There are $\binom{5}{3}$ of them, and the count by the first letter is $\binom{4}{2} + \binom{3}{2} + \binom{2}{2} = 6 + 3 + 1 = 10$. $\square$

**Theorem C1.1.2.6.2 (the number of $k$-combinations, TAOCP eq. 1.2.6(2)).** For integers $n \ge k \ge 0$, the number of $k$-element subsets of an $n$-element set is
$$\binom{n}{k} = \frac{n(n-1)\cdots(n-k+1)}{k(k-1)\cdots 1}.$$

Node: TAGVB6EYV8 · Lean: not yet stated

*Explanation.* The book introduces the symbol $\binom{n}{k}$ by this count, and then it takes the quotient of products as the formula to extend. The numerator is the falling power $n^{\underline{k}}$ of eq. 1.2.5(2), the number of $k$-permutations of the $n$ objects. The denominator is $k!$. In Lean the number of subsets of size $k$ of a finset $s$ is `Finset.card_powersetCard`, and its value is `Nat.choose s.card k`, both from Mathlib. The symbol `Nat.choose n k` is defined by the addition formula (9), and the quotient form is `Nat.choose_eq_descFactorial_div_factorial`.

*Example.* For $n = 6$ and $k = 4$ the quotient is $\frac{6 \cdot 5 \cdot 4 \cdot 3}{4 \cdot 3 \cdot 2 \cdot 1} = \frac{360}{24} = 15$, and `math.comb(6, 4)` gives $15$. In the list of the four-letter words of the alphabet $a$ to $f$ in increasing order, $abcd$ is the first and $cdef$ is the last, and there are $15$ rows in all.

*Proof.* Let $c$ be the number of $k$-element subsets. Count the $k$-permutations of the $n$ objects, the ordered rows of $k$ different objects, in two ways. By eq. 1.2.5(2) there are $n(n-1)\cdots(n-k+1)$ of them. On the other hand, a $k$-permutation is made by choosing the set of its $k$ objects, in $c$ ways, and then ordering this set, in $k!$ ways by eq. 1.2.5(2) with $n = k$. Different choices of the set or of the order give different rows, so there are $c \cdot k!$ rows. Then $c \cdot k! = n(n-1)\cdots(n-k+1)$, and division by $k! = k(k-1)\cdots 1$ gives the formula. $\square$

**Definition C1.1.2.6.3 (the binomial coefficient for a real upper index, TAOCP eq. 1.2.6(3)).** For every real number $r$ and every integer $k$,
$$\binom{r}{k} = \frac{r(r-1)\cdots(r-k+1)}{k(k-1)\cdots 1} = \frac{r^{\underline{k}}}{k!} = \prod_{j=1}^{k}\frac{r+1-j}{j} \quad (k \ge 0), \qquad \binom{r}{k} = 0 \quad (k < 0).$$

Node: TAR88GD350 · Lean: `TAOCP.binom`, `TAOCP.S1_2_6.eq3`, `TAOCP.S1_2_6.eq3_neg`

*Explanation.* The quotient (2) makes sense for every real $r$, since it only multiplies and divides by non-zero integers. The upper index may be negative, a fraction or irrational, and the lower index is an integer. For a fixed $k \ge 0$ the value is a polynomial in $r$ of degree $k$ with leading coefficient $1/k!$. The convention of zero for negative $k$ makes many sums run over all integers. The empty product for $k = 0$ gives $1$. In the code of the project, `TAOCP.binom r k` takes `r` in a field and `k` an integer and it is defined by this rule. Mathlib has `Ring.choose r k` for a natural $k$ and `Nat.choose n k` for natural $n$ and $k$, and the project proves that they agree: `TAOCP.binom_natCast` and `TAOCP.binom_eq_ringChoose`.

*Example.* For $r = 5/2$ and $k = 3$ the product is $\frac{(5/2)(3/2)(1/2)}{6} = \frac{15/8}{6} = \frac{5}{16}$. For $r = -1/2$ and $k = 3$ it is $\frac{(-1/2)(-3/2)(-5/2)}{6} = -\frac{5}{16}$, and for $r = 1/2$ and $k = 3$ it is $\frac{1}{16}$. For $r = 7$ and $k = 9$ one factor is $7 - 7 = 0$, so the value is $0$, and for $k = -2$ the value is $0$ by the rule. Python with `fractions.Fraction` confirms all five values.

*Proof.* The three product forms of the definition are the same number: $r^{\underline{k}} = r(r-1)\cdots(r-k+1)$ by eq. 1.2.5(18), and the product $\prod_{j=1}^{k}(r+1-j)/j$ is the quotient written factor by factor. For $k$ a natural number and $r = n \ge k$ the value agrees with (2). For $r = n < k$ the numerator has the factor $n - n = 0$, and the value is $0$, which is the number of $k$-element subsets of a smaller set. $\square$

**Theorem C1.1.2.6.4 (the values for lower index 0, 1 and 2, TAOCP eq. 1.2.6(4)).** For every real $r$,
$$\binom{r}{0} = 1, \qquad \binom{r}{1} = r, \qquad \binom{r}{2} = \frac{r(r-1)}{2}.$$

Node: TARSX7SBQQ · Lean: `TAOCP.S1_2_6.eq4`

*Explanation.* These are the definition (3) read with $k = 0, 1, 2$. The first is the empty product. For $k = 1$ the numerator is $r$ and the denominator is $1$. For $k = 2$ the numerator is $r(r-1)$ and the denominator is $2 \cdot 1$.  The Lean lemma `TAOCP.binom_zero_right` gives the first of the three, and Mathlib has `Nat.choose_zero_right`, `Nat.choose_one_right` and `Nat.choose_two_right` for natural arguments.

*Example.* For $r = 10$ the three values are $1$, $10$ and $\frac{10 \cdot 9}{2} = 45$. For $r = 1/2$ they are $1$, $1/2$ and $\frac{(1/2)(-1/2)}{2} = -1/8$. For $r = -3$ they are $1$, $-3$ and $\frac{(-3)(-4)}{2} = 6$.

*Proof.* In (3) with $k = 0$ the product has no factor, so the value is $1$. With $k = 1$ the product has the single factor $(r + 1 - 1)/1 = r$. With $k = 2$ it has the two factors $r/1$ and $(r-1)/2$, and their product is $r(r-1)/2$. $\square$

**Theorem C1.1.2.6.5 (the form with three factorials, TAOCP eq. 1.2.6(5)).** For integers $n \ge k \ge 0$,
$$\binom{n}{k} = \frac{n!}{k!\,(n-k)!}.$$

Node: TASM3DCEB1 · Lean: `TAOCP.S1_2_6.eq5`

*Explanation.* This form lets one trade a quotient of factorials for a binomial coefficient and back. It needs $n$ and $k$ to be natural numbers with $k \le n$, since the factorial of a negative integer or of a number larger than the upper index has no meaning here. The Lean lemma `Nat.choose_eq_factorial_div_factorial` states it with a hypothesis `k ≤ n`, and `Nat.choose_mul_factorial_mul_factorial` states it without a division as $\binom{n}{k}\,k!\,(n-k)! = n!$.

*Example.* For $n = 10$ and $k = 4$ the quotient $\frac{10!}{4!\,6!} = \frac{3628800}{24 \cdot 720} = 210$, and $\binom{10}{4} = \frac{10 \cdot 9 \cdot 8 \cdot 7}{24} = 210$ as well. For $n = k$ the formula reads $n!/(n!\,0!) = 1$.

*Proof.* Multiply the numerator and the denominator of (2) by $(n-k)! = (n-k)(n-k-1)\cdots 1$. The numerator becomes $n(n-1)\cdots(n-k+1) \cdot (n-k)(n-k-1)\cdots 1 = n!$, and the denominator becomes $k!\,(n-k)!$. $\square$

**Theorem C1.1.2.6.6 (the symmetry of the coefficients, TAOCP eq. 1.2.6(6)).** For an integer $n \ge 0$ and every integer $k$,
$$\binom{n}{k} = \binom{n}{n-k}.$$

Node: TA7P7ECNEB · Lean: `TAOCP.S1_2_6.eq6`

*Explanation.* In Pascal's triangle each row reads the same from the left and from the right. The statement holds for all integers $k$: when $k < 0$ or $k > n$ both sides are $0$ by the definition (3), since one of $k$ and $n - k$ is negative. The condition that $n$ is a non-negative integer is needed; for $n = -1$ the value $\binom{-1}{1} = -1$ differs from $\binom{-1}{-2} = 0$. In Lean, `Nat.choose_symm` takes the hypothesis `k ≤ n`, and `Nat.choose_symm_add` is a variant.

*Example.* For $n = 12$: $\binom{12}{5} = \binom{12}{7} = 792$. For $k = -2$ or $k = 14$ both $\binom{12}{k}$ and $\binom{12}{12-k}$ are $0$. For $n = 5$ the row is $1, 5, 10, 10, 5, 1$.

*Proof.* If $0 \le k \le n$, then (5) gives $\binom{n}{k} = \frac{n!}{k!\,(n-k)!}$, and the same formula with $k$ replaced by $n - k$ gives the same fraction, since the two factorials in the denominator are exchanged. If $k < 0$ or $k > n$, then $k < 0$ or $n - k < 0$, and both coefficients are $0$: the first by the definition for $k < 0$, and for $k > n$ because the numerator of (3) contains the factor $n - n = 0$; and the second the same way. $\square$

**Theorem C1.1.2.6.7 (moving a factor in and out, when $k \ne 0$, TAOCP eq. 1.2.6(7)).** For every real $r$ and every integer $k \ne 0$,
$$\binom{r}{k} = \frac{r}{k}\binom{r-1}{k-1}.$$

Node: TAPSHK05AG · Lean: `TAOCP.S1_2_6.eq7`

*Explanation.* The identity pulls a factor $r$ out of the numerator of the coefficient and lowers both indices. It is most used in the equivalent forms $k\binom{r}{k} = r\binom{r-1}{k-1}$, valid for all integers $k$, and $\frac{1}{r}\binom{r}{k} = \frac{1}{k}\binom{r-1}{k-1}$, valid when no division by zero occurs. These forms let one absorb a loose factor $k$ or $r$ in a sum into a coefficient. The Mathlib lemma for natural arguments is `Nat.add_one_mul_choose_eq`.

*Example.* $\binom{10}{4} = \frac{10}{4}\binom{9}{3} = \frac{10}{4} \cdot 84 = 210$. Also $4\binom{10}{4} = 840 = 10 \cdot 84 = 10\binom{9}{3}$. For $r = 1/2$ and $k = 3$: $\binom{1/2}{3} = \frac{1/2}{3}\binom{-1/2}{2} = \frac{1}{6} \cdot \frac{3}{8} = \frac{1}{16}$.

*Proof.* Take $k \ge 1$. Then $\binom{r}{k} = \frac{r(r-1)\cdots(r-k+1)}{k!}$, and the numerator is $r$ times $(r-1)(r-2)\cdots((r-1)-(k-1)+1)$, which is the numerator of $\binom{r-1}{k-1}$. Also $k! = k\,(k-1)!$. Dividing out gives $\binom{r}{k} = \frac{r}{k} \cdot \frac{(r-1)^{\underline{k-1}}}{(k-1)!}$. For $k < 0$ both sides are $0$, since $k - 1 < 0$ too. The form $k\binom{r}{k} = r\binom{r-1}{k-1}$ holds also for $k = 0$, as both sides are $0$, and for $k < 0$ the same way. $\square$

**Theorem C1.1.2.6.8 (moving a factor in and out, when $k \ne r$, TAOCP eq. 1.2.6(8)).** For every real $r$ and every integer $k \ne r$,
$$\binom{r}{k} = \frac{r}{r-k}\binom{r-1}{k}.$$

Node: TAH0TQCS7T · Lean: `TAOCP.S1_2_6.eq8`

*Explanation.* This is the companion of (7), which lowers both indices, and it lowers only the upper one. It is the same as $(r-k)\binom{r}{k} = r\binom{r-1}{k}$, which needs no condition on $k$ and $r$. The book proves it by the symmetry (6) and (7) when $r$ is a positive integer different from $k$, and then extends it to all real $r$ by the fact that both sides of $r\binom{r-1}{k} = (r-k)\binom{r}{k}$ are polynomials in $r$. C1 gives a direct proof.

*Example.* $\binom{10}{4} = \frac{10}{6}\binom{9}{4} = \frac{10}{6} \cdot 126 = 210$. For $r = 5/2$ and $k = 2$: $\binom{5/2}{2} = \frac{15}{8}$, and $\frac{5/2}{1/2}\binom{3/2}{2} = 5 \cdot \frac{3}{8} = \frac{15}{8}$.

*Proof.* The claim is $(r - k)\binom{r}{k} = r\binom{r-1}{k}$ for all real $r$ and integers $k$. For $k < 0$ both sides are $0$. For $k \ge 0$ the left side is $\frac{r(r-1)\cdots(r-k+1)(r-k)}{k!}$. The right side is $r\,\frac{(r-1)(r-2)\cdots(r-k)}{k!}$. The two numerators have the same $k + 1$ factors $r, r-1, \ldots, r-k$. If $k \ne r$, division by $r - k$ gives (8). $\square$

**Theorem C1.1.2.6.9 (the addition formula, TAOCP eq. 1.2.6(9)).** For every real $r$ and every integer $k$,
$$\binom{r}{k} = \binom{r-1}{k} + \binom{r-1}{k-1}.$$

Node: TA32KRG1YP · Lean: `TAOCP.S1_2_6.eq9`

*Explanation.* In Pascal's triangle each entry is the sum of the entry above it and the entry above and to the left. The identity holds for real $r$ and for all integers $k$, which is what lets one extend the triangle upward to negative rows. The book gives a proof from (7) and (8) when $r \ne 0$. For natural numbers, Lean states it as `Nat.choose_succ_succ`: $\binom{n+1}{k+1} = \binom{n}{k} + \binom{n}{k+1}$. For a general ring, `Ring.choose_succ_succ` states it for `Ring.choose`.

*Example.* $\binom{10}{4} = \binom{9}{4} + \binom{9}{3} = 126 + 84 = 210$. For $r = 5/2$ and $k = 2$: $\binom{3/2}{2} + \binom{3/2}{1} = \frac{3}{8} + \frac{3}{2} = \frac{15}{8} = \binom{5/2}{2}$. For $r = 0$ and $k = 3$: $\binom{-1}{3} + \binom{-1}{2} = -1 + 1 = 0 = \binom{0}{3}$.

*Proof.* For $k \le 0$ check directly: if $k < 0$ all three terms are $0$; if $k = 0$ the terms are $1$, $1$ and $0$. Take $k \ge 1$ and $r \ne 0$. By (8) and (7), $r\binom{r-1}{k} = (r-k)\binom{r}{k}$ and $r\binom{r-1}{k-1} = k\binom{r}{k}$. Add: $r\left(\binom{r-1}{k} + \binom{r-1}{k-1}\right) = r\binom{r}{k}$. Divide by $r$. Both sides of (9) are polynomials in $r$ for a fixed $k$, and they agree at all $r \ne 0$, which are infinitely many values, so they are equal at $r = 0$ also. $\square$

**Theorem C1.1.2.6.10 (a sum along a diagonal, TAOCP eq. 1.2.6(10)).** For every real $r$ and every integer $n \ge 0$,
$$\sum_{k=0}^{n}\binom{r+k}{k} = \binom{r}{0} + \binom{r+1}{1} + \cdots + \binom{r+n}{n} = \binom{r+n+1}{n}.$$

Node: TAVXNSS0N6 · Lean: `TAOCP.S1_2_6.eq10`

*Explanation.* The terms lie on a diagonal of Pascal's triangle, each one step down and one step to the right of the one before, and the sum is the entry below the last term and to the right. For natural $r$ Mathlib states the sum as `Nat.sum_range_add_choose`. The general real $r$ is the form that the book proves, and it is used in the proof of (18) below.

*Example.* For $r = 3$ and $n = 4$: $\binom{3}{0} + \binom{4}{1} + \binom{5}{2} + \binom{6}{3} + \binom{7}{4} = 1 + 4 + 10 + 20 + 35 = 70 = \binom{8}{4}$.

*Proof.* Induct on $n$. For $n = 0$ both sides are $1$, as $\binom{r+1}{0} = 1$. If the formula holds for $n - 1$, then by (9) with $r+n+1$ and $k = n$,
$$\sum_{k=0}^{n}\binom{r+k}{k} = \binom{r+n}{n-1} + \binom{r+n}{n} = \binom{r+n+1}{n}. \qquad \square$$

**Theorem C1.1.2.6.11 (a sum down a column, TAOCP eq. 1.2.6(11)).** For integers $m \ge 0$ and $n \ge 0$,
$$\sum_{k=0}^{n}\binom{k}{m} = \binom{0}{m} + \binom{1}{m} + \cdots + \binom{n}{m} = \binom{n+1}{m+1}.$$

Node: TA9Y0JGGN3 · Lean: `TAOCP.S1_2_6.eq11`

*Explanation.* The terms lie in one column of Pascal's triangle, and the sum is the entry that is one step down and to the right of the last. For $m = 1$ it is the sum of an arithmetic progression, $0 + 1 + \cdots + n = \binom{n+1}{2}$. The Lean lemma `Nat.sum_Icc_choose` states the sum over $k$ from $m$ to $n$, which is the same, since the terms with $k < m$ are zero. The proof below is an induction. The book derives it also from (10) with two uses of (6).

*Example.* For $m = 2$ and $n = 6$: $\binom{0}{2} + \binom{1}{2} + \cdots + \binom{6}{2} = 0 + 0 + 1 + 3 + 6 + 10 + 15 = 35 = \binom{7}{3}$.

*Proof.* Induct on $n$. For $n = 0$ the left side is $\binom{0}{m}$ and the right side is $\binom{1}{m+1}$. For $m = 0$ both are $1$, and for $m > 0$ both are $0$. For the step, by (9),
$$\sum_{k=0}^{n}\binom{k}{m} = \binom{n}{m+1} + \binom{n}{m} = \binom{n+1}{m+1}$$
where the sum up to $n - 1$ is $\binom{n}{m+1}$ by the hypothesis, and the last step is (9) with $r = n + 1$ and $k = m + 1$. $\square$

**Example C1.1.2.6.12 (the sum of squares by (11), TAOCP eq. 1.2.6(12)).** For every integer $n \ge 0$,
$$1^2 + 2^2 + \cdots + n^2 = 2\binom{n+1}{3} + \binom{n+1}{2} = \frac{n(n+1)(2n+1)}{6}.$$

Node: TAVKZESWFB · Lean: `TAOCP.S1_2_6.eq12` (partial)

*Explanation.* The method of the book is to write the summand as a combination of binomial coefficients with the index $k$ in the upper place, and then to apply (11) to each term. Here $k^2 = 2\binom{k}{2} + \binom{k}{1}$. The method works for every polynomial in $k$, since the polynomials $\binom{k}{0}, \binom{k}{1}, \ldots, \binom{k}{m}$ have degrees $0, 1, \ldots, m$ and so form a basis of the polynomials of degree at most $m$. In Lean the sum of the first powers is `Finset.sum_range_id_mul_two`, which has the sum over `range n`, so the index is shifted by one.

*Example.* For $n = 10$: $2\binom{11}{3} + \binom{11}{2} = 2 \cdot 165 + 55 = 385$, and $1 + 4 + 9 + \cdots + 100 = 385$. The closed form gives $\frac{10 \cdot 11 \cdot 21}{6} = 385$ too.

*Proof.* Since $\binom{k}{2} = \frac{k(k-1)}{2}$, one gets $2\binom{k}{2} + \binom{k}{1} = k(k-1) + k = k^2$. Sum over $k$ from $0$ to $n$ and apply (11) with $m = 2$ and $m = 1$: $\sum_{k=0}^{n}k^2 = 2\binom{n+1}{3} + \binom{n+1}{2} = \frac{(n+1)n(n-1)}{3} + \frac{(n+1)n}{2} = \frac{(n+1)n(2(n-1) + 3)}{6} = \frac{n(n+1)(2n+1)}{6}$. $\square$

**Theorem C1.1.2.6.13 (the binomial theorem, TAOCP eq. 1.2.6(13)).** For an integer $r \ge 0$ and any numbers $x$ and $y$,
$$(x+y)^r = \sum_k \binom{r}{k}x^k y^{r-k}.$$

Node: TAER5MY5KP · Lean: `TAOCP.S1_2_6.eq13`

*Explanation.* The sum runs over all integers $k$, and the terms with $k < 0$ or $k > r$ are zero, so it is the same as $\sum_{k=0}^{r}$. The book prefers the form with no limits, since manipulations of sums are simpler when the range of the index is the set of all integers. The numbers $x$ and $y$ can be in any commutative ring. Mathlib states it as `add_pow : (x + y) ^ n = ∑ m ∈ range (n + 1), x ^ m * y ^ (n - m) * n.choose m` for a commutative semiring, and `Commute.add_pow` when $x$ and $y$ only commute. The name of the coefficient comes from this theorem.

*Example.* With $x = 2$, $y = 3$ and $r = 5$ the sum is $\sum_k\binom{5}{k}2^k3^{5-k} = 243 + 810 + 1080 + 720 + 240 + 32 = 3125 = 5^5$.

*Proof.* Induct on $r$. For $r = 0$ both sides are $1$, with $x^0y^0 = 1$ as in (14). Suppose that the formula holds for $r - 1$ with $r \ge 1$. Then $(x+y)^r = (x+y)\sum_k\binom{r-1}{k}x^ky^{r-1-k} = \sum_k\binom{r-1}{k}x^{k+1}y^{r-1-k} + \sum_k\binom{r-1}{k}x^ky^{r-k}$. Replace $k$ by $k - 1$ in the first sum, which gives $\sum_k\binom{r-1}{k-1}x^ky^{r-k}$. The two sums combine to $\sum_k\left(\binom{r-1}{k-1} + \binom{r-1}{k}\right)x^ky^{r-k}$, and (9) turns the bracket into $\binom{r}{k}$. $\square$

**Definition C1.1.2.6.14 (the convention $0^0 = 1$, TAOCP eq. 1.2.6(14)).** The symbol $0^0$ means $1$.

Node: TAH396BRK7 · Lean: `TAOCP.S1_2_6.eq14`

*Explanation.* The theorem (13) is wrong at $x = 0$ or $y = 0$ unless $0^0 = 1$, as the proof of (13) just showed: with $y = 0$, $(x+0)^r = x^r$ and the sum has the single term $k = r$, $\binom{r}{r}x^r0^0$. The same convention makes $x^0 = 1$ for all $x$, makes the polynomial $\sum_k a_kx^k$ equal to $a_0$ at $x = 0$, and is the one that Lean and Python use: `0 ^ 0 = 1` in Mathlib (`pow_zero`) and `0 ** 0 == 1` in Python. For real functions the limit of $x^y$ at $(0,0)$ does not exist, so the convention is a choice made for algebra and not a result of analysis.

*Example.* Put $r = 0$ and $x = y = 0$ in (13): the left side is $(0+0)^0$ and the right side is $\binom{0}{0}0^00^0$. With $0^0 = 1$ both are $1$. Python's `0**0` returns $1$, and so does `pow(0, 0)`.

*Proof.* A definition has no proof, and the reason for the choice is that (13) holds for $r \ge 0$ and all $x, y$ only with it. Suppose that $(x+y)^r = \sum_k\binom{r}{k}x^ky^{r-k}$ for all numbers, with a value $c$ for $0^0$. Set $x = 1$, $y = 0$ and $r = 1$: the left side is $1$, and the right side is $\binom{1}{0}1^00^1 + \binom{1}{1}1^10^0 = c$. Hence $c = 1$. $\square$

**Theorem C1.1.2.6.15 (the binomial theorem with one variable, TAOCP eq. 1.2.6(15)).** For every real $r$ and every real $x$ with $|x| < 1$, and also for every integer $r \ge 0$ and every $x$,
$$\sum_k\binom{r}{k}x^k = (1+x)^r.$$

Node: TA8N294CZG · Lean: `TAOCP.S1_2_6.eq15` (partial), `binomialSeries`, from Mathlib

*Explanation.* This is (13) with $y = 1$. For a non-integer $r$ the sum is an infinite series, since no coefficient $\binom{r}{k}$ with $k \ge 0$ is zero, and it converges for $|x| < 1$. At $x = \pm1$ it can converge or not, depending on $r$. Mathlib has the series as `binomialSeries` in `Mathlib/Analysis/Analytic/Binomial.lean`, with the coefficients `Ring.choose a n`, and `Real.one_add_rpow_hasFPowerSeriesOnBall_zero` states that its sum is $(1+x)^a$ for $|x| < 1$. Newton announced the result in letters of 1676 and gave no proof. Euler tried a proof in 1774, and the first complete proof is due to Gauss in 1812.

*Example.* For $r = -2$ and $x = 1/2$ the coefficients are $\binom{-2}{k} = (-1)^k(k+1)$, and the series is $\sum_k(-1)^k(k+1)2^{-k} = 1 - 1 + \frac{3}{4} - \frac{4}{8} + \cdots$. It converges to $\left(1 + \frac{1}{2}\right)^{-2} = \frac{4}{9} = 0.4444\ldots$. Two hundred terms in Python give $0.4444444444444444$.

*Proof.* For an integer $r \ge 0$ this is (13). Let $r$ be any real number, and $f(x) = \sum_{k \ge 0}\binom{r}{k}x^k$. If $r$ is an integer $\ge 0$ the series is finite; otherwise $\binom{r}{k+1}\big/\binom{r}{k} = \frac{r-k}{k+1}$ has absolute value that tends to $1$, so by the ratio test the series converges for $|x| < 1$ and its derivative is the termwise derivative. From the definition (3), $(k+1)\binom{r}{k+1} = \frac{r^{\underline{k+1}}}{k!} = (r-k)\binom{r}{k}$, so $(k+1)\binom{r}{k+1} + k\binom{r}{k} = r\binom{r}{k}$. Then
$$(1+x)f'(x) = \sum_k(k+1)\binom{r}{k+1}x^k + \sum_k k\binom{r}{k}x^k = \sum_k r\binom{r}{k}x^k = r f(x).$$
Let $g(x) = f(x)(1+x)^{-r}$ for $|x| < 1$. Then $g'(x) = (1+x)^{-r-1}\bigl((1+x)f'(x) - rf(x)\bigr) = 0$, so $g$ is constant on the interval, and $g(0) = f(0) = 1$. Hence $f(x) = (1+x)^r$. $\square$

**Theorem C1.1.2.6.16 (Abel's form of the binomial theorem, TAOCP eq. 1.2.6(16)).** For an integer $n \ge 0$ and numbers $x \ne 0$, $y$ and $z$,
$$(x+y)^n = \sum_k\binom{n}{k}x\,(x-kz)^{k-1}(y+kz)^{n-k}.$$

Node: TAC6E39R6A · Lean: not yet stated

*Explanation.* When $z = 0$ this is the binomial theorem (13), since $x\,x^{k-1} = x^k$. The identity holds for three variables, and the factor $x(x-kz)^{k-1}$ at $k = 0$ is read as $1$, since $x\,x^{-1} = 1$. The formula is due to N. H. Abel, 1826. For a negative $n$ the two sides can differ, as exercise 52 shows, so it is a theorem about polynomials.

*Example.* With $n = 3$, $x = 2$, $y = 1$, $z = 1$ the left side is $3^3 = 27$. The right side has the four terms $k = 0$: $1 \cdot 1^3 = 1$; $k = 1$: $3 \cdot 2 \cdot 1^0 \cdot 2^2 = 24$; $k = 2$: $3 \cdot 2 \cdot 0^1 \cdot 3 = 0$; $k = 3$: $1 \cdot 2 \cdot (-1)^2 \cdot 4^0 = 2$. The sum is $1 + 24 + 0 + 2 = 27$. For the rational values $x = 1/2$, $y = 5/3$, $z = -2/7$ and $n = 3$ the exact fractions in Python agree on both sides.

*Proof.* Write $w = x + y$ and $y + kz = w - (x - kz)$. For each $k$ expand $(y+kz)^{n-k} = \sum_j\binom{n-k}{j}w^j\bigl(-(x-kz)\bigr)^{n-k-j}$ by (13). Then the right side of (16) is
$$\sum_{j}w^j\sum_k\binom{n}{k}\binom{n-k}{j}\,x\,(x-kz)^{k-1}(-1)^{n-k-j}(x-kz)^{n-k-j}.$$
By (20), $\binom{n}{k}\binom{n-k}{j} = \binom{n}{j}\binom{n-j}{k}$. Put $N = n - j$. The inner sum becomes $\binom{n}{j}\,x\sum_k\binom{N}{k}(-1)^{N-k}(x-kz)^{N-1}$, since $(x-kz)^{k-1}(x-kz)^{N-k} = (x-kz)^{N-1}$. If $N \ge 1$, the function $k \mapsto (x-kz)^{N-1}$ is a polynomial in $k$ of degree less than $N$, and by (34) below the sum $\sum_k\binom{N}{k}(-1)^{N-k}p(k)$ is $0$ for a polynomial $p$ of degree less than $N$. If $N = 0$, that is $j = n$, the only term is $k = 0$, and $x\,(x-0)^{-1} = 1$. So the whole sum is $\binom{n}{n}w^n = (x+y)^n$. $\square$

**Theorem C1.1.2.6.17 (negation of the upper index, TAOCP eq. 1.2.6(17)).** For every real $r$ and every integer $k$,
$$\binom{r}{k} = (-1)^k\binom{k-r-1}{k}.$$

Node: TAZZRHBKEZ · Lean: `TAOCP.S1_2_6.eq17`

*Explanation.* It turns a negative upper index into a positive one, and the reverse. The project has no statement of (17) for `TAOCP.binom` yet. Mathlib has `Ring.choose_neg` in `Mathlib/RingTheory/Binomial.lean`, which is (17) with $r$ replaced by $-r$ and a natural lower index, and for the alternating sum of a row it has `Int.alternating_sum_range_choose`.

*Example.* $\binom{-3}{4} = \frac{(-3)(-4)(-5)(-6)}{24} = 15$, and $(-1)^4\binom{4+3-1}{4} = \binom{6}{4} = 15$. Also $\binom{-1}{k} = (-1)^k\binom{k}{k} = (-1)^k$ for all $k \ge 0$.

*Proof.* For $k < 0$ both sides are $0$. For $k \ge 0$ negate each of the $k$ factors in the numerator of $\binom{r}{k}$: $r(r-1)\cdots(r-k+1) = (-1)^k(-r)(-r+1)\cdots(-r+k-1)$. The product $(-r)(-r+1)\cdots(-r+k-1)$ is $(k-r-1)(k-r-2)\cdots(-r)$ in the opposite order, which is the numerator of $\binom{k-r-1}{k}$. The denominators agree. $\square$

**Theorem C1.1.2.6.18 (an alternating partial sum of a row, TAOCP eq. 1.2.6(18)).** For every real $r$ and every integer $n$,
$$\sum_{k \le n}\binom{r}{k}(-1)^k = (-1)^n\binom{r-1}{n}.$$

Node: TAZFT7NKQS · Lean: `TAOCP.S1_2_6.eq18` (partial)

*Explanation.* The sum of the whole row with alternating signs has no closed form for general $r$, but the partial sum up to $n$ has one. The Lean lemma states it for natural $r - 1$ in the form $\sum_{k \le m}(-1)^k\binom{n+1}{k} = (-1)^m\binom{n}{m}$. For $n < 0$ both sides are $0$.

*Example.* For $r = 7$ and $n = 3$: $1 - 7 + 21 - 35 = -20 = (-1)^3\binom{6}{3}$. For $r = 7$ and $n = 7$ the sum is the full alternating row, $0 = \binom{6}{7}$. For $r = 1/2$ and $n = 2$: $1 - \frac{1}{2} - \frac{1}{8} = \frac{3}{8} = \binom{-1/2}{2}$.

*Proof.* By (17), $\binom{r}{k}(-1)^k = \binom{k-r-1}{k}$. Put $\rho = -r$, so that the sum is $\sum_{k \le n}\binom{\rho + k - 1}{k}$. For $n \ge 0$ this is the sum (10) with $r$ replaced by $\rho - 1$, which has the value $\binom{\rho-1+n+1}{n} = \binom{\rho + n}{n}$. Now apply (17) once more: $\binom{n-r}{n} = (-1)^n\binom{n-(n-r)-1}{n} = (-1)^n\binom{r-1}{n}$. For $n < 0$ every term and the right side are $0$. $\square$

**Theorem C1.1.2.6.19 (negation of the upper index for an integer upper index, TAOCP eq. 1.2.6(19)).** For integers $n \ge 0$ and $m$,
$$\binom{n}{m} = (-1)^{n-m}\binom{-(m+1)}{n-m}.$$

Node: TA89F6D5F9 · Lean: `TAOCP.S1_2_6.eq19`

*Explanation.* The upper index $n$ becomes a lower index $n - m$, and the new upper index $-(m+1)$ is negative and fixed when $m$ is fixed. This lets one sum over $n$ instead of over $m$, as in the proof of (24).

*Example.* $\binom{5}{2} = (-1)^3\binom{-3}{3} = -(-10) = 10$, where $\binom{-3}{3} = \frac{(-3)(-4)(-5)}{6} = -10$. For $m = 7$ and $n = 5$ both sides are $0$.

*Proof.* Apply (17) with $r = n$ and $k = n - m$: $\binom{n}{n-m} = (-1)^{n-m}\binom{n-m-n-1}{n-m} = (-1)^{n-m}\binom{-m-1}{n-m}$. By the symmetry (6), valid for $n \ge 0$ and all integers $m$, $\binom{n}{n-m} = \binom{n}{m}$. $\square$

**Theorem C1.1.2.6.20 (the product of two coefficients with a shared index, TAOCP eq. 1.2.6(20)).** For every real $r$ and all integers $m$ and $k$,
$$\binom{r}{m}\binom{m}{k} = \binom{r}{k}\binom{r-k}{m-k}.$$

Node: TAJNS2M4G8 · Lean: `TAOCP.S1_2_6.eq20`

*Explanation.* The index $m$ stands in the lower place of the first coefficient and in the upper place of the second. The formula moves it to one place only. Both sides count the ways to choose a set of $m$ objects out of $r$ and then a subset of $k$ objects out of those $m$, and the right side first chooses the $k$ objects and then the $m - k$ others. The case $k = 1$ is (7). In Mathlib, the lemma `Nat.choose_mul` states it for natural numbers: $\binom{n}{k}\binom{k}{s} = \binom{n}{s}\binom{n-s}{k-s}$.

*Example.* $\binom{9}{5}\binom{5}{2} = 126 \cdot 10 = 1260$ and $\binom{9}{2}\binom{7}{3} = 36 \cdot 35 = 1260$. For $r = 7/3$, $m = 3$ and $k = 2$ the left side is $\binom{7/3}{3}\binom{3}{2} = \frac{14}{81}\cdot 3 = \frac{14}{27}$ and the right side is $\binom{7/3}{2}\binom{1/3}{1} = \frac{14}{9}\cdot\frac{1}{3} = \frac{14}{27}$.

*Proof.* If $k < 0$ or $k > m$, with $m \ge 0$, both sides are $0$: on the left $\binom{m}{k} = 0$, and on the right $\binom{r}{k} = 0$ for $k < 0$ and $\binom{r-k}{m-k} = 0$ for $m - k < 0$. If $m < 0$, then $\binom{r}{m} = 0$ and the right side has $\binom{r-k}{m-k}$ with $m - k < 0$ for $k \ge 0$, and $\binom{r}{k} = 0$ for $k < 0$, so it is $0$ too. Now take $0 \le k \le m$. For an integer $r \ge m$ use (5):
$$\binom{r}{m}\binom{m}{k} = \frac{r!}{m!\,(r-m)!}\cdot\frac{m!}{k!\,(m-k)!} = \frac{r!}{k!\,(r-m)!\,(m-k)!} = \frac{r!}{k!\,(r-k)!}\cdot\frac{(r-k)!}{(m-k)!\,(r-m)!} = \binom{r}{k}\binom{r-k}{m-k}.$$
For fixed $m$ and $k$ both sides are polynomials in $r$ of degree $m$, and they agree at $r = m, m+1, m+2, \ldots$, so they agree for every real $r$. $\square$

**Theorem C1.1.2.6.21 (Vandermonde's convolution, TAOCP eq. 1.2.6(21)).** For all real $r$ and $s$ and every integer $n$,
$$\sum_k\binom{r}{k}\binom{s}{n-k} = \binom{r+s}{n}.$$

Node: TAK5XM05A4 · Lean: `TAOCP.S1_2_6.eq21` (partial)

*Explanation.* It is the identity of the section that is used most often. For natural $r$ and $s$ both sides count the $n$-element subsets of a set with $r$ red and $s$ blue elements, and the term for $k$ counts the subsets with $k$ red elements. It is named for A. Vandermonde (1772), but the Chinese treatise of Chu Shih-Chieh (1303) already has it. Mathlib has two versions. `Nat.add_choose_eq` is for natural numbers, with a sum over the antidiagonal of $k$, and `Ring.add_choose_eq` is for a binomial ring, and so for the integers and the rationals, with a natural lower index. The form with real upper indices is the one proved here. Exercise 17 derives it from (15) by comparing the coefficients of $(1+x)^{r+s} = (1+x)^r(1+x)^s$, and the proof of (28) uses it with a negative upper index.

*Example.* For $r = 3$, $s = 4$ and $n = 3$: $\binom{3}{0}\binom{4}{3} + \binom{3}{1}\binom{4}{2} + \binom{3}{2}\binom{4}{1} + \binom{3}{3}\binom{4}{0} = 4 + 18 + 12 + 1 = 35 = \binom{7}{3}$. For the real values $r = 7/3$, $s = 5/2$ and $n = 4$ the exact fractions give $\binom{29/6}{4} = \frac{124729}{31104}$ on both sides.

*Proof.* If $n < 0$ both sides are $0$. For $n \ge 0$ the left side has only the terms $0 \le k \le n$. First take natural numbers $r$ and $s$. Take a set of $r$ red and $s$ blue elements and its $n$-element subsets. Sort them by the number $k$ of red elements: there are $\binom{r}{k}\binom{s}{n-k}$ subsets with $k$ red elements, so the sum over $k$ is the number $\binom{r+s}{n}$ of all of them. Now fix a natural $s$ and $n$. Both sides are polynomials in $r$ of degree at most $n$, and they agree at $r = 0, 1, 2, \ldots$, so they are equal for all real $r$. Fix a real $r$ and a natural $n$. Both sides are now polynomials in $s$ of degree at most $n$ and they agree at $s = 0, 1, 2, \ldots$, hence for all real $s$. $\square$

**Theorem C1.1.2.6.22 (a convolution with shifted lower indices, TAOCP eq. 1.2.6(22)).** For integers $m$, $n$ and $r \ge 0$ and every real $s$,
$$\sum_k\binom{r}{m+k}\binom{s}{n+k} = \binom{r+s}{r-m+n}.$$

Node: TAP8HSPY9S · Lean: not yet stated

*Explanation.* The running index $k$ now appears in both lower places with a plus sign. Reflect the first coefficient by (6) and the sum becomes the convolution (21). The condition that $r$ is a non-negative integer is needed for (6).

*Example.* For $r = 6$, $s = 7/5$, $m = 2$ and $n = 1$ the sum runs over the terms $k = -1, \ldots, 4$ with $\binom{6}{2+k}$ and $\binom{7/5}{1+k}$. The right side is $\binom{37/5}{5}$, and Python gives $\frac{498168}{15625}$ for both. A use of (22) with a loose factor: for an integer $r \ge 0$ and real $s$, $\sum_k\binom{r}{k}\binom{s}{k}(s-k) = s\binom{r+s-1}{r}$. Take $r = 3$ and $s = 4$. The left side is $1 \cdot 1 \cdot 4 + 3 \cdot 4 \cdot 3 + 3 \cdot 6 \cdot 2 + 1 \cdot 4 \cdot 1 = 4 + 36 + 36 + 4 = 80$, and the right side is $4\binom{6}{3} = 80$.

*Proof.* By (6), $\binom{r}{m+k} = \binom{r}{r-m-k}$ for $r \ge 0$. Put $j = r - m - k$. The sum is $\sum_j\binom{r}{j}\binom{s}{n+r-m-j}$ and (21) with $n$ replaced by $r - m + n$ gives $\binom{r+s}{r-m+n}$. $\square$

*Proof of the use.* By (8) in the form $(s-k)\binom{s}{k} = s\binom{s-1}{k}$, the sum is $s\sum_k\binom{r}{k}\binom{s-1}{k}$, and (22) with $m = n = 0$ and $s - 1$ in place of $s$ gives $s\binom{r+s-1}{r}$. $\square$

**Theorem C1.1.2.6.23 (an alternating convolution with an upper index that moves, TAOCP eq. 1.2.6(23)).** For integers $n$ and $r \ge 0$ and every real $s$,
$$\sum_k\binom{r}{k}\binom{s+k}{n}(-1)^{r-k} = \binom{s}{n-r}.$$

Node: TA4BKSTGJG · Lean: not yet stated

*Explanation.* This is a difference formula in disguise: the left side is the $r$th finite difference of the function $k \mapsto \binom{s+k}{n}$ at $k = 0$, and each difference lowers $n$ by one. The book proves it as an exercise by induction (exercise 19). The case $s = 0$ is the inversion formula (33).

*Example.* For $r = 2$, $s = 5$ and $n = 3$: $\binom{5}{3} - 2\binom{6}{3} + \binom{7}{3} = 10 - 40 + 35 = 5 = \binom{5}{1}$. For $r = 2$, $s = 3/2$ and $n = 3$: $\binom{3/2}{3} - 2\binom{5/2}{3} + \binom{7/2}{3} = -\frac{1}{16} - \frac{5}{8} + \frac{35}{16} = \frac{3}{2} = \binom{3/2}{1}$. For $n < r$ the right side has a negative lower index and is $0$.

*Proof.* Let $E$ be the shift operator $(Ef)(k) = f(k+1)$, let $\Delta = E - 1$, and let $f(k) = \binom{s+k}{n}$. Then $\Delta f(k) = \binom{s+k+1}{n} - \binom{s+k}{n} = \binom{s+k}{n-1}$ by (9), for every integer $n$. By induction $\Delta^rf(k) = \binom{s+k}{n-r}$. The operators $E$ and $1$ commute, so the binomial theorem (13) holds for them: $\Delta^r = (E-1)^r = \sum_k\binom{r}{k}(-1)^{r-k}E^k$. Apply it to $f$ at $k = 0$: $\sum_k\binom{r}{k}(-1)^{r-k}f(k) = \Delta^rf(0) = \binom{s}{n-r}$. $\square$

**Theorem C1.1.2.6.24 (an alternating sum over the upper index, TAOCP eq. 1.2.6(24)).** For integers $t \ge 0$, $r \ge 0$ and $m \ge 0$ and every real $s$,
$$\sum_{k=0}^{r}\binom{r-k}{m}\binom{s}{k-t}(-1)^{k-t} = \binom{r-t-s}{r-t-m}.$$

Node: TA74N9ZXM4 · Lean: not yet stated

*Explanation.* Here the running index moves the upper index of one coefficient and the lower index of the other. The sum is cut off at $k = r$, which is part of the identity. The book proves it with (21) and (19); C1 uses the generating function of the column of Pascal's triangle, which keeps the cut-off visible.

*Example.* For $t = 1$, $r = 5$, $m = 2$ and $s = 7/3$ the terms are $k = 1$: $\binom{4}{2} \cdot 1 = 6$; $k = 2$: $-\binom{3}{2}\cdot\frac{7}{3} = -7$; $k = 3$: $\binom{2}{2}\binom{7/3}{2} = \frac{14}{9}$; and $0$ for $k = 4, 5$. The sum is $6 - 7 + \frac{14}{9} = \frac{5}{9}$, and the right side is $\binom{5/3}{2} = \frac{(5/3)(2/3)}{2} = \frac{5}{9}$. An integer case: $t = 0$, $r = 4$, $m = 1$, $s = 2$ gives $4 - 3\cdot 2 + 2\cdot 1 = 0 = \binom{2}{3}$.

*Proof.* Put $j = k - t$ and $R = r - t$. If $R < 0$ the sum is empty and the right side is $0$, since its lower index $R - m$ is negative. For $R \ge 0$ the terms have $0 \le j \le R$, and the claim is $\sum_{j=0}^{R}(-1)^j\binom{s}{j}\binom{R-j}{m} = \binom{R-s}{R-m}$. Consider the formal power series $u(x) = \sum_j\binom{s}{j}(-x)^j$ and $v(x) = \sum_{i \ge 0}\binom{i}{m}x^i$. The coefficient of $x^R$ in $u(x)v(x)$ is the left side. By (17), $\binom{m+k}{m} = (-1)^k\binom{-m-1}{k}$, so $v(x) = x^m\sum_k\binom{-m-1}{k}(-x)^k$. By (21), the formal series $b_\rho(y) = \sum_k\binom{\rho}{k}y^k$ satisfy $b_\rho b_\sigma = b_{\rho+\sigma}$, since the coefficient of $y^n$ in the product is the left side of (21). Hence $u(x)v(x) = x^mb_{s-m-1}(-x)$, and the coefficient of $x^R$ is the coefficient of $x^{R-m}$ in $b_{s-m-1}(-x)$, which is $(-1)^{R-m}\binom{s-m-1}{R-m}$. By (17) with $r = s - m - 1$ and $k = R - m$ this is $\binom{R-s}{R-m}$. $\square$

**Theorem C1.1.2.6.25 (a convolution over the upper indices, TAOCP eq. 1.2.6(25)).** For integers $m \ge 0$, $r \ge 0$ and $n \ge s \ge 0$,
$$\sum_{k=0}^{r}\binom{r-k}{m}\binom{s+k}{n} = \binom{r+s+1}{m+n+1}.$$

Node: TAP4T67P0P · Lean: not yet stated

*Explanation.* Both coefficients have the running index in the upper place, one with a minus sign and one with a plus sign. The sum is cut off at $k = r$, and the condition $n \ge s$ makes the terms with $k < 0$ vanish, so that the cut-off is natural. The book calls (23) and (25) the expansions of $\binom{s}{n+a}$ in terms of $\binom{s+k}{n}$, (23) for negative $a$ and (25) for positive $a$, and it advises to replace a simple coefficient by such a sum when it helps.

*Example.* For $r = 5$, $s = 2$, $m = 1$ and $n = 3$ the terms $(5-k)\binom{2+k}{3}$ for $k = 0, \ldots, 5$ are $0, 4, 12, 20, 20, 0$. Their sum is $56 = \binom{8}{5}$. If $n < s$ the identity can fail: for $r = 3$, $s = 2$, $m = 0$, $n = 0$ the left side is $\sum_{k=0}^{3}\binom{2+k}{0} = 4$ and the right side is $\binom{6}{1} = 6$. The two missing terms are the values $j = 0, 1$ of the full sum, which the condition $n \ge s$ removes.

*Proof.* Put $N = r + s$ and $j = s + k$. The sum is $\sum_{j=s}^{N}\binom{N-j}{m}\binom{j}{n}$. Since $n \ge s$, $\binom{j}{n} = 0$ for $j < s$, so the sum can start at $j = 0$. Now $\binom{N+1}{m+n+1}$ counts the subsets of $\{0, 1, \ldots, N\}$ of size $m + n + 1$. Sort them by the $(n+1)$st smallest element $j$. There are $\binom{j}{n}$ ways to choose the $n$ smaller elements from $\{0, \ldots, j-1\}$ and $\binom{N-j}{m}$ ways to choose the $m$ larger elements from $\{j+1, \ldots, N\}$. Sum over $j$. $\square$

**Theorem C1.1.2.6.26 (Rothe's convolution, TAOCP eq. 1.2.6(26)).** For an integer $n \ge 0$ and real $r$, $s$, $t$,
$$\sum_{k=0}^{n}\binom{r-tk}{k}\binom{s-t(n-k)}{n-k}\frac{r}{r-tk} = \binom{r+s-tn}{n}.$$

Node: TA60MA975H · Lean: not yet stated

*Explanation.* For $n < 0$ both sides are $0$. When $r = tk$ the quotient $\binom{r-tk}{k}\frac{r}{r-tk}$ is read as the polynomial $\frac{r}{k}\binom{r-tk-1}{k-1}$ for $k \ge 1$ and as $1$ for $k = 0$, so the identity is a polynomial identity in $r$, $s$ and $t$. The case $t = 0$ is Vandermonde's convolution (21), since the factor $r/(r - tk)$ is then $1$. For general $t$ the upper indices drift with the running index $k$, and the extra factor repairs the drift. The book states the result and leaves the proof to Exercises 22 to 24 and to the generating functions of Exercises 25 to 27. The proof below follows the plan of Exercises 22 to 24, with its own choice of the starting value.

*Example.* Take $r = 7/2$, $s = 5/3$, $t = 2$ and $n = 4$. The five terms, for $k = 0, \ldots, 4$, are $\frac{36575}{243}$, $-\frac{6916}{81}$, $-\frac{245}{24}$, $-\frac{49}{16}$ and $-\frac{5005}{128}$, and their sum is $\frac{396865}{31104}$. The right side is $\binom{7/2 + 5/3 - 8}{4} = \binom{-17/6}{4} = \frac{396865}{31104}$. An integer case: $r = 7$, $s = 3$, $t = 3$, $n = 5$ gives $-126$ on both sides.

*Proof.* Write $A_k(r) = \binom{r-tk}{k}\frac{r}{r-tk}$, so that $A_0 = 1$ and $A_k$ is a polynomial in $r$ and $t$, and let $L_n(s) = \sum_{k=0}^{n}A_k(r)\binom{s-t(n-k)}{n-k}$ and $R_n(s) = \binom{r+s-tn}{n}$. Fix $t$ and a real $r$ such that $r \ne tk$ for all $k \le n$, and prove $L_n = R_n$ as functions of $s$ by induction on $n$. For $n = 0$ both sides are $1$. Let $n \ge 1$ and assume the claim for $n - 1$ and all $s$.

The first step is a recursion in $s$. By the addition formula (9), $\binom{s+1-t(n-k)}{n-k} = \binom{s-t(n-k)}{n-k} + \binom{s-t(n-k)}{n-k-1}$. Summing against $A_k(r)$, the first part gives $L_n(s)$. In the second part the term $k = n$ vanishes, and for $k \le n - 1$ the coefficient is $\binom{(s-t)-t(n-1-k)}{n-1-k}$, so the second part is $L_{n-1}(s-t)$. Thus $L_n(s+1) = L_n(s) + L_{n-1}(s-t)$. The same addition formula gives $R_n(s+1) = R_n(s) + \binom{r+s-tn}{n-1} = R_n(s) + R_{n-1}(s-t)$, because $r + (s-t) - t(n-1) = r + s - tn$. By the induction hypothesis $L_{n-1}(s-t) = R_{n-1}(s-t)$, so the difference $D(s) = L_n(s) - R_n(s)$ satisfies $D(s+1) = D(s)$ for every real $s$. Since $D$ is a polynomial in $s$ and it takes the same value at $s_0, s_0+1, s_0+2, \ldots$ for any $s_0$, it is constant. It is enough to find one $s_0$ with $D(s_0) = 0$.

Take $s_0 = tn - r + n - 1$. Then $R_n(s_0) = \binom{n-1}{n} = 0$. For $L_n(s_0)$, the lower index of the second factor is $n - k$ and the upper index is $s_0 - t(n-k) = tk - r + n - 1$. By the negation formula (17), $\binom{tk-r+n-1}{n-k} = (-1)^{n-k}\binom{r-tk-k}{n-k}$. By (20) with the upper index $a = r - tk$, $\binom{a}{k}\binom{a-k}{n-k} = \binom{a}{n}\binom{n}{k}$, and by (7), $\binom{a}{n}\frac{1}{a} = \frac{1}{n}\binom{a-1}{n-1}$. Hence
$$L_n(s_0) = \frac{r}{n}\sum_{k=0}^{n}(-1)^{n-k}\binom{n}{k}\binom{r-1-tk}{n-1}.$$
The coefficient $\binom{r-1-tk}{n-1}$ is a polynomial in $k$ of degree at most $n - 1$. By (34) of the next file, or by the fact that the $n$th finite difference of a polynomial of degree less than $n$ is zero, the alternating sum is $0$. So $D(s_0) = 0$, hence $D = 0$ for all real $s$.

Finally, both sides are polynomials in $r$ for fixed $s$ and $t$, and they agree for all but finitely many $r$, hence for all $r$. The same argument in $t$ shows the identity for all real $t$. $\square$

**Lemma C1.1.2.6.27 (the first reduction of Example 2, TAOCP eq. 1.2.6(27)).** For an integer $n \ge 0$,
$$\sum_{k}\binom{n+k}{2k}\binom{2k}{k}\frac{(-1)^k}{k+1} = \sum_{k}\binom{n+k}{k}\binom{n+1}{k+1}\frac{(-1)^k}{n+1}.$$

Node: TACZ5TWFFJ · Lean: not yet stated

*Explanation.* The left sum has the running index $k$ in six places. Two basic operations remove two of them: the product rule (20) and the factor rule (7). The result is a sum of two coefficients, which the next result evaluates. Both sums have only terms with $0 \le k \le n$, because $\binom{n+k}{2k} = 0$ for $k > n$ and $\binom{n}{k} = 0$ for $k > n$.

*Example.* For $n = 4$ the five terms of the left side, $k = 0, \ldots, 4$, are $1, -10, 30, -35, 14$, and so are the five terms of the right side. Their sum is $0$. For $n = 3$ the right side has the terms $1, -6, 10, -5$, with sum $0$.

*Proof.* By (20) with the upper index $n + k$, the middle index $2k$ and the lower index $k$, $\binom{n+k}{2k}\binom{2k}{k} = \binom{n+k}{k}\binom{n}{k}$, since $(n+k) - k = n$ and $2k - k = k$. Next, (7) gives $\binom{n+1}{k+1} = \frac{n+1}{k+1}\binom{n}{k}$, so $\binom{n}{k}\frac{1}{k+1} = \frac{1}{n+1}\binom{n+1}{k+1}$. Multiply the two facts. $\square$

**Theorem C1.1.2.6.28 (the value of Example 2, TAOCP eq. 1.2.6(28)).** For an integer $n \ge 0$,
$$\sum_{k}\binom{n+k}{2k}\binom{2k}{k}\frac{(-1)^k}{k+1} = \delta_{n0}.$$

Node: TA530FJH9J · Lean: not yet stated

*Explanation.* The sum is $1$ for $n = 0$ and $0$ for every other $n$. It is the building block of the next example, where it is used as a way to cut a sum down to a single term. The book gives two derivations from (27). One uses (23), the other uses (17) and (22). The proof below is the second, with (22) written out as (6) and (21).

*Example.* The sums for $n = 0, 1, 2, 3, 4, 5$ are $1, 0, 0, 0, 0, 0$. For $n = 2$, the form of (27) is $\frac{1}{3}\left[\binom{2}{0}\binom{3}{1} - \binom{3}{1}\binom{3}{2} + \binom{4}{2}\binom{3}{3}\right] = \frac{1}{3}[3 - 9 + 6] = 0$.

*Proof.* By (27) it is enough to show that $\frac{1}{n+1}\sum_k\binom{n+k}{k}\binom{n+1}{k+1}(-1)^k = \delta_{n0}$. By (17), $\binom{n+k}{k} = (-1)^k\binom{-n-1}{k}$, so the signs cancel and the sum is $\frac{1}{n+1}\sum_k\binom{-n-1}{k}\binom{n+1}{k+1}$. By the symmetry (6), $\binom{n+1}{k+1} = \binom{n+1}{n-k}$. Vandermonde's convolution (21) with the upper indices $-n-1$ and $n+1$ and the total $n$ gives $\sum_k\binom{-n-1}{k}\binom{n+1}{n-k} = \binom{0}{n}$. And $\binom{0}{n}$ is $1$ for $n = 0$ and $0$ for $n > 0$. Dividing by $n + 1$ keeps $\delta_{n0}$. $\square$

**Theorem C1.1.2.6.29 (the double sum of Example 3 and its value, TAOCP eq. 1.2.6(29)).** For integers $m \ge 1$ and $n \ge 1$, the sum $\sum_{k}\binom{n+k}{m+2k}\binom{2k}{k}\frac{(-1)^k}{k+1}$ equals the double sum
$$\sum_k\sum_{0 \le j \le n+k-1}\binom{n+k-1-j}{2k}\binom{2k}{k}\binom{j}{m-1}\frac{(-1)^k}{k+1} = \binom{n-1}{m-1}.$$

Node: TA9A3TR0GA · Lean: not yet stated

*Explanation.* The double sum (29) is the step that turns the single sum of Example 3 into a sum that (28) can evaluate. The proof below derives it by (25) and evaluates it. When $m > 0$ the product rule (20) no longer applies to the first coefficient. The remedy is to replace $\binom{n+k}{m+2k}$ by a sum of coefficients of the form $\binom{x+k}{2k}$, which (28) can handle. This is a step in the wrong direction at first sight, because it adds a summation, and it pays because the new inner sum has the known value $\delta$. The delicate point is the range of $j$ and $k$ when the sums are interchanged.

*Example.* For $n = 5$ and $m = 2$ the terms with $k = 0, 1, 2, 3$ are $10$, $-15$, $14$, $-5$, with sum $4 = \binom{4}{1}$. The terms with $k \ge 4$ vanish, since $m + 2k > n + k$.

*Proof.* Fix $k \ge 0$. By (25) with $r = n + k - 1 \ge 0$, $s = 0$, the pair $(m, n)$ of that equation replaced by $(2k, m - 1)$, and the condition $m - 1 \ge s = 0$ fulfilled, $\binom{n+k}{m+2k} = \sum_{j=0}^{n+k-1}\binom{n+k-1-j}{2k}\binom{j}{m-1}$. Put this in the sum to get the double sum of (29). Terms with $n \le j \le n + k - 1$ (which occur only for $k \ge 1$) have $0 \le n + k - 1 - j \le k - 1 < 2k$, hence $\binom{n+k-1-j}{2k} = 0$. So the range of $j$ can be cut to $0 \le j < n$ without changing the sum, and for these $j$ every $k \ge 0$ is allowed, so the two sums can be interchanged. The inner sum over $k$ is $\sum_k\binom{(n-1-j)+k}{2k}\binom{2k}{k}\frac{(-1)^k}{k+1} = \delta_{n-1-j,0}$ by (28), with $n - 1 - j \ge 0$. Therefore the total is $\sum_{0 \le j < n}\binom{j}{m-1}\delta_{n-1-j,0}$, and only $j = n - 1$ survives, with value $\binom{n-1}{m-1}$. $\square$

**Theorem C1.1.2.6.30 (the addition rule for the polynomials $A_n$, TAOCP eq. 1.2.6(30)).** Let $A_n(x, t) = \binom{x-nt}{n}\frac{x}{x-nt}$ for $x \ne nt$, extended to a polynomial in $x$ and $t$. For an integer $n \ge 0$,
$$\sum_{k}A_k(r, t)A_{n-k}(s, t) = A_n(r+s, t).$$

Node: TA7WNB4E05 · Lean: not yet stated

*Explanation.* This is a version of (26) with the product $\frac{r}{r-kt}\frac{s}{s-(n-k)t}$ in place of one factor. The identity says that the polynomials $A_n(x,t)$ add their arguments in the way the coefficients $\binom{x}{n}$ do by (21), which is the case $t = 0$. The book reduces (30) to (26) by partial fractions, and Exercise 27 gives a second proof by generating functions. The proof below is the reduction by partial fractions, written with the values of this file.

*Example.* For $r = 7/3$, $s = 11/5$, $t = 3$ and $n = 4$, the five products $A_k(r,t)A_{4-k}(s,t)$ are $-\frac{93456}{625}$, $\frac{22022}{375}$, $\frac{2156}{75}$, $\frac{23023}{405}$ and $-\frac{37240}{243}$. Their sum is $-\frac{24066373}{151875}$, and $A_4(\frac{7}{3} + \frac{11}{5}, 3)$ has the same value.

*Proof.* Both sides are polynomials in $r$, $s$ and $t$, so it may be assumed that $r \ne kt$, $s \ne kt$ for $0 \le k \le n$ and $r + s \ne nt$. Put $a = r - kt$ and $b = s - (n-k)t$, so that $a + b = r + s - nt$. From $\frac{1}{ab} = \frac{1}{a+b}\left(\frac{1}{a} + \frac{1}{b}\right)$ the product is
$$A_k(r,t)A_{n-k}(s,t) = \frac{rs}{r+s-nt}\binom{a}{k}\binom{b}{n-k}\left(\frac{1}{a} + \frac{1}{b}\right).$$
Sum over $k$. The part with $1/a$ is $\frac{s}{r+s-nt}$ times $\sum_k\binom{r-kt}{k}\binom{s-(n-k)t}{n-k}\frac{r}{r-kt}$, and this is $\binom{r+s-tn}{n}$ by (26). For the part with $1/b$ replace $k$ by $n - k$: it becomes $\frac{r}{r+s-nt}$ times $\sum_k\binom{s-kt}{k}\binom{r-(n-k)t}{n-k}\frac{s}{s-kt}$, which is $\binom{r+s-tn}{n}$ by (26) with $r$ and $s$ exchanged. The total is $\frac{r+s}{r+s-nt}\binom{r+s-nt}{n} = A_n(r+s, t)$. $\square$

### Algorithms and programs

The section has no algorithm and no program. Its only procedures are by hand: the building of Pascal's triangle by the addition formula (9), and the reduction of a sum by the chain of operations shown in the model problems of eqs. (27) to (30).

### The exercises

The table has the exercises 1 to 30 of Section 1.2.6, which belong to the material of this file. The exercises 31 to 68 are in the second file, together with the equations they use. The kind is the class of spec 06.3 that C1 proposes.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.2.6-1 | 00 | | K3 | not yet stated | X1, 1.2.6-1 |
| 1.2.6-2 | 00 | | K3 | not yet stated | X1, 1.2.6-2 |
| 1.2.6-3 | 00 | | K3 | not yet stated | X1, 1.2.6-3 |
| 1.2.6-4 | 10 | | K3 | not yet stated | X1, 1.2.6-4 |
| 1.2.6-5 | 05 | ▶ | informal | not yet stated | X1, 1.2.6-5 |
| 1.2.6-6 | 10 | ▶ | K3 | not yet stated | X1, 1.2.6-6 |
| 1.2.6-7 | 12 | | K2 | not yet stated | X1, 1.2.6-7 |
| 1.2.6-8 | 00 | | informal | not yet stated | X1, 1.2.6-8 |
| 1.2.6-9 | 01 | | K3 | not yet stated | X1, 1.2.6-9 |
| 1.2.6-10 | 25 | ▶ M | K1 | not yet stated | X1, 1.2.6-10 |
| 1.2.6-11 | 20 | ▶ M | K1 | not yet stated | X1, 1.2.6-11 |
| 1.2.6-12 | 22 | M | K2 | not yet stated | X1, 1.2.6-12 |
| 1.2.6-13 | 13 | M | K1 | not yet stated | X1, 1.2.6-13 |
| 1.2.6-14 | 21 | M | K3 | not yet stated | X1, 1.2.6-14 |
| 1.2.6-15 | 15 | M | K1 | not yet stated | X1, 1.2.6-15 |
| 1.2.6-16 | 15 | M | K1 | not yet stated | X1, 1.2.6-16 |
| 1.2.6-17 | 18 | ▶ M | K1 | not yet stated | X1, 1.2.6-17 |
| 1.2.6-18 | 15 | M | K1 | not yet stated | X1, 1.2.6-18 |
| 1.2.6-19 | 18 | M | K1 | not yet stated | X1, 1.2.6-19 |
| 1.2.6-20 | 20 | M | K1 | not yet stated | X1, 1.2.6-20 |
| 1.2.6-21 | 05 | ▶ M | informal | not yet stated | X1, 1.2.6-21 |
| 1.2.6-22 | 20 | M | K1 | not yet stated | X1, 1.2.6-22 |
| 1.2.6-23 | 13 | M | K1 | not yet stated | X1, 1.2.6-23 |
| 1.2.6-24 | 15 | M | informal | not yet stated | X1, 1.2.6-24 |
| 1.2.6-25 | 30 | HM | K1 | not yet stated | X1, 1.2.6-25 |
| 1.2.6-26 | 25 | HM | K1 | not yet stated | X1, 1.2.6-26 |
| 1.2.6-27 | 21 | HM | K1 | not yet stated | X1, 1.2.6-27 |
| 1.2.6-28 | 25 | M | K1 | not yet stated | X1, 1.2.6-28 |
| 1.2.6-29 | 20 | M | K1 | not yet stated | X1, 1.2.6-29 |
| 1.2.6-30 | 24 | ▶ M | K1 | not yet stated | X1, 1.2.6-30 |

The order to do them: start with 1.2.6-1 to 4, 6, 8 and 9, which are counts and the edge values of the triangle, and 1.2.6-5 and 7 for its shape. Exercises 1.2.6-10, 11 and 12 are the facts about divisibility by a prime, with Kummer's carry rule in 1.2.6-11. Exercises 1.2.6-13, 14, 15, 16 and 19 are the sums and the binomial theorem of eqs. (10) to (13), (18) and (23). Exercises 1.2.6-17, 18, 20 and 21 belong to Vandermonde's family, eqs. (21) to (25), and 1.2.6-29 links the polynomial rule (34) of the second file to exercise 1.2.3-33. The group 1.2.6-22, 23, 24, 25, 26, 27 and 28 is about Rothe's convolution and its generating functions: 22 to 24 are the proof sketched in the book and written out above, and 25 to 27 are the proof from the series $\sum_kA_k(r,t)z^k$. Exercise 1.2.6-30 asks for the better way to solve Example 3, with (26) in place of the (28) route.

### Lean

The Lean repository tamnd/taocp-lean at main (commit b48ef97) has the file `TAOCP/V1/S1_2_6.lean`. It states eqs. (3) to (15) and (17) to (21) as `TAOCP.S1_2_6.eq3` to `TAOCP.S1_2_6.eq21`, over a field of characteristic zero, with natural numbers where the book needs them. Four of them are weaker than the book, and their Node lines say "partial". Eq. (12) states the closed form of the sum of squares only. Eq. (15) is the case of a natural exponent. Eqs. (18) and (21) take a natural $n$. It has the definition `TAOCP.binom` for eq. (3), over a field and with an integer lower index, and the lemmas `TAOCP.binom_natCast_right`, `TAOCP.binom_of_neg`, `TAOCP.binom_zero_right` (the first value of eq. (4)), `TAOCP.binom_natCast`, `TAOCP.binom_eq_ringChoose` and `TAOCP.binom_eq_fallingPow_div`. The Stirling numbers of the second file are there too. Every other Node line of this file that has no Lean name says "not yet stated". The Mathlib names the statements use are listed here, each found in the source of Mathlib.

- The coefficient: `Nat.choose`, with `Nat.choose_eq_factorial_div_factorial`, `Nat.choose_symm`, `Nat.choose_succ_succ` and `Nat.choose_eq_descFactorial_div_factorial`. The set of the combinations is `Finset.powersetCard`, with `Finset.card_powersetCard`.
- The sums: `Nat.sum_range_add_choose` (eq. (10)) and `Nat.sum_Icc_choose` (eq. (11)).
- The binomial theorem: `add_pow` for natural exponents, and `binomialSeries` for the generalized series of eq. (15).
- The extension to a general upper index: `Ring.choose`, with `Ring.choose_neg` for eq. (17).
- The alternating sum of eq. (18): `Int.alternating_sum_range_choose_eq_choose`.
- Vandermonde's convolution, eq. (21): `Nat.add_choose_eq`.

Rothe's convolution (26) and its consequences (27) to (30) have no counterpart in Mathlib. The project will state them for `Ring.choose` over a field of characteristic zero, and the proof above, an induction on $n$ with a base value found by the negation formula, is the route to follow.

### Notes and history

Pascal's treatise on the arithmetical triangle, written in the 1650s and printed in 1665, made the triangle famous in Europe, but it is much older. The Chinese mathematician Chu Shih-Chieh drew it in 1303 in a book that already presents the triangle as an old tool, and Yang Hui showed it in 1261, quoting an earlier source. In India Halayudha gave the triangle as a commentary on a rule for the number of metres in the tenth century, and Mahavira (about 850) and Bhaskara (1150) have rules for the number of combinations. The symbol $\binom{n}{k}$ is from Andreas von Ettingshausen (1826).

Newton described the binomial series for an arbitrary exponent in letters of 1676, and Gauss studied the convergence of such series in 1812. Niels Henrik Abel proved his extension of the theorem in 1826, which is eq. (16). The convolution (21) was published by Alexandre Vandermonde in 1772. It is often named after him alone, but the book points out that Chu Shih-Chieh had it in 1303.

Heinrich August Rothe published (26) and (30) in 1793 in the book on the reversion of series. The history of these identities, which are rediscovered often, and their generalizations are collected in the paper of H. W. Gould and J. Kaucky in the Journal of Combinatorial Theory, volume 1 (1966). The identity (28) and the technique of Examples 2 and 3 show the advice of the book: complicate the sum on purpose when this lets a known identity apply.

The project has no errata of Section 1.2.6 to report for the first thirty equations.
