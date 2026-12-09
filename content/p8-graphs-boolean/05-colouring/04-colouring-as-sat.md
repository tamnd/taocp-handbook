---
title: Colouring as satisfiability
follows: "7.2.2.2"
sources: [BoMu08, Knu23]
reads_with: [BoMu08:14]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Colouring as satisfiability

### Statement

A program that decides whether a graph can be coloured with $k$ colours does not need its own search. The question can be written as a set of clauses, each a disjunction of variables and negated variables, and handed to a solver for the satisfiability problem, which is the subject of Chapters 9 and 10. The graph and the number $k$ become a formula that has a satisfying assignment if and only if the colouring exists. The way the clauses are written decides how much of the work the solver can do by itself, and two points in particular matter: the number of satisfying assignments, and the symmetry of the colours.

**Definition P8.5.55 (direct encoding).** Let $G$ be a graph with vertices $1, \dots, n$ and let $k \ge 1$. The *direct encoding* $F(G, k)$ has the $nk$ variables $x_{v,c}$ with $v \in V$ and $1 \le c \le k$, where $x_{v,c}$ is to mean that $v$ has the colour $c$, and three groups of clauses:

- at least one colour: $x_{v,1} \lor \dots \lor x_{v,k}$ for each vertex $v$;
- at most one colour: $\lnot x_{v,a} \lor \lnot x_{v,b}$ for each vertex $v$ and each pair $a < b$;
- different ends: $\lnot x_{u,c} \lor \lnot x_{v,c}$ for each edge $uv$ and each colour $c$.

It has $n + n\binom k2 + mk$ clauses, where $m = |E|$.

Lean: no statement in the project (not yet stated).

**Example P8.5.56.** For the cycle $C_5$ with the vertices $0, \dots, 4$ and $k = 3$ the encoding has $15$ variables and $5 + 5 \cdot 3 + 5 \cdot 3 = 35$ clauses. The clause $x_{0,1} \lor x_{0,2} \lor x_{0,3}$ says that vertex $0$ has a colour, the clause $\lnot x_{0,1} \lor \lnot x_{0,2}$ says that it does not have both of the first two, and $\lnot x_{0,3} \lor \lnot x_{1,3}$ says that the edge $01$ does not have the colour $3$ at both ends.

**Example P8.5.57.** For $K_4$ and $k = 3$ there are $12$ variables and $4 + 4 \cdot 3 + 6 \cdot 3 = 34$ clauses, and no assignment satisfies all of them, since $\chi(K_4) = 4$.

The encoding is *correct* in the following exact sense. It is more than a statement about existence, because it identifies the assignments with the colourings.

**Theorem P8.5.58 (models and colourings).** The map that sends a colouring $c : V \to \{1, \dots, k\}$ to the assignment with $x_{v,j} = 1$ exactly when $j = c(v)$ is a bijection from the proper $k$-colourings of $G$ onto the satisfying assignments of $F(G, k)$. So the number of satisfying assignments is the value $P(G, k)$ of the chromatic polynomial.

Lean: no statement in the project (not yet stated).

*Proof.* Let $c$ be a proper colouring and $\sigma$ its assignment. Each vertex has exactly one true variable, so the clauses of the first two groups hold. If $uv$ is an edge and $c$ is proper, then $c(u) \ne c(v)$, so $x_{u,j}$ and $x_{v,j}$ are not both true for any $j$, and the clauses of the third group hold. So $\sigma$ satisfies $F(G, k)$. The map is injective, since $c(v)$ can be read from $\sigma$ as the colour $j$ with $x_{v,j}$ true.

Conversely let $\sigma$ satisfy $F(G, k)$. By the first group each vertex $v$ has a true variable $x_{v,j}$, and by the second group only one, which defines $c(v) = j$. If $uv$ is an edge and $c(u) = c(v) = j$, then the clause $\lnot x_{u,j} \lor \lnot x_{v,j}$ is false, which is excluded. So $c$ is proper and $\sigma$ is its image. $\square$

**Example P8.5.59.** For $C_5$ and $k = 3$ a count of all $2^{15}$ assignments shows that exactly $30$ satisfy the $35$ clauses, and $P(C_5, 3) = (3 - 1)^5 + (-1)^5 (3 - 1) = 30$. For $C_4$ and $k = 2$ there are $16$ clauses and $2$ models, the two ways to alternate the colours, and $P(C_4, 2) = 2$. For $K_4$ and $k = 4$ the encoding has $52$ clauses and $24 = 4!$ models, one for each bijection of the four vertices onto the four colours.

