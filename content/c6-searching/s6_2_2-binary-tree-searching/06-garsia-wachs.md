---
title: Trees for external weights only
follows: "6.2.2"
nodes: ["6.2.2-def-external-only", "6.2.2-lem-cost-sum", "6.2.2-cor-merge-cost", "Lemma 6.2.2W", "Lemma 6.2.2X", "Lemma 6.2.2Y", "Lemma 6.2.2Z", "6.2.2-thm-garsia-wachs", "6.2.2-lem-levels-tree", "Algorithm 6.2.2G", "6.2.2-alg-combine", "6.2.2-ex-gw"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Trees for external weights only

### Overview

When only the gaps have weight, the optimum tree can be found in $O(n^2)$ steps by merging weights, with no table of costs. This is the problem of a code with an order: the leaves must stay in the order of the keys, and the cost is the weighted sum of their depths. Huffman's method merges the two smallest weights and solves the problem without the order. The algorithm of Garsia and Wachs keeps the order by choosing a different pair to merge and by sliding each new sum to the left. Four lemmas on the shape of optimum trees prove it correct.

### The ideas

The cost of the leaf levels is the sum of all the sums made by merging the weights two at a time, in whatever order the merges are made. So a cheap tree comes from merging cheaply, and that is the idea of Huffman's method.

Huffman's rule fails here because the two smallest weights may not be neighbours, and a search tree can only join leaves that are next to each other. The repair is to merge a pair $(q_{k-1},q_k)$ that is a good pair, meaning $q_{k-1}\le q_{k+1}$, and the first such pair from the left is the one used.

After the merge, the sum goes to the left, past every smaller weight. The merge tree that results is no longer in order, but the levels of its leaves are right, and a last pass builds an ordered tree with those same levels. This is why the algorithm has three phases.

### Definitions, results and proofs

**Definition C6.6.2.2.25 (the external-weight problem).** Let $q_0,\ldots,q_n$ be nonnegative weights. A tree for them is a binary tree with $n$ internal nodes whose $n+1$ leaves, in symmetric order, carry $q_0,\ldots,q_n$. Its cost is $\sum_{j=0}^nq_jl_j$, where $l_j$ is the level of leaf $j$. The problem is to find a tree of least cost.

Node: 6.2.2-def-external-only · Lean: not yet stated

For $q=(2,1,1)$ there are two trees. The tree with the root split $\{q_0\},\{q_1,q_2\}$ has the levels $(1,2,2)$ and cost $2+2+2=6$. The other tree has the levels $(2,2,1)$ and cost $4+2+1=7$. The least cost is $6$. For $q=(1,5,1,5)$ the levels $(2,2,2,2)$ give $24$, the levels $(1,3,3,2)$ give $1+15+3+10=29$, the levels $(2,3,3,1)$ give $2+15+3+5=25$, the levels $(3,3,2,1)$ give $3+15+2+5=25$ and the levels $(1,2,3,3)$ give $1+10+3+15=29$. The least cost is $24$, and here the balanced tree wins.

The first tool is a way of computing the cost from the internal nodes, and it is what makes merging a natural operation.

**Lemma C6.6.2.2.26 (cost as a sum of node weights).** Let a binary tree have the leaf weights $q_j$, and give each internal node the sum of the weights of the leaves below it. Then $\sum_jq_jl_j$ is the sum of the weights of the internal nodes.

Node: 6.2.2-lem-cost-sum · Lean: not yet stated

The tree with levels $(1,2,2)$ for $q=(2,1,1)$ has the internal nodes of weight $4$ and $2$, and $4+2=6$. A tree with four leaves of weight $1$ and the complete shape has internal weights $4,2,2$, and $8=4\cdot2$. The proof counts how many internal nodes lie above a leaf.

*Proof.* A leaf on level $l$ has exactly $l$ internal nodes above it: its parent, the parent of the parent, and so on up to the root. So the weight $q_j$ is counted in exactly $l_j$ internal nodes, and the sum of the node weights is $\sum_jq_jl_j$. $\square$

Read backwards, the lemma says what a merge costs, and the corollary below applies it to any sequence of merges.

**Corollary C6.6.2.2.27 (cost of a merge sequence, added by C6).** Take any sequence of merges that joins two weights at a time until one weight is left, where each merge replaces two weights by their sum. The cost of the levels of the leaves in the merge tree is the sum of the sums made by the merges.

Node: 6.2.2-cor-merge-cost · Lean: not yet stated

*Proof.* The merge tree is a binary tree. Its internal nodes are the merges, and the weight of an internal node is the sum made by the merge. The lemma gives the claim. $\square$

**Notation for the proofs.** In the rest of this part a tree for $q$ means a tree of the definition, with the leaves $0,\ldots,n$ in symmetric order, and $C(q)$ is its least cost. The weights are nonnegative, and two sentinels $q_{-1}=q_{n+1}=\infty$ are added. A slot is a place for a leaf in a tree. To reassign the leaves to slots means to keep the shape and put the leaves into the slots in a new order; the cost then changes only through the levels of the slots.

The first lemma says where a heavy weight forces the levels. If the left neighbour of a leaf is heavier than its right neighbour, the leaf cannot lie deeper than that right neighbour, in any optimum tree.

**Lemma C6.6.2.2.28 (a heavy outer neighbour, TAOCP Lemma 6.2.2W).** Let $1\le i\le n$.
1. If $q_{i-1}>q_{i+1}$, then $l_i\le l_{i+1}$ in every tree of least cost.
2. If $q_{i-1}\le q_{i+1}$, then $l_i\le l_{i-1}$ in some tree of least cost.
3. In every tree with $n\ge1$, $l_0\le l_1$ and $l_n\le l_{n-1}$.

Node: Lemma 6.2.2W · Lean: not yet stated

The hand run below gives the levels $(3,4,4,2,4,4,3,2)$ for $q=(6,2,3,9,4,1,5,8)$. Part 1 applies to $i=1$, since $6>3$, and to $i=4$, since $9>1$, and indeed $l_1=4\le l_2=4$ and $l_4=4\le l_5=4$.

Part 3 concerns the edge leaves. Parts 1 and 2 are exchange arguments: a leaf deeper than its right neighbour could trade places with the heavy subtree beside it.

*Proof.* Part 3. The leaf $0$ is the leftmost leaf, so for $n\ge1$ it is a left child. The root of its sibling subtree lies on the same level, and the leftmost leaf of that subtree is the leaf $1$. So $l_1\ge l_0$. The claim $l_n\le l_{n-1}$ is the mirror image.

Part 1. Here $i<n$, because $q_{n+1}=\infty$. Let a tree have $l_i>l_{i+1}$. If the leaf $i$ were a left child, the leaf $i+1$ would be the leftmost leaf of its sibling subtree and would lie at least as deep as $i$. So $i$ is a right child, and its sibling subtree $S$ has the leaf $i-1$ as its rightmost leaf. Hence the total weight $w(S)$ of $S$ is at least $q_{i-1}$. Change the tree in two steps. First let $S$ take the place of the parent of $i$, so every leaf of $S$ rises by one level and the leaf $i$ is gone. Then turn the slot of $i+1$ into a node with the two leaves $i$ and $i+1$. The order of the leaves is kept. The cost changes by
$$-w(S)-q_i\bigl(l_i-l_{i+1}-1\bigr)+q_{i+1}\le q_{i+1}-q_{i-1}<0.$$
So the tree did not have the least cost.

Part 2. For $i=n$ this is part 3. For $i<n$ take a tree of least cost with $l_i>l_{i-1}$, and apply the mirror image of the change in part 1. The leaf $i$ is a left child, its sibling subtree has weight at least $q_{i+1}$, and the change costs at most $q_{i-1}-q_{i+1}\le0$. The new tree has least cost too, and in it the leaves $i-1$ and $i$ are siblings, so $l_i=l_{i-1}$. $\square$

The next three lemmas concern the first merge of Phase 1.

**The first merge.** Let $k$ be the least index with $1\le k\le n$ and $q_{k-1}\le q_{k+1}$. It exists, because $k=n$ qualifies. Let $s=q_{k-1}+q_k$, and let $j$ be the largest index with $0\le j\le k-1$ and $q_{j-1}\ge s$. It exists, because $j=0$ qualifies. These are the pair and the place of the first round of Phase 1 below: the pair is $(q_{k-1},q_k)$, and the sum is put just before $q_j$. The new list is
$$q'=(q_0,\ldots,q_{j-1},\;s,\;q_j,\ldots,q_{k-2},\;q_{k+1},\ldots,q_n),$$
with $n$ entries. Call its new leaf $x$. The choice of $k$ and $j$ gives four facts.
- (F1) $q_{a}>q_{a+2}$ for $0\le a\le k-2$, by the choice of $k$.
- (F2) $q_a<s$ for $j\le a\le k-2$, by the choice of $j$.
- (F3) $q_{j-1}\ge s$.
- (F4) $q_a+q_{a+1}\ge s$ for $0\le a\le k-1$. By (F1) the weights with even index decrease up to the index $k$ or $k-1$, and so do the weights with odd index. So $q_a$ and $q_{a+1}$ are at least the two weights $q_{k-1}$ and $q_k$, one each.

The first of the three lemmas says that some optimum tree already has the two merged leaves next to each other on one level, and that the leaves to their left have a definite shape.

**Lemma C6.6.2.2.29 (the shape near the pair, TAOCP Lemma 6.2.2X).** Some tree of least cost for $q$ has $l_{k-1}=l_k$. Put $L=l_k$ for it. Then $l_0\le l_1\le\cdots\le l_k$, and either (a) $l_j=L-1$, or (b) $l_j=L$ and the leaf $j$ is a left child.

Node: Lemma 6.2.2X · Lean: not yet stated

In the hand run, $k=2$, $s=5$ and $j=1$. The tree found there has $l_1=l_2=4$, and the leaf $1$ is the left child of a node whose right child is the leaf $2$, which is case (b).

*Proof.* Step 1. By part 2 of Lemma W with $i=k$, some tree of least cost has $l_k\le l_{k-1}$. By (F1) and part 1 of Lemma W, every tree of least cost has $l_1\le l_2\le\cdots\le l_k$, and $l_0\le l_1$ holds always. So that tree has $l_{k-1}=l_k=L$, and $L$ is the largest of $l_0,\ldots,l_k$.

Step 2: $l_j\ge L-1$. Suppose $l_j<L-1$. Let $r$ be the largest index with $j\le r\le k-2$ and $l_r<L-1$; then $l_{r+1}\ge L-1$. Let $t$ be the least index with $l_t=L$, so $r<t\le k-1$. The leaf $t$ is not a right child, because the leaf $t-1$ would then lie on the level $L$ or deeper. Its sibling lies on the level $L$, and it is a leaf, because otherwise its leftmost leaf $t+1$, with $t+1\le k$, would lie deeper than $L$. So the leaves $t$ and $t+1$ are siblings. Now let their parent become one slot, on the level $L-1$, and let the slot of $r$ become a node with two slots on the level $l_r+1\le L-1$. Reassign the leaves in order: $r$ and $r+1$ to the two new slots, each of $r+2,\ldots,t$ to the slot of its predecessor, and $t+1$ to the slot of the old parent. The leaf $r$ goes down one level. The leaves $r+1,\ldots,t$ do not go down, and the leaf $t$ goes up at least one level, because every slot left of $t$ lies above the level $L$. The leaf $t+1$ goes up one level. So the cost changes by at most $q_r-q_t-q_{t+1}\le q_r-s$, by (F4), and this is negative by (F2). That contradicts the least cost.

Step 3. If $l_j=L$ and $j$ is a right child, then $j\ge1$ and the sibling of $j$ is the leaf $j-1$, by the argument of step 2. All of $l_j,\ldots,l_k$ equal $L$. Let the parent of $j-1$ and $j$ become one slot on the level $L-1$ and give it the leaf $j-1$. Move each of $j,\ldots,k-2$ one slot to the right, and let the slot of $k$ become a node with the two leaves $k-1$ and $k$ on the level $L+1$. The cost changes by $-q_{j-1}+s\le0$, by (F3). The new tree has least cost, $l_{k-1}=l_k=L+1$, and $l_j=L$, which is case (a) for it. $\square$

Merging the pair should lower the cost by exactly its sum, and one half of that is easy.

**Lemma C6.6.2.2.30 (merging the pair lowers the cost by its sum, TAOCP Lemma 6.2.2Y).**
$$C(q')\le C(q)-s.$$

Node: Lemma 6.2.2Y · Lean: not yet stated

For the hand run, $C(q)=107$ and $q'=(6,5,9,4,1,5,8)$. The dynamic program gives $C(q')=102=107-5$, so equality holds here, as the next lemma proves in general.

*Proof.* Take the tree of Lemma X. In case (b) the slots of $j,\ldots,k$ all lie on the level $L$, and the slots of $j$ and $j+1$ are siblings, by the argument of step 2 above. Reassign the leaves $k-1,k,j,\ldots,k-2$ to these slots in this order. The cost does not change. In case (a) let $u$ be the least index with $l_u=L$; then $j<u\le k-1$, the leaves $j,\ldots,u-1$ lie on the level $L-1$, and the slots of $u$ and $u+1$ are siblings. Reassign the leaves $k-1,k,u,\ldots,k-2$ to the slots of $u,\ldots,k$. Now the parent of $k-1$ and $k$ is a node on the level $L-1$, just right of the leaves $j,\ldots,u-1$ of the same level. Put this node first and these leaves after it, which keeps every level. In both cases the leaves now come in the order $0,\ldots,j-1,k-1,k,j,\ldots,k-2,k+1,\ldots,n$, at no extra cost, and $k-1$ and $k$ are siblings. Replace the two by one leaf of weight $s$ on the level of their parent. The cost goes down by $s$, and the result is a tree for $q'$. $\square$

The reverse inequality starts from an optimum tree for $q'$ and puts the leaf $x$ back among its old neighbours.

**Lemma C6.6.2.2.31 (the costs are equal, TAOCP Lemma 6.2.2Z).** $C(q)=C(q')+s$. More precisely, let $T'$ be any tree of least cost for $q'$. Then some tree of least cost for $q$ has the levels of $T'$, with the leaf $x$ replaced by the two leaves $k-1$ and $k$ one level below it.

Node: Lemma 6.2.2Z · Lean: not yet stated

For the hand run the tree $T'$ for $q'$ has $x$ on the level $3$, and the tree for $q$ has the leaves $1$ and $2$ on the level $4$.

The proof moves $x$ right past the leaves $j,\ldots,k-2$ that the sum had jumped over, and shows that this does not raise the cost.

*Proof.* Let $\lambda$ be the level of $x$ in $T'$, and let $m_a$ be the level in $T'$ of the leaf that carries $q_a$, for $a\ne k-1,k$. If $j=k-1$, the leaf $x$ already stands between $q_{k-2}$ and $q_{k+1}$. Split it into $k-1$ and $k$; this adds $s$ to the cost and gives a tree for $q$.

Let $j<k-1$. In $q'$ the leaf $x$ is followed by $q_j,\ldots,q_{k-2}$. For $x$ and for each of $q_j,\ldots,q_{k-3}$, the left neighbour in $q'$ is heavier than the right neighbour: $q_{j-1}\ge s>q_j$ for $x$, by (F3) and (F2); $s>q_{j+1}$ for $q_j$, by (F2); and $q_{a-1}>q_{a+1}$ for $q_a$ with $j<a\le k-3$, by (F1). So part 1 of Lemma W gives $\lambda\le m_j\le m_{j+1}\le\cdots\le m_{k-2}$ in $T'$. Let $r$ be the largest index from $j-1$ to $k-2$ with $r=j-1$ or $m_r=\lambda$. The slots of $x,j,\ldots,r$ all lie on the level $\lambda$, so the leaves can be reassigned to put $x$ after $r$ at no cost. Then split $x$ into two leaves on the level $l=\lambda+1$, which adds $s$. If $r=k-2$ the order is right, and $C(q)\le C(q')+s$.

If $r<k-2$, put $\rho=k-2-r$. The slots that follow are the two new slots on the level $l$ and then the slots of $r+1,\ldots,k-2$, on the levels $m_{r+1},\ldots,m_{k-2}$, all at least $l$. They carry the leaves $k-1,k,r+1,\ldots,k-2$. Move these leaves cyclically to the order $r+1,\ldots,k-2,k-1,k$ over the same slots. With $w_1,\ldots,w_{\rho+2}=q_{r+1},\ldots,q_{k-2},q_{k-1},q_k$ and $\mu_a=m_{r+a}$, the cost changes by
$$\Delta=\sum_{a=1}^{\rho}(w_{a+2}-w_a)\,\mu_a+(w_1+w_2-w_{\rho+1}-w_{\rho+2})\,l=-\sum_{a=1}^{\rho}(w_a-w_{a+2})(\mu_a-l),$$
because the coefficients $w_{a+2}-w_a$ add up to $w_{\rho+1}+w_{\rho+2}-w_1-w_2$. By (F1) each $w_a-w_{a+2}$ is positive, and each $\mu_a-l$ is at least $0$. So $\Delta\le0$, and the result is a tree for $q$ with the cost $C(q')+s+\Delta$. Lemma Y gives $C(q)\ge C(q')+s$, so $\Delta=0$, each $\mu_a$ equals $l$, and every leaf of the final tree lies on its level in $T'$, with $k-1$ and $k$ on the level $\lambda+1$. In all cases $C(q)\le C(q')+s$, and with Lemma Y this is an equality. The tree built has the cost $C(q')+s=C(q)$, so it has least cost. $\square$

Lemma Z lets an induction on $n$ go through, since the first merge replaces $q$ by a shorter list.

**Theorem C6.6.2.2.32 (Garsia and Wachs).** Let $q_0,\ldots,q_n$ be nonnegative weights. Phase 1 of the algorithm below gives a level $l_j$ for each leaf. Then some tree of least cost for $q$ has exactly these leaf levels, and Phase 3 builds it.

Node: 6.2.2-thm-garsia-wachs · Lean: not yet stated

*Proof.* Induction on $n$. For $n=0$ the one leaf has the level $0$. Let $n\ge1$. The first round of Phase 1 merges the pair $(q_{k-1},q_k)$ of the first merge above and puts the sum before $q_j$, so its list after the round is $q'$. The later rounds act on $q'$ exactly as Phase 1 acts on $q'$ from the start, with the entry $x$ as one leaf. Each later merge that contains $x$ also adds $1$ to the levels of $k-1$ and $k$. So the final levels are the levels that Phase 1 gives for $q'$, with $x$ replaced by $k-1$ and $k$ one level below. By the induction hypothesis the levels for $q'$ are those of a tree $T'$ of least cost for $q'$. By Lemma Z the levels for $q$ are those of a tree of least cost for $q$. The lemma below shows that Phase 3 builds a tree with given levels whenever one exists. $\square$

The merge tree of Phase 1 is out of order, so a last step builds an ordered tree with the same levels.

**Lemma C6.6.2.2.33 (a tree from its leaf levels, added by C6).** Let $l_0,\ldots,l_n$ with $n\ge1$ be the leaf levels of some tree with the leaves in symmetric order. Let $m$ be the largest level and $a$ the least index with $l_a=m$. Then $a<n$, $l_{a+1}=m$, and the leaves $a$ and $a+1$ are siblings. So Phase 3, which joins the leftmost deepest entry with its right neighbour, builds a tree with these levels.

Node: 6.2.2-lem-levels-tree · Lean: not yet stated

Phase 3 of the hand run below starts from the levels $(3,4,4,2,4,4,3,2)$. The largest level is $4$, and the leftmost leaf on it is $1$, whose sibling is the leaf $2$.

*Proof.* The leaf $a$ is not the root, since $n\ge1$. If it were a right child, the rightmost leaf of its sibling subtree, the leaf $a-1$, would lie on the level $m$ or deeper, against the choice of $a$. So $a$ is a left child. Its sibling lies on the level $m$, and it is a leaf, because no leaf is deeper than $m$. That leaf is the next one, $a+1$. Replacing the two by their parent gives a tree with $n$ leaves, and the levels $l_0,\ldots,l_{a-1},m-1,l_{a+2},\ldots,l_n$. Induction on $n$ ends the proof. $\square$

### Algorithms and programs

**Algorithm C6.6.2.2.34 (merge by the good pair and rebuild, TAOCP Algorithm 6.2.2G).** Input: nonnegative weights $q_0,\ldots,q_n$ with $n\ge1$. Output: the levels $l_0,\ldots,l_n$ of the leaves of a tree of least cost, the cost, and the tree.

Node: Algorithm 6.2.2G · Lean: not yet stated

Phase 1 keeps a list of weights, each with the set of leaves below it. A good pair is two neighbours $(L_i,L_{i+1})$ with $L_i\le L_{i+2}$, where $L_{m}$ counts as infinity for a list of $m$ entries. Each round merges the first good pair and slides the new sum to the left past each weight smaller than it. Phase 2 reads the leaf levels from the merge tree; the code below keeps them up to date in `lev` during Phase 1. Phase 3 builds an ordered tree with those levels.

```text
function garsia_wachs(q[0..n]):
    # Phase 1: merge
    L <- list of (q[j], {j}) for j = 0..n;  lev[j] <- 0 for all j
    cost <- 0
    while len(L) > 1:
        cost <- cost + merge_round(L, lev)
    # Phase 2 is done: lev[] holds the leaf levels
    # Phase 3: rebuild in order
    T <- list of leaves 0..n, each with level lev[j]
    while len(T) > 1:
        let m be the largest level in T
        let a be the leftmost entry of level m
        merge a with its right neighbour into one node of level m - 1
    return lev, cost, the single node of T
```

**Algorithm C6.6.2.2.35 (one round of Phase 1, TAOCP Subroutine 6.2.2C).** Input: the list $L$ with at least two entries, and the levels `lev`. Output: the list after one merge and slide, and the sum made.

Node: 6.2.2-alg-combine · Lean: not yet stated

```text
function merge_round(L, lev):
    i <- least index with L[i].w <= L[i+2].w      # L[len(L)].w = infinity
    s <- L[i].w + L[i+1].w
    node <- (s, L[i].set union L[i+1].set)
    for each leaf j in node.set: lev[j] <- lev[j] + 1
    remove L[i] and L[i+1]
    p <- i
    while p > 0 and L[p-1].w < s: p <- p - 1
    insert node into L at position p
    return s
```

The scan here is a plain left-to-right search for the first good pair. TAOCP organizes the same work differently: it keeps a working array 2-descending, each weight larger than the weight two places to its right, and calls its combining subroutine, recursively, whenever a new weight breaks that condition. The pair it merges is then the first good pair of the whole list, so its merges are those of the plain scan.

The entries of $L$ have disjoint sets whose union is $\{0,\ldots,n\}$, and the weight of an entry is the sum of $q_j$ over its set. For each leaf $j$, `lev[j]` is the depth of $j$ in the merge tree of its entry. The variable `cost` is the sum of the sums made so far, which by the lemma on node weights, applied to each entry, is the sum of $q_jl_j$ over all leaves with the current depths. At the end $L$ has one entry, `lev` holds the levels of the merge tree, and `cost` is $\sum_jq_jl_j$. The theorem above shows that these levels are those of a tree of least cost, and the last lemma shows that Phase 3 builds such a tree. The scan always finds a pair: for the last two entries, $i=m-2$ gives $L[m-2].w\le L[m].w=\infty$, so the list shrinks by one entry in each round.

**Example C6.6.2.2.36 (a hand run, added by C6).** Take $n=7$ and $q=(6,2,3,9,4,1,5,8)$. The table shows the list before each round, the index $i$ of the pair, the sum $s$, and the place of the new sum.

Node: 6.2.2-ex-gw · Lean: not yet stated

| Round | List before | Pair | Sum | Result |
|---|---|---|---|---|
| 1 | 6, 2, 3, 9, 4, 1, 5, 8 | 2, 3 (since $2\le9$) | 5 | 6, 5, 9, 4, 1, 5, 8 |
| 2 | 6, 5, 9, 4, 1, 5, 8 | 6, 5 (since $6\le9$) | 11 | 11, 9, 4, 1, 5, 8 |
| 3 | 11, 9, 4, 1, 5, 8 | 4, 1 (since $4\le5$) | 5 | 11, 9, 5, 5, 8 |
| 4 | 11, 9, 5, 5, 8 | 5, 5 (since $5\le8$) | 10 | 11, 10, 9, 8 |
| 5 | 11, 10, 9, 8 | 9, 8 (last pair) | 17 | 17, 11, 10 |
| 6 | 17, 11, 10 | 11, 10 (last pair) | 21 | 21, 17 |
| 7 | 21, 17 | 21, 17 | 38 | 38 |

In round 1 the first test $6\le3$ fails and the second $2\le9$ holds, so the pair is $(2,3)$. In round 3 the sum $5$ is placed after $9$ because $9\ge5$ stops the slide. In round 4 the sum $10$ slides past $9$ and stops before $11$, and in round 5 the sum $17$ slides past $10$ and $11$ to the front.

The sums are $5,11,5,10,17,21,38$ and they add to $107$. The merge tree is built from the bottom. Round 1 joins the leaves $1$ and $2$ (weight $5$). Round 2 joins the leaf $0$ to that node (weight $11$). Round 3 joins the leaves $4$ and $5$ (weight $5$). Round 4 joins that node to the leaf $6$ (weight $10$). Round 5 joins the leaves $3$ and $7$ (weight $17$). Round 6 joins the nodes of weight $10$ and $11$ (weight $21$). Round 7 makes the root. The levels are

| Leaf $j$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| $q_j$ | 6 | 2 | 3 | 9 | 4 | 1 | 5 | 8 |
| $l_j$ | 3 | 4 | 4 | 2 | 4 | 4 | 3 | 2 |

and the cost is $18+8+12+18+16+4+15+16=107$, as the sum of the merge sums says. Phase 3 starts with the levels $3,4,4,2,4,4,3,2$. The leftmost level $4$ is leaf $1$, and it joins leaf $2$ to make a node of level $3$. The leftmost $4$ is now leaf $4$, and it joins leaf $5$. The levels are $3,3,2,3,3,2$. The first two $3$ join to make a $2$, and the next two $3$ join to make a $2$. The levels are $2,2,2,2$. The first two join and the last two join, and the root is made. The tree is $(((0,(1,2)),3),(((4,5),6),7))$. The leaves are in the order $0,\ldots,7$. The dynamic program of Algorithm K, run on the same weights, gives the least cost $107$ too.

In Phase 1 each round scans the list for a pair and slides one sum, which is $O(n)$ steps, and there are $n$ rounds. In Phase 3 each round scans for the leftmost maximum and merges, which is also $O(n)$, and there are $n$ rounds. So the time is $O(n^2)$ with simple lists and $O(n)$ space. Exercises 6.2.2-43 to 6.2.2-45 ask for faster implementations, down to $O(n\log n)$.

**Check (the exhaustive test).** The algorithm can be tested against the dynamic program of the optimum-tree file. For every weight vector with $n+1$ leaves, $2\le n+1\le7$, and every weight in $\{1,2,3,4\}$, run both and compare the costs. That is $4^2+4^3+\cdots+4^7=21840$ vectors, and all $21840$ costs agree.

### The exercises

Exercises 6.2.2-40 to 6.2.2-45 of the table in the third file concern the algorithm of this part. Exercise 6.2.2-40 asks for the proof of Lemma Z, which is given above, and Exercises 6.2.2-43 to 6.2.2-45 lead on to the fast implementations.

### Lean

The Lean file does not treat the external-weight problem. The problem, the lemmas, and the algorithm of this part are not stated in it.

### Notes and history

T. C. Hu and A. C. Tucker gave the first algorithm of this kind, with a more complex rule for the pairs, in SIAM Journal on Applied Mathematics 21 (1971), 514 to 532. A. M. Garsia and M. L. Wachs found the simpler rule of this part in SIAM Journal on Computing 6 (1977), 622 to 642, with a long proof. The four lemmas used above, in the order W, X, Y, Z, are due to J. H. Kingston, Journal of Algorithms 9 (1988), 129 to 136.
