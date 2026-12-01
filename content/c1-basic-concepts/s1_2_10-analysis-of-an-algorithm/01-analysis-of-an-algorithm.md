---
title: Analysis of an algorithm
follows: "1.2.10"
nodes: [TA2D92P953, TAV36Q7KCT, TA3YXY6HR1, TA6Q6S7X2X, TAWKTCXWTM, TAS16HR5JE, TA17B4ZV4M, TAMMRQ99SY, TAH26XMEDX, TAYW2YGGYP, TAT2XETC9Z, TAGZ4M2YDD, TAAYG65D26, TAD1TRG25A, TAGKJ1H01A, TA89E5J489, TAZGCK2RXE, TAVHTPH4AY, TAFP8Q7YC6, TAP1SR9VC2, TA9C24E238, TAB875092J, TA25H78F6R, TA48NMJNPG, TA65GVJ49X, TARFKMZAQD, TAGHCHPQPW, TAHY3MSH7A, TA0BFM039A]
sources: []
reads_with: []
requires: [P1, P2, P3, C1.1.2.5, C1.1.2.7, C1.1.2.9]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Analysis of an algorithm

### Overview

Section 1.2.10 of TAOCP studies one small algorithm, Algorithm M, which scans a table from its end and finds the largest entry. Its running time is a sum of step counts, and all counts are fixed by $n$ except one: $A$, the number of times that the current maximum changes. The section finds the least value, the greatest value, the average and the standard deviation of $A$ when the input is a random order of distinct numbers. For this it sets up a recursion for the probabilities, turns it into a recursion for a generating function, and reads the mean and the variance from the derivatives of the generating function at $1$. It then proves that the mean and the variance of a product of generating functions are sums, uses this on two more distributions (coin tossing and the uniform distribution), and relates the method to the classical language of probability: characteristic functions, convolution, cumulants and the tail inequalities. The section uses the sums and the harmonic numbers of Sections 1.2.3 and 1.2.7, the Stirling numbers of Section 1.2.5, and the generating functions of Section 1.2.9.

### The ideas

**The cost of a program is a list of step counts.** Take each step of the algorithm and count how often it runs. Multiply each count by the time of the step on a given machine, and add. Four of the five counts of Algorithm M are fixed by $n$. The fifth, $A$, depends on the data. The analysis of the algorithm is the analysis of $A$.

**Four numbers describe a data-dependent count.** The least value says what happens in the best case. The greatest value says what happens in the worst case. The average says what happens in the typical case, and it needs a model of the input: here, all $n!$ orders of $n$ distinct numbers are equally likely. The standard deviation says how far a single run can be from the average. The four numbers together are the quadruple $(\min, \mathrm{ave}, \max, \mathrm{dev})$ of the book.

**Probabilities by recursion, then by generating function.** Let $p_{nk}$ be the probability that $A = k$. The first element of the input either is the largest or it is not, and this gives a recursion in $n$. A recursion on a table of numbers becomes a recursion on one polynomial $G_n(z) = \sum_k p_{nk} z^k$. For Algorithm M the polynomial recursion is a product with a linear factor, so $G_n$ itself is a product of linear factors.

**The mean and the variance are derivatives at $1$.** If $G(z) = \sum_k p_k z^k$ with $\sum_k p_k = 1$, then $G(1) = 1$, the mean is $G'(1)$ and the variance is $G''(1) + G'(1) - G'(1)^2$. These are cheap to compute even when the probabilities themselves have no simple form. For the uniform distribution the derivatives at $1$ come from the Taylor series of $G(1 + z)$, with no limit of a ratio.

**A product is a sum for these two numbers.** The mean and the variance of $GH$ are the sums of the means and of the variances. The reason is that $\ln G$ turns the product into a sum, and the mean and the variance are the first two derivatives of $\ln G(e^t)$ at $t = 0$. This is the property that makes the generating function method work: a random quantity that is a sum of independent parts has a generating function that is a product.

**Tail inequalities bound the chance of a large deviation.** The generating function also bounds $\Pr(X \le r)$ and $\Pr(X \ge r)$ by $x^{-r} G(x)$, for a free parameter $x$. The idea is the same as in Chebyshev's inequality: a rare event must have a small share of a sum of nonnegative terms.

C1 follows the order of the section. It proves the equations by the shortest route, and it checks each result against an exact count of all permutations of $n \le 7$ elements. Where the section defers a proof (Theorem A), C1 gives the proof at the place of the theorem. For eq. 1.2.10(13) and (21) C1 gives both the algebraic proof and the check by a small case.

### Definitions, results and proofs

**Definition C1.1.2.10.1 (the notation for a random quantity, TAOCP Section 1.2.10).** Let $X$ be a quantity that takes real values with a probability. The notation $X = (\min a, \mathrm{ave}\, b, \max c, \mathrm{dev}\, d)$ states four facts: the least value that $X$ takes is $a$, the average is $b$, the greatest is $c$, and the standard deviation is $d$. The standard deviation is the square root of the variance, and the variance is the average of $(X - b)^2$.

Node: TA0BFM039A · Lean: not yet stated

*Explanation.* The notation puts the whole analysis of one quantity in one line. The book uses it for the rest of the volume. A quantity such as the number of comparisons of a sort gets its line, and a reader can compare two algorithms by comparing two lines. The four numbers are not independent: always $a \le b \le c$, and $d \le (c - a)/2$ (a variable that stays in an interval of length $L$ has a standard deviation at most $L/2$).

*Example.* For a fair die, the faces $1, \ldots, 6$ are equally likely, and the quadruple is $(\min 1, \mathrm{ave}\, 7/2, \max 6, \mathrm{dev}\, \sqrt{35/12})$, which is about $(1, 3.5, 6, 1.708)$. The variance is $(1 + 4 + 9 + 16 + 25 + 36)/6 - (7/2)^2 = 91/6 - 49/4 = 35/12$. For a quantity that is always $5$, the quadruple is $(5, 5, 5, 0)$.

*Proof of the bound $d \le (c - a)/2$.* Let the values lie in $[a, c]$ with mean $b$. Then $(X - a)(c - X) \ge 0$, so $E[X^2] \le (a + c)E[X] - ac$. The variance is $E[X^2] - b^2 \le (a + c)b - ac - b^2 = (b - a)(c - b)$. The product $(b - a)(c - b)$ of two numbers with a fixed sum $c - a$ is at most $((c - a)/2)^2$. Take square roots. $\square$

**Definition C1.1.2.10.2 (the probabilities of the count $A$, TAOCP eq. 1.2.10(1)).** Let $p_{nk}$ be the probability that $A$ is $k$ when the entries $X[1], \ldots, X[n]$ are distinct and each of the $n!$ orders is equally likely:

$$p_{nk} = \frac{\text{the number of permutations of } n \text{ objects for which } A = k}{n!}.$$

Node: TA3YXY6HR1 · Lean: `TAOCP.S1_2_10.prob`, `TAOCP.S1_2_10.permutations'_range`

*Explanation.* Algorithm M uses the entries only by comparing them. So only the relative order of the entries matters, and the entries can be taken to be $1, 2, \ldots, n$ in some order. The probability of an event is then the share of the permutations that belong to the event. The model assumes distinct entries and a uniform order. Exercises 1.2.10-7 to 10 and 18 change the model.

*Example.* For $n = 4$ the $24$ permutations of $\{1, 2, 3, 4\}$ give $A = 0, 1, 2, 3$ in $6, 11, 6, 1$ cases. So $p_{40} = 1/4$, $p_{41} = 11/24$, $p_{42} = 1/4$ and $p_{43} = 1/24$. The sum is $1$. For instance the order $3\,1\,4\,2$ gives $A = 1$: the scan starts with $m = 2$, the entry $4$ is larger and $A$ becomes $1$, and then $1$ and $3$ are smaller than $4$. A direct count over all permutations of $n \le 7$ objects, done by machine, agrees with the numbers of eq. 1.2.10(9) below.

**Definition C1.1.2.10.3 (the average of $A$, TAOCP eq. 1.2.10(2)).** The average, also the mean or the expected value, is

$$A_n = \sum_k k\, p_{nk}.$$

