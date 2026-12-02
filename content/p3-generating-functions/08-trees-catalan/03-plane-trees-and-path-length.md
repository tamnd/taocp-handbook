---
title: Plane trees, the ballot problem and path length
follows: "2.3.4.5"
sources: [GKP94, Knu97]
reads_with: [GKP94:5.4, GKP94:7.5]
requires: [P2.6, P3.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Plane trees, the ballot problem and path length

### Statement

A file system, an outline and the parse tree of an expression are trees in which a node has any number of children, in a fixed order. Section 8.1 called them plane trees, and the cycle lemma counted them by their degrees. They are binary trees in disguise, by a change of viewpoint that costs nothing and that TAOCP uses to store any tree in the two links of a binary node. Once that is seen, the natural measure of a tree as a search structure, the sum of the distances of its nodes from the root, turns out to have an exact total over all trees of a given size, and the same total serves binary trees and plane trees.

A *plane forest* is an ordered list of plane trees, possibly empty, and its *size* is the number of its nodes. A plane tree is a root together with a plane forest of subtrees.

Lean: no statement in the project (not yet stated).

**Example P3.8.78.** The plane forests of size $2$ are the list of two single nodes, and the list of one tree that has a root and one child. There are $C_2 = 2$ of them.

**Example P3.8.79.** The plane forests of size $3$ are five: three single nodes; a single node and then a tree with a root and a child; a tree with a root and a child and then a single node; a tree with a root and two children; a path of three nodes.

The step from binary trees to forests keeps the first subtree as the list of children of a node and the second subtree as the rest of the list.

**Definition P3.8.80 (rotation).** For a binary tree $T$ define a plane forest $\rho(T)$ by $\rho(\varnothing) = $ the empty forest, and for $T = (L, R)$ let $\rho(T)$ be the forest whose first tree is a root with the forest $\rho(L)$ as its children, followed by the trees of $\rho(R)$ in order.

Lean: no statement in the project (not yet stated).

In the language of a binary node with a left link and a right link, the left link goes to the first child and the right link to the next sibling.

**Example P3.8.81.** $\rho(\bullet)$ is one node. $\rho((\bullet, \varnothing))$ is a root with one child, since the first tree is a root over $\rho(\bullet)$ and nothing follows.

**Example P3.8.82.** $\rho((\varnothing, \bullet))$ is two single nodes, a root with no children followed by $\rho(\bullet)$. The tree $((\bullet,\varnothing),\bullet)$ goes to a root with a child that has a child, followed by one node.

**Theorem P3.8.83 (rotation).** The map $\rho$ is a one-to-one map of the binary trees of size $n$ onto the plane forests of size $n$. So there are $C_n$ plane forests of size $n$, and $C_n$ plane trees with $n + 1$ nodes.

Lean: no statement in the project (not yet stated).

The last statement follows by removing the root of a plane tree, which leaves a plane forest with one node fewer.

**Example P3.8.84.** For $n = 3$ the five binary trees of size $3$ go to the five forests in the example above, and for $n = 4$ there are $14$ plane trees with $5$ nodes.

**Example P3.8.85.** With $n = 3$, the plane trees with $4$ nodes are the five obtained by putting a root on the five forests of size $3$ above: a root with three children, a root with a child that has two children, a root with two children of which the first (respectively the second) has a child, and a path.

The forests are also Dyck words. Write the word of a node as $U$, then the words of its children, then $D$.

**Definition P3.8.86 (the word of a forest).** For a plane tree $T$ with the children forest $G$ let $w(T) = U\,w(G)\,D$, and for a forest $F = (T_1, \dots, T_r)$ let $w(F) = w(T_1)\cdots w(T_r)$. The *depth* of a node of a forest is one more than its distance from the root of its tree, so that the roots are at depth $1$.

Lean: no statement in the project (not yet stated).

**Example P3.8.87.** For the forest of a root with two children, followed by a single node, $w = UUDUDD\,UD$.

**Example P3.8.88.** For the path of three nodes $w = UUUDDD$, and for three single nodes $w = UDUDUD$.

**Theorem P3.8.89 (forests and Dyck words).** The map $F \mapsto w(F)$ is a one-to-one map of the plane forests of size $n$ onto the Dyck words of semilength $n$, and $w(\rho(T)) = \varphi(T)$ for every binary tree $T$, where $\varphi$ is the map of Section 8.2. The height after the $U$ that belongs to a node is the depth of that node.

Lean: no statement in the project (not yet stated).

The depth of a node is then the height of the path at the moment it is entered, and the sum of the depths is a sum of heights.

**Example P3.8.90.** In $UUDUDD\,UD$ the heights after the $U$'s are $1, 2, 2, 1$, and the nodes of the forest are the root at depth $1$, its two children at depth $2$, and the single node at depth $1$.

**Example P3.8.91.** In $UUUDDD$ the heights after the $U$'s are $1, 2, 3$.

The count of Dyck words by the shape of the path uses the ballot problem. In an election candidate $A$ receives $a$ votes and candidate $B$ receives $b$ votes, $a > b$, and the votes are counted one at a time. How many orders of counting keep $A$ strictly ahead all the time? A step up is a vote for $A$ and a step down a vote for $B$.

**Theorem P3.8.92 (the ballot theorem).** Let $a > b \ge 0$. Among the $\binom{a+b}{a}$ words of $a$ letters $U$ and $b$ letters $D$ the number in which every non-empty prefix has more $U$'s than $D$'s is $\frac{a - b}{a + b}\binom{a+b}{a}$.

Lean: no statement in the project (not yet stated).

**Example P3.8.93.** For $a = 7$, $b = 3$ the number is $\frac{4}{10}\binom{10}{3} = 48$ out of $120$ words. For $a = 5$, $b = 2$ it is $\frac{3}{7}\binom{7}{2} = 9$ out of $21$.

**Example P3.8.94.** For $a = 2$, $b = 1$ the words $UUD$, $UDU$, $DUU$ give $UUD$ only, so $1 = \frac13 \cdot 3$.

**Corollary P3.8.95 (paths that touch the ground).** For $a \ge b \ge 0$ the number of words of $a$ letters $U$ and $b$ letters $D$ in which every prefix has at least as many $U$'s as $D$'s is $\frac{a - b + 1}{a + 1}\binom{a+b}{b}$. For $a = b = n$ this is $C_n$.

Lean: no statement in the project (not yet stated).

**Example P3.8.96.** For $a = 6$, $b = 4$ the number is $\frac{3}{7}\binom{10}{4} = 90$.

**Example P3.8.97.** For $a = b = 4$ the number is $\frac{1}{5}\binom{8}{4} = 14 = C_4$. This is a third proof of the Catalan formula, after the series and the cycle lemma.

The cost of searching a tree comes next. Let $T$ be a binary tree, with the depth of a node its distance from the root, the root at depth $0$.

**Definition P3.8.98 (path length).** The *internal path length* $I(T)$ of a binary tree is the sum of the depths of its nodes. The *external path length* $E(T)$ is the sum of the depths of the leaves of the extended tree, that is, of the $n + 1$ empty subtrees. The path length of a plane tree is the sum of the depths of its nodes.

Lean: no statement in the project (not yet stated).

When the nodes of a binary search tree hold the keys, a successful search for a key costs one more than its depth, and an unsuccessful search ends at an empty subtree, so $I$ and $E$ measure the total cost of the two kinds of search.

**Example P3.8.99.** The tree $(\bullet, \bullet)$ has the depths $0, 1, 1$, so $I = 2$, and its four empty subtrees lie at depths $2$ each, so $E = 8 = 2 + 2 \cdot 3$. The chain $((\bullet, \varnothing), \varnothing)$ has $I = 0 + 1 + 2 = 3$, and its empty subtrees lie at depths $3, 3, 2, 1$, so $E = 9$.

**Example P3.8.100.** The extended tree of $\varnothing$ is one empty subtree at depth $0$, so $I = E = 0$. For $\bullet$ the two empty subtrees are at depth $1$, so $I = 0$ and $E = 2$.

**Theorem P3.8.101 (path length of binary trees).** Let $I_n$ and $E_n$ be the sums of $I(T)$ and $E(T)$ over all binary trees of size $n$. Then $E(T) = I(T) + 2n$ for every tree of size $n$, and
$$E_n = 4^n - \binom{2n}{n}, \qquad I_n = 4^n - (3n + 1)C_n.$$

Lean: no statement in the project (not yet stated).

**Example P3.8.102.** For $n = 3$: $E_3 = 64 - 20 = 44$ and $I_3 = 64 - 10 \cdot 5 = 14$. The five trees have $I = 3, 3, 3, 3, 2$, which sum to $14$, and $E_3 = 14 + 6 \cdot 5 = 44$.

**Example P3.8.103.** For $n = 4$: $I_4 = 256 - 13 \cdot 14 = 74$ and $E_4 = 256 - 70 = 186 = 74 + 8 \cdot 14$.

The mean of $I$ over the $C_n$ trees is $4^n/C_n - (3n+1)$. Stirling's formula gives $C_n \sim 4^n/(\sqrt{\pi}\,n^{3/2})$, so the mean grows like $\sqrt{\pi}\,n^{3/2}$ and not like $n \log n$ as it does for balanced trees. A tree drawn at random is far from balanced. The balanced trees have the least path length.

**Theorem P3.8.104 (the least path length).** Every binary tree of size $n \ge 1$ has $I(T) \ge \sum_{j=1}^{n} \lfloor \lg j \rfloor$, and equality holds for the tree whose nodes fill the levels in order, each level completely before the next begins. For $n = 2^k - 1$ the bound is $(k - 2)2^k + 2$.

Lean: no statement in the project (not yet stated).

**Example P3.8.105.** For $n = 7 = 2^3 - 1$ the bound is $\sum \lfloor \lg j \rfloor = 0 + 1 + 1 + 2 + 2 + 2 + 2 = 10 = (3-2)\cdot 8 + 2$, and the full tree with three levels has $0 + 2 \cdot 1 + 4 \cdot 2 = 10$.

**Example P3.8.106.** For $n = 4$ the bound is $0 + 1 + 1 + 2 = 4$. It is reached by the four trees in which the root has two children and one of them has a child, so the tree of the theorem is not the only one with the least path length; the other ten trees of size $4$ have a larger $I$, up to $6$ for a chain.

The last total concerns the plane trees, not the binary trees, and its form is the same.

**Theorem P3.8.107 (path length of plane trees).** The sum of the path lengths of all plane trees with $n + 1$ nodes is $\tfrac12\left(4^n - \binom{2n}{n}\right)$.

Lean: no statement in the project (not yet stated).

**Example P3.8.108.** For $n = 3$ the five plane trees with $4$ nodes have path lengths $3$ (a root with three children), $4$, $4$, $5$ and $6$ (a path), which sum to $22 = \frac12(64 - 20)$.

**Example P3.8.109.** For $n = 2$ the two plane trees with $3$ nodes have path lengths $2$ and $3$, which sum to $5$, and $\frac12(16 - 6) = 5$.

### Proof

The rotation theorem is an induction on the size, as for $\varphi$. The size of $\rho(T)$ is the size of $T$: for $T = (L, R)$ the forest has the first tree with $1 + |\rho(L)|$ nodes and the rest has $|\rho(R)|$, so $|\rho(T)| = 1 + |L| + |R|$ by the hypothesis. A non-empty plane forest $F = (T_1, \dots, T_r)$ is $\rho(L, R)$ for exactly one pair: the first tree of $\rho(L, R)$ is a root over $\rho(L)$, so $\rho(L)$ is the forest of children of $T_1$, and $\rho(R)$ is $(T_2, \dots, T_r)$. By the induction hypothesis on the smaller sizes there is exactly one $L$ and exactly one $R$ with these images. So $F$ has exactly one preimage, and $\rho$ is a one-to-one map onto. The empty forest is the image of $\varnothing$ only. The count is $C_n$ by Theorem P3.8.4, and a plane tree with $n+1$ nodes is its root with a forest of size $n$. $\square$

For the theorem on forests and Dyck words, first $w(\rho(T)) = \varphi(T)$ by induction: $w(\rho(\varnothing))$ is the empty word, and for $T = (L, R)$ the first tree of $\rho(T)$ is a root over $\rho(L)$, so $w(\rho(T)) = U\,w(\rho(L))\,D\,w(\rho(R)) = U\varphi(L)D\varphi(R) = \varphi(T)$. Since $\rho$ is a one-to-one map onto the forests of size $n$ and $\varphi$ is a one-to-one map onto the Dyck words of semilength $n$ (Section 8.2), the map $w = \varphi \circ \rho^{-1}$ is a one-to-one map onto the Dyck words. For the depth, let a node be at depth $d$ and look at the letters written before its $U$. Each ancestor of the node has had its $U$ written and not its $D$, since the $D$ of an ancestor comes after all the words of its descendants. Every other node has either its whole pair $U \dots D$ before the $U$ of this node or none of it. So the height just after the $U$ is the number of ancestors plus $1$, which is $d$. $\square$

For the ballot theorem, count the words with $a$ letters $U$ and $b$ letters $D$ with all non-empty prefixes positive. Such a word begins with $U$, so the number is the number of words that begin with $U$, with $a - 1$ further $U$'s and $b$ $D$'s, which is $\binom{a+b-1}{a-1}$, minus the number of those that reach height $0$ at some step. Let $W$ be a word that begins with $U$ and reaches height $0$, and let $t$ be the first step at which the height is $0$. Exchange $U$ and $D$ in the first $t$ letters. The new word begins with $D$, has the same numbers of $U$'s and $D$'s (the first $t$ letters have equally many of each, since the height is $0$ after $t$ steps), and its height is $0$ for the first time after $t$ steps. Conversely let $W'$ be a word with $a$ letters $U$ and $b$ letters $D$ that begins with $D$. Its height is $-1$ after one step and $a - b > 0$ at the end, so it takes the value $0$, and exchanging $U$ and $D$ in the letters up to the first such step gives a word that begins with $U$ and reaches $0$. The two maps undo each other, since each keeps $t$. So the words that begin with $U$ and reach $0$ correspond one to one to the words that begin with $D$, and there are $\binom{a+b-1}{a}$ of these, since the $a$ letters $U$ are in the last $a + b - 1$ places. The result is
$$\binom{a+b-1}{a-1} - \binom{a+b-1}{a} = \binom{a+b}{a}\left(\frac{a}{a+b} - \frac{b}{a+b}\right) = \frac{a-b}{a+b}\binom{a+b}{a},$$
by $\binom{a+b-1}{a-1} = \frac{a}{a+b}\binom{a+b}{a}$ and $\binom{a+b-1}{a} = \frac{b}{a+b}\binom{a+b}{a}$. $\square$

For the corollary, put a $U$ in front of a word with $a$ letters $U$ and $b$ letters $D$ whose prefixes all have at least as many $U$'s as $D$'s. The result has $a + 1$ letters $U$ and $b$ letters $D$ and all its non-empty prefixes have strictly more $U$'s than $D$'s, since the prefix of length $j + 1$ has the height of the prefix of length $j$ plus $1$. Every word with this property begins with $U$ and arises in this way. By the ballot theorem with $a + 1$ and $b$ the number is $\frac{a + 1 - b}{a + b + 1}\binom{a+b+1}{a+1}$, and $\binom{a+b+1}{a+1} = \frac{a+b+1}{a+1}\binom{a+b}{b}$ gives $\frac{a-b+1}{a+1}\binom{a+b}{b}$. For $a = b = n$ this is $\frac{1}{n+1}\binom{2n}{n}$. $\square$

For the path-length theorem put $s = \sqrt{1 - 4z}$ and let $B(z) = \sum_n C_n z^n$. By Theorem A of Section 3.3, $B = (1 - s)/(2z)$, hence $1 - 2zB = s$ and $zB = (1-s)/2$. Since $(1 - s)(1 + s) = 4z$ it follows that $B = 2/(1+s)$ and $B - 1 = (1-s)/(1+s)$. The relation $E = I + 2n$ is shown by induction. It holds for $\varnothing$. Let $T = (L, R)$ have size $n$, so that $|L| + |R| = n - 1$. Every node of $L$ and of $R$ has a depth one larger in $T$ than in its subtree, and the root has depth $0$, so $I(T) = I(L) + I(R) + (n - 1)$. Every empty subtree of $L$ and $R$ has also a depth one larger, and there are $|L| + 1 + |R| + 1 = n + 1$ of them, so $E(T) = E(L) + E(R) + (n + 1)$. Subtracting, $E(T) - I(T) = (E(L) - I(L)) + (E(R) - I(R)) + 2 = 2|L| + 2|R| + 2 = 2n$.

Now let $I(z) = \sum_{n \ge 1} I_n z^n$. Summing $I(T) = I(L) + I(R) + (n-1)$ over the $C_n$ trees $T = (L, R)$ of size $n \ge 1$ gives
$$I_n = \sum_{k+l=n-1}\left(I_kC_l + C_kI_l\right) + (n-1)C_n,$$
so $I = 2zB\,I + \sum_{n\ge1}(n-1)C_nz^n$. The last sum is $zB' - B + 1$. Differentiating $B = 1 + zB^2$ gives $B' = B^2 + 2zBB'$, so $zB' = zB^2 + 2z^2BB' = (B - 1) + 2z^2BB'$ and $zB' - B + 1 = 2z^2BB'$. Also $B'(1 - 2zB) = B^2$, that is $B' = B^2/s$. Hence $I\,(1 - 2zB) = 2z^2BB'$, and
$$I(z) = \frac{2z^2B\cdot B^2/s}{s} = \frac{2z^2B^3}{s^2}.$$
By $E = I + 2n$ the series of the sums $E_n$ is $E(z) = I(z) + 2zB'$, since $\sum 2nC_nz^n = 2zB'$. The pieces are $2z^2B^3 = 2zB\cdot zB^2 = 2zB(B-1) = (1-s)\cdot\frac{1-s}{1+s}$ and $2zB' = \frac{2zB^2}{s} = \frac{2(B-1)}{s} = \frac{2(1-s)}{(1+s)s}$, so
$$E(z) = \frac{(1-s)^2}{(1+s)s^2} + \frac{2(1-s)}{(1+s)s} = \frac{(1-s)\left((1-s) + 2s\right)}{(1+s)s^2} = \frac{1-s}{s^2} = \frac{1}{1-4z} - \frac{1}{\sqrt{1-4z}}.$$
The coefficients are $4^n$ and $\binom{2n}{n}$ by the geometric series and the binomial series of Chapter 2, so $E_n = 4^n - \binom{2n}{n}$. Finally $I_n = E_n - 2nC_n = 4^n - (n+1)C_n - 2nC_n = 4^n - (3n+1)C_n$, using $\binom{2n}{n} = (n+1)C_n$. $\square$

For the least path length, let $T$ have size $n$ and sort the depths of its nodes as $d_1 \le d_2 \le \cdots \le d_n$. At most $2^d$ nodes lie at depth $d$, since each node has at most two children, so at most $1 + 2 + \cdots + 2^{d} = 2^{d+1} - 1$ nodes lie at depth at most $d$. The $j$th node in the sorted order has $j$ nodes at depth at most $d_j$, so $j \le 2^{d_j + 1} - 1 < 2^{d_j+1}$. This gives $d_j + 1 > \lg j$, hence $d_j > \lg j - 1$, and since $d_j$ is an integer and $\lfloor \lg j \rfloor$ is the least integer greater than $\lg j - 1$, $d_j \ge \lfloor \lg j \rfloor$. Summing, $I(T) \ge \sum_{j=1}^n \lfloor \lg j \rfloor$. The tree with $2^d$ nodes at every depth $d$ below the last, and the remaining nodes at the last depth, has the node $j$ at depth $\lfloor \lg j \rfloor$ in the level order, since the levels hold the numbers $2^d, \dots, 2^{d+1} - 1$, and it has the shape of a binary tree (give node $j$ the children $2j$ and $2j + 1$ when they are at most $n$). So the bound is reached. For $n = 2^k - 1$ the sum is $\sum_{d=0}^{k-1} d\,2^d$. This sum equals $(k-2)2^k + 2$: for $k = 1$ both sides are $0$, and going from $k$ to $k+1$ adds $k2^k$ to the left and $(k-1)2^{k+1} + 2 - (k-2)2^k - 2 = k\,2^k$ to the right. $\square$

For the plane trees let $U(z) = \sum z^{|T|}$ over all plane trees $T$, so that $U = zB$ by the rotation theorem, and let $Q(z) = \sum_T p(T)\,z^{|T|}$ with $p(T)$ the path length. A tree whose root has the children $T_1, \dots, T_r$ has $p(T) = \sum_i (|T_i| + p(T_i))$, since every node below the root is one step deeper in $T$ than in its own subtree. Let $A = \sum_T (|T| + p(T))z^{|T|} = zU' + Q$. Summing over all lists $(T_1, \dots, T_r)$ and over the position $i$, with the other $r - 1$ trees free, gives
$$Q = z\sum_{r \ge 1} r\,U^{r-1}A = \frac{zA}{(1 - U)^2}.$$
Here $1 - U = 1 - zB = 1/B$, because $B = 1 + zB^2$ gives $B(1 - zB) = 1$. So $Q = zB^2(zU' + Q)$ and $Q\,(1 - zB^2) = z^2B^2U'$. In terms of $s$: $U = zB = (1-s)/2$, so $U' = -s'/2 = 1/s$, because $s' = -2/s$. Also $zB^2 = B - 1 = (1-s)/(1+s)$, so $1 - zB^2 = 2s/(1+s)$, and $z = (1-s)(1+s)/4$. Therefore
$$z^2B^2U' = \frac{z(B-1)}{s} = \frac{(1-s)^2}{4s}, \qquad Q = \frac{(1-s)^2}{4s}\cdot\frac{1+s}{2s} = z\cdot\frac{1-s}{2s^2}.$$
By the computation above, $(1-s)/s^2 = \sum_n (4^n - \binom{2n}{n})z^n$, so $[z^{n+1}]Q = \frac12\left(4^n - \binom{2n}{n}\right)$, which is the sum of $p(T)$ over the plane trees with $n + 1$ nodes. $\square$

### Examples

**Example P3.8.110 (a forest from a binary tree).** Take $T = ((\bullet, \varnothing), \bullet)$ of size $3$. The forest $\rho(T)$ has two trees: the first is a root over $\rho((\bullet,\varnothing))$, which is a root with one child, so it is a path of three nodes, and the second is the single node of $\rho(\bullet)$. Its word is $UUUDDD\,UD$, and $\varphi(T) = U\,UUDD\,D\,UD$ is the same word. The sum of the depths of the nodes of the forest, with the roots at depth $1$, is $1 + 2 + 3 + 1 = 7$, which is the sum of the heights after the $U$'s.

**Example P3.8.111 (the area under all paths).** The sum of the heights after all $2n$ steps of a Dyck word is $2\sum_{\text{nodes}} d - n$, since a node at depth $d$ contributes $d$ after its $U$ and $d - 1$ after its $D$. The theorem on the path length of plane trees gives, with the depth of the roots at $1$ instead of $0$, that the sum over all Dyck words of semilength $n$ of the sum of the heights is $\left(4^n - \binom{2n}{n}\right) - nC_n$. For $n = 2$ this is $16 - 6 - 4 = 6$: the words $UDUD$ and $UUDD$ have the heights $1, 0, 1, 0$ and $1, 2, 1, 0$, which sum to $2$ and $4$.

**Example P3.8.112 (the cost of a search in a random tree).** For $n = 6$ the mean of $I$ over the $132$ binary trees is $(4^6 - 19 \cdot 132)/132 = 1588/132$, about $12.0$, whereas the complete tree on $6$ nodes has $I = 0 + 1 + 1 + 2 + 2 + 2 = 8$ and the chain has $15$.

### Exercises

Exercises 1 and 2 turn a binary tree into a forest and count forests with a given number of trees. Exercise 3 uses the reflection of the ballot theorem for another threshold, and Exercise 4 counts the returns of a path to the ground, which leads to a mean that stays bounded as $n$ grows. Exercises 5, 6 and 7 concern the least and the greatest path length, and exercise 8 asks for the checks of the totals for small trees.

1. [10] Find the plane forest $\rho(T)$ for $T = ((\bullet, \varnothing), \bullet)$ and for $T = (\bullet, (\bullet, \bullet))$, and write down the Dyck word of each forest.
2. [M25] Show that the number of plane forests of size $n$ with exactly $k$ trees is $\frac{k}{2n-k}\binom{2n-k}{n}$ for $1 \le k \le n$. Hint: delete the last $D$ of every tree of the word of the forest, and use the ballot theorem. Check $n = 4$: $5, 5, 3, 1$.
3. [M22] Show that the number of words of $n$ letters $U$ and $n$ letters $D$ in which no prefix has more $D$'s than $U$'s plus $1$ is $\binom{2n}{n} - \binom{2n}{n+2}$, and that this is $C_{n+1}$.
4. [M25] A *return* of a Dyck word is a step after which the height is $0$. Show that the total number of returns, over all Dyck words of semilength $n \ge 1$, is $\frac{3}{2n+1}\binom{2n+1}{n-1}$, and that the mean number of returns is $\frac{3n}{n+2}$, which tends to $3$. Check $n = 3$. Hint: a word with $k$ returns is the word of a forest of $k$ trees.
5. [M20] Show that $\sum_{j=1}^{n}\lfloor \lg j\rfloor = (n+1)q - 2^{q+1} + 2$ for $q = \lfloor \lg n \rfloor$.
6. [M25] Show that a binary tree with $m \ge 2$ empty subtrees (that is, with $m - 1$ nodes) has $E(T) \ge mq + 2(m - 2^q)$ for $q = \lfloor \lg m \rfloor$, with equality for some tree.
7. [M20] Show that the maximum of $I(T)$ over binary trees of size $n \ge 1$ is $n(n-1)/2$, and that exactly $2^{n-1}$ trees reach it.
8. [10] Verify $I_n = 4^n - (3n+1)C_n$ for $n = 2$ and $n = 3$ by listing the trees and their path lengths.

### Lean

Mathlib has the Dyck words, the binary trees and the bijection between them, `DyckWord.equivTreesOfNumNodesEq`, which is the map $\varphi$ of Section 8.2. The project and Mathlib do not state the plane forests, the rotation, the ballot theorem, the path lengths or their totals.

### Notes and history

TAOCP describes the rotation in Section 2.3.2, where a tree is stored as a binary tree by the two links of first child and next sibling, and it treats the number of trees and the path length in Sections 2.3.4.4 and 2.3.4.5. A binary search tree built from keys inserted in random order is not a uniformly chosen shape, and its mean internal path length is of order $n \log n$ (Section 6.2.2), where the mean over all shapes in this section is of order $n^{3/2}$.

The ballot theorem was stated by Bertrand in 1887, and André proved it in the same year by a one-to-one correspondence of the bad orders of counting; the exchange of the letters up to the first tie, as in the proof above, is the form in which that idea is usually taught. The same reflection counts the paths of Exercise 3, and the cycle lemma of Section 8.1 gives another proof of the ballot theorem.
