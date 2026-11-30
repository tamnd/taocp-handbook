---
title: Sums and products
follows: "1.2.3"
nodes: [TAP5K3XRDB, TA229MTBV7, TA6XKFMSAA, TAT0EPRN7R, TARPT5ZEHK, TABDYK947N, TA09P1QYVS, TAS2J49EG5, TAP3JGY2XE, TA05RYNQEA, TAK6H7XXM8, TA745K9V0X, TAQS8MZ2E4, TA1ZHGJJ22, TA002PWA11, TA4DR5SCA3, TATAK9SZM9, TADNS4HBGD, TAX4BE9YWF, TA1PQTX9YZ, TA542PET6X, TAMFDQ9WXX]
sources: []
reads_with: []
requires: [P1, P2, P7, C1.1.2.1]
level: core
kind: companion
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Sums and products

### Overview

Section 1.2.3 of TAOCP sets up the notation for sums and products. A sum $\sum_{R(j)} a_j$ runs over all integers $j$ that satisfy a relation $R(j)$, so the limits of a sum can be any condition, not only a pair of end points. The section gives four rules for working with such sums: the distributive law, the change of the index variable, the interchange of two sums, and the splitting or merging of the domain. It uses the rules to derive the sum of a geometric progression and of an arithmetic progression, and the identity of eq. 1.2.3(13) for a double sum with $j \le i$. It then introduces the bracket $[\text{statement}]$, which is $1$ for a true statement and $0$ for a false one, and shows that the bracket makes the four rules mechanical. It ends with the Kronecker delta, the product notation, and sums in several indices at once. The section uses induction (Section 1.2.1) only for the remarks on the exercises, and it uses real numbers (Section 1.2.2) for the infinite sums.

### The ideas

**A sum is a function of a set.** The symbol $\sum_{R(j)} a_j$ means: find the set of integers $j$ for which the relation $R(j)$ holds, and add the numbers $a_j$ for these $j$. The order does not matter. The sum of an empty set is $0$. When the set is infinite, the definition uses limits, and then some rules need care.

**Four rules do most of the work.** To distribute, multiply each term of one sum with each term of the other. To change the index, rename it or replace $j$ by $c \pm j$. To interchange, add the same array of terms by columns instead of by rows. To change the domain, split a range into parts or merge two ranges, and correct for the terms that lie in both. Each rule is a fact about adding a finite list of numbers in a different order or in groups.

**The manipulation is a method of discovery.** The book proves the sum of a geometric progression by writing the sum twice in two forms, not by induction, and the same idea gives the sum of an arithmetic progression. The point is that a person who does not know the formula can find it. C1 shows these derivations, and it also shows the check by induction, so that the reader sees both ways.

**The bracket turns a range into a factor.** If $[R(j)]$ is $1$ when $R(j)$ is true and $0$ when it is false, then $\sum_{R(j)} a_j = \sum_j a_j [R(j)]$, where $j$ now runs over all integers. A change in the range of summation becomes a change in a product of brackets, and a statement about brackets is an ordinary statement about numbers that a person can check. This is why the change of variable, the interchange of two sums and the splitting of a domain all follow from rules for sums over all integers.

**Infinite sums need a condition.** For a finite set the four rules always hold. For an infinite set, the sum of a divergent series is not defined, and an absolutely convergent series (one for which the sum of the absolute values is finite) can be handled by all the rules. The book states this in notes and leaves the proofs to the exercises. C1 proves the cases that are used later: the distributive law and the shift $j \mapsto c \pm j$ for any convergent sums, and the general change of index and the interchange for absolutely convergent sums. C1 gives a counterexample for the interchange without this condition.

C1 takes one step that the book does not take: it states one fact on finite sums first (the sum over a finite set does not depend on the order or on the grouping) and uses it in each proof. The book's proofs are by the examples and are short.

### Definitions, results and proofs

**Definition C1.1.2.3.1 (the sum with an index from 1 to $n$, TAOCP eq. 1.2.3(1)).** For numbers $a_1, a_2, \ldots$ and an integer $n \ge 0$, the sum $a_1 + a_2 + \cdots + a_n$ is written $\sum_{j=1}^n a_j$. For $n = 0$ the sum is empty, and its value is $0$.

Node: TAP5K3XRDB · Lean: not yet stated

*Explanation.* The notation $a_1 + a_2 + \cdots + a_n$ with dots has a clear meaning only when $n \ge 3$ or so. The $\sum$ sign with limits gives the meaning for each $n$, including $n = 0$ and $n = 1$. The rule for $n = 0$ is the one that keeps the later formulas true: for example $\sum_{j=1}^n (a_j + b_j)$ splits into two sums for each $n \ge 0$ only if the empty sum is the neutral element $0$ of the addition. In Lean, this sum is `Finset.sum (Finset.Icc 1 n) a`, and the empty sum is `0`.

*Example.* $\sum_{j=1}^4 j^2 = 1 + 4 + 9 + 16 = 30$. $\sum_{j=1}^1 a_j = a_1$. $\sum_{j=1}^0 a_j = 0$ for each sequence $a$. The sum $\sum_{j=1}^{n} 1$ is $n$, the number of terms.

**Definition C1.1.2.3.2 (the sum over a relation, TAOCP eq. 1.2.3(2)).** Let $R(j)$ be a relation on the integer $j$, and suppose that only finitely many integers satisfy it. Then $\sum_{R(j)} a_j$ is the sum of the numbers $a_j$ over all integers $j$ with $R(j)$ true. If no integer satisfies $R(j)$, the sum is $0$. When two or more conditions stand under the $\sum$ sign, all of them must hold.

Node: TA229MTBV7 · Lean: not yet stated

*Explanation.* The relation can be any statement about $j$: $1 \le j \le n$, "$j$ is even", $0 \le j^2 \le 10$, or a mix. The sum $\sum_{1 \le j \le n} a_j$ is the same as $\sum_{j=1}^n a_j$ when $n$ is an integer, and it is still meaningful when $n$ is not an integer: for $n = 3.14$ it is $a_1 + a_2 + a_3$. The notation counts each integer once. This means that the sum depends on the set $\{j : R(j)\}$ and on the function $j \mapsto a_j$, not on the way that the set is written. In Lean, this is a sum over a `Finset`, or `finsum` when the set is not known to be finite.

*Example.* $\sum_{0 \le j \le 10,\ j \text{ even}} j = 0 + 2 + 4 + 6 + 8 + 10 = 30$. The relation $0 \le j^2 \le 10$ holds for $j = -3, -2, \ldots, 3$, so $\sum_{0 \le j^2 \le 10} j^2 = 9 + 4 + 1 + 0 + 1 + 4 + 9 = 28$. The relation $0 \le j \le 5$ and $j \text{ odd}$ is satisfied by $1, 3, 5$ only.

*A fact on finite sums, used in each proof below.* Let $F$ be a finite set of integers (or of pairs of integers), and let $f$ be a function with numbers as values. The sum $\sum_{x \in F} f(x)$ does not depend on the order of the terms, and it can be formed in groups: if $F$ is split into disjoint parts $F_1, \ldots, F_r$, then $\sum_F f = \sum_{F_1} f + \cdots + \sum_{F_r} f$. The proof is by induction on the number of elements of $F$. For $|F| = 0$ both sides are $0$. For $|F| = m + 1$, remove one element $x_0$ of the last part $F_r$ (or any element). The sum over $F$ is the sum over $F \setminus \{x_0\}$ plus $f(x_0)$, by commutativity of the addition, and the induction hypothesis applies to the smaller set with the same grouping, one part now smaller. The result is the same sum written in a different order, which is equal by the commutative and associative laws of the addition. $\square$

**Definition C1.1.2.3.3 (an infinite sum, TAOCP eq. 1.2.3(3)).** Let $R(j)$ be a relation that is true for infinitely many integers. Form the two limits below, one for the indices $j \ge 0$ and one for the indices $j < 0$. When both limits exist, the sum $\sum_{R(j)} a_j$ is convergent, and its value is the sum of the two limits. When one of them does not exist, the sum is divergent and has no value.
$$\sum_{R(j)} a_j = \lim_{n \to \infty} \sum_{\substack{R(j) \\ 0 \le j \le n}} a_j + \lim_{n \to \infty} \sum_{\substack{R(j) \\ -n \le j < 0}} a_j.$$

