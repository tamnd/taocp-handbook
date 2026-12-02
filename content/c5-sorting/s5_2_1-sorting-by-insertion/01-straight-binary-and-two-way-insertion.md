---
title: Straight, binary and two-way insertion
follows: "5.2.1"
nodes: [5.2.1-def-insertion, 5.2.1-def-minima, 5.2.1-alg-straight, 5.2.1-thm-straight-cost, 5.2.1-alg-binary, 5.2.1-thm-binary-cost, 5.2.1-alg-two-way, 5.2.1-thm-two-way-moves]
sources: [Knu98]
reads_with: []
requires: [P3, C5.5.1, C5.5.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Straight, binary and two-way insertion

### Overview

Straight insertion is the sort that most people use for a hand of cards. The first $j-1$ records are already in order. The next record is compared with its left neighbours, from right to left, and each record larger than it moves one place to the right. When the scan stops, the new record goes into the gap. Each move removes exactly one inversion, so the number of moves of the whole sort is the number of inversions of the input. This is why Section 5.1.1 comes before this section.

Straight insertion is the right method for short files and for files that are nearly in order. Two changes make it faster in some cases. Binary insertion finds the place of the new record by a binary search, so that the number of comparisons falls from about $N^2/4$ to about $N\lg N$, but the number of moves does not change. Two-way insertion lets the sorted block grow at both ends of a circular area, so that a new record can shift the records on either side of its place. If each record shifts the shorter side, the mean number of moves falls from about $N^2/4$ to about $N^2/8$. The variant of this chapter chooses the side by comparing with the first record, and it makes about $N^2/6$ moves.

### The ideas

**One invariant.** After the insertion of record $j$, the first $j$ records are a sorted copy of the first $j$ input records. The insertion of record $j$ is one pass of a small loop, and all the work is in this loop.

**Moves are inversions.** Record $j$ moves the records that are larger than it and stand to its left. So the moves of the pass for $j$ are the inversions of record $j$ with the earlier records, and the total is the number $B$ of inversions of the input.

**Comparisons are moves plus one.** A pass that moves $m$ records makes $m$ comparisons that find a larger record, and one more that finds a smaller or equal record. The one more is missing when the new record goes to the front and the scan runs off the file. The records that go to the front are the left-to-right minima. So the comparisons are $B+(N-1)-A$, where $A$ is the number of these records after the first.

**Binary search.** The sorted part of the file allows a search that halves the range at each comparison. The search finds the place of record $j$ with $\lceil\lg j\rceil$ comparisons at most. The records behind the place still have to move one step, so the moves are the same as in straight insertion.

**Two sides.** If the first record is kept as a pivot, each later record goes to the side of the pivot where it belongs. The two sides are sorted blocks that grow away from the pivot, and a record shifts only the records of its own side.

### Definitions, results and proofs

**Definition C5.5.2.1.1 (insertion sort, TAOCP Section 5.2.1).** An insertion sort of records $R_1,\ldots,R_N$ with keys $K_1,\ldots,K_N$ is a method that, for $j=2,\ldots,N$, takes the sorted copy of $R_1,\ldots,R_{j-1}$ and puts $R_j$ into it. It is stable when $R_j$ goes behind all records with a key equal to $K_j$.

Node: 5.2.1-def-insertion · Lean: `TAOCP.S5_2_1.ins`, `TAOCP.S5_2_1.isort`

*Explanation.* The definition fixes the order in which the records are taken. Other orders are possible, but they are not insertion sorts in this section.

*Example 1.* Take the keys $40,25,40,10$, and call the two records with key $40$ the first and the third. The sorted copy of the first record is $40_1$. Inserting the second record gives $25,40_1$. Inserting the third gives $25,40_1,40_3$, since a stable method puts the new $40$ behind the old one. Inserting the fourth gives $10,25,40_1,40_3$.

*Example 2.* Take the keys $3,1,2$. The sorted copies are $3$, then $1,3$, then $1,2,3$.

**Definition C5.5.2.1.2 (new minima and inversions of a key sequence, added by C5).** For keys $K_1,\ldots,K_N$, a position $j\ge2$ is a new minimum if $K_j<K_i$ for all $i<j$. The number of new minima is $A$. The number of inversions is $B$, the number of pairs $i<j$ with $K_i>K_j$.

Node: 5.2.1-def-minima · Lean: `TAOCP.S5_2_1.invs` (partial)

*Explanation.* Position $1$ is not counted, since it has no earlier key. The quantity $A$ is the number of records that go to the front of the sorted part.

*Example 1.* For the keys $37,12,48,20,25,6,31$ the new minima are the positions $2$ (the key $12$) and $6$ (the key $6$), so $A=2$. The file has $12$ inversions, so $B=12$.

*Example 2.* For the keys $1,2,3$ there is no new minimum and no inversion, so $A=B=0$. For $3,2,1$ the positions $2$ and $3$ are new minima, so $A=2$, and $B=3$.

**Theorem C5.5.2.1.3 (the cost of straight insertion, TAOCP Section 5.2.1).** Straight insertion of $N$ distinct keys moves $B$ records in the scan loops, and it makes $B+(N-1)-A$ comparisons of keys. The smallest cost is $N-1$ comparisons and no move, for a sorted file. The largest cost is $\binom N2$ comparisons and $\binom N2$ moves, for the reversed file. For a random order of the keys, with all $N!$ orders equally likely, $$E[B]=\frac{N(N-1)}4,\qquad E[A]=H_N-1,\qquad E[B+N-1-A]=\frac{N(N-1)}4+N-H_N,$$ and $\operatorname{Var}(B)=N(N-1)(2N+5)/72$.

Node: 5.2.1-thm-straight-cost · Lean: `TAOCP.S5_2_1.moves_eq_invs`, `TAOCP.S5_2_1.moves_ofFn`, `TAOCP.S5_2_1.mean_moves`, `TAOCP.S5_2_1.two_mul_moves_le` (partial)

*Explanation.* The mean number of comparisons is about $N^2/4$, and the standard deviation of $B$ is about $N^{3/2}/6$. So for large $N$ the cost of a single sort is close to its mean, and the method is slow for large files.

*Example 1.* For $N=7$ the mean number of comparisons is $42/4+7-H_7$. Since $H_7=363/140\approx2.593$, this is $10.5+7-2.593=14.907$. The input $37,12,48,20,25,6,31$ costs $16$, a little above the mean.

*Example 2.* For $N=3$ the six orders $123,132,213,231,312,321$ have the pairs $(B,A)$ equal to $(0,0)$, $(1,0)$, $(1,1)$, $(2,1)$, $(2,1)$ and $(3,2)$. The sum of $B$ is $9$ and the sum of $A$ is $5$, so the means are $3/2$ and $5/6$. The formulas give $3\cdot2/4=3/2$ and $H_3-1=5/6$. The comparisons $B+2-A$ are $2,3,2,3,3,3$ with the mean $8/3$, and the formula gives $3/2+3-11/6=8/3$.

*Proof.* Pass $j$ scans left from position $j-1$ and moves each earlier key that is larger than $K_j$, until it meets a smaller key or the front. So the pass has as many moves as there are larger earlier keys. If some earlier key is smaller, the pass makes one comparison for each larger key and one for the smaller key that stops it. If no earlier key is smaller, the pass makes one comparison for each earlier key, all of them larger, and then it runs off the front without another comparison. The second case is exactly the new minimum. Summing the moves over $j$ gives $B$. Summing the comparisons gives $B+(N-1)$, from one extra comparison in each of the $N-1$ passes, minus one for each new minimum, which gives $B+(N-1)-A$.

For the extreme cases, pass $j$ makes at most $j-1$ comparisons, since there are $j-1$ earlier records, so the total is at most $\binom N2$. A reversed file reaches it: all $\binom N2$ pairs are inversions, every position is a new minimum, and $B+(N-1)-A=\binom N2+(N-1)-(N-1)$. A sorted file has $B=0$ and $A=0$, which gives $N-1$ comparisons, and every pass needs at least one comparison.

For the means, the mean of $B$ is $N(N-1)/4$ by the theorem of Section 5.1.1 on the mean number of inversions, and the same theorem gives the variance. Position $j$ is a new minimum when $K_j$ is the least of $K_1,\ldots,K_j$. This holds for $1$ of the $j$ equally likely places of the least key, so the probability is $1/j$, and $E[A]=\sum_{j=2}^N1/j=H_N-1$. The mean of the comparisons follows by linearity. $\square$

The exact values for small $N$ were computed by running the sort on all $N!$ orders, with exact fractions. They agree with the formulas.

| $N$ | $E[B]$ | $E[A]$ | $E[B+N-1-A]$ | $\operatorname{Var}(B)$ |
|---|---|---|---|---|
| 2 | 1/2 | 1/2 | 1 | 1/4 |
| 3 | 3/2 | 5/6 | 8/3 | 11/12 |
| 4 | 3 | 13/12 | 59/12 | 13/6 |
| 5 | 5 | 77/60 | 463/60 | 25/6 |
| 6 | 15/2 | 29/20 | 221/20 | 85/12 |
| 7 | 21/2 | 223/140 | 2087/140 | 133/12 |
| 8 | 14 | 481/280 | 5399/280 | 49/3 |

**Theorem C5.5.2.1.4 (binary insertion, TAOCP Section 5.2.1).** Let the place of $K_j$ among the sorted $K_1,\ldots,K_{j-1}$ be found by the binary search of the algorithm below. This search makes at most $\lceil\lg j\rceil$ comparisons, and no method that compares $K_j$ with the sorted keys makes fewer in the worst case. The worst-case number of comparisons of the whole sort is $$\sum_{j=2}^N\lceil\lg j\rceil=N\lceil\lg N\rceil-2^{\lceil\lg N\rceil}+1.$$ The number of moves of records is the same as in straight insertion.

Node: 5.2.1-thm-binary-cost · Lean: not yet stated

*Explanation.* With $\theta=\lceil\lg N\rceil-\lg N$ the sum is $N\lg N+N(\theta-2^\theta)+1$, and $\theta-2^\theta$ lies between $-1$ and $-0.91393$, so the sum lies between $N\lg N-N+1$ and $N\lg N-0.9139N+1$. The moves are not reduced, so for records that are long the method still takes about $N^2/4$ moves on average.

*Example 1.* For $N=8$ the sum is $1+2+2+3+3+3+3=17$, and the formula gives $8\cdot3-8+1=17$.

*Example 2.* For $N=10$ the sum is $17+4+4=25$, since $\lceil\lg9\rceil=\lceil\lg10\rceil=4$. The formula gives $10\cdot4-16+1=25$.

*Proof.* There are $j$ places for $K_j$, so a decision tree for the search has at least $j$ leaves and depth at least $\lceil\lg j\rceil$. This is the lower bound. For the upper bound, let the search range have $s$ places. The search compares with the middle key, and the two parts that remain have $\lceil s/2\rceil$ and $\lfloor s/2\rfloor$ places. Let $D(s)$ be the largest number of comparisons for $s$ places. Then $D(1)=0$ and $D(s)=1+D(\lceil s/2\rceil)$ for $s\ge2$. By induction $D(s)=\lceil\lg s\rceil$: for $s\ge2$, $\lceil\lg\lceil s/2\rceil\rceil=\lceil\lg s\rceil-1$, since $2^{k-1}<s\le2^k$ gives $2^{k-2}<s/2\le2^{k-1}$. So the search takes $\lceil\lg j\rceil$ comparisons at most.

For the sum, put $m=\lceil\lg N\rceil$. The integers $j$ with $\lceil\lg j\rceil=k$ are $2^{k-1}<j\le2^k$, which are $2^{k-1}$ integers, for $k\le m-1$. The integers with $k=m$ are $2^{m-1}<j\le N$, which are $N-2^{m-1}$ integers. So the sum is $\sum_{k=1}^{m-1}k\,2^{k-1}+m(N-2^{m-1})$. Since $\sum_{k=1}^{m-1}k\,2^{k-1}=(m-2)2^{m-1}+1$, the sum is $(m-2)2^{m-1}+1+mN-m2^{m-1}=mN-2^m+1$. The moves are the records behind the place, which are the larger earlier records, as in straight insertion. $\square$

Exact values of the worst-case count are in the table. The last column is the least possible number of comparisons for any method on the worst input, $\lceil\lg N!\rceil$, computed from the factorial.

| $N$ | $\sum\lceil\lg j\rceil$ | $\lceil\lg N!\rceil$ | mean for straight insertion | most for straight insertion |
|---|---|---|---|---|
| 8 | 17 | 16 | 19.3 | 28 |
| 16 | 49 | 45 | 72.6 | 120 |
| 100 | 573 | 525 | 2569.8 | 4950 |
| 1000 | 8977 | 8530 | 250742.5 | 499500 |

**Theorem C5.5.2.1.5 (moves of two-way insertion, added by C5).** Let two-way insertion sort $N$ distinct keys, with the first key as the pivot. The number of moves of records is the number of inversions among the keys larger than the pivot, plus the number of pairs among the keys smaller than the pivot that arrive in increasing order. For a random order of the keys the mean is $(N-1)(N-2)/6$.

Node: 5.2.1-thm-two-way-moves · Lean: not yet stated

*Explanation.* Straight insertion has the mean $N(N-1)/4$ moves. The ratio of the two means tends to $2/3$, so the variant with a fixed pivot saves one third of the moves. The theorem counts moves only.

*Example 1.* For $N=3$ the means are $1/3$ for two-way and $3/2$ for straight insertion. The six orders $123,132,213,231,312,321$ give $0,1,0,0,1,0$ moves of the two-way method, so the mean is $2/6=1/3$. For $132$ the keys $3,2$ above the pivot $1$ are an inversion. For $312$ the keys $1,2$ below the pivot $3$ arrive in increasing order.

*Example 2.* For $N=8$ the mean is $7\cdot6/6=7$, against $14$ for straight insertion. The exact means found by running the method on all orders for $N=2,\ldots,8$ are $0,1/3,1,2,10/3,5,7$, and the formula gives the same.

*Proof.* A key larger than the pivot goes to the upper block, and it shifts the earlier keys of the upper block that are larger than it, so each such pair is an inversion. A key smaller than the pivot goes to the lower block and shifts the earlier keys of the lower block that are smaller, so each such pair arrives in increasing order. This is the first claim. If the pivot has rank $r$ among the $N$ keys, the upper block gets $a=N-r$ keys and the lower block $b=r-1$ keys, and each block receives its keys in a random relative order. A random order of $m$ keys has $m(m-1)/4$ inversions in the mean, and the same mean number of increasing pairs, since reversing the order exchanges the two kinds of pair. So the mean number of moves is $(a(a-1)+b(b-1))/4$. All ranks $r$ are equally likely, so $a$ takes each value $0,\ldots,N-1$ once, and $b=N-1-a$. Then $$\frac1N\sum_{a=0}^{N-1}\frac{a(a-1)+b(b-1)}4=\frac1{2N}\sum_{a=0}^{N-1}a(a-1)=\frac1{2N}\cdot\frac{N(N-1)(N-2)}3=\frac{(N-1)(N-2)}6.\ \square$$

**The shorter side (added by the handbook).** Let each new record go into the circular block and shift the records on the shorter side of its place. For a random order of $N$ distinct keys the mean number of moves is $$\sum_{j=2}^N\frac1j\Bigl\lfloor\frac{(j-1)^2}4\Bigr\rfloor=\frac{N^2}8+O(N).$$

*Proof.* When record $j$ arrives, the number $k$ of smaller keys among the $j-1$ earlier ones is uniform on $0,\ldots,j-1$, and the shorter side has $\min(k,j-1-k)$ records. For $m=j-1$, $\sum_{k=0}^m\min(k,m-k)=\lfloor m^2/4\rfloor$: for even $m=2h$ the sum is $2\binom h2+h=h^2$, and for odd $m=2h+1$ it is $2\binom{h+1}2=h^2+h$. Each term $\lfloor(j-1)^2/4\rfloor/j$ differs from $j/4$ by $O(1)$, and $\sum_{j\le N}j/4=N^2/8+O(N)$. $\square$

For $N=4,5,6,7$ the means are $5/6,49/30,79/30,823/210$, the same as by running the rule on all orders, against $1,2,10/3,5$ for the fixed pivot. For $N=1000$ the mean is $124626.0$, against $166167$ for the fixed pivot and $249750$ for straight insertion.

### Algorithms and programs

**Algorithm C5.5.2.1.6 (straight insertion, TAOCP Section 5.2.1).** Input: records $R_1,\ldots,R_N$ in an array with keys $K_1,\ldots,K_N$. Output: the array in order, with equal keys in input order.

Node: 5.2.1-alg-straight · Lean: `TAOCP.S5_2_1.isort`, `TAOCP.S5_2_1.isort_sorted`, `TAOCP.S5_2_1.isort_perm`, `TAOCP.S5_2_1.isort_filter_key` (partial)

*The idea.* Take the records from left to right. Lift record $j$ out of the array, shift each larger record of the sorted prefix one place right, and drop the lifted record into the gap.

*The steps.*

```text
for j <- 2 to N:
    x <- R[j]
    i <- j - 1
    while i >= 1 and K(R[i]) > K(x):
        R[i + 1] <- R[i]
        i <- i - 1
    R[i + 1] <- x
```

*A worked run.* Take the keys $37,12,48,20,25,6,31$. The table gives, for each $j$, the prefix after the pass and the work of the pass.

| $j$ | prefix after the pass | comparisons | moves |
|---|---|---|---|
| 2 | 12 37 | 1 | 1 |
| 3 | 12 37 48 | 1 | 0 |
| 4 | 12 20 37 48 | 3 | 2 |
| 5 | 12 20 25 37 48 | 3 | 2 |
| 6 | 6 12 20 25 37 48 | 5 | 5 |
| 7 | 6 12 20 25 31 37 48 | 3 | 2 |

The totals are $16$ comparisons and $12$ moves. The file has $B=12$ inversions and $A=2$ new minima, and $B+(N-1)-A=12+6-2=16$, as the Theorem on the cost says.

*Correctness.* Invariant: before the pass for $j$, the positions $1,\ldots,j-1$ hold the records $R_1,\ldots,R_{j-1}$ in stable sorted order. The invariant holds for $j=2$ since one record is sorted. In the pass, the loop moves the records with a key larger than $K(x)$, which are a suffix of the sorted prefix, and it stops at the last record that is not larger. The gap lies right behind this record and before all larger records. So $x$ stands behind all records with an equal key, the prefix is sorted, and the order of equal keys is kept. At the end $j=N+1$ and the whole array is sorted.

*Cost.* The Theorem on the cost gives $B+(N-1)-A$ comparisons and $B$ moves in the loop, plus $2(N-1)$ moves for the lifted record, which is a fixed cost. In the mean the sort makes $N(N-1)/4+N-H_N$ comparisons. When the test "$i\ge1$" is costly, a sentinel record with the smallest possible key in position $0$ removes it.

**Algorithm C5.5.2.1.7 (binary insertion, TAOCP Section 5.2.1).** Input and output as for straight insertion.

Node: 5.2.1-alg-binary · Lean: not yet stated

*The idea.* Find the place by a binary search in the sorted prefix, then shift the records behind the place and store the new record.

*The steps.*

```text
for j <- 2 to N:
    x <- R[j]
    lo <- 1;  hi <- j                        # the place is in lo..hi
    while lo < hi:
        m <- floor((lo + hi) / 2)            # m < j, so R[m] is in the prefix
        if K(x) < K(R[m]): hi <- m
        else:               lo <- m + 1
    for i <- j - 1 downto lo:  R[i + 1] <- R[i]
    R[lo] <- x
```

*A worked run.* Take the keys $37,12,48,20,25,6,31$.

| $j$ | key | place found | comparisons | prefix after the pass |
|---|---|---|---|---|
| 2 | 12 | 1 | 1 | 12 37 |
| 3 | 48 | 3 | 1 | 12 37 48 |
| 4 | 20 | 2 | 2 | 12 20 37 48 |
| 5 | 25 | 3 | 2 | 12 20 25 37 48 |
| 6 | 6 | 1 | 3 | 6 12 20 25 37 48 |
| 7 | 31 | 5 | 3 | 6 12 20 25 31 37 48 |

The total is $12$ comparisons, against $16$ for straight insertion on the same keys. The number of moves is still $12$, the number of inversions.

*Correctness.* Invariant of the search: the place of $x$ in the sorted prefix is always in $lo..hi$, that is, the records at positions below $lo$ are not larger than $x$ and the records at positions from $hi$ up are larger than $x$. At the start $lo=1$ and $hi=j$ and the claim is empty. If $K(x)<K(R_m)$ then $R_m$ and all records behind it are larger, so $hi=m$ keeps the claim. Otherwise $R_m$ and all records before it are not larger, so $lo=m+1$ keeps it. Each step shrinks the range, so the search ends with $lo=hi$, which is the place behind all records that are not larger. This makes the sort stable. The invariant of the sort is the same as for straight insertion.

*Cost.* The search takes between $\lfloor\lg j\rfloor$ and $\lceil\lg j\rceil$ comparisons for record $j$. The total is at most $N\lceil\lg N\rceil-2^{\lceil\lg N\rceil}+1$ by the Theorem on binary insertion. The shift takes $j-lo$ moves, which is the number of larger earlier records, so the total is $B$ moves again.

**Algorithm C5.5.2.1.8 (two-way insertion with a fixed pivot, a variant added by the handbook of the method of TAOCP Section 5.2.1).** Input: records $R_1,\ldots,R_N$ with distinct or equal keys. Output: the records in order in a circular array $S$ of $N$ cells.

Node: 5.2.1-alg-two-way · Lean: not yet stated

*The idea.* Put $R_1$ into a cell of the circular array $S$ as the pivot. The sorted records fill a block of consecutive cells, from cell $first$, with $size$ cells. A record not smaller than the pivot is inserted at the right end of the block, and it shifts the larger records one cell to the right. A record smaller than the pivot is inserted at the left end, before $first$, and it shifts the records that are not larger one cell to the left. The cell indices are taken modulo $N$. The method of Section 5.2.1 shifts the shorter side instead; the fixed pivot makes the choice of the side one comparison, and it gives the exact count of Theorem C5.5.2.1.5.

*The steps.*

```text
S[0] <- R[1];  first <- 0;  size <- 1;  p <- K(R[1])
for j <- 2 to N:
    x <- R[j]
    if K(x) >= p:
        i <- (first + size) mod N                    # the free cell at the right end
        while i != first and K(S[(i - 1) mod N]) > K(x):
            S[i] <- S[(i - 1) mod N];  i <- (i - 1) mod N
        S[i] <- x
    else:
        new <- (first - 1) mod N;  i <- new          # the free cell at the left end
        while (i + 1) mod N != (first + size) mod N and K(S[(i + 1) mod N]) <= K(x):
            S[i] <- S[(i + 1) mod N];  i <- (i + 1) mod N
        S[i] <- x;  first <- new
    size <- size + 1
```

*A worked run.* Take the keys $37,12,48,20,25,6,31$ with $N=7$. The pivot is $37$. The table shows the block after each record, in order from the cell $first$.

| $j$ | key | side | moves | block after the step |
|---|---|---|---|---|
| 1 | 37 | pivot | 0 | 37 |
| 2 | 12 | lower | 0 | 12 37 |
| 3 | 48 | upper | 0 | 12 37 48 |
| 4 | 20 | lower | 1 | 12 20 37 48 |
| 5 | 25 | lower | 2 | 12 20 25 37 48 |
| 6 | 6 | lower | 0 | 6 12 20 25 37 48 |
| 7 | 31 | lower | 4 | 6 12 20 25 31 37 48 |

The total is $7$ moves, against $12$ for straight insertion and $5$ for the rule of the shorter side. In step 7 the key $31$ is smaller than the pivot $37$, so it goes to the lower side and shifts $6,12,20,25$.

*Correctness.* Invariant: before step $j$, the $size=j-1$ cells from $first$ hold $R_1,\ldots,R_{j-1}$ in stable sorted order, and $R_1$ is among them. An upper record has $K\ge p$, so it belongs behind the pivot, and the shift loop stops at the last record that is not larger, so the record is behind all keys equal to it. A lower record has $K<p$ and belongs before the pivot. The loop shifts the records that are not larger, so the new record lands behind all keys equal to it, and before the larger ones. The free cells lie outside the block, and $size<N$ in each step, so the two ends of the block never meet before the last record.

*Cost.* The moves are the same-side inversions, with the mean $(N-1)(N-2)/6$. Each record makes one comparison with $p$, one comparison for each record that it shifts, and at most one more comparison that stops the scan. So the comparisons are at most the moves plus $2(N-1)$. The method needs an output array of $N$ cells besides the input.

### The exercises

The table lists the first 7 exercises of Section 5.2.1. The ratings and markers come from the map. The Topic column gives the subject in one phrase. The Solution column says that X3 has no solution of these exercises yet. The exercises 1 and 2 test the stability of straight insertion, 3 to 5 ask for a program and its running time, 6 is two-way insertion, and 7 is a sum over a random permutation.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.2.1-1 | 10 |  | stability of straight insertion | `TAOCP.S5_2_1.Ex1.solved` | not yet in X3 |
| 5.2.1-2 | 11 |  | replacing the non-strict test of straight insertion by a strict one | `TAOCP.S5_2_1.Ex2.solved` | not yet in X3 |
| 5.2.1-3 | 30 | ▶ | the shortest program for straight insertion | not yet stated | not yet in X3 |
| 5.2.1-4 | 20 | ▶ M | the least and the greatest running time of the program for straight insertion | not yet stated | not yet in X3 |
| 5.2.1-5 | 27 | ▶ M | the generating function of the running time of straight insertion | not yet stated | not yet in X3 |
| 5.2.1-6 | 23 |  | two-way insertion in a space of $N+1$ records | not yet stated | not yet in X3 |
| 5.2.1-7 | 20 | M | the mean of the sum of $\lvert a_j-j\rvert$ over a random permutation | `TAOCP.S5_2_1.Ex7.statement` | not yet in X3 |

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V3/S5_2_1.lean`, in the namespace `TAOCP.S5_2_1`. It models straight insertion on a list of records that are compared through a key. The function `TAOCP.S5_2_1.ins` puts a record behind the records of equal key, `TAOCP.S5_2_1.isort` is the sort, `TAOCP.S5_2_1.invs` counts the inversions of a list, and `TAOCP.S5_2_1.moves` counts the records that move. The file proves that the result is sorted and a permutation of the input, as `TAOCP.S5_2_1.isort_sorted` and `TAOCP.S5_2_1.isort_perm`, that the sort is stable, as `TAOCP.S5_2_1.isort_filter_key`, and that the number of moves is the number of inversions, as `TAOCP.S5_2_1.moves_eq_invs`. For a permutation of `Fin n` it proves `TAOCP.S5_2_1.moves_ofFn` (the moves are the inversions $\mathrm{inv}$ of Section 5.1.1), the mean $n(n-1)/4$ as `TAOCP.S5_2_1.mean_moves`, and the maximum as `TAOCP.S5_2_1.two_mul_moves_le`, in the form $2B\le n(n-1)$. The Node lines that are weaker than the book say "partial": the file has no new minima, no count of comparisons, and no mean of $A$ with harmonic numbers. It also leaves out binary insertion and two-way insertion. The exercises 5.2.1-1, 2 and 7 of this part are stated in `TAOCP/Problems/S5_2_1/` as `TAOCP.S5_2_1.Ex1.statement`, `TAOCP.S5_2_1.Ex2.statement` and `TAOCP.S5_2_1.Ex7.statement`. The first two are proved in `TAOCP/Solutions/S5_2_1/` as `TAOCP.S5_2_1.Ex1.solved` and `TAOCP.S5_2_1.Ex2.solved`, and the exercise 7 is stated only. Exercise 2 compares `isort` with Mathlib's `List.insertionSort`. The Node lines that have no Lean name say "not yet stated".

### Notes and history

Binary insertion pays off only when a comparison costs much more than a move, since the moves still dominate for long records. The lower bound $\lceil\lg N!\rceil$ in the table is the bound of Section 5.3.1 for any sort by comparisons, and the table shows that binary insertion is close to it for the sizes given: the sum of the table exceeds the bound by $1$ for $N=8$ and by about $5\%$ for $N=1000$. Two-way insertion uses a circular output area. The rule of the shorter side is the method of Section 5.2.1, and the fixed pivot is the variant analysed in Theorem C5.5.2.1.5.
