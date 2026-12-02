---
title: Binary trees and the Catalan numbers
follows: "2.3.4.4"
sources: [GKP94, Knu97]
reads_with: [GKP94:5.4, GKP94:7.5]
requires: [P2.6, P2.7, P3.2, P3.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Binary trees and the Catalan numbers

### Statement

A binary search tree, an expression with two-operand operators and a priority queue stored as a heap share one skeleton: a root with a left part and a right part, each of which is again such a skeleton or nothing. Before one can ask how many shapes a search tree can take, the skeleton has to be defined with no key and no operator attached to it.

**Definition P3.8.1 (binary tree).** A *binary tree* is either the *empty tree* $\varnothing$ or a pair $(L, R)$ of binary trees, which stands for a *node* with *left subtree* $L$ and *right subtree* $R$. The *size* of a binary tree is its number of nodes: $\operatorname{size}(\varnothing) = 0$ and $\operatorname{size}(L, R) = 1 + \operatorname{size}(L) + \operatorname{size}(R)$.

Lean: Mathlib has `BinaryTree`, with the empty tree `nil` and the joining of two trees under a new node, and its count of nodes `BinaryTree.numNodes` (proved in Mathlib).

The two subtrees play different parts, so a binary tree is not a tree in the sense of graph theory: $(L, \varnothing)$ and $(\varnothing, L)$ are different trees, although they look alike once the sides are forgotten.

**Example P3.8.2.** Write $\bullet$ for the one-node tree $(\varnothing, \varnothing)$. The trees of size $2$ are $(\bullet, \varnothing)$, a root with a left child, and $(\varnothing, \bullet)$, a root with a right child. There are two of them, not one.

**Example P3.8.3.** The trees of size $3$ are $(\bullet, \bullet)$, a root with two children, and the four chains $((\bullet, \varnothing), \varnothing)$, $((\varnothing, \bullet), \varnothing)$, $(\varnothing, (\bullet, \varnothing))$ and $(\varnothing, (\varnothing, \bullet))$. That makes five.

The definition cuts a tree of size $n \ge 1$ at its root into two trees whose sizes add up to $n - 1$. That is the recurrence of Section 3.3, so the count is known at once.

**Theorem P3.8.4 (the number of binary trees).** Let $b_n$ be the number of binary trees of size $n$ and $B(z) = \sum_{n \ge 0} b_n z^n$. Then $B = 1 + zB^2$ and $b_n = C_n$, so
$$b_n = \frac{1}{n+1}\binom{2n}{n}.$$

Lean: Mathlib has `BinaryTree.treesOfNumNodesEq`, the finite set of trees with $n$ nodes, and `BinaryTree.treesOfNumNodesEq_card_eq_catalan`, which says that it has `catalan n` elements (proved in Mathlib).

The equation $B = 1 + zB^2$ is the definition in the language of series: $1$ for the empty tree and $zB^2$ for a root and two subtrees. Chapter 5 shows how to write such equations down from a description of a structure with no recurrence in between.

**Example P3.8.5.** Sort the trees of size $4$ by the size of the left subtree of the root. The numbers are $C_0C_3 + C_1C_2 + C_2C_1 + C_3C_0 = 5 + 2 + 2 + 5 = 14$, so $b_4 = 14$, and the sequence continues $42, 132, 429$.

**Example P3.8.6.** For size $5$ the split is $C_0C_4 = 14$ trees with an empty left subtree, $C_1C_3 = 5$ with a left subtree of one node, $C_2C_2 = 4$ with two subtrees of two nodes, then $5$ and $14$ for the mirror cases, and $14 + 5 + 4 + 5 + 14 = 42$.

The empty subtrees of a tree are the places where a new node could be attached, and the cost of an unsuccessful search in a tree is the length of the path to one of them. The next definition gives each of them a node of its own.

**Definition P3.8.7 (extended binary tree).** The *extended tree* of a binary tree is obtained by replacing each empty subtree by a *leaf*, also called an *external node*. The original nodes are the *internal nodes*.

**Example P3.8.8.** The extended tree of $(\bullet, \varnothing)$ has two internal nodes, the root and its left child, and three leaves, two below the left child and one at the right of the root. That is five nodes.

**Example P3.8.9.** The extended tree of $\varnothing$ is a single leaf with no internal node, and the extended tree of $\bullet$ has one internal node and two leaves.

**Theorem P3.8.10 (the nodes of an extended tree).** A binary tree of size $n$ has $n + 1$ empty subtrees, so its extended tree has $n$ internal nodes, $n + 1$ leaves and $2n + 1$ nodes. Every internal node of the extended tree has two children and every leaf has none.

Lean: no statement in the project (not yet stated).

The leaves outnumber the internal nodes by one whatever the shape. The smallest case is the root alone, with one internal node and two leaves.

**Example P3.8.11.** The tree $(\bullet, \bullet)$ has $4$ empty subtrees and an extended tree with $7$ nodes. The chain $((\bullet, \varnothing), \varnothing)$ also has $4$ empty subtrees: two below the deepest node, one on the right of its parent and one on the right of the root.

**Example P3.8.12.** All $14$ trees of size $4$ have $5$ empty subtrees. So the table of the unsuccessful searches in a search tree with $4$ keys has $5$ entries, however the keys were inserted.

The second proof of the count needs nodes with any number of children, and for that the limit of two subtrees has to go.

**Definition P3.8.13 (plane tree).** A *plane tree* is a node together with an ordered list, possibly empty, of plane trees, its *subtrees*. The roots of the subtrees are the *children* of the node. The *size* of a plane tree is its number of nodes. The *degree* of a node is its number of children, and a node of degree $0$ is a *leaf*.

Lean: no statement in the project (not yet stated).

The word *plane* says that the order of the children is part of the tree. Section 8.3 returns to plane trees; here they are the setting of the cycle argument.

**Example P3.8.14.** A single node is the plane tree of size $1$, with an empty list of subtrees. A root whose list is (a single node, a node with one child) is a plane tree of size $4$.

**Example P3.8.15.** Take a root with the list (a single node, a node with one child, a single node). It has size $5$, its root has degree $3$, and it has three leaves. Changing the order of the list gives another plane tree, since the three subtrees differ.

Binary trees are plane trees of a special kind, and so are the trees whose nodes branch in the same number of ways everywhere.

**Definition P3.8.16 ($k$-branching tree).** For $k \ge 2$ a *$k$-branching tree* is a plane tree in which every node has $0$ or $k$ children. The nodes with $k$ children are its *internal* nodes.

**Example P3.8.17.** An extended binary tree is a $2$-branching tree. Conversely, a $2$-branching tree is the extended tree of exactly one binary tree: replace each leaf by $\varnothing$ and each internal node by the pair of its two subtrees. So binary trees of size $n$ correspond one to one to $2$-branching trees with $n$ internal nodes.

**Example P3.8.18.** A $k$-branching tree with $n$ internal nodes has $kn + 1$ nodes, because every node except the root is a child of an internal node, and the internal nodes have $kn$ children together. A ternary ($3$-branching) tree with $2$ internal nodes has $7$ nodes and $5$ leaves.

To count plane trees by their degrees one lists the degrees in a fixed order and studies the list.

**Definition P3.8.19 (degree word).** The *preorder* of a plane tree lists the root first and then the subtrees in the order of the list, each in preorder. The *degree word* of a plane tree is the word $(d_1, \dots, d_m)$ of the degrees of its nodes in preorder.

**Example P3.8.20.** The plane tree with the list (a single node, a node with one child) has the degree word $(2, 0, 1, 0)$: the root, the single node, the node with one child and then that child.

**Example P3.8.21.** The extended tree of $(\bullet, \varnothing)$ has the root, then its left child with two leaves, then the leaf on the right, so its degree word is $(2, 2, 0, 0, 0)$. Read $2$ as an operator with two operands and $0$ as an operand: this is the prefix form (Polish notation) of an expression with two operators and three operands.

Not every word of integers is a degree word, and the partial sums of the degrees decide which are.

**Lemma P3.8.22 (the degree words).** Let $(d_1, \dots, d_m)$ be a word of non-negative integers and put $S_j = \sum_{i \le j}(d_i - 1)$. The word is the degree word of a plane tree if and only if $S_j \ge 0$ for $1 \le j < m$ and $S_m = -1$. A plane tree is determined by its degree word.

Lean: no statement in the project (not yet stated).

The idea is that a degree word is read like a program for a stack. The number $S_j + 1$ counts the nodes that have been announced as children and not yet visited, so the word must run out of announced nodes exactly when it ends.

**Example P3.8.23.** For $(2, 0, 1, 0)$ the sums $S_j$ are $1, 0, 0, -1$, so it is a degree word. The word $(1, 0, 0)$ has the sums $0, -1, -2$, so it is not one: after $1, 0$ every announced node has been visited, and a third node would have no parent.

**Example P3.8.24.** For $(2, 2, 0, 0, 2, 0, 0)$ the sums are $1, 2, 1, 0, 1, 0, -1$, non-negative until the last. This is the word of the extended tree of $(\bullet, \bullet)$: the root, the left node with two leaves, the right node with two leaves.

The count of trees has become a count of words, and the words can be counted by an argument about cyclic shifts. The *rotation by $s$* of a word $x = (x_1, \dots, x_m)$, for $0 \le s < m$, is the word $(x_{s+1}, \dots, x_m, x_1, \dots, x_s)$.

**Lemma P3.8.25 (the cycle lemma).** Let $x_1, \dots, x_m$ be integers with sum $-1$. Exactly one of the $m$ rotations of $x$ by $s = 0, 1, \dots, m-1$ has all its proper partial sums non-negative, that is, the sum of its first $j$ terms is at least $0$ for $1 \le j < m$.

Lean: no statement in the project (not yet stated).

The idea is to follow the partial sums around a circle. After one round they have come back lower by exactly $1$, and the rotation that starts at the first lowest point never goes below its start.

**Example P3.8.26.** Take $x = (-2, 1, 0)$. The proper sums of the rotation $(-2, 1, 0)$ are $-2, -1$; those of $(1, 0, -2)$ are $1, 1$; those of $(0, -2, 1)$ are $0, -2$. Only the middle one qualifies.

**Example P3.8.27.** The sum $-1$ cannot be dropped. For $x = (0, 0, 0)$ all three rotations equal $x$, and all three have proper sums $0, 0$, so the number of qualifying rotations is $3$.

**Theorem P3.8.28 (trees with prescribed degrees).** Let $n_0, n_1, n_2, \dots$ be non-negative integers, almost all zero, with $\sum_i n_i = m$ and $\sum_i i\,n_i = m - 1$. The number of plane trees with exactly $n_i$ nodes of degree $i$ for every $i$ is
$$\frac{1}{m}\cdot\frac{m!}{n_0!\,n_1!\,n_2!\cdots}.$$

Lean: no statement in the project (not yet stated).

The fraction $m!/(n_0!\,n_1!\cdots)$ is the number of words with $n_i$ letters equal to $i$. The theorem says that exactly one word in $m$ is a degree word, which is what the cycle lemma says for the numbers $d_j - 1$.

**Example P3.8.29.** Take $m = 6$ with three leaves, one node of degree $1$ and two of degree $2$, so that $\sum i\,n_i = 1 + 4 = 5 = m - 1$. The number of trees is $\frac16\cdot\frac{720}{3!\,1!\,2!} = \frac{60}{6} = 10$: ten of the sixty words are degree words.

**Example P3.8.30.** With $n_0 = 2$ and $n_2 = 1$ the degrees sum to $2 = m - 1$ for $m = 3$, and the count is $\frac13\cdot\frac{3!}{2!\,1!} = 1$. The only tree is the root with two leaves.

**Corollary P3.8.31 (counting $k$-branching trees).** For $k \ge 2$ and $n \ge 0$ the number of $k$-branching trees with $n$ internal nodes is
$$\frac{1}{kn+1}\binom{kn+1}{n} = \frac{1}{(k-1)n+1}\binom{kn}{n}.$$
For $k = 2$ this is $\frac{1}{n+1}\binom{2n}{n} = C_n$.

Lean: no statement in the project (not yet stated).

Binary trees of size $n$ correspond one to one to $2$-branching trees with $n$ internal nodes, so this is a second proof of the formula of Section 3.3 that uses no series and no square root. For $k = 3$ the numbers are $1, 1, 3, 12, 55, 273, 1428$, and they satisfy $T = 1 + zT^3$ by the argument that gave $B = 1 + zB^2$.

**Example P3.8.32.** For $k = 3$ and $n = 3$ the count is $\frac17\binom93 = \frac{84}{7} = 12$.

**Example P3.8.33.** For $k = 2$ and $n = 5$ the count is $\frac16\binom{10}{5} = \frac{252}{6} = 42 = C_5$.

### Proof

The first theorem is Theorem A of Section 3.3 read for trees. A tree of size $n \ge 1$ is a pair $(L, R)$ with $\operatorname{size}(L) + \operatorname{size}(R) = n - 1$, and any two binary trees of these sizes can be paired, so $b_n = \sum_{k=0}^{n-1} b_k b_{n-1-k}$ for $n \ge 1$, and $b_0 = 1$ for the empty tree. This is the recurrence of Definition P3.3.30, which determines the sequence, so $b_n = C_n$. The coefficient of $z^n$ in $zB^2$ is $\sum_k b_kb_{n-1-k}$ for $n \ge 1$ and $0$ for $n = 0$, which gives $B = 1 + zB^2$. The closed form is part of Theorem A of Section 3.3. $\square$

For the nodes of an extended tree, let $e(T)$ be the number of empty subtrees of $T$. Then $e(\varnothing) = 1$, since the empty tree is its own empty subtree, and $e(L, R) = e(L) + e(R)$, since the empty subtrees of $(L, R)$ are those of $L$ together with those of $R$. The claim $e(T) = \operatorname{size}(T) + 1$ holds for $\varnothing$. If it holds for $L$ and $R$, then $e(L, R) = \operatorname{size}(L) + 1 + \operatorname{size}(R) + 1 = \operatorname{size}(L, R) + 1$. By induction on the size, $e(T) = n + 1$. The leaves of the extended tree are the empty subtrees, so there are $n + 1$ of them. The internal nodes are the $n$ nodes of $T$, and $n + (n + 1) = 2n + 1$. An internal node has the two subtrees of its pair as children, and each of them is a node or a leaf, so it has two children. A leaf has none. $\square$

For the lemma on degree words, call a word of non-negative integers a *tree word* if $S_j \ge 0$ for $j < m$ and $S_m = -1$. For a plane tree $T$ whose root has the subtrees $T_1, \dots, T_d$, the degree word is $w(T) = d\,w(T_1)\cdots w(T_d)$, the degree of the root followed by the words of the subtrees, since the preorder visits the root and then each subtree in turn. Everything follows from one decomposition: a tree word $x = (d, \dots)$ of length $m$ is $d\,x^{(1)}\cdots x^{(d)}$ for exactly one choice of $d$ tree words $x^{(1)}, \dots, x^{(d)}$.

To find the decomposition, note first that $d = 0$ gives $S_1 = -1$, and $S_j \ge 0$ for $j < m$ then forces $m = 1$, the empty decomposition. For $d \ge 1$ the first sum is $S_1 = d - 1 \ge 0$. Each step $d_i - 1$ is at least $-1$, so the sums go down by at most $1$ at a time, and since $S_m = -1 = (d - 1) - d$ they reach each of the levels $d - 2, \dots, 0, -1$. Let $j_i$ be the first index with $S_{j_i} = d - 1 - i$ for $i = 1, \dots, d$, and put $j_0 = 1$. Then $j_0 < j_1 < \cdots < j_d$, and $j_d = m$, because the level $-1$ is not reached before the end. Let $x^{(i)}$ be the part of the word from position $j_{i-1} + 1$ to position $j_i$. Its sums, counted from its start, are $S_j - S_{j_{i-1}} = S_j - (d - i)$. Before $j_i$ the sum $S_j$ is at least $d - i$, because it has not yet reached the level $d - i - 1$ and cannot jump over it, so these sums are non-negative. At $j_i$ the sum is $-1$. So each $x^{(i)}$ is a tree word, and $x = d\,x^{(1)}\cdots x^{(d)}$. The decomposition is unique. Let $x = d\,y^{(1)}\cdots y^{(d)}$ with tree words $y^{(i)}$. At the end of $y^{(1)}\cdots y^{(i)}$ the sum is $d - 1 - i$. Before that point it is larger, because the sums inside each $y^{(l)}$ are non-negative before its end and sit on top of the level $d - l$ at which it starts. So each cut lies at the first arrival at the level, which is $j_i$.

Now induct on the length $m$ of a tree word $x$. For $m = 1$ the only tree word is $(0)$, the word of a single node. For $m > 1$ write $x = d\,x^{(1)}\cdots x^{(d)}$. The words $x^{(i)}$ are shorter, so by the induction hypothesis each is $w(T_i)$ for exactly one tree $T_i$, and then $x = w(T)$ for $T = (T_1, \dots, T_d)$. If $x = w(T')$ for a plane tree $T'$, then the root of $T'$ has degree $d$ and $w(T') = d\,w(T'_1)\cdots w(T'_d)$, a decomposition into tree words once it is shown that each $w(T'_i)$ is a tree word. By the uniqueness of the decomposition and the induction hypothesis, $T' = T$. To see that the word of a tree is a tree word, suppose the words $w(T_i)$ are tree words. The sums of $d\,w(T_1)\cdots w(T_d)$ are $d - 1$ after the first letter. Inside the piece $w(T_i)$ they are $(d - i)$ plus a sum of $w(T_i)$, hence at least $d - i \ge 0$ before the end of the piece. At the end of the piece number $i$ they are $d - 1 - i$, which is $\ge 0$ for $i < d$ and $-1$ for $i = d$. So the word is a tree word, and the lemma is proved. $\square$

The cycle lemma is proved on the circle of partial sums. Let $S_j = x_1 + \cdots + x_j$ for $0 \le j \le m$, so $S_0 = 0$ and $S_m = -1$, and extend the sums to all $j \ge 0$ by $S_{j+m} = S_j - 1$, which is the sum of the first $j + m$ terms of the sequence repeated forever. The rotation by $s$ has the sums $S_{s+t} - S_s$ for $t = 1, \dots, m - 1$, so all its proper sums are non-negative if and only if $S_{s+t} \ge S_s$ for $0 < t < m$. Call such an $s$ *good*. Let $\mu$ be the least of $S_0, \dots, S_{m-1}$ and let $s_0$ be the smallest index in $\{0, \dots, m-1\}$ with $S_{s_0} = \mu$. Then $s_0$ is good. For $s_0 < j < m$ the sum $S_j$ is at least $\mu$. For $m \le j < s_0 + m$ the sum is $S_j = S_{j-m} - 1$ with $j - m < s_0$, and $S_{j-m} > \mu$ by the choice of $s_0$, so $S_{j-m} \ge \mu + 1$ because the sums are integers, and $S_j \ge \mu$. Conversely, let $s$ be good. For $s < j < m$ the condition says $S_j \ge S_s$. For $0 \le i < s$ the index $j = i + m$ lies strictly between $s$ and $s + m$, so the condition says $S_i - 1 \ge S_s$, that is, $S_i > S_s$. So $S_s$ is the least of $S_0, \dots, S_{m-1}$, and it is strictly less than all the earlier ones, which means $s = s_0$. Exactly one rotation qualifies. $\square$

For the theorem on prescribed degrees, let $W$ be the set of words with $n_i$ letters equal to $i$ for every $i$; it has $N = m!/(n_0!\,n_1!\cdots)$ elements. Each $x \in W$ has $\sum_j (x_j - 1) = \sum_i i\,n_i - m = -1$, so by the cycle lemma exactly one of its $m$ rotations is a word with all proper sums of $x_j - 1$ non-negative, that is, a tree word. Count the pairs $(x, s)$ with $x \in W$ and $0 \le s < m$ for which the rotation of $x$ by $s$ is a tree word. By the cycle lemma there are $N$ pairs, one for each $x$. For a fixed $s$ the rotation by $s$ is a one-to-one map of $W$ onto itself, so for each tree word $y \in W$ there is exactly one $x$ with the rotation of $x$ by $s$ equal to $y$. So the number of pairs is $m$ times the number of tree words in $W$. Hence $W$ contains $N/m$ tree words, and by the lemma on degree words these are the degree words of the plane trees with the given degrees, one tree for each word. $\square$

For the corollary, a $k$-branching tree with $n$ internal nodes has $m = kn + 1$ nodes, with $n_k = n$ and $n_0 = (k-1)n + 1$. Then $\sum_i i\,n_i = kn = m - 1$, and the theorem gives $\frac{1}{kn+1}\cdot\frac{(kn+1)!}{n!\,((k-1)n+1)!} = \frac{1}{kn+1}\binom{kn+1}{n}$. Since $\binom{kn+1}{n} = \frac{kn+1}{(k-1)n+1}\binom{kn}{n}$, this equals $\frac{1}{(k-1)n+1}\binom{kn}{n}$. For $k = 2$ the second form is $\frac{1}{n+1}\binom{2n}{n}$, and by the correspondence of binary trees with $2$-branching trees this is the number of binary trees of size $n$. $\square$

### Examples

**Example P3.8.34 (the five trees of size 3 as words).** The extended trees of the five binary trees of size $3$ have words of length $7$ with three $2$'s and four $0$'s: $(\bullet, \bullet)$ gives $2\,2\,0\,0\,2\,0\,0$, and the four chains in the order of the list above give $2\,2\,2\,0\,0\,0\,0$, $2\,2\,0\,2\,0\,0\,0$, $2\,0\,2\,2\,0\,0\,0$ and $2\,0\,2\,0\,2\,0\,0$. These are five of the $\binom73 = 35$ words with three $2$'s, and the cycle lemma says that exactly one word in $7$ is a tree word, $35/7 = 5$.

**Example P3.8.35 (the cycle lemma at work).** The word $0\,2\,0\,2\,0\,0\,2$ has three $2$'s and four $0$'s but is not a tree word, since $S_1 = -1$. Its sums $S_1, \dots, S_7$ are $-1, 0, -1, 0, -1, -2, -1$, and among $S_0, \dots, S_6$ the least is $S_6 = -2$, so $s_0 = 6$. The rotation by $6$ is $2\,0\,2\,0\,2\,0\,0$, which is the last word of the previous example, and it is the only rotation of the word that is a tree word.

**Example P3.8.36 (ternary trees).** The same argument as for binary trees gives $T = 1 + zT^3$ for the series of the $3$-branching trees, so $t_n = [z^{n-1}]T^3$ and each coefficient needs only the earlier ones. From $T = 1 + z + 3z^2 + 12z^3 + \cdots$ the cube has the coefficients $1$, $3$, $3\cdot 3 + 3\cdot 1 = 12$ and $3\cdot 12 + 6\cdot 1\cdot 3 + 1 = 55$ at $z^0, \dots, z^3$. So $t_4 = 55$, and the corollary gives $\frac{1}{13}\binom{13}{4} = \frac{715}{13} = 55$ as well. The cycle argument has reached the count of ternary trees without solving a cubic equation, which is the point of it.

**Example P3.8.37 (all plane trees with four nodes).** The degrees of a plane tree with $4$ nodes sum to $3$, so the multisets of degrees are $\{3,0,0,0\}$, $\{2,1,0,0\}$ and $\{1,1,1,0\}$. By the theorem they give $\frac14\cdot\frac{4!}{3!\,1!} = 1$, $\frac14\cdot\frac{4!}{2!\,1!\,1!} = 3$ and $\frac14\cdot\frac{4!}{3!\,1!} = 1$ trees: the star, the path, and three trees with one node of degree $2$ and one of degree $1$ (two with the root of degree $2$, the other with a root of degree $1$ above a node of degree $2$). The total is $5 = C_3$, which is the number of plane trees with $4$ nodes that Section 8.3 finds in general.

### Exercises

Exercise 1 trains the reading of a degree word. Exercises 2 and 3 count special families of binary and ternary trees, 4 and 5 use the equation $B = 1 + zB^2$ with a second marker, and 6 extends the cycle lemma to the form that Section 8.3 needs for the paths with several returns to the ground.

1. [10] Decide which of the words $(2,0,2,0,0)$, $(2,0,0,0)$, $(1,2,0,0,0)$, $(1,2,0,0)$ and $(0,0)$ are degree words of plane trees, and draw the trees of those that are.
2. [M15] Let a binary tree have no node with exactly one child. Show that its size is odd, and that the number of such trees of size $2m + 1$ is $C_m$. Check that for size $7$ the count is $5$.
3. [M18] Show that the number $t_n$ of ternary trees with $n$ internal nodes satisfies $t_n = \sum_{i+j+l = n-1} t_it_jt_l$, compute $t_1, \dots, t_5$ by this recurrence and compare with $\frac{1}{3n+1}\binom{3n+1}{n}$.
4. [M25] Let $\ell(T)$ be the number of nodes of a binary tree $T$ that have no child. Find the series $\sum_T \ell(T) z^{\operatorname{size}(T)}$ with a second variable that marks these nodes, and show that the sum of $\ell(T)$ over all binary trees of size $n \ge 1$ is $\binom{2n-2}{n-1}$. Find the mean for $n = 3$ and $n = 4$.
5. [M25] A binary tree is *left-led* if every node that has a right child also has a left child. Show that the number of left-led binary trees of size $n \ge 1$ is the Motzkin number $M_{n-1}$ of Example P3.3.38, by checking that $B = 1 + zM$ solves the equation of these trees. Check $n = 5$ against the list $1, 1, 2, 4, 9$.
6. [M26] Let $x_1, \dots, x_m$ be integers, each at least $-1$, with sum $-k$ for some $k \ge 1$. Prove that exactly $k$ of the $m$ rotations have all proper partial sums greater than $-k$. Show with an example that the hypothesis $x_i \ge -1$ cannot be dropped.

### Lean

Mathlib defines binary trees, the finite sets of trees with a given number of nodes, and proves that their number is the Catalan number, with the formula by the central binomial coefficient. The project states neither the extended trees nor the degree words, and the cycle lemma and the count by degrees are not formalised anywhere. The count in Mathlib is by the first of the two arguments of this section, the splitting at the root, and says nothing about the second.

### Notes and history

TAOCP counts binary trees in Section 2.3.4.4, with the equation for the generating function, and the numbers of the trees that Section 2.3.1 defines are those of this section. The second proof, by the cycle lemma, is the one that carries over to trees of any prescribed degrees; Chapter 9 gets the same count from the Lagrange formula, with the equation $T = z\,\varphi(T)$ in place of the cyclic shifts.

The cycle lemma was found by Dvoretzky and Motzkin in 1947 for the counting of sequences, and the form with sum $-k$ of Exercise 6 is the one that counts forests of several trees. The degree word of a tree is the Polish notation of Łukasiewicz, the way of writing an expression with the operator before its operands that needs no parentheses; the test of the partial sums is the usual test that such a string is well formed.

The numbers that count the triangulations of a polygon were found by Euler and Segner in the middle of the eighteenth century, and they carry the name of Catalan because of his paper on the number of ways to put parentheses in a product, of 1838.
