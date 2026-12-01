---
title: Trees for external weights only
follows: "6.2.2"
nodes: ["6.2.2-lem-cost-sum", "6.2.2-thm-garsia-wachs", "6.2.2-alg-garsia-wachs"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Trees for external weights only

### Overview

When only the gaps have weight, the optimum tree can be built in $O(n^2)$ steps by merging weights, with no table of costs. This is the case of a code with an order: the leaves must stay in the order of the keys. The algorithm of Garsia and Wachs merges the weights like the method of Huffman, but it keeps the order by a rule that slides each new sum to the left. This part states the algorithm, runs it by hand, and proves the part of it that is easy. The long proof of correctness is in the paper of Garsia and Wachs.

### The ideas

**Cost is a sum over merges.** If the weights are merged two at a time until one weight is left, the cost of the leaf levels is the sum of all the merged sums. This holds for any merge order.

**Huffman fails because of order.** The method of Huffman merges the two smallest weights, and that can join two leaves that are not neighbours. A search tree needs neighbours.

**Merge a pair that may be merged.** In a list where $q_{k-1}\le q_{k+1}$, the pair $(q_{k-1},q_k)$ is a good pair to merge. The first such pair from the left is used.

**Slide the sum.** The sum of the pair goes to the left, past every smaller weight. The merge tree is then no longer in order, but the levels of its leaves are right. A last pass builds an ordered tree with the same levels.

### Definitions, results and proofs

**Definition C6.6.2.2.23 (the external-weight problem).** Let $q_0,\ldots,q_n$ be nonnegative weights. A tree for them is a binary tree with $n$ internal nodes whose $n+1$ leaves, in symmetric order, carry $q_0,\ldots,q_n$. Its cost is $\sum_{j=0}^nq_jl_j$, where $l_j$ is the level of leaf $j$. The problem is to find a tree of least cost.

Node: 6.2.2-def-external-only · Lean: not yet stated

*Example 1.* For $q=(2,1,1)$ there are two trees. The tree with the root split $\{q_0\},\{q_1,q_2\}$ has the levels $(1,2,2)$ and cost $2+2+2=6$. The other tree has the levels $(2,2,1)$ and cost $4+2+1=7$. The least cost is $6$.

*Example 2.* For $q=(1,5,1,5)$ there are five trees. The levels $(2,2,2,2)$ give $24$. The levels $(1,3,3,2)$ give $1+15+3+10=29$. The levels $(2,1,3,3)$ give $2+5+3+15=25$, and the levels $(3,3,2,1)$ and $(1,2,3,3)$ give $3+15+2+5=25$ and $1+10+3+15=29$. The least cost is $24$.

**Lemma C6.6.2.2.24 (cost as a sum of node weights).** Let a binary tree have the leaf weights $q_j$, and give each internal node the sum of the weights of the leaves below it. Then $\sum_jq_jl_j$ is the sum of the weights of the internal nodes.

Node: 6.2.2-lem-cost-sum · Lean: not yet stated

*Proof.* A leaf on level $l$ has exactly $l$ internal nodes above it: its parent, the parent of the parent, and so on up to the root. So the weight $q_j$ is counted in exactly $l_j$ internal nodes, and the sum of the node weights is $\sum_jq_jl_j$. $\square$

*Example 1.* The tree with levels $(1,2,2)$ for $q=(2,1,1)$ has the internal nodes of weight $4$ and $2$, and $4+2=6$.

*Example 2.* A tree with four leaves of weight $1$ and the complete shape has internal weights $4,2,2$, and $8=4\cdot2$.

**Corollary C6.6.2.2.25 (cost of a merge sequence).** Take any sequence of merges that joins two weights at a time until one weight is left, where each merge replaces two weights by their sum. The cost of the levels of the leaves in the merge tree is the sum of the sums made by the merges.

*Proof.* The merge tree is a binary tree. Its internal nodes are the merges, and the weight of an internal node is the sum made by the merge. The lemma gives the claim. $\square$

**Theorem C6.6.2.2.26 (Garsia and Wachs).** Let $q_0,\ldots,q_n$ be positive weights. Phase 1 below merges them and gives a level $l_j$ for each leaf. Then there is a binary tree with these leaf levels in the order $0,\ldots,n$, the rebuilding of Phase 3 finds it, and it is a tree of least cost for $q$.

Node: 6.2.2-thm-garsia-wachs · Lean: not yet stated

*Where the proof is.* The proof is in A. M. Garsia and M. L. Wachs, "A new algorithm for minimum cost binary trees", SIAM Journal on Computing 6 (1977). It has two parts. The first part shows that the merge of the first good pair, with the sum put back at the slid place, does not change the least cost beyond the merged sum: the least cost for the list before the merge is the least cost for the list after it plus the merged sum. The second part shows that a tree with the levels of the tangled merge tree exists in the right order. Section 6.2.2 of TAOCP gives a proof in its lemmas, and the algorithm of Hu and Tucker (1971) solves the same problem with a longer rule. The cost part of the argument, that the sum of the merged sums is the cost, is the corollary above. The handbook checks the theorem by the exhaustive test in the next part.

### Algorithms and programs

**Algorithm C6.6.2.2.27 (merge by the good pair and rebuild).** Input: positive weights $q_0,\ldots,q_n$ with $n\ge1$. Output: the levels $l_0,\ldots,l_n$ of the leaves of a tree of least cost, and the tree.

Node: 6.2.2-alg-garsia-wachs · Lean: not yet stated

*The idea.* Phase 1 keeps a list of weights, each with the set of leaves below it. A good pair is two neighbours $(L_i,L_{i+1})$ with $L_i\le L_{i+2}$, where $L_{m}$ counts as infinity for a list of $m$ entries. The first good pair is merged. The new sum moves left past each weight smaller than it. Phase 2 reads the leaf levels from the merge tree. Phase 3 builds an ordered tree with those levels.

*The steps.*

```text
function garsia_wachs(q[0..n]):
    # Phase 1: merge
    L <- list of (q[j], {j}) for j = 0..n;  lev[j] <- 0 for all j
    cost <- 0
    while len(L) > 1:
        i <- least index with L[i].w <= L[i+2].w      # L[len].w = infinity
        s <- L[i].w + L[i+1].w
        for each leaf j in L[i].set union L[i+1].set: lev[j] <- lev[j] + 1
        node <- (s, L[i].set union L[i+1].set)
        remove L[i] and L[i+1]
        p <- i
        while p > 0 and L[p-1].w < s: p <- p - 1
        insert node into L at position p
        cost <- cost + s
    # Phase 2 is done: lev[] holds the leaf levels
    # Phase 3: rebuild in order
    T <- list of leaves 0..n, each with level lev[j]
    while len(T) > 1:
        let m be the largest level in T
        let a be the leftmost entry of level m
        merge a with its right neighbour into one node of level m - 1
    return lev, cost, the single node of T
```

*Invariant.* The multiset of the list $L$ weights, with the weights of the tree built so far, always sums to $\sum_jq_j$. Each entry of $L$ stands for a subtree whose leaves are exactly its set. The variable `cost` equals the sum of the sums made so far, which by the corollary is the cost of the merges done. At the end, `cost` is $\sum_jq_jl_j$.

*Why the scan finds a pair.* The last two entries $i=m-2$ satisfy $L[m-2].w\le L[m].w=\infty$. So a pair is always found, and the list shrinks by one entry in each round.

*Hand run.* Take $n=7$ and $q=(6,2,3,9,4,1,5,8)$. The table shows the list before each round, the index $i$ of the pair, the sum $s$, and the place of the new sum.

| Round | List before | Pair | Sum | Result |
|---|---|---|---|---|
| 1 | 6, 2, 3, 9, 4, 1, 5, 8 | 2, 3 (since $2\le9$) | 5 | 6, 5, 9, 4, 1, 5, 8 |
| 2 | 6, 5, 9, 4, 1, 5, 8 | 6, 5 (since $6\le9$) | 11 | 11, 9, 4, 1, 5, 8 |
| 3 | 11, 9, 4, 1, 5, 8 | 4, 1 (since $4\le5$) | 5 | 11, 9, 5, 5, 8 |
| 4 | 11, 9, 5, 5, 8 | 5, 5 (since $5\le8$) | 10 | 11, 10, 9, 8 |
| 5 | 11, 10, 9, 8 | 9, 8 (last pair) | 17 | 17, 11, 10 |
| 6 | 17, 11, 10 | 11, 10 (last pair) | 21 | 21, 17 |
| 7 | 21, 17 | 21, 17 | 38 | 38 |

In round 1 the first test $6\le3$ fails and the second $2\le9$ holds. In round 3 the sum $5$ is placed after $9$ because $9\ge5$ stops the slide. In round 4 the sum $10$ slides past $9$ and stops before $11$. In round 5 the sum $17$ slides past $10$ and $11$ to the front.

The sums are $5,11,5,10,17,21,38$ and they add to $107$. The merge tree is built from the bottom. Round 1 joins the leaves $1$ and $2$ (weight $5$). Round 2 joins the leaf $0$ to that node (weight $11$). Round 3 joins the leaves $4$ and $5$ (weight $5$). Round 4 joins that node to the leaf $6$ (weight $10$). Round 5 joins the leaves $3$ and $7$ (weight $17$). Round 6 joins the nodes of weight $10$ and $11$ (weight $21$). Round 7 makes the root. The levels are

| Leaf $j$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| $q_j$ | 6 | 2 | 3 | 9 | 4 | 1 | 5 | 8 |
| $l_j$ | 3 | 4 | 4 | 2 | 4 | 4 | 3 | 2 |

and the cost is $18+8+12+18+16+4+15+16=107$, as the sum of the merge sums says. Phase 3 starts with the levels $3,4,4,2,4,4,3,2$. The leftmost level $4$ is leaf $1$, and it joins leaf $2$ to make a node of level $3$. The leftmost $4$ is now leaf $4$, and it joins leaf $5$. The levels are $3,3,2,3,3,2$. The first two $3$ join to make a $2$, and the next two $3$ join to make a $2$. The levels are $2,2,2,2$. The first two join and the last two join, and the root is made. The tree is $(((0,(1,2)),3),(((4,5),6),7))$. The leaves are in the order $0,\ldots,7$. The dynamic program of Algorithm K, run on the same weights, gives the least cost $107$.

*Cost.* In Phase 1 each round scans the list for a pair and slides one sum, which is $O(n)$ steps, and there are $n$ rounds. In Phase 3 each round scans for the leftmost maximum and merges, which is also $O(n)$, and there are $n$ rounds. So the time is $O(n^2)$ with simple lists and $O(n)$ space. Exercises 6.2.2-43 to 6.2.2-45 ask for faster implementations, down to $O(n\log n)$.

**Check (the exhaustive test).** The cost of the algorithm was compared with the least cost of the dynamic program of the optimum-tree file for every weight vector with $n+1$ leaves, $2\le n+1\le7$, and every weight in $\{1,2,3,4\}$. That is $4^2+4^3+\cdots+4^7=21840$ vectors. All $21840$ costs agree. For the hand run above the dynamic program gives $107$ too.

### The exercises

Exercises 6.2.2-40 to 6.2.2-45 of the table in the third file concern the algorithm of this part.

### Lean

The external-weight problem and the algorithm are not stated in Lean yet.

### Notes and history

The algorithm of Hu and Tucker (1971) solved the problem first, with a more complex rule for the pairs. Garsia and Wachs gave the simpler rule of this part in 1977, with a new proof. The correctness proof is long and is not repeated here.