**Example P8.5.60.** The clauses of the second group can be dropped, and then a model gives each vertex a nonempty set of colours such that the sets of adjacent vertices are disjoint. Satisfiability is not changed, since from such a model one colour at each vertex can be chosen, but the count is. For $C_5$ and $k = 3$ the clauses without the second group are $20$ and the models are $60$ instead of $30$. So a solver that counts models must be given the full encoding, and one that only decides satisfiability can use the shorter one.

### Symmetry of the colours

The colours have no meaning of their own. If $c$ is a proper colouring and $\pi$ is a permutation of the colours then $\pi \circ c$ is also proper, so the models fall into groups, and a solver that has shown that no colouring exists with the colour $1$ at a vertex repeats the same work for each of the other colours. The remedy is to add clauses that fix the colours of a clique, which cuts down the number of models by an exact factor and loses no information.

**Proposition P8.5.61 (fixing a clique).** Let $G$ have a clique $\{v_1, \dots, v_r\}$ with $r \le k$. Add the unit clauses $x_{v_i,i}$ for $i = 1, \dots, r$. Then the formula is satisfiable if and only if $F(G, k)$ is, and the number of its models is $P(G, k)\, (k - r)! / k!$.

Lean: no statement in the project (not yet stated).

The factor is $1/(k(k-1)\cdots(k-r+1))$, the number of ways to choose the colours of the clique in order.

*Proof.* The symmetric group on the $k$ colours acts on the proper colourings by $c \mapsto \pi \circ c$. The vertices of the clique have $r$ different colours in each proper colouring, since they are adjacent in pairs, so the sequence $(c(v_1), \dots, c(v_r))$ consists of $r$ different colours. For any two such sequences there are permutations that take one to the other, and the number of permutations that do so is $(k - r)!$, the number of ways to arrange the remaining colours. Hence the colourings with a given sequence on the clique are as many as those with any other, namely a fraction $1/(k(k-1)\cdots(k-r+1))$ of all of them, and the colourings with the sequence $(1, \dots, r)$ are counted by $P(G, k)(k-r)!/k!$. The unit clauses select exactly these. If a proper colouring exists, applying a permutation gives one with the sequence $(1, \dots, r)$, so satisfiability is kept. $\square$

**Example P8.5.62.** For $C_5$ and $k = 3$ the clique $\{0, 1\}$ has $r = 2$, and the two unit clauses $x_{0,1}$ and $x_{1,2}$ leave $30 / 6 = 5$ models; the unit clause $x_{0,1}$ alone leaves $30/3 = 10$. A count of the assignments confirms $10$ and $5$. For $K_4$ and $k = 4$ the unit clauses of the whole clique leave $24/24 = 1$ model, which is the identity colouring.

**Example P8.5.63.** For $K_4$ and $k = 3$ the clique has $4 > 3$ vertices, so use a triangle $\{1, 2, 3\}$ with the units $x_{1,1}$, $x_{2,2}$ and $x_{3,3}$. The third group gives the clauses $\lnot x_{1,1} \lor \lnot x_{4,1}$, $\lnot x_{2,2} \lor \lnot x_{4,2}$ and $\lnot x_{3,3} \lor \lnot x_{4,3}$, and *unit propagation*, the rule that a clause whose other literals are false forces the remaining literal to be true, turns them into $\lnot x_{4,1}$, $\lnot x_{4,2}$ and $\lnot x_{4,3}$. The clause $x_{4,1} \lor x_{4,2} \lor x_{4,3}$ is then empty, so the formula is refuted without any branching. Without the units, unit propagation finds nothing at all (Exercise 7), and a solver would have to branch.

### Other encodings

The direct encoding uses $nk$ variables. Other choices are possible, and each trades the number of clauses against the strength of propagation. The *support encoding* replaces the clauses of the third group by the clauses $\lnot x_{u,c} \lor \bigvee_{d \ne c} x_{v,d}$, one for each colour $c$ and each ordered pair $(u, v)$ with $uv$ an edge, which say that if $u$ has the colour $c$ then $v$ has one of the others. They follow from the third group together with the first (Exercise 3). For a general constraint between two variables the support clauses let unit propagation remove more values than the direct clauses do; for the constraint that two colours differ the two encodings propagate alike once the first two groups are present, so for colouring the support encoding only costs longer clauses. The *order encoding* uses the variables $y_{v,c}$ for the statement that the colour of $v$ is at most $c$, and it suits colours that are numbers with an order, as when intervals are coloured.

