---
title: Solutions to Chapter 7
sources: [Vel19, LLM18]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Solutions to Chapter 7: Relations and orders

### Section 7.1: Relations and equivalence relations

**Exercise 7.1-1.** Test each property on a small example. The relation "$a \mid b$" on the positive integers is reflexive, antisymmetric and transitive, but not symmetric ($1 \mid 2$ but $2 \nmid 1$). On the nonzero integers it is reflexive and transitive. It is neither symmetric nor antisymmetric, since $2 \mid -2$ and $-2 \mid 2$ while $2 \ne -2$. The relation $<$ on the reals is transitive. It is not reflexive, not symmetric, and it is antisymmetric only vacuously: $a < b$ and $b < a$ never hold together.

**Exercise 7.1-2.** Group the pairs by the smaller number: the pairs are $(1, k)$ for $k = 1, \dots, 6$ (six pairs), $(2, 2), (2, 4), (2, 6)$ (three), $(3, 3), (3, 6)$ (two), and $(4, 4)$, $(5, 5)$, $(6, 6)$ (three). The total is $6 + 3 + 2 + 3 = 14$.

**Exercise 7.1-3.** Each law comes from a property of divisibility. Reflexive: $n \mid a - a = 0$. Symmetric: if $n \mid a - b$ then $n \mid -(a - b) = b - a$. Transitive: if $n \mid a - b$ and $n \mid b - c$, then $n$ divides the sum $a - c$. For $n = 4$ the classes are $[0] = \{\dots, -4, 0, 4, 8, \dots\}$, $[1] = \{\dots, -3, 1, 5, 9, \dots\}$, $[2] = \{\dots, -2, 2, 6, \dots\}$ and $[3] = \{\dots, -1, 3, 7, \dots\}$.

**Exercise 7.1-4.** Count the free choices. A relation on $\{1, 2, 3\}$ is a subset of the $9$ pairs. A reflexive one contains the $3$ pairs $(i, i)$, and each of the other $6$ pairs is free, so there are $2^6 = 64$. A symmetric one is fixed by its choice on the $3$ diagonal pairs and on the $3$ unordered pairs $\{i, j\}$ with $i \ne j$, so there are $2^{3+3} = 64$. A reflexive and symmetric one has the diagonal fixed, so there are $2^3 = 8$.

**Exercise 7.1-5.** Both sides say that two steps of $R$ can be replaced by one. Here $R \circ R = \{(a, c) : \text{there is } b \text{ with } a \mathrel{R} b \text{ and } b \mathrel{R} c\}$. Let $R$ be transitive and let $(a, c) \in R \circ R$. Then $a \mathrel{R} b \mathrel{R} c$ for some $b$, so $a \mathrel{R} c$ and $(a, c) \in R$. Conversely let $R \circ R \subseteq R$, and let $a \mathrel{R} b$ and $b \mathrel{R} c$. Then $(a, c) \in R \circ R \subseteq R$.

**Exercise 7.1-6.** By Theorem P1.7.12 an equivalence relation is the same as a partition, so list the partitions by the sizes of their blocks. The partitions of $\{1, 2, 3\}$ are $\{1, 2, 3\}$; $\{1\}, \{2, 3\}$; $\{2\}, \{1, 3\}$; $\{3\}, \{1, 2\}$; and $\{1\}, \{2\}, \{3\}$. There are $5$, the Bell number $B_3$.

**Exercise 7.1-7.** A transitive relation that contains $R$ must contain every path of $R$. The relation $R^+$ contains $R$ (paths of length $1$). It is transitive: a path from $a$ to $b$ followed by a path from $b$ to $c$ is a path from $a$ to $c$. Let $S$ be transitive with $R \subseteq S$. By induction on the length $k$ of a path $a = x_0 \mathrel{R} \cdots \mathrel{R} x_k = b$, the pair $(a, b)$ is in $S$: for $k = 1$ it is in $R \subseteq S$, and for $k + 1$ the pair $(a, x_k)$ is in $S$ by the hypothesis and $(x_k, b) \in R \subseteq S$, so $(a, b) \in S$ by transitivity. So $R^+ \subseteq S$. For the given $R$, the element $1$ reaches $2, 3, 4$ (by $1 \to 2 \to 3 \to 4$). Each of $2, 3, 4$ reaches $2, 3, 4$ by the cycle $2 \to 3 \to 4 \to 2$. So $R^+$ has $3 + 3 \cdot 3 = 12$ pairs: $(1, j)$ and $(i, j)$ for $i, j \in \{2, 3, 4\}$.

