---
title: The words for trees
follows: "2.3"
nodes: [2.3-def-tree, 2.3-def-family, 2.3-def-ordered, 2.3-def-dewey, 2.3-def-binary, 2.3-(1), 2.3-(2), 2.3-(3)]
sources: [Knu97]
reads_with: []
requires: [C2.2.2.3, P3]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The words for trees

### Overview

A tree is a set of nodes with one root, where the nodes other than the root fall into smaller trees. Section 2.3 of TAOCP defines this notion, adds an order among the subtrees, defines the binary tree as a different notion, and gives the terms of the family tree for talking about both. The section also shows that a tree can be written in several ways: a diagram, nested sets, nested parentheses, an indented list and a list of Dewey decimal numbers. It ends with the arithmetic formula as a tree and with the Lists of Section 2.3.5, which allow sharing and so are more than trees. Section 2.3 uses the partial orders of Section 2.2.3 and the stack of Section 2.2.1. The sections after it use its words in every line.

### The ideas

**One recursive definition.** A tree is a root and a row of trees. Each statement about trees is proved by induction on the number of nodes. The proof removes the root and looks at the subtrees, which have fewer nodes.

**The running example.** This chapter uses one tree with eleven nodes. Its root is $P$. The root has three children $Q$, $R$, $S$ in this order. The node $Q$ has the children $T$ and $U$, and $U$ has one child $X$. The node $R$ has no child. The node $S$ has the children $V$ and $W$, and $W$ has the children $Y$ and $Z$. The diagram has the root on top and the leaves below. Most charts drawn by hand grow downward, and the words "subtree" and "deep" fit this direction.

```text
                 P
        +--------+--------+
        Q        R        S
      +-+-+              +-+-+
      T   U              V   W
          |                +-+-+
          X                Y   Z
```

**Four more forms of the same tree.** Nested parentheses write each node, and then its children in a bracket:

```text
P(Q(T U(X)) R S(V W(Y Z)))
```

The indented list puts each node on its own line, with two more spaces for each level:

```text
P
  Q
    T
    U
      X
  R
  S
    V
    W
      Y
      Z
```

The nested sets give each node the set of the nodes of its own subtree, the node included. The set of $P$ holds all eleven nodes. The set of $Q$ is $\{Q, T, U, X\}$ and the set of $U$ is $\{U, X\}$. The set of $R$ is $\{R\}$. The set of $S$ is $\{S, V, W, Y, Z\}$ and the set of $W$ is $\{W, Y, Z\}$. The leaves give one-element sets. Any two of these eleven sets are disjoint, or one holds the other. A program checked all $121$ pairs. The last form is the list of Dewey decimal numbers, which the definition of Dewey decimal notation below defines.

**One scan turns parentheses into Dewey numbers.** The scan keeps a stack of counters. Each counter counts the children read so far in one open bracket. A label adds one to the top counter, and the whole stack, read from bottom to top, is the Dewey number of the label. An open bracket pushes a counter $0$. A close bracket pops one counter. The stack starts as the single counter $0$. The table is the scan of the parentheses of the running example. The column "stack" shows the counters after the symbol is read.

| Symbol | Stack after the symbol | Dewey number of the label |
|---|---|---|
| P | 1 | 1 |
| ( | 1 0 |  |
| Q | 1 1 | 1.1 |
| ( | 1 1 0 |  |
| T | 1 1 1 | 1.1.1 |
| U | 1 1 2 | 1.1.2 |
| ( | 1 1 2 0 |  |
| X | 1 1 2 1 | 1.1.2.1 |
| ) | 1 1 2 |  |
| ) | 1 1 |  |
| R | 1 2 | 1.2 |
| S | 1 3 | 1.3 |
| ( | 1 3 0 |  |
| V | 1 3 1 | 1.3.1 |
| W | 1 3 2 | 1.3.2 |
| ( | 1 3 2 0 |  |
| Y | 1 3 2 1 | 1.3.2.1 |
| Z | 1 3 2 2 | 1.3.2.2 |
| ) | 1 3 2 |  |
| ) | 1 3 |  |
| ) | 1 |  |

The stack has at most four counters, and the deepest nodes $X$, $Y$, $Z$ have four numbers in their Dewey names. At the end the stack holds the single counter $1$, which is the number of trees in the forest. The scan reads the string once and does one stack operation per symbol.

### Definitions, results and proofs

