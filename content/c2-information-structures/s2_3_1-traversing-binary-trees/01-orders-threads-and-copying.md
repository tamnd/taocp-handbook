---
title: Orders, threads and copying
follows: "2.3.1"
nodes: [2.3.1-def-orders, 2.3.1-(2), 2.3.1-def-succ, Algorithm 2.3.1T, Program 2.3.1T, 2.3.1-def-threads, Algorithm 2.3.1S, Program 2.3.1S, Algorithm 2.3.1I, 2.3.1-def-similar, Lemma 2.3.1P, Theorem 2.3.1A, Algorithm 2.3.1C]
sources: [Knu97]
reads_with: []
requires: [C2.2.1, C2.2.2.3, C2.3]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Orders, threads and copying

### Overview

To traverse a binary tree is to visit each node once, in an order that the program can follow with a small amount of memory. Section 2.3.1 of TAOCP defines three such orders, preorder, inorder and postorder, and then studies how to run them on a computer. Without links that point upward, a walk needs a stack of the nodes whose right subtrees wait. The threaded tree replaces the null links by links to the neighbors in inorder, and then the walk needs no stack. The section also gives the insertion of a node into a threaded tree, a test for two trees to have the same shape by their preorder, and the copy of a tree. This chapter uses the stack of Section 2.2.1, the linked nodes of Section 2.2.3 and the words of Section 2.3.

### The ideas

**One tree for the whole chapter.** The binary tree $B$ has ten nodes with the labels $a, c, f, h, k, m, p, r, t, w$. The root is $m$. The left subtree of $m$ has the root $f$, and the right subtree has the root $r$. The node $f$ has the left child $c$ and the right child $k$. The node $c$ has only a left child $a$. The node $k$ has only a left child $h$. The node $r$ has the left child $p$ and the right child $t$, and $t$ has only a right child $w$.

```text
                  m
               /     \
            f           r
          /   \        /  \
        c       k     p     t
       /       /              \
      a       h                w
```

The labels are in the order of the alphabet along the inorder walk. Section 6.2.2 of the book uses this to search a table, and here it only makes each order easy to read.

**Three orders from one rule.** Every order has the same recursion. The tree is empty, and there is nothing to visit, or the tree has a root and two subtrees. Preorder visits the root, then the left subtree, then the right subtree. Inorder visits the left subtree, the root, the right subtree. Postorder visits the left subtree, the right subtree, the root. The program of this chapter checked the three orders of $B$.

| Order | Nodes of $B$ in this order |
|---|---|
| preorder | m f c a k h r p t w |
| inorder | a c f h k m p r t w |
| postorder | a c h k f p w t r m |

In inorder each node comes after its left subtree and before its right subtree, so the inorder list shows the tree as the nodes would stand when projected onto a line. The mirror image of a tree reverses its inorder. The order that visits the root, then the right subtree, then the left subtree gives for $B$ the list $m\ r\ t\ w\ p\ f\ k\ h\ c\ a$, which is also the postorder read backward. The exercises of the section ask for this fact.

**Why a stack is needed.** A node has links to its children and no link to its parent. In inorder, after the left subtree of a node $u$ is done, the walk must come back to $u$. The only way to know $u$ is to remember it when the walk goes down. The nodes that wait are on the path from the root to the current node, so the memory that the walk needs is the height of the tree. A threaded tree keeps the way back in the links themselves.

**The memory form.** A node has the fields LLINK, RLINK and INFO. A null subtree has the link $\Lambda$, which is $0$ in the programs below. The tree $B$ in memory, with the nodes at addresses of our own choice, is this table.

| Node | Address | LLINK | RLINK |
|---|---|---|---|
| w | 16 | 0 | 0 |
| c | 24 | 88 | 0 |
| h | 32 | 0 | 0 |
| m | 40 | 72 | 80 |
| k | 56 | 32 | 0 |
| p | 60 | 0 | 0 |
| f | 72 | 24 | 56 |
| r | 80 | 60 | 100 |
| a | 88 | 0 | 0 |
| t | 100 | 0 | 16 |

The external pointer $T$ holds $40$. The tree has $10$ nodes and $20$ links, and only $9$ of the links are not null, since each node except the root has one parent. So the table has $11$ null links. This count is $n + 1$ for any tree with $n$ nodes, and it does not depend on the shape. The exercises of the section ask for it.

### Definitions, results and proofs

**Definition C2.2.3.1.1 (the three orders, TAOCP eqs. 2.3.1(3) to (5)).** Let $T$ be a binary tree. Its preorder, inorder and postorder are lists of its nodes. They are all empty when $T$ is empty. When $T$ has the root $u$, the left subtree $T_L$ and the right subtree $T_R$, the lists are: preorder $= u$, preorder of $T_L$, preorder of $T_R$; inorder $=$ inorder of $T_L$, $u$, inorder of $T_R$; postorder $=$ postorder of $T_L$, postorder of $T_R$, $u$. The word symmetric order is a name for inorder.

Node: 2.3.1-def-orders · Lean: not yet stated

*Explanation.* The recursion lists a tree of $n$ nodes in $n$ items, since the root and the nodes of the two subtrees are all different. Each order puts the nodes of a subtree in a block, one after another, with no other node inside, except that in inorder the root stands between the two blocks. So the position of a node tells nothing about its depth, but the blocks tell the shape.

*Example.* In $B$, the root is $m$, the left subtree has root $f$ and five nodes, and the right subtree has root $r$ and four nodes. The preorder is $m$, then the preorder of the left subtree, $f\ c\ a\ k\ h$, then the preorder of the right subtree, $r\ p\ t\ w$. The inorder is the inorder of the left subtree, $a\ c\ f\ h\ k$, then $m$, then $p\ r\ t\ w$. The postorder is $a\ c\ h\ k\ f$, then $p\ w\ t\ r$, then $m$. Each list has ten letters.