Node: TA6XKFMSAA · Lean: not yet stated

*Explanation.* The definition cuts the integers into the nonnegative part and the negative part and sums each part by its own limit. This avoids the trap that a single limit of symmetric windows would hide: a series like $\sum_j j$ has symmetric partial sums $0$, but it is not convergent in this sense. The definition also fixes the order of the terms in each part, namely the order of the index. The word convergent has the usual meaning for a sum of a sequence indexed by $j \ge 0$. In Lean, a convergent sum is `HasSum`, and `tsum` is its value; the definition of `HasSum` uses limits over all finite sets, not over the order of $j$, so it is equal to the sum of the book only for absolutely convergent series (see eq. 1.2.3(5)).

*Example.* $\sum_{j \ge 0} 2^{-j}$ is convergent: the partial sums are $2 - 2^{-n}$, and the limit is $2$. The sum over all integers $\sum_j 2^{-|j|}$ has the nonnegative part $2$ and the negative part $\sum_{j \ge 1} 2^{-j} = 1$, so its value is $3$. The sum $\sum_{j \ge 1} 1/j$ is divergent: the partial sums grow without bound, because the block of terms from $2^m + 1$ to $2^{m+1}$ has $2^m$ terms that are each at least $2^{-m-1}$, so it adds at least $1/2$, and $H_{2^m} \ge 1 + m/2$. The value $H_{1000} = 7.485\ldots$ is still small, and the growth is slow. The sum $\sum_{j \ge 1} (-1)^{j+1}/j$ is convergent, with the value $\ln 2 = 0.6931\ldots$.

**Theorem C1.1.2.3.4 (the distributive law, TAOCP eq. 1.2.3(4)).** For finite sets $R$ and $S$ of integers,
$$\Bigl(\sum_{R(i)} a_i\Bigr)\Bigl(\sum_{S(j)} b_j\Bigr) = \sum_{R(i)} \Bigl(\sum_{S(j)} a_i b_j\Bigr).$$

Node: TAT0EPRN7R · Lean: `TAOCP.S1_2_3.eq4`

Scope. The same holds for infinite sums when both sums on the left are convergent (exercise 1.2.3-5). Absolute convergence is not needed.

*Explanation.* The product of two sums is the sum of all products of a term of the first with a term of the second. The right side groups these products by the value of $i$: for each $i$ it takes the sum $a_i b_j$ over $j$. It is the rule that a person already uses to expand $(a_1 + a_2)(b_1 + b_2 + b_3)$. In C1, as in the book, a double sum $\sum_{R(i)} \sum_{S(j)} a_{ij}$ has no parentheses: the inner sum is always the one on the right.

*Example.* Let $R = \{1, 2\}$ with $a_1 = 1$, $a_2 = 2$ and $S = \{1, 2, 3\}$ with $b_1 = 3$, $b_2 = 4$, $b_3 = 5$. The left side is $3 \cdot 12 = 36$. The right side groups by $i$: for $i = 1$ the inner sum is $1 \cdot (3 + 4 + 5) = 12$, for $i = 2$ it is $2 \cdot 12 = 24$, and the total is $36$.

