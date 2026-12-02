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

Linear probing makes long runs. A cure is a probe sequence that depends on the key in a way that two keys with the same hash cell soon part. This file defines the ideal case, *uniform probing*, where the probe sequence of each key is a random permutation of the cells. It proves the exact mean costs $\frac{M+1}{M+1-N}$ and $\frac{M+1}{N}(H_{M+1}-H_{M+1-N})$, characterizes the families of permutations that behave exactly like uniform probing, and then gives double hashing, the practical method with the sequence $h_1,h_1+h_2,h_1+2h_2,\ldots$. The exact costs of double hashing for a small table are close to the uniform ones. The costs for a second hash value that depends on the first (secondary clustering) are given by asymptotic formulas, with a simulation next to them.

### The ideas

**Random permutations.** If the probe sequence of every key is a uniform random permutation of the $M$ cells, chosen independently of all other keys, then after $N$ insertions the occupied cells are a uniform random $N$-subset. The cost of the next insertion is the position of the first empty cell in a random permutation.

**One identity does the work.** The number of random permutations in which the first $m$ cells are all occupied has a closed form, and the sum of these probabilities over $m$ has a closed sum by the hockey stick identity.

**A cheaper source of permutations.** A key does not need a full random permutation. If $M$ is prime, the $M(M-1)$ sequences $h_1,h_1+h_2,h_1+2h_2,\ldots$ are permutations that are easy to compute. They are not all the permutations, and the costs differ a little from the uniform ones. If the second value $h_2$ is a function of $h_1$, two keys with the same $h_1$ follow the same sequence for ever, and this *secondary clustering* costs more.

### Definitions, results and proofs

**Definition C6.6.4.36 (uniform probing).** The probe sequence of each key is a permutation of $\{0,\ldots,M-1\}$, drawn uniformly from the $M!$ permutations, independently of the other keys. A key is inserted into the first empty cell of its sequence.

Node: 6.4-def-uniform · Lean: not yet stated

*Explanation.* The model has neither primary nor secondary clustering, and practical methods are measured against it. TAOCP states the model through the occupied sets: after $N$ insertions each of the $\binom MN$ sets is equally likely. Theorem 6.4U below shows that random permutations give exactly this. The model is not the best at every load: some other assignments of probabilities give a smaller unsuccessful cost for one $N$, but then a larger one for a smaller $N$ (see the notes).

*Example.* Let $M=3$ and the sequences $(0,1,2)$, $(0,2,1)$, $(1,0,2)$, $(1,2,0)$, $(2,0,1)$, $(2,1,0)$, each with the probability $1/6$. After one key the occupied cell is $0$, $1$ or $2$ with the probability $1/3$ each (the first cell of its permutation).

*Example.* Let $M=3$ and one key in the cell $1$. The second key goes to $0$ with probability $1/2$ and to $2$ with probability $1/2$: of the six permutations, $(0,\cdot,\cdot)$ and $(1,0,2)$ give the cell $0$ (three permutations), and $(2,\cdot,\cdot)$ and $(1,2,0)$ give the cell $2$ (three permutations). The cost is $1$ probe for four permutations (those that start with $0$ or $2$) and $2$ probes for the two that start with $1$, so the mean is $4/3$, which is $\frac{M+1}{M+1-N}=\frac43$.

**Lemma C6.6.4.37 (a binomial sum, the closed form of TAOCP eq. 6.4(32)).** For integers $0\le n\le M$,
$$\sum_{m=0}^{n}\frac{\binom nm}{\binom Mm}=\frac{M+1}{M+1-n}.$$

Node: 6.4-(32) · Lean: not yet stated

*Explanation.* The left side is the sum of the probabilities that a random $n$-subset of the cells contains the first $m$ cells of a random permutation, as the proof of the next theorem shows. The right side is the answer.

*Example.* Let $M=4$ and $n=2$. The left side is $1+\frac24+\frac{1}{6}=\frac{5}{3}$ and the right side is $\frac{5}{3}$.

*Example.* Let $M=5$ and $n=5$. The left side is $\sum_{m=0}^5\binom5m/\binom5m=6$ and the right side is $6/1=6$.

