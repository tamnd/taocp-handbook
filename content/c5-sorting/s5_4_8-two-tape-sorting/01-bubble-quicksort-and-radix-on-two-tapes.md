---
title: Bubble sort, quicksort and radix sort on two tapes
follows: "5.4.8"
nodes: [5.4.8-def-pass, 5.4.8-thm-pass-inversions, 5.4.8-thm-pass-count, 5.4.8-alg-order-p-bubble, 5.4.8-def-stack-model, 5.4.8-alg-tape-quicksort, 5.4.8-thm-quick-cost, 5.4.8-alg-two-tape-radix, 5.4.8-thm-zones]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.2.2, C5.5.2.4]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Bubble sort, quicksort and radix sort on two tapes

### Overview

A merge needs three tapes at the same time, two to read and one to write. With two tapes this fails, so a two-tape sort must read a file more than once, and it may read backward. This part of the chapter treats three methods that do this. The order-$P$ bubble sort makes a pass over a file with a small selection tree in memory, and it takes $\lceil I/P\rceil$ passes, where $I$ is the largest number of larger records to the left of any record. The tape quicksort uses the two tapes as two stacks and partitions with three scans. The radix sort reads the file twice for each bit of the key.

The part proves what each pass does to the inversions, finds the exact distribution of the number of passes of the bubble sort, and solves the recurrences of the quicksort in closed form. The generating function step and the asymptotic step are kept apart, and each asymptotic formula has a table of exact values next to it. The last result is a statement about the Hennie and Stearns simulation of four tapes on two.

### The ideas

**Order-$P$ bubble pass.** Read the file, keep the $P$ largest keys seen so far in memory, and write out the smallest of the $P+1$ records in memory after each read. A record with $P$ or more larger records to its left is written at once and loses $P$ inversions. A record with fewer is held until all of them are behind it, and loses all.

**Two stacks.** Each tape is a stack. Reading a tape backward reads from the top of its data down, and reading it forward reads from the bottom up. The file is the first stack, followed by the second stack read from its top, and a partition copies from one stack to the other.

**Bits of the key.** A distribution on one bit needs two output piles. With one output tape the file is read twice, once for each bit value.

### Definitions, results and proofs

**Definition C5.5.4.8.1 (the order-$P$ bubble pass).** Let $P\ge1$. A pass over a file $a_1,\ldots,a_N$ of distinct keys keeps a set $Q$ in memory that is empty at the start. For $i=1,\ldots,N$ it adds $a_i$ to $Q$, and if $|Q|>P$ it writes the smallest element of $Q$ to the output and removes it from $Q$. At the end it writes the elements of $Q$ in increasing order. The number of inversions of an element $x$ in a file is the number $g(x)$ of elements larger than $x$ to its left.

Node: 5.4.8-def-pass · Lean: not yet stated

*Explanation.* For $P=1$ the set $Q$ holds one record, and the pass is one pass of the bubble sort. For larger $P$ the memory holds a small priority queue, and the pass does the work of $P$ passes of the bubble sort.

*Example 1.* $P=2$ and the file $5,2,7,1,6,3,4,0$. The set $Q$ is $\{5\}$, $\{2,5\}$, then $\{2,5,7\}$ with the write of 2, then $\{1,5,7\}$ with the write of 1, then $\{5,6,7\}$ with the write of 5, then $\{3,6,7\}$ with the write of 3, then $\{4,6,7\}$ with the write of 4, then $\{0,6,7\}$ with the write of 0. At the end the pass writes 6 and 7. The output is $2,1,5,3,4,0,6,7$.

*Example 2.* $P=3$ and the file $3,1,2$. The set $Q$ is $\{3\},\{1,3\},\{1,2,3\}$, and nothing is written until the end. The pass writes $1,2,3$ at the end. One pass sorts a file of at most $P$ records.

**Theorem C5.5.4.8.2 (a pass lowers each inversion count by $P$).** Take a file of distinct keys. After one order-$P$ bubble pass, each element $x$ has the inversion count $\max(g(x)-P,0)$ in the new file, where $g(x)$ is its count in the old file. Before and after the pass, the file is sorted if and only if every inversion count is zero. After $r$ passes the count of $x$ is $\max(g(x)-rP,0)$. The file is sorted after $\lceil I/P\rceil$ passes and not before, where $I=\max_xg(x)$.

