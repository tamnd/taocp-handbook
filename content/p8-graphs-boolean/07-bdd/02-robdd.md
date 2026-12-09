---
title: The reduced ordered diagram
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
## The reduced ordered diagram

### Statement

The complete tree of Section 7.1 repeats itself: wherever two prefixes lead to the same subfunction, the tree holds two equal subtrees. A diagram is a tree in which the repetition is written once, so that several edges may end at the same node. Two plain rules remove all the repetition that a given order of the variables allows, and the main result of this section is that they remove exactly that much: what is left depends on the function and on the order and on nothing else. A function then has a canonical picture, and facts about the function become facts about a graph.

The variables are taken in the order $x_1 < x_2 < \dots < x_n$. Section 7.4 treats other orders by renaming the variables.

**Definition P8.7.21 (ordered diagram).** An ordered diagram on $n$ variables is a finite directed acyclic graph with one distinguished node, the root, and with nodes of two kinds. A terminal node carries a value $0$ or $1$, and the diagram has at most one terminal node for each value. An internal node $u$ carries an index $\mathrm{var}(u) \in \{1, \dots, n\}$ and has two outgoing edges, to $\mathrm{lo}(u)$ and to $\mathrm{hi}(u)$, the nodes for the values $0$ and $1$ of $x_{\mathrm{var}(u)}$. Every node can be reached from the root. Setting $\mathrm{var}(t) = n + 1$ for a terminal $t$, the condition of order is $\mathrm{var}(\mathrm{lo}(u)) > \mathrm{var}(u)$ and $\mathrm{var}(\mathrm{hi}(u)) > \mathrm{var}(u)$ for each internal node $u$. Each node $u$ computes the function $f_u$ of $n$ variables defined by $f_t = $ the constant $0$ or $1$ for a terminal $t$, and for an internal node $u$ with $v = \mathrm{var}(u)$ by $f_u(x) = f_{\mathrm{lo}(u)}(x)$ if $x_v = 0$ and $f_u(x) = f_{\mathrm{hi}(u)}(x)$ if $x_v = 1$. The diagram computes $f_{\mathrm{root}}$. Its size is the number of its internal nodes, and the terminals are counted separately.

The recursion terminates because the index grows along each edge. A decision tree of Section 7.1 is an ordered diagram in which each node but the root has one incoming edge, except that a tree has many terminals; the sharing of terminals is the first, small economy of a diagram.

**Example P8.7.22 (the multiplexer).** The function $f = x_1 x_2 \vee \bar x_1 x_3$ has a diagram with the three internal nodes $a, b, c$ and the two terminals. Its edges are listed as triples $(\mathrm{var}, \mathrm{lo}, \mathrm{hi})$:

| node | var | lo | hi | function |
|---|---|---|---|---|
| $a$ (root) | 1 | $c$ | $b$ | $f$ |
| $b$ | 2 | $0$ | $1$ | $x_2$ |
| $c$ | 3 | $0$ | $1$ | $x_3$ |

The size is $3$. At the input $(1, 0, 1)$ the evaluation goes from $a$ along the $1$-edge to $b$, then along the $0$-edge to the terminal $0$, and indeed $f(1, 0, 1) = x_1 x_2 = 0$. The nodes $b$ and $c$ both point to the same two terminals, and a picture would have to cross edges to show it; the table does not.

**Example P8.7.23 (the tree of the same function).** The complete tree $T(f)$ of Section 7.1, with its eight leaves merged into two terminals, is an ordered diagram too, and for $n = 3$ it has $7$ internal nodes, four more than the diagram above. The prefixes $00$ and $01$ lead to equal subtrees $x_3$, the prefix $10$ leads to the constant $0$ and the prefix $11$ to the constant $1$, and the diagram above writes each of these subfunctions once.

A diagram has two kinds of waste, and each one has a rule.


**Definition P8.7.24 (reduced diagram).** An ordered diagram is reduced when

(R1) no internal node has $\mathrm{lo}(u) = \mathrm{hi}(u)$, and

(R2) no two different internal nodes $u, u'$ have the same triple $(\mathrm{var}, \mathrm{lo}, \mathrm{hi})$.

