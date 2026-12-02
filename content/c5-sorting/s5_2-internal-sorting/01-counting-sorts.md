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

Internal sorting puts $N$ records in order of their keys while all of them stay in fast memory, so the cost of a method is a count of key comparisons and of moves of records. When the records are long, the best one can ask is that each record moves once, straight to its final place. The two counting methods of this section do exactly that: they find the final place of every record first and move the records afterwards. The section also fixes the vocabulary of Chapter 5, since a sort may move the records, leave them where they are and build a table of addresses, or link them into a list; the choice depends on how long a record is. Earlier sections are needed only for the notation of Chapter 5 and for permutations.

### The ideas

The final place of a record is one more than the number of records that must stand before it. A record must stand before another if its key is smaller, or if the keys are equal and it came first in the input. This number is the stable rank. The rule is a strict total order on the records, so the ranks are exactly $1,\ldots,N$, each once, and that is why equal keys need no special care.

Comparison counting computes the ranks by brute force. It compares every pair of records once, and each comparison adds $1$ to the rank of the record that must stand later. After all pairs the table holds the ranks, and one pass moves the records to their places. The method makes $\binom N2$ comparisons whatever the input, which is too many for a long file, but it never moves a record twice.

When every key is an integer from $0$ to $M-1$ with $M$ small, comparisons are not needed at all. Count the records with each key value, add up the counts to find where each value ends, and place the records from the right end of the file to the left. The work is proportional to $N+M$, and the sort is stable.

The two methods produce an array, but the output of a sort can take three forms. A sort that moves records leaves them in order in the same array. An address table sort leaves the records alone and builds a table of $N$ pointers in sorted order. A list sort gives each record a link field and chains the records in sorted order. A table or a chain can be turned into a sorted array by one more pass, and the last algorithm of the section does this in place.

Counting is the simplest case of distribution, the fifth of the five classes of method that Sections 5.2.1 to 5.2.5 take in turn: insertion puts the records one at a time into the sorted part, exchange swaps pairs that are out of order, selection repeatedly takes the least record, merging joins sorted runs, and distribution deals the records into piles by their keys.

### Definitions, results and proofs

A sort of long records should avoid moving them until their order is known, so the output has to be described without reference to where the records lie.

**Definition C5.5.2.1 (address table sort and list sort, TAOCP Section 5.2).** Let $R_1,\ldots,R_N$ be records with keys $K_1,\ldots,K_N$. An address table sort produces a table $T_1\ldots T_N$ with $\{T_1,\ldots,T_N\}=\{1,\ldots,N\}$ and $K_{T_1}\le K_{T_2}\le\cdots\le K_{T_N}$, and it leaves the records in place. A list sort adds a link field to each record and produces a first index $f$ and links $\ell_1,\ldots,\ell_N$ such that following $f,\ell_f,\ell_{\ell_f},\ldots$ visits all records in order of key, and the link of the last one is $0$.

Node: 5.2-def-table-sort · Lean: not yet stated

The table costs $N$ extra words and the links cost one field in each record, and in return no long record is moved during the sort; a later pass reads the records in order through the table or the chain. Take the keys $K_1\ldots K_5=30,10,50,20,40$. An address table sort gives $T=2\,4\,1\,5\,3$, since $K_2=10$, $K_4=20$, $K_1=30$, $K_5=40$, $K_3=50$. A list sort gives $f=2$ and the links $\ell_1=5$, $\ell_2=4$, $\ell_3=0$, $\ell_4=1$, $\ell_5=3$, and the chain from $f=2$ is $2,4,1,5,3$, the same order as in $T$. So the two outputs carry the same information in different forms.

Both outputs, and both counting methods, depend on a precise answer to the question of equal keys. The stable rank gives it.

**Definition C5.5.2.2 (stable rank, added by C5).** For records with keys $K_1,\ldots,K_N$, the stable rank of record $j$ is $$\rho(j)=1+\#\{k:K_k<K_j\}+\#\{k<j:K_k=K_j\}.$$

Node: 5.2-def-stable-rank · Lean: not yet stated

The first count is the records with a smaller key, and the second is the records with an equal key that stand to the left. A sort is stable when records with equal keys keep their input order, and the stable rank is the place that a stable sort gives to record $j$. For $K=4,7,4,1$ one gets $\rho(1)=1+1+0=2$, $\rho(2)=1+3+0=4$, $\rho(3)=1+1+1=3$ and $\rho(4)=1+0+0=1$, so the sorted file is $K_4,K_1,K_3,K_2=1,4,4,7$, and the two $4$'s stay in their input order. The extreme case is $K=5,5,5$: no record has a smaller key and record $j$ has $j-1$ equal keys to its left, so the ranks are $1,2,3$ and the sort leaves the file as it is.

