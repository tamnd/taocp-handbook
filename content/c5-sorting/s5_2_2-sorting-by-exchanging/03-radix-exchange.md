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
reviewed_by: []
---
## Radix exchange

### Overview

Radix exchange partitions a file by the bits of its keys, not by comparing keys. It splits the file into the keys that have a $0$ in the leading bit and those with a $1$, using the same two scans as quicksort, and then repeats on each part with the next bit. Where quicksort picks a pivot from the data, radix exchange uses a pivot that is fixed by the binary form of the keys.

The method is for binary computers. If the keys are the numbers $0,\ldots,2^n-1$ in any order, the number of partitioning steps is exactly $N-1$, the mean number of exchanges is exactly $\frac14N\lg N$, and the number of bit inspections lies between $N\lg N$ and $N\lg N+N-1$. For random keys with many bits the mean costs involve sums with binomial coefficients, and their asymptotic form needs the gamma function. The number of steps is then about $N/\ln2=1.44N$.

### The ideas

**One bit at a time.** A partition on bit $b$ puts the records whose key has bit $b$ equal to $0$ before those with bit $b$ equal to $1$. Then each part has the same leading bits, so the next partition uses bit $b+1$.

**Stopping.** A part with at most one record is in place. Bits run out after the last one, and then all keys of the part are equal.

**No pivot choice.** For keys that are a permutation of $0,\ldots,2^n-1$ every partition splits its part exactly in half. The tree of partitions is a complete binary tree, and its shape does not depend on the input.

**Counting by position.** In a partition the exchanges are the ones in the left half of the part. Each exchange moves one record with a leading $1$ out of the zero region.

### Definitions, results and proofs

**Definition C5.5.2.2.15 (partition on a bit, TAOCP Section 5.2.2).** Let $R_l,\ldots,R_r$ be records with $m$-bit keys, numbered from the most significant bit, and let $1\le b\le m$. A partition on bit $b$ rearranges the records, by exchanges, so that for some $i$ with $l\le i\le r+1$ the records at positions $l,\ldots,i-1$ have bit $b$ equal to $0$ and those at $i,\ldots,r$ have bit $b$ equal to $1$.

Node: 5.2.2-def-bit-partition · Lean: not yet stated

*Explanation.* Unlike a partition by a pivot key, no record stays in place for good. The part is split, and each side is partitioned on the next bit.

*Example 1.* The keys $5,2,7,0$ in $3$ bits are $101,010,111,000$. A partition on bit $1$ gives $0,2,7,5$ with $i=3$, since $0,2$ have leading bit $0$.

*Example 2.* A part whose keys all have bit $b$ equal to $1$ is already partitioned, with $i=l$.

**Theorem C5.5.2.2.16 (keys that are a permutation, TAOCP Section 5.2.2).** Let the keys be a permutation of $0,1,\ldots,N-1$ with $N=2^n$, sorted by the algorithm below with $m=n$. (a) For every input, the algorithm makes exactly $N-1$ partitions of parts of two or more records. (b) Every partition of a part of $s$ records inspects between $s$ and $s+1$ bits, so the total number of bit inspections lies between $Nn$ and $Nn+N-1$. (c) For a random permutation, the mean number of exchanges is exactly $\frac14Nn=\frac14N\lg N$.

Node: 5.2.2-thm-radix-permutation · Lean: not yet stated

*Proof.* (a) Each part is the set of keys that share a prefix of $b-1$ bits, so it has $2^{n-b+1}$ records, and exactly half of them have bit $b$ equal to $0$. So it splits into two equal parts. The parts of size $2^{n-b+1}\ge2$ are the internal nodes of a complete binary tree with $N$ leaves, and there are $N-1$ of them.

(b) The scan up inspects positions from $l$ and the scan down inspects positions from $r$, and each exchange is followed by a step of one position for each pointer. In a partition of $s$ records, every position is inspected at least once, since the scans together cover every position before they cross. A position is inspected twice only at the end, when the scan up stops at a record with bit $1$ at the position where the scan down then arrives, and this happens at most once. So the count is $s$ or $s+1$. At each level of the tree the sizes of the parts add up to $N$, there are $n$ levels, and there are $N-1$ parts in all. So the total is at least $Nn$ and at most $Nn+N-1$. (The parts of size $1$ are not partitioned and are not counted.)

(c) A part of $s=2^c$ records has $s/2$ records with bit $0$, and at the end they fill the left half. Each exchange moves one record with bit $1$ out of the left half, so the number of exchanges is the number of records with bit $1$ in the first $s/2$ positions. The values in the part are in random order. The action of the partition depends only on the pattern of the bits, and it moves records by a permutation of positions fixed by the pattern. So, given the pattern, the order of the values inside each half after the partition is again uniform. Hence each part is a random permutation of its set of keys. Each of the $s/2$ positions holds a $1$ with probability $\frac12$, so the mean is $s/4$ exchanges. The sizes at each level add up to $N$, so each of the $n$ levels adds $N/4$ on the average, and the total is $\frac14Nn$. $\square$

