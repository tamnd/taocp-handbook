---
title: "The oscillating sort, a recursive form and the criss-cross algorithm"
follows: "5.4.5"
nodes: [5.4.5-def-oscillating, 5.4.5-alg-recursion, 5.4.5-thm-cost, Algorithm 5.4.5B, 5.4.5-prop-interleave]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.4.1, C5.5.4.4]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---

## The oscillating sort: a recursive form, its cost, and the criss-cross algorithm

### Overview

All the methods of the earlier sections write all initial runs on the tapes first and merge afterwards. The oscillating sort changes this order. It reads a few runs, merges them as soon as it can, reads more runs, and so on. The tapes work as stacks, and the reading position oscillates between the end of the tape and a point near the end. No tape is rewound in the middle of the sort. The method needs a tape unit that reads backwards, and the label of each run must be chosen when the run is written, as in Section 5.4.4.

This part of the chapter gives the method in a recursive form. It proves that the cost of the merges is exactly the sum of the depths of the leaves of a chosen merge tree, so that the least external path length of Section 5.4.4 is reached for every number $S$ of runs, and it shows by a table that this beats the best pattern whose runs are all written first. It then gives the algorithm that does not know $S$ in advance, in own pseudocode, runs it by hand, and compares its cost with the bound. All tables are computed by python3.

### The ideas

**A merge of $k$ runs needs $k$ tapes with a run on top.** If the $k$ runs lie on the tops of $k$ different tapes, and the output tape is another one, the merge is possible with no rewind. In a sort that has written all runs first, the runs that must be merged first are buried at the bottom or in the middle of tapes, so the merge pattern has to respect the stack order. If the runs are written later, just before they are needed, they lie on top.

**The recursion.** To form one run of weight $S$ on a tape, form its parts one by one on the other tapes, each part by the same rule, and then merge the tops. A part of weight 1 is an initial run, which is read from the input and written on its tape at once.

**Any tree is allowed.** The recursion needs only that every node of the tree has at most $T-1$ children. The tree of the least path length is the best choice, and its cost is the lower bound of Section 5.4.4.

**The stream form.** If the number of runs is not known at the start, the tree cannot be chosen first. The criss-cross algorithm builds a fixed pattern of merges from the runs as they come, and fills up with dummy runs at the end.

### Definitions, results and proofs

**Definition C5.5.4.5.1 (oscillating sort, TAOCP Section 5.4.5).** A sort on $T$ tapes is called oscillating if the tapes are used as stacks, a merge reads the top runs of some tapes backwards and writes its result forward on top of an other tape, and initial runs are written on the tapes between merges, not all at the start. Its cost is the sum of the weights of the runs that the merges write, where the weight of a run is the number of initial runs below it.

Node: 5.4.5-def-oscillating · Lean: not yet stated

*Explanation.* The writing of the initial runs costs the same in every method, $S$ run-weights, so the comparison of methods is by the merge cost only. The restriction to stack order is the restriction of Section 5.4.4.

*Example 1.* Three tapes. Write a run on tape 1 and a run on tape 2, merge them onto tape 0, write a run on tape 1 and a run on tape 2, and merge the tops of tapes 1 and 2 onto tape 0 on top of the first merged run. Tape 0 holds two runs of weight 2. The cost so far is $2+2$.

*Example 2.* A method that writes four runs first (two on tape 1 and two on tape 2) and then merges the first run of tape 1 with the first run of tape 2 is not oscillating. The first runs lie below the second runs, so the stack order forbids this merge, and the method must rewind or read the tapes in the other direction.

**Algorithm C5.5.4.5.2 (recursive oscillating sort, added by the handbook, after the method of Sobel in TAOCP Section 5.4.5).** Input: $S\ge2$ initial runs in a stream, $T\ge3$ tapes, and a tree $\mathcal Q$ with $S$ leaves and with at most $T-1$ children for each internal node. Output: one run on tape 0.

