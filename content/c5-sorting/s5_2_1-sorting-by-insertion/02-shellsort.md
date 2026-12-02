---
title: Shellsort
follows: "5.2.1"
nodes: [5.2.1-def-hsorted, 5.2.1-alg-shellsort, 5.2.1-lem-merge-order, 5.2.1-thm-keep-ordered, 5.2.1-thm-average-h-ordered, 5.2.1-thm-papernov-stasevich, 5.2.1-thm-pratt, 5.2.1-thm-incerpi-sedgewick]
sources: [Knu98]
reads_with: []
requires: [P3, C5.5.1, C5.5.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Shellsort

### Overview

Straight insertion is slow because a record moves one place at a time, so a record that is far from its place needs many moves, and each move removes only one inversion. Shellsort lets records travel farther. It runs straight insertion on the chains of records that stand a fixed gap $h$ apart, for a decreasing list of gaps that ends with $1$. A record then crosses many places in one step, and a single move can remove many inversions. The last pass, with gap $1$, is plain insertion on a file that is already nearly in order, and this is why it is cheap.

The cost depends on the list of gaps, and the analysis is hard. Three results are solid, and each is proved below: an ordered file stays ordered under a pass with another gap, the mean cost of the last pass after one earlier pass, and the bound $O(N^{3/2})$ for the gaps $2^{s+1}-1$. The better bounds of Pratt and of Incerpi and Sedgewick are stated without proof. Costs are counted in steps, not in MIX instructions.

### The ideas

**Chains.** For a gap $h$, the records at positions $c,c+h,c+2h,\ldots$ form a chain, for $c=1,\ldots,h$. An $h$-sort sorts each chain by straight insertion. A file is $h$-ordered when $K_i\le K_{i+h}$ for all $i$ with $i+h\le N$, that is, when every chain is sorted.

**Moves are chain inversions.** An $h$-sort makes as many moves as the chains have inversions. Each move removes one inversion of a chain, and a chain inversion is an inversion of the file, so the sort never adds disorder that the chains did not have.

**Orders keep.** A file that is $k$-ordered stays $k$-ordered after an $h$-sort. The work of an earlier pass is therefore not lost, and a later pass sees a file that is ordered for all earlier gaps.

**Two orders limit the disorder.** A file that is $h'$-ordered and $h''$-ordered with $\gcd(h',h'')=1$ has $K_p\le K_q$ whenever $q-p$ is a nonnegative combination of $h'$ and $h''$. By the Frobenius bound every large number is such a combination, so only pairs of records that are close can be inverted. This is what makes the last passes cheap.

### Definitions, results and proofs

The definition fixes the notion of order that every pass leaves behind.

**Definition C5.5.2.1.9 (h-ordered file, TAOCP Section 5.2.1).** A file $K_1\ldots K_N$ is $h$-ordered if $K_i\le K_{i+h}$ for $1\le i\le N-h$. An $h$-sort of a file is the result of sorting each of its $h$ chains by straight insertion.

Node: 5.2.1-def-hsorted · Lean: not yet stated

A $1$-ordered file is sorted. An $h$-sorted file is $h$-ordered, and $h$-sorting an $h$-ordered file moves nothing. The file $3,9,4,10,8,12,5$ is not $2$-ordered, since its first chain $3,4,8,5$ has $8>5$. Changing the last key gives the file $3,9,4,10,8,12,9$, which is $2$-ordered, with the chains $3,4,8,9$ and $9,10,12$. The file $2,1,4,3$ is $2$-ordered, with the chains $2,4$ and $1,3$, but it is not $1$-ordered. So an $h$-ordered file can be far from sorted when $h>1$.

The proof that orders keep needs a statement about merging, and it is the technical heart of the section.

**Lemma C5.5.2.1.10 (merging order, TAOCP Section 5.2.1, Lemma L).** Let $x_1,\ldots,x_{m+r}$ and $y_1,\ldots,y_{n+r}$ be numbers with $y_i\le x_{m+i}$ for $1\le i\le r$. Let $x'_1\le\cdots\le x'_{m+r}$ and $y'_1\le\cdots\le y'_{n+r}$ be the same numbers in sorted order. Then $y'_j\le x'_{m+j}$ for $1\le j\le r$.

Node: 5.2.1-lem-merge-order · Lean: not yet stated

