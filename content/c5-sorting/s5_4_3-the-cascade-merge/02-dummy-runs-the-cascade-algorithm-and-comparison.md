---
title: Dummy runs, the cascade algorithm and the comparison with polyphase
follows: "5.4.3"
nodes: [5.4.3-def-padded, 5.4.3-thm-work, 5.4.3-alg-merge, 5.4.3-alg-even]
sources: [Knu98]
reads_with: []
requires: [P3, P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Dummy runs, the cascade algorithm and the comparison with polyphase

### Overview

The perfect totals $t_n$ are sparse. For $T=4$ they are $1,3,6,14,31,70,157,\ldots$, and an input of $S=12$ runs is not one of them. As in the polyphase merge, the input is padded with dummy runs up to the next perfect total. A dummy is empty and costs nothing to read.

The cascade merge has a property that the polyphase merge lacks. Every pass reads every real run once, so the work with the copies is exactly the level times the number of runs, whatever the placement of the dummies. The placement matters in another way. The last merge of each pass is a copy, and a copy can be skipped by renaming the tapes. The work that remains is the level times the number of runs minus the length of the runs that were left in place. This part proves the first claim, states the merge with the renaming, runs it by hand, states a rule that places the dummies, and compares the cascade merge with the polyphase merge in tables of exact costs.

### The ideas

**Same places, same passes.** A padded distribution has the places of the perfect distribution of its level. The pass moves places, not records, so the counts evolve as in Theorem C5.5.4.3.2 and the number of passes is the level.

**Every real run is read once per pass.** A merge group that has a real member makes a real run that holds all the real members. A group of dummies makes a dummy. So the total real length is $S$ at the start of every pass, and each pass reads all of it.

**A copy can be skipped.** The one-way merge moves the left over runs of the longest tape onto the empty tape next to it. The next pass only needs to know which tapes hold which runs. If it ranks the tapes by their counts, it does not matter that the runs stayed on the first tape. So the copy is not done, and the tape that holds the runs is simply ranked as the second tape.

**Where the dummies go.** The skipped length is the length of the runs that are left over on the longest tape in each pass. The left over runs are the last ones of the tape. A dummy among them is free to skip but saves no work. So the dummies are put at the front of the tapes, where the first groups use them up. The rule in this part puts them at the front and spreads them so that the real counts are as even as possible. It is a simple rule and not the best one.

### Definitions, results and proofs

**Definition C5.5.4.3.5 (padded cascade distribution and its work, TAOCP Section 5.4.3).** Let $T\ge3$, $p=T-1$, let $n\ge1$, and let $S\le t_n$. A padded cascade distribution of level $n$ for $S$ runs is the perfect distribution of level $n$ in which each tape is a queue of $c_k$ places, exactly $S$ places hold real runs of length 1, and the other $t_n-S$ places hold dummies of length 0. A cascade pass works as in Definition C5.5.4.3.1, with these rules for a merge group: a group of dummies gives a dummy, and a group with a real member gives the real run that merges the real members. The work of a pass is the total length of the real runs read by merges of two or more ways. The copy work of a pass is the total length of the real runs read by the one-way merge. The work with the copies of a distribution is the sum over all passes of the work plus the copy work.

Node: 5.4.3-def-padded · Lean: not yet stated

*Explanation.* The work counts the length of the real runs that are read, so a dummy adds 0. A group with one real run and some dummies is a merge of two or more ways that reads one real run, and its length is counted. The copy work is kept apart because the next algorithm does not do these merges.

*Example 1.* Take $T=3$, level 3 with places $(3,2)$, and $S=4$. Put the dummy first on tape 1, so tape 1 holds $(d,1,1)$ and tape 2 holds $(1,1)$. Pass 1 makes two two-way groups: $(d,1)$ gives a run of length 1 with work 1, and $(1,1)$ gives a run of length 2 with work 2. Tape 3 holds $(1,2)$. The copy moves the last run of tape 1, of length 1, to tape 2, so the copy work is 1. Pass 2 has the counts $(2,1)$. The two-way group $(1,1)$ makes a run of length 2 with work 2, and the copy moves the run of length 2, so the copy work is 2. Pass 3 merges $(2,2)$ with work 4. The work is $3+2+4=9$, the copy work is $1+2=3$, and the work with the copies is $12=3\times4$.

*Example 2.* Take the same level and $S=4$, and put the dummy last on tape 1, so tape 1 holds $(1,1,d)$ and tape 2 holds $(1,1)$. Pass 1 makes two groups $(1,1)$ with work 4 and puts $(2,2)$ on tape 3. The copy moves the dummy, so the copy work is 0. Pass 2 has the counts $(2,1)$ with the run $(2,2)$ on one tape and $(d)$ on the other. The group $(2,d)$ makes a run of length 2 with work 2, and the copy moves a run of length 2, so the copy work is 2. Pass 3 merges $(2,2)$ with work 4. The work is $4+2+4=10$, the copy work is $0+2=2$, and the work with the copies is $12$. The placement of Example 1 has less work, because its copies are longer.

**Theorem C5.5.4.3.6 (the work of a padded distribution, added by the handbook).** Let a padded cascade distribution of level $n\ge1$ for $S$ runs be given, and let the passes rank the tapes by their counts in any fixed way for equal counts. Then the following facts hold. (a) The sort ends after exactly $n$ passes with one real run of length $S$. (b) Each pass reads real runs of total length $S$, counting the copy work. So the work with the copies is $nS$ for every placement of the dummies. (c) If every one-way merge is replaced by a renaming of tapes, as described in Algorithm C5.5.4.3.7, the work is $nS-K$, where $K$ is the total length of the runs that the renamed merges would have copied. So the placement of the dummies changes the work only through $K$.

Node: 5.4.3-thm-work · Lean: not yet stated

*Explanation.* This result says that the cost of dummies is a question about copies only. In the polyphase merge the cost of a placement is a sum of merge numbers, and the number of passes depends on the placement. In the cascade merge the number of passes is fixed by the level, and a good placement is one that makes the skipped copies long. Table 3 gives $K$ for the perfect levels, where there are no dummies.

*Example 1.* In Example 1 of Definition C5.5.4.3.5 the work with the copies is $9+3=12$ and $nS=3\times4=12$. In Example 2 it is $10+2=12$. The value of $K$ is 3 in the first and 2 in the second.

*Example 2.* Take $T=4$, level 3 and $S=12$ with the two dummies first on tape 1. The hand run of Algorithm C5.5.4.3.7 below has the work $11+9+12=32$ and the copy work $1+3+0=4$. The sum is $36=3\times12$.

*Proof.* Proof plan: the counts do not depend on the contents of the places, so Theorem C5.5.4.3.2 gives (a). Then follow the real length through a pass for (b), and subtract the skipped part for (c).

(a) The counts on the tapes at the start and after each pass are given by Theorem C5.5.4.3.2 for the perfect distribution, because the pass takes first runs of the tapes, whether they are real or dummies. So after $n$ passes there is one place. It holds a dummy only if every place held a dummy, and $S\ge1$ so it is real. Its length is $S$, because merging keeps the total real length.

(b) Fix a pass. Every place on the tapes $1,\ldots,p$ is in exactly one merge group of the pass, by the proof of part (b) of Theorem C5.5.4.3.2, and the output is not read again in the same pass. A group with a real member makes a real run of length equal to the sum of the real lengths in the group, and a group of dummies makes a dummy. So the total real length on the tapes is the same before and after the pass, which is $S$. Each real run is read once in the pass, either by a merge of two or more ways or by the one-way merge. So the work plus the copy work of the pass is $S$, and the sum over $n$ passes is $nS$.

(c) A one-way merge reads the last $c_1-c_2$ runs of the longest tape and writes them in the same order on the empty tape next to it. Skipping it leaves them on the longest tape. The next pass ranks the tapes by the counts. The longest tape now has the count that the empty tape would have had, and the empty tape stays empty. The multiset of counts is the same as with the copy, so by part (a) of the proof the later passes are the same passes, up to the ranking of equal counts. Each pass reads $S$ minus the length of the runs that it did not copy, so the total is $nS-K$. $\square$

*Check.* The cascade merge was run in python3 on random keys for $T=3$ to 6 and all $S$ from 1 to 149, and the output was always sorted. For $T=3$ to 6 and all $S$ from 2 to 199 the work that was done plus the length of the skipped copies was $nS$ in every case.

**Table 3.** The work of the cascade merge on the perfect distributions for $T=4$ and $T=5$, with the copies skipped. The work was found by running Algorithm C5.5.4.3.7 on the perfect distribution of each level in python3. The work plus the work of the skipped copies is $nS$ in every row, as Theorem C5.5.4.3.6 says.

| $T$ | level $n$ | $S=t_n$ | work with the copies skipped | work of the skipped copies | passes with the copies skipped |
|---|---|---|---|---|---|
| 4 | 1 | 3 | 3 | 0 | 1.000 |
| 4 | 2 | 6 | 11 | 1 | 1.833 |
| 4 | 3 | 14 | 38 | 4 | 2.714 |
| 4 | 4 | 31 | 112 | 12 | 3.613 |
| 4 | 5 | 70 | 315 | 35 | 4.500 |
| 4 | 6 | 157 | 847 | 95 | 5.395 |
| 4 | 7 | 353 | 2219 | 252 | 6.286 |
| 5 | 1 | 4 | 4 | 0 | 1.000 |
| 5 | 2 | 10 | 19 | 1 | 1.900 |
| 5 | 3 | 30 | 85 | 5 | 2.833 |
| 5 | 4 | 85 | 322 | 18 | 3.788 |
| 5 | 5 | 246 | 1164 | 66 | 4.732 |
| 5 | 6 | 707 | 4017 | 225 | 5.682 |


### Algorithms and programs

**Algorithm C5.5.4.3.7 (the cascade merge with relabeling, TAOCP Section 5.4.3).** Input: $T\ge3$ tapes. One tape is empty, and the others hold a padded cascade distribution of some level $n\ge1$, as queues of places that are dummies or real runs. Output: the tape that holds one run, which is the sorted file.

Node: 5.4.3-alg-merge · Lean: not yet stated

*The idea.* Rank the tapes by their counts. Merge from the top $T-1$ ranks into the empty rank, then from the top $T-2$ into the rank that was just emptied, and so on down to a two-way merge. Do not do the one-way merge. The runs that it would copy stay on the top tape, and the next ranking finds them there.

*The steps.*

```text
procedure CascadeMerge(T, tapes):
    while the total number of places on all tapes is more than 1:
        r <- the tape numbers in order of their counts,
             most places first, a tie by the lower tape number
        for j <- T-1 down to 2:
            while the tapes r[1], ..., r[j] all have places left:
                g <- the first place of each of r[1], ..., r[j], removed
                if every member of g is a dummy:
                    append a dummy to the tape r[j+1]
                else:
                    append the merge of the real members of g to r[j+1]
        # the one-way merge of r[1] onto r[2] is not done
    return the tape that holds the one place
```

*A worked run.* Take $T=4$ and $S=14$, a perfect distribution of level 3 with counts $(6,5,3)$ and no dummies. All runs have length 1. The table shows the tapes after each merge step. The numbers are run lengths.

| step | tape 1 | tape 2 | tape 3 | tape 4 | work |
|---|---|---|---|---|---|
| start | 1 1 1 1 1 1 | 1 1 1 1 1 | 1 1 1 | empty | 0 |
| pass 1, three-way, 3 groups | 1 1 1 | 1 1 | empty | 3 3 3 | 9 |
| pass 1, two-way, 2 groups | 1 | empty | 2 2 | 3 3 3 | 4 |
| pass 2, three-way, 1 group (tapes 4, 3, 1) | empty | 6 | 2 | 3 3 | 6 |
| pass 2, two-way, 1 group (tapes 4, 3) | 5 | 6 | empty | 3 | 5 |
| pass 3, three-way, 1 group (tapes 1, 2, 4) | empty | empty | 14 | empty | 14 |

At pass 1 the ranking is tapes 1, 2, 3, and the copy that is skipped is the single run of tape 1, of length 1. At pass 2 tape 4 has 3 runs, tape 3 has 2 and tape 1 has 1, so the ranking is tapes 4, 3, 1, and the skipped copy is the run of length 3 on tape 4. At pass 3 all counts are 1, and the ranking is tapes 1, 2, 4. The work is $9+4+6+5+14=38$ and $K=1+3=4$, so $38+4=42=3\times14$. Now take $S=12$, with the same level and two dummies first on tape 1. The groups of pass 1 are $(d,1,1)$, $(d,1,1)$ and $(1,1,1)$, which give the runs $2,2,3$ on tape 4 with work 7. The two-way groups give $2,2$ on tape 3 with work 4, and the run of length 1 on tape 1 stays. Pass 2 gives the run 5 on tape 2 with work 5, then the run 4 on tape 1 with work 4, and the run 3 stays on tape 4. Pass 3 gives the run 12 with work 12. The work is $7+4+5+4+12=32$ and $K=1+3=4$, so $32+4=36=3\times12$.

*Correctness.* Invariant: at the start of a pass, one tape is empty, and the counts of the others, in decreasing order, are the perfect distribution of level $m=n-(\text{passes done})$, and the total real length is $S$. It holds at the start with $m=n$. By Theorem C5.5.4.3.2, a pass with the one-way merge replaced by a renaming leaves one empty tape, the tape $r[2]$, and the other counts are those of level $m-1$, where the runs of the one-way merge sit on $r[1]$ instead of $r[2]$. For $j\ge2$ each output tape $r[j+1]$ is empty when it is first written, as in the proof of that theorem. The loop ends when $m=0$, which is one place. By Theorem C5.5.4.3.6 the number of passes is $n$.

*Cost.* The work is $nS-K$ in units of the initial run, by Theorem C5.5.4.3.6. A $j$-way merge that selects the least head of $j$ runs with a tournament tree takes at most $\lceil\log_2j\rceil$ comparisons for each record that it writes. So the number of comparisons is at most $(nS-K)\lceil\log_2(T-1)\rceil$. The ranking of the tapes takes $O(T\log T)$ time per pass. By Theorem C5.5.4.3.3, $n=\log_\lambda S+O(1)$ for $S=t_n$, and in general $n$ is the least level with $t_n\ge S$.

**Algorithm C5.5.4.3.8 (an even rule for the dummies, added by the handbook).** Input: $p=T-1\ge2$ and the number $S\ge2$ of real runs. Output: the level $n$ and the numbers $d_1,\ldots,d_p$ of dummies to put first on the tapes $1,\ldots,p$.

Node: 5.4.3-alg-even · Lean: not yet stated

*The idea.* The level $n$ is the least with $t_n\ge S$. There are $D=t_n-S$ dummies. Give them out one at a time. Each goes to the tape that has the most real runs left, and a tie goes to the lower tape. So the real counts become as even as the places allow.

*The steps.*

```text
procedure EvenDummies(p, S):
    n <- the least level with t[n] >= S      # by CascadeLevels
    c <- the counts of level n
    D <- t[n] - S
    for k <- 1 to p:  d[k] <- 0
    repeat D times:
        k <- the index with the greatest c[k] - d[k], the least index on a tie
        d[k] <- d[k] + 1
    return n, d
```

*A worked run.* Take $T=4$ and $S=9$. The totals are $t_2=6$ and $t_3=14$, so $n=3$, $c=(6,5,3)$ and $D=5$. The real counts $c_k-d_k$ start at $(6,5,3)$. The five steps change them to $(5,5,3)$, then $(4,5,3)$, then $(4,4,3)$, then $(3,4,3)$, then $(3,3,3)$. So $d=(3,2,0)$, and the real counts are $(3,3,3)$. With these dummies first on tapes 1 and 2, Algorithm C5.5.4.3.7 has work 24 and $K=3$, and $24+3=27=3\times9$.

*Correctness.* Invariant: before each step, $0\le d_k\le c_k$ for all $k$ and $\sum_k(c_k-d_k)=S+(\text{steps left})$. Because $S\ge2$, the sum is at least 2 before every step, so the tape with the greatest $c_k-d_k$ has at least one real place left and the step is allowed. After $D$ steps the sum is $S$, and the dummies are $D$. The result is a padded cascade distribution of level $n$ for $S$ runs.

*Cost.* One step takes $O(p)$ time, and $D<t_n-t_{n-1}$ because $n$ is least. So the procedure takes $O(p\,t_n)$ time.

*Check.* The rule is not the best. For $T=4$ and $S=9$ the work is 24 by the rule, and the placement $d=(1,2,2)$ gives 23. A search over all numbers $d_k$ of dummies placed first on the tapes, for $T=4$ and all $S$ from 4 to 69, found a better placement than the rule in 50 of the 66 cases. The gap was at most 4 units, and at most 5.6 percent of the work. For $T=4$, 5 and 6 and all $S$ from 4 to 300, the rule was worse than filling the largest tapes with dummies first in 0, 13 and 14 of the 297 cases, and worse than filling the smallest tapes first in 0, 36 and 49 of the 297 cases. The rule is a heuristic of the handbook, and this text does not prove it optimum.

### Comparison with the polyphase merge

**Table 4.** The work of the cascade merge, with the copies skipped, and the optimum work of the polyphase merge from Theorem C5.5.4.2.8, for $T=4$, 6 and 8 and five numbers $S$ of runs. The cascade work uses the rule of Algorithm C5.5.4.3.8 and Algorithm C5.5.4.3.7. The polyphase work is the least over all levels and placements, found by the sum of the merge numbers. The passes are the work divided by $S$.

| $T$ | $S$ | cascade level | cascade work with the copies | cascade work, copies skipped | cascade passes | polyphase optimum work | polyphase passes | cascade excess |
|---|---|---|---|---|---|---|---|---|
| 4 | 20 | 4 | 80 | 71 | 3.550 | 60 | 3.000 | 18.3 percent |
| 4 | 60 | 5 | 300 | 267 | 4.450 | 244 | 4.067 | 9.4 percent |
| 4 | 120 | 6 | 720 | 639 | 5.325 | 560 | 4.667 | 14.1 percent |
| 4 | 200 | 7 | 1400 | 1239 | 6.195 | 1042 | 5.210 | 18.9 percent |
| 4 | 500 | 8 | 4000 | 3555 | 7.110 | 3041 | 6.082 | 16.9 percent |
| 6 | 20 | 3 | 60 | 58 | 2.900 | 44 | 2.200 | 31.8 percent |
| 6 | 60 | 4 | 240 | 228 | 3.800 | 170 | 2.833 | 34.1 percent |
| 6 | 120 | 4 | 480 | 463 | 3.858 | 405 | 3.375 | 14.3 percent |
| 6 | 200 | 5 | 1000 | 959 | 4.795 | 728 | 3.640 | 31.7 percent |
| 6 | 500 | 5 | 2500 | 2419 | 4.838 | 2163 | 4.326 | 11.8 percent |
| 8 | 20 | 2 | 40 | 39 | 1.950 | 36 | 1.800 | 8.3 percent |
| 8 | 60 | 3 | 180 | 177 | 2.950 | 151 | 2.517 | 17.2 percent |
| 8 | 120 | 3 | 360 | 354 | 2.950 | 332 | 2.767 | 6.6 percent |
| 8 | 200 | 4 | 800 | 782 | 3.910 | 616 | 3.080 | 26.9 percent |
| 8 | 500 | 4 | 2000 | 1968 | 3.936 | 1816 | 3.632 | 8.4 percent |

In all 15 rows the polyphase merge does less work than the cascade merge with the copies skipped, and the cascade work is between 6.6 and 34.1 percent above it. The cascade passes jump when the level grows. For $T=6$ the passes are 3.800 at $S=60$ and 3.858 at $S=120$, because both use level 4, and they jump to 4.795 at $S=200$, which uses level 5. Polyphase passes grow more evenly, because the optimum placement chooses among levels. Table 2 shows that the cascade coefficient of $\ln S$ is smaller than the polyphase coefficient from $T=7$ on, but for $T=8$ and $S=10000$, computed in the same way, polyphase still wins with 5.265 passes against 5.912. The data do not reach the range where the coefficient decides.

### The exercises

The table lists the exercises 1 to 13 of Section 5.4.3. The ratings and markers come from the map. The Topic column gives the subject in one phrase. X3 has no solutions of Section 5.4.3 yet.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.4.3-1 | 10 |  | a comparison of the cascade merge with the tape-splitting polyphase merge of Section 5.4.2, ignoring rewind time | not yet stated | not yet in X3 |
| 5.4.3-2 | 22 | ▶ | the similarities and the differences of the cascade merge and the polyphase merge on three tapes | not yet stated | not yet in X3 |
| 5.4.3-3 | 23 |  | a table of the steps of the cascade merge for 100 initial runs on six tapes | not yet stated | not yet in X3 |
| 5.4.3-4 | 20 | M | cascade distributions as multisets: every multiset of coprime numbers occurs at some level, and the cascade distribution of level $n$ is the largest in each place | not yet stated | not yet in X3 |
| 5.4.3-5 | 20 | ▶ | a convolution law for the cascade numbers of six tapes | not yet stated | not yet in X3 |
| 5.4.3-6 | 20 | M | a matrix whose powers have the six-tape cascade numbers in the first row | not yet stated | not yet in X3 |
| 5.4.3-7 | 20 | M | the work that is saved when the one-way merges of a perfect distribution are skipped | not yet stated | not yet in X3 |
| 5.4.3-8 | 23 | HM | the partial fraction form of the generating function of the cascade numbers | not yet stated | not yet in X3 |
| 5.4.3-9 | 26 | HM | closed forms for the counts on the other tapes | not yet stated | not yet in X3 |
| 5.4.3-10 | 28 | ▶ M | the generating functions from the relations of the counts to the first count, with a family of polynomials | not yet stated | not yet in X3 |
| 5.4.3-11 | 38 | M | the generating function as a ratio of two explicit polynomials with no common factor | not yet stated | not yet in X3 |
| 5.4.3-12 | 40 | M | a proof that Ferguson's placement of the dummy runs is optimum for the first pass | not yet stated | not yet in X3 |
| 5.4.3-13 | 40 |  | overlapping the rewind time of the cascade merge with an extra tape | not yet stated | not yet in X3 |

### Lean

The project tamnd/taocp-lean has no Volume 3 sorting file, and `TAOCP.fibInt` of TAOCP/Notation/Fibonacci.lean is the only Fibonacci notion it holds, which fits the case $p=2$ of the totals. Mathlib has `Nat.fib`. The padded distribution, the pass with dummies and the merge are not in Lean yet. A statement of part (b) of Theorem C5.5.4.3.6 would define the pass on queues of places with lengths, and prove by induction on the passes that the total real length on the tapes is constant and that each pass reads all of it.

### Notes and history

Knuth notes that one extra tape lets most of the rewind time overlap with merging in the cascade merge, and he refers to Section 5.4.6 for more. The rule of Algorithm C5.5.4.3.8 is not the distribution of D. E. Ferguson, which this text does not reproduce. Ferguson's distribution lays the runs on the tapes so that many of the merges of the first pass become copies, and Exercise 5.4.3-12 asks for a proof that it is optimum for the first pass. Knuth describes a compromise between polyphase and cascade, in which each phase uses merges of $T-1$ ways down to $P$ ways for a fixed $P$, and he says that no compromise is much better than cascade itself. Hybrids of balanced and polyphase merging are credited to Th. L. Johnsen, and a balanced merge that overlaps the rewind to M. A. Goetz. The comparison of Table 4 counts reads only and ignores rewind time, as Exercise 5.4.3-1 does.
