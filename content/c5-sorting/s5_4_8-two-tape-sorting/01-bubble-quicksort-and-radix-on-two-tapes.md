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

A merge reads two tapes and writes a third, so two tapes cannot merge; a two-tape sort must read the file more than once, and it may read backward. Three methods do this. The order-$P$ bubble sort passes the file through a small priority queue in memory, and it needs $\lceil I/P\rceil$ passes, where $I$ is the largest number of larger records to the left of any record. The tape quicksort uses the two tapes as two stacks and partitions with three scans. The radix sort reads the file twice for each bit of the key. For the bubble sort the section gives the exact distribution of the number of passes, for the quicksort it solves the recurrences in closed form, and it ends with the Hennie and Stearns simulation of four tapes on two. The reader needs the bubble sort of Section 5.2.2 and the list methods of Section 5.2.4.

### The ideas

Begin with the bubble sort, whose trouble is that a pass moves a large record far to the right but a small record only one place to the left. Let the memory hold $P$ records. Read the file, keep the $P$ largest keys seen so far, and after each read write out the smallest of the $P+1$ records in memory. A record that has $P$ or more larger records to its left is written at once, and it gains $P$ places; a record with fewer is held until all of its larger predecessors are behind it, and it gains all of them. So one pass does the work of $P$ passes of the plain bubble sort.

For the quicksort, think of each tape as a stack. Reading a tape backward reads from the top of its data down, and reading it forward reads from the bottom up. The file is the first stack followed by the second stack read from its top, and a partition copies records from one stack to the other, so that small keys end up on top and can be sorted first.

Distribution on the bits of the key needs two output piles, but two tapes leave only one to write on. The cure is to read the file twice for each bit, once to copy the zeros and once to copy the ones.

### Definitions, results and proofs

The order-$P$ pass is the basic operation, and everything about the bubble sort follows from what it does to the numbers of larger records on the left.

**Definition C5.5.4.8.1 (the order-$P$ bubble pass).** Let $P\ge1$. A pass over a file $a_1,\ldots,a_N$ of distinct keys keeps a set $Q$ in memory that is empty at the start. For $i=1,\ldots,N$ it adds $a_i$ to $Q$, and if $|Q|>P$ it writes the smallest element of $Q$ to the output and removes it from $Q$. At the end it writes the elements of $Q$ in increasing order. The number of inversions of an element $x$ in a file is the number $g(x)$ of elements larger than $x$ to its left.

Node: 5.4.8-def-pass · Lean: not yet stated

For $P=1$ the set $Q$ holds one record, and the pass is a pass of the ordinary bubble sort; for larger $P$ the memory acts as a small priority queue. The first example shows the queue at work with $P=2$ on the file $5,2,7,1,6,3,4,0$. The set $Q$ is $\{5\}$, $\{2,5\}$, then $\{2,5,7\}$ with the write of 2, then $\{1,5,7\}$ with the write of 1, then $\{5,6,7\}$ with the write of 5, then $\{3,6,7\}$ with the write of 3, then $\{4,6,7\}$ with the write of 4, then $\{0,6,7\}$ with the write of 0. At the end the pass writes 6 and 7, and the output is $2,1,5,3,4,0,6,7$. The large keys 6 and 7 stay in memory almost to the end, and the small key 0 is written late, so it has moved only a little to the left.

The edge case is a file shorter than the memory. For $P=3$ and the file $3,1,2$ the set $Q$ is $\{3\},\{1,3\},\{1,2,3\}$, nothing is written until the end, and the final write gives $1,2,3$. One pass sorts any file of at most $P$ records.

The next result says exactly what a pass does to each inversion count; it is the reason for the formula $\lceil I/P\rceil$.

**Theorem C5.5.4.8.2 (a pass lowers each inversion count by $P$).** Take a file of distinct keys. After one order-$P$ bubble pass, each element $x$ has the inversion count $\max(g(x)-P,0)$ in the new file, where $g(x)$ is its count in the old file. Before and after the pass, the file is sorted if and only if every inversion count is zero. After $r$ passes the count of $x$ is $\max(g(x)-rP,0)$. The file is sorted after $\lceil I/P\rceil$ passes and not before, where $I=\max_xg(x)$.

