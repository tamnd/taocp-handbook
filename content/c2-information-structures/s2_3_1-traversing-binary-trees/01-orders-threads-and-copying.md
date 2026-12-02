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

A list has one natural order of its items, but a binary tree has several, and a program that works on a tree, whether it prints it, copies it or compares it with another, must choose one and follow it with little memory. Section 2.3.1 of TAOCP defines three orders, preorder, inorder and postorder, and then asks how a computer can run them. The links of a node point down, so a walk that has gone into a left subtree needs some way back, and the usual answer is a stack of the nodes whose turn will come later. The threaded tree gives a better answer: the null links, which are otherwise wasted, are made to point to the neighbors in inorder, and the walk then needs no stack at all. With threads come the insertion of a node, a test that two trees have the same shape by a single walk in preorder, and the copying of a tree. The section uses the stack of Section 2.2.1, the linked nodes of Section 2.2.3 and the words of Section 2.3.

### The ideas

All examples use one binary tree $B$ with ten nodes labeled $a, c, f, h, k, m, p, r, t, w$. The root is $m$. Its left subtree has the root $f$ and its right subtree the root $r$. The node $f$ has the left child $c$ and the right child $k$. The node $c$ has only a left child $a$, and $k$ has only a left child $h$. The node $r$ has the left child $p$ and the right child $t$, and $t$ has only a right child $w$.

```text
                  m
               /     \
            f           r
          /   \        /  \
        c       k     p     t
       /       /              \
      a       h                w
```

The labels are in alphabetical order along the inorder walk, as in the search trees of Section 6.2.2, which makes each order easy to read.

The three orders differ only in when the root is visited. Each has the same recursion: an empty tree has nothing to visit, and a tree with a root and two subtrees visits the root and the two subtrees in some sequence. Preorder takes the root, the left subtree, the right subtree; inorder takes the left subtree, the root, the right subtree; postorder takes the left subtree, the right subtree, the root. For $B$ they give the three lists of the table.

| Order | Nodes of $B$ in this order |
|---|---|
| preorder | m f c a k h r p t w |
| inorder | a c f h k m p r t w |
| postorder | a c h k f p w t r m |

In inorder each node comes after its left subtree and before its right subtree, so the inorder list is the tree flattened onto a line, with each node standing at its horizontal position in the drawing. The mirror image of a tree reverses its inorder. The order root, right subtree, left subtree gives for $B$ the list $m\ r\ t\ w\ p\ f\ k\ h\ c\ a$, which is the postorder read backward; the exercises of the section ask why.

The difficulty of running these orders is the way back. A node has links to its children and none to its parent, yet in inorder the walk must return to a node $u$ when the left subtree of $u$ is finished, and the only way to know $u$ then is to have remembered it on the way down. The nodes that wait lie on the path from the root to the current node, so the memory needed is at most the height of the tree plus one node. A threaded tree keeps the way back in the links themselves.

To make this concrete, a node has the fields LLINK, RLINK and INFO, and a null subtree has the link $\Lambda$, which is $0$ in the programs below. The addresses in the table are chosen freely.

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

The external pointer $T$ holds $40$. The tree has $10$ nodes and $20$ links, and only $9$ of the links are not null, because each node except the root has one parent. So $11$ links are null. In general a tree with $n$ nodes has $2n$ links, $n - 1$ of them in use, hence $n + 1$ null links whatever the shape, and the threaded tree puts these $n + 1$ links to work. Exercise 14 asks for this count.

### Definitions, results and proofs

An order of the nodes is the first thing to fix, and since the three orders are recursive, the definition follows the structure of the tree.

**Definition C2.2.3.1.1 (the three orders, TAOCP eqs. 2.3.1(3) to (5)).** Let $T$ be a binary tree. Its preorder, inorder and postorder are lists of its nodes. They are all empty when $T$ is empty. When $T$ has the root $u$, the left subtree $T_L$ and the right subtree $T_R$, the lists are: preorder $= u$, preorder of $T_L$, preorder of $T_R$; inorder $=$ inorder of $T_L$, $u$, inorder of $T_R$; postorder $=$ postorder of $T_L$, postorder of $T_R$, $u$. The word symmetric order is a name for inorder.

Node: 2.3.1-def-orders · Lean: not yet stated

