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
reviewed_by: [auditor@claude-opus-5-5]
---
## The empirical tests

### Overview

A random number generator is judged by its output. Take a long stretch of it, compute a quantity whose law is known when the input is truly random, and see whether the value found is plausible. Section 3.3.2 supplies eleven such quantities, and for each of them the law that the comparison needs. The input is a sequence $U_0,U_1,\ldots$ that should be independent and uniform on $[0,1)$, and often also the integer sequence $Y_n=\lfloor dU_n\rfloor$ that should be independent and uniform on $\{0,\ldots,d-1\}$. Most of the tests count observations in classes and finish with the chi-square test of Section 3.3.1, a few use the Kolmogorov-Smirnov test, and the collision, birthday spacings and run tests need laws of their own. The reader needs the two tests of Section 3.3.1, Stirling numbers of the second kind (Section 1.2.6), and the full-period conditions of Section 3.2.1.2 for two small examples.

### The ideas

Nearly every test is a counting problem in disguise. The test defines a class for each observation, the classes have known probabilities, and the observations are independent; then the counts are multinomial and the chi-square statistic applies. So the work lies in finding the classes and their probabilities. Gap lengths are geometric, the number of distinct values among $k$ draws is governed by Stirling numbers, and the time at which all $d$ values have appeared is governed by Stirling numbers one step back.

Independence is bought by taking the observations from disjoint blocks of the sequence. Every test below does this except the run test, where neighbouring runs are dependent and a covariance matrix has to repair the damage. Exercise 3.3.2-1 shows what goes wrong with overlapping blocks.

The chi-square test breaks down when there are many more classes than observations, because then nearly every class has an expected count below one. The collision test is the remedy: it counts the observations that land in an already occupied class. The birthday spacings test counts coincidences among the gaps between sorted values, and it sees structure that no count of single values can see.

The tests are not interchangeable. A generator can pass the frequency test and fail the serial test, and the lagged additive generators pass almost everything and fail the birthday spacings test, as the experiment after Theorem C3.3.3.2.19 shows. A generator must therefore pass the tests that resemble its use.

### Definitions, results and proofs

Every test takes integers as well as reals, so the first question is why $\lfloor dU\rfloor$ may stand in for $U$.

**Lemma C3.3.3.2.1 (the integer sequence, TAOCP eq. 3.3.2-(3)).** If $U_0,U_1,\ldots$ are independent and uniform on $[0,1)$ and $d\ge1$ is an integer, then $Y_n=\lfloor dU_n\rfloor$ are independent and uniform on $\{0,1,\ldots,d-1\}$.

Node: 3.3.2-(3) · Lean: not yet stated

So a test of integers is a test of reals on a coarser grid. The number $d$ is a matter of convenience, often $64$, so that $Y_n$ is the leading six bits; it must be large enough for the test to mean something and small enough for the counts to stay large. For $d=4$ the number $U=0.62$ gives $Y=\lfloor2.48\rfloor=2$, and $U=0.999$ gives $3$.

*Proof.* The event $Y_n=r$ is $r/d\le U_n<(r+1)/d$, an interval of length $1/d$, so $\Pr(Y_n=r)=1/d$. Each $Y_n$ is a function of $U_n$ alone, and functions of independent variables are independent. $\square$

The simplest test asks only whether the values are spread evenly.

**Definition C3.3.3.2.2 (the frequency test, TAOCP Section 3.3.2).** The frequency test has two forms. For the reals, apply the Kolmogorov-Smirnov test with $F(x)=x$ on $[0,1]$ to $U_0,\ldots,U_{n-1}$. For the integers, count how many times each value $r$, $0\le r<d$, occurs among $Y_0,\ldots,Y_{n-1}$ and apply the chi-square test with $k=d$ classes and $p_s=1/d$.

Node: 3.3.2-def-frequency · Lean: not yet stated

The counts are multinomial by the lemma, so Section 3.3.1 supplies the theory. Both tails of the chi-square law count as evidence against the sequence: a count too far from $n/d$ is suspicious, and so is a count too close.

The second tail matters in an example. Take $X_{j+1}=(77X_j+1)\bmod256$ with $X_0=0$. By the full-period conditions of Section 3.2.1.2 the $256$ values $X_0,\ldots,X_{255}$ are all the residues. With $d=16$ and $Y=\lfloor X/16\rfloor$ every one of the $16$ values occurs exactly $16$ times in $n=256$ terms, so $V=0$. The percentile of $V=0$ is $0$, which says that the sequence is far too regular; a good sequence has $V$ near $d-1=15$.

A sequence can have perfectly even frequencies and still be predictable from one term to the next. Looking at pairs catches that.

**Definition C3.3.3.2.3 (the serial test, TAOCP Section 3.3.2).** Take $n$ disjoint pairs $(Y_{2j},Y_{2j+1})$, $0\le j<n$, count each pair $(q,r)$ with $0\le q,r<d$, and apply the chi-square test with $k=d^2$ classes and $p=1/d^2$. The number of pairs $n$ should be at least $5d^2$.

Node: 3.3.2-def-serial · Lean: not yet stated

The pairs are independent because they use disjoint terms, since the pair $(Y_{2j},Y_{2j+1})$ is a function of $U_{2j},U_{2j+1}$ alone, and each of the $d^2$ values has probability $1/d\cdot1/d$ by the lemma. The test finds a dependence of a number on its successor that the frequency test cannot see. Triples would need $d^3$ classes and hence a much smaller $d$. Exercise 3.3.2-1 asks why the pairs must not overlap, and Exercise 3.3.2-2 asks for the generalization to triples.

