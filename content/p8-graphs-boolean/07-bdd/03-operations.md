---
title: Operations on diagrams
follows: "7.1.4"
sources: [CrHa11, BHvMW21, Knu97]
reads_with: []
requires: [P1, P8.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Operations on diagrams

### Statement

A canonical form is worth its price when one can compute with it. The reduced diagram of $f \wedge g$ should come from the diagrams of $f$ and $g$ without a look at truth tables, and questions about a function, such as whether it has a solution and how many, should be answered by walking the diagram. This section shows how, and what it costs. The idea behind all the operations is the one of Section 7.1: a function is cut by the value of its first variable into two cofactors, an operation acts on the cofactors, and the answers are put together again. The diagram does the cutting by following one edge, and the sharing of the diagram lets the work on a subfunction be done once.

All diagrams of a computation live in one store of nodes, and a node is made only through one function, which enforces the two rules of reduction.

**Algorithm P8.7.43 (make a node).** The store holds the two terminals $0$ and $1$ and a table of the internal nodes by their triples. The call $\mathrm{mk}(v, l, h)$ with $1 \le v \le n$ and two nodes $l, h$ whose indices exceed $v$ returns a node, as follows.

M1. If $l = h$, return $l$.

M2. If the table has a node with the triple $(v, l, h)$, return it.

M3. Create a node with the triple $(v, l, h)$, enter it in the table, and return it.

Node: none · Lean: not yet stated

The literal $x_v$ is the node $\mathrm{mk}(v, 0, 1)$ and its negation is $\mathrm{mk}(v, 1, 0)$. Every node of the store, together with the nodes below it, is a diagram, with that node as the root.

**Lemma P8.7.44 (the store is canonical).** Let every internal node of a store have been made by $\mathrm{mk}$. Then (R1) and (R2) hold for the nodes of the store, so two nodes of the store compute the same function if and only if they are the same node, and the diagram below a node is the reduced diagram of its function.

Node: none · Lean: not yet stated

*Proof.* A node is made in step M3 only after M1 has found $l \ne h$, so (R1) holds. The table of M2 and M3 holds each triple once, so (R2) holds. The lemma on different functions of Section 7.2 uses only (R1), (R2) and the order of the indices, so distinct nodes compute distinct functions. The nodes below a node $u$ form a diagram with the root $u$ in which every node is reached and both rules hold, so it is the reduced diagram of $f_u$. $\square$

**Example P8.7.45 (building a function from literals).** Start with an empty store. The literal $x_3$ is $c = \mathrm{mk}(3, 0, 1)$ and $x_2$ is $b = \mathrm{mk}(2, 0, 1)$. The call $\mathrm{mk}(1, c, b)$ makes a node $a$ for $\bar x_1 x_3 \vee x_1 x_2$, the multiplexer of Section 7.1, with the table of $b$ and $c$ below it. The call $\mathrm{mk}(2, c, c)$ returns $c$, because by step M1 the question about $x_2$ would not matter, and $\mathrm{mk}(3, 0, 1)$ called a second time returns $c$ again without a new node.

**Example P8.7.46 (equality is the equality of numbers).** The functions $x_1 x_2 \vee \bar x_1 x_2$ and $x_2$ are equal. Built from literals through the operations of this section, both come out as the node $b$, so the test of equality is a comparison of two node numbers and takes one step, however large the diagrams are.

The central operation applies a binary connective to two functions. Let $\circ$ be any function $\{0,1\}^2 \to \{0,1\}$, such as $\wedge$, $\vee$, $\oplus$ or $p \wedge \bar q$, and for functions put $(f \circ g)(x) = f(x) \circ g(x)$.

**Algorithm P8.7.47 (apply).** Input: the nodes $u$ and $w$ of the store and a connective $\circ$. Output: the node $\mathrm{apply}(\circ, u, w)$ that computes $f_u \circ f_w$. A table $G$ of pairs, empty at the start, records the results already found.

A1. If $G$ has an entry for $(u, w)$, return it.

A2. If $u$ and $w$ are terminals with values $p$ and $q$, let $r$ be the terminal with the value $p \circ q$, and go to A4.

A3. Let $v = \min(\mathrm{var}(u), \mathrm{var}(w))$. Put $(u_0, u_1) = (\mathrm{lo}(u), \mathrm{hi}(u))$ if $\mathrm{var}(u) = v$ and $(u_0, u_1) = (u, u)$ otherwise, and define $(w_0, w_1)$ in the same way from $w$. Let $r = \mathrm{mk}\bigl(v,\ \mathrm{apply}(\circ, u_0, w_0),\ \mathrm{apply}(\circ, u_1, w_1)\bigr)$.

A4. Enter $r$ in $G$ for the pair $(u, w)$, and return $r$.

Node: none · Lean: not yet stated

The idea is the recursion on the first variable that occurs in either function. The case $\mathrm{var}(u) > v$ needs no edge to follow: then $f_u$ ignores $x_v$, so both of its cofactors in $x_v$ are $f_u$ itself, which is why the pair $(u, u)$ is used.

**Theorem P8.7.48 (correctness and cost of apply).** The call $\mathrm{apply}(\circ, u, w)$ stops and returns the node that computes $f_u \circ f_w$. Let $B(u)$ be the set of the nodes below $u$, including $u$ and the terminals reached, and let $P$ be the number of pairs on which A3 is carried out. Then $P \le |B(u)|\,|B(w)|$, the algorithm makes at most $1 + 2P$ calls, and the node that it returns has at most $|B(u)|\,|B(w)|$ nodes below it.

Node: none · Lean: not yet stated

The correctness is an induction on the sizes of the nodes, and the cost is a count of the pairs that can occur. *Proof.* Call the rank of a node $n + 1 - \mathrm{var}$ as in Section 7.2, and induct on the sum of the ranks of $u$ and $w$. If both are terminals, A2 gives the value $p \circ q$, which is the value of $f_u \circ f_w$. Otherwise A3 applies, and $v$ is the index of the first variable that either function asks about. Since $f_u$ ignores $x_1, \dots, x_{\mathrm{var}(u) - 1}$, for $b \in \{0,1\}$ the cofactor $f_u|_{x_v = b}$ is $f_{u_b}$: it is $f_{\mathrm{lo}(u)}$ or $f_{\mathrm{hi}(u)}$ when $\mathrm{var}(u) = v$, by the recursion that defines $f_u$, and it is $f_u$ when $\mathrm{var}(u) > v$, as $f_u$ then ignores $x_v$. The same holds for $w$. In both recursive calls the sum of the ranks is smaller, since at least one of $u, w$ is replaced by a child, and no rank grows, so by the induction hypothesis they return nodes for $f_{u_b} \circ f_{w_b} = (f_u \circ f_w)|_{x_v = b}$. The function $g = f_u \circ f_w$ ignores $x_1, \dots, x_{v-1}$, so the node $\mathrm{mk}(v, l, h)$, if $l \ne h$, computes $\bar x_v\, g|_{x_v = 0} \vee x_v\, g|_{x_v = 1} = g$ by the Shannon expansion; if $l = h$, then $g|_{x_v = 0} = g|_{x_v = 1}$ and $g$ does not depend on $x_v$, so $g = l$. The memory $G$ returns a stored answer, which is correct since it was computed as above.

Every pair that A3 considers consists of a node of $B(u)$ and a node of $B(w)$, because the recursive calls take children, and $G$ makes A3 run at most once for each pair; so $P \le |B(u)|\,|B(w)|$. Each run of A3 makes two recursive calls and each call is either the first one or a child of a run of A3, so there are at most $1 + 2P$ calls. Finally the nodes below the result are among the nodes made by $\mathrm{mk}$ in these runs, at most one per pair, and so there are at most $|B(u)|\,|B(w)|$ of them. $\square$

The cost is $O(|B(u)|\,|B(w)|)$ steps if the table of M2 and the table $G$ are hash tables. The result is again reduced, since it is made by $\mathrm{mk}$, and so no separate reduction is needed.

**Example P8.7.49 (a hand run).** Take $f = x_1 x_2 \vee \bar x_1 x_3$ and $g = x_2 \oplus x_3$ and compute $f \wedge g$. The nodes of the store are $b = (2, 0, 1)$, $c = (3, 0, 1)$, $e = (3, 1, 0)$, $a = (1, c, b)$ for $f$ and $d = (2, c, e)$ for $g$. Here $B(a) = \{a, b, c, 0, 1\}$ and $B(d) = \{d, c, e, 0, 1\}$, each of size $5$.

| pair | $v$ | calls on | result |
|---|---|---|---|
| $(a, d)$ | 1 | $(c, d)$ and $(b, d)$ | $\mathrm{mk}(1, p, q) = r$ |
| $(c, d)$ | 2 | $(c, c)$ and $(c, e)$ | $\mathrm{mk}(2, c, 0) = p$ |
| $(c, c)$ | 3 | $(0, 0)$ and $(1, 1)$ | $\mathrm{mk}(3, 0, 1) = c$ |
| $(c, e)$ | 3 | $(0, 1)$ and $(1, 0)$ | $\mathrm{mk}(3, 0, 0) = 0$ |
| $(b, d)$ | 2 | $(0, c)$ and $(1, e)$ | $\mathrm{mk}(2, 0, e) = q$ |
| $(0, c)$ | 3 | $(0, 0)$ and $(0, 1)$, both from $G$ | $\mathrm{mk}(3, 0, 0) = 0$ |
| $(1, e)$ | 3 | $(1, 1)$ and $(1, 0)$, both from $G$ | $\mathrm{mk}(3, 1, 0) = e$ |

The pairs of two terminals are $(0,0) \mapsto 0$, $(1,1) \mapsto 1$, $(0,1) \mapsto 0$ and $(1,0) \mapsto 0$. The run visits $11$ different pairs out of the $25$ that the bound allows, runs A3 on $P = 7$ of them, and makes $1 + 2 \cdot 7 = 15$ calls, the bound of the theorem exactly. The result $r = (1, p, q)$ with $p = (2, c, 0)$ and $q = (2, 0, e)$ computes $\bar x_1 \bar x_2 x_3 \vee x_1 x_2 \bar x_3$, which is $f \wedge g$: the inputs where $f$ and $g$ are both true are $001$ and $110$.

**Example P8.7.50 (the result can be larger than both arguments).** Let $f$ be the function "at least $s$ of the variables with odd index are $1$" and $g$ the same for the even indices, on $n = 2m$ variables, with $s = \lceil m/2 \rceil$. Each has a small diagram, since a subfunction depends only on the number of ones seen so far. The sizes computed for $m = 2, \dots, 6$ are:

| $m$ | $s$ | internal nodes of $f$ | of $g$ | of $f \oplus g$ | of $f \wedge g$ |
|---|---|---|---|---|---|
| 2 | 1 | 2 | 2 | 7 | 6 |
| 3 | 2 | 4 | 4 | 18 | 14 |
| 4 | 2 | 6 | 6 | 30 | 26 |
| 5 | 3 | 9 | 9 | 53 | 44 |
| 6 | 3 | 12 | 12 | 77 | 68 |

The result must remember the number of odd ones and the number of even ones, so it needs nodes for many pairs of states, and the result is far larger than the sum of the sizes of the arguments. For $m = 6$ the two diagrams have $14$ nodes each with the terminals, and the product is $196$, against the $79$ nodes of the result.

### Proof

The remaining questions are about one function. The first is whether it has a solution. The store settles it by what the lemma of Section 7.2 gives: an internal node of a reduced diagram computes a function that is not constant.

**Theorem P8.7.51 (finding a solution).** Let $u$ be a node of the store. Then $f_u$ has a solution if and only if $u$ is not the terminal $0$. If $u$ is not the terminal $0$, then starting at $u$ and moving at each internal node to a child that is not the terminal $0$ reaches the terminal $1$ after at most $n$ steps. The edges taken, with the variables left free where the path skips them, give a solution of $f_u$.

Node: none · Lean: not yet stated

The reason is that in a reduced diagram no internal node computes a constant, so a node that is not the terminal $0$ can never lead into a dead end. *Proof.* If $u$ is the terminal $0$, then $f_u = 0$. If $u$ is the terminal $1$, then $f_u = 1$. If $u$ is internal, then $f_u$ depends on $\mathrm{var}(u)$ by the lemma of Section 7.2, so it is not the constant $0$, and has a solution. If both children of an internal node were the terminal $0$, the node would compute $0$; so at least one child is not the terminal $0$, and the walk is never stuck. The index grows at each step, so after at most $n$ steps the walk reaches a terminal, and it is not $0$ because the walk never enters it. For the solution, give to each variable that the walk tests the value of the edge taken and to the others any value: the evaluation of the diagram at this input follows the walk, because every node that it meets is tested by the walk, so it ends at the terminal $1$. $\square$

**Example P8.7.52 (a solution by walking).** On the diagram $r = (1, p, q)$ of the run above, from the root the children are $p$ and $q$, both not $0$; take the $\mathrm{lo}$ edge to $p = (2, c, 0)$ and then the $\mathrm{lo}$ edge to $c = (3, 0, 1)$ and the $\mathrm{hi}$ edge to the terminal $1$. The tests set $x_1 = 0$, $x_2 = 0$, $x_3 = 1$, and indeed $f \wedge g$ is true at $001$. The walk took three steps and no backtracking.

**Example P8.7.53 (no solution).** The function $x_1 \wedge \bar x_1$ built by apply is the terminal $0$, and the test whether the root is the terminal $0$ gives the answer after one comparison, with no search.

The second question is how many solutions a function has.

**Algorithm P8.7.54 (counting).** Input: a node $u$ of the store. Output: the number $s(u)$ of assignments to $x_{\mathrm{var}(u)}, \dots, x_n$ that make $f_u$ true. For the terminals, $s(0) = 0$ and $s(1) = 1$, and for an internal node $u$ with $v = \mathrm{var}(u)$, $l = \mathrm{lo}(u)$, $h = \mathrm{hi}(u)$:
$$s(u) = 2^{\mathrm{var}(l) - v - 1}\, s(l) + 2^{\mathrm{var}(h) - v - 1}\, s(h).$$
The nodes are visited from the terminals up and $s$ is stored for each.

Node: none · Lean: not yet stated

**Theorem P8.7.55 (the number of solutions).** The formula is correct, and $f_u$ has exactly $2^{\mathrm{var}(u) - 1} s(u)$ solutions among all $2^n$ inputs. The computation takes one pass over the nodes below $u$, with at most one addition, two shifts and two table lookups for each.

Node: none · Lean: not yet stated

*Proof.* The terminals have the index $n + 1$ and no variable is left, so $1$ has one assignment, the empty one, and $0$ has none. For an internal node, split the assignments to $x_v, \dots, x_n$ by the value $b$ of $x_v$. For $x_v = 0$ the function is $f_l$, which ignores $x_v, \dots, x_{\mathrm{var}(l) - 1}$, so each assignment of the variables $x_{\mathrm{var}(l)}, \dots, x_n$ that satisfies $f_l$ extends to $2^{\mathrm{var}(l) - v - 1}$ assignments of $x_{v+1}, \dots, x_n$ by choosing the skipped variables freely. That gives the first term, and the second is the same for $x_v = 1$. Finally $f_u$ ignores $x_1, \dots, x_{v-1}$, so each of the $2^{v-1}$ choices of those gives the same count. $\square$

**Example P8.7.56 (the count by the diagram).** The diagram of $f = x_1 x_2 \vee x_3 x_4$ has the nodes $n_4 = (4, 0, 1)$, $n_3 = (3, 0, n_4)$, $n_2 = (2, n_3, 1)$ and $n_1 = (1, n_3, n_2)$. Then
- $s(n_4) = 2^{5-4-1} \cdot 1 = 1$, from the $\mathrm{hi}$ edge to the terminal $1$, and the $\mathrm{lo}$ edge adds $0$;
- $s(n_3) = 0 + 2^{4-3-1} s(n_4) = 1$;
- $s(n_2) = 2^{3-2-1} s(n_3) + 2^{5-2-1} \cdot 1 = 1 + 4 = 5$;
- $s(n_1) = 2^{3-1-1} s(n_3) + 2^{2-1-1} s(n_2) = 2 + 5 = 7$.

The number of solutions is $2^{0} \cdot 7 = 7$. Directly: $f$ is false when $x_1 x_2$ and $x_3 x_4$ are both false, which happens in $3 \cdot 3 = 9$ of the $16$ cases, and $16 - 9 = 7$.

**Example P8.7.57 (skipped variables).** For $f = x_1 \vee x_4$ on four variables the diagram is $n_4 = (4, 0, 1)$ and $n_1 = (1, n_4, 1)$. Here $s(n_4) = 1$, and $s(n_1) = 2^{4-1-1}\cdot 1 + 2^{5-1-1} \cdot 1 = 4 + 8 = 12$, which is $16 - 4$, since $f$ is false exactly when $x_1 = x_4 = 0$ and $x_2, x_3$ are free.

The counts also give the $r$-th solution in the lexicographic order: at a node, take the $\mathrm{lo}$ edge when $r$ is at most the number of solutions below it, and otherwise subtract that number and take the $\mathrm{hi}$ edge, with care for the skipped variables (Exercise 6).

The last two operations cut a variable out.

**Algorithm P8.7.58 (restriction).** Input: a node $u$, an index $i$, and a value $b$. Output: the node of $f_u|_{x_i = b}$. If $\mathrm{var}(u) > i$, return $u$. If $\mathrm{var}(u) = i$, return $\mathrm{lo}(u)$ when $b = 0$ and $\mathrm{hi}(u)$ when $b = 1$. Otherwise return $\mathrm{mk}(\mathrm{var}(u), \rho(\mathrm{lo}(u)), \rho(\mathrm{hi}(u)))$, where $\rho$ is the same recursion; a table keeps the results for the nodes visited.

Node: none · Lean: not yet stated

*Proof of correctness.* If $\mathrm{var}(u) > i$, then $f_u$ ignores $x_i$, so $f_u|_{x_i = b} = f_u$. If $\mathrm{var}(u) = i$, the cofactor in $x_i$ is the function of the child by the recursion that defines $f_u$. Otherwise $\mathrm{var}(u) < i$ and the cofactor of $f_u$ in $x_i$ is, for each value of $x_{\mathrm{var}(u)}$, the cofactor of the corresponding child, and $\mathrm{mk}$ puts the two together with the Shannon expansion, as in the proof for apply. The recursion visits each node below $u$ once, so it takes $O(|B(u)|)$ steps. $\square$

**Corollary P8.7.59 (quantifiers).** For a node $u$ and an index $i$, the functions $\exists x_i\, f_u = f_u|_{x_i = 0} \vee f_u|_{x_i = 1}$ and $\forall x_i\, f_u = f_u|_{x_i = 0} \wedge f_u|_{x_i = 1}$ are computed by two restrictions and one apply, in $O(|B(u)|^2)$ steps.

Node: none · Lean: not yet stated

*Proof.* The correctness is the correctness of the two operations. Each restriction produces a node with at most $|B(u)|$ nodes below it (Exercise 3), and the cost of apply on two diagrams of that size is at most the product by the theorem on apply. $\square$

**Example P8.7.60 (an existential quantifier).** Let $f = x_1 x_2 \vee \bar x_2 x_3$. The cofactors are $f|_{x_2 = 0} = x_3$ and $f|_{x_2 = 1} = x_1$, and $\exists x_2\, f = x_1 \vee x_3$, with the diagram $(1, c, 1)$ where $c = (3, 0, 1)$ is the node for $x_3$. The universal quantifier gives $x_1 \wedge x_3 = (1, 0, c)$.

### Examples

**Example P8.7.61 (a test of implication).** The function $f$ implies $g$ if and only if $f \wedge \bar g$ is the terminal $0$. With $\circ$ the connective $p \wedge \bar q$, one call of apply produces $f \wedge \bar g$ without the construction of $\bar g$, and the answer is read from the root. For $f = x_1 x_2$ and $g = x_2 \vee x_3$ the result is the terminal $0$, since a conjunction of $x_1$ and $x_2$ implies $x_2$.

**Example P8.7.62 (counting with a constraint).** The number of the inputs for which $f = 1$ and $x_i = 1$ is found by restricting $f$ in $x_i = 1$ and counting the result, counted over the other variables. For $f = x_1 x_2 \vee x_3 x_4$ and $i = 1$ the restriction is $x_2 \vee x_3 x_4$. It is false when $x_2 = 0$ and $x_3 x_4 = 0$, which is $3$ of the $8$ inputs of $x_2, x_3, x_4$, so it has $5$ solutions, and $5$ inputs of $f$ have $f = 1$ and $x_1 = 1$.

### Exercises

Exercises 1 and 2 run the algorithms by hand, and Exercise 4 computes quantifiers with restriction and apply. Exercises 3 and 7 prove statements about sizes, and Exercises 5 and 6 read the paths of a diagram with recursions of the same kind as the counting.

1. [10] Run apply for $\vee$ on $f = x_1 x_2$ and $g = x_2 \vee x_3$, with the nodes $(1, 0, b)$ and $(2, c, 1)$, $b = (2, 0, 1)$, $c = (3, 0, 1)$. List the pairs visited and the result.
2. [10] Use the counting algorithm to find the number of solutions of $f = x_1 x_3 \vee x_4$ on four variables from its diagram, and check the answer by counting the false inputs.
3. [M25] Show that restriction does not enlarge a diagram: $f|_{x_i = b}$ has at most as many nodes of each index as $f$.
4. [M20] Compute $\exists x_2\, f$ and $\forall x_2\, f$ for $f = x_1 \oplus x_2$ by restriction and apply, and for $f = (x_1 \vee x_2)(\bar x_1 \vee x_3)$.
5. [M22] Show that the paths from a node $u$ to the terminal $1$ give pairwise disjoint terms whose disjunction is $f_u$, the term of a path being the product of the literals that its edges choose. Give a recursion on the nodes for the number of these paths, and find the terms for $x_1 x_2 \vee x_3 x_4$.
6. [M22] Give an algorithm that finds the $r$-th solution of $f$ in the lexicographic order of the inputs, from the numbers $s(u)$, and run it with $r = 4$ on $x_1 x_2 \vee x_3 x_4$.
7. [M30] Let $f$ depend only on $x_1, \dots, x_m$ and $g$ only on $x_{m+1}, \dots, x_n$, and let neither be the constant $1$. Show that the reduced diagram of $f \vee g$ has $N(f) + N(g)$ internal nodes.

### Lean

Mathlib has Boolean algebras and the type of functions into `Bool` with their pointwise operations, which is the algebra that the connectives of this section use. It has no diagram, no apply and no counting on a diagram. The bound $P \le |B(u)|\,|B(w)|$ of Theorem P8.7.48 rests on the count of a product of finite sets, which Mathlib states as `Finset.card_product`: the pairs met by apply lie in $B(u) \times B(w)$. The correctness of apply is a statement about a recursion with a table, and a Lean version would first state it for a function that has no table, in which the cost is exponential, and then prove that the table changes the cost and not the result.

### Notes and history

The algorithms of this section are those of Bryant's paper of 1986, in which the cost of apply is bounded by the product of the sizes and the node numbers of a store are used to test equality at once; the counting of solutions on the diagram, with the powers of two for the skipped variables, is the standard way to count. TAOCP Section 7.1.4 treats the operations, and its programs for apply and for counting are of the same form.
