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

Searching a table by reading its records in order looks too simple to need analysis, yet a program that does it can be sped up twice, and each speed-up has a price that must be weighed against its gain. Section 6.1 writes the plain search as a MIX program and fixes its running time by two numbers. A copy of the argument placed after the last record then lets the loop make one test instead of two. A second copy of the loop body halves the counter steps. When the table is in increasing order, a third form of the search stops as soon as the keys pass the argument. The proofs below give the cost formulas and the exact points at which each change begins to pay. They use the vocabulary of Chapter 6: record, key, argument, successful and unsuccessful search.

### The ideas

The cost of a sequential search depends on two numbers: $C$, the number of comparisons of keys, and $S$, which is $1$ after a success and $0$ after a failure. A success at position $i$ has $C=i$ and a failure has $C=N$. The running time of each program below is a linear function of $C$ and $S$, so improving a program means lowering the coefficients.

The plain loop asks two questions of every record: is this the key, and is this the end of the table. Suppose the table has a record $N+1$ that holds a copy of $K$. Then the first question is answered yes at that record at the latest, so the second question can leave the loop, which runs at most $N+1$ times; a single test afterwards tells whether the stop was at a real record. The copy is a sentinel.

The loop of the sentinel search has three instructions: add $1$ to the index, compare, jump back. Putting two compares in one pass lets the index step by $2$, so one index step serves two comparisons. That saves one eighth of the time of the sentinel loop and thirty percent of the time of the plain loop.

Order helps a failure. When the keys increase, a search for an absent $K$ may stop at the first record whose key is at least $K$, so the whole table need not be read. With a sentinel of infinity after the last record the loop keeps its single test.

Every one of these changes costs a few steps of set-up and saves a little in each pass, so a short table does not repay it. Where the break-even lies is the subject of the theorem below, and the hand runs at the end show cases on both sides of it.

### Definitions, results and proofs

The running times must be compared on the same footing, so the first step is to say what $C$ and $S$ count.

**Definition C6.6.1.1 (the cost numbers $C$ and $S$ of a sequential search).** In a search of a table of $N\ge1$ records for the argument $K$, let $C$ be the number of comparisons of $K$ with a key, as the plain loop makes them, and let $S=1$ if the search succeeds and $S=0$ if it fails. Under the plain loop, a success at position $i$ has $C=i$ and $S=1$, and a failure has $C=N$ and $S=0$.

Node: 6.1-(1) · Lean: `TAOCP.S6_1.seqSearch`, `TAOCP.S6_1.seqCost`, `TAOCP.S6_1.seqCost_of_search`

The pair $(C,S)$ is all that the running time of the programs below depends on. The sentinel loops make $C+1-S$ comparisons, and every formula is written with the $C$ and $S$ of the plain loop so that the programs can be compared directly.

For the keys $12,5,31,8$ and the argument $31$ the search makes $C=3$ comparisons and succeeds, so $S=1$. For the argument $7$ it reads all four keys and fails, with $C=4$ and $S=0$. A table of one record with key $5$ and argument $5$ gives $C=1$, $S=1$, the smallest cost possible.

How large is $C$ on the average? If every key is equally likely to be wanted, the answer is a short sum.

**Theorem C6.6.1.2 (the mean cost of a successful search).** If the $N$ keys are equally likely to be the argument, the mean of $C$ in a successful search is $(N+1)/2$, and the variance of $C$ is $(N^2-1)/12$. The standard deviation is $\sqrt{(N^2-1)/12}$, which is $N/\sqrt{12}\,(1+O(1/N^2))\approx0.289N$.

Node: 6.1-(2) · Lean: `TAOCP.S6_1.mean_seqCost`, `TAOCP.S6_1.variance_uniform`

A successful search reads half of the table on the average, but the deviation is of the order of $N$ itself, so a single search may differ widely from the mean. This is simply the mean and variance of the uniform distribution on $\{1,\ldots,N\}$. For $N=7$ the values $C=1,\ldots,7$ have probability $1/7$ each, so the mean is $4$ and the variance is $(49-1)/12=4$, and the deviation is $2$, which is half the mean. For $N=2$ the variance is $(4-1)/12=1/4$, which is what the values $1$ and $2$ with equal weight give directly.

