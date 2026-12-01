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

The binary tree of Section 2.3.2 stores a forest with two links in each node, LLINK to the first child and RLINK to the next sibling. Section 2.3.3 of TAOCP asks what else a program can do. It lists the nodes of the forest in one of four orders, so that the order replaces some of the links. It moves the information to the terminal nodes, it adds a link to the parent, and it uses circular links in both directions. It then gives three algorithms: Algorithm F evaluates a function on all nodes from a list in postorder, Algorithm E keeps equivalence classes in a forest of parent links, and Algorithm A adds polynomials in several variables that are stored as trees with four links in each node. The section uses the definitions of forest, preorder and postorder of Sections 2.3 and 2.3.1, the binary tree of Section 2.3.2 and the circular lists of Section 2.2.4.

### The ideas

**The order of the nodes can replace links.** A forest in preorder has each subtree in one block. The first child of a node is the next node, so LLINK is not needed when the node has a child, and it is null otherwise. The tag LTAG tells which case holds. The other link, RLINK, jumps over the subtree. A reader who knows the end of each subtree knows RLINK, so the forest is fully stored by the order and a few bits per node.

**Four orders, four tables.** Preorder, family order, level order and postorder all list each node once. Preorder and family order keep one link and omit the other. Level order and family order list a whole family, the children of one node, in a block. Postorder with degrees stores the number of children of each node and needs no link at all.

**A stack replaces a recursion.** To evaluate a function that depends on the children of a node, list the nodes in postorder with their degrees. Scan the list. Each node removes its $d$ children values from the top of a stack and puts one value back. The stack is the only memory that the scan needs.

**Parent links are enough for one problem.** A forest with a PARENT link in each node and no other link cannot answer most questions about children. It can answer one question well: do two nodes lie below the same root? This is exactly the question of equivalence classes. Merging two classes is one assignment, and the test is a walk to the root.

**Several variables make a tree.** A polynomial in $z$ whose coefficients are polynomials in $y$, whose coefficients are polynomials in $x$, is a tree of rows. The sum of two such polynomials is a merge of rows, level by level. Four links in each node, left, right, up and down, let a program walk the rows in both directions and climb back to the level above.

### Definitions, results and proofs

All the sequential forms below use one forest of nine nodes, written $a(b, c(d, e)), f(g(h), i)$. The first tree has root $a$ with children $b, c$, and $c$ has children $d, e$. The second tree has root $f$ with children $g, i$, and $g$ has the child $h$.

```text
   a              f
  / \            / \
 b   c          g   i
    / \         |
   d   e        h
```

The binary tree of this forest has LLINK to the first child and RLINK to the next sibling or to the next root. It has these links: $a$ has LLINK $b$ and RLINK $f$; $b$ has RLINK $c$; $c$ has LLINK $d$; $d$ has RLINK $e$; $f$ has LLINK $g$; $g$ has LLINK $h$ and RLINK $i$. The other links are null.

**Definition C2.2.3.3.1 (the preorder sequential form, TAOCP eq. 2.3.3(3)).** List the nodes of the forest in preorder, at the positions $1, \ldots, n$. Each node has INFO, an RLINK that holds a position or $0$ for $\Lambda$, and a bit LTAG with LTAG $= 1$ for a node with no child. LLINK is not stored: it is the next position when LTAG $= 0$, and $\Lambda$ when LTAG $= 1$.

Node: 2.3.3-(3) · Lean: not yet stated

*Explanation.* In the binary tree, the left subtree of a node follows the node in preorder, so the first child is at the next position. The nodes between a node $x$ and RLINK$(x)$ are exactly the descendants of $x$.

*Example.* For the forest above:

| position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| INFO | $a$ | $b$ | $c$ | $d$ | $e$ | $f$ | $g$ | $h$ | $i$ |
| RLINK | 6 | 3 | 0 | 5 | 0 | 0 | 9 | 0 | 0 |
| LTAG | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |

The arrows $1 \to 6$, $2 \to 3$, $4 \to 5$, $7 \to 9$ do not cross. Each pair of arrows is either nested or disjoint, since all nodes between $x$ and RLINK$(x)$ belong to the left subtree of $x$ and no arrow leaves it.

**Definition C2.2.3.3.2 (the form with two tags, TAOCP eq. 2.3.3(4)).** Keep INFO, LTAG and a bit RTAG with RTAG $= 1$ when RLINK $= \Lambda$. Drop RLINK.

