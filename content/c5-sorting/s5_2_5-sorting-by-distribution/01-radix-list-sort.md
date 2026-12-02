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
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Radix list sort, queues and the cost of distribution

### Overview

Sorting by distribution does not compare keys with each other. It looks at one digit of the key at a time and puts the record in a pile for that digit. Cards were sorted this way by machine long before computers. If the digits are taken from the least significant one to the most significant one, and each pass keeps the order of records that fall in the same pile, then $p$ passes sort keys of $p$ digits.

This part of the chapter defines the piles and the lexicographic order, proves that the radix list sort is correct and stable, and counts its steps. It then finds the exact mean number of empty piles, which is the only part of the running time of the book's program that depends on the input, and checks it against the Stirling-number distribution. The last section recomputes the table of MacLaren's method, which sorts only on the leading digits and finishes with insertion. The result of Tamminen on linear mean time is stated, and its proof is not given here.

### The ideas

**Piles are queues.** A pile receives records at its end and is read from its front. Linking the records of a pile in the order of arrival makes it a queue. The $M$ piles of a pass are joined into one list by $M-1$ link changes at most.

**Stability gives correctness.** After the pass on digit $k$, two records with different digit $k$ are in the order of that digit. Two records with the same digit $k$ stay in the order they had before, which is the order of their lower digits.

**Cost.** One pass moves each record once and joins $M$ piles, so it costs about $N+M$ steps. The sort costs $p(N+M)$, and the choice of $M$ trades the number of passes against the cost of the piles.

### Definitions, results and proofs

**Definition C5.5.2.5.1 (pile and lexicographic order, TAOCP Section 5.2.5).** Fix a radix $M\ge2$ and a length $p\ge1$. A key is a $p$-tuple $a=(a_1,\ldots,a_p)$ with $0\le a_i<M$. The lexicographic order is $a<b$ if and only if there is a $j$ with $a_i=b_i$ for $i<j$ and $a_j<b_j$. A pile is a queue of records: records are added at its end and the pile is read from its front. A pass on digit $k$ is the following: take the records in the current order, and add each to the pile that has the number of its digit $a_{p+1-k}$. Then join the piles $0,1,\ldots,M-1$ in this order.

Node: 5.2.5-def-pocket · Lean: `TAOCP.S5_2_5.digit`, `TAOCP.S5_2_5.queues`, `TAOCP.S5_2_5.hook` (partial)

*Explanation.* Digit $k$ counts from the right: pass 1 uses $a_p$, and pass $p$ uses $a_1$. If a key is a number in radix $M$, the lexicographic order is the order of the numbers.

*Example 1.* With $M=10$, $p=3$: $(1,9,0)<(2,0,0)$ since $1<2$ at $j=1$. Also $(3,4,5)<(3,4,7)$ with $j=3$. These are the numbers 190, 200, 345, 347.

*Example 2.* With $M=2$, $p=3$: $(0,1,1)<(1,0,0)$, the numbers 3 and 4. The keys $(1,0,1)$ and $(1,0,1)$ are equal, and neither is smaller.

**Theorem C5.5.2.5.2 (the radix list sort is correct and stable, TAOCP Section 5.2.5).** Let a list of $N$ records with $p$-digit keys be passed through the passes on digits $1,2,\ldots,p$. After pass $k$ the list is sorted on the $k$ lowest digits $(a_{p+1-k},\ldots,a_p)$ in lexicographic order, and records with equal $k$ lowest digits are in their original order. After pass $p$ the list is sorted on the key, and the sort is stable.

Node: 5.2.5-thm-radix-correct · Lean: `TAOCP.S5_2_5.radix_sorted`, `TAOCP.S5_2_5.radix_perm`, `TAOCP.S5_2_5.radix_filter`

*Plan.* Induction on $k$.

*Proof.* For $k=0$ the claim is empty. Suppose it holds after pass $k-1$. Take two records $u$ and $v$, and let $d_u,d_v$ be their digits $a_{p+1-k}$ in pass $k$. If $d_u<d_v$, then $u$ goes to a lower pile than $v$, so $u$ comes first in the joined list. In the lexicographic order on the $k$ lowest digits (the digit $a_{p+1-k}$ is the leading one), $u$ is smaller, so the order is right. If $d_u=d_v$, they go to the same pile, in the order they had in the list before the pass, because a pile is a queue. By the hypothesis that order is the order on the $k-1$ lowest digits, with ties in the original order. So the list is sorted on the $k$ lowest digits, and records with equal $k$ lowest digits are in the original order. For $k=p$ this is the claim. $\square$

