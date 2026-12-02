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

A family tree, a table of contents, the nesting of a formula: all of these have one thing at the top and smaller structures of the same kind below it, and Section 2.3 gives that picture an exact meaning. A tree is a root together with a row of smaller trees; an ordered tree remembers the order of that row; a binary tree is a different object, in which every node has a left place and a right place, either of which may be empty. The section also supplies the vocabulary of kinship (parent, child, ancestor) and the Dewey numbers that name each node by its path from the root. It ends with the arithmetic formula as a tree, and with the Lists of Section 2.3.5, which may share parts and so are more than trees. The reader needs the partial orders of Section 2.2.3 and the stack of Section 2.2.1, and every later section of the chapter uses these words in each line.

### The ideas

Everything rests on one recursive definition: a tree is a root and a row of trees. Hence a statement about all trees can be proved by induction on the number of nodes. The proof takes off the root and applies the statement to the subtrees, which have fewer nodes.

All the examples of the chapter use one tree of eleven nodes. Its root is $P$, with three children $Q$, $R$, $S$ in this order. The node $Q$ has the children $T$ and $U$, and $U$ has one child $X$. The node $R$ has no child. The node $S$ has the children $V$ and $W$, and $W$ has the children $Y$ and $Z$. Drawn with the root on top and the leaves below, which suits the words "subtree" and "deep", it looks like this.

```text
                 P
        +--------+--------+
        Q        R        S
      +-+-+              +-+-+
      T   U              V   W
          |                +-+-+
          X                Y   Z
```

The same tree can be written in other ways, and each way suits a different purpose. Nested parentheses give each node followed by the bracket of its children:

```text
P(Q(T U(X)) R S(V W(Y Z)))
```

The indented list, which is how a file system is usually shown, puts each node on its own line with two more spaces for each level:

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

Nested sets attach to each node the set of nodes of its own subtree, the node included. The set of $P$ holds all eleven nodes, the set of $Q$ is $\{Q, T, U, X\}$, that of $U$ is $\{U, X\}$, that of $S$ is $\{S, V, W, Y, Z\}$, that of $W$ is $\{W, Y, Z\}$, and each leaf gives a one-element set. Any two of these sets are disjoint, or one contains the other, and this is exactly the property that makes a family of sets a tree. The last form, the Dewey numbers, is defined below.

The parentheses and the Dewey numbers are tied together by a single left to right scan. The scan keeps a stack of counters, one for each open bracket, and each counter holds the number of children read so far in that bracket. Reading a label adds one to the top counter, and the whole stack, read from bottom to top, is the Dewey number of the label. An open bracket pushes a counter $0$, a close bracket pops one, and the stack starts as the single counter $0$. For the parentheses of the running example, the table shows the stack after each symbol.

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

The stack holds one counter for each part of the Dewey number being built, so it never holds more than four, the length of the names of the deepest nodes $X$, $Y$, $Z$. At the end it holds the single counter $1$, the number of trees in the forest. The scan makes one stack operation for each symbol, so it reads the string once.

### Definitions, results and proofs

Before anything can be proved about trees, the word has to be made exact, and the definition has to avoid circularity even though it uses trees to define trees.

**Definition C2.2.3.1 (tree, degree, level, TAOCP Section 2.3).** A tree is a finite nonempty set $T$ of nodes with two properties. One node of $T$ is the root. The other nodes of $T$ fall into $m \ge 0$ disjoint sets $T_1, \ldots, T_m$, and each of these is a tree. The trees $T_1, \ldots, T_m$ are the subtrees of the root. The number $m$ is the degree of the root. A node of degree $0$ is a leaf, also called a terminal node. The level of a node is $0$ for the root, and it is $k + 1$ for a node that has level $k$ in a subtree of the root. The height of the tree is the largest level.

Node: 2.3-def-tree · Lean: not yet stated

The circle is harmless because each $T_i$ is smaller than $T$, so the recursion ends at trees whose root has degree $0$. A tree is never empty, since it has a root, and the root has no parent. Every other node is the root of a subtree of a subtree of $\ldots$ of the tree, reached from the root by exactly one chain of such steps, and the number of steps is its level. Exercise 3 asks for the proof that this chain is unique, and the proof is an induction on the number of nodes, as most proofs on trees are.