*Proof.* Use $\binom nm\big/\binom Mm=\binom{M-m}{n-m}\big/\binom Mn$, which holds because both sides equal $\frac{n!\,(M-m)!}{(n-m)!\,M!}$. The numerators sum, by the hockey stick identity $\sum_{k=0}^{n}\binom{r+k}{k}=\binom{r+n+1}{n}$ with $r=M-n$ and $k=n-m$, to $\binom{M+1}{n}$. Then $\binom{M+1}n\big/\binom Mn=\frac{M+1}{M+1-n}$. $\square$

**Theorem C6.6.4.38 (exact costs of uniform probing, TAOCP eqs. 6.4(32) and 6.4(34)).** In uniform probing with $N<M$ keys in the table, the mean number of probes of an unsuccessful search is $C'_N=\dfrac{M+1}{M+1-N}$. The mean number of probes of a successful search is
$$C_N=\frac1N\sum_{n=0}^{N-1}C'_n=\frac{M+1}{N}\big(H_{M+1}-H_{M+1-N}\big).$$

Node: 6.4-(34) · Lean: `TAOCP.S6_4.mean_uCost` and `TAOCP.S6_4.meanSucc_eq` (partial)

*Explanation.* With $\alpha=N/M$ and $M$ large the two costs are near $\frac1{1-\alpha}$ and $\frac1\alpha\ln\frac1{1-\alpha}$. Both stay finite for $\alpha<1$, and a table with one empty cell gives $C'_{M-1}=\frac{M+1}{2}$.

*Example.* Exact values for $M=11$.

| $N$ | $C'_N$ exact | $C'_N$ | $C_N$ |
|---|---|---|---|
| 1 | 12/11 | 1.0909 | 1.0000 |
| 2 | 6/5 | 1.2000 | 1.0455 |
| 3 | 4/3 | 1.3333 | 1.0970 |
| 5 | 12/7 | 1.7143 | 1.2248 |
| 7 | 12/5 | 2.4000 | 1.4055 |
| 9 | 4 | 4.0000 | 1.6932 |
| 10 | 6 | 6.0000 | 1.9239 |

*Example.* Exact values next to the asymptotic formulas.

| $M$ | $N$ | $C'_N$ exact | $\frac1{1-\alpha}$ | $C_N$ exact | $\frac1\alpha\ln\frac1{1-\alpha}$ |
|---|---|---|---|---|---|
| 100 | 50 | 1.9804 | 2.0000 | 1.3705 | 1.3863 |
| 100 | 75 | 3.8846 | 4.0000 | 1.8084 | 1.8484 |
| 100 | 90 | 9.1818 | 10.0000 | 2.4435 | 2.5584 |
| 100 | 99 | 50.5000 | 100.0000 | 3.7720 | 4.6517 |
| 1000 | 900 | 9.9109 | 10.0000 | 2.5461 | 2.5584 |

*Proof.* Look at the insertion of a key into a table with $N$ occupied cells. The occupied set is a fixed set $S$ of $N$ cells for the moment. The probe sequence $\pi$ of the key is a uniform permutation. The number of probes is the least $m\ge1$ such that $\pi_{m}\notin S$, so it is $1+\#\{m\ge1:\pi_1,\ldots,\pi_m\in S\}$, counting $m=0$ too: the number of probes equals the number of $m\ge0$ such that $\pi_1,\ldots,\pi_m\in S$. The probability that the first $m$ entries of $\pi$ lie in $S$ is $\binom Nm\big/\binom Mm$ (choose the set of the first $m$ entries uniformly among the $m$-subsets). The mean number of probes, whatever $S$ is, is $\sum_{m=0}^N\binom Nm/\binom Mm=\frac{M+1}{M+1-N}$ by the lemma. For a search for a key that is not in the table, the cell where the insertion would go is found by the same probes, so the mean is the same. For the successful search, a key that was inserted as the $(n+1)$-th key still needs the probes that its insertion needed (no key moves), and its insertion needed $C'_n$ probes on the mean. Averaging over $n=0,\ldots,N-1$ gives $C_N=\frac1N\sum_{n<N}\frac{M+1}{M+1-n}=\frac{M+1}N\big(H_{M+1}-H_{M+1-N}\big)$. $\square$

*Remark.* No condition on the set $S$ was needed in the proof of $C'_N$, so the unsuccessful cost is the same for any occupied set of $N$ cells.

