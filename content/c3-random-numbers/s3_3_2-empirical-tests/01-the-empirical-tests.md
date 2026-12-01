---
title: The empirical tests
follows: "3.3.2"
nodes: [3.3.2-def-frequency, 3.3.2-def-serial, Algorithm 3.3.2G, 3.3.2-thm-gap, 3.3.2-def-poker, 3.3.2-thm-poker, Algorithm 3.3.2C, 3.3.2-thm-coupon, Algorithm 3.3.2P, 3.3.2-thm-rank, 3.3.2-def-runs, 3.3.2-thm-runs-mean, 3.3.2-def-max, 3.3.2-thm-max, 3.3.2-thm-collision, Algorithm 3.3.2S, 3.3.2-def-birthday, 3.3.2-thm-lag, 3.3.2-def-correlation, 3.3.2-thm-correlation, 3.3.2-def-subsequence, 3.3.2-thm-subsequence]
sources: [Knu97]
reads_with: []
requires: [P2, P4, C3.1, C3.3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The empirical tests

### Overview

An empirical test takes a long piece of the output of a generator and compares one derived count with its law for a truly random input. Section 3.3.2 of TAOCP describes eleven such tests and, for each, the law that the comparison needs. The input is a sequence $U_0,U_1,\ldots$ of numbers that purport to be independent and uniform on $[0,1)$, and often the sequence $Y_n=\lfloor dU_n\rfloor$ of integers that purport to be independent and uniform on $\{0,\ldots,d-1\}$. Most of the tests count the observations in classes and use the chi-square test of Section 3.3.1. A few use the Kolmogorov-Smirnov test, and the collision, birthday spacings and run tests need their own laws. This chapter derives each law, gives the algorithms that collect the data, and checks the tables by program.

### The ideas

**Reduce to counting.** Each test defines a class for each observation, with a known probability, and the observations are independent. Then the counts have a multinomial law and the chi-square statistic applies. The work of a test is in finding the classes and their probabilities: the gap lengths are geometric, the number of distinct values among $k$ is given by Stirling numbers, the first time that all $d$ values have appeared is given by Stirling numbers one step back.

**Use disjoint blocks.** If the observations are built from overlapping parts of the sequence, they are not independent and the law fails. All tests below form their observations from disjoint blocks, except the run test, where dependence is unavoidable and is treated by a covariance matrix.

**Few observations in many classes.** When the number of classes is much larger than the number of observations, the chi-square test is not valid. The collision test counts, instead, the observations that fall in an occupied class, and the birthday spacings test counts coincidences among the gaps between sorted values.

**Each test sees one weakness.** A generator that passes the frequency test can fail the serial test, and the lagged additive generators pass almost all the tests and fail the birthday spacings test. The tests are not redundant, and a generator must pass the ones that match its use.

### Definitions, results and proofs

**Lemma C3.3.3.2.1 (the integer sequence, TAOCP eq. 3.3.2-(3)).** If $U_0,U_1,\ldots$ are independent and uniform on $[0,1)$ and $d\ge1$ is an integer, then $Y_n=\lfloor dU_n\rfloor$ are independent and uniform on $\{0,1,\ldots,d-1\}$.

Node: 3.3.2-(3) · Lean: not yet stated

*Explanation.* This is why a test of integers is a test of reals with a coarser grid. The number $d$ is chosen for convenience, such as $64$ so that $Y_n$ is the leading six bits. It must be large enough that the test is meaningful and small enough that the counts are not too small.

*Example.* For $d=4$ the number $U=0.62$ gives $Y=\lfloor2.48\rfloor=2$, and $U=0.999$ gives $3$.

*Proof.* $Y_n=r$ iff $r/d\le U_n<(r+1)/d$, an interval of length $1/d$, so $\Pr(Y_n=r)=1/d$. Each $Y_n$ is a function of $U_n$ alone, and functions of independent variables are independent. $\blacksquare$

**Definition C3.3.3.2.2 (the frequency test, TAOCP 3.3.2-def-frequency).** The frequency test has two forms. For the reals, apply the Kolmogorov-Smirnov test with $F(x)=x$ on $[0,1]$ to $U_0,\ldots,U_{n-1}$. For the integers, count how many times each value $r$, $0\le r<d$, occurs among $Y_0,\ldots,Y_{n-1}$ and apply the chi-square test with $k=d$ classes and $p_s=1/d$.

Node: 3.3.2-def-frequency · Lean: not yet stated

*Explanation.* The theory is that of Section 3.3.1 and the lemma above: the counts are multinomial. Both a count that is too far from $n/d$ and a count that is too close are evidence against the sequence, because the percentile of $V$ is read on both tails.

*Example.* Take $X_{j+1}=(77X_j+1) \bmod 256$ with $X_0=0$. By the full-period conditions of Section 3.2.1.2 the $256$ values $X_0,\ldots,X_{255}$ are all the residues. With $d=16$ and $Y=\lfloor X/16\rfloor$, $n=256$, every count is $16$, and $V=0$. A program checked it. The percentile of $V=0$ is $0$: the sequence is far too regular. A good sequence has a $V$ near $d-1=15$.

**Definition C3.3.3.2.3 (the serial test, TAOCP 3.3.2-def-serial).** Take $n$ disjoint pairs $(Y_{2j},Y_{2j+1})$, $0\le j<n$, count each pair $(q,r)$ with $0\le q,r<d$, and apply the chi-square test with $k=d^2$ classes and $p=1/d^2$. The number of pairs $n$ should be at least $5d^2$.

Node: 3.3.2-def-serial · Lean: not yet stated

*Explanation.* The pairs are the observations, and they are independent because they use disjoint terms. The test finds a dependence between a number and its successor that the frequency test does not see. The same idea with triples needs $d^3$ classes and so a much smaller $d$. Exercise 3.3.2-1 asks why the pairs must not overlap, and Exercise 3.3.2-2 asks for the generalization to triples.

*Example.* Take the same sequence $X_{j+1}=(77X_j+1) \bmod 256$, with $d=4$ and $Y=\lfloor X/64\rfloor$. The first $256$ terms give $n=128$ pairs and $k=16$ classes with expectation $8$. The counts of the pairs $(q,q)$ are $13$ each, and the counts of the pairs $(q,r)$ with $r\ne q$ are $6$ or $7$. So $V=4\cdot\frac{25}{8}+8\cdot\frac18+4\cdot\frac18=12.5+4+0.5=17.0$, as a program confirmed (the $4$ classes at count $13$ contribute $4\cdot25/8=12.5$, the $8$ classes at count $6$ contribute $8\cdot4/8=4$, the $4$ classes at count $7$ contribute $4\cdot1/8=0.5$). With $\nu=15$ the percentile is $0.68$: ordinary, although the pair $(q,q)$ is clearly preferred. The test does not catch a fault that is spread over classes with a small count.

*Proof of independence.* The pair $(Y_{2j},Y_{2j+1})$ is a function of $U_{2j},U_{2j+1}$ alone, so the $n$ pairs are independent, and each of the $d^2$ values has the probability $1/d\cdot1/d$ by the lemma. $\blacksquare$

**Algorithm C3.3.3.2.4 (data for the gap test, TAOCP Algorithm 3.3.2G).** Input: numbers $U_1,U_2,\ldots$, two bounds $0\le\alpha<\beta\le1$, a number $n$ of gaps and a cap $t$. Output: counts $\mathrm{COUNT}[0..t]$ of the gaps of length $0,1,\ldots,t-1$ and of length $\ge t$.

Node: Algorithm 3.3.2G · Lean: not yet stated

*The idea.* A gap is a stretch of numbers outside $[\alpha,\beta)$ that ends at a number inside. Its length is the number of numbers outside. Scan, count the outsiders, and record the count when an insider is met.

*The steps.*

```text
COUNT[0..t] <- 0 ; s <- 0 ; r <- 0 ; j <- 0
while s < n:
    j <- j + 1
    if alpha <= U[j] < beta:
        COUNT[min(r, t)] <- COUNT[min(r, t)] + 1
        s <- s + 1 ; r <- 0
    else:
        r <- r + 1
```

*A worked run.* Take $\alpha=0$, $\beta=\frac14$, $n=5$, $t=3$ and the numbers $0.62,0.08,0.91,0.77,0.15,0.55,0.42,0.23,0.88,0.05,0.71,0.19$. The first number is outside and the second is inside: a gap of length $1$. Then $0.91,0.77$ are outside and $0.15$ is inside: length $2$. Then $0.55,0.42$ outside and $0.23$ inside: length $2$. Then $0.88$ outside and $0.05$ inside: length $1$. Then $0.71$ outside and $0.19$ inside: length $1$. The counts are $\mathrm{COUNT}=(0,3,2,0)$ for lengths $0,1,2,\ge3$.

*Correctness.* Invariant: at the top of the loop $r$ is the number of numbers outside the interval since the last number inside (or since the start), and $s$ is the number of gaps recorded. When an insider is met, the gap that ends there has length $r$, which is recorded in the cell $\min(r,t)$. The loop stops at the $n$th gap.

*Cost.* One comparison pair per number, and $n/p$ numbers on average where $p=\beta-\alpha$. On a bad sequence the loop need not end, for example if no number lies in $[\alpha,\beta)$.

**Theorem C3.3.3.2.5 (the probabilities of the gap lengths, TAOCP eq. 3.3.2-(4)).** For independent uniform $U_j$ and $p=\beta-\alpha$, the $n$ gap lengths found by the algorithm are independent, and each has the length $r$ with probability $p(1-p)^r$. So $\mathrm{COUNT}[0..t]$ has the multinomial law with the class probabilities $p_r=p(1-p)^r$ for $0\le r<t$ and $p_t=(1-p)^t$.

Node: 3.3.2-thm-gap · Lean: not yet stated

*Explanation.* This reduces the gap test to the chi-square test with $k=t+1$ classes. The numbers $n$ and $t$ are chosen so that each expected count $np_r$ is at least $5$. The special case $(\alpha,\beta)=(0,\frac12)$ gives the "runs above the mean" test.

*Example.* For $p=\frac14$ and $t=5$ the probabilities are $0.25,0.1875,0.1406,0.1055,0.0791$ for $r=0,\ldots,4$ and $0.2373$ for $r\ge5$; they sum to $1$.

*Proof.* The events $B_j=\{\alpha\le U_j<\beta\}$ are independent with probability $p$. A gap of length $r$ is $r$ failures and then one success. The positions of the successes are stopping times, and after each of them the later events are independent of the earlier ones and again independent with probability $p$. So the lengths of the successive gaps are independent, and the probability that a gap has the length $r$ is $(1-p)^rp$. The probability of a length $\ge t$ is $(1-p)^t$, because the first $t$ numbers are all outside; and $\sum_{r<t}p(1-p)^r+(1-p)^t=1$ by the geometric sum. $\blacksquare$

**Definition C3.3.3.2.6 (the poker test, TAOCP 3.3.2-def-poker).** Cut the sequence $Y$ into $n$ disjoint groups of $k$ numbers. Count the groups by the number $r$ of distinct values they contain, and apply the chi-square test with the class probabilities of the next theorem. Classes of small probability are lumped together first. The classical poker test counts the patterns of the multiset of values, such as a pair or a full house.

Node: 3.3.2-def-poker · Lean: not yet stated

*Explanation.* The number of distinct values is a count that depends on the whole group. It is easier to compute than the patterns and nearly as sensitive. For $k=5$ it distinguishes five classes, and the classes $r=1$ and $r=2$ are usually lumped, because they are so rare.

*Example.* For $d=10$ and the group $(3,1,3,7,2)$ the number of distinct values is $4$, which is a pair.

**Theorem C3.3.3.2.7 (the law of the number of distinct values, TAOCP eq. 3.3.2-(5)).** For independent uniform $Y_1,\ldots,Y_k$ on $\{0,\ldots,d-1\}$ the probability of exactly $r$ distinct values is
$$p_r=\frac{d(d-1)\cdots(d-r+1)}{d^k}\Bigl\{{k\atop r}\Bigr\},$$

Node: 3.3.2-thm-poker · Lean: not yet stated

*Explanation.* Where the Stirling number $\{k\atop r\}$ is the number of partitions of a $k$-set into $r$ nonempty parts. It satisfies $\{k\atop r\}=r\{k-1\atop r\}+\{k-1\atop r-1\}$ with $\{0\atop0\}=1$. The proof counts the $d^k$ equally likely $k$-tuples. The formula for the probabilities in the seven-pattern poker test comes from the same count, with the sizes of the blocks.

*Example.* For $d=10$ and $k=5$: $p_5=\frac{10\cdot9\cdot8\cdot7\cdot6}{10^5}=0.3024$; $p_4=\frac{5040}{10^5}\cdot10=0.504$; $p_3=0.18$; $p_2=0.0135$; $p_1=0.0001$. The sum is $1$. A program counted all $10^5$ groups and found the patterns of the table, in which the pattern is the list of the numbers of equal values.

| pattern | groups | probability |
|---|---|---|
| all different $(1,1,1,1,1)$ | $30240$ | $0.3024$ |
| one pair $(2,1,1,1)$ | $50400$ | $0.5040$ |
| two pairs $(2,2,1)$ | $10800$ | $0.1080$ |
| three of a kind $(3,1,1)$ | $7200$ | $0.0720$ |
| full house $(3,2)$ | $900$ | $0.0090$ |
| four of a kind $(4,1)$ | $450$ | $0.0045$ |
| five of a kind $(5)$ | $10$ | $0.0001$ |

The two pairs and the three of a kind together give $18000$ groups, that is $p_3=0.18$, and the full house and the four of a kind give $1350$ groups, $p_2=0.0135$. A program checked the formula for $d=4$, $k=5$ by listing all $1024$ tuples.

*Proof.* A tuple with exactly $r$ distinct values is determined by two choices. The first is the partition of the $k$ positions into $r$ classes of positions that hold equal values: there are $\{k\atop r\}$ of them. The second is the assignment of distinct values to the $r$ classes: there are $d(d-1)\cdots(d-r+1)$ ordered choices. Different pairs of choices give different tuples. So the number of tuples is the product, and dividing by $d^k$ gives $p_r$. For the recurrence: the element $k$ of a partition either is alone ($\{k-1\atop r-1\}$ ways to partition the others) or joins one of the $r$ parts of a partition of the others ($r\{k-1\atop r\}$). $\blacksquare$

**Algorithm C3.3.3.2.8 (data for the coupon collector's test, TAOCP Algorithm 3.3.2C).** Input: integers $Y_0,Y_1,\ldots$ with $0\le Y_j<d$, a number $n$ of segments and a cap $t>d$. Output: $\mathrm{COUNT}[r]$ for $d\le r<t$, the number of segments of length $r$, and $\mathrm{COUNT}[t]$, the number of segments of length $\ge t$.

Node: Algorithm 3.3.2C · Lean: not yet stated

*The idea.* A segment starts after the previous one and ends with the number that completes the set $\{0,\ldots,d-1\}$. Keep a table of the values seen in the current segment and their number.

*The steps.*

```text
COUNT[d..t] <- 0 ; j <- 0
repeat n times:
    seen[0..d-1] <- false ; q <- 0 ; r <- 0
    while q < d:
        v <- Y[j] ; j <- j + 1 ; r <- r + 1
        if not seen[v]: seen[v] <- true ; q <- q + 1
    COUNT[min(r, t)] <- COUNT[min(r, t)] + 1
```

*A worked run.* Let $d=4$, $n=5$, $t=12$ and the digits $3,0,0,2,1,3,1,2,0,2,3,3,0,1,1,2,3,0,0,1,0,3,2,2,1,3,2,1,0,1$. The first segment is $3,0,0,2,1$, which is complete after $5$ digits. The second is $3,1,2,0$: length $4$. The third is $2,3,3,0,1$: length $5$. The fourth is $1,2,3,0$: length $4$. The fifth is $0,1,0,3,2$: length $5$. The lengths are $5,4,5,4,5$, and the counts are $\mathrm{COUNT}[4]=2$, $\mathrm{COUNT}[5]=3$, and the others $0$.

*Correctness.* Invariant: at the top of the inner loop the table `seen` marks the values of the digits read since the segment started, $q$ is their number and $r$ the number of digits read. The loop ends the first time that $q=d$, which is the first moment at which the set is complete. The segments follow each other without gap, since $j$ is not reset.

*Cost.* One table lookup per digit, and $d$ cells to clear per segment. A segment has length about $d\ln d$ plus a constant on the average.

**Theorem C3.3.3.2.9 (the lengths of the coupon segments, TAOCP eq. 3.3.2-(6)).** For independent uniform $Y_j$ the probability that a segment has the length $r\ge d$ is
$$p_r=\frac{d!}{d^r}\Bigl\{{r-1\atop d-1}\Bigr\},$$

Node: 3.3.2-thm-coupon · Lean: not yet stated

*Explanation.* And the probability of a length $\ge t$ is $1-\sum_{r=d}^{t-1}p_r$. The lengths of different segments are independent. The segments are disjoint blocks of independent numbers, so the counts are multinomial with these probabilities, and the chi-square test with $k=t-d+1$ classes applies. A sequence that avoids a value for too long, or comes back to it too fast, is detected.

*Example.* For $d=4$ and $t=12$ a program gave $p_4,\ldots,p_{11}=0.09375,\ 0.140625,\ 0.146484,\ 0.131836,\ 0.110229,\ 0.088440,\ 0.069237,\ 0.053387$ and $p_t=0.166012$ for $r\ge12$ (the sum is $1$ by definition of $p_t$). For $r=4$: $\frac{24}{256}\{3\atop3\}=\frac{24}{256}=0.09375$. A program counted all $d^r$ tuples for $r=4,\ldots,8$ and found the same probabilities as the formula.

*Proof.* A segment has the length exactly $r$ iff the first $r-1$ numbers contain exactly $d-1$ distinct values and the $r$th number is the missing value. By the poker theorem the first event has the probability $d(d-1)\cdots2\,\{r-1\atop d-1\}/d^{r-1}=d!\{r-1\atop d-1\}/d^{r-1}$ (the product of $d-1$ factors from $d$ down to $2$ is $d!$). The $r$th number is the missing value with the probability $1/d$, independently of the first $r-1$. The product is $p_r$. Independence of the segments follows because they use disjoint blocks of the independent numbers, and the length of one is a function of its own block (and of where it starts, which is determined by the earlier blocks, so the argument of stopping times is used as in the gap theorem). $\blacksquare$

**Algorithm C3.3.3.2.10 (the rank of a permutation, TAOCP Algorithm 3.3.2P).** Input: $t$ distinct numbers $U_1,\ldots,U_t$. Output: an integer $f$ with $0\le f<t!$ that depends only on the relative order of the numbers, with different orders giving different $f$.

Node: Algorithm 3.3.2P · Lean: not yet stated

*The idea.* Find the largest of the first $r$ numbers, note its position, send it to place $r$, and go on with the first $r-1$. The positions form the digits of a number in the factorial number system.

*The steps.*

```text
f <- 0
for r from t down to 2:
    s <- the position (1..r) of the largest of U[1..r]
    f <- r*f + (s - 1)
    exchange U[s] and U[r]
return f
```

*A worked run.* The numbers $0.31,0.77,0.12,0.56,0.45$, $t=5$:

| $r$ | $s$ | $f$ after | the first $r$ numbers before the exchange |
|---|---|---|---|
| 5 | 2 | 1 | $0.31,0.77,0.12,0.56,0.45$ |
| 4 | 4 | 7 | $0.31,0.45,0.12,0.56$ |
| 3 | 2 | 22 | $0.31,0.45,0.12$ |
| 2 | 1 | 44 | $0.31,0.12$ |

The result is $f=44=4!\cdot1+3!\cdot3+2!\cdot1+1!\cdot0$, a program checked it.

*Correctness.* See the theorem below.

*Cost.* $O(t^2)$ comparisons, about $t^2/2$, and $t-1$ exchanges. For a small $t$, such as $t\le5$, this is fast.

**Theorem C3.3.3.2.11 (the rank is a bijection, TAOCP 3.3.2-thm-rank).** The map from the orders of $t$ distinct numbers to $f$ is a bijection onto $\{0,1,\ldots,t!-1\}$. The inverse is: start with the numbers sorted ascending, and for $r=2,3,\ldots,t$ set $s\leftarrow f\bmod r$, $f\leftarrow\lfloor f/r\rfloor$, and exchange the entries at positions $s+1$ and $r$.

Node: 3.3.2-thm-rank · Lean: not yet stated

*Explanation.* This is why the permutation test can count the orderings by the single number $f$, with $k=t!$ classes of probability $1/t!$ each. The number $f$ is the mixed-radix number with the digits $s-1$ taken at the radices $t,t-1,\ldots,2$: the factorial number system, in which every integer in $[0,t!)$ has a unique representation $\sum_{j=1}^{t-1}c_jj!$ with $0\le c_j\le j$.

*Example.* From $f=44$ and $t=5$ the inverse starts with $0.12,0.31,0.45,0.56,0.77$. $r=2$: $s=44\bmod2=0$, $f=22$, exchange the entries at positions $1$ and $2$: $0.31,0.12,0.45,0.56,0.77$. $r=3$: $s=22\bmod3=1$, $f=7$, exchange positions $2$ and $3$: $0.31,0.45,0.12,0.56,0.77$. $r=4$: $s=7\bmod4=3$, $f=1$, exchange positions $4$ and $4$: no change. $r=5$: $s=1$, $f=0$, exchange positions $2$ and $5$: $0.31,0.77,0.12,0.56,0.45$, the original order. A program checked that the rank and its inverse are mutually inverse bijections for all $t\le6$.

*Proof.* The value of $f$ depends only on the sequence of positions $s_t,\ldots,s_2$ with $1\le s_r\le r$, and $f=\sum_{r=2}^t(s_r-1)\,(r-1)!$ (for $r=t$ the weight is $(t-1)!$ by the repeated multiplications). The digit of weight $(r-1)!$ is at most $r-1$, so $0\le f\le\sum_{r=2}^{t}(r-1)(r-1)!=t!-1$. By induction on $t$ the sequences $(s_t,\ldots,s_2)$ and the orders correspond one to one: after the step $r=t$ the largest number is in its sorted place at position $t$, and the first $t-1$ numbers are in an order that the induction hypothesis determines by $(s_{t-1},\ldots,s_2)$; the position $s_t$ determines which number was at the position $s_t$ that was exchanged with the last. So the map is injective on the $t!$ orders, hence bijective onto the $t!$ values. The unique factorial representation gives the digits $s_r-1$ from $f$ in the order $r=2,3,\ldots$ by the division with the radix $r$, and the exchanges undone in the reverse order of the steps give the inverse. $\blacksquare$

**Definition C3.3.3.2.12 (runs up and the run test, TAOCP 3.3.2-def-runs).** A run up of a sequence is a maximal block of consecutive increasing elements. Let $R_p$ be the number of runs of length exactly $p$ and $R'_p$ the number of runs of length $\ge p$, so that $R_p=R'_p-R'_{p+1}$. For a sequence of $n$ distinct numbers and a cap $t$, let $Q=(R_1-\mathrm E R_1,\ldots,R_{t-1}-\mathrm E R_{t-1},R'_t-\mathrm ER'_t)$ and let $C$ be the covariance matrix of $(R_1,\ldots,R_{t-1},R'_t)$ over the $n!$ equally likely orders. The run statistic is $Q^TC^{-1}Q$.

Node: 3.3.2-def-runs · Lean: not yet stated

*Explanation.* A chi-square test on the counts $R_p$ would be wrong, because adjacent runs are not independent: after a long run the next one tends to be short. The matrix $C$ records the dependence. A theorem of Wolfowitz states that the vector $(R_1,\ldots,R_{t-1},R'_t)$ is asymptotically normal as $n\to\infty$, so that the statistic is asymptotically chi-square with $t$ degrees of freedom. The handbook quotes this theorem without proof. The same test applies to the runs down.

*Example.* The numbers $0.52,0.17,0.88,0.91,0.05,0.33,0.71,0.64$ have the runs up $0.52\,|\,0.17\;0.88\;0.91\,|\,0.05\;0.33\;0.71\,|\,0.64$ of the lengths $1,3,3,1$. So $R_1=2$, $R_2=0$, $R_3=2$.

**Theorem C3.3.3.2.13 (the mean number of runs, TAOCP eq. 3.3.2-(17)).** For $n$ independent numbers with a continuous distribution and $1\le p\le n$,
$$\mathrm E R'_p=\frac{(n+1)p}{(p+1)!}-\frac{p-1}{p!}.$$

Node: 3.3.2-thm-runs-mean · Lean: not yet stated

*Explanation.* Only the order of the numbers matters, and by symmetry all $n!$ orders are equally likely. So the mean over the orders is the mean for the random sequence, and the formula holds for any continuous distribution; this is why the run test applies to many kinds of sequences.

*Example.* For $n=8$: $\mathrm ER'_1=4.5$ (the mean number of runs), $\mathrm ER'_2=\frac{9\cdot2}{6}-\frac12=2.5$, $\mathrm ER'_3=\frac{27}{24}-\frac{2}{6}=\frac{19}{24}$. Enumerating all $8!$ orders by program confirmed these and gave $\mathrm ER_1=2$, $\mathrm ER_2=\frac{41}{24}$ and $\mathrm ER'_3=\frac{19}{24}$. The covariance matrix of $(R_1,R_2,R'_3)$ for $n=8$, computed by the same enumeration, is
$$C=\begin{pmatrix}\frac{89}{60}&-\frac{19}{60}&-\frac14\\-\frac{19}{60}&\frac{7073}{6720}&-\frac{1191}{2240}\\-\frac14&-\frac{1191}{2240}&\frac{2761}{6720}\end{pmatrix}.$$
All off-diagonal entries are negative, as the dependence of the runs suggests. For $n=6$ a program checked the formula for $p=1,2,3$ and got $\frac72,\frac{11}6,\frac{13}{24}$.

*Proof.* Let $Z_{p,i}=1$ when position $i$ begins a run of length $\ge p$, so $R'_p=\sum_iZ_{p,i}$ and $\mathrm ER'_p=\sum_i\Pr(Z_{p,i}=1)$, with $i$ from $1$ to $n-p+1$, since a run of length $\ge p$ needs $p$ positions. For $i=1$ the event is $U_1<\cdots<U_p$, of probability $1/p!$. For $i\ge2$ the event is $U_{i-1}>U_i<U_{i+1}<\cdots<U_{i+p-1}$, which involves $p+1$ numbers with $(p+1)!$ equally likely orders. Among the $(p+1)!$ equally likely orders of these numbers, those in which the last $p$ increase are fixed by the choice of the first number's rank, so there are $p+1$ of them, and exactly $p$ of them have the first number not the smallest, which is the event. So the probability is $p/(p+1)!$. Hence
$$\mathrm ER'_p=\frac1{p!}+(n-p)\frac p{(p+1)!}=\frac{(p+1)+np-p^2}{(p+1)!}=\frac{(n+1)p-(p-1)(p+1)}{(p+1)!},$$
which is the stated value because $\frac{p-1}{p!}=\frac{(p-1)(p+1)}{(p+1)!}$. $\blacksquare$

**Definition C3.3.3.2.14 (the maximum-of-$t$ test, TAOCP 3.3.2-def-max).** For $0\le j<n$ let $V_j=\max(U_{tj},\ldots,U_{tj+t-1})$, the maximum of $t$ disjoint successive numbers. Apply the Kolmogorov-Smirnov test to $V_0,\ldots,V_{n-1}$ with $F(x)=x^t$ on $[0,1]$. An alternative is the frequency test on $V_0^t,\ldots,V_{n-1}^t$.

Node: 3.3.2-def-max · Lean: not yet stated

*Explanation.* The test looks at the largest number of each group, so it sees a defect that makes the largest numbers too rare or too frequent, which a frequency test of the single numbers can miss.

*Example.* With $t=3$ and the twelve numbers $0.52,0.17,0.88,0.91,0.05,0.33,0.71,0.64,0.25,0.40,0.96,0.12$ the four maxima are $0.88,0.91,0.71,0.96$. Their values $F(V)=V^3$ are $0.6815,0.7536,0.3579,0.8847$ and sorted $0.3579,0.6815,0.7536,0.8847$. By the sorted-data formulas of Section 3.3.1 with $n=4$: $K_4^+=2\cdot\max(0.25-0.3579,\,0.5-0.6815,\,0.75-0.7536,\,1-0.8847)=2\cdot0.1153=0.2305$ and $K_4^-=2\max(0.3579,0.4315,0.2536,0.1347)=0.8629$. The exact percentiles are $0.160$ and $0.828$: ordinary (the percentiles come from Smirnov's formula of Section 3.3.1).

**Theorem C3.3.3.2.15 (the law of the maximum, TAOCP 3.3.2-thm-max).** If $U_1,\ldots,U_t$ are independent and uniform on $[0,1]$ then $\max(U_1,\ldots,U_t)$ has the distribution function $F(x)=x^t$ for $0\le x\le1$, and $F(\max)$ is uniform.

Node: 3.3.2-thm-max · Lean: not yet stated

*Explanation.* This is the distribution function that the Kolmogorov-Smirnov test needs. The second statement is the reason why the alternative form of the test, the frequency test of $V^t$, is valid.

*Example.* For $t=2$ and $x=0.7$, the probability that both numbers are at most $0.7$ is $0.49$.

*Proof.* $\max\le x$ iff every $U_i\le x$, and by independence the probability is $x\cdot x\cdots x=x^t$. The function $x^t$ is continuous and increasing, so $F(\max)$ is uniform by the probability transform of Section 3.3.1. $\blacksquare$

**Theorem C3.3.3.2.16 (the exact law of the number of collisions, TAOCP 3.3.2-thm-collision).** Throw $n$ balls independently and uniformly into $m$ urns, and let a collision be a ball that falls into an urn that already holds a ball. Then the probability of exactly $c$ collisions is
$$\Pr(c)=\frac{m(m-1)\cdots(m-n+c+1)}{m^n}\Bigl\{{n\atop n-c}\Bigr\},$$

Node: 3.3.2-thm-collision · Lean: not yet stated

*Explanation.* And the mean number of collisions is $n-m\bigl(1-(1-1/m)^n\bigr)$. The test is used when $m$ is much larger than $n$ and the chi-square test is invalid, because almost all the classes would have the expected count of less than one. The test gives a way to test a long vector: with $m=2^{20}$ and $d=2$, each twenty successive bits form one urn, and with $n=2^{14}$ balls the expected number of collisions is about $127.3$. A generator passes if the number of collisions is neither too small nor too large.

*Example.* For $m=16$ and $n=5$ the numbers of occupied urns have the probabilities $\Pr(5)=0.4999,\ \Pr(4)=0.4166,\ \Pr(3)=0.0801,\ \Pr(2)=0.0034,\ \Pr(1)=0.000015$; the collisions are $n$ minus these. A program listed all $16^5$ tuples and found the same counts as the formula $m^{\underline j}\{5\atop j\}$ for $j$ occupied urns. The mean number of collisions is $5-16(1-(15/16)^5)=0.5871\ldots$, by the formula.

*Proof.* The number of collisions is $n$ minus the number $j$ of occupied urns, since each ball that does not fall into an empty urn is a collision and each ball that does is one occupied urn. By the poker theorem, with $k=n$ balls as positions and $m$ urns as values, the probability of $j=n-c$ occupied urns is $m^{\underline{j}}\{n\atop j\}/m^n$. The mean: an urn is empty with the probability $(1-1/m)^n$, so the mean number of occupied urns is $m(1-(1-1/m)^n)$ by linearity, and the mean number of collisions is $n$ minus it. $\blacksquare$

**Algorithm C3.3.3.2.17 (the distribution of the collisions, TAOCP Algorithm 3.3.2S).** Input: $m$, $n$ and a threshold $\varepsilon$ such as $10^{-20}$. Output: the probabilities $A[j]$ that exactly $j$ urns are occupied, from which the number of collisions $n-j$ and its percentage points follow.

Node: Algorithm 3.3.2S · Lean: not yet stated

*The idea.* The number of occupied urns is a Markov chain. If $j$ urns are occupied, the next ball goes to an occupied urn with the probability $j/m$ and to an empty one with the probability $(m-j)/m$. Keep the probabilities of the states and update them for each ball. Only states with a probability above the threshold are kept, and they form a short window around the mean.

*The steps.*

```text
A <- table with A[1] = 1 and no other entry
repeat n - 1 times:
    B <- empty table
    for each j with A[j] > 0:
        B[j]   <- B[j]   + A[j] * j / m
        B[j+1] <- B[j+1] + A[j] * (m - j) / m
    A <- the entries of B that are at least epsilon
return A
```

*A worked run.* $m=4$, $n=3$. After the first ball $A[1]=1$. After the second: $A[1]=\frac14$, $A[2]=\frac34$. After the third: $A[1]=\frac14\cdot\frac14=\frac1{16}$; $A[2]=\frac14\cdot\frac34+\frac34\cdot\frac24=\frac3{16}+\frac{6}{16}=\frac9{16}$; $A[3]=\frac34\cdot\frac24=\frac6{16}$. The sum is $\frac{16}{16}$. By the theorem, $\Pr(\text{3 occupied})=\frac{4\cdot3\cdot2}{64}\{3\atop3\}=\frac{24}{64}=\frac6{16}$, in agreement.

*Correctness.* Invariant: after $b$ balls the table holds $\Pr(j\text{ occupied})$ for all $j$ (except for the entries dropped below $\varepsilon$). The transition from $b$ to $b+1$ balls is the rule above, by the law of total probability. The initial state is that of one ball, which leaves one urn occupied. Dropping entries below $\varepsilon$ loses a total mass of at most $n$ times $\varepsilon$ times the number of states, which is negligible.

*Cost.* $n-1$ rounds, each over the window of states, which has a width of the order of $\sqrt{\text{mean number of collisions}}$ times a small constant. For $m=2^{20}$ and $n=2^{14}$ a program found the window $j\in[16148,16344]$ at the end, $197$ states, and a total probability of $1$ up to $4\cdot10^{-15}$.

*Percentage points.* For the collisions $c\le c_0$, the probability is the sum of $A[j]$ for $j\ge n-c_0$. A program gave the following table for $m=2^{20}$, $n=2^{14}$, and the mean number of collisions $127.328$ (the approximation $n^2/2m$ gives $128$):

| collisions $\le$ | 101 | 108 | 119 | 126 | 134 | 145 | 153 |
|---|---|---|---|---|---|---|---|
| probability | 0.009 | 0.043 | 0.244 | 0.476 | 0.742 | 0.946 | 0.989 |

**Definition C3.3.3.2.18 (the birthday spacings test, TAOCP 3.3.2-def-birthday).** Take $n$ numbers $Y_1,\ldots,Y_n$ in $\{0,\ldots,m-1\}$ (the birthdays in a year of $m$ days). Sort them to $Y_{(1)}\le\cdots\le Y_{(n)}$ and form the $n$ spacings $S_i=Y_{(i+1)}-Y_{(i)}$ for $i<n$ and $S_n=Y_{(1)}+m-Y_{(n)}$ (the circular spacing). Sort the spacings and let $R$ be the number of indices $i\ge2$ with $S_{(i)}=S_{(i-1)}$. Repeat for many groups and compare the distribution of $R$ with its law.

Node: 3.3.2-def-birthday · Lean: not yet stated

*Explanation.* For a truly random input the number $R$ is nearly Poisson with the mean $n^3/(4m)$ when $m$ is much larger than $n^2$. The handbook does not prove this law. It checks it by simulation, below. The test is important because a sequence with a linear relation among a few terms makes spacings coincide.

*Example.* For $m=100$ and the birthdays $17,5,60,22,81$ the sorted order is $5,17,22,60,81$ and the spacings are $12,5,38,21$ and, circularly, $5+100-81=24$. Sorted: $5,12,21,24,38$. No two are equal, so $R=0$.

*Check of the law by simulation.* With $m=2^{25}$ and $n=512$ the mean $n^3/4m=1$. A program drew $20000$ groups of $512$ numbers with the Mersenne twister seeded with $2024$ and found the relative frequencies of $R=0,1,2,\ge3$ to be $0.3723,\ 0.3677,\ 0.1818,\ 0.0782$ with the mean $0.987$. They agree, within the sampling error of about $0.0035$, with the probabilities $0.3688,\ 0.3699,\ 0.1835,\ 0.0787$ that the book gives for this $m$ and $n$.

**Theorem C3.3.3.2.19 (a lag relation forces equal spacings, TAOCP 3.3.2-thm-lag).** If $X_n=(X_{n-l}+X_{n-k})\bmod m$ with $0<l<k$, then $X_n-X_{n-l}\equiv X_{n-k+l}-X_{n-2k+l}\pmod m$ for $n\ge2k-l$. In particular for $(l,k)=(24,55)$: $X_n-X_{n-24}\equiv X_{n-31}-X_{n-86}$ and $X_n-X_{n-31}\equiv X_{n-24}-X_{n-86}$.

Node: 3.3.2-thm-lag · Lean: not yet stated

*Explanation.* Two differences between terms of the sequence are equal, so two spacings between sorted terms are likely to coincide whenever the terms are close. A truly random sequence has $R\approx1$ in the experiment above and a lagged additive generator has more.

*Example.* A program ran $X_n=(X_{n-24}+X_{n-55})\bmod2^{25}$ from the initial values drawn with the Mersenne twister seeded with $5$, and checked the relation for $n$ from $86$ to $554$. Then it took $2000$ blocks of $512$ consecutive outputs after $1000$ discarded outputs. The relative frequencies of $R=0,1,2,\ge3$ were $0.076,\ 0.1705,\ 0.262,\ 0.4915$ with the mean $2.63$, far from $1$. The same generator using only every second output (the terms with even index) gave $0.3685,\ 0.3655,\ 0.192,\ 0.074$ with the mean $0.99$, as for random input.

*Proof.* From the recurrence at $n-k+l$: $X_{n-k+l}=X_{n-k}+X_{n-2k+l}$, so $X_{n-k+l}-X_{n-2k+l}=X_{n-k}$. From the recurrence at $n$: $X_n-X_{n-l}=X_{n-k}$. The two differences equal $X_{n-k}$. The second relation for $(24,55)$ follows from the first by exchanging the roles of $X_{n-24}$ and $X_{n-31}$: $X_n-X_{n-31}=X_{n-24}-X_{n-86}$ because $X_n=X_{n-24}+X_{n-55}$ and $X_{n-31}=X_{n-55}+X_{n-86}$ give $X_n-X_{n-31}=X_{n-24}-X_{n-86}$. $\blacksquare$

**Definition C3.3.3.2.20 (the serial correlation coefficient, TAOCP eq. 3.3.2-(23)).** For numbers $U_0,\ldots,U_{n-1}$, not all equal, the serial correlation coefficient is
$$C=\frac{n(U_0U_1+U_1U_2+\cdots+U_{n-2}U_{n-1}+U_{n-1}U_0)-(U_0+\cdots+U_{n-1})^2}{n(U_0^2+\cdots+U_{n-1}^2)-(U_0+\cdots+U_{n-1})^2}.$$

Node: 3.3.2-def-correlation · Lean: not yet stated

*Explanation.* It is the correlation coefficient between the sequence and the same sequence shifted by one place around a circle. It measures to what extent $U_{j+1}$ depends linearly on $U_j$. Values near $0$ are expected for a random sequence, though not exactly $0$: the mean over the orders of a fixed set of $n$ distinct numbers is $-1/(n-1)$.

*Example.* For $(0.1,0.9,0.2,0.8,0.3,0.7)$, with $n=6$, the sum is $3$, the sum of squares is $2.08$ and the cyclic sum of products is $0.95$. So the numerator is $6\cdot0.95-9=-3.3$, the denominator is $6\cdot2.08-9=3.48$ and $C=-0.948$: a strong negative dependence of a number on its successor, as the sequence alternates low and high.

**Theorem C3.3.3.2.21 (the range and mean of the correlation, TAOCP 3.3.2-thm-correlation).** Let $a_j=U_j-\bar u$ with $\bar u$ the mean, indices mod $n$. Then $C=\sum_ja_ja_{j+1}/\sum_ja_j^2$, so $-1\le C\le1$, and $C=\pm1$ iff $a_{j+1}=\pm a_j$ for all $j$. If the $U_j$ are $n\ge3$ fixed distinct numbers in a uniformly random order, the mean of $C$ is $-1/(n-1)$.

Node: 3.3.2-thm-correlation · Lean: not yet stated

*Explanation.* The first part says that $C$ is a correlation coefficient and so is a number in $[-1,1]$. The second part says that the right target for a random sequence is slightly below $0$, which is why a test compares $C$ with $-1/(n-1)$ and not with $0$; the standard deviation of $C$ is about $1/\sqrt n$ and a mean shift of $1/(n-1)$ is small for large $n$.

*Example.* Over all $120$ orders of the numbers $1,3,4,9,10$ a program found the mean of $C$ equal to $-1/4$, the smallest value $-0.797$ and the largest $0.297$. The bound $\pm1$ is not reached for this set, because $a_{j+1}=\pm a_j$ is impossible for distinct values around a cycle of odd length.

*Proof.* With $s=\sum U_j=n\bar u$, the cyclic sum $\sum U_jU_{j+1}=\sum(a_j+\bar u)(a_{j+1}+\bar u)=\sum a_ja_{j+1}+n\bar u^2$ because $\sum a_j=0$. So the numerator $n\sum U_jU_{j+1}-s^2$ is $n\sum a_ja_{j+1}$, and likewise the denominator is $n\sum a_j^2$, which gives the formula. By the Cauchy-Schwarz inequality, $|\sum a_ja_{j+1}|\le(\sum a_j^2)^{1/2}(\sum a_{j+1}^2)^{1/2}=\sum a_j^2$, because the indices are cyclic, with equality iff $a_{j+1}=\lambda a_j$ for a constant $\lambda$, and summing squares gives $\lambda^2=1$. For the mean, in a uniformly random order the pair $(a_j,a_{j+1})$ is a uniformly random ordered pair of two different entries, so $\mathrm E(a_ja_{j+1})=\frac{(\sum a)^2-\sum a^2}{n(n-1)}=-\frac{\sum a^2}{n(n-1)}$. The sum of $n$ such terms divided by $\sum a^2$ is $-1/(n-1)$. $\blacksquare$

**Definition C3.3.3.2.22 (tests on subsequences, TAOCP 3.3.2-def-subsequence).** For a step $k\ge2$ and an offset $b$, the subsequence of $X_0,X_1,\ldots$ is $Y_j=X_{kj+b}$. A test on subsequences applies any of the tests above to $Y_0,Y_1,\ldots$.

Node: 3.3.2-def-subsequence · Lean: not yet stated

*Explanation.* A generator whose output is used by taking every $k$-th number, or one value per call of a routine that uses $k$ numbers, must pass the tests on that subsequence, and a generator may pass on the full sequence and fail on a subsequence. The earlier birthday spacings experiment is an example: the lagged generator failed on the consecutive outputs and passed on the even-indexed ones.

*Example.* From the generator $X_{j+1}=(77X_j+1)\bmod256$ with $X_0=0$, the even-indexed terms are $0,78,204,\ldots$ and the theorem below says they follow a generator with the multiplier $41$ and the increment $78$.

**Theorem C3.3.3.2.23 (a subsequence of a linear congruential sequence, TAOCP 3.3.2-thm-subsequence).** If $X_{j+1}=(aX_j+c)\bmod m$ then $X_{j+k}\equiv a^kX_j+c(1+a+\cdots+a^{k-1})\pmod m$, so the subsequence $Y_j=X_{kj+b}$ satisfies $Y_{j+1}=(a'Y_j+c')\bmod m$ with $a'=a^k\bmod m$ and $c'=c(1+a+\cdots+a^{k-1})\bmod m$.

Node: 3.3.2-thm-subsequence · Lean: not yet stated

*Explanation.* A subsequence of a linear congruential sequence is again one, with a power of the multiplier. So testing subsequences of a good generator tests the multiplier $a^k\bmod m$, which may be a poor multiplier even if $a$ is good.

*Example.* For $a=16807$, $m=2^{31}-1$, $c=0$ and $k=3$, the multiplier of every third term is $16807^3\bmod(2^{31}-1)=1622650073$, as a program computed. For $a=77$, $c=1$, $m=256$, $k=2$: $a'=5929\bmod256=41$ and $c'=1+77=78$. Check: $X_0=0$, $X_2=78$, $X_4=204$ and $41\cdot78+78=3276\equiv204\pmod{256}$.

*Proof.* By induction on $k$. For $k=1$ it is the recurrence. If it holds for $k$, then $X_{j+k+1}=aX_{j+k}+c\equiv a(a^kX_j+c(1+\cdots+a^{k-1}))+c=a^{k+1}X_j+c(1+a+\cdots+a^k)$. Applying it with $j$ replaced by $kj+b$ gives the recurrence of $Y$. $\blacksquare$

### Algorithms and programs

All algorithms of the chapter are stated beside their theorems above: the gap, coupon collector and permutation tests collect counts in one pass, the collision test carries a table of the window of the probabilities. A program that runs a full battery chooses $n$ and $d$ so that each class has the expected count of at least $5$, and applies the two-level procedure of Section 3.3.1 when it is run several times.

### Costs and comparisons

| Test | Observations from | Statistic | Memory |
|---|---|---|---|
| frequency | $n$ numbers | $V$ or $K_n^\pm$ | $d$ counters, or a sort |
| serial | $2n$ numbers | $V$, $d^2$ classes | $d^2$ counters |
| gap | until $n$ gaps | $V$, $t+1$ classes | $t+1$ counters |
| poker | $kn$ numbers | $V$, $k$ classes | $k$ counters |
| coupon collector | until $n$ segments | $V$ | a table of the length $d$ and a counter per length |
| permutation | $tn$ numbers | $V$, $t!$ classes | $t!$ counters |
| run | $n$ numbers | $Q^TC^{-1}Q$ | $t$ counters |
| maximum of $t$ | $tn$ numbers | $K_n^\pm$ | one sort |
| collision | $n$ numbers | collisions | $m$ bits |
| birthday spacings | $n$ numbers per group | $R$ | one sort per group |
| serial correlation | $n$ numbers | $C$ | $O(1)$ |

### The exercises

The table lists the 35 exercises of Section 3.3.2.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 3.3.2-1 | 10 |  | K1 | not yet stated | X2, Exercise 3.3.2-1 |
| 3.3.2-2 | 10 |  | K1 | not yet stated | X2, Exercise 3.3.2-2 |
| 3.3.2-3 | 20 | ▶ M | K1 | not yet stated | X2, Exercise 3.3.2-3 |
| 3.3.2-4 | 12 | M | K1 | not yet stated | X2, Exercise 3.3.2-4 |
| 3.3.2-5 | 23 | M | K1 | not yet stated | X2, Exercise 3.3.2-5 |
| 3.3.2-6 | 40 |  | K7 | not yet stated | X2, Exercise 3.3.2-6 |
| 3.3.2-7 | 08 |  | K1 | not yet stated | X2, Exercise 3.3.2-7 |
| 3.3.2-8 | 22 | ▶ M | K1 | not yet stated | X2, Exercise 3.3.2-8 |
| 3.3.2-9 | 21 | M | K1 | not yet stated | X2, Exercise 3.3.2-9 |
| 3.3.2-10 | 23 | M | K1 | not yet stated | X2, Exercise 3.3.2-10 |
| 3.3.2-11 | 00 |  | K1 | not yet stated | X2, Exercise 3.3.2-11 |
| 3.3.2-12 | 20 |  | K5 | not yet stated | X2, Exercise 3.3.2-12 |
| 3.3.2-13 | 23 | M | K1 | not yet stated | X2, Exercise 3.3.2-13 |
| 3.3.2-14 | 15 | ▶ M | K1 | not yet stated | X2, Exercise 3.3.2-14 |
| 3.3.2-15 | 10 | M | K1 | not yet stated | X2, Exercise 3.3.2-15 |
| 3.3.2-16 | 15 | ▶ | K1 | not yet stated | X2, Exercise 3.3.2-16 |
| 3.3.2-17 | 25 | M | K1 | not yet stated | X2, Exercise 3.3.2-17 |
| 3.3.2-18 | 20 | M | K1 | not yet stated | X2, Exercise 3.3.2-18 |
| 3.3.2-19 | 30 | M | K1 | not yet stated | X2, Exercise 3.3.2-19 |
| 3.3.2-20 | 41 | HM | K1 | not yet stated | X2, Exercise 3.3.2-20 |
| 3.3.2-21 | 19 |  | - | not yet stated | - |
| 3.3.2-22 | 18 |  | - | not yet stated | - |
| 3.3.2-23 | 22 | M | - | not yet stated | - |
| 3.3.2-24 | 37 | HM | - | not yet stated | - |
| 3.3.2-25 | 46 | M | - | not yet stated | - |
| 3.3.2-26 | 30 | HM | - | not yet stated | - |
| 3.3.2-27 | 26 | ▶ HM | - | not yet stated | - |
| 3.3.2-28 | 26 | M | - | not yet stated | - |
| 3.3.2-29 | 35 | M | - | not yet stated | - |
| 3.3.2-30 | 41 | HM | - | not yet stated | - |
| 3.3.2-31 | 21 | ▶ M | - | not yet stated | - |
| 3.3.2-32 | 20 | M | - | not yet stated | - |
| 3.3.2-33 | 32 | HM | - | not yet stated | - |
| 3.3.2-34 | 29 | HM | - | not yet stated | - |
| 3.3.2-35 | 42 | ▶ HM | - | not yet stated | - |

Do the exercises in the order of the table. The first exercises ask why the serial pairs must be disjoint and how the test extends to triples. The later ones concern the run test and its covariance matrix, the collision and birthday spacings laws, and the tests on subsequences. Exercise 3.3.2-11 has the rating $0$ in the book. A dash in the last column means that the companion volume has no solution pointer for it.

### Lean

The project tamnd/taocp-lean has no Volume 2 file for this section, and nothing of this section is stated in Lean yet. The finite statements are the natural first ones: the lemma on $\lfloor dU\rfloor$, the bijection of the permutation rank, the recurrence of the subsequence theorem and the bound $-1\le C\le1$ by the Cauchy-Schwarz inequality.

### Notes and history

The handbook proves the law of each count that it uses, except three results that it quotes or checks only by program: the asymptotic normality of the run counts (Wolfowitz), the Poisson-like law of the birthday spacings count, whose mean $n^3/(4m)$ is a heuristic value, and the percentage points, which were recomputed by program and can differ from the printed tables in the last digit. All the numerical examples were produced by programs and the sequences in the examples are the handbook's own.