Node: 5.4.5-alg-recursion · Lean: not yet stated

*The idea.* A call $\mathrm{Form}(v,o,l)$ builds on top of tape $o$ the run of the node $v$. The node $v$ has $k$ children. The $i$-th child is built on the tape $(o+i)\bmod T$. These $k$ tapes differ from each other and from $o$, because $k\le T-1$. Then the $k$ runs on top of these tapes are merged onto $o$. The depth $l$ of the node decides the label.

*The steps.*

```text
procedure Form(v, o, l):
    # builds the run of node v on top of tape o; the node is at depth l
    if v is a leaf:
        read the next initial run; write it on top of tape o with label A if l is even, D if l is odd
        return
    k <- number of children of v
    for i <- 1 to k:
        Form(i-th child of v, (o + i) mod T, l + 1)
    merge the top runs of the tapes (o+1) mod T, ..., (o+k) mod T, read backward,
        into one run; write it on top of tape o (its label is A if l is even, D if l is odd)
Oscillate(Q):  Form(root of Q, 0, 0)
```

*Invariant.* Let the tapes hold some stacks when $\mathrm{Form}(v,o,l)$ is called. When it returns, the stack of tape $o$ has one more run on top, and every other tape holds the stack that it had. The run on top of $o$ has the weight of $v$ and the label of the depth $l$.

*A worked run.* Take $T=3$ and $S=5$. The tree $\mathcal Q$ has root with two children, a node $a$ and a node $b$. The node $a$ has two children, a leaf and a node $c$. The node $c$ has two leaves. The node $b$ has two leaves. The depths of the leaves are $2,3,3,2,2$ and their sum is 12. The next table lists the steps in order. A tape is shown as the list of the weights of its runs from the bottom to the top. The labels of the written runs are in the column "label".

| Step | Action | Label | Tape 0 | Tape 1 | Tape 2 |
|---|---|---|---|---|---|
| 1 | write a run on tape 2 | A | | | 1 |
| 2 | write a run on tape 0 | A | 1 | | 1 |
| 3 | merge tapes 0, 2 into tape 1 | D | | 2 | |
| 4 | write a run on tape 0 | A | 1 | 2 | |
| 5 | write a run on tape 2 | D | 1 | 2 | 1 |
| 6 | write a run on tape 0 | D | 1, 1 | 2 | 1 |
| 7 | merge tapes 0, 2 into tape 1 | A | 1 | 2, 2 | |
| 8 | merge tapes 0, 1 into tape 2 | D | | 2 | 3 |
| 9 | merge tapes 1, 2 into tape 0 | A | 5 | | |

The merge of step 3 reads two runs of label A and writes a run of label D. Step 7 reads two D runs and writes an A run. Step 8 reads the run of step 4, which is A, and the run of step 7, which is A. The last step reads the runs of the steps 3 and 8, both D. The cost is $2+2+3+5=12$, and the number of runs written is 5.

*Cost.* The next theorem states it.

**Theorem C5.5.4.5.3 (cost of the recursive oscillating sort, added by the handbook).** Let $\mathcal Q$ be a tree with $S$ leaves in which each internal node has at least one and at most $T-1$ children. Algorithm C5.5.4.5.2 on $\mathcal Q$ is correct: every merge reads runs of one label from different tapes, with the run of each child on top, and the algorithm ends with one run of weight $S$ and label A on tape 0. It never rewinds. Its cost is the sum of the depths of the leaves. If $\mathcal Q$ has the least sum of leaf depths, this cost is $nq-\lfloor((T-1)^q-n)/(T-2)\rfloor$ with $n=S$ and $q=\lceil\log_{T-1}S\rceil$, which is the bound of Theorem C5.5.4.4.11.

Node: 5.4.5-thm-cost · Lean: not yet stated

*Plan.* Prove the invariant of Form by induction on the height of the node. Use it to see that each merge finds its inputs on top. Add up the weights.

