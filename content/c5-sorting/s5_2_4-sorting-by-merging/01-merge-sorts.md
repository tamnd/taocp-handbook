---
title: Two-way merge, straight and natural merge sort, list merge sort
follows: "5.2.4"
nodes: [5.2.4-def-merge, Algorithm 5.2.4M, 5.2.4-thm-merge-mean, Algorithm 5.2.4S, 5.2.4-thm-merge-cost, 5.2.4-thm-passes, Algorithm 5.2.4N, Algorithm 5.2.4L, Program 5.2.4L]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.2.3]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Two-way merge, straight and natural merge sort, list merge sort

### Overview

Merging joins two ordered files into one ordered file, and its work is proportional to the total length of the files. Merge sorting exploits this: join longer and longer ordered pieces until one piece is left. Because every level of joining costs about $N$ comparisons and the number of levels is about $\lg N$, a merge sort needs at most about $N\lg N$ comparisons for every input, and it is stable. The section needs only the stable sorts of Section 5.2.1 and a little counting with binomial coefficients. The three sorts below differ in how the ordered pieces are chosen, and the exact cost of each follows from the cost of one merge.

### The ideas

To merge, look at the front keys of the two files, move the smaller one to the output, and repeat. When one file is empty, move the rest of the other file. Every comparison moves one record, so the number of comparisons is $m+n$ minus the length of that rest, and the whole question of the cost of a merge is how long the rest is likely to be.

The straight merge sort fixes the pieces in advance: pass $j$ merges neighbouring runs of length $2^{j-1}$ in pairs, so after $\lceil\lg N\rceil$ passes there is one run, whatever the input. This is wasteful when the input is nearly sorted, and the natural merge sort repairs that by using the maximal ascending pieces of the input as its runs. A pass at least halves the number of runs, so $\lceil\lg r\rceil$ passes sort an input with $r$ runs, and a sorted input costs one scan.

Both sorts copy records from one area to another on every pass. The list merge sort avoids this by giving each record a link field. A run is a chain of links, a merge relinks two chains into one, and no record is copied; the price is $N$ link fields instead of room for $N$ more records.

### Definitions, results and proofs

Merging has to be stable if the sorts built on it are to be, so the definition fixes what happens when a key of one file equals a key of the other.

**Definition C5.5.2.4.1 (merge, TAOCP Section 5.2.4).** Let $x_1\le\cdots\le x_m$ and $y_1\le\cdots\le y_n$ be two ordered files, with $m,n\ge0$. A merge of them is the ordered file $z_1\le\cdots\le z_{m+n}$ that holds all their records. The merge is stable if, among records with equal keys, the records of $x$ come first, and each file keeps its own order.

Node: 5.2.4-def-merge · Lean: `TAOCP.S5_2_4.merge`, `TAOCP.S5_2_4.merge_sorted`, `TAOCP.S5_2_4.merge_perm`, `TAOCP.S5_2_4.merge_filter_key`

Stability decides the case $x_i=y_j$ in favour of the record of $x$. The files $12\ 40\ 71$ and $25\ 33\ 90\ 98$ merge to $12\ 25\ 33\ 40\ 71\ 90\ 98$, with no ties to decide. With ties, the files $(5_a,\ 9)$ and $(5_b,\ 7)$, where the subscripts name two records with the same key, merge stably to $5_a\ 5_b\ 7\ 9$: the record $5_a$ of the first file stands before $5_b$.

The first question about a merge is what it costs on average, and the answer rests on the length of the rest that is copied without comparison.

**Theorem C5.5.2.4.2 (the mean cost of a merge, TAOCP Exercise 5.2.4-2).** Let each of the $\binom{m+n}{m}$ ways to interleave the $m$ records of $x$ and the $n$ records of $y$ be equally likely. Then the mean number of comparisons of Algorithm C5.5.2.4.5 is $m+n-\frac m{n+1}-\frac n{m+1}$.

Node: 5.2.4-thm-merge-mean · Lean: `TAOCP.S5_2_4.Ex2.statement`

The merge makes $m+n-t$ comparisons, where $t$ is the length of the rest, so the task is to find the mean of $t$. The tail probabilities $P(t\ge k)$ are easy to count, and the mean of $t$ is their sum.

