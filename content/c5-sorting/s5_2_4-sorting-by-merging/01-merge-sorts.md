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

Merging joins two ordered files into one ordered file. Merge sorting joins longer and longer ordered pieces until one piece is left. The work of a merge is proportional to the total length, so sorting by merging needs at most about $N\lg N$ comparisons for every input, and it is stable.

This part of the chapter proves the exact mean cost of one merge, and then the cost of the merge sort as a sum over passes. The straight merge sort uses fixed run lengths $1,2,4,\ldots$. The natural merge sort uses the runs that the input already has. The list merge sort moves no record and changes links only. Each algorithm has a hand run on its own input. The tables are computed by running the algorithms on all permutations of up to nine keys.

### The ideas

**Merge.** Look at the front keys of the two files, move the smaller one to the output, and repeat. When one file is empty, move the rest of the other file. The number of comparisons is $m+n$ minus the length of that rest.

**Straight merge sort.** Pass $j$ merges neighbouring runs of length $2^{j-1}$ in pairs. After $\lceil\lg N\rceil$ passes there is one run. The number of passes does not depend on the input.

**Natural merge sort.** The runs of the input are its maximal ascending pieces. Merge them in pairs. A pass at least halves the number of runs, so $\lceil\lg r\rceil$ passes sort an input with $r$ runs. A sorted input costs one scan.

**List merge sort.** Each record has a link field. A run is a chain of links. A merge relinks the two chains into one, and no record is copied. The storage is $N$ link fields, not $N$ more records.

### Definitions, results and proofs

**Definition C5.5.2.4.1 (merge, TAOCP Section 5.2.4).** Let $x_1\le\cdots\le x_m$ and $y_1\le\cdots\le y_n$ be two ordered files, with $m,n\ge0$. A merge of them is the ordered file $z_1\le\cdots\le z_{m+n}$ that holds all their records. The merge is stable if, among records with equal keys, the records of $x$ come first, and each file keeps its own order.

Node: 5.2.4-def-merge · Lean: `TAOCP.S5_2_4.merge`, `TAOCP.S5_2_4.merge_sorted`, `TAOCP.S5_2_4.merge_perm`, `TAOCP.S5_2_4.merge_filter_key`

*Explanation.* Stability decides the case $x_i=y_j$: the record of $x$ is output first.

*Example 1.* The files $12\ 40\ 71$ and $25\ 33\ 90\ 98$ merge to $12\ 25\ 33\ 40\ 71\ 90\ 98$.

*Example 2.* The files $(5_a,\ 9)$ and $(5_b,\ 7)$, where the subscripts name two records with the same key, merge stably to $5_a\ 5_b\ 7\ 9$.

**Theorem C5.5.2.4.2 (the mean cost of a merge, TAOCP Exercise 5.2.4-2).** Let each of the $\binom{m+n}{m}$ ways to interleave the $m$ records of $x$ and the $n$ records of $y$ be equally likely. Then the mean number of comparisons of Algorithm C5.5.2.4.5 is $m+n-\frac m{n+1}-\frac n{m+1}$.

Node: 5.2.4-thm-merge-mean · Lean: `TAOCP.S5_2_4.Ex2.statement`

*Plan.* The cost is $m+n-t$. Find $E[t]$ by the tail probabilities.

*Proof.* The rest $t$ is the number of records at the end of the merged order that all come from the same file. Let $t\ge k$ with the rest from $x$ mean that the last $k$ places hold records of $x$. The other $m-k$ records of $x$ go to any of $m+n-k$ places, so the probability is $\binom{m+n-k}{n}/\binom{m+n}{n}$. Sum over $k=1..m$: $\sum_{k=1}^{m}\binom{m+n-k}{n}=\sum_{j=n}^{m+n-1}\binom jn=\binom{m+n}{n+1}$. The ratio $\binom{m+n}{n+1}/\binom{m+n}{n}=\frac m{n+1}$ is the mean of the part of $t$ that comes from $x$. In the same way the part from $y$ has mean $\frac n{m+1}$. The last record belongs to one file only, so $E[t]=\frac m{n+1}+\frac n{m+1}$ (the sum of $P(t\ge k)$ over the two cases, which are disjoint). $\square$

