---
title: Orientation, backward polyphase and cascade, and merge patterns
follows: "5.4.4"
nodes: [5.4.4-def-backward, 5.4.4-lem-flip, 5.4.4-lem-sync, 5.4.4-thm-parity, 5.4.4-alg-backward, 5.4.4-prop-cost, 5.4.4-alg-cascade, 5.4.4-prop-cascade, 5.4.4-def-pattern, 5.4.4-(9), 5.4.4-alg-preorder]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.4.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Orientation, backward polyphase and cascade, and merge patterns

### Overview

A tape unit that reads backwards removes the rewind between two merge phases: the phase that has just written a tape ends at the end of the tape, and the next phase can start there and read towards the beginning. The saving has a cost in the order of the keys. A run read backwards delivers its keys in the opposite order, so a merge turns an ascending run into a descending run and the other way round. Everything in this part follows from that one fact. It decides which runs must be ascending and which descending when the initial runs are written, how many runs each tape must hold, and what the merge costs.

The first question is what the flip does to the polyphase merge, whose tapes keep old runs under new ones. The answer is a rule of alternation that survives every phase, and a parity rule that says which tape ends with the sorted file. The cascade merge asks for a different repair, because its leftover runs would keep the wrong label, and copying them costs one pass per phase. Finally the order of the merges themselves can be treated as a tree, and the tree gives a bound that no pattern on $T$ tapes can beat, together with a preorder merge that stays close to it.

### The ideas

**A backward merge flips the label.** Call a run ascending (label A) or descending (label D) as it is written. Reading it backwards gives the opposite order, and all runs of one merge must reach the merge in the same order. The output is written forward in the order in which its keys came out, so a merge of A runs makes a D run and a merge of D runs makes an A run.

**Polyphase needs alternating tapes.** A tape that is not emptied in a polyphase phase keeps its old runs under the new ones, and the next phase reads those old runs. So the runs on one tape must alternate A and D from the bottom up, and the top runs of all tapes must carry the same label. One phase keeps this property.

**The parity of the counts is forced.** If every tape alternates and ends with A on top, the first run of a tape is A when its count is odd and D when it is even. The perfect distributions have exactly one odd count, except at one level out of every $T$ consecutive levels, and the odd tape is where the last run lands. The reason is the parity of the generalised Fibonacci numbers.

**Cascade copies.** A cascade phase leaves the last tape with runs that have not been merged. Forward, they stay where they are. Backward, they would keep their old label and spoil the next phase, so one-way merges copy them. Each phase then handles every run once, and the cost is the number of phases times the number of runs.

**Patterns are trees.** A merge pattern is a tree of merges. One vector per merge says which tapes give runs and which tape receives the result. The cost is the sum of the depths of the leaves, and the least such sum for trees with at most $T-1$ children per node bounds every pattern from below.

### Definitions, results and proofs

The first definition fixes what a stack of runs is and what a label means, because everything after it depends on the direction of reading.

**Definition C5.5.4.4.1 (backward reading, label of a run, TAOCP Section 5.4.4).** A tape holds a stack of runs. The run written last is on top. Writing is always forward. A backward merge reads the top run of each of $k$ input tapes starting from its last key, merges the keys in the order in which they arrive and writes the result forward as one run on top of an other tape. A run has the label A if its keys ascend from left to right as written, and the label D if they descend. A dummy run has no keys and may take either label.

Node: 5.4.4-def-backward · Lean: not yet stated

A forward merge reads keys in the order written, so a run of label A arrives ascending and the output is ascending. A backward merge reads the last key first, so a run of label A arrives descending. Take two runs on top of two tapes, $3,9,14$ and $5,8,12$, both of label A. Backward reading delivers $14,9,3$ and $12,8,5$, and a merge that always takes the larger front key outputs $14,12,9,8,5,3$, a run of label D. In the opposite case the runs $17,11,2$ and $19,10,1$ of label D arrive as $2,11,17$ and $1,10,19$. Taking the smaller front key gives $1,2,10,11,17,19$, a run of label A.

The two examples show a pattern that holds in general.

**Lemma C5.5.4.4.2 (a backward merge flips the label).** The runs that enter one backward merge must have the same label, and the output has the opposite label.

Node: 5.4.4-lem-flip · Lean: not yet stated

The key idea is that the label fixes the order of arrival, and the output order is the order of selection.

*Proof.* A run of label A arrives in descending order and a run of label D arrives in ascending order. A merge picks the front key that comes first in one common order, which is "larger first" for descending streams and "smaller first" for ascending streams. If an input of label A met an input of label D, the two streams would run in opposite directions, and no single rule would give a sorted output. Let all inputs have the label A. Then the output leaves in descending order and is written forward in that order, so it is a run of label D. For the label D the same argument gives the label A. $\square$

The first example above has A inputs and a D output, and the second has the reverse, as the lemma says.

One merge is not yet a phase. A phase makes several merges, and each merge reads the runs left by the one before it, so the labels must be followed through the whole phase.

**Lemma C5.5.4.4.3 (alternating tapes stay in step).** Let $P=T-1$ tapes be the input tapes of a polyphase phase, with $a_1,\ldots,a_P\ge1$ runs, and let the output tape be empty. Assume that the runs of each input tape alternate in label from bottom to top and that all top runs have the same label $x$. Let $m=\min a_i$ and let the phase make $m$ merges. Then after the phase the following hold. (a) Every tape that is not empty alternates. (b) The output tape holds $m$ runs, with the label $\bar x$ at the bottom (the opposite of $x$), alternating upward. (c) All non-empty tapes have the same top label $x'$, and $x'=x$ if $m$ is even and $x'=\bar x$ if $m$ is odd.

Node: 5.4.4-lem-sync · Lean: not yet stated

The key idea is to follow the labels of the tops through the $m$ merges, where the inputs and the output flip together.