The same generator $X_{j+1}=(77X_j+1)\bmod256$ shows both what the test finds and what it misses. Take $d=4$ and $Y=\lfloor X/64\rfloor$. The first $256$ terms give $n=128$ pairs in $k=16$ classes with expected count $8$. Each of the four pairs $(q,q)$ occurs $13$ times, four of the other pairs occur $7$ times, and the remaining eight occur $6$ times. Hence
$$V=4\cdot\frac{25}{8}+4\cdot\frac18+8\cdot\frac48=12.5+0.5+4=17.0.$$
With $\nu=15$ the percentile is $0.68$, which is ordinary, although the pairs $(q,q)$ are plainly preferred. A fault that is spread thinly over many classes escapes the test.

The next test turns to the spacing of the values that fall in a chosen interval.

**Algorithm C3.3.3.2.4 (data for the gap test, TAOCP Algorithm 3.3.2G).** Input: numbers $U_1,U_2,\ldots$, two bounds $0\le\alpha<\beta\le1$, a number $n$ of gaps and a cap $t$. Output: counts $\mathrm{COUNT}[0..t]$ of the gaps of length $0,1,\ldots,t-1$ and of length $\ge t$.

Node: Algorithm 3.3.2G · Lean: not yet stated

A gap is a stretch of numbers outside $[\alpha,\beta)$ that ends at a number inside, and its length is the number of numbers outside. The algorithm scans, counts the outsiders, and records the count when an insider is met.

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

Take $\alpha=0$, $\beta=\frac14$, $n=5$, $t=3$ and the numbers $0.62,0.08,0.91,0.77,0.15,0.55,0.42,0.23,0.88,0.05,0.71,0.19$. The first number is outside and the second inside, a gap of length $1$. Then $0.91,0.77$ are outside and $0.15$ is inside, length $2$; then $0.55,0.42$ and $0.23$, length $2$; then $0.88$ and $0.05$, length $1$; then $0.71$ and $0.19$, length $1$. So $\mathrm{COUNT}=(0,3,2,0)$ for the lengths $0,1,2,\ge3$.

The invariant is that at the top of the loop $r$ counts the numbers outside the interval since the last number inside (or since the start) and $s$ counts the gaps recorded. An insider ends a gap of length $r$, which goes into the cell $\min(r,t)$, and the loop stops with the $n$th gap. The cost is one pair of comparisons per number; the mean number of numbers examined before $n$ gaps are found is the subject of Exercise 3.3.2-3. On a bad sequence the loop need not end at all, for instance when no number lies in $[\alpha,\beta)$.

What the counts should look like for random input is the content of the next theorem.

**Theorem C3.3.3.2.5 (the probabilities of the gap lengths, TAOCP eq. 3.3.2-(4)).** For independent uniform $U_j$ and $p=\beta-\alpha$, the $n$ gap lengths found by the algorithm are independent, and each has the length $r$ with probability $p(1-p)^r$. So $\mathrm{COUNT}[0..t]$ has the multinomial law with the class probabilities $p_r=p(1-p)^r$ for $0\le r<t$ and $p_t=(1-p)^t$.

Node: 3.3.2-thm-gap · Lean: not yet stated

This reduces the gap test to the chi-square test with $k=t+1$ classes, where $n$ and $t$ are chosen so that each expected count $np_r$ is at least $5$. The special case $(\alpha,\beta)=(0,\frac12)$ is the test of runs above the mean. For $p=\frac14$ and $t=5$ the probabilities are $0.25,0.1875,0.1406,0.1055,0.0791$ for $r=0,\ldots,4$ and $0.2373$ for $r\ge5$, and they sum to $1$.

*Proof.* A gap has length $r$ when $r$ numbers outside the interval are followed by one inside, which has probability $(1-p)^rp$ by independence. The gaps use disjoint stretches of the sequence, so they are independent. The class probabilities add up to $1$ because $\sum_{r<t}p(1-p)^r=1-(1-p)^t$ is the geometric sum. This is Exercise 3.3.2-4, whose solution is in X2. $\square$

Counting how many distinct values a group contains gives a test that is easy to compute.

**Definition C3.3.3.2.6 (the poker test, TAOCP Section 3.3.2).** Cut the sequence $Y$ into $n$ disjoint groups of $k$ numbers. Count the groups by the number $r$ of distinct values they contain, and apply the chi-square test with the class probabilities of the next theorem. Classes of small probability are lumped together first. The classical poker test counts the patterns of the multiset of values, such as a pair or a full house.

Node: 3.3.2-def-poker · Lean: not yet stated

The number of distinct values depends on the whole group, is easier to compute than the patterns, and is nearly as sensitive. For $k=5$ it separates five classes, and the classes $r=1$ and $r=2$ are usually lumped because they are so rare. For $d=10$ the group $(3,1,3,7,2)$ has $4$ distinct values, which in poker is a pair.

**Theorem C3.3.3.2.7 (the law of the number of distinct values, TAOCP eq. 3.3.2-(5)).** Let ${k\brace r}$ be the Stirling number of the second kind. For independent uniform $Y_1,\ldots,Y_k$ on $\{0,\ldots,d-1\}$ the probability of exactly $r$ distinct values is $$p_r=\frac{d(d-1)\cdots(d-r+1)}{d^k}{k\brace r}.$$

Node: 3.3.2-thm-poker · Lean: not yet stated

The Stirling number counts the partitions of a $k$-set into $r$ nonempty parts and obeys ${k\brace r}=r{k-1\brace r}+{k-1\brace r-1}$ with ${0\brace 0}=1$. The proof counts the $d^k$ equally likely $k$-tuples, and the same count with the sizes of the blocks gives the probabilities of the seven-pattern poker test.

For $d=10$ and $k=5$ the formula gives $p_5=\frac{10\cdot9\cdot8\cdot7\cdot6}{10^5}=0.3024$, $p_4=\frac{5040}{10^5}\cdot10=0.504$, $p_3=0.18$, $p_2=0.0135$ and $p_1=0.0001$, which add up to $1$. Listing all $10^5$ groups by their pattern, the list of the sizes of the sets of equal values, gives the table below.