*Proof.* The invariant is clear for a leaf: the call writes one run on top of tape $o$ and touches no other tape. Let $v$ be an internal node with $k$ children and assume the invariant for the children. The calls for the children $1,\ldots,k$ go to the tapes $o+1,\ldots,o+k$ (modulo $T$), which are $k$ different tapes, all different from $o$ because $k\le T-1$. The call for the child $i$ leaves every tape except $o+i$ unchanged and puts one run on top of tape $o+i$. So, after the $k$ calls, the tape $o+i$ holds its old stack with the run of the child $i$ on top, for each $i$, because a later call does not change this tape except through its own target. The merge therefore reads the runs of the children, each on top of its own tape. It removes them, so the tapes $o+1,\ldots,o+k$ are as before the calls. It writes one run on top of $o$. This proves the invariant for $v$.

The labels: a leaf at depth $l$ has the label A for even $l$ and D for odd $l$. A node at depth $l$ has children at depth $l+1$ with the other label, and a backward merge of runs with one label gives the other label (Lemma C5.5.4.4.2), so the label of the merged run is that of the depth $l$. All inputs of a merge have the same label, so the merge is possible. The root has the depth 0 and the label A. No tape is rewound, because every merge reads the top of a tape and the writes go on top.

The cost of a merge at a node is the weight of the node, which is the number of leaves below it. The sum of these weights over all internal nodes counts each leaf once for each internal node above it, which is the depth of the leaf. By Lemma C5.5.4.4.10 a tree with the least depth sum exists, with $d=T-1$ children at most, and its depth sum is the stated value. $\square$

*Check.* In the worked run the depth sum is 12, and the bound for $T=3$ and $S=5$ is $5\cdot3-\lfloor(8-5)/1\rfloor=12$. For $T=4$ and $S=7$ the tree has a root with three children, a leaf, a node with three leaves and a node with three leaves. Its cost is $3+3+7=13$, and the bound is $7\cdot2-\lfloor(9-7)/2\rfloor=13$. A program ran the recursion on the tree of the least path length for $T=3,4,5,6$ and $2\le S<150$. It checked the labels of all merges and found the cost equal to the bound in every one of the 592 cases.

**Proposition C5.5.4.5.4 (oscillating beats the pattern with all runs first, added by the handbook).** The oscillating sort can have a merge cost below the least cost $K_T(n)$ of a merge pattern whose $n$ runs are all on the tapes before the first merge.

Node: 5.4.5-prop-interleave · Lean: not yet stated

*Plan.* Compare the exact values of Table 3 of the chapter on reading tape backwards (Section 5.4.4) with the bound that the oscillating sort reaches.

*Proof.* Theorem C5.5.4.5.3 gives the bound as the cost of the oscillating sort, and Table 3 of the chapter on reading tape backwards (Section 5.4.4) lists the exact $K_T(n)$ from a complete search. In the following cases $K_T(n)$ is larger.

| $T$ | $n$ | $K_T(n)$ | oscillating cost |
|---|---|---|---|
| 3 | 4 | 9 | 8 |
| 3 | 7 | 21 | 20 |
| 3 | 8 | 25 | 24 |
| 4 | 7 | 14 | 13 |
| 4 | 9 | 20 | 18 |
| 4 | 10 | 24 | 22 |
| 5 | 10 | 19 | 18 |

The reason is that a pattern with all runs first is a pattern in which the run on the top of a tape is the next to be merged. This may force a one-way merge or a deeper leaf. The oscillating sort writes a run just before its merge. $\square$

*Check.* For $T=3$ and $n=4$ the oscillating sort writes runs 1 and 2 on tapes 2 and 0 and merges them onto tape 1. It then writes runs 3 and 4 on tapes 0 and 1 (the run on tape 1 lies on top of the merged run), merges these two tops onto tape 2, and merges tapes 1 and 2 onto tape 0. The cost is $2+2+4=8$, and the final run has the weight 4.

