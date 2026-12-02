---
title: The infinity lemma and the tiling of the plane
follows: "2.3.4.3"
nodes: [2.3.4.3-def-infinite-tree, Theorem 2.3.4.3K, 2.3.4.3-res-sequences, 2.3.4.3-def-tetrad, 2.3.4.3-(1), 2.3.4.3-res-wang]
sources: [Knu97]
reads_with: []
requires: [C2.3.4.2]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The infinity lemma and the tiling of the plane

### Overview

The oriented trees of Section 2.3.4.2 were finite, but nothing in the definition forces that. Section 2.3.4.3 asks what an infinite oriented tree must contain, and the answer, Theorem K, is that an infinite oriented tree in which every vertex has finitely many children has an infinite path up to the root. This is a statement about limits of finite choices. In its contrapositive form it proves that processes stop: if the work splits into finitely many parts at each step and every chain of parts ends, the tree of parts is finite, so the work ends. The section applies the lemma to the problem of Wang, which asks when the plane can be tiled by square tiles with numbers on their edges, and shows that the plane can be tiled as soon as every large square can be.

### The ideas

Start at the root. The tree is infinite, so the root has infinitely many descendants. These are the finitely many children together with their descendants, and a finite number of finite sets cannot make an infinite one, so at least one child has infinitely many descendants. Move to that child and repeat. The vertices chosen in this way form an infinite path. The proof has no other idea, and it shows where finiteness is used: in the step from "infinitely many descendants" to "some child has infinitely many".

Finite degree is the real condition, and it cannot be dropped. Let a root have infinitely many children, and let the $n$-th child head a chain of length $n$. The tree is infinite, yet every path ends. Degrees may grow without bound, but each must be finite.

A set of finite sequences that contains every initial part of each of its members is an oriented tree, with the empty sequence as the root and the sequence without its last term as the parent. The lemma then reads: if each sequence has finitely many extensions in the set, and no infinite sequence has all its initial parts in the set, then the set is finite. This form is the one that proofs of termination use.

For tilings, the trees are made of squares. A tiling of a large square contains a tiling of the smaller square at its centre, so the tilings of the squares of side $2,4,6,\ldots$ form a tree in which the parent of a tiling is its central part. A tiling has finitely many children, because a child only adds a ring of cells. If the tree is infinite, the lemma gives an infinite chain of squares, each inside the next, and their union tiles the plane.

### Definitions, results and proofs

The lemma speaks of infinite trees, so the first task is to say what the words of Section 2.3.4.2 mean when the set of vertices is infinite.

**Definition C2.2.3.4.3.1 (infinite oriented tree, TAOCP Section 2.3.4.3).** An oriented tree with a root $R$ may have infinitely many vertices. The conditions of Section 2.3.4.2 are the same: each vertex $V \ne R$ has one arc $e[V]$ out of it, $R$ has none, and from each vertex there is an oriented path to $R$. The children of $V$ are the vertices $V'$ with $\operatorname{fin}(e[V']) = V$. The descendants of $V$ are the vertices $V' \ne V$ whose path to $R$ passes through $V$. An infinite path to the root is a list $V_0 = R, V_1, V_2, \ldots$ where $V_{j+1}$ is a child of $V_j$ for each $j$.

Node: 2.3.4.3-def-infinite-tree · Lean: not yet stated

Since each vertex has one arc out, its degree is its number of children, plus one if it is not the root; so "finite degree" and "finitely many children" are the same condition. The path is listed from the root outward, while each arc of the tree points the other way, toward the root.

To see the definition at work, let the vertices be the finite lists of $0$ and $1$ in which $1$ never follows $1$, with the empty list as the root, and let the arc of a list lead to the list without its last digit. A list has at most two children, because $0$ can always be added and $1$ only when the list does not end with $1$. The tree is infinite, and the lists $\varepsilon, 0, 00, 000, \ldots$ form an infinite path.

The lemma itself is now a matter of making the argument of the ideas precise.

**Theorem K (the infinity lemma, Kőnig, TAOCP Theorem 2.3.4.3K).** Each infinite oriented tree in which each vertex has finitely many children has an infinite path to the root.

Node: Theorem 2.3.4.3K · Lean: `Finite.exists_infinite_fiber` for the step of the proof, from Mathlib; the theorem itself not yet stated

The degrees need not be bounded: some vertices may have 5 children and others 5000, so long as none has infinitely many. The proof picks a child at each step, which in general needs a countable form of the axiom of choice; in the trees of this chapter the children can be listed in a fixed order, and then the first suitable child can be taken, so no choice is needed.