*Proof.* The mean is $\frac1N\sum_{i=1}^Ni=\frac{N+1}2$. For the second moment, $\frac1N\sum_{i=1}^Ni^2=\frac{(N+1)(2N+1)}6$. Subtracting the square of the mean, the variance is $\frac{(N+1)(2N+1)}6-\frac{(N+1)^2}4=\frac{(N+1)(4N+2-3N-3)}{12}=\frac{(N+1)(N-1)}{12}$. The square root is $\frac N{\sqrt{12}}\sqrt{1-N^{-2}}$, and $1/\sqrt{12}=0.28868\ldots$. $\blacksquare$

The two programs below are not equally fast, and the next theorem says which wins and where.

**Theorem C6.6.1.3 (when the sentinel wins).** Let $T_S=5C-2S+3$ and $T_Q=4C-4S+10$. In a successful search ($S=1$, $C=i$), $T_Q<T_S$ if and only if $C\ge6$, and $T_Q=T_S$ if and only if $C=5$. In a failure ($S=0$, $C=N$), $T_Q<T_S$ if and only if $N\ge8$, and $T_Q=T_S$ if and only if $N=7$.

Node: 6.1-thm-two-tests · Lean: not yet stated

The set-up of the sentinel program costs $10$ units against $3$ for the plain program, but each pass is one unit cheaper, so the sentinel program must run several passes before it repays the difference. The proof is a subtraction.

With $N=10$ and a success at $i=3$, $T_S=5\cdot3-2+3=16$ and $T_Q=12-4+10=18$, so the plain loop is faster. At $i=5$ both take $26$, and at $i=6$ the times are $31$ and $30$, so the sentinel has just won. For a failure with $N=7$ both take $38$, and with $N=8$ the times are $43$ and $42$.

*Proof.* In a success, $T_S-T_Q=(5C-2+3)-(4C-4+10)=C-5$. This is positive if and only if $C\ge6$ and zero if and only if $C=5$. In a failure, $T_S-T_Q=(5N+3)-(4N+10)=N-7$, which is positive if and only if $N\ge8$ and zero if and only if $N=7$. $\blacksquare$

### Algorithms and programs

The plain search comes first, as a MIX program, since the formula $T_S$ above is its running time.

**Program C6.6.1.4 (the plain sequential search in MIX).** Input: the keys $K_1,\ldots,K_N$ at the words `KEY+1`, $\ldots$, `KEY+N` and the argument at `K`. Output: control reaches `FOUND` with $\mathrm{rI2}=i-N$ when $K=K_i$, and reaches `NOTFND` otherwise.

Node: Program 6.1S · Lean: not yet stated

The program keeps $i-N$ in index register 2, so that the test for the end of the table is a sign test on the register. `LDA` and `CMPA` take $2u$ and the other instructions $1u$.

```text
        LDA   K            1       rA <- K
        ENT2  1-N          1       rI2 <- 1-N, that is i=1
LOOPS   CMPA  KEY+N,2      C       compare K with K_i
        JE    FOUND        C       leave if equal
        INC2  1            C-S     i <- i+1
        J2NP  LOOPS        C-S     repeat while i <= N
NOTFND  ...                1-S     leave: not in the table
```

Take $N=3$, $\mathrm{KEY}=(9,4,6)$ and $K=6$. After `ENT2` the register is $1-3=-2$, which stands for $i=1$. Pass 1 compares $9$ with $6$, finds no match, adds $1$ to get $-1$, and `J2NP` ($\mathrm{rI2}\le0$) repeats. Pass 2 compares $4$ and leaves $\mathrm{rI2}=0$, so the loop repeats. Pass 3 compares $6$ and jumps to `FOUND` with $\mathrm{rI2}=0=3-3$. So $C=3$ and $S=1$. The time is $2+1+3\cdot(2+1)+2\cdot(1+1)=16$ units, and the formula $5C-2S+3=15-2+3=16$ agrees.

The invariant at `LOOPS` is that $\mathrm{rI2}=i-N$ with $1\le i\le N$, and $K\ne K_j$ for all $j<i$. It holds on the first arrival with $i=1$. If the comparison finds equality, the search ends with the right $i$; otherwise `INC2` makes $i$ one larger and the invariant extends to $j\le i$. When $i=N+1$ the register is $1>0$, `J2NP` falls through, and $K\ne K_j$ for all $j\le N$. The register grows by one in each pass, so the loop stops.