*Proof.* The rest $t$ is the number of records at the end of the merged order that all come from the same file. The event that $t\ge k$ with the rest from $x$ means that the last $k$ places hold records of $x$. The other $m-k$ records of $x$ go to any of the $m+n-k$ earlier places, so the probability is $\binom{m+n-k}{n}/\binom{m+n}{n}$. Sum over $k=1,\ldots,m$: $\sum_{k=1}^{m}\binom{m+n-k}{n}=\sum_{j=n}^{m+n-1}\binom jn=\binom{m+n}{n+1}$. The ratio $\binom{m+n}{n+1}/\binom{m+n}{n}=\frac m{n+1}$ is the mean of the part of $t$ that comes from $x$. In the same way the part from $y$ has mean $\frac n{m+1}$. The last record belongs to one file only, so the two cases are disjoint, and $E[t]=\frac m{n+1}+\frac n{m+1}$. $\square$

For $m=n=2$ the formula gives $4-\frac23-\frac23=\frac83$. This can be checked by hand: the six interleavings $xxyy,xyxy,xyyx,yxxy,yxyx,yyxx$ cost $2,3,3,3,3,2$ comparisons, the sum is 16, and $16/6=\frac83$. For $m=1$, $n=3$ the formula gives $4-\frac14-\frac32=\frac94$, which says that a single record merged into three costs about one comparison more than half the maximum. Table 1 below lists more values.

Now to the sorts themselves. The straight merge sort has a cost that can be bounded pass by pass, using the fact that one merge of runs of lengths $m$ and $n$ costs between $\min(m,n)$ and $m+n-1$.

**Theorem C5.5.2.4.3 (the cost of straight merge sort, TAOCP Section 5.2.4).** (a) If $N=2^k$, Algorithm C5.5.2.4.6 makes at least $\frac N2\lg N$ and at most $N\lg N-N+1$ comparisons, and both bounds are reached. (b) For every $N$, the largest number of comparisons is given by $c(1)=0$ and $c(N)=c(2^q)+c(N-2^q)+N-1$ for $2^q<N\le2^{q+1}$, with $c(2^q)$ from part (a). In the binary form $N=2^{e_1}+\cdots+2^{e_t}$ with $e_1>\cdots>e_t$, it is $1-2^{e_t}+\sum_{k=1}^{t}(e_k+k-1)2^{e_k}$.

Node: 5.2.4-thm-merge-cost · Lean: `TAOCP.S5_2_4.mcost_le_clog`, `TAOCP.S5_2_4.Ex14.statement`

Part (a) is the sum over passes of the least and the most that a merge can cost. Part (b) rests on a different idea, that the passes with run length below $2^q$ cannot cross the position $2^q$, so the file of $N$ records splits into two independent files until the last pass.

*Proof.* (a) In pass $j$ ($j=1,\ldots,k$) there are $N/2^j$ merges of two runs of length $2^{j-1}$. A merge costs at least $2^{j-1}$ (all of $x$ before all of $y$) and at most $2^j-1$. So pass $j$ costs between $N/2$ and $N-N/2^j$. Sum over $j$: the lower bound is $kN/2=\frac N2\lg N$. The upper bound is $kN-(N-1)=N\lg N-N+1$, since $\sum_{j=1}^{k}N/2^j=N-1$. A sorted input reaches the lower bound, since then every merge ends when the first run is empty. The upper bound is reached by the input that the proof of (b) builds for $N=2^k$ and $q=k-1$.

(b) Let $2^q<N\le2^{q+1}$. The passes $1,\ldots,q$ never merge across the position $2^q$, because $2^q$ is a multiple of each run length $2^{j-1}$ that they use. So they sort the first $2^q$ records exactly as the algorithm sorts $2^q$ records, and the other $N-2^q\le2^q$ records exactly as the algorithm sorts $N-2^q$ records (once that block is one run, the later of these passes only copy it). Pass $q+1$ merges the two blocks and costs at most $N-1$. So the count is at most $c(2^q)+c(N-2^q)+N-1$. The bound is reached. The cost of the last merge depends only on which values lie in which block, and the sort of a block depends only on the relative order of its values. Put the values of the ranks $N,N-2,N-4,\ldots$ ($N-2^q$ of them) into the second block and the others into the first, so that the largest value is in the second block and the second largest is in the first. Then the last merge ends with its two last records in different runs, and it costs $N-1$. Arrange each block in the relative order of a worst input of its size, and all three parts reach their bounds at once.

