---
title: Counting bounds on cost and depth
follows: "7.1.2"
sources: [CrHa11, Knu11]
requires: [P1, P2, P8.1, P8.2, P8.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Counting bounds on cost and depth

### Statement

The table of Section 8.1 shows that three variables never need more than four steps. How does the worst case grow with the number of variables? Two things can be said without finding the cost of any single function: a simple construction gives every function a chain of at most about $2^n$ steps, and a count of chains shows that most functions need about $2^n/n$ steps at least. The count is Shannon's idea, and it proves that hard functions exist without naming a single one of them.

Write $C_n = \max C(f)$ and $D_n = \max D(f)$, the maxima over all $2^{2^n}$ functions of $n$ variables. By the table of Section 8.1, $C_2 = 1$, $C_3 = 4$, $D_2 = 1$ and $D_3 = 3$. That the maxima are finite is the content of the first two theorems, which build a chain for an arbitrary function.

The obvious chain computes the function from its truth table, as a disjunction of the minterms of its true points. The minterm $m_a = x_1^{a_1} \cdots x_n^{a_n}$ of a point $a$, with $x^1 = x$ and $x^0 = \bar x$ (Definition P8.6.31), is $1$ at the point $a$ and nowhere else, so a function with $t$ true points is the disjunction of their $t$ minterms, its canonical disjunctive form (Theorem P8.6.34).

**Theorem P8.8.25 (the bound by minterms).** Let $n \ge 2$ and let $f$ be a function of $n$ variables that is not constant. Let $t$ be the smaller of the number of points with $f = 1$ and the number with $f = 0$. Then $C(f) \le nt - 1$ and $D(f) \le \lceil \log_2 n \rceil + \lceil \log_2 t \rceil$. In particular $C_n \le n2^{n-1} - 1$ and $D_n \le n - 1 + \lceil \log_2 n \rceil$.

Node: none · Lean: not yet stated

The costly part is the minterms, and most of the proof is to show that the signs of the literals cost nothing.

*Proof.* Assume first that $f$ has $t \le 2^{n-1}$ true points, and let them be $a^{(1)}, \dots, a^{(t)}$. The minterm for $a$ is built from any binary tree with $n$ leaves, the leaves being the variables: each inner node is a conjunction, except that a child that is a leaf $x_s$ enters with the sign that the minterm needs, that is as $x_s$ if $a_s = 1$ and as $\bar x_s$ if $a_s = 0$. A conjunction in which one or both arguments are complemented is one operation, among $\wedge$, $p \wedge \bar q$, $\bar p \wedge q$ and $\overline{p \vee q}$. A binary tree with $n$ leaves has $n - 1$ inner nodes, so the minterm costs $n - 1$ steps, and the tree can be chosen with depth $\lceil \log_2 n \rceil$. Then join the $t$ minterms by a balanced tree of $t - 1$ disjunctions, of depth $\lceil \log_2 t \rceil$. The chain has $t(n-1) + (t - 1) = nt - 1$ steps, it ends in a step since $nt - 1 \ge 1$, and its depth is $\lceil \log_2 n \rceil + \lceil \log_2 t \rceil$. Distinct minterms are distinct functions, so the arguments of each disjunction are different nodes.

If $f$ has more than $2^{n-1}$ true points, then $\bar f$ has $t < 2^{n-1}$ of them. The chain just described computes $\bar f$ and ends in a step, so replacing the operation of that step by its complement, as in the lemma on complements of Section 8.1, gives a chain for $f$ of the same length and depth. The bounds on $C_n$ and $D_n$ follow with $t \le 2^{n-1}$, and a constant function costs one step and has depth one, which is below both bounds. $\square$

**Example P8.8.26 (four variables).** The function $f = x_1 \oplus x_2 \oplus x_3 \oplus x_4$ has $t = 8$ true points. The theorem gives $C(f) \le 4 \cdot 8 - 1 = 31$ and $D(f) \le 2 + 3 = 5$, but the chains of Section 8.1 have $3$ steps and depth $2$. So the bound is far from the truth for a function with structure, and the point of the next theorem is to do better for all functions at once.

**Example P8.8.27 (a minterm).** For $n = 3$ and the point $a = 101$ the minterm is $x_1 \wedge \bar x_2 \wedge x_3$. The tree with the leaves $x_1, x_2$ joined first has the steps $u = x_1 \wedge \bar x_2$ and $v = u \wedge x_3$, so $2 = n - 1$ steps, and $v$ has the table $00000100$.

The minterms share nothing, and the cost $n$ per true point is what makes the bound weak. A chain can also use a function in two ways, as the multiplexer does: the value of $f$ is $f_0$ when $x_n = 0$ and $f_1$ when $x_n = 1$, where $f_b$ is the restriction $f|_{x_n = b}$ of Definition P8.6.11, a function of $n - 1$ variables, and this is the Shannon expansion of Theorem P8.6.14.

**Theorem P8.8.28 (Shannon's recursion).** For $n \ge 2$, $C_n \le 2^n - 3$ and $D_n \le 2n - 3$. More precisely, for each $f$ of $n \ge 3$ variables, $C(f) \le C(f_0) + C(f_1) + 3$ and $D(f) \le \max(D(f_0), D(f_1)) + 2$, where $f_0, f_1$ are the functions of $x_1, \dots, x_{n-1}$ with $f = \bar x_n f_0 \vee x_n f_1$.

Node: none · Lean: not yet stated

The recursion is the multiplexer: three steps put two subfunctions together, and the subfunctions have one variable less.

*Proof.* The identity $f = (f_0 \wedge \bar x_n) \vee (x_n \wedge f_1)$ holds pointwise: at a point with $a_n = 0$ the second term is $0$ and the first is $f_0(a) = f(a)$, and at a point with $a_n = 1$ the first term is $0$ and the second is $f(a)$. Take a chain on the inputs $x_1, \dots, x_n$ that computes $f_0$ and one that computes $f_1$, and append them, so that their steps do not use $x_n$. Add $u = f_0 \wedge \bar x_n$, $v = x_n \wedge f_1$ and $u \vee v$. These are three steps, the arguments of each are two different nodes, and $f_0$ and $f_1$ are nodes of the chain, or variables, if they have no step. The depth of $u$ and $v$ is at most $1 + \max(D(f_0), D(f_1))$ and that of $u \vee v$ is one more. So the two inequalities hold.

For the bounds, $C_2 = 1 = 2^2 - 3$ and $D_2 = 1 = 2 \cdot 2 - 3$ by the table of Section 8.1. If $C_{n-1} \le 2^{n-1} - 3$, then $C(f) \le 2(2^{n-1} - 3) + 3 = 2^n - 3$. If $D_{n-1} \le 2(n-1) - 3$, then $D(f) \le 2(n-1) - 3 + 2 = 2n - 3$. $\square$

**Example P8.8.29 (three variables).** The theorem gives $C_3 \le 5$ and $D_3 \le 3$, while the exact values are $C_3 = 4$ and $D_3 = 3$. The recursion is therefore exact for the depth and one step too generous for the cost. Applying it to the majority function, with $f_0 = x_1 \wedge x_2$ and $f_1 = x_1 \vee x_2$, gives the chain $x_4 = x_1 \wedge x_2$, $x_5 = x_1 \vee x_2$, $x_6 = x_4 \wedge \bar x_3$, $x_7 = x_3 \wedge x_5$, $x_8 = x_6 \vee x_7$, of $5$ steps, against the $4$ steps of the chain found in Section 8.1.

**Example P8.8.30 (the recursion for every function).** Every function of $4$ variables is computed by a chain of at most $13$ steps built by the recursion, which compares with the $31$ steps of the bound by minterms, and the numbers for $n = 5, 6, 7, 8$ are $29, 61, 125, 253$. Starting the recursion from the exact value $C_3 = 4$ instead of from $C_2 = 1$ gives $C_4 \le 2 \cdot 4 + 3 = 11$.

Both constructions give a chain of order $2^n$ steps, and the remaining question is whether some function really needs that many. The count below shows that most functions need at least a constant fraction of $2^n/n$ steps, which leaves a gap of a factor $n$ between the two.

### Proof

A short chain is a short list of choices, so there are not many of them. Count the chains with $r$ steps on $n$ inputs. At step $i$, the first $n + i - 1$ nodes are available, and a step is a choice of two different nodes and one of the $16$ operations.

**Theorem P8.8.31 (the number of functions of small cost).** Let $n \ge 2$, $r \ge 0$, and let $N_n(r)$ be the number of functions of $n$ variables with $C(f) \le r$. Then
$$N_n(r) \le (n + r) \prod_{i=1}^{r} 16 \binom{n + i - 1}{2} \le (n+r)\bigl(8(n+r)^2\bigr)^r.$$
Hence if the right side is less than $2^{2^n}$, then $C_n > r$.

Node: none · Lean: not yet stated

The argument has two moves: a function of small cost is a node of some chain with exactly $r$ steps, and the number of such chains is a product that grows only like a power of $r$ to the power $r$, while the number of functions is double exponential in $n$.

*Proof.* Order the two arguments of a step by index, since all sixteen operations are allowed, so a step is described by a pair $j < k$ of earlier nodes and an operation. At step $i$ there are $n + i - 1$ earlier nodes, hence $\binom{n+i-1}{2}$ pairs and $16 \binom{n+i-1}{2}$ choices, and the number of chains with $r$ steps is at most the product $B_r$ of these over $i = 1, \dots, r$. A function $f$ with $C(f) = s \le r$ is computed at a node of a chain with $s$ steps. Append $r - s$ steps $x_1 \wedge x_2$, and $f$ is still a node of a chain with exactly $r$ steps. So $f$ is determined by a pair of a chain from the list and one of its $n + r$ nodes, and $N_n(r) \le (n + r) B_r$. For the second inequality, $16\binom{m}{2} = 8m(m-1) \le 8m^2 \le 8(n+r)^2$ for $m = n + i - 1 \le n + r$. If $(n + r)B_r < 2^{2^n}$, then fewer than $2^{2^n}$ functions have cost at most $r$, so some function has cost more than $r$. $\square$

**Example P8.8.32 (the first values).** For $n = 4$ and $r = 1$ the bound is $5 \cdot 16 \cdot 6 = 480$, which is less than $65536$, so some function of four variables needs at least two steps. With the exact product the theorem gives $C_5 > 3$, $C_6 > 6$, $C_8 > 22$, $C_{10} > 74$ and $C_{12} > 247$. For $n = 5$ this is $C_5 \ge 4$, no more than the support theorem of Section 8.1 gives for a function that depends on all five variables, and from $n = 6$ on the count is stronger. Against these, the recursion gives $C_n \le 29, 61, 253, 1021, 4093$ for $n = 5, 6, 8, 10, 12$. At $n = 12$ the upper bound is about $16$ times the lower bound, and the next theorem gives a lower bound in closed form.

**Example P8.8.33 (why the count is weak for small $n$).** For $n = 3$ the bound with $r = 4$ is $7 \cdot 48 \cdot 96 \cdot 160 \cdot 240 = 1\,238\,630\,400$, much larger than $256$, so the count cannot show that a function of three variables needs four steps. The exhaustive search of Section 8.1 does. The count first beats the support theorem at $n = 6$, where it gives $C_6 \ge 7$ against $C_6 \ge 5$.

**Theorem P8.8.34 (most functions are expensive).** For $n \ge 3$ some function of $n$ variables has $C(f) > 2^n/(4n)$. For $n \ge 4$, at most a fraction $2^{-2^{n-2}}$ of all functions of $n$ variables have $C(f) \le 2^n/(4n)$.

Node: none · Lean: not yet stated

The first claim is an arithmetic consequence of the previous theorem with $r = \lfloor 2^n/(4n) \rfloor$, and the substance of the proof is that this $r$ is small enough for $n + r$ to be below $2^{n-1}$.

*Proof.* Let $r = \lfloor 2^n/(4n) \rfloor$ and use $\log$ for $\log_2$. First, $n \le \tfrac56 2^{n-1}$ for $n \ge 3$: it holds for $n = 3$ since $3 \le 10/3$, and $n + 1 \le 2n \le 2 \cdot \tfrac56 2^{n-1}$ passes it from $n$ to $n + 1$. Since $r \le 2^n/(4n) \le 2^n/12 = 2^{n-1}/6$, this gives $n + r \le 2^{n-1}$. Hence $\log(8(n+r)^2) = 3 + 2\log(n+r) \le 2n + 1$ and
$$\log\bigl((n + r)B_r\bigr) \le (n - 1) + r(2n + 1) \le n - 1 + 2^{n-1} + \frac{2^n}{4n}.$$
The right side is less than $2^n$, because $n - 1 + 2^n/(4n) < n + 2^{n-1}/6 \le 2^{n-1}$. So $N_n(r) < 2^{2^n}$, some function has cost greater than $r$, that is at least $r + 1$, and $r + 1 > 2^n/(4n)$.

For the fraction, let $n \ge 4$. Then $2^n/(4n) = 2^{n-2}/n \le 2^{n-4}$ and $n - 1 \le 3 \cdot 2^{n-4}$, so $n - 1 + 2^n/(4n) \le 2^{n-2}$. Hence $\log N_n(r) \le 2^{n-1} + 2^{n-2} = 2^n - 2^{n-2}$, and $N_n(r)/2^{2^n} \le 2^{-2^{n-2}}$. $\square$

**Example P8.8.35 (what the theorem says about ten variables).** For $n = 10$ the bound is $2^{10}/40 = 25.6$, so some function of ten variables needs at least $26$ steps, against the sharper $75$ from the exact product and the upper bound $1021$. The fraction of functions with at most $25$ steps is at most $2^{-256}$.

**Example P8.8.36 (an existence proof without a witness).** The proof gives no hint of which functions are expensive. For every explicit family of functions the best lower bounds on $C$ known for chains of this kind are linear in $n$, far below $2^n/(4n)$, so the counting argument is the only source of functions that are provably this expensive.

Depth can be counted in the same way. A function of depth at most $d$ is the value of a tree, and a tree has a fixed number of shapes.

**Theorem P8.8.37 (depth by counting).** Let $n \ge 2$. If $(16n)^{2^d} < 2^{2^n}$, then some function of $n$ variables has $D(f) > d$. Hence $D_n \ge n - \log_2 \log_2 (16n)$.

Node: none · Lean: not yet stated

*Proof.* A function with $D(f) \le d$ is the value of a node of depth at most $d$ in a chain. Unfold that node: a node is its operation applied to two nodes of smaller depth, so the unfolded tree has depth at most $d$, its leaves are variables and its inner nodes are operations. Make the tree complete: wherever a leaf or a subtree has depth less than needed, replace it by the operation $p$ (which returns its first argument) applied to two copies of it. The result is a complete binary tree of depth $d$ with $2^d$ leaves and $2^d - 1$ inner nodes, labelled by variables and operations, and it has the same value. The number of labelled complete trees is $n^{2^d} 16^{2^d - 1} \le (16n)^{2^d}$. Each function of depth at most $d$ is the value of at least one such tree, so there are at most $(16n)^{2^d}$ of them. If this is less than $2^{2^n}$, some function has depth more than $d$.

For the second claim, the case $n = 2$ is empty, since $2 - \log_2 \log_2 32 = 2 - \log_2 5 < 0$. For $n \ge 3$, $2^n > \log_2(16n)$, so there is a largest integer $d \ge 0$ with $2^d < 2^n / \log_2(16n)$. Then $(16n)^{2^d} < 2^{2^n}$, because $2^d \log_2(16n) < 2^n$, and hence $D_n > d$. By the choice of $d$, $2^{d+1} \ge 2^n/\log_2(16n)$, that is $d + 1 \ge n - \log_2\log_2(16n)$. So $D_n \ge d + 1 \ge n - \log_2 \log_2 (16n)$. $\square$

**Example P8.8.38 (ten variables).** For $n = 10$ and $d = 7$ the condition reads $160^{128} < 2^{1024}$, which is true since $128 \cdot \log_2 160 \approx 937.2$, so some function of ten variables has depth at least $8$. The theorems give $8 \le D_{10} \le 9 + 4 = 13$ for the depth, a narrow range compared to the range for the cost.

**Example P8.8.39 (the bound is nearly $n$).** The depth of the worst function is within about $\log_2 n$ of $n$, in the sense that $n - \log_2\log_2(16n) \le D_n \le n - 1 + \lceil \log_2 n \rceil$. A depth near $n$ means that these functions have chains only a little better than computing the variables one at a time, even with unlimited parallelism.

### Examples

**Example P8.8.40 (the three bounds for $n = 6$).** The bound by minterms is $6 \cdot 32 - 1 = 191$, the recursion gives $61$ and the count shows that some function needs at least $7$ steps: $7 \le C_6 \le 61$. The upper bound $61$ is about $9$ times the lower bound $7$.

**Example P8.8.41 (the counting bound for depth at $n = 8$).** The condition $(16n)^{2^d} < 2^{2^n}$ holds for $n = 8$ exactly when $d \le 5$, since $128^{32} = 2^{224} < 2^{256} \le 128^{64}$. So some function of eight variables has depth at least $6$, while the upper bound of the recursion is $13$ and that of the minterms is $10$.

### Exercises

Exercises 1 to 3 are for the constructions, Exercises 4 to 6 go through the counting arguments for particular $n$, and Exercise 7 compares the two upper bounds on depth.

1. [10] Give the bounds on $C_n$ of the theorem on minterms and of the recursion for $n = 5$ and $n = 7$.
2. [M20] Show that for the parity $x_1 \oplus \dots \oplus x_n$ the construction by minterms gives a chain of $n2^{n-1} - 1$ steps, while the cost of parity is $n - 1$.
3. [M20] Show that $C(f) \le 2^{n-m} C_m + 3(2^{n-m} - 1)$ for each function $f$ of $n$ variables and $2 \le m < n$, by expanding $f$ in the last $n - m$ variables.
4. [M20] Compute the number of chains of one step on $n = 3$ inputs and the bound $(n + r)B_r$ for $r = 1$. How many functions of three variables have cost at most one? Compare.
5. [M20] Show that some function of $n = 8$ variables has depth at least $6$.
6. [M20] Find the least $n$ for which the theorem on depth by counting shows that some function of $n$ variables has depth at least $5$.
7. [M15] Compare the bounds $2n - 3$ and $n - 1 + \lceil \log_2 n \rceil$ on $D_n$ for $2 \le n \le 8$. For which $n$ is each the smaller, and for which are they equal?

### Lean

The number $2^{2^n}$ of functions that every count in this section compares against is Theorem P8.6.4, which Mathlib gives as `Fintype.card_fun` together with `Fintype.card_bool`. Neither Mathlib nor the project has Boolean chains, so the theorems of this section are not stated.

### Notes and history

Shannon proved in 1949 that most switching functions need circuits of about $2^n/n$ elements, and the bound of this section is his argument with the constants of a chain of binary operations. Lupanov showed in 1958 that every function can be computed with about $2^n/n$ elements over the basis of conjunction, disjunction and complement, so the counting bound is the truth up to lower order terms; the recursion proved here costs about $2^n$ and is weaker by a factor of order $n$. The depth bound by counting has the same origin, and the constants differ from those of the standard treatments.
