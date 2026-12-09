---
title: The order of the variables and the size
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
## The order of the variables and the size

### Statement

The reduced diagram of a function is unique once the order of the variables is fixed, but the order is a choice, and it changes the size. This section measures that change. A function can have a diagram of $2m$ nodes in one order and of $2^{m+1} - 2$ in another, so the choice of the order is the main practical question about diagrams. Two things can be done about it: prove that some functions are bad in every order or in some orders, by counting the subfunctions that a diagram must hold, and find the best order of a given function by a search that is much shorter than a trial of all $n!$ orders.

A permutation $\pi$ of $\{1, \dots, n\}$ names the order in which the variables are asked: first $x_{\pi(1)}$, then $x_{\pi(2)}$, and so on. The function $f^{\pi}(y_1, \dots, y_n) = f(x)$ with $y_i = x_{\pi(i)}$ is $f$ with the variables renamed in the order of the questions.

**Definition P8.7.63 (size in an order).** The size $N_\pi(f)$ is the number $N(f^{\pi})$ of internal nodes of the reduced diagram of $f$ when the variables are asked in the order $\pi$. For the identity order it is $N(f)$.

**Example P8.7.64 (a function of pairs).** Let $f = x_1 x_2 \vee x_3 x_4 \vee x_5 x_6$. In the order $1, 2, 3, 4, 5, 6$ the diagram has $6$ nodes, and in the order $1, 3, 5, 2, 4, 6$ it has $14$.

**Example P8.7.65 (a symmetric function).** Let $f$ be the function "at least $2$ of $x_1, \dots, x_4$ are $1$". It is unchanged by any renaming of its variables, so $N_\pi(f)$ is the same number for all $24$ orders, namely $6$, with $\nu_1, \dots, \nu_4 = 1, 2, 2, 1$.

For a set $S$ of variables and a variable $x \notin S$ write $f|_{S = a}$ for the function of the remaining variables obtained by giving the variables of $S$ the values $a \in \{0,1\}^S$.

**Definition P8.7.66 (the cost of a question).** The number $\mu(S, x)$ is the number of different functions among $f|_{S = a}$, $a \in \{0,1\}^S$, that depend on $x$. It is the number of nodes that the variable $x$ gets in a diagram when the variables of $S$ have been asked before it and in any order.

**Example P8.7.67 (two values of $\mu$).** Let $f = x_1 x_3 \vee x_2 x_4$. Then $\mu(\emptyset, x_1) = 1$, since $f$ itself depends on $x_1$. With $S = \{x_1, x_2\}$ the four functions $f|_{S = a}$ are $0$, $x_4$, $x_3$ and $x_3 \vee x_4$ for $a = 00, 01, 10, 11$; the ones that depend on $x_3$ are $x_3$ and $x_3 \vee x_4$, so $\mu(S, x_3) = 2$.

**Example P8.7.68 (a question that gets cheaper).** For the same $f$ and $S = \{x_1, x_2\}$ the variable $x_4$ has $\mu(S, x_4) = 2$, since $x_4$ and $x_3 \vee x_4$ depend on it. For $S = \{x_1, x_3, x_2\}$ the functions $f|_{S = a}$ are $1$ (when $x_1 = x_3 = 1$), $x_4$ (when $x_2 = 1$ and not both $x_1, x_3$ are $1$) and $0$, so $\mu(S, x_4) = 1$. The cost of a variable depends on what was asked before it.

**Lemma P8.7.69 (the size as a sum).** For every order $\pi$,
$$N_\pi(f) = \sum_{k=1}^{n} \mu\bigl(\{x_{\pi(1)}, \dots, x_{\pi(k-1)}\},\ x_{\pi(k)}\bigr).$$

Node: none · Lean: not yet stated

