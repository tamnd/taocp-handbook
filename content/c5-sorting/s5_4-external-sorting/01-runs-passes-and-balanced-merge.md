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

A file that does not fit in the fast memory cannot be sorted by the methods of Section 5.2: insertion, exchange and selection need random access to all the records. Merging needs only sequential access, so it is the base of external sorting. The plan has two phases. The first phase reads the file in pieces that fit in memory, sorts each piece, and writes the pieces back as sorted blocks called runs. The second phase merges the runs, several at a time, until one run is left.

This part of the chapter fixes the words and the cost measures. A run is a sorted block. A pass is one reading of all the records. The cost of a merge pattern is counted in passes for a tape, and in block accesses and transfers for a disk. The part proves that one pass of $P$-way merging divides the number of runs by $P$, rounded up. It proves that the balanced merge on $2P$ tapes needs exactly $\lceil\log_P S\rceil$ passes for $S$ initial runs, and that no pattern with fan-in at most $P$ gives every record fewer merges. A table for a disk shows why a very large fan-in is not best.

### The ideas

**Runs.** The first phase turns the file into $S$ sorted blocks. The fewer and longer the runs, the fewer merge passes are needed. Section 5.4.1 shows how to make runs longer than the memory.

**Passes.** One pass reads every record once and writes it once. The total cost of a merge pattern is close to the number of passes times the cost of reading the file. A merge of order $P$ divides the number of runs by $P$, so the passes number about $\log_P S$.

**Devices.** A tape reads and writes in one direction and needs a rewind to start again. Its cost is the amount of tape that moves. A disk reads a block at any position, but each access pays for a seek before the transfer. A merge of high order saves passes but needs one buffer for each input run, so the buffers get small and the seeks get many.

**The balanced merge.** Take $2P$ tapes. Spread the runs over $P$ of them, merge $P$ runs at a time onto the other $P$ tapes, and then swap the roles. This is the simplest pattern, and it is the yardstick for the patterns of Sections 5.4.2 and 5.4.3.

### Definitions, results and proofs

**Definition C5.5.4.1 (run, initial run, TAOCP Section 5.4).** Let $R_1R_2\ldots R_N$ be a file of records with keys $K_i$. A run is a block of consecutive records $R_i\ldots R_j$ with $K_i\le K_{i+1}\le\ldots\le K_j$. The first phase of an external sort produces initial runs: a list of runs, in order, that together hold every record once. The number of initial runs is $S$.

Node: 5.4-def-pass · Lean: not yet stated

*Explanation.* A run is any sorted block, not only a maximal one. The first phase may cut a long ascending stretch into several runs, for example because the memory is full. A merge takes several runs and writes one run that holds all their records.

*Example 1.* The file with keys $8,\ 12,\ 15,\ 3,\ 9,\ 4,\ 4,\ 10,\ 11$ has the three runs $(8,12,15)$, $(3,9)$ and $(4,4,10,11)$, so $S=3$ with lengths $3,2,4$. Equal keys are allowed inside a run. The block $(12,15,3)$ is not a run.

*Example 2.* The file $5,\ 2,\ 7,\ 7,\ 1$ has the maximal runs $(5)$, $(2,7,7)$, $(1)$. It also has the initial runs $(5)$, $(2,7)$, $(7)$, $(1)$ if the first phase cuts the second maximal run in two. Both lists are valid, with $S=3$ and $S=4$.

**Definition C5.5.4.2 (pass and cost measures, TAOCP Section 5.4).** A merge pattern is a sequence of merges that starts from the initial runs and ends with one run. Its work $W$ is the sum, over all merges, of the number of records in the run that the merge writes. A pass is the amount of work $N$. The number of passes of the pattern is $W/N$. A merge of order $P$ is a merge of $P$ runs into one. A phase is a stretch of merging that reads from a fixed set of input tapes and writes to a fixed output tape.

