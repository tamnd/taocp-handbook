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

How many ways are there to choose $k$ objects out of $n$ when the order of the chosen objects does not matter? The answer, the binomial coefficient $\binom{n}{k}$, turns up in almost every analysis of an algorithm, usually inside a sum that has to be brought to closed form, so what a student needs is less the definition than skill in handling it. That skill rests on a small stock of rules. Once the upper index is allowed to be any real number $r$, the coefficient $\binom{r}{k}$ becomes a polynomial in $r$, and identities found by counting subsets extend at once to all $r$. A few moves then do most of the work: taking a factor in or out of a coefficient, splitting a coefficient by the addition formula, reflecting an index by symmetry or negation, and splitting a coefficient $\binom{r+s}{n}$ into a sum of products by Vandermonde's convolution. With these in hand, the sums along the lines of Pascal's triangle telescope, the binomial theorem follows by induction, and sums that look hopeless, such as those of the model problems at the end, fall to a short chain of the same moves. The most general convolution of the section, Rothe's, lets the upper indices drift with the running index and still has a closed form. The reader needs the factorial and the falling power of Section 1.2.5, the sums of Section 1.2.3 and induction from Section 1.2.1.

### The ideas

Everything starts with overcounting. The number of ordered choices of $k$ objects out of $n$ is the falling power $n(n-1)\cdots(n-k+1)$ of Section 1.2.5, and each unordered choice appears in exactly $k!$ of the ordered ones, so the number of unordered choices is the quotient of the two. To count a larger set and divide by a known multiplicity is a trick that returns in many of the identities below.

The quotient makes sense for any real $r$ in the place of $n$, and then something useful happens: for a fixed integer $k\ge0$ the coefficient $\binom{r}{k}$ is a polynomial in $r$. Two polynomials of degree at most $d$ that agree at $d+1$ values are equal, so an identity proved for all positive integers $r$ holds for all real $r$, provided that both sides are polynomials in $r$ when the other indices are fixed integers. This is how the section passes from counting, where $r$ is a natural number, to real $r$, and it is used at every such step below.

The identities themselves are built from a few moves. The addition formula (9) splits one coefficient into two. The convolution (21) splits a coefficient $\binom{r+s}{n}$ into a sum of products, and the product rule (20) gathers an index that occurs twice into a single place. Almost every identity of the section is a chain of these three, helped by the symmetry (6) and the negation (17), which turn an upper index into a lower one and back. The sums along a diagonal and down a column need only the addition formula: apply it again and again, and the terms telescope. That gives (10) and (11), and with the negation (17) it gives (18).

The model problems teach a more surprising habit. When a sum has no direct reduction, as in the third problem, make it harder on purpose: replace a coefficient by a sum of simpler ones, exchange the order of the double sum, and let a known identity evaluate the inner sum. The proof of (29) shows where the ranges of the indices decide whether the exchange is legal.

Three tools from outside the triangle help with the identities that the moves alone do not reach. A finite difference turns an alternating sum $\sum_k\binom{r}{k}(-1)^{r-k}f(k)$ into $\Delta^rf(0)$, and the $r$th difference of a polynomial of degree less than $r$ is zero; this proves (23), Abel's formula (16) and the key step of Rothe's convolution (26). A power series turns a convolution into a product, which proves (24). And a differential equation proves the binomial series (15) for a real exponent, where no induction on $r$ is available. Throughout, the hypotheses on the indices matter: an identity proved for natural numbers extends only to the variables in which both sides are polynomials, and several statements below fail as soon as one hypothesis is dropped, as the examples show.

### Definitions, results and proofs

Start with the object itself, in the case where it counts something.

**Example C1.1.2.6.1 (the ten choices of three letters from five, TAOCP eq. 1.2.6(1)).** The combinations of the five letters $a, b, c, d, e$ taken three at a time are $abc, abd, abe, acd, ace, ade, bcd, bce, bde, cde$.

Node: TAA0HS0JNT · Lean: not yet stated

A combination records which letters were chosen and not their order, so $abc$ and $cab$ are the same combination. The ten rows above are listed in alphabetical order, by first letter, then second, then third. The first letter is $a$ in six rows, $b$ in three and $c$ in one, and $6 + 3 + 1 = 10$. Another way to sort the rows is by whether they contain $e$: six of them do ($abe, ace, ade, bce, bde, cde$) and the four that do not are the combinations of $a, b, c, d$ taken three at a time, which is exactly the splitting that the addition formula (9) will describe: $\binom{5}{3} = \binom{4}{3} + \binom{4}{2} = 4 + 6$.

*Proof.* The list is complete and has no repeat. A combination of three of the five letters, written in alphabetical order, is a word $xyz$ with $x < y < z$, and each such word appears once, since the list runs through the words in lexicographic order. Counting by the first letter gives $\binom{4}{2} + \binom{3}{2} + \binom{2}{2} = 6 + 3 + 1 = 10$. $\square$

The list suggests a formula for its length. The next theorem gets it by counting ordered choices twice.

**Theorem C1.1.2.6.2 (the number of $k$-combinations, TAOCP eq. 1.2.6(2)).** For integers $n \ge k \ge 0$, the number of $k$-element subsets of an $n$-element set is
$$\binom{n}{k} = \frac{n(n-1)\cdots(n-k+1)}{k(k-1)\cdots 1}.$$

Node: TAGVB6EYV8 · Lean: not yet stated

The symbol is introduced by this count, and the quotient of products is then the formula that will be extended to real upper indices. The numerator is the falling power $n^{\underline{k}}$ of eq. 1.2.5(2), the number of $k$-permutations of the $n$ objects, and the denominator is $k!$. For $n = 6$ and $k = 4$ the quotient is $\frac{6 \cdot 5 \cdot 4 \cdot 3}{4 \cdot 3 \cdot 2 \cdot 1} = \frac{360}{24} = 15$. Among the four-letter words in increasing order on the alphabet $a$ to $f$, the first is $abcd$ and the last is $cdef$, and there are $15$ of them in all.

*Proof.* The idea is to count the $k$-permutations, the ordered rows of $k$ different objects, in two ways. Let $c$ be the number of $k$-element subsets. By eq. 1.2.5(2) there are $n(n-1)\cdots(n-k+1)$ rows. On the other hand, a row is made by choosing its set of $k$ objects, in $c$ ways, and then ordering that set, in $k!$ ways by eq. 1.2.5(2) with $n = k$. Different choices of the set or of the order give different rows, so there are $c \cdot k!$ rows. Hence $c \cdot k! = n(n-1)\cdots(n-k+1)$, and division by $k! = k(k-1)\cdots 1$ gives the formula. $\square$

Nothing in the quotient requires $n$ to be a natural number, and the next definition drops that requirement.

**Definition C1.1.2.6.3 (the binomial coefficient for a real upper index, TAOCP eq. 1.2.6(3)).** For every real number $r$ and every integer $k$,
$$\binom{r}{k} = \frac{r(r-1)\cdots(r-k+1)}{k(k-1)\cdots 1} = \frac{r^{\underline{k}}}{k!} = \prod_{j=1}^{k}\frac{r+1-j}{j} \quad (k \ge 0), \qquad \binom{r}{k} = 0 \quad (k < 0).$$

Node: TAR88GD350 · Lean: `TAOCP.binom`, `TAOCP.S1_2_6.eq3`, `TAOCP.S1_2_6.eq3_neg`

The quotient (2) only multiplies and divides by non-zero integers, so it is meaningful for every real $r$: the upper index may be negative, fractional or irrational, while the lower index stays an integer. For fixed $k \ge 0$ the value is a polynomial in $r$ of degree $k$ with leading coefficient $1/k!$, which is why identities between coefficients can be checked at natural numbers and then extended. The convention of zero for negative $k$ lets sums run over all integers without stating limits, and for $k = 0$ the empty product gives $1$.

The definition gives, for $r = 5/2$ and $k = 3$, $\frac{(5/2)(3/2)(1/2)}{6} = \frac{15/8}{6} = \frac{5}{16}$. With $r = -1/2$ it gives $\frac{(-1/2)(-3/2)(-5/2)}{6} = -\frac{5}{16}$, and with $r = 1/2$ it gives $\frac{1}{16}$, so a negative or fractional upper index produces fractions and signs but nothing undefined. Two edge cases matter later. For $r = 7$ and $k = 9$ one factor is $7 - 7 = 0$, so the value is $0$, which agrees with the fact that a $7$-element set has no $9$-element subsets; and for $k = -2$ the value is $0$ by the rule.

*Proof.* The three product forms are the same number: $r^{\underline{k}} = r(r-1)\cdots(r-k+1)$ by eq. 1.2.5(18), and $\prod_{j=1}^{k}(r+1-j)/j$ is the same quotient written factor by factor. For $r = n \ge k$ the value is (2). For $r = n < k$ the numerator contains the factor $n - n = 0$, and the value $0$ is the number of $k$-element subsets of a smaller set. $\square$

The first three columns of the triangle are worth having in closed form.