In words, sorting two lists separately keeps the relation between a list and another list that lies behind an offset $m$. Take $m=1$, $r=2$, $x=(9,2,5)$, $y=(1,4)$. Then $y_1\le x_2$ and $y_2\le x_3$ hold, and after sorting $x'=(2,5,9)$ and $y'=(1,4)$, with $1\le5$ and $4\le9$. A second case with $m=0$, $r=2$, $x=(6,3)$, $y=(2,3)$ has $2\le6$ and $3\le3$; sorted, $x'=(3,6)$ and $y'=(2,3)$, and $2\le3$, $3\le6$.

*Proof.* The idea is to count how many $x$ lie below a given value. Fix $j\le r$ and let $v=y'_j$. At most $j-1$ of the $y$ are below $v$. For $i\le r$, if $x_{m+i}<v$ then $y_i\le x_{m+i}<v$, so the index $i$ is one of at most $j-1$. So at most $j-1$ of the $x_{m+1},\ldots,x_{m+r}$ are below $v$. Also at most $m$ of $x_1,\ldots,x_m$ are below $v$. So at most $m+j-1$ of the $x$ are below $v$. The $(m+j)$-th smallest, $x'_{m+j}$, is therefore not below $v$. $\square$

With the lemma the statement that orders keep can be proved by comparing two chains.

**Theorem C5.5.2.1.11 (an ordered file stays ordered, TAOCP Section 5.2.1, Theorem K).** If a $k$-ordered file is $h$-sorted, the result is $k$-ordered.

Node: 5.2.1-thm-keep-ordered · Lean: not yet stated

The order for the gap $k$ survives every later pass, so a file in the course of Shellsort is ordered for all earlier gaps. For the $2$-ordered file $3,9,4,10,8,12,9$, the $3$-sort has the chains $(3,10,9)$, $(9,8)$, $(4,12)$, which sort to $(3,9,10)$, $(8,9)$, $(4,12)$. The file becomes $3,8,4,9,9,12,10$, and it is still $2$-ordered: $3\le4\le9\le10$ and $8\le9\le12$. The sorted file $1,2,3,4$ is $k$-ordered for each $k$, and every $h$-sort leaves it unchanged.

*Proof.* The idea is that a $k$-order relates two chains, and the lemma says that sorting the chains keeps the relation. Let $k>0$ and take a position $i$ with $i+k\le N$. Let $a$ and $b$ in $1..h$ be the residues of $i$ and $i+k$ modulo $h$, and let $x=(x_1,x_2,\ldots)$ be the chain of residue $a$ and $z=(z_1,z_2,\ldots)$ the chain of residue $b$, before the sort. Put $c=(a+k-b)/h$, an integer. Since $k>0$ and $a-b>-h$, $c\ge0$. Position $a+(t-1)h$ of $x_t$ plus $k$ is $b+(t-1+c)h$, the position of $z_{t+c}$. So $k$-order gives $x_t\le z_{t+c}$ whenever $z_{t+c}$ exists.

Every $z_u$ with $u>c$ is of this form. Indeed its position $b+(u-1)h\le N$, and minus $k$ it is $a+(u-c-1)h$, which is at least $a$ and below $N$, so $x_{u-c}$ exists. Let $r$ be the length of $z$ minus $c$. Then $x_t\le z_{t+c}$ for $t\le r$, and $x$ may have more elements than $r$. By the Lemma, with the roles $y=x$, $x=z$ and $m=c$, the sorted chains obey $x'_j\le z'_{c+j}$ for $j\le r$. The position $i$ is the position of some $x'_j$ after the sort, and $i+k$ is the position of $z'_{j+c}$ in the other chain, with the same $j$ by the computation above. So the new file has $K'_i\le K'_{i+k}$. $\square$

Theorem K says that a pass does not spoil earlier work. How much work a pass still has to do is a question about means, and the next theorem answers it for the simplest case of two passes.

**Theorem C5.5.2.1.12 (the mean cost of two passes, TAOCP Section 5.2.1, Theorem H, in an explicit form).** Let a random file of $N$ distinct keys be $h$-sorted and then $1$-sorted. Write $N=qh+r$ with $0\le r<h$. The $h$-sort makes on average $\sum_c l_c(l_c-1)/4$ moves, where the $r$ chains of length $q+1$ and the $h-r$ chains of length $q$ give $r(q+1)q/4+(h-r)q(q-1)/4$. The $1$-sort then makes on average $$f(N,h)=\binom r2\frac{A_{2q+2}}{\binom{2q+2}{q+1}}+r(h-r)\frac{A_{2q+1}}{\binom{2q+1}{q}}+\binom{h-r}2\frac{A_{2q}}{\binom{2q}{q}}$$ moves, where $A_m=\lfloor m/2\rfloor2^{m-2}$ is the total number of inversions of the $2$-ordered permutations of $m$ elements, and $A_m=0$ for $m<2$.

