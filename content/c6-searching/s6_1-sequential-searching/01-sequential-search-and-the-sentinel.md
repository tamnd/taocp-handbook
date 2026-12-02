---
title: Sequential search, the sentinel and the ordered table
follows: "6.1"
nodes: ["Program 6.1S", "6.1-(1)", "6.1-(2)", "Algorithm 6.1Q", "Program 6.1Q", "6.1-thm-two-tests", "6.1-prog-unrolled", "Algorithm 6.1T", "6.1-ex-hand-q"]
sources: [Knu98]
reads_with: []
requires: [P4]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Sequential search, the sentinel and the ordered table

### Overview

Section 6.1 opens with the search that reads the records in order. The text gives it as a MIX program, defines the two numbers that fix its running time, and then improves it twice. The first improvement puts a copy of the argument after the last record, so that the loop needs one test and not two. The second improvement copies the body of the loop, so that half of the counter steps disappear. A table in increasing key order has a third form of the search, which stops as soon as the keys pass the argument. This part of C6 explains these programs, proves the cost formulas, and finds the exact limits where each improvement pays. It uses the terms of Chapter 6 (record, key, argument, successful and unsuccessful search).

### The ideas

**Count the comparisons.** The cost of a sequential search is a function of two numbers: $C$, the number of comparisons of keys, and $S$, which is $1$ after a success and $0$ after a failure. A success at position $i$ has $C=i$. A failure has $C=N$. The running time of a program is a linear function of $C$ and $S$.

**One test in the loop.** The plain loop asks two questions per record: is this the key, and is this the end of the table. If the table has a record $N+1$ that holds a copy of $K$, the first question always gets a yes at the latest at that record, so the second question moves out of the loop. The loop then runs at most $N+1$ times and the program asks at the end whether the stop was at a real record. The copy is a sentinel.

**Share the counter step.** The loop of the sentinel search has three instructions: add $1$ to the index, compare, jump back. Two copies of the compare in one pass of the loop let the index step by $2$, so one index step serves two comparisons. The saving is one eighth of the time of the sentinel loop and thirty percent of the time of the plain loop.

**Order helps a failure.** When the keys are in increasing order, a search for an absent $K$ stops at the first record whose key is at least $K$. The failure no longer needs the whole table. With a sentinel of infinity after the last record, the loop still has one test.

**Where each change pays.** Each change costs a few set-up steps and saves a little in each pass. A short table does not repay the set-up. The theorem below gives the exact thresholds, and the hand run shows a case near each of them.

### Definitions, results and proofs

**Definition C6.6.1.1 (the cost numbers $C$ and $S$ of a sequential search).** In a search of a table of $N\ge1$ records for the argument $K$, let $C$ be the number of comparisons of $K$ with a key, as the plain loop makes them, and let $S=1$ if the search succeeds and $S=0$ if it fails. Under the plain loop, a success at position $i$ has $C=i$ and $S=1$, and a failure has $C=N$ and $S=0$.

Node: 6.1-(1) · Lean: `TAOCP.S6_1.seqSearch`, `TAOCP.S6_1.seqCost`, `TAOCP.S6_1.seqCost_of_search` (partial)

*Explanation.* The pair $(C,S)$ is all that the running time of the programs of this part depends on. The sentinel loops of this part make $C+1-S$ comparisons, and the formulas below are written in the $C$ and $S$ of the plain loop.

*Example.* A table with the keys $12,\ 5,\ 31,\ 8$ and the argument $31$ gives $C=3$ and $S=1$. The argument $7$ gives $C=4$ and $S=0$. A table of one record with the key $5$ and the argument $5$ gives $C=1$ and $S=1$.

**Theorem C6.6.1.2 (the mean cost of a successful search).** If the $N$ keys are equally likely to be the argument, the mean of $C$ in a successful search is $(N+1)/2$, and the variance of $C$ is $(N^2-1)/12$. The standard deviation is $\sqrt{(N^2-1)/12}$, which is $N/\sqrt{12}\,(1+O(1/N^2))\approx0.289N$.