Node: 5.4.8-thm-pass-inversions · Lean: not yet stated

*Plan.* First an invariant of the set $Q$, and then two cases for an element $x$.

*Proof.* Invariant: after the read of $a_i$ and the write that follows, $Q$ holds the $\min(P,i)$ largest of $a_1,\ldots,a_i$. It holds for $i=0$. If $Q$ holds the $P$ largest of $a_1,\ldots,a_{i-1}$, then the $P+1$ largest of $\{a_i\}\cup Q$ with the smallest removed are the $P$ largest of $a_1,\ldots,a_i$, since an element outside $Q$ is smaller than every element of $Q$.

Let $x=a_i$ and $g=g(x)$. Case $g\ge P$. At least $P$ elements to the left of $x$ are larger than $x$, so all $P$ elements of $Q$ (the $P$ largest of the prefix) are larger than $x$. After adding $x$ the smallest of $Q$ is $x$, and $x$ is written at once. The elements written before $x$ are those elements of the prefix that are not in $Q$. Of the $g$ larger ones, $P$ are in $Q$, so $g-P$ are written before $x$. No element after $x$ is written before $x$. The new count is $g-P$.

Case $g<P$. The $g$ larger elements to the left of $x$ are the $g$ largest elements of the prefix, and $g\le\min(P,i-1)$, so they are in $Q$ when $x$ is read. After $x$ is added, either $|Q|\le P$ and nothing is written, or $|Q|=P+1$ and the smallest element is written. That element is $x$ only if all $P$ old elements of $Q$ are larger than $x$, which would give $g\ge P$. So $x$ stays in $Q$. While $x$ is in $Q$, the element written is the smallest of $Q$, which is at most $x$. So no element larger than $x$ is written while $x$ waits. Before $x$ is read, the elements written are elements of the prefix that are not in $Q$, and the $g$ larger ones are in $Q$. So no larger element is written before $x$, and the new count of $x$ is 0.

The new count of $x$ is $\max(g-P,0)$ in both cases. A file is sorted if and only if every count is 0. By induction the count after $r$ passes is $\max(g-rP,0)$, and it is 0 for all $x$ exactly when $rP\ge I$. $\square$

*Example 1.* The file $5,2,7,1,6,3,4,0$ with $P=2$. The counts $g$ in file order are $0,1,0,3,1,3,3,7$. The file after the pass is $2,1,5,3,4,0,6,7$, and its counts in file order are $0,1,0,1,1,5,0,0$. The elements 1, 3 and 4 go from 3 to 1, the element 0 goes from 7 to 5, and the elements 5, 2, 7 and 6 go from at most 1 to 0.

*Example 2.* The same file with $P=3$. The pass writes $1,2,3,4,0,5,6,7$, and the counts in file order are $0,0,0,0,4,0,0,0$, so only the element 0 has a count above 0, and it has $7-3=4$. The file is sorted after $\lceil7/3\rceil=3$ passes.

**Theorem C5.5.4.8.3 (the number of passes, added by the handbook).** Let the file be a uniformly random permutation of $N$ keys. The count of the $i$-th record (the number of larger keys to its left) is uniform on $\{0,\ldots,i-1\}$, and the $N$ counts are independent. So for an integer $t\ge0$, $\Pr(I\le t)=\prod_{i=1}^{N}\min\!\Big(1,\frac{t+1}{i}\Big)=\frac{(t+1)!\,(t+1)^{N-t-1}}{N!}\quad(t+1\le N),$ and $\Pr(I\le t)=1$ for $t+1\ge N$. The number of passes of the order-$P$ bubble sort is $\lceil I/P\rceil$, with $\Pr(\text{passes}\le r)=\Pr(I\le rP)$. The mean of $I$ is $\mathbb E[I]=\sum_{t=0}^{N-1}\bigl(1-\Pr(I\le t)\bigr)$.

Node: 5.4.8-thm-pass-count · Lean: not yet stated

