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

Every analysis in the book ends in a sum, and the dots in $a_1+a_2+\cdots+a_n$ stop being reliable as soon as the limits are anything but a pair of end points: sum over the even $j$ below a bound, over the divisors of $n$, over the pairs with $j\le i$. Section 1.2.3 fixes a notation in which the limits are a condition, $\sum_{R(j)}a_j$, and then asks what one may do with such a sum. Four rules answer the question: distribute a product over a sum, rename or shift the index, interchange two sums, and split or merge the range. With them the sums of a geometric and of an arithmetic progression are found by calculation instead of being guessed and checked by induction, and the double sum over $j\le i$ of eq. 1.2.3(13) falls out in a few lines. The bracket $[\text{statement}]$, equal to $1$ for a true statement and $0$ for a false one, makes the rules nearly mechanical; the Kronecker delta, the product notation and sums in several indices complete the notation. The section builds on induction (Section 1.2.1) and, for infinite sums, on the real numbers (Section 1.2.2).

### The ideas

A sum is a function of a set. The symbol $\sum_{R(j)}a_j$ asks for the set of integers $j$ for which $R(j)$ holds and adds the numbers $a_j$ over that set, in no particular order; the empty set gives $0$. For a finite set that is the whole story. For an infinite set the definition goes through limits, and that is where some of the rules need a hypothesis.

For finite sets the four rules say no more than that a finite list of numbers may be added in any order and in any grouping. To distribute, multiply each term of one sum by each term of the other. To interchange, add an array by columns instead of by rows. To change the index, relabel the terms, either by a bijection of the index set or by a shift $j\mapsto c\pm j$. To split the range, cut it into parts, and correct for any term that lies in two parts. The proofs below rest on one fact about finite sums, stated and proved first, and everything else is bookkeeping about which pairs of indices occur.

The manipulations are also a method of discovery. The usual proof of the formula for a geometric progression is a check by induction, which presupposes the formula. The calculation in Theorem C1.1.2.3.14 writes the sum in two ways and solves for it, so a reader who has never seen the answer can find it, and the same method gives the arithmetic progression. Both styles of proof are shown, so that the difference is visible.

The bracket moves the condition from under the summation sign into the summand: $\sum_{R(j)}a_j=\sum_ja_j[R(j)]$, with $j$ running over all integers. A change of range then becomes algebra on the numbers $[R(j)]$, and each of the rules about ranges turns into a rule about sums over all integers.

Infinite sums need care, and the care is of two kinds. A divergent series has no value at all. A series that converges but not absolutely, such as $\sum(-1)^{j+1}/j$, has a value that depends on the order of the terms, so a rule that reorders terms can fail for it. The proofs below treat the cases that later sections use: the distributive law and the shift $j\mapsto c\pm j$ for any convergent sums, and a general change of index and the interchange of two sums for absolutely convergent ones. A counterexample shows that the interchange fails without the condition.

### Definitions, results and proofs

The notation comes first. The dots of $a_1+\cdots+a_n$ ask the reader to guess a pattern from the terms that are shown, and when $n$ is $1$ or $0$ there is no pattern to see, so these cases need a convention of their own.

**Definition C1.1.2.3.1 (the sum with an index from 1 to $n$, TAOCP eq. 1.2.3(1)).** For numbers $a_1, a_2, \ldots$ and an integer $n \ge 0$, the sum $a_1 + a_2 + \cdots + a_n$ is written $\sum_{j=1}^n a_j$. For $n = 0$ the sum is empty, and its value is $0$.

Node: TAP5K3XRDB · Lean: not yet stated

The $\sum$ sign with limits has a meaning for every $n$, and the value $0$ for $n=0$ is the one that keeps later formulas true: $\sum_{j=1}^n (a_j + b_j)$ splits into two sums for every $n \ge 0$ only if the empty sum is the neutral element of addition.

For $a_j=j^2$ and $n=4$ the sum is $1 + 4 + 9 + 16 = 30$. The extreme cases are $\sum_{j=1}^1 a_j = a_1$ and $\sum_{j=1}^0 a_j = 0$ for every sequence $a$, and $\sum_{j=1}^{n} 1 = n$ counts the terms.

Limits that are conditions are more useful still, since the range of a sum then needs no special notation.

**Definition C1.1.2.3.2 (the sum over a relation, TAOCP eq. 1.2.3(2)).** Let $R(j)$ be a relation on the integer $j$, and suppose that only finitely many integers satisfy it. Then $\sum_{R(j)} a_j$ is the sum of the numbers $a_j$ over all integers $j$ with $R(j)$ true. If no integer satisfies $R(j)$, the sum is $0$. When two or more conditions stand under the $\sum$ sign, all of them must hold.

Node: TA229MTBV7 · Lean: not yet stated

The relation can be any statement about $j$: $1 \le j \le n$, "$j$ is even", $0 \le j^2 \le 10$, or a mix. Each integer is counted once, so the sum depends only on the set $\{j : R(j)\}$ and on the function $j \mapsto a_j$, not on how the set is described. In particular $\sum_{1 \le j \le n} a_j$ equals $\sum_{j=1}^n a_j$ for an integer $n$, and it still makes sense when $n$ is not an integer: for $n = 3.14$ it is $a_1 + a_2 + a_3$.

Three examples show how the condition does the work. First, $\sum_{0 \le j \le 10,\ j \text{ even}} j = 0 + 2 + 4 + 6 + 8 + 10 = 30$. Second, the relation $0 \le j^2 \le 10$ holds for $j = -3, -2, \ldots, 3$, so $\sum_{0 \le j^2 \le 10} j^2 = 9 + 4 + 1 + 0 + 1 + 4 + 9 = 28$, and negative integers are included because the condition is on $j^2$. Third, "$0 \le j \le 5$ and $j$ odd" is satisfied by $1, 3, 5$ only, so the two conditions together cut the range down.

Each rule below is proved by regrouping a finite list of numbers, and one fact about finite sums justifies every regrouping.

The fact is this. Let $F$ be a finite set of integers (or of pairs of integers), and let $f$ be a function with numbers as values. The sum $\sum_{x \in F} f(x)$ does not depend on the order of the terms, and it can be formed in groups: if $F$ is split into disjoint parts $F_1, \ldots, F_r$, then $\sum_F f = \sum_{F_1} f + \cdots + \sum_{F_r} f$. Both halves come from moving one term at a time to the end of a list. For the order, list the $m$ elements of $F$ in two ways, $x_1, \ldots, x_m$ and $y_1, \ldots, y_m$, and induct on $m$; for $m \le 1$ there is nothing to prove. The last element $x_m$ is some $y_k$. In $f(y_1) + \cdots + f(y_m)$, the associative law lets the term $f(y_k)$ stand alone between the two blocks around it, and the commutative law moves it past the block after it, so the sum equals $\bigl(\text{the sum of the } f(y_l),\ l \ne k\bigr) + f(x_m)$. The terms in parentheses are those of $F \setminus \{x_m\}$ in one order, so by the induction hypothesis they add up to $f(x_1) + \cdots + f(x_{m-1})$, and the two orders give the same sum. For the grouping, induct on $r$; the case $r = 1$ is trivial. Since the order is free, list the elements of $F_r$ last; the associative law then makes the sum over $F$ the sum over $F \setminus F_r$ plus the sum over $F_r$, and the induction hypothesis splits the first part into the sums over $F_1, \ldots, F_{r-1}$. $\square$

