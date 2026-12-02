---
title: Quicksort
follows: "5.2.2"
nodes: [5.2.2-def-partition, 5.2.2-thm-partition-cost, 5.2.2-thm-quicksort-mean, 5.2.2-thm-quicksort-worst, 5.2.2-thm-stack-depth, 5.2.2-alg-partition, 5.2.2-alg-quicksort]
sources: [Knu98]
reads_with: []
requires: [P3, C5.5.1, C5.5.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Quicksort

### Overview

Quicksort picks one record, the pivot, and moves the other records so that the smaller keys stand on its left and the larger keys on its right. The pivot is then in its final place, and the two sides are sorted in the same way. The work of one step is a single scan from each end of the file, so a step on $N$ records costs about $N$ comparisons.

On random data the method needs about $2N\ln N$ comparisons, which is $1.39N\lg N$. In the worst case, an input that is already in order, it needs about $N^2/2$ comparisons. The method is not stable. Its stack can be kept below $\lg N$ entries if the larger side is always put on the stack and the smaller side is taken first.

### The ideas

Take the first key of the subfile as the pivot. Move a pointer $i$ up from the left until it finds a key not below the pivot, and a pointer $j$ down from the right until it finds a key not above the pivot. If the pointers have not met, the two keys are each on the wrong side, so swap them and go on; when the pointers meet, swap the pivot with the key at $j$, and it is in its final place.

The scans test no bounds, so something must stop them. The scan down is stopped by the pivot itself. The scan up needs a key at the right end of the subfile that is not less than the pivot. Inside the file the pivot of an earlier step serves, because it is at least as large as every key of a subfile on its left, and at the top level a key larger than all others is placed after the file.

The analysis rests on one fact: if the keys are distinct and in random order, the pivot has rank $k$ with probability $1/N$ for each $k$, and each side is again in random order. So the mean cost satisfies a recurrence in $N$ alone.

After a step there are two subfiles, and one of them must wait on a stack. Sort the smaller at once and push the larger. The subfile under work is then at most half the size of the one it came from, so the subfiles at successive pushes shrink by a factor of two, and the stack stays short.

### Definitions, results and proofs

The definition says what one step has to achieve.

**Definition C5.5.2.2.8 (partition of a subfile, TAOCP Section 5.2.2).** Let $K_l,\ldots,K_r$ be a subfile with distinct keys, and let $K=K_l$. A partition of the subfile moves its records, by exchanges, so that the record with key $K$ goes to a position $j$ with $l\le j\le r$, all keys at positions $l,\ldots,j-1$ are less than $K$, and all keys at positions $j+1,\ldots,r$ are greater than $K$. The position $j$ is where the pivot stands afterwards.

Node: 5.2.2-def-partition · Lean: not yet stated

After a partition the pivot never moves again, and the two sides can be sorted apart from each other. The subfile $5,2,8,1,9,3$ has pivot $5$, and a partition gives $1,2,3,5,9,8$ with $j=4$: the keys $1,2,3$ are below $5$ and $9,8$ are above. The subfile $1,2,3$ has pivot $1$ and is already partitioned, with $j=l$, since the left side is empty.

The cost of one step is the same for every input, apart from the number of exchanges.

**Theorem C5.5.2.2.9 (cost of one partition, TAOCP Section 5.2.2).** Let the partition use the two scans described above, with a sentinel key at position $r+1$ that is not less than any key of the subfile. For a subfile of $N\ge2$ distinct keys, the partition makes exactly $N+1$ key comparisons. If the pivot has rank $k$ in the subfile, the number of exchanges, not counting the last exchange of the pivot, is the number of keys greater than the pivot among the first $k-1$ positions after the pivot. If the file is a random permutation, the mean of this number is $(N-2)/6$.

Node: 5.2.2-thm-partition-cost · Lean: not yet stated

*Proof.* The idea is to count the positions that each scan looks at. Let the scans stop at positions $i_f$ and $j_f$ when they meet or cross. Every position from $l+1$ to $i_f$ is compared once by the scan up, and every position from $r$ down to $j_f$ is compared once by the scan down, so the number of comparisons is $(i_f-l)+(r+1-j_f)$. The scan up stops at a key not less than the pivot, and the scan down stops at a key not above it. With distinct keys, these are the same position only if the key is the pivot, which is at position $l$, and the scan up starts after $l$. So the scans cross with $i_f=j_f+1$, and the sum is $r-l+2=N+1$.

At the end the keys at positions $l+1,\ldots,j_f$ are the $k-1$ keys that are below the pivot, and positions $j_f+1,\ldots,r$ hold the larger keys, with $j_f=l+k-1$. Each exchange puts a large key from the left region into the right region and a small key from the right into the left. So the number of exchanges equals the number of large keys among the first $k-1$ positions after $l$. For a random file, the $N-1$ keys other than the pivot are in random order, and the number of large keys in $k-1$ given positions has mean $(k-1)(N-k)/(N-1)$, since each of the $k-1$ positions holds a large key with probability $(N-k)/(N-1)$. With $k$ uniform on $1,\ldots,N$ the mean is $$\frac1{N(N-1)}\sum_{k=1}^N(k-1)(N-k)=\frac1{N(N-1)}\binom N3=\frac{N-2}6.\qquad\square$$

With the cost of one step, the mean cost of the whole sort comes from a recurrence.

**Theorem C5.5.2.2.10 (mean cost of quicksort, TAOCP Section 5.2.2).** Sort a random permutation of $N\ge2$ distinct keys by quicksort with the partition above, and recur on every subfile of two or more keys. The mean number of comparisons is $$C_N=(N+1)\Bigl(2H_{N+1}-\frac83\Bigr)=2(N+1)H_N-\frac83N-\frac23,$$ the mean number of exchanges inside partitions is $$E_N=\frac{N+1}3H_{N+1}-\frac79(N+1)+\frac12,$$ and the mean number of partitioning steps on subfiles of two or more keys is $S_N=(2N-1)/3$.

Node: 5.2.2-thm-quicksort-mean · Lean: not yet stated

The proof has two steps. The first sets up the recurrences from the theorem on one partition and turns the recurrence for $C_N$ into a differential equation for its generating function. The second extracts the coefficients. The asymptotic form follows after the proof. The recurrences for $E_N$ and $S_N$ are solved in the same way, and the solution for $E_N$ is carried out only in outline.

The recurrence comes first. The first partition makes $N+1$ comparisons. The pivot has rank $k$ with probability $1/N$, and the two subfiles are random permutations of sizes $k-1$ and $N-k$. So $$C_N=N+1+\frac2N\sum_{k=0}^{N-1}C_k\quad(N\ge2),\qquad C_0=C_1=0.$$ Multiply by $N$ and let $C(z)=\sum_NC_Nz^N$. The left side summed with $z^{N-1}$ is $C'(z)$. On the right, $\sum_{N\ge2}N(N+1)z^{N-1}=2/(1-z)^3-2$ and $\sum_{N\ge2}z^{N-1}\sum_{k<N}C_k=C(z)/(1-z)$. So $$C'(z)=\frac2{(1-z)^3}-2+\frac{2C(z)}{1-z}.$$ Multiply by $(1-z)^2$. The left side becomes $\bigl((1-z)^2C(z)\bigr)'$, since $\bigl((1-z)^2C\bigr)'=(1-z)^2C'-2(1-z)C$. So $$\bigl((1-z)^2C(z)\bigr)'=\frac2{1-z}-2(1-z)^2.$$ Integrate from $0$, where $C(0)=0$: $$C(z)=\frac{2\ln\frac1{1-z}-\frac23+\frac23(1-z)^3}{(1-z)^2}.$$

The coefficients come next. Since $1/(1-z)^2=\sum(n+1)z^n$ and $\ln\frac1{1-z}=\sum z^k/k$, the coefficient of $z^N$ in $2\ln\frac1{1-z}/(1-z)^2$ is $2\sum_{k=1}^N(N-k+1)/k=2(N+1)H_N-2N$. The term $-\frac23/(1-z)^2$ gives $-\frac23(N+1)$. The term $\frac23(1-z)$ has no coefficient of $z^N$ for $N\ge2$. So $C_N=2(N+1)H_N-2N-\frac23(N+1)=2(N+1)H_N-\frac83N-\frac23$. With $H_{N+1}=H_N+1/(N+1)$ this equals $(N+1)(2H_{N+1}-8/3)$. For $E_N$ the recurrence is $E_N=(N-2)/6+\frac2N\sum_{k<N}E_k$ with $E_0=E_1=0$, and subtracting the equation for $N-1$ gives $E_N/(N+1)=E_{N-1}/N+(2N-3)/(6N(N+1))$, which sums to the stated form, since $(2N-3)/(N(N+1))=5/(N+1)-3/N$. For $S_N=1+\frac2N\sum_{k<N}S_k$ with $S_0=S_1=0$, the formula $(2N-1)/3$ follows by induction, because $1+\frac{2}{3N}\sum_{k=2}^{N-1}(2k-1)=1+\frac{2(N^2-2N)}{3N}=\frac{2N-1}3$. $\square$

The asymptotic form follows from the exact one. From $H_{N+1}=\ln N+\gamma+O(1/N)$, $$C_N=2N\ln N+\Bigl(2\gamma-\frac83\Bigr)N+O(\log N)\approx2N\ln N-1.51N,$$ which is $1.386N\lg N-1.51N$. The mean number of exchanges is $E_N=\frac13N\ln N+O(N)$, and the number of steps is about $2N/3$.

The table gives exact values from the formulas. The last column is the leading part of the asymptotic form.

| $N$ | $C_N$ | $E_N$ | $S_N$ | $2N\ln N+(2\gamma-8/3)N$ |
|---|---|---|---|---|
| 2 | 3 | 0 | 1 | |
| 3 | 6 | 1/6 | 5/3 | |
| 4 | 19/2 | 5/12 | 7/3 | |
| 5 | 67/5 | 11/15 | 3 | |
| 6 | 529/30 | 199/180 | 11/3 | |
| 7 | 2326/105 | 961/630 | 13/3 | |
| 8 | 3769/140 | 1669/840 | 5 | |
| 9 | 4021/126 | 1879/756 | 17/3 | |
| 10 | 37.10 | 3.017 | 6.33 | 30.93 |
| 100 | 780.52 | 96.92 | 66.33 | 769.81 |
| 1000 | 12318.58 | 1719.93 | 666.33 | 12303.28 |
| 10000 | 169104.36 | 24850.89 | 6666.33 | 169084.45 |

The mean is a good guide, but the worst case shows what a bad input costs, and it is the sorted file.

**Theorem C5.5.2.2.11 (worst case, TAOCP Section 5.2.2).** If the keys are distinct and already in order, quicksort makes $\frac12(N+1)(N+2)-3$ comparisons and no exchanges, for $N\ge2$. This is the largest number of comparisons for any input of $N$ distinct keys.

Node: 5.2.2-thm-quicksort-worst · Lean: not yet stated

*Proof.* A subfile in order has the least key as pivot. The scan up stops at once after one comparison, the scan down passes the whole subfile and stops at the pivot, and the partition leaves the subfile unchanged with $j=l$. A subfile of $k$ keys costs $k+1$ comparisons and leaves a subfile of $k-1$ keys. The sum for $k=2,\ldots,N$ is $\sum(k+1)=\frac12(N+1)(N+2)-3$. For the upper bound, each partition makes $k+1$ comparisons on $k$ keys and splits it into subfiles whose sizes add up to $k-1$. Let $W_N$ be the largest cost for $N$ keys, so $W_N\le N+1+\max_k(W_{k-1}+W_{N-k})$ with $W_0=W_1=0$. Put $f(m)=\frac12(m+1)(m+2)-3$ for $m\ge1$ and $f(0)=0$. The differences of $f$ are $0,3,4,5,\ldots$, so $f$ is convex, and $f(a)+f(b)$ with $a+b=N-1$ is largest for $a=0$. By induction $W_N\le N+1+f(N-1)=f(N)$. $\square$

For $N=3$ the sorted file $1,2,3$ costs $4+3=7$ comparisons, and the formula gives $\frac12\cdot4\cdot5-3=7$. For $N=10$ the sorted file costs $63$ comparisons and the mean for random data is $37.10$, so the worst case is $1.7$ times the mean at this size. At $N=100$ the worst case is $5148$ and the mean is $780.5$.

The stack is the last cost to bound, and a simple rule for the order of work keeps it short.

**Theorem C5.5.2.2.12 (the stack, TAOCP Section 5.2.2).** If after each partition the larger subfile is pushed on the stack, only when it has two or more keys, and the smaller one is partitioned next, the stack of a file of $N\ge3$ keys never holds more than $\lfloor\lg(N+1)\rfloor-1$ entries. For $N=2$ the stack holds only the first entry $(1,2)$, one more than the bound.

Node: 5.2.2-thm-stack-depth · Lean: not yet stated

*Proof.* The idea is that each entry on the stack comes from a subfile at least twice as large as the next one. The first entry $(1,N)$ is popped before any other push, and for $N\ge3$ the bound is at least $1$, so this entry is within the bound. Now suppose the pushes after a partition make the stack reach $d$ entries. Let $s_1,\ldots,s_d$ be the sizes of the subfiles being partitioned at the moments of the pushes, with $s_1\le N$. A push puts the larger piece, of size at least $2$, on the stack, so the subfile has at least $3$ keys, and the piece kept for work has at most $(s-1)/2$ keys. The next push happens inside the smaller piece, so $s_{m+1}\le(s_m-1)/2$ and $s_m\ge2s_{m+1}+1$. With $s_d\ge3$, induction gives $s_1\ge3\cdot2^{d-1}+2^{d-1}-1=2^{d+1}-1$. So $N+1\ge2^{d+1}$ and $d\le\lg(N+1)-1$. $\square$

For $N=7$ the bound is $\lfloor\lg8\rfloor-1=2$, and the input $4,1,2,3,5,6,7$ reaches it: the first partition pushes $(5,7)$, and the partition of $(1,3)$ pushes $(1,2)$. For $N=3$ the bound is $1$. The input $2,1,3$ partitions into two subfiles of one key each, so nothing is pushed after the first entry, while $1,3,2$ pushes the subfile $3,2$ and reaches $1$.

On equal keys the method as written still works. Both scans stop at every key equal to the pivot, so on a subfile of equal keys they exchange pair after pair, meet in the middle and split the subfile in half. For $N=3,5,10$ equal keys the sort costs $4,10,26$ comparisons. If the scans passed over keys equal to the pivot, then on equal keys the scan up would run at least to the end of the subfile and the scan down past the pivot, out of the subfile, and the partition would fail. Even with the pointers held inside the subfile, each partition would split off only the pivot, and the cost would be quadratic. Exercise 5.2.2-18 asks for the details.

### Algorithms and programs

The first program is the partition, and the second is the sort that uses it.

**Algorithm C5.5.2.2.13 (partition by two scans, TAOCP Section 5.2.2).** Input: a subfile $R_l,\ldots,R_r$ with $r>l$, and a key at position $r+1$ not less than any key of the subfile. Output: the position $j$ of the pivot after the partition.

Node: 5.2.2-alg-partition · Lean: not yet stated

Move two pointers toward each other, and swap the pairs that are in the wrong half.

```text
K <- K[l];  i <- l;  j <- r + 1
loop:
    repeat i <- i + 1 until K[i] >= K
    repeat j <- j - 1 until K[j] <= K
    if i >= j: break
    swap R[i] and R[j]
swap R[l] and R[j]
return j
```

Take $44,21,63,18,52,30,9,71,35,27$, with pivot $44$. The table shows the pointers, the action and the file.

| pointers $(i,j)$ | action | file |
|---|---|---|
| $(3,10)$ | $63>44$, $27<44$, swap | 44 21 27 18 52 30 9 71 35 63 |
| $(5,9)$ | $52>44$, $35<44$, swap | 44 21 27 18 35 30 9 71 52 63 |
| $(8,7)$ | $71>44$, $9<44$, crossed | 44 21 27 18 35 30 9 71 52 63 |
| final | swap $R_1$ and $R_7$, return $7$ | 9 21 27 18 35 30 44 71 52 63 |

The partition made $11=N+1$ comparisons and $2$ exchanges, which agrees with the cost theorem.

The invariant is that at the top of each loop the keys at positions $l+1,\ldots,i$ are not greater than $K$, and the keys at positions $j,\ldots,r$ are not less than $K$. The scans extend these runs. The sentinel stops the scan up at $r+1$ at the latest, and the pivot stops the scan down at $l$. A swap of positions $i<j$ replaces a key not less than $K$ at $i$ by one not greater than $K$, and the other way at $j$, so the invariant holds. When the pointers cross, the keys at positions $l+1,\ldots,j$ are not greater than $K$ and those at $j+1,\ldots,r$ are not less than $K$, so the last exchange places the pivot. With distinct keys the words "not greater" and "not less" become "less" and "greater".

The cost is $N+1$ comparisons for $N$ keys with distinct keys, and the mean number of exchanges is $(N-2)/6$, plus one more for the pivot.

**Algorithm C5.5.2.2.14 (quicksort with a stack, TAOCP Section 5.2.2).** Input: records $R_1,\ldots,R_N$ and a sentinel at position $N+1$ with a key not less than any other. Output: the records in order. The sort is not stable.

Node: 5.2.2-alg-quicksort · Lean: `TAOCP.S5_2_2.quicksort`, `TAOCP.S5_2_2.quicksort_sorted`, `TAOCP.S5_2_2.quicksort_perm`

Partition the file, keep the larger side for later, and go on with the smaller side.

```text
stack <- empty
if N >= 2: push (1, N)
while stack is not empty:
    pop (l, r)
    while r - l >= 1:
        j <- partition(l, r)
        if j - l > r - j:
            if j - l >= 2: push (l, j - 1)
            l <- j + 1
        else:
            if r - j >= 2: push (j + 1, r)
            r <- j - 1
```

The ten keys of the partition run are sorted as in the table below. A subfile is written as $(l,r)$, and the file is shown after its partition.

| subfile | pivot | comparisons | file after the partition |
|---|---|---|---|
| (1,10) | 44 | 11 | 9 21 27 18 35 30 44 71 52 63 |
| (8,10) | 71 | 4 | 9 21 27 18 35 30 44 63 52 71 |
| (8,9) | 63 | 3 | 9 21 27 18 35 30 44 52 63 71 |
| (1,6) | 9 | 7 | 9 21 27 18 35 30 44 52 63 71 |
| (2,6) | 21 | 6 | 9 18 21 27 35 30 44 52 63 71 |
| (4,6) | 27 | 4 | 9 18 21 27 35 30 44 52 63 71 |
| (5,6) | 35 | 3 | 9 18 21 27 30 35 44 52 63 71 |

The total is $38$ comparisons, near the mean $C_{10}=37.10$.

The invariant is that every key outside the subfiles on the stack and in work is in its final place, and the subfiles on the stack and in work are disjoint. Each partition puts its pivot in its final place and splits the rest. A subfile of at most one key is sorted. The sentinel condition holds for every subfile: its right neighbour is either the sentinel or a pivot placed earlier, and a pivot is not less than the keys of a subfile to its left.

The mean cost is $C_N=2(N+1)H_N-\frac83N-\frac23$ comparisons, the worst case is $\frac12(N+1)(N+2)-3$, and the stack holds at most $\lfloor\lg(N+1)\rfloor-1$ entries for $N\ge3$. If subfiles of fewer than $M$ keys are left to a final pass of straight insertion (Section 5.2.1), the comparisons for the partitions are given by the same recurrence with a different start, and exercises 5.2.2-22 and 5.2.2-23 treat this variant.

### The exercises

Exercises 17 to 21 are about the details of the program: where the sentinels are used (17), what equal keys do and what a non-strict test costs (18), a queue in place of the stack (19), the largest stack for a cutoff $M$ (20) and the first partition (21). Exercises 22 to 28 are the analysis, with the generating function and recurrences of Theorem C5.5.2.2.10 as the model, and with the median-of-three pivot in 28. Exercise 29 is the asymptotic cost of that pivot. Exercise 30 treats multiword keys. Exercises 31 to 33 turn the partition to other uses: selecting the $m$th smallest key and separating negative values from the rest. X3 has solutions for the exercises 17 to 28.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.2.2-17 | 20 | ▶ | where quicksort uses the sentinel keys | not yet stated | X3, Exercise 5.2.2-17 |
| 5.2.2-18 | 20 | ▶ | quicksort on equal keys, and the effect of non-strict scan tests | not yet stated | X3, Exercise 5.2.2-18 |
| 5.2.2-19 | 15 |  | a queue in place of the stack | not yet stated | X3, Exercise 5.2.2-19 |
| 5.2.2-20 | 20 | M | the largest stack size as a function of the cutoff $M$ and $N$ | not yet stated | X3, Exercise 5.2.2-20 |
| 5.2.2-21 | 20 |  | comparisons and exchanges of the first partition | not yet stated | X3, Exercise 5.2.2-21 |
| 5.2.2-22 | 25 | M | the generating function of the number of partitioning stages | not yet stated | X3, Exercise 5.2.2-22 |
| 5.2.2-23 | 23 | M | recurrences for the mean counts of a quicksort program and their solutions | not yet stated | X3, Exercise 5.2.2-23 |
| 5.2.2-24 | 21 | M | mean comparisons when scans past the crossing are avoided | not yet stated | X3, Exercise 5.2.2-24 |
| 5.2.2-25 | 20 | M | the program counts on sorted input | not yet stated | X3, Exercise 5.2.2-25 |
| 5.2.2-26 | 24 | ▶ M | an input slower than sorted input | not yet stated | X3, Exercise 5.2.2-26 |
| 5.2.2-27 | 28 | M | a best-case permutation for $N=23$ and $M=3$ | not yet stated | X3, Exercise 5.2.2-27 |
| 5.2.2-28 | 26 | M | the recurrence for the median-of-three pivot | not yet stated | X3, Exercise 5.2.2-28 |
| 5.2.2-29 | 40 | HM | the asymptotic cost of the median-of-three pivot | not yet stated | not yet in X3 |
| 5.2.2-30 | 25 | ▶ | multiword keys with long equal prefixes | not yet stated | not yet in X3 |
| 5.2.2-31 | 20 | ▶ | selecting the $m$th smallest by partitioning | not yet stated | not yet in X3 |
| 5.2.2-32 | 40 | M | the mean comparisons of selection by partitioning | not yet stated | not yet in X3 |
| 5.2.2-33 | 15 | ▶ | separating negative values from nonnegative ones with the fewest exchanges | not yet stated | not yet in X3 |

### Lean

The Lean file models quicksort on lists, splitting at the head into the smaller keys and the others, and it proves that the result is a sorted permutation of the input. For the mean cost it takes the recurrence in which each split costs $n-1$ comparisons, and it proves that the only solution is $2(n+1)H_n-4n$. This is not the count of Theorem C5.5.2.2.10, which uses two scans with a sentinel and costs $n+1$ per split, so that theorem has no Lean name. The partition by two scans, the stack, the worst case and the exercises of this part are not stated in Lean. The Lean quicksort works on lists and has no stack, so Algorithm C5.5.2.2.14 is covered only for its result.

### Notes and history

Quicksort is due to C. A. R. Hoare (1962). The use of the stack with the smaller subfile first, the sentinel keys and the cutoff for small subfiles are the usual ways to make it fast in practice. The recurrence for the mean cost, which uses all the smaller values, is solved here by a generating function. The sum of the same kind in the analysis of radix exchange needs the gamma function.
