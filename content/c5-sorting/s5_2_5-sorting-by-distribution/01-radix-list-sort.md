---
title: Radix list sort, queues and the cost of distribution
follows: "5.2.5"
nodes: [5.2.5-def-pocket, Algorithm 5.2.5R, Algorithm 5.2.5H, 5.2.5-thm-radix-correct, 5.2.5-thm-radix-cost, 5.2.5-thm-empty, Program 5.2.5R, 5.2.5-ex-bits, 5.2.5-(8), Theorem 5.2.5T]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.2.4]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Radix list sort, queues and the cost of distribution

### Overview

Most of the methods of Sections 5.2.1 to 5.2.4 decide the order of the records by comparing keys. Distribution never compares two keys at all. It reads one digit of a key and drops the record into the pile for that digit, and after one such pass for each digit the file is sorted. Punched-card sorters worked this way for decades before there were computers. The method has one surprising feature: to sort three-digit numbers, distribute first on the units digit, then on the tens, and only at the end on the hundreds, so that the digit that matters most is looked at last. Section 5.2.5 explains why this order is right, turns the idea into Algorithm 5.2.5R on linked records, which never moves a record, and works out what it costs. The running time has a single term that depends on the input, the number of empty piles met while the piles are joined, and its mean comes out exactly from a short argument with indicator variables. The section closes with two ways to do better than plain distribution: MacLaren's, which distributes on the leading digits only and leaves the rest to insertion, and Tamminen's two-level scheme, which sorts in linear mean time for almost every distribution of the keys. The reader needs linked queues (Section 2.2.3), straight insertion (Section 5.2.1), the list methods of Section 5.2.4, Stirling numbers of the second kind (Section 1.2.6), and a little probability.

### The ideas

Start with the puzzle of the order. Suppose the records are already sorted on their last $k-1$ digits, and a pass distributes them on digit $k$, counted from the right. Two records with different digits in place $k$ come out in the right order, because the piles are joined in increasing order of the digit. Two records with the same digit go into the same pile, and if the pile hands them back in the order in which they arrived, they keep the order that the earlier passes gave them, which is the order of their lower digits. So after the pass the records are sorted on their last $k$ digits. The argument uses exactly one property of a pile: it must be first in, first out. A pile that gave its records back in reverse order would reverse, inside each pile, the order that the earlier passes had built.

Why not take the most significant digit first, which seems more natural? It works, but after the first pass each pile has to be sorted on its own, and the piles multiply: two passes on decimal digits already leave a hundred groups to be kept apart. Taking the least significant digit first keeps one list from start to finish. The price is that all $p$ passes must always be made, even when the first pass has nearly sorted the file, and that price is what MacLaren's method at the end of the section tries to avoid.

On a computer the piles raise a question of space. If each pile is a block of memory, each block must be large enough for the whole file, since all the keys might share a digit. Links remove the problem. Give each record a link field and each pile a pointer to its front and a pointer to its back; then adding a record to a pile changes one link, joining the $M$ piles into one list changes at most $M-1$ more, and no record ever moves.

The cost follows at once. A pass touches each of the $N$ records once and each of the $M$ piles once, so it costs about $N+M$, and $p$ passes cost about $p(N+M)$. With keys of $t$ bits and radix $M=2^r$, the number of passes is $p=\lceil t/r\rceil$, so a larger radix means fewer passes but more piles to clear and join on each of them. The best radix therefore grows with $N$, and the model near the end of the chapter makes this exact.

### Definitions, results and proofs

The ideas above need two things made precise: what sorted means for a key made of digits, and what one pass does.

**Definition C5.5.2.5.1 (pile and lexicographic order, TAOCP Section 5.2.5).** Fix a radix $M\ge2$ and a length $p\ge1$. A key is a $p$-tuple $a=(a_1,\ldots,a_p)$ of digits $0\le a_i<M$, and $a<b$ in lexicographic order when, for some $j$, the two keys agree in the places $1,\ldots,j-1$ and $a_j<b_j$. A pile is a queue of records: records join it at the back and leave it from the front. A pass on digit $k$ takes the records in their current order, adds each one to the pile whose number is the digit $a_{p+1-k}$ of its key, and then joins the piles $0,1,\ldots,M-1$, in this order, into one list.