Node: 5.4.8-thm-pass-inversions · Lean: not yet stated

The key is to know at every moment what the memory holds: the $P$ largest records read so far. Once that is clear, an element $x$ either finds $P$ larger records in memory when it arrives, and is written at once, or finds fewer and waits.

*Proof.* First the invariant: after the read of $a_i$ and the write that follows, $Q$ holds the $\min(P,i)$ largest of $a_1,\ldots,a_i$. It holds for $i=0$. If $Q$ holds the $P$ largest of $a_1,\ldots,a_{i-1}$, then the $P+1$ largest of $\{a_i\}\cup Q$ with the smallest removed are the $P$ largest of $a_1,\ldots,a_i$, since an element outside $Q$ is smaller than every element of $Q$.

Let $x=a_i$ and $g=g(x)$. Suppose first $g\ge P$. At least $P$ elements to the left of $x$ are larger than $x$, so all $P$ elements of $Q$ (the $P$ largest of the prefix) are larger than $x$. After adding $x$ the smallest of $Q$ is $x$, and $x$ is written at once. The elements written before $x$ are those elements of the prefix that are not in $Q$. Of the $g$ larger ones, $P$ are in $Q$, so $g-P$ are written before $x$. No element after $x$ is written before $x$. The new count is $g-P$.

Suppose next $g<P$. The $g$ larger elements to the left of $x$ are the $g$ largest elements of the prefix, and $g\le\min(P,i-1)$, so they are in $Q$ when $x$ is read. After $x$ is added, either $|Q|\le P$ and nothing is written, or $|Q|=P+1$ and the smallest element is written. That element is $x$ only if all $P$ old elements of $Q$ are larger than $x$, which would give $g\ge P$. So $x$ stays in $Q$. While $x$ is in $Q$, the element written is the smallest of $Q$, which is at most $x$, so no element larger than $x$ is written while $x$ waits. Before $x$ is read, the elements written are elements of the prefix that are not in $Q$, and the $g$ larger ones are in $Q$. So no larger element is written before $x$, and the new count of $x$ is 0.

The new count of $x$ is $\max(g-P,0)$ in both cases. A file is sorted if and only if every count is 0. By induction the count after $r$ passes is $\max(g-rP,0)$, and it is 0 for all $x$ exactly when $rP\ge I$. $\square$

On the file $5,2,7,1,6,3,4,0$ the counts $g$ in file order are $0,1,0,3,1,3,3,7$. With $P=2$ the pass gives $2,1,5,3,4,0,6,7$ with counts $0,1,0,1,1,5,0,0$: the elements 1, 3 and 4 go from 3 to 1, the element 0 goes from 7 to 5, and the elements 5, 2, 7 and 6 go from at most 1 to 0. With $P=3$ the pass gives $1,2,3,4,0,5,6,7$, and only the element 0 keeps a positive count, namely $7-3=4$; the file is sorted after $\lceil7/3\rceil=3$ passes. The element with the largest count decides everything, which is why the next question is how large $I$ is for a random file.

**Theorem C5.5.4.8.3 (the number of passes, added by the handbook).** Let the file be a uniformly random permutation of $N$ keys. The count of the $i$-th record (the number of larger keys to its left) is uniform on $\{0,\ldots,i-1\}$, and the $N$ counts are independent. So for an integer $t\ge0$, $\Pr(I\le t)=\prod_{i=1}^{N}\min\!\Big(1,\frac{t+1}{i}\Big)=\frac{(t+1)!\,(t+1)^{N-t-1}}{N!}\quad(t+1\le N),$ and $\Pr(I\le t)=1$ for $t+1\ge N$. The number of passes of the order-$P$ bubble sort is $\lceil I/P\rceil$, with $\Pr(\text{passes}\le r)=\Pr(I\le rP)$. The mean of $I$ is $\mathbb E[I]=\sum_{t=0}^{N-1}\bigl(1-\Pr(I\le t)\bigr)$.