Because the root and the nodes of the two subtrees are all different, the recursion lists a tree of $n$ nodes in exactly $n$ places. In each order the nodes of a subtree form one block of consecutive items; in preorder and postorder the root is at an end of its block, and in inorder it stands between the blocks of its two subtrees.

In $B$ the root is $m$, the left subtree has the root $f$ and five nodes, and the right subtree has the root $r$ and four. The preorder is $m$, then the preorder of the left subtree, $f\ c\ a\ k\ h$, then the preorder of the right subtree, $r\ p\ t\ w$. The inorder is the inorder of the left subtree, $a\ c\ f\ h\ k$, then $m$, then $p\ r\ t\ w$. The postorder is $a\ c\ h\ k\ f$, then $p\ w\ t\ r$, then $m$. Each list has ten letters, as the count says.

The algorithms below keep asking what comes next after a given node, so that question gets a notation of its own.

**Definition C2.2.3.1.2 (successor and predecessor, TAOCP eq. 2.3.1(6)).** For a node $P$ of a binary tree, $P*$, $P\$$ and $P\#$ are the nodes after $P$ in preorder, inorder and postorder. The nodes before $P$ in the three orders are $*P$, $\$P$ and $\#P$. When the node does not exist, the value is the address of the external pointer to the tree. In a program with a list head, this is the address of the head.

Node: 2.3.1-def-succ · Lean: not yet stated

The notation says "the next node" without naming the order of the walk, and the six functions come in pairs that undo each other, for example $*(P*) = P$. The three successors are the tools of all the algorithms below.

For $B$ they are read off the three lists. In preorder: $m* = f$, $f* = c$, $c* = a$, $a* = k$, $k* = h$, $h* = r$, $r* = p$, $p* = t$, $t* = w$, and $w*$ is the head. In inorder: $a\$ = c$, $c\$ = f$, $f\$ = h$, $h\$ = k$, $k\$ = m$, $m\$ = p$, $p\$ = r$, $r\$ = t$, $t\$ = w$, and $w\$$ is the head. In postorder: $a\# = c$, $c\# = h$, $h\# = k$, $k\# = f$, $f\# = p$, $p\# = w$, $w\# = t$, $t\# = r$, $r\# = m$, and $m\#$ is the head. Note that the preorder successor of $a$ is $k$ and not a child of $a$: $a$ has no child, so the walk climbs back to the right subtree of $f$.

Computing $P\$$ without a stack is the point of the threaded tree, so the next definition stores exactly this successor in the links that would otherwise be null.

**Definition C2.2.3.1.3 (threaded tree, TAOCP eqs. 2.3.1(7) to (10)).** A threaded binary tree has two tag bits LTAG and RTAG in each node. If the left subtree of $P$ is not empty, then $\mathrm{LTAG}(P) = 0$ and $\mathrm{LLINK}(P)$ points to the left child. If it is empty, then $\mathrm{LTAG}(P) = 1$ and $\mathrm{LLINK}(P) = \$P$, a thread to the predecessor of $P$ in inorder. In the same way, $\mathrm{RTAG}(P) = 0$ and RLINK is the right child, or $\mathrm{RTAG}(P) = 1$ and $\mathrm{RLINK}(P) = P\$$. A list head HEAD stands above the tree, with $\mathrm{LLINK}(\mathrm{HEAD}) = T$, $\mathrm{LTAG}(\mathrm{HEAD}) = 0$, $\mathrm{RLINK}(\mathrm{HEAD}) = \mathrm{HEAD}$ and $\mathrm{RTAG}(\mathrm{HEAD}) = 0$. For an empty tree, $\mathrm{LLINK}(\mathrm{HEAD}) = \mathrm{HEAD}$ and $\mathrm{LTAG}(\mathrm{HEAD}) = 1$.

Node: 2.3.1-def-threads · Lean: not yet stated

Each null link of the plain tree becomes a thread, and a thread always points up, to an ancestor of its node or to the head: if $P$ has no left subtree, the node before it in inorder is the nearest ancestor that has $P$ in its right subtree, and the case of a right thread is the mirror image. The first node of the inorder list has the thread HEAD on its left, and the last node has HEAD on its right. The head serves two purposes: the empty tree and a nonempty tree look alike, because the tree hangs as the left subtree of the head, and the walk has a natural place to stop. The two tag bits cost two bits of the node; in a MIX word they fit in the signs of the two link words, and the programs below use a negative link word for a thread.

