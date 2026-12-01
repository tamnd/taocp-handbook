---
title: Rotations and insertion
follows: "6.2.3"
nodes: ["6.2.3-def-rotation", "6.2.3-lem-rotation-order", "6.2.3-thm-one-rotation", "6.2.3-alg-repair", "6.2.3-alg-insert"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Rotations and insertion

### Overview

A new key is added to a balanced tree where its search ends, as in Section 6.2.2. The tree may then fail to be balanced, but only at one node, and a single or a double rotation of that node and a child or grandchild repairs it. A rotation changes at most three links and keeps the symmetric order. This part defines the rotations, proves that one rotation always suffices after an insertion, gives the algorithm of search and insertion, runs it by hand on ten keys, and gives exact tables over all orders of insertion.

### The ideas

**A rotation lifts a child.** A rotation takes a node $A$ and its child $B$, makes $B$ the parent of $A$, and moves one subtree of $B$ to $A$. The symmetric order of the keys is not changed, because the moved subtree lies between the keys of $B$ and $A$.

**Only one node can be wrong.** A new node changes the height of the nodes above it. A node on the path whose factor was $0$ only changes its factor to $\pm1$. The first node above with a nonzero factor either becomes balanced, or breaks. All nodes above it keep their heights, if it does not break, or get their heights back after the rotation.

**Two shapes of the fault.** The new node went into the high subtree of the broken node on the outer side or on the inner side. The outer side needs a single rotation. The inner side needs a double rotation, which is two single rotations.

**Remember one node and its parent.** The repair happens at the lowest node of the path with a nonzero factor, called $S$. The algorithm remembers $S$ and the parent $T$ of $S$ while it goes down, so no stack is needed.

### Definitions, results and proofs

In this part the direction $a$ is $-1$ for left and $+1$ for right. A node $P$ has a link $\text{link}(a,P)$, which is the left child when $a=-1$ and the right child when $a=+1$.

**Definition C6.6.2.3.7 (single rotation).** Let $A$ be a node and $B=\text{link}(a,A)$ its child on the side $a$. The single rotation of $A$ toward the side $a$ makes $B$ the root of the subtree, sets $\text{link}(a,A)\leftarrow\text{link}(-a,B)$, and sets $\text{link}(-a,B)\leftarrow A$.

Node: 6.2.3-def-rotation · Lean: not yet stated

*Example.* Take `20(10,40(30,50))` with $A=20$ and $B=40$ on the side $a=+1$. The rotation makes $40$ the root, $20$ its left child, and the subtree $30$ the right child of $20$. The result is `40(20(10,30),50)`.

*Example.* Take `40(20(10,30),50)` with $A=40$ and $B=20$ on the side $a=-1$. The rotation gives back `20(10,40(30,50))`. The two rotations undo each other.

**Definition C6.6.2.3.8 (double rotation).** Let $A$ be a node, $B=\text{link}(a,A)$ and $P=\text{link}(-a,B)$. The double rotation of $A$ toward the side $a$ first does the single rotation of $B$ toward the side $-a$, which lifts $P$ above $B$, and then does the single rotation of $A$ toward the side $a$, which lifts $P$ above $A$.

*Example.* Take `20(10,60(40(30,50),70))`, with $A=20$, $B=60$, $P=40$ and $a=+1$. The first rotation gives `20(10,40(30,60(50,70)))`. The second gives `40(20(10,30),60(50,70))`.

*Example.* Take `60(20(10,40(30,50)),70)` with $A=60$, $B=20$, $P=40$ and $a=-1$. The result is `40(20(10,30),60(50,70))`. This is the mirror image of the first example.

**Lemma C6.6.2.3.9 (a rotation keeps the order).** A single or a double rotation of a binary search tree gives a binary search tree with the same keys, and the same symmetric order.

Node: 6.2.3-lem-rotation-order · Lean: not yet stated

*Proof.* Let $a=+1$ and write the subtree as `A(α,B(β,γ))`, where $\alpha,\beta,\gamma$ are subtrees. Its symmetric order is $\alpha,A,\beta,B,\gamma$. After the single rotation the subtree is `B(A(α,β),γ)`, with the symmetric order $\alpha,A,\beta,B,\gamma$. The case $a=-1$ is the mirror image. A double rotation is two single rotations. $\square$

*Example.* In the first example of the double rotation the order $10,20,30,40,50,60,70$ is the same before and after.

*Example.* For `20(10,40(30,50))` the order is $10,20,30,40,50$, and for `40(20(10,30),50)` too.

**Theorem C6.6.2.3.10 (one rotation is enough after an insertion).** Let a balanced tree have a new node $Q$ attached as the child of the node where the search ended. Let $S$ be the lowest node on the path from the root to $Q$ that had a nonzero balance factor before the insertion, or the root if there is none. Let $a$ be the side of $S$ on which the path goes. Then the tree is repaired by the following rules, and afterwards it is balanced.
1. If the factor of $S$ was $0$, set it to $a$. The height of the tree grows by $1$.
2. If the factor of $S$ was $-a$, set it to $0$. The height of the subtree of $S$ is unchanged.
3. If the factor of $S$ was $a$, do a single rotation of $S$ toward $a$ when the factor of $R=\text{link}(a,S)$ is now $a$, and a double rotation of $S$ toward $a$ when it is now $-a$. The height of the subtree of $S$ is the same as before the insertion.

Node: 6.2.3-thm-one-rotation · Lean: not yet stated

In all cases at most one rotation is made, and the balance factors of the nodes strictly between $S$ and $Q$ are set to the side of the path.

*Explanation.* The theorem says that an insertion can break the balance at one place only, and that the repair leaves the height of the damaged subtree as it was. So the nodes above $S$ never need work. The deletion of the next part does not have this property.

*Example.* In the hand run below, the key $10$ is inserted into `50[-](30(20,40),70)`. The node $50$ has the factor $-1$ and is $S$. The path goes left, so $a=-1$, and $\text{link}(a,S)=30$ has the new factor $-1$. This is rule 3 with a single rotation.

*Example.* Inserting $42$ into `30[+](20(10,25),50[-](40[+](.,45),70))` has $S=40$ with the factor $+1$ and the path going right to $45$, then left to $42$. The node $40$ is $S$ and $R=45$ has the new factor $-1=-a$, so this is a double rotation.

*Proof.* The nodes strictly between $S$ and $Q$ had the factor $0$ before, by the choice of $S$. A node with the factor $0$ whose subtree on the path side gains one level gains one level too, and its factor becomes $\pm1$ on the path side. The new node $Q$ gains one level, from the empty tree of height $0$ to a node of height $1$. So by induction each node strictly between $S$ and $Q$, and $R$ if $R\ne Q$, gains one level and gets the factor of the side of the path. The same holds for $Q$ itself, which has the factor $0$.

Rules 1 and 2. If $S$ had the factor $0$, then $S$ is the root and no node on the path had a nonzero factor. The subtree of $S$ on the side $a$ gained one level, so $S$ gains one level and its factor is $a$. All the other nodes on the path are the nodes strictly below $S$, which are balanced as shown. If $S$ had the factor $-a$, the side $-a$ was higher by one, so the gain of the side $a$ makes the two sides equal, and $S$ keeps its height and gets the factor $0$. The nodes above $S$ keep their heights and their factors.

Rule 3. Let $a=+1$; the case $a=-1$ is the mirror image. Before the insertion the left subtree $\alpha$ of $S$ had the height $h$ and the right subtree had the height $h+1$. This right subtree was not empty, so $R\ne Q$, and $R$ had the factor $0$ before. After the insertion the right subtree has the height $h+2$ and $R$ has the factor $+1$ or $-1$. The height of $S$ was $h+2$ before.

Case $+1$. The node $R=B$ has the left subtree $\beta$ of height $h$ and the right subtree $\gamma$ of height $h+1$. The single rotation gives `B(A(α,β),γ)` with $A=S$. The node $A$ has the subtrees of heights $h,h$, so its factor is $0$ and its height is $h+1$. The node $B$ has the subtrees of heights $h+1,h+1$, so its factor is $0$ and its height is $h+2$.

Case $-1$. The node $R=B$ has the left subtree with the root $P$ of height $h+1$ and the right subtree $\delta$ of height $h$. Let $P$ have the subtrees $\beta$ and $\gamma$. The node $P$ is on the path. If $P=Q$, then $h+1=1$, so $h=0$ and $\beta,\gamma$ are empty, with the heights $(0,0)=(h,h)$. If $P\ne Q$, then $P$ has the factor $\pm1$ after the insertion. So the heights of $(\beta,\gamma)$ are $(h,h)$ when $P=Q$, $(h-1,h)$ for the factor $+1$, and $(h,h-1)$ for the factor $-1$. The double rotation gives `P(A(α,β),B(γ,δ))`. The node $A$ has the subtrees $\alpha$ of height $h$ and $\beta$ of height $h$ or $h-1$, so its height is $h+1$ and its factor is $0$ or $-1$. The node $B$ has $\gamma$ of height $h$ or $h-1$ and $\delta$ of height $h$, so its height is $h+1$ and its factor is $0$ or $+1$. The node $P$ has two subtrees of height $h+1$. So the factors $(A,B)$ are $(-1,0)$, $(0,0)$ or $(0,+1)$ for the old factor of $P$ equal to $+1$, $0$, $-1$, and the new factor of $P$ is $0$.

In both cases the subtree has the height $h+2$ after the repair, as it had before the insertion, so the nodes above $S$ are unchanged. $\square$

**Table (the new factors after a double rotation).** With the direction $a$ and the factor of $P$ before the rotation, the factors of $A$ and $B$ after it are as follows, and $P$ gets $0$.

| factor of $P$ | new factor of $A$ | new factor of $B$ |
|---|---|---|
| $a$ | $-a$ | $0$ |
| $0$ | $0$ | $0$ |
| $-a$ | $0$ | $a$ |

*Example.* For $a=+1$ the tree `1[+](.,3[-](2,.))` has $P=2$ with the factor $0$. The double rotation gives `2(1,3)`.

*Example.* The tree `2[+](1,5[-](3[+](.,4),6))` has $A=2$, $B=5$ and $P=3$ with the factor $+1=a$. The double rotation gives `3(2[-](1,.),5(4,6))`, and $A=2$ has the factor $-1=-a$. The tree `2[+](1,5[-](4[-](3,.),6))` has $P=4$ with the factor $-1=-a$. The result is `4(2(1,3),5[+](.,6))`, and $B=5$ has the factor $+1=a$.

### Algorithms and programs

In the bracket form of this part, a node with a nonzero factor carries `[-]` or `[+]` after its key, and a factor $0$ is not written.

**Algorithm C6.6.2.3.11 (rotate the heavy side).** Input: a node $A$ with the factor $h\in\{-1,+1\}$ whose subtree on the side $h$ is two levels higher than the other side, and the child $B=\text{link}(h,A)$. Output: the new root of the subtree, with the factors of $A$, $B$ and $P$ set.

Node: 6.2.3-alg-repair · Lean: not yet stated

*The idea.* If the child leans the same way, one rotation lifts it. If the child leans the other way, the grandchild $P$ is lifted by two rotations. The case of a child with the factor $0$ cannot happen after an insertion, but it can after a deletion, so the algorithm handles it.

*The steps.*

```text
function rotate_heavy(A, h):
    B <- link(h, A)
    if B.b = h:                              # outer case: single rotation
        link(h, A) <- link(-h, B)
        link(-h, B) <- A
        A.b <- 0;  B.b <- 0
        return B
    if B.b = 0:                              # only after a deletion
        link(h, A) <- link(-h, B)
        link(-h, B) <- A
        A.b <- h;  B.b <- -h
        return B
    P <- link(-h, B)                         # B.b = -h: double rotation
    link(-h, B) <- link(h, P)
    link(h, P) <- B
    link(h, A) <- link(-h, P)
    link(-h, P) <- A
    if P.b = h:   A.b <- -h;  B.b <- 0
    if P.b = 0:   A.b <- 0;   B.b <- 0
    if P.b = -h:  A.b <- 0;   B.b <- h
    P.b <- 0
    return P
```

*Invariant.* The symmetric order of the subtree does not change, by the lemma. When the call is made with the heights of the theorem above, the subtree is balanced afterwards and the factors are correct.

*The case of a child with the factor $0$.* Let the shrunk side of $A$ have the height $m$. The child $B$ has the height $m+2$, and its two subtrees have the height $m+1$ each. After the single rotation, $A$ has the subtrees of heights $m$ and $m+1$, so its height is $m+2$ and its factor is $h$. The node $B$ has $A$ on the side $-h$ with the height $m+2$ and its old outer subtree of height $m+1$ on the side $h$, so its factor is $-h$ and its height is $m+3$, which is the height of $A$ before. These are the factors $(h,-h)$ of the code.

*Cost.* The call makes at most $4$ link assignments and $3$ factor assignments, whatever the size of the tree.

**Algorithm C6.6.2.3.12 (search and insertion in a balanced tree).** Input: a nonempty balanced tree with a header node $H$ whose right link is the root, and a key $K$. Output: the node of $K$ if it was in the tree, otherwise the tree with a new node for $K$, balanced. The header holds the height of the tree in a field $H.height$.

Node: 6.2.3-alg-insert · Lean: not yet stated

*The idea.* The search goes down the tree and remembers $S$, the last node seen with a nonzero factor, and its parent $T$. When the new node is linked, the factors from $S$ downwards are set to the side of the path. Then the three rules of the theorem apply at $S$.

*The steps.*

```text
function avl_insert(H, K):
    T <- H;  S <- H.right;  P <- S
    loop:
        if K = P.key: return P                  # found, tree unchanged
        a <- (-1 if K < P.key else +1)
        Q <- link(a, P)
        if Q = nil: break
        if Q.b != 0: T <- P;  S <- Q            # lowest unbalanced node so far
        P <- Q
    Q <- new node(key K, left nil, right nil, b 0)
    link(a, P) <- Q
    aS <- (-1 if K < S.key else +1)
    P <- link(aS, S)
    while P != Q:                               # set the factors on the path
        if K < P.key: P.b <- -1;  P <- P.left
        else:         P.b <- +1;  P <- P.right
    if S.b = 0:   S.b <- aS;  H.height <- H.height + 1;  return Q
    if S.b = -aS: S.b <- 0;  return Q
    new <- rotate_heavy(S, aS)                  # S.b = aS
    if T.right = S: T.right <- new  else: T.left <- new
    return Q
```

*Invariant.* At the start of each pass of the first loop, $S$ is the lowest node on the path from the root to $P$ whose factor is nonzero, or the root if there is none, and $T$ is the parent of $S$, or $H$. The loop that sets the factors changes only nodes with the factor $0$ before, because they lie strictly below $S$.

*Why it terminates and is correct.* The first loop follows one path and ends at a missing link or at $K$. The second loop follows the same path from the child of $S$ to $Q$. The theorem above shows that the three rules leave a balanced tree.

*Hand run.* Insert the keys $50,30,70,20,40,10,25,45,42,47,60$ in this order into the empty tree. The first key makes the root. The table shows, for each later key, the nodes $S$ and $T$ ($H$ for the header), the rule used, and the tree after the insertion.

| Key | $S$ | $T$ | Rule | Tree after |
|---|---|---|---|---|
| 50 | | | new root | `50` |
| 30 | 50 | $H$ | 1, height grows | `50[-](30,.)` |
| 70 | 50 | $H$ | 2, balanced | `50(30,70)` |
| 20 | 50 | $H$ | 1, height grows | `50[-](30[-](20,.),70)` |
| 40 | 30 | 50 | 2, balanced | `50[-](30(20,40),70)` |
| 10 | 50 | $H$ | 3, single rotation | `30(20[-](10,.),50(40,70))` |
| 25 | 20 | 30 | 2, balanced | `30(20(10,25),50(40,70))` |
| 45 | 30 | $H$ | 1, height grows | `30[+](20(10,25),50[-](40[+](.,45),70))` |
| 42 | 40 | 50 | 3, double rotation | `30[+](20(10,25),50[-](42(40,45),70))` |
| 47 | 50 | 30 | 3, double rotation | `30[+](20(10,25),45(42[-](40,.),50(47,70)))` |
| 60 | 30 | $H$ | 3, single rotation | `45(30(20(10,25),42[-](40,.)),50[+](47,70[-](60,.)))` |

Four steps in detail. Insert $40$ into `50[-](30[-](20,.),70)`. The search starts with $S=50$. At $P=50$ it goes left to $30$, whose factor is $-1$, so $T=50$ and $S=30$. At $P=30$ it goes right and finds a missing link. Since $a_S=+1=-b(S)$, rule 2 sets the factor of $30$ to $0$.

Insert $10$ into `50[-](30(20,40),70)`. The nodes $30$ and $20$ have the factor $0$, so $S=50$ stays. The new node is on the left of $20$. The loop sets the factors of $30$ and $20$ to $-1$. Now $b(S)=-1=a_S$ and $R=30$ has the factor $-1=a_S$, so a single rotation lifts $30$.

Insert $42$ into `30[+](20(10,25),50[-](40[+](.,45),70))`. The path is $30,50,40,45$ and then the left link of $45$. The last nodes with a nonzero factor are $40$ and its parent $50$, so $S=40$ and $T=50$. The new node is the left child of $45$, so $R=45$ gets the factor $-1=-a_S$ and a double rotation is made with $P=42$, the new node. The factor of $P$ is $0$, so both $40$ and $45$ get $0$.

Insert $60$ into `30[+](20(10,25),45(42[-](40,.),50(47,70)))`. The factors of $45$, $50$ and $70$ are all $0$ at the start, so $S=30$ with the factor $+1$. The loop sets $45$ to $+1$, $50$ to $+1$ and $70$ to $-1$. Since $R=45$ has the factor $+1=a_S$, a single rotation of $30$ is made, and $45$ becomes the root. The tree has $11$ nodes and the height $4$. The four rotations of the run are one for each of the keys $10$, $42$, $47$ and $60$.

*Cost.* The first loop makes one comparison per level, so at most $h<1.4405\lg(N+2)-0.3277$ comparisons by the height theorem. The second loop sets at most $h-1$ factors. The repair makes at most one call of the rotation, which has constant cost. So the worst case is $O(\log N)$ for $N$ nodes. The space is one node per key, with two bits for the factor, and no stack.

**Table (what the $N$th insertion does).** Insert the keys $1,\ldots,N$ in one of the $N!$ orders, all orders equally likely. The table shows the share of the orders for which the last key needs no rotation, a single rotation, or a double rotation. It was computed by a program that builds the tree for every order with the algorithm above, and it counts $N!$ orders for each $N$.

| $N$ | no rotation | single rotation | double rotation |
|---|---|---|---|
| 2 | 1 | 0 | 0 |
| 3 | 1/3 | 1/3 | 1/3 |
| 4 | 1 | 0 | 0 |
| 5 | 3/5 | 1/5 | 1/5 |
| 6 | 1/3 | 1/3 | 1/3 |
| 7 | 5/7 | 1/7 | 1/7 |
| 8 | 5/7 | 1/7 | 1/7 |
| 9 | 13/21 | 4/21 | 4/21 |

The program also checked, for every order with at most $9$ keys, that no insertion makes more than one rotation, and that the tree is balanced after each step. For $N=4$ the tree of the first three keys is the complete tree of three nodes, because it is the only balanced tree with three nodes. All its factors are $0$, so $S$ is the root and rule 1 applies, with no rotation.

**Table (the shapes are not equally likely).** For $N=5$ there are $6$ balanced trees but the orders do not give each of them $120/6=20$ times. For $N=6$ there are $4$ balanced trees. The shapes and the number of the $N!$ orders that give them are as follows.

| $N$ | tree | orders |
|---|---|---|
| 5 | `2(1,4(3,5))` | 36 |
| 5 | `4(2(1,3),5)` | 36 |
| 5 | `3(1(.,2),4(.,5))` | 12 |
| 5 | `3(1(.,2),5(4,.))` | 12 |
| 5 | `3(2(1,.),4(.,5))` | 12 |
| 5 | `3(2(1,.),5(4,.))` | 12 |
| 6 | `3(2(1,.),5(4,6))` | 216 |
| 6 | `4(2(1,3),5(.,6))` | 216 |
| 6 | `3(1(.,2),5(4,6))` | 144 |
| 6 | `4(2(1,3),6(5,.))` | 144 |

The orders that give the two most common trees for $N=6$ include the sorted order $1,\ldots,6$, which gives `4(2(1,3),5(.,6))`. The sums are $120$ and $720$.

**Table (the mean cost of a successful search).** Let $I$ be the internal path length of the tree, the sum of the levels of the nodes. A successful search for a key at level $l$ makes $l+1$ comparisons, so the mean over the keys is $1+I/N$. The table shows the mean of this number over all $N!$ orders, for the balanced tree, for the plain tree of Section 6.2.2, and the least possible value, which is reached by the complete tree.

| $N$ | balanced | plain | least |
|---|---|---|---|
| 2 | 1.5000 | 1.5000 | 1.5000 |
| 3 | 1.6667 | 1.8889 | 1.6667 |
| 4 | 2.0000 | 2.2083 | 2.0000 |
| 5 | 2.2000 | 2.4800 | 2.2000 |
| 6 | 2.3333 | 2.7167 | 2.3333 |
| 7 | 2.5102 | 2.9265 | 2.4286 |
| 8 | 2.6696 | 3.1152 | 2.6250 |
| 9 | 2.8042 | 3.2866 | 2.7778 |

For $N\le6$ the mean equals the least value. Every tree has at least the least value, so every tree reached then has the least path length. The balanced tree gives up very little, and its worst case is bounded.

### The exercises

The table of all $33$ exercises of Section 6.2.3 is in the fifth file. Exercises 6.2.3-1, 6.2.3-2, 6.2.3-5, 6.2.3-11, 6.2.3-12 and 6.2.3-19 concern the rotations and the insertion.

### Lean

Mathlib has no balanced tree of this kind. A search of the Mathlib sources for the name AVL found no file. The rotations, the insertion and the theorem are not stated in Lean yet.

### Notes and history

The rotations and the repair after an insertion are due to Adelson-Velsky and Landis. The description with the node $S$ and its parent $T$ avoids a stack. The tables of this part come from the exhaustive program, and the notes of Section 6.2.3 of TAOCP give the results of empirical tests for large trees and the model of C. C. Foster for them.