It remains to see that these ranks do sort. The formula looks like a count, but it is the position of $j$ in a total order, and that is the whole proof.

**Theorem C5.5.2.3 (the stable rank is a permutation and gives the stable sort, added by C5).** The map $j\mapsto\rho(j)$ is a permutation of $\{1,\ldots,N\}$. Placing record $j$ at position $\rho(j)$ sorts the file, and records with equal keys keep their input order.

Node: 5.2-thm-stable-rank · Lean: not yet stated

Because the same formula works for all inputs, the counting algorithms below can be proved once, with no case for ties. In the example above, $\rho=2,4,3,1$ is a permutation of $\{1,2,3,4\}$. For $K=2,1,2,1$ the ranks are $\rho=3,1,4,2$: the records with key $1$ are $2$ and $4$, and they take places $1$ and $2$ in this order.

*Proof.* The idea is to compare the pairs $(K_k,k)$ instead of the keys, since these pairs are all different. Say that record $k$ precedes record $j$ when $(K_k,k)<(K_j,j)$ in the lexicographic order of pairs. This is a strict total order on the $N$ records, and record $k$ precedes $j$ exactly when $K_k<K_j$, or $K_k=K_j$ and $k<j$. So $\rho(j)=1+\#\{k:k\text{ precedes }j\}$. Now let $j$ precede $l$. Every record that precedes $j$ also precedes $l$ by transitivity, and $j$ itself precedes $l$ but does not precede itself. So $\rho(l)\ge\rho(j)+1$, and $\rho$ is strictly increasing along the order. A strictly increasing map of $N$ elements of a total order into $\{1,\ldots,N\}$ is the unique bijection that lists the elements in order. So $\rho$ is a permutation, and the record with rank $r$ is the $r$-th record in the order. The keys along this order do not decrease, and two records with equal keys stand in the order of their indices, so their input order is kept. $\square$

With the ranks understood, the first algorithm needs only a way to compute them.

### Algorithms and programs

**Algorithm C5.5.2.4 (comparison counting, TAOCP Section 5.2).** Input: keys $K_1,\ldots,K_N$ and records $R_1,\ldots,R_N$. Output: the table $\mathrm{rank}_1\ldots\mathrm{rank}_N$ of stable ranks, and the file in order in a second array $S$.

Node: 5.2-alg-comparison-counting · Lean: not yet stated

Keep a counter $c_j$ for each record and compare each pair once; the record that must stand later gets $1$ added to its counter. The test is a strict "<", so that of two equal keys the one that came later is the one that is counted.

```text
for j <- 1 to N: c[j] <- 0
for i <- 2 to N:
    for j <- 1 to i - 1:
        if K[i] < K[j]: c[j] <- c[j] + 1     # record j stands after record i
        else:           c[i] <- c[i] + 1     # record i stands after record j
for j <- 1 to N: S[c[j] + 1] <- R[j]
```

Take $N=8$ and the keys $62,17,85,17,40,91,28,62$. The table shows the counters after each value of $i$.

| after $i$ | $c_1$ | $c_2$ | $c_3$ | $c_4$ | $c_5$ | $c_6$ | $c_7$ | $c_8$ |
|---|---|---|---|---|---|---|---|---|
| 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1 | 0 | 2 | 0 | 0 | 0 | 0 | 0 |
| 4 | 2 | 0 | 3 | 1 | 0 | 0 | 0 | 0 |
| 5 | 3 | 0 | 4 | 1 | 2 | 0 | 0 | 0 |
| 6 | 3 | 0 | 4 | 1 | 2 | 5 | 0 | 0 |
| 7 | 4 | 0 | 5 | 1 | 3 | 6 | 2 | 0 |
| 8 | 4 | 0 | 6 | 1 | 3 | 7 | 2 | 5 |

The ranks are $c_j+1=5,1,7,2,4,8,3,6$. The two records with key $17$ (records $2$ and $4$) get ranks $1$ and $2$ in input order, and the two with key $62$ (records $1$ and $8$) get ranks $5$ and $6$, so the equal keys are handled as the theorem promises. The output is $17,17,28,40,62,62,85,91$.

The invariant is that after the iteration for $i$, for every $j\le i$ the counter $c_j$ is $\rho_i(j)-1$, where $\rho_i$ is the stable rank in the prefix $K_1,\ldots,K_i$. At the start, with $i=1$, $c_1=0=\rho_1(1)-1$. Take the step for $i$ and a $j<i$. If $K_i<K_j$, record $i$ precedes $j$ in the order of the theorem on the stable rank, and $c_j$ grows by one. Otherwise $K_j\le K_i$ and $j<i$, so $j$ precedes $i$, and $c_i$ grows by one. In both cases the ranks in the prefix of length $i$ are those in the prefix of length $i-1$ with the effect of the new record added. At $i=N$ the counters are $\rho(j)-1$, and the last loop places each record by the theorem, so the sort is stable. The loops are finite, so the algorithm stops.