*Example 1.* Keys $(2,1),(1,2),(2,0),(1,1)$ with $M=3$. Pass 1 on the second digit: pile 0 gets $(2,0)$, pile 1 gets $(2,1),(1,1)$, pile 2 gets $(1,2)$. The list is $(2,0),(2,1),(1,1),(1,2)$. Pass 2 on the first digit: pile 1 gets $(1,1),(1,2)$, pile 2 gets $(2,0),(2,1)$. The list is $(1,1),(1,2),(2,0),(2,1)$.

*Example 2.* If the first pass is skipped, the same input gives pass 2 only: pile 1 gets $(1,2),(1,1)$ and pile 2 gets $(2,1),(2,0)$. The list is $(1,2),(1,1),(2,1),(2,0)$, which is sorted on the first digit only.

**Theorem C5.5.2.5.3 (the cost of the radix list sort, TAOCP Section 5.2.5).** Algorithm C5.5.2.5.4 with Algorithm C5.5.2.5.5 makes $p$ passes. Each pass makes $N$ appends to piles and at most $M-1$ link changes to join the piles, and it clears $M$ piles. The sort needs $N$ link fields and $2M$ pile pointers, and it moves no record.

Node: 5.2.5-thm-radix-cost · Lean: `TAOCP.S5_2_5.passSizes_eq`, `TAOCP.S5_2_5.radixCost_eq` (partial)

*Proof.* The count follows from the steps of the two algorithms: each record is appended once per pass, the join looks at each of the $M$ piles once and changes one link for each non-empty pile after the first, and no record is copied. $\square$

*Example 1.* $N=8$, $M=10$, $p=3$ (the hand run below): 24 appends, at most $27$ link changes for joins, 30 pile clearings.

*Example 2.* $N=8$, $M=4$, $p=2$: 16 appends, at most 6 joins, 8 clearings.

### Algorithms and programs

**Algorithm C5.5.2.5.4 (radix list sort, TAOCP Algorithm 5.2.5R).** Input: a linked list of records with $p$-digit keys in radix $M$, with head $H$. Output: a list in sorted order, with head $H$.

Node: Algorithm 5.2.5R · Lean: `TAOCP.S5_2_5.radixPass`, `TAOCP.S5_2_5.radix`, `TAOCP.S5_2_5.algR`, `TAOCP.S5_2_5.algR_sorted` (partial)

*The idea.* In each pass walk down the list once and append each record to the queue of its digit. Then join the queues.

*The steps.*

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

*A worked run.* Take $M=10$, $p=3$ and the keys $472,305,918,261,573,305',840,127$ (the key $305'$ is a second record with the key 305, to show stability). Pass 1 on the units digit: the piles are $0:\ 840$; $1:\ 261$; $2:\ 472$; $3:\ 573$; $5:\ 305,305'$; $7:\ 127$; $8:\ 918$ (3 piles are empty). The list is $840,261,472,573,305,305',127,918$. Pass 2 on the tens digit: $0:\ 305,305'$; $1:\ 918$; $2:\ 127$; $4:\ 840$; $6:\ 261$; $7:\ 472,573$ (4 empty). The list is $305,305',918,127,840,261,472,573$. Pass 3 on the hundreds digit: $1:\ 127$; $2:\ 261$; $3:\ 305,305'$; $4:\ 472$; $5:\ 573$; $8:\ 840$; $9:\ 918$ (3 empty). The result is $127,261,305,305',472,573,840,918$. The records $305$ and $305'$ keep their order.

A second run with $M=4$, $p=2$ and the keys $13,6,11,2,15,9,6',4$, written in base 4 as $31,12,23,02,33,21,12',10$. Pass 1 on the second digit: $0:\ 4$; $1:\ 13,9$; $2:\ 6,2,6'$; $3:\ 11,15$. Pass 2 on the first digit: $0:\ 2$; $1:\ 4,6,6'$; $2:\ 9,11$; $3:\ 13,15$. The result is $2,4,6,6',9,11,13,15$.

*Correctness.* Invariant: at the start of pass $k$, the list holds every record once, and it is sorted on the $k-1$ lowest digits with ties in the original order. Theorem C5.5.2.5.2 proves that the invariant holds for $k+1$.

