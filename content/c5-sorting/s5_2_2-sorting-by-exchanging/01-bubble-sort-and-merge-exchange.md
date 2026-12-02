---
title: Bubble sort and merge exchange
follows: "5.2.2"
nodes: [5.2.2-def-exchange-sort, 5.2.2-alg-bubble, 5.2.2-thm-bubble-passes, 5.2.2-thm-bubble-comparisons, 5.2.2-lem-zero-one, 5.2.2-alg-merge-exchange, 5.2.2-thm-merge-exchange]
sources: [Knu98]
reads_with: []
requires: [P3, C5.5.1, C5.5.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Bubble sort and merge exchange

### Overview

An exchange sort compares two records and swaps them when they are out of order. Bubble sort compares neighbours, so one swap removes exactly one inversion, and the number of swaps is the number of inversions of the input. The method is simple and slow: it needs about $n^2/2$ comparisons on average. Its passes are easy to follow with the inversion table of Section 5.1.1, and the table gives the exact distribution of the number of passes.

Batcher's merge exchange compares records at larger distances, in a fixed pattern that does not depend on the data, and it uses $O(N(\lg N)^2)$ comparisons. The pattern is a network, and the same pattern can be run on parallel hardware.

### The ideas

In one pass of bubble sort the running maximum is carried to the right by successive swaps, so after the pass the largest record is in place, and after $r$ passes the $r$ largest are. That alone bounds the passes by $n$, but it does not say how many a given file needs. The inversion table does. For each value $v$, let $b_v$ be the number of larger entries to the left of $v$. One pass lowers every nonzero $b_v$ by exactly one and leaves each zero at zero, so the number of passes is one more than the largest $b_v$, the last pass being the one that finds nothing to swap.

The same table measures the comparisons. A pass need not look at the part of the file behind the last swap of the previous pass, since that part is sorted. The position of this last swap is called BOUND, and it too can be read off the inversion table, so the cost of bubble sort becomes a question about random inversion tables.

Batcher's method works differently: it is a list of compare-exchange operations on fixed pairs of positions, chosen before the data is seen. For such a list there is a strong shortcut in proofs. To show that it sorts all inputs, it is enough to show that it sorts all inputs of zeros and ones.

### Definitions, results and proofs

The first definition names the operation that both methods are built from.

**Definition C5.5.2.2.1 (exchange sort, TAOCP Section 5.2.2).** An exchange sort of $K_1,\ldots,K_N$ is a method that works by operations of the form: if $K_i>K_j$ for some $i<j$, swap the records $R_i$ and $R_j$. The operation on positions $i<j$ is a compare-exchange $[i:j]$.

Node: 5.2.2-def-exchange-sort · Lean: not yet stated

An exchange of two records that are out of order removes at least one inversion, and the exchange of neighbours removes exactly one. So a sort that swaps neighbours only makes at least as many swaps as the input has inversions. A swap at a distance can also create inversions. Take $2,3,1$. The compare-exchange $[1:3]$ gives $1,3,2$: it removes both inversions $(2,1)$ and $(3,1)$ and creates the inversion $(3,2)$, so the total falls from $2$ to $1$. The compare-exchange $[1:2]$ on $2,3,1$ does nothing, since $2<3$.

The analysis of bubble sort rests on one fact about a single pass, stated through the inversion table.

**Theorem C5.5.2.2.2 (one pass lowers the inversion table, TAOCP Section 5.2.2).** Let $b_v$ be the number of entries larger than $v$ and to the left of $v$ in a permutation. One pass of bubble sort, which compares $a_j$ with $a_{j+1}$ for $j=1,2,\ldots$ and swaps when $a_j>a_{j+1}$, changes the table so that each $b_v>0$ becomes $b_v-1$, and each $b_v=0$ stays $0$. The number of swaps in the pass is the number of $v$ with $b_v>0$.

Node: 5.2.2-thm-bubble-passes · Lean: `TAOCP.S5_2_2.invCount_pass`

This theorem turns the passes into a simple operation on the table, and the rest of the analysis follows from it. The permutation $3,1,2$ has the table $b_1=1$, $b_2=1$, $b_3=0$. One pass swaps $3$ with $1$ and then $3$ with $2$, giving $1,2,3$ with the table $0,0,0$. The permutation $2,3,1$ has $b_1=2$, $b_2=0$, $b_3=0$. One pass gives $2,1,3$, by the swap of $3$ with $1$, and the table becomes $b_1=1,b_2=0,b_3=0$.

*Proof.* The idea is to follow the carried entry. When the pass compares positions $j$ and $j+1$, the entry at position $j$ is the largest of the original first $j$ entries, since a smaller carried entry loses every comparison on the left. A pair $(x,v)$ with $x>v$ changes its order only if the two are compared and swapped. Take a value $v$. The pass compares $v$ once on its left side, when the carried entry $m$ reaches it, and $m$ is the largest entry to the left of $v$. If $b_v>0$, then $m>v$, the two are swapped, and $v$ is never compared again in this pass. The pair $(m,v)$ is removed, and no other pair $(x,v)$ with $x>v$ changes, since $v$ takes part in no other swap. So $b_v$ drops by one. If $b_v=0$, then $m<v$, and $v$ becomes the carried entry. It swaps only with smaller entries on its right, and no pair $(x,v)$ with $x>v$ is created, so $b_v$ stays $0$. The swaps of the pass are the swaps with a carried entry above $v$ for each $v$ with $b_v>0$. $\square$

With this, the three costs of the sort, passes, exchanges and comparisons, can be read off the table.

**Theorem C5.5.2.2.3 (passes, exchanges and comparisons of bubble sort, TAOCP Section 5.2.2).** Run bubble sort with BOUND as in the algorithm below, on a permutation of $n$ distinct keys with inversion table $b$. (a) The number of passes is $A=1+\max_vb_v$, and $P(A\le k)=k^{n-k}k!/n!$ for $1\le k\le n$. (b) The number of exchanges is $B=\sum_vb_v$, with mean $n(n-1)/4$. (c) After $r\ge1$ passes, BOUND is $\max\{b_v+v:b_v\ge r\}-r$, or $0$ if no $b_v\ge r$, and the number of comparisons is $C=(n-1)+\sum_{r\ge1}\max(\mathrm{BOUND}_r-1,0)$.

Node: 5.2.2-thm-bubble-comparisons · Lean: `TAOCP.S5_2_2.totalSwaps_eq_invCount`, `TAOCP.S5_2_2.passes_le`

Parts (a) and (b) follow from the previous theorem, and the distribution of $A$ is a count of tables. Part (c) is the statement of exercise 5.2.2-5, and its proof is not repeated here.

*Proof.* Parts (a) and (b) come first. By the previous theorem, after $r$ passes the table is $\max(b_v-r,0)$. The file is sorted when this is all zero, which is after $\max b_v$ passes, and the algorithm needs one more pass to find that no swap is made. So $A=1+\max b_v$. Each swap removes one inversion, and the total number of swaps is the number of inversions $\sum b_v$. For $A\le k$ the condition is $b_v\le k-1$ for all $v$, together with $b_v\le n-v$. The entry $b_v$ has $\min(k,n-v+1)$ choices. For $v\le n-k+1$ this is $k$ and there are $n-k+1$ such $v$. For $v>n-k+1$ the choices are $n-v+1=k-1,k-2,\ldots,1$. So the number of tables is $k^{n-k+1}(k-1)!=k^{n-k}k!$, and each table is one of the $n!$ equally likely permutations by Section 5.1.1. $\square$

The mean of $C$ follows from part (c). Indeed, $\mathrm{BOUND}_r\le m$ exactly when $b_v\le\max(r-1,m+r-v)$ for every $v$ (and $b_v\le n-v$). The entries are independent and uniform on $0..n-v$, so $$P(\mathrm{BOUND}_r\le m)=\prod_{v=1}^n\frac{\min(n-v,\max(r-1,m+r-v))+1}{n-v+1}.$$ Then $E[C]=(n-1)+\sum_{r\ge1}\sum_{m\ge1}\bigl(1-P(\mathrm{BOUND}_r\le m)\bigr)$ and $E[A]=1+\sum_{r\ge1}(1-P(\mathrm{BOUND}_r\le0))$. These sums are finite, and the exact values for $n\le8$ are in the table.

| $n$ | $E[A]$ | $E[C]$ | $E[B]=n(n-1)/4$ |
|---|---|---|---|
| 2 | 3/2 | 1 | 1/2 |
| 3 | 13/6 | 8/3 | 3/2 |
| 4 | 23/8 | 31/6 | 3 |
| 5 | 433/120 | 128/15 | 5 |
| 6 | 349/80 | 1151/90 | 15/2 |
| 7 | 25873/5040 | 11309/630 | 21/2 |
| 8 | 79543/13440 | 17303/720 | 14 |

For larger $n$ the same sums give the next table. The column $n+1-\sqrt{\pi n/2}$ is the leading part of $E[A]$, and the last column is $E[C]/(n^2/2)$.

| $n$ | $E[A]$ | $n+1-\sqrt{\pi n/2}$ | $E[C]$ | $E[C]/(n^2/2)$ |
|---|---|---|---|---|
| 10 | 7.521 | 7.037 | 39.0 | 0.7798 |
| 20 | 15.933 | 15.395 | 171.0 | 0.8549 |
| 50 | 42.723 | 42.138 | 1152.9 | 0.9223 |
| 100 | 89.076 | 88.467 | 4768.2 | 0.9536 |

The difference of the two columns for $E[A]$ is $0.48,0.54,0.59,0.61$, and it tends to $\frac23$. Summation by parts on the distribution of part (a) gives $E[A]=n+1-P(n)$ with $P(n)=\sum_{k=1}^nk^{n-k}k!/n!$, as in eq. 5.2.2-(7). Eq. 1.2.11.3-(24) gives $P(n)=\sqrt{\pi n/2}-\frac23+O(n^{-1/2})$, so $E[A]=n-\sqrt{\pi n/2}+\frac53+O(n^{-1/2})$. For the comparisons, eq. 5.2.2-(9) gives the closed form $E[C]=\binom{n+1}2-\frac1{n!}\sum_{0\le r<s\le n}s!\,r^{n-s}$, which agrees with the table, and the asymptotic value of the last sum (eq. 5.2.2-(37), exercise 5.2.2-44) gives $E[C]=\frac12\bigl(n^2-n\ln n-(\gamma+\ln2-1)n\bigr)+O(\sqrt n)$. The term $n\ln n$ is why the ratio for $E[C]$ tends to $1$ slowly.

Merge exchange is a different kind of method, and to prove it correct one needs a tool for fixed lists of compare-exchanges.

**Lemma C5.5.2.2.4 (the zero-one principle, TAOCP Section 5.3.4, used here).** If a fixed list of compare-exchange operations sorts every input of zeros and ones, then it sorts every input of numbers.

Node: 5.2.2-lem-zero-one · Lean: not yet stated

The lemma reduces a check over $N!$ inputs to a check over $2^N$ inputs, and a proof by hand to a statement about sets. The list $[1:2]$ sorts the zero-one inputs of length $2$: $01\to01$, $10\to01$, $00$, $11$, and so it sorts every pair of numbers. On three records the same list does not sort the zero-one input $1\,0\,0$, which it turns into $0\,1\,0$, and it does not sort $3,2,1$ either.

*Proof.* The idea is to turn a failing input of numbers into a failing input of zeros and ones by a monotone map. Let $f$ be a nondecreasing map of numbers. A compare-exchange commutes with $f$: $f(\min(x,y))=\min(f(x),f(y))$ and the same for the maximum. So the list applied to $f(a_1),\ldots,f(a_N)$ gives $f$ applied to its result on $a_1,\ldots,a_N$. Suppose the list fails on some input $a$, so that the output has $c_i>c_{i+1}$ at some $i$. Let $f(x)=1$ if $x\ge c_i$ and $0$ otherwise. Then the output on the zero-one input $f(a)$ is $f(c)$ with $f(c_i)=1$ and $f(c_{i+1})=0$, which is not sorted. $\square$

**Theorem C5.5.2.2.5 (merge exchange sorts, TAOCP Section 5.2.2).** The list of compare-exchanges produced by the algorithm below sorts every file of $N$ records. It makes the same comparisons on every input, and the number $c(N)$ of comparisons satisfies $c(2^t)=(t^2-t+4)2^{t-2}-1$ for $t\ge1$ and $c(N)<\frac12N(t^2-t+4)$ for $t=\lceil\lg N\rceil$, so $c(N)=O(N(\lg N)^2)$.

Node: 5.2.2-thm-merge-exchange · Lean: not yet stated

The proof of correctness is long, and only its plan is given here. The rounds for $p\ge2$ compare only positions at an even distance, so they act on the records at even positions and on those at odd positions separately, and the proof reduces to the round for $p=1$ on a $2$-ordered file. Section 5.2.2 draws a $2$-ordered file as a lattice path, as in Section 5.2.1. The phases of the round for $p=1$ fold the path about the diagonal and then about lines below it, and the last fold leaves the path of the sorted file. Exercise 5.2.2-10 proves the folding steps. Section 5.3.4 proves correctness in another way, through Batcher's merging networks and the zero-one principle. By the lemma, for one given $N$ a direct test needs only the $2^N$ inputs of zeros and ones, $256$ in place of $8!=40320$ for $N=8$.

*Proof.* The count is proved in full, as a direct sum over the rounds. Let $N=2^t$ and take the round for $p=2^k$, $0\le k<t$. Its first phase compares $i$ with $i+p$ for the $i<N-p$ whose bit $k$ is $0$, and there are $N/2$ of them. Its later phases have $r=p$ and $d=q-p$ for $q=2^{t-1},2^{t-2},\ldots,2p$. Since $N-q$ is a multiple of $2p$, the positions $i<N-q+p$ whose bit $k$ is $1$ number $(N-q)/2$. So the round makes $$\frac N2+\sum_{j=k+1}^{t-1}\frac{N-2^j}2=\frac{(t-1-k)N}2+2^k$$ comparisons, and the sum over $k=0,\ldots,t-1$ is $\frac N2\binom t2+2^t-1=(t^2-t+4)2^{t-2}-1$. This closed form is the subject of exercise 5.2.2-14. For $2^{t-1}<N\le2^t$ the algorithm has the same $t$ and the same phases as for $2^t$, and each phase uses only the positions $i<N-d$, which are among those for $2^t$. So $c(N)\le c(2^t)<\frac14\cdot2^t(t^2-t+4)<\frac12N(t^2-t+4)$. $\square$

For $N=8$ the algorithm makes $19$ comparisons, and the formula gives $(9-3+4)\cdot2-1=19$. For $N=2$ it makes $1$ comparison, and $(1-1+4)/2-1=1$. The counts $c(N)$ for $N=2,\ldots,16$ are $1,3,5,9,12,16,19,26,31,37,41,48,53,59,63$, and $c(32)=191$. The formula $(t^2-t+4)2^{t-2}-1$ gives $1,5,19,63,191$ for $t=1,\ldots,5$, as found. The least possible number of comparisons for $N=8$ is $\lceil\lg8!\rceil=16$, and the method uses $19$.

### Algorithms and programs

Bubble sort comes first, since the theorems above are about it.

**Algorithm C5.5.2.2.6 (bubble sort with a bound, TAOCP Section 5.2.2).** Input: records $R_1,\ldots,R_n$. Output: the records in order. The sort is stable, since it swaps only when $K_j>K_{j+1}$.

Node: 5.2.2-alg-bubble · Lean: `TAOCP.S5_2_2.bubbleSort`, `TAOCP.S5_2_2.bubbleSort_sorted`, `TAOCP.S5_2_2.bubbleSort_perm`, `TAOCP.S5_2_2.bubbleSort_stable`

Sweep from left to right and swap each pair out of order. Remember the place $t$ of the last swap, since everything behind it is final.

```text
bound <- n
repeat:
    t <- 0
    for j <- 1 to bound - 1:
        if K[j] > K[j + 1]:
            swap R[j] and R[j + 1];  t <- j
    bound <- t
until t = 0
```

Take $44,21,63,18,52,30,9$. The table shows the file, the work and the new bound after each pass.

| pass | file after the pass | comparisons | exchanges | new bound |
|---|---|---|---|---|
| 1 | 21 44 18 52 30 9 63 | 6 | 5 | 6 |
| 2 | 21 18 44 30 9 52 63 | 5 | 3 | 5 |
| 3 | 18 21 30 9 44 52 63 | 4 | 3 | 4 |
| 4 | 18 21 9 30 44 52 63 | 3 | 1 | 3 |
| 5 | 18 9 21 30 44 52 63 | 2 | 1 | 2 |
| 6 | 9 18 21 30 44 52 63 | 1 | 1 | 1 |
| 7 | 9 18 21 30 44 52 63 | 0 | 0 | 0 |

The key $9$ has $b_9=6$, since all six other keys stand to the left of it and are larger, and this is the largest entry of the inversion table. So the number of passes is $1+6=7$, as the table shows. The total is $21$ comparisons and $14$ exchanges, and $14$ is the number of inversions.

The invariant is that after $r$ passes the entries from position $bound+1$ to $n$ are the largest ones and in their final places, and no swap occurred at a place at or after $bound$ in the last pass. The pass makes no swap after $t$, so the file behind $t$ was already in order, and the entry at $t+1$ is larger than all before it. When a pass makes no swap, the whole prefix is ordered, and the loop ends with a sorted file.

The theorem gives $A=1+\max b_v$ passes, $B$ exchanges and the comparisons of the sum. In the worst case, a reversed file, there are $n$ passes, $\binom n2$ exchanges and $\binom n2$ comparisons. In the best case, a sorted file, there is $1$ pass and $n-1$ comparisons.

**Algorithm C5.5.2.2.7 (merge exchange, TAOCP Section 5.2.2).** Input: records $R_0,\ldots,R_{N-1}$ (zero-based positions). Output: the records in order. The method is not stable.

Node: 5.2.2-alg-merge-exchange · Lean: not yet stated

Take $t=\lceil\lg N\rceil$. For $p=2^{t-1},\ldots,2,1$ run a round. A round compares positions $i$ and $i+d$ for a list of distances $d$ that starts at $p$ and then runs $2^{t-1}-p,\ 2^{t-2}-p,\ldots,p$, restricted to the positions $i$ with $i\ \mathrm{AND}\ p=r$, where $r$ is $0$ in the first phase and $p$ in the later ones.

```text
t <- ceiling(lg N);  p <- 2^(t-1)
while p > 0:
    q <- 2^(t-1);  r <- 0;  d <- p
    loop:
        for i <- 0 to N - d - 1:
            if (i AND p) = r:  compare-exchange R[i], R[i + d]
        if q = p: break
        d <- q - p;  q <- q / 2;  r <- p
    p <- p / 2
```

Take $N=8$ and $44,21,63,18,52,30,9,71$. The table shows each phase with its pairs and the file after the phase.

| $p$ | $d$ | pairs | file after the phase |
|---|---|---|---|
| 4 | 4 | (0,4) (1,5) (2,6) (3,7) | 44 21 9 18 52 30 63 71 |
| 2 | 2 | (0,2) (1,3) (4,6) (5,7) | 9 18 44 21 52 30 63 71 |
| 2 | 2 | (2,4) (3,5) | 9 18 44 21 52 30 63 71 |
| 1 | 1 | (0,1) (2,3) (4,5) (6,7) | 9 18 21 44 30 52 63 71 |
| 1 | 3 | (1,4) (3,6) | 9 18 21 44 30 52 63 71 |
| 1 | 1 | (1,2) (3,4) (5,6) | 9 18 21 30 44 52 63 71 |

The run has $19$ comparisons ($4+4+2+4+2+3$), which is $c(8)$.

Correctness is Theorem C5.5.2.2.5. The invariant behind it is that after the rounds for $p=2^{t-1},\ldots,p_0$ the file is $p_0$-ordered, so that after the round for $p=1$ it is sorted. The run shows it: after the first two rounds the file is $2$-ordered, with the chains $9,44,52,63$ and $18,21,30,71$ in the positions of even and odd index.

The cost is $c(N)$ comparisons for every input, with $c(2^t)=(t^2-t+4)2^{t-2}-1$, and $O(N(\lg N)^2)$ in general. The number of exchanges depends on the input. The mean number of exchanges for $N=2,\ldots,8$ is $1/2,7/6,7/3,49/15,71/15,433/70,124/15$ and the largest is $1,2,5,6,10,13,19$.

### The exercises

Exercises 1 and 2 are about exchange sorts in general: how an exchange of an inverted pair changes the number of inversions, and the least number of exchanges that sorts a permutation. Exercise 3, the stability of bubble sort, is the quickest check of Algorithm C5.5.2.2.6. Exercises 4 to 8 are the analysis of bubble sort through the inversion table: the last bound, the value of BOUND after $r$ passes (exercise 5, the part of Theorem C5.5.2.2.3 that is not proved above), the passes from the inverse permutation, and the standard deviation of the passes. Exercise 9 is the cocktail shaker sort, a research-level variant. Exercises 10 to 16 are about merge exchange: exercise 10 proves the folding steps mentioned after Theorem C5.5.2.2.5, 11 asks for the worst permutation for $N=16$, 12 for a program with bitwise operations, 13 for stability, 14 and 15 for the comparison count (the closed form proved above for $N=2^t$, and the general case), and 16 for the mean number of exchanges.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.2.2-1 | 20 | M | the effect of exchanging an inverted pair on the number of inversions | `TAOCP.S5_2_2.Ex1.statement` | X3, Exercise 5.2.2-1 |
| 5.2.2-2 | 25 | ▶ M | the least number of exchanges that sorts a permutation | `TAOCP.S5_2_2.Ex2.statement` | X3, Exercise 5.2.2-2 |
| 5.2.2-3 | 10 |  | stability of bubble sort | `TAOCP.S5_2_2.Ex3.solved` | X3, Exercise 5.2.2-3 |
| 5.2.2-4 | 23 | M | the probability that the last bound is $1$ in bubble sort | not yet stated | X3, Exercise 5.2.2-4 |
| 5.2.2-5 | 25 | M | the value of BOUND after $r$ passes from the inversion table | not yet stated | X3, Exercise 5.2.2-5 |
| 5.2.2-6 | 22 | M | the number of passes from the inverse permutation | `TAOCP.S5_2_2.Ex6.statement` | X3, Exercise 5.2.2-6 |
| 5.2.2-7 | 28 | M | the standard deviation of the number of passes | not yet stated | X3, Exercise 5.2.2-7 |
| 5.2.2-8 | 24 | M | the count of inversion tables used for the mean number of comparisons | not yet stated | X3, Exercise 5.2.2-8 |
| 5.2.2-9 | 48 | M | passes and comparisons of the cocktail shaker sort | not yet stated | X3, Exercise 5.2.2-9 |
| 5.2.2-10 | 26 | M | the lattice path of a $2$-ordered permutation and the folding of comparisons | not yet stated | X3, Exercise 5.2.2-10 |
| 5.2.2-11 | 25 | ▶ M | the permutation of $16$ elements with the most exchanges in merge exchange | not yet stated | X3, Exercise 5.2.2-11 |
| 5.2.2-12 | 24 |  | a program for merge exchange with bitwise operations | not yet stated | X3, Exercise 5.2.2-12 |
| 5.2.2-13 | 10 |  | stability of merge exchange | not yet stated | X3, Exercise 5.2.2-13 |
| 5.2.2-14 | 21 | M | the number of comparisons of merge exchange for $N=2^t$ | not yet stated | X3, Exercise 5.2.2-14 |
| 5.2.2-15 | 38 | M | the number of comparisons of merge exchange for general $N$ | not yet stated | X3, Exercise 5.2.2-15 |
| 5.2.2-16 | 42 | HM | the mean number of exchanges of merge exchange | not yet stated | X3, Exercise 5.2.2-16 |

### Lean

The Lean file for this part models bubble sort on a list compared through a key. It proves that a pass lowers the inversion count by its number of exchanges, that the sort returns a sorted rearrangement of its input, that the exchanges over all passes are as many as the inversions, that the number of passes is at most one more than the inversions, and that the sort is stable. So the Lean statements of Theorems C5.5.2.2.2 and C5.5.2.2.3 cover the exchanges and a bound on the passes. They do not cover the inversion table, the number of passes as $1+\max b_v$, its distribution or the count of comparisons, and the file has no general exchange sort, no zero-one principle and no merge exchange. Of the exercises, 1, 2, 3 and 6 are stated, and only exercise 3 is proved.

### Notes and history

Bubble sort is old and has many names. Its analysis uses the inversion tables of Section 5.1.1. Batcher (1964) built the merge exchange as a network of compare-exchanges, and the same pattern is the base of the sorting networks of Section 5.3.4, where the zero-one principle is the standard tool.