In the running example the nodes other than $P$ fall into the three sets $\{Q, T, U, X\}$, $\{R\}$ and $\{S, V, W, Y, Z\}$, each of which is a tree. The first has root $Q$, and the rest of it falls into $\{T\}$ and $\{U, X\}$. So $P$ has degree $3$, $Q$ has degree $2$, $U$ has degree $1$, and $T$ and $R$ are leaves. The table lists all eleven nodes with the Dewey numbers defined below; the level of a node is the length of its Dewey number minus one.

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

The tree has six leaves ($T$, $X$, $R$, $V$, $Y$, $Z$) and height $3$. The degrees add to $3 + 2 + 0 + 1 + 0 + 0 + 2 + 0 + 2 + 0 + 0 = 10$, one less than the number of nodes, and the next result shows that this is no accident. At the other extreme, a tree with one node has a root and no subtree, so its degree and its height are $0$, and a chain of three nodes, $A$ above $B$ above $C$, has the levels $0$, $1$, $2$.

Each node except the root is a child of exactly one other node, and the degree of a node counts its children, so the degrees should add to the number of nodes less the root: a tree with $n$ nodes has degrees that add to $n - 1$.

*Proof.* Induct on $n$ and take off the root. For $n = 1$ the only degree is $0$. Let $n > 1$. The root has degree $m$ and subtrees with $n_1, \ldots, n_m$ nodes, with $n_1 + \cdots + n_m = n - 1$. By induction the degrees of the nodes of $T_i$ add to $n_i - 1$, so the sum for the whole tree is $m + \sum_i (n_i - 1) = m + (n - 1) - m = n - 1$. $\square$ In the running example this gives $10 = 11 - 1$, as the table shows.

A tree also needs the language of kinship, because the algorithms of the next sections talk about the parent of a node, its children and its ancestors all the time.

**Definition C2.2.3.2 (the family words, TAOCP Section 2.3).** Let $Y$ be a node and let $X$ be the root of one of the subtrees of $Y$. Then $Y$ is the parent of $X$, and $X$ is a child of $Y$. Two children of the same parent are siblings. The ancestors of $X$ are the parent of $X$, the parent of that parent, and so on up to the root. The descendants of $X$ are the nodes of the subtree of $X$ other than $X$. When a node counts as its own ancestor and descendant, the words are inclusive, and otherwise they are proper.

Node: 2.3-def-family · Lean: not yet stated

The words come from the lineal chart of a family, in which each person has at most one drawn parent. The root is the only node with no parent, and each other node has exactly one. A pedigree, which shows the ancestors of one person, may show the same person twice, so it is a tree only when each appearance is treated as a node of its own.

In the running example the children of $P$ are $Q$, $R$, $S$, and they are siblings. The parent of $Y$ is $W$. The proper ancestors of $Y$ are $W$, $S$ and $P$, and the inclusive ancestors are $Y$, $W$, $S$ and $P$. The descendants of $S$ are $V$, $W$, $Y$ and $Z$, and those of $Q$ are $T$, $U$ and $X$. The sibling of $V$ is $W$, and $T$ and $V$ are first cousins because their parents $Q$ and $S$ are siblings.

So far the subtrees of a node have been a set. A computer, however, stores them in some order, and the order cannot be avoided.

**Definition C2.2.3.3 (ordered tree and forest, TAOCP Section 2.3).** A tree is ordered when its subtrees $T_1, \ldots, T_m$ come in a fixed order, and the order is part of the tree. Two ordered trees are the same only if the roots have the same degree and the subtrees agree in order, one by one. A forest is an ordered set of zero or more disjoint trees. In this book, trees are ordered unless the text says otherwise.

Node: 2.3-def-ordered · Lean: not yet stated

For that reason the ordered tree is the normal case. A tree and a forest are almost the same thing: deleting the root of a tree leaves a forest, and placing one new node above the trees of a forest gives a tree. The first operation applied to the running example gives the forest of three trees $Q(T\ U(X))$, $R$ and $S(V\ W(Y\ Z))$, which has $10$ nodes.

To see what the order adds, count the trees with four nodes. Such a tree is a root over a forest of three nodes, and there are five of these forests, so there are five ordered trees with four nodes, drawn below.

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

The trees (b) and (c) differ as ordered trees: in (b) the leaf comes first, in (c) the node with a child comes first. As unordered trees they are the same, so there are only four unordered trees with four nodes. For $n = 1, \ldots, 7$ nodes, listing the trees gives $1, 1, 2, 5, 14, 42, 132$ ordered trees and $1, 1, 2, 4, 9, 20, 48$ unordered ones, and the ordered counts are the Catalan numbers, which Section 2.3.4.4 derives.

