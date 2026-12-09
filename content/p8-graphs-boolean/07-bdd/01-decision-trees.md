---
title: Decision trees and cofactors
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
## Decision trees and cofactors

### Statement

A truth table answers the question "what is $f(x)$?" by a lookup among $2^n$ entries. A decision tree answers it by asking about one variable at a time, and the answer to each question decides which question comes next. The two are the same information written in two ways, but the tree has a handle that the table lacks: at each node the function that is left to decide is again a function, of fewer variables, and the functions met at different nodes can be compared. This section builds the tree and the functions that sit at its nodes, the cofactors. The next section removes the repetition that the comparison reveals.

A Boolean function of $n$ variables is a map $f : \{0,1\}^n \to \{0,1\}$, written $f(x_1, \dots, x_n)$. The connectives $\wedge$, $\vee$, $\neg$ and $\oplus$ act on values as in Chapter 6, and juxtaposition $xy$ means $x \wedge y$. All functions of a section live on the same $n$ variables, and a function that does not mention a variable simply ignores it.

The first tool is the substitution of a value for one variable.

**Definition P8.7.1 (cofactor).** Let $f$ be a function of $n$ variables, $1 \le i \le n$ and $b \in \{0,1\}$. The cofactor $f|_{x_i = b}$ is the function of the same $n$ variables with
$$f|_{x_i = b}(x_1, \dots, x_n) = f(x_1, \dots, x_{i-1}, b, x_{i+1}, \dots, x_n).$$
The function $f$ depends on $x_i$ when $f|_{x_i = 0} \ne f|_{x_i = 1}$, that is, when some input has a different value after the flip of its $i$-th coordinate.

A cofactor is not a function of fewer variables in the formal sense: it has $n$ arguments and ignores the $i$-th one. This costs nothing and has the advantage that two cofactors, taken at different places, can be compared as functions on one set of inputs.

**Example P8.7.2 (cofactors of a selector).** Let $f(x_1, x_2, x_3) = x_1 x_2 \vee \neg x_1 x_3$, the function that answers $x_2$ when $x_1 = 1$ and $x_3$ when $x_1 = 0$. Then $f|_{x_1 = 0} = x_3$ and $f|_{x_1 = 1} = x_2$, so $f$ depends on $x_1$. Next $f|_{x_2 = 1} = x_1 \vee \neg x_1 x_3 = x_1 \vee x_3$ and $f|_{x_2 = 0} = \neg x_1 x_3$, so $f$ depends on $x_2$ as well.

**Example P8.7.3 (a variable that is written but not used).** Let $g(x_1, x_2) = x_1 x_2 \vee x_1 \neg x_2$. Both cofactors $g|_{x_2 = 0} = x_1$ and $g|_{x_2 = 1} = x_1$ are equal, so $g$ does not depend on $x_2$, although $x_2$ occurs in the formula. Dependence is a property of the function and not of the formula that describes it.

Every function is rebuilt from its two cofactors in a variable.

**Theorem P8.7.4 (Shannon expansion).** For every function $f$ of $n$ variables and every $i$,
$$f = \neg x_i \wedge f|_{x_i = 0} \;\vee\; x_i \wedge f|_{x_i = 1}.$$

Node: none · Lean: not yet stated

The idea is "if $x_i$ then $f_1$ else $f_0$", and the proof is the case distinction that this sentence suggests. *Proof.* Take an input $x$. If $x_i = 0$, the second term of the right side is $0$ and the first is $f|_{x_i = 0}(x) = f(x_1, \dots, 0, \dots, x_n) = f(x)$, because the $i$-th coordinate of $x$ already is $0$. If $x_i = 1$, the first term is $0$ and the second is $f|_{x_i = 1}(x) = f(x)$ in the same way. So both sides agree at every input. $\square$

**Example P8.7.5 (the expansion of a selector).** For the $f$ above and $i = 1$ the expansion reads $f = \neg x_1 x_3 \vee x_1 x_2$, which is the formula that defined $f$. For $i = 3$ the cofactors are $f|_{x_3 = 0} = x_1 x_2$ and $f|_{x_3 = 1} = x_1 x_2 \vee \neg x_1 = x_2 \vee \neg x_1$, so the expansion reads $f = \neg x_3 x_1 x_2 \vee x_3 (x_2 \vee \neg x_1)$. At $x = (0, 0, 1)$ the right side is $1 \cdot (0 \vee 1) = 1$, as $f(0,0,1) = x_3 = 1$, and at $x = (1, 0, 1)$ it is $0 \vee (0 \vee 0) = 0$, as $f(1,0,1) = x_1 x_2 = 0$.