Node: 5.4-def-cost · Lean: not yet stated

*Explanation.* The number of passes is a mean: a record that is merged $m$ times adds $m$ to the work. A pattern with $W/N=2.4$ passes merges the average record 2.4 times. The count of phases is smaller than the count of merges, because a phase holds many merges.

*Example 1.* Four runs of 10 records each, merged by two-way merges in two levels. The first level has two merges that write 20 records each, so $40$. The second merge writes $40$. The work is $W=80$, $N=40$, and the number of passes is $2$.

*Example 2.* Runs of lengths $5,\ 10,\ 25$. Merge the first two (work $15$), then merge the result with the third (work $40$). Then $W=55$ and $N=40$, so the passes are $55/40=1.375$. The other order, the second and third runs first, writes $35$ and then $40$, so $W=75$, and the passes are $1.875$. The order of the merges changes the cost.

**Definition C5.5.4.3 (the tape model and the disk model, TAOCP Section 5.4).** In the tape model there are $T$ tapes. A tape is read in one direction, in order, and written only at its end. A rewind moves a tape back to its start. The cost of a pattern is its work in passes, and rewinds are counted separately. In the disk model the memory has $M$ words and a block has $B$ words. A read or a write of one block is an access. An access costs a seek time $s$ and a transfer time $Bx$. A merge of order $P$ keeps one input buffer of $B$ words for each of the $P$ runs and one output buffer, so $(P+1)B\le M$.

Node: 5.4-def-model · Lean: not yet stated

*Explanation.* On a tape, the order of the data fixes the access, and the only freedom is the pattern of merges. On a disk, the merge order and the block size are tied by the memory. The seek time $s$ includes the rotation delay. The model ignores the time of the comparisons.

*Example 1.* A tape holds the runs $A,B,C$ in this order. A merge of $A$ and $B$ reads the first two, writes a new run at the end of another tape, and leaves $C$ unread. To read $C$ first, the tape must move forward over $A$ and $B$, which a pattern avoids by merging in tape order.

*Example 2.* A disk has $M=300$ words, so $B=100$ words allow a merge of order $P=2$, because $(2+1)\cdot100=300$. With $P=5$ the block is $B=50$, because $6\cdot50=300$. Reading a run of 1000 words takes 10 accesses in the first case and 20 in the second.

**Lemma C5.5.4.4 (one merge pass divides the runs, added by the handbook).** Let a pass take $r\ge1$ runs, spread over the $P$ input tapes so that the tapes hold $\lceil r/P\rceil$ or $\lfloor r/P\rfloor$ runs, the first tapes holding the larger share. Let each merge of the pass take the next run of each nonempty tape and write one run to the output tapes. Then the pass writes $\lceil r/P\rceil$ runs. After $k$ passes of this kind, $\lceil r/P^k\rceil$ runs are left.

Node: 5.4-lem-merge-count · Lean: not yet stated

*Explanation.* The pass ends when the longest input tape is empty, and each merge consumes one run from that tape, so the number of merges equals the length of the longest tape. The second claim follows from the rule for repeated rounding up.

*Proof.* The longest tape has $\lceil r/P\rceil$ runs, and each merge removes exactly one run from it. So there are $\lceil r/P\rceil$ merges, and each writes one run. For the second claim, take integers $r\ge1$, $a\ge1$, $b\ge1$, and an integer $m$. Then $\lceil r/a\rceil\le bm$ if and only if $r/a\le bm$, because $bm$ is an integer, and this holds if and only if $r\le abm$. So $\lceil\lceil r/a\rceil/b\rceil\le m$ if and only if $r\le abm$, which says $\lceil\lceil r/a\rceil/b\rceil=\lceil r/(ab)\rceil$. Induction on $k$ gives $\lceil r/P^k\rceil$ after $k$ passes. $\square$

