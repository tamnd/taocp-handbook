---
title: Radix exchange
follows: "5.2.2"
nodes: [5.2.2-def-bit-partition, 5.2.2-alg-radix-exchange, 5.2.2-thm-radix-permutation, 5.2.2-thm-radix-random]
sources: [Knu98]
reads_with: []
requires: [P3, C5.5.1, C5.5.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Radix exchange

### Overview

Radix exchange partitions a file by the bits of its keys, without comparing two keys. It splits the file into the keys that have a $0$ in the leading bit and those with a $1$, using the same two scans as quicksort, and then repeats on each part with the next bit. Where quicksort picks a pivot from the data, radix exchange uses a pivot that is fixed by the binary form of the keys.

The method is for binary computers. If the keys are the numbers $0,\ldots,2^n-1$ in any order, the number of partitioning steps is exactly $N-1$, the mean number of exchanges is exactly $\frac14N\lg N$, and the number of bit inspections lies between $N\lg N$ and $N\lg N+N-1$. For random keys with many bits the mean costs involve sums with binomial coefficients, and their asymptotic form needs the gamma function. The number of steps is then about $N/\ln2=1.44N$.

### The ideas

A partition on bit $b$ puts the records whose key has bit $b$ equal to $0$ before those whose bit $b$ is $1$. After it, all keys in one part agree on their first $b$ bits, so the next partition of that part looks at bit $b+1$, and the sort is a recursion on the bits from left to right. It stops in a part with at most one record, or when the bits run out, and then all keys of the part are equal.

Because the pivot is a bit and not a key, nothing depends on a lucky choice. When the keys are a permutation of $0,\ldots,2^n-1$, every partition splits its part exactly in half, so the tree of partitions is a complete binary tree whatever the input order. Only the exchanges depend on the order, and they are easy to count by position: if a part has $k$ records with bit $0$, these fill the first $k$ positions at the end, and each exchange moves one record with bit $1$ out of those positions, so the number of exchanges is the number of records with bit $1$ among the first $k$ positions.

### Definitions, results and proofs

**Definition C5.5.2.2.15 (partition on a bit, TAOCP Section 5.2.2).** Let $R_l,\ldots,R_r$ be records with $m$-bit keys, numbered from the most significant bit, and let $1\le b\le m$. A partition on bit $b$ rearranges the records, by exchanges, so that for some $i$ with $l\le i\le r+1$ the records at positions $l,\ldots,i-1$ have bit $b$ equal to $0$ and those at $i,\ldots,r$ have bit $b$ equal to $1$.

Node: 5.2.2-def-bit-partition · Lean: not yet stated

Unlike a partition by a pivot key, no record is fixed in its final place by the step. The part is split in two, and each side is partitioned on the next bit. For instance, the keys $5,2,7,0$ in $3$ bits are $101,010,111,000$, and a partition on bit $1$ gives $0,2,7,5$ with $i=3$, since $0$ and $2$ have leading bit $0$. A part whose keys all have bit $b$ equal to $1$ is already partitioned, with $i=l$.

**Theorem C5.5.2.2.16 (keys that are a permutation, TAOCP Section 5.2.2).** Let the keys be a permutation of $0,1,\ldots,N-1$ with $N=2^n$, sorted by the algorithm below with $m=n$. (a) For every input, the algorithm makes exactly $N-1$ partitions of parts of two or more records. (b) Every partition of a part of $s$ records inspects between $s$ and $s+1$ bits, so the total number of bit inspections lies between $Nn$ and $Nn+N-1$. (c) For a random permutation, the mean number of exchanges is exactly $\frac14Nn=\frac14N\lg N$. Exercise 5.2.2-35 asks for these counts.

Node: 5.2.2-thm-radix-permutation · Lean: not yet stated

*Proof.* (a) Each part is the set of keys that share a prefix of $b-1$ bits, so it has $2^{n-b+1}$ records, and exactly half of them have bit $b$ equal to $0$. So it splits into two equal parts. The parts of size $2^{n-b+1}\ge2$ are the internal nodes of a complete binary tree with $N$ leaves, and there are $N-1$ of them.

(b) The scan up inspects positions from $l$ and the scan down inspects positions from $r$, and each exchange is followed by a step of one position for each pointer. In a partition of $s$ records, every position is inspected at least once, since the scans together cover every position before they cross. A position is inspected twice only at the end, when the scan up stops at a record with bit $1$ at the position where the scan down then arrives, and this happens at most once. So the count is $s$ or $s+1$. At each level of the tree the sizes of the parts add up to $N$, there are $n$ levels, and there are $N-1$ parts in all. So the total is at least $Nn$ and at most $Nn+N-1$. (The parts of size $1$ are not partitioned and are not counted.)

(c) A part of $s=2^c$ records has $s/2$ records with bit $0$, and at the end they fill the left half. Each exchange moves one record with bit $1$ out of the left half, so the number of exchanges is the number of records with bit $1$ in the first $s/2$ positions. The values in the part are in random order. The action of the partition depends only on the pattern of the bits, and it moves records by a permutation of positions fixed by the pattern. So, given the pattern, the order of the values inside each half after the partition is again uniform. Hence each part is a random permutation of its set of keys. Each of the $s/2$ positions holds a $1$ with probability $\frac12$, so the mean is $s/4$ exchanges. The sizes at each level add up to $N$, so each of the $n$ levels adds $N/4$ on the average, and the total is $\frac14Nn$. $\square$

Part (c) gives $\frac14\cdot4\cdot2=2$ exchanges on the average for $N=4$ and $\frac14\cdot8\cdot3=6$ for $N=8$, the exact means over all $4!$ and $8!$ orders in the table below. The file $5,2,7,0,6,3,1,4$ makes $7$ partitions, $27$ bit inspections and $8$ exchanges, as the run below shows, and the bounds of part (b) are $24\le27\le31$.

The table gives the exact means over all orders for $N=2,4,8$, with the least and the largest numbers of bit inspections. The rows marked sample are means over $4000$ random orders, so they are close to the exact values and not equal to them.

| $N$ | mean exchanges | $\frac14N\lg N$ | least inspections | largest inspections | mean inspections |
|---|---|---|---|---|---|
| 2 | 1/2 | 1/2 | 2 | 3 | 5/2 |
| 4 | 2 | 2 | 8 | 11 | 19/2 |
| 8 | 6 | 6 | 24 | 31 | 55/2 |
| 16 (sample) | 16.03 | 16 | | | $64+7.55$ |
| 64 (sample) | 96.16 | 96 | | | $384+31.44$ |
| 256 (sample) | 511.92 | 512 | | | $2048+127.50$ |

The next result gives the exact mean, and its extra part is $7.5$, $31.5$ and $127.5$ for $N=16,64,256$, close to the sample rows.

**Mean number of inspections (added by the handbook).** For a random permutation of $0,\ldots,N-1$ with $N=2^n$, the mean number of bit inspections is exactly $N\lg N+\frac12(N-1)$.

*Proof.* Take a partition of a part of $s$ records, $s/2$ with bit $0$ and $s/2$ with bit $1$, and let $h$ be the first position of the right half. The exchanges pair the records with bit $1$ in the left half, taken from the left, with the records with bit $0$ in the right half, taken from the right. So the last exchange uses the leftmost record with bit $0$ in the right half. If position $h$ holds a $0$, the last exchange uses position $h$, after it $j=h-1$, and the scan up passes the zeros before $h$ and stops with $i>j$: no position is inspected twice. If position $h$ holds a $1$, the scan up of the last round stops at $h$ with $i\le j$, and the scan down then inspects position $h$ a second time. By the proof of (c) the bit pattern of the part is uniform, so position $h$ holds a $1$ with probability $\frac12$. So the mean is $s+\frac12$ per partition, and the $N-1$ partitions add $\frac12(N-1)$ to the sum $N\lg N$ of the sizes. $\square$

**Theorem C5.5.2.2.17 (random infinite keys, TAOCP Section 5.2.2, stated).** Let the $N$ keys be independent random binary fractions, each bit $0$ or $1$ with probability $\frac12$. The mean number $S_N$ of partitions of parts with two or more records and the mean number $E_N$ of exchanges satisfy $S_0=S_1=E_0=E_1=0$ and, for $N\ge2$, $$S_N=1+2^{1-N}\sum_{k=0}^N\binom NkS_k,\qquad E_N=\frac{N-1}4+2^{1-N}\sum_{k=0}^N\binom NkE_k.$$ Their solutions are $$S_N=\sum_{k\ge2}(-1)^k\binom Nk\frac{(k-1)2^{k-1}}{2^{k-1}-1},\qquad E_N=\sum_{k\ge2}(-1)^k\binom Nk\frac{2^{k-3}}{2^{k-1}-1}.$$ In terms of the sums $U_N=\sum_{k\ge2}(-1)^k\binom Nk\frac1{2^{k-1}-1}$ and $V_N=\sum_{k\ge2}(-1)^k\binom Nk\frac k{2^{k-1}-1}$ of exercise 5.2.2-38, $S_N=1+V_N-U_N$ and $E_N=\frac14(U_N+N-1)$. As $N\to\infty$, $S_N\sim N/\ln2$ and $E_N=\frac14N\lg N+cN+\frac14N\delta(N)+O(1)$, where $c=\frac14\bigl((\gamma-1)/\ln2+\frac12\bigr)=-0.02749$ and $\delta$ is a periodic function of $\lg N$ with $|\delta(N)|<2\cdot10^{-7}$.

Node: 5.2.2-thm-radix-random · Lean: not yet stated

The proof is long, so only its three steps are outlined here. The first step is the recurrence: a partition splits the part by the number $k$ of keys with leading bit $0$, which has the binomial law with $p=\frac12$, and then the two parts are independent random files. The mean number of exchanges in a partition is the mean of $k(N-k)/N$, which is $(N-1)/4$. The second step is the binomial transform of exercise 5.2.2-36, which turns the recurrences into sums with the factor $1/(2^{k-1}-1)$ (exercise 5.2.2-38). Here the free term of the recurrence for $E_N$ is $a_N=(N-1)/4$ for $N\ge2$ and $a_0=a_1=0$, its binomial transform is $\frac14$ at every $k\ge2$, and this gives $E_N=\frac14(U_N+N-1)$. The free term $a_N=1$ of the recurrence for $S_N$ has the transform $k-1$, which gives $S_N=1+V_N-U_N$. The third step is asymptotic, and it follows eqs. 5.2.2-(38) to 5.2.2-(48). The sum $U_N$ differs by $O(1)$ from $T_N=\sum_{j\ge1}\bigl(2^je^{-N/2^j}-2^j+N\bigr)$ (exercise 5.2.2-47). An integral of the gamma function writes $T_N$ as a contour integral, and moving the contour to the right picks up a double pole at $z=-1$, a simple pole at $z=0$ and simple poles at $z=-1+2\pi ik/\ln2$ for $k\ne0$. The result is $T_N/N=\lg N+(\gamma-1)/\ln2-\frac12+\delta(N)+2/N+O(N^{-M})$ for every $M$, and the poles with $k\ne0$ give the periodic term $\delta$. Exercise 5.2.2-48 does the same for $V_N$, and the difference gives $S_N\sim N/\ln2$. Exercise 5.2.2-54 gives another way to the same expansions: it writes the alternating sum itself as a contour integral around the points $2,\ldots,N$.

The smallest case shows the recurrence and the sum meeting. For $N=2$ the recurrence reads $S_2=1+\frac12(S_0+2S_1+S_2)=1+\frac12S_2$, so $S_2=2$, and the sum for $S_2$ has the single term $k=2$, which is $\frac{1\cdot2}{1}=2$. In the same way the recurrences give $S_3=10/3$, $S_4=100/21$ and $E_2=\frac12$, $E_3=\frac76$, $E_4=\frac{41}{21}$, and the sums give the same fractions.

The table gives the values of $S_N$ and $E_N$ for larger $N$. The ratio $S_N/N$ approaches $1/\ln2=1.4427$ from below, and the last column shows $E_N-\frac14N\lg N$ per key, which approaches $c=-0.02749$.

| $N$ | $S_N$ | $S_N/N$ | $E_N$ | $E_N/(\frac14N\lg N)$ | $(E_N-\frac14N\lg N)/N$ |
|---|---|---|---|---|---|
| 10 | 13.43 | 1.3427 | 8.097 | 0.9749 | -0.0208 |
| 100 | 143.27 | 1.4327 | 163.42 | 0.9839 | -0.0268 |
| 1000 | 1441.70 | 1.4417 | 2464.03 | 0.9890 | -0.0274 |
| 2000 | 2884.39 | 1.4422 | 5427.99 | 0.9900 | -0.0275 |

So for random keys radix exchange needs about $1.44N$ partitions, against $\frac23N$ for quicksort, and about $\frac14N\lg N$ exchanges, against $\frac13N\ln N=0.23N\lg N$ for quicksort.

### Algorithms and programs

**Algorithm C5.5.2.2.18 (radix exchange, TAOCP Section 5.2.2).** Input: records $R_1,\ldots,R_N$ with keys of $m$ bits, where $\mathrm{bit}(K,b)$ is the $b$th bit from the left. Output: the records in order. The sort is not stable.

Node: 5.2.2-alg-radix-exchange · Lean: not yet stated

The method partitions on the leading bit, then on the next bit in each half, and so on.

```text
push (1, N, 1)
while the stack is not empty:
    pop (l, r, b)
    if r <= l or b > m: continue
    i <- l;  j <- r
    loop:
        while i <= j and bit(K[i], b) = 0: i <- i + 1
        while i <= j and bit(K[j], b) = 1: j <- j - 1
        if i >= j: break
        swap R[i] and R[j];  i <- i + 1;  j <- j - 1
    push (i, r, b + 1)
    push (l, i - 1, b + 1)
```

Take the keys $5,2,7,0,6,3,1,4$ with $m=3$.

| part | bit | inspections | exchanges | file after the partition |
|---|---|---|---|---|
| (1,8) | 1 | 9 | 2 | 1 2 3 0 6 7 5 4 |
| (1,4) | 2 | 5 | 1 | 1 0 3 2 6 7 5 4 |
| (1,2) | 3 | 2 | 1 | 0 1 3 2 6 7 5 4 |
| (3,4) | 3 | 2 | 1 | 0 1 2 3 6 7 5 4 |
| (5,8) | 2 | 4 | 2 | 0 1 2 3 4 5 7 6 |
| (5,6) | 3 | 3 | 0 | 0 1 2 3 4 5 7 6 |
| (7,8) | 3 | 2 | 1 | 0 1 2 3 4 5 6 7 |

The totals are $7$ partitions, $27$ inspections and $8$ exchanges. A second run uses six-bit keys that are not a permutation, namely $44,21,63,18,52,30,9,35$.

| part | bit | inspections | exchanges | file after the partition |
|---|---|---|---|---|
| (1,8) | 1 | 9 | 2 | 9 21 30 18 52 63 44 35 |
| (1,4) | 2 | 5 | 0 | 9 21 30 18 52 63 44 35 |
| (2,4) | 3 | 3 | 1 | 9 21 18 30 52 63 44 35 |
| (2,3) | 4 | 2 | 1 | 9 18 21 30 52 63 44 35 |
| (5,8) | 2 | 4 | 2 | 9 18 21 30 35 44 63 52 |
| (5,6) | 3 | 3 | 0 | 9 18 21 30 35 44 63 52 |
| (7,8) | 3 | 2 | 1 | 9 18 21 30 35 44 52 63 |

Here the parts split unevenly at some bits, and the totals are $7$ partitions, $28$ inspections and $7$ exchanges.

The invariant is this: when a part $(l,r,b)$ is popped, all its keys have the same leading $b-1$ bits, and every key in an earlier position, outside the part, has a smaller prefix, and every key in a later position has a larger prefix. A partition on bit $b$ keeps the invariant for both halves. A part of one record, or a part that has used all $m$ bits (so all keys in it are equal), is in order. Each partition ends with a block of zeros followed by a block of ones: the scan up passes the zeros, the scan down passes the ones, and every exchange replaces a one on the left and a zero on the right by a zero and a one.

As for the cost, for the keys $0,\ldots,N-1$ the number of partitions is exactly $N-1$. In general each bit level has at most $N/2$ parts of two or more records, so there are at most $mN/2$ partitions. The inspections per partition are the size of the part or one more, so about $N$ per level. With many equal keys the method makes a partition for each of the $m$ bits and each part of equal keys, which is slow, and exercise 5.2.2-40 asks for a remedy.

### The exercises

These are exercises 34 to 56 of Section 5.2.2. Exercises 34 to 41 start the reader on the programs and their costs. Exercise 35 is the one to do first, since it carries out the counts of the first theorem above. Exercises 36 to 38 build the binomial transform and use it to reach the two sums of the second theorem, and exercises 39 to 41 compare radix exchange with quicksort, deal with equal keys and partition into three blocks. Exercises 42 to 52 and 54 supply the tools of the analysis: a tail bound for quicksort, Euler's constant, the gamma function and contour integrals, and the asymptotic expansions of the sums. Exercise 53 asks for the case of biased random bits, and exercises 55 and 56 return to quicksort with the median of three as pivot, first as a change of program and then as an analysis. No solutions of these exercises are in the handbook yet.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.2.2-34 | 20 |  | faster bit-inspection loops | not yet stated | not yet in X3 |
| 5.2.2-35 | 23 | M | the program counts of radix exchange when the keys are a permutation of $0,\ldots,2^n-1$ | not yet stated | not yet in X3 |
| 5.2.2-36 | 27 | M | the binomial transform and its inverse | not yet stated | not yet in X3 |
| 5.2.2-37 | 28 | M | sequences that equal their own binomial transform | not yet stated | not yet in X3 |
| 5.2.2-38 | 30 | ▶ M | mean counts of radix exchange on random infinite keys in terms of two binomial sums | not yet stated | not yet in X3 |
| 5.2.2-39 | 20 |  | partitioning stages: quicksort has at most $N$, radix exchange often more | not yet stated | not yet in X3 |
| 5.2.2-40 | 21 |  | radix exchange on files with many equal keys | not yet stated | not yet in X3 |
| 5.2.2-41 | 30 | ▶ | partitioning into three blocks around a key | not yet stated | not yet in X3 |
| 5.2.2-42 | 32 | HM | a tail bound on the number of comparisons of quicksort | not yet stated | not yet in X3 |
| 5.2.2-43 | 21 | HM | an integral that gives Euler's constant | not yet stated | not yet in X3 |
| 5.2.2-44 | 24 | HM | the asymptotic expansion of the sum $W_n$ of the bubble sort analysis | not yet stated | not yet in X3 |
| 5.2.2-45 | 20 | HM | a gamma-function integral equal to $e^{-x}-1+x$ | not yet stated | not yet in X3 |
| 5.2.2-46 | 20 | HM | a contour integral with the gamma function | not yet stated | not yet in X3 |
| 5.2.2-47 | 21 | HM | a bounded sum of $(n/2^j)e^{-n/2^j}$ | not yet stated | not yet in X3 |
| 5.2.2-48 | 24 | HM | the asymptotic value of the second binomial sum | not yet stated | not yet in X3 |
| 5.2.2-49 | 24 | HM | the asymptotic expansion of the first binomial sum to $O(1/n)$ | not yet stated | not yet in X3 |
| 5.2.2-50 | 24 | HM | the asymptotics of the binomial sum for radix $m$ | not yet stated | not yet in X3 |
| 5.2.2-51 | 28 | ▶ HM | the gamma-function method for an asymptotic expansion | not yet stated | not yet in X3 |
| 5.2.2-52 | 35 | HM | the asymptotic sum of binomial coefficients times the divisor function | not yet stated | not yet in X3 |
| 5.2.2-53 | 42 | HM | radix exchange with biased random bits | not yet stated | not yet in X3 |
| 5.2.2-54 | 24 | HM | the contour-integral form of the binomial sum | not yet stated | not yet in X3 |
| 5.2.2-55 | 22 | ▶ | quicksort with the median of three as pivot, as a program change | not yet stated | not yet in X3 |
| 5.2.2-56 | 43 | M | the mean behavior of quicksort with the median of three | not yet stated | not yet in X3 |

### Lean

The Lean development of this section covers bubble sort and quicksort, as the first two parts describe. The partition on a bit, the radix exchange algorithm and its counts are not yet stated in Lean, and neither are the exercises of this part.

### Notes and history

Radix exchange was published in 1959, about a year before quicksort. Its analysis uses the gamma function and a contour integral to find the asymptotic form of an alternating binomial sum. The same sums occur in the analysis of tries in Section 6.3.
