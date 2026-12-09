---
title: Ascents, descents and runs
follows: "5.1.3"
sources: [GKP94, SeFl13, Knu98]
reads_with: [SeFl13:7.3, GKP94:8.2]
requires: [P2.8, P4.1, P4.2, P4.3, P4.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Ascents, descents and runs

### Statement

A merge sort that starts by finding the stretches of the input that are already in order does less work the longer those stretches are. The stretches are the ascending runs, and their number is one more than the number of places where the list goes down. So the analysis of such a method needs the law of the number of descents of a random permutation. The inversions of Section 5.1 had an independent coding, and the descents do not: the indicators of neighbouring descents are dependent, and no coding by independent coordinates is at hand. The law instead comes from a recurrence that inserts the largest key, and the mean and the variance come from the indicators and their covariances.

**Definition P4.5.38 (descent, ascent and run).** Let $\sigma = \sigma_1 \cdots \sigma_n$ be a permutation of $\{1, \dots, n\}$. A position $i$ with $1 \le i < n$ is a descent when $\sigma_i > \sigma_{i+1}$ and an ascent when $\sigma_i < \sigma_{i+1}$. Let $D(\sigma)$ be the number of descents. An ascending run is a maximal block of consecutive positions with no descent inside it, and $R(\sigma)$ is the number of ascending runs.

Each of the $n - 1$ positions $i$ is an ascent or a descent, since the entries are distinct. The runs are separated exactly by the descents, so $R(\sigma) = D(\sigma) + 1$.

**Example P4.5.39 (counting).** The permutation $5\,2\,6\,1\,7\,3\,4$ has the descents $1, 3, 5$ since $5 > 2$, $6 > 1$ and $7 > 3$, and the ascents $2, 4, 6$. Its ascending runs are $5 \mid 2\,6 \mid 1\,7 \mid 3\,4$, four of them, which is $D + 1$.

**Example P4.5.40 (the extremes).** The identity has no descent and one run, and the reversal $n \cdots 2\,1$ has $n - 1$ descents and $n$ runs, each of length one. The permutation $2\,4\,1\,3$ has the single descent at position $2$ and the two runs $2\,4 \mid 1\,3$.

The count of permutations with $k$ descents is the Eulerian number of P2 (Definition P2.8.44 counts ascents; the two counts agree by Theorem P2.8.48). The recurrence found there by inserting the largest key is, in probability, a rule for how the number of descents moves when one more key is added, and this is the form that the analysis uses.

**Theorem P4.5.41 (the law of the number of descents).** Let $D_n$ be the number of descents of a uniform permutation of $\{1, \dots, n\}$, and $p_n(k) = \Pr(D_n = k)$. Then $p_1(0) = 1$, and for $n \ge 2$
$$p_n(k) = \frac{k+1}{n}\, p_{n-1}(k) + \frac{n-k}{n}\, p_{n-1}(k-1),$$
with $p_{n-1}(-1) = 0$. So the number of permutations with $k$ descents is $A(n, k) = n!\,p_n(k)$, which satisfies $A(n,k) = (k+1)A(n-1,k) + (n-k)A(n-1,k-1)$, and equals the Eulerian number $\left\langle {n \atop k} \right\rangle$ of Definition P2.8.44.

Lean: the project defines the Eulerian number as the number of permutations of `Fin n` with $k$ descents, as `TAOCP.S5_1_3.eulerian`, and proves the symmetry `TAOCP.S5_1_3.eulerian_symm` and the row sum `TAOCP.S5_1_3.sum_eulerian`; the recurrence is stated there as a proposition and not proved.

The argument is that of Theorem P2.8.47, in the language of a random experiment: a uniform permutation of $n$ keys can be made by taking a uniform permutation of $n - 1$ keys and putting the new largest key in one of the $n$ gaps, chosen uniformly and independently. Then only the number of gaps of each kind matters.

*Proof.* Every permutation $\sigma$ of $\{1, \dots, n\}$ arises exactly once from a permutation $b$ of $\{1, \dots, n-1\}$ (delete the entry $n$) and a gap, one of the $n$ places before $b_1$, between two neighbours, or after $b_{n-1}$ (the place where $n$ stood). So the pairs (permutation, gap) correspond one to one to the permutations of $n$ keys, and if $b$ and the gap are uniform and independent then $\sigma$ is uniform. Suppose $b$ has $j$ descents, and so $n - 2 - j$ ascents. Put $n$ in a gap and see how the number of descents changes.

The gap before $b_1$ creates the descent $n > b_1$, so it adds one. The gap after $b_{n-1}$ creates the ascent $b_{n-1} < n$ and adds none. A gap inside a descent $b_i > b_{i+1}$ replaces it by $b_i < n > b_{i+1}$, an ascent and a descent, so the number is unchanged. A gap inside an ascent $b_i < b_{i+1}$ replaces it by the same pair $b_i < n > b_{i+1}$, an ascent and a descent, so one descent is added. Hence the number of descents stays $j$ for $j$ descent gaps and the end gap, which is $j + 1$ gaps, and becomes $j + 1$ for the $n - 2 - j$ ascent gaps and the front gap, which is $n - 1 - j$ gaps; the total is $n$. Therefore
$$\Pr(D_n = k) = \sum_j \Pr(D_{n-1} = j)\Pr(D_n = k \mid D_{n-1} = j) = \frac{k+1}{n}\, p_{n-1}(k) + \frac{n - 1 - (k - 1)}{n}\, p_{n-1}(k-1),$$
because the transition from $j = k$ keeps the value with probability $\frac{j+1}{n}$ and the transition from $j = k - 1$ raises it with probability $\frac{n-1-j}{n}$, which is $\frac{n-k}{n}$ at $j = k-1$. Multiplying by $n!$ gives the recurrence of the counts. This is the recurrence of Theorem P2.8.47, and both sequences start with $A(1, 0) = \left\langle {1 \atop 0} \right\rangle = 1$, so $A(n, k) = \left\langle {n \atop k} \right\rangle$ for all $n$ and $k$ by induction on $n$. $\square$

**Example P4.5.42 (the rows).** From $p_3 = (\frac16, \frac46, \frac16)$ the recurrence gives, for $n = 4$ and $k = 1$, $p_4(1) = \frac24 \cdot \frac46 + \frac34 \cdot \frac16 = \frac{8 + 3}{24} = \frac{11}{24}$. The counts for $n = 4$ are $1, 11, 11, 1$ and those for $n = 5$ are $1, 26, 66, 26, 1$, since $A(5, 2) = 3 \cdot 11 + 3 \cdot 11 = 66$. For every $n$ up to $8$, a list of all permutations gives counts that satisfy the recurrence, and for $n = 7$ they are $1, 120, 1191, 2416, 1191, 120, 1$.

**Example P4.5.43 (what the recurrence says).** The two kinds of gaps balance when $j + 1 = n - 1 - j$, that is, at $j = \frac{n-2}{2}$. Below that value the new key more often keeps the count, above it more often raises it, and so the number of descents is pulled toward the middle of $\{0, \dots, n-1\}$, which is $\frac{n-1}{2}$. This is the mean proved next.

The mean and the variance do not need the recurrence. They come from the indicators of the descents, as for the fixed points in Theorem P4.3.47.

**Theorem P4.5.44 (the mean and the variance of the number of runs).** For $n \ge 2$,
$$\mathrm{E}[D_n] = \frac{n-1}{2}, \qquad \mathrm{Var}[D_n] = \frac{n+1}{12}.$$
So the number of ascending runs $R_n = D_n + 1$ has the mean $\frac{n+1}{2}$ and the same variance $\frac{n+1}{12}$.

Lean: the project proves the mean as `TAOCP.S5_1_3.two_mul_sum_runs`, in the form $2 \sum_\sigma (D(\sigma) + 1) = (n+1)\,n!$; the variance is not stated.

The variance needs the probability that two descents occur together, and it turns out that the neighbours are the only pairs that matter.

*Proof.* Let $X_i = [\sigma_i > \sigma_{i+1}]$ for $1 \le i \le n - 1$, so $D_n = \sum_i X_i$. Exchanging $\sigma_i$ and $\sigma_{i+1}$ is a bijection of the permutations that turns a descent at $i$ into an ascent at $i$, so $\Pr(X_i = 1) = \frac12$, and $\mathrm{E}[D_n] = \frac{n-1}{2}$ by linearity. Each indicator has the variance $\frac12 \cdot \frac12 = \frac14$.

For the covariances take $i < j$. First let $j = i + 1$. The event $X_i X_{i+1} = 1$ says $\sigma_i > \sigma_{i+1} > \sigma_{i+2}$. The six rearrangements of the three entries in positions $i, i+1, i+2$ act on the permutations without fixed points, in orbits of size $6$, and exactly one rearrangement in each orbit puts the entries in decreasing order. So the probability is $\frac16$, and $\mathrm{Cov}[X_i, X_{i+1}] = \frac16 - \frac14 = -\frac1{12}$. Now let $j \ge i + 2$. The four maps that exchange, or leave alone, each of the pairs of entries in positions $(i, i+1)$ and $(j, j+1)$ act without fixed points on the permutations, since the two pairs of positions are disjoint, in orbits of size $4$, and exactly one permutation in each orbit has both descents. So $\Pr(X_i X_j = 1) = \frac14 = \Pr(X_i = 1)\Pr(X_j = 1)$, and the covariance is $0$.

In the variance of a sum (Theorem P4.3.44) there are $n - 1$ variances and $n - 2$ pairs of neighbours, each counted twice:
$$\mathrm{Var}[D_n] = \frac{n-1}{4} + 2(n-2)\Bigl(-\frac1{12}\Bigr) = \frac{3(n-1) - 2(n-2)}{12} = \frac{n+1}{12}.$$
Adding one to $D_n$ shifts the mean and does not change the variance. $\square$

**Example P4.5.45 (the table for $n = 4$ and $n = 6$).** For $n = 4$ the counts $1, 11, 11, 1$ give $\mathrm{E}[D^2] = \frac{11 + 4 \cdot 11 + 9}{24} = \frac83$, so the variance is $\frac83 - \frac94 = \frac5{12}$, which is $\frac{n+1}{12}$. For $n = 6$ the row is $1, 57, 302, 302, 57, 1$, with $\mathrm{E}[D^2] = \frac{4920}{720} = \frac{41}{6}$ and the variance $\frac{41}{6} - \frac{25}{4} = \frac7{12}$, again $\frac{n+1}{12}$. A list of all permutations confirms the mean and the variance for every $n$ from $2$ to $8$. For $n = 1$ the formula would give $\frac16$ but the variance is $0$, because there is no pair of positions and the proof needs $n \ge 2$.

**Example P4.5.46 (a long list).** For $n = 1000$ the number of runs has the mean $500.5$ and the standard deviation $\sqrt{1001/12} \approx 9.13$. By Chebyshev's inequality (Theorem P4.3.59) the probability that $R$ differs from $500.5$ by $30$ or more is at most $\frac{1001/12}{900} \approx 0.093$. So a random list of a thousand keys has about half as many runs as keys, with a spread of less than two percent of the mean: the runs of a random list are short, and about two keys each.

The first run alone has a surprising law, which comes from the order of the first few entries.

**Theorem P4.5.47 (the first run).** Let $\Lambda_n$ be the length of the first ascending run of a uniform permutation of $\{1, \dots, n\}$. Then $\Pr(\Lambda_n \ge k) = \frac1{k!}$ for $1 \le k \le n$, and $\mathrm{E}[\Lambda_n] = \sum_{k=1}^n \frac1{k!}$.

Lean: no statement in the project (not yet stated).

*Proof.* The first run has length at least $k$ exactly when $\sigma_1 < \sigma_2 < \cdots < \sigma_k$. Among the $k!$ equally likely relative orders of the first $k$ entries (rearranging the first $k$ entries in all $k!$ ways splits the permutations into sets of $k!$ members, and exactly one member of each set has them increasing) one is increasing, so the probability is $\frac1{k!}$. The mean follows from the tail sum $\mathrm{E}[\Lambda_n] = \sum_{k=1}^{n} \Pr(\Lambda_n \ge k)$ of Theorem P4.3.30. $\square$

**Example P4.5.48 (three keys).** For $n = 3$ the first runs of $123, 132, 213, 231, 312, 321$ have the lengths $3, 2, 1, 2, 1, 1$, with the mean $\frac{10}{6} = \frac53 = 1 + \frac12 + \frac16$. For $n = 5$ the mean is $1 + \frac12 + \frac16 + \frac1{24} + \frac1{120} = \frac{103}{60}$, and a list of the $120$ permutations agrees.

**Example P4.5.49 (the limit).** The sum $\sum_{k \ge 1} \frac1{k!}$ is $e - 1 \approx 1.718$, and for $n = 5$ the mean $\frac{103}{60} \approx 1.717$ is already within $0.002$ of it. So the first run of a long random list has fewer than two keys on average, and the average run over the whole list has about two, since $n / R_n \approx 2$.

Everything so far assumed distinct keys, but a real file often has equal ones, and then two questions change: how many different inputs there are, and how often the list goes down. Let a multiset have $m_1$ copies of the value $1$, $m_2$ copies of the value $2$, and so on up to $m_s$ copies of the value $s$, with $n = m_1 + \cdots + m_s$. An arrangement is a word of length $n$ with $m_i$ letters equal to $i$. A descent of a word is a position $j$ with $w_j > w_{j+1}$.

**Theorem P4.5.50 (arrangements of a multiset).** The number of arrangements is the multinomial coefficient $\dfrac{n!}{m_1!\, m_2! \cdots m_s!}$. For a uniform arrangement the mean number of descents is
$$\frac{n-1}{2}\Bigl(1 - \frac{\sum_i m_i(m_i-1)}{n(n-1)}\Bigr).$$

Lean: no statement in the project (not yet stated). The project proves a $q$-analogue of the multinomial count for the inversions of words in Section 5.1.2.

Label the copies of each value to make all $n$ letters different, and the arrangements become permutations, which are already counted.

*Proof.* Give the $m_i$ copies of the value $i$ the labels $1, \dots, m_i$. A word becomes a permutation of $n$ distinct labelled letters, and a labelled word becomes a word again when the labels are forgotten. Each word comes from exactly $m_1! \cdots m_s!$ labelled words, because the labels of each value can be assigned to its positions in $m_i!$ ways and the choices are independent. So $n! = (\text{number of words}) \cdot m_1! \cdots m_s!$. This also shows that a uniform labelled word, with the labels forgotten, is a uniform word, since every word has the same number of preimages.

For the descents, take a position $j$ and compare $w_j$ with $w_{j+1}$. Exchanging the two letters is a bijection of the words that turns $w_j > w_{j+1}$ into $w_j < w_{j+1}$ and fixes the words with $w_j = w_{j+1}$, so $\Pr(w_j > w_{j+1}) = \frac12\bigl(1 - \Pr(w_j = w_{j+1})\bigr)$. In a uniform labelled word the two letters in positions $j$ and $j+1$ are a uniform ordered pair of different labelled letters, so they carry the same value with probability $\frac{\sum_i m_i(m_i-1)}{n(n-1)}$, as for each $i$ there are $m_i(m_i-1)$ ordered pairs of different letters of value $i$. Summing the indicators over the $n - 1$ positions gives the mean. $\square$

**Example P4.5.51 (two pairs and a single).** The multiset $\{1, 1, 2, 2, 3\}$ has $\frac{5!}{2!\,2!\,1!} = 30$ arrangements, and the mean number of descents is $\frac42\bigl(1 - \frac{2 + 2}{20}\bigr) = \frac85$. A list of the $30$ words gives the same mean.

**Example P4.5.52 (zeros and ones).** A word of $4$ zeros and $2$ ones has $\frac{6!}{4!\,2!} = 15$ arrangements, and its descents are the places where a $1$ is followed by a $0$. The mean is $\frac52\bigl(1 - \frac{12 + 2}{30}\bigr) = \frac43$. With all letters distinct (the case $m_i = 1$) the correction vanishes and the mean is $\frac{n-1}{2}$ again.

### Proof

The three theorems of the section use three different devices, each of which has a use outside it. The recurrence that follows a statistic as one key is added is the device behind the sorting analyses that grow a sorted prefix, and it is the one device that works when the statistic has no independent coding. The covariance computation shows how little is needed for a variance: only the pairs of indicators that can depend on each other, here the neighbours. The labelling argument turns a count of words with repeated letters into a count of permutations divided by the symmetries of the labels.

### Examples

**Example P4.5.53 (a run count for a binary word).** For the arrangements of $m$ zeros and $k$ ones, the number of those with exactly $j$ descents (occurrences of $1$ followed by $0$) is $\binom mj \binom kj$. A word with $j$ descents has the form $0^{a_0}(1^{b_1}0^{a_1}) \cdots (1^{b_j}0^{a_j})\,1^{b_{j+1}}$ with $a_1, \dots, a_j \ge 1$, $b_1, \dots, b_j \ge 1$ and $a_0, b_{j+1} \ge 0$. The $a$'s are a composition of $m$ into $j + 1$ parts, of which $j$ are positive, and there are $\binom mj$ of them; similarly there are $\binom kj$ compositions of $k$ for the $b$'s. For $m = 2$ and $k = 1$ the counts for $j = 0, 1$ are $1$ and $2$, for the words $001$ and $010, 100$.

**Example P4.5.54 (the dependence of neighbours).** The indicators $X_1$ and $X_2$ of the first two positions are dependent, since $\Pr(X_1 X_2 = 1) = \frac16 \ne \frac14$, whereas $X_1$ and $X_3$ are independent. For $n = 4$ the permutations with descents at both positions $1$ and $3$ are $2\,1\,4\,3$, $3\,1\,4\,2$, $3\,2\,4\,1$, $4\,1\,3\,2$, $4\,2\,3\,1$ and $4\,3\,2\,1$, which is $6 = \frac{24}{4}$ of them, so $\Pr(X_1 X_3 = 1) = \frac14 = \frac12 \cdot \frac12$. The permutations with descents at both $1$ and $2$ are $3\,2\,1\,4$, $4\,2\,1\,3$, $4\,3\,1\,2$ and $4\,3\,2\,1$, which is $4$ of the $24$, the probability $\frac16$.

### Exercises

Exercise 1 counts runs by hand, and Exercise 2 uses the recurrence. Exercises 3 and 4 use the theorems on the variance and on the first run, and Exercises 5 and 8 extend the covariance method. Exercise 6 counts binary words by descents, and Exercise 7 applies the multiset theorem.

1. [10] Find the descents and the ascending runs of $3\,1\,4\,2\,5$, of $6\,5\,4\,3\,2\,1$ and of $1\,3\,5\,2\,4\,6$.
2. [M15] Use the recurrence to compute the counts $A(6, k)$ from the row $1, 26, 66, 26, 1$ and check that they add up to $720$.
3. [M20] Check the variance $\frac{n+1}{12}$ for $n = 5$ from the row $1, 26, 66, 26, 1$, and find a bound by Chebyshev's inequality for the probability that a permutation of $100$ keys has fewer than $40$ or more than $61$ ascending runs.
4. [M20] Find the mean length of the first run for $n = 4$, and prove that $\Pr(\Lambda_n = k) = \frac{k}{(k+1)!}$ for $1 \le k < n$.
5. [M30] A peak of $\sigma$ is a position $i$ with $2 \le i \le n - 1$ and $\sigma_{i-1} < \sigma_i > \sigma_{i+1}$. Prove that the number of peaks has the mean $\frac{n-2}{3}$ for $n \ge 3$ and the variance $\frac{2(n+1)}{45}$ for $n \ge 4$, by the method of the variance of the descents, and check $n = 4$.
6. [M20] Prove that the number of arrangements of $m$ zeros and $k$ ones with exactly $j$ descents is $\binom mj\binom kj$, and find from it the mean number of descents, as a sum, for $m = k = 3$. Compare with the theorem on multisets.
7. [M20] Find the number of arrangements and the mean number of descents for the multiset $\{1, 1, 1, 2, 2, 3, 3\}$, and the probability that a uniform arrangement of it has no descent.
8. [M25] Let $\sigma$ be extended cyclically, so that position $n$ is also compared with position $1$, and let $E = D + [\sigma_n > \sigma_1]$ be the number of cyclic descents. Find the mean of $E$ and, for $n \ge 3$, its variance.

### Lean

The project defines the Eulerian number as the number of permutations of `Fin n` with a given number of descents, proves the symmetry and the row sum, and proves that the mean number of runs is $\frac{n+1}{2}$. The recurrence is stated and not proved. The variance, the law of the first run and the count of the arrangements of a multiset by descents are not in the project, and Mathlib has no Eulerian numbers.

### Notes and history

The Eulerian numbers are named after Euler, who met them in the sums of powers. Their use for the runs of a permutation, and for the analysis of natural merging and of sorting by replacement selection, is in TAOCP Section 5.1.3, and the counts of the arrangements of a multiset are in Section 5.1.2, which the section above uses only for the number of arrangements. The text follows `SeFl13` Section 7.3 and `GKP94` Section 8.2, with own examples.