For infinite ranges the order of the terms matters, so the definition has to say which order is meant.

**Definition C1.1.2.3.3 (an infinite sum, TAOCP eq. 1.2.3(3)).** Let $R(j)$ be a relation that is true for infinitely many integers. Form the two limits below, one for the indices $j \ge 0$ and one for the indices $j < 0$. When both limits exist, the sum $\sum_{R(j)} a_j$ is convergent, and its value is the sum of the two limits. When one of them does not exist, the sum is divergent and has no value.
$$\sum_{R(j)} a_j = \lim_{n \to \infty} \sum_{\substack{R(j) \\ 0 \le j \le n}} a_j + \lim_{n \to \infty} \sum_{\substack{R(j) \\ -n \le j < 0}} a_j.$$

Node: TA6XKFMSAA · Lean: not yet stated

The definition cuts the integers into the nonnegative part and the negative part and sums each part by its own limit, in the order of the index. A single limit of symmetric windows would hide a trap: $\sum_j j$ has symmetric partial sums $0$, yet it is not convergent in this sense, because neither half converges. The word convergent has its usual meaning for a sequence indexed by $j \ge 0$.

The sum $\sum_{j \ge 0} 2^{-j}$ is convergent, since the partial sums are $2 - 2^{-n}$ and the limit is $2$. Over all integers, $\sum_j 2^{-|j|}$ has the nonnegative part $2$ and the negative part $\sum_{j \ge 1} 2^{-j} = 1$, so its value is $3$. The sum $\sum_{j \ge 1} 1/j$ is divergent. The block of terms from $2^m + 1$ to $2^{m+1}$ has $2^m$ terms, each at least $2^{-m-1}$, so it adds at least $1/2$, and $H_{2^m} \ge 1 + m/2$. The growth is slow, since $H_{1000} = 7.485\ldots$, but it has no bound. Finally $\sum_{j \ge 1} (-1)^{j+1}/j$ is convergent, with the value $\ln 2 = 0.6931\ldots$; it will serve below as the example of a series that converges without converging absolutely.

With the notation settled, the first rule is the one everybody already uses to expand $(a_1+a_2)(b_1+b_2+b_3)$.

**Theorem C1.1.2.3.4 (the distributive law, TAOCP eq. 1.2.3(4)).** For finite sets $R$ and $S$ of integers,
$$\Bigl(\sum_{R(i)} a_i\Bigr)\Bigl(\sum_{S(j)} b_j\Bigr) = \sum_{R(i)} \Bigl(\sum_{S(j)} a_i b_j\Bigr).$$

Node: TAT0EPRN7R · Lean: `TAOCP.S1_2_3.eq4`

The same holds for infinite sums when both sums on the left are convergent (exercise 1.2.3-5); absolute convergence is not needed.

The product of two sums is the sum of all products of a term of the first with a term of the second, and the right side groups these products by $i$. As in the book, a double sum $\sum_{R(i)} \sum_{S(j)} a_{ij}$ carries no parentheses, and the inner sum is always the one on the right.

A two-by-three case is large enough to show the grouping by $i$. Take $R = \{1, 2\}$ with $a_1 = 1$, $a_2 = 2$ and $S = \{1, 2, 3\}$ with $b_1 = 3$, $b_2 = 4$, $b_3 = 5$. The left side is $3 \cdot 12 = 36$. On the right, the inner sum for $i = 1$ is $1 \cdot (3 + 4 + 5) = 12$, for $i = 2$ it is $2 \cdot 12 = 24$, and the total is $36$.