For the cost, `CMPA` and `JE` run $C$ times each and take $3C$ units. `INC2` and `J2NP` run once for each pass that does not succeed, that is $C-S$ times, and take $2(C-S)$ units. The start takes $3$ units, so the total is $3+3C+2C-2S=5C-2S+3$. A success at $i$ takes $5i+1$ units and a failure takes $5N+3$.

The next algorithm removes the end test by making sure that the scan cannot leave the table.

**Algorithm C6.6.1.5 (sequential search with a sentinel).** Input: records $R_1,\ldots,R_N$ with $N\ge1$, room for one more record $R_{N+1}$, and the argument $K$. Output: the index $i\in\{1,\ldots,N\}$ with $K_i=K$, or the answer "absent".

Node: Algorithm 6.1Q · Lean: not yet stated

Writing $K$ into the key of record $N+1$ guarantees that the scan stops there if nowhere before, so the loop needs no test on the index.

```text
function find_with_sentinel(K):
    key[N+1] <- K
    i <- 1
    while key[i] != K:
        i <- i + 1
    if i <= N: return i
    else: return absent
```

Let the table be $(40,15,23,8)$, so $N=4$, and let $K=19$. The sentinel makes $\mathit{key}=(40,15,23,8,19)$. The scan tests $i=1,2,3,4$ and finds $40$, $15$, $23$, $8$, all different from $19$, and at $i=5$ it meets $19=19$ and stops. Since $5>4$ the answer is absent, and the loop made $5=N+1$ comparisons, the most that it ever makes.

The invariant at the head of the loop is that $1\le i\le N+1$ and $K\ne\mathit{key}[j]$ for all $j<i$. It holds with $i=1$. The test $\mathit{key}[i]\ne K$ fails at $i=N+1$, so the index never passes $N+1$ and the loop ends. At the end $\mathit{key}[i]=K$ and $K\ne\mathit{key}[j]$ for $j<i$. If $i\le N$ this $i$ is the first match; if $i=N+1$ the match is the sentinel, and by the invariant no real key equals $K$.

A success at $i$ makes $i$ comparisons and a failure makes $N+1$, which is $C+1-S$ in the notation of Definition C6.6.1.1.

Here is the same idea in MIX, where the cost can be counted exactly.

**Program C6.6.1.6 (the sentinel search in MIX).** Input and output as for the plain program, with room at `KEY+N+1`. The register $\mathrm{rI2}$ holds $i-N$.

Node: Program 6.1Q · Lean: not yet stated

The loop is an increment, a compare and one jump back. The index starts at $0$ so that the first increment gives $1$.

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

Take the table $(40,15,23,8)$, $N=4$, $K=23$. After the first three instructions $\mathrm{rI2}=-4$. In the loop, $\mathrm{rI2}=-3$ and the key $40$ differs, so the jump goes back; then $\mathrm{rI2}=-2$ and $15$ differs; then $\mathrm{rI2}=-1$ and the key $23$ is equal, so there is no jump. `J2NP` sees $-1\le0$ and goes to `FOUND` with $i=3$. The loop made $3=C+1-S$ passes with $C=3$ and $S=1$. The time is $2+2+1+3\cdot(1+2+1)+1=18$ units, and the formula $4C-4S+10=12-4+10=18$ agrees.

The invariant of the algorithm holds with $\mathrm{rI2}=i-N$, and the final test `J2NP` is the test $i\le N$. For the cost, the loop has $C+1-S$ passes of $1+2+1=4$ units each, the start takes $2+2+1=5$ units and the exit test takes $1$, so the total is $4(C+1-S)+6=4C-4S+10$.

The loop still spends a third of its instructions on the counter, and a copy of its body removes half of those.

**Program C6.6.1.7 (the sentinel search with two copies of the loop).** Same input and output as the program with a sentinel. The index goes up by $2$ in each pass.

Node: 6.1-prog-unrolled · Lean: not yet stated

Each pass compares at index $i$ and then at index $i+1$, and adds $2$ to the index once. If the second compare finds the key, one more increment repairs the index. The register $\mathrm{rI2}$ holds $i-N$ and starts at $-1-N$, that is $i=-1$.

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

