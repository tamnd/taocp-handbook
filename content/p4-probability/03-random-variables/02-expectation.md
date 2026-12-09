---
title: Expectation
sources: [GKP94, MiUp17, Knu97]
reads_with: [GKP94:8.2, MiUp17:2.1, MiUp17:2.2]
requires: [P2.1, P2.6, P2.9, P4.1, P4.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Expectation

### Statement

The first number an analysis of an algorithm reports is the average cost, and for a random variable that is the expectation: the values weighted by their probabilities. Its main property is linearity, the mean of a sum is the sum of the means, with no assumption of independence. The consequence is that a count written as a sum of indicators has a mean that can be found without its distribution, as three counts of a random permutation will show.

**Definition P4.3.19 (expectation).** For a random variable $X$ on a finite probability space, $\mathrm{E}[X] = \sum_{\omega \in \Omega} \Pr(\omega) X(\omega)$.

The definition sums over outcomes, but the distribution is usually what is known, so the first task is to sum over values instead.

**Theorem P4.3.20 (the expectation by values).** $\mathrm{E}[X] = \sum_{v} v \Pr(X = v)$, where $v$ runs over the values of $X$. More generally, $\mathrm{E}[f(X)] = \sum_v f(v) \Pr(X = v)$.

*Proof.* The idea is to regroup a finite sum by cells. The outcomes of the cell $\{X = v\}$ all contribute $\Pr(\omega) f(v)$, and the weights of the cell add to $\Pr(X = v)$. $\square$

**Example P4.3.21.** For one die, $\mathrm{E}[R] = \frac{1 + 2 + \cdots + 6}{6} = \frac72$. For the indicator of an event $A$, $\mathrm{E}[I_A] = \Pr(A)$, because the sum has the weight of $A$ only.

**Example P4.3.22.** For the sum $S$ of two dice, the table of Example P4.3.2 gives $\mathrm{E}[S] = \frac{2 \cdot 1 + 3 \cdot 2 + \cdots + 12 \cdot 1}{36} = \frac{252}{36} = 7$, twice the mean of one die. For the maximum $M_2$ of two dice, $\mathrm{E}[M_2] = \frac{1 \cdot 1 + 2 \cdot 3 + 3 \cdot 5 + 4 \cdot 7 + 5 \cdot 9 + 6 \cdot 11}{36} = \frac{161}{36} \approx 4.47$.

**Theorem P4.3.23 (linearity).** For random variables $X$, $Y$ on the same space and real numbers $a$, $b$, $\mathrm{E}[aX + bY] = a \mathrm{E}[X] + b \mathrm{E}[Y]$. The variables need not be independent.

*Proof.* $\mathrm{E}[aX + bY] = \sum_\omega \Pr(\omega) (a X(\omega) + b Y(\omega)) = a \sum_\omega \Pr(\omega) X(\omega) + b \sum_\omega \Pr(\omega) Y(\omega)$. $\square$

Lean: the project proves the additivity of the finite average as `TAOCP.avg_add` and the average of a constant as `TAOCP.avg_const`. Mathlib proves the additivity of the integral as `MeasureTheory.integral_add` (proved in Mathlib).

**Theorem P4.3.24 (monotonicity).** If $X(\omega) \le Y(\omega)$ for all $\omega$, then $\mathrm{E}[X] \le \mathrm{E}[Y]$.

*Proof.* Multiply the inequality at each outcome by $\Pr(\omega) \ge 0$ and add. $\square$

**Example P4.3.25 (fixed points).** Let $F$ be the number of fixed points of a uniform permutation of $n$ elements. Write $F = I_{A_1} + \cdots + I_{A_n}$ with $A_i$ the event $\sigma_i = i$. The events are dependent, but linearity does not care. Then $\Pr(A_i) = \frac{(n-1)!}{n!} = \frac1n$, and linearity gives $\mathrm{E}[F] = n \cdot \frac1n = 1$ for every $n$. For $n = 4$ the $24$ permutations have $0, 1, 2, 4$ fixed points in $9, 8, 6, 1$ cases, and $\frac{8 + 12 + 4}{24} = 1$.

**Example P4.3.26 (inversions).** An inversion is a pair $i < j$ with $\sigma_i > \sigma_j$. For a fixed pair, exchanging the entries at the positions $i$ and $j$ is a bijection between the permutations with an inversion at $(i, j)$ and those without one, so the probability of an inversion is $\frac12$. There are $\binom n2$ pairs, so the mean number of inversions is $\frac{n(n-1)}{4}$. For $n = 4$ the distribution $1, 3, 5, 6, 5, 3, 1$ for $0, \dots, 6$ inversions gives $\frac{72}{24} = 3$, and the formula gives $\frac{4 \cdot 3}{4} = 3$.

Linearity says nothing about a product, and in general $\mathrm{E}[XY] \ne \mathrm{E}[X] \mathrm{E}[Y]$, as Example P4.3.28 will show; independence is what repairs it.

**Theorem P4.3.27 (the product rule).** If $X$ and $Y$ are independent, then $\mathrm{E}[XY] = \mathrm{E}[X] \mathrm{E}[Y]$.

*Proof.* Independence turns the double sum over pairs of values into a product of two single sums. By Theorem P4.3.20 applied to $XY$ as a function of the pair, $\mathrm{E}[XY] = \sum_{a, b} a b \Pr(X = a, Y = b)$. By independence this is $\sum_{a, b} a \Pr(X = a) b \Pr(Y = b) = \left(\sum_a a \Pr(X = a)\right) \left(\sum_b b \Pr(Y = b)\right)$. $\square$

Lean: Mathlib proves this as `ProbabilityTheory.IndepFun.integral_mul_eq_mul_integral` (proved in Mathlib).

**Example P4.3.28.** For two dice, $\mathrm{E}[R B] = \frac72 \cdot \frac72 = \frac{49}{4}$. For the dependent pair $R$ and $S$ the product rule fails: $\mathrm{E}[R S] = \frac{329}{12}$ and $\mathrm{E}[R] \mathrm{E}[S] = \frac72 \cdot 7 = \frac{294}{12}$, so the rule needs its hypothesis.

**Example P4.3.29 (the converse is false).** Does the product rule imply independence? No. Let $X$ be uniform on $\{-1, 0, 1\}$ and $Y = X^2$. Then $\mathrm{E}[X Y] = \mathrm{E}[X^3] = 0$ and $\mathrm{E}[X] \mathrm{E}[Y] = 0$, but $X$ and $Y$ are not independent: $\Pr(X = 1, Y = 0) = 0$ while $\Pr(X = 1) \Pr(Y = 0) = \frac19$.

For integer values there is a second way to the mean: the probabilities $\Pr(X \ge k)$ are often simpler to find than those of $X = k$, and they suffice.

**Theorem P4.3.30 (tail sums).** Let $X$ take values in $\{0, 1, \dots, N\}$. Then $\mathrm{E}[X] = \sum_{k=1}^{N} \Pr(X \ge k)$.

*Proof.* The idea is that an integer counts the thresholds that it reaches: for an integer $x$ with $0 \le x \le N$, $x = \sum_{k=1}^{N} [x \ge k]$. Apply this to $X(\omega)$, multiply by $\Pr(\omega)$ and add over $\omega$. The order of the two sums can be exchanged, since both are finite. The sum over $\omega$ of $\Pr(\omega) [X(\omega) \ge k]$ is $\Pr(X \ge k)$. $\square$

**Example P4.3.31.** For the maximum of two dice, $\Pr(M_2 \ge k) = 1 - \left(\frac{k-1}{6}\right)^2$. The sum for $k = 1, \dots, 6$ is $1 + \frac{35}{36} + \frac{32}{36} + \frac{27}{36} + \frac{20}{36} + \frac{11}{36} = \frac{161}{36}$, the same as in Example P4.3.22.

**Theorem P4.3.32 (waiting for a success).** A coin shows a head with probability $p$, with $q = 1 - p$ and $0 < p < 1$. Toss it at most $n$ times, and let $T_n$ be the number of the toss of the first head, or $n$ if there is no head. Then $\mathrm{E}[T_n] = \frac{1 - q^n}{p}$. As $n \to \infty$ the mean tends to $\frac1p$.

*Proof.* The event $T_n \ge k$ for $1 \le k \le n$ means that the first $k - 1$ tosses are tails, which has probability $q^{k-1}$. By Theorem P4.3.30 the mean is $\sum_{k=1}^{n} q^{k-1} = \frac{1 - q^n}{1 - q}$. Since $0 < q < 1$, the power $q^n$ tends to $0$. $\square$

The limit $\frac1p$ is the mean of the waiting time with no limit on the number of tosses, the geometric law with $\Pr(T = k) = q^{k-1} p$.

**Example P4.3.33.** For $p = \frac16$ and $n = 10$ the mean is $6 \left(1 - \left(\frac56\right)^{10}\right) \approx 5.031$, and the limit is $6$. For $p = \frac13$ and $n = 6$ the mean is $3 \left(1 - \left(\frac23\right)^6\right) = \frac{665}{243} \approx 2.737$, and the limit is $3$. The cap on the number of tosses lowers the mean by less than $1$ in the first case and by about $0.26$ in the second.

**Example P4.3.34 (hashing).** Hash $n$ keys into $m$ slots with all $m^n$ assignments equally likely. Let $C$ be the number of pairs $i < j$ with the same slot. The probability that a given pair collides is $\frac1m$, since the second key must fall in the slot of the first. So $\mathrm{E}[C] = \binom n2 \frac1m$. For $n = 3$ and $m = 4$ the value is $\frac34$, and a list of the $64$ assignments agrees. For $n = 23$ and $m = 365$ it is $\frac{253}{365} \approx 0.693$, so $23$ keys in $365$ slots already average more than one half of a collision.

### Proof

Two moves carry the section. The first writes the variable as a sum over outcomes and exchanges the order of two finite sums. The second writes a count as a sum of indicators and applies linearity; it ignores how the indicators depend on each other, so it works where the distribution of the count is hard to find. The mean number of fixed points is $1$ for every $n$, although its distribution changes with $n$.

### Examples

**Example P4.3.35 (left-to-right maxima).** Let $L$ be the number of left-to-right maxima of a uniform permutation of $\{1, \dots, n\}$. Position $k$ is a left-to-right maximum exactly when $\sigma_k$ is the largest of $\sigma_1, \dots, \sigma_k$. By symmetry each of these $k$ entries is the largest with the same probability, so $\Pr = \frac1k$. Hence $\mathrm{E}[L] = 1 + \frac12 + \cdots + \frac1n = H_n$. For $n = 4$ the distribution $6, 11, 6, 1$ for $1, 2, 3, 4$ gives $\frac{6 + 22 + 18 + 4}{24} = \frac{25}{12} = H_4$.

**Example P4.3.36 (empty slots).** Hash $n = 4$ keys into $m = 4$ slots. A given slot stays empty with probability $\left(\frac34\right)^4$, so the mean number of empty slots is $4 \left(\frac34\right)^4 = \frac{81}{64} \approx 1.27$, about a third of the slots. A list of the $256$ assignments agrees.

### Exercises

Exercises 1 to 3 compute a mean in two ways. Exercises 4 and 6 apply indicators to new counts, and Exercise 8 proves the general formula behind Example P4.3.36. Exercise 5 revisits Example P4.3.29, and Exercise 7 repeats Example P4.3.33 with other numbers.

1. [M15] Find $\mathrm{E}[M_2]$ for the maximum of two dice by values, and by tail sums.
2. [M20] Find the mean number of fixed points of a permutation of $5$ elements by a list of the $120$ permutations, and by linearity.
3. [M20] Find the mean number of inversions of a permutation of $5$ elements by the formula and by the distribution $1, 4, 9, 15, 20, 22, 20, 15, 9, 4, 1$.
4. [M22] A word of length $n$ over an alphabet of $m$ letters is uniform. Find the mean number of positions $i < n$ with $w_i = w_{i+1}$, and check it for $n = 4$ and $m = 3$ by a list of the $81$ words.
5. [M20] Let $X$ be uniform on $\{-1, 0, 1\}$. Show that $X$ and $X^2$ satisfy the product rule for the mean, and are not independent.
6. [M22] Find the mean number of left-to-right minima of a permutation of $5$ elements by a list and by $H_5$.
7. [M20] A coin with $p = \frac13$ is tossed until a head appears, at most $6$ times. Find the mean number of tosses and its limit for an unlimited number of tosses.
8. [M25] Prove that the mean number of empty slots, when $n$ keys are hashed into $m$ slots, is $m \left(1 - \frac1m\right)^n$. Evaluate it for $n = m = 4$, and compare it with the value $\frac{81}{64}$ of Example P4.3.36.

### Lean

In the Lean files, linearity (Theorem P4.3.23) is proved for a uniform finite space: the average is additive and keeps constants. The average over the permutations of $n$ elements is the sum divided by $n!$, and the mean of a probability generating function is its derivative at $1$. For a general measure, Mathlib proves additivity of the integral and the product rule for independent functions. The mean numbers of fixed points and of inversions are not stated in Lean.

### Notes and history

The expectation is one of the oldest ideas of the subject: Huygens (1657) defined the value of a game as the weighted mean of its prizes, before the notion of probability was in common use. The method of indicators, with linearity, is the standard way to find a mean in the analysis of algorithms, and TAOCP Sections 1.2.10, 5.1.1 and 5.2.1 use it. A scan that keeps the largest entry seen so far changes its current maximum exactly at the left-to-right maxima other than the first entry, so the mean number of changes is $H_n - 1$. Section 1.2.10 analyses this count for its algorithm for the maximum. `GKP94` Section 8.2 and `MiUp17` Sections 2.1 and 2.2 treat the same ground with other examples.
