---
title: Deletion from a balanced tree
follows: "6.2.3"
nodes: ["6.2.3-thm-delete", "6.2.3-note-deletion"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Deletion from a balanced tree

### Overview

Insertion into a balanced tree is gentle: one rotation at most, and the nodes above it never learn what happened. Deletion is less kind. Remove a node as in Section 6.2.2, and a subtree may lose a level; the parent may then break, its repair may leave its own subtree a level lower than before, and the damage travels up the path. So a deletion can need a rotation at every level. This part states the walk up the path as a theorem and proves it, gives the algorithm, runs it by hand on a Fibonacci tree, and counts the rotations exactly for small trees.

### The ideas

The removal itself is easy. If the node to delete has two children, its key is replaced by the key of its successor, the smallest key of the right subtree, and the node of the successor, which has no left child, is removed instead. So only a node with at most one child is ever cut out.

After the cut, one subtree of the parent is a level lower than before. The walk up the path carries one message: the side $a$ of this node lost one level. What a node does with the message depends on its factor. If the side $a$ was the higher one, the node is now balanced but has lost a level itself, so the message passes to its parent. If the node was balanced, it now leans away from $a$, its height is unchanged, and the walk stops. If the side $-a$ was the higher one, the node is broken, and a rotation repairs it.

The last case is where deletion differs from insertion. After an insertion the rotation restores the old height of the subtree. After a deletion the rotation may leave the subtree one level lower than it was, and then the message goes up, so a second rotation may be needed at the parent.

### Definitions, results and proofs

**Theorem C6.6.2.3.16 (deletion in a balanced tree).** Let a balanced tree be given, and let the key $K$ be in it. Remove the node $P$ of $K$ if it has at most one child. Otherwise copy the key of the successor $M$ into $P$ and remove the node $M$, which has no left child. Let the removed node be linked above to the node $X$ on the side $c$. Then the following walk, from $X$ up to the header, gives a balanced tree with the keys of the old tree except $K$. At each node $A$ the walk knows the side $a$ of $A$ that lost one level.
1. If the factor of $A$ is $a$, set it to $0$. The node $A$ lost one level; go to the parent.
2. If the factor of $A$ is $0$, set it to $-a$. The height of $A$ is unchanged; stop.
3. If the factor of $A$ is $-a$, do the rotation of the algorithm below with $h=-a$. Let $B$ be the child of $A$ on the side $-a$. If the factor of $B$ was $0$ the height of the subtree is unchanged and the walk stops. Otherwise the subtree lost one level; go to the parent.

Node: 6.2.3-thm-delete · Lean: not yet stated

When the walk goes past the root, the whole tree has lost one level. At most $h$ nodes are visited, where $h$ is the height of the tree. So the repair is local to one path, and the height of the tree changes by at most $1$. The child $B$ with the factor $0$ is the case that cannot occur in an insertion.

Delete $12$ from `11[-](10[-](9,.),12)`, a subtree with $4$ nodes. The node $11$ has the factor $-1$ and the side $+1$ lost its only node, so $-a=-1$ and a rotation is made. The child $10$ has the factor $-1=h$, so a single rotation gives `10(9,11)`, and the subtree falls from height $3$ to height $2$. Now delete $1$ from `2[+](1,4(3,5))`. The node $2$ has the factor $+1=-a$ for $a=-1$, but the child $4$ has the factor $0$, so a single rotation gives `4[-](2[+](.,3),5)`. The height is $3$, as before, and the walk stops: this is the new case.

*Proof.* The walk is an induction up the path, and the induction hypothesis says that the subtree on the side $a$ of the current node is balanced and one level lower than before. It is enough to check the three cases and the start. First, the node removed has at most one child. If this child exists, it is a leaf, because a node with one nonempty subtree, in a balanced tree, has a subtree of height $1$ on that side and an empty subtree of height $0$ on the other. So the link of $X$ on the side $c$ goes from a subtree of height $1$ or $2$ to a subtree of height $0$ or $1$. In both cases the subtree lost exactly one level.

Now assume at some node $A$ that the subtree on the side $a$ lost one level, that all nodes below are balanced, and that the factors below are correct. Three cases follow.

Case 1: the factor of $A$ was $a$. Let the old height of the side $a$ be $x$. The factor $a$ means that the old height of the side $-a$ was $x-1$. After the loss the side $a$ has the height $x-1$, equal to the other side. So $A$ is balanced, with the factor $0$, and its height is $x$ instead of $x+1$. It lost one level.

Case 2: the factor of $A$ was $0$. Both sides had the height $x$. Now the side $a$ has $x-1$ and the side $-a$ has $x$. The factor is $-a$, and the height of $A$ is still $x+1$. Nothing above changes.

Case 3: the factor of $A$ was $-a$. The old height of the side $a$ was $x$ and of the side $-a$ was $x+1$. So now the side $-a$ is two levels higher than the side $a$. Put $m=x-1$. The child $B$ has the height $m+2$, and the shrunk side has the height $m$. The height of $A$ was $m+3$ before the deletion. Let $h=-a$. The rotation of the algorithm acts as follows, by the three cases for the factor of $B$.

- Factor of $B$ equal to $h$: the outer subtree of $B$ has the height $m+1$ and the inner subtree $m$. The single rotation gives $A$ with two subtrees of height $m$ and a height $m+1$, and $B$ with two subtrees of height $m+1$ and a height $m+2$. Both are balanced with the factor $0$. The subtree lost one level.
- Factor of $B$ equal to $0$: both subtrees of $B$ have the height $m+1$. The single rotation gives $A$ with the subtrees of heights $m+1$ and $m$ and the factor $h$, and $B$ with the subtrees of heights $m+2$ and $m+1$ and the factor $-h$. Its height is $m+3$, as before. The walk stops.
- Factor of $B$ equal to $-h$: the inner child $P$ of $B$ has the height $m+1$ and the outer subtree of $B$ has the height $m$. The heights of the two subtrees of $P$ are $(m,m)$, $(m,m-1)$ or $(m-1,m)$. The double rotation gives $A$ and $B$ each of height $m+1$, with the factors of the table of the last part, and $P$ of height $m+2$ with the factor $0$. The subtree lost one level.

Induction up the path proves the claim. The nodes off the path do not change. The number of visited nodes is at most the length of the path, which is at most $h$. If the walk reaches the header, every node of the path lost one level, so the tree lost one. $\square$

The three cases split into five rows once the factor of the child is taken into account.

**Table (the cases of the walk).**

| factor of $A$ | meaning | action | continue? |
|---|---|---|---|
| $a$ | the shrunk side was higher | factor $\leftarrow0$ | yes, $A$ lost a level |
| $0$ | the sides were equal | factor $\leftarrow-a$ | no |
| $-a$, child factor $-a$ | broken, outer case | single rotation | yes |
| $-a$, child factor $0$ | broken, new case | single rotation | no |
| $-a$, child factor $a$ | broken, inner case | double rotation | yes |

The first example above is the row with the factor $-a$ and the child factor $-a$, and the second is the row with the child factor $0$. For the inner case, delete $1$ from `2[+](1,4[-](3,.))`. The node $2$ has the factor $+1$ with the shrunk side $-1$, and the child $4$ has the factor $-1$, so the double rotation with $P=3$ gives `3(2,4)`, and the height goes from $3$ to $2$.

### Algorithms and programs

The algorithm follows the theorem: go down, remember the path, cut, and walk back.

**Algorithm C6.6.2.3.17 (deletion from a balanced tree).** Input: a nonempty balanced tree with a header $H$ whose right link is the root, and a key $K$. Output: the tree without $K$, balanced, or "not found". The stack $path$ holds pairs $(\text{node},\text{side})$.

Node: 6.2.3-note-deletion · Lean: not yet stated

Go down to the node of $K$ and keep the path in a stack. Remove the node, and then pop the stack one node at a time, applying the three cases of the theorem. Unlike the insertion, the walk needs the whole path, because the repair may reach the root.

```text
function avl_delete(H, K):
    path <- [(H, +1)];  P <- H.right
    loop:
        if P = nil: return "not found"
        if K = P.key: break
        a <- (-1 if K < P.key else +1)
        push (P, a) on path;  P <- link(a, P)
    if P.left != nil and P.right != nil:           # two children
        push (P, +1) on path;  M <- P.right
        while M.left != nil: push (M, -1) on path;  M <- M.left
        P.key <- M.key;  P <- M
    (X, c) <- top of path
    link(c, X) <- (P.left if P.left != nil else P.right)
    free P
    while path is not empty:
        (A, a) <- pop path                         # side a of A lost one level
        if A = H: H.height <- H.height - 1;  break
        if A.b = a:  A.b <- 0;  continue
        if A.b = 0:  A.b <- -a;  break
        # A.b = -a
        bchild <- link(-a, A).b
        new <- rotate_heavy(A, -a)
        (X, c) <- top of path
        link(c, X) <- new
        if bchild = 0: break
    return "deleted"
```

At the top of each pass of the last loop, the subtree that hangs on the side $a$ of $A$ is balanced, has correct factors, and is one level lower than before the deletion, and all the nodes off the path are unchanged.

For a hand run, take the Fibonacci tree $T_5$ with the keys $1,\ldots,12$:

`8[-](5[-](3[-](2[-](1,.),4),7[-](6,.)),11[-](10[-](9,.),12))`.

Delete $12$. The path is $(H,+1),(8,+1),(11,+1)$, and $12$ is a leaf, so the right link of $11$ becomes empty. Now the walk pops $(11,+1)$. The factor of $11$ is $-1=-a$, so it is broken. Its child $10$ has the factor $-1$, so the single rotation makes `10(9,11)` and puts it on the right of $8$. The child factor was not $0$, so the walk goes on and pops $(8,+1)$. The factor of $8$ is $-1=-a$, and its child $5$ has the factor $-1$, so the single rotation makes $5$ the root, with the right child $8$ and its subtrees `7[-](6,.)` and `10(9,11)`. The walk pops the header and the height goes from $5$ to $4$. The result is

`5(3[-](2[-](1,.),4),8(7[-](6,.),10(9,11)))`.

Two rotations were made, one at each level of the path, which is what the Fibonacci tree is built to provoke.

The descent makes at most $h$ comparisons, the successor search at most $h$ more steps, and the walk visits at most $h$ nodes with a rotation of constant cost each, so the cost is $O(h)=O(\log N)$ in the worst case. How many rotations does a deletion make in practice? For each $N$ from $2$ to $8$, build the tree by the insertion algorithm for each of the $N!$ orders of the keys $1,\ldots,N$, then delete each of the $N$ keys, and count all $N\cdot N!$ pairs. The deletion is the one above, with the successor of a node of two children, and the mean is the total number of rotations divided by the number of pairs.

**Table (the number of rotations in one deletion).**

| $N$ | pairs | total rotations | mean rotations |
|---|---|---|---|
| 2 | 4 | 0 | 0 |
| 3 | 18 | 0 | 0 |
| 4 | 96 | 36 | 3/8 = 0.3750 |
| 5 | 600 | 108 | 9/50 = 0.1800 |
| 6 | 4320 | 0 | 0 |
| 7 | 35280 | 12240 | 17/49 = 0.3469 |
| 8 | 322560 | 96480 | 67/224 = 0.2991 |

The means are small and irregular: for $N=2$, $3$ and $6$ no deletion ever rotates, and for $N=4$ the mean is $0.375$. In the worst case the picture changes. The Fibonacci tree is the thinnest balanced tree, so there is no slack: the hand run above showed a repair that shortens its subtree and passes the message up. For each key of $T_h$, run the deletion and count the rotations; the largest count over the keys is as follows.

**Table (the worst case, the Fibonacci tree).**

| $h$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|
| nodes | 4 | 7 | 12 | 20 | 33 | 54 | 88 | 143 | 232 |
| most rotations | 1 | 1 | 2 | 2 | 3 | 3 | 4 | 4 | 5 |

The largest count is $\lfloor(h-1)/2\rfloor$ for $3\le h\le11$, so the number of rotations in one deletion grows with the height, while an insertion makes at most one.

### The exercises

The table of all exercises of Section 6.2.3 is in the fifth file. Those on deletion ask the reader to carry the walk of this part through trees such as $T_5$ above, which is the best way to see the rotations on many levels.

### Lean

Deletion from a balanced tree is not formalized. The Lean file for this section proves the insertion with its rotations, and a deletion would need the same rotations applied on the way up, together with the new case of a child with the factor $0$ and the fact that the height can fall.

### Notes and history

Section 6.2.3 of TAOCP sketches the deletion without a full algorithm, and credits the method of the path stack to C. C. Foster, "A Study of AVL Trees," a Goodyear Aerospace report of April 1965. The text points out that a deletion costs $O(\log N)$ steps, that it can need a rotation on many levels of the path, as the deletion of the largest key of a Fibonacci tree shows, and that tests found only about $0.21$ rotations per deletion on the average. The case of a child with the factor $0$ is the only new case in comparison with the insertion.
