---
title: Sequential forms, equivalence classes and polynomial trees
follows: "2.3.3"
nodes: [2.3.3-(3), 2.3.3-(4), 2.3.3-(5), 2.3.3-(6), 2.3.3-(7), 2.3.3-(8), 2.3.3-(9), 2.3.3-(10), 2.3.3-def-triple, 2.3.3-(12), 2.3.3-(15), 2.3.3-def-ring, Algorithm 2.3.3F, Algorithm 2.3.3E, Algorithm 2.3.3A]
sources: [Knu97]
reads_with: []
requires: [C2.3.2, C2.2.4]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Sequential forms, equivalence classes and polynomial trees

### Overview

The binary tree of Section 2.3.2 stores a forest with two links in each node, LLINK to the first child and RLINK to the next sibling. Section 2.3.3 of TAOCP asks what else a program can do. If the nodes are listed in a well chosen order, the order itself says where the children are, and one link or even both can be dropped. If the program must climb, a link to the parent can be added, and if it must cycle, circular links in both directions. Three algorithms then put these forms to work: Algorithm F evaluates a function at every node from a list in postorder, Algorithm E keeps equivalence classes in a forest of parent links, and Algorithm A adds polynomials in several variables stored as trees with four links in each node. The section rests on the forest, preorder and postorder of Sections 2.3 and 2.3.1, the binary tree of Section 2.3.2 and the circular lists of Section 2.2.4.

### The ideas

Start with preorder. A forest in preorder has each subtree in one block, so the first child of a node, when it has one, is simply the next node; LLINK is not needed, and one bit LTAG says whether the node has a child. The other link, RLINK, jumps over the subtree. Whoever knows where each subtree ends knows RLINK, so the order and a few bits per node store the whole forest.

Each of four orders saves links in its own way. Preorder and family order keep one link and drop the other; family order and level order go further and put the children of one node together in a block; and postorder with degrees stores for each node the number of its children, after which no link is needed at all.

That last form turns a recursion into a loop. To evaluate a function that depends on the children of a node, list the nodes in postorder with their degrees and scan. Each node removes the values of its $d$ children from the top of a stack and puts one value back, so the stack is the only memory the scan needs.

Parent links alone are a different bargain. A forest that has a PARENT link in each node and nothing else cannot answer most questions about children, but it answers one question well: do two nodes lie below the same root? That is exactly the question of equivalence classes. Merging two classes costs one assignment, and the test is a walk to the root.

Several variables make a tree too. A polynomial in $z$ whose coefficients are polynomials in $y$, whose coefficients are polynomials in $x$, is a tree of rows, and the sum of two such polynomials is a merge of rows, level by level. With four links in each node, left, right, up and down, a program walks a row in both directions and climbs back to the level above.

### Definitions, results and proofs

The sequential forms need a forest to be tried on. All of them below use the same one of nine nodes, written $a(b, c(d, e)), f(g(h), i)$. The first tree has root $a$ with children $b, c$, and $c$ has children $d, e$. The second tree has root $f$ with children $g, i$, and $g$ has the child $h$.

```text
   a              f
  / \            / \
 b   c          g   i
    / \         |
   d   e        h
```

The binary tree of this forest has LLINK to the first child and RLINK to the next sibling or to the next root. Its links are these: $a$ has LLINK $b$ and RLINK $f$; $b$ has RLINK $c$; $c$ has LLINK $d$; $d$ has RLINK $e$; $f$ has LLINK $g$; $g$ has LLINK $h$ and RLINK $i$. The other links are null.

Preorder is the first order to try, because in it the left subtree of a binary tree follows its node at once.

**Definition C2.2.3.3.1 (the preorder sequential form, TAOCP eq. 2.3.3(3)).** List the nodes of the forest in preorder, at the positions $1, \ldots, n$. Each node has INFO, an RLINK that holds a position or $0$ for $\Lambda$, and a bit LTAG with LTAG $= 1$ for a node with no child. LLINK is not stored: it is the next position when LTAG $= 0$, and $\Lambda$ when LTAG $= 1$.

Node: 2.3.3-(3) · Lean: not yet stated

The first child is at the next position because the left subtree of a node follows the node in preorder. The nodes between a node $x$ and RLINK$(x)$ are exactly the descendants of $x$. For the forest above the form is the following table.

| position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| INFO | $a$ | $b$ | $c$ | $d$ | $e$ | $f$ | $g$ | $h$ | $i$ |
| RLINK | 6 | 3 | 0 | 5 | 0 | 0 | 9 | 0 | 0 |
| LTAG | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |

