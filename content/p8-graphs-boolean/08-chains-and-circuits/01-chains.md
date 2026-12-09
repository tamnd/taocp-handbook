---
title: Boolean chains
follows: "7.1.2"
sources: [CrHa11, Knu11]
requires: [P1, P2, P8.1, P8.2, P8.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Boolean chains

### Statement

A formula writes down a subexpression again each time it is needed, while a program computes it once and keeps the result. A Boolean chain is the program: a list of intermediate values, each obtained from two earlier ones by one binary operation, with no loops and no branches. Counting the operations of the shortest chain for a function is the simplest measure of how hard the function is to compute, and counting the longest path through the chain measures how fast it can be computed when independent steps run side by side. Neither number is easy to find for a given function, but the shape of a chain alone already forces both of them up when the function sees many variables, and for three variables a complete search finds them exactly.

The functions are those of Chapter 6. A *Boolean function of $n$ variables* is a map $f : \{0,1\}^n \to \{0,1\}$, and its *truth table* lists the values $f(a)$ at the $2^n$ points $a = a_1 \cdots a_n$ in the order of their indices, with $a_1$ as the leading bit (Definition P8.6.1). The variable $x_t$ is the function $a \mapsto a_t$. The complement of $f$ is $\bar f = 1 - f$. A *binary operation* is a map $\circ : \{0,1\}^2 \to \{0,1\}$, and for functions $f, g$ of $n$ variables the function $f \circ g$ is defined point by point, $(f \circ g)(a) = f(a) \circ g(a)$. The function $f$ *depends on* $x_t$ when $f(a) \ne f(a')$ for two points $a, a'$ that differ only in the entry $t$, as in Definition P8.6.17.

**Definition P8.8.1 (binary operations).** There are $2^4 = 16$ binary operations, one for each way of choosing the four values $0 \circ 0$, $0 \circ 1$, $1 \circ 0$, $1 \circ 1$. Six of them ignore one argument or both: the constants $0$ and $1$, the projections $p$ and $q$, and the complements $\bar p$ and $\bar q$ of the projections. The other ten depend on both arguments: $\wedge$, $\vee$, $\oplus$, the equivalence $\equiv$, the four operations $p \wedge \bar q$, $\bar p \wedge q$, $p \vee \bar q$, $\bar p \vee q$, and the two operations $\overline{p \wedge q}$ and $\overline{p \vee q}$. An operation is *normal* when $0 \circ 0 = 0$. Eight operations are normal.

Node: none · Lean: not yet stated

**Example P8.8.2 (normal operations).** The normal operations are the constant $0$, the projections $p$ and $q$, and the five operations $\wedge$, $\vee$, $\oplus$, $p \wedge \bar q$ and $\bar p \wedge q$. The other eight, such as $\equiv$, $\overline{p \wedge q}$ and the constant $1$, give $1$ when both arguments are $0$.

**Example P8.8.3 (an operation applied to functions).** For $n = 3$ the variables have the truth tables $x_1 = 00001111$, $x_2 = 00110011$ and $x_3 = 01010101$, so that $x_1 \wedge x_2 = 00000011$ and $x_1 \oplus x_2 = 00111100$. The table of $x_1 \oplus x_2$ is made of equal pairs of adjacent bits, because two adjacent positions differ only in $a_3$ and the function does not depend on $x_3$.

A chain applies such operations one after another, always to values that are already there.

**Definition P8.8.4 (Boolean chain).** Let $n \ge 2$. A *Boolean chain* with $n$ inputs and $r$ steps is a sequence of functions $x_1, \dots, x_{n+r}$ of $n$ variables, where $x_1, \dots, x_n$ are the variables and, for each $i > n$, $x_i = x_j \circ_i x_k$ for some indices $j < k < i$ and some binary operation $\circ_i$. The *depth* $\delta(x_i)$ is $0$ for $i \le n$ and $1 + \max(\delta(x_j), \delta(x_k))$ for a step $x_i = x_j \circ x_k$. The chain *computes* $f$ if $f = x_i$ for some $i$, and it computes $f_1, \dots, f_m$ if it computes each of them.

Node: none · Lean: not yet stated

The two arguments of a step are two different nodes. Since all sixteen operations are allowed, the order of the arguments does not matter, and a complement at the input of a step costs nothing: $x_j \wedge \bar x_k$ is one step. An operation of one node alone is no loss either, because the complement $\bar x_j$ of a node is $x_j \circ x_k$ with $\circ = \bar p$ and any other node $x_k$.

**Example P8.8.5 (a chain with three steps).** Let $n = 3$ and put $x_4 = x_1 \oplus x_2$, $x_5 = x_2 \wedge x_3$, $x_6 = x_4 \vee x_5$. Then $x_4 = 00111100$, $x_5 = 00010001$ and $x_6 = 00111101$. The chain has $r = 3$ steps. The depths are $\delta(x_4) = \delta(x_5) = 1$ and $\delta(x_6) = 2$, because the steps $x_4$ and $x_5$ do not use each other and can run side by side.

**Example P8.8.6 (two chains for the parity of four variables).** The chain $x_5 = x_1 \oplus x_2$, $x_6 = x_5 \oplus x_3$, $x_7 = x_6 \oplus x_4$ and the chain $x_5 = x_1 \oplus x_2$, $x_6 = x_3 \oplus x_4$, $x_7 = x_5 \oplus x_6$ both compute $x_1 \oplus x_2 \oplus x_3 \oplus x_4$, which has the table $0110100110010110$. Both have $3$ steps. The first has depth $3$ and the second has depth $2$, so two chains of equal length can differ in depth.

Two numbers describe a function, one for each of the two ways to count.

**Definition P8.8.7 (cost and depth of a function).** The *cost* $C(f)$ is the least number of steps of a chain that computes $f$, and the *depth* $D(f)$ is the least depth of the node $f$ over all chains that compute $f$. For functions $f_1, \dots, f_m$ the cost $C(f_1, \dots, f_m)$ is the least number of steps of a chain that computes all of them.

Node: none · Lean: not yet stated

**Example P8.8.8 (functions of cost zero and one).** A variable is computed by the empty chain, so $C(x_t) = 0$ and $D(x_t) = 0$. Every other function of the form $x_j \circ x_k$ has cost $1$ and depth $1$, which includes the two constants and the complement $\bar x_t$ of a variable (take $x_t \circ x_k$ with $\circ = \bar p$).

**Example P8.8.9 (a function of cost four).** The majority function $\operatorname{maj}(x_1, x_2, x_3)$, with the table $00010111$, equals $x_1 \oplus \bigl((x_1 \oplus x_2) \wedge (x_1 \oplus x_3)\bigr)$. The four steps $x_4 = x_1 \oplus x_2$, $x_5 = x_1 \oplus x_3$, $x_6 = x_4 \wedge x_5$, $x_7 = x_1 \oplus x_6$ compute it, so $C(\operatorname{maj}) \le 4$ and $D(\operatorname{maj}) \le 3$. The search below shows that neither bound can be lowered.

Complements first, because they would otherwise clutter every count.

**Lemma P8.8.10 (complement).** Let $n \ge 2$. If neither $f$ nor $\bar f$ is a variable, then $C(\bar f) = C(f)$ and $D(\bar f) = D(f)$. If $f = x_t$ is a variable, then $C(\bar f) = D(\bar f) = 1$.

Node: none · Lean: not yet stated

The idea is that the last step of a chain may be replaced by its opposite operation, and that is all.

*Proof.* Let $f$ be no variable, and let any chain compute $f = x_i$, so that $i > n$. Nodes after $x_i$ are not needed, so assume that $x_i$ is the last step, $x_i = x_j \circ x_k$. Replace $\circ$ by $\bar\circ$, defined by $p \mathbin{\bar\circ} q = 1 - (p \circ q)$. The new chain has the same shape, hence the same length and the same depth at every node, and it computes $\bar f$ at node $i$, while the nodes before $i$ are unchanged. Applied to a chain of $C(f)$ steps and to a chain in which $f$ has depth $D(f)$, this gives $C(\bar f) \le C(f)$ and $D(\bar f) \le D(f)$ whenever $f$ is not a variable. If $\bar f$ is not a variable either, the same argument with $\bar f$ in place of $f$ gives the reverse inequalities. If $f = x_t$ is a variable, then $\bar f$ is not a variable, since no variable is the complement of another, so it needs at least one step, and one step suffices by the second example above. $\square$

The lemma says that the cost of a function is the cost of the pair $\{f, \bar f\}$. A second normalisation removes the complements from the inside of a chain as well, and it is what makes the search below small.

**Lemma P8.8.11 (normal chains).** Let a chain compute $f$ with $f(0, \dots, 0) = 0$. Then there is a chain with the same indices $j, k$ at every step, hence the same length and depth, that computes $f$ and in which every operation is normal. In general, a chain whose nodes are $g_i$ becomes a chain with normal operations whose nodes are $h_i \in \{g_i, \bar g_i\}$, where $h_i(0, \dots, 0) = 0$.

Node: none · Lean: not yet stated

The point of the proof is that the all-zero point fixes, for every node, whether the node or its complement is the better one to store.

*Proof.* Let $\mathbf 0$ be the all-zero point and put $h_i = g_i$ if $g_i(\mathbf 0) = 0$ and $h_i = \bar g_i$ otherwise, so that $h_i(\mathbf 0) = 0$ for every $i$. For $i \le n$ the variables are normal and $h_i = g_i$. Now let $g_i = g_j \circ g_k$. Write $u = g_j(\mathbf 0)$, $v = g_k(\mathbf 0)$ and $w = g_i(\mathbf 0)$, so that $g_j = h_j \oplus u$, $g_k = h_k \oplus v$ and $h_i = g_i \oplus w$. Then
$$h_i = \bigl((h_j \oplus u) \circ (h_k \oplus v)\bigr) \oplus w = h_j \circ' h_k,$$
where $p \circ' q = ((p \oplus u) \circ (q \oplus v)) \oplus w$ is a binary operation. At $\mathbf 0$ the left side is $0$, and so are $h_j(\mathbf 0)$ and $h_k(\mathbf 0)$, so $0 \circ' 0 = 0$. Hence $\circ'$ is normal. If $f$ is normal and $f = g_i$, then $f = h_i$. $\square$

**Example P8.8.12 (normalising a chain).** Take $n = 2$ and the chain $x_3 = \bar x_1 \vee x_2$, $x_4 = x_3 \oplus x_2$. With $x_1 = 0011$ and $x_2 = 0101$ the tables are $x_3 = 1101$ and $x_4 = 1000$, and both are $1$ at the all-zero point, so $h_3 = \bar x_3 = 0010$ and $h_4 = \bar x_4 = 0111$. The normal chain is $h_3 = x_1 \wedge \bar x_2$, $h_4 = h_3 \vee x_2$, with the two operations $p \wedge \bar q$ and $\vee$, both normal. It computes $x_1 \vee x_2$ and the original chain computes the complement of that, $1000$.

**Example P8.8.13 (a chain with a complement inside).** In the chain $x_3 = x_1 \equiv x_2$, $x_4 = x_3 \wedge x_1$ the operation $\equiv$ is not normal, yet $x_4 = x_1 \wedge x_2$ is. Since $x_3 = 1001$ has the value $1$ at $\mathbf 0$, the normal chain stores $h_3 = \bar x_3 = x_1 \oplus x_2$, and then $x_4 = x_1 \wedge \bar h_3$, which is the normal operation $p \wedge \bar q$ applied to $(x_1, h_3)$.

### Proof

What can a chain with few steps compute? A function that depends on many variables needs many steps, because a step merges two nodes into one, and it needs a large depth, because the number of variables that a node can see at most doubles from one level to the next. Both statements follow from keeping track of which inputs can influence a node.

**Definition P8.8.14 (support of a node).** In a chain, the *support* $I(i)$ of the node $x_i$ is the set of variables it can see: $I(i) = \{i\}$ for $i \le n$, and $I(i) = I(j) \cup I(k)$ for a step $x_i = x_j \circ x_k$. The *ancestors* of $x_i$ form the smallest set $\operatorname{Anc}(i)$ of nodes that contains $i$ and contains, with each step in it, both arguments of that step. So $I(i)$ is the set of variables among the ancestors.

Node: none · Lean: not yet stated

**Example P8.8.15 (the support of a chain).** In the chain $x_4 = x_1 \oplus x_2$, $x_5 = x_2 \wedge x_3$, $x_6 = x_4 \vee x_5$ the supports are $I(4) = \{1,2\}$, $I(5) = \{2,3\}$ and $I(6) = \{1,2,3\}$. The ancestors of node $6$ are $\{1, 2, 3, 4, 5, 6\}$, and of node $4$ they are $\{1, 2, 4\}$.

**Example P8.8.16 (a smaller support than the ancestors).** In $x_3 = x_1 \wedge x_2$, $x_4 = x_3 \vee x_1$, the support of node $4$ is $\{1, 2\}$ although $x_4 = x_1$ as a function. The support is an upper bound on what a function depends on, and the function can depend on fewer variables.

**Theorem P8.8.17 (support bounds).** Let a chain have a step or variable $x_i$, let $f = x_i$ as a function, let $s$ be the number of variables that $f$ depends on, and let $r_i$ be the number of steps among the ancestors of $x_i$. Then $f$ depends only on the variables in $I(i)$, so $s \le |I(i)|$, and also $|I(i)| \le 2^{\delta(x_i)}$ and $|I(i)| \le r_i + 1$. Consequently $D(f) \ge \lceil \log_2 s \rceil$ and $C(f) \ge s - 1$ for each function $f$ that depends on $s$ variables.

Node: none · Lean: not yet stated

The size of the support grows by doubling at most with each level of depth, which gives the first bound, and it grows by one at most with each step, which gives the second. The second needs a connected graph to be drawn, and the fact that a connected graph on $N$ vertices has $N - 1$ edges at least.

*Proof.* The first claim is by induction on $i$. For a variable $x_i$ the support is $\{i\}$ and the claim holds. Let $x_i = x_j \circ x_k$ and let $t$ be a variable outside $I(j) \cup I(k)$. Changing the entry $a_t$ of a point leaves $x_j(a)$ and $x_k(a)$ unchanged by the induction hypothesis, so it leaves $x_i(a)$ unchanged, and $x_i$ does not depend on $x_t$.

For the depth bound, induction on $i$ again. A variable has $|I(i)| = 1 = 2^0$. For a step, $|I(i)| \le |I(j)| + |I(k)| \le 2^{\delta(x_j)} + 2^{\delta(x_k)} \le 2 \cdot 2^{\max(\delta(x_j), \delta(x_k))} = 2^{\delta(x_i)}$.

For the step bound, let $i > n$ (for a variable $|I(i)| = 1 \le r_i + 1$). Let $A$ be the set of steps among the ancestors of $x_i$, so $|A| = r_i$, and let $H$ be the graph whose vertices are the ancestors, both steps and variables, and whose edges join each step $u \in A$ to the two arguments $j_u$ and $k_u$ of that step. The arguments are different, so $H$ is a simple graph. It has $2|A|$ edges: the edge $\{u, j_u\}$ determines $u$ as its larger end, because $j_u < u$, so no edge is counted twice. Every vertex of $H$ is an ancestor of $x_i$, so it is joined to $i$ by a path in $H$, and $H$ is connected. A connected graph with $N$ vertices has at least $N - 1$ edges (Theorem P8.1.62), and $H$ has $|A| + |I(i)|$ vertices, since the variables among the ancestors are exactly the elements of $I(i)$. So $|A| + |I(i)| - 1 \le 2|A|$, that is $|I(i)| \le |A| + 1 = r_i + 1$.

The consequences: if $f = x_i$ in a chain, then $s \le |I(i)| \le 2^{\delta(x_i)}$, so $\delta(x_i) \ge \lceil \log_2 s \rceil$, and $s \le r_i + 1 \le r + 1$ where $r$ is the number of steps of the chain. Taking the best chain gives the bounds on $D(f)$ and $C(f)$. $\square$

**Example P8.8.18 (the conjunction of $n$ variables).** The function $x_1 \wedge \dots \wedge x_n$ depends on all $n$ variables, so $C \ge n - 1$ and $D \ge \lceil \log_2 n \rceil$. A balanced tree of $n - 1$ conjunctions achieves both at once: split the variables into groups of $\lceil n/2 \rceil$ and $\lfloor n/2 \rfloor$, take the conjunction of each group and combine. Its depth $d(n)$ satisfies $d(1) = 0$ and $d(n) = 1 + d(\lceil n/2 \rceil)$, which gives $\lceil \log_2 n \rceil$. The same holds for $\vee$ and $\oplus$, so for the parity of four variables the second chain of the examples above is optimal in both cost and depth.

**Example P8.8.19 (the bounds are not always tight).** The majority function of three variables depends on $3$ variables, so the theorem says $C \ge 2$ and $D \ge 2$, while the search below shows $C(\operatorname{maj}) = 4$ and $D(\operatorname{maj}) = 3$. The theorem only counts the variables that a function sees and not how they interact.

Now to the exact values for small $n$. The search is a breadth-first search over the sets of functions that a chain can have built after $1, 2, 3, \dots$ steps, and by the two lemmas it needs only normal operations and only the normal functions.

**Proposition P8.8.20 (costs of the functions of two and three variables).** For $n = 2$, the $16$ functions have the costs $0$ ($2$ functions) and $1$ ($14$ functions), and the depths $0$ and $1$ in the same numbers. For $n = 3$, the numbers of the $256$ functions of cost $0, 1, 2, 3, 4$ are $3, 35, 114, 80, 24$, so $C(f) \le 4$ for each function of three variables and the value $4$ occurs. The numbers of functions of depth $0, 1, 2, 3$ are $3, 35, 194, 24$.

Node: none · Lean: not yet stated

*Proof.* For $n = 2$ each function is $x_1 \circ x_2$ for one of the sixteen operations, so the cost is $0$ for the two variables and $1$ for the other fourteen.

For $n = 3$ the function $f$ and its complement have the same cost by the first lemma, except that the three complements of variables have cost $1$. So it is enough to find the costs of the $128$ normal functions, those with $f(000) = 0$, and the proof is a complete enumeration of the short normal chains. A shortest chain for $f$ never computes the same function twice and never recomputes an input, since the later copy could be dropped; so each of its steps adds a new function to the set of nodes built so far, and by the second lemma all its operations may be taken normal. Hence the following search meets every shortest chain of a normal function. Let $\mathcal S_0$ be the single set $\{x_1, x_2, x_3\}$, and let $\mathcal S_{k+1}$ consist of the sets $S \cup \{g \circ h\}$ for $S \in \mathcal S_k$, two different elements $g, h$ of $S$ and one of the eight normal operations, whenever $g \circ h \notin S$. A normal function has cost $k$ exactly when $k$ is the least index for which it lies in some set of $\mathcal S_k$. The families $\mathcal S_1, \mathcal S_2, \mathcal S_3, \mathcal S_4$ have $16, 195, 2348, 30066$ sets, and the $128$ normal functions first appear in the numbers $3, 16, 57, 40, 12$ in $\mathcal S_0, \dots, \mathcal S_4$. Since every normal function has appeared by $\mathcal S_4$, the costs of all of them are found. A reader can repeat the search with a short program that stores each function as its truth table, an integer of $8$ bits, applies the operations bitwise, and keeps each family in a hash table; it runs in seconds. As a check that does not depend on the lemmas, the same search with all sixteen operations and all $256$ functions gives the same cost for every function. Now count all $256$ functions. The cost $0$ has $3$ functions. The cost $1$ has $16$ normal functions and their $16$ complements, and $3$ more complements of variables, together $35$. The costs $2, 3, 4$ have $2 \cdot 57$, $2 \cdot 40$ and $2 \cdot 12$ functions, since a normal function of cost at least $2$ is paired with its complement of the same cost. The sum is $3 + 35 + 114 + 80 + 24 = 256$.

For the depths let $F_0$ be the set of variables and $F_{d+1}$ the set of all $f \circ g$ with $f, g \in F_d$, together with $F_d$. A function has depth at most $d$ if and only if it lies in $F_d$, since a node of depth $d$ is built from two nodes of depth at most $d - 1$ and a chain can be unfolded into such a tree; an operation applied to a node and the same node again is an operation of that node and any variable, with the same depth. The sets $F_d$ are computed directly from this definition, with all sixteen operations: their sizes are $|F_0| = 3$, $|F_1| = 38$, $|F_2| = 232$ and $|F_3| = 256$, and the differences $35$, $194$, $24$ are the numbers of functions of depth $1, 2, 3$. $\square$

**Example P8.8.21 (what the table says).** Among the $256$ functions of three variables, $35$ are computed by a single step, and no function needs more than four steps, although the bound of the theorem for a function of three variables is only two. The $24$ functions of cost four are all symmetric up to complemented inputs, and they fall into two families: the $8$ functions obtained from the majority by complementing some inputs or the output, and the $16$ obtained in the same way from the function "exactly one of $x_1, x_2, x_3$ is $1$", with the table $01101000$. These two are the hardest functions of three variables, and the rest of the chapter meets the majority again as the carry of an adder.

**Example P8.8.22 (the functions of cost one).** For $n = 3$ the $35$ functions of cost one are the two constants, the three complements $\bar x_t$, and, for each of the three pairs $j < k$, the ten functions $x_j \circ x_k$ that depend on both arguments. Every step of a longer chain is one of these applied to two earlier nodes, so this short list is what the search above combines over and over.

The table raises the question that the next section takes up: how fast do the largest costs grow when $n$ does? The values $1, 4$ for $n = 2, 3$ say little, but they are the start of a sequence, and its growth is the subject of the counting argument.

### Examples

**Example P8.8.23 (a chain computes several functions at once).** Let $n = 3$. The chain $x_4 = x_1 \oplus x_2$, $x_5 = x_4 \oplus x_3$, $x_6 = x_4 \wedge x_3$ computes the two functions $s = x_1 \oplus x_2 \oplus x_3 = 01101001$ and $t = (x_1 \oplus x_2) \wedge x_3 = 00010100$ with $3$ steps, while the single functions have costs $2$ and $2$. So $C(s, t) \le 3 < C(s) + C(t)$. The saving comes from the node $x_4$, which both functions use.

**Example P8.8.24 (sharing among many outputs).** Let $n \ge 2$ and ask for all the prefix conjunctions $x_1 \wedge x_2$, $x_1 \wedge x_2 \wedge x_3$, $\dots$, $x_1 \wedge \dots \wedge x_n$. The chain $x_{n+1} = x_1 \wedge x_2$, $x_{n+2} = x_{n+1} \wedge x_3$, and so on computes all $n - 1$ of them in $n - 1$ steps, since each result is the argument of the next. Separately they cost $1 + 2 + \dots + (n-1) = n(n-1)/2$ steps, so the saving for $n = 4$ is from $6$ to $3$, and it grows without bound. The price is depth: the last prefix has depth $n - 1$ in this chain, against $\lceil \log_2 n \rceil$ for the balanced tree that computes it alone.

### Exercises

Exercise 1 is a computation with the definitions, and Exercises 2 and 3 apply the two lemmas. Exercises 4 and 6 are about composition and sharing, Exercise 5 uses the support theorem for a lower bound, and Exercise 7 shows what the equality case of that theorem looks like.

1. [10] For the chain $x_4 = x_1 \wedge x_2$, $x_5 = x_2 \oplus x_3$, $x_6 = x_4 \vee x_5$ on three inputs, give the truth tables of $x_4, x_5, x_6$, the depth of each node, and the set of variables that $x_6$ depends on.
2. [M15] Normalise the chain $x_3 = x_1 \vee \bar x_2$, $x_4 = x_3 \equiv x_1$, $x_5 = x_4 \wedge \bar x_2$ on two inputs in the sense of the lemma on normal chains. Give the nodes $h_3, h_4, h_5$ and their operations.
3. [M20] Show that for $n \ge 2$ the number of functions of cost one is $2 + n + 10\binom n2$, and compute it for $n = 4$.
4. [M20] Let $f$ be a function of $m$ variables with $C(f) = r$ and let $g_1, \dots, g_m$ be functions of $n \ge 2$ variables. Show that $C(f(g_1, \dots, g_m)) \le r + C(g_1, \dots, g_m)$.
5. [M20] Show that $x_1 x_2 \vee x_3 x_4$ has cost $3$ and depth $2$.
6. [M20] Let $s = x_1 \oplus x_2 \oplus x_3$ and $t = (x_1 \oplus x_2) \wedge x_3$. Show that $C(s) = C(t) = 2$ and $C(s, t) = 3$.
7. [M30] Let $f$ depend on all $n \ge 2$ of its variables and let $C(f) = n - 1$. Show that in a chain of $n - 1$ steps that computes $f$, each node except the last is an argument of exactly one later step, and that each variable is used exactly once. Conclude that the chain is a formula in the sense that unfolding it into a tree repeats no node.

### Lean

Neither Mathlib nor the project has Boolean chains, their cost or their depth. The functions $\{0,1\}^n \to \{0,1\}$ and the sixteen operations are available as ordinary Lean types, so the definitions of this section can be stated directly, but the search for the costs of the functions of three variables has no statement yet.

### Notes and history

The chain is the straight-line program of the theory of Boolean complexity, and cost in the basis of all binary operations is the measure that TAOCP Section 7.1.2 uses; a basis with fewer operations, such as $\wedge$, $\vee$ and the complement, changes the costs by a constant factor only. The normal chain is the reason that a search for the cheapest chains can keep half of the operations. Section 7.1.2 also tabulates the costs of all functions of four variables, which a search of the same kind as the one above, but far larger, produces. `CrHa11` treats the complexity of Boolean functions and their circuits. Shannon's counting argument of 1949 for switching circuits is the model for the argument of Section 8.2.