The two rules are also operations on diagrams. The skip operation applies to a node $u$ with $\mathrm{lo}(u) = \mathrm{hi}(u) = w$: every edge into $u$ is redirected to $w$ (the root becomes $w$ if $u$ was the root), and $u$ is deleted. The merge operation applies to two different nodes with the same triple: the edges into the second are redirected to the first, and the second is deleted.

**Example P8.7.25 (the skip).** Let $f = x_2$ on two variables. Its complete tree has the root $x_1$ and two nodes $(2, 0, 1)$, which a merge turns into one. The root now has two equal children, so it asks a question whose answer does not matter, and the skip removes it. What remains is the single node $(2, 0, 1)$.

**Example P8.7.26 (the merge).** In the complete tree of the multiplexer the nodes for the prefixes $00$ and $01$ have the same triple $(3, 0, 1)$. The merge replaces them by one node, and the node for the prefix $0$ then has $\mathrm{lo} = \mathrm{hi}$, which opens a skip.

The second example shows that the two operations make opportunities for each other, which is why the result must not depend on the order of the operations.

**Lemma P8.7.27 (the operations are safe).** A skip or a merge keeps the condition of order and does not change the function of any remaining node, hence not the function that the diagram computes. Each deletes one node and keeps every node reachable from the root. So a sequence of such operations on a diagram with $m$ internal nodes stops after at most $m$ steps, with a reduced diagram that computes the same function.

Node: none · Lean: not yet stated

*Proof.* In a skip, $f_u = f_w$ since both branches of $u$ lead to $w$, so the nodes that pointed to $u$ now compute what they computed before, and the index condition holds because $\mathrm{var}(w) > \mathrm{var}(u) > \mathrm{var}(p)$ for each parent $p$ of $u$. In a merge, two nodes with the same triple compute the same function, by the defining recursion, so redirecting edges changes no function. The deleted node was reached only from the nodes that now point to its replacement, so the children of the deleted node are still reachable, through the replacement in a merge and through $w$ in a skip. Each operation reduces the number of internal nodes by one, and when none applies the diagram satisfies (R1) and (R2). $\square$

The lemma says that a reduced diagram can always be reached. That it is the same diagram on every route is the content of the main theorem, whose proof needs two observations about how a diagram evaluates.

### Proof

Throughout, $f$ is a function of $n$ variables, $f_a$ for $a \in \{0,1\}^k$ is the subfunction of Section 7.1, and $\Sigma_k(f)$ is the set of the subfunctions of level $k$. A node $u$ of a diagram computes a function $f_u$ that ignores $x_1, \dots, x_{\mathrm{var}(u) - 1}$, because every node below $u$ has an index at least $\mathrm{var}(u)$.

The first observation says that every subfunction of the function appears in every diagram of it.

**Lemma P8.7.28 (the walk).** Let a diagram compute $f$, let $0 \le k \le n$, and let $a \in \{0,1\}^k$. Then some node $w$ with $\mathrm{var}(w) > k$ has $f_w = f_a$. The proof does not use that every node is reached from the root.

Node: none · Lean: not yet stated

The idea is to evaluate $f$ on inputs that begin with $a$ and to stop the evaluation as soon as it has used up the first $k$ coordinates. *Proof.* Starting at the root, follow at each node $v$ with $\mathrm{var}(v) \le k$ the edge for $a_{\mathrm{var}(v)}$, and stop at the first node $w$ with $\mathrm{var}(w) > k$; a terminal has index $n+1$, so the walk stops. Let $y \in \{0,1\}^n$ and put $x = (a_1, \dots, a_k, y_{k+1}, \dots, y_n)$. The evaluation of the diagram at $x$ takes the same edges as the walk, because the nodes before $w$ look only at coordinates up to $k$, where $x$ agrees with $a$. So it reaches $w$, and $f(x) = f_w(x)$. Now $f(x) = f_a(y)$ by definition, and $f_w(x) = f_w(y)$ because $f_w$ ignores the first $\mathrm{var}(w) - 1 \ge k$ coordinates and $x$, $y$ differ at most there. Hence $f_a(y) = f_w(y)$. $\square$

