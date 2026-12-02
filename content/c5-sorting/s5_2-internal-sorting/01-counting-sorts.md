---
title: Internal sorting
follows: "5.2"
nodes: [5.2-def-table-sort, 5.2-def-stable-rank, 5.2-thm-stable-rank, 5.2-alg-comparison-counting, 5.2-thm-counting-cost, 5.2-alg-distribution-counting, 5.2-alg-rearrange]
sources: [Knu98]
reads_with: []
requires: [P3, C5.5.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Internal sorting

### Overview

Internal sorting puts $N$ records in order of their keys while all of them stay in the fast memory. The cost of a method is then a count of key comparisons and of moves of records. A method that moves each record once, straight to its final place, is the best one can ask for when the records are long. The two counting methods of this chapter do this. They find the final place of every record first, and they move the records only after that.

The section also sets the vocabulary of Chapter 5. A sort may move the records, or it may leave them where they are and build a table of addresses, or it may link them into a list. The choice depends on the length of a record. The chapter defines these three outputs and the stable rank, proves that the stable rank is a permutation, and uses it to prove two algorithms.

### The ideas

**The stable rank.** The final place of a record is one more than the number of records that must stand before it. A record must stand before another one if its key is smaller, or if the keys are equal and it came first in the input. This number is the stable rank. Because the rule is a strict total order on the records, the ranks are exactly $1,\ldots,N$, each once.

**Counting the smaller keys.** Comparison counting compares every pair of records once. Each comparison adds $1$ to the rank of one of the two records. After all pairs the table holds the ranks, and the records move to their places in one pass. The method takes $\binom N2$ comparisons for every input, so it is a poor sort of long files, but it never moves a record twice.

**Counting with a small range.** If every key is an integer from $0$ to $M-1$ and $M$ is small, no comparison is needed. Count how many records have each key value, add the counts to get the first free place of each value, and place the records from the right end of the file to the left. The method takes a number of steps proportional to $N+M$, and it is stable.

**Three outputs.** The sort that moves records puts them in the right order in the same array. The address table sort leaves the records and builds a table of $N$ pointers in sorted order. The list sort gives each record a link field and joins the records into a chain in sorted order. A table or a chain can be turned into a sorted array by one more pass, and the last algorithm of the chapter does this in place.

**The five classes.** Insertion methods take the records one at a time and put each into the sorted part (Section 5.2.1). Exchange methods swap pairs that are out of order (Section 5.2.2). Selection methods repeatedly take the least record (Section 5.2.3). Merging methods join sorted runs (Section 5.2.4). Distribution methods deal the records into piles by their keys (Section 5.2.5). Counting is a first case of distribution.

### Definitions, results and proofs

**Definition C5.5.2.1 (address table sort and list sort, TAOCP Section 5.2).** Let $R_1,\ldots,R_N$ be records with keys $K_1,\ldots,K_N$. An address table sort produces a table $T_1\ldots T_N$ with $\{T_1,\ldots,T_N\}=\{1,\ldots,N\}$ and $K_{T_1}\le K_{T_2}\le\cdots\le K_{T_N}$, and it leaves the records in place. A list sort adds a link field to each record and produces a first index $f$ and links $\ell_1,\ldots,\ell_N$ such that following $f,\ell_f,\ell_{\ell_f},\ldots$ visits all records in order of key, and the link of the last one is $0$.

Node: 5.2-def-table-sort · Lean: not yet stated

*Explanation.* Both outputs avoid moving long records during the sort. The table costs $N$ extra words, and the links cost one field in each record. Each of them lets a later pass read the records in order. A sort that moves records gives this order directly.

*Example 1.* Take the keys $K_1\ldots K_5=30,10,50,20,40$. An address table sort gives $T=2\,4\,1\,5\,3$, since $K_2=10$, $K_4=20$, $K_1=30$, $K_5=40$, $K_3=50$. The records do not move.

*Example 2.* For the same keys, a list sort gives $f=2$ and the links $\ell_1=5$, $\ell_2=4$, $\ell_3=0$, $\ell_4=1$, $\ell_5=3$. The chain from $f=2$ is $2,4,1,5,3$, the same order as in $T$.

**Definition C5.5.2.2 (stable rank, added by C5).** For records with keys $K_1,\ldots,K_N$, the stable rank of record $j$ is $$\rho(j)=1+\#\{k:K_k<K_j\}+\#\{k<j:K_k=K_j\}.$$

Node: 5.2-def-stable-rank · Lean: not yet stated

*Explanation.* The first count is the records with a smaller key. The second count is the records with an equal key that stand to the left. A sort is stable when records with equal keys keep their input order, and the stable rank is the place a stable sort gives to record $j$.

*Example 1.* Take $K=4,7,4,1$. Then $\rho(1)=1+1+0=2$, $\rho(2)=1+3+0=4$, $\rho(3)=1+1+1=3$ and $\rho(4)=1+0+0=1$. The sorted file is $K_4,K_1,K_3,K_2=1,4,4,7$.

*Example 2.* For $K=5,5,5$ the ranks are $1,2,3$, since each record has no smaller key and $j-1$ equal keys to its left. The sort leaves the file as it is.

**Theorem C5.5.2.3 (the stable rank is a permutation and gives the stable sort, added by C5).** The map $j\mapsto\rho(j)$ is a permutation of $\{1,\ldots,N\}$. Placing record $j$ at position $\rho(j)$ sorts the file, and records with equal keys keep their input order.

Node: 5.2-thm-stable-rank · Lean: not yet stated

*Explanation.* The theorem says that the stable rank needs no special care for equal keys. The same formula works for all inputs, so the counting algorithms below can be proved once.

*Example 1.* In Example 1 of the definition, $\rho=2,4,3,1$ is a permutation of $\{1,2,3,4\}$.

*Example 2.* For $K=2,1,2,1$ the ranks are $\rho=3,1,4,2$. The records with key $1$ are $2$ and $4$, and they get places $1,2$ in this order.

*Proof.* Say that record $k$ precedes record $j$ when $(K_k,k)<(K_j,j)$ in the lexicographic order of pairs. This is a strict total order on the $N$ records, since the pairs are all different. Record $k$ precedes $j$ exactly when $K_k<K_j$, or $K_k=K_j$ and $k<j$. So $\rho(j)=1+\#\{k:k\text{ precedes }j\}$. Let $j$ precede $l$. Every record that precedes $j$ also precedes $l$ by transitivity, and $j$ itself precedes $l$ but not $j$. So $\rho(l)\ge\rho(j)+1$. Hence $\rho$ is strictly increasing along the order. A strictly increasing map of $N$ elements, in a total order, into $\{1,\ldots,N\}$ is the unique bijection that lists the elements in order. So $\rho$ is a permutation, and the record with rank $r$ is the $r$-th record in the order. The keys along this order do not decrease. Two records with equal keys are in the order of their indices, so their input order is kept. $\square$

### Algorithms and programs

**Algorithm C5.5.2.4 (comparison counting, TAOCP Section 5.2).** Input: keys $K_1,\ldots,K_N$ and records $R_1,\ldots,R_N$. Output: the table $\mathrm{rank}_1\ldots\mathrm{rank}_N$ of stable ranks, and the file in order in a second array $S$.

Node: 5.2-alg-comparison-counting · Lean: not yet stated

*The idea.* Keep a counter $c_j$ for each record. Compare each pair once. The record that must stand later gets $1$ added to its counter.

*The steps.*

```text
for j <- 1 to N: c[j] <- 0
for i <- 2 to N:
    for j <- 1 to i - 1:
        if K[i] < K[j]: c[j] <- c[j] + 1     # record j stands after record i
        else:           c[i] <- c[i] + 1     # record i stands after record j
for j <- 1 to N: S[c[j] + 1] <- R[j]
```

*A worked run.* Take $N=8$ and the keys $62,17,85,17,40,91,28,62$. The counters after each value of $i$ are:

| after $i$ | $c_1$ | $c_2$ | $c_3$ | $c_4$ | $c_5$ | $c_6$ | $c_7$ | $c_8$ |
|---|---|---|---|---|---|---|---|---|
| 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 4 | 2 | 0 | 3 | 1 | 0 | 0 | 0 | 0 |
| 5 | 3 | 0 | 4 | 1 | 2 | 0 | 0 | 0 |
| 6 | 3 | 0 | 4 | 1 | 2 | 5 | 0 | 0 |
| 7 | 4 | 0 | 5 | 1 | 3 | 6 | 2 | 0 |
| 8 | 4 | 0 | 6 | 1 | 3 | 7 | 2 | 5 |

The ranks are $c_j+1=5,1,7,2,4,8,3,6$. Records $2$ and $4$ have the key $17$ and get ranks $1$ and $2$ in input order. Records $1$ and $8$ have the key $62$ and get ranks $5$ and $6$. The output is $17,17,28,40,62,62,85,91$.

*Correctness.* Invariant: after the iteration for $i$, for every $j\le i$ the counter $c_j$ is $\rho_i(j)-1$, where $\rho_i$ is the stable rank in the prefix $K_1,\ldots,K_i$. At the start of the loop, with $i=1$, $c_1=0=\rho_1(1)-1$. Take the step for $i$ and a $j<i$. If $K_i<K_j$, record $i$ precedes $j$ in the order of the Theorem on stable rank, and $c_j$ grows by one. Otherwise $K_j\le K_i$ and $j<i$, so $j$ precedes $i$, and $c_i$ grows by one. In both cases the ranks of the prefix of length $i$ are those of length $i-1$ with the effect of the new record added. At $i=N$ the counters are $\rho(j)-1$, and the last loop places each record by the Theorem. The sort is stable, since the test is a strict "<".

*Cost.* See the Theorem below.

**Theorem C5.5.2.5 (cost of comparison counting, added by C5).** Comparison counting makes $\binom N2$ comparisons for every input, $N$ moves of records and no other moves. The number of times the first branch runs equals the number $B$ of inversions of the key sequence, a pair $j<i$ with $K_j>K_i$. The second branch runs $\binom N2-B$ times. If the keys are distinct and all $N!$ orders are equally likely, the mean of $B$ is $N(N-1)/4$.

Node: 5.2-thm-counting-cost · Lean: not yet stated

*Explanation.* The cost does not depend on the input, except for the split between the two branches. So the method is slow for large $N$ and has a fixed running time.

*Example 1.* For the file of the worked run, $\binom82=28$ comparisons are made, and the first branch runs $B=11$ times. The second runs $17$ times. These counts agree with the table, where the counters add up to $c_1+\cdots+c_8=4+0+6+1+3+7+2+5=28$.

*Example 2.* For $N=3$ and the keys $5,1,3$, the pairs $(j,i)$ are $(1,2)$, $(1,3)$ and $(2,3)$. The pair $(1,2)$ is an inversion since $5>1$, and $(1,3)$ also since $5>3$. The pair $(2,3)$ is not, since $1<3$. So $B=2$, and the second branch runs once.

*Proof.* The double loop runs over the $\binom N2$ pairs $j<i$, and each pair does one comparison. The first branch runs when $K_i<K_j$, that is, for an inversion. For the mean, pair the permutations by exchanging the entries at positions $j$ and $i$. If the keys are distinct, exactly one of the two permutations of the pair has the inversion at $(j,i)$. So each pair of positions is inverted in half of the $N!$ orders, and the mean of $B$ is $\binom N2/2=N(N-1)/4$. $\square$

The exact means for small $N$ were computed over all $N!$ orders by a program, and agree with the formula:

| $N$ | $\binom N2$ | mean of $B$ |
|---|---|---|
| 2 | 1 | 1/2 |
| 3 | 3 | 3/2 |
| 4 | 6 | 3 |
| 5 | 10 | 5 |
| 6 | 15 | 15/2 |
| 7 | 21 | 21/2 |
| 8 | 28 | 14 |

For $N=8$ the formula gives $8\cdot7/4=14$. The file of the worked run has $B=11$, below the mean.

**Algorithm C5.5.2.6 (distribution counting, TAOCP Section 5.2).** Input: records $R_1,\ldots,R_N$ with integer keys $K_j$ in $\{0,\ldots,M-1\}$. Output: the records in order in an array $S_1\ldots S_N$, stable.

Node: 5.2-alg-distribution-counting · Lean: not yet stated

*The idea.* Count the records of each key value. After a running sum, $d_v$ is the number of records with key at most $v$, which is the last place of the value $v$. Scan the input from the right, put each record at the place $d_v$ and decrease $d_v$.

*The steps.*

```text
for v <- 0 to M - 1: d[v] <- 0
for j <- 1 to N: d[K[j]] <- d[K[j]] + 1
for v <- 1 to M - 1: d[v] <- d[v] + d[v - 1]
for j <- N downto 1:
    S[d[K[j]]] <- R[j]
    d[K[j]] <- d[K[j]] - 1
```

*A worked run.* Take $N=10$, $M=6$ and the records $3a,0b,5c,3d,1e,0f,5g,2h,3i,1j$, where the digit is the key and the letter is the record. The counts are $2,2,1,3,0,2$ for the values $0,\ldots,5$, and the running sums are $d=2,4,5,8,8,10$. The scan from the right gives:

| record | key | place | $d_{\text{key}}$ after |
|---|---|---|---|
| $1j$ | 1 | 4 | 3 |
| $3i$ | 3 | 8 | 7 |
| $2h$ | 2 | 5 | 4 |
| $5g$ | 5 | 10 | 9 |
| $0f$ | 0 | 2 | 1 |
| $1e$ | 1 | 3 | 2 |
| $3d$ | 3 | 7 | 6 |
| $5c$ | 5 | 9 | 8 |
| $0b$ | 0 | 1 | 0 |
| $3a$ | 3 | 6 | 5 |

The output is $0b,0f,1e,1j,2h,3a,3d,3i,5c,5g$. Records with equal keys keep their input order.

*Correctness.* Invariant: before the scan reaches record $j$, the records $j+1,\ldots,N$ have been placed, and for each value $v$ the value $d_v$ is the number of records with a key below $v$, plus the number of records with the key $v$ among $R_1,\ldots,R_j$. So the place $d_{K_j}$ is exactly $\rho(j)$, the stable rank. After the placement $d_{K_j}$ drops by one, and the invariant holds for $j-1$. By the Theorem on stable rank, the output is the stable sort.

*Cost.* The four loops run $M$, $N$, $M-1$ and $N$ times, so the method takes $2N+2M-1$ iterations for every input, and one array of $M$ counters and one of $N$ records. For the run above, $2\cdot10+2\cdot6-1=31$ iterations. The method uses no comparison of keys.

**Algorithm C5.5.2.7 (rearrangement by an address table, added by C5).** Input: records $R_1,\ldots,R_N$ and an address table $T_1\ldots T_N$ with $R_{T_1},\ldots,R_{T_N}$ in order. Output: the same array, with the records in order. One spare record cell $t$ is used.

Node: 5.2-alg-rearrange · Lean: not yet stated

*The idea.* The table is a permutation. Place $i$ must receive record $T_i$. Follow the cycle of $i$ in the table, move each record one step along the cycle, and mark each finished place by $T_j=j$.

*The steps.*

```text
for i <- 1 to N:
    if T[i] != i:
        t <- R[i]
        j <- i
        while T[j] != i:
            R[j] <- R[T[j]]
            k <- T[j];  T[j] <- j;  j <- k
        R[j] <- t;  T[j] <- j
```

*A worked run.* Take $N=8$, the records $H,B,E,D,A,G,C,F$ with the keys $53,12,71,40,9,66,25,38$. An address table sort gives $T=5,2,7,8,4,1,6,3$. For $i=1$, put $t=H$ aside. Then $R_1\leftarrow R_5=A$, $R_5\leftarrow R_4=D$, $R_4\leftarrow R_8=F$, $R_8\leftarrow R_3=E$, $R_3\leftarrow R_7=C$, $R_7\leftarrow R_6=G$, and $T_6=1=i$ stops the loop. Then $R_6\leftarrow t=H$. The array is $A,B,C,F,D,H,G,E$, with keys $9,12,25,38,40,53,66,71$. The place $2$ has $T_2=2$ and is skipped. Every later $T_i$ equals $i$.

*Correctness.* Invariant: when the outer loop reaches $i$, each place $j<i$ has $T_j=j$ and holds its final record, and the table restricted to the places not finished is still a permutation of them. The inner loop walks the cycle through $i$. At each step the record that belongs in place $j$ is read from place $T_j$, whose own content is saved before, or already saved in $t$ at the start. The cycle closes when $T_j=i$, and then the saved record $t$ is the one that belongs in place $j$. So every place of the cycle is final when the loop ends.

*Cost.* Each cycle of length $m\ge2$ makes $m+1$ moves of records, $m-1$ in the loop and two with $t$. A fixed point makes none. So the total is $N-f+c$ moves, where $f$ is the number of fixed points of $T$ and $c$ the number of cycles of length at least two. In the run, $f=1$ and $c=1$, which gives $8-1+1=8$ moves, as counted. The total is at most $\lfloor3N/2\rfloor$, since each cycle has length at least two.

### The exercises

The table lists the 13 exercises of Section 5.2. The ratings and markers come from the map. The Topic column gives the subject in one phrase. The Solution column names the place of the solution in X3. The exercises 1 to 5 bear on comparison counting, 6 to 9 and 13 on distribution counting, and 10 to 12 on the rearrangement of records after a table sort or a list sort.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.2-1 | 15 |  | reversing the loops of comparison counting | not yet stated | X3, Exercise 5.2-1 |
| 5.2-2 | 21 |  | equal keys in comparison counting | not yet stated | X3, Exercise 5.2-2 |
| 5.2-3 | 21 | ▶ | changing the test to a non-strict comparison | not yet stated | X3, Exercise 5.2-3 |
| 5.2-4 | 16 |  | finishing the sort after counting | not yet stated | X3, Exercise 5.2-4 |
| 5.2-5 | 22 |  | a change to the counting program | not yet stated | X3, Exercise 5.2-5 |
| 5.2-6 | 18 |  | a hand run of distribution counting on 16 records | not yet stated | X3, Exercise 5.2-6 |
| 5.2-7 | 13 |  | stability of distribution counting | not yet stated | X3, Exercise 5.2-7 |
| 5.2-8 | 15 |  | an ascending final loop in distribution counting | not yet stated | X3, Exercise 5.2-8 |
| 5.2-9 | 23 |  | a program for distribution counting | not yet stated | X3, Exercise 5.2-9 |
| 5.2-10 | 25 |  | rearranging records in place after an address table sort | not yet stated | X3, Exercise 5.2-10 |
| 5.2-11 | 27 | M | a program for that rearrangement and its analysis | not yet stated | X3, Exercise 5.2-11 |
| 5.2-12 | 25 | ▶ | rearranging records after a list sort | not yet stated | X3, Exercise 5.2-12 |
| 5.2-13 | 27 | ▶ | distribution counting in place | not yet stated | X3, Exercise 5.2-13 |

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has no file for the opening text of Section 5.2, so the items of this chapter are not stated in Lean yet. The sections that follow have files, `TAOCP/V3/S5_2_1.lean` to `TAOCP/V3/S5_2_5.lean`, and the sorts in them are stated as functions on lists or arrays, with the theorems that the result is a sorted permutation of the input (for example `TAOCP.S5_2_1.isort_sorted` and `TAOCP.S5_2_1.isort_perm`). Mathlib states the same for its insertion sort: `List.perm_insertionSort` says that the result is a permutation of the input, and `List.pairwise_insertionSort` says that it is sorted (file `Mathlib/Data/List/Sort.lean`). A statement of the stable rank and of the counting algorithms of this chapter is still to be written.

### Notes and history

The book gives the costs of these algorithms as MIX programs. This chapter gives the same costs as counts of steps in pseudocode, so each count is a frequency of an operation, not a number of MIX time units. The five classes of method named above organise Chapter 5. Counting by comparison is rarely the best method for a general file, but distribution counting is the basic pass of the radix methods of Section 5.2.5.