The arrows $1 \to 6$, $2 \to 3$, $4 \to 5$, $7 \to 9$ never cross: each pair is nested or disjoint, since all nodes between $x$ and RLINK$(x)$ belong to the left subtree of $x$ and no arrow leaves it.

Can the RLINK row itself be dropped in favour of a bit? It can, at the price of a stack.

**Definition C2.2.3.3.2 (the form with two tags, TAOCP eq. 2.3.3(4)).** Keep INFO, LTAG and a bit RTAG with RTAG $= 1$ when RLINK $= \Lambda$. Drop RLINK.

Node: 2.3.3-(4) · Lean: not yet stated

The tags are enough to rebuild all RLINK values. Scan the positions $1, \ldots, n$. At a position $i$ with RTAG $= 0$, push $i$. Then, if LTAG $= 1$, pop the top position $j$ and set RLINK$(j) \leftarrow i + 1$. When the stack is empty at a pop, the scan is at the last node of the forest and nothing is set. The reason is that a node with LTAG $= 1$ ends the subtree of the most recent node that still waits for its sibling.

*Proof.* The idea is to say exactly what the stack holds. After the push at position $i$, the stack holds the nodes $x \le i$ with RTAG$(x) = 0$ whose RLINK is not yet set. Such a node is $i$ itself or an ancestor of $i$, and the deepest is on top. Let $i$ have LTAG $= 1$. Then $i$ is the last node of its own subtree. Consider the chain that starts with $i$ and goes up to the parent as long as the current node is the last child of its parent. The subtrees of all nodes of the chain end at $i$. Each node of the chain, except the top one, is the last child of its family, so it has RTAG $= 1$. The top node has a later sibling, so RTAG $= 0$, or it is the last root, and then no node of the chain has RTAG $= 0$ and nothing on the stack ends here. In the first case the top node of the chain is the deepest node of the stack whose subtree ends at $i$, and it is on top of the stack, since any deeper node of the stack would belong to the chain. Its RLINK is the position after its subtree, which is $i + 1$, so the pop sets the right value. The nodes that stay on the stack have their subtrees beyond $i$, which keeps the description true for position $i + 1$. $\square$

For the forest above, RTAG $= 0, 0, 1, 0, 1, 1, 0, 1, 1$, and the stack evolves as follows.

| position | node | RTAG | LTAG | stack after the position | RLINK set |
|---|---|---|---|---|---|
| 1 | $a$ | 0 | 0 | 1 | |
| 2 | $b$ | 0 | 1 | 1 | RLINK(2) = 3 |
| 3 | $c$ | 1 | 0 | 1 | |
| 4 | $d$ | 0 | 1 | 1 | RLINK(4) = 5 |
| 5 | $e$ | 1 | 1 | empty | RLINK(1) = 6 |
| 6 | $f$ | 1 | 0 | empty | |
| 7 | $g$ | 0 | 0 | 7 | |
| 8 | $h$ | 1 | 1 | empty | RLINK(7) = 9 |
| 9 | $i$ | 1 | 1 | empty | none, end |

The four values $3, 5, 6, 9$ agree with the RLINK row above.

A different way to spare the tag: store for each node the position where its block of descendants ends.

**Definition C2.2.3.3.3 (the SCOPE form, TAOCP eq. 2.3.3(5)).** Replace RLINK by SCOPE$(x)$, the position after the last descendant of $x$.

Node: 2.3.3-(5) · Lean: not yet stated

The block of $x$ and its descendants is the positions from $x$ to SCOPE$(x) - 1$. A node is terminal exactly when SCOPE$(x) = x + 1$, so LTAG is not needed, and the number of descendants is SCOPE$(x) - x - 1$. For the forest above, SCOPE $= 6, 3, 6, 5, 6, 10, 9, 9, 10$ and the numbers of descendants are $4, 0, 2, 0, 0, 3, 1, 0, 0$. The node $c$ at position 3 has SCOPE $6$, so its block is the positions $3, 4, 5$, which hold $c, d, e$.

Instead of a field, the jump can be a node of its own.

**Definition C2.2.3.3.4 (the form with link nodes, TAOCP eq. 2.3.3(6)).** Remove RLINK from each node. Before each node that had a non null RLINK, insert a link node $*$ that holds the target of that RLINK.

Node: 2.3.3-(6) · Lean: not yet stated

The sequence now works like a program with jumps: a reader that meets a link node follows it to find the sibling. A link node costs a word, but the ordinary nodes lose a field, and there are fewer link nodes than nodes, since only the nodes with a sibling or a following root need one. The forest above has four nodes with a non null RLINK, namely $a$, $b$, $d$ and $g$, so the sequence has $9 + 4 = 13$ words:

```text
*->f  a  *->c  b  c  *->e  d  e  f  *->i  g  h  i
```