Node: TA6Q6S7X2X · Lean: `TAOCP.S1_2_10.eq2_M`

*Explanation.* It is the sum of the values weighted by their probabilities. Since $0 \le A \le n - 1$, the average lies between $0$ and $n - 1$. The sum has finitely many nonzero terms for each $n$.

*Example.* For $n = 4$: $A_4 = 0 \cdot \frac{6}{24} + 1 \cdot \frac{11}{24} + 2 \cdot \frac{6}{24} + 3 \cdot \frac{1}{24} = \frac{26}{24} = \frac{13}{12}$. For $n = 3$ the three nonzero probabilities are $1/3, 1/2, 1/6$ for $k = 0, 1, 2$, so $A_3 = 1/2 + 2/6 = 5/6$.

**Definition C1.1.2.10.4 (the variance of $A$, TAOCP eq. 1.2.10(3)).** The variance is the average of $(A - A_n)^2$, and it has a second form. The standard deviation is $\sigma_n = \sqrt{V_n}$.

$$V_n = \sum_k (k - A_n)^2 p_{nk} = \sum_k k^2 p_{nk} - A_n^2.$$

Node: TAWKTCXWTM · Lean: `TAOCP.S1_2_10.eq3`, `TAOCP.S1_2_10.eq3_M`

*Explanation.* The variance measures the spread around the average. The second form is the one for calculation, since it needs only the sum of $k^2 p_{nk}$.

*Example.* For $n = 4$: $\sum_k k^2 p_{4k} = (11 + 24 + 9)/24 = 11/6$, and $A_4^2 = 169/144$. So $V_4 = 264/144 - 169/144 = 95/144 \approx 0.660$, and $\sigma_4 \approx 0.812$.

*Proof of the second form.* Expand the square: $(k - A_n)^2 = k^2 - 2 A_n k + A_n^2$. Sum with the weights $p_{nk}$. The first part is $\sum k^2 p_{nk}$. The second is $-2A_n \sum k p_{nk} = -2 A_n^2$ by eq. 1.2.10(2). The third is $A_n^2 \sum p_{nk} = A_n^2$, since the probabilities add to $1$. The total is $\sum k^2 p_{nk} - A_n^2$. $\square$