For the tree $B$ with the head at the address $8$ the threaded form is the table below. The thread of $a$ goes to the head on its left, because $a$ is the first node in inorder, and the thread of $w$ goes to the head on its right. The threads of $h$ are $f$ on the left and $k$ on the right, the two nodes next to $h$ in the inorder list $\ldots f\ h\ k \ldots$.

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

The rows are in the inorder of the tree, and each tag can be read from the picture. The node $c$ has $\mathrm{LTAG} = 0$ because its left child is $a$, and $\mathrm{RTAG} = 1$ because it has no right child, so its right link is a thread to $f$, the node after $c$ in inorder.

A different question about two trees, whether they have the same shape, needs a definition of its own.

**Definition C2.2.3.1.4 (similar and equivalent trees, TAOCP Section 2.3.1).** Two binary trees are similar when they are both empty, or when both are not empty and their left subtrees are similar and their right subtrees are similar. Two trees are equivalent when they are similar and corresponding nodes hold the same information.

Node: 2.3.1-def-similar · Lean: not yet stated

Similar trees have the same drawing once the letters are removed. Testing for equivalence means walking both trees at once, and Theorem 2.3.1A below shows that a single walk in preorder suffices, with two bits for each node. The tree with root $x$, left child $y$ and right child $z$ is similar to the tree with root $a$, left child $b$ and right child $c$, and the two are equivalent only if $x = a$, $y = b$, $z = c$. The tree with root $x$ and only a left child $y$ is not similar to the tree with root $x$ and only a right child $y$, because the left subtree is nonempty in one and empty in the other.

### Algorithms and programs

The first algorithm runs inorder with the stack that the discussion above called for.

**Algorithm C2.2.3.1.5 (inorder traversal with a stack, TAOCP Algorithm 2.3.1T).** Input: a pointer $T$ to a binary tree in the form of the memory table above. Output: a visit of each node in inorder. The algorithm uses a stack $A$ of node addresses.

Node: Algorithm 2.3.1T · Lean: not yet stated

The idea is to go down the left links as far as possible, pushing each node on the way, because each of them must wait for its left subtree to finish. When the left link is null, pop a node, visit it, and turn to its right child, whose left chain is then pushed in the same way.

```text
T1: A := empty;  P := T.
T2: while P != null:  push P on A;  P := LLINK(P).
T3: if A is empty, stop.
T4: pop A into P;  visit P;  P := RLINK(P);  go to T2.
```

The proof rests on a statement about the stack at each moment, and the statement has to say which nodes are on it, not only how many. Let $x$ be the node that is next in inorder after the nodes visited so far. Whenever T3 starts, the stack holds, from bottom to top, the nodes $u$ such that $x$ is in the left subtree of $u$, in the order of their depth, and then the node $x$ itself, and the visited nodes are the first nodes of the inorder list.

*Proof.* At the first execution of T3, the loop of T2 has pushed the path from the root along the left links down to the leftmost node, which is the first node $x$ of the inorder list. The nodes on this path are $x$ and the ancestors of $x$ that have $x$ in their left subtree, so the statement holds. Assume it holds at some T3 with $x$ on top. Step T4 pops $x$ and visits it, so the visited nodes are the first nodes of the inorder list including $x$, and the stack holds the nodes $u$ with $x$ in their left subtree. Two cases remain. If $x$ has a right subtree, the next node $y$ in inorder is the leftmost node of that subtree, and step T2 pushes the path from the right child of $x$ down to $y$; the nodes $u$ with $y$ in their left subtree are the old nodes on the stack and the nodes of this path above $y$, so the new stack is these nodes and then $y$. If $x$ has no right subtree, T2 pushes nothing, and the next node $y$ is the lowest ancestor of $x$ with $x$ in its left subtree, which is the top node of the stack; the nodes $u$ with $y$ in their left subtree are the nodes under it. So the statement holds again. When T3 finds the stack empty, no ancestor of the last visited node has it in the left subtree, so that node is the last of the list, and the visits were made in inorder. $\square$

The run on the tree $B$ shows the stack at each execution of T4; it agrees with the statement at every row.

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