Node: 5.2.1-thm-average-h-ordered · Lean: not yet stated

The plan of the proof has three steps. The $h$-sort of a uniform random file gives a uniform random $h$-ordered permutation. The inversions of an $h$-ordered permutation are the inversions between pairs of chains. Each pair of chains is a $2$-ordered permutation, and the number of such permutations and their total inversions are known.

*Proof.* The set of files with a given multiset of chain contents that sort to the same $h$-ordered permutation has one member for each choice of the order of each chain, and this number is the same for every $h$-ordered permutation, namely $\prod_c l_c!$. So the result of the $h$-sort is uniform among the $h$-ordered permutations, and the number of moves of the $h$-sort is the sum over chains of the mean $l(l-1)/4$.

The $1$-sort makes as many moves as the $h$-ordered permutation has inversions. There is none inside a chain. Take two chains with residues $a<b$ and lengths $l_a,l_b$. The relative order of their values is a uniform choice among the $\binom{l_a+l_b}{l_a}$ interleavings. The positions are $a+ih$ and $b+jh$, and $a+ih<b+jh$ exactly when $i\le j$. So the order of positions alternates $a_0,b_0,a_1,b_1,\ldots$, and the values of the two chains in this order form a $2$-ordered permutation of $l_a+l_b$ elements. These permutations are the interleavings, and there are $\binom{m}{\lfloor m/2\rfloor}$ of them for $m=l_a+l_b$, with the total $A_m$ of inversions (the formula for $A_m$ is exercise 5.2.1-14). So the mean number of inversions of the pair is $A_m/\binom m{\lfloor m/2\rfloor}$. Two chains with residues $\le r$ have $m=2q+2$, one of each kind $m=2q+1$ (the longer one has the smaller residue), and two chains with residues $>r$ have $m=2q$. Counting the pairs gives the formula. $\square$

The exact values of $f(N,h)$ are close to the leading term $\frac{\sqrt\pi}8(1-1/h)\sqrt h\,N^{3/2}$, which holds for $h\ll N$. The table compares them.

| $N$ | $h$ | $f(N,h)$ | leading term | ratio |
|---|---|---|---|---|
| 100 | 5 | 398.8 | 396.3 | 1.0063 |
| 1000 | 10 | 19965.0 | 19940.1 | 1.0013 |
| 1000 | 30 | 37104.3 | 37095.6 | 1.0002 |
| 10000 | 100 | 2196155.1 | 2193411.6 | 1.0013 |
| 100000 | 50 | 48553793.9 | 48550759.4 | 1.0001 |

The mean number of inversions of a random $2$-ordered permutation of $m$ elements is $A_m/\binom m{\lfloor m/2\rfloor}$, and its exact values are $1/2,2/3,4/3,8/5,12/5,96/35,128/35,256/63,320/63$ for $m=2,\ldots,10$. It is close to $\sqrt{\pi/128}\,m^{3/2}$: the ratio is $1.0317$ at $m=8$, $1.0020$ at $m=128$ and $1.0002$ at $m=1024$.

A small gap makes the first pass cheap and the second pass dear, and a large gap does the opposite, so a best gap exists. The mean total of the two passes is about $N^2/(4h)+\frac{\sqrt\pi}8N^{3/2}\sqrt h$. Setting the derivative in $h$ to zero gives $h=(4/\sqrt\pi)^{2/3}N^{1/3}\approx1.72N^{1/3}$. The exact optimum over all $h$ is in the table, with the total mean moves of the two passes, against the mean $N(N-1)/4$ of straight insertion.

| $N$ | best $h$ | moves of the $h$-sort | moves of the $1$-sort | total | straight insertion |
|---|---|---|---|---|---|
| 100 | 7 | 332.5 | 502.4 | 834.9 | 2475.0 |
| 1000 | 16 | 15376.0 | 26269.3 | 41645.3 | 249750.0 |
| 10000 | 36 | 691946.0 | 1292581.7 | 1984527.7 | 24997500.0 |

So two passes give a cost of order $N^{5/3}$. Three or more passes do better, and their analysis is open in general.

The mean cost needs a random file. The next theorem bounds the worst case, and it is proved from Theorem K and the Frobenius bound.