*Example 1.* For $m=n=2$: $4-\frac23-\frac23=\frac83$. The six interleavings $xxyy,xyxy,xyyx,yxxy,yxyx,yyxx$ cost $2,3,3,3,3,2$ comparisons, and the sum is 16, so the mean is $16/6=\frac83$.

*Example 2.* For $m=1$, $n=3$: $4-\frac14-\frac32=\frac94$. Table 1 lists more values.

**Theorem C5.5.2.4.3 (the cost of straight merge sort, TAOCP Section 5.2.4).** (a) If $N=2^k$, Algorithm C5.5.2.4.6 makes at least $\frac N2\lg N$ and at most $N\lg N-N+1$ comparisons, and both bounds are reached. (b) For every $N$, the largest number of comparisons is given by $c(1)=0$ and $c(N)=c(2^q)+c(N-2^q)+N-1$ for $2^q<N\le2^{q+1}$, with $c(2^q)$ from part (a). In the binary form $N=2^{e_1}+\cdots+2^{e_t}$ with $e_1>\cdots>e_t$, it is $1-2^{e_t}+\sum_{k=1}^{t}(e_k+k-1)2^{e_k}$.

Node: 5.2.4-thm-merge-cost · Lean: `TAOCP.S5_2_4.mcost_le_clog`, `TAOCP.S5_2_4.Ex14.statement` (partial)

*Plan.* Count the cost pass by pass with the bounds $\min(m,n)\le$ cost $\le m+n-1$ of one merge.

*Proof.* (a) In pass $j$ ($j=1..k$) there are $N/2^j$ merges of two runs of length $2^{j-1}$. A merge costs at least $2^{j-1}$ (all of $x$ before all of $y$) and at most $2^j-1$. So pass $j$ costs between $N/2$ and $N-N/2^j$. Sum over $j$: the lower bound is $kN/2=\frac N2\lg N$. The upper bound is $kN-(N-1)=N\lg N-N+1$, since $\sum_{j=1}^{k}N/2^j=N-1$. A sorted input reaches the lower bound, since then every merge ends when the first run is empty. The upper bound is reached by the input that the proof of (b) builds for $N=2^k$ and $q=k-1$.

(b) Let $2^q<N\le2^{q+1}$. The passes $1,\ldots,q$ never merge across the position $2^q$, because $2^q$ is a multiple of each run length $2^{j-1}$ that they use. So they sort the first $2^q$ records exactly as the algorithm sorts $2^q$ records, and the other $N-2^q\le2^q$ records exactly as the algorithm sorts $N-2^q$ records (once that block is one run, the later of these passes only copy it). Pass $q+1$ merges the two blocks and costs at most $N-1$. So the count is at most $c(2^q)+c(N-2^q)+N-1$. The bound is reached. The cost of the last merge depends only on which values lie in which block, and the sort of a block depends only on the relative order of its values. Put the values of the ranks $N,N-2,N-4,\ldots$ ($N-2^q$ of them) into the second block and the others into the first, so that the largest value is in the second block and the second largest is in the first. Then the last merge ends with its two last records in different runs, and it costs $N-1$. Arrange each block in the relative order of a worst input of its size, and all three parts reach their bounds at once.

For the closed form, induct on the number $t$ of ones in $N$. For $t=1$ the formula gives $1-2^{e_1}+e_12^{e_1}=c(2^{e_1})$, the value of part (a). For $t\ge2$ write $N=2^{e_1}+N'$, so that $q=e_1$, and the binary form of $N'$ has the exponents $e_2>\cdots>e_t$. By induction $c(N')=1-2^{e_t}+\sum_{k=2}^{t}(e_k+k-2)2^{e_k}$. Then $c(N)=\bigl((e_1-1)2^{e_1}+1\bigr)+c(N')+\sum_{k=1}^{t}2^{e_k}-1=1-2^{e_t}+e_12^{e_1}+\sum_{k=2}^{t}(e_k+k-1)2^{e_k}$, which is the formula. $\square$