**Theorem C6.6.4.39 (permutations that behave like uniform probing; TAOCP Theorem 6.4U).** Give each permutation $\pi$ of $\{0,\ldots,M-1\}$ a probability $p(\pi)$ (the sequence of each key is drawn by $p$, independently). Then the following are equivalent. (a) After $N$ insertions every $N$-subset of the cells is the occupied set with the probability $1/\binom MN$, for $0\le N\le M-1$. (b) For every $m$ and every $m$-subset $A$, the permutations whose first $m$ entries are the elements of $A$ (in any order) have the total probability $1/\binom Mm$, for $1\le m\le M$.

Node: Theorem 6.4U · Lean: not yet stated

*Explanation.* Only the sets of the first $m$ probes matter, not their order. So many assignments of probabilities give exactly the costs of uniform probing, and the assignment with all $M!$ permutations equally likely is only one of them.

*Example.* Let $M=3$ and give the probability $1/3$ to each of the cyclic shifts $(0,1,2)$, $(1,2,0)$, $(2,0,1)$. The first entry is uniform, so (b) holds for $m=1$. The first two entries are $\{0,1\}$ for $(0,1,2)$, $\{1,2\}$ for $(1,2,0)$ and $\{2,0\}$ for $(2,0,1)$, each of the three $2$-subsets with probability $1/3$. So (b) holds, and the occupied sets after $1$ and $2$ insertions are uniform.

*Example.* Let $M=3$ and give the probability $1/2$ to $(0,1,2)$ and $1/2$ to $(1,0,2)$. For $m=1$ the set $\{2\}$ has probability $0\ne1/3$, so (b) fails. Indeed the cell $2$ is never occupied by the first key.

*Plan of the proof.* For a set $A$ of $m$ cells, express the probability of the occupied set $A$ after $m$ insertions through the probabilities for the sets $A-b$, and the probability that the first non-$(A-b)$ entry of a permutation is $b$. Count how many $b\in A$ satisfy that for one permutation: it is the length of the longest prefix of the permutation that lies inside $A$.

*Proof.* Let $P(A)$ be the probability that the occupied set after $|A|$ insertions is $A$. The last key lands in some $b\in A$ with the set $A-b$ occupied before, and it lands in $b$ iff the first entry of its permutation outside $A-b$ is $b$, that is, iff $b$ is in $A$ and all the entries before $b$ are in $A$. For a given permutation $\pi$, the number of $b$ for which this happens is the length $\ell_A(\pi)$ of the longest prefix of $\pi$ inside $A$. So, by independence,
$$P(A)=\sum_{b\in A}P(A-b)\,\Pr[\pi\text{ puts }b\text{ first outside }A-b].$$
Let $T_m(A)=\Pr[\text{the first }m\text{ entries of }\pi\text{ lie in }A]=\sum_{C\subseteq A,\,|C|=m}S(C)$, where $S(C)$ is the probability that the first $|C|$ entries form the set $C$. Then $E[\ell_A]=\sum_{m=1}^{|A|}T_m(A)$.

