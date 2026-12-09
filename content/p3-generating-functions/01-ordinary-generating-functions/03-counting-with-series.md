---
title: Counting with series
sources: [GKP94, Knu97]
reads_with: [GKP94:7.1, GKP94:7.2]
requires: [P2.1, P2.6, P3.1, P3.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Counting with series

### Statement

The product of two series is a convolution, which is exactly what appears when pairs of objects are counted by the sum of their sizes. This observation turns the product of series into a counting tool, and it is the first form of the symbolic method of Chapter 5. To state it, the objects need a size.

**Definition P3.1.37 (a weighted set).** A *weighted set* is a set $A$ with a function $w : A \to \{0, 1, 2, \dots\}$, the *weight*, such that for each $n$ only finitely many elements have weight $n$. Let $a_n$ be the number of elements of weight $n$. The *generating function* of $A$ is $A(z) = \sum_{n \ge 0} a_n z^n = \sum_{x \in A} z^{w(x)}$.

**Example P3.1.38.** Let $A$ be the set of the subsets of $\{1, 2, 3\}$, with $w(S)$ the number of elements of $S$. Then $a_0 = 1$, $a_1 = 3$, $a_2 = 3$, $a_3 = 1$, and $A(z) = (1 + z)^3$.

**Example P3.1.39.** Let $B$ be the set of the positive integers with $w(k) = k$, so that $b_n = 1$ for $n \ge 1$ and $b_0 = 0$. Then $B(z) = z/(1 - z)$. Let $C$ be the set of the even positive integers with $w(k) = k$. Then $C(z) = z^2/(1 - z^2)$.

Two ways of combining sets matter most, the union and the set of pairs, and each has a simple effect on the generating function.

**Theorem P3.1.40 (sum and product rules).** Let $A$ and $B$ be weighted sets.

1. If $A$ and $B$ are disjoint, then the weighted set $A \cup B$ has the generating function $A(z) + B(z)$.
2. The set $A \times B$ of the pairs $(x, y)$, with weight $w(x) + w(y)$, has the generating function $A(z) B(z)$.

Lean: no name in the project for the counting statement; its algebraic core is `PowerSeries.coeff_mul` (proved in Mathlib).

Each rule turns a construction into algebra. The sum rule adds counts, and disjointness is needed: with $A = B = \{x\}$ of weight $1$ the union has one element and generating function $z$, while $A(z) + B(z) = 2z$. The product rule sorts the pairs by the weights of their parts, since a pair of weight $n$ has weights $(i, n - i)$ for exactly one $i$. The set $A \times B$ has finitely many elements of each weight, because $A$ and $B$ have.

**Example P3.1.41.** Take $A$ = the subsets of $\{1, 2\}$ by size, so $A(z) = (1 + z)^2$, and $B$ = the subsets of $\{3, 4\}$, $B(z) = (1+z)^2$. A subset of $\{1, 2, 3, 4\}$ is a pair of one subset of each part, and its size is the sum of the sizes. So the generating function of the subsets of a four-set by size is $(1+z)^4$, with the coefficients $1, 4, 6, 4, 1$.

**Example P3.1.42.** Let $D$ be the set of the numbers $1$ to $6$ with weight equal to the number, the outcomes of one die. Then $D(z) = z + z^2 + \cdots + z^6$. The set of the outcomes of two dice is $D \times D$, and the weight of an outcome is the sum of the dice. So $[z^7] D(z)^2 = 6$ is the number of ordered outcomes with sum $7$.

Pairs fix the number of components, but many problems do not: a sum written as an ordered list of parts may have any number of parts. Lists of every length are a union of products, and the union is a geometric series.

**Theorem P3.1.43 (sequences).** Let $A$ be a weighted set with $a_0 = 0$ (no element of weight $0$). Let $\mathrm{Seq}(A)$ be the set of all finite lists $(x_1, \dots, x_k)$ with $k \ge 0$ and $x_i \in A$, with weight $w(x_1) + \cdots + w(x_k)$. The empty list has weight $0$. Then $\mathrm{Seq}(A)$ is a weighted set, and its generating function is
$$\frac{1}{1 - A(z)}.$$

Lean: no name in the project; the series $\sum_k A(z)^k$ is the geometric series in the ring of Section 1.1 (not yet stated in Lean).

A list of length $k$ is a $k$-fold product, with the generating function $A(z)^k$, and the lists of all lengths form a disjoint union. The condition $a_0 = 0$ keeps the number of lists of each weight finite: a list of weight $n$ has at most $n$ elements. Without it the theorem fails: if $A$ has one element $x$ of weight $0$, the lists $(), (x), (x, x), \dots$ all have weight $0$, there are infinitely many of them, and $1/(1 - A(z)) = 1/(1 - 1)$ has no meaning. The theorem is the main tool of the section.

**Example P3.1.44.** Let $A$ = the positive integers, with $A(z) = z/(1 - z)$. A list of positive integers is a *composition*. Its weight is the sum of its parts. By the theorem, the generating function of the compositions is $1/(1 - z/(1-z)) = (1 - z)/(1 - 2z) = 1 + z + 2z^2 + 4z^3 + \cdots$. So there are $2^{n-1}$ compositions of $n \ge 1$. For $n = 3$ they are $3$, $2 + 1$, $1 + 2$, $1 + 1 + 1$.

**Example P3.1.45.** Let $A$ = the numbers $1$ and $2$, so $A(z) = z + z^2$. The compositions of $n$ into parts $1$ and $2$ have the generating function $1/(1 - z - z^2)$. By Example P3.1.13 their number is $F_{n+1}$. For $n = 4$ they are $1111$, $112$, $121$, $211$, $22$, and $F_5 = 5$.

The series $1/(1-A(z))$ mixes lists of all lengths. Sometimes the number of parts matters too, and a second variable $u$ can record it.

**Theorem P3.1.46 (counting by the number of parts).** Let $A$ be a weighted set with $a_0 = 0$. The number of lists of exactly $k$ elements of $A$ with total weight $n$ is $[z^n] A(z)^k$. The generating function in two variables is $\sum_{k, n} [z^n] A(z)^k\, u^k z^n = 1/(1 - u A(z))$.

Lean: no name in the project; the power $A(z)^k$ is `HPow` on `PowerSeries` (proved in Mathlib).

**Example P3.1.47.** The compositions of $n$ into exactly $k$ parts have the generating function $(z/(1-z))^k = z^k (1-z)^{-k}$, so the count is $[z^{n-k}] (1-z)^{-k} = \binom{n - 1}{k - 1}$. For $n = 7$ and $k = 3$ this is $\binom{6}{2} = 15$.

**Example P3.1.48.** The compositions of $6$ with $k = 2$ parts are $1 + 5, 2 + 4, 3 + 3, 4 + 2, 5 + 1$, five of them, and $\binom{5}{1} = 5$.

### Proof

The sum and product rules of Theorem P3.1.40 are direct counts.

*Proof.* For the union, the elements of weight $n$ in $A \cup B$ are those of $A$ and those of $B$, and the two groups have no common element, so the count is $a_n + b_n$. For the product, a pair $(x, y)$ of weight $n$ has $w(x) = i$ and $w(y) = n - i$ for exactly one $i$ with $0 \le i \le n$. For each $i$ there are $a_i b_{n-i}$ such pairs. So the count of weight $n$ is $\sum_{i=0}^{n} a_i b_{n-i}$, the coefficient of $z^n$ in $A(z)B(z)$. $\square$

The rule for sequences, Theorem P3.1.43, sums infinitely many series. Only finitely many of them reach a given coefficient, so the sum makes sense, and a telescoping sum shows that its partial sums agree with $1/(1 - A)$ in more and more coefficients.

*Proof.* The lists of length $k$ are the $k$-fold product $A^k$ (the lists of length $0$ are one empty list, with generating function $1$). By the product rule their generating function is $A(z)^k$. The series $A(z)$ has order at least $1$, so $A(z)^k$ has order at least $k$ by Exercise 1.1-4. Hence $[z^n] A(z)^k = 0$ for $k > n$, and the number of lists of weight $n$ is the finite sum $\sum_{k=0}^{n} [z^n] A(z)^k$.

Now let $S_N = \sum_{k=0}^{N} A(z)^k$. Then $(1 - A(z)) S_N = 1 - A(z)^{N+1}$, a telescoping sum. The series $A(z)^{N+1}$ has order at least $N + 1$, so $[z^n] (1 - A) S_N = [n = 0]$ for $n \le N$. For $N \ge n$ the coefficient $[z^n] S_N$ is the number of lists of weight $n$. So the series $S = \sum_n (\text{number of lists of weight } n) z^n$ satisfies $[z^n] (1 - A) S = [n = 0]$ for every $n$, that is $(1 - A) S = 1$, and $S = 1/(1 - A)$. $\square$

Counting by parts, Theorem P3.1.46, reuses the same argument with a second variable.

*Proof.* The first claim is the product rule applied $k$ times. For the second, replace $A$ by $uA$ in the theorem on sequences: the weight of the element $x$ becomes the monomial $u z^{w(x)}$, and the product rule is valid for series in $z$ whose coefficients are polynomials in $u$. The sum over $k$ of $u^k A(z)^k$ is the geometric series, and its coefficient of $u^k$ is $A(z)^k$. $\square$

### Examples

In each of the classical problems below, the first step is to find the weighted set of one building block; the theorems then assemble the answer.

**Example P3.1.49 (compositions with restricted parts).** Take parts that are odd, $A(z) = z/(1 - z^2)$. The generating function of the compositions is $1/(1 - z/(1 - z^2)) = (1 - z^2)/(1 - z - z^2)$. The coefficients for $n = 1, \dots, 8$ are $1, 1, 2, 3, 5, 8, 13, 21$, so the number of compositions of $n$ into odd parts is $F_n$; listing all compositions of $n$ for $n \le 8$ gives the same counts. Now take parts at least $2$: $A(z) = z^2/(1 - z)$, and $1/(1 - A) = (1 - z)/(1 - z - z^2)$, with $0, 1, 1, 2, 3, 5, 8, 13$ for $n = 1, \dots, 8$. The number of compositions of $n$ into parts at least $2$ is $F_{n-1}$.

**Example P3.1.50 (the change of money).** Take coins of $1$, $5$, $10$ and $25$ units. The generating function for one kind of coin of value $c$ is $1/(1 - z^c)$: the number of coins is $j$, the value is $cj$. A way to pay is a choice for each kind, so by the product rule the generating function of the ways to pay is $1/((1-z)(1-z^5)(1-z^{10})(1-z^{25}))$. The number of ways to pay $10$ units is $4$: ten ones, five ones and a five, two fives, one ten. Expanding the series by computer gives $242$ ways to pay $100$ units. With the coins $1, 2, 3$ the series $1/((1-z)(1-z^2)(1-z^3))$ starts $1, 1, 2, 3, 4, 5, 7, 8, 10, 12, 14, 16, 19$.

**Example P3.1.51 (dice).** The number of ways to throw the sum $10$ with three dice is $[z^{10}] (z + \cdots + z^6)^3 = [z^{7}] (1 + z + \cdots + z^5)^3$. Write $1 + \cdots + z^5 = (1 - z^6)/(1 - z)$. The cube is $(1 - z^6)^3 (1 - z)^{-3}$. The factor $(1 - z^6)^3 = 1 - 3z^6 + \cdots$ has no other term below $z^7$, so $1$ and $-3 z^6$ are all that matter, and $[z^7] = \binom{9}{2} - 3 \binom{3}{2} = 36 - 9 = 27$ since $(1-z)^{-3}$ has the coefficients $\binom{n+2}{2}$. The term $-3z^6$ removes the throws in which one die shows more than $6$, which the unrestricted count $\binom{9}{2}$ includes. Among the $216$ triples of dice, exactly $27$ have sum $10$, which confirms the value.

**Example P3.1.52 (strings without two consecutive ones).** Count the binary strings of length $n$ with no two consecutive $1$'s. Cut a string after each $0$. The pieces are $0$ and $10$, and a final $1$ may remain. So a string is a list of blocks from $\{0, 10\}$, with weights $1$ and $2$, followed by an optional $1$. The generating function is $(1 + z)/(1 - z - z^2) = 1 + 2z + 3z^2 + 5z^3 + 8z^4 + \cdots$. The count is $F_{n+2}$. The strings of length $3$ are $000, 001, 010, 100, 101$.

### Exercises

Exercises 1 and 2 are quick computations. Exercises 3 to 6 build the generating function for a new restriction on parts, coins or strings. Exercise 7 proves a count that Example P3.1.49 reads off from eight values, Exercise 8 derives Example P3.1.47 again from the series in two variables, and Exercise 9 carries the dice example to any number of dice.

1. [M12] Find the number of ways to throw the sum $12$ with three dice.
2. [M15] Find the number of compositions of $6$ into exactly $3$ parts, and list four of them.
3. [M20] Find the numbers of compositions of $n$ into parts $2$ and $3$, for $n \le 11$.
4. [M22] Find the number of ways to pay $50$ units with coins of $1$, $2$, $5$ and $10$.
5. [M20] Show that the number of binary strings of length $n$ with no three consecutive $1$'s has the generating function $(1 + z + z^2)/(1 - z - z^2 - z^3)$, and compute the first nine values.
6. [M20] Find the numbers of ways to pay $n$ units with coins $1$, $2$ and $3$ for $n \le 12$, and compare them with the nearest integer to $(n+3)^2/12$.
7. [M25] Prove that the number of compositions of $n$ into parts that are all at least $2$ is $F_{n-1}$, by the generating function. List the five compositions of $6$ to check the claim.
8. [M28] Prove the formula $\binom{n-1}{k-1}$ for the number of compositions of $n$ into $k$ parts by the two-variable generating function.
9. [M30] Prove that the number of ways to throw the sum $n$ with $m$ dice is $\sum_{j \ge 0} (-1)^j \binom{m}{j} \binom{n - 6j - 1}{m - 1}$, where terms with $n - 6j - 1 < m - 1$ are $0$. Check it for $m = 3$ and $n = 10$.

### Lean

The generating function of a finite family is, in Lean, a product of power series or of polynomials. Mathlib has types for compositions and for partitions of a number. The project does not state the sum and product rules for weighted sets.

### Notes and history

The change of money is the standard example of the method, and the count of $242$ ways to pay $100$ with the four coins above is a classical value. The rule for sequences is the simplest case of the symbolic method of Chapter 5, where a table gives a closed series for each construction. Strings without a given pattern are the first example of the transfer matrix and of the automata of P6; their generating functions are rational, a class that Chapter 3 treats.

TAOCP uses compositions and the Fibonacci numbers in Section 1.2.8, and the count of the ways to throw dice appears in the exercises of Section 1.2.9. The formula with $(1 - z^6)^m$ is a case of the principle of inclusion and exclusion, which P2 Chapter 7 gives as a sum with alternating signs.