The first link node jumps over the whole first tree, to $f$. The second one, before $b$, jumps over $b$ to $c$. The third, before $d$, goes to $e$, and the fourth, before $g$, goes to $i$.

Preorder lists a family spread over the whole subtree of its first member. Listing the families as blocks gives another form.

**Definition C2.2.3.3.5 (the family order, TAOCP eq. 2.3.3(7)).** The family order of a forest is defined by recursion: list the root of the first tree, then the family order of the rest of the forest, then the family order of the subtrees of the first root. It lists all roots first. Then it lists the families, each one in a block.

Node: 2.3.3-(7) · Lean: not yet stated

Each block is the family of one node, in the order of the nodes, so two tags suffice: RTAG marks the last node of a family, and LTAG says whether a node has a family at all, since the family of a terminal node is empty. The next block always belongs to the most recently listed node whose children are not yet listed, so the blocks come out as from a stack, and that is why the family order of a forest turns out to be the reverse of the postorder of its binary tree. For the forest above the family order is $a, f, g, i, h, b, c, d, e$, with the blocks $[a, f]$, $[g, i]$, $[h]$, $[b, c]$, $[d, e]$. The postorder of the binary tree lists the left subtree, the right subtree, then the root, and reversed it gives the same nine names.

| position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| INFO | $a$ | $f$ | $g$ | $i$ | $h$ | $b$ | $c$ | $d$ | $e$ |
| RTAG | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 1 |
| LTAG | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |

**Definition C2.2.3.3.6 (the level order, TAOCP eq. 2.3.3(8)).** List the nodes level by level, from left to right in a level. The families are in the order of their parents, as in a queue.

Node: 2.3.3-(8) · Lean: not yet stated

Family order takes the next family from a stack, and level order takes it from a queue; each is a sequential analog for trees of a linear list. For the forest above the level order is $a, f, b, c, g, i, d, e, h$, with the families $[a, f]$, $[b, c]$, $[g, i]$, $[d, e]$, $[h]$. Whether LLINK can be rebuilt from the tags in this order is Exercise 2.3.3-1.

**Definition C2.2.3.3.7 (postorder with degrees, TAOCP eq. 2.3.3(9)).** List the nodes in postorder. Store for each node its INFO and its degree, the number of its children.

Node: 2.3.3-(9) · Lean: not yet stated

This list determines the forest. A scan with a stack of subtrees rebuilds it: a node of degree $d$ takes the top $d$ trees of the stack as its children, in order, and goes on the stack as one tree. Algorithm F below runs on this form, and the same idea in preorder, scanned from right to left, is Exercise 2.3.3-2. The postorder of the forest above is $b, d, e, c, a, h, g, i, f$ with degrees $0, 0, 0, 2, 2, 0, 1, 0, 2$. The degrees add up to $7 = 9 - 2$, because every node except the two roots is a child of exactly one node.

A last sequential idea moves the information out of the interior of the forest.

**Definition C2.2.3.3.8 (information in terminal nodes, TAOCP eq. 2.3.3(10)).** Move the INFO of each nonterminal node into a new terminal child. The forest then has all its information in terminal nodes. In the binary tree, a node uses LLINK or INFO, never both, so one field with a tag can hold either.

Node: 2.3.3-(10) · Lean: not yet stated

A forest of $n$ nodes with $m$ terminal ones becomes one of $n + (n - m) = 2n - m$ nodes, and each new node needs an RLINK, so the saving in LLINK fields is paid back by new RLINK fields. Exercise 2.3.3-4 asks for the exact balance. For the forest above, $n = 9$ and $m = 5$ (the nodes $b, d, e, h, i$), so the new forest has $2 \cdot 9 - 5 = 13$ nodes.

The forms so far only go down the tree. A program that must also go up needs one more link.

**Definition C2.2.3.3.9 (the triply linked tree, TAOCP Fig. 26).** A triply linked tree has in each node the links LCHILD, RLINK and PARENT. LCHILD is the first child, RLINK is the next sibling, and PARENT is the parent.

Node: 2.3.3-def-triple · Lean: not yet stated

The first two links are the binary tree, and the third lets a program go up. A threaded tree reaches the same goal in a different way, and Exercise 2.3.3-5 asks whether the two are useful together. Exercise 2.3.3-6 builds the two other links from the PARENT links alone. In the forest above, PARENT $= \Lambda, a, a, c, c, \Lambda, f, g, f$ for $a, \ldots, i$. The triple of $c$ is LCHILD $= d$, RLINK $= \Lambda$, PARENT $= a$, and the triple of $i$ is LCHILD $= \Lambda$, RLINK $= \Lambda$, PARENT $= f$.