For the closed form, induct on the number $t$ of ones in $N$. For $t=1$ the formula gives $1-2^{e_1}+e_12^{e_1}=c(2^{e_1})$, the value of part (a). For $t\ge2$ write $N=2^{e_1}+N'$, so that $q=e_1$, and the binary form of $N'$ has the exponents $e_2>\cdots>e_t$. By induction $c(N')=1-2^{e_t}+\sum_{k=2}^{t}(e_k+k-2)2^{e_k}$. Then $c(N)=\bigl((e_1-1)2^{e_1}+1\bigr)+c(N')+\sum_{k=1}^{t}2^{e_k}-1=1-2^{e_t}+e_12^{e_1}+\sum_{k=2}^{t}(e_k+k-1)2^{e_k}$, which is the formula. $\square$

For $N=8$ the bounds of (a) are $12$ and $24-8+1=17$, and Table 2 shows that the largest count over all $8!$ inputs is 17. An example for (b) with $N$ not a power of two is $N=6=2^2+2^1$, where $e_1=2$ and $e_2=1$: the formula gives $1-2+(2+0)\cdot4+(1+1)\cdot2=11$, and the recurrence gives the same, $c(6)=c(4)+c(2)+5=5+1+5=11$.

The cost has so far been counted in comparisons. The second parameter of a merge sort is the number of passes, which also fixes the number of times that each record is copied.

**Theorem C5.5.2.4.4 (passes of the merge sorts, TAOCP Section 5.2.4).** (a) Algorithm C5.5.2.4.6 makes $\lceil\lg N\rceil$ passes. (b) If the input has $r\ge1$ runs, Algorithm C5.5.2.4.7 makes at most $\lceil\lg r\rceil$ passes. (c) In both algorithms the comparisons of one pass are at most the number of records minus the number of merges, and the total is the sum over the passes.

Node: 5.2.4-thm-passes · Lean: `TAOCP.S5_2_4.bpasses_eq_clog`

The point of (b) is that the natural sort never does worse than the straight sort in passes, and does better whenever the input has fewer runs than records.

*Proof.* (a) After $j$ passes the run length is $2^j$, and the passes stop when $2^j\ge N$. (b) A pass turns $r$ runs into at most $\lceil r/2\rceil$ runs, because each pair becomes one run (or fewer, if merged runs join). By induction $\lceil\lceil r/2\rceil/2\rceil=\lceil r/4\rceil$, so after $j$ passes there are at most $\lceil r/2^j\rceil$ runs, and this is 1 for $j=\lceil\lg r\rceil$. (c) A merge of $m$ and $n$ records costs at most $m+n-1$, and a pass has one merge per pair. $\square$

The worked run of Algorithm C5.5.2.4.7 below has $r=5$ and uses 3 passes, and $\lceil\lg5\rceil=3$. At the other extreme a sorted input has $r=1$ and needs no pass and no merge comparison, since one scan finds the single run; a decreasing input of $N$ keys has $r=N$ and gets no help from its runs.

### Algorithms and programs

The sorts are built on the merge itself, so it comes first.

**Algorithm C5.5.2.4.5 (two-way merge, TAOCP Algorithm 5.2.4M).** Input: ordered files $x_1..x_m$ and $y_1..y_n$. Output: the stable merge $z$.

Node: Algorithm 5.2.4M · Lean: `TAOCP.S5_2_4.merge`, `TAOCP.S5_2_4.cmps`, `TAOCP.S5_2_4.min_le_cmps`, `TAOCP.S5_2_4.cmps_succ_le`

Compare the two front keys, output the smaller (the one of $x$ on a tie), and advance. When a file ends, copy the rest of the other.

```text
procedure Merge(x, m, y, n):
    i <- 1;  j <- 1;  k <- 1
    while i <= m and j <= n:
        if x[i] <= y[j]: z[k] <- x[i];  i <- i + 1
        else:            z[k] <- y[j];  j <- j + 1
        k <- k + 1
    copy x[i..m] and y[j..n] to z[k..m+n]      # one of the two is empty
    return z
```

Take $x=12,40,71$ and $y=25,33,90,98$. The comparisons are $12:25$ (output 12), $40:25$ (output 25), $40:33$ (output 33), $40:90$ (output 40) and $71:90$ (output 71). Now $x$ is empty, and the rest $90,98$ is copied. The result is $12,25,33,40,71,90,98$ with 5 comparisons, and indeed the rest has length 2 and $m+n-2=5$.