The Dewey decimal notation gives each node a name that records the whole path to it.

**Definition C2.2.3.4 (Dewey decimal notation, TAOCP Section 2.3).** In a forest, the root of the $k$th tree gets the number $k$. If a node has the number $\alpha$ and degree $m$, its children get $\alpha.1, \alpha.2, \ldots, \alpha.m$, in the order of the subtrees.

Node: 2.3-def-dewey · Lean: not yet stated

The number of a node is the list of child numbers on the way from the root, and four facts follow, each by induction on the level. The parent of $\alpha.k$ has the number $\alpha$. The ancestors of a node have the prefixes of its number as their numbers. In a tree, where the root has the number $1$, the level of a node is the number of parts of its number minus one. And if the numbers are sorted by comparing first parts, then second parts, and so on, with a shorter number before every longer number that starts with it, the nodes come out in preorder: the root, then the first subtree in preorder, then the second, and so on.

The fourth fact is the one with content, and the idea of its proof is that a subtree occupies a block of consecutive numbers. The root $1$ comes first because it is a prefix of all the others. Any other number starts with $1.k$ for one $k$, and the numbers that start with $1.k$ are exactly those of the subtree $T_k$, with $1.k$ in place of the root number. The blocks for $k = 1, 2, \ldots, m$ come in this order, and inside each block the order is preorder by induction on the size. $\square$ Conversely, a finite nonempty set of numbers $1.a_1.\cdots.a_k$ with $k \ge 0$ and positive parts is the Dewey notation of a tree when it contains, with each number $\alpha.m$, the number $\alpha.(m-1)$ if $m > 1$ and $\alpha$ if $m = 1$. Exercise 14 asks for the proof.

In the running example the numbers, in sorted order, are $1$, $1.1$, $1.1.1$, $1.1.2$, $1.1.2.1$, $1.2$, $1.3$, $1.3.1$, $1.3.2$, $1.3.2.1$, $1.3.2.2$. This is the order $P, Q, T, U, X, R, S, V, W, Y, Z$, which is the order of the indented list and of the labels in the parenthesis string. The proper ancestors of $1.3.2.1$ are the prefixes $1.3.2$, $1.3$ and $1$, which are $W$, $S$ and $P$.

Dewey numbers also show what a tree can and cannot express. A table with two rows and three columns is a tree of nine nodes: the table is the root, the rows are its two children, and each row has three entries as children. The entry in row 2, column 3 has the number $1.2.3$. The rows are subtrees, but no column is a subtree of anything, so the tree remembers the rows and forgets the columns.

A tree has no empty case and no way to say which side a lone subtree is on. The binary tree is built to say both.

**Definition C2.2.3.5 (binary tree, TAOCP Section 2.3).** A binary tree is a finite set of nodes that is either empty, or it has a root and two disjoint binary trees, the left subtree and the right subtree of the root.

Node: 2.3-def-binary · Lean: not yet stated

A binary tree is therefore not a special case of a tree but a different notion: it can be empty, and a node with one subtree must say whether the subtree is on the left or on the right. The definition is the type of a pointer structure with two links, which Section 2.3.1 uses. The binary trees with three nodes are the five below, drawn with the root on top.

```text
(a)       (b)       (c)       (d)       (e)
x         x          x          x           x
 \         \        / \        /           /
  x         x       x   x     x           x
   \       /                   \         /
    x     x                     x       x
```

In (a) the root has only a right child, and that child has only a right child. In (b) the root has a right child that has a left child. In (c) the root has two children. In (d) the root has a left child that has a right child. In (e) the root has a left child that has a left child. For $n = 0, \ldots, 7$ nodes there are $1, 1, 2, 5, 14, 42, 132, 429$ binary trees, which are the numbers of ordered trees with $n + 1$ nodes. A one-to-one map between the two classes is the main subject of Section 2.3.2.

The smallest case of the difference between trees and binary trees is the next one.

**Example C2.2.3.6 (two binary trees that are one tree, TAOCP eq. 2.3(1)).** A root with one node on its left and a root with one node on its right are two different binary trees, and as trees both have a root with one child.

Node: 2.3-(1) · Lean: not yet stated

The first has the root with an empty right subtree, the second the root with an empty left subtree. The two sets of nodes are the same but the subtrees differ, so a binary tree carries more information than the tree on its nodes.

```text
    x             x
   /               \
  x                 x
```