If the PARENT link is the only one kept, what can still be done? The answer is the problem of equivalence classes, which needs a definition first.

**Definition C2.2.3.3.10 (equivalence relation and classes, TAOCP eqs. 2.3.3(11) and (12)).** A relation $\equiv$ on a set $S$ is an equivalence relation when it is reflexive, symmetric and transitive. It divides $S$ into disjoint classes, and $x \equiv y$ exactly when $x$ and $y$ lie in the same class. Given a list of pairs, the classes of the smallest equivalence relation that contains them are the classes that the pairs prove.

Node: 2.3.3-(12) · Lean: not yet stated

The class of $x$ is the set of $y$ that a chain $x = x_0, x_1, \ldots, x_r = y$ reaches, where each step is a given pair in one direction or the other; in other words, the classes are the connected parts of the graph with the given pairs as edges. Let $S = \{1, \ldots, 8\}$ and let the pairs be $3 \equiv 6$, $1 \equiv 4$, $8 \equiv 3$, $2 \equiv 5$, $5 \equiv 4$, $6 \equiv 8$, $7 \equiv 2$. The pairs $3 \equiv 6$ and $8 \equiv 3$ already give $6 \equiv 8$, so the pair $6 \equiv 8$ adds nothing. The classes are $\{1, 2, 4, 5, 7\}$ and $\{3, 6, 8\}$.

**Definition C2.2.3.3.11 (the PARENT table of a forest, TAOCP eq. 2.3.3(15)).** For a set $\{1, \ldots, n\}$ the table PARENT$[1..n]$ holds, for each $k$, the parent of $k$ in an oriented forest, or $0$ for a root.

Node: 2.3.3-(15) · Lean: not yet stated

The table is the whole forest. Two elements lie in one tree exactly when they have the same root, and the walk $k \leftarrow \mathrm{PARENT}[k]$ finds the root in at most $n - 1$ steps, since it climbs a tree of $n$ nodes. The table $[4, 5, 6, 0, 4, 0, 4, 6]$ for $k = 1, \ldots, 8$ has the roots $4$ and $6$. The walk from $2$ is $2, 5, 4$, which takes two steps, and the walk from $8$ is $8, 6$.

**Definition C2.2.3.3.12 (ring structure, TAOCP Fig. 27).** A ring structure is a binary tree in which both LLINK and RLINK are circular: the last node of each chain links back to the first.

Node: 2.3.3-def-ring · Lean: not yet stated

In Section 2.2 a list can end in three ways: with $\Lambda$, in a circle, or doubly linked. A binary tree has two link directions, so it has $3 \times 3 = 9$ ways to end its links, and the plain binary tree with $\Lambda$ in both directions is one of them. The ring structure takes the circle both ways, and the right choice depends on which insertions, deletions and traversals the program does. In the forest above the family of $a$ is $b, c$. In the ring form RLINK$(c) = b$, so a walk from $b$ by RLINK visits $b, c$ and stops at $b$ again. The roots $a, f$ form a ring in the same way, with RLINK$(f) = a$.

### Algorithms and programs

The three algorithms of the section each use one of these forms, and the first uses the stack that postorder with degrees invites.

**Algorithm C2.2.3.3.13 (evaluate a function bottom up, TAOCP Algorithm 2.3.3F).** The input is a forest in postorder with degrees and a function $f$ whose value at a node depends on the node and on the values of $f$ at its children. The output is the value of $f$ at every node, and the final stack holds the values at the roots.

Node: Algorithm 2.3.3F · Lean: not yet stated

Scan the list from left to right with a stack of values. A node of degree $d$ finds the values of its $d$ children on top of the stack, in the order of the children. It computes its own value, removes the $d$ values, and puts its value on the stack, so that the tree below each node is replaced by one value.

```text
S := empty stack
for each node x of the list, in order:
    d := DEGREE(x)
    v := f(x, the top d values of S, in the order of the children)
    remove d values from S
    push v on S
at the end, S holds the values of the roots, the first tree at the bottom
```

The invariant says what the stack is at each moment: after the scan of the first $t$ nodes, the stack holds, from bottom to top, the values of $f$ at the roots of the forest formed by the first $t$ nodes, in which each node has its children among those $t$ nodes.

*Proof.* For $t = 0$ the stack is empty and the forest is empty. Suppose that the invariant holds after $t$ nodes and let $x$ be node $t + 1$ with degree $d$. In postorder, the children of $x$ come just before $x$ as the roots of the last $d$ trees of the forest of the first $t$ nodes. These are the top $d$ values of the stack. The algorithm replaces them by one value, the value at $x$, which is the new root of a tree that contains them. The other roots are unchanged. This is the forest of the first $t + 1$ nodes. Since the list is a postorder with the correct degrees, there are always at least $d$ values on the stack. After all $n$ nodes the forest is the whole forest, and the stack holds the values at its roots. $\square$

