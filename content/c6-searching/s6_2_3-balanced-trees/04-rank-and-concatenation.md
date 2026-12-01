---
title: Rank fields and linear lists
follows: "6.2.3"
nodes: ["6.2.3-def-rank", "6.2.3-lem-rank-rotation", "6.2.3-alg-select", "6.2.3-alg-insert-at", "6.2.3-alg-join"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Rank fields and linear lists

### Overview

A balanced tree can hold a linear list instead of a table of keys. The nodes carry no search key. The position of an item in the list is the number of items before it in the symmetric order, plus one. A count in each node, the rank, lets the algorithms find the $k$th item and insert at the $k$th place in $O(\log N)$ steps. This part defines the rank, proves how the rotations change it, gives the algorithms of access and insertion by position, runs them by hand, and describes the join and the split of two lists.

### The ideas

**One count per node.** Each node stores one more number than the factor: the size of its left subtree, plus one. The count tells how many items of the subtree come up to and including the node itself.

**Access by counting.** At a node with rank $r$, the wanted position $k$ is the node itself if $k=r$, lies in the left subtree if $k<r$, and lies in the right subtree at the position $k-r$ if $k>r$.

**Insertion by position.** The new item follows the same path as the access. Each node where the path goes left gets a rank larger by one. Then the factors are repaired as in the insertion of the last part.

**The rank is local.** The rank of a node depends on its left subtree only. So a rotation changes the rank of at most one node.

### Definitions, results and proofs

**Definition C6.6.2.3.15 (rank).** Let $t$ be a binary tree and let $P$ be a node of $t$. The size $|Q|$ of a subtree $Q$ is its number of nodes, with $|\Lambda|=0$ for the empty tree. The rank of $P$ is $\operatorname{rank}(P)=1+|\operatorname{left}(P)|$.

Node: 6.2.3-def-rank · Lean: not yet stated

*Explanation.* The rank of a node is its position in the list of its own subtree, counted from $1$.

*Example.* In the tree with the root $b$, the left child $a$ and the right child $c$, the ranks are $\operatorname{rank}(b)=2$, $\operatorname{rank}(a)=1$ and $\operatorname{rank}(c)=1$.

*Example.* In the path $p(q(r,\Lambda),\Lambda)$ the root $p$ has the left subtree of size $2$, so $\operatorname{rank}(p)=3$. The node $q$ has rank $2$ and the node $r$ has rank $1$.

**Lemma C6.6.2.3.16 (rank under rotation).** Let $A$ have the right child $B$, and let the left rotation make $B$ the parent of $A$. Then the new rank of $B$ is $\operatorname{rank}(A)+\operatorname{rank}(B)$ and the rank of $A$ is unchanged. Let $A$ have the left child $B$, and let the right rotation make $B$ the parent of $A$. Then the new rank of $A$ is $\operatorname{rank}(A)-\operatorname{rank}(B)$ and the rank of $B$ is unchanged. The ranks of all other nodes are unchanged.

Node: 6.2.3-lem-rank-rotation · Lean: not yet stated

*Example.* Take the left rotation of $a(\Lambda,b(\Lambda,c))$ with $\operatorname{rank}(a)=1$ and $\operatorname{rank}(b)=1$. The result is $b(a,c)$ and $\operatorname{rank}(b)=2=1+1$.

*Example.* Take the right rotation of $c(b(a,\Lambda),\Lambda)$. The ranks are $\operatorname{rank}(c)=3$ and $\operatorname{rank}(b)=2$. The result is $b(a,c)$ and $\operatorname{rank}(c)=1=3-2$.

*Proof.* Name the subtrees. In the left rotation, $A$ has the left subtree $\alpha$ and the right child $B$, and $B$ has the subtrees $\beta$ and $\gamma$. After the rotation $B$ has the left child $A$, which has the subtrees $\alpha$ and $\beta$. The left subtree of $A$ is still $\alpha$, so its rank does not change. The left subtree of $B$ is now $A$ with $\alpha$ and $\beta$, of size $|\alpha|+1+|\beta|$. So the new rank of $B$ is $|\alpha|+|\beta|+2$. Now $\operatorname{rank}(A)=|\alpha|+1$ and $\operatorname{rank}(B)=|\beta|+1$, and their sum is $|\alpha|+|\beta|+2$.

In the right rotation, $A$ has the right subtree $\gamma$ and the left child $B$, and $B$ has the subtrees $\alpha$ and $\beta$. After the rotation $A$ has the left subtree $\beta$, so its new rank is $|\beta|+1$. The old rank of $A$ was $|\alpha|+1+|\beta|+1$ and the rank of $B$ is $|\alpha|+1$. The difference is $|\beta|+1$. The left subtree of $B$ is still $\alpha$.

Every other node keeps its left subtree, or keeps the same set of nodes in it, because a rotation only reorders the nodes $A$ and $B$ among themselves. $\square$

*Remark.* A double rotation is two single rotations, so the lemma applies twice, in the order of the rotations.

### Algorithms and programs

**Algorithm C6.6.2.3.17 (access by position).** Input: a tree with ranks and a position $k$ with $1\le k\le N$. Output: the node at the position $k$.

Node: 6.2.3-alg-select · Lean: not yet stated

*The idea.* Subtract the ranks of the nodes where the path goes right.

*The steps.*

```text
function select(root, k):
    P <- root
    loop:
        if k = P.rank: return P
        if k < P.rank: P <- P.left
        else: k <- k - P.rank;  P <- P.right
```

*Invariant.* At the top of each pass, the wanted node is the $k$th node, in symmetric order, of the subtree of $P$.

*Hand run.* The tree of the last row of the table of the insertion by position, below, is

`a{3}(d{1}(.,f{1}),b{2}(e{1},c{1}(.,g{1})))`

with the rank in braces. Its symmetric order is $d,f,a,e,b,c,g$. For $k=5$: the root $a$ has rank $3$, and $5>3$, so $k=2$ and the path goes right to $b$. The rank of $b$ is $2=k$, so the answer is $b$. This is the fifth item. For $k=2$: the root has rank $3>2$, the path goes left to $d$ of rank $1$, and $2>1$ gives $k=1$ at the right child $f$ of rank $1$. The answer is $f$, the second item.

*Cost.* One pass per level, so at most $h$ passes, where $h<1.4405\lg(N+2)$ by the theorem of the height. The number of nodes visited for each position of the tree above is in the table.

| position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | total |
|---|---|---|---|---|---|---|---|---|
| item | $d$ | $f$ | $a$ | $e$ | $b$ | $c$ | $g$ | |
| nodes visited | 2 | 3 | 1 | 3 | 2 | 3 | 4 | 18 |

**Algorithm C6.6.2.3.18 (insertion by position).** Input: a nonempty balanced tree with ranks, a new node $Q$, and a position $k$ with $1\le k\le N+1$. Output: the tree in which $Q$ is the $k$th item, balanced, with the correct ranks and factors.

Node: 6.2.3-alg-insert-at · Lean: not yet stated

*The idea.* The descent is the descent of the access algorithm, except that the new node may go to the place just after a position, so the test is $k\le$ rank. When the path goes left at a node, the left subtree gains a node, so the rank of the node grows by $1$. Then the factors from $S$ down are set as in the insertion of the last part, with the same descent of positions.

*The steps.*

```text
function insert_at(H, k, Q):
    T <- H;  S <- H.right;  P <- S;  m <- k;  mS <- k
    loop:
        if m <= P.rank:  P.rank <- P.rank + 1;  a <- -1
        else:  m <- m - P.rank;  a <- +1
        R <- link(a, P)
        if R = nil:  link(a, P) <- Q;  break
        if R.b != 0:  T <- P;  S <- R;  mS <- m
        P <- R
    # set the factors on the path from S down to Q
    m <- mS
    if m <= S.rank: a <- -1 else: a <- +1;  m <- m - S.rank
    P <- link(a, S)
    while P != Q:
        if m <= P.rank:  P.b <- -1;  P <- P.left
        else:  m <- m - P.rank;  P.b <- +1;  P <- P.right
    # (S is repaired as in the insertion, with ranks)
    if S.b = 0:  S.b <- a
    else if S.b = -a:  S.b <- 0
    else:
        new <- rotate_heavy_rank(S, a)
        replace S by new as the child of T
```

Here `rotate_heavy_rank` is `rotate_heavy` of the insertion, with the rank change of the lemma after each single rotation: left rotation $\operatorname{rank}(B)\leftarrow\operatorname{rank}(B)+\operatorname{rank}(A)$, right rotation $\operatorname{rank}(A)\leftarrow\operatorname{rank}(A)-\operatorname{rank}(B)$.

*Invariant.* After the descent, the rank of every node of the tree is correct, because each node with a new item in its left subtree gained $1$ and no other node changed its left subtree. After each rotation the lemma restores the correct ranks.

*Hand run.* Start with the list $a$ and insert $b$ at the position $2$, $c$ at $3$, $d$ at $1$, $e$ at $3$, $f$ at $2$ and $g$ at $7$. Each tree is written with the rank and the factor in braces, in the form $x\{r\}$, with a sign after the rank when the factor is nonzero.

| step | tree | rotation |
|---|---|---|
| $b$ at 2 | `a{1+}(.,b{1})` | none |
| $c$ at 3 | `b{2}(a{1},c{1})` | single |
| $d$ at 1 | `b{3-}(a{2-}(d{1},.),c{1})` | none |
| $e$ at 3 | `b{4-}(a{2}(d{1},e{1}),c{1})` | none |
| $f$ at 2 | `a{3}(d{1+}(.,f{1}),b{2}(e{1},c{1}))` | single |
| $g$ at 7 | `a{3+}(d{1+}(.,f{1}),b{2+}(e{1},c{1+}(.,g{1})))` | none |

Look at the step of $c$. The descent starts at $a$ with the rank $1$. Since $3>1$, the position becomes $3-1=2$ and the path goes right to $b$, which has the rank $1$. Since $2>1$, the new node goes to the right of $b$. The node $a$ is the lowest node with a nonzero factor, and its factor $+1$ becomes $+2$, so a left rotation about $a$ is made. By the lemma the rank of $b$ becomes $1+1=2$ and the rank of $a$ stays $1$.

In the step of $f$ the root $b$ has the rank $4$ and the factor $-1$. The position $2$ is at most $4$, so the rank of $b$ becomes $5$ and the path goes left to $a$. The rank of $a$ is $2$ and the position $2$ is at most $2$, so the rank of $a$ becomes $3$ and the path goes left to $d$. The rank of $d$ is $1$ and $2>1$, so $f$ becomes the right child of $d$. The root $b$ is now two levels too high on the left, and its left child $a$ has the factor $-1$, so a right rotation is made. By the lemma the rank of $b$ becomes $5-3=2$ and the rank of $a$ stays $3$. These are the values in the table.

The symmetric order after each step is $a,b$; $a,b,c$; $d,a,b,c$; $d,a,e,b,c$; $d,f,a,e,b,c$; $d,f,a,e,b,c,g$.

*Cost.* The descent has at most $h$ passes and the rotation is a constant number of changes. The cost is $O(h)=O(\log N)$.

**Algorithm C6.6.2.3.19 (join of two lists).** Input: balanced trees $L$ and $R$ with ranks, and one extra node $M$. The list is $L$, then $M$, then $R$. Output: a balanced tree for it.

Node: 6.2.3-alg-join · Lean: not yet stated

*The idea.* If the heights differ by at most $1$, make $M$ the root with the children $L$ and $R$. Otherwise, go down the side of the higher tree until the heights are close, attach $M$ there, and repair the factors on the way up with the rotations of the insertion. The extra node $M$ can be taken from the list by a deletion, so two lists with no extra node can also be joined.

*The steps.*

```text
function join(L, M, R):
    if |height(L) - height(R)| <= 1:
        M.left <- L;  M.right <- R;  return M
    if height(L) > height(R) + 1:
        L.right <- join(L.right, M, R)
        if height(L.right) > height(L.left) + 1:
            if height(L.right.left) > height(L.right.right):
                L.right <- rotate_right(L.right)
            L <- rotate_left(L)
        return L
    # the other case is the mirror image
```

*Invariant.* The tree that the call returns is balanced, holds the items of $L$, $M$ and $R$ in this order, and its height is the larger of $\operatorname{height}(L)$ and $\operatorname{height}(R)$, or this number plus $1$.

*Hand run.* Let $L=4(2,6(5,7))$, of height $3$, let $M=8$ and let $R=9$, of height $1$. The heights differ by $2$, so the call goes down to the right child $6(5,7)$, of height $2$. Here the heights are $2$ and $1$, so $8$ becomes the root of $8(6(5,7),9)$, of height $3$. At the node $4$ the right subtree has the height $3$ and the left subtree $2$ has the height $1$, so a rotation is needed. The left child of the right subtree, $6(5,7)$, is higher than its right child $9$, so first the right rotation gives $6(5,8(7,9))$, and then the left rotation about $4$ gives $6(4(2,5),8(7,9))$. The result is balanced, of height $3$, and its symmetric order is $2,4,5,6,7,8,9$.

*Cost.* The call descends one level at each step, so at most $|\operatorname{height}(L)-\operatorname{height}(R)|+1$ levels, and makes at most two rotations at each level it returns through. So the cost is $O(h)$. A test built $30$ random balanced trees for each pair of sizes from $0$ to $11$, $4320$ pairs in all, and joined them with a middle key. All $4320$ results were balanced and in symmetric order. This is a test of the pseudocode, not a proof.

*Splitting.* To split a list at a position, descend by the rank to that position and cut the path. The pieces to the left of the path and the pieces to the right are joined, from the bottom up, by the join above, with the node of the path as the extra node. There are at most $h$ joins, each of cost $O(h)$.

### The exercises

The table of all exercises of Section 6.2.3 is in the fifth file.

### Lean

The rank field and the algorithms of this part are not stated in Lean yet.

### Notes and history

The same tree holds a table when the search key is stored, and a linear list when only the rank is stored. A list in which the rank is the index of the item, stored as a key, would need an update of all later keys at each insertion, which the rank field avoids.