The proof keeps one property of the current vertex, that it has infinitely many descendants, and shows that some child inherits it.

*Proof.* Put $V_0 = R$. It has infinitely many descendants, because the tree is infinite and every other vertex is a descendant of the root. Suppose $V_j$ has been chosen with infinitely many descendants. Each descendant of $V_j$ is a child of $V_j$ or a descendant of a child, and there are finitely many children. If each child had finitely many descendants, then $V_j$ would have finitely many, so some child has infinitely many; let $V_{j+1}$ be such a child. The list $V_0, V_1, \ldots$ is an infinite path to the root. $\square$

The hypothesis of finite degree is used exactly once, and the next example shows that it cannot be dropped. Take a root $r$ and the vertices $(n, k)$ for $n \ge 1$ and $1 \le k \le n$, where $(n, 1)$ is a child of $r$ and $(n, k + 1)$ is a child of $(n, k)$. The tree is infinite, but every path from the root has finite length, because it stays inside one chain. The root has infinitely many children, and that is what breaks the proof: each child has finitely many descendants, so no child can be chosen.

The lemma is most often used as a test for finiteness, in terms of sequences.

**Corollary C2.2.3.4.3.2 (sets of sequences, TAOCP Section 2.3.4.3).** Let $S$ be a set of finite sequences of positive integers that has (i) with $(x_1, \ldots, x_n)$ also each initial part $(x_1, \ldots, x_k)$, (ii) for each element only finitely many $x_{n+1}$ such that $(x_1, \ldots, x_n, x_{n+1})$ is in $S$, and (iii) no infinite sequence all of whose initial parts are in $S$. Then $S$ is finite.

Node: 2.3.4.3-res-sequences · Lean: not yet stated

To prove that a process stops, let the elements of $S$ be the states of the process, with a child being a state that can be reached in one step by one of finitely many choices. Condition (iii) says that every run stops, and the corollary then says that the number of runs is finite.

For a small case, let $S$ be the set of strictly decreasing sequences with first term at most $4$, so that $(4, 2, 1)$ is in $S$ and $(2, 3)$ is not. Each condition holds, since a decreasing sequence of positive integers ends. Listing $S$ gives $16$ sequences, the empty one and the $15$ nonempty subsets of $\{1, 2, 3, 4\}$ written in decreasing order, so $S$ is finite, as the corollary says, and its size is $2^4$.

*Proof.* The arc of $(x_1, \ldots, x_n)$ with $n \ge 1$ goes to $(x_1, \ldots, x_{n-1})$, which is in $S$ by (i). The empty sequence is the root, and each element has the path to the root along its initial parts. So $S$ is an oriented tree, and by (ii) each vertex has finitely many children. An infinite path from the root would give an infinite sequence all of whose initial parts are in $S$, which (iii) forbids. By Theorem K the tree is not infinite. $\square$

The second use of the lemma needs a few definitions about tiles.

**Definition C2.2.3.4.3.3 (tetrad type, tiling, TAOCP Section 2.3.4.3, eq. (1)).** A tetrad type is a square with a number in each of four parts: north, east, south, west. A tiling of a region of the grid of unit squares gives a type to each cell, such that for each two cells that touch, the numbers where they touch are equal. The types cannot be turned or flipped.

Node: 2.3.4.3-def-tetrad · Lean: not yet stated

Below, a type is the list $(N, E, S, W)$. A cell may be followed on the right by a type whose $W$ equals the $E$ of the cell, and below it by a type whose $N$ equals its $S$. A set of types is finite, and each type may be used as often as needed.

Two small sets show the two possible outcomes. Set A has the five types $T_i = (0, i, 0, i - 1)$ for $i = 1, \ldots, 5$. All vertical numbers are $0$, so any type may lie above any type, while horizontally $T_i$ must be followed by a type with $W = i$, which is $T_{i+1}$ when $i < 5$ and nothing when $i = 5$. A row of tiles is therefore a run of consecutive types, and no row is longer than $5$.

```text
 0 [T1] 1 [T2] 2 [T3] 3 [T4] 4 [T5] 5     (no type has west number 5)
```

Set B has two types, $X = (0, 0, 1, 0)$ and $Y = (1, 0, 0, 0)$. The horizontal numbers are all $0$. Vertically $X$ may lie above $Y$ and $Y$ above $X$, but neither above itself, so each column alternates and has two choices for its first type. Set A will turn out to tile no large square, and set B to tile the plane.

The two sets are the cases that Wang's reduction separates.