**Example P8.7.6 (parity).** For $f = x_1 \oplus x_2$ the expansion in $x_2$ is $x_1 \neg x_2 \vee \neg x_1 x_2$: the cofactors are $x_1$ and $\neg x_1$, and the expansion is the usual definition of the exclusive or.

In a decision tree the variables are taken in a sequence, so the cofactors that matter are those for the first $k$ variables set together.

**Definition P8.7.7 (subfunction at a prefix).** For $0 \le k \le n$ and $a = (a_1, \dots, a_k) \in \{0,1\}^k$, let $f_a$ be the function
$$f_a(x_1, \dots, x_n) = f(a_1, \dots, a_k, x_{k+1}, \dots, x_n).$$
So $f_a$ ignores $x_1, \dots, x_k$, the function $f_{()}$ for the empty prefix is $f$, and for $k = n$ the function $f_a$ is the constant $f(a)$. The set of the subfunctions of level $k$ is $\Sigma_k(f) = \{ f_a : a \in \{0,1\}^k \}$, and $\sigma_k(f) = |\Sigma_k(f)|$.

The order in which the variables are set does not matter, since in either order the result is the function that sends $x$ to $f$ evaluated at $x$ with the chosen coordinates replaced. In particular $f_{(a_1, \dots, a_k, b)} = (f_a)|_{x_{k+1} = b}$, so the subfunctions of level $k+1$ are the cofactors of those of level $k$.

**Example P8.7.8 (subfunctions of the selector).** For $f = x_1 x_2 \vee \neg x_1 x_3$ the prefixes of length $1$ give $f_0 = x_3$ and $f_1 = x_2$. The prefixes of length $2$ give $f_{00} = x_3$, $f_{01} = x_3$ (setting $x_2 = 1$ in $x_3$ changes nothing), $f_{10} = 0$ and $f_{11} = 1$. So $\Sigma_2(f) = \{x_3, 0, 1\}$ and $\sigma_2(f) = 3$, although $4$ prefixes were used.

**Example P8.7.9 (a count of subfunctions).** A subfunction of level $k$ ignores $x_1, \dots, x_k$, so it is fixed by its values on the last $n - k$ coordinates, and
$$\sigma_k(f) \le \min\bigl(2^k,\ 2^{2^{n-k}}\bigr).$$
For $n = 4$ the bound is $1, 2, 4, 4, 2$ for $k = 0, \dots, 4$. At $k = 3$ only the four functions $0$, $1$, $x_4$, $\neg x_4$ exist, and the bound $8$ from the number of prefixes is useless.

Now the tree itself.

**Definition P8.7.10 (decision tree).** A decision tree for $n$ variables is a finite rooted binary tree in which each internal node $v$ carries a variable index $\mathrm{var}(v) \in \{1, \dots, n\}$ and has two children, $\mathrm{lo}(v)$ for the value $0$ and $\mathrm{hi}(v)$ for the value $1$, in which each leaf carries a value $0$ or $1$, and in which no variable occurs twice on a path from the root to a leaf. The tree computes the function whose value at $x$ is the value of the leaf reached by starting at the root and leaving each internal node $v$ along the edge for $x_{\mathrm{var}(v)}$. The tree is ordered when $\mathrm{var}$ increases along each path.

For a function of the variables $x_1 < x_2 < \dots < x_n$ the ordered trees are those that ask for the variables in this order, skipping some. The function with the variable names permuted is handled by renaming, and Section 7.4 returns to that.

**Example P8.7.11 (a tree for the conjunction).** The ordered tree below computes $x_1 x_2 x_3$. It has four leaves, because a $0$ answer ends the questionnaire at once.

```
        x1
      0/  \1
      [0]  x2
         0/  \1
         [0]  x3
            0/  \1
            [0]  [1]
```

**Example P8.7.12 (a tree for the selector).** The tree that asks $x_1$, then $x_2$, then $x_3$ on every path has eight leaves and computes $f = x_1 x_2 \vee \neg x_1 x_3$. Its leaves, from the left, are $0, 1, 0, 1, 0, 0, 1, 1$.

