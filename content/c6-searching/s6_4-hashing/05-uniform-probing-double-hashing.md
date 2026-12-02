---
title: Uniform probing and double hashing
follows: "6.4"
nodes: ["6.4-def-uniform", "6.4-(32)", "6.4-(34)", "Theorem 6.4U", "6.4-def-double", "6.4-thm-double-perm", "Algorithm 6.4D", "Program 6.4D", "6.4-comp-double", "6.4-(28)"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Uniform probing and double hashing

### Overview

Linear probing makes long runs because two keys that meet at one cell follow the same path afterwards. The cure is a probe sequence that depends on the key in a way that lets two colliding keys part at once. The ideal version is *uniform probing*, in which the sequence of each key is a random permutation of the cells; it has no clustering of any kind, and its mean costs, $\frac{M+1}{M+1-N}$ for a failure and $\frac{M+1}{N}(H_{M+1}-H_{M+1-N})$ for a success, come out of one binomial identity. Practical methods are judged against this ideal, and the practical method is double hashing, with the sequence $h_1,h_1+h_2,h_1+2h_2,\ldots$. Its costs for a small table are almost the uniform ones, and when the second value is a function of the first (secondary clustering) the costs are a little larger, by an amount that asymptotic formulas give.

### The ideas

Suppose the probe sequence of every key is a uniform random permutation of the $M$ cells, chosen independently of the other keys. Then no key remembers where the others went, and after $N$ insertions the occupied cells are a uniform random $N$-subset. The cost of the next insertion is the position of the first empty cell in a random permutation.

That position is easy to average. The probability that the first $m$ cells of a random permutation are all occupied is a ratio of two binomial coefficients, and the sum of these probabilities over $m$ has a closed form by the hockey stick identity; this one identity gives both mean costs.

A program cannot afford a full random permutation for each key, and it does not need one. If $M$ is prime, the $M(M-1)$ sequences $h_1,h_1+h_2,h_1+2h_2,\ldots$ are permutations that are easy to compute. They are not all the permutations, so the costs differ a little from the uniform ones. If the second value $h_2$ is a function of $h_1$, two keys with the same $h_1$ follow the same sequence for ever, and this *secondary clustering* costs more.

### Definitions, results and proofs

**Definition C6.6.4.36 (uniform probing).** The probe sequence of each key is a permutation of $\{0,\ldots,M-1\}$, drawn uniformly from the $M!$ permutations, independently of the other keys. A key is inserted into the first empty cell of its sequence.

Node: 6.4-def-uniform · Lean: not yet stated

The model has neither primary nor secondary clustering, and practical methods are measured against it. TAOCP states the model through the occupied sets: after $N$ insertions each of the $\binom MN$ sets is equally likely. Theorem 6.4U below shows that random permutations give exactly this. The model is not the best at every load: some other assignments of probabilities give a smaller unsuccessful cost for one $N$, but then a larger one for a smaller $N$ (see the notes).

Let $M=3$ and give the six sequences $(0,1,2)$, $(0,2,1)$, $(1,0,2)$, $(1,2,0)$, $(2,0,1)$, $(2,1,0)$ the probability $1/6$ each. After one key the occupied cell is $0$, $1$ or $2$ with probability $1/3$ each, the first cell of its permutation. Now let one key sit in the cell $1$. The second key goes to $0$ with probability $1/2$ and to $2$ with probability $1/2$: the cell $0$ comes from the permutations that start with $0$ and from $(1,0,2)$, three of six, and the cell $2$ from those that start with $2$ and from $(1,2,0)$, three of six. The cost is $1$ probe for the four permutations that start with $0$ or $2$ and $2$ probes for the two that start with $1$, so the mean is $4/3$, which is $\frac{M+1}{M+1-N}=\frac43$.

The identity behind this value is a sum of binomial ratios.

**Lemma C6.6.4.37 (a binomial sum, the closed form of TAOCP eq. 6.4(32)).** For integers $0\le n\le M$,
$$\sum_{m=0}^{n}\frac{\binom nm}{\binom Mm}=\frac{M+1}{M+1-n}.$$

Node: 6.4-(32) · Lean: not yet stated

The left side is the sum of the probabilities that the first $m$ cells of a random permutation lie in a fixed $n$-subset, as the proof of the next theorem shows, and the right side is the answer. For $M=4$ and $n=2$ the left side is $1+\frac24+\frac{1}{6}=\frac{5}{3}$, which is the right side. For $n=M=5$ every term is $1$, the left side is $6$, and the right side is $6/1=6$.

*Proof.* Use $\binom nm\big/\binom Mm=\binom{M-m}{n-m}\big/\binom Mn$, which holds because both sides equal $\frac{n!\,(M-m)!}{(n-m)!\,M!}$. The numerators sum, by the hockey stick identity $\sum_{k=0}^{n}\binom{r+k}{k}=\binom{r+n+1}{n}$ with $r=M-n$ and $k=n-m$, to $\binom{M+1}{n}$. Then $\binom{M+1}n\big/\binom Mn=\frac{M+1}{M+1-n}$. $\square$

**Theorem C6.6.4.38 (exact costs of uniform probing, TAOCP eqs. 6.4(32) and 6.4(34)).** In uniform probing with $N<M$ keys in the table, the mean number of probes of an unsuccessful search is $C'_N=\dfrac{M+1}{M+1-N}$. The mean number of probes of a successful search is
$$C_N=\frac1N\sum_{n=0}^{N-1}C'_n=\frac{M+1}{N}\big(H_{M+1}-H_{M+1-N}\big).$$

Node: 6.4-(34) · Lean: `TAOCP.S6_4.mean_uCost` and `TAOCP.S6_4.meanSucc_eq`

With $\alpha=N/M$ and $M$ large the two costs are near $\frac1{1-\alpha}$ and $\frac1\alpha\ln\frac1{1-\alpha}$. Both stay finite for $\alpha<1$, and a table with one empty cell gives $C'_{M-1}=\frac{M+1}{2}$. The exact values for $M=11$ are in the first table, and the second compares exact and asymptotic values for larger tables.

| $N$ | $C'_N$ exact | $C'_N$ | $C_N$ |
|---|---|---|---|
| 1 | 12/11 | 1.0909 | 1.0000 |
| 2 | 6/5 | 1.2000 | 1.0455 |
| 3 | 4/3 | 1.3333 | 1.0970 |
| 5 | 12/7 | 1.7143 | 1.2248 |
| 7 | 12/5 | 2.4000 | 1.4055 |
| 9 | 4 | 4.0000 | 1.6932 |
| 10 | 6 | 6.0000 | 1.9239 |

| $M$ | $N$ | $C'_N$ exact | $\frac1{1-\alpha}$ | $C_N$ exact | $\frac1\alpha\ln\frac1{1-\alpha}$ |
|---|---|---|---|---|---|
| 100 | 50 | 1.9804 | 2.0000 | 1.3705 | 1.3863 |
| 100 | 75 | 3.8846 | 4.0000 | 1.8084 | 1.8484 |
| 100 | 90 | 9.1818 | 10.0000 | 2.4435 | 2.5584 |
| 100 | 99 | 50.5000 | 100.0000 | 3.7720 | 4.6517 |
| 1000 | 900 | 9.9109 | 10.0000 | 2.5461 | 2.5584 |

The asymptotic formulas are good until the table is nearly full: at $M=100$ both are within $2\%$ of the exact values at $\alpha=0.5$, but at $N=99$ the formula $\frac1{1-\alpha}$ for a failure is off by a factor of $2$, where the exact value $50.5$ is the one-empty-cell value $(M+1)/2$.

*Proof.* Look at the insertion of a key into a table with $N$ occupied cells. For the moment the occupied set is a fixed set $S$ of $N$ cells, and the probe sequence $\pi=(\pi_1,\pi_2,\ldots)$ of the key is a uniform permutation. The key probes cells until it meets one outside $S$, so the number of probes is the least $k\ge1$ with $\pi_k\notin S$. The idea is to write this number as a count: $\pi_1,\ldots,\pi_m$ all lie in $S$ exactly for $m=0,1,\ldots,k-1$, so the number of probes is the number of indices $m\ge0$ with $\pi_1,\ldots,\pi_m\in S$, and its mean is the sum of the probabilities of these events. The probability that the first $m$ entries of $\pi$ lie in $S$ is $\binom Nm\big/\binom Mm$, because the set of the first $m$ entries is uniform among the $m$-subsets of the cells. So the mean number of probes, whatever $S$ is, is $\sum_{m=0}^N\binom Nm/\binom Mm=\frac{M+1}{M+1-N}$ by the lemma. A search for a key that is not in the table makes the same probes as the insertion would, so its mean is the same. For the successful search, a key that was inserted as the $(n+1)$-th still needs the probes that its insertion needed, since no key moves, and that is $C'_n$ on the mean. Averaging over $n=0,\ldots,N-1$ gives $C_N=\frac1N\sum_{n<N}\frac{M+1}{M+1-n}=\frac{M+1}N\big(H_{M+1}-H_{M+1-N}\big)$. $\square$

No condition on the set $S$ entered the proof of $C'_N$, so the unsuccessful cost is the same for any occupied set of $N$ cells. The next question is what the model really needs: is it the full set of $M!$ equally likely permutations, or something weaker?

**Theorem C6.6.4.39 (permutations that behave like uniform probing; TAOCP Theorem 6.4U).** Give each permutation $\pi$ of $\{0,\ldots,M-1\}$ a probability $p(\pi)$ (the sequence of each key is drawn by $p$, independently). Then the following are equivalent. (a) After $N$ insertions every $N$-subset of the cells is the occupied set with the probability $1/\binom MN$, for $0\le N\le M-1$. (b) For every $m$ and every $m$-subset $A$, the permutations whose first $m$ entries are the elements of $A$ (in any order) have the total probability $1/\binom Mm$, for $1\le m\le M$.

Node: Theorem 6.4U · Lean: not yet stated

Only the sets of the first $m$ probes matter, not their order. So many assignments of probabilities give exactly the costs of uniform probing, and the assignment with all $M!$ permutations equally likely is only one of them. For $M=3$, give the probability $1/3$ to each of the cyclic shifts $(0,1,2)$, $(1,2,0)$, $(2,0,1)$. The first entry is uniform, so (b) holds for $m=1$. The first two entries are $\{0,1\}$, $\{1,2\}$ and $\{2,0\}$, each of the three $2$-subsets with probability $1/3$, so (b) holds for $m=2$ and the occupied sets after $1$ and $2$ insertions are uniform. Now give the probability $1/2$ to $(0,1,2)$ and to $(1,0,2)$. For $m=1$ the set $\{2\}$ has probability $0\ne1/3$, so (b) fails, and indeed the cell $2$ is never the cell of the first key.

For a set $A$ of $m$ cells, the idea of the proof is to express the probability of the occupied set $A$ after $m$ insertions through the probabilities for the sets $A-b$, $b\in A$, and the chance that the key lands in $b$. For one permutation, the number of $b\in A$ at which this can happen is the length of the longest prefix of the permutation that lies inside $A$, and the mean of that length is a sum of the probabilities in (b).

*Proof.* Let $P(A)$ be the probability that the occupied set after $|A|$ insertions is $A$. The last key lands in some $b\in A$ with the set $A-b$ occupied before, and it lands in $b$ iff the first entry of its permutation outside $A-b$ is $b$, that is, iff $b$ is in $A$ and all the entries before $b$ are in $A$. For a given permutation $\pi$, the number of $b$ for which this happens is the length $\ell_A(\pi)$ of the longest prefix of $\pi$ inside $A$. So, by independence,
$$P(A)=\sum_{b\in A}P(A-b)\,\Pr[\pi\text{ puts }b\text{ first outside }A-b].$$
Let $S(C)$ be the probability that the first $|C|$ entries of $\pi$ form the set $C$, and $T_m(A)=\Pr[\text{the first }m\text{ entries of }\pi\text{ lie in }A]=\sum_{C\subseteq A,\,|C|=m}S(C)$. Then $E[\ell_A]=\sum_{m=1}^{|A|}T_m(A)$.

(b) implies (a). Use induction on $|A|=n$, with $P(\emptyset)=1$. If $P(A')=1/\binom M{n-1}$ for all $(n-1)$-sets $A'$, then $P(A)=\binom M{n-1}^{-1}E[\ell_A]$. Under (b), $T_m(A)=\binom nm/\binom Mm$, so $E[\ell_A]=\sum_{m=1}^n\binom nm/\binom Mm=\frac{M+1}{M+1-n}-1=\frac n{M+1-n}$ by the lemma. Then $P(A)=\frac{n}{(M+1-n)\binom M{n-1}}=1/\binom Mn$, because $\binom Mn=\binom M{n-1}\frac{M+1-n}{n}$.

(a) implies (b). Suppose $P(A)=1/\binom M{|A|}$ for all $A$. The recurrence for $P(A)$ then gives $E[\ell_A]=\frac n{M+1-n}$ for every $n$-set $A$, so $\sum_{\emptyset\ne C\subseteq A}S(C)=\frac n{M+1-n}$. Use induction on $n$ to show $S(A)=1/\binom Mn$. For $n=1$ the sum is $S(A)=\frac1M$. For larger $n$, assume it for smaller sets: $S(A)=\frac n{M+1-n}-\sum_{m=1}^{n-1}\binom nm\big/\binom Mm=\frac n{M+1-n}-\Big(\frac{M+1}{M+1-n}-1-\frac1{\binom Mn}\Big)=\frac1{\binom Mn}$, by the lemma without its terms $m=0$ and $m=n$. $\square$

Random permutations are expensive to draw and to store. Double hashing replaces them by arithmetic progressions, which cost two hash values.

**Definition C6.6.4.40 (double hashing, the probe sequence of TAOCP Algorithm 6.4D).** Let $M$ be prime (or let $h_2$ be coprime to $M$). Two hash functions give $h_1(K)\in\{0,\ldots,M-1\}$ and $h_2(K)\in\{1,\ldots,M-1\}$. The probe sequence of $K$ is $p_j=(h_1(K)+j\,h_2(K))\bmod M$ for $j=0,1,\ldots$.

Node: 6.4-def-double · Lean: `TAOCP.S6_4.probeD`

The step $h_2(K)$ depends on the key, so two keys that collide at the first probe go separate ways at the second, unless they also share $h_2$. The condition on $h_2$ is what makes the sequence a permutation. TAOCP Algorithm 6.4D steps downward, $i\leftarrow i-c$, with a wrap below $0$; the direction does not change the costs. For $M=11$, $h_1=1$ and $h_2=4$ the sequence is $1,5,9,2,6,10,3,7,0,4,8$, all $11$ cells. For $M=12$, $h_1=1$ and $h_2=4$ (not coprime to $12$) the sequence is $1,5,9,1,\ldots$ and visits only $3$ cells, so an insertion can fail with the table far from full.

**Proposition C6.6.4.41 (the sequence is a permutation).** The cells $p_0,\ldots,p_{M-1}$ are all different iff $\gcd(h_2,M)=1$.

Node: 6.4-thm-double-perm · Lean: `TAOCP.S6_4.covers_probeD`

For a prime $M$ every value $1\le h_2<M$ is allowed, and for $M=2^m$ every odd value. For $M=15$ and $h_2=4$ the gcd is $1$, and the sequence $0,4,8,12,1,5,9,13,2,6,10,14,3,7,11$ has $15$ different cells. For $h_2=6$ the gcd is $3$, and the sequence $0,6,12,3,9,0$ returns to $0$ after $5$ steps.

*Proof.* Let $g=\gcd(h_2,M)$. If $g=1$ and $p_j=p_{j'}$ with $0\le j<j'<M$, then $M$ divides $(j'-j)h_2$, so $M$ divides $j'-j$, which is impossible. If $g>1$, then $j=M/g<M$ gives $jh_2=(h_2/g)M\equiv0$, so $p_j=p_0$. $\square$

### Algorithms and programs

**Algorithm C6.6.4.42 (double hashing: search and insert, after TAOCP Algorithm 6.4D).** Input: the table `T[0..M-1]` with $N\le M-1$ keys, a key $K$ and the functions $h_1,h_2$. Output: the cell of $K$, after the insertion if $K$ was absent.

Node: Algorithm 6.4D · Lean: `TAOCP.S6_4.probeD`

The algorithm walks along the arithmetic progression $h_1,h_1+h_2,\ldots$ taken modulo $M$.

```text
function dh_search_insert(K):
    i <- h1(K)
    c <- h2(K)
    while T[i] != nil:
        if T[i] = K: return i               // found
        i <- (i + c) mod M
    if N = M - 1: error "table full"
    T[i] <- K; N <- N + 1
    return i
```

The cells that the loop has passed are occupied by other keys and are different from each other and from the cell $i$, because the sequence is a permutation. There is an empty cell, so the loop stops after at most $M-1$ steps.

Take $M=11$, $h_1(K)=K\bmod11$ and $h_2(K)=1+(K\bmod10)$. Insert, in this order, $23,34,45,56,12,28,67,89$.

| key | $h_1$ | $h_2$ | cells probed | placed in | probes |
|---|---|---|---|---|---|
| 23 | 1 | 4 | 1 | 1 | 1 |
| 34 | 1 | 5 | 1, 6 | 6 | 2 |
| 45 | 1 | 6 | 1, 7 | 7 | 2 |
| 56 | 1 | 7 | 1, 8 | 8 | 2 |
| 12 | 1 | 3 | 1, 4 | 4 | 2 |
| 28 | 6 | 9 | 6, 4, 2 | 2 | 3 |
| 67 | 1 | 8 | 1, 9 | 9 | 2 |
| 89 | 1 | 10 | 1, 0 | 0 | 2 |

The table is: cell $0$ holds $89$, cell $1$ holds $23$, cell $2$ holds $28$, cell $4$ holds $12$, cell $6$ holds $34$, cell $7$ holds $45$, cell $8$ holds $56$, cell $9$ holds $67$, and the cells $3,5,10$ are empty. The probes add up to $16$, so $C_8=2.00$. Seven of the eight keys have the same $h_1$, and they spread out in the table, which is the point of the method. Linear probing on the same keys, with $h_1$ only, puts $23,34,45,56,12$ in the cells $1,2,3,4,5$, then $28$ in the cell $6$, $67$ in $7$ and $89$ in $8$, with the probes $1,2,3,4,5,1,7,8$, which add up to $31$ and give $C_8=3.875$. The cost of the algorithm is one probe per cell tested, and the results below give the means over the hash pairs.

**Program C6.6.4.43 (double hashing in MIX, TAOCP Program 6.4D).** Program 6.4D carries out Algorithm 6.4D on MIX. It computes $h_1(K)=K\bmod M$ by one division and $h_2(K)$ by a second division by $M-2$, and the second division is skipped when the first probe settles the search.

Node: Program 6.4D · Lean: not yet stated

The running time counts $C$, the number of probes, $A$, which is $1$ when the first probed cell is occupied, $S$, which is $1$ for a success, $S_1$, which is $1$ when the first probe finds $K$, and $B$, the number of wraps below $0$, about $(C-1)/2$ on the mean. A search takes $(8C+19A+B+26-13S-17S_1)u$. In a successful search $A=1$ and the mean of $S_1$ is $1-\frac{N-1}{2M}\approx1-\frac\alpha2$; in an unsuccessful search the mean of $A$ is $\alpha$. The book also replaces the second division by $h_2=M-h_1$ (with $h_2=1$ when $h_1=0$), its eq. 6.4(25). That saves about $15(A-S_1)$ units, about $7.5\alpha u$ in a successful search, at the price of the secondary clustering described below.

How close is double hashing to the ideal? Only an exact computation can say, because the first three probes of double hashing always form an arithmetic progression.

**Proposition C6.6.4.44 (double hashing is close to uniform probing, an exact computation).** Let $M$ be prime and let $(h_1,h_2)$ be uniform on the $M(M-1)$ pairs, independent for different keys. Then the exact mean cost of an unsuccessful search for $M=11$ is as in the table, and it equals the uniform value for $N\le2$ and for $N\ge8$ and differs a little from it for $3\le N\le7$.

Node: 6.4-comp-double · Lean: not yet stated

Double hashing is not equal to uniform probing. Its first two probes form each $2$-set with the probability $2/(M(M-1))=1/\binom M2$, but its first three probes always form an arithmetic progression, so condition (b) of Theorem 6.4U fails for $m=3$ and the occupied set after $3$ insertions is not uniform. The difference is small, and TAOCP exercise 6.4-70 shows that the costs of double hashing tend to those of uniform probing as $M\to\infty$.

| $N$ | $C'_N$ double hashing | $C'_N$ uniform | $C_N$ double hashing | $C_N$ uniform |
|---|---|---|---|---|
| 2 | 1.20000 | 1.20000 | 1.04545 | 1.04545 |
| 3 | 1.33355 | 1.33333 | 1.09697 | 1.09697 |
| 4 | 1.50077 | 1.50000 | 1.15612 | 1.15606 |
| 5 | 1.71593 | 1.71429 | 1.22505 | 1.22485 |
| 6 | 2.00241 | 2.00000 | 1.30686 | 1.30642 |
| 7 | 2.40224 | 2.40000 | 1.40622 | 1.40550 |
| 8 | 3.00000 | 3.00000 | 1.53073 | 1.52982 |
| 10 | 6.00000 | 6.00000 | 1.92458 | 1.92385 |

For $M=7$ and $N=0,1,2,3$ the exact values of $C'_N$ are $1,\ 8/7,\ 4/3,\ 706/441=1.60091$, against the uniform $1,\ 8/7,\ 4/3,\ 8/5$, so the first difference appears at $N=3$ as predicted. For $M=5$ and $N\le3$ they are $1,\ 6/5,\ 3/2,\ 2$, which are the uniform ones.

*Proof.* The values come from the exact distribution of the occupied set, which a short program tracks. Start with the empty set with probability $1$. For each occupied set $S$ and each of the $M(M-1)$ pairs, find the cell where the insertion goes, count the probes, and move the probability to $S\cup\{\text{cell}\}$. The mean of the counts at stage $N$ is $C'_N$, and $C_N=\frac1N\sum_{n<N}C'_n$ as for uniform probing, because no key moves. For $M=11$ the values at $N=8$, $9$ and $10$ are $3$, $4$ and $6$, the uniform ones. This is a computation for particular $M$, and no proof for all $M$ is attempted here. $\square$

The second hash value is often computed from the first, to save a division. Then keys with equal $h_1$ share a whole sequence.

**Proposition C6.6.4.45 (secondary clustering, TAOCP eqs. 6.4(28) and 6.4(29)).** Let $h_2$ be a function of $h_1$, so that two keys with the same $h_1$ have the same sequence. For $M$ large and $N=\alpha M$ the costs exceed the uniform values $\frac1{1-\alpha}$ and $\frac1\alpha\ln\frac1{1-\alpha}$. TAOCP gives the exact forms with error terms $O(M^{-1})$ and $O(N^{-1})$ and proves them in exercise 6.4-44. Their limits are
$$C'_N\approx\frac1{1-\alpha}-\alpha-\ln(1-\alpha),\qquad C_N\approx1-\ln(1-\alpha)-\frac\alpha2.$$

Node: 6.4-(28) · Lean: not yet stated

The derivation is in the book, and the numbers below test the formulas. A key that finds a key with the same $h_1$ on its way follows the same path, so the keys with the same $h_1$ form a train along one sequence. This is the secondary clustering. It is weaker than the primary clustering of linear probing, where keys with different $h_1$ also join.

For small tables the costs can be listed exactly over all the functions $h_2$ of $h_1$, each function equally likely. For $M=7$ the exact costs of the insertion of the key number $N+1$ are $1,\ 8/7,\ 397/294,\ 6809/4116=1.65428$ for $N=0,\ldots,3$, against $1.60091$ for independent $h_2$ and $1.60000$ for uniform probing. For $M=5$ the values are $1,\ 6/5,\ 153/100,\ 4179/2000=2.0895$, against $2$ for independent $h_2$. For large tables only simulation is practical. The next table is a simulation with $M=10007$ (a prime) and $4000$ random tables for each model; in each table $N=\alpha M$ keys were inserted, $C$ is the mean cost of their insertions and $C'$ the mean cost of $2000$ unsuccessful searches with random hash values. The standard errors are at most $0.0006$ for $C$ and at most $0.004$ for $C'$, and the formula stands next to each simulated value.

| $\alpha$ | model | $C'$ simulated | $C'$ formula | $C$ simulated | $C$ formula |
|---|---|---|---|---|---|
| 0.5 | independent $h_2$ | 1.9993 | 2.0000 | 1.3865 | 1.3863 |
| 0.5 | $h_2$ from $h_1$ | 2.1927 | 2.1931 | 1.4431 | 1.4431 |
| 0.8 | independent $h_2$ | 5.0001 | 5.0000 | 2.0120 | 2.0118 |
| 0.8 | $h_2$ from $h_1$ | 5.8071 | 5.8094 | 2.2092 | 2.2094 |
| 0.9 | independent $h_2$ | 9.9855 | 10.0000 | 2.5575 | 2.5584 |
| 0.9 | $h_2$ from $h_1$ | 11.3885 | 11.4026 | 2.8509 | 2.8526 |

The formulas are limits as $M\to\infty$, and the simulated values agree with them to within $0.015$; the largest gap, at $\alpha=0.9$ with independent $h_2$, is the finite size of the table, since the exact uniform value for $M=10007$ and $N=9006$ is $10008/1002=9.988$. Agreement of this kind supports the formulas but does not prove them. The secondary clustering is plain to see: at $\alpha=0.9$ a failure costs about $11.4$ probes instead of $10$.

### The exercises

The table of all $78$ exercises of Section 6.4 is at the end of the last file of this chapter, with a guide to the order in which to do them.

### Lean

The Lean file for Section 6.4 treats double hashing as a probe sequence that steps through the cells by the second hash value. It proves that when every second value is prime to the table size, the sequence reaches every cell and a search succeeds exactly for the keys inserted; this is one direction of the proposition on permutations, so the converse, that a common factor loses cells, is left to the paper proof above. For uniform probing it proves the count behind Theorem C6.6.4.38: the total number of probes of an unsuccessful search, over all sets of $N$ occupied cells, is $\binom{M+1}N$. From this follow both means, with the harmonic numbers of Mathlib. The model takes all sets of occupied cells as equally likely and the probes in a fixed order, which is what Theorem 6.4U guarantees for random permutations, so the Lean result supports Theorem C6.6.4.38 without the permutation model itself. Theorem 6.4U, the programs and the clustering results are not stated in Lean.

### Notes and history

W. W. Peterson proposed the uniform probing model in 1957 [IBM J. Research & Devel. 1 (1957), 135 to 136]. Probing with a sequence of independent hash functions was found by several people at about that time (TAOCP exercise 6.4-48). Robert Morris wrote an influential survey in 1968 [CACM 11 (1968), 38 to 44], and it brought in random probing with secondary clustering. Guy de Balbine gave Algorithm D in his Caltech Ph.D. thesis of 1968, and Bell and Kaman found it again [CACM 13 (1970), 675 to 677]. Gary Knott suggested in 1968 that $h_2$ be computed from $h_1$, as in eq. 6.4(25). J. D. Ullman asked which assignment of probabilities to probe sequences is best [JACM 19 (1972), 569 to 575]. He showed that an assignment that beats the unsuccessful cost of uniform probing at one load loses to it at a smaller load. Andrew Yao proved that no assignment has a smaller limiting successful cost [JACM 32 (1985), 687 to 693].