*Proof.* Finite case. Fix $S$ and the numbers $b_j$, and put $B = \sum_S b_j$. The claim is $\bigl(\sum_R a_i\bigr) B = \sum_R a_i B$ and $a_i B = \sum_S a_i b_j$. The second part is the repeated distributive law $a (b_1 + \cdots + b_s) = ab_1 + \cdots + ab_s$ for numbers, which follows from the two-term law by induction on $s$. The first part has the same form: induction on $|R|$. For $|R| = 0$ both sides are $0$. If $R = R' \cup \{i_0\}$, then $\bigl(\sum_{R'} a_i + a_{i_0}\bigr) B = \bigl(\sum_{R'} a_i\bigr) B + a_{i_0} B = \sum_{R'} a_i B + a_{i_0} B = \sum_R a_i B$.

Infinite case. Let $A = \sum_R a_i$ and $B = \sum_S b_j$ be convergent in the sense of eq. 1.2.3(3). Fix $i$. Each partial sum of the inner sum $\sum_{S(j)} a_i b_j$ is $a_i$ times the partial sum of $B$ with the same range, by the finite case. A constant factor goes through a limit, so both limits of eq. 1.2.3(3) exist for the inner sum, and its value is $a_i B$. The outer sum is then $\sum_{R(i)} a_i B$. By the same argument with the constant $B$, it is convergent and its value is $AB$. $\square$

**Theorem C1.1.2.3.5 (the change of the index, TAOCP eq. 1.2.3(5)).** Let $R(i)$ be a relation and let $p$ be a function from the integers to the integers. Suppose that $p$ maps the set $\{j : R(p(j))\}$ one to one onto the set $\{i : R(i)\}$. Then
$$\sum_{R(i)} a_i = \sum_{R(j)} a_j = \sum_{R(p(j))} a_{p(j)}.$$

Node: TARPT5ZEHK · Lean: `TAOCP.S1_2_3.eq5`, `TAOCP.S1_2_3.eq5_book`

Scope. The first equality only renames the index. The second one is a change of the index by the function $p$. For a finite set it always holds. For an infinite sum it holds for $p(j) = c + j$ and $p(j) = c - j$ with any integer $c$, and for each $p$ when $\sum_{R(i)} |a_i|$ is finite.

*Explanation.* The condition on $p$ says that $p$ matches the set of the values $j$ with $R(p(j))$ one to one with the set of the values $i$ with $R(i)$. So the right sum has the same terms as the left sum, in another order. The two important cases are the shift $p(j) = c + j$ and the reflection $p(j) = c - j$. They are used in almost each manipulation of a sum, and the book asks the reader to study the shift example of eq. 1.2.3(6) with care. In a convergent series that is not absolutely convergent, a general $p$ can change the value: a reordering of the terms of $\sum (-1)^{j+1}/j$ that takes two positive terms for one negative term has the sum $\tfrac32 \ln 2$ in the place of $\ln 2$ (this is a standard fact of analysis; Riemann proved that the rearrangements of a conditionally convergent series reach every real value). The exercise 1.2.3-8 asks for an example for a related fault of the interchange.

*Example.* Let $a_j = j^2$, $R(i)$ be $0 \le i \le 4$, and $p(j) = 4 - j$. The left side is $0 + 1 + 4 + 9 + 16 = 30$. The relation $R(p(j))$ is $0 \le 4 - j \le 4$, that is $0 \le j \le 4$, and the right side is $\sum_{0 \le j \le 4} (4 - j)^2 = 16 + 9 + 4 + 1 + 0 = 30$. For a map that is not a permutation, $p(j) = j^2$ with the relation $0 \le i \le 10$ takes the values $i = 0, 1, 4, 9$ and the sum $\sum_{R(p(j))} a_{p(j)}$ counts $i = 1, 4, 9$ twice. Eq. 1.2.3(18) below gives the exact value in such a case.

*Proof.* Finite case. By the hypothesis, $p$ restricted to $J = \{j : R(p(j))\}$ is a bijection onto $I = \{i : R(i)\}$. The sum over $J$ of $a_{p(j)}$ has one term $a_i$ for each $i \in I$, by the match $i = p(j)$, so it is the sum over $I$ of $a_i$ in a different order, which is equal by the fact on finite sums.

The shift and the reflection for a convergent infinite sum. First, a remark on windows. Let $U_n = \sum_{R(i), 0 \le i \le n} a_i$ and $V_m = \sum_{R(i), -m \le i < 0} a_i$, and let $T$ be the value $\lim U_n + \lim V_m$ of eq. 1.2.3(3). The sum of the terms with $-m \le i \le n$ is $U_n + V_m$, so it tends to $T$ when $m$ and $n$ tend to infinity independently. Now let $p(j) = c + j$. The terms with $-m \le j \le n$ of the new sum are the terms $a_i$ of the old sum with $-m + c \le i \le n + c$. This is a window of the same kind, with the end points $-(m - c)$ and $n + c$, which both tend to infinity. So the window sums of the new sum tend to $T$ in the same independent sense, and in particular both limits of eq. 1.2.3(3) exist for the new sum, and their sum is $T$. The case of $p(j) = c - j$ is the same: the window $-m \le j \le n$ of the new sum matches the window $c - n \le i \le c + m$ of the old sum.

The absolutely convergent case. Let $\sum_{R(i)} |a_i|$ be convergent and let $T$ be the value of $\sum_{R(i)} a_i$. For each $\varepsilon > 0$ there is an $M$ such that the sum of $|a_i|$ over the $i \in I$ with $|i| > M$ is less than $\varepsilon$. Let $F_1 \subset F_2 \subset \cdots$ be finite sets with union $I$. Take $k_0$ such that $F_k$ contains all $i \in I$ with $|i| \le M$ for $k \ge k_0$. Then for such $k$ both $|T - \sum_{I, |i| \le M} a_i|$ and $|\sum_{F_k} a_i - \sum_{I, |i| \le M} a_i|$ are at most $\varepsilon$, so $|\sum_{F_k} a_i - T| \le 2\varepsilon$. This shows that the sum is the limit along any sequence of finite sets that grows to $I$. Apply this to $J$, the set of the $j$ with $R(p(j))$: the sums of the absolute values over finite parts of $J$ are bounded by the sum of $|a_i|$ over $I$, so the new sum is absolutely convergent too. Take $J_k = \{j \in J : |p(j)| \le k\}$. These are finite sets that grow to $J$ (each $J_k$ is finite, since $p$ is a bijection of $J$ onto $I$ and only finitely many $i \in I$ have $|i| \le k$). By the finite case, $\sum_{J_k} a_{p(j)} = \sum_{I, |i| \le k} a_i \to T$. So the new sum has the value $T$. $\square$

**Example C1.1.2.3.6 (a shift of the index, TAOCP eq. 1.2.3(6)).** For integers $n \ge 1$:
$$\sum_{1 \le j \le n} a_j = \sum_{1 \le j - 1 \le n} a_{j-1} = \sum_{2 \le j \le n + 1} a_{j-1}.$$

Node: TABDYK947N · Lean: `TAOCP.S1_2_3.eq6`

*Explanation.* This is eq. 1.2.3(5) with $p(j) = j - 1$. The relation $1 \le j - 1 \le n$ is the same as $2 \le j \le n + 1$, by adding $1$ to each part. The index moves up by one, and the term moves down by one. Both of these shifts are needed to get a sum into a form where it can be combined with another sum: the derivation of eq. 1.2.3(14) below uses exactly this shift.

*Example.* Let $a_j = j^2$ and $n = 4$. The left side is $1 + 4 + 9 + 16 = 30$. The right side is $\sum_{j=2}^{5} (j - 1)^2 = 1 + 4 + 9 + 16 = 30$. The same four numbers appear, with the label $j$ moved by one.

**Theorem C1.1.2.3.7 (the interchange of two sums, TAOCP eq. 1.2.3(7)).** For finite sets $R$ and $S$,
$$\sum_{R(i)} \sum_{S(j)} a_{ij} = \sum_{S(j)} \sum_{R(i)} a_{ij}.$$

Node: TA09P1QYVS · Lean: `TAOCP.S1_2_3.eq7`

Scope. For infinite sets, the interchange is valid when $\sum_{R(i)} \sum_{S(j)} |a_{ij}|$ exists, and also when one of $R$ and $S$ is finite and each infinite sum that occurs is convergent.

*Explanation.* The array $(a_{ij})$ with $i \in R$ and $j \in S$ can be summed by rows or by columns. The two results are equal. The interchange is useful because often one of the two inner sums has a closed form and the other does not. For infinite sets, the order matters, as the counterexample below shows.

*Example.* Take the array $a_{ij} = i + 10j$ with $i \in \{1, 2\}$ and $j \in \{1, 2, 3\}$. By rows: row $1$ is $11 + 21 + 31 = 63$ and row $2$ is $12 + 22 + 32 = 66$, so the total is $129$. By columns: column $1$ is $11 + 12 = 23$, column $2$ is $21 + 22 = 43$, column $3$ is $31 + 32 = 63$, and the total is $129$.

*Proof.* Finite case: by induction on $|S|$. For $|S| = 0$ both sides are $0$. If $S = S' \cup \{j_0\}$, then $\sum_R \sum_S a_{ij} = \sum_R (\sum_{S'} a_{ij} + a_{ij_0}) = \sum_R \sum_{S'} a_{ij} + \sum_R a_{ij_0}$, by eq. 1.2.3(8) (proved in the next block, from the commutativity of the addition alone). By the induction hypothesis, the first part is $\sum_{S'} \sum_R a_{ij}$, and the whole is $\sum_{S'} \sum_R a_{ij} + \sum_R a_{ij_0} = \sum_S \sum_R a_{ij}$. For the absolutely convergent case, first let all $a_{ij} \ge 0$. A sum of nonnegative terms in the sense of eq. 1.2.3(3) is the least upper bound of its finite partial sums. Let $K$ run over the finite sets of pairs $(i, j)$ with $R(i)$ and $S(j)$. Each $\sum_K a_{ij}$ is at most the sum by rows, since the terms are not negative. A finite part of the outer sum by rows is a finite sum of inner sums, and each inner sum is the least upper bound of its own finite parts, so that finite part is the least upper bound of some of the $\sum_K a_{ij}$. Hence the sum by rows is the least upper bound of all $\sum_K a_{ij}$. The same holds for the sum by columns, so the two iterated sums are equal. For real $a_{ij}$, write $a_{ij} = b_{ij} - c_{ij}$ with $b_{ij} = \max(a_{ij}, 0)$ and $c_{ij} = \max(-a_{ij}, 0)$. Both are nonnegative and at most $|a_{ij}|$, so their iterated sums are finite and do not depend on the order. Subtract them with eq. 1.2.3(8) for convergent sums. For complex $a_{ij}$, apply this to the real and the imaginary parts. The case with one finite range is the sum of a finite number of convergent sums, which is eq. 1.2.3(8) for infinite sums. $\square$

*A counterexample without the condition.* Let $R = S = \{1, 2, 3, \ldots\}$ and let $a_{ii} = 1$, $a_{i+1,i} = -1$ and all other $a_{ij} = 0$. For fixed $i \ge 2$, the row has the two nonzero terms $a_{ii} = 1$ and $a_{i,i-1} = -1$, so the row sum is $0$. Row $1$ has only $a_{11} = 1$, so its sum is $1$. The sum of the row sums is $1$. For each fixed $j$, the column has $a_{jj} = 1$ and $a_{j+1,j} = -1$, so each column sum is $0$ and the sum of the column sums is $0$. So $\sum_i \sum_j a_{ij} = 1$ and $\sum_j \sum_i a_{ij} = 0$. A computer check with $i, j \le 200$ agrees: the sum of the first $199$ row sums is $1$, and each column sum is $0$. The double sum of the absolute values is infinite here, so the first condition fails.

**Theorem C1.1.2.3.8 (the sum of a sum, TAOCP eq. 1.2.3(8)).** For a finite set $R$ and numbers $b_i$ and $c_i$,
$$\sum_{R(i)} (b_i + c_i) = \sum_{R(i)} b_i + \sum_{R(i)} c_i.$$

Node: TAS2J49EG5 · Lean: `TAOCP.S1_2_3.eq8`

Scope. The same holds for infinite sums when the two sums on the right are convergent.

*Explanation.* This is the special case of eq. 1.2.3(7) where $S$ has two elements, $a_{i1} = b_i$ and $a_{i2} = c_i$. It says that a sum is additive in its terms. Together with the rule $\sum_R c a_i = c \sum_R a_i$, which is the special case of eq. 1.2.3(4), it says that the sum is a linear function of the sequence of terms.

*Example.* With $b_j = j$ and $c_j = j^2$ over $1 \le j \le 4$: $\sum (j + j^2) = 2 + 6 + 12 + 20 = 40$, and $\sum j + \sum j^2 = 10 + 30 = 40$.

*Proof.* For a finite $R$, induction on $|R|$. The case $|R| = 0$ is $0 = 0 + 0$. For $R = R' \cup \{i_0\}$, the sum $\sum_R (b_i + c_i) = \sum_{R'} (b_i + c_i) + (b_{i_0} + c_{i_0})$. By the induction hypothesis this is $\sum_{R'} b_i + \sum_{R'} c_i + b_{i_0} + c_{i_0}$, and by the commutative law of the addition it is $\bigl(\sum_{R'} b_i + b_{i_0}\bigr) + \bigl(\sum_{R'} c_i + c_{i_0}\bigr) = \sum_R b_i + \sum_R c_i$. For infinite sums, each of the two limits of eq. 1.2.3(3) is a limit of a sum of two sequences of partial sums, and the limit of a sum is the sum of the limits when both exist. $\square$