```
                  x1
         0 /              \ 1
         x2                x2
      0 /   \ 1         0 /   \ 1
      x3     x3         x3     x3
     0/ \1  0/ \1      0/ \1  0/ \1
     [0][1] [0][1]     [0][0] [1][1]
```

The second example is the extreme case, and the next definition names it.

**Definition P8.7.13 (complete ordered tree).** The complete ordered tree $T(f)$ of a function $f$ has its internal nodes at depth $k$ labelled $x_{k+1}$ for $k = 0, \dots, n-1$, and a leaf at depth $n$ for each prefix $a \in \{0,1\}^n$, whose value is $f(a)$.

**Theorem P8.7.14 (the complete tree).** The tree $T(f)$ has $2^n$ leaves and $2^n - 1$ internal nodes, and it computes $f$. Its leaves, read from left to right with the $0$-edge on the left, are the truth table of $f$ in the lexicographic order of the arguments. The node reached from the root by the prefix $a \in \{0,1\}^k$ is the root of the complete tree of the subfunction $f_a$.

Node: none · Lean: not yet stated

*Proof.* There are $2^k$ nodes at depth $k$, one for each prefix $a$ of length $k$, so $2^n$ leaves and $2^0 + \dots + 2^{n-1} = 2^n - 1$ internal nodes. An input $x$ reaches the leaf of the prefix $x$ itself, whose value is $f(x)$, so the tree computes $f$, and the leaf order is the lexicographic order of the prefixes. Below the node of $a$, the leaf of the extension $ab$ with $b \in \{0,1\}^{n-k}$ has the value $f(ab) = f_a(ab)$, which is the value that the complete tree of $f_a$ gives to its leaf $b$. $\square$

The last statement of the theorem is the one that matters for what follows: the subtree at a node is determined by the subfunction $f_a$ alone, and the same subfunction, met through two different prefixes, gives two equal subtrees. In the second tree above, the nodes after the prefixes $00$ and $01$ both carry the function $x_3$ and have the same two leaves below them.

**Example P8.7.15 (repetition in the tree).** The tree of the selector has $15$ nodes, but $\sigma_0, \dots, \sigma_3 = 1, 2, 3, 2$ for the depths $0$ to $3$, so only $8$ different subtrees occur. The prefixes $00$ and $01$ lead to equal subtrees, and so do the four prefixes of length $3$ that end in a leaf with value $0$, which are $000$, $010$, $100$, $101$.

**Example P8.7.16 (a function without repetition).** For $f = x_1 \oplus x_2 \oplus x_3 \oplus x_4$ the subfunctions of level $k$ are the parity of the last $4 - k$ variables and its negation, so $\sigma_k = 2$ for $1 \le k \le 4$ and the tree has $9$ different subtrees against $31$ nodes. Parity repeats a lot, yet no subtree can be left out, as the next section shows.

The tree is the questionnaire in full, and the number of its nodes is the size of the truth table. Whether a smaller tree exists depends on the function, and the next block shows when it does not.

### Proof

A smaller tree stops as soon as the answer is known, as the tree for $x_1 x_2 x_3$ above does. To ask how far this can go, look at the inputs that follow one path.

**Theorem P8.7.17 (leaves and cubes).** Let $T$ be a decision tree that computes $f$, and for a leaf $\ell$ let $C(\ell)$ be the set of inputs that reach $\ell$. The sets $C(\ell)$ partition $\{0,1\}^n$. If $\ell$ is at depth $d$, the set $C(\ell)$ has $2^{n-d}$ elements and is a subcube: the inputs whose coordinates in the $d$ variables tested on the path to $\ell$ have prescribed values and whose other coordinates are free. The function $f$ is constant on $C(\ell)$, with the value of $\ell$.

Node: none · Lean: not yet stated

The point is that a path asks about distinct variables, so its conditions do not interfere. *Proof.* Each input follows exactly one path from the root, so it lies in exactly one set $C(\ell)$. An input reaches $\ell$ if and only if, for each node $v$ on the path to $\ell$, its coordinate $x_{\mathrm{var}(v)}$ equals the label of the edge that the path takes at $v$. The variables $\mathrm{var}(v)$ on the path are distinct, so these $d$ conditions fix $d$ different coordinates and leave the other $n - d$ coordinates free. That gives $2^{n-d}$ inputs, and the inputs that reach $\ell$ all receive the value of $\ell$. $\square$