*Proof.* Treat the whole second sum as one number $B=\sum_S b_j$ and pull it through the outer sum; then nothing but the two-term law $a(b+c)=ab+ac$ is ever used. Finite case. Fix $S$ and the numbers $b_j$, and put $B = \sum_S b_j$. The claim is $\bigl(\sum_R a_i\bigr) B = \sum_R a_i B$ together with $a_i B = \sum_S a_i b_j$. The second part is the repeated distributive law $a (b_1 + \cdots + b_s) = ab_1 + \cdots + ab_s$ for numbers, which follows from the two-term law by induction on $s$. The first part has the same form, and is proved by induction on $|R|$. For $|R| = 0$ both sides are $0$. If $R = R' \cup \{i_0\}$, then $\bigl(\sum_{R'} a_i + a_{i_0}\bigr) B = \bigl(\sum_{R'} a_i\bigr) B + a_{i_0} B = \sum_{R'} a_i B + a_{i_0} B = \sum_R a_i B$.

Infinite case. Let $A = \sum_R a_i$ and $B = \sum_S b_j$ be convergent in the sense of eq. 1.2.3(3). Fix $i$. Each partial sum of the inner sum $\sum_{S(j)} a_i b_j$ is $a_i$ times the partial sum of $B$ with the same range, by the finite case. A constant factor goes through a limit, so both limits of eq. 1.2.3(3) exist for the inner sum, and its value is $a_i B$. The outer sum is then $\sum_{R(i)} a_i B$, and the same argument with the constant $B$ shows that it is convergent with the value $AB$. $\square$

The second rule relabels the index. Relabelling cannot change a finite sum, but it must be a one-to-one matching of the terms, and for infinite sums it can change the value unless the series is well behaved.

**Theorem C1.1.2.3.5 (the change of the index, TAOCP eq. 1.2.3(5)).** Let $R(i)$ be a relation and let $p$ be a function from the integers to the integers. Suppose that $p$ maps the set $\{j : R(p(j))\}$ one to one onto the set $\{i : R(i)\}$. Then
$$\sum_{R(i)} a_i = \sum_{R(j)} a_j = \sum_{R(p(j))} a_{p(j)}.$$

Node: TARPT5ZEHK · Lean: `TAOCP.S1_2_3.eq5`, `TAOCP.S1_2_3.eq5_book`

The first equality only renames the index, and the second is the change by $p$. For a finite set it always holds. For an infinite sum it holds for $p(j) = c + j$ and $p(j) = c - j$ with any integer $c$, and for every $p$ when $\sum_{R(i)} |a_i|$ is finite.

The hypothesis on $p$ says that it matches the values $j$ with $R(p(j))$ one to one with the values $i$ with $R(i)$, so the right sum has the same terms as the left, in another order. The two cases that matter in practice are the shift $p(j) = c + j$ and the reflection $p(j) = c - j$; almost every manipulation of a sum uses one of them, and the book asks the reader to study the shift of eq. 1.2.3(6) with care. The restriction to these two cases for infinite sums is necessary. In a series that converges but not absolutely, a general $p$ can change the value: a rearrangement of $\sum (-1)^{j+1}/j$ that takes two positive terms for each negative term has the sum $\tfrac32 \ln 2$ instead of $\ln 2$ (a standard fact of analysis; by Riemann's theorem the rearrangements of a conditionally convergent series reach every real value). Exercise 1.2.3-8 asks for an example of a related failure of the interchange.

Take $a_j = j^2$, $R(i)$ equal to $0 \le i \le 4$, and $p(j) = 4 - j$. The left side is $0 + 1 + 4 + 9 + 16 = 30$. The relation $R(p(j))$ is $0 \le 4 - j \le 4$, that is $0 \le j \le 4$, and the right side is $\sum_{0 \le j \le 4} (4 - j)^2 = 16 + 9 + 4 + 1 + 0 = 30$. When $p$ is not a bijection onto the range, the hypothesis fails. Take $p(j) = j^2$ with the relation $0 \le i \le 10$. The set $\{j : 0\le j^2\le 10\}$ is $\{-3,\ldots,3\}$, whose images are $i = 0, 1, 4, 9$, and the sum $\sum_{R(p(j))} a_{p(j)}$ counts each of $i = 1, 4, 9$ twice. Eq. 1.2.3(18) below gives the exact value in such a case.

*Proof.* The finite case needs only a matching of terms. By the hypothesis, $p$ restricted to $J = \{j : R(p(j))\}$ is a bijection onto $I = \{i : R(i)\}$. The sum over $J$ of $a_{p(j)}$ has one term $a_i$ for each $i \in I$, by the match $i = p(j)$, so it is the sum over $I$ of $a_i$ in a different order, which is equal by the fact on finite sums.

For infinite sums the proof has two parts, because the two kinds of $p$ need different arguments. Begin with the shift and the reflection, which keep the windows of the definition under control. Let $U_n = \sum_{R(i), 0 \le i \le n} a_i$ and $V_m = \sum_{R(i), -m \le i < 0} a_i$, and let $T$ be the value $\lim U_n + \lim V_m$ of eq. 1.2.3(3). The sum of the terms with $-m \le i \le n$ is $U_n + V_m$, so it tends to $T$ when $m$ and $n$ tend to infinity independently. Now let $p(j) = c + j$. The terms with $-m \le j \le n$ of the new sum are the terms $a_i$ of the old sum with $-m + c \le i \le n + c$. This is a window of the same kind, with the end points $-(m - c)$ and $n + c$, which both tend to infinity. So the window sums of the new sum tend to $T$ in the same independent sense. Then both limits of eq. 1.2.3(3) exist for the new sum: two window sums with the same left end differ by a difference of two partial sums of the nonnegative part, and that difference tends to $0$ as both right ends grow, so these partial sums form a Cauchy sequence, and likewise for the negative part. The two limits add up to the limit of the window sums, which is $T$. The case $p(j) = c - j$ is the same: the window $-m \le j \le n$ of the new sum matches the window $c - n \le i \le c + m$ of the old sum.

Now let $p$ be arbitrary and let $\sum_{R(i)} |a_i|$ be convergent, with $T$ the value of $\sum_{R(i)} a_i$. Absolute convergence makes the order irrelevant, as the following estimate shows. For each $\varepsilon > 0$ there is an $M$ such that the sum of $|a_i|$ over the $i \in I$ with $|i| > M$ is less than $\varepsilon$. Let $F_1 \subset F_2 \subset \cdots$ be finite sets with union $I$. Take $k_0$ such that $F_k$ contains all $i \in I$ with $|i| \le M$ for $k \ge k_0$. Then for such $k$ both $|T - \sum_{I, |i| \le M} a_i|$ and $|\sum_{F_k} a_i - \sum_{I, |i| \le M} a_i|$ are at most $\varepsilon$, so $|\sum_{F_k} a_i - T| \le 2\varepsilon$. This shows that the sum is the limit along any sequence of finite sets that grows to $I$. Apply this to $J$, the set of the $j$ with $R(p(j))$. The sums of the absolute values over finite parts of $J$ are bounded by the sum of $|a_i|$ over $I$, so the new sum is absolutely convergent too. Take $J_k = \{j \in J : |p(j)| \le k\}$. These are finite sets that grow to $J$, because $p$ is a bijection of $J$ onto $I$ and only finitely many $i \in I$ have $|i| \le k$. By the finite case, $\sum_{J_k} a_{p(j)} = \sum_{I, |i| \le k} a_i \to T$, so the new sum has the value $T$. $\square$

The shift of the next example is the one that the geometric progression needs.

**Example C1.1.2.3.6 (a shift of the index, TAOCP eq. 1.2.3(6)).** For integers $n \ge 1$:
$$\sum_{1 \le j \le n} a_j = \sum_{1 \le j - 1 \le n} a_{j-1} = \sum_{2 \le j \le n + 1} a_{j-1}.$$

Node: TABDYK947N · Lean: `TAOCP.S1_2_3.eq6`

This is eq. 1.2.3(5) with $p(j) = j - 1$. Adding $1$ to each part turns $1 \le j - 1 \le n$ into $2 \le j \le n + 1$, so the index moves up by one and the term moves down by one. Moves of this kind bring a sum into a form in which it can be combined with another sum, and the derivation of eq. 1.2.3(14) below uses exactly this one.

With $a_j = j^2$ and $n = 4$ the left side is $1 + 4 + 9 + 16 = 30$, and the right side is $\sum_{j=2}^{5} (j - 1)^2 = 1 + 4 + 9 + 16 = 30$. The same four numbers appear, with the label $j$ moved by one.

The third rule adds an array by rows or by columns, and so it asks the question the first two did not: when does the order of two summations not matter?

**Theorem C1.1.2.3.7 (the interchange of two sums, TAOCP eq. 1.2.3(7)).** For finite sets $R$ and $S$,
$$\sum_{R(i)} \sum_{S(j)} a_{ij} = \sum_{S(j)} \sum_{R(i)} a_{ij}.$$

Node: TA09P1QYVS · Lean: `TAOCP.S1_2_3.eq7`

For infinite sets the interchange is valid when $\sum_{R(i)} \sum_{S(j)} |a_{ij}|$ exists, and also when one of $R$ and $S$ is finite and each infinite sum that occurs is convergent.

The array $(a_{ij})$ with $i \in R$ and $j \in S$ can be summed by rows or by columns, and the two results are equal. The rule earns its keep because often one of the two inner sums has a closed form and the other does not. For infinite sets the order can matter, as the counterexample after the proof shows.

For the array $a_{ij} = i + 10j$ with $i \in \{1, 2\}$ and $j \in \{1, 2, 3\}$, rows give $11 + 21 + 31 = 63$ and $12 + 22 + 32 = 66$, total $129$. Columns give $11 + 12 = 23$, $21 + 22 = 43$ and $31 + 32 = 63$, total $129$.

*Proof.* The finite case is an induction on $|S|$ that peels off one column. For $|S| = 0$ both sides are $0$. If $S = S' \cup \{j_0\}$, then $\sum_R \sum_S a_{ij} = \sum_R (\sum_{S'} a_{ij} + a_{ij_0}) = \sum_R \sum_{S'} a_{ij} + \sum_R a_{ij_0}$, by eq. 1.2.3(8), which the next block proves from the commutativity of addition alone. By the induction hypothesis the first part is $\sum_{S'} \sum_R a_{ij}$, and the whole is $\sum_{S'} \sum_R a_{ij} + \sum_R a_{ij_0} = \sum_S \sum_R a_{ij}$.

For the absolutely convergent case, first let all $a_{ij} \ge 0$. A sum of nonnegative terms in the sense of eq. 1.2.3(3) is the least upper bound of its finite partial sums. Let $K$ run over the finite sets of pairs $(i, j)$ with $R(i)$ and $S(j)$. Each $\sum_K a_{ij}$ is at most the sum by rows, since no term is negative. A finite part of the outer sum by rows is a finite sum of inner sums, and each inner sum is the least upper bound of its own finite parts, so that finite part is the least upper bound of some of the $\sum_K a_{ij}$. Hence the sum by rows is the least upper bound of all $\sum_K a_{ij}$. The same holds for the sum by columns, so the two iterated sums are equal. For real $a_{ij}$, write $a_{ij} = b_{ij} - c_{ij}$ with $b_{ij} = \max(a_{ij}, 0)$ and $c_{ij} = \max(-a_{ij}, 0)$. Both are nonnegative and at most $|a_{ij}|$, so their iterated sums are finite and do not depend on the order. Subtract them with eq. 1.2.3(8) for convergent sums. For complex $a_{ij}$, apply this to the real and the imaginary parts. The case with one finite range is a finite sum of convergent sums, which is eq. 1.2.3(8) for infinite sums. $\square$

The hypothesis of absolute convergence cannot be dropped. Let $R = S = \{1, 2, 3, \ldots\}$ and let $a_{ii} = 1$, $a_{i+1,i} = -1$ and all other $a_{ij} = 0$. For fixed $i \ge 2$ the row has the two nonzero terms $a_{ii} = 1$ and $a_{i,i-1} = -1$, so its sum is $0$, while row $1$ has only $a_{11} = 1$. The sum of the row sums is therefore $1$. For each fixed $j$ the column has $a_{jj} = 1$ and $a_{j+1,j} = -1$, so each column sum is $0$ and the sum of the column sums is $0$. Thus $\sum_i \sum_j a_{ij} = 1$ and $\sum_j \sum_i a_{ij} = 0$. The double sum of the absolute values is infinite, so the first condition fails. To see where the unit is lost, cut the array off at $i, j \le N$. The rows behave as before: row $1$ adds to $1$ and rows $2$ to $N$ add to $0$, so the row sums total $1$. Columns $1$ to $N-1$ still add to $0$, but column $N$ has lost its entry $a_{N+1,N} = -1$, which lies in row $N+1$, so it adds to $1$, and the column sums total $1$ as well, as the finite case of the theorem requires. The unbalanced $1$ always sits in the last column, and as $N$ grows it moves off to infinity, so that no column of the infinite array keeps it.

The next rule is the special case of the interchange with two columns, and it is what lets a sum be split into its parts.

**Theorem C1.1.2.3.8 (the sum of a sum, TAOCP eq. 1.2.3(8)).** For a finite set $R$ and numbers $b_i$ and $c_i$,
$$\sum_{R(i)} (b_i + c_i) = \sum_{R(i)} b_i + \sum_{R(i)} c_i.$$

Node: TAS2J49EG5 · Lean: `TAOCP.S1_2_3.eq8`

The same holds for infinite sums when the two sums on the right are convergent.

This is eq. 1.2.3(7) with a two-element $S$, $a_{i1} = b_i$ and $a_{i2} = c_i$, and it says that a sum is additive in its terms. Together with $\sum_R c a_i = c \sum_R a_i$, the special case of eq. 1.2.3(4), it says that the sum is a linear function of the sequence of terms.

With $b_j = j$ and $c_j = j^2$ over $1 \le j \le 4$, $\sum (j + j^2) = 2 + 6 + 12 + 20 = 40$, and $\sum j + \sum j^2 = 10 + 30 = 40$.

*Proof.* Peel off one index and regroup four numbers. For a finite $R$, use induction on $|R|$. The case $|R| = 0$ is $0 = 0 + 0$. For $R = R' \cup \{i_0\}$, the sum $\sum_R (b_i + c_i) = \sum_{R'} (b_i + c_i) + (b_{i_0} + c_{i_0})$. By the induction hypothesis this is $\sum_{R'} b_i + \sum_{R'} c_i + b_{i_0} + c_{i_0}$, and by the commutative law of addition it is $\bigl(\sum_{R'} b_i + b_{i_0}\bigr) + \bigl(\sum_{R'} c_i + c_{i_0}\bigr) = \sum_R b_i + \sum_R c_i$. For infinite sums, each of the two limits of eq. 1.2.3(3) is a limit of a sum of two sequences of partial sums, and the limit of a sum is the sum of the limits when both exist. $\square$