Node: 5.2.5-def-pocket · Lean: `TAOCP.S5_2_5.digit`, `TAOCP.S5_2_5.queues`, `TAOCP.S5_2_5.hook`

Digits are counted from the right so that pass 1 reads the last digit $a_p$ and pass $p$ reads the first digit $a_1$. Lexicographic order is the order of a dictionary: two keys are compared at the first place where they differ. When a key is the radix-$M$ representation of a number, padded with leading zeros to $p$ digits, this is simply numerical order; for instance $(1,9,0)<(2,0,0)$ because the keys first differ in place 1, and these are the numbers 190 and 200. So everything below applies to ordinary integers below $M^p$, and that is how the Lean file states it.

Now the puzzle of the order can be settled. The proof needs nothing about piles except that they are queues.

**Theorem C5.5.2.5.2 (the radix list sort is correct and stable, TAOCP Section 5.2.5).** Let a list of $N$ records with $p$-digit keys go through the passes on digits $1,2,\ldots,p$, in this order. After pass $k$ the list is sorted on the $k$ lowest digits $(a_{p+1-k},\ldots,a_p)$ in lexicographic order, and records that agree in these $k$ digits are in their original order. In particular, after pass $p$ the list is sorted, and the sort is stable.

Node: 5.2.5-thm-radix-correct · Lean: `TAOCP.S5_2_5.radix_sorted`, `TAOCP.S5_2_5.radix_perm`, `TAOCP.S5_2_5.radix_filter`

The statement carries more than the final claim, and it has to: the order that pass $k$ preserves within a pile is the order that pass $k-1$ produced, so the induction needs a hypothesis about ties as well as about sortedness.

*Proof.* Induct on $k$. Before the first pass there are no low digits to compare, all records tie, and the list is in its original order, so the claim holds for $k=0$. Suppose it holds after pass $k-1$, and take two records $u$ and $v$ whose digits in place $p+1-k$ are $d_u$ and $d_v$. This digit is the leading one among the $k$ lowest digits, so it decides the order of $u$ and $v$ unless $d_u=d_v$. If $d_u<d_v$, then $u$ goes to an earlier pile than $v$, and the join puts it first, as it should. If $d_u=d_v$, the two records share a pile, and the pile returns them in the order they had before the pass; by the induction hypothesis that is the order of their $k-1$ lowest digits, with ties in the original order. In both cases the list after pass $k$ is sorted on the $k$ lowest digits, and records that agree in all of them are still in their original order. The case $k=p$ is the theorem. $\square$

A small case shows the mechanism, and also what goes wrong without it. Take $M=3$ and the keys $(2,1),(1,2),(2,0),(1,1)$. Pass 1, on the second digit, gives $(2,0),(2,1),(1,1),(1,2)$. Pass 2, on the first digit, puts $(1,1)$ and $(1,2)$ into pile 1 in that order and $(2,0)$ and $(2,1)$ into pile 2 in that order, so the result is the sorted list $(1,1),(1,2),(2,0),(2,1)$. Now leave out pass 1. The single pass on the first digit returns $(1,2),(1,1),(2,1),(2,0)$, which is right on the leading digit and wrong in both ties, because nothing has arranged the ties yet. Piles that behave as stacks spoil the result in the same way: with the correct pass 1 but stacks in pass 2, the output is again $(1,2),(1,1),(2,1),(2,0)$. Exercise 5.2.5-4 shows how stacks can still be made to work.

So queues give correctness for free; the next question is what the passes cost, counted in the operations that a linked implementation performs.

**Theorem C5.5.2.5.3 (the cost of the radix list sort, TAOCP Section 5.2.5).** Algorithm C5.5.2.5.4 with Algorithm C5.5.2.5.5 makes $p$ passes. Each pass appends each of the $N$ records to a pile once, clears the $M$ piles, and joins them with one link change for each non-empty pile after the first, hence at most $\min(M,N)-1$ link changes. The sort uses $N$ link fields and $2M$ pile pointers, and it never moves a record.

Node: 5.2.5-thm-radix-cost · Lean: `TAOCP.S5_2_5.passSizes_eq`, `TAOCP.S5_2_5.radixCost_eq`