**Theorem C5.5.2.1.13 (Papernov and Stasevich, TAOCP Section 5.2.1, Theorem P).** With the gaps $h_s=2^{s+1}-1$ for $s=t-1,\ldots,0$ and $t=\lfloor\lg N\rfloor$, Shellsort makes $O(N^{3/2})$ moves and comparisons.

Node: 5.2.1-thm-papernov-stasevich · Lean: not yet stated

The proof bounds the moves of the pass for one gap $h_s$ in two ways. A trivial bound $N^2/(2h_s)+N/2$ is good for large gaps. For a small gap, the two earlier gaps $h_{s+1}$ and $h_{s+2}$ are coprime, and by the Frobenius bound an inverted pair must be close, which gives $N(8h_s+3)$. The split is at $\sqrt N$, and the sums are geometric series.

*Proof.* Write $h=h_s$. The moves of the $h$-sort are the inversions of the chains.

(a) Trivial bound. A chain has at most $N/h+1$ records, so at most $\frac12(N/h+1)(N/h)$ inversions. There are $h$ chains, so $B_s\le N^2/(2h)+N/2$.

(b) Close pairs. Let $s\le t-3$. Before the $h_s$-sort, the file was $h_{s+1}$-sorted and $h_{s+2}$-sorted before that. By the Theorem on ordered files, it is $h_{s+1}$-ordered and $h_{s+2}$-ordered. Put $u=h_{s+1}=2h+1$ and $w=h_{s+2}=4h+3$. These are coprime, since $w-2u=1$. Take positions $p<q$ with $q-p=xu+yw$, $x,y\ge0$. Then $K_p\le K_{p+u}\le\cdots\le K_q$ by $x$ steps of $u$ and $y$ steps of $w$. So an inverted pair has $q-p$ not of the form $xu+yw$. Every integer $\ge(u-1)(w-1)$ is of this form (the Frobenius bound for coprime $u,w$, exercise 5.2.1-21). So $q-p<(u-1)(w-1)=2h(4h+2)=8h^2+4h$. In a chain, $q-p=dh$, so $d<8h+4$, and each position $p$ is the left end of at most $8h+3$ inverted pairs. So $B_s\le N(8h_s+3)$.

(c) Sum. Let $G$ be the set of $s$ with $h_s\le\sqrt N$ and $s\le t-3$, and use (b) there. The gaps $2^{s+1}-1$ in $G$ sum to less than $2(\sqrt N+1)$, because the sum of $2^{j}$ for $j\le J$ is below $2^{J+1}$ and the largest gap is at most $\sqrt N$. So $\sum_G B_s\le N(16\sqrt N+16+3t)$. For every other $s$ use (a). The gaps above $\sqrt N$ at least double each time, so $\sum1/h_s<2/\sqrt N$ over them, giving $\sum N^2/(2h_s)<N^{3/2}$. The term $N/2$ adds at most $tN/2$ in all. The passes with $s>t-3$ are covered by (a). Altogether the moves are $\le N^{3/2}(16+1)+O(N\lg N)=O(N^{3/2})$. Each pass makes at most $N$ comparisons more than moves, so the comparisons are $O(N^{3/2}+N\lg N)$. $\square$

Better gap lists exist, and their analyses use the same idea as part (b) with other coprime pairs. The statements are given here without proof.

**Theorem C5.5.2.1.14 (Pratt and Incerpi-Sedgewick, TAOCP Section 5.2.1, plain statements).** (a) With the gaps $2^p3^q<N$, in decreasing order, each pass makes at most $N/2$ moves, there are about $\frac12\lg N\log_3N$ passes, and the running time is $O(N(\log N)^2)$. The proof is exercise 5.2.1-30. (b) For a real $\rho>1$, let $a_k$ be the least integer $\ge\rho^k$ coprime to $a_1,\ldots,a_{k-1}$, and set $h_0=1$, $h_s=h_{s-r}a_r$ for $\binom r2<s\le\binom{r+1}2$. Then Shellsort runs in $O(Ne^{c\sqrt{\ln N}})$ with $c=\sqrt{8\ln\rho}$. The proof is exercise 5.2.1-41.

Node: 5.2.1-thm-pratt · Lean: not yet stated