*Example 1.* Take $r=20$ and $P=3$. The three passes leave $\lceil20/3\rceil=7$, then $\lceil7/3\rceil=3$, then $1$ run. Also $\lceil20/27\rceil=1$ after three passes.

*Example 2.* Take $r=100$ and $P=4$. The runs go $100,\ 25,\ 7,\ 2,\ 1$, which is four passes. Directly, $\lceil100/16\rceil=7$ and $\lceil100/64\rceil=2$, as in the list.

*Check.* Both lists are computed by repeated rounding up, and the values match the direct formula.

**Theorem C5.5.4.5 (passes of the balanced merge, added by the handbook).** Let $S\ge1$ initial runs and $P\ge2$. The balanced merge on $2P$ tapes, with $P$ input tapes and $P$ output tapes that swap their roles after each pass, finishes in exactly $k=\lceil\log_PS\rceil$ passes. If a run that is alone in its merge is copied, each pass reads all $N$ records, and the work is $kN$.

Node: 5.4-thm-balanced · Lean: not yet stated

*Explanation.* This is the count of the straight merge of Section 5.2.4 with fan-in $P$ in place of 2. The proof shows that $k$ passes are enough and that fewer are not.

*Proof plan.* By Lemma C5.5.4.4, $\lceil S/P^j\rceil$ runs are left after $j$ passes. The sort is done when one run is left, so find the least $j$ with $\lceil S/P^j\rceil=1$.

*Proof.* Since $S/P^j>0$, the value $\lceil S/P^j\rceil$ is $1$ if and only if $S/P^j\le1$, that is, $S\le P^j$. The least such $j$ is $\lceil\log_PS\rceil$. Each pass reads every record, including the records of a run that is copied alone, so the work is $kN$ with the copies counted. $\square$

*Example 1.* For $P=3$ and $S=20$: $3^2=9<20\le27=3^3$, so $k=3$ passes.

*Example 2.* For $P=4$ and $S=64$: $4^3=64$, so $k=3$, but for $S=65$ the count is $k=4$. One more run costs a whole pass.

**Theorem C5.5.4.6 (the depth of a merge tree, added by the handbook).** Let a merge pattern use only merges of order at most $P$, and let it start with $S\ge1$ initial runs and end with one run. Then some initial run takes part in at least $\lceil\log_PS\rceil$ merges, one after another, on its way to the final run.

Node: 5.4-thm-depth · Lean: not yet stated

*Explanation.* The merges of a pattern form a tree. The leaves are the initial runs, the root is the final run, and a merge of order $q$ is a node with $q$ children. The records of an initial run pass once through each merge on the path from its leaf to the root. This depth bounds the best pattern for the worst record, not for the average record.

*Proof.* Let $d$ be the largest number of merges on a path from a leaf to the root. A tree with at most $P$ children at each node and depth at most $d$ has at most $P^d$ leaves, by induction on $d$: the root has at most $P$ subtrees of depth at most $d-1$. So $S\le P^d$, and $d\ge\lceil\log_PS\rceil$. $\square$

*Example 1.* With $P=2$ and $S=5$, any pattern has a run that is merged at least $\lceil\log_25\rceil=3$ times. The pattern that merges $(1,2)$, $(3,4)$, then these two, then the fifth run, has the fifth run at depth 1 and the others at depth 3.

*Example 2.* With $P=5$ and $S=5$, one merge of order 5 gives depth 1, and $\lceil\log_55\rceil=1$.

*Check.* The balanced merge has every path of length exactly $\lceil\log_PS\rceil$ or, for a lone run, a copy at each pass. So its depth meets the bound of Theorem C5.5.4.6. The patterns of Sections 5.4.2 and 5.4.3 beat the balanced merge in the number of tapes used or in the mean number of merges, not in the depth.