*Proof.* Read the counts off the two algorithms below. The inner loop of a pass visits every record once and appends it to one pile. The join looks at each of the $M$ piles once, starts the list at the first non-empty pile without changing a link, and then changes one link for each later non-empty pile; since $N$ records fill at most $N$ piles, there are at most $\min(M,N)$ non-empty piles. The records stay where they are, and only the links and the $2M$ pointers to the fronts and backs of the piles change. $\square$

For the decimal run below, with $N=8$, $M=10$ and $p=3$, the theorem predicts 24 appends, 30 pile clearings and at most 7 link changes per join. The run has 7, 6 and 7 non-empty piles, so its joins make $6+5+6=17$ link changes. Notice that the clearings outnumber the appends: with only eight records, ten piles are too many, and that imbalance is the subject of the model of the radix below.

### Algorithms and programs

Here is the sort on linked records. The pseudocode keeps two arrays of pointers, the front and the back of each pile.

**Algorithm C5.5.2.5.4 (radix list sort, TAOCP Algorithm 5.2.5R).** Input: a linked list of records with $p$-digit keys in radix $M$, with head $H$. Output: the same records linked in sorted order, with head $H$.

Node: Algorithm 5.2.5R · Lean: `TAOCP.S5_2_5.radixPass`, `TAOCP.S5_2_5.radix`, `TAOCP.S5_2_5.algR`, `TAOCP.S5_2_5.algR_sorted`

Each pass walks down the list once, cuts each record loose and appends it to the queue of its digit, and then hands the queues to Algorithm C5.5.2.5.5 to be joined. The successor of a record must be saved before its link is overwritten, which is the role of `nxt`.

```text
procedure RadixListSort(H, p, M):
    for k <- 1 to p:
        for i <- 0 to M-1:  front[i] <- NIL;  back[i] <- NIL
        r <- H
        while r != NIL:
            nxt <- link[r]
            d <- digit(key[r], k)                  # k-th digit from the right
            link[r] <- NIL
            if front[d] = NIL: front[d] <- r else link[back[d]] <- r
            back[d] <- r
            r <- nxt
        H <- HookUp(front, back, M)
    return H
```

Take $M=10$, $p=3$ and the keys $472,305,918,261,573,305',840,127$, where $305'$ is a second record with the key 305, put in to watch stability at work. The table lists the non-empty piles of each pass, front first, and the list after the join.

| Pass | Digit | Non-empty piles | Empty piles | List after the join |
|---|---|---|---|---|
| 1 | units | $0{:}\ 840$; $1{:}\ 261$; $2{:}\ 472$; $3{:}\ 573$; $5{:}\ 305,305'$; $7{:}\ 127$; $8{:}\ 918$ | 3 | $840,261,472,573,305,305',127,918$ |
| 2 | tens | $0{:}\ 305,305'$; $1{:}\ 918$; $2{:}\ 127$; $4{:}\ 840$; $6{:}\ 261$; $7{:}\ 472,573$ | 4 | $305,305',918,127,840,261,472,573$ |
| 3 | hundreds | $1{:}\ 127$; $2{:}\ 261$; $3{:}\ 305,305'$; $4{:}\ 472$; $5{:}\ 573$; $8{:}\ 840$; $9{:}\ 918$ | 3 | $127,261,305,305',472,573,840,918$ |

Two things in this table repay a second look. In pass 2 the keys 472 and 573 share pile 7, and they come out in the right order only because pass 1 had already put 472 ahead of 573; this is the induction of Theorem C5.5.2.5.2 in action. And the two records with key 305 share a pile in every pass, so each queue returns them in the order it received them, and $305$ stays ahead of $305'$ to the end, which is stability seen directly.

Nothing depends on decimal digits. With $M=4$ and $p=2$, the numbers $13,6,11,2,15,9,6',4$ are $31,12,23,02,33,21,12,10$ in base 4; pass 1 gives the piles $0{:}\ 4$, $1{:}\ 13,9$, $2{:}\ 6,2,6'$, $3{:}\ 11,15$, and pass 2 gives $0{:}\ 2$, $1{:}\ 4,6,6'$, $2{:}\ 9,11$, $3{:}\ 13,15$, so the result is $2,4,6,6',9,11,13,15$. Here no pile is ever empty, so each join makes the full $M-1=3$ link changes.