*Plan.* A product of independent uniform counts gives the distribution, and a sum of tail probabilities gives the mean.

*Proof.* The relative rank of $a_i$ among $a_1,\ldots,a_i$ is uniform on $i$ values and independent of the ranks of the others, and the count of $a_i$ is the number of larger ones among the first $i$ elements, which is $i$ minus its rank. So the counts are independent and uniform on $\{0,\ldots,i-1\}$. The event $I\le t$ is the event that every count is at most $t$. For $i\le t+1$ this is certain, and for $i>t+1$ it has probability $(t+1)/i$. The product of the factors with $i\ge t+2$ is $(t+1)^{N-t-1}(t+1)!/N!$. The mean of a non-negative integer variable is $\sum_{t\ge0}\Pr(I>t)$. $\square$

*Example 1.* $N=3$: $\Pr(I\le0)=1/6$, $\Pr(I\le1)=2!\cdot2^{1}/3!=2/3$, $\Pr(I\le2)=1$. So $\mathbb E[I]=(1-1/6)+(1-2/3)=7/6$. A direct count over the six permutations of $\{1,2,3\}$ gives $I=0$ for $123$, $I=1$ for $132,213,312$ and $I=2$ for $231,321$. The total is $0+3+4=7$, and the mean is $7/6$.

*Example 2.* $N=4$, $t=1$: $\Pr(I\le1)=2^{2}\cdot2!/4!=1/3$. Of the 24 permutations, 8 have all counts at most 1. The mean is $15/8$ (Table 1).

*The asymptotic step.* By the analysis of the bubble sort in TAOCP Section 5.2.2, $\mathbb E[I]=N-\sqrt{\pi N/2}+\tfrac23+O(N^{-1/2})$. The step is quoted here, and not proved. Table 1 gives the exact values from the formula above next to the asymptotic formula. The difference falls like $N^{-1/2}$.

**Definition C5.5.4.8.4 (the two-stack model of a file).** Tape 0 and tape 1 are stacks. A file is a list $w_1,\ldots,w_N$ with $w_1$ at the bottom of tape 0 and $w_N$ at its top, as the first stack, followed by the second stack read from its top. A subfile is the top $n$ records of a stack. Reading a subfile backward reads from the top down, and reading it forward reads from the bottom up, and each read counts 1. Copying a record writes it on the top of the other stack. The order of the keys on tape 0 is increasing from bottom to top, and on tape 1 it is decreasing from bottom to top. A subfile is sorted if the keys are in the order of its tape.

Node: 5.4.8-def-stack-model · Lean: not yet stated

*Explanation.* The two orders make the file, read from the bottom of tape 0 to its top and then from the top of tape 1 to its bottom, a list in increasing order when the first part is on tape 0 and the second on tape 1 and both are sorted and the keys of tape 0 are below those of tape 1. Moving a record from one tape to the other keeps the file in order.

*Example 1.* Tape 0 holds $2,4,6$ (bottom to top) and tape 1 holds $9,7$ (bottom to top, decreasing). The list is $2,4,6,7,9$.

*Example 2.* A subfile of 3 on tape 0 with the records $5,1,4$ is read backward as $4,1,5$ and forward as $5,1,4$.

**Theorem C5.5.4.8.5 (the mean cost of the two-stack quicksort, with a closed form).** Let the keys be distinct and in random order, so that each pivot has each rank with equal probability and the subfiles are random. Let $X_N$ be the mean number of reads of $\mathrm{TapeQuick}(s,s,N)$ and $Y_N$ that of $\mathrm{TapeQuick}(s,1-s,N)$. The reads of the scans and copies are counted, and the in-memory sort of $N\le M$ records is not, so both are 0 for $N\le M$. For $N>M$, $X_N=3N+1+\frac2N\sum_{j=0}^{N-1}Y_j,\qquad Y_N=3N+1+\frac{N+1}2+\frac1N\sum_{j=0}^{N-1}(X_j+Y_j).$ With $Z_N=Y_N-X_N$, for $N>M$ $Z_N=\frac{N+1}3+\frac{\binom{M+2}{3}}{N(N-1)},\qquad (N+1)X_{N+1}=(N+2)X_N+6N+4+2Z_N,\qquad X_{M+1}=3M+4 .$ The numbers $X_N$, $Y_N$ are rational numbers computed from these equations, and $X_N=\tfrac{20}3N\ln N+O(N)$.