*Example 1.* For $N=4$ the mean number of exchanges is $2$, and for $N=8$ it is $6$. These are the values found by running the algorithm on all $4!$ and $8!$ orders.

*Example 2.* The file $5,2,7,0,6,3,1,4$ makes $7$ partitions, $27$ bit inspections and $8$ exchanges, as the run below shows. The bounds are $24\le27\le31$.

The table gives exact results for all orders for $N=2,4,8$, with the least and the largest numbers of bit inspections. The sample rows are means over $4000$ random orders, and they are not exact.

| $N$ | mean exchanges | $\frac14N\lg N$ | least inspections | largest inspections | mean inspections |
|---|---|---|---|---|---|
| 2 | 1/2 | 1/2 | 2 | 3 | 5/2 |
| 4 | 2 | 2 | 8 | 11 | 19/2 |
| 8 | 6 | 6 | 24 | 31 | 55/2 |
| 16 (sample) | 16.03 | 16 | | | $64+7.55$ |
| 64 (sample) | 96.16 | 96 | | | $384+31.44$ |
| 256 (sample) | 511.92 | 512 | | | $2048+127.50$ |

For $N=2,4,8$ the mean number of inspections is $N\lg N+(N-1)/2$, and the samples agree with this: the extra parts are $7.5,31.5,127.5$ for $N=16,64,256$. This formula for the mean is a result of the computation and is not proved here.

**Theorem C5.5.2.2.17 (random infinite keys, TAOCP Section 5.2.2, stated).** Let the $N$ keys be independent random binary fractions, each bit $0$ or $1$ with probability $\frac12$. The mean number $S_N$ of partitions of parts with two or more records and the mean number $E_N$ of exchanges satisfy $S_0=S_1=E_0=E_1=0$ and, for $N\ge2$, $$S_N=1+2^{1-N}\sum_{k=0}^N\binom NkS_k,\qquad E_N=\frac{N-1}4+2^{1-N}\sum_{k=0}^N\binom NkE_k.$$ Their solutions are $$S_N=\sum_{k\ge2}(-1)^k\binom Nk\frac{(k-1)2^{k-1}}{2^{k-1}-1},\qquad E_N=\sum_{k\ge2}(-1)^k\binom Nk\frac{2^{k-3}}{2^{k-1}-1}.$$ As $N\to\infty$, $S_N\sim N/\ln2$ and $E_N=\frac14N\lg N+O(N)$.

Node: 5.2.2-thm-radix-random · Lean: not yet stated

*Proof plan.* The proof has three steps, and it is long, so the plain statement of each step and its place is given here. Step 1 is the recurrence: a partition splits the part by the number $k$ of keys with leading bit $0$, which has the binomial law with $p=\frac12$, and then the two parts are independent random files. The mean number of exchanges in a partition is the mean of $k(N-k)/N$, which is $(N-1)/4$. Step 2 is the binomial transform of exercise 5.2.2-36, which turns the recurrences into sums with the factor $1/(2^{k-1}-1)$ (exercise 5.2.2-38). Step 3 is the asymptotic step. It writes the alternating sum as a contour integral (exercise 5.2.2-54), moves the contour with the gamma function (exercises 5.2.2-46 to 5.2.2-50), and picks up the poles of the gamma function and of $1/(2^{z-1}-1)$. The poles of the second factor lie on the line $\operatorname{Re}z=1$, and they produce a small periodic term in $\lg N$.

*Check of step 2.* The two solutions agree with the recurrences for all $N\le40$, with exact fractions. The first values are $S_2=2$, $S_3=10/3$, $S_4=100/21$ and $E_2=\frac12$, $E_3=\frac76$, $E_4=\frac{41}{21}$.

*Check of step 3.* The table gives the values from the recurrences (floating point for $N\ge100$). The ratio $S_N/N$ approaches $1/\ln2=1.4427$ from below, and the last column shows $E_N-\frac14N\lg N$ per key.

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

*The idea.* Partition on the leading bit, then on the next bit in each half, and so on.

*The steps.*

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

*A worked run.* Take the keys $5,2,7,0,6,3,1,4$ with $m=3$.

| part | bit | inspections | exchanges | file after the partition |
|---|---|---|---|---|
| (1,8) | 1 | 9 | 2 | 1 2 3 0 6 7 5 4 |
| (1,4) | 2 | 5 | 1 | 1 0 3 2 6 7 5 4 |
| (1,2) | 3 | 2 | 1 | 0 1 3 2 6 7 5 4 |
| (3,4) | 3 | 2 | 1 | 0 1 2 3 6 7 5 4 |
| (5,8) | 2 | 4 | 2 | 0 1 2 3 4 5 7 6 |
| (5,6) | 3 | 3 | 0 | 0 1 2 3 4 5 7 6 |
| (7,8) | 3 | 2 | 1 | 0 1 2 3 4 5 6 7 |

The totals are $7$ partitions, $27$ inspections and $8$ exchanges. A second run, on keys that are not a permutation, uses the six-bit keys $44,21,63,18,52,30,9,35$.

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