### Algorithms and programs

The recursive form needs the number $S$ of runs, because the tree is chosen before the first run is written. The next algorithm works on a stream of runs. When the input ends, it fills the pattern up with dummy runs, which are merged without any tape operation.

**Algorithm C5.5.4.5.5 (criss-cross oscillating sort, TAOCP Algorithm 5.4.5B, after Bencher).** Input: a stream of initial runs of unknown number, $T\ge3$ tapes, $P=T-1$. Output: one run of weight $S$ on one tape.

Node: Algorithm 5.4.5B · Lean: not yet stated

*The idea.* The algorithm keeps a level $l$ and a table $A$ with one row for each level and one entry for each tape. At each level there is a hole tape $q$, which carries no run of the level, and a target tape $r$, which receives the next merge. The entry $A[l][j]$ is $-1$ for the hole, $-2$ for the target, and otherwise the age of the run of tape $j$ at the level, which is the number of merges that have been done at the level below. After a merge the target moves to the mirror image of the old target on the other side of the hole, which is $(2q-r)\bmod T$. Seen from above, the successive targets go back and forth across the hole, which gives the name criss-cross.

*The steps.*

```text
procedure CrissCross(T):
    P <- T - 1;  l <- 0;  q <- 0;  A[0][0] <- -1
    write one initial run on every tape j <- 1 .. P                 # level 0
    loop:
        if no initial run is left:
            merge the top runs of all tapes except q into tape q     # dummies count as runs of weight 0
            stop
        # open a new level
        l <- l + 1;  r <- q;  s <- 0;  q <- (q + 1) mod T
        write one run on each of the tapes (q + j) mod T, j <- 1 .. T - 2    # P - 1 runs
        A[l][q] <- -1;  A[l][r] <- -2
        repeat:
            if A[l-1][q] != s:  leave the repeat and open a new level
            merge the top runs of all tapes except r into tape r      # P inputs
            s <- s + 1;  l <- l - 1
            A[l][r] <- s;  A[l][q] <- -1
            r <- (2 q - r) mod T
            if l = 0:  leave the repeat and go to the head of the loop
            if A[l][j] = s for every tape j other than q and r:  continue the repeat
            otherwise: leave the repeat and open a new level
```

*Invariant.* Every tape is a stack. All runs that enter one merge, except those of the final merge, have the same level, where the level of an initial run is 0 and the level of a merge result is one more than the level of its inputs. The program checked this for $T=3,\ldots,7$ and $2\le S<300$, and it found one run of weight $S$ at the end in each case. The handbook does not prove the invariant for the general table. The check is by program only. For $S=P^m$ the cost equals the bound of Theorem C5.5.4.4.11 in every checked case with $S<300$.

*A worked run.* Take $T=4$ and $S=7$, so $P=3$. The next table lists the events in order. A tape is shown as the weights of its runs from the bottom to the top.

| Event | Tape 0 | Tape 1 | Tape 2 | Tape 3 |
|---|---|---|---|---|
| write on tape 1 | | 1 | | |
| write on tape 2 | | 1 | 1 | |
| write on tape 3 | | 1 | 1 | 1 |
| write on tape 2 (level 1) | | 1 | 1, 1 | 1 |
| write on tape 3 (level 1) | | 1 | 1, 1 | 1, 1 |
| merge tapes 1, 2, 3 into tape 0 (weight 3) | 3 | | 1 | 1 |
| write on tape 3 | 3 | | 1 | 1, 1 |
| write on tape 0 | 3, 1 | | 1 | 1, 1 |
| merge tapes 0, 2, 3 into tape 1 (weight 3) | 3 | 3 | | 1 |
| input is empty: merge tapes 0, 1, 3 into tape 2 (weight 7) | | | 7 | |