Node: 2.3.3-(4) · Lean: not yet stated

*Explanation.* The tags are enough to rebuild all RLINK values with a stack. Scan the positions $1, \ldots, n$. At a position $i$ with RTAG $= 0$, push $i$. Then, if LTAG $= 1$, pop the top position $j$ and set RLINK$(j) \leftarrow i + 1$. When the stack is empty at a pop, the scan is at the last node of the forest and nothing is set. The reason is that a node with LTAG $= 1$ is the last node of the subtree of the most recent node that still waits for its sibling.

*Proof of the rule.* After position $i$ is done, the stack holds the nodes $x \le i$ with RTAG$(x) = 0$ whose subtree does not end at $i$. These nodes are $i$ itself or ancestors of $i$, with the deepest one on top. Let $i$ have LTAG $= 1$. Then $i$ is the last node of its own subtree. Consider the chain that starts with $i$ and goes up to the parent as long as the current node is the last child of its parent. The subtrees of all nodes of the chain end at $i$. Each node of the chain, except the top one, is the last child of its family, so it has RTAG $= 1$. The top node has a later sibling, so RTAG $= 0$, or it is the last root, and then no node of the chain has RTAG $= 0$ and the stack holds nothing that ends here. In the first case the top node of the chain is the deepest node of the stack whose subtree ends at $i$, and it is on top of the stack, since the deeper nodes of the stack would be in the chain. Its RLINK is the position after its subtree, which is $i + 1$. So the pop sets the right value. The nodes that stay on the stack have their subtree beyond $i$, which keeps the description true for position $i + 1$. $\square$

*Example.* The table shows the stack after the push and the pop at each position of the forest above, with RTAG $= 0, 0, 1, 0, 1, 1, 0, 1, 1$.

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

**Definition C2.2.3.3.3 (the SCOPE form, TAOCP eq. 2.3.3(5)).** Replace RLINK by SCOPE$(x)$, the position after the last descendant of $x$.

Node: 2.3.3-(5) · Lean: not yet stated

*Explanation.* The block of $x$ and its descendants is the positions from $x$ to SCOPE$(x) - 1$. A node is terminal exactly when SCOPE$(x) = x + 1$, so LTAG is not needed. The number of descendants is SCOPE$(x) - x - 1$.

*Example.* For the forest above, SCOPE $= 6, 3, 6, 5, 6, 10, 9, 9, 10$ and the numbers of descendants are $4, 0, 2, 0, 0, 3, 1, 0, 0$. The node $c$ at position 3 has SCOPE $6$, so its block is the positions $3, 4, 5$, which hold $c, d, e$.

**Definition C2.2.3.3.4 (the form with link nodes, TAOCP eq. 2.3.3(6)).** Remove RLINK from each node. Before each node that had a non null RLINK, insert a link node $*$ that holds the target of that RLINK.

Node: 2.3.3-(6) · Lean: not yet stated

*Explanation.* The sequence works like a program with jumps. A reader that meets a link node can use the jump to find the sibling. A link node costs a word, but the nodes lose a field. The number of link nodes is the number of nodes with a sibling or a following root, which is less than $n$.

*Example.* The forest above has four nodes with a non null RLINK: $a$, $b$, $d$ and $g$. The sequence has $9 + 4 = 13$ words:

```text
*->f  a  *->c  b  c  *->e  d  e  f  *->i  g  h  i
```

The first link node jumps over the whole first tree, to $f$. The second one, before $b$, jumps over $b$ to $c$. The third, before $d$, goes to $e$, and the fourth, before $g$, goes to $i$.

**Definition C2.2.3.3.5 (the family order, TAOCP eq. 2.3.3(7)).** The family order of a forest is defined by recursion: list the root of the first tree, then the family order of the rest of the forest, then the family order of the subtrees of the first root. It lists all roots first. Then it lists the families, each one in a block.

Node: 2.3.3-(7) · Lean: not yet stated

*Explanation.* The family order of a forest is the reverse of the postorder of its binary tree. A block is the family of one node, in the order of the nodes. The tags are RTAG, the last node of a family, and LTAG. The family of a terminal node is empty. A family of the most recently listed node with unlisted children is the next block, so the blocks come out as on a stack.