*Proof.* In $f^\pi$ a prefix $a$ of length $k - 1$ gives the function $f|_{S = a'}$ with $S = \{x_{\pi(1)}, \dots, x_{\pi(k-1)}\}$ and $a'$ the matching assignment, and as $a$ runs through all prefixes, $a'$ runs through all assignments of $S$. By the canonical form theorem of Section 7.2 the number of nodes asking the $k$-th variable is the number of different subfunctions of level $k - 1$ that depend on it, which is $\mu(S, x_{\pi(k)})$. Summing over $k$ gives the size. $\square$

The lemma says that the term of the $k$-th question depends on the set of the variables asked before it and not on their order. That is what makes a search over sets possible.

**Algorithm P8.7.70 (the best order).** Input: a truth table of $f$. Output: the least $N_\pi(f)$ and an order that gives it. For each subset $S \subseteq \{1, \dots, n\}$, in the order of increasing $|S|$, put $T(\emptyset) = 0$ and
$$T(S) = \min_{x \in S} \bigl( T(S \setminus \{x\}) + \mu(S \setminus \{x\}, x) \bigr),$$
and remember a variable $x$ that gives the minimum. The answer is $T(\{1, \dots, n\})$, and an order that gives it is read off by following the remembered variables from the full set down to the empty set: the last variable asked is the one remembered at the full set, and so on.

Node: none · Lean: not yet stated

**Theorem P8.7.71 (the best order).** The number $T(\{1, \dots, n\})$ is $\min_\pi N_\pi(f)$, and the order read off gives it. The algorithm computes $\mu$ at most $n 2^{n-1}$ times.

Node: none · Lean: not yet stated

### Proof

*Proof.* For $S$ with $|S| = k$ let $T^*(S)$ be the least value of $\sum_{j=1}^{k} \mu(\{x_{\pi(1)}, \dots, x_{\pi(j-1)}\}, x_{\pi(j)})$ over the orders $\pi$ of the variables of $S$, with the sum taken over the first $k$ questions. The claim $T = T^*$ follows by induction on $k$. For $k = 0$ both are $0$. For $k \ge 1$, an order of $S$ has a last variable $x$, the first $k - 1$ questions are an order of $S \setminus \{x\}$, and by the lemma the last question costs $\mu(S \setminus \{x\}, x)$ whatever the order of the first $k - 1$. So for a fixed last variable $x$ the least total is $T^*(S \setminus \{x\}) + \mu(S \setminus \{x\}, x)$, and the minimum over $x \in S$ is $T^*(S)$. For $S = \{1, \dots, n\}$ the lemma shows that the sum is $N_\pi(f)$, so $T$ is the least size. The chosen variables give a last variable at each stage and so build an order that reaches the minimum. The pairs $(S, x)$ with $x \in S$ number $\sum_k k \binom{n}{k} = n 2^{n-1}$. $\square$

For $n = 10$ the algorithm uses $5120$ values of $\mu$ against $10! = 3628800$ orders; for $n = 20$ it is $10485760$ against $2432902008176640000$. For $n = 4$ it does not help ($32$ against $24$), and it needs the truth table, of size $2^n$, so it is a method for functions with a modest number of variables. The result is checked in Exercise 4 on the function of the examples.

The other half of the study is the lower bound: a function that needs many nodes in a given order.

**Theorem P8.7.72 (lower bound by subfunctions).** Fix an order of the variables, let $0 \le k \le n$, and let $A \subseteq \{0,1\}^k$ be a set of prefixes such that the functions $f_a$, $a \in A$, are not constant and are pairwise different. Then the reduced diagram of $f$ has at least $|A|$ internal nodes.

Node: none · Lean: not yet stated

The reason is that the diagram must hold every one of these functions as the function of a node. *Proof.* By the walk lemma of Section 7.2 each $a \in A$ gives a node $w_a$ with $f_{w_a} = f_a$. Since the functions $f_a$ differ, the nodes $w_a$ differ. A terminal computes a constant, and $f_a$ is not a constant, so $w_a$ is internal. $\square$


**Corollary P8.7.73 (a family that is bad in one order).** Let $f_m = x_1 y_1 \vee x_2 y_2 \vee \dots \vee x_m y_m$ on $2m$ variables.

(a) In the order $x_1, y_1, x_2, y_2, \dots, x_m, y_m$ the diagram has $2m$ nodes.

(b) In the order $x_1, \dots, x_m, y_1, \dots, y_m$ it has exactly $2^{m+1} - 2$ nodes.

Node: none · Lean: not yet stated

*Proof.* (a) After a prefix of $2i - 2$ questions, either some pair $x_j = y_j = 1$ has been seen, and the function is the constant $1$, or not, and the function is $g_i = x_i y_i \vee \dots \vee x_m y_m$. This is the only nonconstant subfunction, and it depends on $x_i$, so there is one node for $x_i$. After the prefix of $2i - 1$ questions with the pair unseen, $x_i = 0$ leaves $g_{i+1}$, which does not depend on $y_i$, and $x_i = 1$ leaves $y_i \vee g_{i+1}$, which does; so the variable $y_i$ has one node. The constant $0$ at the end, $g_{m+1} = 0$, is a terminal. The total is $2m$.

(b) For $x_k$ with $1 \le k \le m$, a prefix is $a = (a_1, \dots, a_{k-1})$, and $f_a = \bigvee_{i < k} a_i y_i \vee \bigvee_{i \ge k} x_i y_i$. Different $a$ give different functions, since the coefficient of $y_i$ in the first part is $a_i$, and each depends on $x_k$: setting $y_k = 1$ and all other $y_i = 0$ turns $f_a$ into $x_k$. So $\mu = 2^{k-1}$ for $x_k$, and the $x$'s give $2^m - 1$ nodes. For $y_j$, a prefix is $(a, b)$ with $a \in \{0,1\}^m$ and $b \in \{0,1\}^{j-1}$, and the function is $c \vee \bigvee_{i \ge j} a_i y_i$ with $c = \bigvee_{i<j} a_i b_i$. If $c = 1$ it is constant; if $c = 0$ and $a_j = 0$ it does not depend on $y_j$; if $c = 0$ and $a_j = 1$ it depends on $y_j$, and it is determined by the tail $(a_{j+1}, \dots, a_m)$, and different tails give different functions. So $y_j$ has $2^{m-j}$ nodes, and the $y$'s give $2^m - 1$. The total is $2^{m+1} - 2$. $\square$

The values for $m = 1, \dots, 5$ are $2, 4, 6, 8, 10$ against $2, 6, 14, 30, 62$.

**Example P8.7.74 (the equality of two numbers).** Let $e_n = [x_1 \dots x_n = y_1 \dots y_n]$, true when the two bit strings are equal. In the order $x_1, y_1, \dots, x_n, y_n$ the diagram has $3n$ nodes, and in the order $x_1, \dots, x_n, y_1, \dots, y_n$ it has $3 \cdot 2^n - 3$. For interleaved questions, the only nonconstant subfunctions after $i - 1$ pairs are $E_i$, the equality of the remaining pairs, which depends on $x_i$ and gives $1$ node; after $x_i = b$ the functions are $[y_i = b] \wedge E_{i+1}$, two of them, both depending on $y_i$. That is $3$ nodes per pair. For the separated order the $x$ levels have $2^{k-1}$ nodes, since each prefix gives a different function, and the $y_j$ level has $2^{n-j+1}$: the prefix $(a, b)$ with $b = (a_1, \dots, a_{j-1})$ gives $[(a_j, \dots, a_n) = (y_j, \dots, y_n)]$, one function for each tail, and all other prefixes give $0$. The sum is $(2^n - 1) + (2^{n+1} - 2)$.

| $n$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| interleaved, $3n$ | 3 | 6 | 9 | 12 | 15 |
| separated, $3 \cdot 2^n - 3$ | 3 | 9 | 21 | 45 | 93 |

**Example P8.7.75 (the multiplexer).** Let $\mathrm{mux}_k(s_1, \dots, s_k, d_0, \dots, d_{2^k - 1}) = d_s$, where $s$ is the number with the binary digits $s_1 \dots s_k$. Asking the selectors first gives a diagram with $2^{k+1} - 1$ nodes: $2^{j-1}$ nodes for $s_j$, and for each of the $2^k$ values of $s$ the one-variable function $d_s$, a node of its own. Asking the data first is bad: after all $2^k$ data bits are fixed the subfunction of the selectors is $s \mapsto d_s$, which is different for different data, and nonconstant except for two data vectors. By the lower bound theorem with the prefix length $2^k$ and $|A| = 2^{2^k} - 2$, the diagram has at least $2^{2^k} - 2$ nodes. The exact size is $2^{2^k + 1} - 3$. The data bit $d_i$ gets $2^i$ nodes, since different prefixes of data give different functions, told apart by the selector value of a bit where they differ, and all of them depend on $d_i$. After the data every function of the selectors occurs, so $s_j$ gets $2^{2^{k-j+1}} - 2^{2^{k-j}}$ nodes, the functions of $s_j, \dots, s_k$ that depend on $s_j$. The data levels add up to $2^{2^k} - 1$ and the selector levels to $2^{2^k} - 2$.

| $k$ | selectors first, $2^{k+1} - 1$ | data first, $2^{2^k + 1} - 3$ | lower bound $2^{2^k} - 2$ |
|---|---|---|---|
| 1 | 3 | 5 | 2 |
| 2 | 7 | 29 | 14 |
| 3 | 15 | 509 | 254 |

The best order of a function is a property of the function, and the examples show that the choice can turn a diagram that fits in a few words into one that does not fit in memory: for $k = 5$ the selectors-first diagram has $63$ nodes, and the data-first diagram has at least $2^{32} - 2$.

The functions met so far are bad in some orders and good in others. The sum of the bits gives the other kind of lower bound, one that holds for every order at once, because the function forgets which variables were asked and remembers only how many of them were $1$.

**Theorem P8.7.76 (the width for the sum of bits).** Let $0 \le k \le n$ and let $E_{n,k} = [x_1 + \dots + x_n = k]$. In every order of the variables the reduced diagram of $E_{n,k}$ has as many nodes of the $j$-th variable asked as there are pairs $(i, z)$ with $i + z = j - 1$, $0 \le i \le k$ and $0 \le z \le n - k$, and it has $(k + 1)(n - k + 1) - 1$ internal nodes in all. For $k = \lfloor n/2 \rfloor$ the widest level has $\lfloor n/2 \rfloor + 1$ nodes and the size is $\lfloor (n + 2)^2 / 4 \rfloor - 1$, whatever the order.

Node: none · Lean: not yet stated

*Proof.* Fix the order and let $1 \le j \le n$. A prefix of length $j - 1$ with $i$ ones and $z = j - 1 - i$ zeros leaves the function "exactly $k - i$ of the remaining $m = n - j + 1$ variables are $1$". If $i > k$ or $z > n - k$ it is the constant $0$. Otherwise $r = k - i$ satisfies $0 \le r \le m$, and the function is not constant and depends on every remaining variable: changing one variable of an input with exactly $r$ ones, which exists, changes the count. Different values of $r$ give different functions, since they are true at different numbers of ones. So by Lemma P8.7.69 the nodes of the $j$-th variable correspond to the values of $i$ with $0 \le i \le k$ and $0 \le j - 1 - i \le n - k$, which are the pairs of the statement. Every pair $(i, z)$ in the box $0 \le i \le k$, $0 \le z \le n - k$ occurs at the level $j = i + z + 1$, except the corner $(k, n - k)$, which would need $j = n + 1$. The box has $(k + 1)(n - k + 1)$ pairs, and removing the corner gives the total. For $k = \lfloor n/2 \rfloor$ the diagonal $i + z = k$ meets the box in $\min(k, n - k) + 1 = \lfloor n/2 \rfloor + 1$ pairs, the most that any diagonal does, and $(k + 1)(n - k + 1) = \lfloor (n+2)/2 \rfloor \lceil (n+2)/2 \rceil = \lfloor (n + 2)^2/4 \rfloor$. $\square$

For $k = \lfloor n/2 \rfloor$ and $n = 1, \dots, 8$ the sizes are $1, 3, 5, 8, 11, 15, 19, 24$, and for $n = 8$ the levels have $1, 2, 3, 4, 5, 4, 3, 2$ nodes. No order helps: the size grows like $n^2/4$, far below the $2^n$ of a truth table, but it can never be brought down to the linear size of the parity, although both functions are symmetric.

### Examples

**Example P8.7.77 (the algorithm on a small function).** Let $f = x_1 x_3 \vee x_2 x_4$. The costs along the order $x_1, x_3, x_2, x_4$ are $\mu(\emptyset, x_1) = 1$, $\mu(\{x_1\}, x_3) = 1$, $\mu(\{x_1, x_3\}, x_2) = 1$ and $\mu(\{x_1, x_3, x_2\}, x_4) = 1$, so $N_\pi(f) = 4$. Of the $24$ orders, $8$ give $4$ and $16$ give $6$, and $T$ computes the minimum $4$.

**Example P8.7.78 (an order that does not matter).** Renaming the variables of the parity of $n$ variables gives the same function, so all orders have the same size, and by Section 7.2 it is $2n - 1$, with $\nu_1 = 1$ and $\nu_k = 2$ for $k \ge 2$ (Example P8.7.42). The parity has no bad order and no good one.

### Exercises

Exercise 1 is a direct count of the costs $\mu$ and Exercise 4 a hand run of the search; start with them. Exercises 2 and 3 treat symmetric functions, whose size does not depend on the order, and extend the counting in the proof of the theorem on the sum of bits. Exercise 5 is a lower bound that holds in every order, proved one variable at a time, and Exercises 6 and 7 compare the bounds and the cost of the search with the number of orders.

1. [10] Let $f = x_1 x_2 \vee x_3 x_4$. Find the four costs $\mu$ along the order $x_1, x_3, x_2, x_4$ and the size $N_\pi(f)$, and compare it with the size in the order $x_1, x_2, x_3, x_4$.
2. [M20] Let $f$ be symmetric, that is unchanged by every renaming of its variables. Show that $\nu_k(f) \le k$ in every order, so that $N_\pi(f) \le n(n+1)/2$, and that the largest size of a symmetric function of three variables is $5$.
3. [M22] Let $1 \le t \le n$ and let $f$ be the function "at least $t$ of $x_1, \dots, x_n$ are $1$". Show that $N_\pi(f) = t(n - t + 1)$ for every order $\pi$, and check the value $6$ of Example P8.7.65.
4. [M20] Run the algorithm for the best order on $f = x_1 x_3 \vee x_2 x_4$: list $T(S)$ for all $S$ with $|S| \le 2$ and give the best size.
5. [M25] Show that every order of the six variables of $\mathrm{mux}_2$ gives a diagram with at least $7$ nodes, so that the selectors-first orders are the best ones.
6. [M22] Show that $N_\pi(f) \le 2^n - 1$ for all $f$ and $\pi$, and that equality fails for $n = 3$.
7. [10] How many values of $\mu$ does the best order algorithm compute for $n = 6$, and how many orders are there?

### Lean

Mathlib has permutations of a finite type, `Equiv.Perm`, and `Fintype.card_perm` states that their number is the factorial of the size of the type, which gives the count $n!$ of the orders. The search of Algorithm P8.7.70 runs over the subsets, and their number $2^n$ is `Finset.card_powerset`; the count $n 2^{n-1}$ of the values of $\mu$ in Theorem P8.7.71 is the identity $\sum_k k \binom{n}{k} = n 2^{n-1}$, which Mathlib states as `Nat.sum_range_mul_choose`. It has no decision diagram, no reduced form and no size of a function in an order, so the statements of this section, among them the theorem on the sum of bits, are not stated in the project.

### Notes and history

That the order of the variables decides the size, with the family of pairs and the equality of two numbers as the standard witnesses, was clear from the first papers on diagrams; Bryant's paper of 1986 stresses that the size of a diagram depends strongly on the order. The search over the subsets for the best order is a dynamic program over subsets, published for diagrams by Friedman and Supowit in 1990. TAOCP Section 7.1.4 treats the effect of the order, where the effect of the order is worked out for similar families.