Node: 5.4.8-thm-pass-count · Lean: not yet stated

Independence turns the distribution of a maximum into a product, and the mean of a nonnegative integer variable is a sum of tail probabilities.

*Proof.* The relative rank of $a_i$ among $a_1,\ldots,a_i$ is uniform on $i$ values and independent of the ranks of the others, and the count of $a_i$ is the number of larger ones among the first $i$ elements, which is $i$ minus its rank. So the counts are independent and uniform on $\{0,\ldots,i-1\}$. The event $I\le t$ is the event that every count is at most $t$. For $i\le t+1$ this is certain, and for $i>t+1$ it has probability $(t+1)/i$. The product of the factors with $i\ge t+2$ is $(t+1)^{N-t-1}(t+1)!/N!$. The mean of a nonnegative integer variable is $\sum_{t\ge0}\Pr(I>t)$. $\square$

For $N=3$ the formula gives $\Pr(I\le0)=1/6$, $\Pr(I\le1)=2!\cdot2^{1}/3!=2/3$ and $\Pr(I\le2)=1$, so $\mathbb E[I]=(1-1/6)+(1-2/3)=7/6$. A direct count over the six permutations of $\{1,2,3\}$ agrees: $I=0$ for $123$, $I=1$ for $132,213,312$ and $I=2$ for $231,321$, a total of $0+3+4=7$ and a mean of $7/6$. For $N=4$ and $t=1$ the formula gives $\Pr(I\le1)=2^{2}\cdot2!/4!=1/3$, so 8 of the 24 permutations have all counts at most 1, and the mean is $15/8$ (Table 1).

The exact mean is easy to compute but hard to read. For large $N$ the analysis of the bubble sort in Section 5.2.2 gives $\mathbb E[I]=N-\sqrt{\pi N/2}+\tfrac23+O(N^{-1/2})$, which is quoted here without proof. Table 1 puts the exact values next to this formula, and the difference falls like $N^{-1/2}$, so for the first few passes of a random file, nearly all of the work is lowering the single largest count.

The quicksort needs a precise model of the two stacks before its cost can be stated.

**Definition C5.5.4.8.4 (the two-stack model of a file).** Tape 0 and tape 1 are stacks. A file is a list $w_1,\ldots,w_N$ with $w_1$ at the bottom of tape 0 and $w_N$ at its top, as the first stack, followed by the second stack read from its top. A subfile is the top $n$ records of a stack. Reading a subfile backward reads from the top down, and reading it forward reads from the bottom up, and each read counts 1. Copying a record writes it on the top of the other stack. The order of the keys on tape 0 is increasing from bottom to top, and on tape 1 it is decreasing from bottom to top. A subfile is sorted if the keys are in the order of its tape.

Node: 5.4.8-def-stack-model · Lean: not yet stated

The two opposite orders are chosen so that the whole file, read from the bottom of tape 0 to its top and then from the top of tape 1 to its bottom, is in increasing order when both parts are sorted and the keys of tape 0 are below those of tape 1; moving a record from one tape to the other then keeps the file in order. For instance tape 0 holding $2,4,6$ (bottom to top) and tape 1 holding $9,7$ (bottom to top) give the list $2,4,6,7,9$. The same subfile can be read two ways: a subfile $5,1,4$ on tape 0 is read backward as $4,1,5$ and forward as $5,1,4$.

Now the cost. The quicksort of Algorithm C5.5.4.8.8 below calls itself on two subfiles, and its mean cost satisfies two coupled recurrences, one for a result left on the same tape and one for a result that must go to the other.