Let $f$ be the size of the subtree, $f(x) = 1 + {}$the sum of the values of the children, and run on the postorder of the forest above. The column S shows the stack after the node, from bottom to top.

| node | degree | values taken | $f$ | S |
|---|---|---|---|---|
| $b$ | 0 | none | 1 | 1 |
| $d$ | 0 | none | 1 | 1, 1 |
| $e$ | 0 | none | 1 | 1, 1, 1 |
| $c$ | 2 | 1, 1 | 3 | 1, 3 |
| $a$ | 2 | 1, 3 | 5 | 5 |
| $h$ | 0 | none | 1 | 5, 1 |
| $g$ | 1 | 1 | 2 | 5, 2 |
| $i$ | 0 | none | 1 | 5, 2, 1 |
| $f$ | 2 | 2, 1 | 4 | 5, 4 |

The final stack holds the sizes $5$ and $4$ of the two trees. Another $f$ gives other information from the same scan: with $f(x) = 1 + {}$the maximum of the values of the children, and $0$ for a leaf, the heights come out, and the stack ends as $2, 2$, with $a$ of height $2$ and $f$ of height $2$.

Every node is pushed once, and the pops remove $n - m$ values in all, where $m$ is the number of trees, since the degrees add up to $n - m$. The stack never holds more than $n$ values; for the forest above it holds at most $3$.

The second algorithm needs no children at all, only parents.

**Algorithm C2.2.3.3.14 (equivalence classes, TAOCP Algorithm 2.3.3E).** The input is $n$ and a sequence of pairs $j \equiv k$ with $1 \le j, k \le n$. The output is the table PARENT, and two elements are equivalent by the pairs if and only if they have the same root.

Node: Algorithm 2.3.3E · Lean: not yet stated

Start with each element as a root. For each pair, walk from $j$ and from $k$ to their roots. If the roots are equal, the pair adds nothing. If not, make one root the child of the other, so that two trees become one.

```text
PARENT[i] := 0 for 1 <= i <= n
for each pair (j, k):
    while PARENT[j] > 0: j := PARENT[j]
    while PARENT[k] > 0: k := PARENT[k]
    if j != k: PARENT[j] := k
```

The invariant is that after each pair, the trees of the forest are the classes of the relation proved by the pairs so far.

*Proof.* At the start each tree is one element, and no pair is read, so the classes are the single elements. Suppose that the invariant holds before a pair $(j, k)$. The walks end at the roots $r_j$ and $r_k$ of the trees that hold $j$ and $k$. If $r_j = r_k$, then $j$ and $k$ are already in one class, and the classes do not change. If $r_j \ne r_k$, the new pair joins the class of $j$ and the class of $k$ into one class, and no other class changes. Setting PARENT$[r_j] \leftarrow r_k$ joins the two trees into one tree, and keeps all other trees. Each walk ends since each step goes one level up and the forest is finite. The forest has no loop, because only a root $r_j$ gets a parent, and that parent $r_k$ lies in another tree. $\square$

Take $n = 8$ and the seven pairs of the example of the definition. The table shows PARENT$[1..8]$ after each pair.

| pair | roots found | steps | action | PARENT after |
|---|---|---|---|---|
| start | | | | 0 0 0 0 0 0 0 0 |
| 3, 6 | 3, 6 | 0 | PARENT[3] := 6 | 0 0 6 0 0 0 0 0 |
| 1, 4 | 1, 4 | 0 | PARENT[1] := 4 | 4 0 6 0 0 0 0 0 |
| 8, 3 | 8, 6 | 1 | PARENT[8] := 6 | 4 0 6 0 0 0 0 6 |
| 2, 5 | 2, 5 | 0 | PARENT[2] := 5 | 4 5 6 0 0 0 0 6 |
| 5, 4 | 5, 4 | 0 | PARENT[5] := 4 | 4 5 6 0 4 0 0 6 |
| 6, 8 | 6, 6 | 1 | none, equal roots | 4 5 6 0 4 0 0 6 |
| 7, 2 | 7, 4 | 2 | PARENT[7] := 4 | 4 5 6 0 4 0 4 6 |

The result is two trees. Root $4$ has the children $1, 5, 7$, and $5$ has the child $2$. Root $6$ has the children $3, 8$.

```text
    4            6
  / | \         / \
 1  5  7       3   8
    |
    2
```

