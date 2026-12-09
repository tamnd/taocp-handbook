---
title: The birthday problem, occupancy and hashing
follows: "3.3.2"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.5, GKP94:9.6, GrKn90:3, dBr81:6]
requires: [P2, P3, P5.1, P5.2, P5.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The birthday problem, occupancy and hashing

### Statement

Throw $m$ balls, one after another and independently, into $n$ boxes, each ball landing in each box with probability $1/n$. Four questions about this experiment recur in TAOCP, and each has its own asymptotic answer: when does the first box receive a second ball (the birthday problem, behind the birthday spacings test of TAOCP Section 3.3.2); how many boxes stay empty; how long must one throw until no box is empty (the coupon collector's problem); and how many probes does a hash table need when a key looks at the slots in a random order (TAOCP Section 6.4). All four use the functions of Section 6.1 and the expansions of Chapter 3.

**Definition P5.6.17 (the no-collision probability).** For integers $0 \le m \le n$ let $p_m = p_m(n) = \dfrac{n!}{(n-m)!\,n^m} = \displaystyle\prod_{i=0}^{m-1}\Bigl(1 - \frac in\Bigr)$, and put $p_m = 0$ for $m > n$. It is the probability that $m$ balls fall in $m$ different boxes.

**Example P5.6.18.** For $n = 5$ and $m = 3$: $p_3 = \frac{5 \cdot 4 \cdot 3}{125} = \frac{12}{25}$.

**Example P5.6.19.** For $n = 365$ the numbers are $p_{22} = 0.52430469$ and $p_{23} = 0.49270277$, so the chance that $23$ people all have different birthdays (in a year of $365$ equally likely days) falls below one half for the first time at $m = 23$.

Let $T$ be the number of the first ball that falls into a box that is already occupied. Then $T > m$ exactly when the first $m$ balls are in different boxes, so $P(T > m) = p_m$. The sum $Q(n)$ of Section 6.1 is $\sum_{m \ge 1} p_m$.

**Theorem P5.6.20 (the waiting time for the first collision).** For $n \ge 1$:

1. $E\,T = \sum_{m \ge 0} p_m = 1 + Q(n)$,
2. $\sum_{m \ge 0} m\,p_m = n$,
3. $\operatorname{Var} T = 2n - Q(n) - Q(n)^2$,
4. $E\,T = 1 + \sqrt{\pi n/2} - \frac13 + \frac1{12}\sqrt{\pi/(2n)} + O(1/n)$ and
$\operatorname{Var} T = \bigl(2 - \frac\pi2\bigr)n - \frac13\sqrt{\pi n/2} + \frac29 - \frac\pi{12} + O(n^{-1/2})$.

Node: none · Lean: not yet stated

**Example P5.6.21.** For $n = 3$: $p_0, p_1, p_2, p_3 = 1, 1, \frac23, \frac29$, and $E\,T = 1 + \frac{17}9 = \frac{26}{9}$. Also $\sum m p_m = 1\cdot 1 + 2 \cdot \frac23 + 3 \cdot \frac29 = 3 = n$. The variance by item 3 is $6 - \frac{17}{9} - \frac{289}{81} = \frac{44}{81}$. Directly, $E\,T^2 = \sum (2m+1)p_m = 1 + 3 + \frac{10}{3} + \frac{14}{9} = \frac{80}9$, and $\frac{80}9 - \bigl(\frac{26}9\bigr)^2 = \frac{44}{81}$ as well.

**Example P5.6.22.** For $n = 365$: $E\,T = 24.6165859$ and $\operatorname{Var} T = 148.640$, so the standard deviation is $12.19$. The first two terms of the variance formula, with the constant, give $148.638$. For $n = 10^4$ the exact variance is $4250.2204$ and the formula gives $4250.2200$; the difference $0.0004$ is about $0.04/\sqrt n$, as the $O(n^{-1/2})$ in item 4 predicts.

The next result says that the first collision comes at the median when the exponent of $e^{-m^2/(2n)}$ reaches $\ln 2$.

**Theorem P5.6.23 (no collision, with an explicit error).** For $n \ge 2$ and $1 \le m \le n/2$,
$$-\ln p_m = \frac{m(m-1)}{2n} + \frac{m(m-1)(2m-1)}{12n^2} + \frac{m^2(m-1)^2}{12n^3} + \rho_m,\qquad 0 \le \rho_m \le \frac{m^5}{20\,n^4\,(1 - m/n)}.$$
Consequently $p_m \le e^{-m(m-1)/(2n)}$, and if $m \le c\sqrt n$ then $p_m = e^{-m(m-1)/(2n)}\bigl(1 + O(m^3/n^2)\bigr)$.

Node: none · Lean: not yet stated

**Example P5.6.24.** For $n = 365$ and $m = 23$ the three terms are $0.69315068$, $0.01424282$ and $0.00043877$. They add to $0.70783228$, and the exact value is $-\ln p_{23} = 0.7078492$, so $\rho_{23} = 1.69 \cdot 10^{-5}$, below the bound $1.94 \cdot 10^{-5}$.

**Example P5.6.25.** For $n = 10^4$ and $m = 118$ the terms are $0.6903$, $0.00270368$ and $0.0000158838$, with sum $0.69301956$, while $-\ln p_{118} = 0.69301967$. Here $\rho_{118} = 1.13 \cdot 10^{-7}$ and the bound is $1.16 \cdot 10^{-7}$. The bound is nearly attained because the series is dominated by its first omitted power.

**Corollary P5.6.26 (the median of the first collision).** Let $m_n$ be the least integer $m$ with $p_m < \frac12$. Then
$$m_n = \Bigl\lceil \sqrt{2n\ln 2} + \tfrac{3 - 2\ln 2}{6} + \epsilon_n\Bigr\rceil,\qquad \epsilon_n = O(n^{-1/2}),$$
and $\frac{3 - 2\ln 2}{6} = 0.268951$.

Node: none · Lean: not yet stated

**Example P5.6.27.** For $n = 365$: $\sqrt{2n\ln 2} = 22.4944$, and adding $0.2690$ gives $22.7633$, whose ceiling is $23 = m_{365}$. For $n = 10^4$: $117.7410 + 0.2690 = 118.0100$ and $m_n = 119$. For $n = 10^6$: $1177.4100 + 0.2690 = 1177.6790$ and $m_n = 1178$.

**Example P5.6.28.** The real solution of $p(m) = \frac12$, with $p$ continued by the gamma function, is $22.7677$, $118.0108$ and $1177.6791$ for the three values of $n$. The gaps from $\sqrt{2n\ln 2} + \frac{3 - 2\ln 2}6$ are $0.00435$, $0.000834$ and $0.0000835$. Multiplied by $\sqrt n$ they are $0.0832$, $0.0834$ and $0.0835$, as $\epsilon_n = O(n^{-1/2})$ requires. The limit of these products is proved in Exercise 6.2-11, which carries the proof of the corollary one order further: it is $\bigl(\frac18 - \frac{(\ln 2)^2}{18}\bigr)/\sqrt{2\ln 2} = 0.08350$.

Now count the empty boxes.

**Definition P5.6.29 (the number of empty boxes).** Let $X = X(m, n)$ be the number of boxes that stay empty after $m$ balls have been thrown into $n$ boxes.

**Example P5.6.30.** With $n = 3$ boxes and $m = 3$ balls there are $27$ outcomes; $X = 2$ for the $3$ outcomes with all balls in one box, $X = 1$ for the $18$ outcomes with two boxes used, and $X = 0$ for the $6$ with all boxes used.

**Example P5.6.31.** With $n = 5$, $m = 4$: $X \ge 1$ always, since $4$ balls fill at most $4$ boxes, and $X = 1$ happens with probability $p_4 = \frac{5 \cdot 4 \cdot 3 \cdot 2}{625} = \frac{24}{125}$.

**Theorem P5.6.32 (empty boxes).** For $m \ge 0$ and $n \ge 2$:

1. $E\,X = n(1 - \frac1n)^m$,
2. $\operatorname{Var} X = n(1 - \frac1n)^m + n(n-1)(1 - \frac2n)^m - n^2(1 - \frac1n)^{2m}$.
3. If $m = \alpha n$ is an integer, then $E\,X = n e^{-\alpha}\bigl(1 - \frac{\alpha}{2n} + \eta\bigr)$ with $|\eta| \le (\alpha + \alpha^2)/n^2$.
4. In the same situation $\operatorname{Var} X = n\bigl(e^{-\alpha} - (1 + \alpha)e^{-2\alpha}\bigr) + O(1)$, where the constant in $O(1)$ depends on $\alpha$ only.

Node: none · Lean: not yet stated

**Example P5.6.33.** For $m = n = 3$: $E\,X = 3 \cdot \frac8{27} = \frac89$ and $\operatorname{Var} X = \frac89 + 6 \cdot \frac1{27} - 9 \cdot \frac{64}{729} = \frac{26}{81}$. Both values agree with the $27$ outcomes above ($E\,X = (3\cdot 2 + 18 \cdot 1)/27 = \frac89$).

**Example P5.6.34.** For $m = n = 10^4$: $E\,X = 3678.610464$ and the formula of item 3 without $\eta$ gives $3678.610472$, so $n^2\eta = -0.2083$, well inside the bound $2$. The variance is $972.1078$ against the leading term $n(e^{-1} - 2e^{-2}) = 972.0887$; the difference $0.0191$ is the $O(1)$ of item 4. It is $0.0207, 0.0192, 0.01908, 0.01906$ for $n = 10, 100, 1000, 10^4$.

The time to fill every box is the coupon collector's problem.

**Definition P5.6.35 (waiting time to fill all boxes).** Let $W = W(n)$ be the number of balls needed until every one of the $n$ boxes holds a ball, and let $H_n^{(2)} = \sum_{k=1}^{n} k^{-2}$.

**Example P5.6.36.** For $n = 1$ one ball does it, so $W = 1$. For $n = 2$, $W - 1$ is the number of throws until the other box is hit, a geometric variable with success probability $\frac12$, so $P(W = k) = 2^{-(k-1)}$ for $k \ge 2$ and $E\,W = 1 + 2 = 3$, which is $2H_2 = 3$.

**Example P5.6.37.** For $n = 3$: $E\,W = 3(1 + \frac12 + \frac13) = \frac{11}{2}$.

**Theorem P5.6.38 (the coupon collector).** For $n \ge 1$:

1. $E\,W = n H_n$ and $\operatorname{Var} W = n^2 H_n^{(2)} - n H_n$.
2. $E\,W = n\ln n + \gamma n + \frac12 - \frac1{12n} + \frac{\theta_1}{120\,n^3}$ with $0 \le \theta_1 \le 1$.
3. $\operatorname{Var} W = \frac{\pi^2}6 n^2 - n\ln n - (1 + \gamma)n - \frac1{12n} + \frac1{40 n^3} + \frac{\theta_2}{n^5}$ with $-\frac1{42} \le \theta_2 \le \frac1{252}$.
4. For every integer $m \ge 0$, with $\mu_1 = n(1 - \frac1n)^m$ and $\mu_2 = \binom n2(1 - \frac2n)^m$,
$$\mu_1 - \mu_2 \le P(W > m) \le \mu_1 \le n e^{-m/n}.$$
5. For fixed real $c$ and $m = \lceil n\ln n + cn\rceil$, $\mu_1 = e^{-c} + O(\ln n/n)$ and $\mu_2 = \frac12 e^{-2c} + O(\ln n/n)$.

Node: none · Lean: not yet stated

**Example P5.6.39.** For a deck of $n = 52$ cards drawn with replacement until every card has appeared, $E\,W = 235.978285436$ and $\operatorname{Var} W = 4160.42022643$, a standard deviation of $64.50$. Item 2 with $\theta_1 = 0$ is off by $5.926 \cdot 10^{-8}$, and the bound $\frac1{120 n^3}$ is $5.927 \cdot 10^{-8}$. In item 3 the five terms written give $\operatorname{Var} W$ with $\theta_2 = -0.0198$, inside $[-\frac1{42}, \frac1{252}]$. Also $n\ln n = 205.46467$ and $\gamma n = 30.01522$, so the leading terms of $E\,W$ add up to $235.97989$ with the $\frac12$.

**Example P5.6.40.** The bounds of item 4 for $n = 52$ are listed with the exact $P(W > m)$ from inclusion and exclusion:

| $c$ | $m$ | $\mu_1 - \mu_2$ | $P(W > m)$ | $\mu_1$ | $e^{-c}$ |
|---|---|---|---|---|---|
| 1 | 258 | $0.29348$ | $0.29806$ | $0.34693$ | $0.36788$ |
| 2 | 310 | $0.11944$ | $0.11966$ | $0.12639$ | $0.13534$ |
| 3 | 362 | $0.045142$ | $0.045152$ | $0.046047$ | $0.049787$ |
| 4 | 414 | $0.016658$ | $0.016658$ | $0.016775$ | $0.018316$ |

The last two digits shown for $c = 4$ agree with the left bound. After $n\ln n + 4n$ draws all but $1.7$ percent of the runs have ended.

Finally, a hash table. Keys are inserted into a table of $M$ slots, and a key looks at the slots in an order that depends on its hash value.

**Definition P5.6.41 (uniform probing).** In *uniform probing* each key has a probe order that is a random permutation of the $M$ slots, all $M!$ permutations equally likely and independent for different keys. A search for a key follows its probe order until it finds the key or an empty slot. Let $U_N$ be the expected number of probes of an unsuccessful search in a table with $N$ keys, and $S_N$ the expected number of probes of a successful search, averaged over the $N$ keys.

**Example P5.6.42.** For $M = 3$ and $N = 2$ the unsuccessful search sees the one empty slot at the position of a random permutation; its expected position is $\frac{4}{2} = 2$. This is the value of the theorem below, $U_2 = \frac{M+1}{M-N+1} = 2$.

**Example P5.6.43.** For $M = 3$ and $N = 1$: $U_1 = \frac43$, and $S_1 = 1$, because the lone key was inserted in an empty table.

**Theorem P5.6.44 (uniform probing).** For $0 \le N < M$:

1. $U_N = \dfrac{M+1}{M-N+1}$,
2. $S_N = \dfrac{M+1}{N}\bigl(H_{M+1} - H_{M-N+1}\bigr)$ for $N \ge 1$.
3. If $N = \alpha M$ with $0 < \alpha < 1$ fixed then $U_N = \frac{1}{1-\alpha} - \frac{\alpha}{(1-\alpha)(M(1-\alpha)+1)}$ and
$$S_N = \frac1\alpha\ln\frac1{1-\alpha} + \frac1M\Bigl(\frac1\alpha\ln\frac1{1-\alpha} - \frac{3}{2(1-\alpha)}\Bigr) + O(M^{-2}).$$

Node: none · Lean: not yet stated

**Example P5.6.45.** For the six pairs $(M, N) = (3,1), (3,2), (4,2), (4,3), (5,3), (5,4)$, the averages over every choice of a permutation for every key are exactly the fractions $(M+1)/(M-N+1)$ and $\frac{M+1}N(H_{M+1} - H_{M-N+1})$ of the theorem. For $(M, N) = (4, 2)$, for instance, $U_2 = \frac53$ and $S_2 = \frac52\bigl(\frac1 4 + \frac15\bigr) = \frac98$.

**Example P5.6.46.** For $\alpha = \frac12$: $U = 1.98039216, 1.99800399, 1.99980004$ and $S = 1.37049996, 1.38468415, 1.38613303$ for $M = 100, 1000, 10^4$. The limits are $2$ and $2\ln 2 = 1.38629$. The two-term form gives $1.3701573, 1.38468066, 1.38613299$; the differences from $S$ times $M^2$ are $3.43, 3.49, 3.499$, which supports the $O(M^{-2})$.

Uniform probing is an idealisation. The method in common use, linear probing, tries the slot $h$, then $h+1$, $h+2$, and so on around the table. The averages are given by sums of the same type as $Q$.

**Definition P5.6.47 (the sums $Q_r$).** For $r = 0, 1$ and integers $0 \le N \le M$, $Q_r(M, N) = \sum_{k \ge 0}\binom{r+k}{k}\dfrac{N(N-1)\cdots(N-k+1)}{M^k}$. The sum has $N+1$ terms, $k = 0, \dots, N$.

**Example P5.6.48.** $Q_0(3, 1) = 1 + \frac13 = \frac43$ and $Q_1(3, 2) = 1 + 2\cdot\frac23 + 3 \cdot \frac{2}{9} = 3$.

**Example P5.6.49.** $Q_0(M, M-1) = Q(M)$ of Section 6.1, since $\frac{(M-1)^{\underline k}}{M^k}$ is the term $k+1$ of $Q(M)$. For $M = 3$ this is $1 + \frac23 + \frac29 = \frac{17}{9}$.

**Fact (linear probing, quoted).** Insert $N$ keys, with all $M^N$ sequences of hash values equally likely, into a table of $M$ slots with linear probing (circularly). Let $C_N$ be the average number of probes of a successful search and $C'_N$ that of an unsuccessful search that starts at a uniformly chosen slot. Then, by TAOCP Section 6.4,
$$C_N = \tfrac12\bigl(1 + Q_0(M, N-1)\bigr)\quad (1 \le N \le M),\qquad C'_N = \tfrac12\bigl(1 + Q_1(M, N)\bigr)\quad (0 \le N < M).$$

The proof is in TAOCP Section 6.4. For every pair $2 \le M \le 7$, $1 \le N \le M$ ($27$ pairs; $C'_N$ only for $N < M$) the averages over all $M^N$ hash sequences are exactly the values of the formulas. For $(M, N) = (3, 2)$ the averages are $C_2 = \frac76$ and $C'_2 = 2$, and for the full table $M = 3$, $C_3 = \frac{13}9$.

**Theorem P5.6.50 (linear probing, asymptotics).**

1. For a full table, $C_M = \frac12\bigl(1 + Q(M)\bigr) = \frac12\sqrt{\frac{\pi M}2} + \frac13 + \frac1{24}\sqrt{\frac\pi{2M}} + O(1/M)$.
2. If $N = \alpha M$ with $0 < \alpha < 1$ fixed (and $N$ an integer),
$$Q_0(M, N-1) = \frac1{1-\alpha} - \frac1{M(1-\alpha)^3} + O(M^{-2}),\qquad Q_1(M, N) = \frac1{(1-\alpha)^2} - \frac{3\alpha}{M(1-\alpha)^4} + O(M^{-2}),$$
and hence $C_N = \frac12\bigl(1 + \frac1{1-\alpha}\bigr) - \frac1{2M(1-\alpha)^3} + O(M^{-2})$ and $C'_N = \frac12\bigl(1 + \frac1{(1-\alpha)^2}\bigr) - \frac{3\alpha}{2M(1-\alpha)^4} + O(M^{-2})$.

Node: none · Lean: not yet stated

**Example P5.6.51.** Full table: $C_M = 2.33010784, 6.604980315, 20.15160646, 62.99956093$ for $M = 10, 100, 1000, 10^4$. The form of item 1 without the last term gives $\frac12(1 + \sqrt{\pi M/2} - \frac13)$, which is $2.31500, 6.59990, 20.14997, 62.99904$ and the version with the last term is $2.33151, 6.605126, 20.151621, 62.999562$.

**Example P5.6.52.** For $\alpha = \frac12$ and $M = 100, 1000, 10^4$ the exact $C_N$ is $1.46346125, 1.49603936, 1.4996004$, against the limit $\frac32$ and the first-order form $\frac32 - \frac4M = 1.46, 1.496, 1.4996$. For $C'_N$: $2.39519949, 2.48818003, 2.49880184$ against $\frac52 - \frac{12}{M} = 2.38, 2.488, 2.4988$. A table that is $90$ percent full is much slower: at $M = 10^4$ the unsuccessful search needs $49.21$ probes, near the limit $50.5$, and the successful search $5.45$, near $5.5$; for uniform probing the numbers are $9.99$ and $2.557$.

### Proof

*Proof of Theorem P5.6.20.* Item 1: for a variable with values in $\{1, 2, \dots\}$, $E\,T = \sum_{m \ge 0} P(T > m) = \sum_{m \ge 0} p_m = 1 + \sum_{m=1}^{n} p_m = 1 + Q(n)$, because $p_0 = 1$ and $p_m = 0$ for $m > n$ and $p_m$ is the term $k = m$ of $Q$ in its first form. Item 2: the identity $p_{m+1} = p_m\,\frac{n-m}{n}$ gives $m\,p_m = n\,p_m - n\,p_{m+1}$. Summing over $0 \le m \le n$, the sum telescopes to $n(p_0 - p_{n+1}) = n$. Item 3: $E\,T^2 = \sum_{m \ge 0}(2m + 1)P(T > m) = 2n + 1 + Q(n)$ (because $T^2 = \sum_{m < T}(2m+1)$), so $\operatorname{Var} T = 2n + 1 + Q - (1 + Q)^2 = 2n - Q - Q^2$. Item 4: the first formula is Theorem P5.6.10. For the second, write $a = \sqrt{\pi n/2}$. The term $\frac1{12}\sqrt{\pi/(2n)}$ of that theorem equals $\frac{\pi}{24\,a}$, so $Q = a - \frac13 + \frac{\pi}{24a} + O(1/n)$. Squaring, $Q^2 = a^2 - \frac23 a + \frac19 + \frac{\pi}{12} + O(n^{-1/2})$, since $2a \cdot \frac\pi{24a} = \frac\pi{12}$. With $a^2 = \pi n/2$: $2n - Q - Q^2 = (2 - \frac\pi2)n - a + \frac23 a + \frac13 - \frac19 - \frac\pi{12} + O(n^{-1/2})$, which is the formula. $\square$

*Proof of Theorem P5.6.23.* Take logarithms: $-\ln p_m = \sum_{i=0}^{m-1}\bigl(-\ln(1 - i/n)\bigr)$ and $-\ln(1 - x) = \sum_{k \ge 1} x^k/k$. Here $x = i/n \le (m-1)/n < \frac12$. Sum the first three powers over $i$: $\sum_{i<m} i = \frac{m(m-1)}2$, $\sum_{i<m} i^2 = \frac{m(m-1)(2m-1)}6$ and $\sum_{i<m} i^3 = \frac{m^2(m-1)^2}4$, divided by $n$, $2n^2$ and $3n^3$. This gives the three written terms. The rest is $\rho_m = \sum_{i<m}\sum_{k \ge 4} (i/n)^k/k \ge 0$, and for $0 \le x < 1$, $\sum_{k \ge 4} x^k/k \le \frac{x^4}{4(1-x)}$. With $x = i/n \le m/n$ and $\sum_{i<m} i^4 \le m^5/5$ this gives $\rho_m \le \frac{m^5}{20 n^4(1 - m/n)}$. For the consequences: all terms are positive, so $-\ln p_m \ge \frac{m(m-1)}{2n}$, which is $p_m \le e^{-m(m-1)/(2n)}$. For the last claim, the second and third terms and $\rho_m$ are $O(m^3/n^2)$, $O(m^4/n^3)$ and $O(m^5/n^4)$ (with $1 - m/n \ge \frac12$), and since $m \le n$ all three are $O(m^3/n^2)$. When $m \le c\sqrt n$ this is $O(n^{-1/2})$, so $p_m = e^{-m(m-1)/(2n)}\,e^{O(m^3/n^2)} = e^{-m(m-1)/(2n)}\bigl(1 + O(m^3/n^2)\bigr)$. $\square$

*Proof of Corollary P5.6.26.* Let $F(x) = \frac{x(x-1)}{2n} + \frac{x(x-1)(2x-1)}{12n^2} + \frac{x^2(x-1)^2}{12n^3}$, which is increasing for $x \ge 1$. By the theorem, $p_m < \frac12$ if and only if $F(m) + \rho_m > \ln 2$, and $\rho_m = O(n^{-3/2})$ for $m = O(\sqrt n)$. Also $F'(x) \ge x/n \cdot (1 - o(1))$, of order $n^{-1/2}$ near $x = \sqrt{2n\ln 2}$. Hence the least integer $m$ with $F(m) + \rho_m > \ln 2$ is the ceiling of the solution $x^*$ of $F(x^*) = \ln 2$ up to a shift of $O(n^{-3/2}/n^{-1/2}) = O(1/n)$. To solve for $x^*$ put $s = \sqrt{2n\ln2}$ and $x = s + \delta$. For $x = O(\sqrt n)$,
$$F(x) = \frac{x^2}{2n} - \frac{x}{2n} + \frac{x^3}{6n^2} + O\Bigl(\frac1n\Bigr).$$
Expand around $s$: $\frac{x^2}{2n} = \ln 2 + \frac{s\delta}{n} + O(1/n)$, $\frac{x}{2n} = \frac{s}{2n} + O(1/n)$, and $\frac{x^3}{6n^2} = \frac{s^3}{6n^2} + O(1/n)$ with $\frac{s^3}{6n^2} = \frac{s\ln 2}{3n}$ since $s^2 = 2n\ln2$. So $F(x) - \ln 2 = \frac sn\bigl(\delta - \frac12 + \frac{\ln 2}3\bigr) + O(1/n)$. This vanishes to the order of $1/n$ when $\delta = \frac12 - \frac{\ln 2}{3} = \frac{3 - 2\ln2}6$. As $F'$ is of order $s/n$, the root of $F = \ln 2$ differs from $s + \delta$ by $O(1/n)/(s/n) = O(n^{-1/2})$. $\square$

*Proof of Theorem P5.6.32.* Let $I_j$ be the indicator that box $j$ is empty, so $X = \sum_j I_j$. A given box is missed by one ball with probability $1 - \frac1n$, so $P(I_j = 1) = (1 - \frac1n)^m$, which gives item 1. Two given boxes are both missed with probability $(1 - \frac2n)^m$. Hence $E\,X^2 = \sum_j E\,I_j + \sum_{j \ne k}E\,I_jI_k = n(1 - \frac1n)^m + n(n-1)(1 - \frac2n)^m$, and subtracting $(E\,X)^2$ gives item 2.

Item 3. For $n \ge 2$, $\ln(1 - \frac1n) = -\frac1n - \frac1{2n^2} - \theta$ with $\theta = \sum_{k \ge 3}\frac1{kn^k}$, and $\frac1{3n^3} \le \theta \le \frac1{3n^3(1 - 1/n)} \le \frac2{3n^3}$. Multiplying by $m = \alpha n$: $(1 - \frac1n)^m = e^{-\alpha}\,e^{-y}$ with $y = \frac\alpha{2n} + \alpha n\theta$, and $\alpha n\theta \le \frac{2\alpha}{3n^2}$. Now $e^{-y} = 1 - y + r$ with $0 \le r \le y^2/2$. So $e^{-y} = 1 - \frac\alpha{2n} + \eta$ where $\eta = r - \alpha n\theta$. Both $r$ and $\alpha n\theta$ are nonnegative, so $|\eta| \le \max(r, \alpha n\theta)$. Here $\alpha n\theta \le \frac{2\alpha}{3n^2} \le \frac{\alpha}{n^2}$, and since $y \le \frac\alpha{2n} + \frac{2\alpha}{3n^2} \le \frac\alpha n$ for $n \ge 2$ (because $\frac{2}{3n^2} \le \frac1{2n}$), $r \le \frac{\alpha^2}{2n^2}$. So $|\eta| \le \frac{\alpha + \alpha^2}{n^2}$.

Item 4. Write $a = (1 - \frac1n)^m = e^{-\alpha}(1 - \frac{\alpha}{2n} + \eta_1)$ with $\eta_1 = O(n^{-2})$, and in the same way $b = (1 - \frac2n)^m = e^{-2\alpha}(1 - \frac{2\alpha}{n} + \eta_2)$ with $\eta_2 = O(n^{-2})$: indeed $\ln(1 - \frac2n) = -\frac2n - \frac2{n^2} - O(n^{-3})$, so $m\ln(1-\frac2n) = -2\alpha - \frac{2\alpha}n - O(n^{-2})$, and $e^{-2\alpha/n} = 1 - \frac{2\alpha}n + O(n^{-2})$. Then $a^2 = e^{-2\alpha}(1 - \frac\alpha n + O(n^{-2}))$. Therefore
$$\operatorname{Var} X = na + n^2(b - a^2) - nb = n e^{-\alpha} + n^2 e^{-2\alpha}\Bigl(-\frac\alpha n + O(n^{-2})\Bigr) - n e^{-2\alpha} + O(1) = n\bigl(e^{-\alpha} - (1 + \alpha)e^{-2\alpha}\bigr) + O(1). \qquad\square$$

*Proof of Theorem P5.6.38.* Write $W = G_1 + \dots + G_n$ where $G_k$ is the number of balls thrown from the moment that $k - 1$ boxes are filled until the $k$-th box is filled. While $k - 1$ boxes are filled, each ball hits a new box with probability $p_k = \frac{n-k+1}{n}$. So $G_k$ is geometric, with $E\,G_k = 1/p_k$ and $\operatorname{Var} G_k = (1 - p_k)/p_k^2$, and the $G_k$ are independent. With $j = n - k + 1$: $E\,W = \sum_{j=1}^n \frac nj = nH_n$ and $\operatorname{Var} W = \sum_{j=1}^n \frac{(1 - j/n)}{(j/n)^2} = \sum_j\bigl(\frac{n^2}{j^2} - \frac nj\bigr) = n^2H_n^{(2)} - nH_n$. This is item 1.

Item 2 is Theorem P5.3.38 with $m = 1$, multiplied by $n$: $H_n = \ln n + \gamma + \frac1{2n} - \frac1{12n^2} + E_1$, where $E_1$ has the sign of the first omitted term $\frac1{120n^4}$ and is at most that large. So $nH_n = n\ln n + \gamma n + \frac12 - \frac1{12n} + nE_1$, and $\theta_1 = 120n^4E_1 \in [0, 1]$.

Item 3. Use $m = 2$ in Theorem P5.3.38 and Theorem P5.3.41. By P5.3.41 with $m = 2$, $\sum_{k \ge n}k^{-2} = \frac1n + \frac1{2n^2} + \frac1{6n^3} - \frac1{30n^5} + E$ with $0 \le E \le \frac1{42n^7}$. Since $H^{(2)}_n = \zeta(2) - \sum_{k \ge n}k^{-2} + \frac1{n^2}$, it follows that
$$n^2H_n^{(2)} = \frac{\pi^2}6n^2 - n + \frac12 - \frac1{6n} + \frac1{30n^3} - n^2E.$$
By Theorem P5.3.38 with $m = 2$, $nH_n = n\ln n + \gamma n + \frac12 - \frac1{12n} + \frac1{120n^3} + nE'$ with $-\frac{1}{252n^6} \le E' \le 0$. Subtract: the constants $\frac12$ cancel, the terms in $1/n$ give $-\frac16 + \frac1{12} = -\frac1{12}$, those in $n^{-3}$ give $\frac1{30} - \frac1{120} = \frac1{40}$, and the error is $-n^2E - nE'$, with $-\frac1{42n^5} \le -n^2E \le 0$ and $0 \le -nE' \le \frac1{252n^5}$. So $\theta_2 \in [-\frac1{42}, \frac1{252}]$.

Item 4. $P(W > m)$ is the probability that some box is empty after $m$ balls, which is the probability of the union of the events $A_j$ = "box $j$ is empty". The union bound gives $P \le \sum_j P(A_j) = \mu_1$, and the inequality of Bonferroni $P(\bigcup A_j) \ge \sum_j P(A_j) - \sum_{j < k}P(A_j \cap A_k) = \mu_1 - \mu_2$. Finally $(1 - \frac1n)^m \le e^{-m/n}$.

Item 5. With $m = \lceil n\ln n + cn\rceil = n\ln n + cn + \tau$, $0 \le \tau < 1$: $\mu_1 = n(1 - \frac1n)^m = n e^{-m/n}\,e^{-m(\frac1{2n^2} + \cdots)}$, as in the proof of the previous theorem, and $n e^{-m/n} = e^{-c}e^{-\tau/n}$. The correction factor is $1 + O(m/n^2) = 1 + O(\ln n/n)$. For $\mu_2$ the same argument with $\ln(1 - \frac2n) = -\frac2n - O(n^{-2})$ gives $(1 - \frac2n)^m = e^{-2m/n}(1 + O(\ln n/n)) = n^{-2}e^{-2c}(1 + O(\ln n/n))$, and $\binom n2 = \frac{n^2}2(1 - \frac1n)$. $\square$

*Proof of Theorem P5.6.44.* Item 1. The $M - N$ empty slots of the table divide the $N$ full slots, in the probe order of a key, into $M - N + 1$ groups: the full slots before the first empty one, between the first and second, and so on. The probe order is a uniformly random permutation, so by symmetry each group has the same expected size $\frac{N}{M-N+1}$. The unsuccessful search stops at the first empty slot, after $1 + \frac N{M-N+1} = \frac{M+1}{M-N+1}$ probes. Item 2: the key that is the $(j+1)$-th to be inserted is found by a successful search with the same probes as the unsuccessful search that took place just before its insertion, in a table with $j$ keys. Averaging over $j = 0, \dots, N-1$: $S_N = \frac1N\sum_{j=0}^{N-1}\frac{M+1}{M-j+1} = \frac{M+1}N\bigl(H_{M+1} - H_{M-N+1}\bigr)$.

Item 3. The first formula is algebra: $(M(1-\alpha) + 1) - \alpha = (1 - \alpha)(M+1)$, so $\frac{1}{1-\alpha} - \frac{\alpha}{(1-\alpha)(M(1-\alpha)+1)} = \frac{M+1}{M(1-\alpha)+1}$ with $M - N + 1 = M(1-\alpha) + 1$. For $S_N$ use Theorem P5.3.38 with $m = 1$ for $H_{M+1}$ and $H_{M-N+1}$; the errors are $O(M^{-4})$:
$$H_{M+1} - H_{M-N+1} = \ln\frac{M+1}{M-N+1} + \frac1{2(M+1)} - \frac1{2(M-N+1)} + O(M^{-2}).$$
Now $\frac{M+1}{M-N+1} = \frac1{1-\alpha}\cdot\frac{1 + 1/M}{1 + 1/(M(1-\alpha))}$, so the logarithm is $L + \frac1M - \frac1{M(1-\alpha)} + O(M^{-2})$ with $L = \ln\frac1{1-\alpha}$, that is $L - \frac\alpha{M(1-\alpha)} + O(M^{-2})$. The two fractions are $\frac1{2M} - \frac1{2M(1-\alpha)} + O(M^{-2})$. So the bracket is $L + \frac1M\bigl(-\frac\alpha{1-\alpha} + \frac12 - \frac1{2(1-\alpha)}\bigr) + O(M^{-2}) = L - \frac{3\alpha}{2M(1-\alpha)} + O(M^{-2})$, since $-2\alpha + (1 - \alpha) - 1 = -3\alpha$ over $2(1-\alpha)$. Multiply by $\frac{M+1}{N} = \frac1\alpha(1 + \frac1M)$: $S_N = \frac L\alpha + \frac1M\bigl(\frac L\alpha - \frac3{2(1-\alpha)}\bigr) + O(M^{-2})$. $\square$

*Proof of Theorem P5.6.50.* Item 1 is the identity $Q_0(M, M-1) = Q(M)$ with Theorem P5.6.10 (the expansion has $O(M^{-1})$ after the term in $M^{-1/2}$), halved and with $\frac12$ added: $\frac12 + \frac12\bigl(\sqrt{\pi M/2} - \frac13 + \frac1{12}\sqrt{\pi/(2M)}\bigr) = \frac12\sqrt{\pi M/2} + \frac13 + \frac1{24}\sqrt{\pi/(2M)}$.

Item 2. The term $k$ of $Q_0(M, N-1)$ is $\prod_{i=0}^{k-1}\frac{N-1-i}{M} = \alpha^k\prod_{i<k}(1 - x_i)$ with $x_i = \frac{i+1}{\alpha M}$; it is $0$ for $k \ge N$. For $0 \le x_i \le 1$ and $S = \sum x_i$, $1 - S \le \prod(1 - x_i) \le 1 - S + \frac{S^2}2$. (The left inequality follows by induction on the number of factors, and the right one from $1 - x \le e^{-x}$ and $e^{-S} \le 1 - S + S^2/2$ for $S \ge 0$.) For $k \le N - 1$ all $x_i \le \frac{N-1}{\alpha M}<1$, and $S = \frac{k(k+1)}{2\alpha M}$. So
$$\Bigl|\text{term}_k - \alpha^k\Bigl(1 - \frac{k(k+1)}{2\alpha M}\Bigr)\Bigr| \le \alpha^k\,\frac{k^2(k+1)^2}{8\alpha^2M^2}.$$
Summing over $0 \le k \le N-1$, and adding the terms $k \ge N$ of the model series (which are at most $\sum_{k \ge N}\alpha^k(1 + \frac{k(k+1)}{2\alpha M})$ and so are exponentially small in $M$), gives $Q_0(M, N-1) = \sum_{k \ge 0}\alpha^k - \frac1{2\alpha M}\sum_{k \ge 0}k(k+1)\alpha^k + O(M^{-2})$, with $\sum_k\alpha^k = \frac1{1-\alpha}$ and $\sum_k k(k+1)\alpha^k = \frac{2\alpha}{(1-\alpha)^3}$. The constant in $O(M^{-2})$ is $\frac1{8\alpha^2}\sum_k k^2(k+1)^2\alpha^k$ plus the exponentially small term, and so depends on $\alpha$ only. This is the formula for $Q_0$. For $Q_1(M, N)$ the term $k$ is $(k+1)\alpha^k\prod_{i<k}(1 - \frac i{\alpha M})$, with $S = \frac{k(k-1)}{2\alpha M}$, and $\sum_k(k+1)\alpha^k = \frac1{(1-\alpha)^2}$, $\sum_k(k+1)k(k-1)\alpha^k = \frac{6\alpha^2}{(1-\alpha)^4}$. So $Q_1 = \frac1{(1-\alpha)^2} - \frac1{2\alpha M}\cdot\frac{6\alpha^2}{(1-\alpha)^4} + O(M^{-2})$, which is the stated formula. The statements for $C_N$ and $C'_N$ follow from the Fact. $\square$

### Examples

Two comparisons put the numbers of this section in proportion.

**Example P5.6.53 (the mean against the median).** For $n = 365$ the median of the first collision is $23$ and the mean is $E\,T = 24.6$. The mean is larger because $T$ has a long right tail: its standard deviation is $12.2$, about half the mean.

**Example P5.6.54 (how the coupon collector's time splits).** For the deck of $n = 52$ cards, $n\ln n = 205.46$ and $\gamma n = 30.02$, so with the $\frac12$ the mean number of draws with replacement that show every card is $235.98$. The first card is seen at once, and the last of the $52$ needs on average $52$ draws by itself, since $E\,G_{52} = 52$ in the proof; the last four cards together take $52(1 + \frac12 + \frac13 + \frac14) = 108.3$ draws, nearly half of all the draws.

### Exercises

Exercises 1 to 3 and 11 concern the birthday problem, 4 to 6 occupancy and the coupon collector, and 7 to 10 hash tables.

1. [M15] Compute the three terms of the expansion of $-\ln p_m$ for $n = 52$ and $m = 9$, find $\rho_9$ from the exact value, and check the stated bound.
2. [M22] Show that the least $m$ with $p_m(n) < \frac1{10}$ is $\lceil \sqrt{2n\ln 10} + \delta + O(n^{-1/2})\rceil$, find $\delta$, and test it at $n = 365$, $10^4$ and $10^6$ (the exact answers are $41$, $215$ and $2146$).
3. [M22] Use $p_m \le e^{-m(m-1)/(2n)}$ to prove $E\,T \le 2 + e^{1/(8n)}\sqrt{\pi n/2}$, and compare the bound with $E\,T$ for $n = 365$.
4. [M15] Find $P(X = n - 1)$ for $X = X(m, n)$ and $m \ge 1$, and check the case $m = n = 3$ against the table of outcomes.
5. [M28] Carry the expansions in the proof of Theorem P5.6.32 one term further and show that $\operatorname{Var} X(\alpha n, n) = n\bigl(e^{-\alpha} - (1+\alpha)e^{-2\alpha}\bigr) + \frac\alpha2(3\alpha - e^\alpha)e^{-2\alpha} + O(1/n)$. Compare with the differences $0.0207, 0.0192, 0.01908, 0.01906$ for $\alpha = 1$.
6. [M27] A fair die is thrown until every face has appeared. Find the mean and the variance of the number of throws, and the least $m$ such that all six faces have appeared after $m$ throws with probability at least $0.99$.
7. [M20] Prove that $\sum_{N=0}^{M-1}U_N = (M+1)(H_{M+1} - 1)$ for uniform probing and say what it counts.
8. [M24] Show that the successful search in a full table with uniform probing needs $S_M = \frac{M+1}M(H_{M+1} - 1) = \ln M + \gamma - 1 + \frac{\ln M + \gamma + \frac12}M + O(M^{-2})$ probes, and test this at $M = 100$.
9. [M22] Find the load $\alpha$ at which the limit of $C'_N$ for linear probing is $5$ probes, and the load at which the limit of $U_N$ for uniform probing is $5$ probes.
10. [M25] Use the first-order forms of Theorem P5.6.50 to estimate $C_N$ and $C'_N$ for $\alpha = \frac12$ and $M = 1000$, and compare them with the exact values $1.49603936$ and $2.48818003$.
11. [M25] Let $x^*$ be the root of $F(x) = \ln 2$ in the proof of Corollary P5.6.26, and $s = \sqrt{2n\ln 2}$. Prove that $x^* = s + \frac{3 - 2\ln 2}6 + \frac\kappa s + O(1/n)$ with $\kappa = \frac18 - \frac{(\ln 2)^2}{18}$. Then let $r$ be the real root of $p(x) = \frac12$, where $p(x) = \Gamma(n+1)/\bigl(\Gamma(n+1-x)\,n^x\bigr)$, and prove that $\sqrt n\,\bigl(r - s - \frac{3 - 2\ln 2}6\bigr) \to \kappa/\sqrt{2\ln 2} = 0.08350$.

### Lean

The Lean project has the definitions of $Q$ and $R$ and the identity $Q + R = n!\,e^n/n^n$, which Section 6.1 describes. Nothing in this section has a Lean statement: the waiting times, the occupancy variance, the coupon collector and the hash tables need probability on finite spaces, and the project has no counterpart for them.

### Notes and history

The birthday problem is usually credited to von Mises (1939), and TAOCP Section 3.3.2 turns it into a test of random numbers, the birthday spacings test: if $m$ values fall in $n$ boxes and are sorted, the number of equal values among the $m$ spacings between neighbours is nearly Poisson with mean $m^3/(4n)$ in the range that the test uses. The coupon collector's problem goes back to de Moivre; the limit law $P(W \le n\ln n + cn) \to e^{-e^{-c}}$ is due to Erdos and Renyi (1961) and is not proved here, although items 4 and 5 of Theorem P5.6.38 bracket it. The idealisation of uniform probing is the starting point of TAOCP Section 6.4, and linear probing was the first algorithm that Knuth analysed, in 1962. The formulas in terms of $Q_r$ are the exact form that leads to Theorem P5.6.50.
