---
title: The history of trees, with the polygon problems
follows: "2.3.4.6"
nodes: []
sources: [Knu97]
reads_with: []
requires: [C2.3.4.4, C2.3.4.5]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The history of trees, with the polygon problems

### Overview

This section of the book is a short history, with no numbered formula. It places the counting of trees in time: the problem of the triangulations of a polygon, in the letters of Euler (1751), the formula $n^{n-2}$ of Sylvester (1857) and its code by Prufer (1918), the survey of Polya (1937) and the code of Huffman (1952). Its four exercises are all on the polygon, which is the old form of the count of binary trees. This chapter keeps the history short and checks the polygon facts by program.

### The ideas

**The polygon is a binary tree.** A triangulation of a polygon with $n + 2$ sides has $n$ triangles. Choose one side as the base. The triangle on it is the root, and the two other sides of the triangle are the bases of the left and right subpolygons. A side with nothing behind it is an empty tree. So triangulations and binary trees with $n$ nodes are the same objects, and they are counted by the Catalan number $C_n = \frac{1}{n+1}\binom{2n}{n}$.

**Diagonals that do not cross.** A triangulation is a full set of diagonals that do not cross. A set that is not full is the same problem with fewer diagonals, and Kirkman asked for its count in 1857.

**Parts that do not cross.** Put the numbers $1$ to $n$ on the corners of a polygon and cut them into groups. If the groups can be drawn as polygons that do not touch, the partition does not cross. These are counted by the Catalan numbers again, and the number of groups gives the Narayana numbers.

**The numbers in a frieze.** A frieze is an array that repeats along its length and in which each diamond of four neighbours obeys $ad - bc = 1$. A frieze with entries that are positive integers has its second row equal to the number of triangles at each corner of a triangulation, and it gives back the triangulation.

### Definitions, results and proofs