**Definition C2.2.3.1.2 (successor and predecessor, TAOCP eq. 2.3.1(6)).** For a node $P$ of a binary tree, $P*$, $P\$$ and $P\#$ are the nodes after $P$ in preorder, inorder and postorder. The nodes before $P$ in the three orders are $*P$, $\$P$ and $\#P$. When the node does not exist, the value is the address of the external pointer to the tree. In a program with a list head, this is the address of the head.

Node: 2.3.1-def-succ · Lean: not yet stated

*Explanation.* The notation says "the next node in the order" without naming the order of the walk. The six functions come in pairs, and each pair undoes the other. For example $*(P*) = P$. The three successors are the tools of all the algorithms below.

*Example.* From the three lists of $B$, a program built the successors. In preorder: $m* = f$, $f* = c$, $c* = a$, $a* = k$, $k* = h$, $h* = r$, $r* = p$, $p* = t$, $t* = w$, and $w*$ is the head. In inorder: $a\$ = c$, $c\$ = f$, $f\$ = h$, $h\$ = k$, $k\$ = m$, $m\$ = p$, $p\$ = r$, $r\$ = t$, $t\$ = w$, and $w\$$ is the head. In postorder: $a\# = c$, $c\# = h$, $h\# = k$, $k\# = f$, $f\# = p$, $p\# = w$, $w\# = t$, $t\# = r$, $r\# = m$, and $m\#$ is the head. The preorder successor of $a$ is $k$, and not a child of $a$: $a$ has no child, so the walk goes back up to the right subtree of $f$.

**Definition C2.2.3.1.3 (threaded tree, TAOCP eqs. 2.3.1(7) to (10)).** A threaded binary tree has two tag bits LTAG and RTAG in each node. If the left subtree of $P$ is not empty, then $\mathrm{LTAG}(P) = 0$ and $\mathrm{LLINK}(P)$ points to the left child. If it is empty, then $\mathrm{LTAG}(P) = 1$ and $\mathrm{LLINK}(P) = \$P$, a thread to the predecessor of $P$ in inorder. In the same way, $\mathrm{RTAG}(P) = 0$ and RLINK is the right child, or $\mathrm{RTAG}(P) = 1$ and $\mathrm{RLINK}(P) = P\$$. A list head HEAD stands above the tree, with $\mathrm{LLINK}(\mathrm{HEAD}) = T$, $\mathrm{LTAG}(\mathrm{HEAD}) = 0$, $\mathrm{RLINK}(\mathrm{HEAD}) = \mathrm{HEAD}$ and $\mathrm{RTAG}(\mathrm{HEAD}) = 0$. For an empty tree, $\mathrm{LLINK}(\mathrm{HEAD}) = \mathrm{HEAD}$ and $\mathrm{LTAG}(\mathrm{HEAD}) = 1$.

Node: 2.3.1-def-threads · Lean: not yet stated

*Explanation.* Each null link of the plain tree becomes a thread. The thread goes up and to the side, to a node that is higher in the tree. The first node of the inorder list has the thread HEAD on its left, and the last node has HEAD on its right. The head makes the empty tree and the full tree look alike, and the tree is a left subtree of the head. The two tag bits need two bits of the node, and in a MIX word they fit in the two signs of the link words. The programs below use a negative link word for a thread.

*Example.* The tree $B$ with the head at the address $8$ has the threaded form of the table. The column LLINK shows the address and the node that it names. The thread of $a$ goes to the head on its left, since $a$ is the first node of the inorder list. The thread of $w$ goes to the head on its right. The threads of $h$ are $f$ on the left and $k$ on the right, the two nodes next to $h$ in the inorder list $\ldots f\ h\ k \ldots$.

| Node | Address | LTAG | LLINK | RTAG | RLINK |
|---|---|---|---|---|---|
| head | 8 | 0 | 40 (m) | 0 | 8 (head) |
| a | 88 | 1 | 8 (HEAD) | 1 | 24 (c) |
| c | 24 | 0 | 88 (a) | 1 | 72 (f) |
| f | 72 | 0 | 24 (c) | 0 | 56 (k) |
| h | 32 | 1 | 72 (f) | 1 | 56 (k) |
| k | 56 | 0 | 32 (h) | 1 | 40 (m) |
| m | 40 | 0 | 72 (f) | 0 | 80 (r) |
| p | 60 | 1 | 40 (m) | 1 | 80 (r) |
| r | 80 | 0 | 60 (p) | 0 | 100 (t) |
| t | 100 | 1 | 80 (r) | 0 | 16 (w) |
| w | 16 | 1 | 100 (t) | 1 | 8 (HEAD) |

A tag can be read from the table: the node $c$ has $\mathrm{LTAG} = 0$, since its left child is $a$, and $\mathrm{RTAG} = 1$, since the node after $c$ in inorder is $f$, which is above $c$. The rows are in the inorder of the tree.

**Definition C2.2.3.1.4 (similar and equivalent trees, TAOCP Section 2.3.1).** Two binary trees are similar when they are both empty, or when both are not empty and their left subtrees are similar and their right subtrees are similar. Two trees are equivalent when they are similar and corresponding nodes hold the same information.

Node: 2.3.1-def-similar · Lean: not yet stated

*Explanation.* Similar trees have the same drawing, with the letters removed. The test for equivalence is a walk of both trees at once. Theorem 2.3.1A below shows that one walk in preorder is enough, with two bits per node.