Node: 6.1-(2) · Lean: `TAOCP.S6_1.mean_seqCost`, `TAOCP.S6_1.variance_uniform` (partial)

*Explanation.* The mean says that a successful search reads half of the table on the average. The deviation is of the order of $N$ itself, so single searches differ much from the mean. The variance is that of the uniform distribution on $\{1,\ldots,N\}$.

*Example.* For $N=7$ the values $C=1,\ldots,7$ each have probability $1/7$, the mean is $4$ and the variance is $(49-1)/12=4$, so the deviation is $2$. For $N=2$ the mean is $3/2$ and the variance is $(4-1)/12=1/4$, which is the variance of the values $1$ and $2$ with equal weight.

*Proof.* The mean is $\frac1N\sum_{i=1}^Ni=\frac{N+1}2$. For the second moment, $\frac1N\sum_{i=1}^Ni^2=\frac{(N+1)(2N+1)}6$. The variance is $\frac{(N+1)(2N+1)}6-\frac{(N+1)^2}4=\frac{(N+1)(4N+2-3N-3)}{12}=\frac{(N+1)(N-1)}{12}$. The square root is $\frac N{\sqrt{12}}\sqrt{1-N^{-2}}$, and $1/\sqrt{12}=0.28868\ldots$. $\blacksquare$

**Theorem C6.6.1.3 (when the sentinel wins).** Let $T_S=5C-2S+3$ and $T_Q=4C-4S+10$. In a successful search ($S=1$, $C=i$), $T_Q<T_S$ if and only if $C\ge6$, and $T_Q=T_S$ if and only if $C=5$. In a failure ($S=0$, $C=N$), $T_Q<T_S$ if and only if $N\ge8$, and $T_Q=T_S$ if and only if $N=7$.

Node: 6.1-thm-two-tests · Lean: not yet stated

*Explanation.* The constant of the sentinel program is $10$ against $3$ for the plain program, and each pass is one unit cheaper. So the sentinel program needs a few passes to repay the set-up. The theorem fixes the numbers.

*Example.* With $N=10$ and a success at $i=3$: $T_S=5\cdot3-2+3=16$ and $T_Q=12-4+10=18$, so the plain loop is faster. At $i=5$ both take $26$. At $i=6$: $T_S=31$ and $T_Q=30$. For a failure with $N=7$ both take $38$, and with $N=8$ the times are $43$ and $42$.

*Proof.* In a success, $T_S-T_Q=(5C-2+3)-(4C-4+10)=C-5$. This is positive if and only if $C\ge6$ and zero if and only if $C=5$. In a failure, $T_S-T_Q=(5N+3)-(4N+10)=N-7$, which is positive if and only if $N\ge8$ and zero if and only if $N=7$. $\blacksquare$

### Algorithms and programs

**Program C6.6.1.4 (the plain sequential search in MIX).** Input: the keys $K_1,\ldots,K_N$ at the words `KEY+1`, $\ldots$, `KEY+N` and the argument at `K`. Output: control reaches `FOUND` with $\mathrm{rI2}=i-N$ when $K=K_i$, and reaches `NOTFND` otherwise.

Node: Program 6.1S · Lean: not yet stated

*The idea.* Keep $i-N$ in index register 2, so that the end test is the sign test of the register.

*The steps.* The times are $2u$ for `LDA` and `CMPA` and $1u$ for the other instructions.

```text
        LDA   K            1       rA <- K
        ENT2  1-N          1       rI2 <- 1-N, that is i=1
LOOPS   CMPA  KEY+N,2      C       compare K with K_i
        JE    FOUND        C       leave if equal
        INC2  1            C-S     i <- i+1
        J2NP  LOOPS        C-S     repeat while i <= N
NOTFND  ...                1-S     leave: not in the table
```