**Definition C2.2.3.1 (tree, degree, level, TAOCP Section 2.3).** A tree is a finite nonempty set $T$ of nodes with two properties. One node of $T$ is the root. The other nodes of $T$ fall into $m \ge 0$ disjoint sets $T_1, \ldots, T_m$, and each of these is a tree. The trees $T_1, \ldots, T_m$ are the subtrees of the root. The number $m$ is the degree of the root. A node of degree $0$ is a leaf, also called a terminal node. The level of a node is $0$ for the root, and it is $k + 1$ for a node that has level $k$ in a subtree of the root. The height of the tree is the largest level.

Node: 2.3-def-tree · Lean: not yet stated

*Explanation.* The definition uses trees to define trees, but the sets $T_i$ are smaller than $T$, so the definition ends. A tree is never empty: it has a root. The root has no parent. Each other node is the root of a subtree of a subtree of $\ldots$ of the tree, and it sits at the end of exactly one chain of such steps from the root. The number of steps is its level. Exercise 3 asks the proof that the path from a node up to the root is unique. The proof is by induction on the number of nodes, as most proofs on trees are.

*Example 1.* The running example is a tree with root $P$. The nodes other than $P$ fall into three sets: $\{Q, T, U, X\}$, $\{R\}$ and $\{S, V, W, Y, Z\}$. Each is a tree. The root of the first is $Q$, and the rest of it falls into $\{T\}$ and $\{U, X\}$. So $P$ has degree $3$, $Q$ has degree $2$, $U$ has degree $1$, and $T$ and $R$ are leaves. The table gives all eleven nodes. The Dewey numbers are defined below. The level of a node is the length of its Dewey number minus one.

| Node | Dewey number | Level | Degree |
|---|---|---|---|
| $P$ | 1 | 0 | 3 |
| $Q$ | 1.1 | 1 | 2 |
| $T$ | 1.1.1 | 2 | 0 |
| $U$ | 1.1.2 | 2 | 1 |
| $X$ | 1.1.2.1 | 3 | 0 |
| $R$ | 1.2 | 1 | 0 |
| $S$ | 1.3 | 1 | 2 |
| $V$ | 1.3.1 | 2 | 0 |
| $W$ | 1.3.2 | 2 | 2 |
| $Y$ | 1.3.2.1 | 3 | 0 |
| $Z$ | 1.3.2.2 | 3 | 0 |

The tree has six leaves ($T$, $X$, $R$, $V$, $Y$, $Z$) and height $3$. The degrees add to $3 + 2 + 0 + 1 + 0 + 0 + 2 + 0 + 2 + 0 + 0 = 10$, which is one less than the number of nodes.

*Example 2.* A tree with one node has a root and no subtree, so its degree is $0$ and its height is $0$. A tree with three nodes in a chain, $A$ above $B$ above $C$, has root $A$ with one subtree $\{B, C\}$, whose root $B$ has one subtree $\{C\}$. The levels are $0$, $1$, $2$.

*Result (the number of links).* A tree with $n$ nodes has degrees that add to $n - 1$. *Proof.* Induction on $n$. For $n = 1$ the only degree is $0$. Let $n > 1$. The root has degree $m$ and subtrees with $n_1, \ldots, n_m$ nodes, with $n_1 + \cdots + n_m = n - 1$. The degrees of the nodes of the subtree $T_i$ add to $n_i - 1$ by induction. The sum for the whole tree is $m + \sum_i (n_i - 1) = m + (n - 1) - m = n - 1$. $\square$ In the running example this gives $10 = 11 - 1$, as the table shows.

**Definition C2.2.3.2 (the family words, TAOCP Section 2.3).** Let $Y$ be a node and let $X$ be the root of one of the subtrees of $Y$. Then $Y$ is the parent of $X$, and $X$ is a child of $Y$. Two children of the same parent are siblings. The ancestors of $X$ are the parent of $X$, the parent of that parent, and so on up to the root. The descendants of $X$ are the nodes of the subtree of $X$ other than $X$. When a node counts as its own ancestor and descendant, the words are inclusive, and otherwise they are proper.

Node: 2.3-def-family · Lean: not yet stated

*Explanation.* The words come from the lineal chart of a family, where each person has at most one drawn parent. The root is the only node with no parent. Each other node has exactly one parent. A pedigree, which shows the ancestors of one person, may show the same person twice, so it is a tree only if a person in the role of one parent is a node of its own. The relations of the table below are the ones that the algorithms of the next sections use most.

*Example.* In the running example the children of $P$ are $Q$, $R$, $S$, and they are siblings. The parent of $Y$ is $W$. The proper ancestors of $Y$ are $W$, $S$ and $P$, and the inclusive ancestors are $Y$, $W$, $S$ and $P$. The descendants of $S$ are $V$, $W$, $Y$ and $Z$. The descendants of $Q$ are $T$, $U$ and $X$. The sibling of $V$ is $W$. The nodes $T$ and $V$ are first cousins, since their parents $Q$ and $S$ are siblings. All of these were read from the parent table of the tree by a program.