The classes are $\{1, 2, 4, 5, 7\}$ and $\{3, 6, 8\}$, as the example of the definition says. To answer the question "is $j \equiv k$?" afterwards, walk from both elements to their roots and compare them (Exercise 2.3.3-8).

A pair costs one step for each link of the two walks, plus a constant. The number of merges is at most $n - 1$, since each merge lowers the number of trees by one, but the walks themselves can be long. Take the pairs $(1, 2), (1, 3), \ldots, (1, n)$. After $(1, k - 1)$ the elements $1, 2, \ldots, k - 1$ form a chain with $1$ at the bottom, so the walk of the pair $(1, k)$ has $k - 2$ steps. The total is $\sum_{k=3}^{n} (k - 2) = (n - 1)(n - 2) / 2$, which grows as $n^2 / 2$; for $n = 5, 10, 20, 50$ it is $6, 36, 171, 1176$ steps. Exercise 2.3.3-10 asks for a change that avoids this worst case, and Exercise 2.3.3-9 asks for the run on the pairs of the book.

The third algorithm works on the four-link trees of the ideas. Its representation needs some care before the algorithm can be stated.

**Algorithm C2.2.3.3.15 (add polynomials stored as four-link trees, TAOCP Algorithm 2.3.3A).** The input is two polynomial trees $P$ and $Q$ in the form below. The output is the sum, stored in the nodes of $Q$. The tree $P$ is not changed.

Node: Algorithm 2.3.3A · Lean: not yet stated

A polynomial is $\sum_j g_j x^{e_j}$ with $0 = e_0 < e_1 < \cdots < e_r$, where $x$ is a variable, and the $g_j$ are polynomials in variables that come earlier in the alphabet, with $g_1, \ldots, g_r \ne 0$. A constant is a polynomial of its own kind. A node has the fields EXP, CV, UP, DOWN, LEFT and RIGHT. The nodes of one row, the terms $g_j x^{e_j}$ of one polynomial, form a circular list through LEFT and RIGHT, with the term of exponent $0$ as the head and the exponents growing to the right. The node of a term $g_j x^{e_j}$ holds EXP $= e_j$. If $g_j$ is a constant, then DOWN $= \Lambda$ and CV is the constant. If not, CV is the name of the main variable of $g_j$ and DOWN is the head of the row of $g_j$. The UP link of each node in a row points to the node that owns the row, and the UP link of a root is $\Lambda$. A single root node, with EXP $= 0$ and LEFT $=$ RIGHT $=$ itself, stands for the whole polynomial. From the head, RIGHT goes to the smallest positive exponent and LEFT to the largest, as in the book; the procedure below walks a row to the right, in increasing order of the exponents, where the book walks it to the left.

```text
Q = (x^2 + 1) + 2y z         root: CV = z, DOWN -> row of z
 
 row of z :  [exp 0] <-> [exp 1] <-> (circular)
               |            |
 CV,DOWN       x            y
               |            |
 row of x :  [0:1]<->[2:1]  [0:0]<->[1:2]
```

The exponent $0$ term of the row of $y$ has the constant $0$, since $2y$ has no constant term; the row of a polynomial always has at least its head.

The sum is a merge of rows. Let $p$ be a node of $P$ and $q$ a node of $Q$. If $p$ is a constant, add it to the constant at the bottom of the chain $q$, DOWN$(q)$, DOWN of that, and so on, which is the coefficient of the term of degree $0$ in all variables. If $p$ is not a constant, let $v$ be its main variable. Go down from $q$ while the main variable of $q$ is greater than $v$. If $q$ is a constant, or its main variable is less than $v$, push $q$ down: make $q$ the term of exponent $0$ in a new row for $v$. Now both nodes have the main variable $v$, and the two rows are merged: for each term of $p$, in the order of the exponents, find the term of $q$ with the same exponent, or insert a new term of constant $0$, and add the two coefficients by the same method. After the merge, drop each term of $q$ with exponent greater than $0$ that has become the constant $0$. If only the head is left in the row, the row collapses into the node that owns it. The book gives an iterative procedure with the same visits that uses UP to climb back; the version below is recursive.

```text
ADD(p, q):
  if DOWN(p) = null:                       p is a constant
      while DOWN(q) != null: q := DOWN(q)
      CV(q) := CV(q) + CV(p)
      return
  v := CV(p)
  while DOWN(q) != null and CV(q) > v: q := DOWN(q)
  if DOWN(q) = null or CV(q) < v:           push q down
      r := new node, EXP 0, CV(q), DOWN(q), UP = q
      set UP of the nodes in the row DOWN(q) to r
      CV(q) := v;  DOWN(q) := r
  c := DOWN(q)                              head of the row of q
  for each term t of the row of p, in order of EXP, head first:
      while RIGHT(c) != DOWN(q) and EXP(RIGHT(c)) <= EXP(t): c := RIGHT(c)
      if EXP(c) != EXP(t): insert a new node, EXP(t), constant 0, after c; c := it
      ADD(t, c)
      if DOWN(c) = null and CV(c) = 0 and EXP(c) > 0:
          unlink c;  c := its left neighbor
  if the row of q has only the head:
      CV(q) := CV(head);  DOWN(q) := DOWN(head);  fix UP of its row
```

