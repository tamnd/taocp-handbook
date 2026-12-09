---
title: Circuits and formulas
follows: "7.1.2"
sources: [CrHa11, Knu11]
requires: [P1, P2, P8.1, P8.2, P8.3, P8.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Circuits and formulas

### Statement

A chain may use a value many times, and a formula may not. Unfolding a chain of $r$ steps into a formula gives at most the Fibonacci number $F_{r+2}$ of leaves, and conversely a formula with $L$ leaves can be rebuilt with depth at most $2\lceil \log_{3/2} L \rceil + 1$. A chain also becomes a set of clauses with one new variable for each step, whose solutions correspond one to one to the points of the cube.

A chain is a directed graph. Its vertices are the nodes $x_1, \dots, x_{n+r}$, and each step $x_i = x_j \circ x_k$ contributes two arcs, from $x_j$ to $x_i$ and from $x_k$ to $x_i$. Every arc goes from a smaller index to a larger one, so there is no directed cycle, and each step has in-degree $2$.

**Definition P8.8.68 (circuit).** A *circuit* is a Boolean chain together with a list of *output* nodes. Its *size* is the number $r$ of steps, the *fan-out* of a node is the number of steps that have the node as an argument, and its *depth* is the largest depth of an output. A circuit with one output is a chain whose last step is the output, after dropping the steps that nothing uses.

Node: none · Lean: not yet stated

**Example P8.8.69 (a circuit with two outputs).** The full adder of Section 8.3 is a circuit with $3$ inputs, $5$ steps and the two outputs $s$ and $c$. With the steps $u = x \oplus y$, $s = u \oplus z$, $a = u \wedge z$, $b = x \wedge y$, $c = a \vee b$, the nodes $x, y, z, u$ have fan-out $2$, the nodes $a, b$ have fan-out $1$, and the outputs $s, c$ have fan-out $0$.

**Example P8.8.70 (the digraph of a chain).** The chain $x_4 = x_1 \wedge x_2$, $x_5 = x_4 \vee x_3$ has the arcs $1 \to 4$, $2 \to 4$, $4 \to 5$, $3 \to 5$. The depth of $x_5$ is the number of arcs of the longest directed path that ends there, which is $2$.

**Definition P8.8.71 (formula).** A *formula* is a circuit with one output in which every step except the output has fan-out exactly $1$. The inputs may have any fan-out, and each use of an input is a *leaf* of the formula. The *formula size* $L(f)$ of a function $f$ is the least number of leaves of a formula that computes $f$.

Node: none · Lean: not yet stated

A formula with $r$ steps has $2r$ argument slots, of which $r - 1$ hold steps and the others hold inputs, so it has exactly $r + 1$ leaves. A variable has $L = 1$. The name comes from the picture: the unused steps put aside, the graph of a formula is a tree with the output at the root, and the expression that it denotes writes every leaf separately.

**Example P8.8.72 (a formula).** The chain $x_4 = x_1 \wedge x_2$, $x_5 = x_1 \wedge x_3$, $x_6 = x_4 \vee x_5$ has the fan-outs $1$ for $x_4$ and $x_5$, and $2$ for the input $x_1$. It is a formula with $3$ steps and $4$ leaves, namely the expression $(x_1 \wedge x_2) \vee (x_1 \wedge x_3)$.

**Example P8.8.73 (not a formula).** In the chain $x_4 = x_1 \oplus x_2$, $x_5 = x_4 \wedge x_3$, $x_6 = x_4 \vee x_5$ the step $x_4$ has fan-out $2$. Replacing the second use of $x_4$ by a copy of its definition gives a formula with the $5$ leaves $x_1, x_2, x_3, x_1, x_2$.

The last example shows the operation that relates the two notions. To *unfold* a node, replace each use of a step node by a copy of that step, starting from the output and going down, until every argument is an input. The result is a formula, and it computes the same function.

**Theorem P8.8.74 (unfolding).** Let a chain compute the node $x_i$, and let $\ell(i)$ be the number of leaves of its unfolding, so that $\ell(i) = 1$ for an input and $\ell(i) = \ell(j) + \ell(k)$ for $x_i = x_j \circ x_k$. Then $\ell(i)$ is the number of directed paths that end at $x_i$ and start at an input, and
$$\ell(i) \le 2^{\delta(x_i)}, \qquad \ell(n + s) \le F_{s+2} \quad (s \ge 1),$$
where $F_1 = F_2 = 1$ and $F_{m+1} = F_m + F_{m-1}$ are the Fibonacci numbers. Hence $L(f) \le \min\bigl(2^{D(f)}, F_{C(f)+2}\bigr)$ and $C(f) \le L(f) - 1$.

Node: none · Lean: not yet stated

The two bounds on $\ell$ use two different facts about a step: its depth is one more than the larger depth of its arguments, and its two arguments are different nodes.

*Proof.* The unfolding has the leaf count of the recursion given, and the count of paths satisfies the same recursion and the same start, so they agree. For the depth, $\ell(i) \le 2^{\delta(x_i)}$ by induction: an input has $\ell = 1 = 2^0$, and $\ell(i) = \ell(j) + \ell(k) \le 2 \cdot 2^{\max(\delta(x_j), \delta(x_k))} = 2^{\delta(x_i)}$.

For the Fibonacci bound call the step $x_{n+s}$ the node of rank $s$ and an input a node of rank $0$, and prove $\ell \le F_{s+2}$ for rank $s$, which is $\ell \le 1 = F_2$ at rank $0$. Let $x_{n+s} = x_j \circ x_k$ with $s \ge 1$. The node $x_{n+s}$ is a step, and its arguments come before it. If both arguments are inputs, then $\ell = 2 \le F_{s+2}$ since $s \ge 1$. If one is an input and the other has rank $t \le s - 1$, then $\ell \le 1 + F_{t+2} \le 1 + F_{s+1} \le F_{s+2}$, as $F_s \ge 1$. If both are steps, of different indices, then their ranks $t < t'$ are different integers at most $s - 1$, so $\ell \le F_{t+2} + F_{t'+2} \le F_{s} + F_{s+1} = F_{s+2}$. The chain for $f$ with $C(f)$ steps and the unfolding of its last node give a formula, so $L(f) \le \ell \le F_{C(f)+2}$, and with a chain of depth $D(f)$ one gets $L(f) \le 2^{D(f)}$. Finally a formula with $L(f)$ leaves has $L(f) - 1$ steps, so $C(f) \le L(f) - 1$. $\square$