*Example.* The tree with root $x$, left child $y$ and right child $z$ is similar to the tree with root $a$, left child $b$ and right child $c$, and the two are equivalent only if $x = a$, $y = b$, $z = c$. The tree with root $x$ and only a left child $y$ is not similar to the tree with root $x$ and only a right child $y$, since in one the left subtrees are not empty and in the other they are empty.

### Algorithms and programs

**Algorithm C2.2.3.1.5 (inorder traversal with a stack, TAOCP Algorithm 2.3.1T).** Input: a pointer $T$ to a binary tree in the form of the memory table above. Output: a visit of each node in inorder. The algorithm uses a stack $A$ of node addresses.

Node: Algorithm 2.3.1T · Lean: not yet stated

*The idea.* Go down the left links as far as possible and push each node on the way. When the left link is null, pop a node, visit it, and go to its right child. Then go down the left links of that right subtree. Each pushed node waits for its left subtree to finish.

*The steps.* The step names are our own.

```text
T1: A := empty;  P := T.
T2: while P != null:  push P on A;  P := LLINK(P).
T3: if A is empty, stop.
T4: pop A into P;  visit P;  P := RLINK(P);  go to T2.
```

*Invariant.* Let $x$ be the node that is next in inorder after the nodes visited so far. At each moment when T3 starts, the stack holds, from bottom to top, the nodes $u$ such that $x$ is in the left subtree of $u$, in the order of their depth, and then the node $x$ itself. The visited nodes are the first nodes of the inorder list, and no other node was visited.

*Proof of the invariant.* At the first execution of T3, the loop of T2 has pushed the path from the root along the left links down to the first node $x$ of the inorder list, which is the leftmost node. The nodes on this path are the ancestors of $x$ with $x$ in their left subtree, and $x$. So the invariant holds. Assume it holds at some T3 with the node $x$ on top. Step T4 pops $x$ and visits it, so the visited nodes are the first nodes of the inorder list including $x$. The stack now holds the nodes $u$ with $x$ in their left subtree. There are two cases. If $x$ has a right subtree, the next node $y$ in inorder is the leftmost node of that subtree. Step T2 pushes the path from the right child of $x$ down to $y$. The nodes $u$ with $y$ in their left subtree are the old nodes on the stack and the nodes of this path above $y$, and the new stack is these nodes and then $y$. If $x$ has no right subtree, T2 pushes nothing, and the next node $y$ is the first ancestor of $x$ with $x$ in its left subtree, which is the top node of the stack. The nodes $u$ with $y$ in their left subtree are the nodes under it. So the invariant holds again. When T3 finds the stack empty, no ancestor of the last visited node has it in the left subtree, so the last node is the last of the list. The visits are in inorder. $\square$

*A run.* The table shows the state at each execution of T3 on the tree $B$. A program ran the same steps, and its stack agrees with the invariant at each row.

| Pass | Stack at T4, bottom to top | Visited | Next P | Output so far |
|---|---|---|---|---|
| 1 | m f c a | a | null | a |
| 2 | m f c | c | null | ac |
| 3 | m f | f | k | acf |
| 4 | m k h | h | null | acfh |
| 5 | m k | k | null | acfhk |
| 6 | m | m | r | acfhkm |
| 7 | r p | p | null | acfhkmp |
| 8 | r | r | t | acfhkmpr |
| 9 | t | t | w | acfhkmprt |
| 10 | w | w | null | acfhkmprtw |

The stack has $4$ entries at its largest, in the pass $1$. This size is the number of nodes on the longest path from the root, which is the height of $B$ plus one: the path $m\ f\ c\ a$. The stack can be as large as $n$, for a tree in which each node has only a left child, and as small as $1$ for a tree in which each node has only a right child.

*Cost.* Step T2 tests the pointer $2n + 1$ times: $n$ times for a node that it pushes, and $n + 1$ times for a null pointer, one for each null link, since the walk meets each null link once, as the left link of a node or as the right link of a node. Step T2 pushes $n$ times. Step T3 is executed $n + 1$ times, and T4 is executed $n$ times. Each node is pushed once and popped once, so the stack is empty at the end.

**Variation (preorder, TAOCP exercise 2.3.1-12).** To visit the nodes in preorder, visit each node when it is met, and keep a stack of the right children that still wait. The steps are:

```text
P1: A := empty;  if T = null, stop;  push T on A.
P2: if A is empty, stop.
P3: pop A into P;  visit P;
    if RLINK(P) != null, push RLINK(P) on A;
    if LLINK(P) != null, push LLINK(P) on A;  go to P2.
```

The left child is pushed last, so it is popped first. The run on $B$ has one row for each visit.

| Pass | Stack before | Visited | Stack after | Output so far |
|---|---|---|---|---|
| 1 | m | m | r f | m |
| 2 | r f | f | r k c | mf |
| 3 | r k c | c | r k a | mfc |
| 4 | r k a | a | r k | mfca |
| 5 | r k | k | r h | mfcak |
| 6 | r h | h | r | mfcakh |
| 7 | r | r | t p | mfcakhr |
| 8 | t p | p | t | mfcakhrp |
| 9 | t | t | w | mfcakhrpt |
| 10 | w | w | empty | mfcakhrptw |

The invariant is: the visited nodes are the first nodes of the preorder, and the stack holds, from top to bottom, the roots of the subtrees that wait, in the order in which they come next in preorder. The visit of a node replaces the root of its subtree on top by the roots of its two subtrees, the left on top, so the rest of the list stays the same. The stack is largest when the node $f$ is visited: it holds $r$, $k$, $c$ ($3$ entries). Its size is at most the number of nodes of the longest path plus one.