**Definition C2.2.3.3 (ordered tree and forest, TAOCP Section 2.3).** A tree is ordered when its subtrees $T_1, \ldots, T_m$ come in a fixed order, and the order is part of the tree. Two ordered trees are the same only if the roots have the same degree and the subtrees agree in order, one by one. A forest is an ordered set of zero or more disjoint trees. In this book, trees are ordered unless the text says otherwise.

Node: 2.3-def-ordered · Lean: not yet stated

*Explanation.* A computer stores the subtrees in some order, and the order cannot be avoided. So the ordered tree is the normal case. A forest and a tree are almost the same thing. If the root of a tree is deleted, the subtrees form a forest. If one new node is placed above the trees of a forest, the result is a tree. The first operation applied to the running example gives the forest of three trees $Q(T\ U(X))$, $R$ and $S(V\ W(Y\ Z))$ with $10$ nodes.

*Example.* A tree with four nodes is a root and a forest of three nodes. There are five such forests, so there are five ordered trees with four nodes. They are drawn below.

```text
(a)       (b)       (c)       (d)       (e)
   x         x         x         x         x
  /|\       / \       / \        |         |
 x x x     x   x     x   x       x         x
               |     |          / \        |
               x     x         x   x       x
                                           |
                                           x
```

The trees (b) and (c) are different ordered trees: in (b) the leaf comes first, in (c) the node with a child comes first. As unordered trees they are the same, so there are only four unordered trees with four nodes. A program listed all ordered trees with $n$ nodes for $n = 1, \ldots, 7$ and found $1, 1, 2, 5, 14, 42, 132$ of them. The unordered counts are $1, 1, 2, 4, 9, 20, 48$.

**Definition C2.2.3.4 (Dewey decimal notation, TAOCP Section 2.3).** In a forest, the root of the $k$th tree gets the number $k$. If a node has the number $\alpha$ and degree $m$, its children get $\alpha.1, \alpha.2, \ldots, \alpha.m$, in the order of the subtrees.

Node: 2.3-def-dewey · Lean: not yet stated

*Explanation.* The number of a node is the list of child numbers on the way from the root. Four facts follow, each by induction on the level. First, the number of the parent of $\alpha.k$ is $\alpha$. Second, the numbers of the ancestors of a node are the prefixes of its number. Third, the level of a node is the number of its parts minus one in a tree, where the root has the number $1$. Fourth, sort the numbers by comparing their first parts, then their second parts, and so on, with a shorter number before every longer number that starts with it. This order lists the nodes in preorder: first the root, then the first subtree in preorder, then the second subtree, and so on. Proof of the fourth fact by induction on the size: the root $1$ comes first because it is a prefix of all other numbers. Any other number starts with $1.k$ for one $k$, and the numbers that start with $1.k$ are exactly the nodes of the subtree $T_k$, with $1.k$ in place of the root number. Those blocks for $k = 1, 2, \ldots, m$ come in this order, and inside each block the order is preorder by induction. $\square$ A finite nonempty set of numbers of the form $1.a_1.\cdots.a_k$, with $k \ge 0$ and positive parts, is the Dewey notation of a tree when it holds with each number $\alpha.m$ also $\alpha.(m-1)$ for $m > 1$ and $\alpha$ for $m = 1$. Exercise 14 asks to prove this.

*Example 1.* The numbers of the running example are in the table above. Listed in sorted order they are $1$, $1.1$, $1.1.1$, $1.1.2$, $1.1.2.1$, $1.2$, $1.3$, $1.3.1$, $1.3.2$, $1.3.2.1$, $1.3.2.2$. This is the order $P, Q, T, U, X, R, S, V, W, Y, Z$, which is the order of the indented list and of the nodes in the parenthesis string. A program sorted the numbers and found this order. The proper ancestors of $1.3.2.1$ are the prefixes $1.3.2$, $1.3$ and $1$, which are $W$, $S$ and $P$.

*Example 2.* A table with two rows and three columns is a tree of nine nodes. The root is the table. It has two children, the rows, and each row has three children, the entries. The entry in row 2, column 3 has the number $1.2.3$. The tree keeps the rows as subtrees, but the columns are not subtrees of anything, so the tree shows the rows and does not show the columns.

**Definition C2.2.3.5 (binary tree, TAOCP Section 2.3).** A binary tree is a finite set of nodes that is either empty, or it has a root and two disjoint binary trees, the left subtree and the right subtree of the root.

Node: 2.3-def-binary · Lean: not yet stated