*A worked run.* Take $N=3$, $\mathrm{KEY}=(9,4,6)$ and $K=6$. After `ENT2` the register is $1-3=-2$, which stands for $i=1$. Pass 1 compares $9$ with $6$, no jump, adds $1$ to get $-1$ and the test `J2NP` ($\mathrm{rI2}\le0$) repeats. Pass 2 compares $4$, then $\mathrm{rI2}=0$ and the loop repeats. Pass 3 compares $6$ and jumps to `FOUND` with $\mathrm{rI2}=0=3-3$. So $C=3$, $S=1$. The time is $2+1+3\cdot(2+1)+2\cdot(1+1)=16$ units, and the formula $5C-2S+3=15-2+3=16$ agrees.

*Correctness.* Invariant at `LOOPS`: $\mathrm{rI2}=i-N$ with $1\le i\le N$, and $K\ne K_j$ for all $j<i$. It holds on the first arrival with $i=1$. If the comparison finds equality, the search ends with the right $i$. Otherwise `INC2` makes $i$ one larger and the invariant extends to $j\le i$. When $i=N+1$ the register is $1>0$, the test `J2NP` falls through, and $K\ne K_j$ for all $j\le N$. The register grows by one per pass, so the loop stops.

*Cost.* The instruction `CMPA` and `JE` run $C$ times each and take $3C$ units. `INC2` and `J2NP` run once for each pass that does not succeed, that is $C-S$ times, and take $2(C-S)$ units. The start takes $3$ units. The total is $3+3C+2C-2S=5C-2S+3$ units. A success at $i$ takes $5i+1$ units and a failure takes $5N+3$ units.

**Algorithm C6.6.1.5 (sequential search with a sentinel).** Input: records $R_1,\ldots,R_N$ with $N\ge1$, room for one more record $R_{N+1}$, and the argument $K$. Output: the index $i\in\{1,\ldots,N\}$ with $K_i=K$, or the answer "absent".

Node: Algorithm 6.1Q · Lean: not yet stated

*The idea.* Write $K$ in the key of record $N+1$. The scan cannot run past this record, so it needs no test of the index.

*The steps.*

```text
function find_with_sentinel(K):
    key[N+1] <- K
    i <- 1
    while key[i] != K:
        i <- i + 1
    if i <= N: return i
    else: return absent
```

*A worked run.* The table is $(40,\,15,\,23,\,8)$, so $N=4$, and the argument is $K=19$. The sentinel makes $\mathit{key}=(40,15,23,8,19)$. The pass tests $i=1$: $40\ne19$. Then $i=2$: $15\ne19$. Then $i=3$: $23\ne19$. Then $i=4$: $8\ne19$. Then $i=5$: $19=19$, the loop ends. As $5>4$ the answer is absent. The loop made $5=N+1$ comparisons.

*Correctness.* Invariant at the head of the loop: $1\le i\le N+1$ and $K\ne\mathit{key}[j]$ for all $j<i$. It holds with $i=1$. The test $\mathit{key}[i]\ne K$ cannot hold at $i=N+1$, so the index never passes $N+1$ and the loop ends. When the loop ends, $\mathit{key}[i]=K$ and $K\ne\mathit{key}[j]$ for $j<i$. If $i\le N$ this $i$ is the first match. If $i=N+1$ the match is the sentinel, and by the invariant no real key equals $K$.

*Cost.* A success at $i$ makes $i$ comparisons. A failure makes $N+1$. So the loop makes $C+1-S$ comparisons in the notation of the definition above, where $C$ is the count of the plain loop.

**Program C6.6.1.6 (the sentinel search in MIX).** Input and output as for the plain program, with room at `KEY+N+1`. The register $\mathrm{rI2}$ holds $i-N$.

Node: Program 6.1Q · Lean: not yet stated

*The idea.* The three instructions of the loop are an increment, a compare and one jump back. The index starts at $0$ so that the first increment gives $1$.

*The steps.*

```text
        LDA   K            1       rA <- K
        STA   KEY+N+1      1       key[N+1] <- K
        ENT2  -N           1       i <- 0
LOOPQ   INC2  1            C+1-S   i <- i+1
        CMPA  KEY+N,2      C+1-S   compare K with key[i]
        JNE   LOOPQ        C+1-S   again while different
        J2NP  FOUND        1       i <= N: success
NOTFND  ...                1-S
```