| pattern | groups | probability |
|---|---|---|
| all different $(1,1,1,1,1)$ | $30240$ | $0.3024$ |
| one pair $(2,1,1,1)$ | $50400$ | $0.5040$ |
| two pairs $(2,2,1)$ | $10800$ | $0.1080$ |
| three of a kind $(3,1,1)$ | $7200$ | $0.0720$ |
| full house $(3,2)$ | $900$ | $0.0090$ |
| four of a kind $(4,1)$ | $450$ | $0.0045$ |
| five of a kind $(5)$ | $10$ | $0.0001$ |

The table is a refinement of the formula. Two pairs and three of a kind both have $3$ distinct values, and together they make $18000$ groups, so $p_3=0.18$. A full house and four of a kind both have $2$, and together they make $1350$ groups, so $p_2=0.0135$.

*Proof.* A tuple with exactly $r$ distinct values is fixed by two choices. The first is the partition of the $k$ positions into $r$ classes of positions that hold equal values, and there are ${k\brace r}$ such partitions. The second is the assignment of distinct values to the $r$ classes, in $d(d-1)\cdots(d-r+1)$ ordered ways. Different pairs of choices give different tuples, so the number of tuples is the product, and dividing by $d^k$ gives $p_r$. For the recurrence, look at the element $k$ of a partition: it is either alone, which leaves ${k-1\brace r-1}$ partitions of the others, or it joins one of the $r$ parts of a partition of the others, which gives $r{k-1\brace r}$. $\square$

The poker count looks at a fixed number of draws. Turning the question around, how long must one draw before every value has appeared, gives the coupon collector's test.