**Example P8.7.29 (a walk).** In the diagram of the multiplexer take $k = 1$ and $a = (1)$. The walk goes from the root $a$, which has index $1 \le k$, along the $1$-edge to $b$, which has index $2 > 1$, and stops. So $f_b = x_2$ is $f_{(1)}$, as computed in Section 7.1. For $k = 2$ and $a = (0, 1)$ the walk goes from $a$ along the $0$-edge to $c$, whose index $3$ exceeds $2$, and stops with $f_c = x_3 = f_{(0,1)}$.

**Example P8.7.30 (a walk that makes no step).** For $f = x_2$ the diagram has the single node $r = (2, 0, 1)$. With $k = 1$ and $a = (1)$ the root already has index $2 > 1$, so the walk stops at once and gives $f_r = x_2 = f_{(1)}$. It gives the same node for $a = (0)$, since $f$ ignores $x_1$.

The second observation is that in a reduced diagram no two nodes compute the same function.

**Lemma P8.7.31 (different nodes, different functions).** Let a diagram be reduced. If $u \ne w$ are nodes then $f_u \ne f_w$, and an internal node $u$ computes a function that depends on $x_{\mathrm{var}(u)}$.

Node: none · Lean: not yet stated

The plan is to use the rule (R2) to compare the children of two nodes and the rule (R1) to make the variable of a node essential, and to do so by induction from the bottom. *Proof.* Let the rank of a node be $n + 1 - \mathrm{var}(u)$, so that terminals have rank $0$ and the children of a node have smaller rank. The claim, for nodes of rank at most $r$, is proved by induction on $r$. For $r = 0$ the nodes are the terminals, and there are at most two with the different constants $0$ and $1$.

Let $r \ge 1$ and let the claim hold for smaller ranks. First let $u$ be internal of rank $r$ and $v = \mathrm{var}(u)$. Its children have smaller rank and are different by (R1), so $f_{\mathrm{lo}(u)} \ne f_{\mathrm{hi}(u)}$. These functions ignore $x_v$, so they are the two cofactors $f_u|_{x_v = 0}$ and $f_u|_{x_v = 1}$, and $f_u$ depends on $x_v$. Next let $u \ne w$ be nodes of rank at most $r$, with indices $p = \mathrm{var}(u) \le q = \mathrm{var}(w)$ and $u$ internal (if both are terminals, the case $r = 0$ applies). If $p < q$, then $f_u$ depends on $x_p$ by the first part, while $f_w$ ignores $x_p$, because $p < q$; so $f_u \ne f_w$. If $p = q$ and $f_u = f_w$, then the cofactors in $x_p$ agree, so $f_{\mathrm{lo}(u)} = f_{\mathrm{lo}(w)}$ and $f_{\mathrm{hi}(u)} = f_{\mathrm{hi}(w)}$, and by the claim for smaller ranks $\mathrm{lo}(u) = \mathrm{lo}(w)$ and $\mathrm{hi}(u) = \mathrm{hi}(w)$. By (R2) the nodes $u$ and $w$ have different triples, a contradiction. $\square$

**Example P8.7.32 (what the lemma excludes).** Without (R2) two nodes can compute one function: in the complete tree of $x_1 \oplus x_2$ the two nodes for the prefixes $0$ and $1$ compute $x_2$ and $\bar x_2$, which differ, but the diagram that has two nodes $(2, 0, 1)$ computes $x_2$ twice. Without (R1) a node need not depend on its variable: the node $(2, t, t)$ computes the constant that $t$ computes.

**Example P8.7.33 (a count in a reduced diagram).** In a reduced diagram of a function of $n$ variables no function is computed twice, so the number of its nodes is at most the number of functions that its nodes can compute. For the nodes of index $n$ these are the functions of $x_n$ alone that depend on $x_n$, that is $x_n$ and $\bar x_n$, so there are at most $2$ nodes of index $n$.

The numbers of nodes by index are given by the subfunctions that depend on the next variable. For $1 \le k \le n$ let
$$\nu_k(f) = \bigl|\{ g \in \Sigma_{k-1}(f) : g \text{ depends on } x_k \}\bigr|,$$
the number of different subfunctions at level $k - 1$ that still ask about $x_k$.


**Theorem P8.7.34 (canonical form).** Let $f$ be a function of $n$ variables.

(a) There is a reduced ordered diagram that computes $f$.