**Theorem C1.1.2.6.4 (the values for lower index 0, 1 and 2, TAOCP eq. 1.2.6(4)).** For every real $r$,
$$\binom{r}{0} = 1, \qquad \binom{r}{1} = r, \qquad \binom{r}{2} = \frac{r(r-1)}{2}.$$

Node: TARSX7SBQQ · Lean: `TAOCP.S1_2_6.eq4`

These are the definition (3) read at $k = 0, 1, 2$: the empty product, then the numerator $r$ over $1$, then $r(r-1)$ over $2 \cdot 1$. For $r = 10$ the three values are $1$, $10$ and $\frac{10 \cdot 9}{2} = 45$. For $r = 1/2$ they are $1$, $\frac12$ and $\frac{(1/2)(-1/2)}{2} = -\frac18$, and for $r = -3$ they are $1$, $-3$ and $\frac{(-3)(-4)}{2} = 6$.

*Proof.* In (3) with $k = 0$ the product has no factor, so the value is $1$. With $k = 1$ it has the single factor $(r + 1 - 1)/1 = r$. With $k = 2$ it has the two factors $r/1$ and $(r-1)/2$, and their product is $r(r-1)/2$. $\square$

For natural arguments there is a second form, in which the quotient of products becomes a quotient of factorials.

**Theorem C1.1.2.6.5 (the form with three factorials, TAOCP eq. 1.2.6(5)).** For integers $n \ge k \ge 0$,
$$\binom{n}{k} = \frac{n!}{k!\,(n-k)!}.$$

Node: TASM3DCEB1 · Lean: `TAOCP.S1_2_6.eq5`

This form lets one trade a quotient of factorials for a binomial coefficient and back. It needs natural $n$ and $k$ with $k \le n$, because the factorial of a negative integer, or a factorial with an index above the upper index, has no meaning here. For $n = 10$ and $k = 4$, $\frac{10!}{4!\,6!} = \frac{3628800}{24 \cdot 720} = 210$, and $\binom{10}{4} = \frac{10 \cdot 9 \cdot 8 \cdot 7}{24} = 210$ as well. For $n = k$ the formula reads $n!/(n!\,0!) = 1$, as it should.

*Proof.* Multiply the numerator and the denominator of (2) by $(n-k)! = (n-k)(n-k-1)\cdots 1$. The numerator becomes $n(n-1)\cdots(n-k+1) \cdot (n-k)(n-k-1)\cdots 1 = n!$, and the denominator becomes $k!\,(n-k)!$. $\square$

The three-factorial form is symmetric in $k$ and $n-k$, and that is the next result.

**Theorem C1.1.2.6.6 (the symmetry of the coefficients, TAOCP eq. 1.2.6(6)).** For an integer $n \ge 0$ and every integer $k$,
$$\binom{n}{k} = \binom{n}{n-k}.$$

Node: TA7P7ECNEB · Lean: `TAOCP.S1_2_6.eq6`

In Pascal's triangle each row reads the same from left to right as from right to left; for $n = 5$ the row is $1, 5, 10, 10, 5, 1$, and for $n = 12$ one has $\binom{12}{5} = \binom{12}{7} = 792$. The statement holds for all integers $k$: when $k < 0$ or $k > n$ both sides are $0$, because one of $k$ and $n - k$ is negative, and so for $k = -2$ or $k = 14$ both $\binom{12}{k}$ and $\binom{12}{12-k}$ vanish. The hypothesis that $n$ is a non-negative integer cannot be dropped: for $n = -1$ the value $\binom{-1}{1} = -1$ differs from $\binom{-1}{-2} = 0$.

*Proof.* If $0 \le k \le n$, then (5) gives $\binom{n}{k} = \frac{n!}{k!\,(n-k)!}$, and the same formula with $k$ replaced by $n - k$ gives the same fraction with the two factorials of the denominator exchanged. If $k < 0$ or $k > n$, then $k < 0$ or $n - k < 0$. The coefficient $\binom{n}{k}$ is $0$ for $k < 0$ by definition, and for $k > n$ because the numerator of (3) contains the factor $n - n = 0$; the coefficient $\binom{n}{n-k}$ vanishes by the same two reasons with the roles exchanged. $\square$

Symmetry works for natural upper indices only. The next two rules hold for every real $r$, and they are what lets a loose factor in a sum be absorbed into a coefficient.

**Theorem C1.1.2.6.7 (moving a factor in and out, when $k \ne 0$, TAOCP eq. 1.2.6(7)).** For every real $r$ and every integer $k \ne 0$,
$$\binom{r}{k} = \frac{r}{k}\binom{r-1}{k-1}.$$

Node: TAPSHK05AG · Lean: `TAOCP.S1_2_6.eq7`

The identity pulls the factor $r$ out of the numerator and lowers both indices. It is used most in two equivalent forms: $k\binom{r}{k} = r\binom{r-1}{k-1}$, valid for all integers $k$, and $\frac{1}{r}\binom{r}{k} = \frac{1}{k}\binom{r-1}{k-1}$, valid whenever no division by zero occurs. Either lets a stray factor $k$ or $r$ disappear into a coefficient. Numerically, $\binom{10}{4} = \frac{10}{4}\binom{9}{3} = \frac{10}{4} \cdot 84 = 210$, and $4\binom{10}{4} = 840 = 10 \cdot 84 = 10\binom{9}{3}$. The rule holds for fractional $r$ too: $\binom{1/2}{3} = \frac{1/2}{3}\binom{-1/2}{2} = \frac{1}{6} \cdot \frac{3}{8} = \frac{1}{16}$.

*Proof.* Take $k \ge 1$. Then $\binom{r}{k} = \frac{r(r-1)\cdots(r-k+1)}{k!}$, and the numerator is $r$ times $(r-1)(r-2)\cdots((r-1)-(k-1)+1)$, which is the numerator of $\binom{r-1}{k-1}$. Also $k! = k\,(k-1)!$. Dividing out gives $\binom{r}{k} = \frac{r}{k} \cdot \frac{(r-1)^{\underline{k-1}}}{(k-1)!}$. For $k < 0$ both sides are $0$, since $k - 1 < 0$ too. The form $k\binom{r}{k} = r\binom{r-1}{k-1}$ holds also for $k = 0$, as both sides are $0$, and for $k < 0$ in the same way. $\square$

**Theorem C1.1.2.6.8 (moving a factor in and out, when $k \ne r$, TAOCP eq. 1.2.6(8)).** For every real $r$ and every integer $k \ne r$,
$$\binom{r}{k} = \frac{r}{r-k}\binom{r-1}{k}.$$

Node: TAH0TQCS7T · Lean: `TAOCP.S1_2_6.eq8`

Where (7) lowers both indices, this rule lowers only the upper one. It is the same statement as $(r-k)\binom{r}{k} = r\binom{r-1}{k}$, which needs no condition on $k$ and $r$. The book derives it from the symmetry (6) and (7) for a positive integer $r$ different from $k$, and then extends it to all real $r$ because both sides of $r\binom{r-1}{k} = (r-k)\binom{r}{k}$ are polynomials in $r$; the proof here compares the two numerators directly. For $r = 10$ and $k = 4$, $\binom{10}{4} = \frac{10}{6}\binom{9}{4} = \frac{10}{6} \cdot 126 = 210$, and for $r = 5/2$ and $k = 2$, $\binom{5/2}{2} = \frac{15}{8}$ while $\frac{5/2}{1/2}\binom{3/2}{2} = 5 \cdot \frac{3}{8} = \frac{15}{8}$.

*Proof.* The claim is $(r - k)\binom{r}{k} = r\binom{r-1}{k}$ for all real $r$ and integers $k$. For $k < 0$ both sides are $0$. For $k \ge 0$ the left side is $\frac{r(r-1)\cdots(r-k+1)(r-k)}{k!}$ and the right side is $r\,\frac{(r-1)(r-2)\cdots(r-k)}{k!}$. The two numerators consist of the same $k + 1$ factors $r, r-1, \ldots, r-k$. If $k \ne r$, division by $r - k$ gives (8). $\square$

Rules (7) and (8), added, give the recurrence that builds the triangle.

**Theorem C1.1.2.6.9 (the addition formula, TAOCP eq. 1.2.6(9)).** For every real $r$ and every integer $k$,
$$\binom{r}{k} = \binom{r-1}{k} + \binom{r-1}{k-1}.$$

Node: TA32KRG1YP · Lean: `TAOCP.S1_2_6.eq9`

In Pascal's triangle each entry is the sum of the entry above it and the entry above and to the left. Because the identity holds for real $r$ and all integers $k$, the triangle can be continued upward through negative rows. For $r = 10$ and $k = 4$, $\binom{10}{4} = \binom{9}{4} + \binom{9}{3} = 126 + 84 = 210$. For $r = 5/2$ and $k = 2$, $\binom{3/2}{2} + \binom{3/2}{1} = \frac{3}{8} + \frac{3}{2} = \frac{15}{8} = \binom{5/2}{2}$. At $r = 0$ and $k = 3$ the formula reads $\binom{-1}{3} + \binom{-1}{2} = -1 + 1 = 0 = \binom{0}{3}$, which is the first step into a negative row.