Write $\mathrm{val}(n)$ for the polynomial that a node $n$ stands for. The invariant is the specification of the recursion: a call ADD$(p, q)$ for two polynomial nodes in normal form sets $\mathrm{val}(q) \leftarrow \mathrm{val}(q) + \mathrm{val}(p)$, leaves $P$ unchanged, and leaves the result in normal form, which means that the term of each row with EXP $> 0$ is not the constant $0$, and that no row of one node has the head as its only member.

*Proof.* Induct on the size of $p$. The idea is that every step of the procedure either leaves the value of $q$ alone (the walk down, the push down, the insertion of a zero term, the collapse) or adds one term of $p$ to the matching term of $q$, which is a smaller instance of the same problem. If $p$ is a constant, the sum is the sum with the constant of degree $0$ of $q$ in every variable, which the walk finds. Suppose that $p$ is not a constant. The walk down $q$ does not change the value: when the main variable of $q$ is greater than $v$, the polynomial $p$ has all its variables less than that of $q$, so it adds to the term of exponent $0$ of $q$, which is the head. The push down does not change the value of $q$: the node with exponent $0$ of the new row holds the old $q$, and the new row has only this term. After this, both rows are in the variable $v$. The sum of $\sum_j g_j v^{e_j}$ and $\sum_i h_i v^{f_i}$ is the sum over the exponents $e$ of $(g_e + h_e) v^e$, where a missing term is $0$. The loop does it by induction: it inserts the missing term, as the constant $0$, in the place that keeps the exponents in order. The cursor $c$ only moves right, which is correct since the exponents of $p$ grow. The term with EXP $> 0$ that becomes $0$ is dropped, to keep the normal form. A term of exponent $0$ stays, since it is the head. When only the head is left, the polynomial is $g_0$, and the node takes its place. The collapse keeps the value. By induction, each term of the result is in normal form. The algorithm stops, since each call goes down in $P$ and each loop is on a finite row. $\square$

Let the variables be $x < y < z$, and let
$$P = (4 - x^2) - 2yz + 5z^2, \qquad Q = (1 + x^2) + 2yz.$$
The sum is $5 + 5z^2$. The table shows $Q$ after each term of the row of $z$ in $P$, with a row written as $[\,\text{exp}\!:\!\text{coefficient}\,;\ \ldots]$.

| step | term of $P$ | what happens | $Q$ |
|---|---|---|---|
| start | | | $z^0\!:[x^0\!:1 ; x^2\!:1]\ ;\ z^1\!:[y^0\!:0 ; y^1\!:2]$ |
| 1 | $z^0$: $4 - x^2$ | the row of $x$ is merged: $x^0$ gives $1 + 4 = 5$, $x^2$ gives $1 - 1 = 0$, so that term is unlinked and the row has only the head, which collapses | $z^0\!:5\ ;\ z^1\!:[y^0\!:0 ; y^1\!:2]$ |
| 2 | $z^1$: $-2y$ | the row of $y$ is merged: $y^0$ gives $0$, $y^1$ gives $2 - 2 = 0$, so that term is unlinked and the row collapses to the constant $0$, so the term $z^1$ is unlinked | $z^0\!:5$ |
| 3 | $z^2$: $5$ | the head $z^0$ is the only node, so a new term with exponent $2$ is inserted and gets $0 + 5$ | $z^0\!:5\ ;\ z^2\!:5$ |

The result is $5 + 5z^2$, which a hand sum confirms: $4 - x^2 + 1 + x^2 = 5$, $-2yz + 2yz = 0$ and $5z^2$ stays. This run shows all three kinds of work the algorithm does: a deletion, a collapse and an insertion. The push down needs another input. Add $R = 1 + y$ to the result. The polynomial $R$ has the main variable $y$ and the node $Q$ has the main variable $z$, which is greater, so the walk goes down to the term of exponent $0$ of $Q$, the constant $5$. This is a constant, so it is pushed down: it becomes the exponent $0$ term of a new row in $y$. The row of $R$ is then merged: $y^0$ gives $5 + 1 = 6$, and a new term $y^1$ is inserted with the value $1$. The result is $(6 + y) + 5z^2$.