(b) Any two reduced ordered diagrams that compute $f$ are isomorphic: there is a bijection between their nodes that keeps the root, the terminals, the indices, and the $\mathrm{lo}$ and $\mathrm{hi}$ edges.

(c) The reduced diagram has exactly $\nu_k(f)$ internal nodes with index $k$ for each $k$, and one terminal if $f$ is constant and two otherwise.

(d) Every ordered diagram that computes $f$ has at least $\nu_k(f)$ internal nodes of index $k$ for each $k$, and at least as many terminals as the reduced diagram. So the reduced diagram is the smallest.

Node: none · Lean: not yet stated

The proof builds the diagram from the function, shows by the two lemmas that it is reduced, and then shows that any reduced diagram is forced to be this one. *Proof.* The diagram is built from the subfunctions. For a function $h \in \Sigma_k(f)$ define the node $t(h)$ as follows. If $h$ is constant, $t(h)$ is the terminal with that value. Otherwise let $j$ be the least index on which $h$ depends. Since $h = f_{a}$ for some $a$ of length $k$ and $h$ ignores $x_{k+1}, \dots, x_{j-1}$, the equality $h = f_{ac}$ holds for every $c \in \{0,1\}^{j-1-k}$, because $f_{ac}(x)$ is $h$ with the coordinates $k+1, \dots, j-1$ replaced by $c$, and $h$ ignores them. So $h \in \Sigma_{j-1}(f)$ and $h$ depends on $x_j$, and $t(h)$ is the internal node $(j, h)$. The nodes of the diagram $D(f)$ are the terminals $t(h)$ and the internal nodes $(k, g)$ with $g \in \Sigma_{k-1}(f)$ depending on $x_k$, for $1 \le k \le n$, and the edges are $\mathrm{lo}(k, g) = t(g|_{x_k = 0})$ and $\mathrm{hi}(k, g) = t(g|_{x_k = 1})$. These cofactors lie in $\Sigma_k(f)$, since $g = f_a$ gives $g|_{x_k = b} = f_{ab}$. The root is $t(f)$ with $f \in \Sigma_0(f)$.

Next, the diagram computes what it should. The claim is that the node $t(h)$ computes $h$, and the node $(k, g)$ computes $g$. Both are proved by induction from the nodes of large index: the terminals are clear, and for $(k, g)$ with $x_k = b$ the recursion gives $f_{(k,g)}(x) = f_{t(g|_{x_k = b})}(x) = g|_{x_k = b}(x) = g(x)$ by the induction hypothesis and because $g|_{x_k = b}(x) = g(x)$ when $x_k = b$. The indices grow along each edge, since a function $g|_{x_k = b}$ ignores $x_1, \dots, x_k$.

It is reduced: the nodes $\mathrm{lo}(k, g)$ and $\mathrm{hi}(k, g)$ compute the cofactors of $g$ in $x_k$, which differ because $g$ depends on $x_k$; so they are different, which is (R1). Two nodes with equal triples compute the same function, by the recursion, and a node $(k, g)$ computes $g$; so equal triples mean equal $g$ and equal $k$, which is the same node: that is (R2).

Every node is reached. By the walk lemma, applied to $D(f)$ with the prefix $a$ for which $g = f_a$ with $|a| = k - 1$, there is a node $w$ with $\mathrm{var}(w) \ge k$ computing $g$, and $w$ is reached from the root, since the walk starts there. Because $g$ depends on $x_k$ and $f_w$ ignores $x_1, \dots, x_{\mathrm{var}(w) - 1}$, it follows that $\mathrm{var}(w) \le k$, so $w$ has index $k$ and computes $g$, and so $w = (k, g)$. For a value $c$ that $f$ takes, the walk with $k = n$ and an input $a$ with $f(a) = c$ ends in a terminal of value $c$. Hence all nodes of $D(f)$ are reached, and it is a diagram. The terminals of $D(f)$ are those for the values that $f$ takes, and no others.

This proves (a), and the count of nodes in (c) for $D(f)$.

