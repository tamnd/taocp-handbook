---
title: Keysorting and the togetherness rating
follows: "5.4.9"
nodes: [5.4.9-alg-keysort, 5.4.9-def-togetherness, 5.4.9-lem-entropy, 5.4.9-thm-floyd]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.4.7, C5.5.4.8, C5.5.4.9]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Keysorting and the togetherness rating

### Overview

A file of long records with short keys can be sorted in two stages. First sort a small file that holds only the keys, then use the result to move each long record once to its place. This part gives the method, runs it on eight keys, and asks how few block reads the second stage can need. The answer is a lower bound of Floyd, proved from a counting function on the elevator model of Section 5.4.8. The bound says that the rearrangement of records on a disk is not free, even when the whole order is known in advance.

The part has four results. Algorithm C5.5.4.9.20 is the keysort. Definition C5.5.4.9.17 fixes the model and the togetherness rating. Lemma C5.5.4.9.18 gives the two properties of the function $F$ that the proof needs. Theorem C5.5.4.9.19 is the bound on the number of stops.

### The ideas

**Sort the keys, not the records.** A key with a serial number is a short record. Sorting it costs little, and the result tells where each long record must go.

**The result is a permutation.** After the key sort, the file of long records has keys that are the numbers $1,\ldots,N$ in some order. Such keys are uniform, so a distribution sort works well on them.

**Rearrangement still costs.** Knowing the final place of each record does not make the move cheap. A block can hold records for many different blocks, and one read cannot bring them all together.

**Count the togetherness.** Records with the same destination block are together if they sit in the same place. A stop of the elevator can add to the togetherness only a bounded amount. The final state has the most togetherness, so there must be many stops.

### Definitions, results and proofs

**Definition C5.5.4.9.17 (the elevator model for rearrangement and the togetherness rating, after Floyd).** There are $n$ floors, and each floor holds $b$ people. An elevator holds $m$ people and is empty at the start. Each person has a destination floor in $1,\ldots,n$, and each floor is the destination of exactly $b$ people. A place is a floor or the elevator. A stop is at one floor. At a stop, the people of that floor and of the elevator are put again in the $b+m$ seats of the two places in any way, with at most $b$ on the floor and at most $m$ in the elevator. The aim is to bring every person to the destination floor with the elevator empty. For a configuration let $s_{pj}$ be the number of people in place $p$ with destination $j$. The togetherness rating is $t=\sum_{p}\sum_{j=1}^{n}F(s_{pj})$, where $F(0)=F(1)=0$ and, for $k\ge2$, $F(k)$ is the least sum of the depths of the leaves over all binary trees that have $k$ leaves, the least external path length.

Node: 5.4.9-def-togetherness · Lean: not yet stated

*Example 1.* $n=3$, $b=2$, $m=2$. The floors hold the destinations $\{2,3\}$, $\{3,1\}$, $\{1,2\}$. Every $s_{pj}$ is $0$ or $1$, so $t=0$. In the final state each floor holds two people with its own number, so $t=3F(2)=6$.

*Example 2.* After the first stop at floor 1 of Example 1 the elevator holds the destinations $2,3$ and the floors hold $\emptyset$, $\{3,1\}$, $\{1,2\}$, and $t=0$. After one more stop at floor 2 that leaves $\{1,2\}$ on floor 2 and takes both $3$ into the elevator, the elevator holds $3,3$ and $t=F(2)=2$.

**Lemma C5.5.4.9.18 (the function $F$; (a) and (c) are Eqs. 5.4.9-(25) and (27), (b) is added by the handbook).** (a) For $n\ge1$ and $q=\lceil\lg n\rceil$, $F(n)=nq-2^q+n$. (b) $F(a)+F(c)\le F(a+c)$ for all $a,c\ge0$. (c) $F(a+c)\le F(a)+F(c)+a+c$ for all $a,c\ge0$.

Node: 5.4.9-lem-entropy · Lean: not yet stated

*Plan.* Find the best tree for (a). For (b) cut a best tree into two. For (c) put two best trees under a new root.