**Lemma C1.1.2.10.5 (Chebyshev's inequality, a fact that TAOCP Section 1.2.10 states in the text).** Let $X$ have mean $\mu$ and standard deviation $\sigma > 0$. For each real $r \ge 1$, the probability that $|X - \mu| > r\sigma$ is less than $1/r^2$.

Node: none · Lean: `ProbabilityTheory.meas_ge_le_variance_div_sq`, from Mathlib

*Explanation.* The standard deviation is a true unit of distance for a random quantity: more than $r$ units from the mean has a chance below $1/r^2$, for each distribution. It is crude. For the normal distribution the chance of more than two units is $4.55\%$, but the inequality says only less than $25\%$. Its value is that it holds for each distribution with a variance.

*Example.* For $n = 10$ the count $A$ of Algorithm M has $\mu = 4861/2520 \approx 1.929$ and $\sigma \approx 1.174$. Take $r = 2$. The inequality says $\Pr(|A - \mu| > 2.349) < 1/4$. Since $\mu - 2.349 < 0$ and $\mu + 2.349 \approx 4.28$, the event is $A \ge 5$. By eq. 1.2.10(9) its chance is $(\left[{10 \atop 6}\right] + \cdots + \left[{10 \atop 10}\right])/10! = (63273 + 9450 + 870 + 45 + 1)/3628800 = 73639/3628800 \approx 0.0203$.

*Proof.* Let $p$ be the probability that $|X - \mu| > r\sigma$. If $p = 0$, there is nothing to prove. If $p > 0$, then the variance, which is the average of $(X - \mu)^2$, is at least the part of the average that comes from the outcomes with $|X - \mu| > r\sigma$. On these outcomes $(X - \mu)^2 > r^2\sigma^2$, so the part is more than $p\, r^2 \sigma^2$. Hence $\sigma^2 > p\, r^2 \sigma^2$, and $p < 1/r^2$. $\square$

**Theorem C1.1.2.10.6 (the recursion of the probabilities, TAOCP eq. 1.2.10(4)).** For $n \ge 2$ and all integers $k$,

$$p_{nk} = \frac{1}{n} p_{n-1,k-1} + \frac{n-1}{n} p_{n-1,k}.$$

Node: TAS16HR5JE · Lean: `TAOCP.S1_2_10.eq4_succ`, `TAOCP.S1_2_10.eq4_zero`, `TAOCP.S1_2_10.N_cons_succ`, `TAOCP.S1_2_10.N_cons_zero` (partial)

*Explanation.* Look at the first entry $x_1$ of the order. With probability $1/n$ it is the largest entry. In this case it is a new maximum when the scan reaches it, so $A$ is one more than it is on the other $n - 1$ entries. With probability $(n-1)/n$ it is not the largest. Then some later entry is larger and the scan never changes $m$ at $x_1$, so $A$ equals its value on the other $n - 1$ entries. The other $n - 1$ entries are in random order again, so their $A$ has the probabilities $p_{n-1,\cdot}$.

*Example.* For $n = 4$ and $k = 1$: $p_{41} = \frac{1}{4} p_{30} + \frac{3}{4} p_{31} = \frac{1}{4} \cdot \frac{1}{3} + \frac{3}{4} \cdot \frac{1}{2} = \frac{1}{12} + \frac{3}{8} = \frac{11}{24}$. This is the number counted above.

*Proof.* Count permutations instead of probabilities. Let $P_{nk} = n!\, p_{nk}$ be the number of permutations $x_1 \ldots x_n$ of $\{1, \ldots, n\}$ with $A = k$. Split them by $x_1$. Case $x_1 = n$: the tail $x_2 \ldots x_n$ is any permutation of $\{1, \ldots, n - 1\}$. The scan reaches $x_1$ last, and $x_1$ is larger than all that it has seen, so it counts as a change of $m$. Hence $A(x_1 \ldots x_n) = A(x_2 \ldots x_n) + 1$, and there are $P_{n-1,k-1}$ such permutations with $A = k$. Case $x_1 \ne n$: there are $n - 1$ choices of $x_1$. Since $n$ is in the tail, $x_1$ is not larger than the maximum of the tail, so the scan does not change $m$ at $x_1$ and $A(x_1 \ldots x_n) = A(x_2 \ldots x_n)$. The count $A$ of the tail depends only on the relative order of the tail, so for each choice of $x_1$, exactly $P_{n-1,k}$ tails have $A = k$. The total is $P_{nk} = P_{n-1,k-1} + (n-1) P_{n-1,k}$. Divide by $n! = n \cdot (n-1)!$. $\square$

**Theorem C1.1.2.10.7 (the start of the recursion, TAOCP eq. 1.2.10(5)).** $p_{1k} = \delta_{0k}$, and $p_{nk} = 0$ for $k < 0$.

Node: TA17B4ZV4M · Lean: `TAOCP.S1_2_10.eq5` (partial)

*Explanation.* With one entry the algorithm never changes $m$ in step M4, so $A = 0$ with probability $1$. The count $A$ is never negative. These two facts and the recursion of eq. 1.2.10(4) fix all $p_{nk}$, by induction on $n$. The recursion gives, for example, $p_{n0} = \frac{n-1}{n} p_{n-1,0}$ (since $p_{n-1,-1} = 0$), so $p_{n0} = 1/n$, which is exercise 1.2.10-1: $A = 0$ exactly when the last entry is the largest, and this has probability $1/n$.

*Example.* From $p_{1\cdot} = (1)$: $p_{2\cdot} = (\frac{1}{2}, \frac{1}{2})$, since $p_{20} = \frac{1}{2} p_{10}$ and $p_{21} = \frac{1}{2} p_{10}$. Then $p_{3\cdot} = (\frac{1}{3}, \frac{1}{2}, \frac{1}{6})$, and $p_{4\cdot} = (\frac{1}{4}, \frac{11}{24}, \frac{1}{4}, \frac{1}{24})$.

*Proof.* With $n = 1$ the scan has no step M3 to M5, and M4 never runs. So $A = 0$. The count $A$ counts runs of a step, so it is not negative. $\square$

**Definition C1.1.2.10.8 (the generating function of the probabilities, TAOCP eq. 1.2.10(6)).**

$$G_n(z) = p_{n0} + p_{n1} z + p_{n2} z^2 + \cdots = \sum_k p_{nk} z^k.$$

Node: TAMMRQ99SY · Lean: `TAOCP.S1_2_10.pgf`, `TAOCP.S1_2_10.coeff_pgf`

*Explanation.* This is the ordinary generating function of Section 1.2.9, with the probabilities as coefficients. Since $p_{nk} = 0$ for $k \ge n$, $G_n$ is a polynomial of degree at most $n - 1$, and the infinite sum is only a convenient way to write it.

*Example.* $G_1(z) = 1$, $G_2(z) = (1 + z)/2$, and $G_4(z) = (6 + 11 z + 6 z^2 + z^3)/24$.

**Theorem C1.1.2.10.9 (the recursion of the generating functions, TAOCP eq. 1.2.10(7)).** For $n \ge 2$,

$$G_n(z) = \frac{z + n - 1}{n} G_{n-1}(z), \qquad G_1(z) = 1.$$

Node: TAH26XMEDX · Lean: `TAOCP.S1_2_10.eq7`

*Explanation.* The recursion of eq. 1.2.10(4) has a shift in the index $k$ in one term. A shift is a multiplication by $z$ in the generating function. This turns the two-term recursion of numbers into a product with a linear factor.

*Example.* $G_3(z) = \frac{z + 2}{3} \cdot \frac{1 + z}{2} = \frac{z^2 + 3z + 2}{6}$. The coefficients $\frac{2}{6}, \frac{3}{6}, \frac{1}{6}$ are the $p_{3k}$.

*Proof.* Multiply eq. 1.2.10(4) by $z^k$ and sum over $k$. The left side gives $G_n(z)$. The first term on the right gives $\frac{1}{n} \sum_k p_{n-1,k-1} z^k = \frac{z}{n} \sum_k p_{n-1,k-1} z^{k-1} = \frac{z}{n} G_{n-1}(z)$. The second term gives $\frac{n-1}{n} G_{n-1}(z)$. Add. The start comes from eq. 1.2.10(5): $G_1 = \sum_k \delta_{0k} z^k = 1$. $\square$

**Theorem C1.1.2.10.10 (the product form, TAOCP eq. 1.2.10(8)).**

$$G_n(z) = \frac{(z+1)(z+2)\cdots(z+n-1)}{n!} = \frac{1}{z+n} \binom{z+n}{n}.$$

Node: TAYW2YGGYP · Lean: `TAOCP.S1_2_10.eq8`

*Explanation.* The generating function of $A$ is, up to the factor $n!$, a rising power. It is also a binomial coefficient with a real upper index (Section 1.2.6), divided by $z + n$. The form as a product is the useful one: a product of the linear polynomials $Q_k(z) = (z + k - 1)/k$ for $k = 2, \ldots, n$. Each $Q_k$ is the generating function of a quantity that is $1$ with probability $1/k$ and $0$ otherwise.

*Example.* For $n = 4$: $(z+1)(z+2)(z+3)/24 = (z^3 + 6z^2 + 11z + 6)/24$, as in the example of eq. 1.2.10(6). For $z = 1$ the product is $2 \cdot 3 \cdot 4/24 = 1$, as it must be.

*Proof.* Apply eq. 1.2.10(7) again and again, down to $G_1 = 1$: $G_n = \frac{z+n-1}{n} \cdot \frac{z+n-2}{n-1} \cdots \frac{z+1}{2} \cdot G_1$. The denominators multiply to $n!/1$. For the second form, $\binom{z+n}{n} = \frac{(z+n)(z+n-1)\cdots(z+1)}{n!}$ by the definition of the binomial coefficient in Section 1.2.6, and division by $z + n$ removes the first factor. $\square$

**Theorem C1.1.2.10.11 (the probabilities by Stirling numbers, TAOCP eq. 1.2.10(9)).** For $n \ge 1$ and $k \ge 0$,

$$p_{nk} = \left[{n \atop k+1}\right] \Big/ n!.$$

Node: TAT2XETC9Z · Lean: `TAOCP.S1_2_10.eq9`

*Explanation.* The number of permutations of $n$ objects with exactly $k + 1$ cycles is the Stirling number of the first kind $\left[{n \atop k+1}\right]$ (Section 1.2.6). The theorem says that the permutations with $A = k$ are equinumerous with the permutations with $k + 1$ cycles. This is a hint for a bijection. In fact the number of records of a permutation has the same distribution as the number of cycles, by a standard bijection between the two (see Section 1.3.3 on the cycle form). It also explains why the scan from the right counts $k + 1$ records: one record is the entry $X[n]$ at the start, and $k$ records are the changes.

*Example.* For $n = 5$: $\left[{5 \atop 1}\right] = 24$, $\left[{5 \atop 2}\right] = 50$, $\left[{5 \atop 3}\right] = 35$, $\left[{5 \atop 4}\right] = 10$, $\left[{5 \atop 5}\right] = 1$, and the sum is $120 = 5!$. So $p_{5k} = 24/120, 50/120, 35/120, 10/120, 1/120$ for $k = 0, \ldots, 4$. A direct count of all $120$ permutations by a program gives the same five numbers.

*Proof.* Put $x = -z$ in eq. 1.2.6(44), the expansion of $x^{\underline{n}}$ by Stirling numbers, and multiply by $(-1)^n$. This gives $z(z+1)\cdots(z+n-1) = \sum_k \left[{n \atop k}\right] z^k$. Divide by $z\, n!$. By eq. 1.2.10(8), $G_n(z) = \frac{1}{n!} \sum_{k} \left[{n \atop k}\right] z^{k-1}$, and the term with $k = 0$ is zero for $n \ge 1$. Compare the coefficient of $z^k$: it is $\left[{n \atop k+1}\right]/n!$. $\square$

**Definition C1.1.2.10.12 (the mean and the variance of a generating function, TAOCP eq. 1.2.10(10)).** For $G(z) = p_0 + p_1 z + p_2 z^2 + \cdots$ with $p_k \ge 0$ and $\sum p_k = 1$,

$$\mathrm{mean}(G) = \sum_k k\, p_k, \qquad \mathrm{var}(G) = \sum_k k^2 p_k - \mathrm{mean}(G)^2.$$

Node: TAGZ4M2YDD · Lean: `TAOCP.S1_2_10.mean`, `TAOCP.S1_2_10.var`, `TAOCP.S1_2_10.eq10_mean` (partial)

*Explanation.* This is eq. 1.2.10(2) and (3) with a general table of probabilities $p_k$ in place of $p_{nk}$. The sums are finite for a polynomial. For an infinite series they can be infinite, and then the mean or the variance does not exist.

*Example.* For $G(z) = (1 + z + z^2)/3$ (the values $0, 1, 2$ equally likely), $\mathrm{mean}(G) = (0 + 1 + 2)/3 = 1$, $\sum k^2 p_k = (0 + 1 + 4)/3 = 5/3$, and $\mathrm{var}(G) = 5/3 - 1 = 2/3$.

**Theorem C1.1.2.10.13 (the value at $1$, TAOCP eq. 1.2.10(11)).** If $G(z) = \sum_k p_k z^k$ is a generating function of probabilities, then $G(1) = 1$.

Node: TAAYG65D26 · Lean: `TAOCP.S1_2_10.eq11`, `TAOCP.S1_2_10.eval_one_sum` (partial)

*Explanation.* All outcomes together have probability $1$. This is the test that a guess of a generating function must pass, and it is the one fact that Theorem A needs.

*Example.* $G_4(1) = (6 + 11 + 6 + 1)/24 = 1$, and $G_n(1) = n!/n! = 1$ by eq. 1.2.10(8).

*Proof.* $G(1) = p_0 + p_1 + p_2 + \cdots$, which is the sum of the probabilities of all values, and this is $1$. $\square$

**Theorem C1.1.2.10.14 (the mean is the derivative at $1$, TAOCP eq. 1.2.10(12)).** $\mathrm{mean}(G) = G'(1)$.

Node: TAD1TRG25A · Lean: `TAOCP.S1_2_10.mean`, `TAOCP.S1_2_10.eq10_mean` (partial)

*Explanation.* Differentiation brings down the exponent. When the series is infinite, the derivative at $1$ is read as the limit from the left, and it exists exactly when the mean exists.

*Example.* For $G_4$: $G_4'(z) = (11 + 12 z + 3 z^2)/24$, so $G_4'(1) = 26/24 = 13/12$, the mean found from the definition.

*Proof.* For a polynomial, $G'(z) = \sum_k k p_k z^{k-1}$, and at $z = 1$ this is $\sum_k k p_k$. $\square$

**Theorem C1.1.2.10.15 (the variance by the first two derivatives, TAOCP eq. 1.2.10(13)).** $\mathrm{var}(G) = G''(1) + G'(1) - G'(1)^2$.

Node: TAGKJ1H01A · Lean: `TAOCP.S1_2_10.var`, `TAOCP.S1_2_10.eq13` (partial)

*Explanation.* The second derivative at $1$ is the average of $k(k-1)$, a factorial moment. Adding $G'(1)$ gives the average of $k^2$.

*Example.* For $G_4$: $G_4''(z) = (12 + 6z)/24$, so $G_4''(1) = 18/24 = 3/4$. Then $\mathrm{var} = 3/4 + 13/12 - 169/144 = (108 + 156 - 169)/144 = 95/144$, the value of eq. 1.2.10(3). For $G(z) = (1 + z + z^2)/3$: $G'(1) = 1$, $G''(1) = 2/3$, and $\mathrm{var} = 2/3 + 1 - 1 = 2/3$.

*Proof.* (Exercise 1.2.10-2.) $G''(z) = \sum_k k(k-1) p_k z^{k-2}$, so $G''(1) = \sum_k k^2 p_k - \sum_k k p_k = \sum_k k^2 p_k - G'(1)$. Hence $\sum_k k^2 p_k = G''(1) + G'(1)$. Subtract $\mathrm{mean}(G)^2 = G'(1)^2$ in eq. 1.2.10(10). $\square$

**Theorem C1.1.2.10.16 (the average of $A$, TAOCP eq. 1.2.10(14)).** $A_n = G_n'(1) = H_n - 1$, where $H_n = 1 + \frac{1}{2} + \cdots + \frac{1}{n}$.

Node: TA89E5J489 · Lean: `TAOCP.S1_2_10.eq14`, `TAOCP.S1_2_10.eq2_M`

*Explanation.* The current maximum changes about $\ln n$ times on a random input of $n$ entries, not about $n/2$ or $\sqrt{n}$ times. So on the average the work of step M4 is small next to the $n - 1$ comparisons of step M3. Since $H_n = \ln n + \gamma + O(1/n)$ (Section 1.2.11.2), $A_n = \ln n + \gamma - 1 + O(1/n)$, with $\gamma - 1 \approx -0.4228$.

*Example.* $A_3 = H_3 - 1 = 11/6 - 1 = 5/6$, $A_4 = 25/12 - 1 = 13/12$, $H_{10} = 7381/2520$, so $A_{10} = 4861/2520 \approx 1.9290$. For $n = 1000$, $A_n = H_{1000} - 1 \approx 6.4855$, so the current maximum changes about $6.5$ times in $1000$ entries.

*Proof.* Differentiate eq. 1.2.10(7) with the product rule: $G_n'(z) = \frac{1}{n} G_{n-1}(z) + \frac{z+n-1}{n} G_{n-1}'(z)$. Put $z = 1$. Since $G_{n-1}(1) = 1$ and $\frac{z + n - 1}{n} = 1$ at $z = 1$, the result is $G_n'(1) = \frac{1}{n} + G_{n-1}'(1)$. With $G_1'(1) = 0$, induction on $n$ gives $G_n'(1) = \frac{1}{2} + \cdots + \frac{1}{n} = H_n - 1$. $\square$

**Theorem C1.1.2.10.17 (mean and variance of a product, TAOCP Theorem 1.2.10A).** Let $G$ and $H$ be generating functions with $G(1) = H(1) = 1$ and with two derivatives at $1$. Then $\mathrm{mean}(GH) = \mathrm{mean}(G) + \mathrm{mean}(H)$ and $\mathrm{var}(GH) = \mathrm{var}(G) + \mathrm{var}(H)$. The variance is the one of eq. 1.2.10(13).

Node: TAZGCK2RXE · Lean: `TAOCP.S1_2_10.theoremA_mean`, `TAOCP.S1_2_10.theoremA_var` (partial)

*Explanation.* If two independent random quantities have the generating functions $G$ and $H$, then their sum has the generating function $GH$. The theorem says that the mean and the variance of the sum are the sums of the means and of the variances, which is the familiar fact about independent quantities. The proof here works with the formulas alone: it needs only $G(1) = H(1) = 1$.

*Example.* Take $G(z) = (1 + z)/2$ and $H(z) = (2 + z)/3$. Then $\mathrm{mean}(G) = 1/2$, $\mathrm{var}(G) = 1/4$, $\mathrm{mean}(H) = 1/3$, and $\mathrm{var}(H) = 2/9$ (from $H'' = 0$: $0 + 1/3 - 1/9$). The product is $GH = (2 + 3z + z^2)/6 = G_3$, with mean $5/6 = 1/2 + 1/3$ and variance $17/36 = 1/4 + 2/9$. The check: $9/36 + 8/36 = 17/36$.

*Proof of the mean.* By the product rule, $(GH)'(1) = G'(1) H(1) + G(1) H'(1) = G'(1) + H'(1)$, since $G(1) = H(1) = 1$. The variance is proved under eq. 1.2.10(15). $\square$

**Theorem C1.1.2.10.18 (the variance of a product, TAOCP eq. 1.2.10(15)).** Under the assumptions of Theorem 1.2.10A, $\mathrm{var}(GH) = \mathrm{var}(G) + \mathrm{var}(H)$.

Node: TAVHTPH4AY · Lean: `TAOCP.S1_2_10.theoremA_var` (partial)

*Explanation.* The proof of C1 differentiates the product twice and uses eq. 1.2.10(13). The book gives the same result through the logarithm, as shown under eq. 1.2.10(23): the variance is the second derivative of $\ln G(e^t)$ at $0$, and the logarithm of a product is a sum, so both the mean and the variance, and all the cumulants, add.

*Example.* The variance of $G_n = Q_2 Q_3 \cdots Q_n$ with $Q_k(z) = (z + k - 1)/k$: each $Q_k$ has $Q_k' = 1/k$, $Q_k'' = 0$, so $\mathrm{var}(Q_k) = 1/k - 1/k^2$. For $n = 4$ the sum is $(1/2 - 1/4) + (1/3 - 1/9) + (1/4 - 1/16) = 1/4 + 2/9 + 3/16 = (36 + 32 + 27)/144 = 95/144$. This is $\mathrm{var}(G_4)$.

*Proof.* By the product rule twice, $(GH)'' = G'' H + 2 G' H' + G H''$. At $1$, with $G(1) = H(1) = 1$: $(GH)''(1) = G''(1) + 2G'(1)H'(1) + H''(1)$. Also $(GH)'(1) = G'(1) + H'(1)$. By eq. 1.2.10(13), $\mathrm{var}(GH) = G''(1) + 2G'(1)H'(1) + H''(1) + G'(1) + H'(1) - (G'(1) + H'(1))^2$. Expand the square: $(G' + H')^2 = G'^2 + 2G'H' + H'^2$. The cross terms $2G'H'$ cancel, and the rest is $[G'' + G' - G'^2] + [H'' + H' - H'^2] = \mathrm{var}(G) + \mathrm{var}(H)$. $\square$

**Analysis C1.1.2.10.19 (the min, the average, the maximum and the deviation of $A$, TAOCP eq. 1.2.10(16)).**

$$A = \left(\min 0,\ \mathrm{ave}\ H_n - 1,\ \max n - 1,\ \mathrm{dev}\ \sqrt{H_n - H_n^{(2)}}\right).$$

Node: TAFP8Q7YC6 · Lean: `TAOCP.S1_2_10.eq14`, `TAOCP.S1_2_10.eq16_var`, `TAOCP.S1_2_10.eq3_M`, `TAOCP.S1_2_10.changes_eq_zero_iff`, `TAOCP.S1_2_10.changes_lt`, `TAOCP.S1_2_10.changes_of_pairwise` (partial)

*Explanation.* The least value $0$ happens when $X[n]$ is the largest entry. The greatest value $n - 1$ happens when $X[1] > X[2] > \cdots > X[n]$: then each step finds a larger entry than the last. The mean is eq. 1.2.10(14). The variance is a sum over the factors $Q_k$: $\mathrm{var}(G_n) = \sum_{k=2}^{n} (1/k - 1/k^2)$, and the term $k = 1$ is zero, so the sum from $2$ can be written from $1$: $\sum_{k=1}^{n}(1/k - 1/k^2) = H_n - H_n^{(2)}$, with $H_n^{(2)} = 1 + 1/4 + \cdots + 1/n^2$ of Section 1.2.7. For large $n$, $H_n^{(2)} \to \pi^2/6$, so the variance is $\ln n + \gamma - \pi^2/6 + o(1)$. The deviation grows like $\sqrt{\ln n}$, so $A$ is concentrated near its mean.

*Example.* For $n = 4$: $(\min 0, \mathrm{ave}\ 13/12, \max 3, \mathrm{dev}\ \sqrt{95}/12)$, and $\sqrt{95}/12 \approx 0.812$. For $n = 1000$: $H_{1000} \approx 7.485471$ and $H_{1000}^{(2)} \approx 1.643935$, so the deviation is $\sqrt{5.841536} \approx 2.417$. For $n = 10$ the mean is $4861/2520 \approx 1.9290$, the variance is $H_{10} - H_{10}^{(2)} = 350339/254016 \approx 1.3792$, and the deviation is $1.1744$. Exact counts over all permutations for $n = 1, \ldots, 7$ agree with $H_n - 1$ and $H_n - H_n^{(2)}$, for example $n = 7$ gives the mean $223/140$ and the variance $190699/176400$.

*Proof.* The mean is eq. 1.2.10(14). For the variance, apply eq. 1.2.10(15) to the product $G_n = \prod_{k=2}^n Q_k$ with $Q_k(z) = (z + k - 1)/k$, which satisfies $Q_k(1) = 1$, $Q_k' = 1/k$ and $Q_k'' = 0$. Then $\mathrm{var}(Q_k) = 0 + 1/k - 1/k^2$ by eq. 1.2.10(13). Sum over $k = 2, \ldots, n$, add the zero term for $k = 1$, and split the sum. The extreme values were shown above. $\square$

**Theorem C1.1.2.10.20 (the recursion of the binomial distribution, TAOCP eq. 1.2.10(17)).** Let a coin show heads with probability $p$, let $q = 1 - p$, and let $p_{nk}$ be the probability of $k$ heads in $n$ independent tosses. Then $p_{nk} = p\, p_{n-1,k-1} + q\, p_{n-1,k}$.

Node: TAP1SR9VC2 · Lean: `TAOCP.S1_2_10.eq17`, `TAOCP.S1_2_10.eq17_zero`

*Explanation.* Look at the last toss. With probability $p$ it is a head, and then the first $n - 1$ tosses have $k - 1$ heads. With probability $q$ it is a tail, and they have $k$ heads. The tosses are independent, so the probabilities multiply. The form is the same as that of eq. 1.2.10(4), where $1/n$ and $(n-1)/n$ take the place of $p$ and $q$.

*Example.* Take $p = 1/4$ and $n = 2$. $p_{20} = q^2 = 9/16$, $p_{21} = 2pq = 6/16$, $p_{22} = p^2 = 1/16$. By the recursion, $p_{21} = p \cdot p_{10} + q \cdot p_{11} = \frac{1}{4} \cdot \frac{3}{4} + \frac{3}{4} \cdot \frac{1}{4} = \frac{6}{16}$.

*Proof.* The event "$k$ heads in $n$ tosses" is the disjoint union of "head at toss $n$ and $k - 1$ heads in the first $n - 1$" and "tail at toss $n$ and $k$ heads in the first $n - 1$". By independence, the probabilities of the two parts are $p\, p_{n-1,k-1}$ and $q\, p_{n-1,k}$. $\square$

**Theorem C1.1.2.10.21 (the generating function of the binomial distribution, TAOCP eq. 1.2.10(18)).** $G_n(z) = (q + pz)^n$.

Node: TA9C24E238 · Lean: `TAOCP.S1_2_10.coin`, `TAOCP.S1_2_10.eval_coin`

*Explanation.* This is the binomial theorem in the form of a generating function, and it shows that $p_{nk} = \binom{n}{k} p^k q^{n-k}$ (exercise 1.2.10-4). The number of heads is the sum of $n$ independent counts, each $0$ or $1$ with the generating function $q + pz$.

*Example.* For $n = 20$ and $p = 1/4$, $p_{20,5} = \binom{20}{5} (1/4)^5 (3/4)^{15} = 15504 \cdot 3^{15}/4^{20} = 13904090883/68719476736 \approx 0.20233$. This is the most likely value, and $5$ is also the mean $np$.

*Proof.* As in the proof of eq. 1.2.10(7), multiply eq. 1.2.10(17) by $z^k$ and sum over $k$: $G_n(z) = pz\, G_{n-1}(z) + q\, G_{n-1}(z) = (q + pz)\, G_{n-1}(z)$. With $G_1(z) = q + pz$ (from $p_{10} = q$, $p_{11} = p$), induction gives $G_n(z) = (q + pz)^n$. $\square$

**Theorem C1.1.2.10.22 (the statistics of the number of heads, TAOCP eq. 1.2.10(19)).** The number of heads in $n$ tosses has $(\min 0, \mathrm{ave}\ pn, \max n, \mathrm{dev}\ \sqrt{pqn})$.

Node: TAB875092J · Lean: `TAOCP.S1_2_10.eq19` (partial)

*Explanation.* The mean is $n$ times the chance of a head. The deviation grows like $\sqrt{n}$ while the mean grows like $n$, so the relative spread $\sqrt{q/(pn)}$ shrinks: the number of heads is concentrated near $pn$, which is the law of large numbers in its elementary form. The least value $0$ and the greatest value $n$ are reached (they have the probabilities $q^n$ and $p^n$) when $0 < p < 1$.

*Example.* For $n = 20$ and $p = 1/4$: mean $5$, variance $20 \cdot \frac{1}{4} \cdot \frac{3}{4} = 15/4 = 3.75$, deviation $\sqrt{15}/2 \approx 1.936$. The relative spread is $\sqrt{q/(pn)} = \sqrt{3/20} \approx 0.387$.

*Proof.* The generating function $G_1(z) = q + pz$ has $G_1'(1) = p$ and $G_1''(1) = 0$, so $\mathrm{mean}(G_1) = p$ and $\mathrm{var}(G_1) = p - p^2 = pq$. By Theorem 1.2.10A applied $n - 1$ times to $G_n = G_1^n$, $\mathrm{mean}(G_n) = np$ and $\mathrm{var}(G_n) = npq$. $\square$

**Theorem C1.1.2.10.23 (the generating function of the uniform distribution, TAOCP eq. 1.2.10(20)).** If the values $1, 2, \ldots, n$ are equally likely, the generating function is

$$G(z) = \frac{1}{n}(z + z^2 + \cdots + z^n) = \frac{1}{n} \cdot \frac{z^{n+1} - z}{z - 1}.$$

Node: TA25H78F6R · Lean: `TAOCP.S1_2_10.unif`, `TAOCP.S1_2_10.eq20` (partial)

*Explanation.* The second form is the sum of a finite geometric series. It has the factor $z - 1$ in the denominator, so $G(1)$, $G'(1)$ and $G''(1)$ come out as the ratio $0/0$ and need a limit. The next theorem avoids this.

*Example.* For $n = 4$: $G(z) = (z + z^2 + z^3 + z^4)/4$, and $(z^5 - z)/(4(z - 1)) = z(z^4 - 1)/(4(z - 1)) = z(z^3 + z^2 + z + 1)/4$, the same polynomial.

*Proof.* Each of the $n$ values has the probability $1/n$, so $G(z) = \frac{1}{n} \sum_{k=1}^{n} z^k$. The geometric sum is $\sum_{k=1}^n z^k = z \cdot \frac{z^n - 1}{z - 1} = \frac{z^{n+1} - z}{z - 1}$ for $z \ne 1$. $\square$

**Theorem C1.1.2.10.24 (the Taylor series at $1$, TAOCP eq. 1.2.10(21)).** If $G$ is a polynomial or a convergent power series near $1$, then

$$G(1 + z) = G(1) + G'(1) z + \frac{G''(1)}{2!} z^2 + \cdots.$$

Node: TA48NMJNPG · Lean: not yet stated

*Explanation.* This is Taylor's theorem at the point $1$. It gives the use of $G(1 + z)$: replace $z$ by $1 + z$ in the formula for $G$, expand it, and read the first coefficients. The coefficient of $z$ is $G'(1)$. The coefficient of $z^2$ is $G''(1)/2$. No limit is needed.

*Example.* For $G_3(z) = (z^2 + 3z + 2)/6$: $G_3(1 + z) = ((1 + z)^2 + 3(1 + z) + 2)/6 = (6 + 5z + z^2)/6 = 1 + \frac{5}{6} z + \frac{1}{6} z^2$. So $G_3'(1) = 5/6$ and $G_3''(1) = 2 \cdot \frac{1}{6} = 1/3$.

*Proof.* For a polynomial of degree $d$, the Taylor expansion at $1$ ends at $z^d$ and is exact. It follows from the binomial theorem: $(1 + z)^k = \sum_j \binom{k}{j} z^j$, so the coefficient of $z^j$ in $G(1 + z) = \sum_k p_k (1 + z)^k$ is $\sum_k p_k \binom{k}{j}$. For $j = 0$ this is $G(1)$. For $j = 1$ it is $\sum_k k p_k = G'(1)$, and for $j = 2$ it is $\sum_k \binom{k}{2} p_k = G''(1)/2$. $\square$

**Theorem C1.1.2.10.25 (the statistics of the uniform distribution, TAOCP eq. 1.2.10(22)).** For equally likely values $1, \ldots, n$,

$$\left(\min 1,\ \mathrm{ave}\ \frac{n+1}{2},\ \max n,\ \mathrm{dev}\ \sqrt{\frac{(n+1)(n-1)}{12}}\right).$$

Node: TA65GVJ49X · Lean: `TAOCP.S1_2_10.eq22_derivs`, `TAOCP.S1_2_10.eq22` (partial)

*Explanation.* The mean is the middle of the range. The deviation is about $0.289 n$ for large $n$, since $1/\sqrt{12} \approx 0.2887$. The spread is a fixed share of the range, so a single sample says little about the next. The book calls this an unstable situation.

*Example.* For $n = 10$: mean $5.5$, variance $99/12 = 8.25$, deviation $\approx 2.872$. For a die ($n = 6$) the deviation is $\sqrt{35/12} \approx 1.708$, as in the first example of this section.

*Proof.* By eq. 1.2.10(20), $G(1 + z) = \frac{1}{n} \cdot \frac{(1 + z)^{n+1} - (1 + z)}{z}$, since $z + 1 - 1 = z$ is the denominator after the shift. Expand $(1 + z)^{n+1} = 1 + (n+1) z + \binom{n+1}{2} z^2 + \binom{n+1}{3} z^3 + \cdots$. Subtract $1 + z$ and divide by $z$: $G(1 + z) = \frac{1}{n}\bigl(n + \binom{n+1}{2} z + \binom{n+1}{3} z^2 + \cdots\bigr)$. The first coefficient is $1$. The next two are $\binom{n+1}{2}/n = (n+1)/2$ and $\binom{n+1}{3}/n = (n+1)(n-1)/6$. By eq. 1.2.10(21), $G'(1) = (n+1)/2$ and $G''(1) = 2 \cdot (n+1)(n-1)/6 = (n+1)(n-1)/3$. Then $\mathrm{var} = \frac{(n+1)(n-1)}{3} + \frac{n+1}{2} - \frac{(n+1)^2}{4} = \frac{n+1}{12}\bigl(4(n-1) + 6 - 3(n+1)\bigr) = \frac{(n+1)(n-1)}{12}$. $\square$

**Definition C1.1.2.10.26 (the cumulants, TAOCP eq. 1.2.10(23)).** The cumulants $\kappa_1, \kappa_2, \kappa_3, \ldots$ of a generating function $G$ with $G(1) = 1$ are defined by the series

$$\frac{\kappa_1 t}{1!} + \frac{\kappa_2 t^2}{2!} + \frac{\kappa_3 t^3}{3!} + \cdots = \ln G(e^t).$$

Node: TARFKMZAQD · Lean: not yet stated

*Explanation.* The cumulants (also called semi-invariants) are the derivatives of $\ln G(e^t)$ at $t = 0$. The first is the mean, the second is the variance, and the third is a measure of the skew. They have two properties. They add under the product of generating functions, since the logarithm turns a product into a sum: this holds for all the $\kappa_n$, and Theorem 1.2.10A is the case $n = 1, 2$. A distribution is normal when all its cumulants after the second are zero.

*Example.* For the Bernoulli factor $Q_k(z) = (z + k - 1)/k$ the third cumulant is $\kappa_3 = \frac{1}{k}(1 - \frac{1}{k})(1 - \frac{2}{k})$, the third cumulant of a coin with $p = 1/k$ (exercise 1.2.10-6). By additivity, the third cumulant of $A$ for $n = 4$ is $0 + \frac{2}{27} + \frac{3}{32} = \frac{145}{864}$. This agrees with the formula $\kappa_3 = M_3 - 3 M_1 M_2 + 2 M_1^3$ from the moments $M_1 = 13/12$, $M_2 = 11/6$, $M_3 = 43/12$ of the distribution of $A$ for $n = 4$, computed exactly.

*Proof of $\kappa_1$ and $\kappa_2$.* Let $L(t) = \ln G(e^t)$. By the chain rule, $L'(t) = \frac{e^t G'(e^t)}{G(e^t)}$, and at $t = 0$ this is $G'(1)/G(1) = G'(1)$. Differentiating again: $L''(t) = \frac{e^{2t} G''(e^t)}{G(e^t)} + \frac{e^t G'(e^t)}{G(e^t)} - \frac{e^{2t} G'(e^t)^2}{G(e^t)^2}$, and at $t = 0$ this is $G''(1) + G'(1) - G'(1)^2$. So $\kappa_1 = \mathrm{mean}(G)$ and $\kappa_2 = \mathrm{var}(G)$ (this is a second proof of eq. 1.2.10(13)). For a product, $\ln (GH)(e^t) = \ln G(e^t) + \ln H(e^t)$, so each cumulant of $GH$ is the sum of the cumulants of $G$ and $H$. $\square$