**Theorem C5.5.4.8.5 (the mean cost of the two-stack quicksort, with a closed form).** Let the keys be distinct and in random order, so that each pivot has each rank with equal probability and the subfiles are random. Let $X_N$ be the mean number of reads of $\mathrm{TapeQuick}(s,s,N)$ and $Y_N$ that of $\mathrm{TapeQuick}(s,1-s,N)$. The reads of the scans and copies are counted, and the in-memory sort of $N\le M$ records is not, so both are 0 for $N\le M$. For $N>M$, $X_N=3N+1+\frac2N\sum_{j=0}^{N-1}Y_j,\qquad Y_N=3N+1+\frac{N+1}2+\frac1N\sum_{j=0}^{N-1}(X_j+Y_j).$ With $Z_N=Y_N-X_N$, for $N>M$ $Z_N=\frac{N+1}3+\frac{\binom{M+2}{3}}{N(N-1)},\qquad (N+1)X_{N+1}=(N+2)X_N+6N+4+2Z_N,\qquad X_{M+1}=3M+4 .$ The numbers $X_N$, $Y_N$ are rational numbers computed from these equations, and $X_N=\tfrac{20}3N\ln N+O(N)$.

Node: 5.4.8-thm-quick-cost · Lean: not yet stated

The sums over $j<N$ look as if they need generating functions, but they do not. The difference $Z_N$ obeys a recurrence of first order, because subtracting the equation for $N$ from the one for $N+1$ removes the sum, and the same trick then gives $X_N$.

*Proof.* Let the pivot have the rank $k$ in the order of tape $s$, $1\le k\le N$, each with probability $1/N$, so that there are $k-1$ small and $N-k$ large records. For $d=s$ a call makes $3N$ reads in scans, 1 read to move the pivot, and two recursive calls from tape $o$ to tape $s$, on $k-1$ and on $N-k$ records, each of the kind counted by $Y$. The mean over $k$ is $X_N=3N+1+\frac1N\sum_k(Y_{k-1}+Y_{N-k})$, and the two sums are equal. For $d\ne s$ the first call is again of the kind $Y$ on $k-1$ records, the second sorts $N-k$ records in place, which is the kind $X$, and $k$ records are copied back. So $Y_N=3N+1+\frac1N\sum_k(Y_{k-1}+X_{N-k}+k)$, and $\frac1N\sum_kk=(N+1)/2$.

Subtract the first from the second: $Z_N=\frac{N+1}2-\frac1N\sum_{j<N}Z_j$ for $N>M$, because $Y_j+X_j-2Y_j=-Z_j$. So $NZ_N+\sum_{j<N}Z_j=N(N+1)/2$. The same equation for $N+1$, minus this one, gives $(N+1)Z_{N+1}-(N-1)Z_N=N+1$, for $N>M$. The function $(N+1)/3$ solves it, since $(N+1)(N+2)/3=(N-1)(N+1)/3+(N+1)$. The homogeneous equation $(N+1)h_{N+1}=(N-1)h_N$ has the solution $h_N=1/(N(N-1))$. So $Z_N=(N+1)/3+c/(N(N-1))$ for $N>M$. At $N=M+1$ all $Z_j$ with $j\le M$ are zero, so $Z_{M+1}=(M+2)/2$, which gives $c=(M+2)(M+1)M/6=\binom{M+2}{3}$.

From the first recurrence, $NX_N=3N^2+N+2\sum_{j<N}Y_j$ and $Y_j=X_j+Z_j$. The difference of the equations for $N+1$ and $N$ is $(N+1)X_{N+1}-NX_N=6N+4+2X_N+2Z_N$, which is the third equation. For $N=M+1$ all $Y_j$ are zero, so $X_{M+1}=3M+4$. $\square$

For $M=2$ the formulas give $Z_3=4/3+4/6=2$, so $X_3=10$ and $Y_3=12$. The third equation at $N=3$ reads $4X_4=5X_3+6\cdot3+4+2Z_3=50+22+4=76$, so $X_4=19$, and $Z_4=5/3+4/12=2$ gives $Y_4=21$. These are the first rows of Table 3. To check them without the recurrence, run the algorithm on every permutation of 4 keys and of 6 keys with $M=2$: the mean numbers of reads are $19$ and $\frac{607}{15}$ for $X_4$ and $X_6$, and $21$ and $\frac{644}{15}$ for $Y_4$ and $Y_6$, exactly the values of the recurrence.

