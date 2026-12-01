---
title: Radix distribution on tapes and its relation to merge patterns
follows: "5.4.7"
nodes: [5.4.7-def-distribution, 5.4.7-thm-cost-tree, 5.4.7-thm-min-path, 5.4.7-thm-duality, 5.4.7-alg-tape-radix, 5.4.7-alg-ragged]
sources: [Knu98]
reads_with: []
requires: [P3, P4, C5.5.2.5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## Radix distribution on tapes and its relation to merge patterns

### Overview

A file on tape is read in order, and a tape can not be searched. Sorting by distribution suits this medium: one pass reads a file once and writes each record to the tape of its digit. If the digits are taken from the least significant one to the most significant one, and each pass keeps the order of equal digits, then $k$ passes sort keys of $k$ digits. Nothing is compared and no initial runs are needed.

This part of the chapter fixes a model for the cost, counted in records read. A distribution schedule is a tree, and its cost is the sum of the depths of its leaves, called the external path length. The part proves the least cost over all schedules with a given number $P$ of piles per step, shows that merging a set of equal runs with the same tree costs the same, and gives two algorithms with hand runs. The first is the digit-by-digit radix sort. The second splits the key range into unequal parts, so it needs fewer reads than the first when the number of key classes is not a power of $P$.

### The ideas

**A pass is a read of the whole file.** The time of a tape sort is mostly the time to read and write tape. The model counts one unit for each record that is read in a pass. Rewinding, block size and gaps are left out.

**A schedule is a tree.** The root is the input file. A distribution step takes the records of a node and writes them to at most $P$ tapes, one for each child. A leaf is a file that needs no more work. A record that ends in a leaf at depth $d$ was read $d$ times.

**Merging is the same tree read the other way.** A merge step reads $P$ files and writes one. If the leaves are the initial runs, a record in a leaf at depth $d$ is read $d$ times by the merges on its way to the root. The count is the same, and so is the best tree.

### Definitions, results and proofs

**Definition C5.5.4.7.1 (distribution schedule and its tree).** Fix $P\ge2$ and $S\ge1$. A key class is one of $S$ values of a function of the key, for example the pair of two digits. A distribution schedule for $S$ classes is a rooted tree whose leaves are the $S$ classes. Each internal node has between 2 and $P$ children. An internal node stands for one distribution step: it reads a file, and writes the records to one tape for each child, so that each record goes to the child that has its class below it. The depth of a leaf is the number of steps on the path from the root. The external path length $E(T)$ of the tree $T$ is the sum of the depths of its $S$ leaves.

Node: 5.4.7-def-distribution · Lean: not yet stated

*Explanation.* If the keys have two digits in radix 3, there are $S=9$ classes. The tree with a root of 3 children, each with 3 children, has $E=9\cdot2=18$. A tree for $S=5$ classes with $P=3$ may have a root with a leaf, a leaf and an internal child that has 3 leaves. Its leaves have depths $1,1,2,2,2$, so $E=8$.

*Example 1.* $P=2$ and $S=4$ (two binary digits). The complete tree has 4 leaves at depth 2, so $E=8$. A chain-shaped tree with leaves at depths $1,2,3,3$ also has 4 leaves, and $E=9$.

*Example 2.* $P=4$ and $S=10$. A root with 4 children, of which three are internal with 4, 3 and 2 leaves and one is a leaf, has 10 leaves. Nine leaves are at depth 2 and one at depth 1, so $E=19$. A root with two leaf children and two internal children of 4 leaves each has 10 leaves too, with $E=2+16=18$, which is the least value (Theorem C5.5.4.7.3).

**Theorem C5.5.4.7.2 (the cost is the external path length, added by the handbook).** Let a file have $N_c$ records of class $c$, for $c$ in the $S$ classes. A schedule with the tree $T$ reads each record as many times as the depth of its class. The total number of records read is $\sum_c N_c\,\mathrm{depth}(c)$. If each class has $N/S$ records, the total is $N\cdot E(T)/S$, so the mean number of reads of a record is $E(T)/S$.

Node: 5.4.7-thm-cost-tree · Lean: not yet stated

*Plan.* Count the reads node by node, and then group them by record.

*Proof.* The step at an internal node $v$ reads each record whose class is a leaf below $v$, once. So a record of class $c$ is read once for each internal node on the path from the root to the leaf $c$. The path has $\mathrm{depth}(c)$ internal nodes. Add over the records. For $N_c=N/S$ the sum is $(N/S)\sum_c\mathrm{depth}(c)=N\,E(T)/S$. $\square$

*Example 1.* The tree with root children $\{0,1,2\}$ as an internal node and the two leaves $3$ and $4$, with 10 records, 2 for each class, has leaf depths $2,2,2,1,1$. The records read are $2\cdot8=16$, which is $10\cdot8/5$.

*Example 2.* If the classes have the counts $6,2,2,1,1$ in the same tree (the first three below the internal node), the records read are $2(6+2+2)+1+1=22$. The count for equal classes does not apply.

**Theorem C5.5.4.7.3 (the least external path length, added by the handbook).** Let $P\ge2$, $S\ge1$, and let $q$ be the least integer with $P^q\ge S$. The least external path length over all trees with $S$ leaves and at most $P$ children for each internal node is $E_{\min}(P,S)=qS-\Big\lfloor\frac{P^q-S}{P-1}\Big\rfloor .$ A tree reaches this value: it has $\lfloor (P^q-S)/(P-1)\rfloor$ leaves on level $q-1$ and the other leaves on level $q$. The mean number of reads per record for equal classes is $E_{\min}(P,S)/S$.

Node: 5.4.7-thm-min-path · Lean: not yet stated

*Plan.* A leaf depth list $d_1,\ldots,d_S$ of a $P$-ary tree satisfies Kraft's inequality. Among all integer lists with that inequality, the least sum is found by an exchange argument. A tree that has this list is then built.

*Proof.* For $S=1$ the tree is one leaf, $q=0$ and $E=0$, which agrees with the formula. Let $S\ge2$, so $q\ge1$. Step 1 (Kraft). For leaves at depths $d_1,\ldots,d_S$ of a tree with at most $P$ children per node, $\sum_i P^{-d_i}\le1$. Let $D$ be the largest depth, and think of the full $P$-ary tree of depth $D$. A leaf at depth $d_i$ has $P^{D-d_i}$ descendants at depth $D$ in the full tree. For two leaves, these sets are disjoint, because neither leaf is an ancestor of the other. There are $P^D$ nodes at depth $D$, so $\sum_iP^{D-d_i}\le P^D$.

Step 2 (an exchange). Let $d_1,\ldots,d_S\ge0$ be integers with $\sum P^{-d_i}\le1$ and with the least sum $\sum d_i$, and among such lists let it have the least $\sum d_i^2$. Suppose $d_x+2\le d_y$ for some $x,y$. Replace $d_x$ by $d_x+1$ and $d_y$ by $d_y-1$. The sum of depths is the same. The Kraft sum changes by
$$(P-1)P^{-d_x-1}\big(P^{d_x+1-d_y}-1\big)\le0,$$
so the inequality still holds. The sum of squares changes by $(d_x+1)^2+(d_y-1)^2-d_x^2-d_y^2=2(d_x-d_y)+2\le-2$. This contradicts the choice. So all depths lie on two adjacent levels $r$ and $r+1$, with $a$ leaves on level $r$ and $S-a$ on level $r+1$ (if all are on one level, take $a=S$ or $a=0$).

Step 3 (the best two levels). The Kraft inequality for this list reads $a(P-1)+S\le P^{r+1}$, and the sum of depths is $(r+1)S-a$. The inequality needs $P^{r+1}\ge S$, so $r+1\ge q$. For $r+1=q$ the value of $a$ is at most $A=\lfloor(P^q-S)/(P-1)\rfloor$, and $A\le S$ because $P^{q-1}<S$. The sum is least for $a=A$ and equals $qS-A$. For $r+1\ge q+1$ the sum is at least $(q+1)S-S=qS\ge qS-A$. So the least sum is $qS-A$.

Step 4 (a tree with this list). Start with the complete tree of depth $q-1$, which has $P^{q-1}<S$ leaves. Replace $t=\lceil(S-P^{q-1})/(P-1)\rceil$ of its leaves by internal nodes, each with $P$ children, except that one of them may have fewer ($2$ to $P$) so that the number of leaves is exactly $S$. This is possible because each replacement adds between 1 and $P-1$ leaves, and $t$ replacements reach $S$. The leaves are now on levels $q-1$ and $q$ with $P^{q-1}-t$ on level $q-1$, and $P^{q-1}-t=\lfloor P^{q-1}-(S-P^{q-1})/(P-1)\rfloor=A$. Its sum is $qS-A$. $\square$

*Example 1.* $P=3$, $S=10$: $q=3$, $A=\lfloor17/2\rfloor=8$, and $E_{\min}=30-8=22$. The tree has 8 leaves at depth 2 and 2 leaves at depth 3, and $8\cdot2+2\cdot3=22$. The mean number of reads is $22/10=2.2$ per record, against $3$ for three passes of the digit-by-digit sort.

*Example 2.* $P=2$, $S=6$: $q=3$, $A=\lfloor(8-6)/1\rfloor=2$, and $E_{\min}=18-2=16$. Two leaves at depth 2 and four at depth 3 give $4+12=16$, and the mean is $8/3$.

**Theorem C5.5.4.7.4 (merging and distribution have the same cost, added by the handbook).** Let $T$ be a tree with $S$ leaves and at most $P$ children per internal node. A distribution schedule on $T$ for $N$ records with equal classes reads $N\,E(T)/S$ records. A merge schedule on $T$ merges $S$ initial runs of $N/S$ records each, the leaves being the runs, and each internal node a merge of its children. It reads $N\,E(T)/S$ records. The least cost of both is $N\,E_{\min}(P,S)/S$.

Node: 5.4.7-thm-duality · Lean: not yet stated

*Plan.* Count the reads of the merge by the same argument as for the distribution.

*Proof.* The merge at an internal node $v$ reads each record of the runs below $v$ once. A record of a run at depth $d$ is below $d$ internal nodes, which are the nodes on its path to the root. So the total is $\sum_{\text{runs}}(N/S)\,\mathrm{depth}=N\,E(T)/S$. The distribution count is Theorem C5.5.4.7.2. The least value over trees is Theorem C5.5.4.7.3. $\square$

*Explanation.* The tree is the same, but the order in which the records of the tapes are used differs. A merge needs its runs on $P$ different tapes at the same time, and the output of a merge goes to a tape where it will be an input later. A distribution step needs $P$ output tapes. These tape constraints are not part of the count, and a schedule on a given number of tapes may not reach $E_{\min}$. The sections on merge patterns discuss which trees can be run on $T$ tapes.

*Example 1.* $P=3$, $S=9$ runs of 2 records each, $N=18$. The tree with a root and 3 internal children has $E=18$, and the merge reads $18\cdot18/9=36$ records, two passes over the file. The distribution of the hand run below reads $2\cdot18=36$.

*Example 2.* $P=2$, $S=6$ runs of 5 records ($N=30$). The tree of Example 2 of Theorem C5.5.4.7.3 has $E=16$. The merge reads $30\cdot16/6=80$ records. Three full passes, which charge every record 3 reads, would read 90 records.

### Algorithms and programs

**Algorithm C5.5.4.7.5 (tape radix sort, least significant digit first).** Input: a file of $N$ records on the input tape, with keys of $k$ digits in radix $P$, and $2P$ scratch tapes numbered $A_0,\ldots,A_{P-1}$ and $B_0,\ldots,B_{P-1}$. Output: the records in sorted order on one tape, stable.

Node: 5.4.7-alg-tape-radix · Lean: not yet stated

*The idea.* In the first pass read the input and write each record to the tape of its last digit. In each later pass read the tapes of the previous pass in the order of the digit, and write each record to the tape of the next digit. The order of the records on the tapes is the order of writing, so equal digits keep their order.

*The steps.*

```text
procedure TapeRadixSort(input, k, P):
    src <- [input]                                   # the tapes to read, in order
    for j <- 1 to k:
        dst <- fresh tapes D[0..P-1]                 # all empty
        for each tape t in src, in order:
            rewind t
            while t has a record r:
                d <- digit(key[r], j)                # j-th digit from the right
                append r to D[d]
        src <- [D[0], D[1], ..., D[P-1]]
    return src                                       # read in order: sorted file
```

*A worked run.* $P=3$, $k=2$, 18 records. The keys are written as two base-3 digits. A second record with the same key has a prime. The input is $21,02,10,22,01,12,00,20,11,02',21',10',22',00',12',01',20',11'$. Pass 1 uses the last digit. The three tapes are $D_0:\ 10,00,20,10',00',20'$; $D_1:\ 21,01,11,21',01',11'$; $D_2:\ 02,22,12,02',22',12'$. Pass 2 reads $D_0$, then $D_1$, then $D_2$, and uses the first digit. The new tapes are $D'_0:\ 00,00',01,01',02,02'$; $D'_1:\ 10,10',11,11',12,12'$; $D'_2:\ 20,20',21,21',22,22'$. Read in the order $D'_0,D'_1,D'_2$ the file is $00,00',01,01',02,02',10,10',\ldots,22,22'$, which is sorted, and each primed record is after its twin.

*Correctness.* Invariant: at the start of pass $j$, the records on the tapes of `src`, read in the order of the list, are sorted on the $j-1$ lowest digits, and records with equal $j-1$ lowest digits are in input order. This is Theorem C5.5.2.5.2 with tapes as piles. The pass writes tapes in the order of the digit and keeps the read order inside a tape, so the invariant holds for $j+1$.

*Cost.* Each pass reads $N$ records and writes $N$ records, so the sort reads $kN$ records. The tree of the schedule is the complete $P$-ary tree of depth $k$ with $S=P^k$ leaves, and $E=kP^k$, so $E/S=k$ agrees with Theorem C5.5.4.7.2. The sort needs $2P$ scratch tapes, one set to read and one set to write in each pass.

**Algorithm C5.5.4.7.6 (distribution on a ragged tree).** Input: a file of $N$ records, a tree $T$ for $S$ classes with at most $P$ children per internal node, and a function `class(r)` for each record. Output: for each leaf, a tape with the records of that class, in input order.

Node: 5.4.7-alg-ragged · Lean: not yet stated

*The idea.* A node of the tree is a set of classes. The step at a node writes each record to the tape of the child that holds its class. A child that is a leaf is finished, and a child that is internal is a file for the next step.

*The steps.*

```text
procedure RaggedDistribute(node, file):
    if node is a leaf: return file                   # the class is complete
    for each child c of node: tape[c] <- empty
    rewind file
    while file has a record r:
        c <- the child of node whose classes contain class(r)
        append r to tape[c]
    for each child c of node: RaggedDistribute(c, tape[c])
```

*A worked run.* $P=3$ and $S=5$ classes $0,\ldots,4$, with the tree of the Explanation after the definition: the root has the children $\{0,1,2\}$ (an internal node with 3 leaves), the leaf $3$ and the leaf $4$. Take the 10 records $3,0,4,2,1,0,4,3,2,1$ in this order. The root step writes $\{0,1,2\}$: $0,2,1,0,2,1$; and 3: $3,3$; and 4: $4,4$. These are 10 reads. The step at the internal node reads the 6 records and writes $0:\ 0,0$; $1:\ 1,1$; $2:\ 2,2$. The total is $10+6=16$ reads, which is $10\cdot8/5$. A digit-by-digit schedule on two digits would read 20.

*Correctness.* Invariant: a call with a node and a file leaves, for each leaf below the node, a tape with the records of the file of that class in file order, and each record is written once at each level. The classes below different children are disjoint, so each record goes to exactly one child.

*Cost.* The reads are $\sum_c N_c\,\mathrm{depth}(c)$, Theorem C5.5.4.7.2. The tree of Theorem C5.5.4.7.3 makes this least for equal classes.

### Tables

#### Table 1: the mean number of reads per record

The values $E_{\min}(P,S)/S$ from the formula of Theorem C5.5.4.7.3. A dynamic program that tries all splits of $S$ into $2,\ldots,P$ parts gives the same values for all $S\le300$ and $P=2,3,4,5$; the row $S=1000$ is from the formula only. The column $\lceil\log_PS\rceil$ is the number of passes of the digit-by-digit schedule.

| $S$ | $P=2$ | $P=3$ | $P=4$ | $\lceil\log_2S\rceil$ | $\lceil\log_3S\rceil$ | $\lceil\log_4S\rceil$ |
|---|---|---|---|---|---|---|
| 4 | 2 | 3/2 | 1 | 2 | 2 | 1 |
| 8 | 3 | 2 | 7/4 | 3 | 2 | 2 |
| 10 | 17/5 | 11/5 | 9/5 | 4 | 3 | 2 |
| 16 | 4 | 43/16 | 2 | 4 | 3 | 2 |
| 20 | 22/5 | 57/20 | 23/10 | 5 | 3 | 3 |
| 27 | 130/27 | 3 | 23/9 | 5 | 3 | 3 |
| 64 | 6 | 31/8 | 3 | 6 | 4 | 3 |
| 100 | 168/25 | 429/100 | 87/25 | 7 | 5 | 4 |
| 250 | 997/125 | 1261/250 | 499/125 | 8 | 6 | 4 |
| 1000 | 1247/125 | 6407/1000 | 624/125 | 10 | 7 | 5 |

#### Table 2: two schedules for 10 classes

The two schedules for $S=10$ and $P=3$, for 30 records, 3 per class.

| schedule | leaf depths | $E$ | records read |
|---|---|---|---|
| three digit passes of the digit-by-digit kind (leaves on level 3, only 10 of 27 used) | ten 3s | 30 | 90 |
| the tree of Theorem C5.5.4.7.3 | eight 2s and two 3s | 22 | 66 |

### The exercises

The table lists the 7 exercises of Section 5.4.7. The ratings and markers come from the map. The Topic column gives the subject in one phrase. X3 has no solution of this section yet.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.4.7-1 | 20 |  | The balanced merge on $T$ tapes as a radix sort in a mixed radix | not yet stated | not yet in X3 |
| 5.4.7-2 | 28 | M | The three-tape polyphase radix sort for $F_n$ keys | not yet stated | not yet in X3 |
| 5.4.7-3 | 35 | M | Polyphase radix sorting with at least four tapes | not yet stated | not yet in X3 |
| 5.4.7-4 | 23 | M | Optimality of a distribution pattern of Ashenhurst | not yet stated | not yet in X3 |
| 5.4.7-5 | 15 |  | The 4-lifo tree of Mauchly's read-backward radix sort of 10 keys | not yet stated | not yet in X3 |
| 5.4.7-6 | 20 | ▶ | The final order of two-digit keys after Mauchly's sort on both digits | not yet stated | not yet in X3 |
| 5.4.7-7 | 21 |  | Duality for a file of several reels | not yet stated | not yet in X3 |

### Lean

A search of the `TAOCP` folder of the Lean project for radix, distribution and external path length finds no file on this topic. Mathlib has the number $q$ of the least-length theorem as `Nat.clog` (file `Mathlib/Data/Nat/Log.lean`, with `Nat.clog_pow` for $\mathrm{clog}\;b\;(b^x)=x$). Mathlib proves Kraft's inequality for prefix-free codes over a finite alphabet in `Mathlib/InformationTheory/Coding/Kraft.lean`, as `InformationTheory.IsPrefixFree.finsetSum_one_div_card_pow_length_le_one`. The leaves of a $P$-ary tree are a prefix-free set of words over $P$ letters, so Step 1 of the proof of the least external path length is that lemma. The formula for $E_{\min}$, the exchange step and the duality are not in Lean yet.

### Notes and history

The idea that a merge pattern and a distribution pattern are the same tree read in two directions is used in the sections on tape merging. This chapter proves the count for the tree of $P$-way steps and leaves out the order in which the tapes are used. The algorithms here read a tape forward only, and rewind between passes.