**Program C2.2.3.1.6 (Algorithm T in MIX, TAOCP Program 2.3.1T).** The tree is in memory in the form above: LLINK$(P)$ is the word at $P$, and RLINK$(P)$ is the word at $P + 1$. The cell ROOT holds $T$. The stack is in the cells STK$+1$, STK$+2$, \ldots, and rI6 is its size. The register rI5 is $P$. The visit stores $P$ in the table OUT, and rI3 is the next place of OUT. The program has no test for the overflow of the stack. A safe stack area has $n$ cells.

Node: Program 2.3.1T · Lean: not yet stated

```text
      LD5  ROOT         P <- T
      ENT6 0            stack empty
      ENT3 0            output index 0
DOWN  J5Z  UP           P null?
      INC6 1            push
      ST5  STK,6
      LD5  0,5          P <- LLINK(P)
      JMP  DOWN
UP    J6Z  DONE         stack empty?
      LD5  STK,6        pop
      DEC6 1
      ST5  OUT,3        visit
      INC3 1
      LD5  1,5          P <- RLINK(P)
      JMP  DOWN
DONE  HLT
```

*Registers and invariant.* At the label DOWN, rI5 is the pointer of T2, rI6 is the size of the stack, and rI3 is the number of nodes visited. At UP the stack is the stack of the invariant above.

*Time.* The table has the number of executions of each line and the time in units $u$. The instructions LD and ST take $2u$, and the other instructions take $1u$.

| Line | Times | Time each | Total |
|---|---|---|---|
| LD5 ROOT, ENT6, ENT3 | 1 | 2, 1, 1 | 4 |
| DOWN J5Z | $2n + 1$ | 1 | $2n + 1$ |
| INC6, ST5, LD5, JMP | $n$ | 1, 2, 2, 1 | $6n$ |
| UP J6Z | $n + 1$ | 1 | $n + 1$ |
| LD5, DEC6, ST5, INC3, LD5, JMP | $n$ | 2, 1, 2, 1, 2, 1 | $9n$ |

The sum is $4 + (2n + 1) + 6n + (n + 1) + 9n = 18n + 6$. The program on the tree $B$ with $n = 10$ takes $186u$, and the stored OUT table is $a\ c\ f\ h\ k\ m\ p\ r\ t\ w$. A program that simulates MIX ran the code on $270$ random trees with $1$ to $9$ nodes, and the time was $18n + 6$ each time. For the empty tree the time is $6$.

**Algorithm C2.2.3.1.7 (the inorder successor in a threaded tree, TAOCP Algorithm 2.3.1S).** Input: a node $P$ of a threaded tree. Output: $Q = P\$$.

Node: Algorithm 2.3.1S · Lean: not yet stated

*The idea.* If the right link of $P$ is a thread, it already names the successor. Otherwise the successor is the leftmost node of the right subtree of $P$: go to the right child and then follow the left links while they are not threads. No stack is needed, since the threads hold the way up.

*The steps.*

```text
S1: Q := RLINK(P).  If RTAG(P) = 1, stop.
S2: while LTAG(Q) = 0:  Q := LLINK(Q).
```

*Invariant.* After S1 with RTAG$(P) = 0$, the node $Q$ is the root of the right subtree of $P$. In each pass of S2, the node $Q$ is the root of a subtree that contains $P\$$ as its first node in inorder, and the first node of a subtree is its leftmost node. The loop stops when $Q$ has no left subtree, so $Q$ is the leftmost node of the right subtree. This is $P\$$ by the definition of inorder. If RTAG$(P) = 1$, the thread is $P\$$ by the definition of a threaded tree. The loop ends, since each pass goes down one level of a finite tree.

*A run.* The traversal of the whole tree is the repeated use of the algorithm, starting with $P$ = HEAD. The head has a real right link to itself, so S1 gives $Q$ = HEAD, and S2 walks down the left links from the head to the leftmost node. The last node has the thread HEAD, and the traversal stops. The table gives, for each $P$, the tag, the first value of $Q$, the number of passes of S2 that move $Q$, and the result.

| P | RTAG(P) | first Q | left moves | successor |
|---|---|---|---|---|
| HEAD | 0 | HEAD | 4 | a |
| a | 1 | c | 0 | c |
| c | 1 | f | 0 | f |
| f | 0 | k | 1 | h |
| h | 1 | k | 0 | k |
| k | 1 | m | 0 | m |
| m | 0 | r | 1 | p |
| p | 1 | r | 0 | r |
| r | 0 | t | 0 | t |
| t | 0 | w | 0 | w |
| w | 1 | HEAD | 0 | HEAD |

The total of the passes of S2 is $4 + 1 + 1 = 6$ over the $11$ calls. In this run the walk went from the head through $m$, $f$ and $c$ to $a$, which is $4$ moves, and the nodes $f$ and $m$ gave one move each, to $h$ and to $p$. The output is $a\ c\ f\ h\ k\ m\ p\ r\ t\ w$.

*Cost.* A left move follows a left link that is not a thread. Each such link is followed exactly once in a full traversal, since the left chain that starts in a right child, or in the head, contains it and no other chain does. The links are those of the nodes with a left subtree, and the link of the head. A tree with $n$ nodes has $n + 1$ null links. Let $a$ be the number of nodes with empty right subtree and $b$ the number with empty left subtree. Then $a + b = n + 1$. The nodes with a left subtree number $n - b = a - 1$, so the whole traversal has $a$ left moves, and $a \le n$. So the left moves average less than $1$ for each call.