Take the table $(40,15,23,8)$, $N=4$, and the argument $K=8$, so the sentinel is $8$ at $\mathit{key}[5]$. After the set-up $\mathrm{rI2}=-5$, which is $i=-1$. Pass 1 makes $\mathrm{rI2}=-3$ ($i=1$), compares with $40$ and with $\mathit{key}[2]=15$, finds no match, and jumps back. Pass 2 makes $\mathrm{rI2}=-1$ ($i=3$), compares with $23$ and then with $\mathit{key}[4]=8$, which is equal, so the jump back is not taken. `INC2 1` gives $\mathrm{rI2}=0$ ($i=4$) and `J2NP` goes to `FOUND`. Here $C=4$, $S=1$, $C-S=3$, so $A=\lfloor5/2\rfloor=2$, $B=\lfloor4/2\rfloor=2$ and $D=1$, and the time is $5+2\cdot4+2\cdot3+1+1=21$ units.

The invariant at `LOOP2` is that $i$ is odd, $i\ge-1$, and $K\ne\mathit{key}[l]$ for all $1\le l\le i+1$. It holds on the first arrival with $i=-1$, where the range is empty. A pass sets $i\leftarrow i+2$ and compares $K$ with $\mathit{key}[i]$ and then with $\mathit{key}[i+1]$. By the invariant no match lies at or before the old $i+1$, and the sentinel matches at $N+1$, so the old $i+1$ is at most $N$ and the new $i$ is at most $N+1$. Position $N+2$ is never read: if the new $i$ is $N+1$, the first compare meets the sentinel and the loop leaves before the second compare. If both compares fail, the invariant holds for the new $i$. The loop stops at the latest in the pass that compares the sentinel. The repair `INC2 1` runs only when the second compare of the last pass found the key, and then $i+1$ is the match; the final test `J2NP` is the test $i\le N$.

For the cost, let $m=C-S$ be the number of positions passed before the stop. The first compare runs $\lfloor m/2\rfloor+1=A$ times and the second compare runs $\lfloor(m+1)/2\rfloor=B$ times. The repair runs when $m$ is odd, that is $D=m\bmod2$ times. The time is $5+4A+3B+D+1$ units, where $4A$ counts `INC2`, `CMPA` and `JE` ($1+2+1$), $3B$ counts the second `CMPA` and the jump ($2+1$), and the repair takes one unit. For even $m$ this is $5+4(m/2+1)+3(m/2)+1=\tfrac72m+10$. For odd $m$ it is $5+4\frac{m+1}2+3\frac{m+1}2+1+1=\tfrac72m+10+\tfrac12$. So the time is $3.5(C-S)+10+\tfrac12((C-S)\bmod2)$ units. Against $T_S=5C-2S+3$ for the plain loop the saving for large $C$ is $1.5C$ out of $5C$, thirty percent.

The last form uses order instead of tricks with the loop.

**Algorithm C6.6.1.8 (sequential search in an ordered table).** Input: $K_1<K_2<\cdots<K_N$ with a sentinel key $K_{N+1}=\infty$ and the argument $K$. Output: success with the index $i$ when $K=K_i$, otherwise failure.

Node: Algorithm 6.1T · Lean: not yet stated

The scan stops at the first key that is at least $K$, and then one equality test settles the answer.

```text
function find_in_order(K):
    key[N+1] <- infinity
    i <- 1
    while K > key[i]:
        i <- i + 1
    if K = key[i]: return i
    else: return absent
```

The table is $(4,9,15,22,30,41)$, $N=6$. For $K=22$ the loop passes $i=1,2,3$ because $22>4$, $22>9$ and $22>15$, and stops at $i=4$ where $22>22$ is false. Since $K=\mathit{key}[4]$ the answer is $4$, after $4$ tests of the loop condition. For $K=17$ the first three tests pass again and the fourth, $17>22$, fails; now $17\ne22$, so the answer is absent, again after $4$ tests, whereas the plain loop would have read all six keys. For $K=50$ the tests run at $i=1,\ldots,6$ and stop at $i=7$ on the sentinel, after $7$ tests.

The invariant at the head of the loop is that $1\le i\le N+1$ and $K>K_j$ for all $j<i$. It holds with $i=1$. The sentinel is larger than $K$, so the loop stops at some $i\le N+1$, with $K\le K_i$ and $K>K_{i-1}$. Since the keys increase, $K$ can equal only $K_i$ among all keys, which the last test decides.