The stack has $4$ entries at its largest, in pass $1$, which is the number of nodes on the path $m\ f\ c\ a$, the height of $B$ plus one. In general the stack never holds more nodes than a path from the root has. It can be as large as $n$, for a tree in which each node has only a left child, and it holds a single node for a tree in which each node has only a right child.

For the cost, count the tests and the pushes. Step T2 tests the pointer $2n + 1$ times: $n$ times for a node that it pushes, and $n + 1$ times for a null pointer, one for each null link, because the walk meets each null link once, as the left link of a node or as the right link of a node. Step T2 pushes $n$ times, step T3 is executed $n + 1$ times and T4 is executed $n$ times. Each node is pushed once and popped once, so the stack is empty at the end.

Preorder needs a different stack, because the root is visited before anything is pushed.

**Variation (preorder, TAOCP exercise 2.3.1-12).** To visit the nodes in preorder, visit each node when it is met, and keep a stack of the subtrees that still wait. The steps are:

```text
P1: A := empty;  if T = null, stop;  push T on A.
P2: if A is empty, stop.
P3: pop A into P;  visit P;
    if RLINK(P) != null, push RLINK(P) on A;
    if LLINK(P) != null, push LLINK(P) on A;  go to P2.
```

The left child is pushed last, so it is popped first, and the right child waits underneath. The run on $B$ has one row for each visit.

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

The invariant is: the visited nodes are the first nodes of the preorder, and the stack holds, from top to bottom, the roots of the subtrees that wait, in the order in which they come next in preorder. Visiting a node replaces the root of its subtree on top by the roots of its two subtrees, the left on top, so the rest of the list is unchanged. The stack is largest after the node $f$ is visited, when it holds $r$, $k$, $c$ ($3$ entries), and its size is at most the number of nodes of the longest path plus one.

Now the same traversal as a MIX program, to see what the stack costs in time.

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

At the label DOWN, rI5 is the pointer of step T2, rI6 is the size of the stack, and rI3 is the number of nodes visited; at UP the stack is the one described in the statement above. The table has the number of executions of each line and the time in units $u$, where the instructions LD and ST take $2u$ and the others take $1u$.

| Line | Times | Time each | Total |
|---|---|---|---|
| LD5 ROOT, ENT6, ENT3 | 1 | 2, 1, 1 | 4 |
| DOWN J5Z | $2n + 1$ | 1 | $2n + 1$ |
| INC6, ST5, LD5, JMP | $n$ | 1, 2, 2, 1 | $6n$ |
| UP J6Z | $n + 1$ | 1 | $n + 1$ |
| LD5, DEC6, ST5, INC3, LD5, JMP | $n$ | 2, 1, 2, 1, 2, 1 | $9n$ |

The sum is $4 + (2n + 1) + 6n + (n + 1) + 9n = 18n + 6$. On the tree $B$ with $n = 10$ the program takes $186u$ and leaves the table OUT equal to $a\ c\ f\ h\ k\ m\ p\ r\ t\ w$; for the empty tree the time is $6$. The time depends on $n$ alone, not on the shape.

The threaded tree makes the stack unnecessary, and the next algorithm is the walk that replaces it.

**Algorithm C2.2.3.1.7 (the inorder successor in a threaded tree, TAOCP Algorithm 2.3.1S).** Input: a node $P$ of a threaded tree. Output: $Q = P\$$.

Node: Algorithm 2.3.1S · Lean: not yet stated

If the right link of $P$ is a thread, it already names the successor. Otherwise the successor is the leftmost node of the right subtree of $P$, which is found by going to the right child and following left links while they are not threads. No stack is needed, since the threads hold the way up.

```text
S1: Q := RLINK(P).  If RTAG(P) = 1, stop.
S2: while LTAG(Q) = 0:  Q := LLINK(Q).
```

The correctness is a matter of reading the definition. After S1 with $\mathrm{RTAG}(P) = 0$, the node $Q$ is the root of the right subtree of $P$. In each pass of S2, $Q$ is the root of a subtree whose first node in inorder is $P\$$, and the first node of a subtree is its leftmost node. The loop stops when $Q$ has no left subtree, so $Q$ is the leftmost node of the right subtree, and this is $P\$$ by the definition of inorder. If $\mathrm{RTAG}(P) = 1$, the thread is $P\$$ by the definition of a threaded tree. The loop ends because each pass goes down one level of a finite tree.