For the uniqueness, let $D$ be any reduced diagram that computes $f$. Every node $u$ with $\mathrm{var}(u) = k$ computes a function of $\Sigma_{k-1}(f)$: reach $u$ from the root, let $a$ be a prefix of length $k-1$ that agrees with the edges of the path (all nodes before $u$ have indices less than $k$), and for $y \in \{0,1\}^n$ the input $x = (a, y_k, \dots, y_n)$ follows the path to $u$ and continues as $f_u$, so $f_a(y) = f(x) = f_u(x) = f_u(y)$. Terminals compute constants. Conversely, by the walk lemma and the argument that closed the previous paragraph, each $g \in \Sigma_{k-1}(f)$ that depends on $x_k$ is computed by a node of index $k$. By the lemma on different functions, two nodes compute the same function only if they are equal. So the map $u \mapsto f_u$ is a bijection from the internal nodes of index $k$ onto the set counted by $\nu_k(f)$, which proves (c) for $D$, and it identifies $D$ with the nodes of $D(f)$. It keeps the edges: the function of $\mathrm{lo}(u)$ is the cofactor $f_u|_{x_k = 0}$, and a node that computes a given function $h$ is $t(h)$, since its index is the least index of dependence of $h$, by the lemma on different functions and the fact that $f_w$ ignores the smaller indices. This proves (b).

For the minimality, let $D'$ be any diagram that computes $f$, reduced or not. By the walk lemma, with $a$ of length $k-1$, each $g \in \Sigma_{k-1}(f)$ that depends on $x_k$ is computed by a node $w$ with $\mathrm{var}(w) \ge k$, and as before $\mathrm{var}(w) = k$. Different functions need different nodes, so $D'$ has at least $\nu_k(f)$ nodes of index $k$. If $f$ takes both values, then the evaluations at two inputs with different values end in two different terminals; if $f$ is constant, one terminal is reached. This is (d). $\square$

**Corollary P8.7.35 (the size of the reduced diagram).** The reduced diagram of $f$ has
$$N(f) = \nu_1(f) + \dots + \nu_n(f)$$
internal nodes, and $\nu_k(f) \le \min\bigl(2^{k-1},\ 2^{2^{n-k+1}} - 2^{2^{n-k}}\bigr)$.

Node: none · Lean: not yet stated

*Proof.* The first part is (c). For the bound, $\Sigma_{k-1}(f)$ has at most $2^{k-1}$ elements, one for each prefix. It consists of functions of $x_k, \dots, x_n$ alone, of which there are $2^{2^{n-k+1}}$, and the ones that do not depend on $x_k$ are the functions of $x_{k+1}, \dots, x_n$, of which there are $2^{2^{n-k}}$. $\square$

**Example P8.7.36 (the bound for small $n$).** For $n = 3$ the bound is $1, 2, 2$ for $k = 1, 2, 3$, and for $n = 4$ it is $1, 2, 4, 2$. The sums are $5$ and $9$, and both are reached. The parity $x_1 \oplus x_2 \oplus x_3$ has $\nu = (1, 2, 2)$ (Example P8.7.42), and the function of Example P8.7.19 has $\nu = (1, 2, 4, 2)$: its four quarters $0011$, $1100$, $0001$, $0110$ all depend on $x_3$, and among its pairs only $01$ and $10$ depend on $x_4$. For $n = 5$ the bound is $1, 2, 4, 8, 2$ with the sum $17$, and for $n = 6$ it is $1, 2, 4, 8, 12, 2$ with the sum $29$. The first levels double because they are limited by the number of prefixes, and the last levels are limited by the number of functions of the few variables that are left.

**Corollary P8.7.37 (comparing functions).** Two functions $f$ and $g$ are equal if and only if their reduced diagrams are isomorphic. The function $f$ is satisfiable if and only if its reduced diagram is not the single terminal $0$, and it is a tautology if and only if it is the single terminal $1$.

Node: none · Lean: not yet stated

*Proof.* The first claim is the theorem (b), together with the fact that isomorphic diagrams compute the same function. The function $0$ has the diagram that consists of the terminal $0$ alone, and by (b) this is the only reduced diagram of it; a function other than $0$ has a different diagram, and likewise for $1$. $\square$

The reduction of a given diagram can be done in one sweep from the bottom, because the rules look at the children of a node only.

**Algorithm P8.7.38 (reduction).** Input: an ordered diagram with the nodes listed so that the children of a node come before it (a sorting by decreasing index does this). Output: a reduced diagram that computes the same function.