*Proof.* (a) Take a binary tree with $n\ge2$ leaves in which every internal node has two children. Let a leaf $u$ have the least depth $x$, and let a leaf $v$ have depth $y\ge x+2$. The sibling $w$ of $v$ has depth $y-1>x$, and the leaf $u$ is not under $w$, because $w$ has depth $y-1>x$ and every leaf under $w$ has depth at least $y-1$. Remove $v$ and its parent, and put $w$ in the place of the parent. The leaves under $w$ go up by one level. Then replace $u$ by a new internal node with the two children $u$ and $v$. Now $v$ has depth $x+1$ and $u$ has depth $x+1$. The sum of the depths changes by $-(y-x-1)$ for $v$, $+1$ for $u$, and at most $-1$ for the leaves under $w$. The total is at most $-(y-x-1)\le-1$. So a tree of least external path length has all leaves on two adjacent levels. Put $q=\lceil\lg n\rceil$. The Kraft equality $\sum2^{-\text{depth}}=1$ of a full binary tree, with leaves on the levels $q-1$ and $q$ only, gives $2^q-n$ leaves on level $q-1$ and $2n-2^q$ on level $q$ (all leaves on level $q$ when $n=2^q$). The sum of depths is $(q-1)(2^q-n)+q(2n-2^q)=nq-2^q+n$. For $n=1$ the formula gives $0-1+1=0$.

(b) If $a=0$ or $c=0$ the claim is $F(n)\le F(n)$. Let $a,c\ge1$. Take a binary tree with $a+c$ leaves and external path length $F(a+c)$. Colour $a$ of the leaves red and the other $c$ leaves blue. Delete the blue leaves, delete each internal node that then has no leaf under it, and contract each internal node that has one child. The red leaves are the leaves of a binary tree with $a$ leaves, and no depth has increased. So the red depths in the original tree sum to at least the external path length of this tree, which is at least $F(a)$. In the same way the blue depths sum to at least $F(c)$. The two sums add to $F(a+c)$.

(c) If $a=0$ or $c=0$ the claim is $F(n)\le F(n)+n$. Otherwise join a best tree for $a$ leaves and a best tree for $c$ leaves under a new root. Every leaf is one level deeper, so the tree has $a+c$ leaves and external path length $F(a)+F(c)+a+c$ (a single leaf is a tree with $F(1)=0$). The least external path length for $a+c$ leaves is at most this. $\square$

*Example 1.* $F(5)$: $q=3$, so $F(5)=15-8+5=12$. A tree with $3$ leaves on level $2$ and $2$ on level $3$ gives $6+6=12$.

*Example 2.* Part (c) with $a=3$, $c=2$: $F(5)=12\le F(3)+F(2)+5=5+2+5=12$, and the equality holds. Part (b) with the same numbers: $F(3)+F(2)=7\le12$.

