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

The counting of trees has a history older than the theory of graphs, and Section 2.3.4.6 of TAOCP tells it in a few pages with no numbered formula. It begins with the problem of the triangulations of a polygon, in the letters of Euler (1751), which is the old form of the count of binary trees. It goes on to Sylvester's formula $n^{n-2}$ (1857) and Prüfer's code for it (1918), to Pólya's survey (1937), and to Huffman's method (1952). Its four exercises are all about polygons, and so are the results below: each can be tried by hand on a hexagon, and the formulas can be tested on small cases.

### The ideas

A triangulation of a polygon with $n + 2$ sides has $n$ triangles. Choose one side as the base. The triangle on it is the root, and the other two sides of the triangle are the bases of the left and right subpolygons, with a side that has nothing behind it standing for an empty tree. So triangulations and binary trees with $n$ nodes are the same objects, and the Catalan number $C_n = \frac{1}{n+1}\binom{2n}{n}$ counts both.

A triangulation is a full set of diagonals that do not cross, and a set that is not full is the same problem with fewer diagonals; Kirkman asked for its count in 1857. A third family replaces diagonals by groups of corners. Put the numbers $1$ to $n$ on the corners of a polygon and cut them into groups; if the groups can be drawn as polygons that do not touch, the partition does not cross. These are counted by the Catalan numbers again, and the number of groups refines the count into the Narayana numbers.

The fourth family is of another kind. A frieze is an array that repeats along its length and in which each diamond of four neighbours obeys $ad - bc = 1$. When its entries are positive integers, its second row is the number of triangles at each corner of a triangulation, and the triangulation can be read back from it.

### Definitions, results and proofs

The first result is Euler's, and everything else in the section hangs on the same recursion.

