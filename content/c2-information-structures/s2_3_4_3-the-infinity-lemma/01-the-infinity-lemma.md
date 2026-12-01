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

The oriented trees of Section 2.3.4.2 can have infinitely many vertices. The infinity lemma, Theorem K of Section 2.3.4.3 in TAOCP, says that an infinite oriented tree where each vertex has finitely many children has an infinite path from the root. It is a statement on the limit of finite choices. The contrapositive is the form that algorithms use: if the work splits into finitely many parts at each step and each chain of parts stops, then the tree of parts is finite, so the work stops. The section ends with the problem of Wang, to tile the plane with square tiles whose edges carry numbers. The lemma shows that the plane can be tiled if each large square can be tiled.

### The ideas

**One child with infinitely many descendants.** Start at the root. It has infinitely many descendants, since the tree is infinite. Its children are finitely many, and the descendants of the root are these children and their descendants. So one child must have infinitely many descendants. Choose it, and repeat. The choices give an infinite path.

**Finite degree is the real condition.** The tree can have vertices of higher and higher degree, as long as each degree is finite. But if one vertex has infinitely many children, the lemma fails. A root with infinitely many children, where the chain below the $n$-th child has length $n$, is infinite and has no infinite path.

**A set of sequences is a tree.** A set of finite sequences that is closed under the removal of the last term is an oriented tree, with the empty sequence as the root. If each sequence has finitely many extensions and no infinite sequence has all its initial parts in the set, then the set is finite.

**Limit of squares.** A tiling of a big square contains tilings of the smaller squares at its centre. So the tilings of squares of side $2, 4, 6, \ldots$ form a tree, where the parent of a tiling is its centre part. Each node has finitely many children, since a child only adds a ring of cells. If the tree is infinite, the lemma gives an infinite chain of squares that grow, and their union tiles the plane.

### Definitions, results and proofs

**Definition C2.2.3.4.3.1 (infinite oriented tree, TAOCP Section 2.3.4.3).** An oriented tree with a root $R$ may have infinitely many vertices. The conditions of Section 2.3.4.2 are the same: each vertex $V \ne R$ has one arc $e[V]$ out of it, $R$ has none, and from each vertex there is an oriented path to $R$. The children of $V$ are the vertices $V'$ with $\operatorname{fin}(e[V']) = V$. The descendants of $V$ are the vertices $V' \ne V$ whose path to $R$ passes through $V$. An infinite path to the root is a list $V_0 = R, V_1, V_2, \ldots$ where $V_{j+1}$ is a child of $V_j$ for each $j$.

Node: 2.3.4.3-def-infinite-tree · Lean: not yet stated

*Explanation.* In an oriented tree each vertex has one arc out, so the degree of a vertex is its number of children, plus one for a vertex that is not the root. A finite degree and a finite number of children are the same condition. The path is listed from the root outward, and each arc of it goes the other way.

*Example.* Let the vertices be the finite lists of $0$ and $1$ that do not have the digit $1$ twice in a row, with the empty list as the root, and let the arc of a list go to the list without its last digit. A list has at most two children, since $0$ can always be added, and $1$ can be added when the list does not end with $1$. The tree is infinite, and the lists $\varepsilon, 0, 00, 000, \ldots$ form an infinite path.

**Theorem K (the infinity lemma, Kőnig, TAOCP Theorem 2.3.4.3K).** Each infinite oriented tree in which each vertex has finitely many children has an infinite path to the root.

Node: Theorem 2.3.4.3K · Lean: `Finite.exists_infinite_fiber` for the step of the proof, from Mathlib; the theorem itself not yet stated

*Explanation.* The lemma does not need the degrees to be bounded. Some vertices may have 5 children, some 5000. The condition is only that none has infinitely many. The proof picks a child at each step and so uses a countable form of the axiom of choice, which is not a problem if the children can be listed in a fixed order, as in the trees of this chapter.