**Theorem C1.1.2.10.27 (a tail bound from below, TAOCP eq. 1.2.10(24)).** If the nonnegative integer quantity $X$ has the generating function $G(z)$, then for every real $r$ and every $x$ with $0 < x \le 1$,

$$\Pr(X \le r) \le x^{-r}\, G(x).$$

Node: TAGHCHPQPW · Lean: `TAOCP.S1_2_10.eq24` (partial)

*Explanation.* The inequality holds for each $x$ in the range, so the best bound is the smallest value of the right side. An exact minimum is often hard to find, and a value of $x$ near the minimum gives a good bound. The idea is that for $x \le 1$, the power $x^k$ is large for small $k$, so the terms $k \le r$ have a big share of the sum $G(x)$.

*Example.* Let $X$ be the number of heads in $20$ tosses with $p = 1/4$, so $G(x) = (0.75 + 0.25x)^{20}$. The true value of $\Pr(X \le 1)$ is $0.024313$. The bound $x^{-1}(0.75 + 0.25x)^{20}$ equals $0.0611$ at $x = 0.1$, $0.0576$ at $x = 0.2$, and $0.0711$ at $x = 0.3$. The derivative of its logarithm, $-r/x + np/(q + px)$, is zero at $x = rq/(p(n - r)) = 3/19 \approx 0.158$, where the bound is $0.0560$. The best bound is about $2.3$ times the true value, but it is simple and it is valid for each $r$.