The proof of correctness is Theorem C5.5.2.5.2, read as a loop invariant: at the start of pass $k$ the list holds every record exactly once, and it is sorted on the $k-1$ lowest digits with ties in the original order. The inner loop ends because `nxt` is saved before the link of `r` changes, so `r` walks the old list from its head to NIL, one record per round; the outer loop runs $p$ times. The cost is Theorem C5.5.2.5.3; the inner loop, which reads a link, extracts a digit and appends, runs $N$ times in each pass and dominates the time when $N$ is large beside $M$.

The join is the only place where the empty piles matter, and the simplest way to deal with them is to skip them.

**Algorithm C5.5.2.5.5 (hooking up the queues, TAOCP Algorithm 5.2.5H).** Input: $M$ queues given by the arrays `front` and `back`. Output: the head of one list that holds the queues in the order $0,\ldots,M-1$.

Node: Algorithm 5.2.5H · Lean: `TAOCP.S5_2_5.hook`, `TAOCP.S5_2_5.distribute_eq`

Walk over the piles in order and remember the back of the last non-empty pile seen so far; each new non-empty pile is attached to it.

```text
function HookUp(front, back, M):
    head <- NIL;  last <- NIL
    for i <- 0 to M-1:
        if front[i] != NIL:
            if last = NIL: head <- front[i] else link[last] <- front[i]
            last <- back[i]
    return head                                  # link[last] is already NIL
```

After pass 1 of the decimal run, the non-empty piles are 0, 1, 2, 3, 5, 7 and 8. Each holds one record except pile 5, whose front is $305$ and whose back is $305'$. The function starts the list at 840 and then sets the links $840\to261$, $261\to472$, $472\to573$, $573\to305$, $305'\to127$ and $127\to918$: six link changes for seven non-empty piles. The link from $305$ to $305'$ was made when $305'$ joined pile 5, and the link out of 918 is already NIL, because the append step clears the link of every record it adds.

The invariant is this: after the step for $i$, the chain from `head` holds the piles $0,\ldots,i$ in order and ends at `last`, whose link is NIL. Each step either skips an empty pile, which leaves the chain as it was, or attaches a non-empty pile at `last` and moves `last` to the back of that pile, whose link is NIL. Because empty piles are simply skipped, an empty pile 0 needs no special case here. The join of the book starts from pile 0 without testing it, and Exercise 5.2.5-3 asks why that is still safe. The cost is $M$ tests and one link change for each non-empty pile after the first.

The running time of a pass depends on the keys through one quantity only, the number of empty piles. When the digits are random, both the mean of this number and its whole distribution can be found exactly.

**Theorem C5.5.2.5.6 (the mean number of empty piles, TAOCP Section 5.2.5).** Put $N$ records into $M$ piles so that each record chooses its pile uniformly and independently. The mean number of empty piles is $M(1-1/M)^N$. The probability of exactly $e$ empty piles is $\binom Me(M-e)!\,{N\brace M-e}M^{-N}$, where ${N\brace j}$ is the Stirling number of the second kind.

Node: 5.2.5-thm-empty · Lean: not yet stated

The mean needs nothing about the distribution, only the linearity of expectation; the distribution needs a count of the maps from records to piles that leave no pile empty.

*Proof.* Let $I_i=1$ if pile $i$ ends up empty and $I_i=0$ otherwise. Each record misses pile $i$ with probability $1-1/M$, independently of the others, so $I_i=1$ with probability $(1-1/M)^N$. The number of empty piles is $I_0+\cdots+I_{M-1}$, and its mean is the sum of the $M$ equal means, $M(1-1/M)^N$; this holds even though the $I_i$ are not independent. For the distribution, choose the $e$ empty piles in $\binom Me$ ways. The $N$ records must then fill the other $M-e$ piles with none left empty. Such a map is a partition of the records into $M-e$ nonempty blocks together with a one-to-one assignment of the blocks to the piles, so there are $(M-e)!{N\brace M-e}$ of them. All $M^N$ placements are equally likely, so dividing by $M^N$ gives the probability. $\square$