Node: 5.4.8-thm-quick-cost · Lean: not yet stated

*Plan.* The recurrences come from the cost of one call. The difference $Z_N$ has a first-order recurrence. The sum for $X_N$ telescopes after division by $N+1$. The generating function is not needed, because the sums are of the form $\sum_{j<N}$ and a difference of two consecutive $N$ removes them. The asymptotic step is the last one.

*Proof.* Let the pivot have the rank $k$ in the order of tape $s$, $1\le k\le N$, each with probability $1/N$, so that there are $k-1$ small and $N-k$ large records. For $d=s$ a call makes $3N$ reads in scans, 1 read to move the pivot, and the two recursive calls of the type $s\to1-s$ on $k-1$ and $N-k$ records. The mean over $k$ is $X_N=3N+1+\frac1N\sum_k(Y_{k-1}+Y_{N-k})$, and the two sums are equal. For $d\ne s$ the calls are of type $s\to1-s$ on $k-1$ records, and in place on $N-k$ records, and $k$ copies. So $Y_N=3N+1+\frac1N\sum_k(Y_{k-1}+X_{N-k}+k)$, and $\frac1N\sum_kk=(N+1)/2$.

Subtract the first from the second: $Z_N=\frac{N+1}2-\frac1N\sum_{j<N}Z_j$ for $N>M$, because $Y_j+X_j-2Y_j=-Z_j$. So $NZ_N+\sum_{j<N}Z_j=N(N+1)/2$. The same equation for $N+1$, minus this one, gives $(N+1)Z_{N+1}-(N-1)Z_N=N+1$, for $N>M$. The function $(N+1)/3$ solves it, since $(N+1)(N+2)/3=(N-1)(N+1)/3+(N+1)$. The homogeneous equation $(N+1)h_{N+1}=(N-1)h_N$ has the solution $h_N=1/(N(N-1))$. So $Z_N=(N+1)/3+c/(N(N-1))$ for $N>M$. At $N=M+1$ all $Z_j$ with $j\le M$ are zero, so $Z_{M+1}=(M+2)/2$, which gives $c=(M+2)(M+1)M/6=\binom{M+2}{3}$.

From the first recurrence, $NX_N=3N^2+N+2\sum_{j<N}Y_j$ and $Y_j=X_j+Z_j$. The difference of the equations for $N+1$ and $N$ is $(N+1)X_{N+1}-NX_N=6N+4+2X_N+2Z_N$, which is the third equation. For $N=M+1$ all $Y_j$ are zero, so $X_{M+1}=3M+4$. $\square$

*Example 1.* $M=2$. $Z_3=4/3+4/6=2$, $X_3=10$ and $Y_3=12$. The third equation at $N=3$ reads $4X_4=5X_3+6\cdot3+4+2Z_3=50+22+4=76$, so $X_4=19$. Also $Z_4=5/3+4/12=2$, so $Y_4=21$.

*Example 2.* Brute force. For $M=2$ the machine of the algorithm was run on all $4!=24$ permutations of 4 keys and all 720 permutations of 6 keys. The mean reads are $19$ and $\frac{607}{15}$ for $X_4$ and $X_6$, and $21$ and $\frac{644}{15}$ for $Y_4$ and $Y_6$, the same as the recurrence.

*The asymptotic step.* Put $x_N=X_N/(N+1)$. The third equation gives $x_{N+1}=x_N+\dfrac{6N+4+2Z_N}{(N+1)(N+2)}$ for $N>M$. For fixed $M$, $Z_N=(N+1)/3+O(N^{-2})$, so the term is $\dfrac{(20/3)N+14/3}{(N+1)(N+2)}+O(N^{-3})=\dfrac{20}{3N}+O(N^{-2})$. The sum of the terms from $M+1$ to $N-1$ is $\frac{20}3\ln N+O(1)$, so $x_N=\frac{20}3\ln N+O(1)$ and $X_N=\frac{20}3N\ln N+O(N)$. The constant of the $O(N)$ term depends on $M$: Table 3 shows that it is about $-14.06$ for $M=10$.