*Proof.* Merge number $1$ takes the tops of all input tapes, which have the label $x$, and writes a run of label $\bar x$. After it, each input tape that still holds a run shows the run below the old top, which has the label $\bar x$ by alternation. Merge number 2 therefore reads runs of label $\bar x$ and writes a run of label $x$. By induction merge number $j$ reads the label $x$ for odd $j$ and $\bar x$ for even $j$, and it writes the other label. So the output tape receives $\bar x,x,\bar x,\ldots$, which is (b). The inputs lose their top runs, so what is left of each input tape is a lower part of an alternating stack, which proves (a) for them. After $m$ merges the tops of the surviving input tapes have the label $x$ for even $m$ and $\bar x$ for odd $m$. The last written run of the output tape has the label $\bar x$ for odd $m$ and $x$ for even $m$, the same label. This is (c). The tape of the smallest count has become empty. $\square$

With $m=2$ and the top label A, the output holds D at the bottom and A on top, and the inputs end with A on top. Phase 1 of the second worked run below is of this kind, with the three top labels all A after the phase.

The lemma keeps the phases in step, but it does not say what label the tapes must start with. For that the counts of the perfect distributions have to be known modulo 2, and they turn out to follow a simple period.

**Theorem C5.5.4.4.4 (parity of the perfect distributions, added by the handbook).** Let $P\ge2$, $T=P+1$, and let $t_0=1$, $t_n=t_{n-1}+\cdots+t_{n-P}$ for $n\ge1$, with $t_k=0$ for $k<0$. The level-$n$ perfect distribution, for $n\ge1$, puts $a_i(n)=\sum_{j=1}^{P-i}t_{n-j}$ runs on the tape of rank $i$, where $i=0,\ldots,P-1$ and rank 0 is the largest count, and it leaves the output tape empty. Put $r=n\bmod T$. Then the following hold. (a) $t_k$ is odd if and only if $k\bmod T\in\{0,1\}$, for all $k\ge1-P$. (b) If $r\ne1$, exactly one of $a_0(n),\ldots,a_{P-1}(n)$ is odd, namely the one of rank $j^*$, where $j^*=0$ for $r=0$ and $j^*=T-r$ for $r\ge2$. If $r=1$, all $P$ counts are odd. (c) In a polyphase merge started on this distribution and continued for $n$ phases, the last run lands on the tape of rank $j^*$ for $r\ne1$, and on the tape that was empty at the start for $r=1$. (d) Give every tape the top label A. If $r\ne1$, the last run has the label A. If $r=1$, give every tape the top label D, and the last run has the label A.

Node: 5.4.4-thm-parity · Lean: not yet stated

The key idea is that the recurrence gives the parity of $t_k$ the period $T$, so each sum $a_i(n)$ contains a known number of odd terms. Every phase moves each tape up by one rank, which locates the last tape, and the number of odd phases gives the final label through Lemma C5.5.4.4.3.

*Proof.* (a) For $k\ge1$ the recurrence gives $t_{k+1}=t_k+\cdots+t_{k-P+1}=2t_k-t_{k-P}$, so $t_m\equiv t_{m-T}\pmod 2$ for all $m\ge2$. The first values are $t_0=1$, $t_1=1$, $t_j=2^{j-1}$ for $2\le j\le P$, so $t_2,\ldots,t_P$ are even, and $t_T=t_{P+1}=2^P-1$ is odd. So $t_0,\ldots,t_{T-1}$ are odd, odd, even, $\ldots$, even, and $t_T,t_{T+1}$ are odd by the congruence with $t_0,t_1$. The congruence repeats this block with the period $T$. The values $t_k=0$ for $1-P\le k\le-1$ are even, and their residues modulo $T$ are $2,\ldots,T-1$, in agreement with the rule.

(b) The term $t_{n-j}$ of $a_i(n)$ has an index $n-j\ge1-P$, because $n\ge1$ and $j\le P$. By (a) it is odd if and only if $(n-j)\bmod T\in\{0,1\}$, that is, if and only if $j\equiv r$ or $j\equiv r-1\pmod T$. In the sum for rank $i$ the number $j$ runs over $1,\ldots,P-i$, and $P-i\le T-1$, so each residue class meets this range at most once, in $j=r-1$ if $r-1\ge1$ and in $j=r$ if $1\le r\le P$. Count the odd terms for each rank.
- $r=0$: no $j$ with $1\le j\le P$ has $j\equiv0$, and $j\equiv-1$ gives $j=P$, which lies in the range only for rank 0 (where the term is $t_{n-P}$). So only the rank 0 has an odd term, and the other ranks have none.
- $r=1$: $j=1$ ($j\equiv r$) is in every range, and $j=0$ is not a term. So every rank has exactly one odd term, and all $P$ counts are odd.
- $r\ge2$: $j=r-1\ge1$ and $j=r\le P$. For rank $i$ the range is $j\le P-i$. If $P-i\ge r$, both $j=r-1$ and $j=r$ lie in it, giving two odd terms, an even count. If $P-i=r-1$, only $j=r-1$ lies in it, one odd term. If $P-i<r-1$, none does. So the odd count belongs to the rank $i$ with $P-i=r-1$, which is $i=T-r$.

(c) In the phase from level $k$ to level $k-1$ the smallest count is $a_{P-1}(k)=t_{k-1}$, so the phase makes $t_{k-1}$ merges. For $i\le P-2$ the difference is $a_i(k)-t_{k-1}=\sum_{j=2}^{P-i}t_{k-j}=a_{i+1}(k-1)$, and the output tape holds $t_{k-1}=a_0(k-1)$ runs. So a tape of rank $i\le P-2$ gets rank $i+1$, the output tape gets rank 0, and the tape of rank $P-1$ is empty and becomes the output tape. If the empty tape is given the rank $T-1$, every tape moves from the rank $\rho$ to the rank $\rho+1\pmod T$. After $n$ phases the level is 0, where only the rank 0 holds a run ($a_0(0)=t_0=1$). So the tape that held the last run started with the rank $-n\bmod T$. This is $j^*$ for $r\ne1$, and for $r=1$ it is $T-1$, the empty tape.