*Proof.* For $k \le r$ and $0 < x \le 1$, $x^{k - r} \ge 1$. So $\Pr(X \le r) = \sum_{k \le r} p_k \le \sum_{k \le r} p_k x^{k-r}$. The terms with $k > r$ are nonnegative, so $\sum_{k \le r} p_k x^{k - r} \le \sum_{k} p_k x^{k - r} = x^{-r} G(x)$. $\square$

**Theorem C1.1.2.10.28 (a tail bound from above, TAOCP eq. 1.2.10(25)).** Under the same assumptions, for every real $r$ and every $x \ge 1$,

$$\Pr(X \ge r) \le x^{-r}\, G(x).$$

Node: TAHY3MSH7A · Lean: `TAOCP.S1_2_10.eq25` (partial)

*Explanation.* This is the mirror of eq. 1.2.10(24). For $x \ge 1$ the power $x^k$ is large for large $k$. The method is the one that gives the Chernoff bounds. Exercise 1.2.10-21 uses it to prove $\Pr(X \ge n(p + \epsilon)) \le e^{-\epsilon^2 n/(2q)}$ for the binomial distribution.

*Example.* Take the same $X$ and $r = 10$. The true value of $\Pr(X \ge 10)$ is $0.013864$. The bound $x^{-10}(0.75 + 0.25x)^{20}$ is $0.0847$ at $x = 2$, $0.0612$ at $x = 2.5$, $0.0563$ at $x = 3$, and $0.0692$ at $x = 4$. The best $x$ is $rq/(p(n - r)) = 3$, so the best bound is $0.0563$, about $4.1$ times the true value.