*Proof.* For $k \le 0$ check directly: if $k < 0$ all three terms are $0$, and if $k = 0$ the terms are $1$, $1$ and $0$. Take $k \ge 1$ and $r \ne 0$. By (8) and (7), $r\binom{r-1}{k} = (r-k)\binom{r}{k}$ and $r\binom{r-1}{k-1} = k\binom{r}{k}$. Adding gives $r\left(\binom{r-1}{k} + \binom{r-1}{k-1}\right) = r\binom{r}{k}$, and division by $r$ gives (9). For $r = 0$ use a polynomial argument: both sides of (9) are polynomials in $r$ for fixed $k$, and they agree at all $r \ne 0$, which are infinitely many values, so they agree at $r = 0$ as well. $\square$

Applying (9) repeatedly to its own right-hand side gives sums with a closed form, first along a diagonal.

**Theorem C1.1.2.6.10 (a sum along a diagonal, TAOCP eq. 1.2.6(10)).** For every real $r$ and every integer $n \ge 0$,
$$\sum_{k=0}^{n}\binom{r+k}{k} = \binom{r}{0} + \binom{r+1}{1} + \cdots + \binom{r+n}{n} = \binom{r+n+1}{n}.$$

Node: TAVXNSS0N6 · Lean: `TAOCP.S1_2_6.eq10`

The terms lie on a diagonal of Pascal's triangle, each one step down and one step to the right of the one before, and the sum is the entry just below the last term and to the right of it. This general real $r$ is needed in the proof of (18) below. For $r = 3$ and $n = 4$: $\binom{3}{0} + \binom{4}{1} + \binom{5}{2} + \binom{6}{3} + \binom{7}{4} = 1 + 4 + 10 + 20 + 35 = 70 = \binom{8}{4}$.

*Proof.* Induct on $n$. For $n = 0$ both sides are $1$, as $\binom{r+1}{0} = 1$. If the formula holds for $n - 1$, then (9) with the upper index $r+n+1$ and $k = n$ gives
$$\sum_{k=0}^{n}\binom{r+k}{k} = \binom{r+n}{n-1} + \binom{r+n}{n} = \binom{r+n+1}{n}. \qquad \square$$

A column of the triangle sums just as well.

**Theorem C1.1.2.6.11 (a sum down a column, TAOCP eq. 1.2.6(11)).** For integers $m \ge 0$ and $n \ge 0$,
$$\sum_{k=0}^{n}\binom{k}{m} = \binom{0}{m} + \binom{1}{m} + \cdots + \binom{n}{m} = \binom{n+1}{m+1}.$$

Node: TA9Y0JGGN3 · Lean: `TAOCP.S1_2_6.eq11`

The terms lie in one column, and the sum is the entry one step down and one step to the right of the last. For $m = 1$ it is the sum of an arithmetic progression, $0 + 1 + \cdots + n = \binom{n+1}{2}$. Terms with $k < m$ are zero, so it makes no difference whether the sum starts at $k = 0$ or at $k = m$. The book also derives it from (10) with two uses of the symmetry (6); the induction below is shorter. For $m = 2$ and $n = 6$: $\binom{0}{2} + \binom{1}{2} + \cdots + \binom{6}{2} = 0 + 0 + 1 + 3 + 6 + 10 + 15 = 35 = \binom{7}{3}$.

*Proof.* Induct on $n$. For $n = 0$ the left side is $\binom{0}{m}$ and the right side is $\binom{1}{m+1}$; for $m = 0$ both are $1$, and for $m > 0$ both are $0$. For the step, the hypothesis gives $\sum_{k=0}^{n-1}\binom{k}{m} = \binom{n}{m+1}$, and then (9) with $r = n + 1$ and $k = m + 1$ gives
$$\sum_{k=0}^{n}\binom{k}{m} = \binom{n}{m+1} + \binom{n}{m} = \binom{n+1}{m+1}. \qquad \square$$

Column sums are what make polynomial sums easy, as the next example shows for the squares.

**Example C1.1.2.6.12 (the sum of squares by (11), TAOCP eq. 1.2.6(12)).** For every integer $n \ge 0$,
$$1^2 + 2^2 + \cdots + n^2 = 2\binom{n+1}{3} + \binom{n+1}{2} = \frac{n(n+1)(2n+1)}{6}.$$

Node: TAVKZESWFB · Lean: `TAOCP.S1_2_6.eq12` (partial)

The method is to write the summand as a combination of binomial coefficients with the index $k$ in the upper place, and then to apply (11) to each term. Here $k^2 = 2\binom{k}{2} + \binom{k}{1}$. The method works for every polynomial in $k$, because the polynomials $\binom{k}{0}, \binom{k}{1}, \ldots, \binom{k}{m}$ have degrees $0, 1, \ldots, m$ and so form a basis of the polynomials of degree at most $m$. For $n = 10$ the first form gives $2\binom{11}{3} + \binom{11}{2} = 2 \cdot 165 + 55 = 385$, the direct sum $1 + 4 + 9 + \cdots + 100$ is $385$, and so is $\frac{10 \cdot 11 \cdot 21}{6}$.

*Proof.* Since $\binom{k}{2} = \frac{k(k-1)}{2}$, one gets $2\binom{k}{2} + \binom{k}{1} = k(k-1) + k = k^2$. Sum over $k$ from $0$ to $n$ and apply (11) with $m = 2$ and $m = 1$: $\sum_{k=0}^{n}k^2 = 2\binom{n+1}{3} + \binom{n+1}{2} = \frac{(n+1)n(n-1)}{3} + \frac{(n+1)n}{2} = \frac{(n+1)n(2(n-1) + 3)}{6} = \frac{n(n+1)(2n+1)}{6}$. $\square$

The most famous use of the coefficients explains their name.

**Theorem C1.1.2.6.13 (the binomial theorem, TAOCP eq. 1.2.6(13)).** For an integer $r \ge 0$ and any numbers $x$ and $y$,
$$(x+y)^r = \sum_k \binom{r}{k}x^k y^{r-k}.$$

Node: TAER5MY5KP · Lean: `TAOCP.S1_2_6.eq13`

The sum runs over all integers $k$; the terms with $k < 0$ or $k > r$ are zero, so it is the same as $\sum_{k=0}^{r}$. The book prefers the form without limits because manipulations of sums are simpler when the index ranges over all integers. The numbers $x$ and $y$ may be elements of any commutative ring. With $x = 2$, $y = 3$ and $r = 5$ the terms are $243, 810, 1080, 720, 240, 32$, and they add up to $3125 = 5^5$.

*Proof.* Induct on $r$; the idea is that multiplying by $x+y$ splits each term in two, and the addition formula puts the pieces back together. For $r = 0$ both sides are $1$, with $x^0y^0 = 1$ as in (14). Suppose the formula holds for $r - 1$ with $r \ge 1$. Then $(x+y)^r = (x+y)\sum_k\binom{r-1}{k}x^ky^{r-1-k} = \sum_k\binom{r-1}{k}x^{k+1}y^{r-1-k} + \sum_k\binom{r-1}{k}x^ky^{r-k}$. Replacing $k$ by $k - 1$ in the first sum turns it into $\sum_k\binom{r-1}{k-1}x^ky^{r-k}$. The two sums combine to $\sum_k\left(\binom{r-1}{k-1} + \binom{r-1}{k}\right)x^ky^{r-k}$, and (9) turns the bracket into $\binom{r}{k}$. $\square$

The proof just given used $x^0y^0 = 1$ even for $x = 0$ or $y = 0$, so one convention has to be fixed.

**Definition C1.1.2.6.14 (the convention $0^0 = 1$, TAOCP eq. 1.2.6(14)).** The symbol $0^0$ means $1$.

Node: TAH396BRK7 · Lean: `TAOCP.S1_2_6.eq14`

Without the convention (13) fails at $x = 0$ or $y = 0$. With $y = 0$ the left side is $x^r$, and the sum has the single term $k = r$, namely $\binom{r}{r}x^r0^0$. The same convention makes $x^0 = 1$ for all $x$, and makes a polynomial $\sum_k a_kx^k$ equal to $a_0$ at $x = 0$. Mathematical software follows it too, so that $0^0$ evaluates to $1$. For real functions the limit of $x^y$ at $(0,0)$ does not exist, so the convention is a choice made for algebra, not a result of analysis. As a test, put $r = 0$ and $x = y = 0$ in (13): the left side is $(0+0)^0$ and the right side is $\binom{0}{0}0^00^0$, and both are $1$ exactly when $0^0 = 1$.

*Proof.* A definition has no proof, but the choice is forced. Suppose that $(x+y)^r = \sum_k\binom{r}{k}x^ky^{r-k}$ holds for all numbers with some value $c$ for $0^0$. Set $x = 1$, $y = 0$ and $r = 1$: the left side is $1$, and the right side is $\binom{1}{0}1^00^1 + \binom{1}{1}1^10^0 = c$. Hence $c = 1$. $\square$