(d) By Lemma C5.5.4.4.3 every phase keeps the tapes in step, and the common top label flips exactly when the number of merges of the phase is odd. The phase from level $k$ to $k-1$ makes $t_{k-1}$ merges, which is odd if and only if $(k-1)\bmod T\in\{0,1\}$ by (a). So the number of flips is $f(n)=\#\{j:0\le j<n,\ j\bmod T\in\{0,1\}\}$. Write $n=qT+r$. Then $f(n)=2q+\min(r,2)$, which is even for $r\ne1$ and odd for $r=1$. So the last run has the label of the start when $r\ne1$, and the opposite label when $r=1$. $\square$

For $T=4$ ($P=3$) the numbers $t_n$ are $1,1,2,4,7,13,24,44$ and the odd ones sit at $n=0,1,4,5$, which is $n\bmod4\in\{0,1\}$. At level $n=2$ the counts are $a_0=t_2=2$, $a_1=t_1+t_0=2$, $a_2=t_1=1$, so only rank 2 is odd, and $j^*=T-2=2$.

For $T=5$ and $n=7$ one has $r=2$ and $j^*=3$. The counts are $a_0=t_7=56$, then $52$, $44$ and $a_3=t_6=29$, so only 29 is odd and the last run lands on the tape of rank 3. For $T=5$ and $n=6$ one has $r=1$ and the counts $29,27,23,15$ are all odd. With the top label D on each tape the last run, which lands on the tape that was empty, has the label A.

### Algorithms and programs

With the starting labels settled, the polyphase merge can be run as it stands, only reading backwards.

**Algorithm C5.5.4.4.5 (backward polyphase merge, TAOCP Section 5.4.4).** Input: a perfect distribution of level $n$ on $P=T-1$ tapes, with the labels of the runs set as in Theorem C5.5.4.4.4. Output: one run of label A.

Node: 5.4.4-alg-backward · Lean: not yet stated

The algorithm is the forward polyphase merge in which every merge reads its inputs backwards and writes forward. The top of every tape is where the last phase ended, so no tape is rewound. The labels decide the bottom run of each tape: A where the count is odd and D where it is even.

```text
procedure BackPolyphase(n, x0):
    # level-n counts a[0..P-1] of Theorem C5.5.4.4.4; x0 is A, or D when n mod T = 1
    for each input tape i:
        write a[i] runs, bottom to top, with alternating labels; the top run has label x0
    out <- the empty tape
    for k <- n downto 1:
        m <- t[k-1]                                  # number of merges of this phase
        repeat m times:
            read backward the top run of every input tape;
            merge them into one run (its label is the opposite one);
            write it forward on top of out
        e <- the input tape that is now empty
        the old out becomes an input tape; out <- e
    return the only run
```

At the head of the loop the input tapes hold $a_i(k)$ runs each, every tape alternates, all tops have the same label, and the output tape is empty. At the start this is the distribution. A phase keeps it by Lemma C5.5.4.4.3 and by the rank rule in the proof of Theorem C5.5.4.4.4, so when $k=0$ one run remains, with label A by part (d) of the theorem.

A small run on real keys shows the labels at work. Take $T=4$ and level $n=2$, which has the counts $(1,2,2)$ for the tapes T1, T2, T3 and $S=5$ runs. The top label is A, a tape with an odd count starts with A at the bottom and a tape with an even count starts with D, and the runs are written bottom to top.

| Moment | T1 | T2 | T3 | T4 |
|---|---|---|---|---|
| Start | A[3,9,14] | D[17,11,2] A[5,8,12] | D[19,10,1] A[4,7,16] | empty |
| After phase 1 (one merge into T4) | empty | D[17,11,2] | D[19,10,1] | D[16,14,12,9,8,7,5,4,3] |
| After phase 2 (one merge into T1) | A[1,2,3,4,5,7,8,9,10,11,12,14,16,17,19] | empty | empty | empty |

Phase 1 merges the three tops, A[3,9,14], A[5,8,12] and A[4,7,16], read backwards, into one run of label D. Phase 2 merges the three D runs, read backwards, into the sorted run of label A. The cost is $3+5=8$ run-weights, where the weight of a run is the number of initial runs below it.

Real keys hide the pattern, so the second run keeps only the labels and the weights. Take $T=4$ and level $n=3$ with $S=9$ runs. The tapes T1, T2, T3 hold $3,4,2$ runs. The count 3 of T1 is the only odd one and it has the rank 1 in the sorted list $(4,3,2)$, which agrees with $j^*=T-3=1$, so T1 is the final tape.

| Moment | T1 | T2 | T3 | T4 |
|---|---|---|---|---|
| Start | A D A | D A D A | D A | empty |
| After phase 1 (2 merges into T4, cost 6) | A | D A | empty | D3 A3 |
| After phase 2 (1 merge into T3, cost 5) | empty | D | D5 | D3 |
| After phase 3 (1 merge into T1, cost 9) | A9 | empty | empty | empty |

The labels are listed from the bottom to the top, and a subscript is the weight of a run when it is more than 1. In phase 1 the smallest count is 2, so there are $m=2$ merges. The first merge reads the three tops A, A, A and writes D3, and the second reads the three runs below them, which are D, D, D, and writes A3. After the phase the tops are A on T1, A on T2 and A on T4, as Lemma C5.5.4.4.3 says for an even $m$. In phase 2 the smallest count is 1, and the merge reads A, A and A3 and writes D5. In phase 3 it reads D, D5 and D3 and writes A9. The total cost is $6+5+9=20$.

If the number $S$ of initial runs is not a perfect number, the distribution of the next level is filled with dummy runs that have no keys. A dummy takes the label that keeps its tape alternating. Where the dummies sit changes the cost, and Exercise 5.4.4-5 asks for the best places.