**Example P8.8.75 (unfolding the shared chain).** The chain $x_4 = x_1 \oplus x_2$, $x_5 = x_4 \wedge x_3$, $x_6 = x_4 \vee x_5$ has $\ell = 2, 3, 5$ for $x_4, x_5, x_6$, which are $F_3, F_4, F_5$, and its depths are $1, 2, 3$, with the bounds $2, 4, 8$.

**Example P8.8.76 (the bound is attained).** Let $n \ge 2$ and $x_{n+1} = x_1 \wedge x_2$, and $x_{n+s} = x_{n+s-1} \vee x_{n+s-2}$ for $s \ge 2$, where $x_n$ is an input. Then $\ell(n + s) = F_{s+2}$ for all $s$: for $s = 2$ the sum is $\ell(n+1) + \ell(n) = 2 + 1 = 3 = F_4$, and the recursion is the one of the Fibonacci numbers. For $s = 10$ the chain has $10$ steps and its unfolding $144$ leaves.

The theorem turns a chain into a formula at a price that is at most exponential in the number of steps. For functions of three variables there is no price: $L(f) = C(f) + 1$ for each of the $256$ functions, so the largest value is $L = 5$, for the $24$ functions of cost $4$. The inequality $L(f) \ge C(f) + 1$ is part of the theorem. For the converse, take a shortest chain for $f$, so that every step is an ancestor of the last one. If $C(f) \le 2$ the chain is a formula. If $C(f) = 3$, the only arrangement in which a step has fan-out $2$ is $x_5 = x_4 \circ x_c$ and $x_6 = x_4 \circ' x_5$ with an input $x_c$, and then $x_6$ is a function of $x_4$ and $x_c$ alone, which one step $x_4 \circ'' x_c$ computes, against the choice of a shortest chain; so the chain is a formula with $4$ leaves. If $C(f) = 4$, then by Example P8.8.21 the function comes from the majority or from "exactly one is $1$" by complementing some inputs or the output. A formula absorbs these complements into the operations at the leaves and at the root, and the two functions have the formulas $(x_1 \wedge x_2) \vee (x_3 \wedge (x_1 \vee x_2))$ and $((x_1 \oplus x_2) \oplus x_3) \wedge \overline{(x_1 \wedge x_2)}$ with $5$ leaves. A reader can also compute all formula sizes directly: the functions of formula size $m \ge 2$ are the $g \circ h$ with $L(g) = a$, $L(h) = m - a$ and one of the $16$ operations, except that $g$ and $h$ may not be the same variable, and the values $L = 1, 2, 3, 4, 5$ occur for $3, 35, 114, 80, 24$ functions, the numbers of Proposition P8.8.20 for $C = 0, \dots, 4$.