*Example.* For the forest above the family order is $a, f, g, i, h, b, c, d, e$. The blocks are $[a, f]$, $[g, i]$, $[h]$, $[b, c]$, $[d, e]$. The postorder of the binary tree lists the left subtree, the right subtree, then the root, and reversed it gives the same nine names.

| position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| INFO | $a$ | $f$ | $g$ | $i$ | $h$ | $b$ | $c$ | $d$ | $e$ |
| RTAG | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 1 |
| LTAG | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |

**Definition C2.2.3.3.6 (the level order, TAOCP eq. 2.3.3(8)).** List the nodes level by level, from left to right in a level. The families are in the order of their parents, as in a queue.

Node: 2.3.3-(8) · Lean: not yet stated

*Explanation.* Family order takes the next family from a stack, and level order takes it from a queue. Both give a sequential analog of a linear list for a tree. The question whether LLINK can be rebuilt from the tags is Exercise 2.3.3-1.

*Example.* The level order of the forest above is $a, f, b, c, g, i, d, e, h$, with the families $[a, f]$, $[b, c]$, $[g, i]$, $[d, e]$, $[h]$.

**Definition C2.2.3.3.7 (postorder with degrees, TAOCP eq. 2.3.3(9)).** List the nodes in postorder. Store for each node its INFO and its degree, the number of its children.

Node: 2.3.3-(9) · Lean: not yet stated

*Explanation.* The forest is determined by this list. A scan with a stack of subtrees rebuilds it: a node of degree $d$ takes the top $d$ trees of the stack as its children, in order, and goes on the stack as one tree. This is the form that Algorithm F uses. The same idea in preorder, scanned from right to left, is Exercise 2.3.3-2.

*Example.* The postorder of the forest above is $b, d, e, c, a, h, g, i, f$ with degrees $0, 0, 0, 2, 2, 0, 1, 0, 2$. The sum of the degrees is $7 = 9 - 2$: each node except the two roots is a child of one node.

**Definition C2.2.3.3.8 (information in terminal nodes, TAOCP eq. 2.3.3(10)).** Move the INFO of each nonterminal node into a new terminal child. The forest then has all its information in terminal nodes. In the binary tree, a node uses LLINK or INFO, never both, so one field with a tag can hold either.

Node: 2.3.3-(10) · Lean: not yet stated

*Explanation.* A forest of $n$ nodes with $m$ terminal ones becomes $n + (n - m) = 2n - m$ nodes. Each new node needs an RLINK. The saving in LLINK fields is paid back by new RLINK fields. Exercise 2.3.3-4 asks for the exact balance.

*Example.* For the forest above, $n = 9$ and $m = 5$ (the nodes $b, d, e, h, i$). The new forest has $2 \cdot 9 - 5 = 13$ nodes.

**Definition C2.2.3.3.9 (the triply linked tree, TAOCP Fig. 26).** A triply linked tree has in each node the links LCHILD, RLINK and PARENT. LCHILD is the first child, RLINK is the next sibling, and PARENT is the parent.

Node: 2.3.3-def-triple · Lean: not yet stated

*Explanation.* The first two links are the binary tree. The third link lets a program go up. A threaded tree does the same in a different way, and Exercise 2.3.3-5 asks whether both are useful together. Exercise 2.3.3-6 builds the two other links from the PARENT links alone.

*Example.* In the forest above, PARENT $= \Lambda, a, a, c, c, \Lambda, f, g, f$ for $a, \ldots, i$. The triple of $c$ is LCHILD $= d$, RLINK $= \Lambda$, PARENT $= a$. The triple of $i$ is LCHILD $= \Lambda$, RLINK $= \Lambda$, PARENT $= f$.

**Definition C2.2.3.3.10 (equivalence relation and classes, TAOCP eqs. 2.3.3(11) and (12)).** A relation $\equiv$ on a set $S$ is an equivalence relation when it is reflexive, symmetric and transitive. It divides $S$ into disjoint classes, and $x \equiv y$ exactly when $x$ and $y$ lie in the same class. Given a list of pairs, the classes of the smallest equivalence relation that contains them are the classes that the pairs prove.

Node: 2.3.3-(12) · Lean: not yet stated