The invariant at the loop test is that $z_1..z_{k-1}$ are the $k-1=i+j-2$ smallest records in order, and every record of $x_i..x_m$ and $y_j..y_n$ is at least $z_{k-1}$. The step outputs the smaller front record, which is a smallest record of what is left. The test $x_i\le y_j$ sends the record of $y$ first only when it is strictly smaller, so ties keep $x$ first. Each round of the loop outputs one record, so the loop ends.

Each comparison outputs one record, and the copy outputs the rest, so the number of comparisons is $m+n-t$, where $t$ is the length of the copied rest. For $m,n\ge1$ it lies between $\min(m,n)$ and $m+n-1$.

**Algorithm C5.5.2.4.6 (straight two-way merge sort, TAOCP Algorithm 5.2.4S).** Input: $R_1..R_N$. Output: the records sorted stably.

Node: Algorithm 5.2.4S · Lean: `TAOCP.S5_2_4.bsort`, `TAOCP.S5_2_4.bsort_sorted`, `TAOCP.S5_2_4.bsort_perm`, `TAOCP.S5_2_4.bsort_filter_key`, `TAOCP.S5_2_4.bpasses_eq_clog`

View the file as runs of length $p=1$, merge each pair of neighbouring runs (the last run may be shorter, or alone, and then it is copied), and double $p$ until $p\ge N$.

```text
procedure StraightMergeSort(R, N):
    p <- 1
    while p < N:
        for i <- 1, 1 + 2p, 1 + 4p, ... while i <= N:
            merge R[i .. i+p-1] with R[i+p .. min(i+2p-1, N)] into the other area
                (if the second part is empty, copy the first)
        swap the roles of the two areas;  p <- 2p
```

Take $38,91,14,67,25,80,53,9,72,46$ ($N=10$). Pass $p=1$ gives the runs $38\,91,\ 14\,67,\ 25\,80,\ 9\,53,\ 46\,72$ with 5 comparisons. Pass $p=2$ gives $14\,38\,67\,91,\ 9\,25\,53\,80,\ 46\,72$ with 6, because the last run of two has no partner and is copied. Pass $p=4$ gives $9\,14\,25\,38\,53\,67\,80\,91,\ 46\,72$ with 7. Pass $p=8$ gives $9\,14\,25\,38\,46\,53\,67\,72\,80\,91$ with 8. The total is 26 comparisons in $\lceil\lg10\rceil=4$ passes.

The invariant is that before the pass with run length $p$, each block $R_{1+ap}..R_{\min((a+1)p,N)}$ with $a\ge0$ is ordered. A merge of two neighbouring ordered blocks is ordered, so the invariant holds for $2p$. The loop ends when $p\ge N$, and then the whole file is one block. Stability follows from the stability of the merge. The passes are exactly $\lceil\lg N\rceil$, whatever the input, and each pass moves every record once.

**Algorithm C5.5.2.4.7 (natural two-way merge sort, TAOCP Algorithm 5.2.4N).** Input: $R_1..R_N$. Output: the records sorted stably.

Node: Algorithm 5.2.4N · Lean: not yet stated

A stepdown is a place where $K_i>K_{i+1}$, and the stepdowns cut the file into maximal ascending runs. Merge the runs in pairs and repeat until one run is left. The merged run of a pair may join the next run by chance, and then the next pass has fewer runs.

```text
procedure NaturalMergeSort(R, N):
    loop:
        cut R into its maximal ascending runs U_1, ..., U_r
        if r = 1: return
        replace each pair (U_1, U_2), (U_3, U_4), ... by its merge
            (a last unpaired run is kept as it is)
```

Algorithm 5.2.4N as printed reads the file from both ends at once, merges the leftmost run with the rightmost run (read from right to left), and writes the results alternately at the two ends of the other area. It pairs the runs in a different way, so its merges and its comparison counts can differ from those of this version, but each of its passes also turns $r$ runs into at most $\lceil r/2\rceil$ runs.