*Correctness.* Invariant: when a part $(l,r,b)$ is popped, all its keys have the same leading $b-1$ bits, and every key in an earlier position, outside the part, has a smaller prefix, and every key in a later position has a larger prefix. A partition on bit $b$ keeps the invariant for both halves. A part of one record, or a part that has used all $m$ bits (so all keys in it are equal), is in order. Each partition ends with a block of zeros followed by a block of ones: the scan up passes the zeros, the scan down passes the ones, and every exchange replaces a one on the left and a zero on the right by a zero and a one.

*Cost.* For the keys $0,\ldots,N-1$ the number of partitions is exactly $N-1$. In general each bit level has at most $N/2$ parts of two or more records, so there are at most $mN/2$ partitions. The inspections per partition are the size of the part or one more, so about $N$ per level. With many equal keys the method makes a partition for each of the $m$ bits and each part of equal keys, which is slow, and exercise 5.2.2-40 asks for a remedy.

### The exercises

The table lists the exercises 34 to 56 of Section 5.2.2. The exercises 34 to 41 and 55 and 56 concern programs and their costs, 42 to 52 and 54 the mathematical tools of the analysis, and 53 the case of biased bits.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.2.2-34 | 20 |  | faster bit-inspection loops | not yet stated | X3, Exercise 5.2.2-34 |
| 5.2.2-35 | 23 | M | the program counts of radix exchange when the keys are a permutation of $0,\ldots,2^n-1$ | not yet stated | X3, Exercise 5.2.2-35 |
| 5.2.2-36 | 27 | M | the binomial transform and its inverse | not yet stated | X3, Exercise 5.2.2-36 |
| 5.2.2-37 | 28 | M | sequences that equal their own binomial transform | not yet stated | X3, Exercise 5.2.2-37 |
| 5.2.2-38 | 30 | ▶ M | mean counts of radix exchange on random infinite keys in terms of two binomial sums | not yet stated | X3, Exercise 5.2.2-38 |
| 5.2.2-39 | 20 |  | partitioning stages: quicksort has at most $N$, radix exchange often more | not yet stated | X3, Exercise 5.2.2-39 |
| 5.2.2-40 | 21 |  | radix exchange on files with many equal keys | not yet stated | X3, Exercise 5.2.2-40 |
| 5.2.2-41 | 30 | ▶ | partitioning into three blocks around a key | not yet stated | X3, Exercise 5.2.2-41 |
| 5.2.2-42 | 32 | HM | a tail bound on the number of comparisons of quicksort | not yet stated | X3, Exercise 5.2.2-42 |
| 5.2.2-43 | 21 | HM | an integral that gives Euler's constant | not yet stated | X3, Exercise 5.2.2-43 |
| 5.2.2-44 | 24 | HM | deriving a closed form in the analysis of quicksort | not yet stated | X3, Exercise 5.2.2-44 |
| 5.2.2-45 | 20 | HM | an exponential limit used in the analysis of radix exchange | not yet stated | X3, Exercise 5.2.2-45 |
| 5.2.2-46 | 20 | HM | a contour integral with the gamma function | not yet stated | X3, Exercise 5.2.2-46 |
| 5.2.2-47 | 21 | HM | a bounded sum of $(n/2^j)e^{-n/2^j}$ | not yet stated | X3, Exercise 5.2.2-47 |
| 5.2.2-48 | 24 | HM | the asymptotic value of the second binomial sum | not yet stated | X3, Exercise 5.2.2-48 |
| 5.2.2-49 | 24 | HM | the asymptotic expansion of the first binomial sum to $O(1/n)$ | not yet stated | X3, Exercise 5.2.2-49 |
| 5.2.2-50 | 24 | HM | the asymptotics of the binomial sum for radix $m$ | not yet stated | X3, Exercise 5.2.2-50 |
| 5.2.2-51 | 28 | ▶ HM | the gamma-function method for an asymptotic expansion | not yet stated | X3, Exercise 5.2.2-51 |
| 5.2.2-52 | 35 | HM | the asymptotic sum of binomial coefficients times the divisor function | not yet stated | X3, Exercise 5.2.2-52 |
| 5.2.2-53 | 42 | HM | radix exchange with biased random bits | not yet stated | X3, Exercise 5.2.2-53 |
| 5.2.2-54 | 24 | HM | the contour-integral form of the binomial sum | not yet stated | X3, Exercise 5.2.2-54 |
| 5.2.2-55 | 22 | ▶ | quicksort with the median of three as pivot, as a program change | not yet stated | X3, Exercise 5.2.2-55 |
| 5.2.2-56 | 43 | M | the mean behavior of quicksort with the median of three | not yet stated | X3, Exercise 5.2.2-56 |

### Lean

None of the items of this section is stated in Lean yet.

### Notes and history

Radix exchange is older than quicksort, and it was found by a group of authors in 1959. Its analysis is the first in the handbook where the gamma function and contour integrals give the asymptotic form of an alternating binomial sum. The same sums occur for tries and for the digital search trees of Chapter 6. The tools of exercises 5.2.2-43 to 5.2.2-54 are used there again.