*Check.* Table 2 lists the exact $X_N,Y_N$ for $M=2$, and Table 3 lists $X_N$ for $M=10$ next to $\frac{20}3N\ln N$.

**Theorem C5.5.4.8.6 (merge sorting on two tapes by zones, Hennie and Stearns, in the form of Karp).** Statement, with the cost count proved and the rest cited. Two tapes can simulate a balanced four-tape merge sort of $N$ blocks with $O(N(\log N)^2)$ tape motion in the worst case. Tape 1 holds four tracks, one for each simulated tape, and each track is cut into zones of $1,2,4,\ldots$ blocks, and each zone is full or empty. Tape 2 is a work area. A fetch of the next block of a track takes the first block of the first non-empty zone $k$, and moves the other $2^k-1$ blocks of that zone to the zones $0,\ldots,k-1$, which are then full. This costs $O(2^k)$ tape motion. The cost of the fetches of one pass is $O(F\log F)$ for $F$ fetches: zone $k$ is used again only after the zones $0,\ldots,k-1$ are empty, which takes $2^k-1$ fetches, so at most $F/2^k+1$ fetches use a zone $\ge k$, and the total is at most $c\sum_k(F/2^k+1)2^k=O(F\log F)$ with $k$ up to $\lg F$. There are $\lceil\lg N\rceil$ passes. The details of the simulation, with writing in the middle of tape 1, are in the paper of Hennie and Stearns (J. ACM 13, 1966) and in Section 5.4.8, and are not repeated here.

Node: 5.4.8-thm-zones · Lean: not yet stated

### Algorithms and programs

**Algorithm C5.5.4.8.7 (order-$P$ bubble sort on two tapes).** Input: a file on tape A, $P\ge1$, and room in memory for $P+1$ records. Output: the sorted file on the tape that the last pass writes.

Node: 5.4.8-alg-order-p-bubble · Lean: not yet stated

*The idea.* Make passes. Each pass reads one tape forward and writes the other tape forward, with the priority queue of Definition C5.5.4.8.1. The roles of the tapes change after each pass. Stop after the first pass whose output is in order.

*The steps.*

```text
procedure OrderPBubble(src, dst, P):
    repeat:
        rewind src;  rewind dst
        Q <- empty;  sorted <- true;  last <- -infinity
        while src has a record r:
            insert r into Q
            if |Q| > P:
                x <- delete-min(Q)
                write x to dst;  if x < last: sorted <- false
                last <- x
        while Q is not empty:
            x <- delete-min(Q);  write x to dst
            if x < last: sorted <- false
            last <- x
        swap(src, dst)
    until sorted
    return src
```

*A worked run.* $P=2$ and the file $5,2,7,1,6,3,4,0$ on tape A. Pass 1 writes $2,1,5,3,4,0,6,7$ on B. Pass 2 reads B and writes $1,2,3,0,4,5,6,7$ on A. Pass 3 writes $1,0,2,3,4,5,6,7$ on B. Pass 4 writes $0,1,2,3,4,5,6,7$ on A. In pass 4 no record written is smaller than the one before it, so `sorted` stays true and the loop stops with the sorted file on A. The largest count is $I=7$, and $\lceil7/2\rceil=4$ passes are made, as Theorem C5.5.4.8.2 predicts.

*Correctness.* Invariant: after $r$ passes the count of each element is $\max(g-rP,0)$ (Theorem C5.5.4.8.2). The flag `sorted` is true at the end of a pass exactly when the pass wrote an increasing sequence, that is, when its output is sorted. By the invariant the output of pass $r$ is sorted exactly when $rP\ge I$. So the loop stops after the first such pass, and the tape it wrote holds the sorted file.

*Cost.* The sort makes $\max(1,\lceil I/P\rceil)$ passes (one pass when the input is already sorted), and each pass reads and writes $N$ records, $O(\log P)$ comparisons for each record with a heap. For $P=1$ the cost is the bubble sort. The mean number of passes is in Table 1. The sort reads each tape forward only, so it needs no backward reading.