For a real exponent the sum no longer ends, and the question becomes when it converges.

**Theorem C1.1.2.6.15 (the binomial theorem with one variable, TAOCP eq. 1.2.6(15)).** For every real $r$ and every real $x$ with $|x| < 1$, and also for every integer $r \ge 0$ and every $x$,
$$\sum_k\binom{r}{k}x^k = (1+x)^r.$$

Node: TA8N294CZG · Lean: `TAOCP.S1_2_6.eq15` (partial), `binomialSeries`, from Mathlib

This is (13) with $y = 1$, but for a non-integer $r$ no coefficient $\binom{r}{k}$ with $k \ge 0$ vanishes, so the sum is an infinite series and the question of convergence is real. It converges for $|x| < 1$; at $x = \pm1$ it converges for some $r$ and not for others. Take $r = -2$ and $x = 1/2$ to see the series at work. Then $\binom{-2}{k} = (-1)^k(k+1)$ by (17) below, and the series is $\sum_k(-1)^k(k+1)2^{-k} = 1 - 1 + \frac{3}{4} - \frac{4}{8} + \cdots$, which converges to $\left(1 + \frac{1}{2}\right)^{-2} = \frac{4}{9}$. The terms alternate in sign and do not grow in size, so the error after $K$ terms is at most the next term, $(K+1)2^{-K}$, and sixty terms give $4/9$ to sixteen digits.

*Proof.* For an integer $r \ge 0$ this is (13). For other $r$ the idea is that $f(x) = \sum_{k \ge 0}\binom{r}{k}x^k$ satisfies the differential equation $(1+x)f' = rf$, which $(1+x)^r$ also satisfies, with the same value $1$ at $x = 0$. The ratio $\binom{r}{k+1}\big/\binom{r}{k} = \frac{r-k}{k+1}$ has absolute value tending to $1$, so by the ratio test the series converges for $|x| < 1$ and may be differentiated termwise. From the definition (3), $(k+1)\binom{r}{k+1} = \frac{r^{\underline{k+1}}}{k!} = (r-k)\binom{r}{k}$, so $(k+1)\binom{r}{k+1} + k\binom{r}{k} = r\binom{r}{k}$. Then
$$(1+x)f'(x) = \sum_k(k+1)\binom{r}{k+1}x^k + \sum_k k\binom{r}{k}x^k = \sum_k r\binom{r}{k}x^k = r f(x).$$
Let $g(x) = f(x)(1+x)^{-r}$ for $|x| < 1$. Then $g'(x) = (1+x)^{-r-1}\bigl((1+x)f'(x) - rf(x)\bigr) = 0$, so $g$ is constant on the interval, and $g(0) = f(0) = 1$. Hence $f(x) = (1+x)^r$. $\square$

Abel found a form of the theorem in which the exponents of the two factors shift with $k$.