**Exercise 7.1-8.** Each law holds because $\mathbb Z$ is closed under subtraction and addition. Reflexive: $a - a = 0 \in \mathbb Z$. Symmetric: $b - a = -(a - b)$. Transitive: $a - c = (a - b) + (b - c)$. The class of $a$ is $a + \mathbb Z = \{a + k : k \in \mathbb Z\}$. Each class has exactly one element in the interval $[0, 1)$, namely the fractional part of $a$, so the classes correspond to the points of $[0, 1)$.

**Exercise 7.1-9.** The product must not depend on the representatives. Let $a \equiv a'$ and $b \equiv b' \pmod n$. Then $ab - a'b' = a(b - b') + b'(a - a')$ is a multiple of $n$, so $[ab] = [a'b']$. The table for $n = 4$, with the row for $[a]$ and the column for $[b]$, is

| | $[0]$ | $[1]$ | $[2]$ | $[3]$ |
|---|---|---|---|---|
| $[0]$ | $[0]$ | $[0]$ | $[0]$ | $[0]$ |
| $[1]$ | $[0]$ | $[1]$ | $[2]$ | $[3]$ |
| $[2]$ | $[0]$ | $[2]$ | $[0]$ | $[2]$ |
| $[3]$ | $[0]$ | $[3]$ | $[2]$ | $[1]$ |

**Exercise 7.1-10.** Symmetry is built into $\sim$; the rest comes from $R$. The relation $\sim$ is reflexive since $R$ is, and symmetric by its definition. If $a \sim b$ and $b \sim c$, then $a \mathrel{R} b \mathrel{R} c$ and $c \mathrel{R} b \mathrel{R} a$, so $a \sim c$ by transitivity of $R$. On the classes define $[a] \le [b]$ iff $a \mathrel{R} b$. This does not depend on the representatives: if $a \sim a'$, $b \sim b'$ and $a \mathrel{R} b$, then $a' \mathrel{R} a \mathrel{R} b \mathrel{R} b'$, so $a' \mathrel{R} b'$. It is reflexive and transitive as $R$ is. It is antisymmetric: $[a] \le [b]$ and $[b] \le [a]$ mean $a \mathrel{R} b$ and $b \mathrel{R} a$, that is $a \sim b$, so $[a] = [b]$.

### Section 7.2: Partial orders and total orders

**Exercise 7.2-1.** Divisibility on the positive integers is a partial order and not total ($2$ and $3$ are not comparable). The relation $\le$ on the reals is a total order. Inclusion on the subsets of $\{1, 2\}$ is a partial order and not total, since $\{1\}$ and $\{2\}$ are not comparable. The relation $<$ on the integers is a strict order, not a partial order, since it is not reflexive.

**Exercise 7.2-2.** The covering pairs of the divisors of $12$ are $(1, 2)$, $(1, 3)$, $(2, 4)$, $(2, 6)$, $(3, 6)$, $(4, 12)$ and $(6, 12)$. In $\{2, 3, 4, 6\}$ the minimal elements are $2$ and $3$, since no other element of the set divides them. The maximal elements are $4$ and $6$, since no element of the set is a proper multiple of them.

**Exercise 7.2-3.** Any order in which each number follows its divisors will do, and the usual order $1, 2, \dots, 10$ is one, since $a \mid b$ implies $a \le b$. Another is $1, 2, 4, 8, 3, 6, 9, 5, 10, 7$.

**Exercise 7.2-4.** Leastness compares $m$ with all of $S$, minimality only with smaller elements. Let $m$ be least in $S$. If $s \prec m$ for some $s \in S$, then $m \preceq s$ by leastness and $s \preceq m$, so $s = m$ by antisymmetry, which contradicts $s \prec m$. So $m$ is minimal. If $m'$ is also least, then $m \preceq m'$ and $m' \preceq m$, so $m = m'$. In $\{2, 3, 4, 6\}$ under divisibility, $2$ is minimal and not least, since $2 \nmid 3$.

**Exercise 7.2-5.** Climb upward until finiteness stops the climb. Let $A$ be nonempty and finite. Take $a_1 \in A$. If $a_1$ is not maximal, there is $a_2$ with $a_1 \prec a_2$, and so on. By transitivity $a_i \prec a_j$ for $i < j$, and no element is strictly below itself, so the $a_i$ are all different, and the process stops in a finite set. The last element is maximal.

**Exercise 7.2-6.** The constraints are $a \prec b$, $a \prec c$, $b \prec d$, $c \prec d$, $d \prec e$ and $c \prec f$. Only $a$ is minimal, so the list starts with $a$. The elements $b, c, d, e$ must appear in an order where $b$ and $c$ come before $d$ and $d$ before $e$, which gives the two base orders $bcde$ and $cbde$. The element $f$ goes anywhere after $c$. In $bcde$ there are $3$ places after $c$, and in $cbde$ there are $4$. The total is $3 + 4 = 7$ orders: $abcdef$, $abcdfe$, $abcfde$, $acbdef$, $acbdfe$, $acbfde$ and $acfbde$.

**Exercise 7.2-7.** Split on whether the first coordinates are equal. Let $(a, b) \preceq_{\mathrm{lex}} (a', b')$ and $(a', b') \preceq_{\mathrm{lex}} (a'', b'')$. If $a \prec a'$ or $a' \prec a''$, then $a \prec a''$ (using $a \preceq a' \preceq a''$ with one step strict, by transitivity and antisymmetry), so the first pair is below the third. Otherwise $a = a' = a''$, and $b \preceq b' \preceq b''$ gives $b \preceq b''$.

**Exercise 7.2-8.** Sort the elements by the longest chain below them; each level of that sorting is an antichain. For each element $x$ let $h(x)$ be the number of elements in a longest chain that has $x$ as its largest element. Then $1 \le h(x) \le c$. If $x \prec y$, a longest chain that ends at $x$ extends by $y$, so $h(y) \ge h(x) + 1$. So two elements with the same value of $h$ are not comparable, and each set $H_k = \{x : h(x) = k\}$ is an antichain. The $n$ elements fall into at most $c$ sets $H_1, \dots, H_c$, so one of them has at least $n / c$ elements.

**Exercise 7.2-9.** Both claims rest on one remark: a cycle through transitivity becomes a pair $(a, a)$. Let $R$ be irreflexive and transitive. A cycle $a_1 \mathrel{R} a_2 \mathrel{R} \cdots \mathrel{R} a_k \mathrel{R} a_1$ gives $a_1 \mathrel{R} a_1$ by transitivity, contrary to irreflexivity, so there is no cycle. Such a relation is also asymmetric (if $a \mathrel{R} b$ and $b \mathrel{R} a$ then $a \mathrel{R} a$), so $R$ together with equality is a partial order. For the second claim, let $R$ be the relation "must precede" on a finite set. If $R$ has a total order $<$ that extends it, a cycle would give $a_1 < a_1$, so there is no cycle. Conversely, let $R$ have no cycle. Then $R^+$ is transitive and irreflexive (a pair $a \mathrel{R^+} a$ is a cycle). The relation "$a \mathrel{R^+} b$ or $a = b$" is reflexive and transitive, and antisymmetric, since $a \mathrel{R^+} b$ and $b \mathrel{R^+} a$ would give $a \mathrel{R^+} a$. So it is a partial order, and by the linear extension theorem it extends to a total order, which also extends $R$.

**Exercise 7.2-10.** The first element must be minimal. The constraints are $a \prec c$, $b \prec c$, $b \prec d$. There are $5$ orders: $abcd$, $abdc$, $bacd$, $badc$, $bdac$. Check by hand: if $a$ is first then $b$ is next (the elements $c, d$ need $b$), and then $c, d$ in either order, which gives $2$. If $b$ is first, the remaining $a, c, d$ with $a \prec c$ have $3$ orders ($acd$, $adc$, $dac$). For $n$ elements with no relations every list is allowed, so there are $n!$ linear extensions.

### Section 7.3: Well-founded relations and termination

**Exercise 7.3-1.** Look for an infinite descending chain in each case. For "$<$" on $\mathbb N$, a chain $a_0 > a_1 > \cdots$ cannot be infinite, so it is well-founded. For "$>$" on $\mathbb N$ a descending chain is a sequence with $a_{i+1} > a_i$, such as $0, 1, 2, \dots$, so it is not well-founded. For "$<$" on the non-negative reals it is not well-founded, because of $1 > 1/2 > 1/4 > \cdots$. The relation "proper divisor" is well-founded, since a proper divisor of a positive integer is smaller, so a chain is a descending chain of $\mathbb N$.

**Exercise 7.3-2.** Let $S \subseteq A$ with the relation restricted to $S$. An infinite descending chain in $S$ is an infinite descending chain in $A$, which does not exist.

**Exercise 7.3-3.** The loop is: while $n > 0$, replace $n$ by $n - 3$ or by $n - 1$. The measure is $\mu(n) = \max(n, 0) \in \mathbb N$. In a pass $n \ge 1$, and the new value is at most $n - 1$, so $\mu$ of the new value is at most $n - 1 < n = \mu(n)$. An endless run would give an infinite descending chain in $\mathbb N$, so the loop ends.

**Exercise 7.3-4.** Unfold the rules from the inside out. $A(2, 2) = A(1, A(2, 1))$ and $A(2, 1) = A(1, A(2, 0)) = A(1, 3) = 5$, so $A(2, 2) = A(1, 5) = 7$, which is $2 \cdot 2 + 3$. For $A(3, 2) = A(2, A(3, 1))$ with $A(3, 1) = A(2, A(3, 0)) = A(2, 5) = 13$, so $A(3, 2) = A(2, 13) = 29$, which is $2^5 - 3$.

**Exercise 7.3-5.** Each row follows from the row above by induction on $n$. First, $A(1, 0) = A(0, 1) = 2$, and $A(1, n + 1) = A(0, A(1, n)) = A(1, n) + 1$, so by induction $A(1, n) = n + 2$. Next, $A(2, 0) = A(1, 1) = 3$, and $A(2, n + 1) = A(1, A(2, n)) = A(2, n) + 2$, so by induction $A(2, n) = 2n + 3$.

**Exercise 7.3-6.** Use the length as a measure. If $x$ is a proper prefix of $y$, then $\mathrm{len}(x) < \mathrm{len}(y)$. A descending chain would give an infinite descending chain of lengths in $\mathbb N$, so there is none. The same holds for proper suffixes. (In general, if a map $\mu$ into a well-founded set has $b \prec a \implies \mu(b) < \mu(a)$, then $\prec$ is well-founded.)

**Exercise 7.3-7.** Write $A \times B \times C$ as $(A \times B) \times C$. The lexicographic order on $(A \times B) \times C$ is well-founded by the theorem for two sets, applied to the well-founded sets $A \times B$ (by the same theorem) and $C$. It agrees with the lexicographic order on triples: $((a, b), c)$ is below $((a', b'), c')$ iff $(a, b)$ is lexicographically below $(a', b')$, or the pairs are equal and $c \prec c'$, which is the condition on triples.

**Exercise 7.3-8.** The formula is an induction on $n$, the bound an induction on the pair. For $A(3, n)$: $A(3, 0) = A(2, 1) = 5 = 2^3 - 3$, and $A(3, n + 1) = A(2, A(3, n)) = 2 A(3, n) + 3 = 2(2^{n+3} - 3) + 3 = 2^{n+4} - 3$. For the bound $A(m, n) > n$, use induction on the pair $(m, n)$ in the lexicographic order, which is well-founded. If $m = 0$, $A(0, n) = n + 1 > n$. If $m \ge 1$ and $n = 0$, $A(m, 0) = A(m - 1, 1) > 1 > 0$ by the hypothesis on $(m - 1, 1)$. If $m \ge 1$ and $n \ge 1$, let $k = A(m, n - 1)$. By the hypothesis on $(m, n - 1)$, $k > n - 1$, so $k \ge n$. By the hypothesis on $(m - 1, k)$, $A(m, n) = A(m - 1, k) > k \ge n$.

**Exercise 7.3-9.** Every step goes down in the lexicographic order. A step from $(a, b)$ goes to $(a, b - 1)$ or to $(a - 1, c)$, and both are smaller than $(a, b)$ in that order, which is well-founded on $\mathbb N \times \mathbb N$. So every run is finite. From $(1, 0)$ the only step is to $(0, c)$ for a $c$ that the step chooses, and then $c$ more steps follow. A run of length $1 + c$ exists for each natural $c$, so no bound that depends on the start alone exists.

**Exercise 7.3-10.** One direction takes a minimal counterexample; the other applies induction to the property "no infinite chain starts here". Let $\prec$ be well-founded and let $P$ pass the induction step. If the set of $a$ with $P(a)$ false were nonempty, it would have a minimal element $m$ by Theorem P1.7.39. Then $P(b)$ holds for every $b \prec m$, and the step gives $P(m)$, a contradiction. Conversely, suppose that induction holds for every property. Let $P(a)$ say that no infinite descending chain starts at $a$. Let $a$ be such that $P(b)$ holds for all $b \prec a$. An infinite descending chain $a = a_0 \succ a_1 \succ \cdots$ would have $a_1 \prec a$ with a chain that starts at $a_1$, which contradicts $P(a_1)$. So $P(a)$ holds, hence for all $a$ by induction: no infinite descending chain exists, and $\prec$ is well-founded.