The loop makes $i$ tests when it stops at $i$, so a success at $i$ costs $i$ tests. An argument in the gap just below $K_j$ (that is, $K_{j-1}<K<K_j$, with $K_0=-\infty$) costs $j$ tests, for $j=1,\ldots,N+1$. If the $N+1$ gaps are equally likely, the mean over the failures is $\frac1{N+1}\sum_{j=1}^{N+1}j=\frac{N+2}2$. A failure of the plain loop always takes $N$ comparisons, so the ordered table halves the cost of failures, while a success keeps the mean $(N+1)/2$.

Now compare the three programs on one table. Take $(31,7,52,19,44,3,60,25)$, $N=8$, with all times in units computed from the formulas above.

| argument | $C$ | $S$ | plain | sentinel | two copies |
|---|---|---|---|---|---|
| $19$ (position 4) | 4 | 1 | $21$ | $22$ | $21$ |
| $60$ (position 7) | 7 | 1 | $36$ | $34$ | $31$ |
| $40$ (absent) | 8 | 0 | $43$ | $42$ | $38$ |

For $K=19$ the plain program takes $5\cdot4-2+3=21$, the sentinel $4\cdot4-4+10=22$ and the two-copy program $3.5\cdot3+10+0.5=21$, so a hit near the front does not repay the set-up. For $K=60$ the times are $5\cdot7+1=36$, $4\cdot7-4+10=34$ and $3.5\cdot6+10=31$. For $K=40$ the table has no such key and $C=8$: $5\cdot8+3=43$, $4\cdot8+10=42$ and $3.5\cdot8+10=38$.

The same comparison for $N=10$, by position of the key, shows the break-even of Theorem C6.6.1.3 in the row of the sentinel: it equals the plain time at position $5$ and beats it from position $6$ on.

| $N=10$, position $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | absent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| plain | 6 | 11 | 16 | 21 | 26 | 31 | 36 | 41 | 46 | 51 | 53 |
| sentinel | 10 | 14 | 18 | 22 | 26 | 30 | 34 | 38 | 42 | 46 | 50 |
| two copies | 10 | 14 | 17 | 21 | 24 | 28 | 31 | 35 | 38 | 42 | 45 |

For a table of $N=100$ keys and a uniform argument the mean time of a success is $253.5$ for the plain loop, $208.0$ for the sentinel and $183.5$ for the two-copy loop, and a failure takes $503$, $410$ and $360$. For $N=1000$ the success means are $2503.5$, $2008.0$ and $1758.5$, so on long tables the gain settles near the thirty percent that the formulas promise.

### The exercises

Exercise 6.1-2 is the place to start. Exercises 6.1-3 and 6.1-4 move the plain loop and the sentinel to a linked list, and Exercises 6.1-5 and 6.1-6 are about the unrolled loop. Exercise 6.1-1, on the deviation, is a sum of the kind in Theorem C6.6.1.2.

| Exercise | Rating | Markers | Solution |
|---|---|---|---|
| 6.1-1 | 20 | M | X3, Exercise 6.1-1 |
| 6.1-2 | 15 |  | X3, Exercise 6.1-2 |
| 6.1-3 | 16 |  | X3, Exercise 6.1-3 |
| 6.1-4 | 17 | ▶ | X3, Exercise 6.1-4 |
| 6.1-5 | 20 |  | X3, Exercise 6.1-5 |
| 6.1-6 | 20 | ▶ | X3, Exercise 6.1-6 |

### Lean

The Lean file for Section 6.1 defines the sequential search on a list together with the number of key comparisons. It proves that the search returns the first match and fails exactly for an absent key, that a success at the record with index $i$, counted from 0, makes $i+1$ comparisons, and that on a list without repetitions the mean over equally likely keys is $(N+1)/2$. The variance $(N^2-1)/12$ is proved as well. The model counts comparisons of keys on a list, so it supports Theorem C6.6.1.2 for successful searches only; the failure case and the approximation of the standard deviation are not stated. The MIX programs and their times, the sentinel search and the search in an ordered table are left out, which means that the thresholds of Theorem C6.6.1.3 rest on the hand calculations above. Exercises 6.1-1, 6.1-7, 6.1-10, 6.1-14 and 6.1-16 are stated and proved, files under `TAOCP/Solutions/S6_1/`.

### Notes and history

Sequential search is the method every programmer writes first, and the sentinel is the standard remedy for a loop that tests two conditions where one will do. The same idea applies in high level languages, as a note of 1974 points out. On a large table the unrolled loop saves about thirty percent of the plain running time. The ordered table is the first case in which the order of the keys speeds up a search, and Section 6.2 uses that order in full.
