---
title: Open addressing and linear probing
follows: "6.4"
nodes: ["6.4-def-open", "Theorem 6.4P", "6.4-(44)", "6.4-(42)", "Theorem 6.4K", "6.4-(43)", "6.4-thm-one-empty-cell", "Algorithm 6.4L", "Program 6.4L"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Open addressing and linear probing

### Overview

Open addressing keeps every key in the table itself, with no links. A key that finds its hash cell taken tries other cells in a fixed order, its *probe sequence*. Linear probing is the simplest order: the cells $h,h+1,h+2,\ldots$ taken cyclically. This file defines open addressing, gives the algorithm for linear probing with its invariant and a hand run, proves that the total cost of a set of insertions does not depend on their order, and states the exact mean costs with a table next to the asymptotic formulas $\frac12(1+\frac1{1-\alpha})$ and $\frac12(1+\frac1{(1-\alpha)^2})$.

### The ideas

**The table is the structure.** There are $M$ cells and at most $M-1$ keys, so a search for an absent key always meets an empty cell. A search stops at a cell with the key (success) or at an empty cell (failure), so the empty cell works as the end of a list.

**Runs.** The occupied cells form *runs*, maximal blocks of consecutive occupied cells. A key whose hash cell is in a run must go to the first empty cell after the run, so a long run attracts keys in proportion to its length, and two runs merge when a key fills the cell between them. This is the *primary clustering* of linear probing.

**Order does not matter.** The cells that are occupied, and the total number of steps that the keys took, depend only on how many keys hash to each cell, not on the order of the keys. This lets the analysis count the carries from cell to cell.

### Definitions, results and proofs

**Definition C6.6.4.21 (open addressing, TAOCP Section 6.4).** A table of $M$ cells holds the keys. A *probe sequence* of a key $K$ is a permutation $p_0(K),p_1(K),\ldots,p_{M-1}(K)$ of the cell numbers $\{0,\ldots,M-1\}$ with $p_0(K)=h(K)$. To search for $K$, probe $p_0,p_1,\ldots$ until a cell holds $K$ (success) or is empty (failure). To insert an absent $K$, put it in the empty cell where the search failed. A *linear probe sequence* is $p_j(K)=(h(K)+j)\bmod M$.

Node: 6.4-def-open · Lean: `TAOCP.S6_4.search`

*Explanation.* The insertion rule makes the search rule correct: the cells before the cell of a key in its own sequence were occupied when the key was inserted, and keys never move, so they are still occupied. The search for a key therefore never meets an empty cell before it finds the key.

*Example.* Let $M=5$ and $h(K)=K\bmod5$ with linear probing. Insert $7,12,2$. The key $7$ goes to the cell $2$. The key $12$ has $h=2$, finds the cell $2$ taken, and goes to the cell $3$. The key $2$ probes $2,3$ and goes to the cell $4$. A search for $17$ ($h=2$) probes $2,3,4$ and then $0$, which is empty, so it fails after $4$ probes.

*Example.* Let $M=6$ and $h(K)=K\bmod6$, and insert $11,17,5$ by linear probing. The key $11$ has $h=5$ and goes to the cell $5$. The key $17$ has $h=5$, finds the cell $5$ taken, wraps around and goes to the cell $0$. The key $5$ probes $5,0$ and goes to the cell $1$. The probe sequence of $5$ is $5,0,1,2,3,4$.

**Theorem C6.6.4.22 (order independence; TAOCP Theorem 6.4P).** Let $N<M$ keys with the hash values $a_1,\ldots,a_N$ be inserted into an empty table by linear probing. Both the set of occupied cells and the total displacement $\sum_j(\text{place of key }j-a_j)\bmod M$ are the same for every order in which the keys are inserted. So the mean cost $C_N$ of a successful search, which is $1+{}$(total displacement)${}/N$, does not depend on the order.

Node: Theorem 6.4P · Lean: not yet stated

*Explanation.* The cost $C_N$ is a function of the multiset of hash values. The insertion order only decides which key sits in which cell of a run. This is why the analysis can count the keys that hash to each cell and ignore their order.

*Example.* Let $M=7$ with the hash values $3,3,4$. In the order $3,3,4$ the places are $3,4,5$ and the displacements are $0,1,1$ (total $2$). In the order $4,3,3$ the places are $4,3,5$ and the displacements are $0,0,2$ (total $2$). The occupied set is $\{3,4,5\}$ in both.

*Example.* Let $M=6$ with the hash values $5,5,0$. In the order $5,5,0$ the places are $5,0,1$ with the displacements $0,1,1$. In the order $0,5,5$ the places are $0,5,1$ and the displacements $0,0,2$. Both give the total $2$ and the occupied set $\{5,0,1\}$.

*Proof.* Any order is reached from any other by swaps of two neighbours in the order, so it is enough to show that a swap of the keys $x$ and $y$ (with the hash values $a$ and $b$), inserted one after the other into a table $T$ with an empty cell, changes neither the occupied set nor the total displacement of the two keys. All other keys do not move and are inserted in the same state before and after.

In the table $T$ let $p$ be the first empty cell at or after $a$ and $q$ the first empty cell at or after $b$ (going forward cyclically). If $p\ne q$: the cell $p$ is not on the path from $b$ to $q$, because all cells of that path before $q$ are occupied and $p$ is empty. Likewise $q$ is not on the path from $a$ to $p$. So each key reaches its own cell whatever the order, and the two orders give the same places and the same displacements. If $p=q$: let $p'$ be the first empty cell after $p$. In the order $x,y$ the key $x$ goes to $p$ and $y$ goes to $p'$. In the order $y,x$ the key $y$ goes to $p$ and $x$ goes to $p'$. The occupied sets are equal, $\{p,p'\}$ is added. The displacements are measured forward, and $p$ lies on the path from each of $a,b$ to $p'$, so the total is $(p-a)+(p'-b)$ in the first order and $(p-b)+(p'-a)$ in the second. These are equal. $\square$

*Remark.* This is the proof of the book: it swaps two neighbours in the order of insertion and compares the two cells that they take.

**Proposition C6.6.4.23 (the carry sequence, TAOCP eqs. 6.4(44) and 6.4(45)).** Let $b_j$ be the number of keys with the hash value $j$. A key that is displaced from the cell $j$ to the cell $j+1$ is a *carry* over the pair $(j,j+1)$. Let $c_j$ be the number of carries from $j$ to $j+1$. For $N<M$ the cyclic system below has exactly one solution, and $C_N=1+\frac1N\sum_jc_j$. At the cell $j$ there arrive $b_j+c_{j-1}$ keys, and one stays if at least one arrives, so
$$c_j=\max(0,\ b_j+c_{j-1}-1).$$

Node: 6.4-(44) · Lean: not yet stated

*Explanation.* This is the book's rule (44), written for a walk upward, and the cost (45). The rule looks circular, since $c_{j-1}$ comes from the cell before, around the whole cycle. The uniqueness, which the book leaves to exercise 32, makes it a definition. By Theorem 6.4P the carries, and so $C_N$, depend only on $b_0,\ldots,b_{M-1}$.

*Proof.* The true carries satisfy the rule: at the end, the cell $j$ is occupied if and only if some key arrives there, and all the other arrivals go on to $j+1$. The total displacement is $\sum_jc_j$, because each step of a key forward is a carry over a pair, and a successful search for a key costs its displacement plus one. This gives $C_N$. For the uniqueness, let $c$ be any solution, and write $c_j=b_j+c_{j-1}-1+z_j$, where $z_j=1$ if $b_j+c_{j-1}=0$ and $z_j=0$ otherwise. Add over the $M$ cells of the cycle: the sums of $c_j$ and $c_{j-1}$ cancel, so $0=N-M+\sum_jz_j$, and $\sum_jz_j=M-N\ge1$. So every solution has a cell $j_0$ with $c_{j_0}=0$. Let $c$ and $c'$ be two solutions, and let $c_{j_0}=0$. Then $c'_{j_0}\ge c_{j_0}$. The right side of the rule does not decrease when $c_{j-1}$ grows, so going once around the cycle from $j_0$ gives $c'_j\ge c_j$ for every $j$. The same argument from a zero of $c'$ gives $c_j\ge c'_j$. So $c=c'$. $\square$

*Example.* In the worked run of Algorithm 6.4L below, the counts are $b_3=3$, $b_7=1$, $b_{11}=3$, $b_{12}=2$ and all other $b_j=0$. Start after the empty cell $10$: $c_{11}=2$, $c_{12}=2+2-1=3$, $c_0=3-1=2$, $c_1=1$, $c_2=0$, $c_3=3-1=2$, $c_4=1$, $c_5=0$, $c_7=0$. The sum is $11$, and $C_9=1+11/9=20/9$, as the run found.

*Example.* Let $M=5$ with $b=(0,0,3,0,0)$. Then $c_2=2$, $c_3=1$, $c_4=0$. The sum is $3$, so $C_3=1+3/3=2$.

**Definition C6.6.4.24 (the exact costs, TAOCP eq. 6.4(42)).** For $r\ge0$ put
$$Q_r(M,N)=\sum_{k\ge0}\binom{r+k}{k}\frac{N(N-1)\cdots(N-k+1)}{M^k}.$$

Node: 6.4-(42) · Lean: not yet stated

*Explanation.* The sum stops at $k=N$ because the product has the factor $0$ after that. For $r=0$ the terms are $N^{\underline k}/M^k$ and for $r=1$ they carry the weight $k+1$.

*Example.* $Q_0(5,2)=1+\frac25+\frac{2\cdot1}{25}=\frac{37}{25}$.

*Example.* $Q_1(5,2)=1+2\cdot\frac25+3\cdot\frac{2}{25}=\frac{25+20+6}{25}=\frac{51}{25}$.

**Theorem C6.6.4.25 (mean cost of linear probing; TAOCP Theorem 6.4K).** Let all $M^N$ hash sequences be equally likely, with $N<M$. The mean number of probes of a successful search is $C_N=\frac12\big(1+Q_0(M,N-1)\big)$. The mean number of probes of an unsuccessful search, with a uniform hash value, is $C'_N=\frac12\big(1+Q_1(M,N)\big)$.

Node: Theorem 6.4K · Lean: not yet stated

*Explanation.* Both are exact. With $\alpha=N/M$ and $M$ large they tend to $\frac12(1+\frac1{1-\alpha})$ and $\frac12(1+\frac1{(1-\alpha)^2})$, by the bounds below. At $\alpha=1/2$ a successful search costs $1.5$ probes and a failure $2.5$ probes. At $\alpha=0.9$ they cost about $5.5$ and $50.5$.

*Example.* Let $M=7$ and $N=4$. Then $C_4=\frac12(1+Q_0(7,3))=\frac{881}{686}\approx1.2843$ and $C'_4=\frac12(1+Q_1(7,4))=\frac{5051}{2401}\approx2.1037$. A run over all $7^4=2401$ hash sequences gives the same two fractions.

*Example.* Exact values for $M=13$ next to the asymptotic formulas of the book at $\alpha=N/13$.

| $N$ | $C_N$ exact | $\frac12(1+\frac1{1-\alpha})$ | $C'_N$ exact | $\frac12(1+\frac1{(1-\alpha)^2})$ |
|---|---|---|---|---|
| 3 | 1.0828 | 1.1500 | 1.2895 | 1.3450 |
| 6 | 1.2674 | 1.4286 | 1.8749 | 2.2245 |
| 9 | 1.5907 | 2.1250 | 3.2346 | 5.7812 |
| 10 | 1.7551 | 2.6667 | 4.0690 | 9.8889 |
| 11 | 1.9655 | 3.7500 | 5.2600 | 21.6250 |
| 12 | 2.2400 | 7.0000 | 7.0000 | 85.0000 |

For a small table the asymptotic formulas are poor. For larger tables they improve, as the next table shows.

| $M$ | $\alpha$ | $C_N$ exact | $\frac12(1+\frac1{1-\alpha})$ | $C'_N$ exact | $\frac12(1+\frac1{(1-\alpha)^2})$ |
|---|---|---|---|---|---|
| 100 | 0.50 | 1.4635 | 1.5000 | 2.3952 | 2.5000 |
| 100 | 0.75 | 2.2665 | 2.5000 | 6.7034 | 8.5000 |
| 100 | 0.90 | 3.7471 | 5.5000 | 19.6987 | 50.5000 |
| 1000 | 0.50 | 1.4960 | 1.5000 | 2.4882 | 2.5000 |
| 1000 | 0.75 | 2.4693 | 2.5000 | 8.2305 | 8.5000 |
| 1000 | 0.90 | 5.1014 | 5.5000 | 41.0123 | 50.5000 |
| 1000 | 0.95 | 8.3603 | 10.5000 | 110.1039 | 200.5000 |

*Plan of the proof.* Count the sequences by the runs they leave. Write $f(M,N)$ for the count of hash sequences that leave the cell $0$ empty, and $g(M,N,k)$ the number that leave the cell $0$ empty, the cells $1,\ldots,k$ occupied and the cell $k+1$ empty. Find $f$ by symmetry and $g$ from $f$ by splitting the keys into two groups. Express the cost of a failure by the sizes of the runs, and sum. The last summation is an identity between sums of products of powers, which is the part not proved here.

*Proof.* (1) By rotating all hash values by one cell, the sequences that leave the cell $0$ empty correspond one to one to those that leave the cell $s$ empty, for each $s$. A sequence leaves exactly $M-N$ cells empty. Adding over the cells, $M\,f(M,N)=(M-N)M^N$, so $f(M,N)=(M-N)M^{N-1}$ for $N\ge1$, and $f(M,0)=1$.

(2) Take a sequence counted by $g(M,N,k)$. The keys that end in the cells $1,\ldots,k$ are exactly $k$ keys, and they have the hash values in $1..k$ (a key with a hash value outside has to pass the empty cells $0$ or $k+1$, which it does not). Those $k$ keys, alone, behave as the keys of a cyclic table with the $k+1$ cells $0,\ldots,k$ that leave the cell $0$ empty, so they form one of $f(k+1,k)$ sequences. The other $N-k$ keys have the hash values in $k+2,\ldots,M-1$ (hash value $0$ or $k+1$ would fill those cells, and a value in $1..k$ belongs to the first group). They behave as the keys of a cyclic table of the $M-k-1$ cells $k+1,\ldots,M-1$ that leave the cell $k+1$ empty, so they form one of $f(M-k-1,N-k)$ sequences. The two groups can be interleaved in $\binom Nk$ ways. So
$$g(M,N,k)=\binom Nk f(k+1,k)\,f(M-k-1,N-k).$$

(3) Now let $N\le M-2$. Fix a sequence and an empty cell $e$. Let $j(e)$ be the length of the run of occupied cells that ends just before $e$, so that the cells $e-j,\ldots,e-1$ are occupied and the cell $e-j-1$ is empty. A search starts at the cell $e-t$ ($0\le t\le j$) exactly when its hash value is $e-t$ and the next empty cell is $e$. It probes $t+1$ cells. So the starts that end at $e$ cost $1+2+\cdots+(j+1)=\frac{(j+1)(j+2)}2$ probes in total. Every start ends at exactly one empty cell. Hence the total over the $M$ possible hash values is $\sum_{e\text{ empty}}\frac{(j(e)+1)(j(e)+2)}2$. A pair (sequence, empty cell $e$ with $j(e)=j$) is a rotation of a sequence counted by $g(M,N,j)$ (the cell $e-j-1$ goes to $0$), and each of the $M$ rotations gives a different pair. So the number of such pairs is $M\,g(M,N,j)$. Divide by $M$ for the uniform hash value and by $M^N$ for the mean over the sequences:
$$C'_N=\frac1{M^N}\sum_{j=0}^N\frac{(j+1)(j+2)}2\,g(M,N,j).$$

(4) The sum on the right of the last line, with $f$ and $g$ from (1) and (2), equals $\frac12(1+Q_1(M,N))$. This is an identity of Abel type between sums of products of powers. The book leaves its proof to exercise 27 of Section 6.4, and it is not repeated here. It was checked in exact arithmetic for all $2\le M\le40$ and $0\le N\le M-2$. For $N=M-1$ the proposition below proves $C'_N=(M+1)/2$ directly, and $Q_1(M,M-1)=M$ was checked in the same range.

(5) The insertion of the key number $n+1$ into a table of $n$ keys probes the cells of an unsuccessful search for its hash value, and no key moves later. So the successful cost of that key is the failure cost at the moment of its insertion, and its mean is $C'_n$. Hence $C_N=\frac1N\sum_{n=0}^{N-1}C'_n=\frac1{2N}\sum_{n=0}^{N-1}\big(1+Q_1(M,n)\big)$. Since $\sum_{n=0}^{N-1}n^{\underline k}=\frac{N^{\underline{k+1}}}{k+1}$,
$$\sum_{n=0}^{N-1}Q_1(M,n)=\sum_{k\ge0}(k+1)\frac{N^{\underline{k+1}}}{(k+1)M^k}=N\sum_{k\ge0}\frac{(N-1)^{\underline k}}{M^k}=N\,Q_0(M,N-1).$$
Therefore $C_N=\frac12\big(1+Q_0(M,N-1)\big)$. $\square$

*Remark.* The only step taken from the exercise is the evaluation (4). All other steps are proved above. The two formulas were also checked by running every hash sequence of $M^N$ for $(M,N)=(5,4),(6,3),(6,5),(7,4)$, and the fractions agree.

**Proposition C6.6.4.26 (bounds and the limit, TAOCP eq. 6.4(43)).** For $N=\alpha M$ with $0<\alpha<1$,
$$\frac1{(1-\alpha)^{r+1}}-\frac1M\binom{r+2}2\frac{\alpha}{(1-\alpha)^{r+3}}\le Q_r(M,\alpha M)\le\frac1{(1-\alpha)^{r+1}} .$$

Node: 6.4-(43) · Lean: not yet stated

*Explanation.* The upper bound makes the asymptotic formulas upper bounds, and the lower bound shows that the error is $O(1/M)$ for a fixed $\alpha<1$. The bounds give no information near $\alpha=1$.

*Example.* For $r=1$, $M=100$, $N=75$: $10.24\le Q_1\le16$, and the exact value is $12.4069$.

*Example.* For $r=0$, $M=100$, $N=75$: $3.52\le Q_0\le4$, and the exact value is $3.6497$.

*Proof.* Put $N^{\underline k}=N(N-1)\cdots(N-k+1)$. Each factor is at most $N$, so $N^{\underline k}\le N^k$. Also $N^{\underline k}\ge N^k-\binom k2N^{k-1}$. For $k\le N$ write $N^{\underline k}=N^k\prod_{i<k}(1-x_i)$ with $x_i=i/N$ in $[0,1]$. By induction on the number of factors, $\prod_i(1-x_i)\ge1-\sum_ix_i$ for numbers $x_i$ in $[0,1]$: if $P\ge1-S$ and $0\le x\le1$, then $P(1-x)\ge(1-S)(1-x)\ge1-S-x$ when $1-S\ge0$, and $P(1-x)\ge0>1-S-x$ when $1-S<0$. Since $\sum_{i<k}x_i=\binom k2/N$, this gives the bound. For $k>N$ the product is $0$, and the right side is $N^{k-1}\big(N-\binom k2\big)\le0$, because $\binom k2\ge\binom{N+1}2\ge N$. Divide by $M^k$ and multiply by $\binom{r+k}k$: with $N=\alpha M$,
$$\sum_k\binom{r+k}k\alpha^k-\frac\alpha M\sum_k\binom{r+k}k\binom k2\alpha^{k-2}\le Q_r\le\sum_k\binom{r+k}k\alpha^k.$$
The first sum is $(1-\alpha)^{-r-1}$. For the second use $\binom{r+k}k\binom k2=\binom{r+2}2\binom{r+k}{k-2}$ and $\sum_k\binom{r+k}{k-2}\alpha^{k-2}=(1-\alpha)^{-r-3}$. $\square$

**Proposition C6.6.4.27 (a table with one empty cell, TAOCP Section 6.4).** If $N=M-1$, then $C'_N=(M+1)/2$ whatever the hash values.

Node: 6.4-thm-one-empty-cell · Lean: not yet stated

*Explanation.* The case $\alpha\to1$ is not covered by the bounds, and this exact value shows how slow linear probing gets. For the same $N$ the successful search costs $\frac12(1+Q_0(M,M-1))$, which is about $\sqrt{\pi M/8}$.

*Example.* For $M=13$ and $N=12$ the value is $7$, which is the last row of the table above.

*Example.* For $M=1000$ and $N=999$ the exact mean of a successful search is $19.6708$, and $\sqrt{\pi M/8}=19.8166$.

*Proof.* Let $e$ be the empty cell. A search from the hash cell $h$ probes $(e-h)\bmod M+1$ cells. For a uniform $h$ the number $(e-h)\bmod M$ is uniform on $0,\ldots,M-1$, with the mean $(M-1)/2$. $\square$

### Algorithms and programs

**Algorithm C6.6.4.28 (linear probing: search and insert, after TAOCP Algorithm 6.4L).** Input: the table `T[0..M-1]` (empty cells hold `nil`), the number $N$ of occupied cells with $N<M$, a key $K$ and the hash function $h$. Output: the cell of $K$. If $K$ was absent, it is inserted, and $N$ grows by $1$.

Node: Algorithm 6.4L · Lean: `TAOCP.S6_4.probeL` (partial)

*The idea.* Walk forward from $h(K)$ over occupied cells. The first empty cell is the place of $K$ if $K$ is absent.

*The steps.*

```text
function lp_search_insert(K):
    i <- h(K)
    while T[i] != nil:
        if T[i] = K: return i               // found
        i <- (i + 1) mod M
    if N = M - 1: error "table full"
    T[i] <- K; N <- N + 1
    return i
```

*Invariant.* All the cells from $h(K)$ up to the cell before $i$ (cyclically) hold keys other than $K$. At least one cell is empty (because $N\le M-1$), so the loop ends after at most $M$ steps. The book's Algorithm 6.4L walks downward, from $h(K)$ to $h(K)-1$ and so on. The two directions are mirror images, and they have the same costs.

*A worked run.* Take $M=13$ and $h(K)=K\bmod13$. Insert, in this order, $11,24,37,12,25,3,16,29,7$. The hash values are $11,11,11,12,12,3,3,3,7$.

| key | hash | cells probed | placed in | probes |
|---|---|---|---|---|
| 11 | 11 | 11 | 11 | 1 |
| 24 | 11 | 11, 12 | 12 | 2 |
| 37 | 11 | 11, 12, 0 | 0 | 3 |
| 12 | 12 | 12, 0, 1 | 1 | 3 |
| 25 | 12 | 12, 0, 1, 2 | 2 | 4 |
| 3 | 3 | 3 | 3 | 1 |
| 16 | 3 | 3, 4 | 4 | 2 |
| 29 | 3 | 3, 4, 5 | 5 | 3 |
| 7 | 7 | 7 | 7 | 1 |

The final table is

| cell | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| key | 37 | 12 | 25 | 3 | 16 | 29 | | 7 | | | | 11 | 24 |

There are two runs: the cells $11,12,0,1,2,3,4,5$ (length $8$, it wraps around the end of the table) and the cell $7$ (length $1$). The key $37$ shows the wrap. The insertion cost of a key equals the cost of a later successful search for it, because no key moves: the nine searches cost $1,2,3,3,4,1,2,3,1$ probes, in total $20$, so $C=20/9\approx2.222$. A search for an absent key whose hash value is $h$ costs the distance from $h$ to the next empty cell plus one. For $h=0,1,\ldots,12$ the costs are $7,6,5,4,3,2,1,2,1,1,1,9,8$, so $C'=50/13\approx3.846$.

*Cost.* One probe per cell tested. The next results give the mean over all hash sequences.


**Program C6.6.4.29 (linear probing in MIX, TAOCP Program 6.4L).** The book's program carries out the search and the insertion of Algorithm 6.4L on MIX. It probes downward from $h(K)$ and wraps from the cell $0$ to the cell $M-1$.

Node: Program 6.4L · Lean: not yet stated

*Cost.* The book counts $C$, the number of probes, $S$, which is $1$ for a success, and $E$, which is $1$ when the walk makes one extra probe of the word just below the table before it wraps. A search takes $(7C+9E+21-4S)u$, and an insertion takes $8u$ more. The mean of $E$ is $(C-1)/M$, which is small for a large table. With $E$ left out and the means of Theorem 6.4K, a successful search takes about $(7C_N+17)u$ and a failure about $(7C'_N+21)u$. At $\alpha=1/2$ the limits $C_N\to1.5$ and $C'_N\to2.5$ give about $27.5u$ and $38.5u$. The direction of the walk does not change the means, so the upward algorithm above has the same $C_N$ and $C'_N$.

### The exercises

The table of all $78$ exercises of Section 6.4 is in the last file of this chapter.

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V3/S6_4.lean`, in the namespace `TAOCP.S6_4`. Every statement in it is proved, with no `sorry`. It models open addressing with the cells `ZMod M`, a table as a map `ZMod M → Option α`, and a probe sequence `p k t` for each key. The functions `TAOCP.S6_4.search`, `TAOCP.S6_4.put` and `TAOCP.S6_4.build` follow Algorithms L and D. Linear probing is the probe sequence `TAOCP.S6_4.probeL h`, which tries the cells $h(k)-t$. The invariant `TAOCP.S6_4.Good` says that every key sits at a cell of its own sequence and that all earlier cells of the sequence are occupied. The induction `TAOCP.S6_4.build_spec` shows that insertion keeps it. From it the file proves that after at most $M$ insertions a search succeeds exactly for the keys inserted (`TAOCP.S6_4.algL_found_iff`), and that an absent key ends at an empty cell while the table is not full (`TAOCP.S6_4.algL_vacant`). The model fills all $M$ cells, so the overflow rule of Algorithm L at $N=M-1$ is not modelled. For the counting of hash sequences, the number of sequences of $N$ addresses that leave cell $0$ empty satisfies $M f(M,N)=(M-N)M^N$ (`TAOCP.S6_4.lp_empty_count_mul`), and as a probability $f(M,N)=(1-N/M)M^N$ (`TAOCP.S6_4.lp_empty_prob`). Theorem 6.4P, the carry sequence, Theorem 6.4K and the programs are not stated. The Node lines of this section that have no Lean name say "not yet stated". The other parts say what else the file has: deletion in the fourth part and uniform probing in the fifth.

### Notes and history

Gene Amdahl proposed open addressing with linear probing at IBM in the early 1950s, for an assembler for the IBM 701. A. P. Ershov found it again in 1957. W. W. Peterson named open addressing in 1957, and he noticed the order independence of Theorem P. G. Schay and W. G. Spruth gave an approximate analysis in 1962. The author of TAOCP derived the exact formulas of Theorem K in 1962. The first correct published analyses were by A. G. Konheim and B. Weiss (1966) and by V. Podderjugin (1968).