With $M=4$ and $N=4$ the mean is $4\cdot(3/4)^4=81/64\approx1.27$, and the formula gives $0,1,2,3$ empty piles with probabilities $3/32$, $9/16$, $21/64$ and $1/64$. Out of the $4^4=256$ placements these are $24$, $144$, $84$ and $4$, and two of the counts can be seen without any formula: the $24$ placements that use every pile are the $4!$ permutations, and the $4$ that use only one pile put all records in it. When there are fewer records than piles some piles must stay empty: with $M=5$ and $N=3$ at least two are empty, the probabilities of $2,3,4$ empty piles are $12/25$, $12/25$ and $1/25$, and the mean is $5\cdot(4/5)^3=64/25$.

The case of the program below, ten piles and sixteen records, is less obvious. The mean is $10\cdot0.9^{16}\approx1.853$, so even with more records than piles a pass usually leaves one or two piles empty, and it uses all ten piles with probability only about $0.070$. The table gives the exact values; in each row the probabilities of the distribution add up to 1 and their mean is $M(1-1/M)^N$.

| $M$ | $N$ | mean empty piles | probability of 0 empty | most likely number empty |
|---|---|---|---|---|
| 4 | 4 | 81/64 | 3/32 | 1 |
| 5 | 3 | 64/25 | 0 | 2 or 3 (tie, 12/25 each) |
| 10 | 16 | 1853020188851841/1000000000000000 | 10985907933/156250000000 | 2 |

These empty piles are exactly what the MIX program pays for, or rather saves on.

**Program C5.5.2.5.7 (radix list sort in MIX, TAOCP Program 5.2.5R).** Program 5.2.5R codes Algorithm 5.2.5R for $p=3$, with the three digits of a key in three one-byte fields and the two pointers $TOP$ and $BOTM$ of each pile packed into one word. Its running time is $32N+48M+38-4E$ units, where $E$ is the total number of empty piles among the piles $1,\ldots,M-1$ over the three joins.

Node: Program 5.2.5R · Lean: not yet stated

The listing itself is in the book; what matters here is how to read its timing. The join starts from pile 0 without testing it, so an empty pile 0 costs nothing and is not counted in $E$, and each other empty pile takes 4 units less than a non-empty one. The inner loop of a pass takes about $11N$ units, with five memory references and one branch per record, and with $p$ passes in place of 3 the time becomes $(11p-1)N+O(pM)$. By the argument of Theorem C5.5.2.5.6, each of the piles $1,\ldots,M-1$ is empty after a pass with probability $(1-1/M)^N$ when the digits are random, so the mean of $E$ is $3(M-1)(1-1/M)^N$, and the mean running time is
$$32N+48M+38-12(M-1)\Bigl(1-\frac1M\Bigr)^N.$$
For $N=16$ and $M=10$ the mean of $E$ is $27\cdot0.9^{16}\approx5.0032$, which saves about 20 units out of $512+480+38=1030$, so the mean time is about $1009.99$ units. The saving is never large, since $E$ lies between $3\max(M-1-N,0)$ and $3(M-1)$; the lower bound holds because a pass can put records into at most $N$ of the piles $1,\ldots,M-1$.

The formula leaves the radix free, and the cost theorem shows what is at stake: more piles, fewer passes.

**The choice of the radix (a model, TAOCP Section 5.2.5).** Let a key have $t$ bits, and let $M=2^r$ and $p=\lceil t/r\rceil$. Take the time of a pass as $11N+16M$, which is close to one third of the term $32N+48M$ of Program 5.2.5R for 3 passes. The total time is then $\lceil t/r\rceil(11N+16\cdot2^r)$.

Node: 5.2.5-ex-bits · Lean: not yet stated

For a fixed number of passes the time grows with $r$, so only the smallest $r$ that gives each number of passes is worth trying; for $t=32$ these are $r=8$ for four passes, $r=11$ for three, $r=16$ for two and $r=32$ for one. With $N=10^3$ the best choice is $r=8$, with time $60384$. With $N=10^6$ it is $r=16$, with time $24097152$, and with $N=10^9$ it is still $r=16$, with time $22002097152$. The single pass of $r=32$ never wins in this range: its $2^{32}$ piles alone cost $16\cdot2^{32}\approx6.9\times10^{10}$ units, more than three times the whole cost of two passes at $N=10^9$. When $N$ is small, the pile cost $16\cdot2^r$ decides the matter and pushes $r$ down, as the 30 clearings for 8 records in the decimal run already suggested.

Radix sorting must make all its passes even when the first pass has done most of the work. MacLaren's idea is to stop early and let a cheap method finish.