The tables below suggest that the backward merge costs no more than the forward one, and the next result says why.

**Proposition C5.5.4.4.6 (the cost of the backward polyphase merge, added by the handbook).** For a perfect distribution the backward polyphase merge has the same merge cost as the forward polyphase merge on the same counts, and it has no rewinding. The forward merge also rewinds the tapes between the phases.

Node: 5.4.4-prop-cost · Lean: not yet stated

The key idea is an induction on the phases showing that all runs on one tape have the same weight, in both executions.

*Proof.* Both executions start from the same counts, and every initial run has the weight 1. Suppose that before a phase the two executions have the same count on each tape, and that on each tape all runs have one weight, the same in both executions. The phase makes $m$ merges, where $m$ is the least count on the input tapes, in both executions. Each merge takes one run from each input tape, the forward merge from the front and the backward merge from the end. Each run of tape $i$ has the weight $w_i$, so each merge writes a run of the weight $\sum_iw_i$ on the output tape, and the phase costs $m\sum_iw_i$ in both executions. After the phase the output tape holds $m$ runs of one weight, each input tape keeps runs of its old weight, and the counts are again the same in both executions. By induction every phase has the same cost in both executions, so the merge costs are equal. The rewinds of the forward merge are extra operations that the backward merge does not have. $\square$

### Tables

#### Table 1: perfect distributions of the backward polyphase merge

The counts are given with the largest first. The column "final" is the rank of the tape where the last run lands, or "empty" when it is the tape that starts empty. "Top" is the label of every top run at the start. "Forward rewind" counts the runs that the forward polyphase merge has to rewind on the same data, including the rewind of the longest tape after the distribution and the rewind of the final tape.

T=4:

| $n$ | $S$ | counts | final | top | merge cost | cost/$S$ | forward rewind |
|---|---|---|---|---|---|---|---|
| 1 | 3 | 1, 1, 1 | empty | D | 3 | 1.000 | 4 |
| 2 | 5 | 2, 2, 1 | 2 | A | 8 | 1.600 | 10 |
| 3 | 9 | 4, 3, 2 | 1 | A | 20 | 2.222 | 24 |
| 4 | 17 | 7, 6, 4 | 0 | A | 48 | 2.824 | 55 |
| 5 | 31 | 13, 11, 7 | empty | D | 107 | 3.452 | 120 |
| 6 | 57 | 24, 20, 13 | 2 | A | 232 | 4.070 | 256 |
| 7 | 105 | 44, 37, 24 | 1 | A | 492 | 4.686 | 536 |
| 8 | 193 | 81, 68, 44 | 0 | A | 1024 | 5.306 | 1105 |
| 9 | 355 | 149, 125, 81 | empty | D | 2103 | 5.924 | 2252 |

T=5:

| $n$ | $S$ | counts | final | top | merge cost | cost/$S$ | forward rewind |
|---|---|---|---|---|---|---|---|
| 1 | 4 | 1, 1, 1, 1 | empty | D | 4 | 1.000 | 5 |
| 2 | 7 | 2, 2, 2, 1 | 3 | A | 11 | 1.571 | 13 |
| 3 | 13 | 4, 4, 3, 2 | 2 | A | 28 | 2.154 | 32 |
| 4 | 25 | 8, 7, 6, 4 | 1 | A | 68 | 2.720 | 76 |
| 5 | 49 | 15, 14, 12, 8 | 0 | A | 160 | 3.265 | 175 |
| 6 | 94 | 29, 27, 23, 15 | empty | D | 361 | 3.840 | 390 |
| 7 | 181 | 56, 52, 44, 29 | 3 | A | 798 | 4.409 | 854 |
| 8 | 349 | 108, 100, 85, 56 | 2 | A | 1736 | 4.974 | 1844 |
| 9 | 673 | 208, 193, 164, 108 | 1 | A | 3728 | 5.539 | 3936 |

In each row exactly one count is odd, except in the rows with $n\bmod T=1$ where all counts are odd, as Theorem C5.5.4.4.4 says. The cost per run grows like the logarithm of $S$. For $T=4$ it grows by about 0.6 for each level, and each level multiplies $S$ by about 1.84.

### Algorithms and programs, continued

The cascade merge needs a different repair for the flip. Its phases leave runs unmerged on one tape, and these must be brought to the right label.

**Algorithm C5.5.4.4.7 (backward cascade merge with copying, TAOCP Section 5.4.4).** Input: a perfect cascade distribution on $P=T-1$ tapes, all initial runs of label A. Output: one run.

Node: 5.4.4-alg-cascade · Lean: not yet stated

A cascade phase merges $P$ ways until the shortest tape is empty, then $P-1$ ways until the next tape is empty, and so on, and the merged runs go onto the tapes that became empty. The runs left on the last tape are not merged, so they would keep the old label. The algorithm copies them to the last empty tape by one-way merges. Then every run of the file is read once and written once in each phase, and every run flips its label.

```text
procedure BackCascade(tapes):
    while more than one run is left:
        in <- the non-empty tapes, out <- an empty tape
        while |in| >= 2:
            repeat min count over in times:
                merge the tops of all tapes of in (read backward) into one run
                write it forward on top of out
            e <- a tape of in that is now empty
            remove it from in;  out <- e
        copy the runs of the last tape of in, one by one, onto out    # one-way merges
```

At the head of the outer loop all runs have the same label, because every run of the previous phase was read in a merge or a copy and so flipped. The initial label is A.

**Proposition C5.5.4.4.8 (cost of the backward cascade, added by the handbook).** If the distribution is perfect for $n$ phases, or is filled up with dummy runs to the next perfect size, the backward cascade merge of $S$ runs has the merge cost $nS$. The last run has the label A if $n$ is even. If $n$ is odd, a rewind of the input tapes before the last merge, which then reads forward, gives the label A.