*Explanation.* A binary tree is not a special case of a tree. It is a different notion. It can be empty, and a tree cannot. A node with one subtree must say whether the subtree is on the left or on the right, and a tree has no such choice. The definition is the type of a pointer structure with two links, which Section 2.3.1 uses.

*Example.* The binary trees with three nodes are the five below, drawn with the root on top.

```text
(a)       (b)       (c)       (d)       (e)
x         x          x          x           x
 \         \        / \        /           /
  x         x       x   x     x           x
   \       /                   \         /
    x     x                     x       x
```

In (a) the root has only a right child, and that child has only a right child. In (b) the root has a right child that has a left child. In (c) the root has two children. In (d) the root has a left child that has a right child. In (e) the root has a left child that has a left child. A program that lists all binary trees with $n$ nodes found $1, 1, 2, 5, 14, 42, 132, 429$ of them for $n = 0, \ldots, 7$. These are the same numbers as the ordered trees with $n + 1$ nodes. A one-to-one map between the two classes is the main subject of Section 2.3.2.

**Example C2.2.3.6 (two binary trees that are one tree, TAOCP eq. 2.3(1)).** A root with one node on its left and a root with one node on its right are two different binary trees, and as trees both have a root with one child.

Node: 2.3-(1) · Lean: not yet stated

*Explanation.* The first of the two has the root with an empty right subtree. The second has the root with an empty left subtree. The two sets of nodes are the same, but the subtrees differ. This is the smallest case of the rule that a binary tree has more information than the tree of its nodes.

```text
    x             x
   /               \
  x                 x
```

*Example.* Forget the difference between left and right in the five binary trees with three nodes. Four of them, (a), (b), (d) and (e), become the chain of three nodes, and (c) becomes the root with two children. So the chain has four binary versions and the root with two children has one, and $4 + 1 = 5$ agrees with the list.

**Example C2.2.3.7 (a formula as a tree, TAOCP eq. 2.3(2)).** The formula $p(q + r/s) - t$ has an operator at each internal node and a name at each leaf. The subtraction is the root, and its children are the product and $t$. The product has the children $p$ and the sum. The sum has the children $q$ and the quotient, and the quotient has the children $r$ and $s$.

Node: 2.3-(2) · Lean: not yet stated

```text
            -
        +---+---+
        *       t
      +-+-+
      p   +
        +-+-+
        q   /
          +-+-+
          r   s
```

*Explanation.* The order of the operations is in the tree, so the formula needs no brackets. The tree has nine nodes, five leaves and four operators. The leaves are the names $p, q, r, s, t$ and the operators have degree $2$. A postorder walk, which visits the children before the node, gives $p\ q\ r\ s\ /\ +\ *\ t\ -$, and Section 2.3.1 defines the walk. Read with a stack, this string computes the value. Take $p = 2$, $q = 3$, $r = 8$, $s = 4$ and $t = 1$. The state of the stack after each symbol is in the table, which a program checked.

| Symbol | Stack after the symbol |
|---|---|
| $p$ | 2 |
| $q$ | 2, 3 |
| $r$ | 2, 3, 8 |
| $s$ | 2, 3, 8, 4 |
| $/$ | 2, 3, 2 |
| $+$ | 2, 5 |
| $*$ | 10 |
| $t$ | 10, 1 |
| $-$ | 9 |

The value is $2(3 + 8/4) - 1 = 9$. The tree and the string have the same information, since a string of this form has only one tree.

**Definition C2.2.3.8 (List, TAOCP eq. 2.3(3)).** An atom is an object of the universe of the program that is not a List. A List is a finite sequence of zero or more elements, and each element is an atom or a List. The index notation $L[i]$ is the $i$th element of $L$, and $L[i, j]$ means $(L[i])[j]$.

Node: 2.3-(3) · Lean: not yet stated

*Explanation.* A forest is a special case of a List, with the Lists as the trees. The big difference is that Lists may overlap: the same sub-List may be an element of two Lists, and a List may contain itself. The overlap cannot be drawn as a tree, since the trees of a forest are disjoint. Section 2.3.5 studies Lists and their storage.

*Example.* Let $L = (a, (b, (c)), (), d)$. It has four elements: the atom $a$, the List $(b, (c))$, the empty List $()$ and the atom $d$. Then $L[2] = (b, (c))$, $L[2, 2] = (c)$, $L[2, 2, 1] = c$ and $L[4] = d$. The tree of $L$ has the List $L$ as the root with four children. Below the root it has the List $(b, (c))$ with the children $b$ and $(c)$, and $(c)$ has the child $c$. The tree has $8$ nodes: $L$, $a$, $(b, (c))$, $b$, $(c)$, $c$, $()$ and $d$. A program checked the indices by a nested array. For the List $M = (a, M)$, the element $M[2]$ is $M$ again. It has infinitely many levels, so it is not a tree.