**MacLaren's method (TAOCP eq. 5.2.5(8)).** Run Algorithm C5.5.2.5.4 on the $p$ leading digits only, and finish with straight insertion on the list. The mean number of memory references per record is $\beta(N)=5p+8+\frac{2pM}{N}+\frac{N-1}{2M^p}-\frac{H_N}{N}$.

Node: 5.2.5-(8) · Lean: not yet stated

The terms pull in opposite directions. After the distribution the records are sorted on their $p$ leading digits, so only records that agree there can still be out of order. Two random records agree there with probability $M^{-p}$, and then each order is equally likely, so the mean number of inversions left for the insertion is $\binom N2/(2M^p)$, and the term $(N-1)/(2M^p)$ is twice this number per record. That term wants $M^p$ large, while the cost $2pM/N$ of the piles wants $M$ small. The table shows the compromise: for each $N$, the smallest $\beta(N)$ over $M=2^r$ and $p\le4$ with $N\le0.1M^p$.

| $N$ | best $M$ | best $p$ | $\beta(N)$ |
|---|---|---|---|
| 100 | 32 | 2 | 19.28 |
| 1000 | 128 | 2 | 18.54 |
| 10000 | 512 | 2 | 18.22 |
| $10^5$ | 1024 | 2 | 18.09 |
| $10^6$ | 8192 | 2 | 18.04 |
| $10^7$ | 32768 | 2 | 18.02 |
| $10^8$ | 131072 | 2 | 18.01 |
| $10^9$ | 524288 | 2 | 18.00 |

In every row two passes win, and $\beta(N)$ approaches $5\cdot2+8=18$. The same balance proves that the method sorts in linear mean time. For $p=2$, the term $2pM/N$ needs $M=O(N)$, and the term $(N-1)/(2M^2)$ needs $M$ of order at least $\sqrt N$. If $M$ is the power of 2 with $\sqrt N\le M<2\sqrt N$, then $2pM/N<8/\sqrt N$ and $(N-1)/(2M^2)<1/2$, so $\beta(N)<18.5+8/\sqrt N$ and the mean time is $O(N)$. The analysis assumes keys spread uniformly, though; if many keys crowd into a short interval, they share their leading digits and the insertion at the end becomes slow. Tamminen's theorem removes that weakness.

**Theorem C5.5.2.5.8 (Tamminen, TAOCP Theorem 5.2.5T).** Sort keys in $[0,1]$ in two levels: first distribute each key $K$ into bin $\lfloor KN/8\rfloor$ of $\lceil N/8\rceil$ bins; then sort a bin of at most 16 records by straight insertion, and distribute a bin of $N_k>16$ records again into about $10N_k$ bins, followed by straight insertion. There is a constant $T$ such that this method does at most $TN$ operations on the average whenever the keys are independent random numbers with a bounded Riemann-integrable density on $[0,1]$. The constant does not depend on the density.

Node: Theorem 5.2.5T · Lean: not yet stated

The handbook does not prove the theorem here; its proof is Exercise 5.2.5-18, worked in X3. The reason for the second level fits in a sentence: a bounded integrable density looks nearly flat on a short enough interval, so a bin that receives too many records is spread again on a finer scale, where the records are nearly uniform once more. Exercise 5.2.5-17 explains why MacLaren's method is used only on that second level.

### The exercises