*Proof.* For $k \ge r$ and $x \ge 1$, $x^{k - r} \ge 1$. So $\Pr(X \ge r) = \sum_{k \ge r} p_k \le \sum_{k \ge r} p_k x^{k-r} \le \sum_k p_k x^{k-r} = x^{-r} G(x)$, since the added terms are nonnegative. $\square$

### Algorithms and programs

**Algorithm C1.1.2.10.29 (find the maximum, TAOCP Algorithm 1.2.10M).** The input is a table $X[1], \ldots, X[n]$ with $n \ge 1$. The output is a pair $(m, j)$ with $m = X[j] = \max_i X[i]$. When the maximum occurs more than once, $j$ is its last position.

Node: TA2D92P953 · Lean: `TAOCP.S1_2_10.runM`, `TAOCP.S1_2_10.runM_eq`, `TAOCP.S1_2_10.changes`, `TAOCP.S1_2_10.chgAux` (partial)

*The idea.* Scan the table from the end. Keep the largest entry seen so far and its index. Replace them only when a strictly larger entry comes. Because the scan goes from the end and the test is strict, the kept index is the largest among the positions of the maximum.

*The steps.*

```text
FindMax(X, n):                          -- n >= 1
  j := n;  k := n - 1;  m := X[n]
  while k > 0:
    if X[k] > m:
      j := k;  m := X[k]                -- a new current maximum
    k := k - 1
  return (m, j)
```