Node: 5.4.4-prop-cascade · Lean: not yet stated

The key idea is that each phase moves every run exactly once, and there are $n$ phases.

*Proof.* In a phase the loop ends when no tape of the input set is left, so every run that was on a tape at the start of the phase has been read in one merge or one copy. The merge writes a run of the weight of its inputs, and the copy writes a run of the same weight, so the weight written in the phase is the total weight $S$ of the file. The dummy runs have no weight. There are $n$ phases for a perfect distribution of $n$ phases. The label flips once in each phase for every run, so after $n$ phases it is A if $n$ is even and D if $n$ is odd. In the odd case the last merge, which reads one run from each tape, is done in the forward direction after rewinding the input tapes. A forward merge does not flip the label, so the label stays A. $\square$

Take $T=4$ and the perfect distribution $(3,2,1)$ with $S=6$ runs of label A, and $n=2$ phases. In phase 1 the first three-way merge takes the tops of all three tapes and writes a run of weight 3 on T4. The second merge, now two-way, takes the tops of T1 and T2, weights 1 and 1, and writes a run of weight 2 on T3, and T2 is then empty. The tape T1 holds one run, which is copied onto T2. The weights written are $3+2+1=6$, and all three runs have the label D. Phase 2 merges the runs of weight 3, 2 and 1 into one run of weight 6, label A. The cost is $6+6=12=2\cdot6$, whereas the forward cascade merge needs no copy and costs 11 on the same data, one less.

#### Table 2: the cost of the cascade merge, forward and backward, for $T=4$

| $n$ phases | $S$ | forward cost | backward cost $nS$ |
|---|---|---|---|
| 2 | 6 | 11 | 12 |
| 3 | 14 | 38 | 42 |
| 4 | 31 | 112 | 124 |
| 5 | 70 | 315 | 350 |

The backward costs are $nS$ by Proposition C5.5.4.4.8, and the forward costs are the work of the cascade merge run on the tapes. The gap grows with $S$, since every phase copies a part of the file. For $T=4$ the sizes of the perfect distributions are $3,6,14,31,70,157,353$ for $1,2,\ldots,7$ phases.

For sizes that are not perfect, the distribution of the next perfect size is filled with dummies. The real runs fill the places of the tape with the largest count, then of the tape with the next count, and so on, each tape from the bottom, and the dummy runs take the places that are left, on the tops of the tapes. The table gives the cost, the number of runs that must be rewound for odd $n$ (the largest tape weight), and the number of phases.

| $S$ | phases | cost | rewind (runs) |
|---|---|---|---|
| 10 | 3 | 30 | 5 |
| 20 | 4 | 80 | 0 |
| 40 | 5 | 200 | 19 |
| 80 | 6 | 480 | 0 |
| 160 | 7 | 1120 | 72 |
| 320 | 7 | 2240 | 143 |

### Definitions, results and proofs, continued

A merge pattern is easier to study when it is run in reverse: start with the last run and cut it apart. In the reverse run each step takes the top run of one tape and replaces it by $k$ smaller runs, one on each of $k$ other tapes. The definition records such a run by the change it makes to the counts on the tapes.

**Definition C5.5.4.4.9 (merge pattern by vectors, TAOCP eq. 5.4.4-(2)).** A merge pattern on $T$ tapes is a sequence of integer vectors $y^{(0)},y^{(1)},\ldots,y^{(q)}$ of length $T$ with these properties. (i) $y^{(0)}$ has one entry 1 and all others 0. (ii) For $i\ge1$ the vector $y^{(i)}$ has exactly one entry $-1$, at least one entry $+1$ and all other entries 0. (iii) Every partial sum $v^{(i)}=y^{(0)}+\cdots+y^{(i)}$ has no negative entry. The entry $v^{(i)}_j$ is the number of runs on tape $j$ in the reverse run after $i$ steps. Step $i$ is the merge with the tape of the entry $-1$ as the output and the tapes of the entries $+1$ as the inputs. The final vector $v^{(q)}$ gives the initial runs, and their number $S$ is $1+\sum_{i}(\text{number of entries }+1\text{ in }y^{(i)}-1)$. The cost of the pattern is the sum over the merges of the number of initial runs below the merged run.

Node: 5.4.4-def-pattern · Lean: not yet stated

Because each tape is a stack, the counts alone fix which run is cut at each step. Step $i$ cuts the top run of the tape with $-1$ and puts the pieces on top of the tapes with $+1$, so the vectors fix the merge tree. Condition (ii) says that a merge has one output tape, and (iii) says that no tape is asked for a run that it does not hold. The cost counts one for each merge that lies above an initial run, which is the depth of its leaf in the tree.

Take $T=3$ with the tapes A, B, C and the vectors $y^{(0)}=(0,1,0)$, $y^{(1)}=(1,-1,1)$, $y^{(2)}=(-1,1,1)$. The partial sums are $(0,1,0)$, $(1,0,1)$, $(0,1,2)$, all non-negative, and the final run was on B. Step 1 cuts it into one run on A and one on C, and step 2 cuts the run of A into one run on B and one on C. So there are three initial runs, two on C and one on B. The merge order is the reverse: first merge the runs of B and the top run of C into A, then merge the run on A and the run on C into B. The cost is $2+3=5$.

The vectors $(0,1,0)$, $(1,-1,0)$ describe a copy: the final run is on B, and step 1 moves it to A, so the pattern has $S=1$ initial run and cost 1. The vectors $(0,1,0)$, $(-1,1,1)$ are not valid, because the partial sum $(-1,2,1)$ has a negative entry.

Since every pattern is a tree, a lower bound for trees is a lower bound for patterns. The tree bound is the least external path length of Section 2.3.4.5.