So far the inner range did not depend on the outer index. In practice it often does, as in a sum over the divisors of $i$, and the interchange then has to change the limits as well.

**Theorem C1.1.2.3.9 (the interchange when the inner range depends on the outer index, TAOCP eq. 1.2.3(9)).** Let $R(i)$ and $S(i, j)$ be relations, with finitely many pairs $(i, j)$ for which both hold. Define $R'(i, j)$ as the relation "$R(i)$ and $S(i, j)$", and define $S'(j)$ as the relation "$R'(i, j)$ holds for at least one integer $i$". Then
$$\sum_{R(i)} \sum_{S(i,j)} a_{ij} = \sum_{S'(j)} \sum_{R'(i,j)} a_{ij}.$$

Node: TAP3JGY2XE · Lean: `TAOCP.S1_2_3.eq9`

Both sides add $a_{ij}$ once for each pair $(i, j)$ that satisfies $R(i)$ and $S(i, j)$; the left side groups the pairs by $i$ and the right side by $j$. The relation $S'(j)$ keeps only the columns that have a term, and $R'(i, j)$ keeps in column $j$ the rows that have a term. Writing $S'$ in a simple form can be hard, and eq. 1.2.3(10) below is a case where it is easy. Eq. 1.2.3(7) is the special case in which $S(i, j)$ does not depend on $i$.

Let $R(i)$ be $1 \le i \le 4$ and $S(i, j)$ be "$j \ge 1$ and $j$ divides $i$", with $a_{ij} = i/j$. The condition $j \ge 1$ matters, because without it the negative divisors of $i$ would be in the range too. By rows, $i = 1$ gives $1$, $i = 2$ gives $2 + 1 = 3$, $i = 3$ gives $3 + 1 = 4$ and $i = 4$ gives $4 + 2 + 1 = 7$, total $15$. By columns, $S'(j)$ is $1 \le j \le 4$. For $j = 1$ the terms are $i/1$ for $i = 1, \ldots, 4$, total $10$. For $j = 2$ the rows with $2 \mid i$ are $i = 2, 4$, total $1 + 2 = 3$. For $j = 3$ only $i = 3$ qualifies, total $1$, and for $j = 4$ only $i = 4$, total $1$. The sum is $10 + 3 + 1 + 1 = 15$.