**Theorem C1.1.2.3.9 (the interchange when the inner range depends on the outer index, TAOCP eq. 1.2.3(9)).** Let $R(i)$ and $S(i, j)$ be relations, with finitely many pairs $(i, j)$ for which both hold. Define $R'(i, j)$ as the relation "$R(i)$ and $S(i, j)$", and define $S'(j)$ as the relation "$R'(i, j)$ holds for at least one integer $i$". Then
$$\sum_{R(i)} \sum_{S(i,j)} a_{ij} = \sum_{S'(j)} \sum_{R'(i,j)} a_{ij}.$$

Node: TAP3JGY2XE · Lean: `TAOCP.S1_2_3.eq9`

*Explanation.* Both sides add the number $a_{ij}$ once for each pair $(i, j)$ that satisfies $R(i)$ and $S(i, j)$. The left side groups the pairs by $i$. The right side groups them by $j$. The relations $S'$ and $R'$ are the correct new limits: $S'(j)$ keeps only the columns $j$ that have a term, and $R'(i, j)$ keeps in column $j$ the rows $i$ that have a term. The relation $S'$ can be hard to write in a simple form, and the example of eq. 1.2.3(10) shows a case where it is easy. Eq. 1.2.3(7) is the special case where $S(i, j)$ does not depend on $i$.

*Example.* Let $R(i)$ be $1 \le i \le 4$ and $S(i, j)$ be "$j \ge 1$ and $j$ divides $i$", with $a_{ij} = i/j$. The condition $j \ge 1$ is needed: without it, the negative divisors $j$ of $i$ are in the range too. By rows: $i = 1$ gives $1$; $i = 2$ gives $2 + 1 = 3$; $i = 3$ gives $3 + 1 = 4$; $i = 4$ gives $4 + 2 + 1 = 7$; the total is $15$. By columns: $S'(j)$ is $1 \le j \le 4$. For $j = 1$ the terms are $i/1$ for $i = 1, \ldots, 4$, total $10$. For $j = 2$ the rows with $2 \mid i$ are $i = 2, 4$, total $1 + 2 = 3$. For $j = 3$ only $i = 3$, total $1$. For $j = 4$ only $i = 4$, total $1$. The sum is $10 + 3 + 1 + 1 = 15$.