To traverse the whole tree, apply the algorithm repeatedly, starting with $P$ = HEAD. The head has a real right link to itself, so S1 gives $Q$ = HEAD, and S2 walks down the left links from the head to the leftmost node. The last node has the thread HEAD, and the traversal stops. The table gives, for each $P$, the tag, the first value of $Q$, the number of passes of S2 that move $Q$, and the result.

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

The $11$ calls make $4 + 1 + 1 = 6$ left moves in all. Four of them are the descent from the head through $m$, $f$ and $c$ to $a$, and the nodes $f$ and $m$ give one move each, to $h$ and to $p$. The output is $a\ c\ f\ h\ k\ m\ p\ r\ t\ w$.

The left moves explain why the walk is cheap on average. A left move follows a left link that is not a thread, and in a full traversal each such link is followed exactly once, because it lies on the left chain that starts in a right child or in the head, and on no other chain. These links are those of the nodes with a left subtree and the left link of the head. A tree with $n$ nodes has $n + 1$ null links. Let $a$ be the number of nodes with an empty right subtree and $b$ the number with an empty left subtree, so $a + b = n + 1$. The nodes with a left subtree number $n - b = a - 1$, so the whole traversal has $a$ left moves, and $a \le n$. So the left moves average less than $1$ for each call.

The same walk in MIX shows the saving in time as well as in space.

**Program C2.2.3.1.8 (Algorithm S in MIX, TAOCP Program 2.3.1S).** The nodes have the words LLINKT at $P$ and RLINKT at $P + 1$, where a negative word is a thread and its absolute value is an address. The symbol HEAD is the address of the head. The visit stores the node address in OUT, as in the program above.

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

The register rI5 holds $P$, and rI6 holds the link word just read. After the loop at SEEK, rI5 is the leftmost node, which is $P\$$, and rI4 tests for the end.

To count the executions, let $a$ be as above. There are $n + 1$ calls, one for each node and a last one for the head, and the thread case occurs for the $a$ nodes with $\mathrm{RTAG} = 1$, leaving $n + 1 - a$ calls that find a real right link. Each of these enters SEEK once, and the jump back to SEEK happens once for each of the $a$ real left links followed, as counted in the discussion of the algorithm, so SEEK runs $(n + 1 - a) + a = n + 1$ times in all.

| Line | Times | Time each | Total |
|---|---|---|---|
| ENT5, ENT3 | 1 | 1, 1 | 2 |
| LOOP LD6, J6N | $n + 1$ | 2, 1 | $3(n + 1)$ |
| SEEK ENT5, LD6, J6P | $n + 1$ | 1, 2, 1 | $4(n + 1)$ |
| JMP GOT | $n + 1 - a$ | 1 | $n + 1 - a$ |
| THR ENN5 | $a$ | 1 | $a$ |
| GOT ENT4, J4Z | $n + 1$ | 1, 1 | $2(n + 1)$ |
| ST5, INC3, JMP LOOP | $n$ | 2, 1, 1 | $4n$ |

The sum is $2 + 9(n + 1) + (n + 1) + 4n = 14n + 12$, because the two terms in $a$ cancel. For the tree $B$ the program takes $14 \cdot 10 + 12 = 152u$, and for the empty tree $12u$. So the threaded walk takes $14n + 12$ and the walk with a stack takes $18n + 6$; since $14n + 12 < 18n + 6$ exactly when $n \ge 2$, the threaded walk is faster for every tree with two or more nodes, and it needs no stack area.

Threads have to be maintained when the tree changes, and insertion is the operation that shows how.

**Algorithm C2.2.3.1.9 (insertion into a threaded tree, TAOCP Algorithm 2.3.1I).** Input: a node $P$ of a threaded tree and a new node $Q$. Output: $Q$ is the right child of $P$. If $P$ had a right subtree, that subtree becomes the right subtree of $Q$.

Node: Algorithm 2.3.1I · Lean: not yet stated

The new node takes the place of the old right link of $P$, so it inherits that tag and link. Then $Q$ points back to $P$ by a left thread, since $P$ is the predecessor of $Q$ in inorder. If $Q$ now has a real right subtree, the leftmost node of that subtree had a left thread to $P$, and the thread must now point to $Q$.