The asymptotic step is a telescoping sum. Put $x_N=X_N/(N+1)$. The third equation gives $x_{N+1}=x_N+\dfrac{6N+4+2Z_N}{(N+1)(N+2)}$ for $N>M$. For fixed $M$, $Z_N=(N+1)/3+O(N^{-2})$, so the term is $\dfrac{(20/3)N+14/3}{(N+1)(N+2)}+O(N^{-3})=\dfrac{20}{3N}+O(N^{-2})$. The sum of the terms from $M+1$ to $N-1$ is $\frac{20}3\ln N+O(1)$, so $x_N=\frac{20}3\ln N+O(1)$ and $X_N=\frac{20}3N\ln N+O(N)$. The constant hidden in $O(N)$ depends on $M$; Table 3 shows that for $M=10$ it is about $-14.06$.

The last result of this part leaves the world of exact formulas. It says what two tapes can do with a comparison sort in general.

**Theorem C5.5.4.8.6 (merge sorting on two tapes by zones, Hennie and Stearns, in the form of Karp).** Two tapes can simulate a balanced four-tape merge sort of $N$ blocks with $O(N(\log N)^2)$ tape motion in the worst case. Tape 1 holds four tracks, one for each simulated tape, and each track is cut into zones of $1,2,4,\ldots$ blocks, each zone full or empty. Tape 2 is a work area. A fetch of the next block of a track takes the first block of the first nonempty zone $k$, and moves the other $2^k-1$ blocks of that zone to the zones $0,\ldots,k-1$, which are then full. This costs $O(2^k)$ tape motion. The cost of the fetches of one pass is $O(F\log F)$ for $F$ fetches. There are $\lceil\lg N\rceil$ passes.

Node: 5.4.8-thm-zones · Lean: not yet stated

The idea is that a block near the front of a track is cheap to reach, and a zone is refilled only after all smaller zones are empty, so an expensive fetch from a big zone is paid for by many cheap fetches before it. Zone $k$ is used again only after the zones $0,\ldots,k-1$ are empty, which takes $2^k-1$ fetches, so at most $F/2^k+1$ fetches use a zone of index $k$ or more, and the total is at most $c\sum_k(F/2^k+1)2^k=O(F\log F)$ with $k$ up to $\lg F$. Multiplying by the $\lceil\lg N\rceil$ passes gives the bound. The details of the simulation, with writing in the middle of tape 1, are in the paper of Hennie and Stearns (J. ACM 13, 1966) and in Section 5.4.8, and are not repeated here.

### Algorithms and programs

The first algorithm turns Definition C5.5.4.8.1 into a sort.

**Algorithm C5.5.4.8.7 (order-$P$ bubble sort on two tapes).** Input: a file on tape A, $P\ge1$, and room in memory for $P+1$ records. Output: the sorted file on the tape that the last pass writes.

Node: 5.4.8-alg-order-p-bubble · Lean: not yet stated

Each pass reads one tape forward and writes the other forward, through the priority queue of the definition, and the tapes swap roles after each pass. A flag records whether the pass wrote an increasing sequence, which is how the sort knows when to stop.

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

Take $P=2$ and the file $5,2,7,1,6,3,4,0$ on tape A. Pass 1 writes $2,1,5,3,4,0,6,7$ on B. Pass 2 reads B and writes $1,2,3,0,4,5,6,7$ on A. Pass 3 writes $1,0,2,3,4,5,6,7$ on B. Pass 4 writes $0,1,2,3,4,5,6,7$ on A, no record is smaller than the one before it, so `sorted` stays true and the loop stops with the sorted file on A. The largest count is $I=7$, and $\lceil7/2\rceil=4$ passes are made, as Theorem C5.5.4.8.2 predicts.