*A worked run.* Take $n = 6$ and $X = (4, 9, 2, 9, 5, 7)$. This input has a repeated entry, so it also shows the rule for ties.

| State at the test | $k$ | $X[k]$ | $m$ | $j$ | Action |
|---|---|---|---|---|---|
| start | 5 | 5 | 7 | 6 | $5 \le 7$, keep |
| 2nd | 4 | 9 | 7 | 6 | $9 > 7$, so $m := 9$, $j := 4$ |
| 3rd | 3 | 2 | 9 | 4 | keep |
| 4th | 2 | 9 | 9 | 4 | $9 \le 9$, keep (the tie does not move $j$) |
| 5th | 1 | 4 | 9 | 4 | keep |
| end | 0 | | 9 | 4 | return $(9, 4)$ |

The result is $(9, 4)$ with $A = 1$. The project has no Lean definition of Algorithm 1.2.10M yet, so there is no `#eval` to show.

*Correctness.* Let $J$ be the statement: $k < j \le n$, $m = X[j]$, $m \ge X[i]$ for $k < i \le n$, and $m > X[i]$ for $j < i \le n$. $J$ holds at the first test of the loop, with $k = n - 1$ and $j = n$: the range $k < i \le n$ is $\{n\}$, and the strict range $j < i \le n$ is empty. Suppose that $J$ holds and $k > 0$. If $X[k] > m$, the body sets $j := k$ and $m := X[k]$. Now $m$ is larger than $X[i]$ for $k < i \le n$, so the strict range $j < i \le n$ holds with the new $j$ and the weak range $k \le i \le n$ holds. After $k := k - 1$, the statement $J$ holds again with the new $k$. If $X[k] \le m$, then $j$ and $m$ do not change, and $m \ge X[i]$ now holds for $k \le i \le n$. The strict range $j < i \le n$ does not contain $k$, since $k < j$. After $k := k - 1$, $J$ holds. When the loop ends, $k = 0$, and $J$ says that $m = X[j] \ge X[i]$ for all $1 \le i \le n$, with strict inequality after $j$. So $m$ is the maximum, and $j$ is the largest index at which the maximum occurs.

*Termination.* The variable $k$ is an integer that falls by $1$ at each pass of the loop and the loop ends when $k = 0$. So there are exactly $n - 1$ passes.

*Cost.* See the next block.

**Analysis C1.1.2.10.30 (the running time of Algorithm M, TAOCP Section 1.2.10, Fig. 9).** The table of the counts of the steps of Algorithm M is: M1 once, M2 $n$ times, M3 $n - 1$ times, M4 $A$ times, and M5 $n - 1$ times.

Node: TAV36Q7KCT · Lean: not yet stated

*The idea.* Each step of the algorithm has a count. If the time of a step on a given machine is $t_i$, the total time is the sum of the counts times the times. All counts except the count of M4 are fixed by $n$, so only $A$ must be analyzed. The counts are tied by Kirchhoff's first law: at each box, the flow in equals the flow out.

*Proof of the counts.* The five steps of Algorithm M, in order, are the set-up (M1), the test for the end (M2), the comparison (M3), the change of $m$ (M4) and the decrement of $k$ (M5). Step M2 is reached once from M1, and once from M5 after each pass, and the loop makes $n - 1$ passes (the termination argument above, with $k$ from $n - 1$ to $1$). So M2 runs $n$ times, M3 runs $n - 1$ times, M5 runs $n - 1$ times (it follows each M3 either directly or after M4), and M4 runs $A$ times by the definition of $A$. Kirchhoff: the flow out of M3 is $(n - 1) = A + (n - 1 - A)$ (to M4, and past it to M5); the flow into M5 is the same $(n - 1 - A) + A$.

*Cost.* The total time is $T = t_1 + n t_2 + (n - 1) t_3 + A t_4 + (n - 1) t_5$. For a machine where each step takes one unit, $T = 3n - 1 + A$. The minimum is $3n - 1$ at $A = 0$, the maximum is $4n - 2$ at $A = n - 1$, and the average is $3n - 2 + H_n$ by eq. 1.2.10(14). The deviation of $T$ is the deviation of $A$, since $T - A$ is fixed, and so the time of the algorithm is $(\min 3n - 1, \mathrm{ave}\ 3n - 2 + H_n, \max 4n - 2, \mathrm{dev}\ \sqrt{H_n - H_n^{(2)}})$. In the worked run above ($n = 6$, $A = 1$), the counts are $1, 6, 5, 1, 5$ and the total is $18 = 3 \cdot 6 - 1 + 1$. For $n = 1000$ the average is $3000 - 2 + 7.485 \approx 3005.5$ units, and the deviation is $2.417$: nearly all of the time is the fixed part. Program 1.3.2M is Algorithm M in MIX, and Section 1.3.2 repeats this analysis with the times of the MIX instructions.