**The tapes and the disks in numbers.** The disk model gives the time of a merge pass. Each pass reads $D$ words and writes $D$ words, in $2D/B$ accesses, so the time of a pass is $(2D/B)(s+Bx)=2Ds/B+2Dx$, with $B=\lfloor M/(P+1)\rfloor$. The total time for $S$ runs is this value times $\lceil\log_PS\rceil$. This is a handbook model, not a result of the book. Table 1 uses $D=64\cdot10^6$ words, $M=2^{20}$ words, $s=20$ ms and $x=0.5$ microseconds per word, so $S=\lceil D/M\rceil=62$ initial runs.

| $P$ | block $B$ | passes | accesses per pass | seek time per pass (s) | transfer time per pass (s) | total time (s) |
|---|---|---|---|---|---|---|
| 2 | 349525 | 6 | 366 | 7.3 | 64.0 | 427.9 |
| 3 | 262144 | 4 | 488 | 9.8 | 64.0 | 295.1 |
| 4 | 209715 | 3 | 610 | 12.2 | 64.0 | 228.6 |
| 5 | 174762 | 3 | 732 | 14.6 | 64.0 | 235.9 |
| 8 | 116508 | 2 | 1099 | 22.0 | 64.0 | 171.9 |
| 16 | 61680 | 2 | 2075 | 41.5 | 64.0 | 211.0 |
| 62 | 16644 | 1 | 7690 | 153.8 | 64.0 | 217.8 |

*Table 1: the time of the merge phase on a disk, by the fan-in $P$.* The columns follow from $B=\lfloor M/(P+1)\rfloor$, the passes $\lceil\log_P62\rceil$, the accesses $2D/B$ rounded to an integer, and the time $\text{passes}\cdot(2Ds/B+2Dx)$. The least time is at $P=8$. A larger fan-in saves no pass between $P=8$ and $P=61$, because $8^2=64\ge62$, but it shrinks the block and adds seeks. At $P=62$ the merge needs one pass, and the seeks cost more than the pass saved. With a seek time of 2 ms instead of 20 ms the single pass at $P=62$ wins, with $79.4$ s against $132.4$ s at $P=8$, because the seek term $2Ds/B$ shrinks by a factor 10. The table is computed by a short Python program from the formulas above.

*Check.* The row $P=8$: $B=\lfloor1048576/9\rfloor=116508$, $2D/B=1098.6$, so about 1099 accesses. The seek time is $1098.6\cdot0.020=21.97\approx22.0$ s, the transfer time is $2\cdot64\cdot10^6\cdot5\cdot10^{-7}=64.0$ s, the pass takes $86.0$ s, and two passes take $171.9$ s.

### Algorithms and programs

**Algorithm C5.5.4.7 (balanced merge on 2P tapes, added by the handbook).** Input: the initial runs $\rho_1,\ldots,\rho_S$, each a sorted list, and the order $P\ge2$. Output: one sorted run that holds all the records.

Node: 5.4-alg-balanced · Lean: not yet stated

*The idea.* Deal the runs to $P$ input tapes in turn. Then repeat one round: merge the next run of each nonempty input tape into one run, write the result to the output tapes in turn, and swap the tapes.

*The steps.*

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

*A worked run.* Take $P=3$ and $S=11$ initial runs with the lengths $4,2,5,3,6,2,4,3,5,2,4$, so $N=40$. The dealing puts the runs $1,4,7,10$ on $A_1$, the runs $2,5,8,11$ on $A_2$, and the runs $3,6,9$ on $A_3$. Lengths in brackets.

| Round | Tape 1 | Tape 2 | Tape 3 | Output tapes | Runs left |
|---|---|---|---|---|---|
| 0 (dealt) | $A_1$: 4, 3, 4, 2 | $A_2$: 2, 6, 3, 4 | $A_3$: 5, 2, 5 | none | 11 |
| 1 | $B_1$: 11, 6 | $B_2$: 11 | $B_3$: 12 | $A$ empty | 4 |
| 2 | $A_1$: 34 | $A_2$: 6 | $A_3$: empty | $B$ empty | 2 |
| 3 | $B_1$: 40 | $B_2$: empty | $B_3$: empty | $A$ empty | 1 |