**Algorithm C5.5.4.8.8 (quicksort on two stacks).** Input: a subfile of $n$ records with distinct keys on the top of tape $s$, a target tape $d$ (either $s$ or the other tape), and $M$, the number of records that fit in memory. Output: the same records, sorted in the order of tape $d$, as the top of tape $d$, and the records are no longer on tape $s$ unless $d=s$.

Node: 5.4.8-alg-tape-quicksort · Lean: not yet stated

*The idea.* Take the top record of the subfile as the pivot $K$, and call a record small if it is before $K$ in the order of tape $s$, and large if it is after $K$. Copy the large ones, then the pivot, then the small ones to the other tape $o$, by three scans. The other tape now holds large, pivot, small, from bottom to top. Sort the small ones on top, move the pivot, and sort the large ones. If the result must be on the other tape, copy the small ones and the pivot back.

*The steps.*

```text
procedure TapeQuick(s, d, n):
    if n <= M:  read the n records, sort in memory, write them to tape d in its order;  return
    o <- 1 - s;  K <- top record of tape s
    scan the n records from the top down:   copy each large record to tape o
    scan the n records from the bottom up:  copy K to tape o
    scan the n records from the top down:   copy each small record to tape o
    remove the n records from tape s                  # the head is at their start
    a <- number of small records;  c <- n - 1 - a     # c large records
    TapeQuick(o, s, a)                      # the small records, sorted onto tape s
    move the top record of tape o (the pivot K) to tape s
    if d = s:
        TapeQuick(o, s, c)                  # the large ones go above K on tape s
    else:
        TapeQuick(o, o, c)                  # the large ones, sorted in place on tape o
        move the a+1 top records of tape s to tape o     # K and the small ones, read from the top
```

*A worked run.* $M=2$ and tape 0 holds $1,5,2,6,3,4$ from bottom to top, so $K=4$ and the call is $\mathrm{TapeQuick}(0,0,6)$.

| event | tape 0 (bottom to top) | tape 1 (bottom to top) | reads so far |
|---|---|---|---|
| start | 1 5 2 6 3 4 | empty | 0 |
| three scans, pivot 4 (large 6 5, then 4, then small 3 2 1) | empty | 6 5 4 3 2 1 | 18 |
| call on the 3 small records, pivot 1, three scans (9 reads) | 1 2 3 | 6 5 4 | 27 |
| the 2 records 2, 3 are sorted in memory onto tape 1 | 1 | 6 5 4 3 2 | 27 |
| move the pivot 1 to tape 1 (1 read) | empty | 6 5 4 3 2 1 | 28 |
| copy 3 records back to tape 0 (3 reads) | 1 2 3 | 6 5 4 | 31 |
| move the pivot 4 to tape 0 (1 read) | 1 2 3 4 | 6 5 | 32 |
| the 2 large records are sorted in memory onto tape 0 | 1 2 3 4 5 6 | empty | 32 |

The sort used 32 reads. In the call on 3 records, the pivot 1 is the top of tape 1. In the order of tape 1, which is decreasing, the record 1 is the last one, so the records 2 and 3 are the small ones of this call, and there are no large ones.

*Correctness.* Invariant: at each call, the $n$ records of the subfile are on top of tape $s$, and the call leaves them, sorted, on top of tape $d$ and changes nothing below. After the three scans, tape $o$ holds, from bottom to top, the large records, then $K$, then the small ones. In the order of tape $s$ the small ones precede $K$ and the large ones follow $K$. The recursive call on the small ones is on tape $o$ with target $s$, which puts them sorted on tape $s$. The pivot goes above them, and for $d=s$ the large ones go above it, and the whole is sorted in the order of tape $s$. For $d\ne s$ the large ones are sorted in place on tape $o$, in the order of tape $o$, which is the reverse of the order of tape $s$, so they are at the bottom of the result. Reading the $a+1$ top records of tape $s$ from the top puts $K$ and then the small ones from the largest to the smallest on tape $o$, above the large ones, and this is the order of tape $o$. An exhaustive run over all permutations of up to 7 records for $M=1$ and $M=2$ ended with a sorted file and an empty second tape, for both targets.