*Example 1.* $N=8$: the bounds are $12$ and $24-8+1=17$. Table 2 gives the largest count 17 over all $8!$ inputs.

*Example 2.* $N=6=2^2+2^1$: $e_1=2,e_2=1$ and the formula gives $1-2+(2+0)\cdot4+(1+1)\cdot2=11$. The recurrence gives $c(6)=c(4)+c(2)+5=5+1+5=11$.

**Theorem C5.5.2.4.4 (passes of the merge sorts, TAOCP Section 5.2.4).** (a) Algorithm C5.5.2.4.6 makes $\lceil\lg N\rceil$ passes. (b) If the input has $r\ge1$ runs, Algorithm C5.5.2.4.7 makes at most $\lceil\lg r\rceil$ passes. (c) In both algorithms the comparisons of one pass are at most the number of records minus the number of merges, and the total is the sum over the passes.

Node: 5.2.4-thm-passes · Lean: `TAOCP.S5_2_4.bpasses_eq_clog` (partial)

*Proof.* (a) After $j$ passes the run length is $2^j$, and the passes stop when $2^j\ge N$. (b) A pass turns $r$ runs into at most $\lceil r/2\rceil$ runs, because each pair becomes one run (or fewer, if merged runs join). By induction $\lceil\lceil r/2\rceil/2\rceil=\lceil r/4\rceil$, so after $j$ passes there are at most $\lceil r/2^j\rceil$ runs, and this is 1 for $j=\lceil\lg r\rceil$. (c) A merge of $m$ and $n$ records costs at most $m+n-1$, and a pass has one merge per pair. $\square$

*Example 1.* The worked run of Algorithm C5.5.2.4.7 has $r=5$ and uses 3 passes, and $\lceil\lg5\rceil=3$.

*Example 2.* A sorted input has $r=1$ and needs 0 passes and 0 comparisons for the merges (one scan finds the single run). The decreasing input of $N$ keys has $r=N$.

### Algorithms and programs

**Algorithm C5.5.2.4.5 (two-way merge, TAOCP Algorithm 5.2.4M).** Input: ordered files $x_1..x_m$ and $y_1..y_n$. Output: the stable merge $z$.

Node: Algorithm 5.2.4M · Lean: `TAOCP.S5_2_4.merge`, `TAOCP.S5_2_4.cmps`, `TAOCP.S5_2_4.min_le_cmps`, `TAOCP.S5_2_4.cmps_succ_le`

*The idea.* Compare the two front keys, output the smaller (the one of $x$ on a tie), and advance. When a file ends, copy the rest of the other.

*The steps.*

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

*A worked run.* Take $x=12,40,71$ and $y=25,33,90,98$. The comparisons are $12:25$ (output 12), $40:25$ (output 25), $40:33$ (output 33), $40:90$ (output 40), $71:90$ (output 71). Now $x$ is empty, and the rest $90,98$ is copied. The result is $12,25,33,40,71,90,98$ with 5 comparisons. The rest has length 2, and $m+n-2=5$.

*Correctness.* Invariant: at the loop test, $z_1..z_{k-1}$ are the $k-1=i+j-2$ smallest records in order, and every record of $x_i..x_m$ and $y_j..y_n$ is at least $z_{k-1}$. The step outputs the smaller front record, which is a smallest record of the rest. The strict test sends the record of $y$ first only when it is smaller, so ties keep $x$ first.

*Cost.* Each comparison outputs one record, and the copy outputs the rest. So the number of comparisons is $m+n-t$, where $t$ is the length of the copied rest. It lies between $\min(m,n)$ and $m+n-1$ for $m,n\ge1$.