Conversely, a formula can be made shallow.

**Theorem P8.8.77 (balancing).** Let $f$ be a function that has a formula with $L \ge 2$ leaves. Then
$$\lceil \log_2 L(f) \rceil \le D(f) \le 2 \lceil \log_{3/2} L(f) \rceil + 1.$$

Node: none · Lean: not yet stated

The lower bound is the theorem on unfolding. For the upper bound the proof cuts the tree at a node that carries between a third and two thirds of the leaves, and uses a multiplexer to put the pieces together again, which costs a depth of $2$ for a reduction of the leaf count by a factor $2/3$.

*Proof.* The lower bound comes from $L(f) \le 2^{D(f)}$. For the upper bound allow, in this proof, trees whose leaves are variables or constants $0$ and $1$ and whose inner nodes are binary operations. The *weight* of a tree is its number of variable leaves, and constants have weight $0$. Say that a function is *computed at depth $d$* if some such tree of depth $d$ computes it. Write $d(L)$ for the greatest least depth, over all trees of weight at most $L$, of an equivalent tree.

*The cut.* Let $T$ have weight $L \ge 2$. Start at the root and, as long as the current node has weight more than $2L/3$, move to the child of larger weight. A leaf has weight at most $1 \le 2L/3$, so the walk stops at a node $v$ with weight at most $2L/3$, and $v$ is not the root, whose weight is $L > 2L/3$. Its parent $u$ has weight more than $2L/3$ and $v$ is the child of larger weight, so the weight of $v$ is more than $L/3$. Let $g$ be the function of the subtree at $v$, and let $T_b$ be $T$ with the subtree at $v$ replaced by the constant $b$. Then $T_0, T_1$ have weight at most $L - \mathrm{wt}(v) < 2L/3$ and the function of $T$ is
$$f = (g \wedge f_1) \vee (\bar g \wedge f_0),$$
where $f_b$ is the function of $T_b$, since $f$ equals $f_b$ at the points where $g = b$.

*The recursion.* The tree $(g \wedge f_1) \vee (\bar g \wedge f_0)$ with the three functions replaced by equivalent trees of smaller depth has depth two more than the largest of them, and the complement of $g$ is absorbed in the operation of the second conjunction. The subtrees have weight at most $\lfloor 2L/3 \rfloor$, so $d(L) \le 2 + d(\lfloor 2L/3 \rfloor)$ for $L \ge 2$. A tree of weight at most $1$ computes a constant, a variable or the complement of a variable, and has an equivalent tree of depth at most $1$, so $d(1) \le 1$. After $k = \lceil \log_{3/2} L \rceil$ rounds the weight is at most $\lfloor (2/3)^k L \rfloor \le 1$, so $d(L) \le 2k + 1$.

