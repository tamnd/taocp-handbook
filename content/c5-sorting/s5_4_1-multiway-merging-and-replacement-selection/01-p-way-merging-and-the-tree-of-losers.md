---
title: P-way merging and the tree of losers
follows: "5.4.1"
nodes: [5.4.1-def-pway, 5.4.1-def-loser-tree, 5.4.1-lem-replace, 5.4.1-thm-merge-cost, 5.4.1-alg-p-way]
sources: [Knu98]
reads_with: []
requires: [P3, P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---

## P-way merging and the tree of losers

### Overview

A two-way merge compares the front records of two runs. A $P$-way merge must find the smallest of $P$ front records each time, and a plain scan of the $P$ fronts costs $P-1$ comparisons for each output record. This part replaces the scan by a binary tree of matches. After an output, only the matches on one path from a leaf to the root change, so the cost drops to at most $\lceil\lg P\rceil$ comparisons per record.

The part defines the $P$-way merge and the tree of losers, proves that one update of the tree is correct and costs $\lfloor\lg(P+q)\rfloor$ comparisons, and proves that a merge of $n$ records costs at most $(P-1)+n\lceil\lg P\rceil$ comparisons. A hand run on four runs shows the tree after every output. A table gives the mean path length for $P=2,\ldots,10$.

### The ideas

**Fronts.** A $P$-way merge keeps one front record per run. The next output is the smallest front record. The only change after an output is that one front is replaced by its successor in the same run.

**A tournament.** Think of the $P$ fronts as the players of a knockout tournament. The winner of a match is the smaller key. The champion is the next output. A match needs to be played again only if one of its two players changed.

**Store the loser.** The old champion left the tournament and a new player took its place. The new player must meet, on the way up, exactly the players that the old champion met and beat. If each internal node stores the loser of its match, the new player finds all its opponents on the path to the root without looking at the other half of the tree.

**Ties.** A key may occur in several runs. The tree compares the pair (key, slot) so that equal keys leave in the order of their slots. The merge is then stable.

### Definitions, results and proofs

**Definition C5.5.4.1.1 (P-way merge, TAOCP Section 5.4.1).** Let $\rho_0,\ldots,\rho_{P-1}$ be $P\ge1$ runs, each sorted in ascending order. The $P$-way merge of them is the run that holds every record of every $\rho_q$ once, produced by this rule: output the front record of the run whose front key is least, and break a tie in favour of the run with the smaller index $q$. A run that is empty has no front record.

Node: 5.4.1-def-pway · Lean: `TAOCP.S5_4_1.pmerge` (partial)

*Explanation.* The rule of ties makes the merge stable: records with equal keys leave in the order of the run index, and inside one run in the order of the run. The merge of $P=1$ run is a copy, and the merge of $P$ runs with $n_q$ records each has $n_0+\cdots+n_{P-1}$ records.

*Example 1.* Take three runs with the keys $(2,9,9)$, $(4,5)$ and $(1,9)$ in the slots $0,1,2$. The output is $1,2,4,5,9,9,9$. The three keys 9 leave in the order: the first 9 of slot 0, the second 9 of slot 0, the 9 of slot 2. Slot 1 is empty when the 9s start.

*Example 2.* Take $P=2$ with $\rho_0=()$ and $\rho_1=(3,8)$. The output is $3,8$. A merge in which one run is empty is a copy of the other run.

**Definition C5.5.4.1.2 (tree of losers, TAOCP Section 5.4.1).** Let $P\ge2$. Number the leaves $P,P+1,\ldots,2P-1$ and the internal nodes $1,\ldots,P-1$. Node $t$ has the children $2t$ and $2t+1$, and the parent of node $m\ge2$ is $\lfloor m/2\rfloor$. Leaf $P+q$ belongs to slot $q$ and holds the front key $k_q$ of run $\rho_q$, or $\infty$ if the run is empty. Compare slots by the pair $(k_q,q)$ in lexicographic order, written $a\prec b$, with $\infty$ above every real key. The winner of a leaf is its slot. The winner of an internal node is the $\prec$-least of the winners of its two children, and the other one is the loser of the node. The tree of losers stores the loser $L[t]$ of each internal node $t=1,\ldots,P-1$ and the champion $c$, which is the winner of node 1.

Node: 5.4.1-def-loser-tree · Lean: `TAOCP.S5_4_1.Tourn`, `TAOCP.S5_4_1.Tourn.head?` (partial)

*Explanation.* The tree has $P-1$ internal nodes and each stores one slot, so the whole tree holds $P-1$ slot numbers and the champion. Every slot except the champion is the loser of exactly one match, the match in which it first lost. The champion is the slot whose front key is the next output of the merge.

*Example 1.* Let $P=4$ and the front keys be $14,22,9,35$ in the slots $0,1,2,3$. Node 2 has the leaves of slots 0 and 1, where 14 beats 22, so $L[2]=1$. Node 3 has the slots 2 and 3, where 9 beats 35, so $L[3]=3$. Node 1 plays slot 0 (14) against slot 2 (9). Slot 2 wins, so $L[1]=0$ and the champion is $c=2$.

*Example 2.* Let $P=3$ and let all three front keys be 6. The leaves are $3,4,5$. Node 2 has the leaves 4 and 5, which are the slots 1 and 2. The keys tie and slot 1 is smaller, so slot 1 wins and $L[2]=2$. Node 1 has the child node 2, with winner slot 1, and the leaf 3, which is slot 0. The keys tie and slot 0 wins, so $L[1]=1$ and $c=0$. The tree has a node with a leaf as one child, so $P$ need not be a power of 2.

**Lemma C5.5.4.1.3 (replacing the champion, TAOCP Section 5.4.1).** Let $(L,c)$ be the tree of losers for the front keys $k_0,\ldots,k_{P-1}$. Change the key of the champion slot $c$ to a new value. Then run the update: put $q\leftarrow c$ and $t\leftarrow\lfloor(P+c)/2\rfloor$. While $t\ge1$, compare $L[t]$ with $q$ in the order $\prec$ with the new key of slot $c$. If $L[t]\prec q$, swap $L[t]$ and $q$. Then put $t\leftarrow\lfloor t/2\rfloor$. At the end put $c\leftarrow q$. Then $(L,c)$ is the tree of losers for the new keys. The loop runs $\lfloor\lg(P+c)\rfloor$ times, with one comparison each, and $\lfloor\lg(P+c)\rfloor\le\lceil\lg P\rceil$.

Node: 5.4.1-lem-replace · Lean: `TAOCP.S5_4_1.Tourn.head_pop`, `TAOCP.S5_4_1.Tourn.pop_height` (partial)

*Explanation.* The update walks from the leaf of the old champion to the root. At each node the carried slot $q$ plays against the stored loser, the smaller one keeps going up, and the larger one stays at the node. The same loop appears as pseudocode in Algorithm C5.5.4.1.5.

*Example 1.* In Definition C5.5.4.1.2, Example 1, replace the key 9 of the champion slot 2 by 40. The path is node $\lfloor6/2\rfloor=3$ and then node 1. At node 3, $q=2$ (key 40) meets $L[3]=3$ (key 35). Slot 3 is smaller, so $L[3]=2$ and $q=3$. At node 1, $q=3$ (key 35) meets $L[1]=0$ (key 14). Slot 0 is smaller, so $L[1]=3$ and $q=0$. The new champion is slot 0, with key 14. A scan of the new keys $14,22,40,35$ gives the same champion. The loop made 2 comparisons and $\lfloor\lg6\rfloor=2$.

*Example 2.* In the tree with three equal keys 6 and $c=0$, replace the key of slot 0 by 7. The path starts at node $\lfloor3/2\rfloor=1$ only, so one comparison. Slot 0 (key 7) meets $L[1]=1$ (key 6). Slot 1 is smaller, so $L[1]=0$ and $q=1$. The new champion is slot 1, and $\lfloor\lg3\rfloor=1$. The tie between slots 1 and 2 stays at node 2, where slot 2 is the loser and slot 1 the winner, so slot 1 is correctly the champion.

*Proof.* Proof plan: show that every node on the path stores the winner of its sibling subtree, and then replay the matches of the path from the bottom.

Let $c$ be the champion, so the winner of node 1. A winner of a node wins every match above that node up to the root. So slot $c$ won the match at every node $t$ on the path from the leaf $P+c$ to the root. At such a node, the match was played between the winner of the child on the path and the winner of the other child. The loser is the winner of the other child, which is the winner of the sibling subtree of the path. Hence $L[t]$ is the winner $w_t$ of the sibling subtree, for each path node $t$.

The other nodes have no leaf $P+c$ in their subtree. Their winners and losers do not change with the key of slot $c$. So only the matches on the path can change, and every match on the path involves the sibling winner $w_t=L[t]$, which has not changed either.

Now go up the path. Before the first iteration, $q=c$ is the winner of the leaf. Suppose that before the iteration at node $t$ the slot $q$ is the $\prec$-least slot among the leaves of the path child of $t$ under the new keys. The sibling subtree has the winner $L[t]$. The match at node $t$ is therefore between $q$ and $L[t]$. The $\prec$-lesser one is the new winner of $t$ and the other is the new loser. The code puts the loser in $L[t]$ and keeps the winner in $q$. So after node $t$ the slot $q$ is the least slot below $t$, and $L[t]$ is the loser. After node 1, $q$ is the least slot of all, which is the new champion. This holds for every sibling subtree, so $(L,c)$ is the tree of losers for the new keys.

The number of iterations is the number of nodes on the path from leaf $P+c$ to node 1. The node numbers on the path are $\lfloor(P+c)/2^j\rfloor$ for $j=1,2,\ldots$ down to 1, which are $\lfloor\lg(P+c)\rfloor$ values. Since $P+c\le2P-1$, the count is at most $\lfloor\lg(2P-1)\rfloor$. Let $2^m<P\le2^{m+1}$, so $\lceil\lg P\rceil=m+1$. Then $2P-1<2^{m+2}$, so $\lfloor\lg(2P-1)\rfloor\le m+1$. Every $P\ge2$ has such an $m\ge0$, so the count is at most $\lceil\lg P\rceil$.

*Check.* The count formula on the two examples: $P+c=6$ gives $\lfloor\lg6\rfloor=2$ comparisons, and $P+c=3$ gives $\lfloor\lg3\rfloor=1$. Both agree with the runs above.

**Theorem C5.5.4.1.4 (cost of a P-way merge with the tree, TAOCP Section 5.4.1).** Merge $P\ge2$ runs with $n$ records in all, using the tree of losers. The tree is built with $P-1$ comparisons. Each output record is followed by one update of Lemma C5.5.4.1.3 that costs at most $\lceil\lg P\rceil$ comparisons. So the merge costs at most $(P-1)+n\lceil\lg P\rceil$ comparisons of pairs. If $P$ is a power of 2, the cost is exactly $(P-1)+n\lg P$.

Node: 5.4.1-thm-merge-cost · Lean: `TAOCP.S5_4_1.pmerge_cost_le` (partial)

*Explanation.* The first term is the build cost and does not grow with $n$. The merge of long runs costs $\lg P$ per record, against $P-1$ for a plain scan of the fronts. For $P=2$, the cost is 1 per record, as in an ordinary two-way merge.

*Example 1.* $P=4$ and $n=12$ records: at most $3+12\cdot2=27$ comparisons, and exactly 27 because $P$ is a power of 2. The hand run below confirms 27.

*Example 2.* $P=8$ and $n=100$ records: exactly $7+100\cdot3=307$ comparisons. A scan of the fronts costs $7\cdot100=700$ comparisons.

*Proof.* Proof plan: count the build, then use the lemma for every output.

Build the tree bottom up. For $t=P-1,P-2,\ldots,1$, play one match between the winners of the children $2t$ and $2t+1$, where the winner of a leaf is its slot. Each internal node needs one match, so the build costs $P-1$ comparisons, and by the definition of winner and loser it gives the tree of losers. The merge loop outputs the champion and replaces its key by the next key of its run, or by $\infty$ if the run is empty. By Lemma C5.5.4.1.3, this keeps the tree of losers valid and costs at most $\lceil\lg P\rceil$ comparisons. The loop runs once per output record, $n$ times, and ends when the champion has the key $\infty$, because then all runs are empty. The final update after the last record is counted in the $n$.

If $P=2^m$, the leaves are $2^m,\ldots,2^{m+1}-1$, all of depth $m$, so each update costs exactly $\lfloor\lg(P+c)\rfloor=m=\lg P$.

*Check.* A merge of $n=0$ records does not start the loop, so it costs the $P-1$ of the build.

**The mean path length.** For a $P$ that is not a power of 2, the leaves have two depths, $\lfloor\lg P\rfloor$ and $\lceil\lg P\rceil$. If the outputs are spread evenly over the slots, the mean cost per output is $\frac1P\sum_{q=0}^{P-1}\lfloor\lg(P+q)\rfloor$. The values come from a short python3 program that sums this expression for $P=2,\ldots,10$ and compares it with $\lceil\lg P\rceil$.

| $P$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| mean path length | 1.000 | 1.667 | 2.000 | 2.400 | 2.667 | 2.857 | 3.000 | 3.222 | 3.400 |
| $\lceil\lg P\rceil$ | 1 | 2 | 2 | 3 | 3 | 3 | 3 | 4 | 4 |

*Table 1: the mean number of comparisons of one update, against its bound.* The bound is tight only for $P$ a power of 2. For $P=5$ the three slots $0,1,2$ have depth 2 and the slots $3,4$ have depth 3, so the mean is $(3\cdot2+2\cdot3)/5=2.4$.

### Algorithms and programs

**Algorithm C5.5.4.1.5 (P-way merge with a tree of losers, added by the handbook).** Input: $P\ge2$ sorted runs $\rho_0,\ldots,\rho_{P-1}$. Output: their $P$-way merge.

Node: 5.4.1-alg-p-way · Lean: `TAOCP.S5_4_1.pmerge`, `TAOCP.S5_4_1.pmerge_sorted`, `TAOCP.S5_4_1.pmerge_perm` (partial)

*The idea.* Build the tree of losers on the front keys. Then output the champion and replace its key by the next key of its run, until the champion has the key $\infty$.

*The steps.*

```text
procedure PWayMerge(runs rho[0..P-1]):               # P >= 2
    key[q] <- first key of rho[q], or INF if rho[q] is empty
    # order a < b  means  (key[a], a) < (key[b], b),  with INF above all keys
    for q <- 0 to P-1:  win[P + q] <- q
    for t <- P-1 downto 1:
        a <- win[2t];  b <- win[2t + 1]
        if b < a:  swap a and b
        win[t] <- a;  L[t] <- b                      # a wins, b loses
    c <- win[1]
    while key[c] != INF:
        output the front record of rho[c], and remove it
        key[c] <- next front key of rho[c], or INF if it is empty
        q <- c;  t <- (P + c) div 2
        while t >= 1:
            if L[t] < q:  swap L[t] and q
            t <- t div 2
        c <- q
```

*A worked run.* Take $P=4$ and the runs $R_1=(14,31,58)$, $R_2=(22,27,90)$, $R_3=(9,40,41,77)$ and $R_4=(35,63)$. Run $R_j$ is in slot $j-1$. The tables below name runs by $j$, not by slot. The columns give the output, the run it came from, the front keys of $R_1,\ldots,R_4$ after the update, the losers stored at the nodes 1, 2, 3, the champion and the comparisons of the step.

| Step | Output | From run | Fronts | Losers at 1, 2, 3 | Champion | Comparisons |
|---|---|---|---|---|---|---|
| build | none | none | 14, 22, 9, 35 | 1, 2, 4 | 3 | 3 |
| 1 | 9 | 3 | 14, 22, 40, 35 | 4, 2, 3 | 1 | 2 |
| 2 | 14 | 1 | 31, 22, 40, 35 | 4, 1, 3 | 2 | 2 |
| 3 | 22 | 2 | 31, 27, 40, 35 | 4, 1, 3 | 2 | 2 |
| 4 | 27 | 2 | 31, 90, 40, 35 | 4, 2, 3 | 1 | 2 |
| 5 | 31 | 1 | 58, 90, 40, 35 | 1, 2, 3 | 4 | 2 |
| 6 | 35 | 4 | 58, 90, 40, 63 | 1, 2, 4 | 3 | 2 |
| 7 | 40 | 3 | 58, 90, 41, 63 | 1, 2, 4 | 3 | 2 |
| 8 | 41 | 3 | 58, 90, 77, 63 | 4, 2, 3 | 1 | 2 |
| 9 | 58 | 1 | $\infty$, 90, 77, 63 | 2, 1, 3 | 4 | 2 |
| 10 | 63 | 4 | $\infty$, 90, 77, $\infty$ | 2, 1, 4 | 3 | 2 |
| 11 | 77 | 3 | $\infty$, 90, $\infty$, $\infty$ | 3, 1, 4 | 2 | 2 |
| 12 | 90 | 2 | $\infty$, $\infty$, $\infty$, $\infty$ | 3, 2, 4 | 1 | 2 |

The build matches Definition C5.5.4.1.2, Example 1 with the run numbers $j=$ slot $+1$. In step 1, the champion is run 3 with key 9. The new front of $R_3$ is 40. At node 3 it meets the loser run 4 (35), and run 4 moves up. At node 1 run 4 (35) meets run 1 (14), and run 1 wins. So the losers are $4,2,3$ and the champion is run 1. After step 12 the champion is run 1 with the key $\infty$, so the loop ends. The output is $9,14,22,27,31,35,40,41,58,63,77,90$. The cost is $3+12\cdot2=27$ comparisons, the bound of Theorem C5.5.4.1.4. A scan of the four fronts costs up to $3$ comparisons per output, so up to $36$ in all.

*Correctness.* Invariant: before each test of the outer loop, $(L,c)$ is the tree of losers of the front keys, and the records output so far are the least records of the input, in the order of the merge of Definition C5.5.4.1.1. The build gives the tree of losers, and the output is empty. If $key[c]\ne\infty$, the champion is the $\prec$-least front, which is the next record of the merge. It is output and removed, and Lemma C5.5.4.1.3 restores the tree. When the loop ends, the champion has key $\infty$, so every run is empty and every record was output once.

*Cost.* At most $(P-1)+n\lceil\lg P\rceil$ comparisons by Theorem C5.5.4.1.4, with $O(P)$ words of memory for $L$, the keys and the temporary array. For $P=1$ no tree is needed: copy the run.

### The exercises

The table lists the exercises 1 to 10 of Section 5.4.1. The ratings and markers come from the map. The Topic column gives the subject in one phrase. The Solution column names the place of the solution in X3.

| Exercise | Rating | Markers | Topic | Lean | Solution |
|---|---|---|---|---|---|
| 5.4.1-1 | 10 |  | the fourth step of the four-way merge example that opens the section | `TAOCP.S5_4_1.Ex1.solved` | X3, Exercise 5.4.1-1 |
| 5.4.1-2 | 12 |  | the changes to the tree of losers when one front key is replaced by a much larger key | not yet stated | X3, Exercise 5.4.1-2 |
| 5.4.1-3 | 16 |  | the output of four-way replacement selection on the words of a sentence, in alphabetic order | `TAOCP.S5_4_1.Ex3.solved` | X3, Exercise 5.4.1-3 |
| 5.4.1-4 | 16 |  | four-way natural selection on the same sentence, with a reservoir of 4 records | not yet stated | X3, Exercise 5.4.1-4 |
| 5.4.1-5 | 00 |  | true or false: the tree method works only if $P$ is a power of 2 or a sum of two powers of 2 | not yet stated | X3, Exercise 5.4.1-5 |
| 5.4.1-6 | 15 |  | the small changes that make the selection algorithm valid for every $P\ge1$ | not yet stated | X3, Exercise 5.4.1-6 |
| 5.4.1-7 | 17 |  | what the selection algorithm does when there is no input | `TAOCP.S5_4_1.Ex7.solved` | X3, Exercise 5.4.1-7 |
| 5.4.1-8 | 20 |  | why a real key equal to the sentinel $\infty$ can break the algorithm, and how to avoid a true $\infty$ | not yet stated | X3, Exercise 5.4.1-8 |
| 5.4.1-9 | 23 | ▶ | making some runs ascending and others descending, as a function of the run counter | not yet stated | X3, Exercise 5.4.1-9 |
| 5.4.1-10 | 26 |  | why the starting losers need not match an actual tournament, when the build sets them in an arbitrary order | not yet stated | X3, Exercise 5.4.1-10 |

### Lean

The Lean code of tamnd/taocp-lean at main (commit 978c0ec) has the file `TAOCP/V3/S5_4_1.lean`, in the namespace `TAOCP.S5_4_1`. It has no `sorry`. For this part it models the selection tree as a binary tree whose leaves hold the input runs (`TAOCP.S5_4_1.Tourn`), with the champion `TAOCP.S5_4_1.Tourn.head?` (ties go to the left subtree) and the removal of the champion `TAOCP.S5_4_1.Tourn.pop`, which also returns the number of matches played. This is not the tree of losers with its numbered nodes, so the Node lines for it say "partial". The file proves that the champion is the smallest record, that removing it keeps the other records, and that the runs stay increasing (`TAOCP.S5_4_1.Tourn.head_pop`), and that a removal plays at most as many matches as the height (`TAOCP.S5_4_1.Tourn.pop_height`). The balanced tree of $P$ leaves (`TAOCP.S5_4_1.build`) has height at most $\lceil\lg P\rceil$ (`TAOCP.S5_4_1.height_build_le`). The $P$-way merge `TAOCP.S5_4_1.pmerge` returns an increasing permutation of the concatenation of the runs (`TAOCP.S5_4_1.pmerge_sorted`, `TAOCP.S5_4_1.pmerge_perm`) with at most $\lceil\lg P\rceil$ matches per output record (`TAOCP.S5_4_1.pmerge_cost_le`). Exercises 5.4.1-1, 3 and 7 are stated and proved (`TAOCP.S5_4_1.Ex1.solved`, `TAOCP.S5_4_1.Ex3.solved`, `TAOCP.S5_4_1.Ex7.solved`, files in `TAOCP/Solutions/S5_4_1/`). Part 2 uses the same file for replacement selection. Left out: the loser pointers and the node numbering of the tree of losers, the mean path length, and the other exercises.

### Notes and history

The tree of losers is the version of the tournament tree that stores the loser at each node. Sections 5.4.2 and 5.4.3 use a $P$-way merge with a small $P$, so a scan of the fronts is often enough there. The tree pays off when $P$ is large, as in the disk merge of Table 1 of Section 5.4. A heap can replace the tree. A sift down in a heap needs up to two comparisons per level, against one per level for the tree of losers.