**Algorithm C5.5.2.4.6 (straight two-way merge sort, TAOCP Algorithm 5.2.4S).** Input: $R_1..R_N$. Output: the records sorted stably.

Node: Algorithm 5.2.4S · Lean: `TAOCP.S5_2_4.bsort`, `TAOCP.S5_2_4.bsort_sorted`, `TAOCP.S5_2_4.bsort_perm`, `TAOCP.S5_2_4.bsort_filter_key`, `TAOCP.S5_2_4.bpasses_eq_clog`

*The idea.* View the file as runs of length $p=1$. Merge each pair of neighbouring runs (the last run may be shorter, or alone, and then it is copied). Double $p$ until $p\ge N$.

*The steps.*

```text
procedure StraightMergeSort(R, N):
    p <- 1
    while p < N:
        for i <- 1, 1 + 2p, 1 + 4p, ... while i <= N:
            merge R[i .. i+p-1] with R[i+p .. min(i+2p-1, N)] into the other area
                (if the second part is empty, copy the first)
        swap the roles of the two areas;  p <- 2p
```

*A worked run.* Take $38,91,14,67,25,80,53,9,72,46$ ($N=10$). Pass $p=1$ gives the runs $38\,91,\ 14\,67,\ 25\,80,\ 9\,53,\ 46\,72$ with 5 comparisons. Pass $p=2$ gives $14\,38\,67\,91,\ 9\,25\,53\,80,\ 46\,72$ with 6. Pass $p=4$ gives $9\,14\,25\,38\,53\,67\,80\,91,\ 46\,72$ with 7. Pass $p=8$ gives $9\,14\,25\,38\,46\,53\,67\,72\,80\,91$ with 8. The total is 26 comparisons in $\lceil\lg10\rceil=4$ passes.

*Correctness.* Invariant: before the pass with run length $p$, each block $R_{1+ap}..R_{\min((a+1)p,N)}$ with $a\ge0$ is ordered. A merge of two neighbouring ordered blocks is ordered, so the invariant holds for $2p$. The loop ends when $p\ge N$, and then the whole file is one block. Stability follows from the stable merge.

*Cost.* The passes are exactly $\lceil\lg N\rceil$, whatever the input. Each pass moves every record once.

**Algorithm C5.5.2.4.7 (natural two-way merge sort, TAOCP Algorithm 5.2.4N).** Input: $R_1..R_N$. Output: the records sorted stably.

Node: Algorithm 5.2.4N · Lean: not yet stated

*The idea.* A stepdown is a place where $K_i>K_{i+1}$. The stepdowns cut the file into maximal ascending runs. Merge the runs in pairs, and repeat until one run is left. The merged run of a pair may join the next run by chance, and then the next pass has fewer runs.

*The steps.*

```text
procedure NaturalMergeSort(R, N):
    loop:
        cut R into its maximal ascending runs U_1, ..., U_r
        if r = 1: return
        replace each pair (U_1, U_2), (U_3, U_4), ... by its merge
            (a last unpaired run is kept as it is)
```

The book's version reads the file from both ends at once, merges the leftmost run with the rightmost run (read from right to left), and writes the results alternately at the two ends of the other area. It pairs the runs in a different way, so its merges and its comparison counts can differ from those of this version. Each of its passes also turns $r$ runs into at most $\lceil r/2\rceil$ runs.

*A worked run.* Take $41,63,77,20,35,58,12,90,31,44,52,8$. The runs are $41\,63\,77,\ 20\,35\,58,\ 12\,90,\ 31\,44\,52,\ 8$ ($r=5$). The first pass merges the first two (4 comparisons), the next two (4 comparisons), and keeps $8$: 8 comparisons. The result is $20\,35\,41\,58\,63\,77,\ 12\,31\,44\,52\,90,\ 8$ ($r=3$). The second pass costs 10 comparisons and gives $12\,20\,31\,35\,41\,44\,52\,58\,63\,77\,90,\ 8$. The third pass merges the last two with 1 comparison. The total is 19 comparisons in 3 passes.