**Example P8.7.18 (the cubes of a tree).** In the first tree above, the four leaves have the cubes $x_1 = 0$ (with $4$ inputs), $x_1 = 1, x_2 = 0$ ($2$ inputs), $x_1 = x_2 = 1, x_3 = 0$ ($1$ input) and $x_1 = x_2 = x_3 = 1$ ($1$ input). The sizes $4 + 2 + 1 + 1$ add to $2^3$, as a partition of the eight inputs must.

**Example P8.7.19 (a cube that cannot be used).** For $f = x_1 \oplus x_2$ no leaf of a tree can have depth less than $2$: a cube of dimension $\ge 1$ contains two inputs that differ in one coordinate, and the two have different values of $f$, so $f$ is not constant there.

The second example is the whole argument for the next result.

**Corollary P8.7.20 (parity needs the whole tree).** Every decision tree that computes $x_1 \oplus \dots \oplus x_n$ has all its leaves at depth $n$, hence $2^n$ leaves and $2^n - 1$ internal nodes, whatever the order of the variables.

Node: none · Lean: not yet stated

*Proof.* Let $\ell$ be a leaf at depth $d < n$. Its cube $C(\ell)$ has a free coordinate $j$. Two inputs of $C(\ell)$ that differ only in $x_j$ have different parity, but $f$ is constant on $C(\ell)$ by the theorem, a contradiction. So $d = n$ for each leaf, and the $2^n$ cubes are single inputs, one per leaf. A binary tree with $2^n$ leaves has $2^n - 1$ internal nodes. $\square$

So for parity the complete tree is the smallest tree there is, and the only way to make the description shorter is not to describe the tree but a graph in which equal subtrees are written once. The same theorem also counts the number of true inputs, which gives a quick test.

**Corollary P8.7.21 (an odd number of true inputs).** If $f$ has an odd number of inputs with value $1$, then every decision tree for $f$ has a leaf at depth $n$ with value $1$, so some path asks about all the variables.

Node: none · Lean: not yet stated

*Proof.* The true inputs are the union of the cubes of the leaves with value $1$, which are disjoint, so $|f^{-1}(1)| = \sum 2^{n - d(\ell)}$ over those leaves. If each depth $d(\ell)$ were less than $n$, each term would be even, and the sum would be even. $\square$

**Example P8.7.22 (conjunction).** The function $x_1 \wedge \dots \wedge x_n$ has exactly one true input, so the corollary gives a path of length $n$, and the tree of the first example shows that one such path is enough: its tree has $n + 1$ leaves, and every other leaf is a $0$ at depth at most $n$.

**Example P8.7.23 (a function with three true inputs).** Let $f(x_1, x_2, x_3)$ be $1$ exactly at $011$, $101$ and $110$. The count $3$ is odd, so every tree for $f$ has a path through all three variables. Indeed no leaf of value $1$ can have a cube of dimension $1$: such a cube would contain two true inputs that differ in one coordinate, and the three true inputs differ pairwise in two coordinates.

A tree with a small number of nodes is therefore a property of the function and of the questions asked. For the diagram of the next section the same idea decides the size, but through the subfunctions $\sigma_k(f)$, and without the factor that a tree pays for each repetition.

### Examples

**Example P8.7.24 (the table of $\sigma_k$).** The numbers $\sigma_k$ for four functions of four variables are as follows. The first two rows are parity and conjunction, the last two are $x_1 x_2 \vee x_3 x_4$ and $x_1 x_3 \vee x_2 x_4$, the same formula with the variables paired differently.

| function | $\sigma_0$ | $\sigma_1$ | $\sigma_2$ | $\sigma_3$ | $\sigma_4$ | total |
|---|---|---|---|---|---|---|
| $x_1 \oplus x_2 \oplus x_3 \oplus x_4$ | 1 | 2 | 2 | 2 | 2 | 9 |
| $x_1 x_2 x_3 x_4$ | 1 | 2 | 2 | 2 | 2 | 9 |
| $x_1 x_2 \vee x_3 x_4$ | 1 | 2 | 2 | 3 | 2 | 10 |
| $x_1 x_3 \vee x_2 x_4$ | 1 | 2 | 4 | 3 | 2 | 12 |