The invariant is the theorem itself: after $r$ passes the count of each element is $\max(g-rP,0)$. The flag is true at the end of a pass exactly when the pass wrote an increasing sequence, that is, when its output is sorted, and by the invariant this happens exactly when $rP\ge I$. So the loop stops after the first such pass, and the tape it wrote holds the sorted file. The sort makes $\max(1,\lceil I/P\rceil)$ passes, one pass when the input is already sorted, and each pass reads and writes $N$ records with $O(\log P)$ comparisons per record when $Q$ is a heap. For $P=1$ this is the ordinary bubble sort, and the mean number of passes is in Table 1. Every tape is read forward only, so no backward reading is needed.

The quicksort is more delicate because it must keep track of which tape holds what.

**Algorithm C5.5.4.8.8 (quicksort on two stacks).** Input: a subfile of $n$ records with distinct keys on the top of tape $s$, a target tape $d$ (either $s$ or the other tape), and $M$, the number of records that fit in memory. Output: the same records, sorted in the order of tape $d$, as the top of tape $d$, and the records are no longer on tape $s$ unless $d=s$.

Node: 5.4.8-alg-tape-quicksort · Lean: not yet stated

Take the top record of the subfile as the pivot $K$, and call a record small if it comes before $K$ in the order of tape $s$ and large if it comes after. Three scans copy the large records, then the pivot, then the small ones to the other tape $o$, so that tape $o$ holds large, pivot, small from bottom to top. The small records are on top and are sorted first; then the pivot moves over, and the large ones are sorted last. When the result must end on the other tape, the small ones and the pivot are copied back.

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

Run it with $M=2$ on tape 0 holding $1,5,2,6,3,4$ from bottom to top, so that $K=4$ and the call is $\mathrm{TapeQuick}(0,0,6)$.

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

The sort used 32 reads. The call on the 3 small records is of the other kind, from tape 1 to tape 0. Tape 1 is in decreasing order, so the pivot 1 on top is the last record in its order, the records 2 and 3 are the small ones of this call, and there are no large ones; this is why the call ends by copying the pivot and the small ones back.

For correctness, the invariant is that each call finds its $n$ records on top of tape $s$ and leaves them, sorted, on top of tape $d$ without changing anything below. After the three scans, tape $o$ holds the large records, then $K$, then the small ones, and in the order of tape $s$ the small ones precede $K$ and the large ones follow it. The recursive call on the small ones runs on tape $o$ with target $s$, which puts them sorted on tape $s$. The pivot goes above them. For $d=s$ the large ones go above the pivot, and the whole is sorted in the order of tape $s$. For $d\ne s$ the large ones are sorted in place on tape $o$, in the order of tape $o$, which is the reverse of the order of tape $s$, so they are at the bottom of the result; reading the $a+1$ top records of tape $s$ from the top puts $K$ and then the small ones, from the largest to the smallest, on tape $o$ above the large ones, which is the order of tape $o$. A run over all permutations of up to 7 records with $M=1$ and with $M=2$ ended with a sorted file and an empty second tape, for both targets. Each call with $n>M$ makes three scans of $n$ records, moves the pivot once, and for $d\ne s$ copies $a+1$ records back; Theorem C5.5.4.8.5 averages this over the pivot.

The radix sort is the simplest of the three.

**Algorithm C5.5.4.8.9 (radix sort on two tapes, one bit at a time).** Input: a file of $N$ records on tape A with keys of $b$ bits. Output: the sorted file on one tape, stable.

Node: 5.4.8-alg-two-tape-radix · Lean: not yet stated

For each bit, from the lowest to the highest, read the source tape twice: the first read copies the records with bit 0 to the other tape, and the second read copies those with bit 1 to the same tape. The other tape then holds all zeros followed by all ones, and it is the source for the next bit.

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

Take $b=2$ and the file $10,11,01,00,11',10',01'$ with the keys in binary and a prime marking a second record of the same key. For bit 1 (the last bit), the zeros are $10,00,10'$ and the ones are $11,01,11',01'$, so tape B holds $10,00,10',11,01,11',01'$. For bit 2, the zeros are $00,01,01'$ and the ones are $10,10',11,11'$, so tape A holds $00,01,01',10,10',11,11'$ and the sort is done. The $2b=4$ passes read $28$ records.

