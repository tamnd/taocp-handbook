---
title: Splay trees and treaps
follows: "6.2.3"
nodes: ["6.2.3-note-splay", "6.2.3-thm-splay-access", "6.2.3-cor-splay-sequence", "6.2.3-def-treap", "6.2.3-note-treap", "6.2.3-thm-treap-depth"]
sources: [Knu98]
reads_with: []
requires: [P4, P5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Splay trees and treaps

### Overview

The balanced trees of the earlier parts pay for their guarantee with extra fields and with repairs that depend on the shape. Two other ideas keep a search tree fast with almost no bookkeeping. A splay tree stores nothing at all: after each access it moves the accessed node to the root by rotations, and although a single access can be slow, a long series of accesses costs little. A treap stores a random priority in each node and keeps the priorities in heap order, so that the tree has the shape of one built by inserting the keys in random order, whatever order they really arrive in. This part gives the splay step and proves the amortized bound with a potential function, then defines the treap, gives its insertion, and proves the mean depth of each key.

### The ideas

A single access to a splay tree can take $N-1$ rotations, so a bound on one access is hopeless, and the proof bounds a series instead. It gives the tree a potential, a sum of logarithms of subtree sizes. A slow access lowers the potential a great deal, and the drop pays for the slow access. So the cost over a series of accesses is bounded, though one access is not.

The splay step looks at the node, its parent and its grandparent. When the node and its parent lean the same way, the parent is rotated first. This order, rather than lifting the node twice in a row, roughly halves the depth of every node on the path, and it is the reason for the bound.

A random priority fixes the shape. For given keys and distinct priorities exactly one tree is a search tree on the keys and a heap on the priorities. If the priorities are random, the root is a random key, and the tree is a random binary search tree in the sense of Section 6.2.2.

### Definitions, results and proofs

In this part the size $s(x)$ of a node $x$ is the number of nodes in its subtree, $x$ included, and the rank of $x$ is $r(x)=\lg s(x)$. This rank is not the rank field of the fourth file. The potential of a tree is $\Phi=\sum_x r(x)$, the sum over all its nodes.

**Theorem C6.6.2.3.31 (the access lemma of Sleator and Tarjan).** Let $t$ be the root of a binary search tree and let $x$ be a node. The splay of $x$ by the algorithm below, which repeats the three steps zig, zig-zig and zig-zag until $x$ is the root, makes some number $c$ of rotations and changes the potential from $\Phi$ to $\Phi'$. Then
$$c+\Phi'-\Phi\le3\bigl(r(t)-r(x)\bigr)+1.$$

Node: 6.2.3-thm-splay-access · Lean: not yet stated

The left side is the amortized cost: the real cost plus the change of the potential. The right side is at most $3\lg N+1$, whatever the shape of the tree. In the hand run of the splay algorithm below $c=6$ and $\Phi'-\Phi=8.392-12.299=-3.907$, so the left side is $2.093$, and the right side is $3(\lg7-\lg1)+1=9.422$. If $x$ is the root, then $c=0$, the potential does not change, and the bound is $1$, which covers the cost $1$ of the access.

*Proof.* The idea is to bound the amortized cost of each step by a multiple of the gain in the rank of $x$, so that the sum telescopes. Look at one step of the splay, with $p$ the parent and $g$ the grandparent of $x$, and let $r$ and $r'$ be the ranks before and after it. Only the nodes $x$, $p$ and, for the double steps, $g$ change their subtrees, so only their ranks enter the change of $\Phi$. Two facts are used. First, after the step $x$ has the subtree that $p$ had before in a zig, and that $g$ had before in the double steps, so $r'(x)=r(p)$ or $r'(x)=r(g)$. Second, if $a+b\le s$ for positive $a$, $b$, then $\lg a+\lg b\le2\lg(s/2)=2\lg s-2$, because $\lg$ is concave and $\lg a+\lg b=\lg(ab)\le\lg((a+b)/2)^2$.

Zig, with one rotation. The amortized cost is $1+r'(x)+r'(p)-r(x)-r(p)$. Here $r'(x)=r(p)$, and $r'(p)\le r'(x)$ because $p$ is now a child of $x$. So the cost is at most $1+r'(x)-r(x)\le1+3\bigl(r'(x)-r(x)\bigr)$, since $r'(x)\ge r(x)$.

Zig-zig, with two rotations. Say $x$ is the left child of $p$ and $p$ the left child of $g$; the other case is the mirror image. Write the subtrees as `g(p(x(A,B),C),D)`. After the step the tree is `x(A,p(B,g(C,D)))`. The amortized cost is $2+r'(x)+r'(p)+r'(g)-r(x)-r(p)-r(g)$. Since $r'(x)=r(g)$, it is $2+r'(p)+r'(g)-r(x)-r(p)$. Now $r'(p)\le r'(x)$ and $r(p)\ge r(x)$, so it is at most $2+r'(x)+r'(g)-2r(x)$. The old subtree of $x$ holds $x$, $A$, $B$ and the new subtree of $g$ holds $g$, $C$, $D$. They are disjoint and lie in the new subtree of $x$, so $s(x)+s'(g)\le s'(x)$. The second fact gives $r(x)+r'(g)\le2r'(x)-2$, that is $2\le2r'(x)-r(x)-r'(g)$. Put this in place of the $2$: the cost is at most $3r'(x)-3r(x)$.

Zig-zag, with two rotations. Say $x$ is the right child of $p$ and $p$ the left child of $g$. Write `g(p(A,x(B,C)),D)`. After the step the tree is `x(p(A,B),g(C,D))`. Again $r'(x)=r(g)$, and the amortized cost is $2+r'(p)+r'(g)-r(x)-r(p)\le2+r'(p)+r'(g)-2r(x)$. The new subtrees of $p$ and $g$ are disjoint and lie in the new subtree of $x$, so $s'(p)+s'(g)\le s'(x)$, and the second fact gives $r'(p)+r'(g)\le2r'(x)-2$. So the cost is at most $2r'(x)-2r(x)\le3\bigl(r'(x)-r(x)\bigr)$.

Sum over the steps. The rank of $x$ after one step is its rank before the next, so the terms $3(r'(x)-r(x))$ telescope to $3$ times the final rank of $x$ minus $3r(x)$. At the end $x$ is the root and holds all the nodes, so its final rank is $r(t)$. Only the last step can be a zig, so the extra $1$ occurs at most once. If $x$ is the root at the start, the cost is $1$ and the bound is $1$. $\square$

Adding the lemma over a series of accesses gives the bound that makes splay trees worth using.

**Corollary C6.6.2.3.32 (a series of accesses).** Start with any binary search tree of $N$ nodes and make $m$ accesses with splaying. The total number of rotations is at most $m(3\lg N+1)+N\lg N$.

Node: 6.2.3-cor-splay-sequence · Lean: not yet stated

For $N=1000$ and $m=10^6$ the bound is about $30.9$ rotations per access, plus about $10^4$ in all for the start.

*Proof.* Add the theorem over the $m$ accesses. The changes of the potential telescope, so the total cost is at most $m(3\lg N+1)+\Phi_0-\Phi_m$. Every rank is at least $\lg1=0$, so $\Phi_m\ge0$, and every rank is at most $\lg N$, so $\Phi_0\le N\lg N$. $\square$

The treap reaches a similar speed by a different road, with randomness in place of amortization, and it needs a definition first.

**Definition C6.6.2.3.33 (treap).** Let each node hold a key and a priority, with the keys distinct and the priorities distinct. A treap is a binary tree that is a binary search tree for the keys and a heap for the priorities: the priority of every node is larger than the priorities of its children.

Node: 6.2.3-def-treap · Lean: not yet stated

For given pairs there is exactly one treap. The root must be the node of the largest priority. Its key splits the other pairs into the smaller keys and the larger keys, and these form the two subtrees, again with one choice each, by induction on the number of nodes. The pairs $(10,4)$, $(20,2)$, $(30,7)$, $(40,9)$, $(50,6)$ give the treap `40(30(10(.,20),.),50)`: the root $40$ has the largest priority $9$, and on the left $30$ has the largest priority among $10,20,30$. If the priorities are in the order of the keys, the treap is a path, so the shape depends on the priorities alone, not on the order of insertion.

That is what makes a mean-depth theorem possible: random priorities mean a random shape.

**Theorem C6.6.2.3.34 (the mean depth in a treap).** Let the keys be $K_1<K_2<\cdots<K_N$, and let the priorities be independent and drawn from a continuous distribution, so that all $N!$ orders of the priorities are equally likely. Then the expected depth of $K_k$ in the treap, the number of its proper ancestors, is
$$H_k+H_{N-k+1}-2.$$

Node: 6.2.3-thm-treap-depth · Lean: not yet stated

The mean depth is at most $2H_N-2\le2\ln N$, for every key and whatever the keys are, so a search in a treap costs about $1.386\lg N$ comparisons in the mean, as in a random tree of Section 6.2.2. For $N=4$ the mean depths are $13/12$, $4/3$, $4/3$, $13/12$; for $k=1$ the formula gives $H_1+H_4-2=1+25/12-2=13/12$. To check the other values by hand, average the depth of $K_k$ over the $24$ orders of the priorities.

*Proof.* The idea is to decide, for each other key $K_j$, whether it is an ancestor of $K_k$, by a symmetry argument on the priorities, and then add the chances. The node of $K_j$, with $j\ne k$, is a proper ancestor of $K_k$ exactly when $K_j$ has the largest priority among the keys $K_i$ with $i$ between $j$ and $k$, both included. Indeed, follow the treap from the root down toward $K_k$. Each node $v$ on the way is the key of largest priority in an interval of consecutive keys that contains $K_k$, and the subtrees of $v$ split this interval at $v$. As long as no key strictly between $K_j$ and $K_k$, nor $K_j$ or $K_k$ itself, has been chosen as a node, the whole range from $K_j$ to $K_k$ stays in one subtree. The first node chosen from this range is the one of the largest priority in it. If it is $K_j$, then $K_k$ lies below it. If it is $K_k$, then $K_j$ lies below $K_k$. If it is some other key, then $K_j$ and $K_k$ go to different subtrees of it and neither is an ancestor of the other.

The range has $|k-j|+1$ keys, and each of them has the largest priority with the same chance. So the chance that $K_j$ is an ancestor of $K_k$ is $1/(|k-j|+1)$. By linearity of the mean, the expected depth is
$$\sum_{j<k}\frac1{k-j+1}+\sum_{j>k}\frac1{j-k+1}=(H_k-1)+(H_{N-k+1}-1).\qquad\square$$

### Algorithms and programs

The splay is three small cases repeated; the treap insertion is the plain insertion followed by rotations.

**Algorithm C6.6.2.3.35 (splay a node to the root).** Input: a node $x$ of a binary search tree with parent links. Output: the same tree, rearranged by rotations so that $x$ is the root, with the same symmetric order.

Node: 6.2.3-note-splay · Lean: not yet stated

Repeat one of three steps until $x$ is the root; each step lifts $x$ by one or two levels.

```text
function splay(x):
    while x.parent != nil:
        p <- x.parent;  g <- p.parent
        if g = nil:                                 # zig
            rotate(x)
        else if (x = p.left) = (p = g.left):        # zig-zig
            rotate(p);  rotate(x)
        else:                                       # zig-zag
            rotate(x);  rotate(x)
```

Here `rotate(y)` is the single rotation of the second file that lifts $y$ above its parent, with the parent links updated. An access to a key searches for it as in Section 6.2.2 and then splays the last node reached. The cost of an access is counted as the number of rotations, or $1$ if the node is already the root. The tree stays a binary search tree with the same symmetric order, by the lemma on the rotations of the second file, and the depth of $x$ drops by one or two at each pass.

Take the path `7(6(5(4(3(2(1,.),.),.),.),.),.)` and splay the node $1$. Three zig-zig steps lift $1$ by two levels each, with $6$ rotations in all, and give `1(.,6(4(2(.,3),5),7))`. The greatest depth drops from $6$ to $4$, and the node $2$ moves up from the depth $5$ to the depth $3$. The potential drops from $\lg7!=12.299$ to $\lg7+\lg6+\lg4+\lg2=8.392$, so a very slow access has paid for itself and left a much better tree.

**Algorithm C6.6.2.3.36 (insertion into a treap).** Input: a treap and a new pair $(K,y)$, with $K$ and $y$ distinct from those in the treap. Output: the treap of all the pairs.

Node: 6.2.3-note-treap · Lean: not yet stated

Insert $K$ as a new leaf, as in Section 6.2.2. The search order is kept, and only the heap order between the new node and its parent can fail, so rotate the new node up while its priority is larger than the priority of its parent.

```text
function treap_insert(root, K, y):
    x <- new node(key K, priority y, no children)
    put x on the null link where the search for K ends
    while x.parent != nil and x.parent.priority < y:
        rotate(x)                                   # lift x above its parent
    return the node with no parent                  # the root
```

Before each pass the tree is a binary search tree, and the heap order holds at every node except possibly between $x$ and its parent. A rotation of $x$ above its parent $p$ keeps the order of the keys. After it the old children of $x$ hang below $x$ or $p$, and $p$ has a larger priority than they have, since it was above them before, so the only possible fault moves up with $x$.

Insert the pairs of the first example in the order $(30,7)$, $(10,4)$, $(50,6)$, $(20,2)$, $(40,9)$. The first four need no rotation and give `30(10(.,20),50)`. The key $40$ goes to the left of $50$. Its priority $9$ is larger than $6$, so one rotation lifts it above $50$, and it is larger than $7$, so a second rotation lifts it above $30$. The result is `40(30(10(.,20),.),50)`, the treap of the first example of the definition. The search and the rotations both follow one path, so the cost is proportional to the depth of the leaf where $K$ was put. To delete a node, rotate it down, each time with the child of the larger priority, until it is a leaf, and then remove it.

### The exercises

The table of all exercises of Section 6.2.3 is in the fifth file. None of the exercises of this section has splay trees or treaps as its subject, so the proofs above are best tested on small trees: splay the node $1$ of a path of five nodes and check the inequality of the access lemma, or build the treaps of the $24$ priority orders for $N=4$ and average the depths.

### Lean

Splay trees and treaps are not formalized. The amortized bound would need the potential $\sum\lg s(x)$ over real numbers and the three step inequalities above, and the mean depth would need a probability space on the orders of the priorities.

### Notes and history

The splay tree is due to D. D. Sleator and R. E. Tarjan (J. ACM 32, 1985), and the potential function and the access lemma above are theirs. Section 6.2.3 of TAOCP notes that splay trees also support the join and the split, and that over any series of accesses their cost is within a constant factor of the best static tree. The tree with a key and a priority in each node was introduced by J. Vuillemin under the name Cartesian tree (CACM 23, 1980). C. R. Aragon and R. G. Seidel named it the treap and observed that random priorities give a random binary search tree (FOCS 30, 1989).