R1. For each terminal let $\mathrm{id}$ be its value, $0$ or $1$. Make an empty table $H$ of triples. Let $c = 2$ be the next identifier.

R2. For each internal node $u$ in the order of the list, with children $l = \mathrm{lo}(u)$ and $h = \mathrm{hi}(u)$: if $\mathrm{id}(l) = \mathrm{id}(h)$, put $\mathrm{id}(u) = \mathrm{id}(l)$. Otherwise look up $(\mathrm{var}(u), \mathrm{id}(l), \mathrm{id}(h))$ in $H$. If it is there, put $\mathrm{id}(u)$ equal to the stored identifier. If not, put $\mathrm{id}(u) = c$, store it in $H$, and increase $c$.

R3. The nodes of the output are the stored identifiers of $H$ and the terminals that occur; the root is $\mathrm{id}$ of the root; the edges of the node $(v, i, j) \in H$ go to the nodes $i$ and $j$.

Node: none · Lean: not yet stated

The idea is that $\mathrm{id}(u)$ names the node into which $u$ is turned by skips and merges, so that the pass is a sequence of the safe operations carried out from the bottom. The proof of correctness follows the list. Process the nodes in the order of the list. When $u$ is reached, its children have already received their final identifiers. If these are equal, $u$ is skipped, which is the skip operation. If the triple was stored for an earlier node, $u$ is merged with that node. Otherwise $u$ stays, with the new identifier. By the lemma on the safe operations the result is a diagram that computes the same function. It has (R1), because a triple is stored only when its two identifiers differ, and (R2), because the table stores each triple once. So it is reduced, and by the theorem it is the reduced diagram of the function. The algorithm makes one pass, so it stops. $\square$

With a hash table for $H$ the pass takes a number of steps proportional to the number of nodes of the input, and sorting the triples instead of hashing them gives a bound that does not depend on the hash function.

**Example P8.7.39 (a run).** Reduce the complete tree of the majority function $\mathrm{maj}(x_1, x_2, x_3) = x_1 x_2 \vee x_1 x_3 \vee x_2 x_3$, whose leaves from the left are $0, 0, 0, 1, 0, 1, 1, 1$. Process the level of $x_3$ first. Its four nodes have the leaf pairs $(0,0)$, $(0,1)$, $(0,1)$, $(1,1)$.

| node (prefix) | children ids | action | id |
|---|---|---|---|
| $00$ | $0, 0$ | skip | $0$ |
| $01$ | $0, 1$ | new $(3, 0, 1)$ | $2$ |
| $10$ | $0, 1$ | found in $H$ | $2$ |
| $11$ | $1, 1$ | skip | $1$ |
| $0$ | $0, 2$ | new $(2, 0, 2)$ | $3$ |
| $1$ | $2, 1$ | new $(2, 2, 1)$ | $4$ |
| root | $3, 4$ | new $(1, 3, 4)$ | $5$ |

The output has the four internal nodes $2, 3, 4, 5$ and the two terminals, against the $7$ internal nodes of the tree: the sizes by index are $\nu_1, \nu_2, \nu_3 = 1, 2, 1$.

The run shows what the theorem predicts: the level of $x_3$ has two subfunctions that depend on $x_3$, which are both $x_3$, so $\nu_3 = 1$.

### Examples

**Example P8.7.40 (the number of nodes of all small functions).** The size $N(f)$ can be found for every function of $n$ variables by listing all $2^{2^n}$ truth tables and counting the subfunctions by the formula of the theorem. For $n = 2, 3, 4$ the number of functions with $N(f) = s$ is as follows.

| $s$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | all functions |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $n = 2$ | 2 | 4 | 8 | 2 | | | | | | | 16 |
| $n = 3$ | 2 | 6 | 24 | 62 | 88 | 74 | | | | | 256 |
| $n = 4$ | 2 | 8 | 48 | 236 | 960 | 3248 | 8928 | 17666 | 23280 | 11160 | 65536 |