The invariant is that after the passes for bits $1,\ldots,j$ the file is sorted on its $j$ lowest bits, and records with equal lowest $j$ bits are in the input order. The two reads for bit $j+1$ put the records with bit 0 before those with bit 1 and keep the old order inside each group; this is Theorem C5.5.2.5.2 with two piles. The cost is $2b$ passes of $N$ reads each, so $2bN$ reads and $bN$ writes, with no tape read backward and no comparisons. The number of passes depends on the key length and not on $N$.

### Tables

#### Table 1: the maximal inversion count and the passes of the bubble sort

The values are exact, from the formulas of Theorem C5.5.4.8.3, in rational arithmetic. The column $\mathbb E[I]$ is the mean of $I$, and the last column is the asymptotic formula $N-\sqrt{\pi N/2}+\frac23$. Running all $N!$ permutations for $N\le7$ gives the same exact values.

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

The mean of $\lceil I/P\rceil$ is $\sum_{r\ge0}\bigl(1-\Pr(I\le rP)\bigr)$. Algorithm C5.5.4.8.7 makes $\max(1,\lceil I/P\rceil)$ passes, which differs from $\lceil I/P\rceil$ only for the sorted input, so its mean number of passes is larger by $1/N!$. Since $\mathbb E[I]$ is close to $N$, the passes needed fall roughly like $N/P$: the order-$P$ pass buys a factor $P$ and no more.

#### Table 2: four passes of the bubble sort, $P=2$

The file is $5,2,7,1,6,3,4,0$, and each row gives the file after a pass and its largest count.

| pass | file | largest count $I$ |
|---|---|---|
| 0 | 5 2 7 1 6 3 4 0 | 7 |
| 1 | 2 1 5 3 4 0 6 7 | 5 |
| 2 | 1 2 3 0 4 5 6 7 | 3 |
| 3 | 1 0 2 3 4 5 6 7 | 1 |
| 4 | 0 1 2 3 4 5 6 7 | 0 |

The largest count drops by exactly $P=2$ in each pass, as Theorem C5.5.4.8.2 says, until it reaches 0.

#### Table 3: reads of the tape quicksort

The first table gives exact values for $M=2$ from the recurrences, as rational numbers. The second gives values for $M=10$ from the recurrences for large $N$ in floating point, with $(X_N-\frac{20}3N\ln N)/N$ in the last column.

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

The ratio $X_N/(N\ln N)$ rises slowly toward $20/3\approx6.667$ because the term $O(N)$ is large, while the last column settles near $-14.06$, as the asymptotic step predicts.

### The exercises

The ten exercises of Section 5.4.8 split into two groups, and this file serves the first. Exercise 1, on backward reading in the order-$P$ bubble sort, and Exercise 10, on a multireel file, apply the algorithms above directly and are the ones to do first. Exercise 2 asks for the closed form that Theorem C5.5.4.8.5 proves for the quicksort numbers, so it is a good test of the proof, and Exercise 3, a comparison sort on two tapes with $O(N\log N)$ tape motion, goes well beyond the zone simulation. Exercises 4 to 9 belong to the elevator problem of the next file.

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

None of the results of this file is stated in Lean. Mathlib has binomial coefficients, factorials and harmonic numbers, which the formulas here use, but the Lean project has no model of tapes, of the order-$P$ bubble pass, of the quicksort recurrences or of the Hennie and Stearns simulation. Everything above rests on the proofs and on the exact computations quoted with them.

### Notes and history

The order-$P$ bubble sort is the bubble sort of Section 5.2.2 with a selection tree, and it is worth considering when the file is nearly in order or when scratch tapes must be mounted by hand. The tape quicksort is due to Yoash (1965), and the zone simulation of tapes is due to Hennie and Stearns (1966), simplified for merging by Karp. The elevator problem, which treats the case of a single tape, is the subject of the next file.