**Result (Euler's triangulations, TAOCP Section 2.3.4.6).** The number of ways to cut a convex polygon with $n + 2$ sides into $n$ triangles with diagonals that do not cross is the Catalan number $C_n = \frac{1}{n+1}\binom{2n}{n}$.

Node: none · Lean: not yet stated

The sides of the polygon are taken as distinct, so a rotation of a triangulation is another triangulation. The recursion below is the one that Euler used. The numbers are named after Catalan, but Ming An-Tu met them before 1750 in a study of series, with no link to trees.

Listing all sets of non-crossing diagonals of the $r$-gons for $r = 3, \ldots, 9$ and counting those with $r - 3$ diagonals gives the counts $1, 2, 5, 14, 42, 132, 429$, which are $C_{r-2}$: a triangle has one, with no diagonals, a square has two, a pentagon has five.

*Proof.* The idea is to look at the triangle on the base side. The base lies in one triangle, whose third corner is one of the other $r - 2$ corners. This splits the rest into two polygons with $a + 2$ and $b + 2$ sides, where $a + b = r - 3$ and an "empty polygon" is a single side. So the counts $T_r$ satisfy $T_{a+b+3} = \sum T_{a+2} T_{b+2}$ with the value $1$ for a side, which is the recursion of $C_n$ with $n = r - 2$. $\square$

Euler's count is the case of the most diagonals, and the same question can be asked for any number.

**Result (Kirkman's count, TAOCP exercise 2.3.4.6-2).** The number of ways to draw $k$ diagonals that do not cross in a convex $r$-gon is
$$\frac{1}{r + k} \binom{r + k}{k + 1} \binom{r - 3}{k}.$$

Node: none · Lean: not yet stated

Kirkman stated the formula in 1857. For $k = r - 3$ it is the Catalan number of the last result, and the proof asked for in the book uses the generating functions of Section 2.3.4.4.

The hexagon has $1, 9, 21, 14$ sets of $0, 1, 2, 3$ diagonals that do not cross. The formula gives $\binom{6}{1}\binom{3}{0}/6 = 1$, $\binom{7}{2}\binom{3}{1}/7 = 9$, $\binom{8}{3}\binom{3}{2}/8 = 21$ and $\binom{9}{4}\binom{3}{3}/9 = 14$, and the total $1 + 9 + 21 + 14 = 45$ counts every set of non-crossing diagonals of the hexagon. The first two values can be seen directly: there is one empty set, and a hexagon has $6 \cdot 3 / 2 = 9$ diagonals. Listing all the sets reproduces these counts, and the formula agrees with the listing for every $r$ from $3$ to $9$ and every $k$.

*Proof.* The proof is exercise 2.3.4.6-2, by a correspondence with trees and the methods of Section 2.3.4.4, and it is not carried out here. What the formula can be checked against are the two ends and one more value. For $k = 0$ it gives $\frac{1}{r}\binom{r}{1} = 1$. For $k = 1$ it gives $\frac{1}{r+1}\binom{r+1}{2}(r - 3) = r(r-3)/2$, the number of diagonals of an $r$-gon. For $k = r - 3$ it gives $\frac{1}{2r-3}\binom{2r-3}{r-2} = \frac{(2r-4)!}{(r-2)!\,(r-1)!} = C_{r-2}$. $\square$

Groups of corners instead of diagonals give the second family.

**Result (non-crossing partitions, TAOCP exercise 2.3.4.6-3).** The number of partitions of the corners of a convex $n$-gon into $k$ nonempty groups, such that the polygons of the groups do not cross, is $\frac{1}{n}\binom{n}{k}\binom{n}{k-1}$. The sum over $k$ is the Catalan number $C_n$.

Node: none · Lean: not yet stated

A partition crosses when two groups have corners that alternate around the polygon: $a, b, a', b'$ in order with $a, a'$ in one group and $b, b'$ in the other. The numbers $\frac{1}{n}\binom{n}{k}\binom{n}{k-1}$ are the Narayana numbers.

For $n = 5$ there are $52$ partitions of the five corners, and by the number $k$ of groups the ones that do not cross are $1, 10, 20, 10, 1$ for $k = 1, \ldots, 5$, with sum $42 = C_5$. The formula gives for $k = 2$ the number $\frac{1}{5} \cdot 10 \cdot 5 = 10$, and for $k = 3$ the number $\frac{1}{5} \cdot 10 \cdot 10 = 20$. Listing all partitions and keeping those that do not cross confirms the formula for every $n \le 8$. The partition $\{1, 3\}, \{2, 4\}, \{5\}$ crosses, since $1 < 2 < 3 < 4$ alternate between the groups.

*Proof.* The proof in the book is a one-to-one map from these partitions to a class of trees, which exercise 2.3.4.6-3 asks the reader to find, and it is not carried out here. The formula can be tested at the ends: for $k = 1$ and $k = n$ it gives $1$, as it must, and for $k = n - 1$ it gives $\frac{1}{n}\, n \binom{n}{2} = \binom{n}{2}$, the number of ways to choose the one pair that forms a group, and no such partition crosses. $\square$

The last family is algebraic in form.

**Result (friezes, Conway and Coxeter, TAOCP exercise 2.3.4.6-4).** The frieze patterns with positive integers, with top and bottom rows of $1$s and $n + 1$ rows, are in one-to-one correspondence with the binary trees with $n$ nodes.

Node: none · Lean: not yet stated

The second row of the frieze lists the number of triangles at each corner of the polygon. All other rows follow from it by the rule of the diamond, and positivity picks out the sequences that come from triangulations.

Take the hexagon with the diagonals from corner $0$ to $3$, from $1$ to $3$ and from $3$ to $5$. This is the triangulation that Algorithm T below makes from a tree with $4$ nodes. Its corners $0, \ldots, 5$ lie in $2, 2, 1, 4, 1, 2$ triangles. The frieze has these rows, each one a period of $6$ entries.

```text
1 1 1 1 1 1
2 1 4 1 2 2     (the triangles at the corners, shifted)
1 3 3 1 3 3
2 2 2 1 4 1
1 1 1 1 1 1
```

The first diamond has top entry $1$, left entry $2$, right entry $1$ and bottom entry $1$, and $2 \cdot 1 - 1 \cdot 1 = 1$. For polygons with $m$ corners, $m = 4, \ldots, 8$, the sequences of length $m$ with entries between $1$ and $m - 2$ that give a frieze of positive integers with bottom row of $1$s number $2, 5, 14, 42, 132$, which are $C_{m-2}$, so that each triangulation gives exactly one frieze, as the result says.

*Proof.* The correspondence is exercise 2.3.4.6-4 and is not proved here; the counts above are its content for $m \le 8$. $\square$

### Algorithms and programs

The section has no numbered algorithm. The procedure below is the one-to-one map of exercise 2.3.4.6-1, and it is the link between the polygons of this section and the binary trees of the last two.

**Algorithm T (a binary tree as a triangulation, after exercise 2.3.4.6-1).** The input is a binary tree with $n$ nodes. The output is the set of the diagonals of a convex polygon with the corners $0, 1, \ldots, n + 1$, and the base side is the side from $0$ to $n + 1$.

Node: none · Lean: not yet stated

The root of a subtree is the triangle on the base of a subpolygon. Its third corner is placed so that the corners of the left subtree lie before it and the corners of the right subtree lie after it, and the two new sides are the bases of the two subpolygons.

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

The invariant is that each call with a subtree of $s$ nodes has $hi - lo = s + 1$, and the corners strictly between $lo$ and $hi$ are in one to one match with the $s$ nodes.

*Proof.* At the start $s = n$ and $hi - lo = n + 1$. In a call, the left subtree has $s_L$ nodes and the right subtree has $s_R = s - 1 - s_L$. The corner $k = lo + s_L + 1$ gives $k - lo = s_L + 1$ and $hi - k = s_R + 1$, so the invariant holds for the two calls. The triangle $(lo, k, hi)$ is the root. Each node gives one triangle, and the triangles meet only along the sides that were added, so they cut the polygon. The map is one to one, since the tree is read back from the triangulation by the triangle on the base. $\square$

Take the tree with root $r$, a left child $u$ that has a right child $v$, and a right child $w$. It has $n = 4$ nodes, so the polygon has corners $0$ to $5$.

| call | $(lo, hi)$ | node | $k$ | diagonals added |
|---|---|---|---|---|
| 1 | (0, 5) | $r$ | 3 | (0, 3) and (3, 5) |
| 2 | (0, 3) | $u$ | 1 | (1, 3) |
| 3 | (1, 3) | $v$ | 2 | none |
| 4 | (3, 5) | $w$ | 4 | none |

Both new sides of the first call have a gap of $2$ or more, so both are diagonals. The set is $\{(0,3), (3, 5), (1,3)\}$, with $n - 1 = 3$ diagonals, as it must be: $n$ triangles are cut apart by $n - 1$ diagonals. Because the map is one to one and every triangulation has a tree, the $C_n$ binary trees give $C_n$ different sets, which is all of them. For every binary tree with $n \le 8$ nodes the map gives $n - 1$ diagonals that do not cross, and it gives $C_n$ different sets.

The size of each subtree is found while the tree is built, so the work is $O(n)$ if the sizes are stored, and $O(n^2)$ if they are counted again in each call.

### The exercises

Exercise 1 is Algorithm T above and is the one to do first. Exercise 2 translates the count of dissections by $k$ diagonals into a count of a class of trees and proves Kirkman's formula by the method of exercise 2.3.4.4-32, so it follows the generating functions of Section 2.3.4.4. Exercise 3 asks for the trees that match the non-crossing partitions and for their count by the number of blocks. Exercise 4, on friezes, is the hardest.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.3.4.6-1 | 21 | ▶ | K3 | not yet stated | X1, Exercise 2.3.4.6-1 |
| 2.3.4.6-2 | 26 | ▶ M | K1 | not yet stated | X1, Exercise 2.3.4.6-2 |
| 2.3.4.6-3 | 30 | ▶ M | K3 | not yet stated | X1, Exercise 2.3.4.6-3 |
| 2.3.4.6-4 | 38 | ▶ M | K1 | not yet stated | X1, Exercise 2.3.4.6-4 |

### Lean

The repository has no Lean statement for this chapter. Mathlib has the Catalan numbers, with their recursion and the closed form $\frac{1}{n+1}\binom{2n}{n}$, so the count in Euler's problem is available there; it has no triangulations of polygons, no non-crossing partitions and no frieze patterns.

### Notes and history

The book says that Euler had already posed and solved the problem, and that he wrote of his results to Goldbach on 4 September 1751. Seven papers of Lamé, Catalan, Rodrigues and Binet in 1838 and 1839 returned to it. The book names Stanley's Enumerative Combinatorics 2 (1999), Chapter 6, for more than sixty settings of the Catalan numbers. The formula $n^{n-2}$ for labeled free trees is Sylvester's (1857), found as a byproduct of a determinant (exercise 2.3.4.2-28). Cayley gave his own derivation in 1889 and hinted at a link to sequences of $n - 1$ numbers. Heinz Prüfer published the explicit correspondence in 1918 without knowing of Cayley's work, and Moon's book Counting Labelled Trees (1970) surveys the classical results. The book recommends Pólya's paper in Acta Mathematica 68 (1937) as the important early work on enumerating trees and similar structures, and it points to Harary's survey (1967) for graphs. Huffman's method is from the Proceedings of the IRE 40 (1952), and the same idea was published by Seth Zimmerman in the American Mathematical Monthly 66 (1959).