The maxima are $3, 5, 9$, equal to the bound of the corollary, and the number of functions with $N = 0$ is $2$, the two constants. The number with $N = 1$ is $2n$, the literals $x_i$ and $\bar x_i$. For $n = 2$ the two functions of size $3$ are $x_1 \oplus x_2$ and its negation, with $\nu = (1, 2)$. The mean size is about $3.76$ for $n = 3$ and $7.40$ for $n = 4$, so a function of four variables taken at random has a diagram with about eight of the at most nine internal nodes.

**Example P8.7.41 (both rules are needed).** For $f = x_3$ on three variables the complete tree, with equal leaves merged, has $7$ internal nodes. Merging equal nodes alone gives one node $c = (3, 0, 1)$, one node $b = (2, c, c)$ and one node $(1, b, b)$: three nodes, of which the upper two have equal children. Only the skip removes them, and the reduced diagram is the single node $(3, 0, 1)$ with $N = 1$. Skipping alone fails as well, since it does not unite the four equal nodes of index $3$. The rules must be used together, as the algorithm does.

**Example P8.7.42 (a function with several essential variables).** The function $x_1 \oplus x_2 \oplus x_3$ has the subfunctions $\Sigma_1 = \{x_2 \oplus x_3, \overline{x_2 \oplus x_3}\}$ and $\Sigma_2 = \{x_3, \bar x_3\}$ and all of them depend on the next variable, so $\nu = (1, 2, 2)$, $N = 5$. For $n$ variables $\nu = (1, 2, \dots, 2)$ and $N = 2n - 1$, so parity has a diagram that grows linearly, although its complete tree is as large as the table.

### Exercises

Exercises 1 and 2 run the reduction by hand and are the place to start. Exercises 3 and 5 prove small facts about the sizes, and Exercise 4 ties the levels of the diagram to the essential variables. Exercise 6 shows what the uniqueness of the reduced diagram says about the routes that lead to it. Exercise 7 counts the functions of three variables whose diagram is as large as possible.

1. [10] Reduce by hand the complete tree of the function with the leaves $1, 0, 1, 1, 0, 0, 1, 1$. List the triples of the reduced diagram and give $\nu_1, \nu_2, \nu_3$.
2. [M20] Show that the reduced diagram of $x_1 \wedge \dots \wedge x_n$ has $n$ internal nodes, that of $x_1 \vee \dots \vee x_n$ has $n$, and that of $x_1 \oplus \dots \oplus x_n$ has $2n - 1$.
3. [M22] Show that exactly $2n$ functions of $n$ variables have $N(f) = 1$.
4. [M20] Show that $f$ depends on $x_k$ if and only if $\nu_k(f) \ge 1$. Conclude that the reduced diagram has at least as many internal nodes as $f$ has essential variables.
5. [M22] Show that the reduced diagram of $\bar f$ is obtained from that of $f$ by exchanging the two terminals, and that the reduced diagram of $f(x_1, \dots, \bar x_i, \dots, x_n)$ is obtained by exchanging $\mathrm{lo}$ and $\mathrm{hi}$ in the nodes of index $i$. So the sizes of $f$, $\bar f$ and the function with a negated variable agree.
6. [M20] Show that every sequence of skips and merges that turns an ordered diagram with $m$ internal nodes into a reduced diagram has exactly $m - N(f)$ steps, whatever the order of the operations. Show with the complete tree of $f = x_3$ on three variables that the number of skips among these steps is not fixed.
7. [M25] Show that exactly $74$ functions of three variables have $N(f) = 5$, the largest size for $n = 3$.

### Lean

Mathlib has no ordered diagram and no reduced form. The cardinality of the set of functions $\{0,1\}^n \to \{0,1\}$, which the bound of the corollary uses, is `Fintype.card_fun`. The theorem of the canonical form is not stated in the project; it would need the diagram as a finite structure with a well-founded order of the nodes, and the walk lemma is the part that does not depend on the representation.

### Notes and history

The reduced ordered diagram as a canonical form was made the basis of a method by Bryant in 1986, in the paper "Graph-based algorithms for Boolean function manipulation", which also gave the algorithms of the next section. Diagrams of this kind appear earlier in the work of Lee in 1959 and of Akers in 1978, without the canonical form. TAOCP Section 7.1.4 develops the same objects. The formula of the corollary, which counts the nodes of each index by the subfunctions, is the form in which the results on the order of the variables are proved in Section 7.4.