*Proof.* Let $P$ be the set of pairs $(i, j)$ with $R'(i, j)$. It is finite by the hypothesis. Group the sum $\sum_P a_{ij}$ by the first coordinate: the pairs with a given $i$ form the set $\{(i, j) : S(i, j)\}$ if $R(i)$ and are absent otherwise, so the grouped sum is $\sum_{R(i)} \sum_{S(i,j)} a_{ij}$. Group the same sum by the second coordinate: the pairs with a given $j$ are those with $R'(i, j)$, and the column $j$ is not empty exactly when $S'(j)$ holds. So the grouped sum is $\sum_{S'(j)} \sum_{R'(i,j)} a_{ij}$. By the fact on finite sums, the two groupings of $\sum_P a_{ij}$ have the same value. $\square$

**Example C1.1.2.3.10 (a triangle of indices, TAOCP eq. 1.2.3(10)).** For $n \ge 1$,
$$\sum_{i=1}^n \sum_{j=1}^i a_{ij} = \sum_{j=1}^n \sum_{i=j}^n a_{ij}.$$

Node: TA05RYNQEA · Lean: `TAOCP.S1_2_3.eq10`

*Explanation.* Here $R(i)$ is $1 \le i \le n$ and $S(i, j)$ is $1 \le j \le i$. The relation $S'(j)$ is "there is an $i$ with $1 \le i \le n$ and $1 \le j \le i$", which means $1 \le j \le n$: such an $i$ needs $1 \le j \le i \le n$, and for $1 \le j \le n$ the choice $i = n$ works. The relation $R'(i, j)$ is $1 \le i \le n$ and $1 \le j \le i$, that is $j \le i \le n$ together with $1 \le j$. The picture is a triangle of cells: the left side adds it by rows, the right side by columns.

*Example.* For $n = 3$, written out, the left side is $a_{11} + (a_{21} + a_{22}) + (a_{31} + a_{32} + a_{33})$ and the right side is $(a_{11} + a_{21} + a_{31}) + (a_{22} + a_{32}) + a_{33}$. With $a_{ij} = ij$ the two sums are $1 + (2 + 4) + (3 + 6 + 9) = 25$ and $(1 + 2 + 3) + (4 + 6) + 9 = 25$.

**Theorem C1.1.2.3.11 (the sum over a union and an intersection, TAOCP eq. 1.2.3(11)).** Let $R(j)$ and $S(j)$ be relations with finite sums. Then
$$\sum_{R(j)} a_j + \sum_{S(j)} a_j = \sum_{R(j) \text{ or } S(j)} a_j + \sum_{R(j) \text{ and } S(j)} a_j.$$

Node: TAK6H7XXM8 · Lean: `TAOCP.S1_2_3.eq11`

Scope. For infinite sums the same holds when three of the four sums are convergent, and then the fourth is too.

*Explanation.* A term that is in both ranges is counted twice on the left, and the right side counts it once in the union and once in the intersection. A term that is in only one of the ranges is counted once on each side. This is the rule of inclusion and exclusion for two sets, with a weight on each element. It is used when two ranges overlap in one or two indices, as in the next block, or when they do not overlap at all, so that the second sum on the right is empty.

*Example.* Let $a_j = j$, $R(j)$ be $1 \le j \le 4$ and $S(j)$ be $3 \le j \le 6$. The left side is $10 + 18 = 28$. The union is $1 \le j \le 6$ with sum $21$, the intersection is $\{3, 4\}$ with sum $7$, and $21 + 7 = 28$.

*Proof.* Finite case. Let $A = \{j : R(j)\}$ and $B = \{j : S(j)\}$. Split $A$ into the disjoint parts $A \setminus B$ and $A \cap B$, and $B$ into $B \setminus A$ and $A \cap B$. By the fact on finite sums, $\sum_A = \sum_{A \setminus B} + \sum_{A \cap B}$ and $\sum_B = \sum_{B \setminus A} + \sum_{A \cap B}$. Add: $\sum_A + \sum_B = \bigl(\sum_{A \setminus B} + \sum_{B \setminus A} + \sum_{A \cap B}\bigr) + \sum_{A \cap B} = \sum_{A \cup B} + \sum_{A \cap B}$, because $A \cup B$ is the disjoint union of the three parts. Infinite case: the identity holds for each pair of window sums by the finite case, and the limits of the four window sums exist when three of them do, because the fourth is a combination of the three by the identity. $\square$

**Example C1.1.2.3.12 (two ranges that share one index, TAOCP eq. 1.2.3(12)).** For integers $1 \le m \le n$,
$$\sum_{1 \le j \le m} a_j + \sum_{m \le j \le n} a_j = \sum_{1 \le j \le n} a_j + a_m.$$

Node: TA745K9V0X · Lean: `TAOCP.S1_2_3.eq12`

*Explanation.* This is eq. 1.2.3(11) with $R(j)$ equal to $1 \le j \le m$ and $S(j)$ equal to $m \le j \le n$. The union is $1 \le j \le n$. The intersection is $j = m$ only, so its sum is the single term $a_m$. A person who sums the first $m$ terms and then the terms from $m$ to $n$ counts $a_m$ twice, and the formula takes it away once.

*Example.* Let $a_j = 2^j$, $m = 3$ and $n = 6$. The left side is $(2 + 4 + 8) + (8 + 16 + 32 + 64) = 14 + 120 = 134$. The right side is $(2 + 4 + 8 + 16 + 32 + 64) + 8 = 126 + 8 = 134$.

**Theorem C1.1.2.3.13 (the sum over a triangle of products, TAOCP eq. 1.2.3(13)).** For numbers $a_0, \ldots, a_n$,
$$\sum_{i=0}^n \sum_{j=0}^i a_i a_j = \frac12 \Bigl(\Bigl(\sum_{i=0}^n a_i\Bigr)^2 + \sum_{i=0}^n a_i^2\Bigr).$$

Node: TAQS8MZ2E4 · Lean: `TAOCP.S1_2_3.eq13`, `TAOCP.S1_2_3.eq13_div`

*Explanation.* The left side is the sum of the products $a_i a_j$ for all pairs with $j \le i$. The full square sum $\sum_i \sum_j a_i a_j$ is the square of the sum, and it has each product with $i \ne j$ twice (as $a_i a_j$ and as $a_j a_i$) and each square $a_i^2$ once. So the triangle (which has each product once, with the diagonal) is half of the square plus half of the diagonal. This is the first example of how the four rules together give a formula. The generalization to three indices is exercise 1.2.3-29.

*Example.* For $n = 2$ and $(a_0, a_1, a_2) = (1, 2, 3)$: the triangle has the products $a_0 a_0 = 1$, $a_1 a_0 = 2$, $a_1 a_1 = 4$, $a_2 a_0 = 3$, $a_2 a_1 = 6$, $a_2 a_2 = 9$, with the sum $25$. The right side is $\tfrac12 (6^2 + 14) = \tfrac12 \cdot 50 = 25$, since $\sum a_i = 6$ and $\sum a_i^2 = 1 + 4 + 9 = 14$.

*Proof.* Let $S_1 = \sum_{0 \le j \le i \le n} a_i a_j$ be the triangle sum and $S_2 = \sum_{0 \le i \le j \le n} a_i a_j$. By the rename of eq. 1.2.3(5) (swap the names $i$ and $j$) and the equality $a_j a_i = a_i a_j$, $S_2 = S_1$. The square $\{0 \le i, j \le n\}$ is the union of the two triangles $j \le i$ and $i \le j$, and their intersection is the diagonal $i = j$. By eq. 1.2.3(11), $S_1 + S_2 = \sum_{0 \le i, j \le n} a_i a_j + \sum_{0 \le i \le n} a_i a_i$. The first sum is $\bigl(\sum_i a_i\bigr)\bigl(\sum_j a_j\bigr)$ by eq. 1.2.3(4), and the second is $\sum_i a_i^2$. Since $S_1 = S_2$, this gives $2S_1 = (\sum a_i)^2 + \sum a_i^2$. $\square$

**Theorem C1.1.2.3.14 (the sum of a geometric progression, TAOCP eq. 1.2.3(14)).** Let $x \ne 1$ and $n \ge 0$. Then
$$\sum_{0 \le j \le n} a x^j = a \, \frac{1 - x^{n+1}}{1 - x}.$$

Node: TA1ZHGJJ22 · Lean: `TAOCP.S1_2_3.eq14`

*Explanation.* The terms $a, ax, ax^2, \ldots$ each get the factor $x$ from the one before. The derivation of the book does not guess the answer. It writes the sum $S$ in two ways, one by splitting off the first term and one by pulling out the factor $x$ and shifting, and it solves the equation for $S$. For $x = 1$ the formula has the form $0/0$, and the sum is $(n + 1)a$ (exercise 1.2.3-11). The case $n = -1$ also works if the sum is empty: the formula gives $a(1 - x^0)/(1 - x) = 0$ (exercise 1.2.3-9).

*Example.* For $a = 3$, $x = 2$ and $n = 5$: $3(1 + 2 + 4 + 8 + 16 + 32) = 3 \cdot 63 = 189$, and the formula gives $3(1 - 64)/(1 - 2) = 3 \cdot 63 = 189$. For $a = 1$, $x = 1/7$ and $n = 3$: the sum is $1 + 1/7 + 1/49 + 1/343 = 400/343$, and the formula gives $(1 - 7^{-4})/(1 - 1/7) = (2400/2401)(7/6) = 400/343$.

*Proof.* Let $S = \sum_{0 \le j \le n} a x^j$. Split off the first term by eq. 1.2.3(11), since the range $0 \le j \le n$ is the union of $\{0\}$ and $1 \le j \le n$ and they do not overlap: $S = a + \sum_{1 \le j \le n} a x^j$. In the last sum, pull out $x$ by eq. 1.2.3(4): $\sum_{1 \le j \le n} a x^j = x \sum_{1 \le j \le n} a x^{j-1}$. Shift the index by eq. 1.2.3(6) with $j \to j + 1$: $\sum_{1 \le j \le n} a x^{j-1} = \sum_{0 \le j \le n-1} a x^j$. This is the sum $S$ without its last term: $\sum_{0 \le j \le n-1} a x^j = S - a x^n$ by eq. 1.2.3(11) again. So $S = a + x(S - a x^n) = a + xS - a x^{n+1}$. Then $(1 - x) S = a - a x^{n+1}$, Since $x \ne 1$, division by $1 - x$ gives eq. 1.2.3(14). $\square$

*A proof by induction, for comparison.* For $n = 0$ both sides are $a$. If the formula holds for $n$, then the sum to $n + 1$ is $a(1 - x^{n+1})/(1 - x) + a x^{n+1} = a(1 - x^{n+1} + x^{n+1} - x^{n+2})/(1 - x) = a(1 - x^{n+2})/(1 - x)$. This proof checks a formula that a person must already have. The derivation above finds it.

**Theorem C1.1.2.3.15 (the sum of an arithmetic progression, TAOCP eq. 1.2.3(15)).** For $n \ge 0$,
$$\sum_{0 \le j \le n} (a + bj) = a(n + 1) + \tfrac12 b n (n + 1).$$

Node: TA002PWA11 · Lean: `TAOCP.S1_2_3.eq15`

*Explanation.* The terms $a, a + b, a + 2b, \ldots$ increase by the same step $b$. The first term is $a$ and the last term is $a + bn$, so their mean is $a + \tfrac12 bn$. The terms are placed symmetrically about this mean, and the sum is $n + 1$ copies of it. The proof of the book reverses the order of the terms with the reflection $j \to n - j$ and adds the sum to itself, so that the terms of the sum cancel their dependence on $j$.

*Example.* For $a = 5$, $b = 3$, $n = 4$ the terms are $5, 8, 11, 14, 17$ with the sum $55$. The formula gives $5 \cdot 5 + \tfrac12 \cdot 3 \cdot 4 \cdot 5 = 25 + 30 = 55$. With $a = 0$ and $b = 1$ the formula gives the sum of the first $n$ integers, $\tfrac12 n(n+1)$.

*Proof.* Let $S = \sum_{0 \le j \le n} (a + bj)$. Reflect the index by eq. 1.2.3(5) with $p(j) = n - j$: the relation $0 \le n - j \le n$ is $0 \le j \le n$, so $S = \sum_{0 \le j \le n} (a + b(n - j)) = \sum_{0 \le j \le n} (a + bn - bj)$. Add this to the original form of $S$ with eq. 1.2.3(8): $2S = \sum_{0 \le j \le n} \bigl((a + bj) + (a + bn - bj)\bigr) = \sum_{0 \le j \le n} (2a + bn)$. The terms do not depend on $j$, and there are $n + 1$ of them, so $2S = (n + 1)(2a + bn)$ and $S = (n + 1)(a + \tfrac12 bn) = a(n + 1) + \tfrac12 bn(n + 1)$. $\square$

**Definition C1.1.2.3.16 (the bracket of a statement, TAOCP eq. 1.2.3(16)).** For a statement $P$, the bracket is $[P] = 1$ if $P$ is true and $[P] = 0$ if $P$ is false.

Node: TA4DR5SCA3 · Lean: `TAOCP.S1_2_3.eq16`

*Explanation.* The bracket turns a logical value into a number, so that it can be added and multiplied. Then $[P \text{ and } Q] = [P][Q]$, $[\text{not } P] = 1 - [P]$, and $[P \text{ or } Q] = [P] + [Q] - [P][Q]$. The convention is due to K. E. Iverson. In Lean, it is `if P then 1 else 0`, and Mathlib has the same convention as `Set.indicator`.

*Example.* $[3 < 5] = 1$ and $[3 = 5] = 0$. The number of primes up to $10$ is $\sum_{j=1}^{10} [j \text{ is prime}] = 4$, since the bracket is $1$ for $j = 2, 3, 5, 7$ and $0$ for the other six values. The sum $\sum_{j=1}^{10} [j \text{ is even}] \, j = 2 + 4 + 6 + 8 + 10 = 30$.

**Theorem C1.1.2.3.17 (a sum over a relation as a sum over all integers, TAOCP eq. 1.2.3(17)).** Let $a_j$ be defined for each integer $j$, and let only finitely many $j$ satisfy $R(j)$. Then the sum over $R(j)$ equals a sum with no relation, in which $j$ takes every integer value:
$$\sum_{R(j)} a_j = \sum_j a_j [R(j)].$$

Node: TATAK9SZM9 · Lean: `TAOCP.S1_2_3.eq17`, `TAOCP.S1_2_3.eq17_all`

*Explanation.* On the right, a term with $R(j)$ false is $a_j \cdot 0 = 0$, and a term with $R(j)$ true is $a_j \cdot 1 = a_j$. So the sum over all integers has only finitely many terms that are not zero, and it is a sum in the sense of the definition. The relation has moved from below the $\sum$ sign into the term, and it can be handled with algebra.

*Example.* With $a_j = j^2$ and $R(j)$ equal to $0 \le j \le 3$: $\sum_{R(j)} a_j = 0 + 1 + 4 + 9 = 14$. In the sum over all integers, the terms with $j < 0$ or $j > 3$ are $0$ and the others are $a_j$, so the total is $14$.

*Proof.* Split the integers into the set $A = \{j : R(j)\}$ and its complement. On $A$ the term $a_j [R(j)]$ is $a_j$. Outside $A$ it is $0$. So the sum over all integers is the sum over $A$ of $a_j$ plus a sum of zeros, and a sum of zeros is $0$. $\square$

**Theorem C1.1.2.3.18 (the bracket form of the change of index, TAOCP eq. 1.2.3(18)).** Let $p$ be a function on the integers, and let finitely many integers $j$ satisfy $R(p(j))$. Then
$$\sum_{R(p(j))} a_{p(j)} = \sum_i a_i \, [R(i)] \sum_j [i = p(j)].$$

Node: TADNS4HBGD · Lean: `TAOCP.S1_2_3.eq18`

Scope. In particular, if $p$ matches the $j$ with $R(p(j))$ one to one with the $i$ with $R(i)$, the inner sum is $1$ whenever $R(i)$ holds, and the right side is $\sum_{R(i)} a_i$.

*Explanation.* The identity proves eq. 1.2.3(5) from eq. 1.2.3(17) and the interchange of two sums. It also gives the true value of the sum when $p$ is not a permutation: each value $i$ is counted as many times as there are $j$ with $p(j) = i$. This is the reason for the care that the book asks for in a change of the index.

*Example.* Take $a_i = i$, $R(i)$ equal to $0 \le i \le 10$, and $p(j) = j^2$. The left side is $\sum_{0 \le j^2 \le 10} j^2 = 28$ (the values $j = -3, \ldots, 3$). The inner sum $\sum_j [i = j^2]$ is $1$ for $i = 0$, is $2$ for $i = 1, 4, 9$ (since $j = \pm 1, \pm 2, \pm 3$), and is $0$ for the other $i$. So the right side is $0 \cdot 1 + (1 + 4 + 9) \cdot 2 = 28$.

*Proof.* By eq. 1.2.3(17), $\sum_{R(p(j))} a_{p(j)} = \sum_j a_{p(j)} [R(p(j))]$. For each $j$, write $a_{p(j)} [R(p(j))] = \sum_i a_i [R(i)] [i = p(j)]$: in the sum over $i$ only the term with $i = p(j)$ is not zero. This gives a double sum over $j$ and $i$ with only finitely many nonzero terms. Interchange the two sums by eq. 1.2.3(7) (valid, since only finitely many terms are nonzero) to get $\sum_i a_i [R(i)] \sum_j [i = p(j)]$. $\square$

**Definition C1.1.2.3.19 (the Kronecker delta, TAOCP eq. 1.2.3(19)).** The Kronecker delta of two integers $i$ and $j$ is $\delta_{ij} = [i = j]$, that is $1$ if $i = j$ and $0$ if $i \ne j$.

Node: TAX4BE9YWF · Lean: `TAOCP.S1_2_3.eq19` (partial)

*Explanation.* The delta is the bracket of the equality. Its most useful property is that it picks one term out of a sum: $\sum_j \delta_{ij} a_j = a_i$ when the range of $j$ contains $i$, since all the terms except one are zero. It is the entry $(i, j)$ of the identity matrix. The notation is due to L. Kronecker (1868), and the general bracket is due to Iverson (1962).

*Example.* $\delta_{33} = 1$ and $\delta_{34} = 0$. For $a_j = j^2$ and $i = 4$ with the range $1 \le j \le 6$: $\sum_{j=1}^6 \delta_{4j} j^2 = 16$. The sum over $j$ of $\delta_{ij}$ over the whole range is $1$ if $i$ is in the range and $0$ if not. The identity matrix of order $3$ is the array with $\delta_{ij}$ in row $i$ and column $j$, namely $1$ on the diagonal and $0$ elsewhere.

**Definition C1.1.2.3.20 (the product over a relation, TAOCP eq. 1.2.3(20)).** For a relation $R(j)$ that is true for finitely many integers $j$, the product $\prod_{R(j)} a_j$ is the product of the numbers $a_j$ over all $j$ with $R(j)$. If no integer satisfies $R(j)$, the product is $1$.

Node: TA1PQTX9YZ · Lean: `TAOCP.S1_2_3.eq20` (partial)

*Explanation.* The empty product is $1$, not $0$, for the same reason that the empty sum is $0$: $1$ is the neutral element of the multiplication, and with this choice the product of the concatenation of two ranges is still the product of the two products. The rules for sums have the same form for products, with multiplication in the place of addition: the change of the index (eq. 1.2.3(5)), the interchange of two products and the rule for the union and the intersection. For the last rule, $\prod_{R} a_j \cdot \prod_{S} a_j = \prod_{R \text{ or } S} a_j \cdot \prod_{R \text{ and } S} a_j$, and the proof is the proof of eq. 1.2.3(11) with products. For positive terms, the logarithm turns the product into a sum: $\log_b \prod_{R(j)} a_j = \sum_{R(j)} \log_b a_j$ (exercise 1.2.3-24), by eq. 1.2.2(11). In Lean, this is `Finset.prod`.

*Example.* $\prod_{j=1}^5 j = 120$. $\prod_{1 \le j \le 0} a_j = 1$. For the product $\prod_{j=2}^n (1 - 1/j^2)$ with $n = 4$: $\tfrac34 \cdot \tfrac89 \cdot \tfrac{15}{16} = \tfrac{360}{576} = \tfrac58$, which is $(n + 1)/(2n)$ at $n = 4$. The same formula is the subject of exercise 1.2.3-28.

**Theorem C1.1.2.3.21 (the bracket form of the change of the order of two sums, TAOCP eq. 1.2.3(21)).** Let $R(i)$ and $S(i, j)$ be relations, and let $S'(j)$ and $R'(i, j)$ be as in eq. 1.2.3(9). Then, for all integers $i$ and $j$,
$$[R(i)] \, [S(i, j)] = [R(i) \text{ and } S(i, j)] = [S'(j)] \, [R'(i, j)].$$

Node: TA542PET6X · Lean: `TAOCP.S1_2_3.eq21`

*Explanation.* The identity is an equality of numbers that are $0$ or $1$. It says that "row $i$ is in the range and the cell is in the row's range" is the same condition as "column $j$ is in the range and the cell is in the column's range". With it, eq. 1.2.3(9) follows by an interchange over all integers: $\sum_i \sum_j a_{ij} [R(i)] [S(i, j)] = \sum_j \sum_i a_{ij} [S'(j)] [R'(i, j)]$, where only finitely many terms are nonzero. This is the proof that the book gives for the triangle of eq. 1.2.3(10).

*Example.* The triangle has $R(i)$ equal to $1 \le i \le n$ and $S(i, j)$ equal to $1 \le j \le i$. Then $[1 \le i \le n][1 \le j \le i] = [1 \le j \le i \le n] = [1 \le j \le n][j \le i \le n]$. A check of this for $n = 4$ over all pairs $-3 \le i, j \le 7$ shows that the two sides are equal for each of the $121$ pairs. For the single pair $(i, j) = (3, 2)$ the left side is $1 \cdot 1$ and the right side is $1 \cdot 1$; for $(2, 3)$ both are $0$.

*Proof.* The first equality is the rule $[P][Q] = [P \text{ and } Q]$ for brackets: the product is $1$ if and only if both factors are $1$. For the second, $R'(i, j)$ is the statement "$R(i)$ and $S(i, j)$", so $[R'(i, j)] = [R(i) \text{ and } S(i, j)]$. It remains to show $[S'(j)][R'(i, j)] = [R'(i, j)]$. If $R'(i, j)$ is false, both sides are $0$. If $R'(i, j)$ is true, then $i$ is an integer with $R(i)$ and $S(i, j)$, so $S'(j)$ is true, and both sides are $1$. $\square$

**Example C1.1.2.3.22 (a sum over the partitions of an integer, TAOCP eq. 1.2.3(22)).** For an integer $n \ge 1$, the sum below has one term for each way to write $n$ as a sum of positive integers in nonincreasing order, with zeros added at the end to make $n$ numbers:
$$\sum_{\substack{j_1 + \cdots + j_n = n \\ j_1 \ge \cdots \ge j_n \ge 0}} a_{j_1 \ldots j_n}.$$

Node: TAMFDQ9WXX · Lean: not yet stated

*Explanation.* The relation under the $\sum$ sign has $n$ indices, and the sum has one term for each tuple $(j_1, \ldots, j_n)$ that makes the relation true. Here the relation says that the $j$ are in nonincreasing order, are not negative, and add up to $n$. Such a tuple is a partition of $n$ with the zero parts added. So the number of terms is the number $p(n)$ of partitions of $n$ (see Section 1.2.1). The block needs care because the same letter $n$ is the number of indices and the number to be partitioned. The reader must not read the relation as "each $j$ is at most $n$" and think of $n^n$ terms.

*Example.* For $n = 4$ the tuples are $(4,0,0,0)$, $(3,1,0,0)$, $(2,2,0,0)$, $(2,1,1,0)$ and $(1,1,1,1)$: five terms, and $p(4) = 5$. For $n = 5$ the tuples are $(5,0,0,0,0)$, $(4,1,0,0,0)$, $(3,2,0,0,0)$, $(3,1,1,0,0)$, $(2,2,1,0,0)$, $(2,1,1,1,0)$ and $(1,1,1,1,1)$, which are seven terms, and $p(5) = 7$. For $n = 6$ there are eleven terms.

*Proof that the number of terms is $p(n)$.* A tuple $(j_1, \ldots, j_n)$ with $j_1 \ge \cdots \ge j_n \ge 0$ and sum $n$ has at most $n$ positive entries, since each positive entry is at least $1$ and the sum is $n$. Remove the zero entries to get a partition of $n$ into positive parts in nonincreasing order. Conversely, a partition of $n$ has at most $n$ parts, and adding zeros at the end gives exactly $n$ entries. The two maps are inverse to each other. $\square$

### Algorithms and programs

Section 1.2.3 has no algorithm, no program and no cost analysis. The manipulations of sums are the method of the section, and each of them is a block of the previous part.

### The exercises

The table has the exercises of Section 1.2.3. The kind is the class of spec 06.3 that C1 proposes, and the Lean column names the solved theorem of tamnd/taocp-lean at main, when one exists. The marker ▶ is the book's mark of a recommended exercise.

| Exercise | Rating | Markers | Kind | Lean | Solution |
|---|---|---|---|---|---|
| 1.2.3-1 | 10 | ▶ | K3 | `TAOCP.S1_2_3.Ex1.solved` | X1, 1.2.3-1 |
| 1.2.3-2 | 01 |  | K3 | `TAOCP.S1_2_3.Ex2.solved` | X1, 1.2.3-2 |
| 1.2.3-3 | 13 | ▶ | informal | not yet stated | X1, 1.2.3-3 |
| 1.2.3-4 | 10 |  | K1 | `TAOCP.S1_2_3.Ex4.solved` | X1, 1.2.3-4 |
| 1.2.3-5 | 20 | ▶ HM | K1 | `TAOCP.S1_2_3.Ex5.solved` | X1, 1.2.3-5 |
| 1.2.3-6 | 20 | HM | K1 | `TAOCP.S1_2_3.Ex6.solved` | X1, 1.2.3-6 |
| 1.2.3-7 | 23 | HM | K1 | `TAOCP.S1_2_3.Ex7.solved` | X1, 1.2.3-7 |
| 1.2.3-8 | 25 | HM | K1 | `TAOCP.S1_2_3.Ex8.solved` | X1, 1.2.3-8 |
| 1.2.3-9 | 05 | ▶ | informal | not yet stated | X1, 1.2.3-9 |
| 1.2.3-10 | 05 |  | informal | not yet stated | X1, 1.2.3-10 |
| 1.2.3-11 | 03 |  | K3 | `TAOCP.S1_2_3.Ex11.solved` | X1, 1.2.3-11 |
| 1.2.3-12 | 10 |  | K3 | `TAOCP.S1_2_3.Ex12.solved` | X1, 1.2.3-12 |
| 1.2.3-13 | 10 |  | K3 | `TAOCP.S1_2_3.Ex13.solved` | X1, 1.2.3-13 |
| 1.2.3-14 | 11 |  | K3 | `TAOCP.S1_2_3.Ex14.solved` | X1, 1.2.3-14 |
| 1.2.3-15 | 22 | ▶ M | K3 | `TAOCP.S1_2_3.Ex15.solved` | X1, 1.2.3-15 |
| 1.2.3-16 | 22 | M | K1 | `TAOCP.S1_2_3.Ex16.solved` | X1, 1.2.3-16 |
| 1.2.3-17 | 00 | ▶ M | K3 | `TAOCP.S1_2_3.Ex17.solved` | X1, 1.2.3-17 |
| 1.2.3-18 | 20 | M | informal | not yet stated | X1, 1.2.3-18 |
| 1.2.3-19 | 20 |  | K3 | `TAOCP.S1_2_3.Ex19.solved` | X1, 1.2.3-19 |
| 1.2.3-20 | 25 | ▶ | K1 | `TAOCP.S1_2_3.Ex20.solved` | X1, 1.2.3-20 |
| 1.2.3-21 | 25 | ▶ M | informal | not yet stated | X1, 1.2.3-21 |
| 1.2.3-22 | 20 | ▶ | informal | not yet stated | X1, 1.2.3-22 |
| 1.2.3-23 | 10 |  | informal | not yet stated | X1, 1.2.3-23 |
| 1.2.3-24 | 20 |  | K1 | `TAOCP.S1_2_3.Ex24.solved` | X1, 1.2.3-24 |
| 1.2.3-25 | 15 | ▶ | K2 | `TAOCP.S1_2_3.Ex25.solved` | X1, 1.2.3-25 |
| 1.2.3-26 | 25 |  | informal | not yet stated | X1, 1.2.3-26 |
| 1.2.3-27 | 20 | M | K1 | `TAOCP.S1_2_3.Ex27.solved` | X1, 1.2.3-27 |
| 1.2.3-28 | 22 | M | K3 | `TAOCP.S1_2_3.Ex28.solved` | X1, 1.2.3-28 |
| 1.2.3-29 | 30 | ▶ M | informal | not yet stated | X1, 1.2.3-29 |
| 1.2.3-30 | 23 | ▶ M | K1 | `TAOCP.S1_2_3.Ex30.solved` | X1, 1.2.3-30 |
| 1.2.3-31 | 20 | M | K3 | `TAOCP.S1_2_3.Ex31.solved` | X1, 1.2.3-31 |
| 1.2.3-32 | 20 | M | K1 | `TAOCP.S1_2_3.Ex32.solved` | X1, 1.2.3-32 |
| 1.2.3-33 | 30 | ▶ M | K1 | `TAOCP.S1_2_3.Ex33.solved` | X1, 1.2.3-33 |
| 1.2.3-34 | 25 | M | K1 | `TAOCP.S1_2_3.Ex34.solved` | X1, 1.2.3-34 |
| 1.2.3-35 | 20 | HM | informal | not yet stated | X1, 1.2.3-35 |
| 1.2.3-36 | 23 | M | K1 | `TAOCP.S1_2_3.Ex36.solved` | X1, 1.2.3-36 |
| 1.2.3-37 | 24 | ▶ M | K1 | `TAOCP.S1_2_3.Ex37.solved` | X1, 1.2.3-37 |
| 1.2.3-38 | 25 | ▶ M | K1 | `TAOCP.S1_2_3.Ex38.solved` | X1, 1.2.3-38 |
| 1.2.3-39 | 23 | M | K1 | `TAOCP.S1_2_3.Ex39.solved` | X1, 1.2.3-39 |
| 1.2.3-40 | 24 | M | informal | not yet stated | X1, 1.2.3-40 |
| 1.2.3-41 | 26 | M | informal | not yet stated | X1, 1.2.3-41 |
| 1.2.3-42 | 18 | M | K3 | `TAOCP.S1_2_3.Ex42.solved` | X1, 1.2.3-42 |
| 1.2.3-43 | 24 | M | informal | not yet stated | X1, 1.2.3-43 |
| 1.2.3-44 | 26 | ▶ M | informal | not yet stated | X1, 1.2.3-44 |
| 1.2.3-45 | 25 | ▶ M | informal | not yet stated | X1, 1.2.3-45 |
| 1.2.3-46 | 30 | ▶ M | informal | not yet stated | X1, 1.2.3-46 |

The order to do them. Start with the exercises of rating 10 or lower, which test the meaning of the notation: the empty range, a range with a bound that is not an integer, and the difference between a change of the index and a change of the relation. Then do the short M-rated exercises on the geometric and arithmetic progressions, which use the manipulation of the section in place of induction. The HM-rated exercises are about infinite sums and need the limits of Section 1.2.2. The exercises with a rating of 25 or more are the harder uses of the rules, and the last ones need the determinant of a matrix as well as the product notation. Do the recommended exercises (marked ▶) first, and leave the rest for a second reading.

### Lean

The Lean code of tamnd/taocp-lean at main has the file `TAOCP/V1/S1_2_3.lean`, in the namespace `TAOCP.S1_2_3`. It states eqs. (4) to (21) and the product forms of rules (b), (c) and (d). The Node lines name the declarations. Where the Lean statement is weaker, the Node line says "partial".

Not yet stated: the sum with an index from 1 to $n$ (eq. (1)), the sum over a relation (eq. (2)), the infinite sum (eq. (3)) and the sum over the partitions of an integer (eq. (22)). The infinite sums of eq. (3) have no Lean statement of the rules of the section.

The points where Lean differs from the book are these.

- The statements sum over a `Finset ℤ`, and the relation $R(j)$ of the book becomes the finite set of its solutions. Eq. (9) writes the relation $S(i, j)$ as `j ∈ t i`. The values are in an additive commutative monoid, a semiring or a field, as each statement needs, and not only in the real numbers.
- Eq. (5): `TAOCP.S1_2_3.eq5` takes a finite set `t` that `p` maps one to one onto `s`. `TAOCP.S1_2_3.eq5_book` has the condition of the book, that each `i` in `s` has exactly one `j` with `p j = i`, and it sums over the set of all such `j` with a `finsum`.
- Eq. (10) is stated for natural numbers, so it includes $n = 0$, which the handbook leaves out.
- Eq. (13): `TAOCP.S1_2_3.eq13` has no division, and says that twice the triangle sum is the square of the sum plus the sum of the squares. `TAOCP.S1_2_3.eq13_div` has the factor $1/2$ in a field of characteristic zero, which is the form of the handbook.
- Eqs. (14) and (15) sum over `Finset.range (n + 1)` in a field. Eq. (14) has the hypothesis $x \ne 1$, as the book does.
- Eq. (17): `TAOCP.S1_2_3.eq17` sums the brackets over the finite set `s`, and `TAOCP.S1_2_3.eq17_all` sums over all integers, as the book does.
- Eq. (18) in Lean needs no condition on $p$. It holds for each finite set of indices, and it gives eq. (5) when $p$ takes each value of `s` once.
- Eq. (19) is stated by its main use, a sum against $\delta_{ij}$ picks out one term. It is not a definition of $\delta_{ij}$. The bracket is `TAOCP.iverson`.
- Eq. (20) states only that the empty product is $1$. It does not define the product over a relation.
- The Lean file has also `TAOCP.S1_2_3.example1`, which splits a sum into the even and the odd indices, and the products of rules (b), (c) and (d): `TAOCP.S1_2_3.eq5_prod`, `TAOCP.S1_2_3.eq7_prod` and `TAOCP.S1_2_3.eq11_prod`.

A sum of Mathlib is `Finset.sum`, and `tsum` is the sum of an infinite series. Mathlib's `tsum` is defined by unconditional convergence. It agrees with the book's sum, defined with the order of the index, exactly for absolutely convergent series. For a series that converges but not absolutely, `HasSum` can be false while the book's sum exists. A faithful Lean statement of a rule of this section for an infinite series needs `Summable` of the absolute values, or a direct definition of the limit of eq. (3).

The exercises of the table with a name in the Lean column have statements in `TAOCP/Problems/S1_2_3/` and solutions in `TAOCP/Solutions/S1_2_3/`. The name in the table is the theorem `solved` of the solution file. The other exercises are not yet stated.

### Notes and history

The notation $\sum$ for a sum is due to Leonhard Euler (1755). The notation with limits above and below the sign was introduced by J. Fourier (1820). The convention that a relation can stand under the sign, with no limit above, is common in the work of the author of the book on the analysis of algorithms, and it is the form that makes eqs. 1.2.3(9) and 1.2.3(11) usable. The bracket $[P]$ was proposed by K. E. Iverson in 1962 in a notation for programming, and the bracket form was spread by the book on concrete mathematics. The Kronecker delta is from 1868. A history and a defense of the bracket notation is in the article of D. E. Knuth in the American Mathematical Monthly, volume 99 (1992), pages 403 to 422.

The warnings about infinite sums are theorems of analysis. The independence of the sum from the order of the terms, for absolutely convergent series, is due to P. G. L. Dirichlet (1837), and B. Riemann (1854) proved that a conditionally convergent series can be rearranged to have any sum. The interchange of the order of summation for double series with absolutely convergent terms is the theorem often called after Fubini (for the integral) and after Tonelli (for nonnegative terms). The reference in the book for the infinite case is a textbook of analysis of the time, and any modern analysis text proves the same results.

The identity of Binet of exercise 1.2.3-30 was found by J. Binet in 1812 and has the inequality of Cauchy and Schwarz as a consequence. The matrices of the last exercises are classical. The determinants of the Vandermonde and of the Cauchy matrix are in many books on linear algebra, and the Hilbert matrix of exercise 1.2.3-45 is used as a test for the numerical methods that invert a matrix.

The project has no errata of Section 1.2.3 to report.