*A worked run.* Table $(40,15,23,8)$, $N=4$, $K=23$. After the first three instructions $\mathrm{rI2}=-4$. The loop runs: $\mathrm{rI2}=-3$, key $40$ differs, jump back. $\mathrm{rI2}=-2$, key $15$ differs. $\mathrm{rI2}=-1$, key $23$ is equal, no jump. Then $J2NP$ sees $-1\le0$ and goes to `FOUND` with $i=3$. The loop made $3=C+1-S$ passes with $C=3$, $S=1$. The time is $2+2+1+3\cdot(1+2+1)+1=18$ units, and the formula $4C-4S+10=12-4+10=18$ agrees.

*Correctness.* The invariant of the algorithm holds with $\mathrm{rI2}=i-N$, and the final test `J2NP` is the test $i\le N$.

*Cost.* The loop has $C+1-S$ passes of $1+2+1=4$ units each, the start takes $2+2+1=5$ units and the exit test takes $1$ unit. The total is $4(C+1-S)+6=4C-4S+10$ units.

**Program C6.6.1.7 (the sentinel search with two copies of the loop).** Same input and output as the program with a sentinel. The index goes up by $2$ in each pass.

Node: 6.1-prog-unrolled · Lean: not yet stated

*The idea.* Put two compares in one pass: the first at index $i$ and the second at index $i+1$. The loop adds $2$ once. If the second compare finds the key, one more increment fixes the index.

*The steps.* The register $\mathrm{rI2}$ holds $i-N$, and starts at $-1-N$, that is $i=-1$.

```text
        LDA   K            1                 rA <- K
        STA   KEY+N+1      1                 key[N+1] <- K
        ENT2  -1-N         1                 i <- -1
LOOP2   INC2  2            A                 i <- i+2
        CMPA  KEY+N,2      A                 compare K with key[i]
        JE    DONE2        A                 found at i
        CMPA  KEY+N+1,2    B                 compare K with key[i+1]
        JNE   LOOP2        B                 again if different
        INC2  1            D                 found at i+1: i <- i+1
DONE2   J2NP  FOUND        1                 i <= N: success
NOTFND  ...                1-S
```

The counts are $A=\lfloor (C-S+2)/2\rfloor$, $B=\lfloor(C-S+1)/2\rfloor$ and $D=(C-S)\bmod2$.

*A worked run.* Table $(40,15,23,8)$, $N=4$, argument $K=8$, so the sentinel is $8$ at $\mathit{key}[5]$. After the set-up $\mathrm{rI2}=-5$ ($i=-1$). Pass 1: $\mathrm{rI2}=-3$ ($i=1$), compare with $40$, no; compare with $\mathit{key}[2]=15$, no; jump back. Pass 2: $\mathrm{rI2}=-1$ ($i=3$), compare with $23$, no; compare with $\mathit{key}[4]=8$, equal, so the jump back does not happen. `INC2 1` gives $\mathrm{rI2}=0$ ($i=4$), and `J2NP` goes to `FOUND`. Here $C=4$, $S=1$, $C-S=3$, so $A=\lfloor5/2\rfloor=2$, $B=\lfloor4/2\rfloor=2$ and $D=1$. The time is $5+2\cdot4+2\cdot3+1+1=21$ units.

*Correctness.* Invariant at `LOOP2`: $i$ is odd, $i\ge-1$, and $K\ne\mathit{key}[l]$ for all $1\le l\le i+1$. It holds on the first arrival with $i=-1$, where the range is empty. A pass sets $i\leftarrow i+2$ and compares $K$ with $\mathit{key}[i]$ and then with $\mathit{key}[i+1]$. By the invariant no match lies at or before the old $i+1$, and the sentinel matches at $N+1$, so the old $i+1$ is at most $N$ and the new $i$ is at most $N+1$. The position $N+2$ is never read: if the new $i$ is $N+1$ the first compare matches the sentinel and the loop leaves before the second compare. If both compares fail, the invariant holds for the new $i$. The loop stops at the latest in the pass that compares the sentinel. The fix-up `INC2 1` runs only when the second compare of the last pass found the key, and then $i+1$ is the match. The final test `J2NP` is the test $i\le N$.

