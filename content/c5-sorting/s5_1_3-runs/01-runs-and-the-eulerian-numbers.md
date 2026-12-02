---
title: Runs and the Eulerian numbers
follows: "5.1.3"
nodes: [5.1.3-def-run, 5.1.3-thm-recurrence, 5.1.3-thm-li, 5.1.3-thm-euler, 5.1.3-thm-moments, 5.1.3-thm-egf, 5.1.3-def-infinite, 5.1.3-thm-first-run, 5.1.3-thm-asymptotic, 5.1.3-thm-multiset-mean, 5.1.3-thm-macmahon, 5.1.3-alg-runs, 5.1.3-alg-row]
sources: [Knu98]
reads_with: []
requires: [P3, C5.5.1.1, C5.5.1.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Runs and the Eulerian numbers

### Overview

A run of a sequence is a block of neighbours that rise (or stay equal) from left to right and cannot be made longer. The sequence 4 8 1 1 6 9 2 7 has the runs 4 8, then 1 1 6 9, then 2 7. A sorting method that merges runs does less work when the file has few, long runs, so the number of runs and their lengths are the data that the analysis of such methods needs.

The number of permutations of $n$ different keys with exactly $k$ descents (places where a key exceeds its right neighbour) is the Eulerian number. It satisfies a recurrence and a symmetry, and it has an exact formula as an alternating sum. All of these follow from a single identity that writes $m^n$ as a sum of binomial coefficients weighted by the Eulerian numbers. The identity is proved by counting sequences, and the rest is derived from it.

The second part asks how long the first run, the second run and the later runs are in a long random sequence. The mean length of the first run is a sum of terms $1/m!$. The mean length of the $k$-th run needs the generating function of the Eulerian numbers, and it tends to 2 very fast, with an error of order $8^{-k}$. The reason lies in the poles of a meromorphic function, and partial fractions make it precise.

The last part allows equal keys. The mean number of runs of a multiset needs only the chance that two neighbours are equal. For a multiset in which every key occurs equally often, the number of arrangements with $k$ runs equals the number with a complementary number of runs, and the proof uses the correspondence of Theorem C5.5.1.2.9.

### The ideas

Runs are awkward to count directly, because a run is a long block, but descents are local. A descent of $a_1a_2\ldots a_n$ is an index $j<n$ with $a_j>a_{j+1}$, and cutting the sequence at each descent gives the runs, so for $n\ge1$ the number of runs is the number of descents plus 1. From here on the section counts descents.

The recurrence comes from building a permutation one key at a time. Put the largest key $n$ into a permutation of $n-1$ keys, in each of the $n$ gaps. A gap at the end of a run (a descent gap, or the end of the word) keeps the number of descents, and every other gap adds one.

The recurrence fills the table but gives no formula, and for a formula one needs a second view. A sequence of $n$ numbers from $\{1,\ldots,m\}$ has a stable sorting permutation, and the sequence is determined by that permutation together with a nondecreasing list of values that is strict at the descents. Counting such lists gives a binomial coefficient that depends only on the number of descents, and summing over the permutations gives $m^n$. This identity is the source of the formula of Euler and of the generating function.

The lengths of the runs in a long random sequence lead to analysis. The series $\sum L_kz^k$ turns out to be a ratio of two entire functions, and the coefficients of such a function are governed by its poles: each pole contributes a geometric term, and the pole nearest to the origin after $z=1$ sets the speed at which $L_k$ approaches 2.

With equal keys, the mean number of runs is again a sum over neighbouring pairs, so it needs only the chance that two neighbours are equal. The symmetry of MacMahon is harder, because reversing the keys no longer works, and it pairs each arrangement with a partner through a map on the two-line form of Section 5.1.2.

### Definitions, results and proofs

Since runs are counted through descents, the definition names both, and counts permutations by descents.

**Definition C5.5.1.3.1 (run, descent and Eulerian number, TAOCP Section 5.1.3, eq. (1)).** Let $a_1a_2\ldots a_n$ be a sequence of numbers with $n\ge1$. A descent is an index $j$ with $1\le j<n$ and $a_j>a_{j+1}$. A run is a maximal block $a_i\ldots a_j$ with $a_l\le a_{l+1}$ for $i\le l<j$. The sequence is cut into runs by the descents, so it has one run more than it has descents. For $n\ge0$ and $k\ge0$ the Eulerian number $\left\langle{n\atop k}\right\rangle$ is the number of permutations of $\{1,\ldots,n\}$ with exactly $k$ descents. For $n=0$ the empty permutation has no descent, so $\left\langle{0\atop k}\right\rangle=\delta_{k0}$.

Node: 5.1.3-def-run · Lean: `TAOCP.S5_1_3.des`, `TAOCP.S5_1_3.asc`, `TAOCP.S5_1_3.eulerian`

For distinct numbers a run is a maximal increasing block. When equal numbers are allowed, as in the last part of the section, a block may stay level, and "ascending" covers both cases. The Eulerian number counts permutations with $k$ descents, hence with $k+1$ runs.

The word 4 2 5 6 1 3 has descents at $4>2$ and $6>1$, so its runs are 4, then 2 5 6, then 1 3: two descents and three runs. For a complete small case, the permutations of $\{1,2,3\}$ are 123, 132, 213, 231, 312, 321, with 0, 1, 1, 1, 1, 2 descents. So $\left\langle{3\atop0}\right\rangle=1$, $\left\langle{3\atop1}\right\rangle=4$ and $\left\langle{3\atop2}\right\rangle=1$.

Building the table of these numbers row by row needs a recurrence.

**Theorem C5.5.1.3.2 (recurrence, symmetry and sum, TAOCP Section 5.1.3, eqs. (2) to (7)).** For $n\ge1$ and every integer $k$: (a) $\left\langle{n\atop k}\right\rangle=(k+1)\left\langle{n-1\atop k}\right\rangle+(n-k)\left\langle{n-1\atop k-1}\right\rangle$. (b) $\left\langle{n\atop k}\right\rangle=\left\langle{n\atop n-1-k}\right\rangle$. (c) $\sum_k\left\langle{n\atop k}\right\rangle=n!$, $\left\langle{n\atop0}\right\rangle=1$ and $\left\langle{n\atop n-1}\right\rangle=1$, $\left\langle{n\atop n}\right\rangle=0$.

Node: 5.1.3-thm-recurrence · Lean: `TAOCP.S5_1_3.eulerianRecurrence` (stated only), `TAOCP.S5_1_3.eulerian_symm`, `TAOCP.S5_1_3.sum_eulerian`

Part (a) builds each row from the one above, with the weight $k+1$ on the entry above and the weight $n-k$ on the entry above and to the left. This is how Table 1 is made.

*Proof.* The idea for (a) is to remove the largest key. Take a permutation of $\{1,\ldots,n-1\}$ with $d$ descents and insert $n$ into one of the $n$ gaps (before the first key, between two keys, after the last key). Insertion into a descent gap $a_j>a_{j+1}$ gives $a_j<n>a_{j+1}$: the descent at $j$ is replaced by one descent, so the count stays $d$. Insertion after the last key adds no descent, so the count stays $d$. Insertion before the first key adds the descent $n>a_1$. Insertion into an ascent gap $a_j<a_{j+1}$ gives $a_j<n>a_{j+1}$, which adds one descent. So the number of gaps that keep the count is $d+1$, and the number that raise it is $n-(d+1)$. Every permutation of $\{1,\ldots,n\}$ arises exactly once, by deleting $n$. A permutation with $k$ descents comes from a permutation with $k$ descents by one of $k+1$ gaps, or from a permutation with $k-1$ descents by one of $n-k$ gaps. This is (a).

(b) The map $a_i\mapsto n+1-a_i$ is a bijection of the permutations and turns a descent at $j$ into an ascent at $j$. A permutation has $n-1$ places that are a descent or an ascent, so a permutation with $k$ descents goes to one with $n-1-k$ descents.

(c) Every permutation has some number of descents between 0 and $n-1$, so the numbers sum to $n!$. The identity permutation is the only one with no descent, and by (b) the reversed identity is the only one with $n-1$ descents. $\square$

Row 3 of Table 1 is 1, 4, 1, and part (a) gives row 4: $k=0$ gives $1\cdot1=1$, $k=1$ gives $2\cdot4+3\cdot1=11$, $k=2$ gives $3\cdot1+2\cdot4=11$ and $k=3$ gives $0+1\cdot1=1$. The sum $1+11+11+1=24=4!$ is the check of (c). To see the insertion argument at work, put 5 into each of the five gaps of 1 4 2 3, which has one descent: 5 1 4 2 3, 1 5 4 2 3, 1 4 5 2 3, 1 4 2 5 3, 1 4 2 3 5 have 2, 2, 1, 2, 1 descents. So two gaps keep the count (the gap of the descent $4>2$ and the end), and three raise it to 2, as $d+1=2$ and $n-(d+1)=3$ predict.

#### Table 1: the Eulerian numbers

Table 1 is the output of Algorithm C5.5.1.3.13 (given at the end of the section), checked against a brute-force count of the permutations with $k$ descents for $n\le7$. Each row sums to $n!$ and is symmetric (Theorem C5.5.1.3.2). The same program checked Theorem C5.5.1.3.3 for $n\le7$ and $m\le6$ and Theorem C5.5.1.3.4(b) for $n\le8$.

| $n$ | $k=0$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | $n!$ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 |  |  |  |  |  |  |  |  | 1 |
| 2 | 1 | 1 |  |  |  |  |  |  |  | 2 |
| 3 | 1 | 4 | 1 |  |  |  |  |  |  | 6 |
| 4 | 1 | 11 | 11 | 1 |  |  |  |  |  | 24 |
| 5 | 1 | 26 | 66 | 26 | 1 |  |  |  |  | 120 |
| 6 | 1 | 57 | 302 | 302 | 57 | 1 |  |  |  | 720 |
| 7 | 1 | 120 | 1191 | 2416 | 1191 | 120 | 1 |  |  | 5040 |
| 8 | 1 | 247 | 4293 | 15619 | 15619 | 4293 | 247 | 1 |  | 40320 |
| 9 | 1 | 502 | 14608 | 88234 | 156190 | 88234 | 14608 | 502 | 1 | 362880 |

The central identity connects the Eulerian numbers to powers.

**Theorem C5.5.1.3.3 (identity of Li Shan-Lan, TAOCP Section 5.1.3, eq. (8)).** For integers $n\ge1$ and $m\ge0$, $\displaystyle\sum_k\left\langle{n\atop k}\right\rangle\binom{m+k}{n}=m^n$.

Node: 5.1.3-thm-li · Lean: not yet stated

The right side counts the sequences $a_1\ldots a_n$ with each $a_i\in\{1,\ldots,m\}$. The proof sorts each sequence and counts the sequences that give each sorting pattern.

*Proof.* The idea is that a sequence is the same as its stable sorting permutation together with its sorted values. For a sequence $a$ let $\iota=\iota_1\ldots\iota_n$ be the permutation of positions found by a stable sort: $\iota_j$ is the position of the $j$-th smallest entry, and equal entries keep their order of position. Write $b_j=a_{\iota_j}$. Then $b_1\le\cdots\le b_n$, and if $\iota_j>\iota_{j+1}$ then $b_j<b_{j+1}$, because equal entries are in order of position. Conversely, every pair $(\iota,b)$ with $b$ nondecreasing and strict at the descents of $\iota$ comes from exactly one sequence $a$ (put $a_{\iota_j}=b_j$), and the stable sort of this $a$ is $\iota$: two equal entries $b_j=b_{j+1}$ occur only where $\iota_j<\iota_{j+1}$. So the sequences correspond to the pairs.

Fix $\iota$ with $d$ descents. Let $c_j=b_j-s_j$, where $s_j$ is the number of descents of $\iota$ among the first $j-1$ places. Then $1\le c_1\le c_2\le\cdots\le c_n\le m-d$, and $c$ is any nondecreasing sequence in $\{1,\ldots,m-d\}$: the strict steps of $b$ become weak steps of $c$ and the weak steps stay weak. The number of nondecreasing sequences of length $n$ in a set of $r$ elements is $\binom{r+n-1}{n}$, so there are $\binom{m-d+n-1}{n}$ such $b$ (the value is 0 if $m-d\le0$, since then $0\le m-d+n-1<n$).

Summing over the permutations, $m^n=\sum_d\left\langle{n\atop d}\right\rangle\binom{m+n-1-d}{n}$. By Theorem C5.5.1.3.2(b) replace $d$ by $n-1-k$: $\left\langle{n\atop d}\right\rangle=\left\langle{n\atop k}\right\rangle$ and $m+n-1-d=m+k$. $\square$

For $n=3$ and $m=4$ the identity reads $\binom43+4\binom53+\binom63=4+40+20=64=4^3$. A finer check follows the proof itself. For $n=4$ and $m=3$ the 81 sequences split by the number $d$ of descents of their stable sorting permutation as $\left\langle{4\atop d}\right\rangle\binom{6-d}{4}$, which is $1\cdot15$, $11\cdot5$, $11\cdot1$ and $1\cdot0$ for $d=0,1,2,3$. The sum is $15+55+11=81$, and a direct count of the 81 sequences by program gives 15, 55 and 11. The permutation 2 4 1 3 has one descent, and exactly $\binom{5}{4}=5$ of the 81 sequences sort to it.

Two consequences follow at once: a polynomial identity, and the formula of Euler.

**Theorem C5.5.1.3.4 (powers and the formula of Euler, TAOCP Section 5.1.3, eqs. (11) and (13)).** For $n\ge1$: (a) $x^n=\sum_{k=0}^{n-1}\left\langle{n\atop k}\right\rangle\binom{x+k}{n}$ as polynomials in $x$. (b) For $0\le k\le n-1$, $\displaystyle\left\langle{n\atop k}\right\rangle=\sum_{j=0}^{k}(-1)^j\binom{n+1}{j}(k+1-j)^n$.

Node: 5.1.3-thm-euler · Lean: not yet stated

Part (a) writes the power $x^n$ in the basis of the polynomials $\binom{x+k}{n}$, and the Eulerian numbers are the coordinates. Part (b) solves for these coordinates with a generating function in $m$.

*Proof.* (a) Both sides are polynomials in $x$ of degree $n$. By Theorem C5.5.1.3.3 they agree at $x=0,1,2,\ldots$, which are infinitely many points.

(b) The idea is to sum (a) over $m$ against $t^m$. By (a) at $x=m$, $\sum_{m\ge0}m^nt^m=\sum_k\left\langle{n\atop k}\right\rangle\sum_{m\ge0}\binom{m+k}{n}t^m$, as power series in $t$. For $k\le n-1$ the terms with $m+k<n$ vanish, and $\sum_{m\ge0}\binom{m+k}{n}t^m=t^{-k}\sum_{s\ge0}\binom sn t^s=t^{n-k}/(1-t)^{n+1}$. So $(1-t)^{n+1}\sum_{m\ge0}m^nt^m=\sum_k\left\langle{n\atop k}\right\rangle t^{n-k}$. The left side has the coefficient of $t^{r}$ equal to $\sum_j(-1)^j\binom{n+1}{j}(r-j)^n$. Take $r=k+1$ and use $\left\langle{n\atop n-1-k}\right\rangle=\left\langle{n\atop k}\right\rangle$. The term with $j=k+1$ is $0^n=0$, so the sum stops at $j=k$. $\square$

For $n=4$ and $k=1$, (b) gives $2^4-5\cdot1^4=11$. For $n=5$ and $k=2$ it gives $3^5-6\cdot2^5+15\cdot1^5=243-192+15=66$, both entries of Table 1. For (a), take $n=3$: $x^3=\binom x3+4\binom{x+1}3+\binom{x+2}3$, and at $x=2$ the right side is $0+4\cdot1+4=8$.

The Eulerian numbers are not needed to find the mean and variance of the number of runs, because pairs of neighbours are enough.

**Theorem C5.5.1.3.5 (mean and variance of the number of runs, TAOCP Section 5.1.3, eqs. (14) and (15)).** Let $R$ be the number of runs of a random permutation of $\{1,\ldots,n\}$, all $n!$ permutations equally likely. Then the mean of $R$ is $(n+1)/2$ for $n\ge1$, and the variance of $R$ is $(n+1)/12$ for $n\ge2$.

Node: 5.1.3-thm-moments · Lean: `TAOCP.S5_1_3.two_mul_sum_runs`

The number of runs is $1+\sum_{j=1}^{n-1}I_j$, where $I_j=1$ if $a_j>a_{j+1}$ and $I_j=0$ otherwise. The mean and the variance need only the chance that one pair, or two overlapping pairs, stand in a given order.

*Proof.* The relative order of any set of positions is uniform over all orders. So $P(I_j=1)=1/2$, and the mean of $R$ is $1+(n-1)/2=(n+1)/2$. The variance of $R$ is the variance of $\sum I_j$. Each $I_j$ has variance $1/4$. For $|j-l|\ge2$ the pairs of positions are disjoint, so $I_j$ and $I_l$ are independent and have covariance 0. For neighbours, $P(I_j=I_{j+1}=1)=P(a_j>a_{j+1}>a_{j+2})=1/6$, so the covariance is $1/6-1/4=-1/12$. There are $n-2$ pairs of neighbours, each counted twice in the variance, so the variance is $(n-1)/4-2(n-2)/12=(n+1)/12$. $\square$

For $n=4$ Table 1 gives the counts 1, 11, 11, 1 for 0, 1, 2, 3 descents. The mean number of descents is $(0+11+22+3)/24=3/2$, so the mean number of runs is $5/2=(4+1)/2$. The mean of the squares of the descent numbers is $(11+44+9)/24=8/3$, so the variance is $8/3-9/4=5/12=(4+1)/12$. The smallest case is $n=2$: the permutations 12 and 21 have 1 and 2 runs, with mean $3/2$ and variance $1/4=3/12$.

The Eulerian numbers also have a closed generating function.

**Theorem C5.5.1.3.6 (generating function of the Eulerian numbers, TAOCP Section 5.1.3, eqs. (19) and (20)).** As a power series in $x$ whose coefficients are polynomials in $z$,
$$\sum_{n\ge0}\sum_k\left\langle{n\atop k}\right\rangle z^k\frac{x^n}{n!}=\frac{1-z}{e^{(z-1)x}-z}.$$

Node: 5.1.3-thm-egf · Lean: not yet stated

The identity of Li Shan-Lan, summed over $m$ with the weights $t^me^{mx}$, turns the sum over $m$ into a geometric series.

*Proof.* The idea is to sum the proof of Theorem C5.5.1.3.4(b) over $n$, and then to change variables. Put $A_n(t)=\sum_k\left\langle{n\atop k}\right\rangle t^{n-k}$. The proof of Theorem C5.5.1.3.4(b) shows $A_n(t)=(1-t)^{n+1}\sum_{m\ge0}m^nt^m$ for $n\ge1$, and the same holds for $n=0$ with $0^0=1$ and $A_0=1$.

Sum over $n$ with the weight $x^n/(n!(1-t)^{n+1})$ and sum over $m$ first: $\sum_n A_n(t)\frac{x^n}{n!(1-t)^{n+1}}=\sum_{m\ge0}t^m\sum_n\frac{(mx)^n}{n!}=\sum_{m\ge0}t^me^{mx}=\frac1{1-te^x}$. Replace $x$ by $(1-t)y$: $\sum_nA_n(t)y^n/n!=(1-t)/(1-te^{(1-t)y})$. Both sides have, for each $n$, a rational function of $t$ as the coefficient of $y^n$, so this is an identity of rational functions in $t$.

It remains to pass from $A_n(t)$, which marks a permutation with $k$ descents by $t^{n-k}$, to the polynomial that marks it by $z^k$. Let $E_n(z)=\sum_k\left\langle{n\atop k}\right\rangle z^k$. Then $A_n(t)=t^nE_n(1/t)$. Put $t=1/z$ and $y=zx$: $\sum_nE_n(z)\,x^n/n!=(1-1/z)/(1-z^{-1}e^{(1-1/z)zx})=(z-1)/(z-e^{(z-1)x})$, which is the claim. $\square$

To see the formula give a coefficient, find the coefficient of $x^2/2!$ in $(1-z)/(e^{(z-1)x}-z)$. Put $w=z-1$. Then $e^{wx}-z=-w+wx+w^2x^2/2+w^3x^3/6+\cdots$, so the quotient is $-w/(w(x-1)+w^2x^2/2+\cdots)=1/(1-x-wx^2/2-w^2x^3/6-\cdots)$. The coefficient of $x^2$ is $1+w/2=(1+z)/2$. Multiplying by $2!$ gives $1+z$, which is $E_2(z)$ (row 2 of Table 1). At $z=1$ the quotient is the limit $w\to0$ of $1/(1-x-\cdots)$, which is $1/(1-x)$. The coefficient of $x^n/n!$ is then $n!$, and this is Theorem C5.5.1.3.2(c).

#### The length of a run: the exact step

The first run of a random sequence has length at least $m$ exactly when its first $m$ keys increase, and this gives its mean length as a sum. For the later runs, counting the runs among the first $m$ keys gives an exact formula, and Theorem C5.5.1.3.6 turns it into a generating function. How fast the mean lengths approach 2 is a question about that function, and it needs complex analysis.

**Definition C5.5.1.3.7 (random infinite sequence, TAOCP Section 5.1.3).** A random infinite sequence of distinct numbers is a sequence $a_1,a_2,\ldots$ in which, for every $n$, each of the $n!$ relative orders of $a_1,\ldots,a_n$ has probability $1/n!$. Let $T_k$ be the total length of the first $k$ runs, with $T_0=0$, and let $L_k=E(T_k-T_{k-1})$ be the mean length of the $k$-th run.

Node: 5.1.3-def-infinite · Lean: not yet stated

Such a sequence can be made by drawing independent uniform numbers in $[0,1]$. The runs of the first $n$ terms are the runs of a random permutation of $n$ keys, so the results for permutations carry over. In this model the chance that $a_1>a_2$ is $1/2$ and the chance that $a_1<a_2<a_3$ is $1/6$, whatever the distribution of the single terms, as long as it has no atoms.

For instance, the first four terms 0.31, 0.77, 0.12, 0.53 have the relative order 2 4 1 3. The first run is 0.31 0.77, so $T_1=2$, and the second run starts with 0.12 0.53, so $T_2\ge4$. It ends at the fourth term exactly when $a_5<a_4$, and then $T_2=4$.

**Theorem C5.5.1.3.8 (the mean length of the $k$-th run, TAOCP Section 5.1.3, eqs. (21) to (25)).** In a random infinite sequence: (a) the first run has length at least $m$ with probability $1/m!$, and in a random permutation of $n$ keys its mean length is $\sum_{m=1}^n1/m!$; in the infinite sequence the mean is $e-1$. (b) For $k\ge1$, $L_k=\sum_{m\ge1}\left\langle{m\atop k-1}\right\rangle/m!$. (c) $\sum_{k\ge1}L_kz^k=\dfrac{z(1-z)}{e^{z-1}-z}-z$.

Node: 5.1.3-thm-first-run · Lean: not yet stated

Part (b) sums over the length of the sequence, not over the length of the run, which is why it is exact and has only positive terms, each a probability. Part (c) is the generating function of those sums.

*Proof.* (a) The first run has length at least $m$ if and only if $a_1<\cdots<a_m$, which has probability $1/m!$. For a nonnegative integer variable the mean is the sum of $P(\text{length}\ge m)$ over $m\ge1$. For $n$ keys the sum stops at $m=n$. For the infinite sequence the sum is $\sum_{m\ge1}1/m!=e-1$.

(b) $T_k\ge m$ if and only if the first $m$ terms have at most $k$ runs, that is at most $k-1$ descents. Its probability is $q_{km}=\sum_{j<k}\left\langle{m\atop j}\right\rangle/m!$. So $E(T_k)=\sum_{m\ge1}q_{km}$. Subtract the same formula for $k-1$ (with $q_{0m}=0$): $L_k=\sum_{m\ge1}\left\langle{m\atop k-1}\right\rangle/m!$.

(c) By (b) the sum $\sum_{k\ge1}L_kz^{k-1}$ is $\sum_{m\ge1}E_m(z)/m!$, where $E_m(z)=\sum_j\left\langle{m\atop j}\right\rangle z^j$. By Theorem C5.5.1.3.6 at $x=1$ the sum over all $m\ge0$ is $(1-z)/(e^{z-1}-z)$, and the term $m=0$ is 1. Multiply by $z$. $\square$

The first value is $L_1=\sum_{m\ge1}1/m!=e-1\approx1.71828$, since $\left\langle{m\atop0}\right\rangle=1$. The second shows how the exact formula can be summed in closed form. By Table 1 the entry in the column $k=1$ of row $m$ is $2^m-m-1$ (with the value 0 for $m=1$), so $L_2=\sum_{m\ge1}(2^m-m-1)/m!$. Over $m\ge1$ the sums $\sum2^m/m!$, $\sum m/m!$ and $\sum1/m!$ are $e^2-1$, $e$ and $e-1$, so $L_2=(e^2-1)-e-(e-1)=e^2-2e\approx1.95249$, and Table 2 agrees.

#### Table 2: the exact values and the asymptotic series

The program computes $L_n=\sum_{m\ge1}\left\langle{m\atop n-1}\right\rangle/m!$ with exact fractions, for $m$ up to 89 (the neglected tail is below $10^{-40}$, since $\left\langle{m\atop n-1}\right\rangle\le n^m$ and $n\le12$), and rounds to 10 decimals. The other columns come from Theorem C5.5.1.3.9.

| $n$ | $L_n$ | one pair of roots | four pairs of roots |
|---|---|---|---|
| 1 | 1.7182818285 | 2.0947283215 | 2.1611027517 |
| 2 | 1.9524924420 | 1.9783055572 | 1.9628938469 |
| 3 | 1.9957913691 | 1.9964923626 | 1.9958451425 |
| 4 | 2.0000388505 | 2.0000003889 | 2.0000354237 |
| 5 | 2.0000575786 | 2.0000538228 | 2.0000575248 |
| 6 | 2.0000050728 | 2.0000050926 | 2.0000050746 |
| 7 | 1.9999996401 | 1.9999996571 | 1.9999996402 |
| 8 | 1.9999998889 | 1.9999998894 | 1.9999998889 |
| 9 | 1.9999999948 | 1.9999999948 | 1.9999999948 |
| 10 | 2.0000000012 | 2.0000000012 | 2.0000000012 |
| 11 | 2.0000000002 | 2.0000000002 | 2.0000000002 |
| 12 | 2.0000000000 | 2.0000000000 | 2.0000000000 |

The values are not monotonic: $L_4$, $L_5$ and $L_6$ are above 2, $L_7$, $L_8$ and $L_9$ are below 2, and $L_{10}$ and $L_{11}$ are above 2. The column for one pair of roots agrees with the exact value to 10 decimals from $n=9$ on.

#### The length of a run: the asymptotic step

By Theorem C5.5.1.3.8(c) the series $L(z)=\sum L_kz^k$ is a quotient of two entire functions, so it is meromorphic, and its poles are the zeros of $e^{z-1}-z$ that the numerator does not cancel. The zero at $z=1$ gives the constant 2. The other zeros come in conjugate pairs $z_k,\bar z_k$ and give the oscillating terms. The argument has two parts: the poles with their residues, and then a bound on what is left, from the radius of convergence.

**Theorem C5.5.1.3.9 (the asymptotic series for $L_n$, TAOCP Section 5.1.3, eqs. (27) to (30)).** The equation $e^{z-1}=z$ has the root $z=1$ and the roots $z_1,\bar z_1,z_2,\bar z_2,\ldots$ with $r_1<r_2<\cdots$ for $r_k=|z_k|$, all simple except $z=1$ which is double. Write $z_k=r_ke^{i\theta_k}$. Then for every $M\ge0$ and $n\ge1$, $L_n=2+2\sum_{k=1}^Mr_k^{-n}\cos n\theta_k+O(r_{M+1}^{-n})$ as $n\to\infty$.

Node: 5.1.3-thm-asymptotic · Lean: not yet stated

Table 3 below gives the first four pairs of roots. The main term of $L_n-2$ is $2r_1^{-n}\cos n\theta_1$ with $r_1\approx8.0756$, so the error shrinks by a factor of about 8 at each step, and its sign changes in a pattern set by the angle $\theta_1\approx1.1783$ radians. The roots are simple, as the proof shows. That these are all the roots, with distinct moduli, was checked by computer and by plotting the curves $e^{x-1}\cos y=x$, $e^{x-1}\sin y=y$ for $z=x+iy$, but it is not proved here.

*Proof.* The idea is to subtract the principal part at each pole and to bound the remainder by the distance to the next pole. The residues come first. Bringing the two terms of Theorem C5.5.1.3.8(c) over a common denominator gives $L(z)=z(1-e^{z-1})/(e^{z-1}-z)$. Put $w=z-1$. At $z=1$ the denominator is $e^w-1-w=w^2/2+w^3/6+\cdots$ and the numerator $z(1-e^{z-1})=-(1+w)(w+w^2/2+\cdots)$, so $L(z)\sim-2/w$: a simple pole with the principal part $-2/(z-1)$. At a root $z_k\ne1$ the denominator has the derivative $e^{z_k-1}-1=z_k-1\ne0$ and the numerator is $z_k(1-z_k)$, so $L(z)\sim-z_k/(z-z_k)$. The functions $2z/(1-z)$ and $z/(z_k-z)$ have the same principal parts, and their coefficients of $z^n$ for $n\ge1$ are $2$ and $z_k^{-n}$. The conjugate root gives $\bar z_k^{-n}$, and $z_k^{-n}+\bar z_k^{-n}=2r_k^{-n}\cos n\theta_k$.

What is left after the principal parts is bounded by the next pole. Let $R_M(z)=L(z)-2z/(1-z)-\sum_{k\le M}\bigl(z/(z_k-z)+z/(\bar z_k-z)\bigr)$. It has no pole in $|z|<r_{M+1}$, so it is analytic in a disk of radius $r_{M+1}$ and its Taylor coefficients are $O(\rho^{-n})$ for every $\rho<r_{M+1}$. Apply the same to $R_{M+1}$, which is analytic in $|z|<r_{M+2}$ with $r_{M+2}>r_{M+1}$: the coefficients of $R_M$ differ from those of $R_{M+1}$ by the two terms $2r_{M+1}^{-n}\cos n\theta_{M+1}$, so they are $O(r_{M+1}^{-n})$. $\square$

For $n=6$ and $M=1$: $r_1^{-6}\approx3.6\times10^{-6}$ and $\cos6\theta_1\approx0.706$, so $2r_1^{-6}\cos6\theta_1\approx5.1\times10^{-6}$, which matches the entry 2.0000050926 of Table 2. The case $n=4$ shows why one pair of roots is not always enough. Here the angle $4\theta_1=4.7132$ is near $3\pi/2=4.7124$, so $\cos4\theta_1\approx0$ and the first pair gives almost exactly 2, namely 2.0000003889. The gap $L_4-2.0000003889\approx3.85\times10^{-5}$ comes from the other pairs: the second pair gives $2.4\times10^{-5}$, and the pairs 2 to 4 together give $3.5\times10^{-5}$.

Table 3 lists the first four pairs of roots, found by Newton's method on $e^{z-1}-z$ from starting points near $3+i\,y$ for $y=7.5,13.9,20.2,26.5$. The imaginary parts differ by 6.42, 6.34 and 6.32, which is close to $2\pi$.

| $k$ | $z_k$ | $r_k$ | $\theta_k$ |
|---|---|---|---|
| 1 | 3.088843 + 7.461489 i | 8.075566 | 1.178304 |
| 2 | 3.664068 + 13.879056 i | 14.354567 | 1.312685 |
| 3 | 4.026297 + 20.223835 i | 20.620732 | 1.374279 |
| 4 | 4.291678 + 26.543239 i | 26.887953 | 1.410497 |

#### Runs of a multiset: the mean number of runs

For a multiset the number of runs is again one more than the number of descents, where a descent is now a strict inequality. The mean number of descents is a sum over neighbouring pairs and needs the chance that a pair is equal. A symmetry of the pair then gives the chance of a descent from the chance of inequality.

**Theorem C5.5.1.3.10 (mean number of runs of a multiset, TAOCP Section 5.1.3, eq. (34)).** Let the multiset $M$ have $n_j$ copies of the key $x_j$ for $j=1,\ldots,m$, with $x_1<\cdots<x_m$, and let $n=\sum n_j\ge2$ and $S=\sum n_j^2$. Over all $n!/\prod n_j!$ arrangements of $M$, the mean number of runs is $1+\dfrac{n^2-S}{2n}$.

Node: 5.1.3-thm-multiset-mean · Lean: not yet stated

For a set ($n_j=1$) the formula gives $1+(n^2-n)/(2n)=(n+1)/2$, which is Theorem C5.5.1.3.5.

*Proof.* The idea is to make the keys distinct, so that a random order of objects gives a random arrangement. Fix a place $i$ with $1\le i<n$. Label the $n$ entries of the multiset as $n$ different objects. A uniform random order of the objects gives a uniform random arrangement, since every arrangement comes from $\prod n_j!$ orders. The objects at places $i$ and $i+1$ are an ordered pair of different objects, in $n(n-1)$ equally likely ways, and $n_j(n_j-1)$ of them are two copies of $x_j$. So the pair is equal to $x_j$ twice in a fraction $n_j(n_j-1)/(n(n-1))$ of the arrangements. So the fraction of arrangements with $a_i=a_{i+1}$ is $(S-n)/(n(n-1))$. The swap of the entries at the two places is a bijection of the arrangements with $a_i\ne a_{i+1}$, and it turns an ascent into a descent. So the fraction with $a_i>a_{i+1}$ is half the rest, $\frac12\bigl(1-\frac{S-n}{n(n-1)}\bigr)$. Summing over the $n-1$ places gives the mean number of descents $\frac{n-1}2-\frac{S-n}{2n}=\frac{n^2-S}{2n}$. Add 1 for the runs. $\square$

For $\{1,1,2,2,2,3\}$, $n=6$ and $S=4+9+1=14$, so the mean is $1+22/12=17/6$. Table 4 lists the 60 arrangements by the number of runs: $1\cdot1+17\cdot2+33\cdot3+9\cdot4=170$, and $170/60=17/6$. For $\{1,1,1,2,2\}$ one has $n=5$, $S=9+4=13$ and the mean $1+12/10=11/5$; the ten arrangements have 1, 2 or 3 runs with counts 1, 6, 3, and $(1+12+9)/10=11/5$.

When all multiplicities are equal, the counts of runs are symmetric.

**Theorem C5.5.1.3.11 (symmetry of MacMahon, TAOCP Section 5.1.3, eqs. (32) and (33)).** Let $M$ have $p$ copies of each of $m$ keys $1,\ldots,m$. For $0\le k\le(m-1)p$, the number of arrangements of $M$ with $k+1$ runs equals the number with $(m-1)p-k+1$ runs.

Node: 5.1.3-thm-macmahon · Lean: not yet stated

For $p=1$ this is the symmetry of the Eulerian numbers. For $p>1$ no plain reversal gives it. The proof goes through the two-line form: the number of runs of the arrangement $\omega$ is 1 plus the number of columns with top key larger than bottom key in the arrangement $\pi$ with $\pi'=\omega$, and a map on the groups of $\pi$ turns $k$ such columns into $(m-1)p-k$.

*Proof.* By Theorem C5.5.1.2.9 the map $\pi\mapsto\pi'$ is a bijection of the arrangements of $M$. The descents of $\omega=\pi'$ are the adjacent pairs $y\,x$ with $y>x$. By part (b) of that theorem, summed over $x<y$, the number of descents of $\omega$ is the number of columns of the two-line form of $\pi$ with the top key larger than the bottom key. It remains to find a bijection of the arrangements $\pi$ that changes this number $k$ to $(m-1)p-k$.

The groups of $\pi$ are $G_1,\ldots,G_m$, each a word of length $p$. For a word $G$ let $\overline G$ be the word with each key $x$ replaced by $m+1-x$. Let $\pi^*$ have the groups $G^*_1=\overline{G_1}$ and $G^*_j=\overline{G_{m+2-j}}$ for $2\le j\le m$. It is again an arrangement of $M$, since $\overline{\phantom G}$ maps the $p$ copies of $x$ to $p$ copies of $m+1-x$ and the groups are permuted. Applying the map twice gives $G^{**}_j=\overline{G^*_{m+2-j}}=\overline{\overline{G_j}}=G_j$ for $j\ge2$, and the same for $j=1$, so the map is an involution and so a bijection.

Count the columns with top larger than bottom. In group 1 no bottom key is smaller than 1, and the same holds for $G^*_1$. For $j\ge2$ the group $G^*_j$ comes from $G_y$ with $y=m+2-j$, and a bottom key $x'=m+1-x$ of $G^*_j$ is smaller than $j=m+2-y$ if and only if $m+1-x<m+2-y$, that is $x\ge y$. So the number of such columns of $G^*_j$ is $p$ minus the number of columns of $G_y$ with $x<y$. As $j$ runs over $2,\ldots,m$ the index $y$ runs over $2,\ldots,m$, so the total is $(m-1)p-k$. $\square$

Take $M=\{1,1,2,2,3,3\}$, so $m=3$, $p=2$ and $(m-1)p=4$. Table 4 lists 1, 20, 48, 20, 1 arrangements with 1, 2, 3, 4, 5 runs. The run counts $k+1$ and $5-k$ pair as $(1,5)$, $(2,4)$ and $(3,3)$, and the counts agree: 1 and 1, 20 and 20.

To follow the map on a single arrangement, take $\omega=3\,1\,2\,3\,2\,1$, with the descents $3>1$, $3>2$, $2>1$, so 4 runs and $k=3$. The inverse of the map of Theorem C5.5.1.2.9 gives $\pi=3\,2\,3\,1\,1\,2$. The groups are $G_1=32$, $G_2=31$, $G_3=12$. The columns with a smaller bottom key are $(2,1)$, $(3,1)$, $(3,2)$, so $k=3$. The new groups are $G^*_1=\overline{32}=12$, $G^*_2=\overline{G_3}=\overline{12}=32$, $G^*_3=\overline{G_2}=\overline{31}=13$, so $\pi^*=1\,2\,3\,2\,1\,3$. Its canonical cycles (Algorithm C5.5.1.2.18) are $(1)$, $(2\,3\,1)$, $(2)$, $(3)$, so $\omega^*=1\,2\,3\,1\,2\,3$ with one descent, that is 2 runs, and $(m-1)p-k+1=4-3+1=2$.

### Algorithms and programs

The first algorithm finds the runs of a file in one pass.

**Algorithm C5.5.1.3.12 (the run lengths of a file by one pass, added by C5).** Input: a sequence $a[1..n]$ of keys with $n\ge1$. Output: the list of the lengths of the runs, left to right.

Node: 5.1.3-alg-runs · Lean: not yet stated

The program keeps the length of the open run. When the next key is smaller than the last key, it closes the run and starts a new one of length 1.

```text
procedure RunLengths(a, n):
    lengths <- empty list
    len <- 1
    for i <- 2 to n:
        if a[i-1] > a[i]:
            append len to lengths;  len <- 1
        else:
            len <- len + 1
    append len to lengths
    return lengths
```

Let $a=5\,2\,2\,8\,3\,9\,9\,1$, $n=8$, a file with equal keys. Start with $len=1$. At $i=2$, $5>2$, so the run closes: lengths $=[1]$, $len=1$. At $i=3$, $2>2$ is false, $len=2$. At $i=4$, $2>8$ is false, $len=3$. At $i=5$, $8>3$, lengths $=[1,3]$, $len=1$. At $i=6$, $3>9$ is false, $len=2$. At $i=7$, $9>9$ is false, $len=3$. At $i=8$, $9>1$, lengths $=[1,3,3]$, $len=1$. After the loop the last run is appended: lengths $=[1,3,3,1]$. The runs are $5\,|\,2\,2\,8\,|\,3\,9\,9\,|\,1$ and the sum of the lengths is $8=n$.

The invariant is that at the start of the pass for $i$, the list holds the lengths of all runs of $a[1..i-1]$ except the last, and $len$ is the length of the last run of $a[1..i-1]$. The pass for $i$ either extends that run (no descent at $i-1$) or closes it and opens a new one (a descent). After the loop the last run of $a[1..n]$ is still open, and the final append closes it. The cost is $n-1$ comparisons, at most $n$ appends and a time $O(n)$. The number of lengths is one more than the number of descents, so it has the mean $(n+1)/2$ for a random permutation (Theorem C5.5.1.3.5).

The second algorithm computes a row of Table 1.

**Algorithm C5.5.1.3.13 (a row of the Eulerian table by the recurrence, added by C5).** Input: an integer $N\ge1$. Output: the row $\left\langle{N\atop0}\right\rangle,\ldots,\left\langle{N\atop N-1}\right\rangle$.

Node: 5.1.3-alg-row · Lean: not yet stated

Row $n$ is made from row $n-1$ by Theorem C5.5.1.3.2(a), with one array that is replaced at each pass.

```text
procedure EulerianRow(N):
    row <- [1]                         # row n = 1
    for n <- 2 to N:
        new <- array of n zeros
        for k <- 0 to n-1:
            up   <- row[k]   if k <= n-2 else 0
            left <- row[k-1] if k >= 1   else 0
            new[k] <- (k+1) * up + (n-k) * left
        row <- new
    return row
```

Let $N=5$. Row 1 is $[1]$. For $n=2$, $k=0$ gives $1\cdot1+0=1$ and $k=1$ gives $2\cdot0+1\cdot1=1$, so $[1,1]$. For $n=3$ the row is $[1\cdot1,\;2\cdot1+2\cdot1,\;0+1\cdot1]=[1,4,1]$. For $n=4$ it is $[1,\;2\cdot4+3\cdot1,\;3\cdot1+2\cdot4,\;1]=[1,11,11,1]$. For $n=5$ it is $[1,\;2\cdot11+4\cdot1,\;3\cdot11+3\cdot11,\;4\cdot1+2\cdot11,\;1]=[1,26,66,26,1]$. The sum $1+26+66+26+1=120=5!$.

The invariant is that after the pass for $n$ the array $row$ is row $n$ of Table 1. The pass applies Theorem C5.5.1.3.2(a) to every $k$ with the conventions $\left\langle{n-1\atop n-1}\right\rangle=0$ and $\left\langle{n-1\atop-1}\right\rangle=0$. The pass for $n$ takes $n$ steps of two multiplications and one addition, so the total is $N(N+1)/2-1$ steps and $N(N+1)-2$ multiplications. The entries grow like $n!$, so the numbers have about $n\log_{10}(n/e)$ digits and a fixed word size is too small beyond $n=20$.

#### Table 4: runs of three multisets

The program lists every arrangement of each multiset, counts its runs, and counts the arrangements with each number of runs. The last column is the mean of Theorem C5.5.1.3.10.

| Multiset | Arrangements | Runs: 1 | 2 | 3 | 4 | 5 | Mean |
|---|---|---|---|---|---|---|---|
| $\{1,1,2,2,3,3\}$ | 90 | 1 | 20 | 48 | 20 | 1 | 3 |
| $\{1,1,2,2,2,3\}$ | 60 | 1 | 17 | 33 | 9 | 0 | 17/6 |
| $\{1,1,1,2,2\}$ | 10 | 1 | 6 | 3 | 0 | 0 | 11/5 |

The first row is symmetric around 3 runs, as Theorem C5.5.1.3.11 says. The other two have unequal multiplicities, and their counts are not symmetric.

### The exercises

Exercises 1 to 5 are about the Eulerian numbers themselves: the alternating-sum formula, its variants and congruences. Exercise 7 asks whether the number of runs is asymptotically normal, exercises 8 to 11 study the lengths of the first runs of a long sequence, and exercises 12 to 14 are about multisets and the symmetry map. Exercises 15 and 16 count alternating runs, and 17 to 22 relate runs to binary sequences, rooks and readings. Exercises 23 and 28 carry the analysis of Theorem C5.5.1.3.9 further, to the long runs and to the size of the roots $z_m$, and exercises 24 to 27 and 29 are further counts. Exercise 6 is a false proof to be diagnosed.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.1.3-1 | 26 | M | derivation of the alternating-sum formula for the Eulerian numbers | not yet stated | not yet in X3 |
| 5.1.3-2 | 22 | ▶ M | sequences with exactly $q$ distinct entries, and a second identity for the numbers | not yet stated | not yet in X3 |
| 5.1.3-3 | 25 | HM | the alternating sum of the Eulerian numbers | not yet stated | not yet in X3 |
| 5.1.3-4 | 21 | M | an alternating sum with factorials and binomial coefficients | not yet stated | not yet in X3 |
| 5.1.3-5 | 20 | M | the Eulerian number modulo a prime | not yet stated | not yet in X3 |
| 5.1.3-6 | 21 | ▶ M | a false proof that $n!=0$ | not yet stated | not yet in X3 |
| 5.1.3-7 | 40 | HM | whether the number of runs is asymptotically normal | not yet stated | not yet in X3 |
| 5.1.3-8 | 24 | M | the chance of given lengths of the first runs, as a determinant | not yet stated | not yet in X3 |
| 5.1.3-9 | 30 | M | the generating function of the total length of the first $k$ runs | not yet stated | not yet in X3 |
| 5.1.3-10 | 30 | HM | the mean and variance of that total length for large $k$ | not yet stated | not yet in X3 |
| 5.1.3-11 | 40 | M | the generating function of the length of the $k$-th run | not yet stated | not yet in X3 |
| 5.1.3-12 | 33 | M | the number of arrangements of a multiset with $k$ runs | not yet stated | not yet in X3 |
| 5.1.3-13 | 05 |  | the mean number of piles with an ordered set of suits | not yet stated | not yet in X3 |
| 5.1.3-14 | 18 | M | the symmetry map applied to one given permutation | not yet stated | not yet in X3 |
| 5.1.3-15 | 21 | ▶ M | the mean number of alternating runs | not yet stated | not yet in X3 |
| 5.1.3-16 | 30 | M | a recurrence for alternating runs, and their variance | not yet stated | not yet in X3 |
| 5.1.3-17 | 25 | M | binary sequences with a given number of runs | `TAOCP.S5_1_3.Ex17.statement` | not yet in X3 |
| 5.1.3-18 | 28 | M | sequences with bounded entries, by descents and by distinct values | not yet stated | not yet in X3 |
| 5.1.3-19 | 26 | ▶ M | nonattacking rooks below the main diagonal | not yet stated | not yet in X3 |
| 5.1.3-20 | 21 | ▶ M | the number of readings and its link to runs | not yet stated | not yet in X3 |
| 5.1.3-21 | 22 | M | readings and runs of the reversed permutation | not yet stated | not yet in X3 |
| 5.1.3-22 | 26 | M | permutations with given runs and given readings | not yet stated | not yet in X3 |
| 5.1.3-23 | 42 | HM | the mean length of the long runs | not yet stated | not yet in X3 |
| 5.1.3-24 | 30 | M | the mean number of runs in the sequences of Exercise 5.1.1-18 | not yet stated | not yet in X3 |
| 5.1.3-25 | 25 | M | the integer part of a sum of uniform numbers | not yet stated | not yet in X3 |
| 5.1.3-26 | 20 | M | repeated application of $z\,d/dz$ to $1/(1-z)$ | not yet stated | not yet in X3 |
| 5.1.3-27 | 21 | ▶ M | increasing forests and their leaves | not yet stated | not yet in X3 |
| 5.1.3-28 | 35 | HM | the asymptotic value of the roots $z_m$ | not yet stated | not yet in X3 |
| 5.1.3-29 | 30 | ▶ M | permutations with equal numbers of peaks and descents | not yet stated | not yet in X3 |

### Lean

The Lean file models a word as a function on `Fin n` and defines its descents and ascents, and the Eulerian number as the number of permutations of `Fin n` with exactly $k$ descents. It proves the symmetry of the Eulerian numbers, the row sum $n!$, and the mean number of runs in the form $2\sum(\text{descents}+1)=(n+1)\,n!$. The recurrence is stated as a proposition but not proved, and runs are not defined as such: the file counts descents and leaves the relation to the $k+1$ runs to a comment. Everything else is absent: the identity of Li Shan-Lan, the formula of Euler, the variance, the generating function, infinite sequences and the asymptotics, multisets, the theorem of MacMahon, and both algorithms. Exercise 17 is stated but has no solution file. Mathlib has nothing on these numbers.

### Notes and history

The numbers are named after Euler, who treated them in his book on the differential calculus (1755), after a first paper in 1736. The identity of Theorem C5.5.1.3.3 was given by the Chinese mathematician Li Shan-Lan in 1867. Special cases for $n\le5$ are known from the Japanese mathematician Matsunaga, who died in 1744. The exact formula for the mean length of the $k$-th run is due to Gassner (1967), and the asymptotic series by the roots of $e^{z-1}=z$ was studied by Hooker (1969). The symmetry for a multiset with equal multiplicities is due to MacMahon (1915), and the problem of the mean number of piles in the card game of Newcomb leads to the mean of Theorem C5.5.1.3.10. Carlitz (1959) wrote a survey of the numbers, and Foata and Schützenberger (1970) treat them in detail.