*Example.* Take the tree of lists of $0$ and $1$ above. The root has infinitely many descendants. Its children are $0$ and $1$, and the list $1$ has the descendants $10, 100, 101, \ldots$, which are infinitely many, as well as the list $0$. So the lemma picks one of them, say $0$, and goes on. Now take a root $r$ and the vertices $(n, k)$ for $n \ge 1$ and $1 \le k \le n$. The vertex $(n, 1)$ is a child of $r$, and $(n, k + 1)$ is a child of $(n, k)$. The tree is infinite. The root has infinitely many children, and each path has finite length. So no infinite path exists. The condition of finite degree is needed.

*Proof.* Put $V_0 = R$. It has infinitely many descendants, since the tree is infinite and each other vertex is a descendant of the root. Let $V_j$ be chosen with infinitely many descendants. Each descendant of $V_j$ is a child of $V_j$ or a descendant of a child. There are finitely many children. If each child had finitely many descendants, then $V_j$ would have finitely many descendants. So some child has infinitely many descendants, and this child is $V_{j+1}$. The list $V_0, V_1, \ldots$ is an infinite path to the root. $\square$

**Corollary C2.2.3.4.3.2 (sets of sequences, TAOCP Section 2.3.4.3).** Let $S$ be a set of finite sequences of positive integers that has (i) with $(x_1, \ldots, x_n)$ also each initial part $(x_1, \ldots, x_k)$, (ii) for each element only finitely many $x_{n+1}$ such that $(x_1, \ldots, x_n, x_{n+1})$ is in $S$, and (iii) no infinite sequence all of whose initial parts are in $S$. Then $S$ is finite.

Node: 2.3.4.3-res-sequences · Lean: not yet stated

*Explanation.* This is how the lemma proves that a process stops. The nodes are the states, and a child is a state that the process can reach in one step by one of finitely many choices. Condition (iii) says that each run stops. The corollary says that the number of runs is finite.

*Example.* Let $S$ be the set of the strictly decreasing sequences with first term at most $4$: for instance $(4, 2, 1)$ is in $S$ and $(2, 3)$ is not. The set has the properties (i), (ii) and (iii), since a decreasing sequence of positive integers ends. A program that lists $S$ finds $16$ sequences, the empty one and the $15$ nonempty subsets of $\{1, 2, 3, 4\}$ written in decreasing order. So the corollary holds, and the number of subsets is $2^4 = 16$.

*Proof.* The arc of $(x_1, \ldots, x_n)$ with $n \ge 1$ goes to $(x_1, \ldots, x_{n-1})$, which is in $S$ by (i). The empty sequence is the root, and each element has the path to the root along its initial parts. So $S$ is an oriented tree, and by (ii) each vertex has finitely many children. An infinite path from the root would give an infinite sequence all of whose initial parts are in $S$, which (iii) forbids. By Theorem K the tree is not infinite. $\square$

**Definition C2.2.3.4.3.3 (tetrad type, tiling, TAOCP Section 2.3.4.3, eq. (1)).** A tetrad type is a square with a number in each of four parts: north, east, south, west. A tiling of a region of the grid of unit squares gives a type to each cell, such that for each two cells that touch, the numbers where they touch are equal. The types cannot be turned or flipped.

Node: 2.3.4.3-def-tetrad · Lean: not yet stated

*Explanation.* In this chapter a type is the list $(N, E, S, W)$. The cell $(i, j)$ may be followed on the right by a type whose $W$ is equal to the $E$ of the cell, and below by a type whose $N$ is equal to its $S$. A set of types is finite and each type can be used as many times as needed.

*Example.* Let set A have the five types $T_i = (0, i, 0, i - 1)$ for $i = 1, \ldots, 5$, in the order $(N, E, S, W)$. All vertical numbers are $0$, so any type may lie above any type. Horizontally $T_i$ must be followed by a type with $W = i$, which is $T_{i+1}$ when $i < 5$ and nothing when $i = 5$. So a row of tiles is a run of consecutive types, of length at most $5$.

```text
 0 [T1] 1 [T2] 2 [T3] 3 [T4] 4 [T5] 5     (no type has west number 5)
```