*Explanation.* The class of $x$ is the set of $y$ that a chain $x = x_0, x_1, \ldots, x_r = y$ reaches, where each step is a given pair in one direction or the other. The classes are the connected parts of the graph with the given pairs as edges.

*Example.* Let $S = \{1, \ldots, 8\}$ and let the pairs be $3 \equiv 6$, $1 \equiv 4$, $8 \equiv 3$, $2 \equiv 5$, $5 \equiv 4$, $6 \equiv 8$, $7 \equiv 2$. The pairs $3 \equiv 6$ and $8 \equiv 3$ already give $6 \equiv 8$, so the pair $6 \equiv 8$ is redundant. The classes are $\{1, 2, 4, 5, 7\}$ and $\{3, 6, 8\}$.

**Definition C2.2.3.3.11 (the PARENT table of a forest, TAOCP eq. 2.3.3(15)).** For a set $\{1, \ldots, n\}$ the table PARENT$[1..n]$ holds, for each $k$, the parent of $k$ in an oriented forest, or $0$ for a root.

Node: 2.3.3-(15) · Lean: not yet stated

*Explanation.* The table is the whole forest. Two elements lie in one tree exactly when they have the same root, which a walk $k \leftarrow \mathrm{PARENT}[k]$ finds in at most $n - 1$ steps, since the walk goes up a tree of $n$ nodes at most.

*Example.* The table $[4, 5, 6, 0, 4, 0, 4, 6]$ for $k = 1, \ldots, 8$ gives the roots $4$ and $6$. The walk from $2$ is $2, 5, 4$ with two steps. The walk from $8$ is $8, 6$.

**Definition C2.2.3.3.12 (ring structure, TAOCP Fig. 27).** A ring structure is a binary tree in which both LLINK and RLINK are circular: the last node of each chain links back to the first.

Node: 2.3.3-def-ring · Lean: not yet stated

*Explanation.* In Section 2.2 there are three ways to end a list: with $\Lambda$, in a circle, or doubly linked. The binary tree has two link directions, so it has $3 \times 3 = 9$ ways to end the links, one of them with $\Lambda$ twice. The ring structure takes the circle both ways. The right choice depends on which insertions, deletions and traversals the program does.

*Example.* In the forest above the family of $a$ is $b, c$. In the ring form RLINK$(c) = b$, and a walk from $b$ by RLINK visits $b, c$ and stops at $b$ again. The roots $a, f$ form a ring in the same way, with RLINK$(f) = a$.

### Algorithms and programs

**Algorithm C2.2.3.3.13 (evaluate a function bottom up, TAOCP Algorithm 2.3.3F).** The input is a forest in postorder with degrees and a function $f$ whose value at a node depends on the node and on the values of $f$ at its children. The output is the value of $f$ at every node, and the final stack holds the values at the roots.

Node: Algorithm 2.3.3F · Lean: not yet stated

*The idea.* Scan the list from left to right with a stack of values. A node of degree $d$ finds the values of its $d$ children on top of the stack, in the order of the children. It computes its own value, removes the $d$ values, and puts its value on the stack. The tree below each node is then replaced by one value.

*The steps.*

```text
S := empty stack
for each node x of the list, in order:
    d := DEGREE(x)
    v := f(x, the top d values of S, in the order of the children)
    remove d values from S
    push v on S
at the end, S holds the values of the roots, the first tree at the bottom
```

*Invariant.* After the scan of the first $t$ nodes, the stack holds, from bottom to top, the values of $f$ at the roots of the forest formed by the first $t$ nodes. In this forest each node has its children among the first $t$ nodes.

*Proof.* For $t = 0$ the stack is empty and the forest is empty. Suppose that the invariant holds after $t$ nodes and let $x$ be node $t + 1$ with degree $d$. In postorder, the children of $x$ come just before $x$ as the roots of the last $d$ trees of the forest of the first $t$ nodes. These are the top $d$ values of the stack. The algorithm replaces them by one value, the value at $x$, which is the new root of a tree that contains them. The other roots are unchanged. This is the forest of the first $t + 1$ nodes. Since the list is a postorder with the correct degrees, there are always at least $d$ values on the stack. $\square$ The algorithm stops after $n$ nodes.

*Run.* Let $f$ be the size of the subtree: $f(x) = 1 + $ the sum of the values of the children. The input is the postorder of the forest above. The column S shows the stack after the node, from bottom to top.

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