### Algorithms and programs

Section 2.3 has no algorithm. The scan of the parentheses in The ideas is a small procedure with a stack, and its run is the table there.

### The exercises

The table has the 22 exercises of Section 2.3. The Kind column is the kind that X1 gives to its solution.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.3-1 | 18 | | K3 | not yet stated | X1, Exercise 2.3-1 |
| 2.3-2 | 20 | | K3 | not yet stated | X1, Exercise 2.3-2 |
| 2.3-3 | 20 | M | K1 | not yet stated | X1, Exercise 2.3-3 |
| 2.3-4 | 01 | | K2 | not yet stated | X1, Exercise 2.3-4 |
| 2.3-5 | 02 | | K3 | not yet stated | X1, Exercise 2.3-5 |
| 2.3-6 | 21 | ▶ | K3 | not yet stated | X1, Exercise 2.3-6 |
| 2.3-7 | 23 | | K1 | not yet stated | X1, Exercise 2.3-7 |
| 2.3-8 | 03 | ▶ | K3 | not yet stated | X1, Exercise 2.3-8 |
| 2.3-9 | 00 | | K3 | not yet stated | X1, Exercise 2.3-9 |
| 2.3-10 | 20 | M | K2 | not yet stated | X1, Exercise 2.3-10 |
| 2.3-11 | 32 | ▶ HM | K1 | not yet stated | X1, Exercise 2.3-11 |
| 2.3-12 | 23 | M | K1 | not yet stated | X1, Exercise 2.3-12 |
| 2.3-13 | 10 | | K3 | not yet stated | X1, Exercise 2.3-13 |
| 2.3-14 | 22 | M | K1 | not yet stated | X1, Exercise 2.3-14 |
| 2.3-15 | 20 | ▶ | K1 | not yet stated | X1, Exercise 2.3-15 |
| 2.3-16 | 20 | | K3 | not yet stated | X1, Exercise 2.3-16 |
| 2.3-17 | 01 | | K3 | not yet stated | X1, Exercise 2.3-17 |
| 2.3-18 | 08 | | K3 | not yet stated | X1, Exercise 2.3-18 |
| 2.3-19 | 15 | | K3 | not yet stated | X1, Exercise 2.3-19 |
| 2.3-20 | 21 | ▶ M | K1 | not yet stated | X1, Exercise 2.3-20 |
| 2.3-21 | 22 | M | K3 | not yet stated | X1, Exercise 2.3-21 |
| 2.3-22 | 21 | ▶ | informal | not yet stated | X1, Exercise 2.3-22 |

Exercises 1 and 2 count the trees on three labeled nodes, ordered and unordered, and they are the first test of the definitions. Exercise 3 proves the unique path to the root, the model of the later proofs. Exercises 4, 5, 6, 7, 13 and 17 are on the words and the Dewey numbers: levels, siblings, cousins, the path of a node and the parent of a node. Exercises 8 and 9 are one-line tests of the definition of the binary tree. Exercises 10, 11 and 12 are on nested sets and partial orders, and exercise 11 extends trees to infinite sets. Exercise 14 proves the closed-set form of Dewey notation. Exercise 15 gives names to the nodes of a binary tree. Exercise 16 draws two formulas. Exercises 18 and 19 are on the index notation of Lists. Exercise 20 shows that a 0-2-tree has an odd number of nodes and links the 0-2-trees to binary trees, a step toward Section 2.3.2. Exercise 21 counts the leaves from the degrees. Exercise 22 draws a binary tree by a split of a rectangle.

### Lean

The repository tamnd/taocp-lean has no declaration for Section 2.3, so no item here is stated in Lean. Mathlib has a type `Tree` of binary trees, in the form of this section: the empty tree, and a node with a left and a right subtree. It also has the function `catalan`, which counts the binary trees with $n$ nodes. The chapter does not use these names in a proof. A tree with any number of children is a different type, and it would be defined as a root with a list of trees.

### Notes and history

The word tree was used for these graphs by Cayley in 1857, who counted them. The drawings with the root at the top came from the habit of writing downward. The book says that its author changed from a root at the bottom to a root at the top after two years of work. The Dewey decimal notation takes its name from the library scheme of the nineteenth century, and the method of numbering the sections of the book is an example of it. The count of $2.3.4.4$ gives the numbers $1, 1, 2, 5, 14, 42, \ldots$ of this chapter in closed form.