Take $41,63,77,20,35,58,12,90,31,44,52,8$. The runs are $41\,63\,77,\ 20\,35\,58,\ 12\,90,\ 31\,44\,52,\ 8$ ($r=5$). The first pass merges the first two runs (4 comparisons) and the next two (4 comparisons) and keeps $8$, so it costs 8 comparisons. The result is $20\,35\,41\,58\,63\,77,\ 12\,31\,44\,52\,90,\ 8$ ($r=3$). The second pass costs 10 comparisons and gives $12\,20\,31\,35\,41\,44\,52\,58\,63\,77\,90,\ 8$. The third pass merges the last two with 1 comparison. The total is 19 comparisons in 3 passes.

The invariant is that each pass keeps all records and each run is ordered. The merged runs are ordered, and a run of the next pass is a union of whole runs, so the list of runs ends at one ordered run. The cost is bounded by Theorem C5.5.2.4.4(b) and (c).

**Algorithm C5.5.2.4.8 (list merge sort, TAOCP Algorithm 5.2.4L).** Input: records $R_1..R_N$ with a link field $L_j$. Output: the links, so that starting from a head $H$ and following the links gives the records in ascending order (stably), and the last link is 0.

Node: Algorithm 5.2.4L · Lean: not yet stated

Start with the chain $1\to2\to\cdots\to N$, which is $N$ runs of length 1. In a pass with run length $p$, cut the chain into pieces of $p$ records, merge neighbouring pieces by changing links, and join the results into one chain. Algorithm 5.2.4L marks the ends of pieces by the sign of the link and works on two chains; the version here cuts by counting, which gives the same merges.

```text
procedure ListMergeSort(K, L, N):             # returns the head
    for j <- 1 to N-1: L[j] <- j + 1;  L[N] <- 0;  H <- 1;  p <- 1
    while p < N:
        out <- the list head slot (a dummy node 0);  a <- H
        while a != 0:
            b <- Cut(a, p);  c <- Cut(b, p)       # Cut detaches p records, returns the rest
            merge the pieces a and b by links, appending to out (a tie takes a first)
            out <- the last node of the appended piece;  a <- c
        H <- L[0];  p <- 2p
    return H
```

Take $K_1..K_7=52,17,83,40,66,25,31$. The pass $p=1$ merges $(1,2),(3,4),(5,6)$ and carries 7. The order of record numbers is $2,1,4,3,6,5,7$, that is the keys $17,52,40,83,25,66,31$, with 3 comparisons. The pass $p=2$ gives the order $2,4,1,3,6,7,5$ (keys $17,40,52,83,25,31,66$) with 5 comparisons. The pass $p=4$ gives $2,6,7,4,1,5,3$ (keys $17,25,31,40,52,66,83$) with 6 comparisons, and the final links are $L_1..L_7=5,6,0,1,3,7,4$ with head $H=2$. The total is 14 comparisons, and no record moved.

The invariant is that before the pass with $p$, the chain from $H$ is a concatenation of ordered pieces of $p$ records (the last may be shorter) that holds every record once. Each merge keeps the records of its two pieces, and the output chain is the concatenation of the merged pieces, which gives the invariant for $2p$. A tie takes the piece that comes first in the chain, so the sort is stable. For the same input, the passes and the comparisons are those of Algorithm C5.5.2.4.6, since the pieces and the merges are the same. The difference is in the moves: each pass changes at most $N$ links and moves no record, so one more permutation step is needed if the records must end in order in memory.

**Program C5.5.2.4.9 (list merge sort in MIX, TAOCP Program 5.2.4L).** Program 5.2.4L packs the link in the field $(0:2)$ and the key in $(3:5)$ of one word, and keeps $p,q,s,t$ in the index registers. The listing is not copied here. The time of its inner loop is dominated by the three actions of one step: compare two keys, store one link, and advance one pointer.

Node: Program 5.2.4L · Lean: not yet stated

| Quantity | Value |
|---|---|
| passes | $\lceil\lg N\rceil$ |
| comparisons per pass | at most $N-1$ |
| link stores per pass | about $N$ |
| time on average (Section 5.2.4) | $10N\lg N+4.92N$ units, small spread |

According to Section 5.2.4, the program is about 10 to 20 percent faster than the sequential merge sorts of Algorithms C5.5.2.4.6 and C5.5.2.4.7 and needs $N$ link fields in place of $N$ extra records.

#### Table 1: the cost of one merge

Each row merges all $\binom{m+n}{m}$ interleavings of $m$ and $n$ records. The mean is $m+n-\frac m{n+1}-\frac n{m+1}$ in every row, and the least and the most are $\min(m,n)$ and $m+n-1$, the bounds of Algorithm C5.5.2.4.5.