*Proof.* Both sides are one finite sum over a set of pairs, grouped in two ways. Let $P$ be the set of pairs $(i, j)$ with $R'(i, j)$, finite by hypothesis. Group the sum $\sum_P a_{ij}$ by the first coordinate: the pairs with a given $i$ form the set $\{(i, j) : S(i, j)\}$ if $R(i)$ and are absent otherwise, so the grouped sum is $\sum_{R(i)} \sum_{S(i,j)} a_{ij}$. Group the same sum by the second coordinate: the pairs with a given $j$ are those with $R'(i, j)$, and the column $j$ is not empty exactly when $S'(j)$ holds. So the grouped sum is $\sum_{S'(j)} \sum_{R'(i,j)} a_{ij}$. By the fact on finite sums, the two groupings of $\sum_P a_{ij}$ have the same value. $\square$

A triangle of indices is the most common case of a dependent range.

**Example C1.1.2.3.10 (a triangle of indices, TAOCP eq. 1.2.3(10)).** For $n \ge 1$,
$$\sum_{i=1}^n \sum_{j=1}^i a_{ij} = \sum_{j=1}^n \sum_{i=j}^n a_{ij}.$$

Node: TA05RYNQEA · Lean: `TAOCP.S1_2_3.eq10`

Here $R(i)$ is $1 \le i \le n$ and $S(i, j)$ is $1 \le j \le i$. The relation $S'(j)$ is "there is an $i$ with $1 \le i \le n$ and $1 \le j \le i$", which means $1 \le j \le n$: such an $i$ needs $1 \le j \le i \le n$, and for $1 \le j \le n$ the choice $i = n$ works. The relation $R'(i, j)$ is $j \le i \le n$ together with $1 \le j$. The cells form a triangle, which the left side adds by rows and the right side by columns.

For $n = 3$ the left side is $a_{11} + (a_{21} + a_{22}) + (a_{31} + a_{32} + a_{33})$ and the right side is $(a_{11} + a_{21} + a_{31}) + (a_{22} + a_{32}) + a_{33}$. With $a_{ij} = ij$ the two sums are $1 + (2 + 4) + (3 + 6 + 9) = 25$ and $(1 + 2 + 3) + (4 + 6) + 9 = 25$.

The fourth rule works on the range itself: when two ranges overlap, a term in both must be counted correctly.

**Theorem C1.1.2.3.11 (the sum over a union and an intersection, TAOCP eq. 1.2.3(11)).** Let $R(j)$ and $S(j)$ be relations with finite sums. Then
$$\sum_{R(j)} a_j + \sum_{S(j)} a_j = \sum_{R(j) \text{ or } S(j)} a_j + \sum_{R(j) \text{ and } S(j)} a_j.$$

Node: TAK6H7XXM8 · Lean: `TAOCP.S1_2_3.eq11`

For infinite sums the same holds when three of the four sums are convergent, and then the fourth is too.

A term in both ranges is counted twice on the left, and on the right once in the union and once in the intersection. A term in only one of the ranges is counted once on each side. This is inclusion and exclusion for two sets, with a weight on each element. It is used when two ranges overlap in one or two indices, as in the next block, and when they do not overlap at all, so that the second sum on the right is empty.

Let $a_j = j$, $R(j)$ be $1 \le j \le 4$ and $S(j)$ be $3 \le j \le 6$. The left side is $10 + 18 = 28$. The union is $1 \le j \le 6$ with sum $21$, the intersection is $\{3, 4\}$ with sum $7$, and $21 + 7 = 28$.

*Proof.* The finite case splits each range along the overlap. Let $A = \{j : R(j)\}$ and $B = \{j : S(j)\}$. Split $A$ into the disjoint parts $A \setminus B$ and $A \cap B$, and $B$ into $B \setminus A$ and $A \cap B$. By the fact on finite sums, $\sum_A = \sum_{A \setminus B} + \sum_{A \cap B}$ and $\sum_B = \sum_{B \setminus A} + \sum_{A \cap B}$. Add: $\sum_A + \sum_B = \bigl(\sum_{A \setminus B} + \sum_{B \setminus A} + \sum_{A \cap B}\bigr) + \sum_{A \cap B} = \sum_{A \cup B} + \sum_{A \cap B}$, because $A \cup B$ is the disjoint union of the three parts. For the infinite case, the identity holds for each pair of window sums by the finite case, and the limits of the four window sums exist when three of them do, because the fourth is a combination of the three by the identity. $\square$

The case that occurs most often is two ranges that share a single index.

**Example C1.1.2.3.12 (two ranges that share one index, TAOCP eq. 1.2.3(12)).** For integers $1 \le m \le n$,
$$\sum_{1 \le j \le m} a_j + \sum_{m \le j \le n} a_j = \sum_{1 \le j \le n} a_j + a_m.$$

Node: TA745K9V0X · Lean: `TAOCP.S1_2_3.eq12`

This is eq. 1.2.3(11) with $R(j)$ equal to $1 \le j \le m$ and $S(j)$ equal to $m \le j \le n$. The union is $1 \le j \le n$ and the intersection is $j = m$ only, so its sum is the single term $a_m$. Summing the first $m$ terms and then the terms from $m$ to $n$ counts $a_m$ twice, and the formula takes it away once.

For $a_j = 2^j$, $m = 3$ and $n = 6$ the left side is $(2 + 4 + 8) + (8 + 16 + 32 + 64) = 14 + 120 = 134$, and the right side is $(2 + 4 + 8 + 16 + 32 + 64) + 8 = 126 + 8 = 134$.

Now the rules can be combined. The first result they give is a sum over the pairs $j\le i$, which has no direct expression as a product.

**Theorem C1.1.2.3.13 (the sum over a triangle of products, TAOCP eq. 1.2.3(13)).** For numbers $a_0, \ldots, a_n$,
$$\sum_{i=0}^n \sum_{j=0}^i a_i a_j = \frac12 \Bigl(\Bigl(\sum_{i=0}^n a_i\Bigr)^2 + \sum_{i=0}^n a_i^2\Bigr).$$

Node: TAQS8MZ2E4 · Lean: `TAOCP.S1_2_3.eq13`, `TAOCP.S1_2_3.eq13_div`

The left side is the sum of the products $a_i a_j$ over all pairs with $j \le i$. The full square sum $\sum_i \sum_j a_i a_j$ is the square of the sum, and it contains each product with $i \ne j$ twice (as $a_i a_j$ and as $a_j a_i$) and each square $a_i^2$ once. So the triangle, which has each product once together with the diagonal, is half of the square plus half of the diagonal. The generalization to three indices is exercise 1.2.3-29.

For $n = 2$ and $(a_0, a_1, a_2) = (1, 2, 3)$ the triangle has the products $a_0 a_0 = 1$, $a_1 a_0 = 2$, $a_1 a_1 = 4$, $a_2 a_0 = 3$, $a_2 a_1 = 6$, $a_2 a_2 = 9$, with the sum $25$. The right side is $\tfrac12 (6^2 + 14) = \tfrac12 \cdot 50 = 25$, since $\sum a_i = 6$ and $\sum a_i^2 = 1 + 4 + 9 = 14$.

*Proof.* The proof counts the square twice, once as two triangles. Let $S_1 = \sum_{0 \le j \le i \le n} a_i a_j$ be the triangle sum and $S_2 = \sum_{0 \le i \le j \le n} a_i a_j$. Swapping the names $i$ and $j$ (eq. 1.2.3(5)) and using $a_j a_i = a_i a_j$ gives $S_2 = S_1$. The square $\{0 \le i, j \le n\}$ is the union of the two triangles $j \le i$ and $i \le j$, and their intersection is the diagonal $i = j$. By eq. 1.2.3(11), $S_1 + S_2 = \sum_{0 \le i, j \le n} a_i a_j + \sum_{0 \le i \le n} a_i a_i$. The first sum is $\bigl(\sum_i a_i\bigr)\bigl(\sum_j a_j\bigr)$ by eq. 1.2.3(4), and the second is $\sum_i a_i^2$. Since $S_1 = S_2$, this gives $2S_1 = (\sum a_i)^2 + \sum a_i^2$. $\square$

The geometric progression is the test case for the claim that the rules discover results as well as prove them.

**Theorem C1.1.2.3.14 (the sum of a geometric progression, TAOCP eq. 1.2.3(14)).** Let $x \ne 1$ and $n \ge 0$. Then
$$\sum_{0 \le j \le n} a x^j = a \, \frac{1 - x^{n+1}}{1 - x}.$$

Node: TA1ZHGJJ22 · Lean: `TAOCP.S1_2_3.eq14`

Each term of $a, ax, ax^2, \ldots$ is $x$ times the one before. The derivation writes the sum $S$ in two ways, once by splitting off the first term and once by pulling out the factor $x$ and shifting the index, and then solves the resulting equation for $S$, so the answer is found and not guessed. For $x = 1$ the formula has the form $0/0$, and the sum is $(n + 1)a$ (exercise 1.2.3-11). The case $n = -1$ also works with an empty sum, since the formula gives $a(1 - x^0)/(1 - x) = 0$ (exercise 1.2.3-9).

For $a = 3$, $x = 2$ and $n = 5$ the sum is $3(1 + 2 + 4 + 8 + 16 + 32) = 3 \cdot 63 = 189$, and the formula gives $3(1 - 64)/(1 - 2) = 189$. With a ratio below $1$, take $a = 1$, $x = 1/7$ and $n = 3$: the sum is $1 + 1/7 + 1/49 + 1/343 = 400/343$, and the formula gives $(1 - 7^{-4})/(1 - 1/7) = (2400/2401)(7/6) = 400/343$.

*Proof.* The sum reappears, shifted, inside itself, and that gives an equation for it. Let $S = \sum_{0 \le j \le n} a x^j$. Split off the first term by eq. 1.2.3(11), since the range $0 \le j \le n$ is the union of $\{0\}$ and $1 \le j \le n$ and these do not overlap: $S = a + \sum_{1 \le j \le n} a x^j$. In the last sum, pull out $x$ by eq. 1.2.3(4): $\sum_{1 \le j \le n} a x^j = x \sum_{1 \le j \le n} a x^{j-1}$. Shift the index by eq. 1.2.3(6) with $j \to j + 1$: $\sum_{1 \le j \le n} a x^{j-1} = \sum_{0 \le j \le n-1} a x^j$. This is the sum $S$ without its last term: $\sum_{0 \le j \le n-1} a x^j = S - a x^n$ by eq. 1.2.3(11) again. So $S = a + x(S - a x^n) = a + xS - a x^{n+1}$. Then $(1 - x) S = a - a x^{n+1}$, and since $x \ne 1$, division by $1 - x$ gives eq. 1.2.3(14). $\square$

Induction gives a second proof. For $n = 0$ both sides are $a$. If the formula holds for $n$, then the sum to $n + 1$ is $a(1 - x^{n+1})/(1 - x) + a x^{n+1} = a(1 - x^{n+1} + x^{n+1} - x^{n+2})/(1 - x) = a(1 - x^{n+2})/(1 - x)$. This proof checks a formula that the reader must already have, while the derivation above produces it.

The arithmetic progression is the other formula that the book derives by manipulation, and here the reflection of the index does the work.

**Theorem C1.1.2.3.15 (the sum of an arithmetic progression, TAOCP eq. 1.2.3(15)).** For $n \ge 0$,
$$\sum_{0 \le j \le n} (a + bj) = a(n + 1) + \tfrac12 b n (n + 1).$$

Node: TA002PWA11 · Lean: `TAOCP.S1_2_3.eq15`

The terms $a, a + b, a + 2b, \ldots$ increase by the same step $b$. The first term is $a$ and the last is $a + bn$, so their mean is $a + \tfrac12 bn$; the terms lie symmetrically about this mean, and the sum is $n + 1$ copies of it. The derivation makes the symmetry precise: reverse the order of the terms by the reflection $j \to n - j$ and add the reversed sum to the original, so that the dependence on $j$ cancels.

For $a = 5$, $b = 3$, $n = 4$ the terms are $5, 8, 11, 14, 17$ with the sum $55$, and the formula gives $5 \cdot 5 + \tfrac12 \cdot 3 \cdot 4 \cdot 5 = 25 + 30 = 55$. With $a = 0$ and $b = 1$ it gives the sum of the first $n$ integers, $\tfrac12 n(n+1)$.

*Proof.* Let $S = \sum_{0 \le j \le n} (a + bj)$. Reflect the index by eq. 1.2.3(5) with $p(j) = n - j$: the relation $0 \le n - j \le n$ is $0 \le j \le n$, so $S = \sum_{0 \le j \le n} (a + b(n - j)) = \sum_{0 \le j \le n} (a + bn - bj)$. Add this to the original form of $S$ with eq. 1.2.3(8): $2S = \sum_{0 \le j \le n} \bigl((a + bj) + (a + bn - bj)\bigr) = \sum_{0 \le j \le n} (2a + bn)$. The terms do not depend on $j$, and there are $n + 1$ of them, so $2S = (n + 1)(2a + bn)$ and $S = (n + 1)(a + \tfrac12 bn) = a(n + 1) + \tfrac12 bn(n + 1)$. $\square$

The remaining items turn the range of a sum into a factor, and they start with the factor itself.

**Definition C1.1.2.3.16 (the bracket of a statement, TAOCP eq. 1.2.3(16)).** For a statement $P$, the bracket is $[P] = 1$ if $P$ is true and $[P] = 0$ if $P$ is false.

Node: TA4DR5SCA3 · Lean: `TAOCP.S1_2_3.eq16`

The bracket turns a logical value into a number, so that it can be added and multiplied. Then $[P \text{ and } Q] = [P][Q]$, $[\text{not } P] = 1 - [P]$, and $[P \text{ or } Q] = [P] + [Q] - [P][Q]$. The convention is due to K. E. Iverson.

Brackets count. $[3 < 5] = 1$ and $[3 = 5] = 0$. The number of primes up to $10$ is $\sum_{j=1}^{10} [j \text{ is prime}] = 4$, since the bracket is $1$ for $j = 2, 3, 5, 7$ and $0$ for the other six values. Brackets also select: $\sum_{j=1}^{10} [j \text{ is even}] \, j = 2 + 4 + 6 + 8 + 10 = 30$.

With the bracket in hand, the condition under a sum sign can be moved into the summand.

**Theorem C1.1.2.3.17 (a sum over a relation as a sum over all integers, TAOCP eq. 1.2.3(17)).** Let $a_j$ be defined for each integer $j$, and let only finitely many $j$ satisfy $R(j)$. Then the sum over $R(j)$ equals a sum with no relation, in which $j$ takes every integer value:
$$\sum_{R(j)} a_j = \sum_j a_j [R(j)].$$

Node: TATAK9SZM9 · Lean: `TAOCP.S1_2_3.eq17`, `TAOCP.S1_2_3.eq17_all`

On the right, a term with $R(j)$ false is $a_j \cdot 0 = 0$ and a term with $R(j)$ true is $a_j \cdot 1 = a_j$, so only finitely many terms of the sum over all integers are not zero, and it is a sum in the sense of the definition. The relation has left the summation sign and entered the term, where algebra can handle it.

With $a_j = j^2$ and $R(j)$ equal to $0 \le j \le 3$ the sum is $0 + 1 + 4 + 9 = 14$. In the sum over all integers the terms with $j < 0$ or $j > 3$ are $0$ and the others are $a_j$, so the total is again $14$.

*Proof.* Split the integers into the set $A = \{j : R(j)\}$ and its complement. On $A$ the term $a_j [R(j)]$ is $a_j$, and outside $A$ it is $0$. So the sum over all integers is the sum over $A$ of $a_j$ plus a sum of zeros, and a sum of zeros is $0$. $\square$

The same device settles what a change of the index really does, even when $p$ is not a bijection.

**Theorem C1.1.2.3.18 (the bracket form of the change of index, TAOCP eq. 1.2.3(18)).** Let $p$ be a function on the integers, and let finitely many integers $j$ satisfy $R(p(j))$. Then
$$\sum_{R(p(j))} a_{p(j)} = \sum_i a_i \, [R(i)] \sum_j [i = p(j)].$$

Node: TADNS4HBGD · Lean: `TAOCP.S1_2_3.eq18`

In particular, if $p$ matches the $j$ with $R(p(j))$ one to one with the $i$ with $R(i)$, the inner sum is $1$ whenever $R(i)$ holds, and the right side is $\sum_{R(i)} a_i$.

The identity proves eq. 1.2.3(5) from eq. 1.2.3(17) and the interchange of two sums. It also gives the true value of the sum when $p$ is not a bijection: each value $i$ is counted as many times as there are $j$ with $p(j) = i$. That is the reason for the care that the book asks for in a change of the index.

Take $a_i = i$, $R(i)$ equal to $0 \le i \le 10$, and $p(j) = j^2$. The left side is $\sum_{0 \le j^2 \le 10} j^2 = 28$, over the values $j = -3, \ldots, 3$. The inner sum $\sum_j [i = j^2]$ is $1$ for $i = 0$, is $2$ for $i = 1, 4, 9$ (since $j = \pm 1, \pm 2, \pm 3$), and is $0$ for the other $i$. So the right side is $0 \cdot 1 + (1 + 4 + 9) \cdot 2 = 28$, and the double count of $1$, $4$ and $9$ is exactly what the left side shows.

*Proof.* By eq. 1.2.3(17), $\sum_{R(p(j))} a_{p(j)} = \sum_j a_{p(j)} [R(p(j))]$. For each $j$, write $a_{p(j)} [R(p(j))] = \sum_i a_i [R(i)] [i = p(j)]$: in the sum over $i$ only the term with $i = p(j)$ is not zero. This gives a double sum over $j$ and $i$ with only finitely many nonzero terms. Interchange the two sums by eq. 1.2.3(7), which is valid because only finitely many terms are nonzero, to get $\sum_i a_i [R(i)] \sum_j [i = p(j)]$. $\square$

A special bracket occurs so often that it has a name.

**Definition C1.1.2.3.19 (the Kronecker delta, TAOCP eq. 1.2.3(19)).** The Kronecker delta of two integers $i$ and $j$ is $\delta_{ij} = [i = j]$, that is $1$ if $i = j$ and $0$ if $i \ne j$.

Node: TAX4BE9YWF · Lean: `TAOCP.S1_2_3.eq19`

The delta is the bracket of an equality, and its most useful property is that it picks one term out of a sum: $\sum_j \delta_{ij} a_j = a_i$ when the range of $j$ contains $i$, since all the other terms are zero. It is the entry $(i, j)$ of the identity matrix. The notation is due to L. Kronecker (1868), and the general bracket to Iverson (1962).

Here $\delta_{33} = 1$ and $\delta_{34} = 0$. For $a_j = j^2$ and $i = 4$ over the range $1 \le j \le 6$, $\sum_{j=1}^6 \delta_{4j} j^2 = 16$. Summed over $j$ alone, $\delta_{ij}$ gives $1$ if $i$ is in the range and $0$ if not. The identity matrix of order $3$ is the array with $\delta_{ij}$ in row $i$ and column $j$, namely $1$ on the diagonal and $0$ elsewhere.

Products follow sums, with multiplication in the place of addition and one change in the value of the empty case.

**Definition C1.1.2.3.20 (the product over a relation, TAOCP eq. 1.2.3(20)).** For a relation $R(j)$ that is true for finitely many integers $j$, the product $\prod_{R(j)} a_j$ is the product of the numbers $a_j$ over all $j$ with $R(j)$. If no integer satisfies $R(j)$, the product is $1$.

Node: TA1PQTX9YZ · Lean: `TAOCP.S1_2_3.eq20`

The empty product is $1$, not $0$, for the same reason that the empty sum is $0$: $1$ is the neutral element of multiplication, and with this choice the product over two ranges laid end to end is still the product of the two products. The rules for sums keep their form for products: the change of the index (eq. 1.2.3(5)), the interchange of two products and the rule for the union and the intersection. For the last, $\prod_{R} a_j \cdot \prod_{S} a_j = \prod_{R \text{ or } S} a_j \cdot \prod_{R \text{ and } S} a_j$, and the proof is that of eq. 1.2.3(11) with products. For positive terms the logarithm turns a product into a sum, $\log_b \prod_{R(j)} a_j = \sum_{R(j)} \log_b a_j$ (exercise 1.2.3-24), by eq. 1.2.2(11).

Two small cases fix the conventions: $\prod_{j=1}^5 j = 120$ and $\prod_{1 \le j \le 0} a_j = 1$. A product with a closed form is $\prod_{j=2}^n (1 - 1/j^2)$, which for $n = 4$ is $\tfrac34 \cdot \tfrac89 \cdot \tfrac{15}{16} = \tfrac{360}{576} = \tfrac58$, and $(n + 1)/(2n) = 5/8$ at $n = 4$; exercise 1.2.3-28 is about this formula.

The last two items return to the interchange of eq. 1.2.3(9), whose proof in the book rests on an identity between brackets.

**Theorem C1.1.2.3.21 (the bracket form of the change of the order of two sums, TAOCP eq. 1.2.3(21)).** Let $R(i)$ and $S(i, j)$ be relations, and let $S'(j)$ and $R'(i, j)$ be as in eq. 1.2.3(9). Then, for all integers $i$ and $j$,
$$[R(i)] \, [S(i, j)] = [R(i) \text{ and } S(i, j)] = [S'(j)] \, [R'(i, j)].$$

Node: TA542PET6X · Lean: `TAOCP.S1_2_3.eq21`

The identity is an equality of numbers that are $0$ or $1$. It says that "row $i$ is in the range and the cell is in the row's range" is the same condition as "column $j$ is in the range and the cell is in the column's range". With it, eq. 1.2.3(9) follows from an interchange over all integers: $\sum_i \sum_j a_{ij} [R(i)] [S(i, j)] = \sum_j \sum_i a_{ij} [S'(j)] [R'(i, j)]$, where only finitely many terms are nonzero. This is the proof that the book gives for the triangle of eq. 1.2.3(10).

The triangle has $R(i)$ equal to $1 \le i \le n$ and $S(i, j)$ equal to $1 \le j \le i$, and then $[1 \le i \le n][1 \le j \le i] = [1 \le j \le i \le n] = [1 \le j \le n][j \le i \le n]$. For $n = 4$ and all $121$ pairs with $-3 \le i, j \le 7$ the two sides agree. By hand, the pair $(i, j) = (3, 2)$ gives $1 \cdot 1$ on both sides and $(2, 3)$ gives $0$ on both.

*Proof.* The first equality is the rule $[P][Q] = [P \text{ and } Q]$: the product is $1$ if and only if both factors are $1$. For the second, $R'(i, j)$ is the statement "$R(i)$ and $S(i, j)$", so $[R'(i, j)] = [R(i) \text{ and } S(i, j)]$. It remains to show $[S'(j)][R'(i, j)] = [R'(i, j)]$. If $R'(i, j)$ is false, both sides are $0$. If $R'(i, j)$ is true, then $i$ is an integer with $R(i)$ and $S(i, j)$, so $S'(j)$ is true, and both sides are $1$. $\square$

The notation also extends to several indices at once, and one case shows how to read it.

**Example C1.1.2.3.22 (a sum over the partitions of an integer, TAOCP eq. 1.2.3(22)).** For an integer $n \ge 1$, the sum below has one term for each way to write $n$ as a sum of positive integers in nonincreasing order, with zeros added at the end to make $n$ numbers:
$$\sum_{\substack{j_1 + \cdots + j_n = n \\ j_1 \ge \cdots \ge j_n \ge 0}} a_{j_1 \ldots j_n}.$$

Node: TAMFDQ9WXX · Lean: not yet stated

The relation under the sum sign has $n$ indices, and the sum has one term for each tuple $(j_1, \ldots, j_n)$ that makes it true: the $j$ are in nonincreasing order, are not negative, and add up to $n$. Such a tuple is a partition of $n$ padded with zeros, so the number of terms is the number $p(n)$ of partitions of $n$. The same letter $n$ is the number of indices and the number to be partitioned, and the reader must not read the relation as "each $j$ is at most $n$" and think of $n^n$ terms.

For $n = 4$ the tuples are $(4,0,0,0)$, $(3,1,0,0)$, $(2,2,0,0)$, $(2,1,1,0)$ and $(1,1,1,1)$: five terms, and $p(4) = 5$. For $n = 5$ they are $(5,0,0,0,0)$, $(4,1,0,0,0)$, $(3,2,0,0,0)$, $(3,1,1,0,0)$, $(2,2,1,0,0)$, $(2,1,1,1,0)$ and $(1,1,1,1,1)$, seven terms, and $p(5) = 7$. For $n = 6$ there are eleven terms.

*Proof.* The claim is that the number of terms is $p(n)$, and it holds because padding with zeros and removing them are inverse operations. A tuple $(j_1, \ldots, j_n)$ with $j_1 \ge \cdots \ge j_n \ge 0$ and sum $n$ has at most $n$ positive entries, since each positive entry is at least $1$ and the sum is $n$. Remove the zero entries to get a partition of $n$ into positive parts in nonincreasing order. Conversely, a partition of $n$ has at most $n$ parts, and adding zeros at the end gives exactly $n$ entries. The two maps are inverse to each other. $\square$

### Algorithms and programs

Section 1.2.3 has no algorithm, no program and no cost analysis; its method is the manipulation of sums, and each manipulation is a block of the previous part.

### The exercises

Exercises 1 to 3 are the place to start, because they test whether the notation has been read exactly: what $a_2+\cdots+a_0$ must be if dotted sums are to join, what a bound of $3.14$ does, and why $\sum_{0\le n^2\le5}$ is not a change of variable, which is the trap of the example after Theorem C1.1.2.3.5. Exercises 5 to 8 carry the rules to infinite sums, and they go with the proofs above: 5, 6 and 7 are the infinite cases of the distributive law, of eq. 1.2.3(11) and of the reflection, and 8 asks for an array like the one after Theorem C1.1.2.3.7, where the interchange fails. Exercises 9 to 11 probe the derivation of the geometric sum at its edges, $n=-1$, $n=-2$ and $x=1$, and Exercises 15 and 16 apply its trick of finding a sum inside itself to $\sum j2^j$ and $\sum jx^j$, the second with no induction at all. Exercises 18 and 21 are the best test of the bracket: one finds the relations $S'$ and $R'$ of eq. 1.2.3(9) for a divisor condition, and the other derives eq. 1.2.3(11) from eq. 1.2.3(17). Exercise 25 is a false derivation to be taken apart, and Exercises 29 to 31 are sums over triangles of indices in the manner of Theorem C1.1.2.3.13: three indices, Binet's identity, and a sum over the pairs $j<k$. Exercises 36 to 46 lead further, into determinants: those of Vandermonde and of Cauchy, their inverses, the Hilbert matrix and the identity of Binet and Cauchy, all of them exercises in manipulating sums and products.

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

### Lean

The Lean file for this section states eqs. (4) to (21), together with the product forms of the rules for changing the index, interchanging and splitting. Eq. (19) and eq. (20) are stated only in part, as described below. The definitions of eqs. (1), (2), (3) and (22) have no Lean statement, so the infinite sums of eq. (3) have no formal counterpart of the rules of this section.

The model differs from the book in a few ways that the reader should know. Sums run over a finite set of integers, and the relation $R(j)$ of the book becomes the finite set of its solutions; the relation $S(i,j)$ of eq. (9) becomes a set of $j$ attached to each $i$. The terms lie in whatever structure each statement needs, an additive commutative monoid, a semiring or a field, so the statements are more general than the real numbers of the text.

Three statements come in two forms. For the change of index, one version assumes that the map sends a finite set one to one onto the range, and the other takes the condition of the book, that each $i$ in the range has exactly one $j$ with $p(j)=i$, and sums over all such $j$. For the triangle of products, the main version avoids division and says that twice the triangle sum is the square of the sum plus the sum of the squares; a second version carries the factor $\tfrac12$ in a field of characteristic zero, which is the form of eq. 1.2.3(13). For eq. (17), one version sums the brackets over the finite set and another over all integers, as the book does.

A few statements differ in strength. Eq. (10) is proved for natural numbers, so it includes $n=0$, which the text leaves out. Eqs. (14) and (15) are proved in a field, and eq. (14) has the hypothesis $x\ne1$. Eq. (18) needs no condition on $p$ and gives eq. (5) when $p$ takes each value of the range once. Eq. (19) is stated by its use, that a sum against $\delta_{ij}$ picks out one term, and not as a definition of $\delta_{ij}$. Eq. (20) says only that the empty product is $1$ and does not define the product over a relation. The file also proves the splitting of a sum into the even and the odd indices.

The infinite case deserves a warning. The sum of an infinite series in Mathlib is defined by unconditional convergence, which agrees with the sum of eq. (3) exactly for absolutely convergent series. For a series that converges but not absolutely, the Mathlib sum can fail to exist while the sum of the book exists, so a faithful Lean statement of one of the rules for an infinite series must assume that the absolute values are summable, or define the limit of eq. (3) directly.

Of the 46 exercises, 30 are stated and solved in Lean, among them the four on infinite sums, while the matrix exercises 40, 41 and 43 to 46 have no Lean statement.

### Notes and history

The sign $\sum$ for a sum is due to Leonhard Euler (1755), and the limits above and below it to J. Fourier (1820). A relation under the sign with no limit above is the usage of the author of the book in the analysis of algorithms, and it is the form that makes eqs. 1.2.3(9) and 1.2.3(11) usable. K. E. Iverson proposed the bracket $[P]$ in 1962 in a notation for programming, and the textbook on concrete mathematics made it common. Kronecker's delta is from 1868. A history and a defense of the bracket notation is in the article of D. E. Knuth in the American Mathematical Monthly, volume 99 (1992), pages 403 to 422.

The cautions about infinite sums are theorems of analysis. P. G. L. Dirichlet (1837) showed that an absolutely convergent series has a sum that does not depend on the order of its terms, and B. Riemann (1854) showed that a conditionally convergent series can be rearranged to have any sum. The interchange of two summations for an absolutely convergent double series is the discrete case of the theorem usually named after Fubini, and Tonelli's version covers nonnegative terms. Any modern text on analysis proves these results.

The identity of exercise 1.2.3-30 is due to J. Binet (1812), and it has the inequality of Cauchy and Schwarz as a consequence. The matrices of the last exercises are classical: the determinants of the Vandermonde and of the Cauchy matrix are in many books on linear algebra, and the Hilbert matrix of exercise 1.2.3-45 is used as a test for numerical methods that invert a matrix.