**Program C2.2.3.1.8 (Algorithm S in MIX, TAOCP Program 2.3.1S).** The nodes have the words LLINKT at $P$ and RLINKT at $P + 1$, where a negative word is a thread and its absolute value is an address. The cell HEAD is the address of the head. The visit stores the node address in OUT, as in the program above.

Node: Program 2.3.1S · Lean: not yet stated

```text
      ENT5 HEAD         P <- HEAD
      ENT3 0
LOOP  LD6  1,5          Q <- RLINKT(P), with the tag as the sign
      J6N  THR          thread: go to THR
SEEK  ENT5 0,6          P <- Q  (Q is a real child)
      LD6  0,5          Q <- LLINKT(P)
      J6P  SEEK         real left link: go on
      JMP  GOT
THR   ENN5 0,6          P <- |Q|
GOT   ENT4 -HEAD,5      rI4 <- P - HEAD
      J4Z  DONE         back at the head: stop
      ST5  OUT,3        visit
      INC3 1
      JMP  LOOP
DONE  HLT
```

*Registers.* The register rI5 holds $P$, and rI6 holds the link word just read. After the loop at SEEK, rI5 is the leftmost node, which is $P\$$. The register rI4 tests the end.

*Time.* Let $a$ be as above. The call count is $n + 1$ (one for each node, and the last for the head). The thread case occurs for the $a$ nodes with RTAG $= 1$. The line SEEK is entered $a$ times more than the calls that find a real link, as explained in the cost of the algorithm, so its three lines run $n + 1$ times in all.

| Line | Times | Time each | Total |
|---|---|---|---|
| ENT5, ENT3 | 1 | 1, 1 | 2 |
| LOOP LD6, J6N | $n + 1$ | 2, 1 | $3(n + 1)$ |
| SEEK ENT5, LD6, J6P | $n + 1$ | 1, 2, 1 | $4(n + 1)$ |
| JMP GOT | $n + 1 - a$ | 1 | $n + 1 - a$ |
| THR ENN5 | $a$ | 1 | $a$ |
| GOT ENT4, J4Z | $n + 1$ | 1, 1 | $2(n + 1)$ |
| ST5, INC3, JMP LOOP | $n$ | 2, 1, 1 | $4n$ |

The sum is $2 + 9(n + 1) + (n + 1) + 4n = 14n + 12$. The term in $a$ cancels. For the tree $B$ the program takes $14 \cdot 10 + 12 = 152u$, and the simulation gave the same number and the same OUT table. For the empty tree the time is $12$. The same simulation, on $540$ random trees of $1$ to $9$ nodes, gave $14n + 12$ every time, and the fit of the time to the form $c_1 n + c_2 a + c_3$ gave $c_1 = 14$, $c_2 = 0$ and $c_3 = 12$. So the threaded walk takes $14n + 12$ and the walk with a stack takes $18n + 6$. The threaded walk is faster for $n \ge 2$, and it needs no stack area.

**Algorithm C2.2.3.1.9 (insertion into a threaded tree, TAOCP Algorithm 2.3.1I).** Input: a node $P$ of a threaded tree and a new node $Q$. Output: $Q$ is the right child of $P$. If $P$ had a right subtree, that subtree becomes the right subtree of $Q$.

Node: Algorithm 2.3.1I · Lean: not yet stated

*The idea.* The new node takes the place of the old right link of $P$, so the new node inherits its tag and its link. Then $Q$ points back to $P$ by a left thread, since $P$ is the predecessor of $Q$. If $Q$ now has a real right subtree, the leftmost node of that subtree had a left thread to $P$, and the thread must now point to $Q$.

*The steps.*

```text
I1: RLINK(Q) := RLINK(P);  RTAG(Q) := RTAG(P);
    RLINK(P) := Q;  RTAG(P) := 0;
    LLINK(Q) := P;  LTAG(Q) := 1.
I2: if RTAG(Q) = 0:  R := Q$ (by Algorithm S);  LLINK(R) := Q.
```

*Invariant.* After the algorithm, the tree is threaded in the sense of the definition, and the inorder list is the old list with $Q$ inserted directly after $P$. Step I1 gives $Q$ the old right data of $P$, so the nodes after $P$ are now after $Q$. The thread of $Q$ names its predecessor $P$. If the old right link was a thread, it names the old successor of $P$, which is now the successor of $Q$, so the thread is correct for $Q$, and no other thread named $P$ as predecessor. If the old right link was real, the first node $R$ of the old right subtree had $\mathrm{LLINK}(R) = P$ as a thread, and now its predecessor is $Q$. Step I2 fixes this thread. By Algorithm S, $Q\$$ is $R$, since the left chain of the right subtree of $Q$ is unchanged and the thread of $R$ is not read. No other thread changes.

*Two runs.* In the first run, $P = h$ has the right thread to $k$, and the new node $Q = j$ has the address $104$. Step I1 sets $\mathrm{RLINK}(j) = -56$ (a thread to $k$) and $\mathrm{RLINK}(h) = 104$ (real), and $\mathrm{LLINK}(j) = -32$ (a thread to $h$). Step I2 does nothing, since $\mathrm{RTAG}(j) = 1$. The inorder list is now $a\ c\ f\ h\ j\ k\ m\ p\ r\ t\ w$, which a program checked by a full traversal.

| Field | Before | After |
|---|---|---|
| RLINKT($h$) | $-56$ | $104$ |
| LLINKT($j$) | none | $-32$ |
| RLINKT($j$) | none | $-56$ |