**Result (Euler's triangulations, TAOCP Section 2.3.4.6).** The number of ways to cut a convex polygon with $n + 2$ sides into $n$ triangles with diagonals that do not cross is the Catalan number $C_n = \frac{1}{n+1}\binom{2n}{n}$.

Node: none · Lean: not yet stated

*Explanation.* The sides of the polygon are taken as distinct, so a rotation of a triangulation is another triangulation. The first proof by a recursion is the one of Euler. The book says that the numbers are now named after Catalan, and it adds that Ming An-Tu met them before 1750 in a study of series, with no link to trees.

*Example.* A program listed all sets of diagonals that do not cross, on polygons of $3$ to $9$ sides, and counted those with $r - 3$ diagonals, where $r$ is the number of sides. The counts are $1, 2, 5, 14, 42, 132, 429$, which are $C_1, \ldots, C_7$ with $C_{r-2}$ for $r$ sides.

*Proof.* Take the base side. It lies in one triangle, whose third corner is one of the other $r - 2$ corners. This splits the rest into two polygons, with $a + 2$ and $b + 2$ sides, where $a + b = r - 3$ and an "empty polygon" is a single side. So the counts $T_r$ satisfy $T_{a+b+3} = \sum T_{a+2} T_{b+2}$ with the values for a side being $1$, which is the recursion of $C_n$ with $n = r - 2$. $\square$

**Result (Kirkman's count, TAOCP exercise 2.3.4.6-2).** The number of ways to draw $k$ diagonals that do not cross in a convex $r$-gon is
$$\frac{1}{r + k} \binom{r + k}{k + 1} \binom{r - 3}{k}.$$

Node: none · Lean: not yet stated

*Explanation.* The formula was stated by Kirkman in 1857. For $k = r - 3$ it is the Catalan number of the last result. The proof in the book uses the methods of the enumeration of trees, with the generating functions of Section 2.3.4.4.

*Example.* The hexagon has $1, 9, 21, 14$ sets of $0, 1, 2, 3$ diagonals that do not cross. The formula gives $\binom{6}{1}\binom{3}{0}/6 = 1$, $\binom{7}{2}\binom{3}{1}/7 = 9$, $\binom{8}{3}\binom{3}{2}/8 = 21$ and $\binom{9}{4}\binom{3}{3}/9 = 14$. A program found the same counts by listing, and it checked the formula for all $r$ from $3$ to $9$ and all $k$.

*Proof.* The program is a check for $r \le 9$ and is not a proof. The book asks for the proof in exercise 2.3.4.6-2, by a correspondence with trees and the methods of Section 2.3.4.4. I do not repeat it. $\square$

**Result (non-crossing partitions, TAOCP exercise 2.3.4.6-3).** The number of partitions of the corners of a convex $n$-gon into $k$ nonempty groups, such that the polygons of the groups do not cross, is $\frac{1}{n}\binom{n}{k}\binom{n}{k-1}$. The sum over $k$ is the Catalan number $C_n$.

Node: none · Lean: not yet stated

*Explanation.* A partition crosses when two groups have corners that alternate around the polygon: $a, b, a', b'$ in order with $a, a'$ in one group and $b, b'$ in the other. The numbers $\frac{1}{n}\binom{n}{k}\binom{n}{k-1}$ are the Narayana numbers.

*Example.* For $n = 5$ a program listed all $52$ partitions of five corners and kept the ones that do not cross. By the number $k$ of groups they are $1, 10, 20, 10, 1$ for $k = 1, \ldots, 5$, with sum $42 = C_5$. The formula gives for $k = 2$: $\frac{1}{5} \cdot 10 \cdot 5 = 10$, and for $k = 3$: $\frac{1}{5} \cdot 10 \cdot 10 = 20$. The partition $\{1, 3\}, \{2, 4\}, \{5\}$ crosses, since $1 < 2 < 3 < 4$. The check was made for all $n \le 8$.

*Proof.* The program is a check for $n \le 8$. The proof in the book is a one-to-one map from these partitions to a class of trees, which exercise 2.3.4.6-3 asks the reader to find. $\square$

**Result (friezes, Conway and Coxeter, TAOCP exercise 2.3.4.6-4).** The frieze patterns with positive integers, with top and bottom rows of $1$s and $n + 1$ rows, are in one-to-one correspondence with the binary trees with $n$ nodes.

Node: none · Lean: not yet stated

*Explanation.* The second row of the frieze lists the number of triangles at each corner of the polygon. All other rows follow from it by the rule of the diamond, and positivity picks out the sequences that come from triangulations.

*Example.* Take the hexagon with the diagonals from corner $0$ to $3$, from $1$ to $3$ and from $3$ to $5$. This is the triangulation of the algorithm below for a tree with $4$ nodes. Its corners $0, \ldots, 5$ lie in $2, 2, 1, 4, 1, 2$ triangles. The frieze has these rows, each one a period of $6$ entries.

```text
1 1 1 1 1 1
2 1 4 1 2 2     (the triangles at the corners, shifted)
1 3 3 1 3 3
2 2 2 1 4 1
1 1 1 1 1 1
```

A diamond with left entry $2$, right entry $1$, top entry $1$ and bottom entry $1$ gives $2 \cdot 1 - 1 \cdot 1 = 1$. A program found all sequences of length $m$ with entries between $1$ and $m - 2$ that give a frieze with positive entries and bottom row of $1$s. The counts are $2, 5, 14, 42, 132$ for $m = 4, \ldots, 8$, which are the Catalan numbers $C_{m-2}$, so each triangulation gives exactly one frieze.

*Proof.* The program checks the counts for $m \le 8$. The proof of the book exercise is not repeated here. $\square$

### Algorithms and programs

The section has no numbered algorithm. The procedure below is the one-to-one map of exercise 2.3.4.6-1, in my words, since it is the link between the history and the trees of the last two sections.

**Algorithm T (a binary tree as a triangulation, after exercise 2.3.4.6-1).** The input is a binary tree with $n$ nodes. The output is the set of the diagonals of a convex polygon with the corners $0, 1, \ldots, n + 1$, and the base side is the side from $0$ to $n + 1$.

Node: none · Lean: not yet stated

*The idea.* The root of a subtree is the triangle on the base of a subpolygon. Its third corner is placed so that the corners of the left subtree lie before it and the corners of the right subtree lie after it. The two new sides are the bases of the two subpolygons.

*The steps.*

```text
procedure place(tree t, lo, hi):        // the base is the side (lo, hi)
    if t is empty: return
    k := lo + (number of nodes of the left subtree of t) + 1
    for each side (a, b) in ((lo, k), (k, hi)):
        if b - a >= 2: add the diagonal (a, b)
    place(left subtree, lo, k)
    place(right subtree, k, hi)
call place(t, 0, n + 1)
```

*Invariant.* Each call with a subtree of $s$ nodes has $hi - lo = s + 1$, and the corners strictly between $lo$ and $hi$ are in one to one match with the $s$ nodes.

*Proof.* At the start $s = n$ and $hi - lo = n + 1$. In a call, the left subtree has $s_L$ nodes and the right subtree has $s_R = s - 1 - s_L$. The corner $k = lo + s_L + 1$ gives $k - lo = s_L + 1$ and $hi - k = s_R + 1$, so the invariant holds for the two calls. The triangle $(lo, k, hi)$ is the root. Each node gives one triangle, and the triangles meet only along the sides that were added, so they cut the polygon. The map is one to one, since the tree is read back from the triangulation by the triangle on the base. $\square$

*Run.* Take the tree with root $r$, a left child $u$ that has a right child $v$, and a right child $w$. It has $n = 4$ nodes, so the polygon has corners $0$ to $5$.

| call | $(lo, hi)$ | node | $k$ | diagonals added |
|---|---|---|---|---|
| 1 | (0, 5) | $r$ | 3 | (0, 3) and (3, 5) |
| 2 | (0, 3) | $u$ | 1 | (1, 3) |
| 3 | (1, 3) | $v$ | 2 | none |
| 4 | (3, 5) | $w$ | 4 | none |

Both new sides of the first call have a gap of $2$ or more, so both are diagonals. The set is $\{(0,3), (3,5), (1,3)\}$, with $n - 1 = 3$ diagonals. A program ran the map on all binary trees with $n \le 8$ nodes. It always found $n - 1$ diagonals that do not cross, and it found $C_n$ different sets, which is all of them.

*Cost.* The size of each subtree is found while the tree is built, so the work is $O(n)$ if the sizes are stored, and $O(n^2)$ if they are counted again in each call.

### The exercises

The table has the 4 exercises of Section 2.3.4.6. The Kind column is the kind that X1 gives to its solution.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.3.4.6-1 | 21 | ▶ | K3 | not yet stated | X1, Exercise 2.3.4.6-1 |
| 2.3.4.6-2 | 26 | ▶ M | K1 | not yet stated | X1, Exercise 2.3.4.6-2 |
| 2.3.4.6-3 | 30 | ▶ M | K3 | not yet stated | X1, Exercise 2.3.4.6-3 |
| 2.3.4.6-4 | 38 | ▶ M | K1 | not yet stated | X1, Exercise 2.3.4.6-4 |

Exercise 1 is Algorithm T above. Exercise 2 extends the map to sets of diagonals that are not full, which turns the count of Kirkman into a count of trees, and then proves it. Exercise 3 asks for the trees that match the non-crossing partitions. Exercise 4 is the frieze result of Conway and Coxeter.

### Lean

The repository tamnd/taocp-lean has no declaration for Chapter 2. Mathlib has the Catalan numbers as `catalan`, with the recursion `catalan_succ` and the closed form `catalan_eq_centralBinom_div`, so the count $C_n$ of Euler's problem is available there. It has no triangulations of polygons, no non-crossing partitions and no frieze patterns that I could find.

### Notes and history

The book says that Euler had already posed and solved the problem, and that he wrote of his results to Goldbach on 4 September 1751. Seven papers of Lame, Catalan, Rodrigues and Binet in 1838 and 1839 returned to it. The book names Stanley's Enumerative Combinatorics 2 (1999), Chapter 6, for more than sixty settings of the Catalan numbers. The formula $n^{n-2}$ for labeled free trees is of Sylvester (1857), found as a byproduct of a determinant (exercise 2.3.4.2-28). Cayley gave his own derivation in 1889 and hinted at a link to sequences of $n - 1$ numbers. Heinz Prufer published the explicit correspondence in 1918 without knowing of Cayley's work, and Moon's book Counting Labelled Trees (1970) surveys the classical results. The book calls the paper of Polya in Acta Mathematica 68 (1937) a very important paper on the enumeration of trees and other structures, and it points to the survey of Harary (1967) for graphs. Huffman's method is from the Proceedings of the IRE 40 (1952), and the same idea was published by Seth Zimmerman in the American Mathematical Monthly 66 (1959). The counts, the map and the friezes were checked by my own program.