| $m$ | $n$ | least | mean | most |
|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 |
| 1 | 2 | 1 | 5/3 | 2 |
| 1 | 3 | 1 | 9/4 | 3 |
| 1 | 4 | 1 | 14/5 | 4 |
| 2 | 2 | 2 | 8/3 | 3 |
| 2 | 3 | 2 | 7/2 | 4 |
| 2 | 4 | 2 | 64/15 | 5 |
| 3 | 3 | 3 | 9/2 | 5 |
| 3 | 4 | 3 | 27/5 | 6 |
| 4 | 4 | 4 | 32/5 | 7 |

#### Table 2: the merge sorts for $N\le9$

The table comes from running both sorts on all $N!$ permutations. The straight sort is bottom-up (Algorithm C5.5.2.4.6). The natural sort is Algorithm C5.5.2.4.7, and its counts are the comparisons of its merges, without the scans that find the runs. The column "formula" is the closed form of Theorem C5.5.2.4.3(b). The column "top-down" is $N\lceil\lg N\rceil-2^{\lceil\lg N\rceil}+1$, which is the largest count when each file is cut in two halves (Exercise 5.2.4-23); it differs from the bottom-up count only for $N=5$ and $N=9$. The last column is $\lceil\lg N!\rceil$, the number of comparisons that no method can beat in the worst case (Section 5.3.1), so the gap between it and the largest count of the straight sort shows how far merging is from the lower bound for small $N$.

| $N$ | most (straight) | formula | top-down | mean (straight) | mean (natural) | mean passes (natural) | most passes (natural) | $\lceil\lg N!\rceil$ |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 1 | 1 | 1 | 1 | 1/2 | 1/2 | 1 | 1 |
| 3 | 3 | 3 | 3 | 8/3 | 3/2 | 1 | 2 | 3 |
| 4 | 5 | 5 | 5 | 14/3 | 71/24 | 35/24 | 2 | 5 |
| 5 | 9 | 9 | 8 | 112/15 | 583/120 | 71/40 | 3 | 7 |
| 6 | 11 | 11 | 11 | 149/15 | 1015/144 | 1439/720 | 3 | 10 |
| 7 | 14 | 14 | 14 | 191/15 | 3407/360 | 161/72 | 3 | 13 |
| 8 | 17 | 17 | 17 | 236/15 | 16313/1344 | 33517/13440 | 3 | 16 |
| 9 | 25 | 25 | 21 | 928/45 | 2729189/181440 | 41033/15120 | 4 | 19 |

### The exercises