```text
I1: RLINK(Q) := RLINK(P);  RTAG(Q) := RTAG(P);
    RLINK(P) := Q;  RTAG(P) := 0;
    LLINK(Q) := P;  LTAG(Q) := 1.
I2: if RTAG(Q) = 0:  R := Q$ (by Algorithm S);  LLINK(R) := Q.
```

After the algorithm, the tree is threaded in the sense of the definition, and the inorder list is the old list with $Q$ inserted directly after $P$. Step I1 gives $Q$ the old right data of $P$, so the nodes that were after $P$ are now after $Q$, and the thread of $Q$ names its predecessor $P$. If the old right link was a thread, it names the old successor of $P$, which is now the successor of $Q$, so the thread is correct for $Q$; and no other thread named $P$ as predecessor, because the old successor of $P$ has a left subtree, which contains $P$. If the old right link was real, the first node $R$ of the old right subtree had $\mathrm{LLINK}(R) = P$ as a thread, and now its predecessor is $Q$; step I2 fixes this thread. By Algorithm S, $Q\$$ is $R$, since the left chain of the right subtree of $Q$ is unchanged and the thread of $R$ is not read. No other thread changes.

Two runs show the two cases. In the first, $P = h$ has the right thread to $k$, and the new node $Q = j$ has the address $104$. Step I1 sets $\mathrm{RLINK}(j) = -56$ (a thread to $k$), $\mathrm{RLINK}(h) = 104$ (real) and $\mathrm{LLINK}(j) = -32$ (a thread to $h$). Step I2 does nothing, since $\mathrm{RTAG}(j) = 1$. The inorder list is now $a\ c\ f\ h\ j\ k\ m\ p\ r\ t\ w$.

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

Step I1 takes a fixed number of operations, and step I2 follows the left chain of the right subtree, so its time is the length of that chain plus a constant. Insertion in a threaded tree is thus a little slower than in a plain tree, which is the price of the faster walk.

The test for similar trees needs a fact about the preorder that is easy to state with the bits $\ell$ and $r$ that say whether the subtrees of a node are present.

**Lemma C2.2.3.1.10 (a sum along the preorder, TAOCP Lemma 2.3.1P).** Let a nonempty binary tree have the nodes $u_1, \ldots, u_n$ in preorder. For a node $u$ let $\ell(u) = 1$ if the left subtree of $u$ is not empty and $0$ otherwise, and $r(u) = 1$ if the right subtree is not empty and $0$ otherwise. Let $f(u) = \ell(u) + r(u) - 1$. Then $f(u_1) + \cdots + f(u_n) = -1$, and $f(u_1) + \cdots + f(u_k) \ge 0$ for $1 \le k < n$.

Node: Lemma 2.3.1P · Lean: not yet stated

The value $f(u)$ is the number of waiting subtrees that $u$ adds to the stack of subtrees still to be read, minus the one that $u$ itself closes. So the lemma says that the preorder walk with waiting subtrees never runs out of work before the end, and it runs out exactly at the last node. The proof is an induction on $n$ that splits at the root.

For the tree $B$ the nodes in preorder are $m\ f\ c\ a\ k\ h\ r\ p\ t\ w$. The values of $\ell$ are $1,1,1,0,1,0,1,0,0,0$ and those of $r$ are $1,1,0,0,0,0,1,0,1,0$. So $f$ is $1,1,0,-1,0,-1,1,-1,0,-1$, and the sums of the first $k$ values are $1,2,2,1,1,0,1,0,0,-1$. The last sum is $-1$, and the other nine are not negative.

*Proof.* For $n = 1$ the node has no subtree, so $f = -1$. Let $n > 1$ and let the root be $u_1$. There are two cases. First, the root has only one subtree. Then $f(u_1) = 0$, and $u_2, \ldots, u_n$ is the preorder of that subtree. By induction its sum is $-1$ and its proper prefix sums are not negative, and adding $f(u_1) = 0$ changes nothing. Second, the root has two subtrees, with $n_l$ and $n_r$ nodes. Then $f(u_1) = 1$. The nodes $u_2, \ldots, u_{n_l + 1}$ are the left subtree in preorder. Its sum is $-1$, and its proper prefix sums are not negative, so the prefix sums of the whole list at the positions $1, \ldots, n_l$ are at least $1$, and at the position $n_l + 1$ the sum is $1 - 1 = 0$. The next nodes are the right subtree. Its prefix sums are not negative and its total is $-1$, so the sums of the whole list at these positions are not negative, and the final sum is $0 - 1 = -1$. $\square$ In the second case the first position $k$ where the prefix sum is $0$ is $n_l + 1$, the last node of the left subtree. The next theorem uses this fact.