*Correctness.* Invariant: each pass keeps all records, and each run is ordered. The merged runs are ordered, and a run of the next pass is a union of whole runs, so the list of runs ends at one ordered run.

*Cost.* See Theorem C5.5.2.4.4(b) and (c).

**Algorithm C5.5.2.4.8 (list merge sort, TAOCP Algorithm 5.2.4L).** Input: records $R_1..R_N$ with a link field $L_j$. Output: the links, so that starting from a head $H$ and following the links gives the records in ascending order (stably), and the last link is 0.

Node: Algorithm 5.2.4L · Lean: not yet stated

*The idea.* Start with the chain $1\to2\to\cdots\to N$, which is $N$ runs of length 1. In a pass with run length $p$, cut the chain into pieces of $p$ records, merge neighbouring pieces by changing links, and join the results into one chain. The book marks the ends of pieces by the sign of the link and works on two chains. This handbook cuts by counting, which has the same merges.

*The steps.*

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

*A worked run.* Take $K_1..K_7=52,17,83,40,66,25,31$. The pass $p=1$ merges $(1,2),(3,4),(5,6)$ and carries 7. The order of record numbers is $2,1,4,3,6,5,7$, that is the keys $17,52,40,83,25,66,31$, with 3 comparisons. The pass $p=2$ gives the order $2,4,1,3,6,7,5$ (keys $17,40,52,83,25,31,66$) with 5 comparisons. The pass $p=4$ gives $2,6,7,4,1,5,3$ (keys $17,25,31,40,52,66,83$) with 6 comparisons, and the final links are $L_1..L_7=5,6,0,1,3,7,4$ with head $H=2$. The total is 14 comparisons, and no record moved.

*Correctness.* Invariant: before the pass with $p$, the chain from $H$ is a concatenation of ordered pieces of $p$ records (the last may be shorter) that holds every record once. Each merge keeps its two pieces' records, and the output chain is the concatenation of the merged pieces, which gives the invariant for $2p$. A tie takes the piece that comes first in the chain, so the sort is stable.

*Cost.* The passes and the comparisons are the same as in Algorithm C5.5.2.4.6, for the same input, since the pieces and the merges are the same. Each pass changes at most $N$ links and moves no record. To place the records in order in memory, one more permutation step is needed.

**Program C5.5.2.4.9 (list merge sort in MIX, TAOCP Program 5.2.4L).** The book packs the link in the field $(0:2)$ and the key in $(3:5)$ of one word, and keeps $p,q,s,t$ in the index registers. This chapter does not copy the listing. The time of its inner loop is dominated by the three actions of one step: compare two keys, store one link, and advance one pointer.

Node: Program 5.2.4L · Lean: not yet stated

| Quantity | Value |
|---|---|
| passes | $\lceil\lg N\rceil$ |
| comparisons per pass | at most $N-1$ |
| link stores per pass | about $N$ |
| time on average (book) | $10N\lg N+4.92N$ units, small spread |

*Check.* The book states that the program is about 10 to 20 percent faster than the sequential merge sorts of Algorithms C5.5.2.4.6 and C5.5.2.4.7 and needs $N$ link fields in place of $N$ extra records.

#### Table 1: the cost of one merge

Computed by merging all $\binom{m+n}{m}$ interleavings of $m$ and $n$ records. The mean is $m+n-\frac m{n+1}-\frac n{m+1}$ in every row.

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

Computed by running both sorts on all $N!$ permutations. The straight sort is bottom-up (Algorithm C5.5.2.4.6). The natural sort is Algorithm C5.5.2.4.7, and its counts are the comparisons of its merges, without the scans that find the runs. The column "formula" is the closed form of Theorem C5.5.2.4.3(b). The column "top-down" is $N\lceil\lg N\rceil-2^{\lceil\lg N\rceil}+1$, which is the largest count when each file is cut in two halves (Exercise 5.2.4-23). In this table it differs from the bottom-up count only for $N=5$ and $N=9$. The last column is $\lceil\lg N!\rceil$, the number of comparisons that no method can beat in the worst case (Section 5.3.1).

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