The cost does not depend on the keys, except for the split between the two branches, and the next theorem counts that split.

**Theorem C5.5.2.5 (cost of comparison counting, added by C5).** Comparison counting makes $\binom N2$ comparisons for every input, $N$ moves of records and no other moves. The number of times the first branch runs equals the number $B$ of inversions of the key sequence, a pair $j<i$ with $K_j>K_i$. The second branch runs $\binom N2-B$ times. If the keys are distinct and all $N!$ orders are equally likely, the mean of $B$ is $N(N-1)/4$.

Node: 5.2-thm-counting-cost · Lean: not yet stated

The running time is fixed, which is a virtue where a predictable time matters and a defect for large $N$, since $\binom N2$ grows quickly. For the file of the worked run, $\binom82=28$ comparisons are made, the first branch runs $B=11$ times and the second $17$ times. This agrees with the table, where the counters add up to $c_1+\cdots+c_8=4+0+6+1+3+7+2+5=28$, one unit for each comparison. For $N=3$ and the keys $5,1,3$ the pairs $(j,i)$ are $(1,2)$, $(1,3)$ and $(2,3)$; the first two are inversions since $5>1$ and $5>3$, the third is not since $1<3$, so $B=2$ and the second branch runs once.

*Proof.* The double loop runs over the $\binom N2$ pairs $j<i$ and each pair does one comparison. The first branch runs when $K_i<K_j$, that is, for an inversion. For the mean, pair each permutation with the one obtained by exchanging the entries at positions $j$ and $i$. If the keys are distinct, exactly one permutation of the pair has the inversion at $(j,i)$. So each pair of positions is inverted in half of the $N!$ orders, and the mean of $B$ is $\binom N2/2=N(N-1)/4$. $\square$

A short program that runs over all $N!$ orders confirms the formula for small $N$.

| $N$ | $\binom N2$ | mean of $B$ |
|---|---|---|
| 2 | 1 | 1/2 |
| 3 | 3 | 3/2 |
| 4 | 6 | 3 |
| 5 | 10 | 5 |
| 6 | 15 | 15/2 |
| 7 | 21 | 21/2 |
| 8 | 28 | 14 |

For $N=8$ the formula gives $8\cdot7/4=14$, so the file of the worked run, with $B=11$, is a little better than average. On average the first branch runs half the time, which is as one expects when each test is a fair coin.

If the keys come from a small range, counting by comparison is wasteful, because the keys themselves can serve as addresses.

**Algorithm C5.5.2.6 (distribution counting, TAOCP Section 5.2).** Input: records $R_1,\ldots,R_N$ with integer keys $K_j$ in $\{0,\ldots,M-1\}$. Output: the records in order in an array $S_1\ldots S_N$, stable.

Node: 5.2-alg-distribution-counting · Lean: not yet stated

Count the records of each key value. After a running sum, $d_v$ is the number of records with key at most $v$, which is the last place of the value $v$. Scan the input from the right, put each record at the place $d_v$ and decrease $d_v$; scanning from the right is what makes the sort stable, since the last record with a given key takes the last place of that key.

```text
for v <- 0 to M - 1: d[v] <- 0
for j <- 1 to N: d[K[j]] <- d[K[j]] + 1
for v <- 1 to M - 1: d[v] <- d[v] + d[v - 1]
for j <- N downto 1:
    S[d[K[j]]] <- R[j]
    d[K[j]] <- d[K[j]] - 1
```

Take $N=10$, $M=6$ and the records $3a,0b,5c,3d,1e,0f,5g,2h,3i,1j$, where the digit is the key and the letter names the record. The counts are $2,2,1,3,0,2$ for the values $0,\ldots,5$, and the running sums are $d=2,4,5,8,8,10$. Key $4$ does not occur, so $d_4=d_3=8$ and nothing is placed there. The scan from the right gives the following.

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

The output is $0b,0f,1e,1j,2h,3a,3d,3i,5c,5g$, and records with equal keys keep their input order.

The invariant is that before the scan reaches record $j$, the records $j+1,\ldots,N$ have been placed, and for each value $v$ the number $d_v$ equals the number of records with a key below $v$, plus the number of records with the key $v$ among $R_1,\ldots,R_j$. So the place $d_{K_j}$ is exactly $\rho(j)$, the stable rank. After the placement $d_{K_j}$ drops by one, and the invariant holds for $j-1$. By the theorem on the stable rank, the output is the stable sort. The loops are finite, so the algorithm stops.