*Removing the constants.* A *reduction* of a tree $A$ is a pair $(A', \varepsilon)$ with $\varepsilon \in \{0, 1\}$, where $A'$ is a single constant or a tree with no constant leaf, the function of $A$ is that of $A'$ complemented if $\varepsilon = 1$, and $A'$ is no deeper than $A$. A leaf reduces to itself with $\varepsilon = 0$. Let $A = B \circ C$ and let $B, C$ have the reductions $(B', \beta)$ and $(C', \gamma)$. Then $A$ computes $B' \circ' C'$ with $\circ'(p, q) = \circ(p \oplus \beta, q \oplus \gamma)$. If $B'$ or $C'$ is a constant, this is a function of at most one of the two trees, hence a constant, or one of the trees, or its complement, and this gives a reduction of $A$. If $B'$ and $C'$ are the same variable leaf $x$, the function is $0$, $1$, $x$ or $\bar x$ and again this gives a reduction. In every other case $(B' \circ' C', 0)$ is a reduction. At the root, a bit $\varepsilon = 1$ over a tree whose root is an operation is removed by complementing that operation. What is left is a constant, a variable, a complemented variable, or a tree without constants in which no step has two equal leaves as arguments, which is a formula in the sense of the definition with no greater depth. A constant or a complemented variable is computed by a chain of depth $1$.

Now let $f$ have a formula with $L = L(f) \ge 2$ leaves. It is a tree of weight $L$ without constants, so it has an equivalent tree of depth at most $2\lceil \log_{3/2} L \rceil + 1$, and the removal of the constants gives a chain of depth at most the larger of this number and $1$. Since $L \ge 2$ it is at least $5$. $\square$

**Example P8.8.78 (a long chain of conjunctions).** The formula $x_1 \wedge (x_2 \wedge (\dots \wedge x_L))$ has depth $L - 1$. Apply the cut and the recursion of the proof to it, and take a subtree of weight at most $1$, which here computes a variable or a constant, as a tree of depth $0$. For $L = 32$ the result is an equivalent tree of depth $14$, against the bound $2\lceil \log_{3/2} 32 \rceil + 1 = 19$, and for $L = 100$ it has depth $20$, against the original $99$ and the bound $25$. The construction does not look at the operations, and for this function the balanced tree of conjunctions does better, with the depth $\lceil \log_2 L \rceil$, that is $5$ and $7$, which is the least possible by the lower bound of the theorem.

**Example P8.8.79 (the constant).** The bound $2\lceil \log_{3/2} L \rceil + 1$ is about $3.42 \log_2 L$ plus a constant, since $2/\log_2(3/2) \approx 3.42$, against the lower bound $\log_2 L$. So depth and the logarithm of the formula size differ by a constant factor.

A circuit is also the natural input for a satisfiability program, which expects a set of clauses. A *clause* is a disjunction of literals, as in Definition P8.6.25, and an assignment satisfies it if it makes one of them true.

**Definition P8.8.80 (the clauses of a chain).** Let a chain have the variables $v_1, \dots, v_{n+r}$, one for each node. A step $x_i = x_j \circ x_k$ contributes the four clauses
$$(\,v_j \ne a\,) \vee (\,v_k \ne b\,) \vee (\,v_i = a \circ b\,), \qquad a, b \in \{0, 1\},$$
which are clauses of three literals: for example, if $0 \circ 1 = 1$ the clause for $(a, b) = (0, 1)$ is $v_j \vee \bar v_k \vee v_i$. The clause set $T$ of the chain is the union of these, with $4r$ clauses.

Node: none · Lean: not yet stated

**Example P8.8.81 (a conjunction).** For $v_i = v_j \wedge v_k$ the four clauses are $v_j \vee v_k \vee \bar v_i$, $v_j \vee \bar v_k \vee \bar v_i$, $\bar v_j \vee v_k \vee \bar v_i$ and $\bar v_j \vee \bar v_k \vee v_i$.

**Example P8.8.82 (an exclusive or).** For $v_i = v_j \oplus v_k$ the clauses are $v_j \vee v_k \vee \bar v_i$, $v_j \vee \bar v_k \vee v_i$, $\bar v_j \vee v_k \vee v_i$ and $\bar v_j \vee \bar v_k \vee \bar v_i$.

**Theorem P8.8.83 (Tseitin).** Let a chain with $n$ inputs and $r$ steps compute $f$ at the node $o$. The assignments of $v_1, \dots, v_{n+r}$ that satisfy $T$ are exactly the $2^n$ assignments $v_i = x_i(a)$ for $a \in \{0,1\}^n$. Hence $T$ together with the unit clause $(v_o)$ has exactly as many satisfying assignments as $f$ has true points, and it is satisfiable if and only if $f$ is not the zero function.

Node: none · Lean: not yet stated

The point is the count of solutions: the auxiliary variables do not add any, because each of them is a function of the inputs. Theorem P8.9.19 is the same statement for circuits whose gates are conjunctions, disjunctions and exclusive ors of literals; a chain may use any of the sixteen operations, and the four clauses of the definition describe each of them.

*Proof.* The four clauses of a step exclude, for each pair $(a, b)$, the assignments with $v_j = a$, $v_k = b$ and $v_i \ne a \circ b$. So together they hold exactly when $v_i = v_j \circ v_k$. An assignment satisfies $T$ if and only if this holds for every step. Such an assignment is determined by its values on the inputs, since each $v_i$ is computed from earlier values, and each choice of the input values $a$ gives one: $v_i = x_i(a)$. That is $2^n$ assignments. The unit clause selects those with $x_o(a) = f(a) = 1$. $\square$

**Example P8.8.84 (parity).** The chain for $x_1 \oplus x_2 \oplus x_3$ with $2$ steps gives $8$ clauses and, with the unit clause, $9$. By the theorem these $9$ clauses over five variables have $4$ models, one for each odd point. For the parity of $n = 3, 4, 5$ the clauses of the chain number $8, 12, 16$ and the models $4, 8, 16$.

How much do the auxiliary variables buy? For parity they buy a lot.

**Theorem P8.8.85 (parity without new variables).** Every set of clauses over $x_1, \dots, x_n$ alone whose satisfying assignments are exactly the odd points has at least $2^{n-1}$ clauses. The chain for the parity gives a clause set with $4(n - 1) + 1 = 4n - 3$ clauses over $2n - 1$ variables, and the second is smaller as soon as $n \ge 6$.

Node: none · Lean: not yet stated

*Proof.* Such a set of clauses is a CNF of the parity, so it has at least $2^{n-1}$ clauses by Theorem P8.6.40. For the chain, $n - 1$ steps give $4(n-1)$ clauses, the unit clause adds one, and the variables are the $n$ inputs and the $n - 1$ steps. The comparison is $2^{n-1} > 4n - 3$, which is false for $n \le 5$ (values $16$ and $17$ at $n = 5$) and true for $n \ge 6$ (values $32$ and $21$ at $n = 6$), and it persists, since $2^{n-1} > 4n - 3$ gives $2^n > 8n - 6 \ge 4(n + 1) - 3$. $\square$

### Examples

**Example P8.8.86 (the three views).** The function $f = x_1 x_2 \vee x_3 x_4$ has the formula $(x_1 \wedge x_2) \vee (x_3 \wedge x_4)$ with $4$ leaves and $3$ steps, depth $2$, and the clause set of this chain has $12$ clauses over $7$ variables, $13$ with the unit clause. Its cost is $3$ and its depth $2$ by Exercise 5 of Section 8.1, and the theorem on unfolding gives $L(f) \ge C(f) + 1 = 4$, so $L(f) = 4$.

**Example P8.8.87 (sharing pays).** The functions $s$ and $c$ of the full adder have formula sizes $3$ and $5$, that is $2$ and $4$ steps as formulas, so as separate formulas they need $2 + 4 = 6$ steps, and the shared circuit of Section 8.3 has $5$.

### Exercises

Exercises 1 and 2 are about unfoldings, Exercises 3 and 4 are about clauses, Exercise 5 runs the cut of the balancing proof once, and Exercises 6 and 7 are proofs about formula size.

1. [10] For the chain $x_4 = x_1 \oplus x_2$, $x_5 = x_4 \wedge x_3$, $x_6 = x_4 \vee x_5$ list the directed paths that end at $x_6$ and start at an input, and check that their number is $\ell(6)$.
2. [M25] Let a chain have $r \ge 2$ steps and $\ell(n + r) = F_{r+2}$. Show that its first step joins two inputs, its second step joins the first step and an input, and each step $s \ge 3$ joins the steps $s - 1$ and $s - 2$, so that the chain has the shape of Example P8.8.76.
3. [M20] Write the four clauses for $v_i = v_j \wedge \bar v_k$ and list the assignments of $(v_j, v_k, v_i)$ that satisfy all four.
4. [M20] For the majority of three variables give a clause set over $x_1, x_2, x_3$ alone whose satisfying assignments are the points where the majority is $1$, and compare its size with the $17$ clauses given by the $4$-step chain and the unit clause.
5. [M15] Apply the cut of the balancing proof once to the formula $((((x_1 \wedge x_2) \wedge x_3) \wedge x_4) \wedge x_5)$, find $v$, $g$, $f_0$ and $f_1$ and give the depth of the resulting formula after the constants are removed.
6. [M20] Show that $L(f) \ge s$ if $f$ depends on $s$ variables, and that $L(x_1 \oplus \dots \oplus x_n) = n$.
7. [M20] Let $f$ be a function of $m$ variables and $g_1, \dots, g_m$ functions of $n$ variables. Show that $L(f(g_1, \dots, g_m)) \le L(f) \cdot \max_i L(g_i)$.

### Lean

The Fibonacci numbers of the theorem on unfolding are `Nat.fib` in Mathlib, with `Nat.fib_one`, `Nat.fib_two` and the recursion `Nat.fib_add_two`, so the bound reads $\ell(n + s) \le$ `Nat.fib (s + 2)`. Neither Mathlib nor the project has Boolean chains, formulas or the clause sets of a chain, so the theorems of this section are not stated.

### Notes and history

The balancing theorem is due to Spira (1971), who proved it with the same cut at a node with a third to two thirds of the leaves. The clause set of a chain is the transformation of Tseitin (1968) for the satisfiability problem, which introduces one variable for each subformula and keeps the set of clauses linear in the size of the circuit. The Fibonacci growth of the unfolding is a standard observation about shared subexpressions. For formulas over the full binary basis the best lower bound proved for an explicit function is of order $n^2/\log n$ (Nechiporuk, 1966), and for circuits it is linear in $n$. Whether every function with a circuit of polynomial size also has a formula of polynomial size is an open question, and by the theorem on balancing it is the question whether such functions have chains of depth proportional to $\log n$.