### The exercises

The table has the exercises of Section 1.2.10. The kind is the class of spec 06.3, and the indexer of S0 fixes it in the map.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.2.10-1 | 10 |  | K3 | not yet stated | X1, 1.2.10-1 |
| 1.2.10-2 | 16 | HM | K1 | not yet stated | X1, 1.2.10-2 |
| 1.2.10-3 | 15 | M | K3 | not yet stated | X1, 1.2.10-3 |
| 1.2.10-4 | 10 | M | K3 | not yet stated | X1, 1.2.10-4 |
| 1.2.10-5 | 13 | M | K3 | not yet stated | X1, 1.2.10-5 |
| 1.2.10-6 | 27 | HM | K3 | not yet stated | X1, 1.2.10-6 |
| 1.2.10-7 | 27 | ▶ M | K7 | not yet stated | X1, 1.2.10-7 |
| 1.2.10-8 | 20 | ▶ M | K3 | not yet stated | X1, 1.2.10-8 |
| 1.2.10-9 | 25 | M | K3 | not yet stated | X1, 1.2.10-9 |
| 1.2.10-10 | 20 | M | K7 | not yet stated | X1, 1.2.10-10 |
| 1.2.10-11 | 15 | ▶ M | K3 | not yet stated | X1, 1.2.10-11 |
| 1.2.10-12 | 21 | HM | K1 | not yet stated | X1, 1.2.10-12 |
| 1.2.10-13 | 38 | HM | K1 | not yet stated | X1, 1.2.10-13 |
| 1.2.10-14 | 30 | HM | K1 | not yet stated | X1, 1.2.10-14 |
| 1.2.10-15 | 23 | HM | K1 | not yet stated | X1, 1.2.10-15 |
| 1.2.10-16 | 25 | M | K3 | not yet stated | X1, 1.2.10-16 |
| 1.2.10-17 | 27 | ▶ M | K1 | not yet stated | X1, 1.2.10-17 |
| 1.2.10-18 | 28 | M | K1 | not yet stated | X1, 1.2.10-18 |
| 1.2.10-19 | 21 | M | K1 | not yet stated | X1, 1.2.10-19 |
| 1.2.10-20 | 22 | ▶ M | K1 | not yet stated | X1, 1.2.10-20 |
| 1.2.10-21 | 21 | ▶ HM | K1 | not yet stated | X1, 1.2.10-21 |
| 1.2.10-22 | 22 | ▶ HM | K1 | not yet stated | X1, 1.2.10-22 |

The order to do them: start with 1.2.10-1 and 3, which use the formulas of the section directly. Then do 1.2.10-4, 5 and 2, the coin and the formula for the variance. Exercises 1.2.10-7 to 10 change the model of the input in steps, from repeated values to a random choice from a set: do them in this order, since each uses the one before. Exercise 1.2.10-11 and 16 to 17 are short exercises on generating functions. Exercise 1.2.10-6 and 12 are about the cumulants of eq. 1.2.10(23). Exercises 1.2.10-13 to 15 prove that distributions approach the normal distribution and need Fourier analysis. Exercises 1.2.10-21 and 22 use the tail bounds of eqs. (24) and (25). Exercises 1.2.10-19 and 20 are about records of permutations.

### Lean

The Lean code of tamnd/taocp-lean at main has the file `TAOCP/V1/S1_2_10.lean`, in the namespace `TAOCP.S1_2_10`. It states eqs. (1) to (20), (22), (24) and (25), Theorem A, the statistics of Algorithm M and a model of the algorithm. The Node lines name the declarations. Where the Lean statement is weaker, the Node line says "partial". Chebyshev's inequality is `ProbabilityTheory.meas_ge_le_variance_div_sq` of Mathlib, and its statement bounds the chance with a weak inequality, so it is a little weaker than the strict form of the section.

Not yet stated: the notation for a random quantity, the Taylor series at $1$ (eq. (21)), the cumulants (eq. (23)) and the running time of Algorithm M with its step counts.

The model of Lean is a finite exact model, so the points where it differs from the book are these.

- The probabilities are rational numbers. `TAOCP.S1_2_10.prob n k` is the number of permutations of $0, \ldots, n - 1$ with $A = k$, divided by $n!$. The generating functions are polynomials over `ℚ`, `TAOCP.S1_2_10.pgf`, not power series, and the sum of `pgf n` stops at $k = n - 1$.
- Eq. (4) is stated for $n \ge 1$ with $n + 1$ in place of $n$, in two parts: `TAOCP.S1_2_10.eq4_zero` for $A = 0$ and `TAOCP.S1_2_10.eq4_succ` for $A = k + 1$. The case of a negative $k$ is not stated. `TAOCP.S1_2_10.N_cons_zero` and `TAOCP.S1_2_10.N_cons_succ` are the same step as a count of permutations.
- Eq. (5) is stated for natural $k$, and it does not say that $p_{nk} = 0$ for $k < 0$. `TAOCP.S1_2_10.prob_eq_zero` says that $p_{nk} = 0$ for $k \ge n$.
- Eq. (7) is `TAOCP.S1_2_10.eq7`, with the factor `TAOCP.S1_2_10.Q`.
- Eqs. (10) to (13) are for polynomials over `ℚ`: `TAOCP.S1_2_10.mean` is $G'(1)$ and `TAOCP.S1_2_10.var` is $G''(1) + G'(1) - G'(1)^2$. Eq. (11) is stated for `pgf n`, and `TAOCP.S1_2_10.eval_one_sum` states it for a polynomial with the coefficients $p_k$.
- Theorem A and eq. (15) are for two polynomials with $G(1) = H(1) = 1$. The book allows each function that has two derivatives at $1$.
- Eq. (16): the mean is `TAOCP.S1_2_10.eq14` and the variance is `TAOCP.S1_2_10.eq16_var`, with $H_n - H_n^{(2)}$. The minimum $0$ and the maximum $n - 1$ are `TAOCP.S1_2_10.changes_eq_zero_iff`, `TAOCP.S1_2_10.changes_lt` and `TAOCP.S1_2_10.changes_of_pairwise`. The deviation as a square root is not stated.
- Eqs. (19) and (22) state the mean and the variance only. Eq. (20) has no division: $(z - 1) G(z) = (z^{n+1} - z)/n$.
- Eqs. (24) and (25) are for $p_k \ge 0$ with $k < N$ and a natural bound $r$. The book has a real $r$.
- Algorithm M is `TAOCP.S1_2_10.runM`, on a list of natural numbers. The list is $X[n], X[n-1], \ldots, X[1]$ in the order of the scan. It returns the maximum and the count $A$, and not the position $j$. `TAOCP.S1_2_10.runM_eq` shows that the result is the fold of `max` and `TAOCP.S1_2_10.chgAux`.

The Mathlib names that the statements use are `harmonic` for $H_n$, `Polynomial.derivative` for the derivatives at $1$ and `TAOCP.stirling1` for the Stirling numbers of the first kind. The statements of `TAOCP.S1_2_10.eq3_M` and `TAOCP.S1_2_10.eq2_M` use the finite uniform model, and a bridge to `ProbabilityTheory.variance` is not stated.

### Notes and history

The inequality in the section is named after P. L. Chebyshev, but J. Bienaymé found it earlier (1853), and the book gives this credit. The cumulants (semi-invariants) were introduced by T. N. Thiele (1889). The approach of the normal distribution by the binomial distribution is the theorem of A. de Moivre (1733), later improved by P. S. Laplace. The generating function of the number of left-to-right maxima, a product of linear factors, is the simplest case of the family of Stirling-number distributions that also count cycles of permutations.

The number $A$ of Algorithm M is the number of records of a random permutation, and its mean $H_n - 1$ is one of the standard examples of the harmonic numbers in the analysis of algorithms. The same distribution counts the cycles of a random permutation (eq. 1.2.10(9)) and the changes in a random scan for a minimum.

The tail bounds (24) and (25) are the method of S. N. Bernstein and of H. Chernoff: choose the parameter $x$ to make the bound small. Exercise 1.2.10-22 gives the form that applies to a sum of independent unequal coins.

The project has no errata of Section 1.2.10 to report.