The four loops run $M$, $N$, $M-1$ and $N$ times, so the method takes $2N+2M-1$ iterations for every input, with one array of $M$ counters besides the $N$ records. For the run above that is $2\cdot10+2\cdot6-1=31$ iterations, and not one comparison of keys. The method is linear in $N$ as long as $M$ is of the order of $N$.

Both counting methods produce a sorted copy in a second array. The last algorithm of the section works in the other direction: given an address table, it sorts the records in the array that already holds them.

**Algorithm C5.5.2.7 (rearrangement by an address table, added by C5).** Input: records $R_1,\ldots,R_N$ and an address table $T_1\ldots T_N$ with $R_{T_1},\ldots,R_{T_N}$ in order. Output: the same array, with the records in order. One spare record cell $t$ is used.

Node: 5.2-alg-rearrange · Lean: not yet stated

The table is a permutation, and place $i$ must receive record $T_i$. A permutation falls apart into cycles, and each cycle can be rotated with one spare cell: save the record of the first place, move each record one step along the cycle, and put the saved record into the last place. Each finished place $j$ is marked by $T_j=j$, so that the outer loop skips it.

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

Take $N=8$ and the records $H,B,E,D,A,G,C,F$ with the keys $53,12,71,40,9,66,25,38$. An address table sort gives $T=5,2,7,8,4,1,6,3$. For $i=1$, put $t=H$ aside. Then $R_1\leftarrow R_5=A$, $R_5\leftarrow R_4=D$, $R_4\leftarrow R_8=F$, $R_8\leftarrow R_3=E$, $R_3\leftarrow R_7=C$, $R_7\leftarrow R_6=G$, and $T_6=1=i$ stops the loop. Then $R_6\leftarrow t=H$. The array is $A,B,C,F,D,H,G,E$, with keys $9,12,25,38,40,53,66,71$. Place $2$ has $T_2=2$ and is skipped, and every later $T_i$ equals $i$. This permutation has one long cycle $1,5,4,8,3,7,6$ and one fixed point, which makes the run a good picture of the whole method.

The invariant is that when the outer loop reaches $i$, each place $j<i$ has $T_j=j$ and holds its final record, and the table restricted to the places not yet finished is still a permutation of them. The inner loop walks the cycle through $i$. At each step the record that belongs in place $j$ is read from place $T_j$, whose own content has been saved before, or is saved in $t$ at the start. The cycle closes when $T_j=i$, and then the saved record $t$ is the one that belongs in place $j$. So every place of the cycle is final when the loop ends. The inner loop stops because each round finishes one place.

A cycle of length $m\ge2$ makes $m+1$ moves of records, $m-1$ in the loop and two with $t$, and a fixed point makes none. So the total is $N-f+c$ moves, where $f$ is the number of fixed points of $T$ and $c$ the number of cycles of length at least two. In the run, $f=1$ and $c=1$, which gives $8-1+1=8$ moves, as counted. Since each cycle has length at least two, $m+1\le 3m/2$, and the total is at most $\lfloor3N/2\rfloor$.

### The exercises

The first five exercises are about comparison counting, and they are a good test of the invariant: Exercises 1 and 3 change the loops or the test and ask what survives, and Exercise 2 is about equal keys, where the stable rank decides. Exercises 6 to 9 do the same for distribution counting, from a hand run on 16 records in Exercise 6 to a program in Exercise 9, and Exercise 13 asks for the sort in place. Exercises 10 to 12 concern the rearrangement of records after a table sort or a list sort; Exercise 10 is the algorithm above, Exercise 11 asks for a program and its analysis, and Exercise 12 does the same job from a chain of links.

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

Nothing in this section is stated in Lean yet. The Lean files begin with Section 5.2.1, where each sort is a function on lists with a theorem that its result is a sorted permutation of the input. The same pair of facts is what a statement of the stable rank would need: that the ranks form a permutation, and that placing the records by rank gives a sorted list. Mathlib has the pair for its own insertion sort, as the permutation and sortedness lemmas for `List.insertionSort`, but it has nothing about ranks or about counting.

### Notes and history

The costs here are counts of operations in pseudocode, not times of MIX programs, so a frequency in this section is a number of executions of a step and the reader who wants running times in units of the machine must go to the book. The five classes of method named above organise the rest of Chapter 5. Counting by comparison is rarely the best method for a general file, but distribution counting is the basic pass of the radix methods of Section 5.2.5, where it is repeated once for each digit.
