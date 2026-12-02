---
title: Runs, passes, the tape and disk models, and the balanced merge
follows: "5.4"
nodes: [5.4-def-pass, 5.4-def-cost, 5.4-def-model, 5.4-lem-merge-count, 5.4-thm-balanced, 5.4-thm-depth, 5.4-alg-balanced, 5.4-note-plan]
sources: [Knu98]
reads_with: []
requires: [P3, P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Runs, passes, the tape and disk models, and the balanced merge

### Overview

Insertion, exchange and selection all assume that any record can be reached at any moment, and a file that does not fit in the fast memory takes that assumption away. Merging asks for much less: it reads each input in order, once, and writes its output in order. So external sorting is built on merging, in two phases. First the file is read in pieces that fit in memory, each piece is sorted, and the pieces are written back as sorted blocks called runs. Then the runs are merged, several at a time, until one is left.

Three questions decide how good such a sort is. How many runs does the first phase leave? How many times must the whole file be read before one run remains? And what does a read cost on the device at hand? The answers below are exact for the simplest pattern, the balanced merge on $2P$ tapes: it needs $\lceil\log_PS\rceil$ passes for $S$ initial runs, and no pattern with fan-in at most $P$ gives every record fewer merges. On a disk the answer to the last question changes the first two, because a larger fan-in shrinks the buffers, and a table shows that the best fan-in is then far from the largest. Only ceilings and logarithms (Section 1.2.4) and the straight merge of Section 5.2.4 are needed.

### The ideas

The first phase decides how many runs there are. The fewer and the longer the runs, the fewer merge passes are needed, and Section 5.4.1 shows how to make runs longer than the memory itself.

A pass is one reading of every record, with one writing of it. A merge of order $P$ replaces $P$ runs by one, so one pass divides the number of runs by $P$, and about $\log_PS$ passes bring $S$ runs down to one. The cost of the whole pattern is then close to the number of passes times the cost of reading the file.

The two devices charge for different things. A tape moves in one direction and needs a rewind to start again, so its cost is the amount of tape that goes by. A disk reads a block at any position, but every access pays for a seek before the transfer. A merge of high order saves passes, but it keeps one buffer for each input run, so the buffers shrink, the blocks get small, and the seeks multiply. Neither extreme is best.

The simplest pattern is the balanced merge. Take $2P$ tapes, spread the runs over $P$ of them, merge $P$ runs at a time onto the other $P$ tapes, and then swap the roles. It is the yardstick against which the patterns of Sections 5.4.2 and 5.4.3 are measured.

### Definitions, results and proofs

Every count below is a count of runs or of records, so the first task is to say what a run is and how a pattern of merges is measured.

**Definition C5.5.4.1 (run, initial run, TAOCP Section 5.4).** Let $R_1R_2\ldots R_N$ be a file of records with keys $K_i$. A run is a block of consecutive records $R_i\ldots R_j$ with $K_i\le K_{i+1}\le\ldots\le K_j$. The first phase of an external sort produces initial runs: a list of runs, in order, that together hold every record once. The number of initial runs is $S$.

Node: 5.4-def-pass · Lean: not yet stated

A run is any sorted block, not only a maximal one. The first phase may cut a long ascending stretch into several runs, for instance because the memory is full, and that is allowed. A merge takes several runs and writes one run that holds all their records.

The keys $8,\ 12,\ 15,\ 3,\ 9,\ 4,\ 4,\ 10,\ 11$ fall into the three runs $(8,12,15)$, $(3,9)$ and $(4,4,10,11)$, so $S=3$ with lengths $3,2,4$. Equal keys may stand inside a run, but the block $(12,15,3)$ is not a run, since $15>3$.

The count $S$ is not fixed by the file. The file $5,\ 2,\ 7,\ 7,\ 1$ has the maximal runs $(5)$, $(2,7,7)$, $(1)$, so $S=3$; if the first phase cuts the middle run in two, the initial runs are $(5)$, $(2,7)$, $(7)$, $(1)$ and $S=4$. Both lists are valid.

With runs defined, a pattern of merges needs a measure, so that two patterns can be compared by a number.

**Definition C5.5.4.2 (pass and cost measures, TAOCP Section 5.4).** A merge pattern is a sequence of merges that starts from the initial runs and ends with one run. Its work $W$ is the sum, over all merges, of the number of records in the run that the merge writes. A pass is the amount of work $N$. The number of passes of the pattern is $W/N$. A merge of order $P$ is a merge of $P$ runs into one. A phase is a stretch of merging that reads from a fixed set of input tapes and writes to a fixed output tape.

Node: 5.4-def-cost · Lean: not yet stated

The number of passes is a mean: a record that is merged $m$ times adds $m$ to the work, so a pattern with $W/N=2.4$ passes merges the average record 2.4 times. Phases are a different count. There are fewer phases than merges, because one phase holds many merges.

Take four runs of 10 records each and merge them by two-way merges in two levels. The first level has two merges that write 20 records each, so $40$ in all, and the second merge writes $40$. The work is $W=80$ with $N=40$, so the pattern makes exactly $2$ passes.

The order of the merges matters when the runs are unequal. For runs of lengths $5,\ 10,\ 25$, merging the first two (work $15$) and then the result with the third (work $40$) gives $W=55$ with $N=40$, so $55/40=1.375$ passes. Merging the second and third first writes $35$ and then $40$, so $W=75$ and the passes number $1.875$. The same three runs, merged in a different order, cost half a pass more.

The two devices now need models of their own.

**Definition C5.5.4.3 (the tape model and the disk model, TAOCP Section 5.4).** In the tape model there are $T$ tapes. A tape is read in one direction, in order, and written only at its end. A rewind moves a tape back to its start. The cost of a pattern is its work in passes, and rewinds are counted separately. In the disk model the memory has $M$ words and a block has $B$ words. A read or a write of one block is an access. An access costs a seek time $s$ and a transfer time $Bx$. A merge of order $P$ keeps one input buffer of $B$ words for each of the $P$ runs and one output buffer, so $(P+1)B\le M$.

Node: 5.4-def-model · Lean: not yet stated

On a tape the order of the data fixes every access, so the only freedom is the pattern of merges. On a disk the merge order and the block size are tied together by the memory, and that tie is what makes the choice of $P$ a real question. The seek time $s$ includes the rotation delay, and the model ignores the time of the comparisons.

A small tape example shows why order matters. Let a tape hold the runs $A,B,C$ in this order. A merge of $A$ and $B$ reads the first two, writes a new run at the end of another tape, and leaves $C$ unread; to merge $C$ first, the tape would have to move forward over $A$ and $B$, which a good pattern avoids by merging in tape order.

For the disk, let $M=300$ words. Then $B=100$ allows a merge of order $P=2$, because $(2+1)\cdot100=300$, while $P=5$ forces $B=50$, because $6\cdot50=300$. A run of 1000 words is read in 10 accesses in the first case and in 20 in the second: raising the fan-in from 2 to 5 doubles the seeks.

The tape model charges passes, so the first thing to know is how many runs remain after each pass. That is a matter of rounding up.

**Lemma C5.5.4.4 (one merge pass divides the runs, added by the handbook).** Let a pass take $r\ge1$ runs, spread over the $P$ input tapes so that the tapes hold $\lceil r/P\rceil$ or $\lfloor r/P\rfloor$ runs, the first tapes holding the larger share. Let each merge of the pass take the next run of each nonempty tape and write one run to the output tapes. Then the pass writes $\lceil r/P\rceil$ runs. After $k$ passes of this kind, $\lceil r/P^k\rceil$ runs are left.

Node: 5.4-lem-merge-count · Lean: not yet stated

The pass ends when the longest input tape is empty, and each merge consumes one run from that tape, so the number of merges equals the length of that tape. The second claim then needs only the rule for repeated rounding up. The proof states and proves this rule, because it is the one fact about ceilings that every later count uses.

*Proof.* The longest tape has $\lceil r/P\rceil$ runs, and each merge removes exactly one run from it. So there are $\lceil r/P\rceil$ merges, and each writes one run. For the second claim, take integers $r\ge1$, $a\ge1$, $b\ge1$, and an integer $m$. Then $\lceil r/a\rceil\le bm$ if and only if $r/a\le bm$, because $bm$ is an integer, and this holds if and only if $r\le abm$. So $\lceil\lceil r/a\rceil/b\rceil\le m$ if and only if $r\le abm$, which says $\lceil\lceil r/a\rceil/b\rceil=\lceil r/(ab)\rceil$. Induction on $k$ gives $\lceil r/P^k\rceil$ after $k$ passes. $\square$

With $r=20$ and $P=3$, three passes leave $\lceil20/3\rceil=7$, then $\lceil7/3\rceil=3$, then $1$ run, and the direct formula agrees: $\lceil20/27\rceil=1$ after three passes. The rule is more useful than it looks, since it lets the reader skip the intermediate counts. For $r=100$ and $P=4$ the runs go $100,\ 25,\ 7,\ 2,\ 1$, which is four passes, and the direct values $\lceil100/16\rceil=7$ and $\lceil100/64\rceil=2$ are the third and fourth entries of that list.

The lemma gives the pass count of the balanced merge at once.

**Theorem C5.5.4.5 (passes of the balanced merge, added by the handbook).** Let $S\ge1$ initial runs and $P\ge2$. The balanced merge on $2P$ tapes, with $P$ input tapes and $P$ output tapes that swap their roles after each pass, finishes in exactly $k=\lceil\log_PS\rceil$ passes. If a run that is alone in its merge is copied, each pass reads all $N$ records, and the work is $kN$.

Node: 5.4-thm-balanced · Lean: not yet stated

This is the count for the straight merge of Section 5.2.4 with fan-in $P$ in place of 2. Two things must be shown: that $k$ passes are enough, and that fewer are not. Both come from asking for the least $j$ at which Lemma C5.5.4.4 leaves one run.

*Proof.* By Lemma C5.5.4.4, $\lceil S/P^j\rceil$ runs are left after $j$ passes, and the sort is done when one run is left. Since $S/P^j>0$, the value $\lceil S/P^j\rceil$ is $1$ if and only if $S/P^j\le1$, that is, $S\le P^j$. The least such $j$ is $\lceil\log_PS\rceil$. Each pass reads every record, including the records of a run that is copied alone, so the work is $kN$ with the copies counted. $\square$

For $P=3$ and $S=20$, the powers $3^2=9<20\le27=3^3$ give $k=3$ passes. The count jumps at powers of $P$: for $P=4$ and $S=64=4^3$ it is $k=3$, but for $S=65$ it is $k=4$, so one more run costs a whole pass.

The balanced merge needs $\lceil\log_PS\rceil$ passes, and one may ask whether a cleverer pattern with the same fan-in could need fewer. For the worst record it cannot.

**Theorem C5.5.4.6 (the depth of a merge tree, added by the handbook).** Let a merge pattern use only merges of order at most $P$, and let it start with $S\ge1$ initial runs and end with one run. Then some initial run takes part in at least $\lceil\log_PS\rceil$ merges, one after another, on its way to the final run.

Node: 5.4-thm-depth · Lean: not yet stated

The merges of a pattern form a tree. The leaves are the initial runs, the root is the final run, and a merge of order $q$ is a node with $q$ children. The records of an initial run pass once through each merge on the path from its leaf to the root, so the depth of the tree bounds the number of merges that some record must suffer. The bound is for the worst record, not for the average one, and the proof is a count of leaves.

*Proof.* Let $d$ be the largest number of merges on a path from a leaf to the root. A tree with at most $P$ children at each node and depth at most $d$ has at most $P^d$ leaves, by induction on $d$: the root has at most $P$ subtrees of depth at most $d-1$. So $S\le P^d$, and $d\ge\lceil\log_PS\rceil$. $\square$

With $P=2$ and $S=5$, every pattern has a run that is merged at least $\lceil\log_25\rceil=3$ times. The pattern that merges $(1,2)$ and $(3,4)$, then these two, then the fifth run, puts the fifth run at depth 1 and the others at depth 3, so the bound is met. At the other end, $P=5$ and $S=5$ need one merge of order 5, and $\lceil\log_55\rceil=1$.

The balanced merge meets the bound: every path has length exactly $\lceil\log_PS\rceil$ or, for a lone run, a copy at each pass. So the patterns of Sections 5.4.2 and 5.4.3 cannot beat it in depth. They beat it in the number of tapes used or in the mean number of merges.

So far only passes have been counted. On a disk the cost of a pass depends on $P$ itself, and the model of Definition C5.5.4.3 gives the time. Each pass reads $D$ words and writes $D$ words, in $2D/B$ accesses, so the time of a pass is $(2D/B)(s+Bx)=2Ds/B+2Dx$, with $B=\lfloor M/(P+1)\rfloor$. The total time for $S$ runs is this value times $\lceil\log_PS\rceil$. This is a model of the handbook, not a result of the book. Table 1 uses $D=64\cdot10^6$ words, $M=2^{20}$ words, $s=20$ ms and $x=0.5$ microseconds per word, so $S=\lceil D/M\rceil=62$ initial runs.

| $P$ | block $B$ | passes | accesses per pass | seek time per pass (s) | transfer time per pass (s) | total time (s) |
|---|---|---|---|---|---|---|
| 2 | 349525 | 6 | 366 | 7.3 | 64.0 | 427.9 |
| 3 | 262144 | 4 | 488 | 9.8 | 64.0 | 295.1 |
| 4 | 209715 | 3 | 610 | 12.2 | 64.0 | 228.6 |
| 5 | 174762 | 3 | 732 | 14.6 | 64.0 | 235.9 |
| 8 | 116508 | 2 | 1099 | 22.0 | 64.0 | 171.9 |
| 16 | 61680 | 2 | 2075 | 41.5 | 64.0 | 211.0 |
| 62 | 16644 | 1 | 7690 | 153.8 | 64.0 | 217.8 |

Table 1 gives the time of the merge phase on a disk, by the fan-in $P$. The transfer time is the same in every row, $64.0$ s per pass, so the choice of $P$ trades the number of passes against the seek time. The least total is at $P=8$. From $P=8$ up to $P=61$ no pass is saved, because $8^2=64\ge62$, while the block shrinks and the seeks multiply. At $P=62$ the merge takes one pass, but its seeks cost $153.8$ s, more than the pass saved. The balance depends on the seek time: with $s=2$ ms the seek term $2Ds/B$ falls by a factor 10, and the single pass at $P=62$ wins, with $79.4$ s against $132.4$ s at $P=8$. The table can be reproduced with a short program from the formulas above.

For the row $P=8$ the check is short. Here $B=\lfloor1048576/9\rfloor=116508$ and $2D/B=1098.6$, so about 1099 accesses. The seek time is $1098.6\cdot0.020=21.97\approx22.0$ s and the transfer time is $2\cdot64\cdot10^6\cdot5\cdot10^{-7}=64.0$ s, so a pass takes $86.0$ s and two passes take $171.9$ s.

### Algorithms and programs

The balanced merge of Theorem C5.5.4.5 is easiest to see as a procedure on queues, one queue for each tape.

**Algorithm C5.5.4.7 (balanced merge on 2P tapes, added by the handbook).** Input: the initial runs $\rho_1,\ldots,\rho_S$, each a sorted list, and the order $P\ge2$. Output: one sorted run that holds all the records.

Node: 5.4-alg-balanced · Lean: not yet stated

The runs are first dealt to $P$ input tapes in turn. Then one round repeats: merge the next run of each nonempty input tape into one run, write the result to the output tapes in turn, and swap the two sets of tapes. Dealing in turn keeps the tape loads within one run of each other, which is what Lemma C5.5.4.4 needs.

```text
procedure BalancedMerge(runs rho[1..S], P):
    A <- P empty queues          # the input tapes
    B <- P empty queues          # the output tapes
    for i <- 1 to S:
        append rho[i] to A[((i - 1) mod P) + 1]
    r <- S                       # runs left
    while r > 1:
        j <- 1
        while some A[t] is not empty:
            group <- the front run of each nonempty A[t], removed
            append Merge(group) to B[j]
            j <- (j mod P) + 1
        swap A and B
        r <- ceil(r / P)
    return the one run left on A
```

Take $P=3$ and $S=11$ initial runs with the lengths $4,2,5,3,6,2,4,3,5,2,4$, so $N=40$. The dealing puts the runs $1,4,7,10$ on $A_1$, the runs $2,5,8,11$ on $A_2$, and the runs $3,6,9$ on $A_3$. The table gives lengths, and from round 1 on it shows the tapes that the round has just written.

| Round | Tape 1 | Tape 2 | Tape 3 | Output tapes | Runs left |
|---|---|---|---|---|---|
| 0 (dealt) | $A_1$: 4, 3, 4, 2 | $A_2$: 2, 6, 3, 4 | $A_3$: 5, 2, 5 | none | 11 |
| 1 | $B_1$: 11, 6 | $B_2$: 11 | $B_3$: 12 | $A$ empty | 4 |
| 2 | $A_1$: 34 | $A_2$: 6 | $A_3$: empty | $B$ empty | 2 |
| 3 | $B_1$: 40 | $B_2$: empty | $B_3$: empty | $A$ empty | 1 |

Round 1 merges $(4,2,5)$ into 11, $(3,6,2)$ into 11, $(4,3,5)$ into 12 and $(2,4)$ into 6, written to $B_1,B_2,B_3,B_1$. Round 2 merges $(11,11,12)$ into 34, and the run of 6 is alone, so it is copied to $A_2$. Round 3 merges $(34,6)$ into 40. The runs left are $11,4,2,1$, which agrees with $\lceil11/3\rceil=4$, $\lceil4/3\rceil=2$ and $\lceil2/3\rceil=1$. The work is $40+40+40=120$, which is $3N$ with the copy of the run of 6 counted, and $\lceil\log_311\rceil=3$.

The invariant is this: at the start of each round, the queues of $A$ hold $r$ sorted runs that together hold every record once, and each queue has $\lceil r/P\rceil$ or $\lfloor r/P\rfloor$ runs, the larger counts first. Dealing gives this for $r=S$. A round replaces each group by its merge, which holds the same records and is sorted, and by Lemma C5.5.4.4 the count becomes $\lceil r/P\rceil$. The output queues are also dealt in turn, so they again have counts that differ by at most one, the larger ones first. The loop ends when $r=1$, because $r$ drops at every round while $r>1$.

The cost is Theorem C5.5.4.5 in action. The number of rounds is $\lceil\log_PS\rceil$ and each round reads all $N$ records, so the work is $N\lceil\log_PS\rceil$. A round that starts with $r$ runs makes $\lceil r/P\rceil$ merges, and a $P$-way merge of $n$ records costs about $n\lceil\lg P\rceil$ comparisons with a tree of losers (Section 5.4.1).

### The exercises

Exercise 5.4-1 asks why the internal sort of the first phase is worth keeping, and it is the one to start with, since it tests the idea of the overview. Exercises 5.4-2 and 5.4-3 apply Theorem C5.5.4.5 to the patterns on three and four tapes, the first by hand and the second in general, and exercise 5.4-4 is a short optimization that the second one leads to.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.4-1 | 15 |  | why the internal sort of the first phase is kept, instead of merging single records from the start | not yet stated | X3, Exercise 5.4-1 |
| 5.4-2 | 10 |  | the tape contents and the passes of the 3-tape balanced merge with $P=2$ on the five-million-record example, against the 4-tape merge | not yet stated | X3, Exercise 5.4-2 |
| 5.4-3 | 20 |  | the number of passes of the balanced $(P,T-P)$-way merge for $S$ initial runs, exact for $T=2P$ and approximate for large $S$ | not yet stated | X3, Exercise 5.4-3 |
| 5.4-4 | 15 | HM | the value of $P$ with $1\le P<T$ that makes $P(T-P)$ largest | not yet stated | X3, Exercise 5.4-4 |

### Lean

None of the items of this section is stated in Lean yet; the Lean files begin with the merging and replacement selection of Section 5.4.1. The only fact that the proofs use beyond arithmetic is the rule $\lceil\lceil r/a\rceil/b\rceil=\lceil r/(ab)\rceil$ for natural numbers, and the proof of Lemma C5.5.4.4 derives it from the meaning of the ceiling. A Lean statement of Theorem C5.5.4.5 would take the pass count as the least $j$ with $S\le P^j$, which is what the proof shows.

### Notes and history

Internal sorting followed by external merging is the usual plan, and the rest of Section 5.4 studies variations on it. Section 5.4.1 makes longer runs and merges with a tree, Sections 5.4.2 to 5.4.5 give the main merge patterns on tapes, Section 5.4.6 compares them under the limits of real drives, Sections 5.4.7 and 5.4.8 treat methods that do not merge, and Section 5.4.9 treats disks and drums. This handbook covers Sections 5.4 to 5.4.3. Tape patterns matter less today because disks replaced tapes on most machines, but the patterns remain good examples of exact counting. The disk model used here is a plain one, with a seek time and a transfer time per word; real disks have more parameters, and Section 5.4.9 of the book treats them.