Counting makes the loss exact. Forget left and right in the five binary trees with three nodes. Four of them, (a), (b), (d) and (e), become the chain of three nodes, and (c) becomes the root with two children. So the chain has four binary versions and the root with two children has one, and $4 + 1 = 5$ agrees with the list.

The most common tree in a program is the one that a formula makes.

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

The tree holds the order of the operations, so the formula needs no brackets. It has nine nodes: five leaves, the names $p, q, r, s, t$, and four operators of degree $2$. A postorder walk, which visits the children before the node (Section 2.3.1 defines it), gives $p\ q\ r\ s\ /\ +\ *\ t\ -$, and a stack evaluates this string: a name pushes its value, and an operator replaces the top two values by the result. With $p = 2$, $q = 3$, $r = 8$, $s = 4$ and $t = 1$ the stack goes through the states of the table.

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

The value is $2(3 + 8/4) - 1 = 9$. Since a string of this form determines a single tree, the string and the tree hold the same information.

Not every structure of the programs is a tree, and the last definition of the section marks the boundary.

**Definition C2.2.3.8 (List, TAOCP eq. 2.3(3)).** An atom is an object of the universe of the program that is not a List. A List is a finite sequence of zero or more elements, and each element is an atom or a List. The index notation $L[i]$ is the $i$th element of $L$, and $L[i, j]$ means $(L[i])[j]$.

Node: 2.3-(3) · Lean: not yet stated

A forest is a special case of a List, with Lists as the trees. The difference is that Lists may overlap: the same sub-List may be an element of two Lists, and a List may contain itself. This cannot be drawn as a tree, because the trees of a forest are disjoint. Section 2.3.5 studies Lists and their storage.

Let $L = (a, (b, (c)), (), d)$. It has four elements: the atom $a$, the List $(b, (c))$, the empty List $()$ and the atom $d$. Then $L[2] = (b, (c))$, $L[2, 2] = (c)$, $L[2, 2, 1] = c$ and $L[4] = d$. The tree of $L$ has $L$ as the root with four children, the List $(b, (c))$ has the children $b$ and $(c)$, and $(c)$ has the child $c$, so the tree has $8$ nodes: $L$, $a$, $(b, (c))$, $b$, $(c)$, $c$, $()$ and $d$. For the List $M = (a, M)$, by contrast, the element $M[2]$ is $M$ again, so it has infinitely many levels and is not a tree.

### Algorithms and programs

Section 2.3 has no algorithm. The scan of the parentheses in The ideas is a small procedure with a stack, and its run is the table there.

### The exercises

The first exercises test the definitions directly. Exercises 1 and 2 count the trees on three labeled nodes, ordered and unordered, and Exercise 3 proves the unique path to the root, the model for the later proofs. Exercises 4, 5, 6, 7, 13 and 17 are on the words and the Dewey numbers: levels, siblings, cousins, the path of a node and the parent of a node. Exercises 8 and 9 are one-line tests of the definition of the binary tree, and Exercise 15 gives names to the nodes of a binary tree. Exercises 10, 11 and 12 turn to nested sets and partial orders, and Exercise 11 extends trees to infinite sets. Exercise 14 proves the closed-set form of Dewey notation. Exercise 16 draws two formulas, and Exercises 18 and 19 are on the index notation of Lists. Exercise 20 shows that a 0-2-tree has an odd number of nodes and links the 0-2-trees to binary trees, a step toward Section 2.3.2. Exercise 21 counts the leaves from the degrees, and Exercise 22 draws a binary tree by splitting a rectangle.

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

### Lean

None of the definitions of this section is stated in Lean yet. A model would not start from nothing: Mathlib has a type of binary trees, each either empty or a node with a label and a left and a right subtree, which is Definition C2.2.3.5 with a label at each node, and it proves that the number of such trees with $n$ nodes and no labels is the Catalan number $\binom{2n}{n}/(n + 1)$, the sequence $1, 1, 2, 5, 14, \ldots$ listed after that definition. A tree with any number of children needs a different type, a root with a list of trees.

### Notes and history

Cayley used the word tree for these graphs in 1857, when he counted them. The picture with the root on top comes from the habit of writing downward, and the book remarks that its author moved from the root at the bottom to the root at the top after long work. The Dewey decimal notation takes its name from the library scheme of the nineteenth century, and the numbering of the sections of the book is an example of it. Section 2.3.4.4 gives the numbers $1, 1, 2, 5, 14, 42, \ldots$ of this section in closed form.