Each complete tree has $31$ nodes, so the totals $9$ to $12$ show how much of the tree is repetition. The last two rows differ although the formulas differ only by the naming of the variables, and the difference is at $\sigma_2$: after $x_1, x_2$ are known, the function $x_1 x_2 \vee x_3 x_4$ has remembered $x_1 x_2$ in one bit, while $x_1 x_3 \vee x_2 x_4$ must remember both $x_1$ and $x_2$. This is the effect of the order of the variables, and Section 7.4 takes it up.

**Example P8.7.25 (the four subfunctions of one variable).** Let $f(x_1, \dots, x_4)$ have the truth table $0011\,1100\,0001\,0110$, in the order of the lexicographic arguments. The eight prefixes of length $3$ give the pairs $00, 11, 11, 00, 00, 01, 01, 10$, so $\Sigma_3(f) = \{0, 1, x_4, \neg x_4\}$ and $\sigma_3(f) = 4$, the largest value that the bound allows. The other levels give $\sigma_1 = 2$ and $\sigma_2 = 4$, so $(\sigma_0, \dots, \sigma_4) = (1, 2, 4, 4, 2)$ and the bound is reached at every level.

**Example P8.7.26 (the order of the questions).** For the selector the tree that asks $x_3$ first has the leaves $0, 0, 0, 1, 1, 1, 0, 1$ read in the order of the arguments $(x_3, x_1, x_2)$. The truth table changes with the order because the lexicographic order is taken on the new sequence of variables, while the function is the same.

### Exercises

Exercises 1 and 6 are drills on the definitions. Exercises 2 and 3 test the definitions of cofactor and subfunction, and Exercise 4 counts the trees that are possible. Exercise 5 uses the argument with the cubes on a function other than parity, and Exercise 7 asks for a function that makes every bound on $\sigma_k$ an equality.

1. [10] Let $f = x_1 x_2 \oplus x_3$. Write down the cofactors $f|_{x_1 = 1}$ and $f|_{x_3 = 0}$ and the subfunction $f_{(0,1)}$, and say on which variables $f$ depends.
2. [M20] Show that $f$ depends on $x_i$ if and only if there is an input $x$ with $f(x) \ne f(x \oplus e_i)$, where $e_i$ is the unit vector. How many functions of two variables depend on both? How many functions of three variables depend on all three?
3. [M20] Show that $(f|_{x_i = a})|_{x_j = b} = (f|_{x_j = b})|_{x_i = a}$ for $i \ne j$, that $f|_{x_i = b}$ does not depend on $x_i$, and that $f_{(a_1, \dots, a_k)}$ does not depend on $x_1, \dots, x_k$.
4. [M20] A complete decision tree of depth $n$ asks about every variable once on each path, and the variable asked may depend on the answers so far. How many such trees are there for $n$ variables? Give the numbers for $n = 3$ and $n = 4$, and count those that are ordered.
5. [M22] Let $f = x_1 x_2 \vee x_3$. Show that every decision tree for $f$ has a path through all three variables, find a tree with four leaves, and show that no tree has fewer.
6. [10] Write the leaves of the complete ordered tree of $x_1 x_2 \vee \neg x_1 x_3$ when the variables are asked in the order $x_3, x_1, x_2$.
7. [M25] Find a function of four variables with $\sigma_k(f) = \min(2^k, 2^{2^{4-k}})$ for each $k = 0, \dots, 4$, and conclude that $13$ is the largest value of $\sigma_0 + \dots + \sigma_4$ for four variables.

### Lean

Mathlib has Boolean algebras and the finite types of functions $\{0,1\}^n \to \{0,1\}$, with their cardinality, but no cofactor, no decision tree and no theorem on the leaves of a tree. The Shannon expansion is a statement about values of a function at a point and would be a short case split in Lean; it is not stated in the project yet.

### Notes and history

The expansion of a function in one variable is older than the use that Shannon made of it in 1949 for switching circuits: Boole's *Laws of Thought* of 1854 already develops a function in a variable and its negation. The decision tree as a model of computation, with its depth and its number of leaves as measures of cost, is a standard topic of the complexity of Boolean functions, and the argument with the cubes of the leaves is the simplest of the methods for lower bounds. TAOCP Section 7.1.4 introduces the diagrams through the truth table and the order of the variables.