**Theorem C2.2.3.1.11 (similarity by preorder, TAOCP Theorem 2.3.1A).** Let $T$ and $T'$ be binary trees with the nodes $u_1, \ldots, u_n$ and $u'_1, \ldots, u'_{n'}$ in preorder. Then $T$ and $T'$ are similar if and only if $n = n'$ and $\ell(u_j) = \ell(u'_j)$ and $r(u_j) = r(u'_j)$ for $1 \le j \le n$. The trees are equivalent if and only if in addition $\mathrm{info}(u_j) = \mathrm{info}(u'_j)$ for all $j$.

Node: Theorem 2.3.1A · Lean: not yet stated

So a binary tree is fixed, up to its labels, by two rows of bits read in preorder. The bits $\ell$ and $r$ are the complements of the tags LTAG and RTAG of a threaded tree, so two threaded trees are tested for similarity or equivalence by one walk in preorder that compares the tags and the info fields. The rows also count the shapes. Of the $4^n$ pairs of rows of length $n$, those that satisfy the lemma number $1, 2, 5, 14, 42, 132, 429, 1430$ for $n = 1, \ldots, 8$, the numbers of binary trees with $n$ nodes.

Take $B$ and a tree $B'$ with the same shape and the letters $1$ to $10$ in preorder. The rows of bits are the same for the two, so they are similar, but they are not equivalent. Now change one node of $B$, for example by giving $a$ a right child. The rows then differ at position $4$ of the preorder, so the trees are not similar.

The idea of the proof is that the rows determine how a tree splits at its root: the lemma locates the end of the left subtree from the rows alone, and then induction handles the two halves.

*Proof.* If the trees are similar, then corresponding nodes stand at the same place in preorder, since the order depends only on the shape, so $n = n'$ and the bits agree. For the converse, assume the rows agree, and use induction on $n$. For $n = 0$ both trees are empty. Let $n > 0$. The roots are $u_1$ and $u'_1$, and their bits are equal. If $\ell(u_1) = 0$, both left subtrees are empty. If $\ell(u_1) = 1$ and $r(u_1) = 0$, the left subtrees have $n - 1$ nodes in both trees. If $\ell(u_1) = r(u_1) = 1$, then by the proof of the lemma the left subtree has $k - 1$ nodes, where $k$ is the least positive index with $f(u_1) + \cdots + f(u_k) = 0$. This index depends only on the rows, which agree. In all three cases the left subtrees have the same number $n_l$ of nodes, and the right subtrees have $n - 1 - n_l$ nodes. The nodes of the left subtrees are at the same positions $2, \ldots, n_l + 1$ in both lists, and the rows of these nodes agree. By induction the left subtrees are similar, and so are the right subtrees. So $T$ and $T'$ are similar. For equivalence, the infos at the same positions give equal infos of the corresponding nodes. $\square$

The last algorithm of the section builds a new tree equivalent to a given one, and the preorder walk of the similarity test suggests how.

**Algorithm C2.2.3.1.12 (copy a binary tree, TAOCP Algorithm 2.3.1C).** Input: the pointer $T$ of a binary tree in the memory form above. Output: the root of a new tree of new nodes that is equivalent to $T$.

Node: Algorithm 2.3.1C · Lean: not yet stated

The idea is to walk the old tree in preorder with a pointer $P$, and to build the new tree with a pointer $Q$ that stays one step behind: at each step $Q$ is the copy of $P$. If the walk goes down the left side first, the right child of $P$ cannot be copied yet, so the pair (right child of $P$, $Q$) goes on a stack. The version below uses a plain tree and an explicit stack for the waiting right subtrees, instead of the preorder successors $P*$ and $Q*$ of threaded trees.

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

At each entry to C2, $Q$ is the copy of $P$ with the info copied and the links null so far. The old nodes before $P$ in preorder have copies, and the new nodes are exactly these copies together with $Q$, linked in the same way as the old ones, except for the right links of the stack. The stack holds a pair $(\mathrm{RLINK}(u), \text{copy of } u)$ for each ancestor $u$ of $P$ that has $P$ in its left subtree and a nonempty right subtree, with the deepest on top.

*Proof.* At the first entry, $P = T$ has no ancestor, and the stack is empty. Step C2 may push the pair of $P$ itself. If $P$ has a left child, the new $P$ is that child. Its ancestors with the child in their left subtree are the old ones and the old $P$, and the old $P$ is on the stack if it has a right child, so the statement holds. If $P$ has no left child, step C3 pops the pair of the deepest ancestor $u$ with a waiting right subtree. The node $\mathrm{RLINK}(u)$ is the next node of the preorder, since the nodes between $P$ and it in preorder are the left subtree of $u$, which is finished. Its ancestors with it in their left subtree are those under $u$ in the stack, so the statement holds again. Step C1 copies the root, and each pass but the last moves $P$ to the next node in preorder and makes its copy, so after $n - 1$ passes all $n$ nodes are copied and $P$ is the last node in preorder. That node has no left child, and no node after it waits on the stack, so the $n$th pass finds the stack empty and stops. $\square$

The run on $B$ takes the new nodes from the addresses $200, 204, 208, \ldots$ in this order. The table gives, for each pass, the pair $(P, Q)$ at the entry to C2, the action of C2 or C3, and the stack after the pass.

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

Step C1 made the node $200$ for $m$, and the first nine passes made the nine nodes $204$ to $236$. The new tree has the same links as $B$ with the new addresses, so it is equivalent to $B$, and its preorder is $m\ f\ c\ a\ k\ h\ r\ p\ t\ w$ again. There are $4$ pushes, one for each of the nodes $m$, $f$, $r$ and $t$ that have a right subtree, and $4$ pops, and C3 finds an empty stack at pass $10$. The stack held at most $2$ pairs.

The cost follows the same counts as for the walks above. Step C2 runs $n$ times. With $a$ the number of nodes with an empty right subtree, the test for the left child succeeds for the $a - 1$ nodes with a left subtree, and C3 is reached on the other $n - a + 1$ passes. The pushes number $n - a$, one for each node with a right subtree, and so do the pops, since C3 pops once on each pass but the last. Hence the time is linear in $n$, and the stack holds at most one pair for each ancestor of the current node.

### The exercises

Start with Exercises 1 and 2, which only follow links and list the orders of a small tree, and then Exercises 4, 5 and 7, which relate the orders to one another and ask how much of the tree they determine; Exercise 8 pushes that question to trees in which two orders coincide. Exercises 9, 10 and 11 analyse Algorithm T: the count of each step, the largest stack, and its average over all trees, the last being the hardest problem of the section. Exercises 12 and 13, which turn Algorithm T into a preorder and a postorder walk, test the proof of its invariant. Exercise 14 counts null links, and Exercises 15 to 19 ask for rules and algorithms on threaded trees, among them the preorder and postorder successors. Exercises 20 to 22 change the stack of Program T into a linked list and remove it altogether, at the price of changing links during the walk. Exercises 23, 32 and 33 are variations on Algorithm I, and Exercises 30, 31 and 34 thread, erase and detach threaded trees. Exercise 24 asks whether Theorem 2.3.1A survives a change of order, Exercises 25 to 27 and 36 define an order on trees that extends similarity and ask for its properties, Exercises 28 and 29 concern Algorithm C, and Exercises 35 and 37 are open ended, on trees with more branches and on representations that need fewer than $2n$ words. The solutions are in volume X1.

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

### Lean

The Lean files do not reach Section 2.3.1, so nothing here is stated formally. A model can start from the binary trees of Mathlib, each of which is either empty or a node with a label and a left and a right subtree, which is Definition C2.2.3.5 with a label at each node. The three orders are then structural recursion on this type, and the statement that each order lists each node once is an induction on the tree. The algorithms with a stack and the threaded forms need a model of memory with addresses and links, which is a larger step and is left out.

### Notes and history

The three orders are old, and their names come from the position of the root in the list. The threaded tree dates from 1960. The MIX programs above are written with the registers and timings of Section 1.3, and their times are exact counts. The difference between $18n + 6$ and $14n + 12$ is small, and the main saving of the threaded tree is the stack area.