**Theorem C5.5.4.9.19 (Floyd's bound on the number of stops).** Let $t$ be the togetherness rating of the start configuration of the model of Definition C5.5.4.9.17. Every schedule that brings all people to their destinations makes at least $\lceil(nF(b)-t)/(b+m)\rceil$ stops.

Node: 5.4.9-thm-floyd · Lean: not yet stated

*Plan.* Show that the rating rises by at most $b+m$ at a stop, and that the final rating is $nF(b)$.

*Proof.* At a stop only two places change, the floor $x$ and the elevator $y$. Let $a_j$ and $e_j$ be the numbers of people with destination $j$ in these two places before the stop, and $a'_j$ and $e'_j$ after. People are only exchanged between the two places, so $a'_j+e'_j=a_j+e_j=z_j$. The change of the rating is $\sum_j\bigl(F(a'_j)+F(e'_j)-F(a_j)-F(e_j)\bigr)$. By Lemma C5.5.4.9.18(b), $F(a'_j)+F(e'_j)\le F(z_j)$. By part (c), $F(z_j)\le F(a_j)+F(e_j)+z_j$. So the change is at most $\sum_jz_j$, which is the number of people in the two places, at most $b+m$. At the end each floor $j$ holds $b$ people with destination $j$ and the elevator is empty, so the rating is $nF(b)$. The rating rises from $t$ to $nF(b)$ in steps of at most $b+m$, so the number of stops is at least $(nF(b)-t)/(b+m)$, and it is an integer. $\square$

*Example 1.* The building of Definition C5.5.4.9.17, Example 1: $nF(b)=6$, $t=0$, $b+m=4$. The bound is $\lceil6/4\rceil=2$ stops. The least number of stops, found by a breadth-first search over all configurations, is $5$ (Table 2).

*Example 2.* $n=5$, $b=4$, $m=2$, and each floor holds four people with four different destinations, so all $s_{pj}\le1$. Then $t=0$ and $F(4)=8$, so the bound is $\lceil40/6\rceil=7$ stops.

*Why records are like people.* Let a disk hold $n$ blocks of $b$ records. Floor $i$ is block $i$, a person is a record, and the destination is the block where the record must end. The elevator is the memory with room for $m$ records. A read followed by a write of the same block is one stop. If no block holds two records for the same block, then $t=0$ and Theorem C5.5.4.9.19 gives at least $nF(b)/(b+m)$ stops, which is about $nb\lg b/(b+m)$ for large $b$. For $m$ large against $b$, $b+m$ is about $m$, and this is about $N\lg b/m$ block operations with $N=nb$ records. The bound is more than $n$, the number of stops of one pass over the blocks, exactly when $F(b)>b+m$, that is, when $m<F(b)-b$. So a rearrangement needs more than one pass unless the memory holds about $b\lg b$ records.

### Algorithms and programs

**Algorithm C5.5.4.9.20 (keysort by two small sorts and one distribution).** Input: a file of $N$ long records $R_1,\ldots,R_N$ with keys $K_1,\ldots,K_N$. Output: the records in the order of the keys, ties in the original order.

Node: 5.4.9-alg-keysort · Lean: not yet stated

*The idea.* Sort the pairs $(K_j,j)$ to get the permutation $p$, so that the record in place $k$ of the output is $R_{p_k}$. Turn $p$ into the inverse permutation $q$, so that the record $R_j$ gets the number $q_j$ of its place. Then sort the long records by the number $q_j$ with a distribution sort. The numbers are $1,\ldots,N$, each once.

*The steps.*

```text
procedure KeySort(R[1..N], K[1..N]):
    pairs <- [(K[j], j) for j in 1..N]
    stable-sort pairs by the first component
    p[k] <- the second component of pairs[k], for k in 1..N
    edited <- [(p[k], k) for k in 1..N]
    sort edited by the first component
    q[j] <- the second component of edited[j], for j in 1..N
    for j in 1..N: attach q[j] to R[j]
    distribution-sort R by q (radix sort on the digits of q)
    return R
```

*A worked run.* $N=8$ and the keys $K_1,\ldots,K_8=41,17,90,17,63,05,72,30$.

- Key file: $(41,1)(17,2)(90,3)(17,4)(63,5)(05,6)(72,7)(30,8)$.
- Stable sort: $(05,6)(17,2)(17,4)(30,8)(41,1)(63,5)(72,7)(90,3)$, so $p=(6,2,4,8,1,5,7,3)$.
- Edited: $(6,1)(2,2)(4,3)(8,4)(1,5)(5,6)(7,7)(3,8)$. Sorted by the first component: $(1,5)(2,2)(3,8)(4,3)(5,6)(6,1)(7,7)(8,4)$, so $q=(5,2,8,3,6,1,7,4)$.
- Attach: $R_1$ gets $5$, $R_2$ gets $2$, $R_3$ gets $8$, $R_4$ gets $3$, $R_5$ gets $6$, $R_6$ gets $1$, $R_7$ gets $7$, $R_8$ gets $4$.
- Distribution sort on $q$: the output is $R_6,R_2,R_4,R_8,R_1,R_5,R_7,R_3$, with the keys $05,17,17,30,41,63,72,90$.

*Correctness.* Invariant: $q_{p_k}=k$ for all $k$, that is, $p$ and $q$ are inverse permutations. The edited pairs are $(p_k,k)$, and sorting them by the first component puts the pair with first component $j$ at place $j$, with second component $k$ such that $p_k=j$. So $q_j=k$ where $p_k=j$. The stable sort puts $R_{p_k}$ at place $k$ in the order of the keys, with equal keys in the original order. The record $R_j$ gets the number $q_j$, and $q_j=k$ is the place of $R_j$ in the output. The final sort puts each record in its place. In the run, $q_{p_1}=q_6=1$, $q_{p_2}=q_2=2$, and so on to $q_{p_8}=q_3=8$.

*Cost.* The two sorts in the first stage handle only short records, so they run at the speed of a sort of keys. The long records are read and written once to attach $q$ and then once for each pass of the distribution sort. A radix $R$ and $N$ distinct numbers need $\lceil\log_RN\rceil$ passes; for $N=8$ and $R=2$ that is $3$ passes. The numbers $q_j$ are uniform, so no bin is much larger than the others. A merge sort of the long records would use about $\lceil\log_PN\rceil$ passes for the order $P$ merge, with comparisons, so the gain is in the comparisons and not always in the number of passes. By Theorem C5.5.4.9.19 the second stage can not be done with a small number of block operations when blocks hold many records and memory is small.

### Tables

#### Table 1: the function $F$

The values $F(n)=nq-2^q+n$ with $q=\lceil\lg n\rceil$, computed by python3 for $n=0,\ldots,16$, with $F(0)=F(1)=0$.

| $n$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $F(n)$ | 0 | 0 | 2 | 5 | 8 | 12 | 16 | 20 | 24 | 29 | 34 | 39 | 44 | 49 | 54 | 59 | 64 |

#### Table 2: the bound against the true least number of stops

A python3 program searched all configurations of the model of Definition C5.5.4.9.17 for $n$ floors, $b$ people per floor and an elevator of $m$ seats, by a breadth-first search from the final configuration. The moves are reversible, so the search gives the least number of stops from every start configuration. A start configuration is a choice of the multiset of destinations on each floor, with the elevator empty. The bound is $\max(0,\lceil(nF(b)-t)/(b+m)\rceil)$. The column "configurations" counts the start configurations. The last two columns give the largest bound and the largest least number of stops over all start configurations. In every case the bound was never larger than the true minimum, and it was equal only for the finished configuration.

| $n$ | $b$ | $m$ | configurations | largest bound | largest least stops |
|---|---|---|---|---|---|
| 3 | 2 | 1 | 21 | 2 | 7 |
| 3 | 2 | 2 | 21 | 2 | 5 |
| 3 | 2 | 3 | 21 | 2 | 5 |
| 4 | 2 | 1 | 282 | 3 | 10 |
| 4 | 2 | 2 | 282 | 2 | 7 |
| 3 | 3 | 1 | 55 | 4 | 10 |
| 3 | 3 | 2 | 55 | 3 | 7 |

#### Table 3: a shortest schedule for the building of Example 1 of Definition C5.5.4.9.17

The start is the floors $\{2,3\}$, $\{3,1\}$, $\{1,2\}$. A line gives the contents after the stop, as floor 1, floor 2, floor 3 and the elevator, and the rating. The rating rises by at most $b+m=4$ at each stop, and it ends at $nF(b)=6$.

| Stop | Floor | Floor 1 | Floor 2 | Floor 3 | Elevator | Rating $t$ |
|---|---|---|---|---|---|---|
| 0 | | 2,3 | 1,3 | 1,2 | | 0 |
| 1 | 1 | | 1,3 | 1,2 | 2,3 | 0 |
| 2 | 2 | | 1,2 | 1,2 | 3,3 | 2 |
| 3 | 3 | | 1,2 | 3,3 | 1,2 | 2 |
| 4 | 2 | | 2,2 | 3,3 | 1,1 | 6 |
| 5 | 1 | 1,1 | 2,2 | 3,3 | | 6 |

### The exercises

The table lists the 31 exercises of Section 5.4.9 in order. The ratings and markers come from the map. The Topic column gives the subject in one phrase. X3 has no solution of this section yet. The exercises 15 to 20 are on the topics of this file, and the other exercises are on the topics of the earlier files of this chapter.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.4.9-1 | 22 | M | Least average latency for a partial track | not yet stated | not yet in X3 |
| 5.4.9-2 | 30 | M | Arm motion when files are laid out across the cylinders | not yet stated | not yet in X3 |
| 5.4.9-3 | 15 | M | The cost recurrences when memory limits the order of a merge | not yet stated | not yet in X3 |
| 5.4.9-4 | 21 | ▶ M | Equal input buffers with the output buffer chosen for the fewest seeks | not yet stated | not yet in X3 |
| 5.4.9-5 | 20 | M | Merge patterns for two disks that overlap reading and writing | not yet stated | not yet in X3 |
| 5.4.9-6 | 22 | ▶ | The best tree for 23 runs under the two-disk rule | not yet stated | not yet in X3 |
| 5.4.9-7 | 24 | ▶ M | The best merge pattern for runs of unequal length | not yet stated | not yet in X3 |
| 5.4.9-8 | 49 |  | A polynomial-time algorithm for the weighted trees | not yet stated | not yet in X3 |
| 5.4.9-9 | 39 | HM | The growth of the minimum cost $A_1(n)$ | not yet stated | not yet in X3 |
| 5.4.9-10 | 44 | HM | When the minimum cost splits off a top level of $m$-way merging | not yet stated | not yet in X3 |
| 5.4.9-11 | 29 | M | The inequality $f_m(n)+mn\ge f(n)$ and its cases of equality | not yet stated | not yet in X3 |
| 5.4.9-12 | 25 |  | A tree of least degree path length with all leaves on one level | not yet stated | not yet in X3 |
| 5.4.9-13 | 24 | M | For small $n$ the single $n$-way merge is the unique best pattern | not yet stated | not yet in X3 |
| 5.4.9-14 | 40 |  | Seek time of a whole merge pattern with square-root buffers | not yet stated | not yet in X3 |
| 5.4.9-15 | 22 | M | A sharper stop bound when the elevator starts empty | not yet stated | not yet in X3 |
| 5.4.9-16 | 23 |  | A schedule with at most 12 stops for a given building | not yet stated | not yet in X3 |
| 5.4.9-17 | 25 | ▶ HM | A stop bound by counting the configurations after $s$ stops | not yet stated | not yet in X3 |
| 5.4.9-18 | 26 | HM | The average number of stops against that bound | not yet stated | not yet in X3 |
| 5.4.9-19 | 25 | ▶ | Keysorting with replacement selection so that one run results | not yet stated | not yet in X3 |
| 5.4.9-20 | 25 | ▶ | Virtual memory against a hand-made external sort | not yet stated | not yet in X3 |
| 5.4.9-21 | 15 | ▶ M | Blocks of a striped file on each disk | not yet stated | not yet in X3 |
| 5.4.9-22 | 22 |  | Where to store the keys of two files merged by the Gilbreath principle | not yet stated | not yet in X3 |
| 5.4.9-23 | 20 | ▶ | Input buffer space for two-way merging with striping | not yet stated | not yet in X3 |
| 5.4.9-24 | 36 | M | Reading rounds of a chronological order with random offsets | not yet stated | not yet in X3 |
| 5.4.9-25 | 23 |  | Randomized striping redone with $Q=3$ | not yet stated | not yet in X3 |
| 5.4.9-26 | 26 |  | Output buffers that stop all pauses of a merge | not yet stated | not yet in X3 |
| 5.4.9-27 | 27 | HM | The cyclic occupancy problem | not yet stated | not yet in X3 |
| 5.4.9-28 | 47 | HM | Whether joining two throws of balls cannot raise the expectation | not yet stated | not yet in X3 |
| 5.4.9-29 | 30 | ▶ M | An upper bound for the average time of randomized striping | not yet stated | not yet in X3 |
| 5.4.9-30 | 30 | HM | The bound function at $m=sd\log d$ | not yet stated | not yet in X3 |
| 5.4.9-31 | 48 | HM | The true average behaviour of randomized striping | not yet stated | not yet in X3 |

### Lean

A search of the `TAOCP` folder of the Lean project for keysort and elevator finds no file on this topic. For Lemma C5.5.4.9.18(a), `Nat.clog` is the natural-number ceiling logarithm of Mathlib, and it can express $q=\lceil\lg n\rceil$. The function $F$, the elevator model and Theorem C5.5.4.9.19 are not in Lean yet.

### Notes and history

The keysort has been used in many forms for files with long records. The lower bound for the rearrangement of records on a disk is due to R. W. Floyd, and it appears in the book Complexity of Computer Computations (1972). His stronger counting bound is the subject of Exercise 5.4.9-17. The model of this part is the model of Section 5.4.8, with the number of stops in place of the distance moved by the elevator.