The final stack holds the sizes $5$ and $4$ of the two trees. A second run with $f(x) = 1 + \max$ of the values of the children, and $0$ for a leaf, gives the heights: the stack ends as $2, 2$, with $a$ of height $2$ and $f$ of height $2$.

*Cost.* The algorithm does $n$ pushes and $n - m$ pops of single values, where $m$ is the number of trees, since the degrees add up to $n - m$. The stack never holds more than $n$ values. For the forest above the stack holds at most $3$ values.

**Algorithm C2.2.3.3.14 (equivalence classes, TAOCP Algorithm 2.3.3E).** The input is $n$ and a sequence of pairs $j \equiv k$ with $1 \le j, k \le n$. The output is the table PARENT, and two elements are equivalent by the pairs if and only if they have the same root.

Node: Algorithm 2.3.3E · Lean: not yet stated

*The idea.* Start with each element as a root. For each pair, walk from $j$ and from $k$ to their roots. If the roots are equal, the pair adds nothing. If not, make one root the child of the other. Two trees become one.

*The steps.*

```text
PARENT[i] := 0 for 1 <= i <= n
for each pair (j, k):
    while PARENT[j] > 0: j := PARENT[j]
    while PARENT[k] > 0: k := PARENT[k]
    if j != k: PARENT[j] := k
```

*Invariant.* After each pair, the trees of the forest are the classes of the relation proved by the pairs so far.

*Proof.* At the start each tree is one element, and no pair is read, so the classes are the single elements. Suppose that the invariant holds before a pair $(j, k)$. The walks end at the roots $r_j$ and $r_k$ of the trees that hold $j$ and $k$. If $r_j = r_k$, then $j$ and $k$ are already in one class, and the classes do not change. If $r_j \ne r_k$, the new pair joins the class of $j$ and the class of $k$ into one class, and no other class changes. Setting PARENT$[r_j] \leftarrow r_k$ joins the two trees into one tree, and keeps all other trees. Each walk ends since each step goes one level up and the forest is finite. The forest has no loop, because only a root $r_j$ gets a parent, and that parent $r_k$ lies in another tree. $\square$

*Run.* The input is $n = 8$ and the seven pairs of the example above. The table shows PARENT$[1..8]$ after each pair.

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

The classes are $\{1, 2, 4, 5, 7\}$ and $\{3, 6, 8\}$, as the example of the definition says. The question "is $j \equiv k$?" is answered by two walks to the roots and a test (Exercise 2.3.3-8).

*Cost.* A pair costs one step for each link of the two walks, plus a constant. The number of merges is at most $n - 1$, since each merge lowers the number of trees by one. The walks can be long. Take the pairs $(1, 2), (1, 3), \ldots, (1, n)$. After $(1, k - 1)$ the elements $1, 2, \ldots, k - 1$ form a chain with $1$ at the bottom, so the walk of the pair $(1, k)$ has $k - 2$ steps. The total is $\sum_{k=3}^{n} (k - 2) = (n - 1)(n - 2) / 2$, which grows as $n^2 / 2$. A run for $n = 5, 10, 20, 50$ gives $6, 36, 171, 1176$ steps, and the formula gives the same values. Exercise 2.3.3-10 asks for a change that avoids this worst case, and Exercise 2.3.3-9 asks for the run on the pairs of the book.

**Algorithm C2.2.3.3.15 (add polynomials stored as four-link trees, TAOCP Algorithm 2.3.3A).** The input is two polynomial trees $P$ and $Q$ in the form below. The output is the sum, stored in the nodes of $Q$. The tree $P$ is not changed.

Node: Algorithm 2.3.3A · Lean: not yet stated

*The representation.* A polynomial is $\sum_j g_j x^{e_j}$ with $0 = e_0 < e_1 < \cdots < e_r$, where $x$ is a variable, and the $g_j$ are polynomials in variables that come earlier in the alphabet, with $g_1, \ldots, g_r \ne 0$. A constant is a polynomial of its own kind. A node has the fields EXP, CV, UP, DOWN, LEFT and RIGHT. The nodes of one row, the terms $g_j x^{e_j}$ of one polynomial, form a circular list through LEFT and RIGHT, with the term of exponent $0$ as the head and the exponents growing to the right. The node of a term $g_j x^{e_j}$ holds EXP $= e_j$. If $g_j$ is a constant, then DOWN $= \Lambda$ and CV is the constant. If not, CV is the name of the main variable of $g_j$ and DOWN is the head of the row of $g_j$. The UP link of each node in a row points to the node that owns the row, and the UP link of a root is $\Lambda$. A single root node, with EXP $= 0$ and LEFT $=$ RIGHT $=$ itself, stands for the whole polynomial. The directions agree with the book: from the head, RIGHT goes to the smallest positive exponent and LEFT to the largest. The procedure below walks a row to the right, in increasing order of the exponents, and the book walks it to the left.