*Cost.* Each call with $n>M$ makes three scans of $n$ records, moves the pivot once, and for $d\ne s$ copies $a+1$ records back.

**Algorithm C5.5.4.8.9 (radix sort on two tapes, one bit at a time).** Input: a file of $N$ records on tape A with keys of $b$ bits. Output: the sorted file on one tape, stable.

Node: 5.4.8-alg-two-tape-radix · Lean: not yet stated

*The idea.* For each bit, from the lowest to the highest, read the source tape twice. In the first read copy the records with bit 0 to the other tape. In the second read copy the records with bit 1 to the same tape. The other tape then holds all zeros and then all ones, and it is the source of the next bit.

*The steps.*

```text
procedure TwoTapeRadix(A, B, b):
    src <- A;  dst <- B
    for j <- 1 to b:
        rewind src;  rewind dst
        for v <- 0 to 1:
            rewind src
            while src has a record r:
                if bit(key[r], j) = v:  append r to dst
        swap(src, dst)                      # dst is now the empty-to-be-overwritten tape
    return src
```

*A worked run.* $b=2$ and the file $10,11,01,00,11',10',01'$ with the keys in binary and a prime on the second record of the same key. Bit 1 (the last): the zeros are $10,00,10'$ and the ones are $11,01,11',01'$, so tape B is $10,00,10',11,01,11',01'$. Bit 2: the zeros are $00,01,01'$ and the ones are $10,10',11,11'$. Tape A is $00,01,01',10,10',11,11'$, and the sort is done. The $2b=4$ passes read $28$ records.

*Correctness.* Invariant: after the passes for bits $1,\ldots,j$, the file is sorted on the $j$ lowest bits, and records with equal lowest $j$ bits are in the input order. The two reads for bit $j+1$ put the records with bit 0 before those with bit 1, and keep the old order inside each group. This is Theorem C5.5.2.5.2 with two piles.

*Cost.* $2b$ passes, each of $N$ reads, so $2bN$ reads and $bN$ writes. No tape is read backward. The sort has no comparisons, and the number of passes does not depend on $N$ but on the key length.

### Tables

#### Table 1: the maximal inversion count and the passes of the bubble sort

Exact, from the formulas of Theorem C5.5.4.8.3, with rational arithmetic. The column $\mathbb E[I]$ is the mean of $I$. The last column is the asymptotic formula $N-\sqrt{\pi N/2}+\frac23$. The exact value of $\mathbb E[I]$ was also found by running all $N!$ permutations for $N\le7$, with the same result.

| $N$ | $\mathbb E[I]$ exact | decimal | $N-\sqrt{\pi N/2}+\frac23$ | mean passes, $P=1$ | $P=2$ | $P=3$ |
|---|---|---|---|---|---|---|
| 4 | 15/8 | 1.8750 | 2.1600 | 15/8 | 29/24 | 23/24 |
| 5 | 313/120 | 2.6083 | 2.8642 | 313/120 | 37/24 | 143/120 |
| 6 | 269/80 | 3.3625 | 3.5967 | 269/80 | 1397/720 | 211/144 |
| 7 | 20833/5040 | 4.1335 | 4.3507 | 20833/5040 | 11633/5040 | 8543/5040 |
| 8 | 66103/13440 | 4.9184 | 5.1218 | 66103/13440 | 109541/40320 | 15907/8064 |
| 16 | | 11.5092 | 11.6534 | | | |
| 64 | | 54.5680 | 54.6402 | | | |
| 256 | | 236.5776 | 236.6136 | | | |
| 1000 | | 961.0152 | 961.0334 | | | |

The mean of $\lceil I/P\rceil$ is $\sum_{r\ge0}\bigl(1-\Pr(I\le rP)\bigr)$. Algorithm C5.5.4.8.7 makes $\max(1,\lceil I/P\rceil)$ passes, which is one more than $\lceil I/P\rceil$ only for the sorted input, so its mean number of passes is larger by $1/N!$.

#### Table 2: one pass and four passes of the bubble sort, $P=2$

The file $5,2,7,1,6,3,4,0$, the counts $g$ of the elements in file order, and the file after each pass.