Exercises 2 and 3 are quick and fix the two facts the algorithms rest on: stability, and why the join of the book is safe when pile 0 is empty. Exercise 4, with stacks in place of queues, is the best test of the proof of Theorem C5.5.2.5.2, and Exercise 11 counts what is lost when passes are left out, as in the small case after that theorem. Exercise 6 extends Theorem C5.5.2.5.6 to the variance, and its model of random digits gives the term in $E$ of Exercise 5, on eight-byte keys. Exercises 8 and 9 deal with negative keys, Exercises 14 and 15 are card puzzles whose answer is a counting argument, and Exercise 16 adapts the method to strings. Exercises 17 and 18 go with Tamminen's theorem, and Exercise 13, rated 40, is a project.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.2.5-1 | 20 | ▶ | N-area distribution sort and whether it improves the radix sort | not yet stated | X3, Exercise 5.2.5-1 |
| 5.2.5-2 | 13 |  | Stability of the radix list sort | `TAOCP.S5_2_5.Ex2.solved` | X3, Exercise 5.2.5-2 |
| 5.2.5-3 | 15 |  | Why hooking gives the right back pointer when pile 0 is empty | not yet stated | X3, Exercise 5.2.5-3 |
| 5.2.5-4 | 23 | ▶ | Piles kept as stacks instead of queues | `TAOCP.S5_2_5.Ex4.solved` | X3, Exercise 5.2.5-4 |
| 5.2.5-5 | 20 |  | Eight-byte keys in the MIX program | not yet stated | X3, Exercise 5.2.5-5 |
| 5.2.5-6 | 24 | M | Generating function for the number of empty piles | not yet stated | X3, Exercise 5.2.5-6 |
| 5.2.5-7 | 20 |  | Comparison with radix exchange sort | not yet stated | X3, Exercise 5.2.5-7 |
| 5.2.5-8 | 20 | ▶ | Keys in two's complement notation | `TAOCP.S5_2_5.Ex8.solved` | X3, Exercise 5.2.5-8 |
| 5.2.5-9 | 20 |  | Keys in signed magnitude notation | not yet stated | X3, Exercise 5.2.5-9 |
| 5.2.5-10 | 30 |  | Most significant digit first with linked memory | not yet stated | X3, Exercise 5.2.5-10 |
| 5.2.5-11 | 16 |  | Inversions left when some passes are omitted | `TAOCP.S5_2_5.Ex11.solved` | X3, Exercise 5.2.5-11 |
| 5.2.5-12 | 24 |  | MacLaren's in-place rearrangement | not yet stated | X3, Exercise 5.2.5-12 |
| 5.2.5-13 | 40 |  | An O(N) sort with O(sqrt N) extra memory | not yet stated | X3, Exercise 5.2.5-13 |
| 5.2.5-14 | 22 |  | Playing cards cannot be sorted into decreasing order in two passes | not yet stated | X3, Exercise 5.2.5-14 |
| 5.2.5-15 | 25 | M | The same with face-up dealing | not yet stated | X3, Exercise 5.2.5-15 |
| 5.2.5-16 | 25 | ▶ | Sorting strings in O(m+n+N) time | not yet stated | X3, Exercise 5.2.5-16 |
| 5.2.5-17 | 15 |  | Why MacLaren's method is used only on the second level of Tamminen's scheme | not yet stated | X3, Exercise 5.2.5-17 |
| 5.2.5-18 | 26 | HM | Proof of Theorem T | not yet stated | X3, Exercise 5.2.5-18 |

### Lean

The Lean file `TAOCP/V3/S5_2_5.lean` proves the heart of this chapter, Theorem C5.5.2.5.2, in a model a little different from the one above: a key is a natural number read in base $M$, least significant digit first, and a pile is a list, not a chain of links. In that model it proves that $p$ passes sort every list whose keys are below $M^p$, that the output is a permutation of the input, and that records with equal keys keep their order. The key step is the same as in the proof above: a stable pass on one digit, applied to a list sorted on the lower digits, gives a list sorted on the lower digits together with that one (`TAOCP.S5_2_5.distribute_pairwise`). The file also runs the sort on the sixteen keys of Table 1 of Section 5.2.5 and checks each pass. Because piles are lists, the cost it proves, $p(N+M)$ steps, counts appends and visits to piles rather than link changes or memory references, so it supports Theorem C5.5.2.5.3 in outline and says nothing about the timing of Program 5.2.5R. The other half of the chapter, the empty piles, the choice of the radix, MacLaren's method and Tamminen's theorem, has no Lean statement, so the numbers there rest on the proofs and the exact computations given here. Exercises 5.2.5-2, 4, 8 and 11 are proved in Lean.

### Notes and history

Distribution sorting is older than the stored-program computer: punched-card sorters dealt cards into pockets by one column at a time, and the least significant column came first. L. J. Comrie described the method in print in 1929. On a computer the obvious version gives each pile its own area, large enough for the whole file, so that $(M+1)N$ record areas are needed. H. H. Seward (1954) saw that counting the digits first fixes the size of each pile in advance, so that $2N$ record areas and $M$ counters suffice. The linked form of this chapter needs no second record area at all, at the price of a link field in each record. The two-level method and Theorem T are due to M. Tamminen.