```text
Q = (x^2 + 1) + 2y z         root: CV = z, DOWN -> row of z
 
 row of z :  [exp 0] <-> [exp 1] <-> (circular)
               |            |
 CV,DOWN       x            y
               |            |
 row of x :  [0:1]<->[2:1]  [0:0]<->[1:2]
```

The exponent $0$ term of the row of $y$ has the constant $0$, since $2y$ has no constant term. The row of a polynomial has at least its head.

*The idea.* The sum is a merge of rows. Let $p$ be a node of $P$ and $q$ a node of $Q$. If $p$ is a constant, add it to the constant that is at the bottom of the chain $q$, DOWN$(q)$, DOWN of that, and so on, which is the coefficient of the term of degree $0$ in all variables. If $p$ is not a constant, the main variable of $p$ is $v$. Go down from $q$ while the main variable of $q$ is greater than $v$. If $q$ is a constant, or its main variable is less than $v$, push $q$ down: make $q$ the term of exponent $0$ in a new row for $v$. Now both nodes have the main variable $v$. Merge the two rows: for each term of $p$, in the order of the exponents, find the term of $q$ with the same exponent, or insert a new term of constant $0$, and add the two coefficients with the same method. After the merge, drop each term of $q$ with exponent greater than $0$ that has become the constant $0$. If only the head is left in the row, the row collapses into the node that owns it.

*The steps.* The handbook writes the method as a recursive procedure. The book gives an iterative procedure with the same visits that uses UP to climb back, and it avoids the recursion.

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

*Invariant.* Call $\mathrm{val}(n)$ the polynomial that a node $n$ stands for. A call ADD$(p, q)$ for two polynomial nodes in normal form sets $\mathrm{val}(q) \leftarrow \mathrm{val}(q) + \mathrm{val}(p)$, leaves $P$ unchanged, and leaves the result in the normal form: the term of each row with EXP $> 0$ is not the constant $0$, and no row of one node has the head as its only member.

*Proof.* The proof is by induction on the size of $p$. If $p$ is a constant, the sum is the sum with the constant of degree $0$ of $q$ in every variable, which the walk finds. Suppose that $p$ is not a constant. The walk down $q$ does not change the value: when the main variable of $q$ is greater than $v$, the polynomial $p$ has all its variables less than that of $q$, so it adds to the term of exponent $0$ of $q$, which is the head. The push down does not change the value of $q$: the node with exponent $0$ of the new row holds the old $q$, and the new row has only this term. After this, both rows are in the variable $v$. The sum of $\sum_j g_j v^{e_j}$ and $\sum_i h_i v^{f_i}$ is the sum over the exponents $e$ of $(g_e + h_e) v^e$, where a missing term is $0$. The loop does it by induction: it inserts the missing term, as the constant $0$, in the place that keeps the exponents in order. The cursor $c$ only moves right, which is correct since the exponents of $p$ grow. The term with EXP $> 0$ that becomes $0$ is dropped, to keep the normal form. A term of exponent $0$ stays, since it is the head. When only the head is left, the polynomial is $g_0$, and the node takes its place. The collapse keeps the value. By induction, each term of the result is in normal form. The algorithm stops, since each call goes down in $P$ and each loop is on a finite row. $\square$

*Run.* Let the variables be $x < y < z$. Let
$$P = (4 - x^2) - 2yz + 5z^2, \qquad Q = (1 + x^2) + 2yz.$$
The sum is $5 + 5z^2$. The table shows $Q$ after each term of the row of $z$ in $P$. A row is written as $[\,\text{exp}\!:\!\text{coefficient}\,;\ \ldots]$.