Both results rest on part (b) of the proof above: when the $g$-sort starts, the file is already $gu$-ordered and $gv$-ordered for two coprime numbers $u$ and $v$, so inverted pairs are close. In Pratt's list $u=2$ and $v=3$, and in the lists of part (b) each gap is the greatest common divisor of two earlier gaps. Pratt's list has too many passes to win for any practical $N$. Another list that is in use is $1,5,19,41,109,209,505,929,\ldots$, the union of the numbers $9\cdot4^s-9\cdot2^s+1$ for $s\ge0$ and $4^s-3\cdot2^s+1$ for $s\ge2$, for which a worst-case bound $O(N^{4/3})$ is known from the literature.

Node: 5.2.1-thm-incerpi-sedgewick · Lean: not yet stated

For $N=30$ the numbers $2^p3^q<30$ are $1,2,3,4,6,8,9,12,16,18,24,27$, twelve gaps. For $\rho=2$, the base numbers of part (b) are $a_1=2$, $a_2=5$ (since $4$ is not coprime to $2$) and $a_3=9$, and the gaps start $1;2;5,10;\ldots$.

### Algorithms and programs

The program is straight insertion with a step.

**Algorithm C5.5.2.1.15 (Shellsort, TAOCP Section 5.2.1).** Input: records $R_1,\ldots,R_N$ and gaps $g_{t-1}>\cdots>g_1>g_0=1$. Output: the records in order.

Node: 5.2.1-alg-shellsort · Lean: not yet stated

For each gap in turn, run straight insertion with the step $g$ instead of $1$.

```text
for each gap g in decreasing order, ending with 1:
    for j <- g + 1 to N:
        x <- R[j];  i <- j - g
        while i >= 1 and K(R[i]) > K(x):
            R[i + g] <- R[i];  i <- i - g
        R[i + g] <- x
```

Take the keys $89,42,55,98,93,77,13,69,41,16$ and the gaps $4,2,1$. The file has $31$ inversions, and the table gives the file after each pass with its work.

| gap | file after the pass | moves | comparisons |
|---|---|---|---|
| 4 | 41 16 13 69 89 42 55 98 93 77 | 6 | 8 |
| 2 | 13 16 41 42 55 69 89 77 93 98 | 4 | 11 |
| 1 | 13 16 41 42 55 69 77 89 93 98 | 1 | 10 |

The total is $11$ moves, against $31$ for straight insertion. Note that the gap $4$ pass already removes much of the disorder, so the last pass, with gap $1$, has one move to make. The file after the gap $2$ is $4$-ordered and $2$-ordered: $13\le55$, $16\le69$, $41\le89$, $42\le77$, and so on, as Theorem K predicts.

The invariant is that after the pass with gap $g$ the file is $g$-ordered, and by the Theorem on ordered files it stays $g'$-ordered for every earlier gap $g'$. The pass with gap $g$ is straight insertion on each chain, so each chain is sorted. The last gap is $1$, so the file is sorted.

The moves of a pass are the inversions of its chains, and the theorems above bound the cost for the gap lists that they name. Exact values for $N=8$, over all $8!$ orders, show how much the list matters.

| gaps | most moves | mean moves |
|---|---|---|
| 1 (straight insertion) | 28 | 14 |
| 3, 1 | 19 | 91/10 = 9.10 |
| 4, 2, 1 | 20 | 874/105 = 8.32 |
| 5, 3, 1 | 19 | 49/6 = 8.17 |
| 7, 3, 1 | 17 | 42/5 = 8.40 |

The gaps $4,2,1$ do worse than $5,3,1$, although they have the same number of passes: each gap divides the one before it, so chains that are separate in one pass stay separate until the last pass.

### The exercises