Exercise 7 on the number of passes and Exercise 2 on the mean cost of a merge are the best tests of the first two theorems, and Exercise 14 asks for the formula of Theorem C5.5.2.4.3(b) for the list merge sort. Exercise 23 turns to the top-down recurrence, which explains the column of Table 2 that differs from the formula at $N=5$ and $N=9$. Exercises 3, 11 and 21 are short and use the merge directly: updating, stability of the list merge, and counting inversions. Exercises 5, 6 and 8 concern details of the natural merge, and Exercises 9, 10, 13 and 15 are about programs and storage. Exercises 19 and 20, on stacks, lead away from merging toward permutations that stacks can produce, and Exercise 18 asks for a merge in linear time with a small fixed extra space, which is a difficult problem.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.2.4-1 | 21 |  | a $k$-way merge | not yet stated | X3, Exercise 5.2.4-1 |
| 5.2.4-2 | 24 | M | the mean and spread of the comparison count of a merge | `TAOCP.S5_2_4.Ex2.statement` | X3, Exercise 5.2.4-2 |
| 5.2.4-3 | 20 | ▶ | updating: a merge that discards records with a key found in the other file | `TAOCP.S5_2_4.Ex3.solved` | X3, Exercise 5.2.4-3 |
| 5.2.4-4 | 21 |  | merge sorting and tree selection sorting | not yet stated | X3, Exercise 5.2.4-4 |
| 5.2.4-5 | 21 | ▶ | the two indices never meet in two steps of natural merge | not yet stated | X3, Exercise 5.2.4-5 |
| 5.2.4-6 | 22 |  | a permutation sorted by natural merge in two passes although it has many runs | not yet stated | X3, Exercise 5.2.4-6 |
| 5.2.4-7 | 16 |  | the exact number of passes of straight merge | `TAOCP.S5_2_4.Ex7.solved` | X3, Exercise 5.2.4-7 |
| 5.2.4-8 | 22 |  | why the run counters work when $N$ is not a power of 2 | not yet stated | X3, Exercise 5.2.4-8 |
| 5.2.4-9 | 24 |  | a MIX program for straight merge and its counts | not yet stated | X3, Exercise 5.2.4-9 |
| 5.2.4-10 | 25 |  | straight merge in $\frac32N$ locations | not yet stated | X3, Exercise 5.2.4-10 |
| 5.2.4-11 | 21 |  | whether list merge is stable | `TAOCP.S5_2_4.Ex11.solved` | X3, Exercise 5.2.4-11 |
| 5.2.4-12 | 22 | ▶ | list merge started with the runs of the input | not yet stated | X3, Exercise 5.2.4-12 |
| 5.2.4-13 | 34 | ▶ M | the average time of list merge, and the time on a table of 16 keys | not yet stated | X3, Exercise 5.2.4-13 |
| 5.2.4-14 | 24 | M | the largest number of comparisons of list merge from the binary form of $N$ | `TAOCP.S5_2_4.Ex14.statement` | X3, Exercise 5.2.4-14 |
| 5.2.4-15 | 20 |  | list merge without redundant stores of links | not yet stated | X3, Exercise 5.2.4-15 |
| 5.2.4-16 | 28 |  | a list merge by three-way merging | not yet stated | X3, Exercise 5.2.4-16 |
| 5.2.4-17 | 20 |  | online merge sort with ordered subfiles of sizes given by the binary form of $N$ | `TAOCP.S5_2_4.Ex17.statement` | X3, Exercise 5.2.4-17 |
| 5.2.4-18 | 40 |  | merging two runs in linear time with a fixed small extra space | not yet stated | X3, Exercise 5.2.4-18 |
| 5.2.4-19 | 26 |  | a railway network of $n$ stacks and all $2^n!$ permutations | not yet stated | X3, Exercise 5.2.4-19 |
| 5.2.4-20 | 47 |  | how many stacks are needed for all permutations | not yet stated | X3, Exercise 5.2.4-20 |
| 5.2.4-21 | 23 |  | counting inversions by list merge | `TAOCP.S5_2_4.Ex21.solved` | X3, Exercise 5.2.4-21 |
| 5.2.4-22 | 28 |  | merge sort on keys of several words | not yet stated | X3, Exercise 5.2.4-22 |
| 5.2.4-23 | 30 | M | the top-down recurrence $c(N)=c(\lceil N/2\rceil)+c(\lfloor N/2\rfloor)+f$ | not yet stated | X3, Exercise 5.2.4-23 |

### Lean

The Lean file models records as elements of a type with a key in a linear order, and sorts as functions on lists. It proves that the merge of two sorted lists is sorted, is a permutation of the two lists together, and is stable, and that its comparison count lies between $\min(m,n)$ and $m+n-1$, with both bounds attained. It proves the same three properties for a top-down merge sort and for the bottom-up sort of Algorithm C5.5.2.4.6, and it proves that the top-down sort makes at most $N\lceil\lg N\rceil-2^{\lceil\lg N\rceil}+1$ comparisons and that the bottom-up sort makes $\lceil\lg N\rceil$ passes. Exercises 3, 7, 11 and 21 are stated and proved, while Exercises 2, 14 and 17 are stated only.

The difference from the text matters in two places. The comparison bound of Theorem C5.5.2.4.3 is proved for the top-down sort, which is a different algorithm from the bottom-up sort when $N$ is not a power of two, and of Theorem C5.5.2.4.4 only part (a) is stated. The natural merge sort, the list merge sort on linked records and the MIX program are not in the Lean file, and neither are the exercises not named above, so what is machine checked is the correctness of merging and of the two array sorts and their pass counts.

### Notes and history

Merge sorting is one of the first methods proposed for computer sorting, and von Neumann described it in 1945. The costs in this section are counts of steps, not times of MIX programs, so a reader who wants running times in the units of the machine must go to Program 5.2.4L. The railway network of Exercise 5.2.4-19 gives a picture of merging with stacks. The merge sorts are the base of the external sorting of Section 5.4.