*Cost.* See Theorem C5.5.2.5.3. The inner loop is $N$ steps of: read a link, extract a digit, append.

**Algorithm C5.5.2.5.5 (hooking up the queues, TAOCP Algorithm 5.2.5H).** Input: $M$ queues with arrays `front` and `back`. Output: the head of one list that has the queues in the order $0,\ldots,M-1$.

Node: Algorithm 5.2.5H · Lean: `TAOCP.S5_2_5.hook`, `TAOCP.S5_2_5.distribute_eq` (partial)

*The idea.* Walk over the piles in order, and join the back of the last non-empty pile to the front of the next non-empty pile.

*The steps.*

```text
function HookUp(front, back, M):
    head <- NIL;  last <- NIL
    for i <- 0 to M-1:
        if front[i] != NIL:
            if last = NIL: head <- front[i] else link[last] <- front[i]
            last <- back[i]
    return head                                  # link[last] is already NIL
```

*A worked run.* The piles of pass 1 above have the fronts and backs $0:\ (840,840)$, $1:\ (261,261)$, $2:\ (472,472)$, $3:\ (573,573)$, $5:\ (305,305')$, $7:\ (127,127)$, $8:\ (918,918)$. The head is 840. The links set are $840\to261\to472\to573\to305$ (the front of pile 5), then $305'\to127$, $127\to918$. That is 6 link changes for 7 non-empty piles.

*Correctness.* Invariant: after the step for $i$, the chain from `head` holds the piles $0..i$ in order, ends at `last`, and `link[last]` is NIL. A pile that is empty is skipped, so the case where pile 0 is empty needs no special code.

*Cost.* $M$ tests and one link change for each non-empty pile except the first.

**Theorem C5.5.2.5.6 (the mean number of empty piles, TAOCP Section 5.2.5).** Put $N$ records into $M$ piles so that each record chooses its pile uniformly and independently. The mean number of empty piles is $M(1-1/M)^N$. The probability of exactly $e$ empty piles is $\binom Me(M-e)!\,{N\brace M-e}M^{-N}$, where ${N\brace j}$ is the Stirling number of the second kind.

Node: 5.2.5-thm-empty · Lean: not yet stated

*Plan.* Indicator variables for the mean, and a count of onto maps for the distribution.

*Proof.* Let $I_i$ be 1 if pile $i$ is empty. The probability is $(1-1/M)^N$, since each record avoids pile $i$ with probability $1-1/M$. The mean of $\sum I_i$ is the sum of the means $M(1-1/M)^N$. For the distribution: choose which $e$ piles are empty in $\binom Me$ ways. The $N$ records must then map onto the other $M-e$ piles, with every pile non-empty. The number of onto maps from $N$ records to $j$ piles is $j!{N\brace j}$. Divide by $M^N$. $\square$

*Example 1.* $M=4$, $N=4$: the mean is $4\cdot(3/4)^4=81/64$. The probabilities of $0,1,2,3$ empty piles are $3/32,\ 9/16,\ 21/64,\ 1/64$. Brute force over the $4^4=256$ assignments gives the counts $24,144,84,4$ of $256$, which are the same fractions.

*Example 2.* $M=5$, $N=3$: the mean is $5\cdot(4/5)^3=64/25$. The probabilities of $2,3,4$ empty piles are $12/25,\ 12/25,\ 1/25$.

*Check.* The mean for $M=10$, $N=16$ is $10\cdot0.9^{16}=1.853$. The sum of the probabilities of the distribution for $M=10$, $N=16$ is exactly 1, checked with fractions.

**Program C5.5.2.5.7 (radix list sort in MIX, TAOCP Program 5.2.5R).** The book writes the algorithm for $p=3$ with the three digits in three one-byte fields, with $TOP$ and $BOTM$ of each pile packed in one word. This chapter does not copy the listing. Its time is $32N+48M+38-4E$ units, where $E$ is the total number of empty piles among the piles $1,\ldots,M-1$ over the three joins. The join starts from pile 0 and never tests whether pile 0 is empty, so an empty pile 0 costs no time. Each of the 3 passes takes about $11N$ for the inner loop, which has five memory references and one branch. A version with $p$ passes takes $(11p-1)N+O(pM)$.

Node: Program 5.2.5R · Lean: not yet stated

*Check.* The formula $32N+48M+38-4E$ is the sum of the execution counts of the lines times their costs. By the argument of Theorem C5.5.2.5.6, a given pile is empty with probability $(1-1/M)^N$ for random digits, so the mean of $E$ is $3(M-1)(1-1/M)^N$ and the mean time is $32N+48M+38-12(M-1)(1-1/M)^N$. For $N=16$ and $M=10$ the mean of $E$ is $27\cdot0.9^{16}=5.0032$, and the mean time is $512+480+38-20.01=1009.99$ units. The least value of $E$ is $3\max(M-1-N,0)$, since at most $N$ of the piles $1,\ldots,M-1$ get a record in a pass.

**The choice of the radix (a model, TAOCP Section 5.2.5).** Let a key have $t$ bits, and let $M=2^r$ and $p=\lceil t/r\rceil$. Take the time per pass as $11N+16M$, which is close to one third of the book's formula $32N+48M$ for 3 passes. The total time is $\lceil t/r\rceil(11N+16\cdot2^r)$.

Node: 5.2.5-ex-bits · Lean: not yet stated

For $t=32$ the best values of $r$ are: $N=10^3$: $r=8$ (time $60384$); $N=10^6$: $r=16$ (time $24097152$); $N=10^9$: $r=16$ (time $22002097152$). A large $r$ makes few passes and many piles, and the pile cost $16\cdot2^r$ then dominates when $N$ is small.

**MacLaren's method (TAOCP eq. 5.2.5(8)).** Run Algorithm C5.5.2.5.4 on the $p$ leading digits only, and finish with straight insertion on the list. The book gives the mean number of memory references per record as $\beta(N)=5p+8+\frac{2pM}{N}+\frac{N-1}{2M^p}-\frac{H_N}{N}$.

Node: 5.2.5-(8) · Lean: not yet stated

Table 2 recomputes the best $M$ (a power of 2) and $p$ for the condition $N\le0.1M^p$ and agrees with the table of the book in each column. For $p=2$ the term $2pM/N$ needs $M=O(N)$ and the term $(N-1)/(2M^2)$ needs $M$ of order at least $\sqrt N$. If $M$ is the power of 2 with $\sqrt N\le M<2\sqrt N$, then $2pM/N<8/\sqrt N$ and $(N-1)/(2M^2)<1/2$, so $\beta(N)<18.5+8/\sqrt N$ and the mean time is $O(N)$.

**Theorem C5.5.2.5.8 (Tamminen, TAOCP Theorem 5.2.5T).** Statement only. There is a constant $T$ such that a two-level distribution sort (a first distribution of each key $K$ into bin $\lfloor KN/8\rfloor$ of $\lceil N/8\rceil$ bins, then straight insertion for a bin of at most 16 records, and for a bin of $N_k>16$ records a second distribution into about $10N_k$ bins followed by straight insertion) does at most $TN$ operations on the average, if the keys are independent random numbers with a bounded Riemann-integrable density on $[0,1]$. The constant does not depend on the density. The proof is Exercise 5.2.5-18, and it is not given here.

Node: Theorem 5.2.5T · Lean: not yet stated

### Tables

#### Table 1: the empty piles of the distribution

Computed with fractions from Theorem C5.5.2.5.6. The mean equals $M(1-1/M)^N$ in each row.

| $M$ | $N$ | mean empty piles | probability of 0 empty | most likely number empty |
|---|---|---|---|---|
| 4 | 4 | 81/64 | 3/32 | 1 |
| 5 | 3 | 64/25 | 0 | 2 or 3 (tie, 12/25 each) |
| 10 | 16 | 1853020188851841/1000000000000000 | 10985907933/156250000000 | 2 |

#### Table 2: MacLaren's method

For each $N$, the smallest $\beta(N)$ over $M=2^r$ and $p\le4$ with $N\le0.1M^p$.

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

### The exercises

The table lists the 18 exercises of Section 5.2.5. The ratings and markers come from the map. The Topic column gives the subject in one phrase. X3 has no solution of this section yet.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.2.5-1 | 20 | ▶ | N-area distribution sort and whether it improves the radix sort | not yet stated | not yet in X3 |
| 5.2.5-2 | 13 |  | Stability of the radix list sort | `TAOCP.S5_2_5.Ex2.solved` | not yet in X3 |
| 5.2.5-3 | 15 |  | Why hooking gives the right back pointer when pile 0 is empty | not yet stated | not yet in X3 |
| 5.2.5-4 | 23 | ▶ | Piles kept as stacks instead of queues | `TAOCP.S5_2_5.Ex4.solved` | not yet in X3 |
| 5.2.5-5 | 20 |  | Eight-byte keys in the MIX program | not yet stated | not yet in X3 |
| 5.2.5-6 | 24 | M | Generating function for the number of empty piles | not yet stated | not yet in X3 |
| 5.2.5-7 | 20 |  | Comparison with radix exchange sort | not yet stated | not yet in X3 |
| 5.2.5-8 | 20 | ▶ | Keys in two's complement notation | `TAOCP.S5_2_5.Ex8.solved` | not yet in X3 |
| 5.2.5-9 | 20 |  | Keys in signed magnitude notation | not yet stated | not yet in X3 |
| 5.2.5-10 | 30 |  | Most significant digit first with linked memory | not yet stated | not yet in X3 |
| 5.2.5-11 | 16 |  | Inversions left when some passes are omitted | `TAOCP.S5_2_5.Ex11.solved` | not yet in X3 |
| 5.2.5-12 | 24 |  | MacLaren's in-place rearrangement | not yet stated | not yet in X3 |
| 5.2.5-13 | 40 |  | An O(N) sort with O(sqrt N) extra memory | not yet stated | not yet in X3 |
| 5.2.5-14 | 22 |  | Playing cards cannot be sorted into decreasing order in two passes | not yet stated | not yet in X3 |
| 5.2.5-15 | 25 | M |
 The same with face-up dealing | not yet stated | not yet in X3 |
| 5.2.5-16 | 25 | ▶ | Sorting strings in O(m+n+N) time | not yet stated | not yet in X3 |
| 5.2.5-17 | 15 |  | Why MacLaren's method is used only on the second level of Tamminen's scheme | not yet stated | not yet in X3 |
| 5.2.5-18 | 26 | HM | Proof of Theorem T | not yet stated | not yet in X3 |

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V3/S5_2_5.lean`, in the namespace `TAOCP.S5_2_5`. It has no `sorry`. A record has a natural number as key, read in base $M$ with the least significant digit first (`TAOCP.S5_2_5.digit`), and a pile is a list. One pass puts the records into queues and hooks the queues together (`TAOCP.S5_2_5.queues`, `TAOCP.S5_2_5.hook`, `TAOCP.S5_2_5.distribute`, `TAOCP.S5_2_5.radixPass`), and `TAOCP.S5_2_5.radix` makes $p$ passes. A pass is a stable permutation (`TAOCP.S5_2_5.distribute_perm`, `TAOCP.S5_2_5.distribute_filter`), and `TAOCP.S5_2_5.distribute_pairwise` is the key step of the correctness proof. For keys below $M^p$ the result is sorted, a permutation of the input, and stable (`TAOCP.S5_2_5.radix_sorted`, `TAOCP.S5_2_5.radix_perm`, `TAOCP.S5_2_5.radix_filter`). The cost is $p$ passes of $N$ records, and `TAOCP.S5_2_5.radixCost_eq` gives $p(N+M)$ steps. Table 1 of the book is checked by `TAOCP.S5_2_5.table1_sorted`. The Node lines with "partial" are weaker than the item: the keys are numbers and not digit tuples, and the cost counts steps of a list model, not links and memory references. Exercises 5.2.5-2, 4, 8 and 11 are stated and proved (`TAOCP.S5_2_5.Ex2.solved`, `TAOCP.S5_2_5.Ex4.solved`, `TAOCP.S5_2_5.Ex8.solved`, `TAOCP.S5_2_5.Ex11.solved`, files in `TAOCP/Solutions/S5_2_5/`). They use `TAOCP.S5_2_5.algR`, `TAOCP.S5_2_5.stackRadix` and `TAOCP.S5_2_5.radixSigned`. Left out: the linked representation, the MIX program, the mean number of empty piles, MacLaren's method, Tamminen's theorem, and the other exercises.

### Notes and history

Card sorting machines used this principle before computers. The first published reference is by L. J. Comrie (1929). H. H. Seward (1954) showed that in a computer it needs only $2N$ record areas and $M$ count fields, not $(M+1)N$ areas. The linked form with queues, used in this chapter, needs no second record area. The two-level method with Theorem T is by M. Tamminen.
