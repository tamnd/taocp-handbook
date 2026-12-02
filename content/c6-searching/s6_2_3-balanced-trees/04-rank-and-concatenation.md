---
title: Rank fields and linear lists
follows: "6.2.3"
nodes: ["6.2.3-def-rank", "6.2.3-lem-rank-rotation", "Algorithm 6.2.3B", "Algorithm 6.2.3C", "6.2.3-alg-join", "6.2.3-thm-join", "6.2.3-alg-split", "6.2.3-thm-split"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Rank fields and linear lists

### Overview

A linear list stored in an array can be read at the $k$th place in one step but costs $N$ steps to insert into; a linked list is the reverse. A balanced tree can do both in $O(\log N)$ steps, if its nodes hold no search key at all and the order of the list is the symmetric order of the tree. The position of an item is then the number of items before it, plus one, and a count stored in each node, the rank, lets the algorithms find the $k$th item and insert at the $k$th place by going down one path. This part defines the rank, shows how rotations change it, gives access and insertion by position and runs them by hand, and then goes on to the join and the split of lists, both in $O(\log N)$ steps.

### The ideas

Each node stores one number beyond its balance factor: the size of its left subtree plus one. This tells how many items of the subtree come up to and including the node itself, so it is the position of the node in the list of its own subtree.

Access then follows the counts. At a node of rank $r$, the wanted position $k$ is the node itself if $k=r$, lies in the left subtree if $k<r$, and lies in the right subtree at the position $k-r$ if $k>r$. Insertion at a position follows the same path. Each node where the path goes left gets a rank larger by one, because its left subtree gains an item, and then the factors are repaired as in the insertion of the last part.

The repair must keep the ranks right, and this is cheap because the rank of a node depends on its left subtree only. A rotation changes the left subtree of at most two nodes, so it changes the rank of at most one.

### Definitions, results and proofs

**Definition C6.6.2.3.18 (rank).** Let $t$ be a binary tree and let $P$ be a node of $t$. The size $|Q|$ of a subtree $Q$ is its number of nodes, with $|\Lambda|=0$ for the empty tree. The rank of $P$ is $\operatorname{rank}(P)=1+|\operatorname{left}(P)|$.

Node: 6.2.3-def-rank · Lean: not yet stated

In the tree with the root $b$, the left child $a$ and the right child $c$, the ranks are $\operatorname{rank}(b)=2$, $\operatorname{rank}(a)=1$ and $\operatorname{rank}(c)=1$. In the path $p(q(r,\Lambda),\Lambda)$ the root $p$ has the left subtree of size $2$, so $\operatorname{rank}(p)=3$, while $q$ has rank $2$ and $r$ has rank $1$. A node with no left subtree always has rank $1$, whatever lies to its right.

How a rotation changes the ranks is the one fact that the algorithms need.

**Lemma C6.6.2.3.19 (rank under rotation).** Let $A$ have the right child $B$, and let the left rotation make $B$ the parent of $A$. Then the new rank of $B$ is $\operatorname{rank}(A)+\operatorname{rank}(B)$ and the rank of $A$ is unchanged. Let $A$ have the left child $B$, and let the right rotation make $B$ the parent of $A$. Then the new rank of $A$ is $\operatorname{rank}(A)-\operatorname{rank}(B)$ and the rank of $B$ is unchanged. The ranks of all other nodes are unchanged.

Node: 6.2.3-lem-rank-rotation · Lean: not yet stated

The left rotation of $a(\Lambda,b(\Lambda,c))$, with $\operatorname{rank}(a)=1$ and $\operatorname{rank}(b)=1$, gives $b(a,c)$ with $\operatorname{rank}(b)=2=1+1$. The right rotation of $c(b(a,\Lambda),\Lambda)$, with $\operatorname{rank}(c)=3$ and $\operatorname{rank}(b)=2$, gives $b(a,c)$ with $\operatorname{rank}(c)=1=3-2$. The two examples are the same rotation read in opposite directions.

*Proof.* The proof names the subtrees and counts. In the left rotation, $A$ has the left subtree $\alpha$ and the right child $B$, and $B$ has the subtrees $\beta$ and $\gamma$. After the rotation $B$ has the left child $A$, which has the subtrees $\alpha$ and $\beta$. The left subtree of $A$ is still $\alpha$, so its rank does not change. The left subtree of $B$ is now $A$ with $\alpha$ and $\beta$, of size $|\alpha|+1+|\beta|$. So the new rank of $B$ is $|\alpha|+|\beta|+2$. Now $\operatorname{rank}(A)=|\alpha|+1$ and $\operatorname{rank}(B)=|\beta|+1$, and their sum is $|\alpha|+|\beta|+2$.

In the right rotation, $A$ has the right subtree $\gamma$ and the left child $B$, and $B$ has the subtrees $\alpha$ and $\beta$. After the rotation $A$ has the left subtree $\beta$, so its new rank is $|\beta|+1$. The old rank of $A$ was $|\alpha|+1+|\beta|+1$ and the rank of $B$ is $|\alpha|+1$. The difference is $|\beta|+1$. The left subtree of $B$ is still $\alpha$.

Every other node keeps its left subtree, or keeps the same set of nodes in it, because a rotation only reorders the nodes $A$ and $B$ among themselves. $\square$

A double rotation is two single rotations, so the lemma applies twice, in the order of the rotations.

### Algorithms and programs

The first algorithm shows that the rank is enough to find an item.

**Algorithm C6.6.2.3.20 (access by position, TAOCP Algorithm 6.2.3B).** Input: a tree with ranks and a position $k$ with $1\le k\le N$. Output: the node at the position $k$.

Node: Algorithm 6.2.3B · Lean: not yet stated

Subtract the ranks of the nodes where the path goes right, so that $k$ is always the position inside the current subtree.

```text
function select(root, k):
    P <- root
    loop:
        if k = P.rank: return P
        if k < P.rank: P <- P.left
        else: k <- k - P.rank;  P <- P.right
```

At the top of each pass, the wanted node is the $k$th node, in symmetric order, of the subtree of $P$.

The tree of the last row of the table of the insertion by position, below, is

`a{3}(d{1}(.,f{1}),b{2}(e{1},c{1}(.,g{1})))`

with the rank in braces. Its symmetric order is $d,f,a,e,b,c,g$. For $k=5$: the root $a$ has rank $3$, and $5>3$, so $k=2$ and the path goes right to $b$. The rank of $b$ is $2=k$, so the answer is $b$, the fifth item. For $k=2$: the root has rank $3>2$, the path goes left to $d$ of rank $1$, and $2>1$ gives $k=1$ at the right child $f$ of rank $1$. The answer is $f$, the second item.

Each pass takes one level, so there are at most $h$ passes, where $h<1.4405\lg(N+2)$ by the theorem of the height. The number of nodes visited for each position of the tree above is in the table.

| position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | total |
|---|---|---|---|---|---|---|---|---|
| item | $d$ | $f$ | $a$ | $e$ | $b$ | $c$ | $g$ | |
| nodes visited | 2 | 3 | 1 | 3 | 2 | 3 | 4 | 18 |

The item at the root is found at once and the deepest one in four steps, so the mean cost for this tree is $18/7$ nodes. Insertion uses the same descent.

**Algorithm C6.6.2.3.21 (insertion by position, TAOCP Algorithm 6.2.3C).** Input: a nonempty balanced tree with ranks, a new node $Q$ with the rank $1$, the factor $0$ and two null links, and a position $k$ with $1\le k\le N+1$. Output: the tree in which $Q$ is the $k$th item, balanced, with the correct ranks and factors.

Node: Algorithm 6.2.3C · Lean: not yet stated

The descent is that of the access algorithm, except that the new node goes to the place right after the position $k-1$, so the test is $k\le$ rank. When the path goes left at a node, the left subtree gains a node, so the rank of the node grows by $1$. Then the factors from $S$ down are set as in the insertion of the last part, with the same descent of positions.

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
    if m <= S.rank:  a <- -1
    else:  a <- +1;  m <- m - S.rank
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

Here `rotate_heavy_rank` is `rotate_heavy` of the insertion, with the rank change of the lemma after each single rotation: left rotation $\operatorname{rank}(B)\leftarrow\operatorname{rank}(B)+\operatorname{rank}(A)$, right rotation $\operatorname{rank}(A)\leftarrow\operatorname{rank}(A)-\operatorname{rank}(B)$. After the descent, the rank of every node of the tree is correct, because each node with a new item in its left subtree gained $1$ and no other node changed its left subtree, and after each rotation the lemma restores the correct ranks.

For a hand run, start with the list $a$ and insert $b$ at the position $2$, $c$ at $3$, $d$ at $1$, $e$ at $3$, $f$ at $2$ and $g$ at $7$. Each tree is written with the rank and the factor in braces, in the form $x\{r\}$, with a sign after the rank when the factor is nonzero.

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

The symmetric order after each step is $a,b$; $a,b,c$; $d,a,b,c$; $d,a,e,b,c$; $d,f,a,e,b,c$; $d,f,a,e,b,c,g$. The descent has at most $h$ passes and the rotation is a constant number of changes, so the cost is $O(h)=O(\log N)$.

Lists can also be cut and glued. Gluing two balanced trees with one extra node is the basic operation, and everything else is built from it.

**Algorithm C6.6.2.3.22 (join of two lists, added by C6).** Input: a balanced tree $L$ with the height $h_L$ and $n_L$ nodes, one extra node $M$, and a balanced tree $R$ with the height $h_R$. All three carry correct ranks and factors. The list is $L$, then $M$, then $R$. Output: a balanced tree for this list, with correct ranks and factors, and its height.

Node: 6.2.3-alg-join · Lean: not yet stated

If the heights differ by at most $1$, make $M$ the root with the children $L$ and $R$. Otherwise go down the right edge of $L$, or the left edge of $R$, until the heights are close, attach $M$ there, and repair the factors on the way back with one rotation at most. The heights of the subtrees on the way down follow from the factors, so no height is stored in the nodes. The rank changes only on the left edge of $R$, where the whole of $L$ and $M$ joins the left subtree.

```text
function join(L, hL, nL, M, R, hR):            # returns (tree, height)
    if |hL - hR| <= 1:
        M.left <- L;  M.right <- R
        M.rank <- nL + 1;  M.b <- hR - hL
        return (M, max(hL, hR) + 1)
    if hL > hR + 1:
        hl <- hL - 1 - [L.b = +1];  hr <- hL - 1 - [L.b = -1]
        (X, hx) <- join(L.right, hr, nL - L.rank, M, R, hR)
        L.right <- X
        if hx - hl <= 1:
            L.b <- hx - hl;  return (L, 1 + max(hl, hx))
        z <- X.b
        return (rotate_heavy_rank(L, +1), hl + 2 + [z = 0])
    # hR > hL + 1, the mirror image
    hl <- hR - 1 - [R.b = +1];  hr <- hR - 1 - [R.b = -1]
    (X, hx) <- join(L, hL, nL, M, R.left, hl)
    R.left <- X;  R.rank <- R.rank + nL + 1
    if hr - hx >= -1:
        R.b <- hr - hx;  return (R, 1 + max(hx, hr))
    z <- X.b
    return (rotate_heavy_rank(R, -1), hr + 2 + [z = 0])
```

Here $[\,\cdot\,]$ is $1$ for a true condition and $0$ otherwise, and `rotate_heavy_rank` is the function of the last algorithm. It handles the child with the factor $0$, which can occur here as in a deletion.

**Theorem C6.6.2.3.23 (the join is correct, added by C6).** Let $L$ and $R$ be balanced trees with the heights $h_L$ and $h_R$ and correct ranks and factors, let $n_L=|L|$, and let $M$ be a node. Then the join returns a balanced tree with correct ranks and factors whose symmetric order is $L$, $M$, $R$, and its height $h$ satisfies $\max(h_L,h_R)\le h\le\max(h_L,h_R)+1$. It makes at most $|h_L-h_R|$ recursive calls, and so it costs $O(|h_L-h_R|+1)$.

Node: 6.2.3-thm-join · Lean: not yet stated

For $L=$ `4(2,6(5,7))` with $h_L=3$ and $h_R=1$, the hand run below gives the height $3$, which is $\max(h_L,h_R)$, so the upper bound of the theorem is not always reached.

*Proof.* The idea is induction on $|h_L-h_R|$: one recursive call lowers the difference, and the repair at the return is the rotation that the deletion theorem already analyzed. If the difference is at most $1$, the tree $M(L,R)$ is balanced, the factor of $M$ is $h_R-h_L$, the rank of $M$ is $n_L+1$, no other node changes, and the height is $\max(h_L,h_R)+1$.

Let $h_L>h_R+1$; the other case is the mirror image, with the one change that every item of $L$ and $M$ goes into the left subtree of $R$, so its rank grows by $n_L+1$. The tree $L$ is not empty. Its subtrees have the heights $h_l$ and $h_r$ computed from its factor, and $h_r\ge h_L-2\ge h_R$. The right subtree has $n_L-\operatorname{rank}(L)$ nodes. The difference $h_r-h_R$ is smaller than $h_L-h_R$, so by induction the call returns a correct tree $X$ with the height $h_x\in\{h_r,h_r+1\}$. The rank of $L$ is unchanged, because its left subtree is unchanged. If $h_x-h_l\le1$, the node $L$ is balanced with the factor $h_x-h_l\ge-1$, and its height $1+\max(h_l,h_x)$ is $h_L$ or $h_L+1$.

Otherwise $h_x-h_l=2$. Since $h_x\le h_r+1\le h_l+2$, this forces $h_r=h_l+1=h_L-1$ and $h_x=h_L$. So $L$ has a left subtree of the height $m=h_l$ and a balanced right subtree $X$ of the height $m+2$. This is the situation of case 3 of the theorem on the deletion, and the proof there shows that the rotation gives a balanced tree. Its height is $m+2=h_L$ when the factor of $X$ is $\pm1$, and $m+3=h_L+1$ when it is $0$. The lemma on the ranks gives the correct ranks after each single rotation. The symmetric order is kept by the lemma of the last part.

Each call lowers the difference of the heights by $1$ or $2$ and stops when it is at most $1$, so there are at most $|h_L-h_R|$ recursive calls, each of constant cost. $\square$

Let $L=$ `4(2,6(5,7))`, of height $3$ with $n_L=5$, let $M=8$ and let $R=9$, of height $1$. The heights differ by $2$, so the call goes down to the right child `6(5,7)`, of height $2$ and with $5-2=3$ nodes. Here the heights are $2$ and $1$, so $8$ becomes the root of `8[-](6(5,7),9)`, with the rank $4$ and the height $3$. At the node $4$ the left subtree has the height $h_l=1$, so $h_x-h_l=2$ and a rotation is needed. The factor of $8$ is $-1$, the inner case, so a double rotation lifts $6$. The result is `6(4(2,5),8(7,9))` with the ranks $4$, $2$, $1$, $1$, $2$, $1$, $1$ for $6,4,2,5,8,7,9$, of height $3$, and its symmetric order is $2,4,5,6,7,8,9$. To test the algorithm, write the pseudocode as a program and compare each result with a direct check of the balance, the factors, the ranks and the order, on random trees.

The split turns the join around: it cuts a tree at a position and rebuilds both pieces by joins.

**Algorithm C6.6.2.3.24 (split of a list, added by C6).** Input: a balanced tree $T$ with the height $h_T$, correct ranks and factors, and a number $k$ with $0\le k\le|T|$. Output: a balanced tree $L$ of the first $k$ items, a balanced tree $R$ of the other items, and their heights.

Node: 6.2.3-alg-split · Lean: not yet stated

Go down by the ranks as in the access algorithm. The node at each level goes to the right part if the cut is to its left, and to the left part otherwise. On the way back, join the node with its subtree on the far side of the cut and with the piece that comes back from below.

```text
function split(T, hT, k):                      # returns (L, hL, R, hR)
    if T = nil: return (nil, 0, nil, 0)
    hl <- hT - 1 - [T.b = +1];  hr <- hT - 1 - [T.b = -1]
    r <- T.rank;  A <- T.left;  B <- T.right
    if k < r:                                  # T goes to the right part
        (L1, h1, L2, h2) <- split(A, hl, k)
        (Y, hy) <- join(L2, h2, r - 1 - k, T, B, hr)
        return (L1, h1, Y, hy)
    else:                                      # T goes to the left part
        (R1, h1, R2, h2) <- split(B, hr, k - r)
        (Y, hy) <- join(A, hl, r - 1, T, R1, h1)
        return (Y, hy, R2, h2)
```

The split makes about $h$ joins, and each join costs the difference of two heights, so a crude bound is $O(h^2)$. The next theorem says that the differences telescope.

**Theorem C6.6.2.3.25 (the split costs $O(\log N)$, added by C6).** The split returns balanced trees with correct ranks and factors for the first $k$ items and for the others. Each of them has a height at most $h_T$, and the time is $O(h_T)$, which is $O(\log N)$ for $N$ nodes.

Node: 6.2.3-thm-split · Lean: not yet stated

Take the last tree of the hand run of the insertion by position, `a{3+}(d{1+}(.,f{1}),b{2+}(e{1},c{1+}(.,g{1})))`, with the list $d,f,a,e,b,c,g$, and $k=4$. The root $a$ has the rank $3\le4$, so it goes to the left part with `d(.,f)`. The call on `b(e,c(.,g))` with $k=1$ sends $b$ to the right part with `c(.,g)`, and the call on $e$ with $k=1$ gives $L=e$ and an empty right part. The joins give the right part `c(b,g)` and the left part `a(d(.,f),e)`, with the lists $d,f,a,e$ and $b,c,g$.

*Proof.* Correctness is an induction on the height using the theorem on the join; the time needs a telescoping sum. In the branch $k<r$ the wanted cut lies in the left subtree $A$. The piece $L_1$ holds the first $k$ items, and the piece $L_2$ holds the other $r-1-k$ items of $A$, which come before $T$ and the subtree $B$. The other branch is the mirror image, with $r-1$ items in $A$.

Heights. Claim: each part returned by a call on a tree of height $x$ has a height at most $x$. This holds for the empty tree. In the branch $k\ge r$ the left part is the join of $A$, of height $h_l$, with a piece of height at most $h_r$, by induction. The theorem on the join gives the height at most $\max(h_l,h_r)+1=h_T$. The right part comes from the call on $B$ and has a height at most $h_r<h_T$. The other branch is symmetric.

Time. The calls go down one path, so there are at most $h_T$ calls, each with a constant amount of work besides its join. Look at the joins that build the left part, at the nodes $v_1,v_2,\ldots,v_s$ of the path where the branch $k\ge r$ is taken, from the bottom up. At $v_i$ the join takes the left subtree $A_i$ of $v_i$, of height $a_i$, and the left part $Y_{i-1}$ built at $v_{i-1}$, of height $y_{i-1}$, with $y_0=0$. The nodes of the path between $v_{i-1}$ and $v_i$ take the other branch and pass the left part up unchanged. The result $Y_i$ has the height $y_i\ge\max(a_i,y_{i-1})$ by the theorem on the join. The cost of the join is at most $c\,(|a_i-y_{i-1}|+1)$ for a constant $c$. If $a_i\ge y_{i-1}$ this is at most $c\,(y_i-y_{i-1}+1)$. If $a_i<y_{i-1}$, then $y_{i-1}$ is at most the height of the right subtree of $v_i$, which exceeds $a_i$ by at most $1$, so the cost is at most $2c$. In both cases the cost is at most $c\,(y_i-y_{i-1}+2)$. The sum over $i$ telescopes to at most $c\,(y_s+2s)\le c\,(h_T+2h_T)$. The joins of the right part are the mirror image. So the whole split takes $O(h_T)$ steps, and the height theorem gives $O(\log N)$. $\square$

Fibonacci trees, split at many places, are the test worth running, since they are the trees in which every height difference is as unfavorable as it can be. The split and the join together take $O(\log N)$ steps, and a join of two lists with no spare node follows by taking the first node of the second list as $M$, so two lists can be concatenated in $O(\log N)$ steps as well.

### The exercises

The table of all exercises of Section 6.2.3 is in the fifth file. The ones on lists with ranks start from the hand runs of this part: carry the insertion by position through a different order of insertions, and join and split the trees of the runs at other places.

### Lean

The Lean file for this section does not cover the rank field, concatenation or splitting. A formal version would add a size to each node of the existing tree type, prove the lemma on the ranks under rotation, and then state the join and the split as functions with the theorems above as specifications.

### Notes and history

The use of a balanced tree with ranks for a linear list, the join with a juncture node, and the split into two lists by a sequence of joins are due to Clark A. Crane, whose Stanford Ph.D. thesis (1972) gives the full list algorithms. Section 6.2.3 of TAOCP states that his split takes $O(\log N)$ steps, because a join costs about the difference of the heights. The same tree holds a table when the search key is stored, and a linear list when only the rank is stored. A list in which the rank is the index of the item, stored as a key, would need an update of all later keys at each insertion, which the rank field avoids.
