---
title: List insertion and multiple lists
follows: "5.2.1"
nodes: [5.2.1-alg-list-insertion, 5.2.1-thm-list-cost, 5.2.1-alg-multiple-lists, 5.2.1-thm-multiple-lists-mean]
sources: [Knu98]
reads_with: []
requires: [P3, C5.5.1, C5.5.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## List insertion and multiple lists

### Overview

Straight insertion pays for every record that it moves. If each record carries a link field, the sorted part can be a linked list, and an insertion changes two links and moves nothing. The price is the search: it cannot jump, and it follows the links one by one. List insertion therefore makes the same comparisons as straight insertion, up to the direction of the scan, and no moves.

The scan gets shorter if the records are first dealt into $M$ lists by the leading part of the key, and each list is kept sorted by list insertion. For keys that are spread evenly the cost of the scans falls by the factor $M$, and the mean cost has a closed form in harmonic numbers.

### The ideas

**Insert from the right.** Take the records from $R_{N-1}$ down to $R_1$. The sorted list holds $R_{j+1},\ldots,R_N$, and $R_j$ is placed in it by a scan from the smallest key. The scan passes the later records that are smaller than $R_j$. So the number of comparisons for $R_j$ is the number of later smaller keys plus one, and the plus one is missing when $R_j$ is larger than every later key and the scan runs off the end.

**Right-to-left maxima.** The records that are larger than all later records are the right-to-left maxima. Their number, without the last record, is $A$. The comparisons are $B+(N-1)-A$, with $B$ the number of inversions. This has the form of straight insertion, with a mirrored $A$, and the same mean $N(N-1)/4+N-H_N$.

**Several lists.** Deal the records into $M$ lists by $\lfloor MK/K_{\max}\rfloor$ or a similar rule that keeps the lists in key order, and insert each record into its own list. The scan lengths depend on the list sizes only, and the lists are joined at the end by walking through them in order.

### Definitions, results and proofs

The cost of list insertion has the same form as that of straight insertion, and the proof is the same count seen from the other end.

**Theorem C5.5.2.1.16 (the cost of list insertion, TAOCP Section 5.2.1).** List insertion of $N$ distinct keys, taking the records from the right and scanning each time from the smallest key, makes $2N$ assignments of links (two to start the list with $R_N$, and two for each of the $N-1$ insertions), moves no record, and makes $B+(N-1)-A$ comparisons, where $B$ is the number of inversions and $A$ is the number of positions $j<N$ with $K_j>K_i$ for all $i>j$. For all $N!$ orders the mean is $N(N-1)/4+N-H_N$.

Node: 5.2.1-thm-list-cost · Lean: not yet stated

The number of comparisons is the same as for straight insertion. The saving is in the moves: the sort needs about $N^2/4$ comparisons and only $2N$ assignments of links.

For the keys $37,12,48,20,25,6,31$ there are $B=12$ inversions and one right-to-left maximum, $48$, before the last position, so $A=1$. The comparisons are $12+6-1=17$. For $N=3$ and the order $2,3,1$ the count is $B=2$ and the position $2$ (key $3$) is a maximum, so $A=1$ and the comparisons are $2+2-1=3$. The run shows this: insert $3$ into $[1]$ with the comparison $1<3$, and the scan reaches the end, so this takes one comparison. Insert $2$ into $[1,3]$: $1<2$, then $3\ge2$ stops, which takes two comparisons. The total is $3$.

*Proof.* The idea is to count what the scan sees, as for straight insertion. The insertion of $R_j$ scans from the smallest key. It compares with each later key that is smaller than $K_j$, and then with the first key that is larger, which stops it. If no later key is larger, the scan ends at the end of the list with no further comparison. The first case has one comparison more than the number of smaller later keys, and the second case has none more, and it is exactly the case of a right-to-left maximum. The number of pairs $j<i$ with $K_j>K_i$ is $B$, and the sum over $j<N$ of one is $N-1$. The mean follows because reversing a permutation maps right-to-left maxima to left-to-right maxima, and the mean number of the latter without the first is $H_N-1$ by the argument of the theorem for straight insertion, with the same mean for $B$. $\square$

With the cost of one list known, the cost of $M$ lists is a mean over the sizes of the lists.

**Theorem C5.5.2.1.17 (the mean cost of multiple lists, TAOCP Section 5.2.1, with the harmonic sum in closed form).** Let $N$ keys be independent, each falling in list $k$ with probability $1/M$, and let each list be sorted by list insertion. The mean number of inversions is $E[B]=N(N-1)/(4M)$, and the mean number of comparisons is $$N(N-1)/(4M)+N-M\,\mathcal H,\qquad\mathcal H=\sum_{k=1}^N\frac{1-q^k}k,\ q=1-\frac1M.$$ For $N/M$ large, $\mathcal H=H_N-\ln M+o(1)$.

Node: 5.2.1-thm-multiple-lists-mean · Lean: not yet stated

The cost of a list with $n$ records is $n(n-1)/4+n-H_n$ by the theorem above, and $0$ for $n=0$. The proof takes the mean over the binomial size. The two parts $n(n-1)/4$ and $n$ are simple, and for $E[H_n]$ the way is to differentiate in $p=1/M$ and integrate.

*Proof.* The list sizes are binomial, $n\sim\mathrm{Bin}(N,p)$, with $p=1/M$, and each list has $E[n]=Np$ and $E[n(n-1)]=N(N-1)p^2$. Over $M$ lists, $\sum E[n(n-1)/4]=M\cdot N(N-1)p^2/4=N(N-1)/(4M)$, and $\sum n=N$. For the harmonic part let $g_N(p)=E[H_n]$. Since $H_n=\sum_{k\le n}1/k$ and $\frac d{dp}$ of the binomial probability of $n$ is $N(P_{N-1}(n-1)-P_{N-1}(n))$, summation by parts gives $g_N'(p)=N\,E_{N-1}[H_{n+1}-H_n]=N\,E_{N-1}[1/(n+1)]$, where $n\sim\mathrm{Bin}(N-1,p)$. Next, $E_{N-1}[1/(n+1)]=\sum_n\binom{N-1}n\frac{p^nq^{N-1-n}}{n+1}=\frac1{Np}\sum_n\binom N{n+1}p^{n+1}q^{N-1-n}=\frac{1-q^N}{Np}$. So $g_N'(p)=(1-q^N)/p$ with $q=1-p$. Since $g_N(0)=0$, integrate: $\frac{1-q^N}p=\sum_{k=0}^{N-1}q^k$, so $g_N(p)=\int_0^p\sum_{k=0}^{N-1}(1-x)^kdx=\sum_{k=1}^N\frac{1-q^k}k$. This is $\mathcal H$, and the mean cost per list is $E[n(n-1)/4+n-H_n]$; summing over $M$ lists gives the formula. For the limit, $\sum_{k\le N}q^k/k\to-\ln(1-q)=\ln M$ when $q^N\to0$, with a tail $\sum_{k>N}q^k/k<q^{N+1}/((N+1)(1-q))$. $\square$

The exact means are in the table, next to the value $H_N-\ln M$ of the asymptotic step. The identity for $\mathcal H$ was also checked against the direct sum over the binomial for $(N,M)=(5,2),(8,3),(10,4)$.

| $N$ | $M$ | $E[B]$ | $\mathcal H$ | $H_N-\ln M$ | mean comparisons |
|---|---|---|---|---|---|
| 10 | 2 | 11.25 | 2.2359 | 2.2358 | 16.78 |
| 100 | 10 | 247.5 | 2.8848 | 2.8848 | 318.65 |
| 100 | 50 | 49.5 | 1.3222 | 1.2754 | 83.39 |
| 1000 | 100 | 2497.5 | 2.8803 | 2.8803 | 3209.47 |
| 1000 | 500 | 499.5 | 1.3196 | 1.2709 | 839.72 |

The exact step gives $\mathcal H$ by a finite sum, and the asymptotic step replaces it by $H_N-\ln M$, which is accurate when $N/M\ge10$ and poor when $N/M\le2$. The mean cost per record is about $N/(4M)+1-(M/N)\bigl(\ln(N/M)+\gamma\bigr)$, since $H_N-\ln M=\ln(N/M)+\gamma+o(1)$. For $N/M=10$ this is $3.21$, as in the row $3209.47/1000$ of the table. So $M\approx N/10$ gives a small constant number of comparisons per record, and the cost of the join of the lists and of the table of $M$ list heads must be added.

### Algorithms and programs

Both programs scan a list from its smallest key and splice the new record in.

**Algorithm C5.5.2.1.18 (list insertion, TAOCP Section 5.2.1).** Input: keys $K_1,\ldots,K_N$. Output: the first index $f$ and links $\ell_1,\ldots,\ell_N$ of the list in order, with $\ell=0$ at the end. Records do not move.

Node: 5.2.1-alg-list-insertion · Lean: not yet stated

Start with the list of $R_N$ alone. For $j=N-1$ down to $1$, scan the list from the smallest key and link $R_j$ before the first key not smaller than $K_j$. For equal keys this puts the earlier record first, so the sort is stable.

```text
f <- N;  l[N] <- 0
for j <- N - 1 downto 1:
    prev <- 0;  cur <- f
    while cur != 0 and K[cur] < K[j]:
        prev <- cur;  cur <- l[cur]
    l[j] <- cur
    if prev = 0: f <- j else l[prev] <- j
```

Take the keys $K_1\ldots K_7=37,12,48,20,25,6,31$. The table shows, after each $j$, the list in key order, as record numbers with keys in brackets, and the number of comparisons made so far.

| $j$ | key | list after the insertion | comparisons so far |
|---|---|---|---|
| 7 |  | 7 (31) | 0 |
| 6 | 6 | 6 (6), 7 (31) | 1 |
| 5 | 25 | 6, 5 (25), 7 | 3 |
| 4 | 20 | 6, 4 (20), 5, 7 | 5 |
| 3 | 48 | 6, 4, 5, 7, 3 (48) | 9 |
| 2 | 12 | 6, 2 (12), 4, 5, 7, 3 | 11 |
| 1 | 37 | 6, 2, 4, 5, 7, 1 (37), 3 | 17 |

The final list is $f=6$ with the order $6,2,4,5,7,1,3$. The total is $17$ comparisons, as in Theorem C5.5.2.1.16.

The invariant is that, before the step for $j$, the links form a list of $R_{j+1},\ldots,R_N$ in nondecreasing order of key, and for equal keys in increasing order of index. The loop stops at the first record with key not below $K_j$ (or at the end), so $R_j$ goes before all records with an equal or larger key and behind all smaller ones. After the step the invariant holds for $j-1$.

The cost is $B+(N-1)-A$ comparisons, $2N$ assignments of links and no move of records.

**Algorithm C5.5.2.1.19 (multiple lists, TAOCP Section 5.2.1).** Input: keys $K_j$ with a function $b(K)\in\{1,\ldots,M\}$ that does not decrease in $K$. Output: all records in one list in order.

Node: 5.2.1-alg-multiple-lists · Lean: not yet stated

Keep $M$ list heads. Run the list insertion of the last algorithm on the list $b(K_j)$ for $j=N$ down to $1$, then join the nonempty lists in the order of $b$.

```text
for k <- 1 to M: head[k] <- 0
for j <- N downto 1:
    k <- b(K[j]);  prev <- 0;  cur <- head[k]
    while cur != 0 and K[cur] < K[j]:
        prev <- cur;  cur <- l[cur]
    l[j] <- cur
    if prev = 0: head[k] <- j else l[prev] <- j
join: f <- the first nonzero head;  link the last record of each list to the head of the next nonempty list
```

Take $M=4$, $b(K)=\lfloor K/25\rfloor+1$ and the keys $37,12,48,20,25,6,31$. List $1$ has the records $2,4,6$ (keys $12,20,6$), and list $2$ has the records $1,3,5,7$ (keys $37,48,25,31$). Lists $3$ and $4$ are empty. List $1$ is built from the right: $6$; then $20$ goes behind $6$ after one comparison; then $12$ goes between them after two. The cost is $3$ comparisons, and $B+n-1-A=2+2-1=3$ for $n=3$. List $2$: $31$; then $25$ goes before it (1); then $48$ goes behind both (2); then $37$ goes between $31$ and $48$ (3). The cost is $6$ and the formula gives $4+3-1=6$. The total is $9$, against $17$ for a single list. The join gives the order $6,12,20,25,31,37,48$.

The invariant is that each list holds the records already inserted that have its $b$-value, in order. Since $b$ does not decrease in $K$, every key of a list with a smaller $b$ is at most every key of a list with a larger $b$, so the join gives a sorted list. With equal keys in the same list, stability follows as for one list.

The mean number of inversions is $E[B]=N(N-1)/(4M)$ for keys that fall in the lists with equal probability, and the comparisons are given by Theorem C5.5.2.1.17. The extra cost is $M$ words of list heads and $O(M)$ steps for the join.

### The exercises

Exercises 32 to 36 are about list insertion itself: the final links of the run above (32, a good first check of the algorithm), a sentinel that speeds up the program (33), the cost formula of multiple lists (34), the program that joins the lists (35) and the running time of the two programs on given keys (36). Exercises 37 to 40 are the analysis: the generating function of inversions in multiple lists, keys from a general distribution, the number of lists that minimises time times space, and the mean number of right-to-left maxima. Exercises 41 and 42 return to Shellsort, with the proofs behind the theorem of Incerpi and Sedgewick and the mean cost for three gaps. Exercises 43 and 44 ask for a faster inner loop of Shellsort and for a partial order on permutations. X3 has no solution of these exercises yet.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.2.1-32 | 10 |  | the final links of the list insertion run of the section | not yet stated | not yet in X3 |
| 5.2.1-33 | 25 | ▶ | making the program for list insertion faster by a sentinel | not yet stated | not yet in X3 |
| 5.2.1-34 | 10 | M | the cost formula of multiple lists | not yet stated | not yet in X3 |
| 5.2.1-35 | 21 |  | a program that joins the lists into one | not yet stated | not yet in X3 |
| 5.2.1-36 | 18 |  | the running time of the two list programs on given keys | not yet stated | not yet in X3 |
| 5.2.1-37 | 25 | M | the generating function of inversions in multiple lists | not yet stated | not yet in X3 |
| 5.2.1-38 | 23 | HM | keys from a general distribution and $M=cN$ | not yet stated | not yet in X3 |
| 5.2.1-39 | 16 | HM | the number of lists that minimises time times space | not yet stated | not yet in X3 |
| 5.2.1-40 | 24 | ▶ HM | the mean number of right-to-left maxima in multiple lists | not yet stated | not yet in X3 |
| 5.2.1-41 | 26 | HM | the sum of the first terms of the bound sequence, and the theorem of Incerpi and Sedgewick | not yet stated | not yet in X3 |
| 5.2.1-42 | 43 | HM | the mean cost of Shellsort with three gaps | not yet stated | not yet in X3 |
| 5.2.1-43 | 25 | ▶ | avoiding the test of the left end in the inner loop of Shellsort | not yet stated | not yet in X3 |
| 5.2.1-44 | 25 | M | a partial order on permutations by the largest elements of prefixes | not yet stated | not yet in X3 |

### Lean

The Lean files have no list insertion and no multiple lists, so the results of this part are not stated in Lean. Mathlib has the harmonic numbers `harmonic` (file `Mathlib/NumberTheory/Harmonic/Defs.lean`) and the bounds `log_add_one_le_harmonic` and `harmonic_le_one_add_log` (file `Mathlib/NumberTheory/Harmonic/Bounds.lean`), which are what the asymptotic step of Theorem C5.5.2.1.17 would use. The binomial identity `Nat.sum_range_choose` is in `Mathlib/Data/Nat/Choose/Sum.lean`.

### Notes and history

List insertion is also called insertion into a linked list. It trades moves for links and is the base of the sorts for records that are too long to move. The sorts with several lists are the first step of the bucket sorts of Section 5.2.5, with the number of lists as the main choice: about $N/10$ lists for evenly spread keys.