**Theorem C1.1.2.6.16 (Abel's form of the binomial theorem, TAOCP eq. 1.2.6(16)).** For an integer $n \ge 0$ and numbers $x \ne 0$, $y$ and $z$,
$$(x+y)^n = \sum_k\binom{n}{k}x\,(x-kz)^{k-1}(y+kz)^{n-k}.$$

Node: TAC6E39R6A · Lean: not yet stated

For $z = 0$ this is the binomial theorem (13), since $x\,x^{k-1} = x^k$; the surprise is that the third variable $z$ can be put in at all without changing the left side. The factor $x(x-kz)^{k-1}$ at $k = 0$ is read as $1$, since $x\,x^{-1} = 1$. The identity is due to N. H. Abel, 1826. It is a statement about a natural exponent $n$: exercise 52 shows that the corresponding infinite sum for a negative $n$ can differ from $(x+y)^n$. To see the terms trade value among themselves, take $n = 3$, $x = 2$, $y = 1$, $z = 1$. The left side is $3^3 = 27$. The right side has the four terms $1 \cdot 1^3 = 1$ for $k = 0$, $3 \cdot 2 \cdot 1^0 \cdot 2^2 = 24$ for $k = 1$, $3 \cdot 2 \cdot 0^1 \cdot 3 = 0$ for $k = 2$, and $1 \cdot 2 \cdot (-1)^2 \cdot 4^0 = 2$ for $k = 3$, and $1 + 24 + 0 + 2 = 27$. The terms of (13) for the same $x$ and $y$ are $1, 6, 12, 8$, so the two expansions distribute the total quite differently and agree only in the sum. Nothing depends on integers: with $x = 1/2$, $y = 5/3$, $z = -2/7$ both sides are $(13/6)^3 = \frac{2197}{216}$.

*Proof.* The idea is to expand each factor $(y+kz)^{n-k}$ in powers of $w = x+y$, so that the right side becomes a polynomial in $w$ whose coefficients are alternating sums of a polynomial, and these vanish except for the top one. Write $y + kz = w - (x - kz)$. For each $k$ expand $(y+kz)^{n-k} = \sum_j\binom{n-k}{j}w^j\bigl(-(x-kz)\bigr)^{n-k-j}$ by (13). Then the right side of (16) is
$$\sum_{j}w^j\sum_k\binom{n}{k}\binom{n-k}{j}\,x\,(x-kz)^{k-1}(-1)^{n-k-j}(x-kz)^{n-k-j}.$$
For $0 \le j, k$ with $j + k \le n$ both $\binom{n}{k}\binom{n-k}{j}$ and $\binom{n}{j}\binom{n-j}{k}$ equal $\frac{n!}{k!\,j!\,(n-k-j)!}$, and for $j + k > n$ both vanish, so the two products are equal; this is (20) written for three factorials. Put $N = n - j$. The inner sum becomes $\binom{n}{j}\,x\sum_k\binom{N}{k}(-1)^{N-k}(x-kz)^{N-1}$, since $(x-kz)^{k-1}(x-kz)^{N-k} = (x-kz)^{N-1}$. If $N \ge 1$, the function $k \mapsto (x-kz)^{N-1}$ is a polynomial in $k$ of degree less than $N$, and by (34) below the sum $\sum_k\binom{N}{k}(-1)^{N-k}p(k)$ is $0$ for a polynomial $p$ of degree less than $N$. If $N = 0$, that is $j = n$, the only term is $k = 0$, and $x\,(x-0)^{-1} = 1$. So the whole sum is $\binom{n}{n}w^n = (x+y)^n$. $\square$

Back to the ordinary coefficients, there is a second way to turn an upper index into a lower one, and it works for every real $r$.

**Theorem C1.1.2.6.17 (negation of the upper index, TAOCP eq. 1.2.6(17)).** For every real $r$ and every integer $k$,
$$\binom{r}{k} = (-1)^k\binom{k-r-1}{k}.$$

Node: TAZZRHBKEZ · Lean: `TAOCP.S1_2_6.eq17`

The rule turns a negative upper index into a positive one and the reverse, so facts about natural upper indices carry over to negative ones. For example $\binom{-3}{4} = \frac{(-3)(-4)(-5)(-6)}{24} = 15$, and on the other side $(-1)^4\binom{4+3-1}{4} = \binom{6}{4} = 15$. The special case $r = -1$ gives $\binom{-1}{k} = (-1)^k\binom{k}{k} = (-1)^k$ for all $k \ge 0$.

*Proof.* For $k < 0$ both sides are $0$. For $k \ge 0$ negate each of the $k$ factors in the numerator of $\binom{r}{k}$: $r(r-1)\cdots(r-k+1) = (-1)^k(-r)(-r+1)\cdots(-r+k-1)$. The product $(-r)(-r+1)\cdots(-r+k-1)$ is $(k-r-1)(k-r-2)\cdots(-r)$ in the opposite order, and this is the numerator of $\binom{k-r-1}{k}$. The denominators agree. $\square$

Combined with the diagonal sum, negation gives a sum that looks as if it should have no closed form.

**Theorem C1.1.2.6.18 (an alternating partial sum of a row, TAOCP eq. 1.2.6(18)).** For every real $r$ and every integer $n$,
$$\sum_{k \le n}\binom{r}{k}(-1)^k = (-1)^n\binom{r-1}{n}.$$

Node: TAZFT7NKQS · Lean: `TAOCP.S1_2_6.eq18` (partial)

The signs are what make the partial sum tractable: without them, a partial sum $\sum_{k \le n}\binom{m}{k}$ of a row has no closed form at all, as (36) in the next file explains, while with them the terms telescope after one negation. For $n < 0$ both sides are $0$. For $r = 7$ and $n = 3$: $1 - 7 + 21 - 35 = -20 = (-1)^3\binom{6}{3}$. For $r = 7$ and $n = 7$ the sum is the complete alternating row, and the formula gives $0 = \binom{6}{7}$, which is the familiar fact that the alternating sum of a row of Pascal's triangle vanishes. For $r = 1/2$ and $n = 2$: $1 - \frac{1}{2} - \frac{1}{8} = \frac{3}{8} = \binom{-1/2}{2}$.

*Proof.* The idea is to negate the upper index, which removes the signs and turns the row into a diagonal, and then to sum the diagonal by (10). By (17), $\binom{r}{k}(-1)^k = \binom{k-r-1}{k}$. Put $\rho = -r$, so that the sum is $\sum_{k \le n}\binom{\rho + k - 1}{k}$. For $n \ge 0$ this is the sum (10) with $r$ replaced by $\rho - 1$, which has the value $\binom{\rho-1+n+1}{n} = \binom{\rho + n}{n}$. Now apply (17) once more: $\binom{n-r}{n} = (-1)^n\binom{n-(n-r)-1}{n} = (-1)^n\binom{r-1}{n}$. For $n < 0$ every term and the right side are $0$. $\square$

When the upper index is a natural number, the negation takes a form that exchanges the roles of the two indices.

**Theorem C1.1.2.6.19 (negation of the upper index for an integer upper index, TAOCP eq. 1.2.6(19)).** For integers $n \ge 0$ and $m$,
$$\binom{n}{m} = (-1)^{n-m}\binom{-(m+1)}{n-m}.$$

Node: TA89F6D5F9 · Lean: `TAOCP.S1_2_6.eq19`

Here the upper index $n$ becomes the lower index $n - m$, and the new upper index $-(m+1)$ is negative and stays fixed when $m$ is fixed. So a sum in which $n$ runs over the upper index becomes a sum in which it runs over a lower index, where the convolution (21) can take hold; the book proves (24) and (25) this way, in exercise 20. For example $\binom{5}{2} = (-1)^3\binom{-3}{3} = -(-10) = 10$, where $\binom{-3}{3} = \frac{(-3)(-4)(-5)}{6} = -10$. For $m = 7$ and $n = 5$ both sides are $0$.

*Proof.* Apply (17) with $r = n$ and $k = n - m$: $\binom{n}{n-m} = (-1)^{n-m}\binom{n-m-n-1}{n-m} = (-1)^{n-m}\binom{-m-1}{n-m}$. By the symmetry (6), valid for $n \ge 0$ and all integers $m$, $\binom{n}{n-m} = \binom{n}{m}$. $\square$

The next identity turns a product of two coefficients that share an index into a product in which the index sits in one place only.

**Theorem C1.1.2.6.20 (the product of two coefficients with a shared index, TAOCP eq. 1.2.6(20)).** For every real $r$ and all integers $m$ and $k$,
$$\binom{r}{m}\binom{m}{k} = \binom{r}{k}\binom{r-k}{m-k}.$$

Node: TAJNS2M4G8 · Lean: `TAOCP.S1_2_6.eq20`

On the left the index $m$ stands in the lower place of the first coefficient and in the upper place of the second; the formula moves it to one place only. Both sides count the ways to choose $m$ objects out of $r$ and then $k$ of those $m$, and the right side makes the same selection by choosing the $k$ objects first and the other $m - k$ afterwards. The case $k = 1$ is (7). Numerically, $\binom{9}{5}\binom{5}{2} = 126 \cdot 10 = 1260$ and $\binom{9}{2}\binom{7}{3} = 36 \cdot 35 = 1260$. A real upper index behaves the same way: for $r = 7/3$, $m = 3$ and $k = 2$ the left side is $\binom{7/3}{3}\binom{3}{2} = \frac{14}{81}\cdot 3 = \frac{14}{27}$ and the right side is $\binom{7/3}{2}\binom{1/3}{1} = \frac{14}{9}\cdot\frac{1}{3} = \frac{14}{27}$.

*Proof.* The plan is to settle the trivial ranges of $m$ and $k$, prove the rest by factorials for natural $r \ge m$, and extend to real $r$ by the polynomial argument. First the cases where both sides vanish. If $k < 0$ or $k > m$ with $m \ge 0$, then on the left $\binom{m}{k} = 0$, and on the right $\binom{r}{k} = 0$ for $k < 0$ and $\binom{r-k}{m-k} = 0$ for $m - k < 0$. If $m < 0$, then $\binom{r}{m} = 0$, and the right side is $0$ too: for $k \ge 0$ the coefficient $\binom{r-k}{m-k}$ has a negative lower index, and for $k < 0$ the coefficient $\binom{r}{k}$ vanishes. Now take $0 \le k \le m$, and let $r$ first be an integer with $r \ge m$, so that (5) applies:
$$\binom{r}{m}\binom{m}{k} = \frac{r!}{m!\,(r-m)!}\cdot\frac{m!}{k!\,(m-k)!} = \frac{r!}{k!\,(r-m)!\,(m-k)!} = \frac{r!}{k!\,(r-k)!}\cdot\frac{(r-k)!}{(m-k)!\,(r-m)!} = \binom{r}{k}\binom{r-k}{m-k}.$$
For fixed $m$ and $k$ both sides are polynomials in $r$ of degree $m$, and they agree at $r = m, m+1, m+2, \ldots$, so they agree for every real $r$. $\square$

The most useful consequence of these rules is the convolution that adds the upper indices.

**Theorem C1.1.2.6.21 (Vandermonde's convolution, TAOCP eq. 1.2.6(21)).** For all real $r$ and $s$ and every integer $n$,
$$\sum_k\binom{r}{k}\binom{s}{n-k} = \binom{r+s}{n}.$$

Node: TAK5XM05A4 · Lean: `TAOCP.S1_2_6.eq21` (partial)

Of all identities in the section this one is used most often. For natural $r$ and $s$ both sides count the $n$-element subsets of a set with $r$ red and $s$ blue elements, and the term for $k$ counts those subsets that contain $k$ red elements. The real upper indices are what make it so useful: the proof of (28) below applies it with the upper indices $-n-1$ and $n+1$, where no counting meaning is left. The proof counts first and then extends one upper index at a time by the polynomial argument; exercise 17 gives a second route, comparing coefficients in $(1+x)^{r+s} = (1+x)^r(1+x)^s$ by (15). For $r = 3$, $s = 4$ and $n = 3$: $\binom{3}{0}\binom{4}{3} + \binom{3}{1}\binom{4}{2} + \binom{3}{2}\binom{4}{1} + \binom{3}{3}\binom{4}{0} = 4 + 18 + 12 + 1 = 35 = \binom{7}{3}$. With real indices $r = 7/3$, $s = 5/2$ and $n = 4$ there is nothing left to count, yet the five products still add up to $\binom{29/6}{4} = \frac{124729}{31104}$.

*Proof.* If $n < 0$ both sides are $0$. For $n \ge 0$ the left side has only the terms $0 \le k \le n$. First take natural numbers $r$ and $s$, and a set of $r$ red and $s$ blue elements. Sort its $n$-element subsets by the number $k$ of red elements: there are $\binom{r}{k}\binom{s}{n-k}$ subsets with $k$ red elements, so the sum over $k$ is the number $\binom{r+s}{n}$ of all of them. Now fix a natural $s$ and $n$. Both sides are polynomials in $r$ of degree at most $n$, and they agree at $r = 0, 1, 2, \ldots$, so they are equal for all real $r$. Fix a real $r$ and a natural $n$. Both sides are now polynomials in $s$ of degree at most $n$, and they agree at $s = 0, 1, 2, \ldots$, hence for all real $s$. $\square$

Variants with shifted lower indices follow by reflecting one coefficient.

**Theorem C1.1.2.6.22 (a convolution with shifted lower indices, TAOCP eq. 1.2.6(22)).** For integers $m$, $n$ and $r \ge 0$ and every real $s$,
$$\sum_k\binom{r}{m+k}\binom{s}{n+k} = \binom{r+s}{r-m+n}.$$

Node: TAP8HSPY9S · Lean: not yet stated

The running index $k$ now appears in both lower places with a plus sign. Reflecting the first coefficient by (6) turns the sum into the convolution (21), and the symmetry is why $r$ must be a non-negative integer. For $r = 6$, $s = 7/5$, $m = 2$ and $n = 1$ the sum runs over the terms $k = -1, \ldots, 4$ of $\binom{6}{2+k}\binom{7/5}{1+k}$, and its value and the right side $\binom{37/5}{5}$ are both $\frac{498168}{15625}$. The identity has a useful companion with a loose factor: for an integer $r \ge 0$ and real $s$, $\sum_k\binom{r}{k}\binom{s}{k}(s-k) = s\binom{r+s-1}{r}$. For $r = 3$ and $s = 4$ the left side is $1 \cdot 1 \cdot 4 + 3 \cdot 4 \cdot 3 + 3 \cdot 6 \cdot 2 + 1 \cdot 4 \cdot 1 = 4 + 36 + 36 + 4 = 80$, and the right side is $4\binom{6}{3} = 80$.

*Proof.* By (6), $\binom{r}{m+k} = \binom{r}{r-m-k}$ for $r \ge 0$. Put $j = r - m - k$. The sum is $\sum_j\binom{r}{j}\binom{s}{n+r-m-j}$, and (21) with $n$ replaced by $r - m + n$ gives $\binom{r+s}{r-m+n}$. $\square$

*Proof of the companion.* By (8) in the form $(s-k)\binom{s}{k} = s\binom{s-1}{k}$, the sum is $s\sum_k\binom{r}{k}\binom{s-1}{k}$, and (22) with $m = n = 0$ and $s - 1$ in place of $s$ gives $s\binom{r+s-1}{r}$. $\square$

Differences of coefficients give a third family, in which the upper index moves with the sum.

**Theorem C1.1.2.6.23 (an alternating convolution with an upper index that moves, TAOCP eq. 1.2.6(23)).** For integers $n$ and $r \ge 0$ and every real $s$,
$$\sum_k\binom{r}{k}\binom{s+k}{n}(-1)^{r-k} = \binom{s}{n-r}.$$

Node: TA4BKSTGJG · Lean: not yet stated

This is a difference formula in disguise: the left side is the $r$th finite difference of the function $k \mapsto \binom{s+k}{n}$ at $k = 0$, and each difference lowers $n$ by one. The book proves it by induction in exercise 19. The case $s = 0$ is the inversion formula (33) of the next file. For $r = 2$, $s = 5$ and $n = 3$: $\binom{5}{3} - 2\binom{6}{3} + \binom{7}{3} = 10 - 40 + 35 = 5 = \binom{5}{1}$. For $r = 2$, $s = 3/2$ and $n = 3$: $\binom{3/2}{3} - 2\binom{5/2}{3} + \binom{7/2}{3} = -\frac{1}{16} - \frac{5}{8} + \frac{35}{16} = \frac{3}{2} = \binom{3/2}{1}$. For $n < r$ the right side has a negative lower index and is $0$.

*Proof.* The idea is to read the sum as a power of the difference operator. Let $E$ be the shift operator $(Ef)(k) = f(k+1)$, let $\Delta = E - 1$, and let $f(k) = \binom{s+k}{n}$. Then $\Delta f(k) = \binom{s+k+1}{n} - \binom{s+k}{n} = \binom{s+k}{n-1}$ by (9), for every integer $n$. By induction $\Delta^rf(k) = \binom{s+k}{n-r}$. The operators $E$ and $1$ commute, so the binomial theorem (13) holds for them: $\Delta^r = (E-1)^r = \sum_k\binom{r}{k}(-1)^{r-k}E^k$. Apply it to $f$ at $k = 0$: $\sum_k\binom{r}{k}(-1)^{r-k}f(k) = \Delta^rf(0) = \binom{s}{n-r}$. $\square$

When the running index moves an upper index and also a lower one, a generating function is the natural tool.

**Theorem C1.1.2.6.24 (an alternating sum over the upper index, TAOCP eq. 1.2.6(24)).** For integers $t \ge 0$, $r \ge 0$ and $m \ge 0$ and every real $s$,
$$\sum_{k=0}^{r}\binom{r-k}{m}\binom{s}{k-t}(-1)^{k-t} = \binom{r-t-s}{r-t-m}.$$

Node: TA74N9ZXM4 · Lean: not yet stated

Here the running index moves the upper index of one coefficient and the lower index of the other, and the cut-off at $k = r$ is part of the identity. The book proves it with (21) and (19); the proof here uses the generating function of a column of Pascal's triangle, which keeps the cut-off visible. For $t = 1$, $r = 5$, $m = 2$ and $s = 7/3$ the terms are $\binom{4}{2} \cdot 1 = 6$ for $k = 1$, $-\binom{3}{2}\cdot\frac{7}{3} = -7$ for $k = 2$, $\binom{2}{2}\binom{7/3}{2} = \frac{14}{9}$ for $k = 3$, and $0$ for $k = 4, 5$. The sum is $6 - 7 + \frac{14}{9} = \frac{5}{9}$, and the right side is $\binom{5/3}{2} = \frac{(5/3)(2/3)}{2} = \frac{5}{9}$. An integer case, $t = 0$, $r = 4$, $m = 1$, $s = 2$, gives $4 - 3\cdot 2 + 2\cdot 1 = 0 = \binom{2}{3}$.

*Proof.* The idea is to read the left side as the coefficient of one power of $x$ in a product of two power series, each of which is a binomial series, and to multiply the series by Vandermonde's convolution. Put $j = k - t$ and $R = r - t$. If $R < 0$, every term has $j \le R < 0$ and vanishes, and the right side is $0$, since its lower index $R - m$ is negative. For $R \ge 0$ the terms have $0 \le j \le R$, and the claim is $\sum_{j=0}^{R}(-1)^j\binom{s}{j}\binom{R-j}{m} = \binom{R-s}{R-m}$. Consider the formal power series $u(x) = \sum_j\binom{s}{j}(-x)^j$ and $v(x) = \sum_{i \ge 0}\binom{i}{m}x^i$. The coefficient of $x^R$ in $u(x)v(x)$ is the left side. By (17), $\binom{m+k}{m} = (-1)^k\binom{-m-1}{k}$, so $v(x) = x^m\sum_k\binom{-m-1}{k}(-x)^k$. By (21), the formal series $b_\rho(y) = \sum_k\binom{\rho}{k}y^k$ satisfy $b_\rho b_\sigma = b_{\rho+\sigma}$, since the coefficient of $y^n$ in the product is the left side of (21). Hence $u(x)v(x) = x^mb_{s-m-1}(-x)$, and the coefficient of $x^R$ is the coefficient of $x^{R-m}$ in $b_{s-m-1}(-x)$, which is $(-1)^{R-m}\binom{s-m-1}{R-m}$. By (17) with $r = s - m - 1$ and $k = R - m$ this is $\binom{R-s}{R-m}$. $\square$

With both coefficients carrying the running index in the upper place, the sum has a purely combinatorial meaning.

**Theorem C1.1.2.6.25 (a convolution over the upper indices, TAOCP eq. 1.2.6(25)).** For integers $m \ge 0$, $r \ge 0$ and $n \ge s \ge 0$,
$$\sum_{k=0}^{r}\binom{r-k}{m}\binom{s+k}{n} = \binom{r+s+1}{m+n+1}.$$

Node: TAP4T67P0P · Lean: not yet stated

One coefficient has the running index with a minus sign and the other with a plus sign. The sum is cut off at $k = r$, and the condition $n \ge s$ makes the terms with $k < 0$ vanish, so that the cut-off is natural. The book calls (23) and (25) the expansions of $\binom{s}{n+a}$ in terms of $\binom{s+k}{n}$, (23) for negative $a$ and (25) for positive $a$, and advises replacing a simple coefficient by such a sum when that helps. For $r = 5$, $s = 2$, $m = 1$ and $n = 3$ the terms $(5-k)\binom{2+k}{3}$ for $k = 0, \ldots, 5$ are $0, 4, 12, 20, 20, 0$, and their sum is $56 = \binom{8}{5}$. The condition $n \ge s$ cannot be dropped, although both sides are polynomials in $s$; exercise 21 asks why that is no contradiction. For $r = 3$, $s = 2$, $m = 0$, $n = 0$ the condition fails, the left side is $\sum_{k=0}^{3}\binom{2+k}{0} = 4$, and the right side is $\binom{6}{1} = 6$. In the proof below the right side counts the terms $j = 0, \ldots, r+s$, while the left side has only $j = s, \ldots, r+s$; the two missing units are the terms $j = 0$ and $j = 1$, which vanish only when $n \ge s$.

*Proof.* The idea is to count subsets and sort them by their middle element. Put $N = r + s$ and $j = s + k$. The sum is $\sum_{j=s}^{N}\binom{N-j}{m}\binom{j}{n}$. Since $n \ge s$, $\binom{j}{n} = 0$ for $j < s$, so the sum can start at $j = 0$. Now $\binom{N+1}{m+n+1}$ counts the subsets of $\{0, 1, \ldots, N\}$ of size $m + n + 1$. Sort them by the $(n+1)$st smallest element $j$. There are $\binom{j}{n}$ ways to choose the $n$ smaller elements from $\{0, \ldots, j-1\}$ and $\binom{N-j}{m}$ ways to choose the $m$ larger elements from $\{j+1, \ldots, N\}$. Sum over $j$. $\square$

The last convolution of the section lets the upper indices drift with the running index, and a correcting factor restores the identity.

**Theorem C1.1.2.6.26 (Rothe's convolution, TAOCP eq. 1.2.6(26)).** For an integer $n \ge 0$ and real $r$, $s$, $t$,
$$\sum_{k=0}^{n}\binom{r-tk}{k}\binom{s-t(n-k)}{n-k}\frac{r}{r-tk} = \binom{r+s-tn}{n}.$$

Node: TA60MA975H · Lean: not yet stated

For $n < 0$ both sides are $0$. When $r = tk$ the quotient $\binom{r-tk}{k}\frac{r}{r-tk}$ is read as the polynomial $\frac{r}{k}\binom{r-tk-1}{k-1}$ for $k \ge 1$ and as $1$ for $k = 0$, so the identity is one between polynomials in $r$, $s$ and $t$. The case $t = 0$ is Vandermonde's convolution (21), since the factor $r/(r - tk)$ is then $1$. For general $t$ the upper indices drift with $k$, and the extra factor repairs the drift. Counting no longer helps, since a drifting upper index has no obvious set to count. The proof below uses the addition formula instead: it shows that both sides change in the same way when $s$ grows by $1$, so that it is enough to check one value of $s$, and at a well-chosen value the left side becomes an alternating sum that vanishes. This is the plan of exercises 22 to 24; exercises 25 to 27 reach the identity through generating functions.

Take $r = 7/2$, $s = 5/3$, $t = 2$ and $n = 4$. The five terms, for $k = 0, \ldots, 4$, are $\frac{36575}{243}$, $-\frac{6916}{81}$, $-\frac{245}{24}$, $-\frac{49}{16}$ and $-\frac{5005}{128}$, and their sum is $\frac{396865}{31104}$. The right side is $\binom{7/2 + 5/3 - 8}{4} = \binom{-17/6}{4} = \frac{396865}{31104}$, so a large positive term and four negative ones cancel to exactly the predicted value. An integer case, $r = 7$, $s = 3$, $t = 3$, $n = 5$, gives $-126$ on both sides.

*Proof.* The proof fixes $r$ and $t$, treats both sides as functions of $s$, and shows that their difference is a polynomial that does not change when $s$ grows by $1$ and that vanishes at one special value, so it is zero. Write $A_k(r) = \binom{r-tk}{k}\frac{r}{r-tk}$, so that $A_0 = 1$ and $A_k$ is a polynomial in $r$ and $t$, and let $L_n(s) = \sum_{k=0}^{n}A_k(r)\binom{s-t(n-k)}{n-k}$ and $R_n(s) = \binom{r+s-tn}{n}$. Fix $t$ and a real $r$ such that $r \ne tk$ for all $k \le n$, and prove $L_n = R_n$ as functions of $s$ by induction on $n$. For $n = 0$ both sides are $1$. Let $n \ge 1$ and assume the claim for $n - 1$ and all $s$.

The first step is a recursion in $s$. By the addition formula (9), $\binom{s+1-t(n-k)}{n-k} = \binom{s-t(n-k)}{n-k} + \binom{s-t(n-k)}{n-k-1}$. Summing against $A_k(r)$, the first part gives $L_n(s)$. In the second part the term $k = n$ vanishes, and for $k \le n - 1$ the coefficient is $\binom{(s-t)-t(n-1-k)}{n-1-k}$, so the second part is $L_{n-1}(s-t)$. Thus $L_n(s+1) = L_n(s) + L_{n-1}(s-t)$. The same addition formula gives $R_n(s+1) = R_n(s) + \binom{r+s-tn}{n-1} = R_n(s) + R_{n-1}(s-t)$, because $r + (s-t) - t(n-1) = r + s - tn$. By the induction hypothesis $L_{n-1}(s-t) = R_{n-1}(s-t)$, so the difference $D(s) = L_n(s) - R_n(s)$ satisfies $D(s+1) = D(s)$ for every real $s$. Since $D$ is a polynomial in $s$ and takes the same value at $s_0, s_0+1, s_0+2, \ldots$ for any $s_0$, it is constant. It is enough to find one $s_0$ with $D(s_0) = 0$.

Take $s_0 = tn - r + n - 1$. Then $R_n(s_0) = \binom{n-1}{n} = 0$. For $L_n(s_0)$, the lower index of the second factor is $n - k$ and the upper index is $s_0 - t(n-k) = tk - r + n - 1$. By the negation formula (17), $\binom{tk-r+n-1}{n-k} = (-1)^{n-k}\binom{r-tk-k}{n-k}$. By (20) with the upper index $a = r - tk$, $\binom{a}{k}\binom{a-k}{n-k} = \binom{a}{n}\binom{n}{k}$, and by (7), $\binom{a}{n}\frac{1}{a} = \frac{1}{n}\binom{a-1}{n-1}$. Hence
$$L_n(s_0) = \frac{r}{n}\sum_{k=0}^{n}(-1)^{n-k}\binom{n}{k}\binom{r-1-tk}{n-1}.$$
The coefficient $\binom{r-1-tk}{n-1}$ is a polynomial in $k$ of degree at most $n - 1$. By (34) of the next file, or by the fact that the $n$th finite difference of a polynomial of degree less than $n$ is zero, the alternating sum is $0$. So $D(s_0) = 0$, hence $D = 0$ for all real $s$.

Finally, $t$ was arbitrary from the start, and only the finitely many values $r = tk$ with $0 \le k \le n$ were excluded. For fixed $s$ and $t$ both sides are polynomials in $r$, and they agree at all other $r$, hence at every $r$. $\square$

The remaining four equations belong to the model problems, in which the identities above are put to work on sums that look unrelated to any of them. The second problem is the evaluation of $\sum_k\binom{n+k}{2k}\binom{2k}{k}\frac{(-1)^k}{k+1}$, and its first step removes two of the places where the running index occurs.

**Lemma C1.1.2.6.27 (the first reduction of Example 2, TAOCP eq. 1.2.6(27)).** For an integer $n \ge 0$,
$$\sum_{k}\binom{n+k}{2k}\binom{2k}{k}\frac{(-1)^k}{k+1} = \sum_{k}\binom{n+k}{k}\binom{n+1}{k+1}\frac{(-1)^k}{n+1}.$$

Node: TACZ5TWFFJ · Lean: not yet stated

The left sum has the running index $k$ in six places. The product rule (20) and the factor rule (7) each remove one, and what is left is a product of two coefficients, which the next result evaluates. Both sums have only terms with $0 \le k \le n$, because $\binom{n+k}{2k} = 0$ for $k > n$ and $\binom{n}{k} = 0$ for $k > n$. For $n = 4$ the five terms of the left side, $k = 0, \ldots, 4$, are $1, -10, 30, -35, 14$, and the five terms of the right side are the same numbers, so term by term the two sides agree and not only in the total, which is $0$. For $n = 3$ the right side has the terms $1, -6, 10, -5$, again with sum $0$.

*Proof.* By (20) with the upper index $n + k$, the middle index $2k$ and the lower index $k$, $\binom{n+k}{2k}\binom{2k}{k} = \binom{n+k}{k}\binom{n}{k}$, since $(n+k) - k = n$ and $2k - k = k$. Next, (7) gives $\binom{n+1}{k+1} = \frac{n+1}{k+1}\binom{n}{k}$, so $\binom{n}{k}\frac{1}{k+1} = \frac{1}{n+1}\binom{n+1}{k+1}$. Multiply the two facts. $\square$

**Theorem C1.1.2.6.28 (the value of Example 2, TAOCP eq. 1.2.6(28)).** For an integer $n \ge 0$,
$$\sum_{k}\binom{n+k}{2k}\binom{2k}{k}\frac{(-1)^k}{k+1} = \delta_{n0}.$$

Node: TA530FJH9J · Lean: not yet stated

The sum is $1$ for $n = 0$ and $0$ for every other $n$; for $n = 0, 1, 2, 3, 4, 5$ it is $1, 0, 0, 0, 0, 0$. Because it picks out a single value of $n$, it works in the next example as a way to cut a sum down to one term. The book gives two derivations from (27), one through (23) and one through (17) and (22). The proof below is the second, with (22) written out as (6) and (21). For $n = 2$ the right side of (27) reads $\frac{1}{3}\left[\binom{2}{0}\binom{3}{1} - \binom{3}{1}\binom{3}{2} + \binom{4}{2}\binom{3}{3}\right] = \frac{1}{3}[3 - 9 + 6] = 0$.

*Proof.* By (27) it is enough to show that $\frac{1}{n+1}\sum_k\binom{n+k}{k}\binom{n+1}{k+1}(-1)^k = \delta_{n0}$. By (17), $\binom{n+k}{k} = (-1)^k\binom{-n-1}{k}$, so the signs cancel and the sum is $\frac{1}{n+1}\sum_k\binom{-n-1}{k}\binom{n+1}{k+1}$. By the symmetry (6), $\binom{n+1}{k+1} = \binom{n+1}{n-k}$. Vandermonde's convolution (21) with the upper indices $-n-1$ and $n+1$ and the total $n$ gives $\sum_k\binom{-n-1}{k}\binom{n+1}{n-k} = \binom{0}{n}$. And $\binom{0}{n}$ is $1$ for $n = 0$ and $0$ for $n > 0$. Dividing by $n + 1$ keeps $\delta_{n0}$. $\square$

In the third problem the coefficient has a $m$ in its lower index, so that (20) no longer reduces it, and the sum is made harder before it is made simpler.

**Theorem C1.1.2.6.29 (the double sum of Example 3 and its value, TAOCP eq. 1.2.6(29)).** For integers $m \ge 1$ and $n \ge 1$, the sum $\sum_{k}\binom{n+k}{m+2k}\binom{2k}{k}\frac{(-1)^k}{k+1}$ equals the double sum
$$\sum_k\sum_{0 \le j \le n+k-1}\binom{n+k-1-j}{2k}\binom{2k}{k}\binom{j}{m-1}\frac{(-1)^k}{k+1} = \binom{n-1}{m-1}.$$

Node: TA9A3TR0GA · Lean: not yet stated

The remedy is to replace $\binom{n+k}{m+2k}$ by a sum of coefficients of the form $\binom{x+k}{2k}$, which (28) can handle. At first sight this goes in the wrong direction, because it adds a summation, and it pays because the new inner sum has the known value $\delta$. The delicate point is the range of $j$ and $k$ when the two sums are interchanged. For $n = 5$ and $m = 2$ the terms with $k = 0, 1, 2, 3$ are $10$, $-15$, $14$, $-5$, with sum $4 = \binom{4}{1}$, and the terms with $k \ge 4$ vanish because $m + 2k > n + k$.

*Proof.* Fix $k \ge 0$. By (25) with $r = n + k - 1 \ge 0$, $s = 0$, the pair $(m, n)$ of that equation replaced by $(2k, m - 1)$, and the condition $m - 1 \ge s = 0$ fulfilled, $\binom{n+k}{m+2k} = \sum_{j=0}^{n+k-1}\binom{n+k-1-j}{2k}\binom{j}{m-1}$. Put this in the sum to get the double sum of (29). Terms with $n \le j \le n + k - 1$ (which occur only for $k \ge 1$) have $0 \le n + k - 1 - j \le k - 1 < 2k$, hence $\binom{n+k-1-j}{2k} = 0$. So the range of $j$ can be cut to $0 \le j < n$ without changing the sum, and for these $j$ every $k \ge 0$ is allowed, so the two sums can be interchanged. The inner sum over $k$ is $\sum_k\binom{(n-1-j)+k}{2k}\binom{2k}{k}\frac{(-1)^k}{k+1} = \delta_{n-1-j,0}$ by (28), with $n - 1 - j \ge 0$. Therefore the total is $\sum_{0 \le j < n}\binom{j}{m-1}\delta_{n-1-j,0}$, and only $j = n - 1$ survives, with value $\binom{n-1}{m-1}$. $\square$

The last equation returns to Rothe's convolution and shows that the polynomials in it add their arguments.

**Theorem C1.1.2.6.30 (the addition rule for the polynomials $A_n$, TAOCP eq. 1.2.6(30)).** Let $A_n(x, t) = \binom{x-nt}{n}\frac{x}{x-nt}$ for $x \ne nt$, extended to a polynomial in $x$ and $t$. For an integer $n \ge 0$,
$$\sum_{k}A_k(r, t)A_{n-k}(s, t) = A_n(r+s, t).$$

Node: TA7WNB4E05 · Lean: not yet stated

The sum is (26) with the product $\frac{r}{r-kt}\frac{s}{s-(n-k)t}$ in place of one factor. The polynomials $A_n(x,t)$ add their arguments in the same way as the coefficients $\binom{x}{n}$ do by (21), which is the case $t = 0$. The book reduces (30) to (26) by partial fractions, and exercise 27 gives a second proof by generating functions; the proof below is the reduction by partial fractions. For $r = 7/3$, $s = 11/5$, $t = 3$ and $n = 4$ the five products $A_k(r,t)A_{4-k}(s,t)$ are $-\frac{93456}{625}$, $\frac{22022}{375}$, $\frac{2156}{75}$, $\frac{23023}{405}$ and $-\frac{37240}{243}$. Their sum is $-\frac{24066373}{151875}$, and $A_4(\frac{7}{3} + \frac{11}{5}, 3)$ has the same value.

*Proof.* The key is the partial fraction $\frac{1}{ab} = \frac{1}{a+b}\left(\frac{1}{a} + \frac{1}{b}\right)$, which splits the product into two sums of the form (26). Both sides are polynomials in $r$, $s$ and $t$, so it may be assumed that $r \ne kt$, $s \ne kt$ for $0 \le k \le n$ and $r + s \ne nt$. Put $a = r - kt$ and $b = s - (n-k)t$, so that $a + b = r + s - nt$. Then
$$A_k(r,t)A_{n-k}(s,t) = \frac{rs}{r+s-nt}\binom{a}{k}\binom{b}{n-k}\left(\frac{1}{a} + \frac{1}{b}\right).$$
Sum over $k$. The part with $1/a$ is $\frac{s}{r+s-nt}$ times $\sum_k\binom{r-kt}{k}\binom{s-(n-k)t}{n-k}\frac{r}{r-kt}$, and this is $\binom{r+s-tn}{n}$ by (26). For the part with $1/b$ replace $k$ by $n - k$: it becomes $\frac{r}{r+s-nt}$ times $\sum_k\binom{s-kt}{k}\binom{r-(n-k)t}{n-k}\frac{s}{s-kt}$, which is $\binom{r+s-tn}{n}$ by (26) with $r$ and $s$ exchanged. The total is $\frac{r+s}{r+s-nt}\binom{r+s-nt}{n} = A_n(r+s, t)$. $\square$

### Algorithms and programs

This section has no algorithm and no program. Its only procedures are done by hand: the building of Pascal's triangle by the addition formula (9), and the reduction of a sum by a chain of the operations shown in the model problems of eqs. (27) to (30).

### The exercises

The first thirty exercises of Section 1.2.6 go with the equations of this chapter. Begin with exercises 1 to 4, 8 and 9, which take a minute each and fix the definition; exercise 9 asks for $\binom{n}{n}$ for every integer $n$, negative ones included, so read the definition (3) before answering. Exercises 5, 6 and 7 look at the shape of Pascal's triangle, and exercise 6 continues it upward through the negative rows, exactly as the addition formula (9) permits. Exercises 10, 11 and 12 study the coefficients modulo a prime and lead beyond this section; exercise 11, Kummer's rule, is the one to remember.

The next group tests the proofs. Exercises 13, 15, 18 and 19 ask for proofs of (10), (13), (22) and (23); try them first without looking back, and for (23) find the induction that exercise 19 asks for, which is a different argument from the finite differences used above. Exercise 14 applies the method of the sum of squares (12) to fourth powers, exercise 16 is a small symmetry that comes from the negation (17), and exercises 17 and 20 give second proofs of (21), (24) and (25). Exercise 21 is short but deep: it asks why the polynomial argument does not extend (25) to all $s$, and it is the best test of whether that argument is understood. Exercises 22 to 24 take Rothe's convolution apart into the steps of the proof above, exercises 25 to 27 lead to the generating function of the polynomials $A_k(r,t)$, and exercise 28 drops the correcting factor of (26) and asks what the sum becomes without it. Exercise 29 connects the rule (34) of the next file with exercise 1.2.3-33. Exercise 30 returns to the third model problem and asks for a shorter solution; it shows how much a good choice of identity can save.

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

### Lean

The Lean file for this section states eqs. (3) to (15) and (17) to (21) over a field of characteristic zero, with natural numbers where the book needs them, and it defines the coefficient for a field-valued upper index and an integer lower index, together with the facts that this agrees with the usual coefficient on natural numbers and with Mathlib's coefficient for a ring. Four of the statements are weaker than the book's. The sum of squares in eq. (12) is stated in closed form only, eq. (15) is the case of a natural exponent, and eqs. (18) and (21) take a natural $n$. Mathlib supplies the natural-number versions of the combination count, the symmetry, the addition formula, the diagonal and column sums, the binomial theorem, the alternating row sum and Vandermonde's convolution, and its binomial series covers the real exponent of eq. (15). So the everyday rules, up to Vandermonde's convolution, are checked by machine, while Abel's formula (16), the convolutions (22) to (26) and the model problems (27) to (30) have no Lean statement and rest on the proofs given here.

### Notes and history

Pascal's treatise on the arithmetical triangle, written in the 1650s and printed in 1665, made the triangle famous in Europe, but it is much older. The Chinese mathematician Chu Shih-Chieh drew it in 1303 in a book that already presents it as an old tool, and Yang Hui showed it in 1261, quoting an earlier source. In India Halayudha gave the triangle as a commentary on a rule for the number of metres in the tenth century, and Mahavira (about 850) and Bhaskara (1150) have rules for the number of combinations. The symbol $\binom{n}{k}$ is from Andreas von Ettingshausen (1826).

Newton described the binomial series for an arbitrary exponent in letters of 1676, and Gauss studied the convergence of such series in 1812. Niels Henrik Abel proved his extension of the theorem in 1826, which is eq. (16). Alexandre Vandermonde published the convolution (21) in 1772; it is often named after him alone, though Chu Shih-Chieh had it in 1303.

Heinrich August Rothe published (26) and (30) in 1793 in a book on the reversion of series. The history of these identities, which have been rediscovered often, and their generalizations are collected in the paper of H. W. Gould and J. Kaucky in the Journal of Combinatorial Theory, volume 1 (1966). The evaluation (28) and the technique of the second and third model problems show a habit worth keeping: complicate the sum on purpose when that lets a known identity apply.