**Algorithm C3.3.3.2.8 (data for the coupon collector's test, TAOCP Algorithm 3.3.2C).** Input: integers $Y_0,Y_1,\ldots$ with $0\le Y_j<d$, a number $n$ of segments and a cap $t>d$. Output: $\mathrm{COUNT}[r]$ for $d\le r<t$, the number of segments of length $r$, and $\mathrm{COUNT}[t]$, the number of segments of length $\ge t$.

Node: Algorithm 3.3.2C · Lean: not yet stated

A segment starts right after the previous one and ends with the number that completes the set $\{0,\ldots,d-1\}$, so the algorithm keeps a table of the values seen in the current segment and their number.

```text
COUNT[d..t] <- 0 ; j <- 0
repeat n times:
    seen[0..d-1] <- false ; q <- 0 ; r <- 0
    while q < d:
        v <- Y[j] ; j <- j + 1 ; r <- r + 1
        if not seen[v]: seen[v] <- true ; q <- q + 1
    COUNT[min(r, t)] <- COUNT[min(r, t)] + 1
```

Let $d=4$, $n=5$, $t=12$ and the digits $3,0,0,2,1,3,1,2,0,2,3,3,0,1,1,2,3,0,0,1,0,3,2,2,1,3,2,1,0,1$. The first segment is $3,0,0,2,1$, complete after $5$ digits, and the second is $3,1,2,0$, of length $4$. The third is $2,3,3,0,1$ with length $5$, the fourth $1,2,3,0$ with length $4$ and the fifth $0,1,0,3,2$ with length $5$. So $\mathrm{COUNT}[4]=2$, $\mathrm{COUNT}[5]=3$ and the other cells are $0$.

At the top of the inner loop the table `seen` marks the values among the digits read since the segment started, $q$ is the number of marked values and $r$ the number of digits read. The loop ends the first time $q=d$, which is the first moment the set is complete. Segments follow each other without a gap because $j$ is never reset. The cost is one table lookup per digit and $d$ cells to clear per segment; the mean number of digits examined before $n$ segments are found is Exercise 3.3.2-8.

**Theorem C3.3.3.2.9 (the lengths of the coupon segments, TAOCP eq. 3.3.2-(6)).** For independent uniform $Y_j$ the probability that a segment has the length $r\ge d$ is $$p_r=\frac{d!}{d^r}{r-1\brace d-1}.$$

Node: 3.3.2-thm-coupon · Lean: not yet stated

The probability of a length $\ge t$ is $1-\sum_{r=d}^{t-1}p_r$. The segments are disjoint blocks of independent numbers and their lengths are independent, so the counts are multinomial with these probabilities and the chi-square test with $k=t-d+1$ classes applies. A sequence that avoids a value for too long, or comes back to it too fast, is caught.

For $d=4$ and $t=12$ the probabilities $p_4,\ldots,p_{11}$ are $0.09375,\ 0.140625,\ 0.146484,\ 0.131836,\ 0.110229,\ 0.088440,\ 0.069237,\ 0.053387$, and $p_t=0.166012$ for $r\ge12$, which is what is left of the total $1$. The case $r=4$ is easy by hand: $\frac{24}{256}{3\brace 3}=\frac{24}{256}=0.09375$, the chance that the first four numbers are all different.

*Proof.* The main step is to split the event at the last number. A segment has the length exactly $r$ if and only if the first $r-1$ numbers contain exactly $d-1$ distinct values and the $r$th number is the missing value. By the poker theorem the first event has probability $d(d-1)\cdots2\,{r-1\brace d-1}/d^{r-1}=d!{r-1\brace d-1}/d^{r-1}$, since the product of $d-1$ factors from $d$ down to $2$ is $d!$. The $r$th number is the missing value with probability $1/d$, independently of the first $r-1$, and the product is $p_r$. The segments are independent because each length is a function of its own block, and the end of a segment is a stopping time: the numbers after it are independent of those before it, so each new segment starts afresh. $\square$

Sorting the numbers of a short group by size gives yet another class, the order itself. To count orders, each order needs a number.

**Algorithm C3.3.3.2.10 (the rank of a permutation, TAOCP Algorithm 3.3.2P).** Input: $t$ distinct numbers $U_1,\ldots,U_t$. Output: an integer $f$ with $0\le f<t!$ that depends only on the relative order of the numbers, with different orders giving different $f$.

Node: Algorithm 3.3.2P · Lean: not yet stated

The idea is to find the largest of the first $r$ numbers, note its position, send it to place $r$, and go on with the first $r-1$. The positions are the digits of a number in the factorial number system.

```text
f <- 0
for r from t down to 2:
    s <- the position (1..r) of the largest of U[1..r]
    f <- r*f + (s - 1)
    exchange U[s] and U[r]
return f
```

Run it on $0.31,0.77,0.12,0.56,0.45$ with $t=5$.

| $r$ | $s$ | $f$ after | the first $r$ numbers before the exchange |
|---|---|---|---|
| 5 | 2 | 1 | $0.31,0.77,0.12,0.56,0.45$ |
| 4 | 4 | 7 | $0.31,0.45,0.12,0.56$ |
| 3 | 2 | 22 | $0.31,0.45,0.12$ |
| 2 | 1 | 44 | $0.31,0.12$ |

The result is $f=44=4!\cdot1+3!\cdot3+2!\cdot1+1!\cdot0$. The cost is about $t^2/2$ comparisons and $t-1$ exchanges, which is fast for small $t$ such as $t\le5$. Why the output is a bijection is the content of the next theorem.

**Theorem C3.3.3.2.11 (the rank is a bijection, TAOCP Section 3.3.2).** The map from the orders of $t$ distinct numbers to $f$ is a bijection onto $\{0,1,\ldots,t!-1\}$. The inverse is: start with the numbers sorted ascending, and for $r=2,3,\ldots,t$ set $s\leftarrow f\bmod r$, $f\leftarrow\lfloor f/r\rfloor$, and exchange the entries at positions $s+1$ and $r$.

Node: 3.3.2-thm-rank · Lean: not yet stated

This is what lets the permutation test count orderings by the single number $f$, with $k=t!$ classes of probability $1/t!$ each. The number $f$ is a mixed-radix number whose digits $s-1$ have the radices $t,t-1,\ldots,2$. This is the factorial number system, in which every integer in $[0,t!)$ has a unique representation $\sum_{j=1}^{t-1}c_jj!$ with $0\le c_j\le j$.

The example above can be undone. From $f=44$ and $t=5$ the inverse starts from $0.12,0.31,0.45,0.56,0.77$. For $r=2$: $s=44\bmod2=0$, $f=22$, and exchanging positions $1$ and $2$ gives $0.31,0.12,0.45,0.56,0.77$. For $r=3$: $s=22\bmod3=1$, $f=7$, and exchanging positions $2$ and $3$ gives $0.31,0.45,0.12,0.56,0.77$. For $r=4$: $s=7\bmod4=3$, $f=1$, and exchanging positions $4$ and $4$ changes nothing. For $r=5$: $s=1$, $f=0$, and exchanging positions $2$ and $5$ gives $0.31,0.77,0.12,0.56,0.45$, the original order. For a larger test, run the rank on all $t!$ orders for $t\le6$ and check that every value from $0$ to $t!-1$ occurs exactly once.

*Proof.* The value of $f$ depends only on the positions $s_t,\ldots,s_2$ with $1\le s_r\le r$, and $f=\sum_{r=2}^t(s_r-1)\,(r-1)!$, because the multiplications by $r$ that follow the step $r$ give its digit the weight $(r-1)(r-2)\cdots2=(r-1)!$. The digit of weight $(r-1)!$ is at most $r-1$, so $0\le f\le\sum_{r=2}^{t}(r-1)(r-1)!=t!-1$. Now count by induction on $t$. After the step $r=t$ the largest number sits at position $t$, and the first $t-1$ numbers are in an order that the induction hypothesis determines from $(s_{t-1},\ldots,s_2)$; the position $s_t$ then says which number was exchanged with the last. So the orders and the sequences $(s_t,\ldots,s_2)$ correspond one to one, the map is injective on the $t!$ orders, and hence it is bijective onto the $t!$ values. By the uniqueness of the factorial representation the digits $s_r-1$ come out of $f$ in the order $r=2,3,\ldots$, by division with the radix $r$, and undoing the exchanges in the reverse order of the steps gives the inverse. $\square$

The run test looks at the order of neighbours in another way, and it is the one test here whose observations cannot be made independent.

**Definition C3.3.3.2.12 (runs up and the run test, TAOCP Section 3.3.2).** A run up of a sequence is a maximal block of consecutive increasing elements. Let $R_p$ be the number of runs of length exactly $p$ and $R'_p$ the number of runs of length $\ge p$, so that $R_p=R'_p-R'_{p+1}$. For a sequence of $n$ distinct numbers and a cap $t$, let $Q=(R_1-\mathrm E R_1,\ldots,R_{t-1}-\mathrm E R_{t-1},R'_t-\mathrm ER'_t)$ and let $C$ be the covariance matrix of $(R_1,\ldots,R_{t-1},R'_t)$ over the $n!$ equally likely orders. The run statistic is $Q^TC^{-1}Q$.

Node: 3.3.2-def-runs · Lean: not yet stated

