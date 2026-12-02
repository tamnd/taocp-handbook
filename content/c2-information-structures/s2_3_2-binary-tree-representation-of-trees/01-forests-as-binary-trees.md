---
title: Forests as binary trees
follows: "2.3.2"
nodes: [2.3.2-def-correspondence, 2.3.2-def-orders, Theorem 2.3.2A, 2.3.2-def-count, Algorithm 2.3.2D]
sources: [Knu97]
reads_with: []
requires: [C2.3, C2.3.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Forests as binary trees

### Overview

A node of a tree may have any number of children, but a node stored in computer memory has room for a fixed number of links. Section 2.3.2 of TAOCP resolves the mismatch with two links for each node, one to the first child and one to the next sibling, and the result is a binary tree. Every forest gives exactly one such binary tree, and every binary tree comes from exactly one forest, so the whole equipment of Section 2.3.1, the orders, the stacks and the threads, works on forests without change. The section closes with an application, the symbolic derivative of a formula, in which the formula is a tree and the program rewrites it. The reader needs the words of Section 2.3 and the orders of Section 2.3.1.

### The ideas

One forest of twelve nodes serves the whole chapter. Its first tree has the root $A$ with the children $B$, $C$, $D$; the node $B$ has the children $E$ and $F$, the node $D$ has the child $G$, and $G$ has the child $H$. The second tree has the root $I$ with the children $J$ and $K$, and the third tree is the single node $L$. The Dewey numbers of Section 2.3 name the nodes.

| Node | Dewey number | Node | Dewey number |
|---|---|---|---|
| A | 1 | G | 1.3.1 |
| B | 1.1 | H | 1.3.1.1 |
| E | 1.1.1 | I | 2 |
| F | 1.1.2 | J | 2.1 |
| C | 1.2 | K | 2.2 |
| D | 1.3 | L | 3 |

The idea of the representation is to give each node a link LCHILD to its first child and a link RSIB to its next sibling. The roots of the forest count as siblings of each other, in order. A node with no children has LCHILD $= \Lambda$, and the last sibling has RSIB $= \Lambda$. The table lists the links of the running forest, and the drawing below it is the resulting binary tree.

| Node | LCHILD | RSIB |
|---|---|---|
| A | B | I |
| B | E | C |
| C | none | D |
| D | G | none |
| E | none | F |
| F | none | none |
| G | H | none |
| H | none | none |
| I | J | L |
| J | none | K |
| K | none | none |
| L | none | none |

```text
                A
             /     \
          B           I
        /   \       /   \
      E       C   J       L
       \       \   \
        F       D   K
               /
              G
             /
            H
```

In the drawing a left step goes down to the first child and a right step goes across to the next sibling. The path from $A$ to $F$ is left, left, right: $A$ to $B$, $B$ to $E$, $E$ to $F$. In the forest $F$ is the second child of the first child of $A$, and its Dewey number is $1.1.2$. The two descriptions agree because each left step starts a new part of the Dewey number, and each part is one more than the number of right steps taken since the last left step (or since the start, for the first part).

The two structures also agree on the way they are walked. For the running forest the table shows the lists of the orders.

| Order | Nodes in this order |
|---|---|
| preorder of the forest | A B E F C D G H I J K L |
| preorder of the binary tree | A B E F C D G H I J K L |
| postorder of the forest | E F B C H G D A J K I L |
| inorder of the binary tree | E F B C H G D A J K I L |
| postorder of the binary tree | F E H G D C B K J L I A |

The preorder of a forest visits a root, then its subtrees, then the next root. The preorder of the binary tree visits a node, then its left subtree, which holds its children, then its right subtree, which holds its younger siblings; the two lists are the same. In the same way the postorder of a forest visits the subtrees of a root and then the root, and the inorder of the binary tree visits the left subtree first, then the node, then the right subtree; these lists agree too. The postorder of the binary tree, the third traversal, matches nothing natural in the forest.

Finally, the representation preserves the counts. Forests with $n$ nodes and binary trees with $n$ nodes are equally many, $1, 1, 2, 5, 14, 42, 132, 429, 1430$ for $n = 0, \ldots, 8$, the Catalan numbers once more. The running forest has $7$ leaves, which are $C$, $E$, $F$, $H$, $J$, $K$, $L$, and the nodes of the binary tree with no left child are the same $7$ nodes, as they must be, since a node with no children has no first child.

### Definitions, results and proofs

The correspondence has to be a definition before it can be a theorem, and the definition follows the picture: the left subtree holds the children, the right subtree the later siblings.

**Definition C2.2.3.2.1 (the correspondence, TAOCP Section 2.3.2).** Let $F = (T_1, \ldots, T_m)$ be a forest, where the tree $T_1$ has the root $u$ and the subforest $F_1$ of the subtrees of $u$. The binary tree $B(F)$ is empty if $m = 0$. Otherwise its root is $u$, its left subtree is $B(F_1)$, and its right subtree is $B(T_2, \ldots, T_m)$.

Node: 2.3.2-def-correspondence · Lean: not yet stated

The map $B$ is a bijection. Given a binary tree with root $u$, left subtree $L$ and right subtree $R$, the forest is the tree with root $u$ over the forest of $L$, followed by the trees of the forest of $R$; this map is the inverse of $B$. Each map is defined by recursion on the size, and each undoes the other by induction on the number of nodes.

For the running forest, $F = (T_1, T_2, T_3)$ with $T_3 = (L)$. Then $B(T_3)$ is the one node $L$, the right subtree of the root $I$ is $B(T_3)$, and the left subtree of $I$ is $B(J, K)$, which is $J$ with the right subtree $K$. These three facts match the table of links: $\mathrm{LCHILD}(I) = J$, $\mathrm{RSIB}(I) = L$ and $\mathrm{RSIB}(J) = K$.

The orders of the forest are needed next, so that the theorem can compare them with the orders of the binary tree.

**Definition C2.2.3.2.2 (the orders of a forest, TAOCP Section 2.3.2).** The preorder of a forest lists the root of its first tree, then the preorder of the forest of the subtrees of that root, then the preorder of the remaining trees. The postorder lists the postorder of the subtrees of the first root, then the root, then the postorder of the remaining trees.

Node: 2.3.2-def-orders · Lean: not yet stated

These are the definitions of Section 2.3 with a list of trees in place of a single tree, and both orders put the nodes of a subtree in one block. The preorder of the second tree $I(J, K)$ is $I\ J\ K$ and its postorder is $J\ K\ I$. In the whole forest these blocks come after the blocks of the first tree and before the block of $L$, so the postorder ends $J\ K\ I\ L$.

The agreement seen in the table for the running forest is no accident, and the proof shows why: the recursion that defines $B$ is the recursion that defines the orders.

**Theorem C2.2.3.2.3 (orders of the binary tree, TAOCP Section 2.3.2).** For each forest $F$, the preorder of $F$ is the preorder of $B(F)$, and the postorder of $F$ is the inorder of $B(F)$.

Node: Theorem 2.3.2A · Lean: not yet stated

A program for the preorder of the binary tree therefore also gives the preorder of the forest, with no change, and the inorder walk, with a stack or with threads as in Section 2.3.1, gives the postorder of the forest, as the table of the running forest shows.

*Proof.* Use induction on the number of nodes. For an empty forest both sides are empty. Let $F$ have the first root $u$, the subforest $F_1$ and the remaining trees $F_2$. By the definition, $B(F)$ has the root $u$, the left subtree $B(F_1)$ and the right subtree $B(F_2)$. The preorder of $B(F)$ is $u$, then the preorder of $B(F_1)$, then the preorder of $B(F_2)$. By induction these are $u$, then the preorder of $F_1$, then the preorder of $F_2$. This is the preorder of $F$. The inorder of $B(F)$ is the inorder of $B(F_1)$, then $u$, then the inorder of $B(F_2)$. By induction these are the postorder of $F_1$, then $u$, then the postorder of $F_2$, and this is the postorder of $F$. $\square$

Since $B$ is a bijection, it also answers a counting question.

**Definition C2.2.3.2.4 (the count, TAOCP Section 2.3.2).** Let $f_n$ be the number of forests with $n$ nodes. Then $f_n$ is the number of binary trees with $n$ nodes, which is $\binom{2n}{n}/(n + 1)$. A tree with $n + 1$ nodes has $f_n$ shapes, since the removal of its root leaves a forest with $n$ nodes.

Node: 2.3.2-def-count · Lean: not yet stated

The first claim follows from the bijection $B$, and the second from the fact that a tree is a root over a forest. The formula gives the counts $1, 1, 2, 5, 14, 42, 132, 429, 1430$ listed under the ideas: for $n = 4$ it is $70/5 = 14$, so there are $14$ forests with four nodes and $14$ trees with five. The derivation of the formula is the subject of Section 2.3.4.4.

### Algorithms and programs

The application of the section is a program that works on trees whose nodes have different numbers of children, which is exactly where the two-link form pays.

**Algorithm C2.2.3.2.5 (symbolic derivative, after TAOCP Algorithm 2.3.2D).** Input: a formula tree $E$ with the operators $+$ and $\times$, the variable $x$ and numbers. Output: a formula tree for the derivative of $E$ with respect to $x$. The rules are these.

Node: Algorithm 2.3.2D · Lean: not yet stated

| Formula $E$ | Derivative of $E$ |
|---|---|
| a number | $0$ |
| the variable $x$ | $1$ |
| $U + V$ | $U' + V'$ |
| $U \times V$ | $U' \times V + U \times V'$ |

The derivative of a node is built from the derivatives of its two subtrees and from copies of the subtrees, so the algorithm is a walk of the tree. The result is correct but too large, since it has many factors $1$ and terms $0$. A second pass removes them with the rules $0 + U = U$, $U + 0 = U$, $0 \times U = 0$, $1 \times U = U$, and the same with the sides reversed.

Correctness is a statement about the tree built for each subtree $S$: it is a formula whose value, for each value of $x$, is the derivative of the value of $S$. This holds for a leaf by the first two rules. For $U + V$ it follows from the sum rule of calculus and for $U \times V$ from the product rule. Each simplifying rule preserves the value of the formula, so the output is a formula for the derivative of the input.

Take $E = x \times (x \times x) + 3 \times x$. The table shows the derivative as the rules build it, and then simplified.

| Stage | Formula |
|---|---|
| input | $((x \times (x \times x)) + (3 \times x))$ |
| derivative | $(((1 \times (x \times x)) + (x \times ((1 \times x) + (x \times 1)))) + ((0 \times x) + (3 \times 1)))$ |
| simplified | $(((x \times x) + (x \times (x + x))) + 3)$ |

The input has $9$ nodes, the raw derivative has $23$ nodes and the simplified derivative has $11$. To check the result by hand, collect terms: $x^2 + x \cdot 2x + 3 = 3x^2 + 3$, which is the derivative of $x^3 + 3x$.

The raw derivative of a product copies both factors, so the size can grow quickly, and copies share nodes only if the program arranges it. A forest in the form LCHILD and RSIB gives the same program, with one more step for each node to follow the sibling links.

### The exercises

Exercises 1 to 3 are the place to begin: they ask for the inverse correspondence, the translation of Dewey numbers into paths in the binary tree, and the Dewey description of the two orders. Exercises 4 to 10 compare the orders, the null links and the counting of nodes, with Exercise 10 carrying Theorem 2.3.1A over to forests, and Exercise 20 characterizes ancestors by preorder and postorder together. Exercises 11 to 17 are about the differentiation program: drawings, the routine for $u \uparrow v$, the MIX routines COPY, DIV and PWR with the running time of COPY, and a simplifier. Exercises 18 and 19 are longer problems on oriented trees and on an order of formulas, Exercise 21 asks whether the algorithm extends to operators of degree 3 or more, and Exercise 22 concerns embedding one tree in another.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.3.2-1 | 20 | ▶ | K3 | not yet stated | X1, Exercise 2.3.2-1 |
| 2.3.2-2 | 20 | ▶ | K3 | not yet stated | X1, Exercise 2.3.2-2 |
| 2.3.2-3 | 22 |  | K1 | not yet stated | X1, Exercise 2.3.2-3 |
| 2.3.2-4 | 19 |  | K2 | not yet stated | X1, Exercise 2.3.2-4 |
| 2.3.2-5 | 23 |  | K3 | not yet stated | X1, Exercise 2.3.2-5 |
| 2.3.2-6 | 25 |  | K3 | not yet stated | X1, Exercise 2.3.2-6 |
| 2.3.2-7 | 20 | M | K2 | not yet stated | X1, Exercise 2.3.2-7 |
| 2.3.2-8 | 20 | M | K3 | not yet stated | X1, Exercise 2.3.2-8 |
| 2.3.2-9 | 21 | M | K1 | not yet stated | X1, Exercise 2.3.2-9 |
| 2.3.2-10 | 23 | M | K1 | not yet stated | X1, Exercise 2.3.2-10 |
| 2.3.2-11 | 15 |  | K8 | not yet stated | X1, Exercise 2.3.2-11 |
| 2.3.2-12 | 21 | M | K3 | not yet stated | X1, Exercise 2.3.2-12 |
| 2.3.2-13 | 26 | ▶ | K6 | not yet stated | X1, Exercise 2.3.2-13 |
| 2.3.2-14 | 21 | ▶ M | K7 | not yet stated | X1, Exercise 2.3.2-14 |
| 2.3.2-15 | 23 |  | K6 | not yet stated | X1, Exercise 2.3.2-15 |
| 2.3.2-16 | 24 |  | K6 | not yet stated | X1, Exercise 2.3.2-16 |
| 2.3.2-17 | 40 | M | K6 | not yet stated | X1, Exercise 2.3.2-17 |
| 2.3.2-18 | 25 | ▶ | K5 | not yet stated | X1, Exercise 2.3.2-18 |
| 2.3.2-19 | 35 | M | K5 | not yet stated | X1, Exercise 2.3.2-19 |
| 2.3.2-20 | 22 | ▶ M | K1 | not yet stated | X1, Exercise 2.3.2-20 |
| 2.3.2-21 | 25 |  | K2 | not yet stated | X1, Exercise 2.3.2-21 |
| 2.3.2-22 | 26 | ▶ M | K1 | not yet stated | X1, Exercise 2.3.2-22 |

### Lean

The Lean files do not reach Section 2.3.2, so nothing here is stated formally. For the binary side Mathlib has a type of binary trees, each either empty or a node with a label and two subtrees; the forest side can be a list of trees, each a root with a list of trees. The bijection is then a pair of functions defined by structural recursion, and the theorem on orders is the induction of the proof above. The derivative would need a type of formulas as well, and the cost of copying subtrees would need a model of memory, which is left out.

### Notes and history

The two-link form is the most common way to store a tree of any degree, because a node of a binary tree takes the same space whatever the number of its children. The price is that reaching the $k$th child takes $k$ steps along the sibling links.
