---
title: Uniform search and Shar's search
follows: "6.2.1"
nodes: ["6.2.1-def-delta", "Algorithm 6.2.1U", "Algorithm 6.2.1C", "6.2.1-lem-halving", "6.2.1-thm-uniform", "Program 6.2.1C", "6.2.1-def-shar", "6.2.1-note-shar"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Uniform search and Shar's search

### Overview

Binary search keeps three numbers: the two limits of the window and the probe. This part shows a method that keeps only the probe and the level. The step from a probe to the next one depends on the level only, so the steps come from a short table. Each failed search makes exactly $\lfloor\lg N\rfloor+1$ comparisons, and the loop is about twice as fast as the loop of binary search on MIX. The part also treats the search of Shar, which needs no table.

### The ideas

**One step size per level.** In a perfect tree with $2^h-1$ nodes the number of a node differs from the number of its parent by $2^{h-1}$, $2^{h-2}$, and so on, the same for all nodes of a level. For other sizes the step sizes are nearly the same on a level. If the rounding is chosen with care, one number per level is enough.

**A table of steps.** The step of level $j$ is $\lfloor(N+2^{j-1})/2^j\rfloor$. The first step is the first probe. A step of $0$ means that the search is over.

**A probe at position $0$.** For an even $N$ the search can probe position $0$. A dummy key $K_0=-\infty$ makes this harmless.

**Shar's idea.** Probe once at the largest power of two, $2^k$ with $k=\lfloor\lg N\rfloor$. Then use a perfect tree of size $2^k-1$ on the left or on the right end of the table. The steps are powers of two, so a shift gives them.

### Definitions, results and proofs

**Definition C6.6.2.1.9 (the table of steps).** For $N\ge1$ let $k=\lfloor\lg N\rfloor$. The table of steps is
$$\delta_j=\Bigl\lfloor\frac{N+2^{j-1}}{2^j}\Bigr\rfloor\qquad(1\le j\le k+2).$$

Node: 6.2.1-def-delta · Lean: `TAOCP.S6_2_1.delta`

*Explanation.* The first number $\delta_1=\lfloor(N+1)/2\rfloor$ is the first probe. The last number $\delta_{k+2}$ is $0$.

*Example.* For $N=13$: $k=3$ and $\delta_1,\ldots,\delta_5=\lfloor14/2\rfloor,\lfloor15/4\rfloor,\lfloor17/8\rfloor,\lfloor21/16\rfloor,\lfloor29/32\rfloor=7,3,2,1,0$.

*Example.* For $N=37$: $k=5$ and the steps are $19,9,5,2,1,1,0$. For $N=20$ they are $10,5,3,1,1,0$.

**Lemma C6.6.2.1.10 (halving).** Let $s_j=\lfloor N/2^j\rfloor$. Then $\delta_j=\lceil s_{j-1}/2\rceil=s_{j-1}-s_j$ for $j\ge1$, and $s_{k+1}=0$, $s_k=1$.

Node: 6.2.1-lem-halving · Lean: not yet stated

*Explanation.* The steps are the differences of the halving sequence $N,\lfloor N/2\rfloor,\lfloor N/4\rfloor,\ldots$ This is what makes the sum of the steps equal to $N$.

*Example.* For $N=13$: $s=13,6,3,1,0$ and $\delta=7,3,2,1$ are the differences $13-6$, $6-3$, $3-1$, $1-0$. For $N=20$: $s=20,10,5,2,1,0$ and the differences $10,5,3,1,1$.

*Proof.* For a real $x$, $\lfloor(\lfloor x\rfloor+1)/2\rfloor=\lfloor(x+1)/2\rfloor$, because both sides are the number of integers $m\ge1$ with $2m-1\le x$. With $x=N/2^{j-1}$ this gives $\lceil s_{j-1}/2\rceil=\lfloor(s_{j-1}+1)/2\rfloor=\lfloor(N+2^{j-1})/2^j\rfloor=\delta_j$. Also $\lceil m/2\rceil+\lfloor m/2\rfloor=m$ for every integer $m$, and $s_j=\lfloor s_{j-1}/2\rfloor$, so $\delta_j=s_{j-1}-s_j$. Finally $2^k\le N<2^{k+1}$ gives $s_k=1$ and $s_{k+1}=0$. $\blacksquare$

**Theorem C6.6.2.1.11 (uniform search is correct).** For $N\ge1$ and $k=\lfloor\lg N\rfloor$ the algorithm only reads positions $i$ with $0\le i\le N$, and $i=0$ only if $N$ is even. It finds $K$ if $K$ is in the table. A failed search makes exactly $k+1$ comparisons, and a successful search at most $k+1$.

Node: 6.2.1-thm-uniform · Lean: not yet stated

*Explanation.* The algorithm trades the window of binary search for a table. In a failure it always makes the most comparisons that binary search can make.

*Example.* For $N=13$ all failures take $4$ comparisons. Binary search has the mean failure $C'_{13}=\frac{27}7\approx3.857$, so uniform search is a little worse in a failure. For $N=7$ both methods make $3$ comparisons in every failure.

*Proof.* The step $\delta_j$ is positive for $1\le j\le k+1$ because $\delta_j=s_{j-1}-s_j$, and the lemma gives $s_k=1$ and $\delta_{k+1}=\lceil1/2\rceil=1$. For $j\ge2$ the steps before level $j$ are positive, so the search goes on until the check of $\delta_j=0$ happens, that is $j=k+2$. The comparisons are $t=1,\ldots,k+1$. So a failed search makes $k+1$ comparisons and a successful one at most $k+1$.

Range of the probes. The $t$-th probe is $i_t=\delta_1+\sum_{j=2}^t\varepsilon_j\delta_j$ with $\varepsilon_j=\pm1$. Since $\sum_{j=1}^{k+1}\delta_j=s_0-s_{k+1}=N$, so $i_t\le N$. Also $i_t\ge\delta_1-(N-\delta_1)=2\lceil N/2\rceil-N$, which is $0$ for $N$ even and $1$ for $N$ odd. So $i_t\ge0$, and the value $0$ is possible only for even $N$. A probe at position $0$ compares $K$ with $-\infty$, so the answer is "greater".

Correctness. Each outcome of a comparison at any position $i\in[0,N]$ is true for the table, so $W_{t+1}\subseteq W_t\cap\{p<i_t\}$ after "less" and $W_{t+1}\subseteq W_t\cap\{p>i_t\}$ after "greater". The next claim holds by induction on $t$: $W_t\subseteq[i_t-x_t,i_t+y_t]$ with $x_t,y_t\le s_t$. For $t=1$: $i_1=\delta_1=\lceil N/2\rceil$ and $W_1=\{1,\ldots,N\}=[i_1-(\delta_1-1),\,i_1+s_1]$, with $\delta_1-1\le s_1$ because $\lceil N/2\rceil-1\le\lfloor N/2\rfloor$. Let the claim hold at $t$ and let $\delta=\delta_{t+1}=\lceil s_t/2\rceil$ with $\delta>0$. After "less" the new probe is $i'=i_t-\delta$, and $W_{t+1}\subseteq[i_t-x_t,\,i_t-1]=[i'-(x_t-\delta),\ i'+(\delta-1)]$. So $x'=\max(x_t-\delta,0)\le s_t-\lceil s_t/2\rceil=\lfloor s_t/2\rfloor=s_{t+1}$ and $y'=\delta-1\le\lfloor s_t/2\rfloor=s_{t+1}$. After "greater" the same holds with the two sides exchanged. At the last comparison $t=k+1$, $s_{k+1}=0$, so $x_{k+1}=y_{k+1}=0$ and $W_{k+1}\subseteq\{i_{k+1}\}$. If $K=K_p$ for a position $p$, then $p\in W_t$ at every $t$ (an outcome that is true for $p$ never removes $p$), so either the search stops earlier with success at a probe equal to $p$, or $p=i_{k+1}$ and the last comparison gives equality. So $K$ is found. If $K$ is not in the table the search cannot succeed and it fails after $k+1$ comparisons. $\blacksquare$

*The mean of a success.* The tree of a successful uniform search has the same internal path length as the tree $T_N$ of binary search, so its mean number of comparisons is $C_N$, as TAOCP states for Algorithm 6.2.1C. This part gives no proof for all $N$. The equality was checked by running both algorithms on every key for $N\le300$, and the values for $N\le40$ are in the table of the first file. A failure costs $\lfloor\lg N\rfloor+1$ comparisons, against the mean $C'_N$ of binary search.

**Definition C6.6.2.1.12 (Shar's search).** Let $k=\lfloor\lg N\rfloor$ and $l=\lceil\lg(N-2^k+1)\rceil$. Shar's search compares $K$ with $K_{2^k}$ first. If $K<K_{2^k}$, it continues from $i=2^k$ with the steps $2^{k-1},2^{k-2},\ldots,1,0$, taking the first step at once. If $K>K_{2^k}$, it sets $i=N+1-2^l$ and continues with the steps $2^{l-1},\ldots,1,0$, taking the first step upwards without a comparison. At each later comparison it moves down after "less" and up after "greater" by the next step, and a step $0$ ends the search.

Node: 6.2.1-def-shar · Lean: not yet stated

*Explanation.* Each half is a perfect tree. The left one has the positions $1$ to $2^k-1$. The right one ends at position $N$ and may overlap the left one, so some of its comparisons are redundant.

*Example.* For $N=13$ with the keys $K_i=2i$: $k=3$ and $l=\lceil\lg6\rceil=3$. The first probe is $8$. On the left the steps are $4,2,1$ from $i=8$, giving the probes $4$, then $2$ or $6$, then the odd positions below $8$. On the right $i=14-8=6$ and the steps $4,2,1$ give $10$, then $8$ or $12$, then $7,9,11,13$. For $K=26$: compare at $8$ (greater), at $10$, at $12$, at $13$ and find it after $4$ comparisons. For $K=9$ (absent): at $8$ (less), $4$, $6$, $5$: failure after $4$ comparisons.

*Example.* For $N=9$: $k=3$, $l=\lceil\lg2\rceil=1$ and the right part has $i=10-2=8$ and the single step $1$. For $K>K_8$ the probes are $8$ and then $9$. So $K=K_9$ is found with $2$ comparisons, and $K>K_9$ fails after $2$.

**Theorem C6.6.2.1.13 (Shar's search).** Shar's search is correct and makes at most $\lfloor\lg N\rfloor+1$ comparisons.

Node: 6.2.1-note-shar · Lean: not yet stated

*Explanation.* The worst case equals that of binary search. The search has no table and only powers of two as steps.

*Example.* For $N=13$ the worst case is $4$ and the mean of a success is $\frac{42}{13}$, a little above $C_{13}=\frac{41}{13}$ of binary search. The mean of a failure is exactly $4$ (all $14$ gaps), against $\frac{27}7$.

*Proof.* Take a perfect tree with $2^h-1$ internal nodes, numbered in symmetric order. Let a subtree have its root numbered $c$ and $h$ levels. The numbers of its nodes are the integers from $c-(2^{h-1}-1)$ to $c+(2^{h-1}-1)$, and the children of the root are numbered $c\mp2^{h-2}$. By induction on $h$: for $h=1$ the subtree is the node $c$. For $h\ge2$ the left child has the number $c-2^{h-2}$ and, by induction, the numbers $c-2^{h-2}\pm(2^{h-2}-1)$, that is $c-2^{h-1}+1$ to $c-1$. The right child gives $c+1$ to $c+2^{h-1}-1$. These and $c$ fill the range. So a search that starts at the root $c$ with the steps $2^{h-2},\ldots,1$ and then $0$ examines the keys of the window $[c-(2^{h-1}-1),c+(2^{h-1}-1)]$ correctly: it is the search of a tree numbered in symmetric order, and a step $0$ is the end of the tree.

For $K<K_{2^k}$ the keys that can equal $K$ are those at positions $1$ to $2^k-1$. This is the window of the perfect tree with the root $c=2^{k-1}$ and $h=k$ levels, which Shar's search enters by the first step $2^{k-1}$ from $i=2^k$. For $K>K_{2^k}$ the possible positions are $2^k+1$ to $N$. The right tree has the root $c=i+2^{l-1}$ with $i=N+1-2^l$ and the window from $c-(2^{l-1}-1)=N+2-2^l$ to $c+2^{l-1}-1=N$. By the choice of $l$, $2^l\ge N-2^k+1$, so $N+2-2^l\le2^k+1$. So the window contains all possible positions, and the comparisons at positions $\le2^k$ are redundant but true. Also $l\le k$, because $N-2^k+1\le2^k$, so $i\ge N+1-2^k\ge1$ and the window is inside $1..N$. Hence the search is correct. The number of comparisons is $1+k$ on the left and $1+l\le1+k$ on the right. $\blacksquare$

*A computed table.* For $N=13$ the search of Shar gives these numbers over all $13$ keys and all $14$ gaps: mean of a success $\frac{42}{13}\approx3.231$, mean of a failure $4$, worst case $4$. The two means of binary search for $N=13$ are $\frac{41}{13}\approx3.154$ and $\frac{27}7\approx3.857$.

### Algorithms and programs

**Algorithm C6.6.2.1.14 (uniform search with a length, TAOCP Algorithm 6.2.1U).** Input: keys $K_1<\cdots<K_N$ with $N\ge1$, a dummy key $K_0=-\infty$, and an argument $K$. Output: the position of $K$, or failure.

Node: Algorithm 6.2.1U · Lean: not yet stated

*The idea.* Keep the probe $i$ and a length $m$ in place of the two limits. The length halves at each level, and the move from one probe to the next is half the length, rounded up.

*The steps.*

```text
function uniform_search_m(K, key[0..N]):
    i <- ceil(N / 2); m <- floor(N / 2)
    loop:
        if K = key[i]: return i
        if m = 0: return failure
        if K < key[i]: i <- i - ceil(m / 2)
        else: i <- i + ceil(m / 2)
        m <- floor(m / 2)
```

*Invariant.* Before the $t$-th comparison $m=s_t=\lfloor N/2^t\rfloor$, because $\lfloor\lfloor x\rfloor/2\rfloor=\lfloor x/2\rfloor$. The first probe is $\lceil N/2\rceil=\delta_1$, and after the $t$-th comparison the move is $\lceil s_t/2\rceil=\delta_{t+1}$ by the halving lemma. The test $m=0$ is the test $\delta_{t+1}=0$, because $\lceil s_t/2\rceil=0$ exactly when $s_t=0$. So this algorithm makes the same probes as the uniform search with the table below, and the theorem on the uniform search holds for it.

*A worked run.* Take $N=13$ and the keys $K_i=2i$. For $K=10$: $i=7$, $m=6$; $K_7=14>10$, so $i\leftarrow7-3=4$, $m\leftarrow3$; $K_4=8<10$, so $i\leftarrow4+2=6$, $m\leftarrow1$; $K_6=12>10$, so $i\leftarrow6-1=5$, $m\leftarrow0$; $K_5=10$, found. These are the probes $7,4,6,5$ of the run of the uniform search below.

*Cost.* One comparison per level, as in the theorem on the uniform search. The halving of $m$ costs a shift or a division at each step, which the table of the next algorithm removes.

**Algorithm C6.6.2.1.15 (uniform search).** Input: keys $K_1<\cdots<K_N$, a dummy key $K_0=-\infty$, an argument $K$, and the table $\delta$. Output: the position of $K$, or failure.

Node: Algorithm 6.2.1C · Lean: not yet stated

*The idea.* Probe at $i=\delta_1$. After each unequal comparison move $i$ by the next step, down after "less", up after "greater". A step of $0$ ends the search.

*The steps.*

```text
function uniform_search(K, key[0..N], delta):
    i <- delta[1]
    j <- 2
    loop:
        if K = key[i]: return i
        if delta[j] = 0: return failure
        if K < key[i]: i <- i - delta[j]
        else: i <- i + delta[j]
        j <- j + 1
```

*Invariant.* Let $s_t=\lfloor N/2^t\rfloor$. Before the $t$-th comparison, let $W_t$ be the set of positions in $1..N$ that are still possible for $K$ (those that agree with all outcomes so far). Then $W_t\subseteq[\,i_t-x_t,\ i_t+y_t\,]$ for two numbers with $0\le x_t,y_t\le s_t$. The proof is in the theorem on the uniform search above.

*A worked run.* Take $N=13$ and the keys $K_i=2i$, with $\delta=7,3,2,1,0$. For $K=10$: $i=7$, $K_7=14>10$, so $i\leftarrow7-3=4$. Then $K_4=8<10$, so $i\leftarrow4+2=6$. Then $K_6=12>10$, so $i\leftarrow6-1=5$. Then $K_5=10$: found after $4$ comparisons. For $K=19$ (absent): $i=7$ ($14<19$), $i\leftarrow10$ ($K_{10}=20>19$), $i\leftarrow8$ ($16<19$), $i\leftarrow9$ ($18<19$), and the next step is $\delta_5=0$: failure after $4$ comparisons, between $K_9=18$ and $K_{10}=20$.

*Cost.* Exactly one comparison per level. The theorem on the uniform search above gives the numbers.

**Program C6.6.2.1.16 (uniform search in MIX).** The keys are at $\mathrm{KEY}+1,\ldots,\mathrm{KEY}+N$, the word $\mathrm{KEY}+0$ holds a number smaller than every key, the steps are at $\mathrm{DELTA}+1,\ldots$, and the argument is in K. The constant $H=\lfloor(N+1)/2\rfloor$ is $\delta_1$. It uses $rI1=i$, $rI2=j$ and $rI3=\delta_j$.

Node: Program 6.2.1C · Lean: not yet stated

```text
START  ENT1  H          i <- delta[1]
       ENT2  2          j <- 2
       LDA   K
TOP    LD3   DELTA,2    rI3 <- delta[j]
       CMPA  KEY,1
       JE    SUCCESS
       JL    LEFT
       J3Z   FAILURE    K > K_i and delta[j] = 0
       INC1  0,3        i <- i + delta[j]
       INC2  1          j <- j + 1
       JMP   TOP
LEFT   J3Z   FAILURE    K < K_i and delta[j] = 0
       DEC1  0,3        i <- i - delta[j]
       INC2  1
       JMP   TOP
```

*Explanation.* LDA, LD3 and CMPA take $2u$ and the other instructions take $1u$. The set-up takes $1+1+2=4u$. A pass that continues takes $2+2+1+1$ for LD3, CMPA, JE and JL, then $1+1+1+1$ for J3Z, the step, INC2 and JMP: $10u$. A last pass that succeeds takes $2+2+1=5u$. A last pass that fails takes $2+2+1+1+1=7u$.

*Analysis.* Let $C$ be the number of comparisons and $S=1$ for a success. A success takes $4+10(C-1)+5=10C-1$ and a failure takes $4+10(C-1)+7=10C+1$. So the time is $10C+1-2S$. A failed search has $C=\lfloor\lg N\rfloor+1$, so it takes $10\lfloor\lg N\rfloor+11$. With the mean $C_N$ of the computed fact, the mean time of a success is $10C_N-1$, about $10\lg N-11$. Program B of the first file needs about $19\lg N-20$ for a success, so the uniform search takes about $0.53$ of its time for large $N$.

*The program of the book.* The book's MIX program for Algorithm 6.2.1C is faster still. It tests "less or equal" with one jump after the comparison and tests equality only on that branch, and it keeps $j$ and the loading of $\delta_j$ in a part of the loop that both branches share. A level then costs $8u$ after "greater" and $9u$ after "less". The two outcomes are about equally frequent (Exercise 6.2.1-11), so a level costs about $8.5u$, and TAOCP Eq. 6.2.1-(7) gives about $(8.5\lg N-6)u$ for a success and $(8.5\lfloor\lg N\rfloor+12)u$ for a failure. For large $N$ this is less than half the time $18\lg N-16$ and $18\lg N+12$ of the book's program for binary search, and the uniform search needs no binary shift.

*Check.* Memory assumed: the table as described and all other words zero. The formula $10C+1-2S$ was checked by simulating the program on every argument for $1\le N\le60$. For $N=13$ and $K=19$ (the failed run above): $C=4$, so the time is $41u$. For $K=10$: $C=4$ and $S=1$, so the time is $39u$.

### The exercises

The table of all $30$ exercises of Section 6.2.1 is at the end of the third file.

### Lean

The file `TAOCP/V3/S6_2_1.lean` of tamnd/taocp-lean at main (commit 978c0ec) states only the table of steps of this part: `TAOCP.S6_2_1.delta` is $\delta_j$, and `TAOCP.S6_2_1.sum_delta` proves that $\delta_1,\ldots,\delta_{\lfloor\lg N\rfloor+2}$ add up to $N$ (Exercise 6.2.1-8 part a, proved in `TAOCP/Solutions/S6_2_1/Ex8.lean`). The uniform search, Shar's search, the programs and the other results of this part are not stated in Lean. The first file of the section describes the rest of the Lean code.

### Notes and history

The uniform search keeps the shape of the tree of binary search and removes the arithmetic on the window. Its advantage is the short loop. Shar's search is uniform after its first step and needs no table. Both searches make some redundant comparisons in a failure, which is why their mean for a failure is a little higher than the mean of binary search. The uniform search with a table was suggested to Knuth by A. K. Chandra in 1971. L. E. Shar proposed his variant in the same year.