(b) implies (a). Use induction on $|A|=n$, with $P(\emptyset)=1$. If $P(A')=1/\binom M{n-1}$ for all $(n-1)$-sets $A'$, then $P(A)=\binom M{n-1}^{-1}E[\ell_A]$. Under (b), $T_m(A)=\binom nm/\binom Mm$, so $E[\ell_A]=\sum_{m=1}^n\binom nm/\binom Mm=\frac{M+1}{M+1-n}-1=\frac n{M+1-n}$ by the lemma. Then $P(A)=\frac{n}{(M+1-n)\binom M{n-1}}=1/\binom Mn$, because $\binom Mn=\binom M{n-1}\frac{M+1-n}{n}$.

(a) implies (b). Suppose $P(A)=1/\binom M{|A|}$ for all $A$. The recurrence for $P(A)$ then gives $E[\ell_A]=\frac n{M+1-n}$ for every $n$-set $A$, so $\sum_{\emptyset\ne C\subseteq A}S(C)=\frac n{M+1-n}$. Use induction on $n$ to show $S(A)=1/\binom Mn$. For $n=1$ the sum is $S(A)=\frac1M$. For larger $n$, assume it for smaller sets: $S(A)=\frac n{M+1-n}-\sum_{m=1}^{n-1}\binom nm\big/\binom Mm=\frac n{M+1-n}-\Big(\frac{M+1}{M+1-n}-1-\frac1{\binom Mn}\Big)=\frac1{\binom Mn}$, by the lemma without its terms $m=0$ and $m=n$. $\square$

**Definition C6.6.4.40 (double hashing, the probe sequence of TAOCP Algorithm 6.4D).** Let $M$ be prime (or let $h_2$ be coprime to $M$). Two hash functions give $h_1(K)\in\{0,\ldots,M-1\}$ and $h_2(K)\in\{1,\ldots,M-1\}$. The probe sequence of $K$ is $p_j=(h_1(K)+j\,h_2(K))\bmod M$ for $j=0,1,\ldots$.

Node: 6.4-def-double · Lean: `TAOCP.S6_4.probeD`

*Explanation.* The step $h_2(K)$ depends on the key, so two keys that collide at the first probe go separate ways at the second probe, unless they also share $h_2$. The condition on $h_2$ is what makes the sequence a permutation. TAOCP Algorithm 6.4D steps downward, $i\leftarrow i-c$, with a wrap below $0$. The direction does not change the costs.

*Example.* Let $M=11$, $h_1=1$ and $h_2=4$. The sequence is $1,5,9,2,6,10,3,7,0,4,8$, all $11$ cells.

*Example.* Let $M=12$, $h_1=1$ and $h_2=4$ (not coprime to $12$). The sequence is $1,5,9,1,\ldots$ and visits only $3$ cells, so an insertion can fail with the table far from full.

**Proposition C6.6.4.41 (the sequence is a permutation).** The cells $p_0,\ldots,p_{M-1}$ are all different iff $\gcd(h_2,M)=1$.

Node: 6.4-thm-double-perm · Lean: `TAOCP.S6_4.covers_probeD` (partial)

*Explanation.* This is the condition in the definition. For a prime $M$ every value $1\le h_2<M$ is allowed, and for $M=2^m$ every odd value.

*Example.* $M=15$, $h_2=4$: the gcd is $1$ and the sequence $0,4,8,12,1,5,9,13,2,6,10,14,3,7,11$ has $15$ different cells.

*Example.* $M=15$, $h_2=6$: the gcd is $3$ and the sequence $0,6,12,3,9,0$ returns to $0$ after $5$ steps.

*Proof.* Let $g=\gcd(h_2,M)$. If $g=1$ and $p_j=p_{j'}$ with $0\le j<j'<M$, then $M$ divides $(j'-j)h_2$, so $M$ divides $j'-j$, which is impossible. If $g>1$, then $j=M/g<M$ gives $jh_2=(h_2/g)M\equiv0$, so $p_j=p_0$. $\square$

### Algorithms and programs

**Algorithm C6.6.4.42 (double hashing: search and insert, after TAOCP Algorithm 6.4D).** Input: the table `T[0..M-1]` with $N\le M-1$ keys, a key $K$ and the functions $h_1,h_2$. Output: the cell of $K$, after the insertion if $K$ was absent.

Node: Algorithm 6.4D · Lean: `TAOCP.S6_4.probeD` (partial)

*The idea.* Walk along the arithmetic progression $h_1,h_1+h_2,\ldots$ taken modulo $M$.

*The steps.*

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

*Invariant.* The cells that the loop has passed are occupied by other keys and are different from each other and from the cell $i$, because the sequence is a permutation. There is an empty cell, so the loop stops after at most $M-1$ steps.

*A worked run.* Take $M=11$, $h_1(K)=K\bmod11$ and $h_2(K)=1+(K\bmod10)$. Insert, in this order, $23,34,45,56,12,28,67,89$.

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

The table is: cell $0$ holds $89$, cell $1$ holds $23$, cell $2$ holds $28$, cell $4$ holds $12$, cell $6$ holds $34$, cell $7$ holds $45$, cell $8$ holds $56$, cell $9$ holds $67$, and the cells $3,5,10$ are empty. The probes add up to $16$, so $C_8=2.00$. Seven of the eight keys have the same $h_1$, and they spread out in the table. Linear probing on the same keys, with $h_1$ only, puts $23,34,45,56,12$ in the cells $1,2,3,4,5$, then $28$ in the cell $6$, $67$ in $7$ and $89$ in $8$, with the probes $1,2,3,4,5,1,7,8$, which add up to $31$ and give $C_8=3.875$.

*Cost.* One probe per cell tested, with the cost of the two hash functions. The costs of the next results are the means over the hash pairs.

**Program C6.6.4.43 (double hashing in MIX, TAOCP Program 6.4D).** The book's program carries out Algorithm 6.4D on MIX. It computes $h_1(K)=K\bmod M$ by one division and $h_2(K)$ by a second division by $M-2$, and the second division is skipped when the first probe settles the search.

Node: Program 6.4D · Lean: not yet stated

*Cost.* The book counts $C$, the number of probes, $A$, which is $1$ when the first probed cell is occupied, $S$, which is $1$ for a success, $S_1$, which is $1$ when the first probe finds $K$, and $B$, the number of wraps below $0$, about $(C-1)/2$ on the mean. A search takes $(8C+19A+B+26-13S-17S_1)u$. In a successful search $A=1$ and the mean of $S_1$ is $1-\frac{N-1}{2M}\approx1-\frac\alpha2$. In an unsuccessful search the mean of $A$ is $\alpha$. The book also replaces the second division by $h_2=M-h_1$ (with $h_2=1$ when $h_1=0$), its eq. 6.4(25). That saves about $15(A-S_1)$ units, about $7.5\alpha u$ in a successful search, at the price of the secondary clustering below.

**Proposition C6.6.4.44 (double hashing is close to uniform probing, an exact computation).** Let $M$ be prime and let $(h_1,h_2)$ be uniform on the $M(M-1)$ pairs, independent for different keys. Then the exact mean cost of an unsuccessful search for $M=11$ is as in the table, and it equals the uniform value for $N\le2$ and for $N\ge8$ and differs a little from it for $3\le N\le7$.

Node: 6.4-comp-double · Lean: not yet stated

*Explanation.* Double hashing is not equal to uniform probing. Its first two probes form each $2$-set with the probability $2/(M(M-1))=1/\binom M2$, but its first three probes always form an arithmetic progression, so condition (b) of Theorem 6.4U fails for $m=3$ and the occupied set after $3$ insertions is not uniform. The difference is small, and TAOCP exercise 6.4-70 shows that the costs of double hashing tend to those of uniform probing as $M\to\infty$.

*Example.* The exact values for $M=11$, computed by running over all the distributions of the occupied sets, with the exact rational arithmetic.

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

*Example.* For $M=7$ and $N=0,1,2,3$ the exact values are $1,\ 8/7,\ 4/3,\ 706/441=1.60091$, against the uniform $1,\ 8/7,\ 4/3,\ 8/5$. For $M=5$ and $N\le3$ the exact values are $1,\ 6/5,\ 3/2,\ 2$, which are the uniform ones.

*Proof.* The values are computed from the exact distribution of the occupied set: start with the empty set with probability $1$. For each occupied set $S$ and each of the $M(M-1)$ pairs, find the cell where the insertion goes, count the probes, and move the probability to $S\cup\{\text{cell}\}$. The mean of the counts at stage $N$ is $C'_N$, and $C_N=\frac1N\sum_{n<N}C'_n$ as for uniform probing, because no key moves. The statement for $N\ge8$ at $M=11$ is read from the table (for $N=M-1$ and $N=M-2$ the cost is forced by the number of empty cells). This is a computation, and a proof of the statements for all $M$ is not given here. $\square$

**Proposition C6.6.4.45 (secondary clustering, TAOCP eqs. 6.4(28) and 6.4(29)).** Let $h_2$ be a function of $h_1$, so that two keys with the same $h_1$ have the same sequence. For $M$ large and $N=\alpha M$ the costs exceed the uniform values $\frac1{1-\alpha}$ and $\frac1\alpha\ln\frac1{1-\alpha}$. TAOCP gives the exact forms with error terms $O(M^{-1})$ and $O(N^{-1})$ and proves them in exercise 6.4-44. Their limits are
$$C'_N\approx\frac1{1-\alpha}-\alpha-\ln(1-\alpha),\qquad C_N\approx1-\ln(1-\alpha)-\frac\alpha2.$$

Node: 6.4-(28) · Lean: not yet stated

*Explanation.* The proof is not given here, and the computations below only check the formulas. A key that finds a key with the same $h_1$ on its way follows the same path, so the keys with the same $h_1$ form a train along one sequence. This is the secondary clustering. It is weaker than the primary clustering of linear probing, where the keys with different $h_1$ also join.

*Example.* An exact enumeration over all the functions $h_2$ of $h_1$ (each function equally likely): for $M=7$, the exact costs of the insertion of the key number $N+1$ are $1,\ 8/7,\ 397/294,\ 6809/4116=1.65428$ for $N=0,\ldots,3$, against $1.60091$ for independent $h_2$ and $1.60000$ for uniform probing. For $M=5$ the values are $1,\ 6/5,\ 153/100,\ 4179/2000=2.0895$, against $2$ for independent $h_2$.

*Example.* A simulation of $M=10007$ (a prime), $20$ tables for each load factor, with the seed $1$ of the random generator, gives the table. In each row the first two numbers are the simulated unsuccessful and successful costs, and the formula is next to them.

| $\alpha$ | model | $C'$ simulated | $C'$ formula | $C$ simulated | $C$ formula |
|---|---|---|---|---|---|
| 0.5 | independent $h_2$ | 1.987 | 2.000 | 1.386 | 1.386 |
| 0.5 | $h_2$ from $h_1$ | 2.194 | 2.193 | 1.444 | 1.443 |
| 0.8 | independent $h_2$ | 4.969 | 5.000 | 2.006 | 2.012 |
| 0.8 | $h_2$ from $h_1$ | 5.782 | 5.809 | 2.205 | 2.209 |
| 0.9 | independent $h_2$ | 10.004 | 10.000 | 2.555 | 2.558 |
| 0.9 | $h_2$ from $h_1$ | 11.393 | 11.403 | 2.848 | 2.853 |

The simulation is a check of the formulas and not a proof of them.

### The exercises

The table of all $78$ exercises of Section 6.4 is in the last file of this chapter.

### Lean

The file `TAOCP/V3/S6_4.lean` of tamnd/taocp-lean at main (commit 978c0ec) has double hashing as the probe sequence `TAOCP.S6_4.probeD h₁ h₂`, which tries the cells $h_1(k)-t\,h_2(k)$. If every $h_2(k)$ is prime to $M$, the sequence reaches every cell (`TAOCP.S6_4.covers_probeD`), and a search then succeeds exactly for the keys inserted (`TAOCP.S6_4.algD_found_iff`). The Lean statement of the proposition on the permutation is only this one direction, so its Node line says "partial". For uniform probing, `TAOCP.S6_4.sum_uCost` shows that the total number of probes of an unsuccessful search over all $\binom MN$ sets of occupied cells is $\binom{M+1}N$. This gives the mean $(M+1)/(M+1-N)$ (`TAOCP.S6_4.mean_uCost`) and the mean $\frac{M+1}N(H_{M+1}-H_{M-N+1})$ of a successful search (`TAOCP.S6_4.meanSucc_eq`), with the harmonic numbers `harmonic` of Mathlib. These two are stated for equally likely sets of occupied cells with the probes taken in a fixed order, so the Node line of the theorem says "partial". Theorem 6.4U, the program and the clustering results are not stated.

### Notes and history

W. W. Peterson proposed the uniform probing model in 1957 [IBM J. Research & Devel. 1 (1957), 135 to 136]. Probing with a sequence of independent hash functions was found by several people at about that time (TAOCP exercise 6.4-48). Robert Morris wrote an influential survey in 1968 [CACM 11 (1968), 38 to 44], and it brought in random probing with secondary clustering. Guy de Balbine gave Algorithm D in his Caltech Ph.D. thesis of 1968, and Bell and Kaman found it again [CACM 13 (1970), 675 to 677]. Gary Knott suggested in 1968 that $h_2$ be computed from $h_1$, as in eq. 6.4(25). J. D. Ullman asked which assignment of probabilities to probe sequences is best [JACM 19 (1972), 569 to 575]. He showed that an assignment that beats the unsuccessful cost of uniform probing at one load loses to it at a smaller load. Andrew Yao proved that no assignment has a smaller limiting successful cost [JACM 32 (1985), 687 to 693]. The exact small tables and the simulation were computed for this chapter.
