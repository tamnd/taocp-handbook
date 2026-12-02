---
title: Brent's variation and ordered hash tables
follows: "6.4"
nodes: ["6.4-def-brent", "6.4-thm-brent-valid", "6.4-def-ordered", "TA7SQJ2WT8", "6.4-thm-ordered-cost", "6.4-alg-brent", "6.4-alg-ordered"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Brent's variation and ordered hash tables

### Overview

Double hashing leaves two costs open. A successful search for a key that was inserted late is long, because the key sits at the end of a long probe path. An unsuccessful search must run to an empty cell. This file treats two changes of the insertion rule. Brent's variation moves one key that is already in the table to a later cell of its own sequence, so that the new key gets a short path, and it lowers the mean cost of a successful search without changing the cost of an insertion by much. Ordered hashing keeps on every probe path the keys in decreasing order, so that an unsuccessful search stops early; it gives the unsuccessful search the mean cost of a successful search in a table with one more key. Both rules keep the table searchable by the plain probe loop.

### The ideas

**Total cost is what counts.** A successful search costs the number of cells on the path up to the key, so the sum over the keys of these numbers is the quantity to lower. Moving key $y$ one step further costs $y$ one probe, and it saves the new key all the probes between its own cell and the cell that $y$ left.

**A table that does not remember the insertion order.** Ordered hashing places the keys so that the final table depends only on the set of keys and on their probe sequences. Then the mean costs can be computed by exchanging the order of the keys.

### Definitions, results and proofs

**Definition C6.6.4.46 (Brent's insertion, the variation of TAOCP Algorithm 6.4D).** Let the table be filled by double hashing, with $h_1$ and $h_2$ as in the previous file, and let the key $K$ be absent. Let $p_0,p_1,\ldots,p_t$ be the probe sequence of $K$ up to the first empty cell $p_t$. If $t\le1$, put $K$ in $p_t$. Otherwise, for $r=1,2,\ldots,t-1$ and for $j=0,\ldots,r-1$ (in this order, with $k=r-j$), let $y$ be the key in $p_j$ and let $q=(p_j+k\,h_2(y))\bmod M$. If $q$ is empty, move $y$ to $q$, put $K$ in $p_j$, and stop. If no such pair exists, put $K$ in $p_t$.

Node: 6.4-def-brent · Lean: not yet stated

*Explanation.* The pair $(j,k)$ means: the new key stops at the $j$-th cell of its path, and the displaced key moves $k$ steps along its own path. The new key then costs $j+1$ probes and the old key costs $k$ probes more, so the insertion adds $j+1+k=r+1$ probes to the total cost of the successful searches, against $t+1$ for the plain rule. The loop over $r$ finds the pair with the least $r$. TAOCP describes the rule with downward steps, as in its Algorithm 6.4D, and the order of the tests is the same.

*Example.* $M=11$, $h_1(K)=K\bmod11$, $h_2(K)=1+(K\bmod10)$. The table holds $23,34,45,56$ in the cells $1,6,7,8$. The key $61$ has $h_1=6$, $h_2=2$, and its path is $6,8,10$, so $t=2$. For $r=1$ the only pair is $j=0$, $k=1$: the key $y=34$ in the cell $6$ has $h_2(34)=5$, and $q=(6+5)\bmod11=0$ is empty. So $34$ moves to the cell $0$, and $61$ goes to the cell $6$. The key $61$ costs $1$ probe instead of $3$, and $34$ costs $3$ probes (cells $1,6,0$) instead of $2$.

*Example.* Same table and $M=11$, and the key $67$ with $h_1=1$, $h_2=8$. The path is $1,9$ and $t=1$, so $67$ goes to the cell $9$ without any move.

**Theorem C6.6.4.47 (Brent's insertion keeps the table searchable).** Suppose that every key of the table sits on its own probe sequence and that all the cells before it on this sequence are occupied. Then the same holds after Brent's insertion, and the plain search loop (follow the sequence until the key or an empty cell) finds every key.

Node: 6.4-thm-brent-valid · Lean: not yet stated

*Explanation.* This is the invariant of the algorithm below. It is the reason why the search routine does not change at all.

*Example.* In the first example above, the key $34$ is now in the cell $0$. Its sequence is $1,6,0$, and the cells $1$ and $6$ are occupied (by $23$ and $61$). The key $61$ is in the first cell of its sequence.

*Example.* If the cell $6$ were empty after the move, a search for $34$ would stop there. The theorem excludes this because the cell $6$ is taken by the new key.

*Proof.* If no key moves, the new key is put at the first empty cell $p_t$ of its sequence, and the cells before it are occupied. Otherwise, the new key $K$ is put at $p_j$, and the cells $p_0,\ldots,p_{j-1}$ before it are occupied. The moved key $y$ was in $p_j$, so it was on its own sequence at some index $s$, and $p_j=y_s$ where $y_i=(h_1(y)+i\,h_2(y))\bmod M$. The cell $q$ is $y_{s+k}$. The cells $y_0,\ldots,y_{s-1}$ are occupied as before. The cell $y_s=p_j$ is occupied by $K$. The cells $y_{s+1},\ldots,y_{s+k-1}$ are occupied: if one of them, say $y_{s+i}$ with $1\le i<k$, were empty, the pair $(j,i)$ with the rank $j+i<r$ would have been taken before, since it is tested before the rank $r$ and its target is empty. So all the cells before $q$ on the sequence of $y$ are occupied, and $q$ is now occupied by $y$. No other key moved. $\square$

**Definition C6.6.4.48 (ordered double hashing).** Fix an order on the keys. To insert $K$, follow the sequence of $K$. At a cell holding a key $y$: if $y>K$, go to the next cell of the sequence of $K$. If $y<K$, put $K$ in the cell, and continue to insert the displaced key $y$ in the same way, from the next cell of the sequence of $y$ (with its own step). At an empty cell put the key held in hand and stop.

Node: 6.4-def-ordered · Lean: not yet stated

*Explanation.* On the sequence of every key, the keys in the earlier cells are larger than the key. The search for an absent key $K$ may stop as soon as it meets a key smaller than $K$ (or an empty cell), because $K$ would have taken that cell.

*Example.* $M=11$, $h_1(K)=K\bmod11$, $h_2(K)=1+(K\bmod10)$. Insert $23$ and then $34$. Both have $h_1=1$. The cell $1$ holds $23<34$, so $34$ takes the cell $1$ and $23$ goes on with its own step $h_2(23)=4$ to the cell $5$.

*Example.* Same table, and insert $12$ ($h_1=1$, $h_2=3$) when the cell $1$ holds $56>12$: the key $12$ goes to the cell $4$ (empty), without swaps.

**Theorem C6.6.4.49 (ordered hashing is independent of the insertion order, TAOCP exercise 6.4-66).** Let the keys with their probe sequences be given, with all keys different. Let $V$ be the property: every key sits on its own sequence, and all the earlier cells of the sequence hold larger keys. Then (a) the insertion rule above maintains $V$ (for the table with the new key added); (b) exactly one table has the property $V$ for a given set of keys, namely the table that results from placing the keys in decreasing order by the plain rule (each key in the first cell of its sequence that is not held by a larger key); so the final table does not depend on the order of insertion.

Node: TA7SQJ2WT8 · Lean: not yet stated

*Explanation.* The insertion with swaps is a way to reach the unique table that the keys in decreasing order would give. In the run below, the same table results from the order given and from the decreasing order.

*Example.* The keys $23$ and $34$ above give the table with $34$ in the cell $1$ and $23$ in the cell $5$, for both orders of insertion. In the decreasing order, $34$ is placed first in the cell $1$, then $23$ finds the cell $1$ occupied by the larger key $34$ and goes on to the cell $5$.

*Example.* Take the keys $12$, $28$ with $M=11$: $12$ has the sequence $1,4,7,10,\ldots$ and $28$ has $6,4,2,\ldots$. Decreasing order: $28$ goes to the cell $6$, then $12$ to the cell $1$. Both are on the first cell of their sequences, and there is no conflict.

*Plan of the proof.* For (a), look at the loop with the key in hand: it holds a key $x$ and a position on the sequence of $x$ such that all earlier cells of $x$'s sequence hold larger keys. For (b), show by induction on the keys in decreasing order that a table with $V$ must put each key where the plain rule does.

*Proof.* (a) At the start the key in hand is $K$ at the index $0$ of its sequence, and the property on the earlier cells is empty. In a step the cell holds $y$. If $y>K$, the cell is a larger key on the sequence of $K$, and the property holds for the next index. If $y<K$, the key $K$ takes the cell: the earlier cells of its sequence hold larger keys by the property, so $K$ satisfies $V$. The displaced key $y$ now stands at its index $s$ in its own sequence, and the cells before are larger than $y$ by $V$ for $y$ before the step; as $y$ moves to the index $s+1$ it needs that the cell $y_s$ (which holds $K>y$) is larger, which is true. The other keys are not touched, and the cells earlier on their sequences are still larger, because a cell only changes by receiving a larger key. At an empty cell the key in hand is placed, and the property holds for it. The loop ends: a swap replaces the key in a cell by a larger key, so the cells only receive larger keys, and the number of swaps is at most $M\cdot N$. Between two swaps the loop goes along a sequence, which has an empty cell among its $M$ cells, so it makes fewer than $M$ steps before it stops or swaps again.

(b) Order the keys $k_1>k_2>\cdots>k_N$. Let $T$ be a table with $V$. The largest key $k_1$ has no larger key, so by $V$ all the cells earlier on its sequence would hold larger keys, and there are none: it sits in the first cell of its sequence, as the plain rule says. Suppose that $k_1,\ldots,k_{i-1}$ are where the plain rule puts them. The key $k_i$ has all the cells before its own one held by larger keys, so by $V$ and the induction these cells are held by some of $k_1,\ldots,k_{i-1}$, and they are exactly those where the plain rule puts the keys. The key $k_i$ is in a cell that is not one of the cells of $k_1,\ldots,k_{i-1}$, and the earlier cells on its sequence are all in this set, so it is in the first cell of its sequence that is not held by a larger key. This is the plain rule. So $T$ is the table of the plain rule, which exists and is unique. $\square$

**Theorem C6.6.4.50 (costs of ordered hashing).** Let the $N$ keys of a table have independent probe sequences with the same distribution, independent of the order of the keys. Then the mean successful cost of the ordered table equals the mean successful cost of the plain table with the same model. Let the search key $K$ have its own sequence with the same distribution, independent of the others, and let its rank among the $N+1$ keys be uniform. Then the mean cost of an unsuccessful search for $K$ in the ordered table with $N$ keys, with the early stop, equals the mean successful cost of a table with $N+1$ keys, which is $C_{N+1}$ of the same model.

Node: 6.4-thm-ordered-cost · Lean: not yet stated

*Explanation.* An unsuccessful search for $K$ in the table of $N$ keys follows the same cells as the search for $K$ in the ordered table of $N+1$ keys, which contains $K$. The early stop is at the cell where $K$ would have been put. So the cost is the cost of a successful search for $K$. The rank of $K$ must be uniform: the largest key always costs $1$ probe, so a search for a key larger than all the others costs $1$ probe, not $C_{N+1}$.

*Example.* For $M=5$ with independent $h_1,h_2$ the ordered unsuccessful means for $N=0,1,2,3$, with the rank of the search key uniform, are $1,\ 11/10,\ 37/30,\ 57/40$, which are the successful means $C_1,\ldots,C_4$ of the same model. The plain unsuccessful means are $1,\ 6/5,\ 3/2,\ 2$.

*Example.* The table of the run below has $8$ keys, with the successful mean $17/8=2.125$, and the unsuccessful search for $78$ takes $2$ probes with the early stop and $6$ probes with the plain rule.

*Proof.* By part (b) of the previous theorem the ordered table is the table that the plain rule gives when the keys are inserted in decreasing order. The probe sequences are independent and identically distributed, and they do not depend on the order of the keys, so inserting in decreasing order is the same as inserting in any fixed order: the table has the same distribution. The cost of a key in a successful search is the index of its cell in its own sequence plus one, which depends only on the table. So the mean successful cost of the ordered table is the mean of the plain table.

For the unsuccessful search, let $K$ be a new key with its own sequence, independent of the others. The search for $K$ in the table of the $N$ keys stops at the first cell of the sequence that is empty or holds a key smaller than $K$, that is, at the first cell not held by a larger key. In the ordered table of the $N+1$ keys, the key $K$ is in the first cell of its sequence that is not held by a larger key (part (b) of the previous theorem). The larger keys sit in the same cells in both tables: the keys larger than $K$ satisfy $V$ among themselves, so by the uniqueness in part (b) they are placed as the table of these keys alone. So the unsuccessful search for $K$ in the table of $N$ keys and the successful search for $K$ in the table of $N+1$ keys read the same cells. The sequences of the $N+1$ keys are independent and identically distributed, and the rank of $K$ is uniform, so the mean cost for $K$ is the mean over the $N+1$ ranks of the cost of the key of that rank. This is the mean successful cost of $N+1$ keys. $\square$

### Algorithms and programs

**Algorithm C6.6.4.51 (insertion with Brent's rule, after the variation of TAOCP Algorithm 6.4D).** Input: a table filled by double hashing, an absent key $K$ and the functions $h_1,h_2$. Output: the table with $K$ inserted.

Node: 6.4-alg-brent · Lean: not yet stated

*The idea.* Compute the path of $K$. If it is longer than one step, look for the cheapest way to put $K$ earlier and move one key on the path.

*The steps.*

```text
function brent_insert(K):
    p <- [h1(K)]
    while T[last(p)] != nil:
        append (last(p) + h2(K)) mod M to p
    t <- length(p) - 1
    if t <= 1:
        T[p[t]] <- K; return
    for r from 1 to t - 1:
        for j from 0 to r - 1:
            k <- r - j
            y <- T[p[j]]
            q <- (p[j] + k * h2(y)) mod M
            if T[q] = nil:
                T[q] <- y; T[p[j]] <- K; return
    T[p[t]] <- K
```

*Invariant.* Before each insertion every key is on its own sequence with all the earlier cells occupied (the theorem that Brent's insertion keeps the table searchable). The loops try the pairs in the order of the total extra cost $r$, so the first pair that works has the least $r$.

*A worked run.* $M=11$, $h_1(K)=K\bmod11$, $h_2(K)=1+(K\bmod10)$. Insert $23,34,45,56$, which need $t=0,1,1,1$ and so go to the cells $1,6,7,8$ with the probes $1,2,2,2$. Insert $61$ as in the example: the table becomes cell $0$: $34$, cell $1$: $23$, cell $6$: $61$, cell $7$: $45$, cell $8$: $56$, and the probes of the keys are as follows.

| key | cells on its sequence up to its cell | probes |
|---|---|---|
| 23 | 1 | 1 |
| 34 | 1, 6, 0 | 3 |
| 45 | 1, 7 | 2 |
| 56 | 1, 8 | 2 |
| 61 | 6 | 1 |

The sum is $9$ for $5$ keys. The plain rule puts $61$ in the cell $10$ with the path $6,8,10$ of $3$ probes, and the sum of the probes is $1+2+2+2+3=10$.

*Cost.* The search of the path costs $t+1$ probes. The loops test at most $\binom t2$ pairs, each with one extra table access, so the insertion costs more than the plain rule, and the saving is on the later searches. Successful searches cost the same as the plain loop, one probe per cell of the key's path.

**Exact and simulated means.** For $M=5$ with independent $h_1$ and $h_2$ (each of the $5\cdot4$ pairs equally likely) the mean successful cost over all the $20^N$ insertion sequences of $N$ keys is exact:

| $N$ | Brent | plain double hashing |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 11/10 | 11/10 |
| 3 | 483/400 = 1.2075 | 37/30 = 1.2333 |
| 4 | 43037/32000 = 1.3449 | 57/40 = 1.425 |

For $M=1009$ (prime) the simulation, with the seed $7$ and $10$ tables for each row, gives the successful means:

| $N$ | $\alpha$ | Brent | plain double hashing |
|---|---|---|---|
| 504 | 0.50 | 1.288 | 1.39 |
| 807 | 0.80 | 1.592 | 1.987 |
| 908 | 0.90 | 1.788 | 2.49 |
| 958 | 0.95 | 1.954 | 3.045 |
| 998 | 0.99 | 2.221 | 4.299 |
| 1008 | 1.00 | 2.375 | 6.122 |

The plain column is close to the uniform value $\frac{1}{\alpha}\ln\frac1{1-\alpha}$. The Brent column grows slowly: the saving is small for a table that is half full and large near full. Brent's analysis gives a limit of about $2.49$ for a full table as $M\to\infty$. The full table with $M=1009$ is still below it, and two tables with $M=10007$ and the same seed give $2.461$.

**Algorithm C6.6.4.52 (insertion into an ordered hash table).** Input: the ordered table, a key $K$ not in it. Output: the table with $K$ inserted.

Node: 6.4-alg-ordered · Lean: not yet stated

*The idea.* Carry a key in hand. Swap it with any smaller key met on its sequence, and go on with the key swapped out, along its own sequence.

*The steps.*

```text
function ordered_insert(K):
    x <- K
    i <- h1(x); c <- h2(x)
    while T[i] != nil:
        if T[i] < x:
            swap(T[i], x)
            c <- h2(x)
        i <- (i + c) mod M
    T[i] <- x
```

*Invariant.* The property $V$ of the theorem holds for the keys in the table and for the key in hand, at the index of the cell that the loop is going to look at.

*A worked run.* $M=11$, $h_1(K)=K\bmod11$, $h_2(K)=1+(K\bmod10)$. Insert $23,34,45,56,12,28,67,89$.

| key | what happens |
|---|---|
| 23 | cell 1 empty: placed |
| 34 | cell 1 holds 23, smaller: swap; 23 (step 4) goes to the cell 5 |
| 45 | cell 1 holds 34: swap; 34 (step 5) goes to the cell 6 |
| 56 | cell 1 holds 45: swap; 45 (step 6) goes to the cell 7 |
| 12 | cell 1 holds 56, larger; next cell 4 is empty: placed |
| 28 | cell 6 holds 34, larger; cell 4 holds 12, smaller: swap; 12 (step 3) tries the cells 7 (holds 45), then 10 (empty): placed |
| 67 | cell 1 holds 56: swap; 56 (step 7) goes to the cell 8 |
| 89 | cell 1 holds 67: swap; 67 (step 8) goes to the cell 9 |

The final table is: cell $1$: $89$, cell $4$: $28$, cell $5$: $23$, cell $6$: $34$, cell $7$: $45$, cell $8$: $56$, cell $9$: $67$, cell $10$: $12$. The successful costs are $23$: $2$, $34$: $2$, $45$: $2$, $56$: $2$, $12$: $4$ (cells $1,4,7,10$), $28$: $2$, $67$: $2$, $89$: $1$, with the sum $17$ and the mean $2.125$. The unsuccessful search for $78$ ($h_1=1$, $h_2=9$) reads the cell $1$ ($89$, larger) and the cell $10$ ($12$, smaller) and stops after $2$ probes. The plain search reads the cells $1,10,8,6,4,2$ and stops at the empty cell $2$ after $6$ probes.

*Cost.* One probe per cell read. A swap does not cost more than one write. The search for a key that is present is the plain loop. The search for an absent key $K$ stops at an empty cell or at a key smaller than $K$.

### The exercises

The table of all $78$ exercises of Section 6.4 is in the last file of this chapter.

### Lean

The file `TAOCP/V3/S6_4.lean` of tamnd/taocp-lean at main (commit 978c0ec) leaves out Brent's variation. Brent's rule and ordered hashing are not stated in Lean yet.

### Notes and history

Richard P. Brent published his variation of double hashing in 1973 [CACM 16 (1973), 105 to 109]. It does more work at an insertion so that the later successful searches are faster, which pays when lookups are much more common than insertions. His analysis gives a mean successful cost that stays bounded as the table fills, with a limit of about $2.49$. The unsuccessful cost is not reduced. Ole Amble asked in 1973 whether the order of the keys can be used so that a search stops at the first smaller key (TAOCP exercise 6.4-66). Amble and Knuth worked out ordered hash tables in Comp. J. 17 (1974). The numbers of the tables on this page were made for this chapter, by exact enumeration for $M=5$ and by simulation for $M=1009$ and $M=10007$.
