---
title: Dummy runs and the polyphase algorithm
follows: "5.4.2"
nodes: [5.4.2-def-padded, 5.4.2-thm-dummy-cost, 5.4.2-alg-horizontal, 5.4.2-alg-polyphase]
sources: [Knu98]
reads_with: []
requires: [P3, P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Dummy runs and the polyphase algorithm

### Overview

The perfect totals $t_n$ are sparse. For $T=4$ they are $1,3,5,9,17,31,57,\ldots$, and an input of $S=14$ runs is not among them. The remedy is to pad the input with dummy runs, which are empty runs that cost nothing to read, until the total is the next perfect total; the merge then runs unchanged. This part asks where the dummies should go, and what the whole method costs when they are placed well. It uses the perfect distributions and the merge numbers of Part 1.

### The ideas

A dummy is a place holder. A perfect distribution has $t_n$ places, and if $S<t_n$ the surplus places hold dummy runs; the counts, and with them the phase structure, are not disturbed.

A dummy costs nothing and a real run costs a read. When a group is merged, the result is a dummy if all its members are dummies, and otherwise it is a real run made of the real members, while the dummies vanish. Each real run in the group is read once.

So the cost is a sum. By Theorem C5.5.4.2.4 each place has a merge number, the number of phases that read the run in it; a dummy place adds nothing, and the cost is the sum of the merge numbers of the real places. To make it small, the dummies belong on the places with the largest merge numbers.

The level is a second choice. A higher level has more places, and some of its merge numbers are larger, but it also has more small ones, so the least level that holds $S$ runs is not always the best. The tables below show cases in which a higher level costs less.

### Definitions, results and proofs

The cost of a placement of dummies needs a definition of work that treats dummies and real runs differently.

**Definition C5.5.4.2.7 (padded distribution and its work, TAOCP Section 5.4.2).** Let $T\ge3$, $p=T-1$, and let $S\le t_n$ for a level $n\ge1$. A padded distribution of level $n$ for $S$ runs is the perfect distribution of level $n$ in which exactly $S$ places hold real runs and the other $t_n-S$ places hold dummy runs. A phase works as in Definition C5.5.4.2.1, with these rules for a group: if every member is a dummy, the output is a dummy, and if some member is real, the output is the merge of the real members. All real initial runs have length 1. The work of a padded distribution is the sum, over all phases, of the total length of the real runs that are read.

Node: 5.4.2-def-padded · Lean: not yet stated

The work counts reads of real runs only, because a dummy has length 0. A one-way merge, a group with a single real run, still counts, since the run must be copied to the output tape for the next phase. The work divided by $S$ is the number of passes.

Take $T=3$, level 3, with places $(3,2)$, and $S=4$, so that one place holds a dummy. If the dummy is at the front of tape 1, then tape 1 holds $(d,1,1)$ and tape 2 holds $(1,1)$. Phase 1 makes two groups: $(d,1)$ gives a run of length 1 with work 1, and $(1,1)$ gives a run of length 2 with work 2, so the output tape holds $(1,2)$ and tape 1 keeps one run of length 1. Phase 2 merges that run with the front run of the output tape, which is a group $(1,1)$ with work 2, and phase 3 merges the two runs of length 2 with work 4. The work is $1+2+2+4=9$, and the passes are $9/4=2.25$.

Now put the dummy at the back of tape 1, so that tape 1 holds $(1,1,d)$ and tape 2 holds $(1,1)$. Phase 1 makes the groups $(1,1)$ and $(1,1)$, two runs of length 2, with work 4, and tape 1 keeps $(d)$. Phase 2 makes the group $(d,2)$, a run of length 2, with work 2, and phase 3 merges $(2,2)$ with work 4. The work is $4+2+4=10$, one more than before. The dummy at the front is merged away in the first phase, where it saves a read; the dummy at the back survives until the second phase and saves less.

**Theorem C5.5.4.2.8 (the cost of a placement of dummies, TAOCP Section 5.4.2).** Let a padded distribution of level $n\ge1$ for $S$ runs be given. Then (a) its work is the sum of the merge numbers, in the lists of Theorem C5.5.4.2.4, of the places that hold real runs. (b) For the given level, the least work is $\Sigma_n(S)$, the sum of the $S$ least entries of all the lists of level $n$, and the placement that puts the dummies on the $t_n-S$ greatest entries reaches it. (c) The least work over all padded distributions with $S$ runs is $\min\Sigma_n(S)$ over the levels $n$ with $t_n\ge S$.

Node: 5.4.2-thm-dummy-cost · Lean: not yet stated

Part (a) turns a hard question about phases into a sum over places, and parts (b) and (c) give the optimum by sorting the lists and searching over the levels. In the second example above, the lists for $p=2$ at level 3 are $(3,2,2)$ and $(3,2)$; a dummy on the front place of tape 1 removes the entry 3, a dummy on the last place removes 2, and the total $12$ becomes $9$ or $10$, as the phases showed.

For $T=3$, level 4 and $S=6$, the lists are $S_1=(4,3,3,3,2)$ and $S_2=(4,3,3)$, with sum 25. The two greatest entries are the two 4's, so $\Sigma_4(6)=25-8=17$. This is also the work of the horizontal distribution of Algorithm C5.5.4.2.9, which puts one dummy on the front of each tape. At levels 5 and 6 the value is 20 and 23, so here the least level is also the best. For $T=4$, level 4 and $S=11$, the lists of the worked run of Algorithm C5.5.4.2.6 have the entries 4 (three times), 3 (eight times) and 2 (six times), with sum 48. The six greatest entries are three 4's and three 3's, with sum 21, so $\Sigma_4(11)=48-21=27$, and levels 5 and 6 give 30 and 32.

The argument follows one real initial run through the phases: its contribution to the work is its merge number, and the total is the sum over the real runs.

*Proof.* (a) Use the lists of Theorem C5.5.4.2.4. The rules for dummy and real members do not change which places are in a group, so the places, the groups and the output places are exactly those of the perfect distribution. Look at a place that holds a real initial run. In each phase that reads the place, the group of that place has a real member, so its output is a real run that contains the initial run. By part (a) of Theorem C5.5.4.2.4, this output sits at a place that is read in the later phases as the list of the level before says, so the real run containing the initial run is read in exactly as many phases as the merge number of its place. In each such phase the initial run adds its length 1 to the total length of the real runs read. A dummy place contains no real run, so no real run holds it, and a group of dummies has no real member and adds 0. So the work is the sum of the merge numbers of the real places.

(b) The work is a sum of $S$ entries chosen from the $t_n$ entries of level $n$, and any choice of $S$ places is a legal padded distribution. The sum is least when the $S$ least entries are chosen. This puts the dummies on the $t_n-S$ greatest entries.

(c) Every padded distribution has some level $n$ with $t_n\ge S$. For this level the work is at least $\Sigma_n(S)$ by (b). $\square$

For the case $T=3$, level 4, the lists are those of Theorem C5.5.4.2.4 for $p=2$: $S_1^{(3)}+1=(4,3,3)$ followed by $S_2^{(3)}=(3,2)$ gives $S_1^{(4)}=(4,3,3,3,2)$, and $S_2^{(4)}=(4,3,3)$. Their sum is $15+10=25=W_4$ of Table 2. A phase-by-phase run with the dummies in front of both tapes gives the work $4+4+3+6=17$, as the theorem says.

Table 4 shows what the search over levels buys. In each group of rows the least level is not always the cheapest.

**Table 4.** The least work $\Sigma_n(S)$ for the level $n$ and three cases.

| $T$ | $S$ | $n$ | $t_n$ | $\Sigma_n(S)$ |
|---|---|---|---|---|
| 4 | 40 | 6 | 57 | 144 |
| 4 | 40 | 7 | 105 | 150 |
| 4 | 40 | 8 | 193 | 156 |
| 4 | 100 | 7 | 105 | 459 |
| 4 | 100 | 8 | 193 | 454 |
| 4 | 100 | 9 | 355 | 470 |
| 4 | 100 | 10 | 653 | 485 |
| 5 | 25 | 4 | 25 | 68 |
| 5 | 25 | 5 | 49 | 65 |
| 5 | 25 | 6 | 94 | 69 |
| 5 | 25 | 7 | 181 | 72 |

For $T=4$ and $S=100$ the least level with $t_n\ge100$ is $n=7$, but level 8 is better by 5. The case $T=5$ and $S=25$ is more striking: the input is itself a perfect total, $t_4=25$, and still level 5 with 24 dummies costs 3 less than the dummy-free level 4.

An optimum placement needs to know $S$ in advance, but the initial runs are produced one after another by a sort of the input, and their number is known only at the end. The next algorithm deals them out as they appear.

### Algorithms and programs

**Algorithm C5.5.4.2.9 (horizontal distribution of the initial runs, TAOCP Section 5.4.2).** Input: the number $p\ge2$ of input tapes and the number $S\ge1$ of initial runs, which are dealt out one at a time. Output: the level $n$, the counts $A_k$ and the number $D_k$ of dummy places on tape $k$, for $k=1,\ldots,p$. The places of the dummies are the first $D_k$ places of tape $k$. The real runs go into the other places in any order.

Node: 5.4.2-alg-horizontal · Lean: not yet stated

Fill the places of level 1, then those of level 2, and so on, like the rows of a table; the runs that come later go on the places that the next level adds. At every moment $D_k$ is the number of places on tape $k$ that the current level has added and that no run has taken, and the rule gives the next run to the tape that keeps the numbers $D_k$ in step. Nothing is known about $S$ before the end.

```text
procedure HorizontalDistribution(p, S):
    A[1..p] <- 1;  D[1..p] <- 1          # level 1: p places, all free
    level <- 1;  j <- 1;  written <- 0
    loop:
        D[j] <- D[j] - 1                  # the next run takes a free place on tape j
        written <- written + 1
        if written = S:  return (level, A, D)
        if j < p and D[j] < D[j+1]:
            j <- j + 1
        else if D[j] = 0:                 # every place of this level is taken
            a <- A[1]
            for k <- 1 to p:
                B[k] <- a + (A[k+1] if k < p else 0)
            for k <- 1 to p:  D[k] <- B[k] - A[k]
            A <- B;  level <- level + 1;  j <- 1
        else:
            j <- 1
```

Take $p=3$ and $S=11$. The table gives, for each run, the tape that takes it, the level, and the numbers $D$ after the run.

| Run | Tape | Level | $D$ after |
|---|---|---|---|
| 1 | 1 | 1 | (0,1,1) |
| 2 | 2 | 1 | (0,0,1) |
| 3 | 3 | 1 | (0,0,0) |
| 4 | 1 | 2 | (0,1,0) |
| 5 | 2 | 2 | (0,0,0) |
| 6 | 1 | 3 | (1,1,1) |
| 7 | 1 | 3 | (0,1,1) |
| 8 | 2 | 3 | (0,0,1) |
| 9 | 3 | 3 | (0,0,0) |
| 10 | 1 | 4 | (2,3,2) |
| 11 | 2 | 4 | (2,2,2) |

At the change to level 2 the counts are $A=(2,2,1)$ and $D=(1,1,0)$; at the change to level 3 they are $A=(4,3,2)$ and $D=(2,1,1)$; at the change to level 4 they are $A=(7,6,4)$ and $D=(3,3,2)$. Run 11 ends the loop with $A=(7,6,4)$ and $D=(2,2,2)$, so the real runs on the tapes are $A-D=(5,4,2)$, and $5+4+2=11$. Runs 1, 4, 6, 7 and 10 are on tape 1.

The loop works in rounds, a round starting with $j=1$ and ending when $j$ returns to 1 or the level changes. The invariant is that at the start of each round $D_1\ge D_2\ge\cdots\ge D_p\ge0$, $D_1\ge1$, and $\text{written}=\sum_k(A_k-D_k)$. Let $r$ be the length of the leading block of equal entries, so that $D_1=\cdots=D_r>D_{r+1}$, or $r=p$. The round writes one run on each of the tapes $1,\ldots,r$ and then stops. On a tape $j<r$ the test $D[j]<D[j+1]$ holds after the write, and on tape $r$ it fails, because $D_r-1\ge D_{r+1}$ when $D_r>D_{r+1}$. Each write finds a free place, since the block value is at least 1. After the round the entries are $D_1-1,\ldots,D_r-1,D_{r+1},\ldots,D_p$, which still do not increase.

The level changes exactly when the round leaves $D_r=0$. Then $D_1=\cdots=D_r=0$, and the later entries are nonnegative and not larger, so all $D_k$ are 0 and every place of the level is taken. The sum $\sum_k(A_k-D_k)$ grows by 1 with each write, as does $\text{written}$. At a level change the new $D$ is $B-A$, so $\sum_k(B_k-D_k)=\sum_kA_k$, which is the number written. The new entries also keep the order and $D_1\ge1$. Let the change go from level $\ell\ge1$ to level $\ell+1$. By Theorem C5.5.4.2.2(b), $D_k=c^{(\ell+1)}_k-c^{(\ell)}_k=a_\ell-a_{\ell-p+k-1}$. The sequence $a$ does not decrease, because $a_m=0$ for $m<0$, $a_0=1$ and $a_m\ge a_{m-1}$ for $m\ge1$ by its recurrence. So $D_k$ does not increase in $k$, and $D_p=a_\ell-a_{\ell-1}\ge0$. Also $D_1=a_{\ell-1}+\cdots+a_{\ell-p+1}\ge a_{\ell-1}\ge1$. At level 1 the invariant holds with $D=(1,\ldots,1)$. At the end $\text{written}=S$, so the output has exactly $S$ real places and $\sum_kD_k=t_n-S$. The new counts $B$ are the perfect distribution of the next level, by Definition C5.5.4.2.1.

Each run costs $O(1)$ steps and each level change costs $O(p)$. The number of levels is at most the $n$ with $t_n\ge S$, which is $O(\ln S)$ by Theorem C5.5.4.2.5, so the total time is $O(S+p\ln S)$. For $p=3$ and $S=11$ the run above has 11 iterations and 3 level changes.

With the runs dealt out, the merge itself is the phase of Definition C5.5.4.2.1 with dummies treated as in Definition C5.5.4.2.7.

**Algorithm C5.5.4.2.10 (the polyphase merge with dummy runs, TAOCP Section 5.4.2).** Input: a padded distribution of some level $n\ge1$ on $T$ tapes, with $T-1$ tapes loaded and one tape empty. Output: one run that holds all real runs.

Node: 5.4.2-alg-polyphase · Lean: not yet stated

Repeat the phase, merging only the real members of each group; the tape that runs empty is the next output tape.

```text
procedure PolyphaseMerge(tape[1..T]):
    while the tapes hold more than one run in all:
        out <- the index of the empty tape
        while every tape other than out holds a run:
            take the first run from each tape other than out
            if every taken run is a dummy:
                append a dummy to tape[out]
            else:
                merge the real runs among them
                append the merged run to tape[out]
    return the one run
```

Take $T=4$ and the padded distribution of level 4 for $S=14$, with one dummy $d$ at the front of each tape. The real runs have length 1, and each cell lists the runs of a tape from front to back.

| Phase | Tape 1 | Tape 2 | Tape 3 | Tape 4 | Work |
|---|---|---|---|---|---|
| start | $d,1,1,1,1,1,1$ | $d,1,1,1,1,1$ | $d,1,1,1$ | empty | |
| 1 | $1,1,1$ | $1,1$ | empty | $d,3,3,3$ | 9 |
| 2 | $1$ | empty | $2,5$ | $3,3$ | 7 |
| 3 | empty | $6$ | $5$ | $3$ | 6 |
| 4 | $14$ | empty | empty | empty | 14 |

In phase 1 the first group is $(d,d,d)$ and makes a dummy at no cost, while each of the other three groups merges three runs of length 1 into a run of length 3. In phase 2 the first group is $(1,1,d)$, a run of length 2 with work 2, and the second is $(1,1,3)$, a run of length 5 with work 5. In phase 3 the group is $(1,2,3)$, and in phase 4 the last three runs are merged. The work is $9+7+6+14=36$, so the passes are $36/14=2.571$.

The invariant of the outer loop is that the tapes hold a padded distribution of some level $m\ge1$, one tape is empty, and the real runs on the tapes hold all $S$ initial runs. At the start this is the input. By Theorem C5.5.4.2.2 one phase takes level $m$ to level $m-1$, with a dummy counted as a run. A group with a real member outputs a run that holds the real members and a group of dummies outputs a dummy, so no real run is lost. At level 0 one run is left, and it is real because $S\ge1$.

By Theorem C5.5.4.2.8 the work is the sum of the merge numbers of the real places. For $S=14$ the placement above puts the three dummies on the three entries 4, so the work is $48-12=36$. For the perfect total $S=17$ the work is $W_4=48$, which is $48/17=2.824$ passes, so adding three runs to the input of 14 raises the passes by only $0.25$. The loop makes $n$ phases, and the memory needed is $O(T)$ buffers.

Table 5 compares the two ways of placing dummies over a range of $S$, for four and five tapes.

**Table 5.** The work of the polyphase merge in units of the initial run, for the horizontal distribution of Algorithm C5.5.4.2.9 and for the optimum placement of Theorem C5.5.4.2.8. Each entry is the work of the phases run on the placement, which equals the sum of merge numbers.

| $T$ | $S$ | horizontal level | horizontal work | optimum level | optimum work | optimum passes |
|---|---|---|---|---|---|---|
| 4 | 10 | 4 | 24 | 4 | 24 | 2.400 |
| 4 | 14 | 4 | 36 | 4 | 36 | 2.571 |
| 4 | 17 | 4 | 48 | 4 | 48 | 2.824 |
| 4 | 20 | 5 | 62 | 5 | 60 | 3.000 |
| 4 | 25 | 5 | 80 | 5 | 80 | 3.200 |
| 4 | 30 | 5 | 102 | 5 | 102 | 3.400 |
| 4 | 40 | 6 | 149 | 6 | 144 | 3.600 |
| 4 | 50 | 6 | 194 | 6 | 194 | 3.880 |
| 4 | 60 | 7 | 254 | 7 | 244 | 4.067 |
| 4 | 80 | 7 | 349 | 7 | 344 | 4.300 |
| 4 | 100 | 7 | 459 | 8 | 454 | 4.540 |
| 5 | 10 | 3 | 19 | 3 | 19 | 1.900 |
| 5 | 14 | 4 | 31 | 4 | 31 | 2.214 |
| 5 | 17 | 4 | 40 | 4 | 40 | 2.353 |
| 5 | 20 | 4 | 49 | 4 | 49 | 2.450 |
| 5 | 25 | 4 | 68 | 5 | 65 | 2.600 |
| 5 | 30 | 5 | 84 | 5 | 80 | 2.667 |
| 5 | 40 | 5 | 120 | 6 | 118 | 2.950 |
| 5 | 50 | 6 | 167 | 6 | 158 | 3.160 |
| 5 | 60 | 6 | 205 | 6 | 198 | 3.300 |
| 5 | 80 | 6 | 289 | 7 | 282 | 3.525 |
| 5 | 100 | 7 | 393 | 7 | 362 | 3.620 |

The horizontal distribution is never better than the optimum, and it is equal to it in 10 of the 22 rows. The largest gap is at $T=5$ and $S=100$, where the horizontal work is 31 units, or 8.6 percent, above the optimum. So a rule that needs no knowledge of $S$ gives up little. Running both placements on random keys for $T=3$ to 6 and all $S<120$ always produced sorted output.

### The exercises

Start with exercises 16 to 18, which ask whether the placement and the level of this part can be improved, and with exercise 27, which asks whether merging until a tape is empty always sorts. Exercises 28 and 29 compare polyphase with every merge-until-empty pattern, first by phases and then by passes. Exercises 21 to 26 and 30 concern the tape-splitting variant, in which the output of each level goes alternately to two tapes, so that one of them can rewind while the other is written, and the merges have $T-2$ ways; exercises 19 and 20 treat Caron's variant on six tapes.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.4.2-16 | 43 | HM | the asymptotic behavior of the polyphase merge with the optimum placement of dummies | not yet stated | not yet in X3 |
| 5.4.2-17 | 32 |  | whether the optimum distribution can grow by adding one run at a time | not yet stated | not yet in X3 |
| 5.4.2-18 | 30 |  | whether the optimum polyphase distribution is the best when only $T-1$ tapes are used | not yet stated | not yet in X3 |
| 5.4.2-19 | 21 |  | a table of run counts for Caron's polyphase merge on six tapes | not yet stated | not yet in X3 |
| 5.4.2-20 | 24 | M | the generating functions that match Caron's polyphase merge on six tapes | not yet stated | not yet in X3 |
| 5.4.2-21 | 11 |  | one more level of the table of merge numbers of the tape-splitting variant | not yet stated | not yet in X3 |
| 5.4.2-22 | 21 | M | the pattern of the differences $t_n-t_{n-1}-t_{n-2}$ | not yet stated | not yet in X3 |
| 5.4.2-23 | 29 | ▶ | how the tape-splitting counts change under a modified recurrence | not yet stated | not yet in X3 |
| 5.4.2-24 | 41 | HM | the asymptotics of the tape-splitting polyphase merge | not yet stated | not yet in X3 |
| 5.4.2-25 | 19 |  | a tape-splitting polyphase merge on four tapes for a power of two runs | not yet stated | not yet in X3 |
| 5.4.2-26 | 21 | M | the analysis of that merge for $S=2^n$ and $S=2^n+2^{n-1}$ | not yet stated | not yet in X3 |
| 5.4.2-27 | 23 |  | whether merging until a tape is empty always sorts, for every distribution on at least two tapes | not yet stated | not yet in X3 |
| 5.4.2-28 | 26 | M | polyphase is the best of the merge-until-empty patterns by the number of phases | not yet stated | not yet in X3 |
| 5.4.2-29 | 47 | M | whether polyphase is also the best of these patterns by the number of passes | not yet stated | not yet in X3 |
| 5.4.2-30 | 42 |  | a table of the tape-splitting polyphase merge in the form of Table 5 | not yet stated | not yet in X3 |
| 5.4.2-31 | 22 | M | the number of ordered trees whose leaves are all at one distance from the root | not yet stated | not yet in X3 |

### Lean

This part has no Lean counterpart, so its numbers rest on the proofs and the exact computations above. The project knows the Fibonacci numbers only for $p=2$, and the sequences of order $p\ge3$ and the merge numbers are missing. A statement of Theorem C5.5.4.2.8 would model a phase on lists of runs with a dummy marker and prove part (a) by induction on the number of phases. It would count reads of runs, not tape motion, so it would support the cost formula and say nothing about rewinding or buffers.

### Notes and history

The merge-until-empty rule of exercises 27 to 29 allows any distribution of runs on the tapes, not only the perfect ones. Exercise 5.4.2-28 shows that no such pattern sorts more runs than polyphase in the same number of phases, and exercise 5.4.2-29 asks whether the same holds for the number of passes; its rating of 47 marks it as open. The tape-splitting method of exercises 23 to 26 is credited to R. L. McAllester, and the variant of exercises 19 and 20 to J. Caron, who needs at least five tapes and merges from $T-3$ tapes while two tapes rewind. The next section, 5.4.3, gives a different pattern, the cascade merge, and compares it with the polyphase merge by the passes of Table 3.