Round 1 merges $(4,2,5)$ into 11, $(3,6,2)$ into 11, $(4,3,5)$ into 12 and $(2,4)$ into 6, written to $B_1,B_2,B_3,B_1$. Round 2 merges $(11,11,12)$ into 34, and the run of 6 is alone, so it is copied to $A_2$. Round 3 merges $(34,6)$ into 40. The runs left are $11,4,2,1$, which agrees with $\lceil11/3\rceil=4$, $\lceil4/3\rceil=2$ and $\lceil2/3\rceil=1$. The work is $40+40+40=120$, which is $3N$ with the copy of the run of 6 counted, and $\lceil\log_311\rceil=3$.

*Correctness.* Invariant: at the start of each round, the queues of $A$ hold $r$ sorted runs that together hold every record once, and each queue has $\lceil r/P\rceil$ or $\lfloor r/P\rfloor$ runs, the larger counts first. Dealing gives this for $r=S$. A round replaces each group by its merge, which holds the same records and is sorted, and by Lemma C5.5.4.4 the count becomes $\lceil r/P\rceil$. The output queues are also dealt in turn, so they again have counts that differ by at most one, the larger ones first. The loop ends when $r=1$.

*Cost.* By Theorem C5.5.4.5 the number of rounds is $\lceil\log_PS\rceil$ and each round reads all $N$ records, so the work is $N\lceil\log_PS\rceil$. Each round of $r$ runs makes $\lceil r/P\rceil$ merges. A $P$-way merge of $n$ records costs about $n\lceil\lg P\rceil$ comparisons with a tree of losers (Section 5.4.1).

### The exercises

The table lists the 4 exercises of Section 5.4. The ratings and markers come from the map. The Topic column gives the subject in one phrase. The Solution column names the place of the solution in X3.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.4-1 | 15 |  | why the internal sort of the first phase is kept, instead of merging single records from the start | not yet stated | X3, Exercise 5.4-1 |
| 5.4-2 | 10 |  | the tape contents and the passes of the 3-tape balanced merge with $P=2$ on the five-million-record example, against the 4-tape merge | not yet stated | X3, Exercise 5.4-2 |
| 5.4-3 | 20 |  | the number of passes of the balanced $(P,T-P)$-way merge for $S$ initial runs, exact for $T=2P$ and approximate for large $S$ | not yet stated | X3, Exercise 5.4-3 |
| 5.4-4 | 15 | HM | the value of $P$ with $1\le P<T$ that makes $P(T-P)$ largest | not yet stated | X3, Exercise 5.4-4 |

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has no file for the introduction to Section 5.4, so the items of this part are not stated in Lean yet. The file `TAOCP/V3/S5_4_1.lean` covers the merging and replacement selection of Section 5.4.1. The only fact that the proofs use beyond arithmetic is the rule $\lceil\lceil r/a\rceil/b\rceil=\lceil r/(ab)\rceil$ for natural numbers, which the proof of Lemma C5.5.4.4 derives from the meaning of the ceiling. A Lean statement would take the pass count as the least $j$ with $S\le P^j$.

### Notes and history

The plan of internal sorting followed by external merging is the usual one, and the rest of Section 5.4 studies its variations. Section 5.4.1 makes longer runs and merges with a tree, Sections 5.4.2 to 5.4.5 give the main merge patterns on tapes, Section 5.4.6 compares them under the limits of real drives, Sections 5.4.7 and 5.4.8 treat methods that do not merge, and Section 5.4.9 treats disks and drums. This handbook covers Sections 5.4 to 5.4.3. Tape patterns matter less today because disks replaced tapes on most machines, but the patterns are good examples of exact counting. The disk model of this chapter is a plain one with a seek time and a transfer time per word. Real disks have more parameters, and Section 5.4.9 of the book treats them.
