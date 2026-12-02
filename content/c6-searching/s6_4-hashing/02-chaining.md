---
title: Chaining
follows: "6.4"
nodes: ["6.4-def-chain", "6.4-(19)", "6.4-(15)", "6.4-alg-separate-chaining", "Algorithm 6.4C", "Program 6.4C"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Chaining

### Overview

When two keys have the same hash value, chaining keeps both in a linked list. The method has two forms. In *separate chaining* each cell is the head of its own list, and the nodes of the lists live outside the table. In *coalesced chaining* the lists live inside the table, in the cells that no hash value has used, and two lists can join. This file gives both methods as pseudocode, proves the exact mean costs of both, runs the second by hand on eight keys, and compares the exact values with the asymptotic formulas.

### The ideas

**One list per hash value.** Separate chaining makes $M$ lists. If the hash values are uniform, the lists have a mean length $N/M$, and a search costs about the length of one list. The table has no limit on $N$, and $\alpha>1$ is allowed.

**The cell as a node.** Coalesced chaining stores the nodes in the table itself, so no memory outside the table is needed. A new key whose cell is taken goes to the free cell with the largest address (a pointer $R$ falls from the top), and the cell is linked at the end of the chain that the key joins. A key that hashes into a cell of another chain joins that chain, and the chains coalesce. The table can hold $M$ keys.

**Why the formulas are exact.** For separate chaining the position in the list is a count of earlier keys with the same hash value, and the mean of a count is a sum of probabilities. For coalesced chaining the key $n+1$ finds the chain end after a number of probes that depends on how the earlier keys joined, and a recurrence of order one gives the closed form.

### Definitions, results and proofs

**Definition C6.6.4.15 (the model of random hashing, TAOCP Section 6.4).** The hash values $h(K_1),\ldots,h(K_N)$ of the keys are independent and uniform in $\{1,\ldots,M\}$. There are $M^N$ equally likely *hash sequences*. The cost $C_N$ is the mean number of probes of a search for a key of the table, with each of the $N$ keys equally likely. The cost $C'_N$ is the mean number of probes of a search for a key that is not in the table, whose hash value is uniform and independent of the table.

Node: 6.4-def-chain · Lean: not yet stated

*Explanation.* A probe is the look at one cell or one node. The model fixes the order of the keys: a table is made by inserting $K_1,K_2,\ldots$ in this order, and the formulas below depend on the rule for this order, which each algorithm states.

*Example.* Let $M=2$ and $N=2$. There are four hash sequences $(1,1),(1,2),(2,1),(2,2)$, each with probability $1/4$. Two of them put both keys in one list.

*Example.* Let $M=3$ and $N=1$. There are three hash sequences, and every search for the one key costs one probe, so $C_1=1$.

**Theorem C6.6.4.16 (separate chaining, TAOCP eq. 6.4(19)).** Insert each new key at the end of the list of its hash value. Let the table have $M$ lists and $N$ keys. For an unsuccessful search that counts the nodes visited, $C'_N=N/M$. For a successful search, $C_N=1+\dfrac{N-1}{2M}$.

Node: 6.4-(19) · Lean: not yet stated

*Explanation.* Both are exact, for every $M\ge1$ and $N\ge0$, and linear in $\alpha$. At $\alpha=1$ a successful search costs $1.5-1/(2M)$ probes. At $\alpha=2$ it costs $2-1/(2M)$ probes. The successful cost is eq. (19) of the book. The book's eq. (18) has the unsuccessful cost $1+N(N-1)/(2M^2)$ instead of $N/M$. It counts the probes of lists that are kept apart inside the table (exercise 34), so an empty first cell costs one probe and a list of $k$ keys costs $k$ probes.

*Example.* Let $M=11$. The table lists the exact values.

| $N$ | $C'_N=N/M$ | $C_N=1+(N-1)/(2M)$ |
|---|---|---|
| 5 | 0.4545 | 1.1818 |
| 11 | 1.0000 | 1.4545 |
| 22 | 2.0000 | 1.9545 |
| 33 | 3.0000 | 2.4545 |

*Example.* Let $M=3$ and $N=3$. Over the $27$ hash sequences and the $3$ keys of each, the total of the successful costs is $27\cdot3\cdot C_3=81\cdot\frac43=108$.

*Proof.* The unsuccessful search for a key with the hash value $v$ visits all the nodes of the list $v$. The list $v$ has the length $L_v$, the number of keys $K_j$ with $h(K_j)=v$. For a uniform $v$, the mean is $\frac1M\sum_vE(L_v)=\frac1M\,E(\sum_vL_v)=N/M$, because the lengths add up to $N$.

For the successful search, take the key $K_j$ and the keys inserted before it. The probes to find $K_j$ are $1$ plus the number of the keys $K_i$ with $i<j$ and $h(K_i)=h(K_j)$, since the list holds the keys in the order of insertion. For each $i<j$ the probability of this equality is $1/M$, so the mean is $1+(j-1)/M$. The mean over the $N$ keys is $1+\frac{1}{NM}\sum_{j=1}^N(j-1)=1+\frac{N-1}{2M}$. $\square$

**Theorem C6.6.4.17 (coalesced chaining, TAOCP eqs. 6.4(15) and 6.4(16)).** Insert the keys by the coalesced chaining algorithm of the next part, in the model of random hashing. Put $\rho=1+2/M$. After $N$ keys have been inserted with $N\le M$, the mean cost of an unsuccessful search is $C'_N=1+\tfrac14\big(\rho^{N}-1-\tfrac{2N}{M}\big)$, where an empty first cell counts as one probe. The mean cost of a successful search is $C_N=1+\frac{N-1}{2M}+\frac1N\sum_{k=0}^{N-1}\tfrac14\big(\rho^{k}-1-\tfrac{2k}{M}\big)$.

Node: 6.4-(15) · Lean: not yet stated

*Explanation.* The second formula is the first, averaged over the insertions, plus the cost of one more probe for the keys that were inserted in a taken cell. With $N=\alpha M$ and $M\to\infty$ the limits are
$$C'_N\to1+\tfrac14\big(e^{2\alpha}-1-2\alpha\big),\qquad C_N\to1+\tfrac{1}{8\alpha}\big(e^{2\alpha}-1-2\alpha\big)+\tfrac{\alpha}{4}.$$

*Example.* Let $M=11$. The exact values come from the formulas.

| $N$ | $C'_N$ (exact) | $C'_N$ | $C_N$ |
|---|---|---|---|
| 1 | 1 | 1.0000 | 1.0000 |
| 2 | 122/121 | 1.0083 | 1.0455 |
| 3 | 1366/1331 | 1.0263 | 1.0937 |
| 5 | 177009/161051 | 1.0991 | 1.1999 |
| 8 | 286753157/214358881 | 1.3377 | 1.3913 |
| 10 | 42127952958/25937424601 | 1.6242 | 1.5479 |

The two conventions for an empty cell differ, so compare the successful searches. For $N=5$ the separate chaining value is $1.1818$ and the coalesced value is $1.1999$. For $N=10$ they are $1.4091$ and $1.5479$. The coalesced method costs more per search and needs no memory outside the table.

For a large table the formulas of the limit are close to the exact values. For $M=1000$ the exact values are $C'_N=1.0370,1.1789,1.4937,1.8097,2.0936$ and $C_N=1.1362,1.3036,1.5164,1.6746,1.7965$ at $N=250,500,750,900,1000$. The limits at $\alpha=0.25,0.5,0.75,0.9,1$ are $C'=1.0372,1.1796,1.4954,1.8124,2.0973$ and $C=1.1369,1.3046,1.5178,1.6763,1.7986$.

*Example.* A run over every hash sequence gives the exact values of the theorem. For $M=5$ and $N=4$ ($625$ sequences) $C'_4=819/625$ and $C_4=168/125$. For $M=4$ and $N=3$, $C'_3=39/32$. For $M=4$ and $N=4$, $C_4=185/128$. For $M=6$ and $N=3$, $C'_3=59/54$ and $C_3=127/108$.

*Plan of the proof.* After $n$ keys the links form disjoint paths. Let $T_n$ be the sum over the $M$ cells of the probes of a search that starts in this cell. Show that one insertion changes $T$ by the length $s$ of the path that is joined, and that this happens with the probability $s/M$. This gives a recurrence of order one for $T_n$. Solve it, then add the one extra probe of the keys that found their cell used.

*Proof.* Every non-empty cell has one link, and a cell is the target of at most one link, because a link is made only from the end of a path to the empty cell $R$. So after $n$ keys the $n$ used cells form disjoint *paths*, and each path ends in a cell with link $0$. A search that starts in an empty cell costs $1$ probe. A search that starts in a used cell $c$ costs the number of cells from $c$ to the end of its path. A path of $s$ cells gives the costs $s,s-1,\ldots,1$, so
$$T_n=(M-n)+\sum_{\text{paths}}\frac{s(s+1)}2,\qquad C'_n=\frac{E(T_n)}M,$$
where $E$ is the mean over the hash sequences.

Add the key $n+1$ with the hash value $v$, uniform in $\{1,\ldots,M\}$.

- If the cell $v$ is empty, the key goes to $v$, and a new path of one cell appears. The cell $v$ cost $1$ probe before and costs $1$ after. So $\Delta T=0$.
- If the cell $v$ lies on a path of $s$ cells, which has the probability $s/M$, the key goes to the empty cell $R$ and the path gets $s+1$ cells. The path now gives $(s+1)(s+2)/2$ instead of $s(s+1)/2$, and the cell $R$ gave $1$ before. So $\Delta T=(s+1)-1=s$.

Hence $E(\Delta T\mid\text{paths})=\frac1M\sum_{\text{paths}}s^2$. Since $\sum s=n$, it follows that $\sum s^2=2\sum\frac{s(s+1)}2-n=2(T_n-M+n)-n$. So
$$E(T_{n+1})=E(T_n)+\frac{2E(T_n)-2M+n}M=\rho\,E(T_n)-2+\frac nM .$$
Divide by $M$: $C'_{n+1}=\rho\,C'_n-\frac2M+\frac n{M^2}$, with $C'_0=1$.

Let $f(n)=1+\frac14(\rho^n-1-\frac{2n}M)$. Then $f(0)=1$, and
$$\rho f(n)-\frac2M+\frac n{M^2}-f(n+1)=(\rho-1)-\frac{\rho-1}4-\frac{n\rho}{2M}-\frac2M+\frac n{M^2}+\frac{n+1}{2M}.$$
With $\rho-1=2/M$ and $n\rho/(2M)=n/(2M)+n/M^2$ the right side is $\frac2M-\frac1{2M}-\frac n{2M}-\frac n{M^2}-\frac2M+\frac n{M^2}+\frac n{2M}+\frac1{2M}=0$. So $f$ satisfies the recurrence, and a recurrence of order one with the value at $0$ has one solution. Thus $C'_n=f(n)$.

For the successful search, look at the key $n+1$ when it is inserted. Later keys are linked at the ends of paths, so the cells that lead from the hash cell of the key to the key do not change. The cost of a successful search for the key is therefore fixed at its insertion. If its hash cell is empty, it costs $1$, the same as the unsuccessful search that preceded the insertion. If the hash cell is used, the unsuccessful search probed $c$ cells up to the end of a path and the key is in the next cell, so the cost is $c+1$. The hash cell is used with the probability $n/M$. So the mean cost of the key $n+1$ is $C'_n+n/M$, and
$$C_N=\frac1N\sum_{n=0}^{N-1}\Big(C'_n+\frac nM\Big)=1+\frac{N-1}{2M}+\frac1N\sum_{n=0}^{N-1}\frac14\Big(\rho^n-1-\frac{2n}M\Big).\ \square$$

*Remark.* The recurrence can be checked on the smallest case. For $M=11$ it gives $C'_1=1$ and $C'_2=\rho-\frac2{11}+\frac1{121}=\frac{122}{121}$, which is the value of the table.

### Algorithms and programs

**Algorithm C6.6.4.18 (separate chaining).** Input: the table `head[0..M-1]` of list heads, a key $K$ and a hash function $h$. Output: search finds the node of $K$ or fails, and insert adds $K$ if absent.

Node: 6.4-alg-separate-chaining · Lean: not yet stated

*The idea.* The list of $h(K)$ is the only list that can hold $K$.

*The steps.*

```text
function chain_search_insert(K):
    v <- h(K)
    p <- head[v]
    prev <- nil
    while p != nil:
        if p.key = K: return p            // found
        prev <- p
        p <- p.next
    q <- new node with key K and next nil
    if prev = nil: head[v] <- q
    else: prev.next <- q
    return q
```

*Invariant.* At the test, $K$ is not in the nodes from `head[v]` up to `prev`, and `prev` is the node before $p$ on the list $v$.

*A worked run.* Take $M=5$, $h(K)=K\bmod5$ and the keys $12,7,22,3,17,8$ in this order. The lists at the end are: list 0 empty; list 1 empty; list 2: $12,7,22,17$; list 3: $3,8$; list 4 empty. The insertion of $17$ walks over the three nodes $12,7,22$ and adds the fourth. A later search for $22$ costs $3$ probes, and a search for $27$ (hash value 2) costs $4$ probes and fails.

*Cost.* A search costs the position of the key in its list. The theorem gives the mean.

**Algorithm C6.6.4.19 (coalesced chaining, TAOCP Algorithm 6.4C).** Input: the table of $M$ cells numbered $1,\ldots,M$, each with a field `key` (empty at the start) and a field `link` (0 means the end), a pointer $R=M+1$ and a key $K$ whose hash value is $h(K)\in\{1,\ldots,M\}$. Output: the cell of $K$, after the insert if $K$ was absent.

Node: Algorithm 6.4C · Lean: not yet stated

*The idea.* The chain that starts in the cell $h(K)$ is followed to its end. If $K$ is absent, a free cell is taken from the top of the table and linked at the end.

*The steps.*

```text
function coalesced_search_insert(K):
    i <- h(K)
    if cell i is empty:
        key[i] <- K; link[i] <- 0
        return i
    loop:
        if key[i] = K: return i               // found
        if link[i] = 0: break
        i <- link[i]
    // K is absent: the chain ends in the cell i
    repeat: R <- R - 1 until R = 0 or cell R is empty
    if R = 0: error "table full"
    key[R] <- K; link[R] <- 0
    link[i] <- R
    return R
```

*Invariant.* The links split the non-empty cells into disjoint chains, and each chain ends in a cell with `link` $=0$. Every key $K$ of the table lies on the chain through its hash cell $h(K)$, at that cell or after it. Every cell with an address of at least $R$ is non-empty. All three hold at the start, when the table is empty and $R=M+1$. An insertion into an empty hash cell starts a chain of one cell. An insertion into a used hash cell puts $K$ in the empty cell $R$ and links it at the end of the chain through $h(K)$, so $K$ lies after $h(K)$ on that chain. The pointer $R$ only passes non-empty cells, so the third claim stays true. The loop over the chain stops because the chains are finite and have no cycle, and the loop on $R$ stops at $0$ at the latest.

*A worked run.* Take $M=11$, $h(K)=(K\bmod11)+1$ and the keys $34,89,21,55,13,77,46,62$ in this order.

| key | hash cell | cells probed | placed in | $R$ after |
|---|---|---|---|---|
| 34 | 2 | empty | 2 | 12 |
| 89 | 2 | 2 | 11 | 11 |
| 21 | 11 | 11 | 10 | 10 |
| 55 | 1 | empty | 1 | 10 |
| 13 | 3 | empty | 3 | 10 |
| 77 | 1 | 1 | 9 | 9 |
| 46 | 3 | 3 | 8 | 8 |
| 62 | 8 | 8 | 7 | 7 |

The final table is

| cell | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| key | 55 | 34 | 13 | | | | 62 | 46 | 77 | 21 | 89 |
| link | 9 | 11 | 8 | | | | 0 | 7 | 0 | 0 | 10 |

The three chains are $1\to9$ (keys $55,77$), $2\to11\to10$ (keys $34,89,21$) and $3\to8\to7$ (keys $13,46,62$). The key $21$ has the hash cell $11$, which is a cell of the chain of $34$, so the chain of $34$ has coalesced with the list that $21$ would have started. Likewise $62$ has the hash cell $8$, which is on the chain of $13$. The successful searches cost $1,2,2,1,1,2,2,2$ probes for the keys in the order of insertion, so $C=13/8=1.625$. The cells $4,5,6$ are free, and $R=7$ is the cell of $62$.

*Cost.* A search probes the cells of one chain. The insertion adds the work for $R$, which moves down over the whole table once in total, so the $N$ insertions cost $O(M)$ moves of $R$.

**Program C6.6.4.20 (a MIX search loop for coalesced chaining, after TAOCP Program 6.4C).** The loop below searches the table of the run above for the key in the word `K`. Memory: `TABLE+i` holds the key of the cell $i$ (zero for an empty cell), `NEXT+i` holds the link, and the other words are zero. The program uses $h(K)=(K\bmod11)+1$.

Node: Program 6.4C · Lean: not yet stated

Registers: rX holds the key of the current cell, rI1 the current cell, and rI2 its link. At the label `LOOP` the cell rI1 is non-empty and lies on the chain through the hash cell of `K`.

```text
        LDX  K            load the key
        ENTA 0
        DIV  =11=         the remainder is in X
        STX  H
        LD1  H
        INC1 1            I1 <- the hash cell
        LDX  TABLE,1      the key of the cell
        JXZ  NEW          empty cell: the key is absent
LOOP    CMPX K
        JE   FOUND
        LD2  NEXT,1
        J2Z  FAIL         end of the chain
        ENT1 0,2          follow the link
        LDX  TABLE,1
        JMP  LOOP
```

With $c$ probes the time is $16+10c$ units when the key is found in the $c$-th cell, $19+10c$ when the chain ends after $c$ probes, and $23$ when the first cell is empty. A run of the simulator on the table above gives $26$ for $34$ (1 probe), $36$ for $89$ (2 probes), $39$ for $18$ (hash cell 8, chain $8\to7$, 2 probes, fails), $29$ for $50$ (1 probe, fails) and $23$ for $3$ (cell $4$, empty).

*The cost of the book's program.* The book's Program 6.4C also inserts. It counts $C$, the number of probes; $A$, which is $1$ when the hash cell is used; $S$, which is $1$ for a success; $S1$, which is $1$ for a success at the first probe; and $T$, the number of cells that the pointer $R$ passes in an insertion. The search takes $(7C+4A+17-3S+2S1)u$, and an insertion takes $(8A+4T+4)u$ more. For an unsuccessful search in a random table, $A$ has the mean $\alpha$ and $C$ has the mean $C'_N$ of eq. (15). For a successful search, $A=1$ and $S1$ has the mean $1-\frac{N-1}{2M}$ (eq. (17), exercise 42). The pointer $R$ passes each cell at most once while the table fills, so $T$ is at most $1$ on the mean over the insertions; exercise 41 gives about $\alpha e^\alpha$ for a random unsuccessful search.

### The exercises

The table of all $78$ exercises of Section 6.4 is in the last file of this chapter.

### Lean

The file `TAOCP/V3/S6_4.lean` of tamnd/taocp-lean at main (commit 978c0ec) leaves out chaining. Separate chaining and coalesced chaining are not stated in Lean yet.

### Notes and history

H. P. Luhn proposed hashing with chaining in an internal IBM memorandum of January 1953. Algorithm 6.4C, with the lists inside the table and the pointer $R$ that falls from the top, is due to F. A. Williams (1959). The book derives eq. (15) in exercise 39 and eqs. (18) and (19) for lists that do not coalesce in exercise 34. Butler Lampson saved most of the link space of separate lists with a tag bit (exercise 13). J. S. Vitter and W.-C. Chen wrote a book on the variants of coalesced hashing (1987).