In the second run, $P = m$ has the right child $r$, and the new node $Q = n$ has the address $108$. Step I1 sets $\mathrm{RLINK}(n) = 80$ (real, to $r$), $\mathrm{RLINK}(m) = 108$ and $\mathrm{LLINK}(n) = -40$ (a thread to $m$). Now $\mathrm{RTAG}(n) = 0$, so step I2 computes $n\$$ = $p$, the leftmost node of the subtree of $r$, and changes $\mathrm{LLINK}(p)$ from $-40$ to $-108$. The inorder list is $a\ c\ f\ h\ k\ m\ n\ p\ r\ t\ w$.

| Field | Before | After |
|---|---|---|
| RLINKT($m$) | $80$ | $108$ |
| LLINKT($n$) | none | $-40$ |
| RLINKT($n$) | none | $80$ |
| LLINKT($p$) | $-40$ | $-108$ |

*Cost.* Step I1 takes a fixed number of operations. Step I2 follows the left chain of the right subtree, so its time is the length of that chain plus a constant. Insertion in a threaded tree is a little slower than in a plain tree, which is the price of the faster walk.

**Lemma C2.2.3.1.10 (a sum along the preorder, TAOCP Lemma 2.3.1P).** Let a nonempty binary tree have the nodes $u_1, \ldots, u_n$ in preorder. For a node $u$ let $\ell(u) = 1$ if the left subtree of $u$ is not empty and $0$ otherwise, and $r(u) = 1$ if the right subtree is not empty and $0$ otherwise. Let $f(u) = \ell(u) + r(u) - 1$. Then $f(u_1) + \cdots + f(u_n) = -1$, and $f(u_1) + \cdots + f(u_k) \ge 0$ for $1 \le k < n$.

Node: Lemma 2.3.1P · Lean: not yet stated

*Explanation.* The value $f(u)$ is the number of waiting subtrees that $u$ adds to a stack of subtrees still to be read, minus the one that $u$ itself closes. So the lemma says that the stack of the preorder walk with waiting subtrees never runs empty before the end. The proof goes by induction on $n$.

*Example.* For the tree $B$ the nodes in preorder are $m\ f\ c\ a\ k\ h\ r\ p\ t\ w$. The values of $\ell$ are $1,1,1,0,1,0,1,0,0,0$ and of $r$ are $1,1,0,0,0,0,1,0,1,0$. So $f$ is $1,1,0,-1,0,-1,1,-1,0,-1$, and the sums of the first $k$ values are $1,2,2,1,1,0,1,0,0,-1$. The last sum is $-1$ and the other nine are not negative. A program checked the lemma for all binary trees up to the size $7$ in the form of the count in the next result.

*Proof.* For $n = 1$ the node has no subtree, so $f = -1$. Let $n > 1$. Let the root be $u_1$. There are three cases. First, the root has only one subtree. Then $f(u_1) = 0$, and $u_2, \ldots, u_n$ is the preorder of that subtree. By induction its sum is $-1$ and the proper prefix sums are not negative, and adding $f(u_1) = 0$ changes nothing. Second, the root has two subtrees, with $n_l$ and $n_r$ nodes. Then $f(u_1) = 1$. The nodes $u_2, \ldots, u_{n_l + 1}$ are the left subtree in preorder. Its sum is $-1$, and its proper prefix sums are not negative, so the prefix sums of the whole list at the positions $1, \ldots, n_l$ are at least $1$, and at the position $n_l + 1$ the sum is $1 - 1 = 0$. The next nodes are the right subtree. Its prefix sums are not negative and its total is $-1$. The sums of the whole list at these positions are not negative, and the final sum is $0 - 1 = -1$. $\square$ The first position $k$ where the prefix sum is $0$ is $n_l + 1$, the last node of the left subtree. This fact is used in the next theorem.