**Lemma C5.5.4.4.10 (the least external path length, TAOCP eq. 5.4.4-(9)).** Let $d\ge2$, $n\ge1$ and $q=\lceil\log_dn\rceil$. A tree with $n$ leaves in which every node has at most $d$ children has the sum of the depths of its leaves at least $L_d(n)=nq-\lfloor(d^q-n)/(d-1)\rfloor$, and a tree with this sum exists.

Node: 5.4.4-(9) · Lean: not yet stated

The key idea is Kraft's inequality, which turns the problem into one about the multiset of depths. Exchanges then push the depths together until they differ by at most 1, and a count shows how many leaves can lie one level higher.

*Proof.* The depths $l_1,\ldots,l_n$ of the leaves of a tree with at most $d$ children per node satisfy $\sum d^{-l_i}\le1$ (Kraft's inequality, since a node at depth $l$ takes the part $d^{-l}$ of the unit interval and the parts of different leaves do not overlap). Conversely, any integer sequence with this property is the sequence of depths of such a tree, by building the tree level by level. So the minimum of $\sum l_i$ over trees is the minimum of $\sum l_i$ over the integer sequences with $\sum d^{-l_i}\le1$.

Take a sequence of least sum. Suppose it has $l_i\ge l_j+2$. Replace $l_i$ by $l_i-1$ and $l_j$ by $l_j+1$. The sum does not change. The Kraft sum changes by $(d-1)(d^{-l_i}-d^{-l_j-1})$, which is negative since $l_i>l_j+1$, so the inequality still holds. The quantity $\sum l_i^2$ gets smaller at each such move, so after a finite number of moves all depths lie in $\{g,g+1\}$ for some $g$. Let $h=g+1$ and let $k$ leaves lie at the depth $g$ and $n-k$ at the depth $h$, with $0\le k\le n$. Kraft's inequality reads $kd^{-g}+(n-k)d^{-g-1}\le1$, which is $k(d-1)\le d^h-n$. It needs $d^h\ge n$, so $h\ge q$. The sum is $nh-k$.

If $h\ge q+1$ the sum is at least $nh-n\ge nq\ge L_d(n)$. If $h=q$ the sum is at least $nq-\lfloor(d^q-n)/(d-1)\rfloor=L_d(n)$. So the sum is never below $L_d(n)$.

For the existence take $h=q$ and $k=\lfloor(d^q-n)/(d-1)\rfloor$. Because $d^{q-1}<n$, the inequality $d^q-n<(d-1)n$ holds, so $k<n$ and $0\le k\le n$ holds, and the Kraft sum is at most 1 by the choice of $k$. By the converse of Kraft's inequality a tree with these depths exists. $\square$

For $d=2$ and $n=5$ one gets $q=3$ and $L_2(5)=15-\lfloor3/1\rfloor=12$. The depths $(2,2,2,3,3)$ have the sum 12 and the Kraft sum $3/4+2/8=1$, so a tree exists. For $d=3$ and $n=7$ one gets $q=2$ and $L_3(7)=14-\lfloor2/2\rfloor=13$, with one leaf at depth 1 and six leaves at depth 2, and the Kraft sum is $1/3+6/9=1$. For $n=1$ the tree is one leaf, $q=0$ and $L_d(1)=0$.

The bound for patterns follows at once.

**Theorem C5.5.4.4.11 (lower bound on the cost of a merge pattern, TAOCP eq. 5.4.4-(9)).** Let $T\ge3$ and let $K_T(n)$ be the least cost of a merge pattern on $T$ tapes with $n$ initial runs. Then $K_T(n)\ge nq-\lfloor((T-1)^q-n)/(T-2)\rfloor$ with $q=\lceil\log_{T-1}n\rceil$.

Node: 5.4.4-(9) · Lean: not yet stated

The key idea is that the merge tree has at most $T-1$ children per node and the cost is the sum of the leaf depths, so Lemma C5.5.4.4.10 applies with $d=T-1$.

*Proof.* In a pattern each merge has one output tape and at least one input tape, and the input tapes differ from the output tape, so a merge has at most $T-1$ inputs. The pattern is a tree whose internal nodes are the merges and whose leaves are the initial runs, and every node has at most $T-1$ children. The cost counts every merge once for each leaf below it, so it is the sum of the depths of the leaves. By Lemma C5.5.4.4.10 with $d=T-1$ this sum is at least $L_{T-1}(n)$. $\square$

For $T=3$ and $n=5$ the bound is 12, and the exact search below gives $K_3(5)=12$.

### Tables, continued

#### Table 3: the exact least cost $K_T(n)$ against the bound

The value $K_T(n)$ is the length of a shortest path in the reverse run. A state is the stack of run weights on each tape, and the start state is one run of weight $n$ on the first tape. A step takes the top run of weight $w$ of one tape, cuts it into $k$ parts of positive weights with $1\le k\le\min(T-1,w)$, and puts the parts on top of $k$ other tapes, at the cost $w$. The goal is a state in which all weights are 1. The model does not check the labels of the runs, only the stack order. The search covers every path of cost at most 60, which includes every entry.

| $n$ | $K_3(n)$ | bound | $K_4(n)$ | bound | $K_5(n)$ | bound |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| 3 | 5 | 5 | 3 | 3 | 3 | 3 |
| 4 | 9 | 8 | 6 | 6 | 4 | 4 |
| 5 | 12 | 12 | 8 | 8 | 7 | 7 |
| 6 | 16 | 16 | 11 | 11 | 9 | 9 |
| 7 | 21 | 20 | 14 | 13 | 11 | 11 |
| 8 | 25 | 24 | 17 | 16 | 14 | 14 |
| 9 | 30 | 29 | 20 | 18 | 16 | 16 |
| 10 | 34 | 34 | 24 | 22 | 19 | 18 |
| 11 | 39 | 39 | 27 | 25 | | |
| 12 | 45 | 44 | 30 | 29 | | |
| 13 | 50 | 49 | 33 | 32 | | |
| 14 | 56 | 54 | | | | |

The bound is reached for all $n\le6$ when $T=4$ and for all $n\le9$ when $T=5$. For $T=3$ it is reached at $n=1,2,3,5,6,10,11$. The gap is at most 2 in this range.

For $T=4$ and $n=12$ a pattern of cost 30 exists. Put 6 runs on T1, 4 on T2 and 2 on T3, and leave T4 empty. The merges are, in order: the tops of T1, T2, T3 onto T4 (weight 3); the top of T1 onto T4 by a one-way merge (weight 1); the tops of T1, T2, T3 onto T4 (weight 3); the tops of T1, T2, T4 onto T3 (weight $1+1+3=5$); the tops of T1, T2 onto T3 (weight 2); the tops of T1, T4, T3 onto T2 (weight $1+1+2=4$); the tops of T4, T2, T3 onto T1 (weight $3+4+5=12$). Every merge finds its runs on the tops of the tapes, and the cost is $3+1+3+5+2+4+12=30$.

### Algorithms and programs, continued

The search is exact but explodes quickly. A merge that meets the bound up to a linear term, and that needs no search, comes from the preorder numbering of a tree.

**Algorithm C5.5.4.4.12 (preorder merge, TAOCP Section 5.4.4).** Input: $S$ initial runs, all on tape A in the order in which they are written, and $T\ge3$ tapes. Output: one run on tape B.

Node: 5.4.4-alg-preorder · Lean: not yet stated

The algorithm builds a tree of least path length and calls the $d=T-1$ children of a node its line. It gives each node the name of a tape and numbers the internal nodes in preorder. Then the merges, done from the highest number down to 1, always find the run they need on top of its tape.

```text
procedure PreorderMerge(S, T):
    d <- T - 1
    # 1. a tree of least path length with S leaves and at most d children per node
    q <- (S - 2) mod (d - 1) + 2
    make S leaves of weight 1; join the q lightest nodes into one node of the sum of their weights
    repeat until one node is left: join the d lightest nodes in the same way
    # 2. name the tapes (lines)
    the root gets the line B
    for each internal node with line p, in any order:
        its children get different lines that are not p and not A, except that
        the first child gets A when p is not A
    each leaf that has a line other than A is replaced by a one-way node on that line
        with one leaf child on line A
    # 3. number and merge
    number the internal nodes 1, 2, ... in preorder
    write the S initial runs on tape A in the order of the leaves in the preorder, the first leaf at the bottom
    for j <- (number of internal nodes) downto 1:
        merge the top runs of the lines of the children of node j (these runs are on top of their tapes)
        write the result on top of the tape (line) of node j
```

The point to check is that before the merge $j$, the run of each child of node $j$ is on top of its line. Play the numbering in the reverse direction, from the node 1. When the node $i$ is cut, its children are put on tapes that differ from each other and from its own line, so each child is alone on top of its line. The node $i+1$ in the preorder is the first child of $i$, or, if $i$ has no internal child, the next sibling of the nearest ancestor that has one. In both cases it is on top of its line, because the pieces that were put on that line after it was put there belong to the subtrees of the earlier siblings, and those pieces have been cut up by then. The only pieces that stay on a line are the leaves on tape A. A node of line A that is not a root is a first child, which is cut right after its parent and before any leaf has been put on A below it, so no leaf covers a node of line A.

Take $S=5$ and $T=3$. The tree of least path length has two levels of binary joins. After step 2 the tree is the following, with the line of each node and with leaves written as $\to$ A.

| Node | Line | Children |
|---|---|---|
| 1 | B | node 2, node 5 |
| 2 | A | node 3 (line B), node 4 (line C) |
| 3 | B | leaf on A |
| 4 | C | leaf on A |
| 5 | C | leaf on A, node 6 |
| 6 | B | leaf on A, node 7 |
| 7 | C | leaf on A |

The vectors, in the order of the tapes A, B, C, are $y^{(0)}=(0,1,0)$, then for the nodes 1 to 7 in order: $(1,-1,1)$, $(-1,1,1)$, $(1,-1,0)$, $(1,0,-1)$, $(1,1,-1)$, $(1,-1,1)$, $(1,0,-1)$. The partial sums are $(0,1,0)$, $(1,0,1)$, $(0,1,2)$, $(1,0,2)$, $(2,0,1)$, $(3,1,0)$, $(4,0,1)$, $(5,0,0)$, all non-negative, and the last one has all five runs on A. The leaves at the depths $3,3,2,3,4$ in the preorder are the runs $r_1,\ldots,r_5$, written in this order on tape A. With the final label A a leaf at an odd depth has the label D and a leaf at an even depth has the label A, so the labels of $r_1,\ldots,r_5$ are D, D, A, D, A. The merges run from node 7 down to node 1:

| Merge | Reads | Writes | Label | Cost |
|---|---|---|---|---|
| 7 | $r_5$ from A | on C | D | 1 |
| 6 | $r_4$ from A, run of node 7 from C | on B | A | 2 |
| 5 | $r_3$ from A, run of node 6 from B | on C | D | 3 |
| 4 | $r_2$ from A | on C | A | 1 |
| 3 | $r_1$ from A | on B | A | 1 |
| 2 | run of node 3 from B, run of node 4 from C | on A | D | 2 |
| 1 | run of node 2 from A, run of node 5 from C | on B | A | 5 |

Every merge reads runs of the same label, as Lemma C5.5.4.4.2 requires. The total cost is $1+2+3+1+1+2+5=15$, the sum of the depths $3+3+2+3+4$. The bound of Theorem C5.5.4.4.11 is 12 and $K_3(5)=12$, so this pattern is not optimal, but it needs no search.

The cost of a pattern is the sum of the depths of the leaves, with the one-way nodes counted. Step 1 is the method of Huffman for $d$-ary trees (Exercise 2.3.4.5-10) with all weights 1, so the tree of step 1 has the least depth sum $L_d(S)$ of Lemma C5.5.4.4.10. A leaf gets a one-way node exactly when its line is not A, which is the case for every leaf that is not the first child of a node with a line other than A, and the one-way node adds 1 to the depth of this leaf only. So the cost is $L_{T-1}(S)$ plus the number of leaves whose line is not A, which is at most $L_{T-1}(S)+S$. Hence the preorder merge costs $S\log_{T-1}S+O(S)$.

#### Table 4: the cost of the preorder merge against the bound

| $T$ | $S$ | preorder cost | bound | cost$/S$ |
|---|---|---|---|---|
| 3 | 5 | 15 | 12 | 3.00 |
| 3 | 7 | 25 | 20 | 3.57 |
| 3 | 10 | 41 | 34 | 4.10 |
| 3 | 100 | 739 | 672 | 7.39 |
| 4 | 5 | 11 | 8 | 2.20 |
| 4 | 7 | 17 | 13 | 2.43 |
| 4 | 10 | 29 | 22 | 2.90 |
| 4 | 100 | 503 | 429 | 5.03 |
| 5 | 10 | 25 | 18 | 2.50 |
| 5 | 100 | 429 | 348 | 4.29 |

### The exercises

The 26 exercises of Section 5.4.4 fall into three groups. Exercises 5.4.4-1 to 5.4.4-5 and 5.4.4-11 deal with backward reading itself: the sentinel, the distributions, the placement of dummies, and why the labels must alternate in a $(T-1)$-way merge. Exercises 5.4.4-6 to 5.4.4-10 and 5.4.4-12 to 5.4.4-16 turn to merge patterns, from the vector form of a tree through the lower bound, the table of $K_T(n)$ and the preorder merge to trees that use two-way merging only. The rest, from 5.4.4-17 on, deal with the cascade, with reading in forward order, and with the stages and phases of a pattern. No solution of this section has been written yet.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.4.4-1 | 17 |  | a sentinel for reading a tape backwards | not yet stated | not yet in X3 |
| 5.4.4-2 | 20 |  | the columns of the array of distributions are nondecreasing | not yet stated | not yet in X3 |
| 5.4.4-3 | 20 | ▶ | backward polyphase gives an A run on the first tape | not yet stated | not yet in X3 |
| 5.4.4-4 | 22 | M | an ascending distribution with dummy runs | not yet stated | not yet in X3 |
| 5.4.4-5 | 23 | ▶ | merge-number strings for the backward polyphase merge | not yet stated | not yet in X3 |
| 5.4.4-6 | 07 |  | the vector form of a given tree | not yet stated | not yet in X3 |
| 5.4.4-7 | 16 |  | the tree of a given sequence of vectors | not yet stated | not yet in X3 |
| 5.4.4-8 | 23 |  | optimality of a pattern for seven runs on four tapes | not yet stated | not yet in X3 |
| 5.4.4-9 | 22 | M | the lower bound on the cost of a pattern | not yet stated | not yet in X3 |
| 5.4.4-10 | 41 |  | a table of the least cost $K_T(n)$ | not yet stated | not yet in X3 |
| 5.4.4-11 | 20 | ▶ | the labels must alternate in a $(T-1)$-way merge | not yet stated | not yet in X3 |
| 5.4.4-12 | 22 |  | the preorder merge satisfies the three conditions of a valid tree | not yet stated | not yet in X3 |
| 5.4.4-13 | 16 |  | removing one-way merges from the preorder merge | not yet stated | not yet in X3 |
| 5.4.4-14 | 40 |  | a preorder merge with $O(\log S)$ words of memory | not yet stated | not yet in X3 |
| 5.4.4-15 | 39 | M | trees for three tapes with two-way merging only | not yet stated | not yet in X3 |
| 5.4.4-16 | 46 | M | the same for more than three tapes | not yet stated | not yet in X3 |
| 5.4.4-17 | 28 | ▶ | a cascade distribution with an even number of passes | not yet stated | not yet in X3 |
| 5.4.4-18 | 38 | ▶ M | reversing a tape | not yet stated | not yet in X3 |
| 5.4.4-19 | 22 | ▶ | a binary tree that is not a three-tape tree for reading in forward order | not yet stated | not yet in X3 |
| 5.4.4-20 | 22 | ▶ | the strong forward-order condition as a rule on invalid configurations | not yet stated | not yet in X3 |
| 5.4.4-21 | 18 |  | the forward-reading tree of the pattern of Exercise 5.4.4-7 | not yet stated | not yet in X3 |
| 5.4.4-22 | 28 |  | the polyphase and cascade trees are the same forward and backward | not yet stated | not yet in X3 |
| 5.4.4-23 | 24 |  | stages of a merge pattern | not yet stated | not yet in X3 |
| 5.4.4-24 | 35 | M | an order on distributions: if $v$ gives $w$ then $w$ is below the cascade of $v$ | not yet stated | not yet in X3 |
| 5.4.4-25 | 36 | M | phases of a merge pattern | not yet stated | not yet in X3 |
| 5.4.4-26 | 46 | M | the optimum sequence of stage sizes | not yet stated | not yet in X3 |

### Lean

This part has no Lean counterpart, so its numbers rest on the proofs and the exact computations above. A formal version would need the generalised Fibonacci numbers as a function on the natural numbers, with the parity theorem proved by induction on the phases. The lower bound would use the ceiling of a logarithm, which Mathlib already provides, together with Kraft's inequality for trees, which the project does not yet state.

### Notes and history

The vector and tree forms of a merge pattern and the preorder merge are due to R. M. Karp, and the lower bound (9) is the least external path length of Section 2.3.4.5. The handbook proves the bound through that path length and finds the exact optimum by a search of its own. The parity rule of Theorem C5.5.4.4.4 and the cost $nS$ of the backward cascade merge are additions of the handbook, proved here. The oscillating sort of the next section avoids rewinding by a different method.