The table lists the 23 exercises of Section 5.2.4. The ratings and markers come from the map. The Topic column gives the subject in one phrase. X3 has solutions of all 23 exercises of this section.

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

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V3/S5_2_4.lean`, in the namespace `TAOCP.S5_2_4`. It has no `sorry`. Records are elements of a type with a key into a linear order, as in Section 5.2.1. The file defines the two-way merge `TAOCP.S5_2_4.merge` with its comparison count `TAOCP.S5_2_4.cmps`, the top-down merge sort `TAOCP.S5_2_4.msort`, and the bottom-up merge sort `TAOCP.S5_2_4.bsort` (passes `TAOCP.S5_2_4.passRuns`, `TAOCP.S5_2_4.bu`). It proves that the merge of sorted lists is sorted, a permutation of the concatenation, and stable (`TAOCP.S5_2_4.merge_sorted`, `TAOCP.S5_2_4.merge_perm`, `TAOCP.S5_2_4.merge_filter_key`). The comparison count of a merge is between $\min(m,n)$ and $m+n-1$, and both bounds are reached (`TAOCP.S5_2_4.min_le_cmps`, `TAOCP.S5_2_4.cmps_succ_le`, `TAOCP.S5_2_4.exists_cmps_min`, `TAOCP.S5_2_4.exists_cmps_max`). Both sorts return a sorted, stable permutation of the input (`TAOCP.S5_2_4.msort_sorted`, `TAOCP.S5_2_4.msort_perm`, `TAOCP.S5_2_4.msort_filter_key`, `TAOCP.S5_2_4.bsort_sorted`, `TAOCP.S5_2_4.bsort_perm`, `TAOCP.S5_2_4.bsort_filter_key`). The top-down sort makes at most $N\lceil\lg N\rceil-2^{\lceil\lg N\rceil}+1$ comparisons (`TAOCP.S5_2_4.mcost_le_clog`), and the bottom-up sort makes $\lceil\lg N\rceil$ passes (`TAOCP.S5_2_4.bpasses_eq_clog`). The inversion count is computed during the top-down sort (`TAOCP.S5_2_4.msortInv_eq_invs`). The update merge is `TAOCP.S5_2_4.mergeU`, described by `TAOCP.S5_2_4.mem_mergeU` and `TAOCP.S5_2_4.mergeU_sorted`. Exercises 5.2.4-3, 7, 11 and 21 are stated and proved (`TAOCP.S5_2_4.Ex3.solved`, `TAOCP.S5_2_4.Ex7.solved`, `TAOCP.S5_2_4.Ex11.solved`, `TAOCP.S5_2_4.Ex21.solved`, files in `TAOCP/Solutions/S5_2_4/`). Exercises 2, 14 and 17 are only stated (`TAOCP.S5_2_4.Ex2.statement`, `TAOCP.S5_2_4.Ex14.statement`, `TAOCP.S5_2_4.Ex17.statement`, files in `TAOCP/Problems/S5_2_4/`), with no proof yet. Exercise 14 uses the list-merge model `TAOCP.S5_2_4.lsort` and its cost `TAOCP.S5_2_4.lcost`, and Exercise 17 uses the online sort `TAOCP.S5_2_4.onlineState`. The Node lines with "partial" name statements weaker than the item: the bounds of Theorem C5.5.2.4.3 are proved for the top-down sort only, and only part (a) of Theorem C5.5.2.4.4 is stated. Left out: Algorithm N (natural merge), Algorithm L on linked records, the MIX programs and their times, and the other exercises.


### Notes and history

Merge sorting is one of the first methods proposed for computer sorting, and von Neumann described it in 1945. The railway network of Exercise 5.2.4-19 gives a picture of merging with stacks. The merge sorts are the base of the external sorting of Section 5.4.