Exercises 8 to 10 concern the program of Shellsort: its stability, the counts of its quantities on two sample runs, and the removal of idle work when the first test fails. Exercises 11 to 15 are the lattice paths of $2$-ordered permutations, where the area between a path and the staircase counts inversions, and they end in generating functions; they are the route to the formula for $A_m$ used in Theorem C5.5.2.1.12, so exercise 14 is the one to do first. Exercises 16 to 19 are the cost of Shellsort for gaps that divide each other, and the mean of the quantity $A$ for them. Exercises 20 to 27 are the theorems of this section: Theorem K from the Lemma (20), the Frobenius bound (21, the fact used in part (b) of the proof of Theorem P), the cost of a pass when the two next gaps are coprime (23), the proof that the exponent $3/2$ cannot be lowered (24), and a lower bound for any gap list (27). Exercises 28 and 29 ask for good gap lists for given $N$, and 30 and 31 for Pratt's list. Solutions are in X3 for the exercises 16 to 30.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.2.1-8 | 10 |  | stability of Shellsort | not yet stated | not yet in X3 |
| 5.2.1-9 | 20 |  | the quantities of the program on two sample runs, and Shellsort against insertion | not yet stated | not yet in X3 |
| 5.2.1-10 | 22 | ▶ | avoiding the idle work when the first test fails | not yet stated | not yet in X3 |
| 5.2.1-11 | 10 | M | the lattice path of a $2$-ordered permutation | not yet stated | not yet in X3 |
| 5.2.1-12 | 20 | M | the area between a path and the staircase is the number of inversions | not yet stated | not yet in X3 |
| 5.2.1-13 | 16 | ▶ M | weights on horizontal segments of the lattice | not yet stated | not yet in X3 |
| 5.2.1-14 | 28 | M | the total number of inversions of $2$-ordered permutations | not yet stated | not yet in X3 |
| 5.2.1-15 | 33 | ▶ HM | generating functions of weighted lattice paths | not yet stated | not yet in X3 |
| 5.2.1-16 | 24 | M | the greatest number of inversions of an $h$-ordered permutation | not yet stated | X3, Exercise 5.2.1-16 |
| 5.2.1-17 | 21 | M | the permutation with the most moves for gaps that are powers of two | not yet stated | X3, Exercise 5.2.1-17 |
| 5.2.1-18 | 24 | HM | the asymptotic value of the sum for divisible gaps | not yet stated | X3, Exercise 5.2.1-18 |
| 5.2.1-19 | 25 | ▶ M | the mean of the quantity $A$ for divisible gaps | not yet stated | X3, Exercise 5.2.1-19 |
| 5.2.1-20 | 22 | M | Theorem K from the Lemma | not yet stated | X3, Exercise 5.2.1-20 |
| 5.2.1-21 | 25 | M | the numbers generable by two coprime integers | `TAOCP.S5_2_1.Ex21.solved` | X3, Exercise 5.2.1-21 |
| 5.2.1-22 | 30 | M | the numbers generable by $2^j-1$ for several $j$ | not yet stated | X3, Exercise 5.2.1-22 |
| 5.2.1-23 | 22 | ▶ M | moves of a pass when the two next gaps are coprime | not yet stated | X3, Exercise 5.2.1-23 |
| 5.2.1-24 | 42 | M | the exponent $3/2$ of Theorem P cannot be lowered | not yet stated | X3, Exercise 5.2.1-24 |
| 5.2.1-25 | 22 | ▶ M | permutations that are both $3$-ordered and $2$-ordered | not yet stated | X3, Exercise 5.2.1-25 |
| 5.2.1-26 | 35 | M | the inversions of a file ordered for $3$, $5$ and $7$ | not yet stated | X3, Exercise 5.2.1-26 |
| 5.2.1-27 | 41 | M | a lower bound for the worst case of any gap list | not yet stated | X3, Exercise 5.2.1-27 |
| 5.2.1-28 | 15 |  | the best gap list in the table of the section | not yet stated | X3, Exercise 5.2.1-28 |
| 5.2.1-29 | 40 |  | gaps with the least mean moves for $N=1000$ | not yet stated | X3, Exercise 5.2.1-29 |
| 5.2.1-30 | 23 | M | Pratt's list $2^p3^q$ | not yet stated | X3, Exercise 5.2.1-30 |
| 5.2.1-31 | 25 | ▶ | a program for Pratt's method | not yet stated | not yet in X3 |

### Lean

The Lean files have nothing on Shellsort or on $h$-ordered files, so the results of this part are not stated in Lean. One fact behind them is. Exercise 5.2.1-21, on the numbers generated by two coprime integers, is the Frobenius bound used in the proof of Theorem C5.5.2.1.13. It is stated as `TAOCP.S5_2_1.Ex21.statement` and proved as `TAOCP.S5_2_1.Ex21.solved`.

### Notes and history

Shell proposed the method in 1959 with the gaps $\lfloor N/2\rfloor,\lfloor N/4\rfloor,\ldots$. Hibbard proposed the gaps $2^k-1$ in 1963. Papernov and Stasevich proved the bound $O(N^{3/2})$ of Theorem C5.5.2.1.13 in 1965, and they also suggested the gaps $2^k+1$. Pratt found his list in 1969, and Incerpi and Sedgewick published their lists in 1985. Exercise 5.2.1-42 treats the mean cost for three gaps, and no general formula for the mean cost is known.