**Example P8.5.64.** For $n = 100$, $m = 300$ and $k = 4$ the direct encoding has $400$ variables and $100 + 100 \cdot 6 + 300 \cdot 4 = 1900$ clauses. The number of variables grows with $k$, the number of clauses of the second group with $k^2$.

**Example P8.5.65.** The question "is $\chi(G) \le k$" is solved by trying $k = \omega, \omega + 1, \dots$ and the first satisfiable $k$ is $\chi(G)$, where $\omega$ is the clique number. A maximum clique also gives the units of the symmetry clauses, so the two ideas are used together.

### Examples

Take the wheel $W_5$, a $5$-cycle with a centre joined to all of its vertices. It has $6$ vertices and $10$ edges, and its chromatic polynomial is $k(k-1)(k-2)(k-3)(k^2-4k+5)$, so $\chi(W_5) = 4$. The encoding with $k = 4$ has $24$ variables and $6 + 6 \cdot 6 + 10 \cdot 4 = 82$ clauses, and exactly $P(W_5, 4) = 4 \cdot 3 \cdot 2 \cdot 1 \cdot 5 = 120$ models. The centre and two adjacent rim vertices form a triangle, so fixing it with three unit clauses leaves $120 \cdot 1!/4! = 5$ models. With $k = 3$ the formula has no model, since $P(W_5, 3) = 0$.

The graph $K_{3,3}$ with $k = 2$ has $6 \cdot 2 = 12$ variables, and its models are the two ways to colour the parts, so $P = 2$. Fixing the edge $\{a_1, b_1\}$ by the units $x_{a_1,1}$ and $x_{b_1,2}$ leaves exactly one model, and then unit propagation alone finds it: each neighbour of $a_1$ is forced to the colour $2$ and each neighbour of $b_1$ to the colour $1$.

### Exercises

Exercises 1 and 2 write out the encoding and count its clauses, and Exercise 3 relates the direct clauses to the support clauses by resolution. Exercises 4, 5 and 6 test Proposition P8.5.61 on unions, single vertices and cycles, and Exercise 7 shows in general what Example P8.5.63 shows for $K_4$: the units of a clique turn an unsatisfiable formula into one that unit propagation refutes.

1. [10] Write down all clauses of $F(P_3, 2)$ for the path with the vertices $1, 2, 3$, and list its models.
2. [M20] Show that $F(G, k)$ has $nk$ variables and $n + n\binom k2 + mk$ clauses, and find the number of clauses of the encoding with the second group dropped.
3. [M22] Prove that the support clauses follow from the direct clauses by one step of resolution, and that the direct clauses follow from the support clauses together with the second group.
4. [M25] Let $G$ be the disjoint union of $G_1$ and $G_2$. Find the number of models of $F(G, k)$ in terms of those of $F(G_1, k)$ and $F(G_2, k)$, and explain the effect on the symmetry clauses of fixing a clique in each part.
5. [M20] Show that for $k \ge 2$ and a graph with an edge, fixing the colours of one edge by two units divides the number of models by $k(k-1)$, and find a graph for which fixing one vertex by the unit $x_{v,1}$ is not enough to remove all symmetry.
6. [M25] For the cycle $C_n$ with $k = 3$ give a formula for the number of models, and for the number that remain after fixing an edge. Check it for $n = 3, 4, 5$.
7. [M20] Prove that unit propagation on $F(K_{k+1}, k)$ with the units of a $k$-clique refutes the formula, and show that without the units unit propagation alone does not refute it for $k \ge 2$.

### Lean

No part of the encoding is stated in the project. The statement of the theorem would need a formula type for clauses and a count of its models; the chromatic polynomial itself is not in Mathlib either.

### Notes and history

The direct encoding with the clause groups above is the standard one for constraint problems with a finite set of values. The fixing of a clique to break the symmetry of the colours is an instance of a general method: add a clause that picks one model out of each orbit of a symmetry group of the formula. `Knu23` uses colouring among its sources of clauses for a solver, and the exact count of the models of an encoding is the problem of counting solutions, which is harder than deciding satisfiability.