A chi-square test on the counts $R_p$ would be wrong, because adjacent runs are dependent: after a long run the next one tends to be short. The covariance matrix $C$ records this dependence. By a theorem of Wolfowitz, which is quoted here without proof, the vector $(R_1,\ldots,R_{t-1},R'_t)$ is asymptotically normal as $n\to\infty$, so the statistic is asymptotically chi-square with $t$ degrees of freedom. The same test applies to runs down. The numbers $0.52,0.17,0.88,0.91,0.05,0.33,0.71,0.64$ split into the runs up $0.52\,|\,0.17\;0.88\;0.91\,|\,0.05\;0.33\;0.71\,|\,0.64$ of lengths $1,3,3,1$, so $R_1=2$, $R_2=0$ and $R_3=2$.

The means of the counts are needed first, and they have a closed form.

**Theorem C3.3.3.2.13 (the mean number of runs, TAOCP eq. 3.3.2-(17)).** For $n$ independent numbers with a continuous distribution and $1\le p\le n$,
$$\mathrm E R'_p=\frac{(n+1)p}{(p+1)!}-\frac{p-1}{p!}.$$

Node: 3.3.2-thm-runs-mean · Lean: not yet stated

Only the order of the numbers matters, and by symmetry all $n!$ orders are equally likely, so the mean over the orders is the mean for any continuous distribution. That is why the run test applies to so many kinds of sequences.

For $n=8$ the formula gives $\mathrm ER'_1=4.5$, the mean number of runs, then $\mathrm ER'_2=\frac{9\cdot2}{6}-\frac12=2.5$ and $\mathrm ER'_3=\frac{27}{24}-\frac{2}{6}=\frac{19}{24}$. Hence $\mathrm ER_1=2$, $\mathrm ER_2=\frac{41}{24}$ and $\mathrm ER'_3=\frac{19}{24}$, and averaging over all $8!$ orders gives the same values. The same enumeration gives the covariance matrix of $(R_1,R_2,R'_3)$ for $n=8$:
$$C=\begin{pmatrix}\frac{89}{60}&-\frac{19}{60}&-\frac14\\-\frac{19}{60}&\frac{7073}{6720}&-\frac{1191}{2240}\\-\frac14&-\frac{1191}{2240}&\frac{2761}{6720}\end{pmatrix}.$$
The off-diagonal entries are all negative, as the dependence of the runs suggests: more runs of one length leave less room for the others. For $n=6$ the formula gives $\frac72,\frac{11}6,\frac{13}{24}$ for $p=1,2,3$, and the enumeration of the $720$ orders agrees.

*Proof.* The idea is to write $R'_p$ as a sum of indicators and to use linearity. Let $Z_{p,i}=1$ when position $i$ begins a run of length $\ge p$, so that $R'_p=\sum_iZ_{p,i}$ and $\mathrm ER'_p=\sum_i\Pr(Z_{p,i}=1)$, with $i$ from $1$ to $n-p+1$, since a run of length $\ge p$ needs $p$ positions. For $i=1$ the event is $U_1<\cdots<U_p$, of probability $1/p!$. For $i\ge2$ the event is $U_{i-1}>U_i<U_{i+1}<\cdots<U_{i+p-1}$, which involves $p+1$ numbers with $(p+1)!$ equally likely orders. The orders in which the last $p$ numbers increase are fixed by the rank of the first number among the $p+1$, so there are $p+1$ of them. Exactly $p$ of these have the first number not the smallest, and these are the orders of the event. So the probability is $p/(p+1)!$. Hence
$$\mathrm ER'_p=\frac1{p!}+(n-p)\frac p{(p+1)!}=\frac{(p+1)+np-p^2}{(p+1)!}=\frac{(n+1)p-(p-1)(p+1)}{(p+1)!},$$
which is the stated value because $\frac{p-1}{p!}=\frac{(p-1)(p+1)}{(p+1)!}$. $\square$

The maximum test looks at a different feature, the largest number in each group.

**Definition C3.3.3.2.14 (the maximum-of-$t$ test, TAOCP Section 3.3.2).** For $0\le j<n$ let $V_j=\max(U_{tj},\ldots,U_{tj+t-1})$, the maximum of $t$ disjoint successive numbers. Apply the Kolmogorov-Smirnov test to $V_0,\ldots,V_{n-1}$ with $F(x)=x^t$ on $[0,1]$. An alternative is the frequency test on $V_0^t,\ldots,V_{n-1}^t$.

Node: 3.3.2-def-max · Lean: not yet stated

A defect that makes the largest numbers of a group too rare or too frequent can hide from a frequency test of the single numbers, and the maximum test is built to see it. With $t=3$ and the twelve numbers $0.52,0.17,0.88,0.91,0.05,0.33,0.71,0.64,0.25,0.40,0.96,0.12$ the four maxima are $0.88,0.91,0.71,0.96$. Their values $F(V)=V^3$ are $0.6815,0.7536,0.3579,0.8847$, and sorted they read $0.3579,0.6815,0.7536,0.8847$. The sorted-data formulas of Section 3.3.1 with $n=4$ give $K_4^+=2\cdot\max(0.25-0.3579,\,0.5-0.6815,\,0.75-0.7536,\,1-0.8847)=2\cdot0.1153=0.2305$ and $K_4^-=2\max(0.3579,0.4315,0.2536,0.1347)=0.8629$. Smirnov's formula of Section 3.3.1 turns these into the percentiles $0.160$ and $0.828$, so the sample is ordinary.

**Theorem C3.3.3.2.15 (the law of the maximum, TAOCP Section 3.3.2).** If $U_1,\ldots,U_t$ are independent and uniform on $[0,1]$ then $\max(U_1,\ldots,U_t)$ has the distribution function $F(x)=x^t$ for $0\le x\le1$.

Node: 3.3.2-thm-max · Lean: not yet stated

This is the distribution function that the Kolmogorov-Smirnov test needs. For $t=2$ and $x=0.7$ the probability that both numbers are at most $0.7$ is $0.49$. Why the alternative form, the frequency test of $V^t$, is valid is Exercise 3.3.2-15.

*Proof.* The event $\max\le x$ holds exactly when every $U_i\le x$, and by independence its probability is $x\cdot x\cdots x=x^t$. $\square$

Now to the case where chi-square fails because there are far more classes than observations.

**Theorem C3.3.3.2.16 (the exact law of the number of collisions, TAOCP Section 3.3.2).** Throw $n$ balls independently and uniformly into $m$ urns, and let a collision be a ball that falls into an urn that already holds a ball. Then the probability of exactly $c$ collisions is $$\Pr(c)=\frac{m(m-1)\cdots(m-n+c+1)}{m^n}{n\brace n-c}.$$

Node: 3.3.2-thm-collision · Lean: not yet stated

The mean number of collisions is $n-m\bigl(1-(1-1/m)^n\bigr)$. The test is used when $m$ is much larger than $n$, so that almost every class would have an expected count below one. It gives a way to test a long vector of bits: with $m=2^{18}$, each block of eighteen successive bits is one urn, and with $n=2^{12}$ balls the expected number of collisions is about $31.8$. A generator passes if the number of collisions is neither too small nor too large.

For $m=16$ and $n=5$ the numbers of occupied urns $5,4,3,2,1$ have probabilities $0.4999,\ 0.4166,\ 0.0801,\ 0.0034,\ 0.000015$, and the collisions are $n$ minus these numbers. Two of them are visible without the formula: all five balls land in different urns with probability $\frac{16\cdot15\cdot14\cdot13\cdot12}{16^5}$, and all five land in one urn with probability $16/16^5$. The mean number of collisions is $5-16(1-(15/16)^5)=0.5871\ldots$.

*Proof.* The number of collisions is $n$ minus the number $j$ of occupied urns, since a ball that does not fall into an empty urn is a collision and a ball that does fills one more urn. By the poker theorem, with the $n$ balls as positions and the $m$ urns as values, the probability of $j=n-c$ occupied urns is $m^{\underline{j}}{n\brace j}/m^n$. For the mean, an urn is empty with probability $(1-1/m)^n$, so by linearity the mean number of occupied urns is $m(1-(1-1/m)^n)$, and the mean number of collisions is $n$ minus this. $\square$

For $m=2^{18}$ the Stirling numbers are far too large to use directly, and a recurrence on the balls is better.

**Algorithm C3.3.3.2.17 (the distribution of the collisions, TAOCP Algorithm 3.3.2S).** Input: $m$, $n$ and a threshold $\varepsilon$ such as $10^{-20}$. Output: the probabilities $A[j]$ that exactly $j$ urns are occupied, from which the number of collisions $n-j$ and its percentage points follow.

Node: Algorithm 3.3.2S · Lean: not yet stated

The number of occupied urns is a Markov chain: if $j$ urns are occupied, the next ball goes to an occupied urn with probability $j/m$ and to an empty one with probability $(m-j)/m$. The algorithm keeps the probabilities of the states and updates them ball by ball, and it drops the states of probability below $\varepsilon$, so that only a short window around the mean survives.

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

Take $m=4$ and $n=3$. After the first ball $A[1]=1$. After the second, $A[1]=\frac14$ and $A[2]=\frac34$. After the third, $A[1]=\frac14\cdot\frac14=\frac1{16}$, then $A[2]=\frac14\cdot\frac34+\frac34\cdot\frac24=\frac3{16}+\frac{6}{16}=\frac9{16}$, and $A[3]=\frac34\cdot\frac24=\frac6{16}$, with sum $\frac{16}{16}$. This agrees with the theorem, which gives $\Pr(\text{3 occupied})=\frac{4\cdot3\cdot2}{64}{3\brace 3}=\frac{24}{64}=\frac6{16}$.

The invariant is that after $b$ balls the table holds $\Pr(j\text{ occupied})$ for every $j$, except for the entries dropped below $\varepsilon$. The step from $b$ to $b+1$ balls is the rule above, by the law of total probability, and the start is the state of one ball, which occupies one urn. The mass lost by dropping entries is at most $n$ times $\varepsilon$ times the number of states, which is negligible. Each of the $n-1$ rounds runs over the window of states, whose width is of the order of the standard deviation of the number of collisions. For $m=2^{18}$ and $n=2^{12}$ with $\varepsilon=10^{-20}$ the final window is $j\in[4004,4096]$, which is $93$ states, and the total probability is $1$ up to $6\cdot10^{-16}$.

The percentage points follow by summing: the probability of at most $c_0$ collisions is the sum of $A[j]$ over $j\ge n-c_0$. For $m=2^{18}$, $n=2^{12}$ the mean number of collisions is $31.826$, close to the approximation $n^2/2m=32$, and the table gives the points at which the test would reject.

| collisions $\le$ | 19 | 22 | 24 | 31 | 39 | 42 | 45 |
|---|---|---|---|---|---|---|---|
| probability | 0.0095 | 0.0417 | 0.0906 | 0.4881 | 0.9119 | 0.9676 | 0.9901 |

The next test also looks for coincidences, but among differences instead of values.

**Definition C3.3.3.2.18 (the birthday spacings test, TAOCP Section 3.3.2).** Take $n$ numbers $Y_1,\ldots,Y_n$ in $\{0,\ldots,m-1\}$ (the birthdays in a year of $m$ days). Sort them to $Y_{(1)}\le\cdots\le Y_{(n)}$ and form the $n$ spacings $S_i=Y_{(i+1)}-Y_{(i)}$ for $i<n$ and $S_n=Y_{(1)}+m-Y_{(n)}$ (the circular spacing). Sort the spacings and let $R$ be the number of indices $i\ge2$ with $S_{(i)}=S_{(i-1)}$. Repeat for many groups and compare the distribution of $R$ with its law.

Node: 3.3.2-def-birthday · Lean: not yet stated

For truly random input the number $R$ is nearly Poisson with mean $n^3/(4m)$ when $m$ is much larger than $n^2$. The handbook does not prove this law. The test matters because a sequence with a linear relation among a few terms makes spacings coincide. For $m=100$ and the birthdays $17,5,60,22,81$ the sorted order is $5,17,22,60,81$, the spacings are $12,5,38,21$ and, circularly, $5+100-81=24$. Sorted they read $5,12,21,24,38$, no two are equal, and $R=0$.

The Poisson law can be seen in a simulation. With $m=2^{25}$ and $n=512$ the mean is $n^3/4m=1$, so $R$ should be nearly Poisson with mean $1$, with probabilities $0.3679,\ 0.3679,\ 0.1839,\ 0.0803$ for $R=0,1,2,\ge3$. Drawing $20000$ groups of $512$ numbers with Python's Mersenne twister (`random.Random(2024).randrange(2**25)`) gives the relative frequencies $0.3723,\ 0.3677,\ 0.1818,\ 0.0782$, with mean $0.987$. Each differs from the Poisson value by at most $0.0044$, and a relative frequency near $0.37$ from $20000$ groups has a standard deviation of about $0.0034$. The frequencies also agree, within $0.0035$, with the probabilities $0.3688,\ 0.3699,\ 0.1835,\ 0.0787$ that Section 3.3.2 lists for this $m$ and $n$.

The relative frequencies of the simulation are not a proof, but a theorem shows why a lagged generator cannot pass the same test.

**Theorem C3.3.3.2.19 (a lag relation forces equal spacings, TAOCP Section 3.3.2).** If $X_n=(X_{n-l}+X_{n-k})\bmod m$ with $0<l<k$, then $X_n-X_{n-l}\equiv X_{n-k+l}-X_{n-2k+l}\pmod m$ for $n\ge2k-l$. In particular for $(l,k)=(24,55)$: $X_n-X_{n-24}\equiv X_{n-31}-X_{n-86}$ and $X_n-X_{n-31}\equiv X_{n-24}-X_{n-86}$.

Node: 3.3.2-thm-lag · Lean: not yet stated

Two differences between terms of the sequence are equal, so two spacings between sorted terms are likely to coincide whenever the terms are close. A random sequence gives $R\approx1$ in the experiment above, and a lagged additive generator gives more. To see this, run $X_n=(X_{n-24}+X_{n-55})\bmod2^{25}$ from the initial values $X_0,\ldots,X_{54}$ drawn with `random.Random(5).randrange(2**25)`, discard $X_0,\ldots,X_{999}$ and take $2000$ blocks of $512$ consecutive outputs. The relative frequencies of $R=0,1,2,\ge3$ are $0.068,\ 0.1865,\ 0.2475,\ 0.498$ with mean $2.65$, far from $1$. The terms of even index of the same run, in $2000$ blocks of $512$, give $0.3685,\ 0.3695,\ 0.1815,\ 0.0805$ with mean $1.00$, as for random input. So the generator fails on its consecutive outputs and passes on every second one, which anticipates the subject of tests on subsequences.

*Proof.* The recurrence at index $n$ gives $X_n-X_{n-l}=X_{n-k}$. The recurrence at index $n-k+l$ gives $X_{n-k+l}=X_{n-k}+X_{n-2k+l}$, that is $X_{n-k+l}-X_{n-2k+l}=X_{n-k}$. Both differences equal $X_{n-k}$, which proves the congruence. For $(24,55)$ the first relation is the case $n-k+l=n-31$ and $n-2k+l=n-86$. The second is the same identity read differently: $X_n=X_{n-24}+X_{n-55}$ and $X_{n-31}=X_{n-55}+X_{n-86}$ give on subtraction $X_n-X_{n-31}=X_{n-24}-X_{n-86}$. $\square$

The last tests measure dependence directly.

**Definition C3.3.3.2.20 (the serial correlation coefficient, TAOCP eq. 3.3.2-(23)).** For numbers $U_0,\ldots,U_{n-1}$, not all equal, the serial correlation coefficient is
$$C=\frac{n(U_0U_1+U_1U_2+\cdots+U_{n-2}U_{n-1}+U_{n-1}U_0)-(U_0+\cdots+U_{n-1})^2}{n(U_0^2+\cdots+U_{n-1}^2)-(U_0+\cdots+U_{n-1})^2}.$$

Node: 3.3.2-def-correlation · Lean: not yet stated

This is the correlation coefficient between the sequence and the same sequence shifted by one place around a circle, and it measures how far $U_{j+1}$ depends linearly on $U_j$. For a random sequence it is near $0$ but not exactly $0$, as the next theorem shows. For $(0.1,0.9,0.2,0.8,0.3,0.7)$ with $n=6$ the sum is $3$, the sum of squares is $2.08$ and the cyclic sum of products is $0.95$. So the numerator is $6\cdot0.95-9=-3.3$, the denominator is $6\cdot2.08-9=3.48$, and $C=-0.948$. The strong negative value says that a number tends to be followed by one on the other side of the mean, as the alternation of low and high values suggests.

**Theorem C3.3.3.2.21 (the range and mean of the correlation, TAOCP Section 3.3.2).** Let $a_j=U_j-\bar u$ with $\bar u$ the mean, indices mod $n$. Then $C=\sum_ja_ja_{j+1}/\sum_ja_j^2$, so $-1\le C\le1$, and $C=-1$ if and only if $a_{j+1}=-a_j$ for all $j$, while $C=1$ would need all $a_j$ equal, which is excluded. If the $U_j$ are $n\ge3$ fixed distinct numbers in a uniformly random order, the mean of $C$ is $-1/(n-1)$.

Node: 3.3.2-thm-correlation · Lean: not yet stated

The first part says that $C$ is a genuine correlation coefficient, a number in $[-1,1]$. The second says that the right target for a random sequence is slightly below $0$, so a test compares $C$ with $-1/(n-1)$ rather than with $0$. Since the standard deviation of $C$ is about $1/\sqrt n$, the shift $1/(n-1)$ is small for large $n$ but not for small ones. Over all $120$ orders of the numbers $1,3,4,9,10$ the mean of $C$ is exactly $-1/4$, the smallest value is $-0.797$ and the largest $0.297$. The bound $\pm1$ is not reached for this set, because $a_{j+1}=\pm a_j$ for all $j$ is impossible for distinct values around a cycle of odd length.

*Proof.* Since $\sum_ja_j=0$, the numerator of $C$ is $n\sum_ja_ja_{j+1}$ and the denominator is $n\sum_ja_j^2$, which gives the centred form. The bounds are the Cauchy-Schwarz inequality for the vectors $(a_j)$ and $(a_{j+1})$, which have the same length, and equality holds exactly when they are proportional with ratio $\pm1$. For the mean, the denominator $\sum_ja_j^2$ is the same for every order, so only the numerator varies. For a random order and two different places $i\ne j$ the pair $(a_i,a_j)$ is a uniformly random ordered pair of two different values among $a_1,\ldots,a_n$ (these are the centred numbers in some fixed order), so its product has mean $\frac{(\sum a)^2-\sum a^2}{n(n-1)}=-\frac{\sum a^2}{n(n-1)}$. The sum has $n$ terms $a_ja_{j+1}$, each over two different places because $n\ge3$, so the mean of the sum is $-\sum a^2/(n-1)$, and $\mathrm EC=-1/(n-1)$. $\square$

Finally, the tests above need not be applied to the whole sequence.

**Definition C3.3.3.2.22 (tests on subsequences, TAOCP Section 3.3.2).** For a step $k\ge2$ and an offset $b$, the subsequence of $X_0,X_1,\ldots$ is $Y_j=X_{kj+b}$. A test on subsequences applies any of the tests above to $Y_0,Y_1,\ldots$.

Node: 3.3.2-def-subsequence · Lean: not yet stated

A program that uses every $k$th number of a generator, or one value for each call of a routine that consumes $k$ numbers, depends on the subsequence and not on the whole sequence, and a generator may pass on the one and fail on the other. The lagged generator above is an example in the other direction, failing on consecutive outputs and passing on the even-indexed ones. For $X_{j+1}=(77X_j+1)\bmod256$ with $X_0=0$ the even-indexed terms are $0,78,204,\ldots$, and the theorem below shows that they follow a generator with multiplier $41$ and increment $78$.

**Theorem C3.3.3.2.23 (a subsequence of a linear congruential sequence, TAOCP Section 3.3.2).** If $X_{j+1}=(aX_j+c)\bmod m$ then $X_{j+k}\equiv a^kX_j+c(1+a+\cdots+a^{k-1})\pmod m$, so the subsequence $Y_j=X_{kj+b}$ satisfies $Y_{j+1}=(a'Y_j+c')\bmod m$ with $a'=a^k\bmod m$ and $c'=c(1+a+\cdots+a^{k-1})\bmod m$.

Node: 3.3.2-thm-subsequence · Lean: not yet stated

A subsequence of a linear congruential sequence is again one, with a power of the multiplier. Testing the subsequences of a good generator therefore tests the multiplier $a^k\bmod m$, which may be poor even though $a$ is good. For $a=16807$, $m=2^{31}-1$, $c=0$ and $k=3$ the multiplier of every third term is $16807^3\bmod(2^{31}-1)=1622650073$. For $a=77$, $c=1$, $m=256$, $k=2$ it is $a'=5929\bmod256=41$ and $c'=1+77=78$, and the check $X_0=0$, $X_2=78$, $X_4=204$ against $41\cdot78+78=3276\equiv204\pmod{256}$ works.

*Proof.* Induct on $k$. For $k=1$ the claim is the recurrence. If it holds for $k$, then $X_{j+k+1}=aX_{j+k}+c\equiv a(a^kX_j+c(1+\cdots+a^{k-1}))+c=a^{k+1}X_j+c(1+a+\cdots+a^k)$. Applying the result with $j$ replaced by $kj+b$ gives the recurrence of $Y$. $\square$

### Algorithms and programs

The algorithms of the section sit beside the tests that use them above: the gap, coupon collector and permutation tests collect their counts in one pass, and the collision test carries a table of probabilities over a short window. A program that runs a full battery chooses $n$ and $d$ so that every class has an expected count of at least $5$, and applies the two-level procedure of Section 3.3.1 when a test is repeated.

### Costs and comparisons

The tests differ in how many numbers they consume and how much memory they need, and the table puts them side by side.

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
| 3.3.2-35 | 32 | ▶ HM | - | not yet stated | - |

Exercises 3.3.2-1 and 3.3.2-2 come first: they ask why the serial pairs must be disjoint and how the test extends to triples. Exercises 3.3.2-3, 3.3.2-4 and 3.3.2-8 test the proofs of the gap and coupon collector theorems, and Exercise 3.3.2-15 completes the maximum test. Exercises 3.3.2-17 and 3.3.2-19 treat the serial correlation coefficient, and the last proof of the section gives a short argument for the mean of Exercise 3.3.2-19. The later exercises lead further, into the run test and its covariance matrix, the collision and birthday spacings laws, and the tests on subsequences. Exercise 3.3.2-11 has the rating 00. A dash in the last column means that the companion volume has no solution pointer for the exercise.

### Lean

None of the results of this section has a Lean statement yet, so nothing here rests on a machine-checked proof. The finite statements would be the natural first ones: the lemma on $\lfloor dU\rfloor$, the bijection of the permutation rank, the recurrence of the subsequence theorem, and the bound $-1\le C\le1$ by the Cauchy-Schwarz inequality.

### Notes and history

Three points rest on a quotation or on computation instead of proof. The asymptotic normality of the run counts is Wolfowitz's theorem, quoted without proof. The Poisson-like law of the birthday spacings count rests on the heuristic mean $n^3/(4m)$ and is shown only by simulation. The percentage points of the collision test are computed from the exact distribution and may differ from printed tables in the last digit. The mean of the serial correlation coefficient over all orders is due to J. P. Butler.