**Theorem C2.2.3.1.11 (similarity by preorder, TAOCP Theorem 2.3.1A).** Let $T$ and $T'$ be binary trees with the nodes $u_1, \ldots, u_n$ and $u'_1, \ldots, u'_{n'}$ in preorder. Then $T$ and $T'$ are similar if and only if $n = n'$ and $\ell(u_j) = \ell(u'_j)$ and $r(u_j) = r(u'_j)$ for $1 \le j \le n$. The trees are equivalent if and only if in addition $\mathrm{info}(u_j) = \mathrm{info}(u'_j)$ for all $j$.

Node: Theorem 2.3.1A · Lean: not yet stated

*Explanation.* A binary tree is fixed, up to the labels, by two rows of bits, read in preorder. The bits $\ell$ and $r$ are the complements of the tags LTAG and RTAG of a threaded tree. So two threaded trees are tested for similarity or equivalence by one walk in preorder, that compares the tags and the info fields. The theorem also counts the shapes. The number of pairs of rows of length $n$ that satisfy the lemma is the number of binary trees with $n$ nodes.

*Example.* Take the tree $B$ and a tree $B'$ with the same shape and the letters $1$ to $10$ in preorder. The rows of bits are the same for the two, so they are similar, and they are not equivalent. Change one node of $B$, for example give $a$ a right child, and the rows differ at the position $4$ of the preorder, so the trees are not similar. A program counted the pairs of rows that obey the lemma. For $n = 1, \ldots, 8$ the count is $1, 2, 5, 14, 42, 132, 429, 1430$ among the $4^n$ rows, and this agrees with the number of binary trees with $n$ nodes.

*Proof.* If the trees are similar, then corresponding nodes stand at the same place in preorder, since the order depends only on the shape, so $n = n'$ and the bits agree. For the converse, assume the rows agree, and use induction on $n$. For $n = 0$ both trees are empty. Let $n > 0$. The roots are $u_1$ and $u'_1$. The bits of the roots are equal. If $\ell(u_1) = 0$, both left subtrees are empty. If $\ell(u_1) = 1$ and $r(u_1) = 0$, the left subtrees have $n - 1$ nodes in both trees. If $\ell(u_1) = r(u_1) = 1$, then by the proof of the lemma the left subtree has $k - 1$ nodes, where $k$ is the least positive index with $f(u_1) + \cdots + f(u_k) = 0$. This index depends only on the rows, which agree. In all three cases the left subtrees have the same number $n_l$ of nodes, and the right subtrees have $n - 1 - n_l$ nodes. The nodes of the left subtrees are the same positions $2, \ldots, n_l + 1$ in both lists, and the rows of these nodes agree. By induction the left subtrees are similar, and so are the right subtrees. So $T$ and $T'$ are similar. For equivalence the infos at the same positions give equal infos of the corresponding nodes. $\square$

**Algorithm C2.2.3.1.12 (copy a binary tree, TAOCP Algorithm 2.3.1C).** Input: the pointer $T$ of a binary tree in the memory form above. Output: the root of a new tree of new nodes that is equivalent to $T$.

Node: Algorithm 2.3.1C · Lean: not yet stated

*The idea.* Walk the old tree in preorder with a pointer $P$ and build the new tree with a pointer $Q$ that goes with it. At each step $Q$ is the copy of $P$. The right child of $P$ cannot be copied yet if the walk goes down the left side first, so a pair (right child of $P$, $Q$) goes on a stack. The book uses the preorder successors $P*$ and $Q*$ of threaded trees. This chapter writes the same lockstep walk for the plain tree, with an explicit stack for the waiting right subtrees.

*The steps.*

```text
C1: if T = null, return null.
    new node Q;  INFO(Q) := INFO(T);  ROOT := Q;  P := T;  A := empty.
C2: if RLINK(P) != null: push (RLINK(P), Q) on A.
    if LLINK(P) != null:
        new node N;  INFO(N) := INFO(LLINK(P));  LLINK(Q) := N;
        P := LLINK(P);  Q := N;  go to C2.
C3: if A is empty, return ROOT.
    pop (P', Q') from A;
    new node N;  INFO(N) := INFO(P');  RLINK(Q') := N;
    P := P';  Q := N;  go to C2.
```

The new nodes start with two null links, and a link is changed only when the corresponding subtree is not empty.

*Invariant.* At each entry to C2, $Q$ is the copy of $P$ with the info copied and the links null so far. The old nodes before $P$ in preorder have copies, and the new nodes are exactly these copies with $Q$, linked in the same way as the old ones, except for the right links of the stack. The stack holds a pair $(\mathrm{RLINK}(u), \text{copy of } u)$ for each ancestor $u$ of $P$ that has $P$ in its left subtree and a nonempty right subtree, with the deepest on top. A program checked the stack at each of the $10$ entries to C2 for the tree $B$.

*Proof of the invariant.* At the first entry, $P = T$ has no ancestor, and the stack is empty. The step C2 may push the pair of $P$ itself. If $P$ has a left child, the new $P$ is that child. Its ancestors with $P$ in their left subtree are the old ones and the old $P$, and the old $P$ is on the stack if it has a right child. So the invariant holds. If $P$ has no left child, step C3 pops the pair of the deepest ancestor $u$ with a waiting right subtree. The root $\mathrm{RLINK}(u)$ is the next node of the preorder, since the nodes between $P$ and it in preorder are the left subtree of $u$, which is finished, and it is the next block. Its ancestors with it in their left subtree are those under $u$ in the stack. So the invariant holds again. Each pass makes one new node and moves $P$ to the next node in preorder, so the algorithm makes $n$ nodes in $n$ passes and stops, when the stack is empty and $P$ has no left child, at the last node in preorder. $\square$

*A run.* The new nodes come from the addresses $200, 204, 208, \ldots$ in this order. The table gives, for each pass, the pair $(P, Q)$ at the entry to C2, the action of C2 or C3, and the stack after the pass.

| Pass | P | Q | Action | Stack after the pass |
|---|---|---|---|---|
| 1 | m | 200 | push (r, 200); new node 204 for f; LLINK(200) = 204 | (r, 200) |
| 2 | f | 204 | push (k, 204); new node 208 for c; LLINK(204) = 208 | (r, 200), (k, 204) |
| 3 | c | 208 | new node 212 for a; LLINK(208) = 212 | (r, 200), (k, 204) |
| 4 | a | 212 | pop (k, 204); new node 216 for k; RLINK(204) = 216 | (r, 200) |
| 5 | k | 216 | new node 220 for h; LLINK(216) = 220 | (r, 200) |
| 6 | h | 220 | pop (r, 200); new node 224 for r; RLINK(200) = 224 | empty |
| 7 | r | 224 | push (t, 224); new node 228 for p; LLINK(224) = 228 | (t, 224) |
| 8 | p | 228 | pop (t, 224); new node 232 for t; RLINK(224) = 232 | empty |
| 9 | t | 232 | push (w, 232); pop (w, 232); new node 236 for w; RLINK(232) = 236 | empty |
| 10 | w | 236 | stack empty, stop | empty |

The ten passes made the ten new nodes $200$ to $236$. The new tree has the same links as $B$ with the new addresses, so it is equivalent to $B$, and the walk in preorder of the new tree is $m\ f\ c\ a\ k\ h\ r\ p\ t\ w$ again. The pushes are $4$, one for each of the nodes $m$, $f$, $r$ and $t$ that have a right subtree. The pops are $4$, and C3 finds an empty stack at the pass $10$. The stack held at most $2$ pairs.

*Cost.* Step C2 runs $n$ times. The test for the left child succeeds for the $a - 1$ nodes with a left subtree, and C3 is reached for the other $n - a + 1$ passes. The pushes number $n - a$, the nodes with a right subtree. The pops number $n - a$, since C3 pops once on each pass but the last. Hence the time is linear in $n$. The stack holds at most one pair for each ancestor of the current node.

### The exercises

The table lists the exercises of Section 2.3.1 with their kinds.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.3.1-1 | 1 |  | K3 | not yet stated | X1, Exercise 2.3.1-1 |
| 2.3.1-2 | 11 |  | K8 | not yet stated | X1, Exercise 2.3.1-2 |
| 2.3.1-3 | 20 |  | K2 | not yet stated | X1, Exercise 2.3.1-3 |
| 2.3.1-4 | 20 | ▶ | K1 | not yet stated | X1, Exercise 2.3.1-4 |
| 2.3.1-5 | 22 |  | K1 | not yet stated | X1, Exercise 2.3.1-5 |
| 2.3.1-6 | 22 | M | K1 | not yet stated | X1, Exercise 2.3.1-6 |
| 2.3.1-7 | 22 |  | K1 | not yet stated | X1, Exercise 2.3.1-7 |
| 2.3.1-8 | 20 |  | K3 | not yet stated | X1, Exercise 2.3.1-8 |
| 2.3.1-9 | 20 | M | K8 | not yet stated | X1, Exercise 2.3.1-9 |
| 2.3.1-10 | 20 | ▶ | K3 | not yet stated | X1, Exercise 2.3.1-10 |
| 2.3.1-11 | 41 | HM | K4 | not yet stated | X1, Exercise 2.3.1-11 |
| 2.3.1-12 | 22 |  | K5 | not yet stated | X1, Exercise 2.3.1-12 |
| 2.3.1-13 | 24 | ▶ | K5 | not yet stated | X1, Exercise 2.3.1-13 |
| 2.3.1-14 | 20 |  | K1 | not yet stated | X1, Exercise 2.3.1-14 |
| 2.3.1-15 | 15 |  | K3 | not yet stated | X1, Exercise 2.3.1-15 |
| 2.3.1-16 | 22 | ▶ | K3 | not yet stated | X1, Exercise 2.3.1-16 |
| 2.3.1-17 | 22 | ▶ | K5 | not yet stated | X1, Exercise 2.3.1-17 |
| 2.3.1-18 | 24 |  | K5 | not yet stated | X1, Exercise 2.3.1-18 |
| 2.3.1-19 | 27 | ▶ | K5 | not yet stated | X1, Exercise 2.3.1-19 |
| 2.3.1-20 | 23 |  | K6 | not yet stated | X1, Exercise 2.3.1-20 |
| 2.3.1-21 | 33 | ▶ | K5 | not yet stated | X1, Exercise 2.3.1-21 |
| 2.3.1-22 | 25 |  | K6 | not yet stated | X1, Exercise 2.3.1-22 |
| 2.3.1-23 | 22 |  | K5 | not yet stated | X1, Exercise 2.3.1-23 |
| 2.3.1-24 | 20 | M | K2 | not yet stated | X1, Exercise 2.3.1-24 |
| 2.3.1-25 | 24 | M | K1 | not yet stated | X1, Exercise 2.3.1-25 |
| 2.3.1-26 | 24 | M | K1 | not yet stated | X1, Exercise 2.3.1-26 |
| 2.3.1-27 | 28 | ▶ | K5 | not yet stated | X1, Exercise 2.3.1-27 |
| 2.3.1-28 | 0 |  | K2 | not yet stated | X1, Exercise 2.3.1-28 |
| 2.3.1-29 | 25 | M | K1 | not yet stated | X1, Exercise 2.3.1-29 |
| 2.3.1-30 | 22 | ▶ | K5 | not yet stated | X1, Exercise 2.3.1-30 |
| 2.3.1-31 | 23 |  | K5 | not yet stated | X1, Exercise 2.3.1-31 |
| 2.3.1-32 | 21 |  | K5 | not yet stated | X1, Exercise 2.3.1-32 |
| 2.3.1-33 | 30 | ▶ | K5 | not yet stated | X1, Exercise 2.3.1-33 |
| 2.3.1-34 | 22 |  | K5 | not yet stated | X1, Exercise 2.3.1-34 |
| 2.3.1-35 | 40 |  | informal | not yet stated | X1, Exercise 2.3.1-35 |
| 2.3.1-36 | 23 | M | K2 | not yet stated | X1, Exercise 2.3.1-36 |
| 2.3.1-37 | 24 | ▶ | K5 | not yet stated | X1, Exercise 2.3.1-37 |

The exercises of this section cover the three orders on drawings, the stack of Algorithm T, the counts of null links, the rules for threads, insertion, similarity, copying and the erase of a tree. The solutions are the subject of volume X1.

### Lean

The repository tamnd/taocp-lean has no declaration for Section 2.3.1, so no item here is stated in Lean. A model needs a type of binary trees, and Mathlib has a type `Tree` for this, with the empty tree and a node with two subtrees. The three orders are structural recursion on this type, and the statement that each order lists each node once is an induction on the tree. The algorithms with a stack, and the threaded forms, need a model of memory and are not stated. No other Mathlib name is claimed here.

### Notes and history

The three orders are old, and the names are from the position of the root. The threaded tree is from 1960. The simulated MIX programs above are the code of this chapter, written with the registers of the text of Section 1.3, and the times are the exact counts of a program that runs them. The difference between $18n + 6$ and $14n + 12$ is small, and the saving of the threaded tree is mainly the stack area.
