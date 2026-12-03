---
title: Balls and bins
sources: [MiUp17, Knu97]
reads_with: [MiUp17:5.1, MiUp17:5.2]
requires: [P2.1, P2.6, P4.1, P4.2, P4.3, P4.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Balls and bins

### Statement

Hash $n$ keys into a table of $n$ chains. The average chain has one key, and the cost of the worst lookup is the length of the longest chain. Section 7.1 counted the chains of length at least $k$ and used the second moment to show that some chain is that long. The Chernoff bound of Section 7.2 gives the upper half of the answer with almost no work: no chain is much longer than $\ln n/\ln\ln n$.

**Definition P4.7.40 (maximum load).** Throw $n$ balls into $n$ bins, each ball independently and uniformly, as in the definition of balls and bins in Section 7.1. The maximum load $L$ is the largest number of balls in any one bin, $L = \max(B_1, \dots, B_n)$.

**Example P4.7.41.** For $n = 3$ the placements are the $27$ functions from three balls to three bins, and the largest load is $1, 2, 3$ with probabilities $\frac{6}{27}, \frac{18}{27}, \frac{3}{27}$, as found in Section 7.1. The mean of $L$ is $\frac{6 + 36 + 9}{27} = \frac{17}{9} \approx 1.889$.

**Example P4.7.42.** For $n = 4$ there are $256$ placements. The load is $1$ in $4! = 24$ of them. It is $4$ in $4$ of them, one for each bin. It is $3$ in $4 \cdot 4 \cdot 3 = 48$, choosing the bin, the three balls in it and the bin of the fourth ball, and so it is $2$ in the remaining $256 - 24 - 48 - 4 = 180$. The mean of $L$ is $\frac{24 + 360 + 144 + 16}{256} = \frac{17}{8} = 2.125$.

The load of one bin has the binomial law with $n$ trials and success probability $\frac1n$, and its mean is $1$. Only its upper tail matters. The first result specialises the Chernoff bound to this law.

**Lemma P4.7.43 (one bin).** Let $B$ be the load of a given bin when $n$ balls are thrown into $n$ bins, and let $M \ge 2$ be an integer. Then $$\Pr(B \ge M) \le \frac{e^{M - 1}}{M^M}.$$

Lean: no statement in the project (not yet stated).

*Proof.* The load $B$ is the sum of $n$ independent indicators, one for each ball, each with mean $\frac1n$, so $\mathrm{E}[B] = 1$. Apply part (a) of the theorem on Chernoff bounds with $\mu_+ = \mu = 1$ and $\delta = M - 1 > 0$. Then $(1 + \delta)\mu_+ = M$ and the bound is $e^{\delta}/(1 + \delta)^{1 + \delta} = e^{M - 1}/M^M$. $\square$

The bound falls faster than any power of $1/M$, because $M^M$ outgrows $e^{M}$ and every power of $M$. The union bound over the $n$ bins then gives the theorem.

**Theorem P4.7.44 (maximum load).** Let $n \ge 3$ and let $M = \lceil 3\ln n/\ln\ln n \rceil$. Throw $n$ balls into $n$ bins. Then $$\Pr(L \ge M) \le n\,\frac{e^{M - 1}}{M^M} \le \frac1n.$$ That is, with probability at least $1 - \frac1n$ every bin holds fewer than $M$ balls.

Lean: no statement in the project (not yet stated). Mathlib has the union bound as `MeasureTheory.measure_biUnion_finset_le` (proved in Mathlib).

*Proof.* Write $\ell = \ln n$ and $\lambda = \ln\ell$. Since $n \ge 3$ one has $\ell \ge \ln 3 > 1$, so $\lambda > 0$ and $x = 3\ell/\lambda$ is positive. The function $\ell/\ln\ell$ of $\ell > 1$ has its minimum $e$ at $\ell = e$, so $x \ge 3e > 8$ and $M \ge x > 8$. In particular $M \ge 2$ is an integer and the lemma applies.

The event $L \ge M$ is the union over the $n$ bins of the events that the bin has at least $M$ balls. By the union bound (Theorem P4.1.27) and the lemma, $\Pr(L \ge M) \le n\,e^{M - 1}/M^M$. This is at most $\frac1n$ when $e^{M - 1}/M^M \le n^{-2}$, which on taking logarithms reads $$M\ln M - (M - 1) \ge 2\ell.$$ It is enough to prove the stronger statement $f(M) \ge 2\ell$, where $f(y) = y(\ln y - 1)$. The derivative of $f$ is $\ln y \ge 0$ for $y \ge 1$, so $f$ is increasing there, and $M \ge x$ gives $f(M) \ge f(x)$. Now $f(x) \ge 2\ell$ means $\frac{3\ell}{\lambda}(\ln x - 1) \ge 2\ell$, or $3\ln x \ge 3 + 2\lambda$. Since $\ln x = \ln 3 + \lambda - \ln\lambda$, this is $$g(\lambda) = \lambda - 3\ln\lambda + 3\ln 3 - 3 \ge 0.$$ The derivative of $g$ is $1 - 3/\lambda$, which is negative for $0 < \lambda < 3$ and positive for $\lambda > 3$, so the minimum of $g$ on $\lambda > 0$ is at $\lambda = 3$, where $g(3) = 3 - 3\ln 3 + 3\ln 3 - 3 = 0$. Hence $g \ge 0$ and the theorem follows. $\square$

The constant $3$ is chosen so that the proof is short. For large $n$ the best constant is $1$: for every $\varepsilon > 0$ the probability that $(1 - \varepsilon)\ln n/\ln\ln n \le L \le (1 + \varepsilon)\ln n/\ln\ln n$ tends to $1$ as $n \to \infty$, so the maximum load is of order exactly $\ln n/\ln\ln n$. This chapter proves only the upper bound. The lower bound is stated here without proof: it needs the second moment method of Section 7.1 applied to the number of bins with load at least $(1 - \varepsilon)\ln n/\ln\ln n$, with asymptotic estimates of $b$ and of the covariance $r - b^2$ that belong to P5. For a fixed $n$ the two sides can still be compared exactly, as Example P4.7.14 does for $n = 100$.

### Proof

The union bound is the only probabilistic step. It is wasteful when the bin events overlap, but they overlap rarely when each has a tiny probability, so little is lost. The rest is arithmetic: the inequality $M\ln M - M \ge 2\ln n$ says that $M$ is large enough for $n e^{M-1}M^{-M}$ to fall below $\frac1n$. With $M \approx 3\ln n/\ln\ln n$ one has $\ln M \approx \ln\ln n$, so $M\ln M \approx 3\ln n$, which exceeds $2\ln n + M$ because $M$ is of smaller order than $\ln n$. The function $g$ in the proof turns this estimate into a check valid from $n = 3$ on.

### Examples

**Example P4.7.45.** For $n = 10$ the theorem gives $M = 9$, and for $n = 100$ it gives $M = 10$. The exact tail $\Pr(L \ge k)$ is computed from the formula of Exercise 6, and the second column of each pair is the bound $n e^{k - 1}/k^k$.

| $k$ | $n = 10$ exact | $n = 10$ bound | $n = 100$ exact | $n = 100$ bound |
|---|---|---|---|---|
| 5 | 0.01635 | 0.1747 | 0.2984 | 1.747 |
| 6 | 0.001469 | 0.03181 | 0.05240 | 0.3181 |
| 7 | $9.12 \cdot 10^{-5}$ | 0.004899 | 0.007092 | 0.04899 |
| 8 | $3.74 \cdot 10^{-6}$ | 0.0006536 | 0.0008218 | 0.006536 |
| 9 | $9.1 \cdot 10^{-8}$ | $7.69 \cdot 10^{-5}$ | $8.38 \cdot 10^{-5}$ | $7.69 \cdot 10^{-4}$ |
| 10 | $1.0 \cdot 10^{-9}$ | $8.10 \cdot 10^{-6}$ | $7.63 \cdot 10^{-6}$ | $8.10 \cdot 10^{-5}$ |

The bound is never below the exact value and is a factor of $6$ to $8100$ above it. The union bound counts a placement with two heavy bins twice, which matters when the bound is not small, and the Chernoff bound for one bin is itself above the binomial tail. For $n = 10$ the bound first drops below $\frac1n$ at $k = 6$, where it is $0.0318$, while the exact tail first does so at $k = 5$. For $n = 100$ the bound first drops below $\frac1n = 0.01$ at $k = 8$, and the exact tail does so at $k = 7$. The theorem's values $M = 9$ and $M = 10$ are a few steps beyond these, the price of a constant that works for every $n \ge 3$. For $n = 100$ the exact probability that the maximum load reaches $M = 10$ is $7.63 \cdot 10^{-6}$, far below the guaranteed $\frac1{100}$.

**Example P4.7.46.** The theorem says nothing useful for small $n$, because $M$ exceeds the number of balls. The values of $M$ for $n = 3, 4, \dots, 9$ are $36, 13, 11, 10, 9, 9, 9$, all at least $n$, and a load of $M$ is impossible there. The first $n$ for which $M < n$ is $n = 10$. For $n = 10^6$ one has $\ln n = 13.8155$, $\ln\ln n = 2.6258$ and $3\ln n/\ln\ln n = 15.78$, so $M = 16$. The bound is $10^6 e^{15}/16^{16} = 1.77 \cdot 10^{-7}$, well below $\frac1n = 10^{-6}$. A table with $10^6$ chains therefore has no chain with $16$ keys, except in fewer than one table in five million.

The mean of the maximum load follows from the theorem without any further estimate.

**Theorem P4.7.47 (mean of the maximum load).** For $n \ge 3$ and $M$ as in the theorem on the maximum load, $\mathrm{E}[L] \le M$.

Lean: no statement in the project (not yet stated).

*Proof.* On the event $L < M$ the load is at most $M - 1$, and on the event $L \ge M$ it is at most $n$. Therefore $\mathrm{E}[L] \le (M - 1)\Pr(L < M) + n\Pr(L \ge M) \le (M - 1) + n \cdot \frac1n = M$. $\square$

**Example P4.7.48.** For $n = 10^6$ the theorem gives $\mathrm{E}[L] \le 16$. For $n = 10$ it gives $\mathrm{E}[L] \le 9$, while the exact mean is $2.749$. The mean grows slowly: the exact means for $n = 3, 4, 5, 6, 8, 10, 16, 32$ are $1.889$, $2.125$, $2.286$, $2.408$, $2.597$, $2.749$, $3.078$, $3.533$.

### Exercises

Exercises 1 and 2 check the numbers in this section, Exercises 3 and 5 sharpen the union bound, Exercise 4 bounds the probability that the maximum load is one, and Exercise 6 gives the formula behind the tables.

1. [M15] For $n = 5$, find the distribution of $L$ by listing the types of placements, and check that the mean is $\frac{1429}{625} = 2.2864$.
2. [M15] Find $e^{M - 1}/M^M$ for $M = 2, 3, 4$ and show that $n e^{M - 1}/M^M$ is below $\frac1n$ for $n = 10$ and $M = 6$.
3. [M22] Show that $\Pr(B \ge k) \le \binom nk n^{-k} \le \frac1{k!}$ for the load $B$ of one bin, by taking a union over the sets of $k$ balls. Deduce $\Pr(L \ge k) \le n/k!$, and compare with $n e^{k - 1}/k^k$ for $n = 100$ and $k = 8$.
4. [M20] Show that $\Pr(L = 1) = n!/n^n \le n e^{1 - n}$. Hint: $\ln n! \le \ln n + \int_1^n \ln x\,dx$. Compare with the exact value for $n = 10$.
5. [M25] Use $k! \ge (k/e)^k$ to show that the bound of Exercise 3 is below $n(e/k)^k$, and find the smallest $k$ for which $n/k! \le \frac1n$ when $n = 10$ and when $n = 100$.
6. [M25] Prove that $\Pr(L \le k) = \dfrac{n!}{n^n}\,[x^n]\Bigl(\sum_{j = 0}^{k} \frac{x^j}{j!}\Bigr)^n$. Hint: the number of placements with loads $j_1, \dots, j_n$ is the multinomial coefficient $n!/(j_1!\cdots j_n!)$. Check it for $n = 4$ and $k = 2$.
7. [M15] Verify the values $M = 36, 13, 11, 10, 9, 9, 9$ for $n = 3, \dots, 9$ and that $M < n$ first for $n = 10$.

### Lean

Mathlib has the union bound for finite families of events, and the Chernoff bound of Section 7.2 is stated there for general measures. The project states none of the results of this section.

### Notes and history

The question of the longest chain in a hash table, and its answer of order $\ln n/\ln\ln n$, is classical; Gonnet found the exact asymptotic form in 1981 for the longest probe sequence of hashing with chaining, and occupancy problems in general are treated in Feller's textbook. The proof of the theorem here is the standard union bound with a Chernoff estimate, with the constant $3$ chosen for a short verification. Exercise 3 shows that for the special case of one ball per bin the direct union bound over sets of balls is as good as the Chernoff bound. The advantage of the method of the moment generating function is that it applies without change when the balls are weighted or the number of balls is not $n$. TAOCP treats the longest chain in Section 6.4 by exact generating functions. The asymptotic study, with the Lambert function, is in P5.