The merges cost $3+3+7=13$, and the distribution writes 7 runs. The bound of Theorem C5.5.4.4.11 for $T=4$ and $S=7$ is 13, so this run is at the bound. In the final merge the runs that must be read forward have to be rewound: the program counts the weight of the longest tape that holds runs of the wrong label for the last backward merge, which is 1 here.

*Cost.* The merge cost of the algorithm equals the bound when $S$ is a power of $P$, in every checked case, and it can exceed the bound by a small amount for other $S$ (Table 1). The program found the cost never above $S\lceil\log_PS\rceil$ for $2\le S<300$ and $T=3,\ldots,6$.

### Tables

#### Table 1: cost of the criss-cross algorithm against the bound

For each $T$ the first line lists the values of $S$ up to 40 at which the cost equals the bound. The table after it gives the values at which the cost is larger, as cost / bound / rewind weight.

| $T$ | $S$ with cost equal to the bound |
|---|---|
| 3 | 2, 3, 4, 6, 8, 12, 16, 24, 32 |
| 4 | 2 to 9, 14, 15, 20, 21, 26, 27 |
| 5 | 2 to 16, 26, 27, 28, 38, 39, 40 |
| 6 | 2 to 25 |

| $T$ | $S$: cost / bound / rewind |
|---|---|
| 3 | 5: 13/12/3, 7: 21/20/4, 9: 32/29/4, 10: 36/34/4, 17: 77/70/9, 25: 125/118/16, 33: 182/167/16 |
| 4 | 10: 24/22/4, 12: 30/29/6, 16: 45/43/9, 22: 66/64/9, 28: 94/86/9, 40: 142/140/9 |
| 5 | 17: 39/36/5, 21: 51/49/9, 25: 63/62/13, 29: 79/76/16 |
| 6 | 26: 58/54/6, 30: 70/67/10, 36: 88/86/16, 40: 100/99/20 |

The cost is larger than the bound just above a power of $P$, when the algorithm has opened a new level and the later levels are not yet full. The worst relative gap in the table is at $T=3$ and $S=33$ with 182 against 167, which is 9 percent. The recursive form of Algorithm C5.5.4.5.2 has no gap, but it needs $S$ in advance.

### The exercises

The table lists the 5 exercises of Section 5.4.5. The ratings and markers come from the map, and the topic is given in one phrase. X3 has no solution of this section yet.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.4.5-1 | 22 |  | a precise algorithm for the method of Sobel | not yet stated | not yet in X3 |
| 5.4.5-2 | 24 |  | the oscillating sort of six runs with dummy runs | not yet stated | not yet in X3 |
| 5.4.5-3 | 29 | ▶ | the chart of the criss-cross algorithm for three tapes and nine runs | not yet stated | not yet in X3 |
| 5.4.5-4 | 21 |  | one of two negative assignments is superfluous | not yet stated | not yet in X3 |
| 5.4.5-5 | 25 | M | the numbers of runs that need no rewind | not yet stated | not yet in X3 |

### Lean

A search of the `TAOCP` folder of the Lean project (server3) for the oscillating sort and for tape merging finds no file for Section 5.4.5. Mathlib defines `Nat.clog`, the ceiling of the logarithm, in `Mathlib/Data/Nat/Log.lean`. The proof of Theorem C5.5.4.5.3 is an induction on the height of a tree, with a stack for each tape. The project has no model of tape stacks yet, and none of the statements of this part is stated in Lean.

### Notes and history

The section describes two versions of the oscillating sort: a recursive pattern of Sobel and a table-driven distribution of Bencher, which is the criss-cross method. The recursion of this chapter follows the first, and Algorithm C5.5.4.5.5 follows the second in its own bookkeeping. The cost of Theorem C5.5.4.5.3 and the comparison with the pattern of all runs first are added by the handbook. The section notes that the oscillating sort is hard to use on a machine with many tape units that cannot stop and start fast, which is the reason for the chapter on practical considerations that follows.