*Cost.* Let $m=C-S$ be the number of positions passed before the stop. The first compare of the passes runs $\lfloor m/2\rfloor+1=A$ times, and the second compare runs $\lfloor(m+1)/2\rfloor=B$ times. The fix-up runs when $m$ is odd, that is $D=m\bmod2$. The time is $5+4A+3B+D+1$ units, where $4A$ counts `INC2`, `CMPA` and `JE` ($1+2+1$), $3B$ counts the second `CMPA` and the jump ($2+1$), and the fix-up takes one unit. For even $m$ this is $5+4(m/2+1)+3(m/2)+1=\tfrac72m+10$. For odd $m$ it is $5+4\frac{m+1}2+3\frac{m+1}2+1+1=\tfrac72m+10+\tfrac12$. So the time is $3.5(C-S)+10+\tfrac12((C-S)\bmod2)$ units. The time is $T_S=5C-2S+3$ for the plain loop, so for large $C$ the saving is $1.5C$ of $5C$, that is thirty percent.

**Algorithm C6.6.1.8 (sequential search in an ordered table).** Input: $K_1<K_2<\cdots<K_N$ with a sentinel key $K_{N+1}=\infty$ and the argument $K$. Output: success with the index $i$ when $K=K_i$, otherwise failure.

Node: Algorithm 6.1T · Lean: not yet stated

*The idea.* Stop at the first key that is at least $K$. Then one equality test settles the answer.

*The steps.*

```text
function find_in_order(K):
    key[N+1] <- infinity
    i <- 1
    while K > key[i]:
        i <- i + 1
    if K = key[i]: return i
    else: return absent
```

*A worked run.* The table is $(4,9,15,22,30,41)$, $N=6$. For $K=22$: $i=1$: $22>4$; $i=2$: $22>9$; $i=3$: $22>15$; $i=4$: $22>22$ is false, so the loop ends. As $K=\mathit{key}[4]$ the answer is $4$, after $4$ comparisons of the loop test. For $K=17$: $17>4$, $17>9$, $17>15$ are true, and $17>22$ is false at $i=4$. Now $17\ne22$, so the answer is absent, again after $4$ tests. For $K=50$ the tests run at $i=1,\ldots,6$ and stop at $i=7$ on the sentinel, after $7$ tests.

*Correctness.* Invariant at the head of the loop: $1\le i\le N+1$ and $K>K_j$ for all $j<i$. It holds with $i=1$. The sentinel is larger than $K$, so the loop stops at $i\le N+1$. At the stop $K\le K_i$ and $K>K_{i-1}$. Since the keys increase, $K$ can equal only $K_i$ among all keys, which the last test settles.

*Cost.* The loop makes $i$ tests when it stops at $i$. A success at $i$ costs $i$ tests. An argument that lies in the gap just below $K_j$ (that is $K_{j-1}<K<K_j$, with $K_0=-\infty$) costs $j$ tests, for $j=1,\ldots,N+1$. If the $N+1$ gaps are equally likely, the mean over the failures is $\frac1{N+1}\sum_{j=1}^{N+1}j=\frac{N+2}2$. A failure in the plain loop of the first part always takes $N$ comparisons, so the failures of the ordered loop cost about half as much. A success has the mean $(N+1)/2$ as before.

*Hand run of the three programs on one table.* Table $(31,7,52,19,44,3,60,25)$, $N=8$, with all times in units, computed from the formulas above.

| argument | $C$ | $S$ | plain | sentinel | two copies |
|---|---|---|---|---|---|
| $19$ (position 4) | 4 | 1 | $21$ | $22$ | $21$ |
| $60$ (position 7) | 7 | 1 | $36$ | $34$ | $31$ |
| $40$ (absent) | 8 | 0 | $43$ | $42$ | $38$ |