| pass | file | largest count $I$ |
|---|---|---|
| 0 | 5 2 7 1 6 3 4 0 | 7 |
| 1 | 2 1 5 3 4 0 6 7 | 5 |
| 2 | 1 2 3 0 4 5 6 7 | 3 |
| 3 | 1 0 2 3 4 5 6 7 | 1 |
| 4 | 0 1 2 3 4 5 6 7 | 0 |

#### Table 3: reads of the tape quicksort

Exact values for $M=2$, from the recurrences (rational numbers), and values for $M=10$ from the recurrences for large $N$ in floating point, with $X_N-\frac{20}3N\ln N$ divided by $N$.

| $N$ | $X_N$ ($M=2$) | $Y_N$ ($M=2$) |
|---|---|---|
| 3 | 10 | 12 |
| 4 | 19 | 21 |
| 5 | 146/5 | 157/5 |
| 6 | 607/15 | 644/15 |
| 7 | 158/3 | 388/7 |
| 8 | 2759/42 | 1444/21 |

| $N$ ($M=10$) | $X_N$ | $\frac{20}3N\ln N$ | $X_N/(N\ln N)$ | $(X_N-\frac{20}3N\ln N)/N$ |
|---|---|---|---|---|
| $10^3$ | 32033.5 | 46051.7 | 4.6373 | -14.0182 |
| $10^4$ | 473460.1 | 614022.7 | 5.1405 | -14.0563 |
| $10^5$ | 6269139.4 | 7675283.6 | 5.4453 | -14.0614 |
| $10^6$ | 78041304.8 | 92103403.7 | 5.6488 | -14.0621 |
| $10^7$ | 933917925.7 | 1074539710.1 | 5.7942 | -14.0622 |

The ratio $X_N/(N\ln N)$ rises slowly to $20/3=6.667$, because the term $O(N)$ is large. The last column is nearly constant, as the asymptotic step says.

### The exercises

The table lists the 10 exercises of Section 5.4.8. The ratings and markers come from the map. The Topic column gives the subject in one phrase. X3 has no solution of this section yet.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.4.8-1 | 20 |  | Using backward reading in the order-$P$ bubble sort | not yet stated | not yet in X3 |
| 5.4.8-2 | 26 | M | Closed form of the quicksort numbers $X_N$ and $Y_N$ | not yet stated | not yet in X3 |
| 5.4.8-3 | 38 |  | A comparison sort on two tapes with $O(N\log N)$ tape motion | not yet stated | not yet in X3 |
| 5.4.8-4 | 23 | M | A schedule that reaches the bound for a disconnected elevator problem | not yet stated | not yet in X3 |
| 5.4.8-5 | 23 | ▶ M | The order of the people after the up step of the elevator algorithm | not yet stated | not yet in X3 |
| 5.4.8-6 | 30 | M | The elevator problem with different numbers of people on each floor | not yet stated | not yet in X3 |
| 5.4.8-7 | 40 | M | A bus on a tree of roads | not yet stated | not yet in X3 |
| 5.4.8-8 | 32 | M | Permutations with all $u_k\le1$ for $b=1$ | not yet stated | not yet in X3 |
| 5.4.8-9 | 25 | ▶ M | The cocktail-shaker sort and the numbers $u_k$ for $b=1$ | not yet stated | not yet in X3 |
| 5.4.8-10 | 20 |  | Sorting a multireel file with two tapes | not yet stated | not yet in X3 |

### Lean

A search of the `TAOCP` folder of the Lean project for the words tape, bubble, quicksort, two-tape and elevator finds no file on this topic. Mathlib has `Nat.choose`, `Nat.factorial` and the harmonic numbers, which the formulas of this chapter use, but no statement of the order-$P$ bubble sort, of the quicksort recurrences or of the Hennie and Stearns simulation. All results here are not in Lean yet.

### Notes and history

The order-$P$ bubble sort is the bubble sort of Section 5.2.2 with a selection tree, and it is worth a thought when the file is nearly in order or when scratch tapes must be mounted by hand. The tape quicksort is due to Yoash (1965), and the zone simulation of tapes is due to Hennie and Stearns (1966), simplified for merging by Karp. The elevator part of this section is in the next chapter file.
