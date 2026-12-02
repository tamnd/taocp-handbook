---
title: Fixed points, extremes and selection sort
follows: "5.2.3"
sources: [GKP94, SeFl13, Knu98]
reads_with: [SeFl13:7.5, GKP94:8.2]
requires: [P2.9, P4.1, P4.2, P4.3, P4.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Fixed points, extremes and selection sort

### Statement

A fixed point of a permutation is a match: the key that stands in the position that its value names. When $n$ letters are put at random into $n$ addressed envelopes, the fixed points are the letters that reach the right envelope, and the same count measures how many cells of a hash table or a random shuffle are left in place. The number of matches has an exact law, a mean and a variance that do not depend on $n$, and a limit as $n$ grows, the Poisson law of mean $1$. The other statistics of this section are about the extremes: where the largest and the smallest key stand, and how often a scan for the largest key has to change its mind, which is what the work of selection sort consists of.

**Definition P4.5.55 (fixed points).** For a permutation $\sigma$ of $\{1, \dots, n\}$ a fixed point is a position $i$ with $\sigma_i = i$. Let $F_n$ be the number of fixed points of a uniform permutation, and let $D_m$ be the number of permutations of $m$ elements without a fixed point, the derangements, with $D_0 = 1$.

**Example P4.5.56 (small cases).** The permutation $3\,2\,1\,4$ has the fixed points $2$ and $4$, and $2\,3\,1$ has none. For $n = 3$ the six permutations have $3, 1, 1, 1, 0, 0$ fixed points, so $D_3 = 2$.

**Example P4.5.57 (a derangement count).** By Theorem P4.1.30, $D_m = m!\sum_{j=0}^{m} \frac{(-1)^j}{j!}$, which gives $D_0, \dots, D_6 = 1, 0, 1, 2, 9, 44, 265$, and for $m = 7$, $D_7 = 1854$.

The law of $F_n$ comes from choosing the set of fixed points first.

**Theorem P4.5.58 (the law of the number of fixed points).** For $0 \le k \le n$,
$$\Pr(F_n = k) = \frac{1}{n!}\binom nk D_{n-k} = \frac1{k!}\sum_{j=0}^{n-k} \frac{(-1)^j}{j!}.$$

Lean: Mathlib counts the derangements as `card_derangements_eq_numDerangements`; the law of the number of fixed points is not stated in the project.

The idea is to split the permutations with exactly $k$ fixed points by the set of fixed points. What is left is a permutation of the other $n - k$ elements with no fixed point.

*Proof.* A permutation with exactly $k$ fixed points determines the set $S$ of its fixed points, which has $k$ elements, and the restriction of $\sigma$ to the other $n - k$ positions is a permutation of the other $n - k$ values without fixed points. Conversely each choice of a $k$-set $S$ and a derangement of the complement gives such a permutation. So the number of permutations with $k$ fixed points is $\binom nk D_{n-k}$. With $D_{n-k} = (n-k)!\sum_{j=0}^{n-k}\frac{(-1)^j}{j!}$ and $\binom nk (n-k)! = \frac{n!}{k!}$, dividing by $n!$ gives the second form. $\square$

**Example P4.5.59 (five keys).** For $n = 5$ the counts are $\binom50 D_5 = 44$, $\binom51 D_4 = 45$, $\binom52 D_3 = 20$, $\binom53 D_2 = 10$, $\binom54 D_1 = 0$ and $\binom55 D_0 = 1$, of sum $120$. A permutation that fixes four keys fixes the fifth, which is why the fifth count is $0$.

**Example P4.5.60 (the first two probabilities).** Because $n D_{n-1} = D_n + (-1)^{n-1}$, the probabilities of no fixed point and of exactly one differ by $\frac1{n!}$ only: $\Pr(F_n = 1) - \Pr(F_n = 0) = \frac{(-1)^{n-1}}{n!}$. For $n = 8$ the counts are $14833$ and $14832$ of $40320$, a difference of $1$, as the formula says with the sign $(-1)^7$.

The mean and the variance are easier than the law, and they do not depend on $n$. They come from counting sets of fixed points, which are subsets of the set of positions that all stay fixed.

**Theorem P4.5.61 (the factorial moments of the number of fixed points).** For $0 \le r \le n$, $\mathrm{E}\left[\binom{F_n}{r}\right] = \frac1{r!}$. Hence $\mathrm{E}[F_n] = 1$ for $n \ge 1$, $\mathrm{E}[F_n(F_n - 1)] = 1$ and $\mathrm{Var}[F_n] = 1$ for $n \ge 2$, and $\mathrm{E}[F_n^3] = 5$ for $n \ge 3$.

Lean: no statement in the project (not yet stated).

*Proof.* The number $\binom{F_n}{r}$ is the number of $r$-subsets of the set of fixed points, so $\binom{F_n}{r} = \sum_{|S| = r} [\sigma_i = i \text{ for all } i \in S]$, summed over the $r$-subsets $S$ of $\{1, \dots, n\}$. For a given $S$ the permutations that fix every element of $S$ are the permutations of the other $n - r$ elements, so the probability is $\frac{(n-r)!}{n!}$. There are $\binom nr$ subsets, and by linearity of the mean (Theorem P4.3.23)
$$\mathrm{E}\left[\binom{F_n}{r}\right] = \binom nr \frac{(n-r)!}{n!} = \frac1{r!}.$$
For $r = 1$ this is $\mathrm{E}[F_n] = 1$, and for $r = 2$ it is $\frac12\mathrm{E}[F_n(F_n - 1)] = \frac12$, so $\mathrm{E}[F_n(F_n-1)] = 1$. Then $\mathrm{E}[F_n^2] = 1 + 1 = 2$ and $\mathrm{Var}[F_n] = 2 - 1 = 1$, which is Theorem P4.3.47 obtained without covariances. For the cube, $F^3 = F(F-1)(F-2) + 3F(F-1) + F$, because both sides are equal for $F = 0, 1, 2, 3$ and are polynomials of degree $3$; the mean is $1 + 3 + 1 = 5$ for $n \ge 3$ since $r = 3$ is then allowed. $\square$

**Example P4.5.62 (the cube for four keys).** For $n = 4$ the counts of $0, 1, 2, 4$ fixed points are $9, 8, 6, 1$, so $\mathrm{E}[F^3] = \frac{8 + 6 \cdot 8 + 64}{24} = \frac{120}{24} = 5$. The moments of $F_n$ are $1, 2, 5$ for the powers $1, 2, 3$, the numbers of ways to partition a set of $1, 2, 3$ elements, and they do not change as $n$ grows past the power.

**Example P4.5.63 (a poor shuffle).** A deck of $52$ cards is shuffled by a method that makes every arrangement equally likely, and the number of cards in their original place is $F_{52}$. Its mean is $1$ and its standard deviation is $1$, so by Chebyshev's inequality (Theorem P4.3.59) the probability of $6$ or more cards in place is at most $\frac{1}{25}$, and the exact probability is smaller by far, below $0.0006$.

A Poisson variable of mean $1$ has the series $e^{z-1}$ (Theorem P4.4.45), every derivative of which is $1$ at $z = 1$, so its factorial moments $\mathrm{E}\binom{X}{r}$ are all $\frac1{r!}$. The factorial moments of $F_n$ agree with these up to the order $n$, and the law of $F_n$ approaches the Poisson law as well.

**Theorem P4.5.64 (the Poisson limit).** For every fixed $k \ge 0$ and every $n \ge k$,
$$\left|\Pr(F_n = k) - \frac{e^{-1}}{k!}\right| < \frac{1}{k!\,(n - k + 1)!},$$
so $\Pr(F_n = k) \to \frac{e^{-1}}{k!}$ as $n \to \infty$.

Lean: no statement in the project (not yet stated).

The bound is the one on an alternating series from Example P4.1.32, divided by $k!$.

*Proof.* By the second form of the law, $\Pr(F_n = k) = \frac1{k!} q_{n-k}$ with $q_m = \sum_{j=0}^{m}\frac{(-1)^j}{j!}$, and $e^{-1} = \sum_{j \ge 0}\frac{(-1)^j}{j!}$. The terms $\frac1{j!}$ decrease to $0$ and the signs alternate, so the tail after $q_m$ has the sign of its first term and is smaller than that term in absolute value: $|q_m - e^{-1}| < \frac{1}{(m+1)!}$. Put $m = n - k$ and divide by $k!$. For fixed $k$ the bound tends to $0$ as $n \to \infty$. $\square$

**Example P4.5.65 (eight keys).** For $n = 8$ the $40320$ permutations have $0, 1, 2, 3, 4, 5, 6, 7, 8$ fixed points in $14833, 14832, 7420, 2464, 630, 112, 28, 0, 1$ cases, with the probabilities $0.36788, 0.36786, 0.18403, 0.06111, 0.01562, 0.00278, 0.00069, 0, 0.00002$ to five places. The Poisson probabilities $\frac{e^{-1}}{k!}$ are $0.36788, 0.36788, 0.18394, 0.06131, 0.01533, 0.00307, 0.00051, 0.00007, 0.00001$. The two rows differ by at most $0.0003$, and the sum of the nine absolute differences is $0.0012$, so for a table of eight keys the law of $F_8$ is the Poisson law to about three decimals.

**Example P4.5.66 (what fails).** The limit holds only for fixed $k$. The law of $F_n$ is zero at $k = n - 1$, since a permutation cannot fix all keys but one, whereas the Poisson law gives that value the probability $\frac{e^{-1}}{(n-1)!}$, which is positive and tiny. For $n = 8$ and $k = 7$ the table above shows $0$ against $0.00007$; the bound of the theorem, $\frac{1}{7!\,2!} \approx 0.0001$, allows it.

### Extremes

Where do the largest and the smallest key stand? The question comes up in every method that scans for an extreme, and it has the simplest possible answer.

**Theorem P4.5.67 (the positions of the extremes).** Let $\sigma$ be a uniform permutation of $\{1, \dots, n\}$, $n \ge 2$, let $P$ be the position of $n$ and $Q$ the position of $1$. Then $P$ is uniform on $\{1, \dots, n\}$, with mean $\frac{n+1}{2}$ and variance $\frac{n^2 - 1}{12}$, and the pair $(P, Q)$ is uniform on the $n(n-1)$ ordered pairs of different positions. The probability that $n$ stands before $1$ is $\frac12$, and the mean distance is $\mathrm{E}|P - Q| = \frac{n+1}{3}$.

Lean: no statement in the project (not yet stated).

*Proof.* For each pair $(i, j)$ of different positions, the permutations with $\sigma_i = n$ and $\sigma_j = 1$ are the arrangements of the other $n - 2$ values in the other positions, which number $(n-2)!$. So $\Pr(P = i, Q = j) = \frac{(n-2)!}{n!} = \frac{1}{n(n-1)}$, which is the same for every pair, and summing over $j$ gives $\Pr(P = i) = \frac1n$. The mean and the variance of a uniform variable on $\{1, \dots, n\}$ are $\frac{n+1}{2}$ and $\frac{n^2-1}{12}$, by the computation of Section 5.1 (the uniform variable on $\{0, \dots, n - 1\}$ shifted by $1$). Exchanging the values $1$ and $n$ in a permutation is a bijection that turns $P < Q$ into $P > Q$, so each has probability $\frac12$. For the distance, there are $n - d$ pairs $(i, j)$ with $i < j$ and $j - i = d$, so
$$\sum_{i < j} (j - i) = \sum_{d=1}^{n-1} d(n - d) = n \cdot \frac{n(n-1)}{2} - \frac{(n-1)n(2n-1)}{6} = \frac{n(n-1)(n+1)}{6},$$
and over ordered pairs the sum doubles. Dividing by the $n(n-1)$ pairs gives $\mathrm{E}|P - Q| = \frac{2}{n(n-1)} \cdot \frac{n(n-1)(n+1)}{6} = \frac{n+1}{3}$. $\square$

**Example P4.5.68 (four keys).** For $n = 4$ the distances $|P - Q|$ over the $24$ permutations sum to $40$, so the mean is $\frac{40}{24} = \frac53 = \frac{4+1}{3}$. The probability that $1$ and $4$ are neighbours is $\frac{2(n-1)}{n(n-1)} = \frac12$ for $n = 4$, since $2(n-1)$ of the ordered pairs are adjacent.

**Example P4.5.69 (a file of a thousand keys).** The largest key of a file of $1000$ keys stands at a uniform position, with the standard deviation $\sqrt{(1000^2 - 1)/12} \approx 288.7$, so no part of the file is a better place to look for it than another. The largest and the smallest key are on average $\frac{1001}{3} \approx 333.7$ places apart.

### Selection sort

Selection sort finds the largest key of the first $m$ positions, exchanges it with the key in position $m$, and repeats with $m - 1$, for $m = n, n-1, \dots, 2$. The search for the largest is a scan that keeps the largest key seen so far, and its cost has a part that does not depend on the data and a part that does.

**Example P4.5.70 (the loop of selection sort).** Input: an array $a_1, \dots, a_n$ of distinct keys.

```
for m = n down to 2:
    j = 1
    for i = 2 to m:
        if a[i] > a[j]: j = i         (an update)
    exchange a[j] and a[m]
```

The inner loop makes $m - 1$ comparisons, so the total is $\sum_{m=2}^{n}(m-1) = \binom n2$, whatever the input. The data enter through the number of updates of $j$, and through the number of exchanges that do something, which is the number of stages at which the largest key is not already in position $m$.

**Theorem P4.5.71 (the cost of selection sort).** On a uniform permutation of $\{1, \dots, n\}$, selection sort makes $\binom n2$ comparisons, the mean number of updates of $j$ is $(n+1)H_n - 2n$, and the mean number of stages in which the exchange moves a key is $n - H_n$.

Lean: the project proves that its selection sort sorts, permutes its input and makes exactly $\binom n2$ comparisons, as `TAOCP.S5_2_3.ssort_sorted`, `TAOCP.S5_2_3.ssort_perm` and `TAOCP.S5_2_3.ssort_cmp`; the updates and the exchanges are not counted there.

The scans see different data from stage to stage, because the exchange puts the key of position $m$ into the position of the largest. The key fact is that after each stage the first $m - 1$ positions are again a uniform arrangement of $\{1, \dots, m-1\}$.

*Proof.* Let $\tau^{(m)}$ be the contents of positions $1, \dots, m$ at the start of stage $m$; it is a permutation of $\{1, \dots, m\}$, because the stages $n, \dots, m+1$ have put the values $n, \dots, m+1$ in the last positions. The claim is that $\tau^{(m)}$ is uniform, for every $m$. For $m = n$ this is the hypothesis. Suppose $\tau^{(m)}$ is uniform. Let $j$ be the position of $m$ in it, and $\tau'$ the first $m - 1$ entries after the exchange, so $\tau^{(m-1)} = \tau'$. The map $\tau^{(m)} \mapsto (j, \tau')$ is a bijection onto the pairs of a position $j \in \{1, \dots, m\}$ and a permutation $\tau'$ of $\{1, \dots, m-1\}$. To see this, recover $\tau^{(m)}$ from $(j, \tau')$: put $m$ in position $j$ and copy $\tau'$ elsewhere, except that, if $j < m$, the old last entry is the entry $\tau'_j$ and goes to position $m$. Since the two sets have $m!$ elements, a uniform $\tau^{(m)}$ gives a uniform pair, so $\tau' = \tau^{(m-1)}$ is uniform. This also shows that the exchange at stage $m$ moves a key unless $j = m$, which has probability $\frac1m$.

At stage $m$ the scan updates $j$ exactly when it meets a left-to-right maximum other than the first key, so the number of updates is the number of left-to-right maxima of $\tau^{(m)}$ minus one, with the mean $H_m - 1$ (Theorem P4.3.52). Summing over the stages, with $\sum_{m=1}^{n} H_m = (n+1)H_n - n$ (Theorem P2.9.13),
$$\sum_{m=2}^{n}(H_m - 1) = \bigl((n+1)H_n - n - 1\bigr) - (n-1) = (n+1)H_n - 2n.$$
The mean number of stages with a real exchange is $\sum_{m=2}^n \bigl(1 - \frac1m\bigr) = (n - 1) - (H_n - 1) = n - H_n$. $\square$

**Example P4.5.72 (three keys, all runs).** For the six permutations of $\{1, 2, 3\}$ the numbers of updates at the stages $m = 3$ and $m = 2$ are $(2,1), (1,1), (1,0), (1,0), (0,0), (0,1)$ for $123, 132, 213, 231, 312, 321$, so the totals are $3, 2, 1, 1, 0, 1$ with the mean $\frac86 = \frac43 = 4 \cdot \frac{11}{6} - 6$. The stage means are $H_3 - 1 = \frac56$ and $H_2 - 1 = \frac12$, whose sum is $\frac43$.

**Example P4.5.73 (a hundred keys).** For $n = 100$ the comparisons number $4950$ and the mean number of updates is $101 H_{100} - 200 \approx 323.9$, so the data-dependent work is a small fraction of the whole, about $6.5$ percent of the comparisons. This is why the running time of selection sort hardly varies with the input.

Each stage sees a uniform arrangement, but the stages are not independent, and the three keys of Example P4.5.72 already show it: the variance of the total number of updates is not the sum of the variances of the stages. For $n = 3$ the stage variances are $\frac14$ for $m = 2$ and $H_3 - H_3^{(2)} = \frac{17}{36}$ for $m = 3$, with the sum $\frac{13}{18}$, whereas the six totals $3, 2, 1, 1, 0, 1$ have the variance $\frac83 - \frac{16}{9} = \frac89$. The difference is twice the covariance of the two stage counts, which is $\frac12 - \frac56 \cdot \frac12 = \frac1{12}$. It is positive because many updates in the first stage mean that the keys stood nearly in increasing order, and the exchange leaves much of that order for the next scan: on $1\,2\,3$ the first stage updates twice and moves nothing, and the second stage then scans $1\,2$ and updates once more. So the mean of the total is the sum of the stage means, by linearity, while its variance needs the joint law of the stages, which the bijection of the proof does not describe.

### Counting patterns

The mean of a count that is a sum of indicators needs only the probability of one indicator. For a pattern in a window of $k$ consecutive entries it is always $\frac1{k!}$.

**Theorem P4.5.74 (windows).** Let $\pi$ be a permutation of $\{1, \dots, k\}$ and let $W$ be the number of positions $i$ with $1 \le i \le n - k + 1$ such that the entries $\sigma_i, \dots, \sigma_{i+k-1}$ are in the relative order of $\pi$, meaning that $\sigma_{i+s-1} < \sigma_{i+t-1}$ exactly when $\pi_s < \pi_t$. Then $\mathrm{E}[W] = \frac{n-k+1}{k!}$. The same mean holds if the $k$ entries need not be consecutive: the number of $k$-sets of positions $i_1 < \cdots < i_k$ whose entries are in the relative order of $\pi$ has the mean $\binom nk \frac1{k!}$.

Lean: no statement in the project (not yet stated).

*Proof.* Fix $k$ positions. Rearranging the entries that stand in those positions in all $k!$ ways gives, from any permutation, a set of $k!$ permutations, and these sets partition the $n!$ permutations. In each set exactly one member has its entries in those positions in the relative order of $\pi$. So the probability is $\frac1{k!}$ for every choice of positions, consecutive or not, and linearity of the mean over the $n - k + 1$ windows, or over the $\binom nk$ position sets, gives the means. $\square$

**Example P4.5.75 (peaks).** A peak is a position $i$ with $\sigma_{i-1} < \sigma_i > \sigma_{i+1}$. It is a window of $3$ with the pattern $\pi = 1\,3\,2$ or $2\,3\,1$, two patterns, so each of the $n - 2$ windows is a peak with probability $\frac2{3!} = \frac13$, and the mean number of peaks is $\frac{n-2}{3}$. For $n = 4$ it is $\frac23$, and a list of the $24$ permutations confirms it, as it does for every $n$ from $3$ to $9$.

**Example P4.5.76 (increasing triples).** The number of triples of positions $i < j < k$ with $\sigma_i < \sigma_j < \sigma_k$ has the mean $\binom n3 \frac16 = \frac{n(n-1)(n-2)}{36}$, which is $\frac23$ for $n = 4$. The number of windows with $\sigma_i < \sigma_{i+1} < \sigma_{i+2}$ has the mean $\frac{n-2}{6}$, which is $\frac13$ for $n = 4$, and only the two windows $i = 1, 2$ are counted, against the four triples of positions.

### Proof

The proofs of the section use two counts. One is the count of permutations that fix a given set of positions, which is a count of permutations of the rest and which gives the factorial moments, hence the mean and the variance of $F_n$ without any covariance, and the law by inclusion and exclusion. The other is the symmetry of the positions: any set of positions holds a uniform arrangement of its entries, so any pattern in a fixed set of positions has probability $\frac1{k!}$. The selection sort is the one case where the stages are linked, and the bijection of the proof is what makes each stage uniform even though the stages are dependent.

### Examples

**Example P4.5.77 (the factorial moments for six keys).** For $n = 6$ the counts of $0, 1, 2, 3, 4, 6$ fixed points are $265, 264, 135, 40, 15, 1$ of $720$. The sum of $\binom F2$ over the permutations is $135 + 3 \cdot 40 + 6 \cdot 15 + 15 \cdot 1 = 360$ and the mean is $\frac12 = \frac1{2!}$, and the sum of $\binom F3$ is $40 + 4 \cdot 15 + 20 = 120$, the mean $\frac16$, as the theorem says.

**Example P4.5.78 (where the maximum is).** In a permutation of $\{1, \dots, 5\}$ the position of $5$ is uniform on $\{1, \dots, 5\}$ with mean $3$ and variance $2$, and the mean distance between $5$ and $1$ is $2$. A selection-sort stage at $m = 5$ therefore finds the maximum at the last position, where no exchange is needed, one time in five.

### Exercises

Exercises 1, 3 and 5 use the laws and the counts directly. Exercise 2 and Exercise 8 use the factorial moments, in opposite directions, and Exercise 7 uses the pattern theorem. Exercise 4 is on the extremes and Exercise 6 on the stages of selection sort.

1. [10] From the counts $44, 45, 20, 10, 0, 1$ of Example P4.5.59 find the mean, the variance and $\mathrm{E}[F^3]$ of the number of fixed points of a permutation of five keys.
2. [M15] Prove that $\mathrm{E}[F_n^4] = 15$ for $n \ge 4$, from the factorial moments, and check $n = 4$ from the counts $9, 8, 6, 0, 1$.
3. [M20] Prove that $n D_{n-1} = D_n + (-1)^{n-1}$, and use it to show that $\Pr(F_n = 1) - \Pr(F_n = 0) = \frac{(-1)^{n-1}}{n!}$.
4. [M20] Prove that the probability that the largest and the smallest of $n$ keys stand next to each other is $\frac2n$, and that the probability that the first key is the largest or the smallest is also $\frac2n$.
5. [M20] Find $\Pr(F_7 = k)$ for $k = 0, \dots, 7$ from the formula, and compare each value with $\frac{e^{-1}}{k!}$ and with the bound of the theorem on the limit.
6. [M25] Selection sort run on the $24$ permutations of four keys: find the number of updates in each stage and the total, give the mean, and compare the variance of the total with the sum of the variances of the stages, $\sum_{m=2}^{4}(H_m - H_m^{(2)})$.
7. [M20] Prove that the number of triples of positions $i < j < k$ with $\sigma_j < \sigma_i < \sigma_k$ has the mean $\binom n3 / 6$, and find the mean number of positions $i$ with $\sigma_i < \sigma_{i+1} > \sigma_{i+2} > \sigma_{i+3}$.
8. [M25] Starting from $\mathrm{E}\left[\binom{F_n}{r}\right] = \frac1{r!}$ for $0 \le r \le n$, prove that $\Pr(F_n = k) = \sum_{r=k}^{n}(-1)^{r-k}\binom rk\frac1{r!}$ by inverting the binomial transform, and compare with the theorem on the law.

### Lean

The project proves that its selection sort sorts, returns a permutation of its input and makes exactly $\binom n2$ comparisons; it does not count the updates of the running maximum or the exchanges. Mathlib counts the derangements of a finite type and proves the recurrence for their number, and the project does not state the law of the number of fixed points, its factorial moments, the Poisson limit or the law of the positions of the extremes.

### Notes and history

The problem of the number of matches is the problème des rencontres, treated by Montmort at the beginning of the eighteenth century, and the Poisson limit of its law is classical. Because the factorial moments of $F_n$ equal those of the Poisson law up to the order $n$, the limit also follows from the method of moments. TAOCP Section 5.2.3 analyses selection sort by the number of updates of the running maximum. Section 5.1.4 pairs each permutation with two Young tableaux of the same shape, and the length of the first row is the longest increasing subsequence; that theory needs nothing from probability beyond this chapter and is the subject of C5 Section 5.1.4. The text follows `SeFl13` Section 7.5 and `GKP94` Section 8.2, with own examples.
