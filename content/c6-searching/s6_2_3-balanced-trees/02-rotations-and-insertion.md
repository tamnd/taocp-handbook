---
title: Rotations and insertion
follows: "6.2.3"
nodes: ["6.2.3-def-rotation", "6.2.3-def-double-rotation", "6.2.3-lem-rotation-order", "6.2.3-thm-rotation", "6.2.3-alg-repair", "Algorithm 6.2.3A", "6.2.3-ex-insert-run", "Program 6.2.3A"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Rotations and insertion

### Overview

Insert a new key into a balanced tree where its search ends, as in Section 6.2.2, and the tree may stop being balanced. The surprise is how little can go wrong: the balance needs repair at one node only, and a single or a double rotation at that node repairs it, changing at most three links and leaving the order of the keys alone. This part defines the rotations, proves that one rotation always suffices after an insertion, turns the proof into an algorithm and a MIX program, runs the algorithm by hand on eleven keys, and tabulates what happens over all orders of insertion.

### The ideas

A rotation lifts a child above its parent. It takes a node $A$ and its child $B$, makes $B$ the parent of $A$, and hands one subtree of $B$ over to $A$. The symmetric order of the keys survives, because the subtree that moves lies between the keys of $B$ and $A$.

Only one node can go wrong. A new node adds a level to the nodes above it, but a node whose factor was $0$ merely changes its factor to $\pm1$ and keeps the balance. So the trouble can start only at the lowest node on the path whose factor was already nonzero, call it $S$: either the new level levels it out, or it breaks. If it breaks and is repaired by a rotation, the subtree of $S$ gets back the height it had before the insertion, so the nodes above $S$ never notice.

The fault has two shapes. The new node went into the high subtree of $S$ on the outer side, and one rotation cures it; or it went in on the inner side, and the cure is a double rotation, which is two single rotations in a row.

Finally, a stack is not needed. The repair happens at $S$ and changes a link of the parent $T$ of $S$, so the algorithm remembers just $S$ and $T$ while it goes down.

### Definitions, results and proofs

In this part the direction $a$ is $-1$ for left and $+1$ for right. A node $P$ has a link $\text{link}(a,P)$, which is the left child when $a=-1$ and the right child when $a=+1$.

**Definition C6.6.2.3.8 (single rotation).** Let $A$ be a node and $B=\text{link}(a,A)$ its child on the side $a$. The single rotation of $A$ toward the side $a$ makes $B$ the root of the subtree, sets $\text{link}(a,A)\leftarrow\text{link}(-a,B)$, and sets $\text{link}(-a,B)\leftarrow A$.

Node: 6.2.3-def-rotation · Lean: not yet stated

Take `20(10,40(30,50))` with $A=20$ and $B=40$ on the side $a=+1$. The rotation makes $40$ the root, $20$ its left child, and the subtree $30$ the right child of $20$, giving `40(20(10,30),50)`. Rotating this tree back, with $A=40$ and $B=20$ on the side $a=-1$, returns `20(10,40(30,50))`, so the two rotations undo each other.

The inner fault needs a rotation of the child first, to turn it into an outer fault.

**Definition C6.6.2.3.9 (double rotation).** Let $A$ be a node, $B=\text{link}(a,A)$ and $P=\text{link}(-a,B)$. The double rotation of $A$ toward the side $a$ first does the single rotation of $B$ toward the side $-a$, which lifts $P$ above $B$, and then does the single rotation of $A$ toward the side $a$, which lifts $P$ above $A$.

Node: 6.2.3-def-double-rotation · Lean: not yet stated

Take `20(10,60(40(30,50),70))`, with $A=20$, $B=60$, $P=40$ and $a=+1$. The first rotation gives `20(10,40(30,60(50,70)))` and the second gives `40(20(10,30),60(50,70))`, with $P=40$ on top. The tree `60(20(10,40(30,50)),70)` with $A=60$, $B=20$, $P=40$ and $a=-1$ is the mirror image, and it ends in the same tree.

Rotations are useful only if they leave the tree a search tree.

**Lemma C6.6.2.3.10 (a rotation keeps the order).** A single or a double rotation of a binary search tree gives a binary search tree with the same keys, and the same symmetric order.

Node: 6.2.3-lem-rotation-order · Lean: `TAOCP.S6_2_3.balL_inorder`

*Proof.* The point is that a rotation only regroups three subtrees and two keys, and does not reorder them. Let $a=+1$ and write the subtree as `A(α,B(β,γ))`, where $\alpha,\beta,\gamma$ are subtrees. Its symmetric order is $\alpha,A,\beta,B,\gamma$. After the single rotation the subtree is `B(A(α,β),γ)`, with the symmetric order $\alpha,A,\beta,B,\gamma$. The case $a=-1$ is the mirror image. A double rotation is two single rotations. $\square$

In the first example of the double rotation the order $10,20,30,40,50,60,70$ is the same before and after, and for `20(10,40(30,50))` and `40(20(10,30),50)` the order is $10,20,30,40,50$ in both.

Now the main point: after an insertion the damage is confined to $S$, and one rotation mends it.

**Theorem C6.6.2.3.11 (one rotation is enough after an insertion).** Let a balanced tree have a new node $Q$ attached as the child of the node where the search ended. Let $S$ be the lowest node on the path from the root to $Q$ that had a nonzero balance factor before the insertion, or the root if there is none. Let $a$ be the side of $S$ on which the path goes. Then the tree is repaired by the following rules, and afterwards it is balanced.
1. If the factor of $S$ was $0$, set it to $a$. The height of the tree grows by $1$.
2. If the factor of $S$ was $-a$, set it to $0$. The height of the subtree of $S$ is unchanged.
3. If the factor of $S$ was $a$, do a single rotation of $S$ toward $a$ when the factor of $R=\text{link}(a,S)$ is now $a$, and a double rotation of $S$ toward $a$ when it is now $-a$. The height of the subtree of $S$ is the same as before the insertion.

Node: 6.2.3-thm-rotation · Lean: not yet stated

In all cases at most one rotation is made, and the balance factors of the nodes strictly between $S$ and $Q$ are set to the side of the path. Since the repair never changes the height of the subtree of $S$ in rules 2 and 3, the nodes above $S$ need no work. Deletion, treated in the next part, does not have this property.

In the hand run below, the key $10$ is inserted into `50[-](30(20,40),70)`. The node $50$ has the factor $-1$ and is $S$. The path goes left, so $a=-1$, and $\text{link}(a,S)=30$ has the new factor $-1$, which is rule 3 with a single rotation. Inserting $42$ into `30[+](20(10,25),50[-](40[+](.,45),70))` shows the other kind: $S=40$ has the factor $+1$ and the path goes right to $45$, then left to $42$, so $R=45$ has the new factor $-1=-a$ and the repair is a double rotation.

*Proof.* There are two things to prove: what the insertion does to the factors on the path, and what each rule does at $S$. The nodes strictly between $S$ and $Q$ had the factor $0$ before, by the choice of $S$. A node with the factor $0$ whose subtree on the path side gains one level gains one level too, and its factor becomes $\pm1$ on the path side. The new node $Q$ gains one level, from the empty tree of height $0$ to a node of height $1$. So by induction each node strictly between $S$ and $Q$, and $R$ if $R\ne Q$, gains one level and gets the factor of the side of the path. The same holds for $Q$ itself, which has the factor $0$.

Rules 1 and 2. If $S$ had the factor $0$, then $S$ is the root and no node on the path had a nonzero factor. The subtree of $S$ on the side $a$ gained one level, so $S$ gains one level and its factor is $a$. All the other nodes on the path are the nodes strictly below $S$, which are balanced as shown. If $S$ had the factor $-a$, the side $-a$ was higher by one, so the gain of the side $a$ makes the two sides equal, and $S$ keeps its height and gets the factor $0$. The nodes above $S$ keep their heights and their factors.

Rule 3. Let $a=+1$; the case $a=-1$ is the mirror image. Before the insertion the left subtree $\alpha$ of $S$ had the height $h$ and the right subtree had the height $h+1$. This right subtree was not empty, so $R\ne Q$, and $R$ had the factor $0$ before. After the insertion the right subtree has the height $h+2$ and $R$ has the factor $+1$ or $-1$. The height of $S$ was $h+2$ before.

Case $+1$. The node $R=B$ has the left subtree $\beta$ of height $h$ and the right subtree $\gamma$ of height $h+1$. The single rotation gives `B(A(α,β),γ)` with $A=S$. The node $A$ has the subtrees of heights $h,h$, so its factor is $0$ and its height is $h+1$. The node $B$ has the subtrees of heights $h+1,h+1$, so its factor is $0$ and its height is $h+2$.

Case $-1$. The node $R=B$ has the left subtree with the root $P$ of height $h+1$ and the right subtree $\delta$ of height $h$. Let $P$ have the subtrees $\beta$ and $\gamma$. The node $P$ is on the path. If $P=Q$, then $h+1=1$, so $h=0$ and $\beta,\gamma$ are empty, with the heights $(0,0)=(h,h)$. If $P\ne Q$, then $P$ has the factor $\pm1$ after the insertion. So the heights of $(\beta,\gamma)$ are $(h,h)$ when $P=Q$, $(h-1,h)$ for the factor $+1$, and $(h,h-1)$ for the factor $-1$. The double rotation gives `P(A(α,β),B(γ,δ))`. The node $A$ has the subtrees $\alpha$ of height $h$ and $\beta$ of height $h$ or $h-1$, so its height is $h+1$ and its factor is $0$ or $-1$. The node $B$ has $\gamma$ of height $h$ or $h-1$ and $\delta$ of height $h$, so its height is $h+1$ and its factor is $0$ or $+1$. The node $P$ has two subtrees of height $h+1$. So the factors $(A,B)$ are $(-1,0)$, $(0,0)$ or $(0,+1)$ for the old factor of $P$ equal to $+1$, $0$, $-1$, and the new factor of $P$ is $0$.

In both cases the subtree has the height $h+2$ after the repair, as it had before the insertion, so the nodes above $S$ are unchanged. $\square$

The double rotation is the only place where the new factors depend on a case, so they are worth tabulating.

**Table (the new factors after a double rotation).** With the direction $a$ and the factor of $P$ before the rotation, the factors of $A$ and $B$ after it are as follows, and $P$ gets $0$.

| factor of $P$ | new factor of $A$ | new factor of $B$ |
|---|---|---|
| $a$ | $-a$ | $0$ |
| $0$ | $0$ | $0$ |
| $-a$ | $0$ | $a$ |

For $a=+1$ the tree `1[+](.,3[-](2,.))` has $P=2$ with the factor $0$, and the double rotation gives `2(1,3)`: the middle row. The tree `2[+](1,5[-](3[+](.,4),6))` has $A=2$, $B=5$ and $P=3$ with the factor $+1=a$, and the rotation gives `3(2[-](1,.),5(4,6))`, where $A=2$ has the factor $-1=-a$: the first row. The tree `2[+](1,5[-](4[-](3,.),6))` has $P=4$ with the factor $-1=-a$, and the result is `4(2(1,3),5[+](.,6))`, where $B=5$ has the factor $+1=a$: the last row.

### Algorithms and programs

In the bracket form of this part, a node with a nonzero factor carries `[-]` or `[+]` after its key, and a factor $0$ is not written.

The repair is the same code for a single and for a double rotation, so it is written once, as a function of the heavy side.

**Algorithm C6.6.2.3.12 (rotate the heavy side).** Input: a node $A$ with the factor $h\in\{-1,+1\}$ whose subtree on the side $h$ is two levels higher than the other side, and the child $B=\text{link}(h,A)$. Output: the new root of the subtree, with the factors of $A$, $B$ and $P$ set.

Node: 6.2.3-alg-repair · Lean: `TAOCP.S6_2_3.BTree.balL`

If the child leans the same way, one rotation lifts it. If it leans the other way, the grandchild $P$ is lifted by two rotations. A child with the factor $0$ cannot occur after an insertion, but it can after a deletion, so the algorithm handles it as well.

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

The symmetric order of the subtree does not change, by the lemma, and when the call is made with the heights of the theorem above, the subtree is balanced afterwards and the factors are correct. The case of a child with the factor $0$ needs a separate look. Let the shrunk side of $A$ have the height $m$. The child $B$ has the height $m+2$, and its two subtrees have the height $m+1$ each. After the single rotation, $A$ has the subtrees of heights $m$ and $m+1$, so its height is $m+2$ and its factor is $h$. The node $B$ has $A$ on the side $-h$ with the height $m+2$ and its old outer subtree of height $m+1$ on the side $h$, so its factor is $-h$ and its height is $m+3$, which is the height of $A$ before. These are the factors $(h,-h)$ of the code. The call makes at most $4$ link assignments and $3$ factor assignments, whatever the size of the tree.

With the repair in hand, the insertion itself is a descent that remembers where to repair.

**Algorithm C6.6.2.3.13 (search and insertion in a balanced tree).** Input: a nonempty balanced tree with a header node $H$ whose right link is the root, and a key $K$. Output: the node of $K$ if it was in the tree, otherwise the tree with a new node for $K$, balanced. The header holds the height of the tree in a field $H.height$.

Node: Algorithm 6.2.3A · Lean: `TAOCP.S6_2_3.BTree.ins`

The search goes down the tree and remembers $S$, the last node seen with a nonzero factor, and its parent $T$. When the new node is linked, the factors from $S$ downwards are set to the side of the path, and then the three rules of the theorem apply at $S$.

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

At the start of each pass of the first loop, $S$ is the lowest node on the path from the root to $P$ whose factor is nonzero, or the root if there is none, and $T$ is the parent of $S$, or $H$. The loop that sets the factors changes only nodes whose factor was $0$ before, because they lie strictly below $S$. The first loop follows one path and ends at a missing link or at $K$, the second loop follows the same path from the child of $S$ to $Q$, and the theorem above shows that the three rules leave a balanced tree.

The next run shows each of the rules at work.

**Example C6.6.2.3.14 (a run of eleven insertions, added by C6).** Insert the keys $50,30,70,20,40,10,25,45,42,47,60$ in this order into the empty tree with the algorithm above.

Node: 6.2.3-ex-insert-run · Lean: not yet stated

The first key makes the root. The table shows, for each later key, the nodes $S$ and $T$ ($H$ for the header), the rule used, and the tree after the insertion.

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

Four steps repay a closer look. Insert $40$ into `50[-](30[-](20,.),70)`. The search starts with $S=50$. At $P=50$ it goes left to $30$, whose factor is $-1$, so $T=50$ and $S=30$. At $P=30$ it goes right and finds a missing link. Since $a_S=+1=-b(S)$, rule 2 sets the factor of $30$ to $0$, and the damage is absorbed with no rotation.

Insert $10$ into `50[-](30(20,40),70)`. The nodes $30$ and $20$ have the factor $0$, so $S=50$ stays. The new node is on the left of $20$, and the loop sets the factors of $30$ and $20$ to $-1$. Now $b(S)=-1=a_S$ and $R=30$ has the factor $-1=a_S$, so a single rotation lifts $30$.

Insert $42$ into `30[+](20(10,25),50[-](40[+](.,45),70))`. The path is $30,50,40,45$ and then the left link of $45$. The last nodes with a nonzero factor are $40$ and its parent $50$, so $S=40$ and $T=50$. The new node is the left child of $45$, so $R=45$ gets the factor $-1=-a_S$ and a double rotation is made with $P=42$, the new node. The factor of $P$ is $0$, so both $40$ and $45$ get $0$.

Insert $60$ into `30[+](20(10,25),45(42[-](40,.),50(47,70)))`. The factors of $45$, $50$ and $70$ are all $0$ at the start, so $S=30$ with the factor $+1$. The loop sets $45$ to $+1$, $50$ to $+1$ and $70$ to $-1$. Since $R=45$ has the factor $+1=a_S$, a single rotation of $30$ is made, and $45$ becomes the root. The tree has $11$ nodes and the height $4$, and the four rotations of the run are one for each of the keys $10$, $42$, $47$ and $60$.

The cost follows the height. The first loop makes one comparison per level, so at most $h<1.4405\lg(N+2)-0.3277$ comparisons by the height theorem. The second loop sets at most $h-1$ factors, and the repair makes at most one call of the rotation, which has constant cost. So the worst case is $O(\log N)$ for $N$ nodes, and the space is one node per key, with two bits for the factor and no stack.

**Program C6.6.2.3.15 (search and insertion in a balanced tree, TAOCP Program 6.2.3A).** A MIX program for the algorithm above, written for this handbook. Input: the key $K$ in the word `K`, and a nonempty tree. Output: a jump to `FOUND` with $\mathrm{rI1}$ set to the node of $K$, or the tree with a new node for $K$, balanced, and a stop at `EXIT`.

Node: Program 6.2.3A · Lean: not yet stated

A node at the address $P$ takes four full words. The word $P-1$ holds the left link, $P$ the key, $P+1$ the right link and $P+2$ the factor, which is $-1$, $0$ or $+1$. A null link is $0$. So the link on the side $a$ is the word $P+a$, and one index register reaches both links. The header `HEAD` is used like a node: the word `HEAD+1` holds the address of the root, so the root is the right link of the header. The word `HEIGHT` holds the height of the tree. The word `AVAIL` holds the address of the first free node, and the free nodes are chained through their words $P-1$. The words `QQ` and `AA` are temporary. The registers hold $\mathrm{rA}=K$, $\mathrm{rI1}=P$, $\mathrm{rI2}=Q$ and later $R$, $\mathrm{rI3}=S$, $\mathrm{rI4}=T$, $\mathrm{rI5}=a$, and $\mathrm{rI6}$ is a scratch register. The times are $2u$ for loads, stores and compares, and $1u$ for `ENT`, `ENN`, `INC`, `DEC` and the jumps.

```text
START   LDA   K         1      rA <- K
        ENT4  HEAD      1      T <- HEAD
        LD3   HEAD+1    1      S <- root
        ENT1  0,3       1      P <- S
LOOP    CMPA  0,1       C      compare K with KEY(P)
        JE    FOUND     C      found: rI1 = P
        JL    GOL       C
        LD2   1,1       C2     Q <- RLINK(P)
        J2Z   INSR      C2
TESTB   LDX   2,2       C-1    B(Q) = 0?
        JXZ   DOWN      C-1
        ENT4  0,1       D      T <- P
        ENT3  0,2       D      S <- Q
DOWN    ENT1  0,2       C-1    P <- Q
        JMP   LOOP      C-1
GOL     LD2   -1,1      C1     Q <- LLINK(P)
        J2NZ  TESTB     C1
        LD2   AVAIL     A      new node Q, left side
        J2Z   OVERFLOW  A
        LDX   -1,2      A
        STX   AVAIL     A      unlink Q from the free chain
        ST2   -1,1      A      LLINK(P) <- Q
        JMP   SETQ      A
INSR    LD2   AVAIL     1-A    new node Q, right side
        J2Z   OVERFLOW  1-A
        LDX   -1,2      1-A
        STX   AVAIL     1-A
        ST2   1,1       1-A    RLINK(P) <- Q
SETQ    STA   0,2       1      KEY(Q) <- K
        STZ   -1,2      1      LLINK(Q) <- 0
        STZ   1,2       1      RLINK(Q) <- 0
        STZ   2,2       1      B(Q) <- 0
        ST2   QQ        1      QQ <- Q
        ENT5  -1        1      a <- -1
        CMPA  0,3       1      compare K with KEY(S)
        JL    1F        1
        ENT5  1         1-L    a <- +1
1H      ENT6  0,3       1
        INC6  0,5       1
        LD1   0,6       1      P <- link(a,S)
        ENT2  0,1       1      R <- P
ADJ     CMP1  QQ        F+1    P = Q?
        JE    DONE      F+1
        CMPA  0,1       F
        JL    2F        F
        ENTX  1         F2
        STX   2,1       F2     B(P) <- +1
        LD1   1,1       F2     P <- RLINK(P)
        JMP   ADJ       F2
2H      ENTX  -1        F1
        STX   2,1       F1     B(P) <- -1
        LD1   -1,1      F1     P <- LLINK(P)
        JMP   ADJ       F1
DONE    ST5   AA        1      AA <- a
        LDX   2,3       1      rX <- B(S)
        JXZ   GROW      1      rule 1
        CMPX  AA        1-G
        JE    ROT       1-G    rule 3
        STZ   2,3       Z      rule 2: B(S) <- 0
        JMP   EXIT      Z
GROW    ST5   2,3       G      B(S) <- a
        LDX   HEIGHT    G
        INCX  1         G
        STX   HEIGHT    G      height grows
        JMP   EXIT      G
ROT     LDX   2,2       R      rX <- B(R)
        CMPX  AA        R
        JNE   DOUBLE    R
        ENT6  0,2       R1
        DEC6  0,5       R1
        LDX   0,6       R1     rX <- link(-a,R)
        ENT1  0,3       R1
        INC1  0,5       R1
        STX   0,1       R1     link(a,S) <- rX
        ST3   0,6       R1     link(-a,R) <- S
        STZ   2,3       R1     B(S) <- 0
        STZ   2,2       R1     B(R) <- 0
        ENT1  0,2       R1     new root R
        JMP   FIXT      R1
DOUBLE  ENT6  0,2       R2
        DEC6  0,5       R2
        LD1   0,6       R2     P <- link(-a,R)
        ENT6  0,1       R2
        INC6  0,5       R2
        LDX   0,6       R2     rX <- link(a,P)
        ST2   0,6       R2     link(a,P) <- R
        ENT6  0,2       R2
        DEC6  0,5       R2
        STX   0,6       R2     link(-a,R) <- rX
        ENT6  0,1       R2
        DEC6  0,5       R2
        LDX   0,6       R2     rX <- link(-a,P)
        ST3   0,6       R2     link(-a,P) <- S
        ENT6  0,3       R2
        INC6  0,5       R2
        STX   0,6       R2     link(a,S) <- rX
        STZ   2,3       R2     B(S) <- 0
        STZ   2,2       R2     B(R) <- 0
        LDX   2,1       R2     rX <- B(P)
        JXZ   3F        R2
        CMPX  AA        R2-E0
        JNE   4F        R2-E0
        ENNX  0,5       E1
        STX   2,3       E1     B(S) <- -a
        JMP   3F        E1
4H      ST5   2,2       E2     B(R) <- a
3H      STZ   2,1       R2     B(P) <- 0
FIXT    CMP3  1,4       R      is S = RLINK(T)?
        JE    5F        R
        ST1   -1,4      R-U    LLINK(T) <- new root
        JMP   EXIT      R-U
5H      ST1   1,4       U      RLINK(T) <- new root
EXIT    ...             1
```

The counts in the right column are those of an insertion. Here $C=C_1+C_2$ is the number of key comparisons of the search, with $C_1$ turns to the left and $C_2$ turns to the right. $D$ is the number of times $S$ moves down. $A=1$ if $Q$ is a left child. $L=1$ if $K$ is smaller than the key of $S$. $F=F_1+F_2$ is the number of nodes strictly between $S$ and $Q$, by the side of their turns. $G$, $Z$ and $R=R_1+R_2$ are $1$ for rule 1, rule 2 and rule 3 of the theorem, with $R_1$ for a single and $R_2$ for a double rotation. $E_0$, $E_1$, $E_2$ are $1$ when the old factor of $P$ in a double rotation is $0$, $a$ or $-a$. $U=1$ when a rotation is made and $S$ is the right child of $T$.

The program follows the algorithm in order. The lines up to `DOWN` are the first loop, with $T$, $S$ and $P$ in $\mathrm{rI4}$, $\mathrm{rI3}$ and $\mathrm{rI1}$. The lines from `ADJ` to `DONE` are the loop that sets the factors, and the lines from `DONE` to `GROW` are rules 1 and 2. The single and the double rotation follow the function `rotate_heavy` for the cases $B(R)=a$ and $B(R)=-a$, and `FIXT` puts the new root of the subtree on the correct link of $T$.

To see the counts at work, take the tree `20[+](.,30)` with the height $2$ and $K=40$. The search compares with $20$ and $30$ and goes right twice, so $C=C_2=2$, $C_1=0$ and $D=0$, since $30$ has the factor $0$. The new node is a right child, so $A=0$, and $L=0$. The node $30$ is between $S=20$ and $Q$, so $F=F_2=1$. The factor of $30$ becomes $+1=a$, so a single rotation is made, and $U=1$ because $S$ is the root, the right link of the header. The result is `30(20,40)`, and the formula below gives $12\cdot2+12\cdot1+41+27-1=103$ units.

Summing the times by the counts gives
$$12C+2D+12F+A-L+41$$
units, plus $5$ for rule 1, plus $3$ for rule 2, plus $27-U$ for a single rotation, and plus $44-U$, $51-U$ or $49-U$ for a double rotation with the old factor of $P$ equal to $0$, $a$ or $-a$. Since $C\le h$ and $F\le C-1$, the time is at most about $24h$ plus a constant, which is $O(\log N)$ by the height theorem.

How often does an insertion actually rotate? Insert the keys $1,\ldots,N$ in one of the $N!$ orders, all orders equally likely. The table gives the share of the orders for which the last key needs no rotation, a single rotation, or a double rotation, counted over all $N!$ orders with the algorithm above.

**Table (what the $N$th insertion does).**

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

In every row single and double rotations are equally frequent, and for most $N$ most insertions make no rotation at all. No insertion for at most $9$ keys makes more than one rotation, and the tree is balanced after each step. For $N=4$ the tree of the first three keys is the complete tree of three nodes, because it is the only balanced tree with three nodes. All its factors are $0$, so $S$ is the root and rule 1 applies, with no rotation.

A second effect is that the balanced trees are not equally likely. For $N=5$ there are $6$ balanced trees but the orders do not give each of them $120/6=20$ times, and for $N=6$ there are $4$ balanced trees. The shapes and the number of the $N!$ orders that give them are as follows.

**Table (the shapes are not equally likely).**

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

Does the balancing pay for itself in the mean cost of a search? Let $I$ be the internal path length of the tree, the sum of the levels of the nodes. A successful search for a key at level $l$ makes $l+1$ comparisons, so the mean over the keys is $1+I/N$. The table shows the mean of this number over all $N!$ orders, for the balanced tree, for the plain tree of Section 6.2.2, and the least possible value, which is reached by the complete tree.

**Table (the mean cost of a successful search).**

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

For $N\le6$ the mean equals the least value, and since every tree has at least the least value, every tree reached then has the least path length. For larger $N$ the balanced tree gives up little against the least value, it beats the plain tree for every $N\ge3$, and its worst case is bounded.

### The exercises

The table of all $33$ exercises of Section 6.2.3 is in the fifth file. Exercises 6.2.3-1, 6.2.3-2, 6.2.3-5, 6.2.3-11, 6.2.3-12 and 6.2.3-19 concern the rotations and the insertion, and are the ones to do after this part.

### Lean

The Lean file states Algorithm A as a pure function on trees that carry heights, not balance factors. It proves that the rotations keep the symmetric order and the balance, that insertion keeps the tree balanced and raises its height by at most one, and that the symmetric order stays sorted and gains exactly the new key. What it does not state is what this part adds to those facts: the counts of rotations, the rule for when the height grows, the separate definitions of the rotations, the example run and the MIX program. So the Lean proof covers the correctness of the insertion in outline, and the reader has to take the cost analysis from the text.

### Notes and history

The rotations and the repair after an insertion are due to G. M. Adelson-Velsky and E. M. Landis (1962). The description with the node $S$ and its parent $T$ avoids a stack. The tables of this part count all $N!$ orders, so a short program that builds the trees in every order reproduces them. The text of Section 6.2.3 of TAOCP adds three things. It reports tests with random keys for trees of $100$ to $2000$ nodes. It describes a rough model of C. C. Foster (1965), which treats the factors of the nodes as independent and finds that a node of a large tree has the factor $0$ with a chance near $0.649$. And it notes that for small trees, with at most $15$ keys, the single and the double rotations are equally frequent.