**Theorem C2.2.3.4.3.4 (Wang's reduction, TAOCP Section 2.3.4.3).** Let a finite set of tetrad types be given. If for each $n$ the square of side $2n$ can be tiled, then the whole plane can be tiled. In particular, if the upper right quadrant can be tiled, the plane can be tiled.

Node: 2.3.4.3-res-wang · Lean: not yet stated

A quadrant has a boundary, and it seems to say nothing about the other three quadrants. The proof gets the plane anyway, as a limit of squares that grow in all directions. It does not say how to find the tiling, because the infinite path comes from choices that no finite computation makes.

For set B the square of side $2n$ has $4^n$ tilings, because each of its $2n$ columns picks its first type, which gives $2^{2n}$; for the sides $2, 4, 6, 8$ these are $4, 16, 64, 256$, and an exhaustive count of the tilings of these squares gives the same numbers. Every square can be tiled, and the plane is tiled by columns of $X$ and $Y$ that alternate. For set A the square of side $6$ has no tiling, since a row of $6$ tiles needs $6$ consecutive types and there are only $5$. A tiling of the plane would contain a tiling of this square, so the plane cannot be tiled with set A. That direction is trivial and needs no lemma; the theorem is the converse.

The proof builds the tree of tilings of squares, and the main point is that the central part of a tiling is again a tiling.

*Proof.* Put the square of side $2n$ at the centre, with the cells $(i, j)$ for $-n \le i, j < n$. Let the vertices of a tree be the tilings of these squares for $n \ge 0$, where the only tiling for $n = 0$ is the empty one and is the root. The arc of a tiling of side $2n + 2$ goes to its restriction to the central square of side $2n$, which is a tiling. So the graph is an oriented tree. A tiling of side $2n$ has at most $k^{8n+4}$ children, where $k$ is the number of types, since a child adds a ring of $8n + 4$ cells. So each vertex has finitely many children. By the hypothesis, each level has a vertex, so the tree is infinite.

By Theorem K there is an infinite path $t_0, t_1, t_2, \ldots$, where $t_n$ is the restriction of $t_{n+1}$ to its central square. Give to the cell $(i, j)$ the type that it has in $t_n$ for any $n$ with the cell inside the square of $t_n$. This does not depend on $n$, since the later tilings agree on it. Two cells that touch are both in one $t_n$, so they obey the rule. This is a tiling of the plane. For the quadrant: a tiling of the quadrant gives a tiling of each square inside it, and a square can be moved to the centre by a shift, since the rule does not depend on the position. $\square$

### Algorithms and programs

The section has no numbered algorithm, but the proof of Wang's reduction is already a procedure: build the tree one level at a time, and stop when a level is empty. Exercise 2.3.4.3-4 starts from it.

**Algorithm W (the level search for a tiling of the plane, after TAOCP Section 2.3.4.3).** The input is a finite set of tetrad types. The output is the report "no tiling of the plane" if the search ends. If the plane can be tiled, the search does not end.

Node: none · Lean: not yet stated

Level $n$ of the tree consists of the tilings of the square of side $2n$. Each of them is a tiling of level $n-1$ with a ring of cells around it, so the search extends every old tiling in all ways that keep touching cells equal. If no tiling survives, the tree is finite, and by Theorem C2.2.3.4.3.4 the plane cannot be tiled.

```text
L := { the empty tiling }
for n := 1, 2, 3, ...:
    N := empty list
    for each tiling x in L:
        for each way to fill the 8n - 4 ring cells around x
            so that touching cells agree:   add the result to N
    if N is empty:  report "no tiling of the plane" and stop
    L := N
```

The invariant is that after the pass for $n$, the list $L$ holds each tiling of the square of side $2n$ exactly once.

*Proof.* A tiling of side $2n$ restricts to exactly one tiling of side $2n - 2$, which is in the old $L$ by the invariant. The pass tries all fillings of the ring around it, and it checks each cell against the cells that touch it and are already filled, so it accepts exactly the tilings that restrict to $x$. Different pairs $(x, \text{ring})$ give different tilings. If the search stops at $n$, then no square of side $2n$ can be tiled, so the plane cannot be tiled. If the plane can be tiled, each $L$ has a tiling, and the search never stops. $\square$

Take set A, and let the search fill the ring clockwise from its top left corner: the top row from left to right, the right column downward, the bottom row from right to left, and the left column upward. In each cell it tries the types in the order $T_1, \ldots, T_5$ and goes back when no type fits. The search is deterministic, and the last column counts its tries, one for each test of a type in a cell; in pass $1$, for instance, the four cells take $5 + 25 + 20 + 100 = 150$ tries.

| pass $n$ | side | tilings in old $L$ | tilings in new $L$ | tries |
|---|---|---|---|---|
| 1 | 2 | 1 | 16 | 150 |
| 2 | 4 | 16 | 16 | 2790 |
| 3 | 6 | 16 | 0 | 1280 |

The report "no tiling of the plane" comes after pass $3$. The sizes $1, 16, 16, 0$ can be found by hand. The 16 tilings of side 2 have two rows, each a pair $T_iT_{i+1}$ with $i \le 4$, so there are $4 \times 4 = 16$. A tiling of side 4 has rows of four consecutive types, $T_1\ldots T_4$ or $T_2\ldots T_5$, so its central pair is $T_2T_3$ or $T_3T_4$ in each row; hence only $4$ of the $16$ tilings of side 2 have children, and each has $2 \times 2 = 4$, because the top and the bottom row each choose one of two quadruples. That gives $16$ again, and no row of $6$ exists. A direct count of the tilings of whole squares, by exhaustive search over all placements of the five types, gives the same sizes $16, 16, 0$ for the sides $2, 4, 6$.

For set B the same search gives the sizes $1, 4, 16, 64, 256$ for the sides $0$ to $8$, and it never stops of itself; a limit on $n$ has to end it. Each tiling of one level has $4$ children, so the tree is infinite.

The work for level $n$ is at most the size of level $n - 1$ times $k^{8n-4}$, where $k$ is the number of types. For set B the levels grow as $4^n$, so the search for a set that can be tiled grows without end. For a set that cannot be tiled, no bound on $n$ is known in advance. The search is thus a test that is sure when it answers "no" and gives no answer when the plane can be tiled.

### The exercises

Exercise 1 asks for the root and the arcs of the tree of sequences, which is the proof of the corollary above, and it is the place to start. Exercises 2 and 3 probe the limits of the tiling theorem: exercise 2 shows that with turns allowed any type tiles the plane, and exercise 3 asks whether the reduction from the quadrant to the plane survives infinitely many types. Exercise 4 turns Algorithm W into a decision test under an assumption that does not hold in general, and exercise 5 builds a set of 92 types that tiles the plane in no periodic way. Exercise 6 combines the lemma with van der Waerden's theorem to get a finite form of it, exercise 7 asks whether the same method gives an infinite progression, and exercise 8 is Kruskal's theorem on trees.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 2.3.4.3-1 | 10 | M | K3 | not yet stated | X1, Exercise 2.3.4.3-1 |
| 2.3.4.3-2 | 20 |  | K1 | not yet stated | X1, Exercise 2.3.4.3-2 |
| 2.3.4.3-3 | 23 | M ▶ | K2 | not yet stated | X1, Exercise 2.3.4.3-3 |
| 2.3.4.3-4 | 25 | M | K5 | not yet stated | X1, Exercise 2.3.4.3-4 |
| 2.3.4.3-5 | 40 | M | K1 | not yet stated | X1, Exercise 2.3.4.3-5 |
| 2.3.4.3-6 | 23 | M ▶ | K1 | not yet stated | X1, Exercise 2.3.4.3-6 |
| 2.3.4.3-7 | 30 | M ▶ | K2 | not yet stated | X1, Exercise 2.3.4.3-7 |
| 2.3.4.3-8 | 39 | M ▶ | K1 | not yet stated | X1, Exercise 2.3.4.3-8 |

### Lean

The repository has no Lean statement for this section; what exists is in Mathlib. The pigeonhole step of Theorem K is there: an infinite type mapped to a finite type has an infinite fibre. Mathlib also has Kőnig-type results on inverse systems of finite sets, which say that the limit of nonempty finite sets is nonempty, and that is the infinity lemma in the language of categories. A statement of Theorem K itself would take a type of vertices, a parent function, a root, and the finiteness of each fibre of the parent function; the tiling results and Algorithm W have no formal statement.

### Notes and history

The lemma in this generality is credited to D. Kőnig, who explained it in terms of families: if mankind lasts for ever, some person alive today has a line of descendants that lasts for ever. H. W. Watson's paper of 1874 on the extinction of family lines had treated infinitely many future births together with the extinction of every line as both possible. The tiling problem is due to Hao Wang (Scientific American 213, number 5, 1965, pages 98 to 106). Robert Berger proved in 1966 (Memoirs of the American Mathematical Society 66) that no algorithm solves the general problem, so the assumption of exercise 4 fails. The sets A and B are the handbook's own, and Algorithm W restates the argument of Wang's proof as a search.