| step | term of $P$ | what happens | $Q$ |
|---|---|---|---|
| start | | | $z^0\!:[x^0\!:1 ; x^2\!:1]\ ;\ z^1\!:[y^0\!:0 ; y^1\!:2]$ |
| 1 | $z^0$: $4 - x^2$ | the row of $x$ is merged: $x^0$ gives $1 + 4 = 5$, $x^2$ gives $1 - 1 = 0$, so that term is unlinked and the row has only the head, which collapses | $z^0\!:5\ ;\ z^1\!:[y^0\!:0 ; y^1\!:2]$ |
| 2 | $z^1$: $-2y$ | the row of $y$ is merged: $y^0$ gives $0$, $y^1$ gives $2 - 2 = 0$, so that term is unlinked and the row collapses to the constant $0$, so the term $z^1$ is unlinked | $z^0\!:5$ |
| 3 | $z^2$: $5$ | the head $z^0$ is the only node, so a new term with exponent $2$ is inserted and gets $0 + 5$ | $z^0\!:5\ ;\ z^2\!:5$ |

The result is $5 + 5z^2$. Check by hand: $4 - x^2 + 1 + x^2 = 5$, $-2yz + 2yz = 0$ and $5z^2$ stays. The three kinds of work of the algorithm all occurred: a deletion, a collapse and an insertion. A second run shows the push down. Add $R = 1 + y$ to the result. The polynomial $R$ has the main variable $y$ and the node $Q$ has the main variable $z$, which is greater. The walk goes down to the term of exponent $0$ of $Q$, the constant $5$. This is a constant, so it is pushed down: it becomes the exponent $0$ term of a new row in $y$. The row of $R$ is then merged: $y^0$ gives $5 + 1 = 6$, and a new term $y^1$ is inserted with the value $1$. The result is $(6 + y) + 5z^2$.

*Cost.* Each node of $P$ is visited once. In $Q$, each row is walked at most once from its head to the right, since the cursor does not move left. So the time is at most proportional to the number of nodes of $P$, plus the number of nodes of $Q$ in the rows that $P$ touches, plus the length of the walks down. It does not depend on the rows of $Q$ that $P$ does not reach. The algorithm is faster than the addition of circular lists of Section 2.2.4 when $P$ has few terms and $Q$ has many. A test of this procedure on $30000$ pairs of random polynomials in $x, y, z$, each exponent at most $2$, gives the same sum as the addition of the monomials, with the normal form kept, and $P$ unchanged.

### The exercises

The table has the 19 exercises of Section 2.3.3. The Markers column has the symbols of the book: M for mathematics and ▶ for a recommended exercise. The Kind column is the kind that X1 gives to its solution.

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

Exercises 1, 2, 4 and 17 to 19 are on the sequential forms: the redundancy of links, the preorder with degrees, the counting of links, the top-down functions, the change from preorder to postorder with degrees and the descendant numbers. Do exercises 1 and 4 first, with the tables of this chapter. Exercise 3 turns the differentiation of Section 2.3.2 into a stack method, as Algorithm F does. Exercises 5 and 6 are on the triply linked tree. Exercises 7 to 11 are on Algorithm E: the classes without a pair, the test, the full run, the worst case and the equivalence declarations of a compiler. Do 7, 8 and 9 before 10 and 11. Exercises 12 to 15 are on Algorithm A, and exercise 16 proves Algorithm F.

### Lean

The repository tamnd/taocp-lean has no declaration for Chapter 2, so nothing here is stated in Lean. A model of Algorithm F would take a list of pairs of an item and a degree, a stack as a list, and a function $f$ with a list argument, and state that the stack after the scan is the list of the values of $f$ on the roots. A model of Algorithm E would take PARENT as a function on a finite type with a proof that it has no loop, and state that the roots are the classes of the `Setoid` generated by the pairs. Mathlib has `Setoid` and the partition lemmas. No Mathlib name is claimed here for the algorithms.

### Notes and history

The book gives the credit for the equivalence algorithm to M. J. Fischer and B. A. Galler. Level order is credited to G. Salton (Communications of the ACM 5, 1962, pages 103 to 114), and the preorder with degrees to Burks, Warren and Wright (Mathematics of Computation 8, 1954). The book points to Section 7.4.1 for the refinements of Algorithm E, and to Chapter 8 for another way to store polynomials. The worst case of Algorithm E, with $n^2/2$ steps, is the reason for the exercise on better trees.