Each node of $P$ is visited once. In $Q$, each row is walked at most once from its head to the right, since the cursor does not move left. So the time is at most proportional to the number of nodes of $P$, plus the number of nodes of $Q$ in the rows that $P$ touches, plus the length of the walks down, and it does not depend on the rows of $Q$ that $P$ does not reach. That makes the algorithm faster than the addition of circular lists of Section 2.2.4 when $P$ has few terms and $Q$ has many. The proof above covers the cases one by one; as a check on all of them together, on $30000$ pairs of random polynomials in $x, y, z$, each exponent at most $2$, the procedure gives the same sum as the addition of the monomials, keeps the normal form, and leaves $P$ unchanged.

### The exercises

Start with the sequential forms. Exercises 1 and 4 are the first to do, with the tables of this chapter in hand: they ask whether a link is redundant and how many links the forms save. Exercises 2, 17, 18 and 19 are on preorder with degrees, top-down functions, the change from preorder to postorder with degrees, and the numbers of descendants. Exercise 3 turns the differentiation of Section 2.3.2 into a stack method, as Algorithm F does, and Exercises 5 and 6 are on the triply linked tree. Exercises 7 to 11 belong to Algorithm E: classes without a pair, the test, the full run, the worst case and the equivalence declarations of a compiler. Do 7, 8 and 9 before 10 and 11. Exercises 12 to 15 are on Algorithm A, and Exercise 16 proves Algorithm F.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.3.3-1 | 20 | ▶ | K2 | not yet stated | X1, Exercise 2.3.3-1 |
| 2.3.3-2 | 22 |  | K5 | not yet stated | X1, Exercise 2.3.3-2 |
| 2.3.3-3 | 24 | ▶ | K5 | not yet stated | X1, Exercise 2.3.3-3 |
| 2.3.3-4 | 18 |  | K3 | not yet stated | X1, Exercise 2.3.3-4 |
| 2.3.3-5 | 16 |  | informal | not yet stated | X1, Exercise 2.3.3-5 |
| 2.3.3-6 | 24 | ▶ | K5 | not yet stated | X1, Exercise 2.3.3-6 |
| 2.3.3-7 | 15 |  | K3 | not yet stated | X1, Exercise 2.3.3-7 |
| 2.3.3-8 | 15 |  | K5 | not yet stated | X1, Exercise 2.3.3-8 |
| 2.3.3-9 | 20 |  | K3 | not yet stated | X1, Exercise 2.3.3-9 |
| 2.3.3-10 | 28 |  | K5 | not yet stated | X1, Exercise 2.3.3-10 |
| 2.3.3-11 | 24 | ▶ | K5 | not yet stated | X1, Exercise 2.3.3-11 |
| 2.3.3-12 | 21 |  | K2 | not yet stated | X1, Exercise 2.3.3-12 |
| 2.3.3-13 | 29 | M ▶ | K1 | not yet stated | X1, Exercise 2.3.3-13 |
| 2.3.3-14 | 40 |  | K1 | not yet stated | X1, Exercise 2.3.3-14 |
| 2.3.3-15 | 40 |  | K5 | not yet stated | X1, Exercise 2.3.3-15 |
| 2.3.3-16 | 24 | M | K1 | not yet stated | X1, Exercise 2.3.3-16 |
| 2.3.3-17 | 25 | ▶ | K5 | not yet stated | X1, Exercise 2.3.3-17 |
| 2.3.3-18 | 28 | ▶ | K5 | not yet stated | X1, Exercise 2.3.3-18 |
| 2.3.3-19 | 27 | M | K1 | not yet stated | X1, Exercise 2.3.3-19 |

### Lean

The forms and algorithms of this section are not modelled in Lean. A model of Algorithm F would take a list of pairs of an item and a degree, a stack as a list, and a function $f$ on a node and a list of child values, and it would state that the stack after the scan is the list of the values of $f$ on the roots. A model of Algorithm E would take PARENT as a function on a finite type, with a proof that it has no loop, and would state that the roots are the classes of the equivalence relation generated by the pairs; the setoid library of Mathlib supplies that relation and its partition lemmas. Such models would prove correctness only, and leave the step counts of the algorithms, in particular the $n^2/2$ worst case of Algorithm E, to the arguments given here.

### Notes and history

The book credits the equivalence algorithm to M. J. Fischer and B. A. Galler. Level order goes back to G. Salton (Communications of the ACM 5, 1962, pages 103 to 114), and the preorder with degrees to Burks, Warren and Wright (Mathematics of Computation 8, 1954). For refinements of Algorithm E the book points to Section 7.4.1, and for another way to store polynomials to Chapter 8. The $n^2/2$ worst case of Algorithm E is the reason for the exercise on better trees.