Let set B have two types $X = (0, 0, 1, 0)$ and $Y = (1, 0, 0, 0)$. The horizontal numbers are all $0$. Vertically $X$ may lie above $Y$ and $Y$ above $X$, but neither type may lie above itself. So each column alternates, and each column has two choices for its first type.

**Theorem C2.2.3.4.3.4 (Wang's reduction, TAOCP Section 2.3.4.3).** Let a finite set of tetrad types be given. If for each $n$ the square of side $2n$ can be tiled, then the whole plane can be tiled. In particular, if the upper right quadrant can be tiled, the plane can be tiled.

Node: 2.3.4.3-res-wang · Lean: not yet stated

*Explanation.* The quadrant has a boundary, and it seems to say nothing on the other three quadrants. The proof gets the plane by taking a limit of squares that grow in all directions. It does not tell how to find the tiling, since the infinite path comes from choices that no finite computation makes.

*Example.* For set B the squares of side $2n$ have $4^n$ tilings: each of the $2n$ columns picks its first type, which gives $2^{2n}$. A program that counts the tilings finds $4, 16, 64, 256$ for the sides $2, 4, 6, 8$. All squares can be tiled, and indeed the plane is tiled by $X$ and $Y$ in columns that alternate. For set A the square of side $6$ has no tiling, since a row of $6$ tiles needs $6$ consecutive types, and there are only $5$. A tiling of the plane would contain a tiling of this square, so the plane cannot be tiled with set A. This direction is the easy one and needs no lemma.

*Proof.* Put the square of side $2n$ at the centre, with the cells $(i, j)$ for $-n \le i, j < n$. Let the vertices of a tree be the tilings of these squares for $n \ge 0$, where the only tiling for $n = 0$ is the empty one and is the root. The arc of a tiling of side $2n + 2$ goes to its restriction to the central square of side $2n$, which is a tiling. So the graph is an oriented tree. A tiling of side $2n$ has at most $k^{8n+4}$ children, where $k$ is the number of types, since a child adds a ring of $8n + 4$ cells. So each vertex has finitely many children. By the hypothesis, each level has a vertex, so the tree is infinite.

By Theorem K there is an infinite path $t_0, t_1, t_2, \ldots$, where $t_n$ is the restriction of $t_{n+1}$ to its central square. Give to the cell $(i, j)$ the type that it has in $t_n$ for any $n$ with the cell inside the square of $t_n$. This does not depend on $n$, since the later tilings agree on it. Two cells that touch are both in one $t_n$, so they obey the rule. This is a tiling of the plane. For the quadrant: a tiling of the quadrant gives a tiling of each square inside it, and a square can be moved to the centre by a shift, since the rule does not depend on the position. $\square$

### Algorithms and programs

The section has no numbered algorithm. The block below makes the use of the lemma for tilings into a procedure, and it is the algorithm that exercise 2.3.4.3-4 builds on.

**Algorithm W (the level search for a tiling of the plane, after TAOCP Section 2.3.4.3).** The input is a finite set of tetrad types. The output is the report "no tiling of the plane" if the search ends. If the plane can be tiled, the search does not end.

Node: none · Lean: not yet stated

*The idea.* Make the tree of Wang's reduction one level after the other. For each tiling of the level $n - 1$, try all ways to fill the ring of cells around it. The tilings found are the level $n$. If a level is empty, the tree is finite, and by the theorem there is no tiling of the plane.

*The steps.*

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

*Invariant.* After the pass for $n$, the list $L$ holds each tiling of the square of side $2n$ exactly once.

*Proof.* A tiling of side $2n$ restricts to exactly one tiling of side $2n - 2$, which is in the old $L$ by the invariant. The pass tries all fillings of the ring around it, and it checks each cell against the cells that touch it and are already filled, so it accepts exactly the tilings that restrict to $x$. Different pairs $(x, \text{ring})$ give different tilings. If the search stops at $n$, then no square of side $2n$ can be tiled, so the plane cannot be tiled. If the plane can be tiled, each $L$ has a tiling, and the search never stops. $\square$

*Run.* Take set A. The program fills the ring clockwise from its top left corner: the top row from left to right, the right column downward, the bottom row from right to left, and the left column upward. In each cell it tries the types in the order $T_1, \ldots, T_5$ and goes back when no type fits. The last column of the table counts these tries.

| pass $n$ | side | tilings in old $L$ | tilings in new $L$ | tries |
|---|---|---|---|---|
| 1 | 2 | 1 | 16 | 150 |
| 2 | 4 | 16 | 16 | 2790 |
| 3 | 6 | 16 | 0 | 1280 |

The report is "no tiling of the plane" after pass $3$. The 16 tilings of side 2 have two rows, each a pair $T_iT_{i+1}$ with $i \le 4$, so $4 \times 4 = 16$. Four of them have children: the two rows must be $T_2T_3$ or $T_3T_4$, so that the quadruple $T_1 \ldots T_4$ or $T_2 \ldots T_5$ can contain them. Each of the four has $4$ children, since the top and the bottom row each choose one of two quadruples. So the tree has levels of sizes $1, 16, 16, 0$. The tilings were also counted directly by a search over whole squares, with the same result.

For set B the same program gives the sizes $1, 4, 16, 64, 256$ for the sides $0$ to $8$ and does not stop; it was stopped by a limit on $n$. Each tiling of one level has $4$ children, so the tree is infinite.

*Cost.* The work for the level $n$ is at most the size of the level $n - 1$ times $k^{8n-4}$ in the worst case, where $k$ is the number of types. For set B the levels grow as $4^n$, so the search for a set that can be tiled grows without an end. No bound on $n$ is known in advance for a set that cannot be tiled. The search is a test that is sure when it answers "no" and that does not answer when the plane can be tiled.

### The exercises

The table has the 8 exercises of Section 2.3.4.3. The Markers column has the symbols of the book: M for mathematics and ▶ for a recommended exercise. The Kind column is the kind that X1 gives to its solution.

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

Exercise 1 asks for the root and the arcs of the tree of sequences, which is the proof of the corollary above. Exercises 2 and 3 are on the limits of the tiling theorem: with turns the plane can always be tiled, and with infinitely many types the reduction can fail. Exercise 4 turns Algorithm W into a test, under an assumption that is not true in general, and exercise 5 builds a set of 92 types that tiles the plane in no periodic way. Exercise 6 uses the lemma with the theorem of van der Waerden to get a finite form of it, exercise 7 shows that the same method cannot give an infinite progression, and exercise 8 is the theorem of Kruskal on trees.

### Lean

The repository tamnd/taocp-lean has no declaration for Chapter 2. Mathlib has the pigeonhole step of the proof of Theorem K: `Finite.exists_infinite_fiber` says that if an infinite type is mapped to a finite type, some fibre is infinite. It also has results of the Kőnig kind on inverse systems of finite sets, `nonempty_sections_of_finite_inverse_system` and `nonempty_sections_of_finite_cofiltered_system`, which say that the limit of nonempty finite sets is nonempty, and this is the infinity lemma in the language of categories. A statement of Theorem K as given here would take a type of vertices, a parent function, a root, and the finiteness of each fibre of the parent function.

### Notes and history

The book credits the lemma, in this generality, to D. Kőnig, and it gives his reading of the lemma in terms of people: if mankind lasts for ever, then some person alive today has a family line that lasts for ever. It mentions the paper of H. W. Watson of 1874 on the extinction of family lines, where infinitely many births in the future and the extinction of each line were taken to be both possible. The tiling problem is of Hao Wang (Scientific American 213, number 5, 1965, pages 98 to 106). The book notes that Robert Berger proved in 1966 (Memoirs of the American Mathematical Society 66) that the general problem of exercise 4 cannot be solved by any algorithm, so the assumption of that exercise is false. The handbook uses its own sets A and B, and the level search is a restatement of the argument of Wang's proof.
