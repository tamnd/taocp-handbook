---
title: Randomized quicksort
sources: [MiUp17, Knu97]
reads_with: [MiUp17:2.5, MiUp17:3.2, MiUp17:4.5]
requires: [P2.1, P2.6, P2.9, P4.1, P4.2, P4.3, P4.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Randomized quicksort

### Statement

Quicksort is fast on average, and its worst case is quadratic. The worst case is not a property of the input once the pivot is chosen at random: every input then has the same distribution of costs, and the question becomes how that distribution is spread. This section computes the mean number of comparisons from the probability that two given keys are compared, and then bounds the depth of the recursion, and with it the number of comparisons, with high probability.

**Definition P4.7.49 (randomized quicksort).** Let $K$ be a set of $n$ distinct keys. If $n = 0$ the algorithm stops. Otherwise it chooses a pivot uniformly at random from $K$, compares the pivot with each of the other $n - 1$ keys (none when $n = 1$), and calls itself on the set of keys smaller than the pivot and on the set of keys larger than the pivot, with fresh independent choices. The number of comparisons made in the whole run is $C_n$.

Only the relative order of the keys matters, so $K$ may be taken to be $\{1, \dots, n\}$ and the key $i$ is the key of rank $i$.

**Example P4.7.50.** For $n = 3$ the pivot has rank $2$ with probability $\frac13$, and then both sides are empty or of size one, so $C_3 = 2$. The pivot has rank $1$ or $3$ with probability $\frac23$, and then the other two keys are compared once more, so $C_3 = 3$. The mean is $\frac13 \cdot 2 + \frac23 \cdot 3 = \frac83$.

**Example P4.7.51.** For $n = 4$ the pivot has rank $2$ or $3$ with probability $\frac12$, which leaves sides of sizes $1$ and $2$, and so $C_4 = 3 + 1 = 4$. The pivot has rank $1$ or $4$ with probability $\frac12$, which leaves a side of size $3$, and so $C_4 = 3 + C_3$, which is $5$ with probability $\frac13$ and $6$ with probability $\frac23$. Hence $C_4 = 4, 5, 6$ with probabilities $\frac12, \frac16, \frac13$, and the mean is $\frac{29}{6}$.

A key is compared with another only when one of them is a pivot, and the pivot is compared with every key in its subarray. This makes the comparisons countable by pairs.

**Theorem P4.7.52 (the probability of a comparison).** In randomized quicksort on $n$ keys, the keys of ranks $i < j$ are compared with probability $\dfrac{2}{j - i + 1}$, and they are compared at most once.

Lean: no statement in the project (not yet stated).

*Proof.* Two keys are compared only when one is the pivot of a call that contains both, and after that call the pivot is no longer in any subarray. So a pair is compared at most once, and the event of a comparison is the event that the first pivot to fall in the set $\{i, i + 1, \dots, j\}$ is $i$ or $j$. Indeed, as long as no pivot lies in this range, the keys $i$ and $j$ stay in the same subarray, since a pivot outside the range sends both to the same side. The first pivot inside the range either is $i$ or $j$, in which case they are compared, or lies strictly between them, in which case they go to different sides and are never compared.

Let $q(n; i, j)$ be the probability of a comparison for ranks $i < j$ among $n$ keys, and $d = j - i + 1$. The claim is $q(n; i, j) = 2/d$, which is proved by induction on $n$. For $n = 2$ the only pair is $(1, 2)$, which is compared with probability $1 = 2/2$. Let $n \ge 3$ and condition on the first pivot $p$, each rank having probability $\frac1n$. If $p = i$ or $p = j$ the pair is compared. If $i < p < j$ it is not. If $p < i$ then $i$ and $j$ go to the right subarray, where they have ranks $i - p$ and $j - p$ among $n - p$ keys, and by the induction hypothesis the conditional probability is $2/d$, since the subarray is processed by a fresh run of the same algorithm. The same holds if $p > j$, with the left subarray of $p - 1$ keys and ranks $i$ and $j$. There are $n - d$ values of $p$ outside the range $[i, j]$, so $$q(n; i, j) = \frac1n\Bigl(2 + (n - d)\frac2d\Bigr) = \frac{2d + 2n - 2d}{nd} = \frac2d. \qquad\square$$

The rank gap alone decides the probability, and the keys at the ends of the array do not matter. The mean follows by adding over all pairs, which is a sum of indicators and needs no independence.

**Theorem P4.7.53 (mean number of comparisons).** For $n \ge 1$, $$\mathrm{E}[C_n] = \sum_{1 \le i < j \le n} \frac{2}{j - i + 1} = 2(n + 1)H_n - 4n,$$ where $H_n$ is the harmonic number.

Lean: the project defines the value as `TAOCP.S5_2_2.quickMean` and proves in `TAOCP.S5_2_2.quickRecurrence_iff` that it is the only solution of the recurrence for the average; it has no statement of the sum over pairs.

*Proof.* Let $I_{ij}$ be the indicator that ranks $i$ and $j$ are compared. Every comparison is of exactly one pair and no pair is compared twice, so $C_n = \sum_{i < j} I_{ij}$. By linearity (Theorem P4.3.23) and the theorem on the probability of a comparison, $\mathrm{E}[C_n] = \sum_{i < j} 2/(j - i + 1)$. For a gap $d = j - i + 1$ with $2 \le d \le n$ there are $n + 1 - d$ pairs, so $$\mathrm{E}[C_n] = \sum_{d = 2}^{n} \frac{2(n + 1 - d)}{d} = 2(n + 1)(H_n - 1) - 2(n - 1) = 2(n + 1)H_n - 4n. \qquad\square$$

**Example P4.7.54.** For $n = 4$ the pairs have gaps $d = 2, 2, 2, 3, 3, 4$, so $\mathrm{E}[C_4] = 3 \cdot 1 + 2 \cdot \frac23 + 1 \cdot \frac12 = \frac{29}{6}$, in agreement with the distribution found above. For $n = 1000$ one has $H_{1000} = 7.485471$ and $\mathrm{E}[C_{1000}] = 2002 \cdot 7.485471 - 4000 \approx 10986$.

The mean is $2n\ln n$ to first order and is known without solving the recurrence of the next chapter, where the same value is obtained from the recurrence for the average, and where the variance is found. For a tail bound the first tool is Markov's inequality (Theorem P4.3.56): $\Pr(C_n \ge c\,\mathrm{E}[C_n]) \le \frac1c$ for every $c > 0$. It is weak, as the next examples show. Chernoff's bound of Section 7.2 does not apply to $C_n = \sum I_{ij}$, because the indicators are not independent: for $n = 4$ the pairs $(1, 3)$ and $(2, 4)$ are each compared with probability $\frac23$, but both are compared with probability $\frac13$, not $\frac49$. The depth of the recursion has a structure that the method of the exponential can still use.

**Definition P4.7.55 (depth of the recursion).** In a run of randomized quicksort on $n$ keys, call a key $x$ present in a call if $x$ belongs to the subarray of that call. The depth $\ell_x$ of the key $x$ is the number of calls in which $x$ is present, counting the call in which $x$ is the pivot. The depth of the run is $\max_x \ell_x$.

**Example P4.7.56.** For $n = 3$ the depth is $2$ if the first pivot is the middle key, which has probability $\frac13$: each other key is present in the whole array and then in a call of size one. The depth is $3$ otherwise: after a pivot of rank $1$ the other two keys are in a call of size $2$, whose pivot leaves a last key in a call of size one. The mean depth is $\frac13 \cdot 2 + \frac23 \cdot 3 = \frac83$.

**Example P4.7.57.** For $n = 4$ the depth is $1 + \max$ of the depths of the two sides, with depth $0$ for an empty side. A pivot of rank $2$ or $3$, with probability $\frac12$, gives depth $1 + 2 = 3$. A pivot of rank $1$ or $4$ gives $1 + d$ where $d$ is the depth for $n = 3$. Hence the depth is $3$ with probability $\frac12 + \frac12 \cdot \frac13 = \frac23$ and $4$ with probability $\frac13$, and the mean is $\frac{10}{3}$.

The depth is a bound on the cost: at one nesting level the subarrays are disjoint, so a level costs fewer than $n$ comparisons, and $C_n$ is at most $n$ times the depth. The next lemma is the form of the Chernoff method that survives dependence.

**Lemma P4.7.58 (good pivots).** Let $Y_1, \dots, Y_D$ be variables with values in $\{0, 1\}$ such that for every $t$ and every outcome $y_1, \dots, y_{t - 1}$ of positive probability, $\Pr(Y_t = 1 \mid Y_1 = y_1, \dots, Y_{t - 1} = y_{t - 1}) \ge \frac12$. Let $S = Y_1 + \cdots + Y_D$. Then for every $s \ge 0$ and every real $g$, $$\mathrm{E}[e^{-sS}] \le \Bigl(\frac{1 + e^{-s}}{2}\Bigr)^D, \qquad \Pr(S \le g) \le e^{sg}\Bigl(\frac{1 + e^{-s}}{2}\Bigr)^D.$$

Lean: no statement in the project (not yet stated).

*Proof.* The inner step is, for an outcome $y_1, \dots, y_{t - 1}$ and $p = \Pr(Y_t = 1 \mid \cdots) \ge \frac12$, $$\mathrm{E}[e^{-sY_t} \mid y_1, \dots, y_{t - 1}] = 1 - p(1 - e^{-s}) \le 1 - \tfrac12(1 - e^{-s}) = \frac{1 + e^{-s}}{2},$$ since $1 - e^{-s} \ge 0$. Write $S_t = Y_1 + \cdots + Y_t$ and $a = (1 + e^{-s})/2$. By total probability (Theorem P4.2.10), $\mathrm{E}[e^{-sS_t}] = \sum_{y} \Pr(y)\,e^{-s(y_1 + \cdots + y_{t - 1})}\,\mathrm{E}[e^{-sY_t} \mid y] \le a\,\mathrm{E}[e^{-sS_{t - 1}}]$, with the sum over outcomes $y = (y_1, \dots, y_{t - 1})$. Starting from $\mathrm{E}[e^{-sS_0}] = 1$ this gives $\mathrm{E}[e^{-sS}] \le a^D$. For the tail, $S \le g$ implies $e^{-sS} \ge e^{-sg}$, and Markov's inequality (Theorem P4.3.56) gives $\Pr(S \le g) \le e^{sg}\mathrm{E}[e^{-sS}]$. $\square$

When the $Y_t$ are independent with mean exactly $\frac12$ the first bound is an equality, because then every conditional probability equals $\frac12$. The lemma is the lower tail of Section 7.2 for variables that need not be independent, at the cost of fixing the bound $\frac12$ on the conditional probabilities.

**Theorem P4.7.59 (depth of the recursion).** Let $n \ge 2$ and $D = \lceil 20\ln n \rceil$. In randomized quicksort on $n$ keys, $$\Pr(\text{depth} > D) \le \frac1n.$$ Consequently, with probability at least $1 - \frac1n$ the number of comparisons satisfies $C_n \le nD$.

Lean: no statement in the project (not yet stated).

*Proof.* A key is present in at most $n$ calls, since each call on its path removes a pivot and the sizes are at least $1$. For $n = 2$ one has $D = 14 > n$, so the depth cannot exceed $D$ and the claim holds with probability $0$. Let $n \ge 3$.

Fix a key $x$. Its calls are $c_1, c_2, \dots, c_{\ell_x}$, where $c_1$ is the whole array and $c_{t + 1}$ is the call on the side of $c_t$ that contains $x$, if $x$ was not the pivot of $c_t$. Let $m_t$ be the size of the subarray of $c_t$. Call $c_t$ good if its pivot has rank $r$ with $r - 1 \le \frac34 m_t$ and $m_t - r \le \frac34 m_t$, that is, both sides have at most $\frac34 m_t$ keys. The good ranks are the integers in the interval $[\frac14 m_t, \frac34 m_t + 1]$, of length $\frac12 m_t + 1$, which holds at least $\lfloor\frac12 m_t\rfloor + 1 \ge \frac12(m_t + 1)$ integers; they all lie in $[1, m_t]$, since $\frac14 m_t > 0$ and $\frac34 m_t + 1 < m_t + 1$. A call on one key is good, as both of its sides are empty. The pivot is uniform among $m_t$ ranks, so $c_t$ is good with probability at least $\frac{m_t + 1}{2m_t} > \frac12$, whatever happened before $c_t$ was reached. Define $Y_t = 1$ if $t \le \ell_x$ and $c_t$ is good, and let $Y_t$ for $t > \ell_x$ be the result of an independent fair coin. Whether $t \le \ell_x$ is decided by the calls before $c_t$, so every conditional probability $\Pr(Y_t = 1 \mid Y_1, \dots, Y_{t - 1})$ is at least $\frac12$, being an average of conditional probabilities given a finer history that are each at least $\frac12$, and the lemma on good pivots applies to $Y_1, \dots, Y_D$.

Suppose $\ell_x > D$ and put $g = \lceil 4\ln n\rceil$. The calls $c_1, \dots, c_{D + 1}$ all exist. Every call removes its pivot, so the size decreases, $m_{t + 1} < m_t$, and after a good call $m_{t + 1} \le \frac34 m_t$. If at least $g$ of the calls $c_1, \dots, c_D$ were good, then $m_{D + 1} \le n(\frac34)^g \le n \cdot n^{-4\ln(4/3)} = n^{1 - 4\ln(4/3)} < 1$, because $4\ln\frac43 = 1.1507 > 1$. This is impossible since $c_{D + 1}$ contains $x$ and $m_{D + 1} \ge 1$. Hence $\ell_x > D$ implies $Y_1 + \cdots + Y_D \le g - 1$.

Apply the lemma with $s = \ln 4$, for which $(1 + e^{-s})/2 = \frac58$. Since $g < 4\ln n + 1$ and $D \ge 20\ln n$, $$\Pr(\ell_x > D) \le 4^{g}\Bigl(\frac58\Bigr)^D < 4 \cdot n^{4\ln 4} \cdot n^{-20\ln(8/5)} < 4n^{5.55 - 9.40} = 4n^{-3.85},$$ using $4\ln 4 = 5.545$ and $20\ln\frac85 = 9.400$. For $n \ge 3$ one has $n^{1.85} \ge 3^{1.85} > 7 > 4$, so $4n^{-3.85} < n^{-2}$. The depth of the run is $\max_x \ell_x$, so by the union bound over the $n$ keys, $\Pr(\text{depth} > D) \le n \cdot n^{-2} = \frac1n$.

For the number of comparisons, a call of size $m$ makes $m - 1 < m$ comparisons. The calls at the same nesting level, which means the $t$-th call on the paths of the keys for one fixed $t$, have disjoint subarrays, so a level costs fewer than $n$ comparisons, and a run of depth at most $D$ has at most $D$ levels, so $C_n \le nD$. $\square$

The constants $20$ and $\frac34$ are chosen to make the proof short. The truth is much smaller, as the examples show.

### Proof

The proof of the mean is one idea, to count comparisons by the pair that makes them, and it needs only that $\Pr(\text{a pair is compared})$ is a function of the rank gap. The proof of the depth bound has three ideas. A good pivot shrinks the subarray of a given key by a constant factor, and it occurs with probability above one half whatever the history is. A key can survive only a bounded number of calls without many good pivots. The probability that fewer than $g$ of $D$ trials are good is bounded by the exponential method in a form that needs only the conditional probabilities, which are controlled here. The union bound over the keys then raises the error from $n^{-2}$ per key to $n^{-1}$ per run.

### Examples

**Example P4.7.60.** For $n = 5$ the distribution of $C_5$ is $6, 7, 8, 9, 10$ with probabilities $\frac13, \frac4{15}, \frac15, \frac1{15}, \frac2{15}$, from the recursion in the definition, and the mean is $\frac{37}{5} = 7.4$. This agrees with the sum over gaps, $4 \cdot 1 + 3 \cdot \frac23 + 2 \cdot \frac12 + 1 \cdot \frac25 = 7.4$.

**Example P4.7.61.** For $n = 6$ the distribution of $C_6$ is as follows.

| $C_6$ | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|
| probability | $\frac19$ | $\frac7{18}$ | $\frac1{18}$ | $\frac29$ | $\frac4{45}$ | $\frac1{15}$ | $\frac1{45}$ | $\frac2{45}$ |

The mean is $\frac{103}{10} = 10.3$, which agrees with $2 \cdot 7 \cdot H_6 - 24$. Markov's inequality gives $\Pr(C_6 \ge 13) \le 10.3/13 = 0.792$, and the exact value is $\frac{1}{15} + \frac{1}{45} + \frac{2}{45} = \frac{2}{15} = 0.133$. For a mean of $10.3$ the maximum possible value is $15$ and $\Pr(C_6 \ge 15) = \frac2{45} = 0.044$, against a Markov bound of $0.687$. The Markov bound is correct and loses a factor of about $6$ to $15$ here.

**Example P4.7.62.** The probability that the depth exceeds $d$ is computed exactly from the recursion $\Pr(\text{depth} \le d \text{ for } n \text{ keys}) = \frac1n\sum_{r = 1}^n \Pr(\text{depth} \le d - 1 \text{ for } r - 1 \text{ keys})\Pr(\text{depth} \le d - 1 \text{ for } n - r \text{ keys})$, which is the conditional form of the definition, with the depth of $0$ keys equal to $0$.

| $d$ | 16 | 20 | 24 | 28 | 32 | 36 |
|---|---|---|---|---|---|---|
| $n = 100$ | 0.0346 | $2.9 \cdot 10^{-4}$ | $6.9 \cdot 10^{-7}$ | $5.5 \cdot 10^{-10}$ | | |
| $n = 1000$ | 1.0000 | 0.787 | 0.104 | 0.00334 | $4.6 \cdot 10^{-5}$ | $3.2 \cdot 10^{-7}$ |

The entries are $\Pr(\text{depth} > d)$. The mean depth is $5.64$ for $n = 10$, $13.29$ for $n = 100$ and $22.04$ for $n = 1000$. The least $d$ with $\Pr(\text{depth} > d) \le \frac1n$ is $7$, $18$ and $30$ for $n = 10, 100, 1000$. The theorem guarantees $D = 47, 93, 139$ for these $n$: trivial for $n = 10$, because the depth is at most $10$, and about five times the truth for the others. The guaranteed number of comparisons for $n = 1000$ is $nD = 139000$, which is $12.7$ times the mean of $10986$. Markov's inequality applied to $C_{1000}$ at $139000$ gives only $0.079$, a probability about eighty times the $\frac1{1000}$ of the theorem.

### Exercises

Exercise 1 checks the mean for $n = 5$ and Exercise 2 the one for $n = 1000$. Exercise 3 uses the theorem on the probability of a comparison for the smallest key. Exercises 4 to 6 are about the depth and the good pivots, and Exercise 7 compares Markov's bound with an exact tail.

1. [M15] Find the distribution of $C_5$ by conditioning on the first pivot, using the distributions of $C_3$ and $C_4$, and check that the mean is $\frac{37}{5}$.
2. [M15] Evaluate $2(n + 1)H_n - 4n$ for $n = 1000$ with $H_{1000} = 7.485471$, and compare it with $2n\ln n$.
3. [M20] Show that the number of keys compared with the smallest key has mean $2(H_n - 1)$, and find its value for $n = 4$ by the distribution of $C_4$ or directly.
4. [M22] For $m = 1, \dots, 9$ list the good pivot ranks, those with both sides of size at most $\frac34 m$, and the probability of a good pivot. Check that it is at least $\frac{m + 1}{2m}$ and for which $m \le 9$ equality holds.
5. [M20] Prove that the depth of the recursion is at least $\lceil\log_2(n + 1)\rceil$. Hint: the first $t$ nesting levels contain at most $2^t - 1$ pivots, and every key is a pivot exactly once.
6. [M22] Find the distribution of the depth for $n = 5$ from the distributions of the depth for $n \le 4$, and verify that its mean is $\frac{19}{5}$.
7. [M15] Use the distribution of $C_6$ in the examples to find $\Pr(C_6 \ge 12)$ and Markov's bound for it.

### Lean

The project has a deterministic quicksort on lists, which takes the head as pivot, and proves that it returns a sorted rearrangement of its input. For the mean it does not count comparisons in a run: it states the recurrence for the average as a property of a sequence of rationals and proves that $2(n + 1)H_n - 4n$ is its only solution. So the value of Theorem P4.7.53 is in the project, but the argument of this section, a sum of indicators over pairs with the probability $2/(j - i + 1)$, is not, and neither is any statement with a random pivot. Mathlib has linearity of the expectation of a finite sum (`MeasureTheory.integral_finsetSum`) and Markov's inequality for general measures, which are all that the mean and the comparison with Markov's bound need; the lemma on good pivots would have to be built from conditional expectations on a finite space, because Mathlib proves the exponential moment bound only for independent variables.

### Notes and history

Quicksort is due to Hoare, and the analysis by the probability that two keys are compared is the standard one for the randomized form. TAOCP derives the mean for the random permutation model in Section 5.2.2 by the recurrence and generating functions, and the same value $2(n + 1)H_n - 4n$ is solved in the next chapter by the method of summation factors, together with the variance. The proof that the depth is $O(\log n)$ with high probability by the count of good pivots is a classical argument. The sharp constant for the depth, about $4.311\ln n$, is due to Devroye and belongs to the asymptotic analysis of P5.