For $K=19$: the plain program takes $5\cdot4-2+3=21$, the sentinel $4\cdot4-4+10=22$ and the two-copy program $3.5\cdot3+10+0.5=21$. For $K=60$: $5\cdot7+1=36$, $4\cdot7-4+10=34$ and $3.5\cdot6+10=31$. For $K=40$ the table has no such key, $C=8$: $5\cdot8+3=43$, $4\cdot8+10=42$ and $3.5\cdot8+10=38$.

| $N=10$, position $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | absent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| plain | 6 | 11 | 16 | 21 | 26 | 31 | 36 | 41 | 46 | 51 | 53 |
| sentinel | 10 | 14 | 18 | 22 | 26 | 30 | 34 | 38 | 42 | 46 | 50 |
| two copies | 10 | 14 | 17 | 21 | 24 | 28 | 31 | 35 | 38 | 42 | 45 |

For a table of $N=100$ keys and a uniform argument the mean time of a success is $253.5$ for the plain loop, $208.0$ for the sentinel and $183.5$ for the two-copy loop, and a failure takes $503$, $410$ and $360$. For $N=1000$ the means are $2503.5$, $2008.0$ and $1758.5$.

### The exercises

The table lists the exercises of Section 6.1 that this part uses. The full table of the 22 exercises is in the last part of this chapter. The ratings come from the map. The Solution column names the solutions in X3.

| Exercise | Rating | Markers | Solution |
|---|---|---|---|
| 6.1-1 | 20 | M | X3, Exercise 6.1-1 |
| 6.1-2 | 15 |  | X3, Exercise 6.1-2 |
| 6.1-3 | 16 |  | X3, Exercise 6.1-3 |
| 6.1-4 | 17 | ▶ | X3, Exercise 6.1-4 |
| 6.1-5 | 20 |  | X3, Exercise 6.1-5 |
| 6.1-6 | 20 | ▶ | X3, Exercise 6.1-6 |

The order of work: do Exercise 6.1-2 first, then Exercises 6.1-3 and 6.1-4, which move the plain loop and the sentinel to a linked list. Exercises 6.1-5 and 6.1-6 are about the unrolled loop. Exercise 6.1-1 is the deviation, and it is a sum of the kind of the first theorem above.

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V3/S6_1.lean`, in the namespace `TAOCP.S6_1`. It has no `sorry`. It defines the sequential search `TAOCP.S6_1.seqSearch` on a list and the number of key comparisons `TAOCP.S6_1.seqCost`. It proves that the search returns the first match and `none` exactly for an absent key (`TAOCP.S6_1.seqSearch_eq_some_iff`, `TAOCP.S6_1.seqSearch_eq_none_iff`), that a success at the record with index $i$, counted from 0, makes $i+1$ comparisons (`TAOCP.S6_1.seqCost_of_search`), and that on a list without repetitions the mean over equally likely keys is $(N+1)/2$ (`TAOCP.S6_1.mean_seqCost`). The variance $(N^2-1)/12$ is `TAOCP.S6_1.variance_uniform`. The Node lines with "partial" are weaker than the item: the failure case and the approximation of the standard deviation are not stated. Exercises 6.1-1 and 6.1-7 are stated and proved (`TAOCP.S6_1.Ex1.solved`, `TAOCP.S6_1.Ex7.solved`, files in `TAOCP/Solutions/S6_1/`), and so are 6.1-10, 6.1-14 and 6.1-16 (`TAOCP.S6_1.Ex10.solved`, `TAOCP.S6_1.Ex14.solved`, `TAOCP.S6_1.Ex16.solved`), which belong to the other parts. Left out: the MIX programs and their times, the sentinel search, and the search in an ordered table.

### Notes and history

Algorithm S is the form of sequential search that every programmer knows, and the sentinel version is a standard speed-up: an inner loop that tests two conditions should test one. The text refers to a note of 1974 in which the same idea is applied to high level languages. The unrolled loop saves about thirty percent of the running time of the plain loop on a large table. The ordered table is the first case where the order of keys speeds up a search, which Section 6.2 uses in full.
