---
title: Stirling numbers of the second kind
sources: [GKP94, Knu97]
reads_with: [GKP94:6.1]
requires: [P1, P2.3, P2.6, P2.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Stirling numbers of the second kind

### Statement

Chapter 3 summed falling powers with ease and ordinary powers with difficulty, so it pays to pass from one to the other. Since the falling powers $x^{\underline{0}}, x^{\underline{1}}, \dots, x^{\underline{n}}$ are a basis for the polynomials of degree at most $n$, the power $x^n$ is a combination of them. The coefficients are integers, and they have a combinatorial meaning: they count the ways to split a set into blocks. The definition takes the count as the starting point.

**Definition P2.8.1 (set partition).** Let $S$ be a finite set. A *partition* of $S$ is a set of nonempty subsets of $S$, called *blocks*, such that each element of $S$ is in exactly one block. For integers $n \ge 0$ and $k$, the *Stirling number of the second kind* ${n \brace k}$ is the number of partitions of $\{1, 2, \dots, n\}$ into exactly $k$ blocks.

A small case shows what the definition counts. The partitions of $\{1, 2, 3, 4\}$ into two blocks are $\{1\}\{2,3,4\}$, $\{2\}\{1,3,4\}$, $\{3\}\{1,2,4\}$, $\{4\}\{1,2,3\}$, $\{1,2\}\{3,4\}$, $\{1,3\}\{2,4\}$ and $\{1,4\}\{2,3\}$. So ${4 \brace 2} = 7$: three of the seven have two blocks of two elements, and four have a single element standing alone. A partition of $\{1,2,3,4\}$ into three blocks has exactly one block of two elements, and there are $\binom42 = 6$ choices for it, so ${4 \brace 3} = 6$.

The edge cases fix the boundary of the table. The empty set has exactly one partition, the empty set of blocks, so ${0 \brace 0} = 1$. For $n \ge 1$ there is no partition into $0$ blocks, so ${n \brace 0} = 0$. There is no partition into $k > n$ blocks, because each block has an element, and there is none into $k < 0$ blocks. The rows for $n\le6$ are
$$\begin{array}{c|ccccccc} n & k=0 & 1 & 2 & 3 & 4 & 5 & 6 \\ \hline 0 & 1 \\ 1 & 0 & 1 \\ 2 & 0 & 1 & 1 \\ 3 & 0 & 1 & 3 & 1 \\ 4 & 0 & 1 & 7 & 6 & 1 \\ 5 & 0 & 1 & 15 & 25 & 10 & 1 \\ 6 & 0 & 1 & 31 & 90 & 65 & 15 & 1 \end{array}$$

To fill in the table without listing partitions, ask what happens to the last element.

**Theorem P2.8.4 (recurrence of the second kind).** For every integer $n \ge 0$ and every integer $k$,
$${n+1 \brace k} = k{n \brace k} + {n \brace k-1}.$$

Lean: Mathlib `Nat.stirlingSecond_succ_succ`, and `TAOCP.stirling2_succ_succ` of TAOCP/Notation (tamnd/taocp-lean main), where `Nat.stirlingSecond` is defined by this recurrence (proved in Mathlib).

*Proof.* The idea is to follow the element $n+1$, which either stands alone or joins company. Split the partitions of $\{1, \dots, n+1\}$ into $k$ blocks into two classes. In the first class the block of $n + 1$ is $\{n+1\}$. Delete that block; the result is a partition of $\{1, \dots, n\}$ into $k - 1$ blocks, and each such partition arises once. So the first class has ${n \brace k-1}$ members. In the second class the block of $n + 1$ has other elements. Delete $n + 1$ from its block; the result is a partition of $\{1, \dots, n\}$ into $k$ blocks. Each such partition arises exactly $k$ times, once for each block to which $n + 1$ can be added. So the second class has $k{n \brace k}$ members, and the two classes give the recurrence. For $k \le 0$ both sides are zero. $\square$

The recurrence computes the numbers; the change of basis says what they are for, and a count of functions proves it.

**Theorem P2.8.5 (powers in falling powers).** For every real $x$ and every integer $n \ge 0$,
$$x^n = \sum_k {n \brace k} x^{\underline{k}}.$$

Lean: Mathlib `Nat.pow_eq_sum_stirlingSecond_mul_descFactorial`, for a natural number $x$ with `Nat.descFactorial` as the falling power (proved in Mathlib).

*Proof.* The idea is to count functions in two ways, once directly and once by the partition of the domain that each function induces. First let $x$ be a positive integer, and count the functions $f$ from $\{1, \dots, n\}$ to $\{1, \dots, x\}$ in two ways. There are $x^n$ of them, since each of the $n$ elements has $x$ choices for its value. On the other hand, each $f$ defines a partition of $\{1, \dots, n\}$: two elements are in the same block when $f$ has the same value at them. If this partition has $k$ blocks, then $f$ gives distinct values to the $k$ blocks. Conversely, a partition into $k$ blocks and an assignment of distinct values to its blocks define one function. With the blocks in the order of their smallest elements, there are $x(x-1)\cdots(x-k+1) = x^{\underline{k}}$ assignments. So the number of functions is $\sum_k {n \brace k}x^{\underline{k}}$. Both sides of the identity are polynomials in $x$, and they agree at every positive integer, so they are the same polynomial (Section 6.4). $\square$

The numbers also have a closed form, an alternating sum, which comes from counting the functions that use every value of the target.

**Theorem P2.8.6 (explicit formula for the second kind).** For all integers $n \ge 0$ and $m \ge 0$, the number of functions from an $n$-element set onto an $m$-element set is $m!{n \brace m}$, and
$$m!{n \brace m} = \sum_k \binom{m}{k}(-1)^{m-k}k^n.$$

Lean: not in Mathlib.

*Proof.* There are two steps: count the onto functions by partitions, then count all functions by their image and invert. A function onto $\{1, \dots, m\}$ defines a partition of $\{1, \dots, n\}$ into $m$ blocks, as in the previous proof, and it gives distinct values to the blocks. Since every value is used, the $m$ blocks get the $m$ values in one of $m!$ orders. So there are $m!{n \brace m}$ such functions. Call this number $g(m)$. Each function from $\{1, \dots, n\}$ to $\{1, \dots, m\}$ maps onto its image, a subset $T$ of $\{1, \dots, m\}$, and for a fixed $T$ with $k$ elements there are $g(k)$ such functions. So
$$m^n = \sum_k \binom{m}{k} g(k) \quad \text{for every } m \ge 0.$$
Binomial inversion (Section 7.2) gives $g(m) = \sum_k \binom{m}{k}(-1)^{m-k}k^n$. $\square$

The formula can also be read from the difference formula of Section 7.2, since the right side is $\Delta^m x^n$ at $x = 0$. The proof above is inclusion and exclusion in the form of binomial inversion.

Some columns of the table have simple closed forms.

**Theorem P2.8.7 (special values of the second kind).** For every integer $n \ge 1$,
$${n \brace 1} = 1, \qquad {n \brace 2} = 2^{n-1} - 1, \qquad {n \brace n-1} = \binom{n}{2}, \qquad {n \brace n} = 1,$$
and ${n \brace 0} = 0$, while ${0 \brace 0} = 1$.

Lean: Mathlib `Nat.stirlingSecond_one_right`, `Nat.stirlingSecond_succ_self_left`, `Nat.stirlingSecond_self` and `Nat.stirlingSecond_succ_zero` (proved in Mathlib); the value for $k = 2$ is not in Mathlib.

*Proof.* Each value is a direct count. The only partition into one block is $\{S\}$, and the only partition into $n$ blocks is the partition into single elements. A partition into $n - 1$ blocks has exactly one block with two elements and $n - 2$ blocks with one element, so it is fixed by the choice of the block of two elements, and there are $\binom{n}{2}$ choices. For two blocks, the explicit formula with $m = 2$ gives $2{n \brace 2} = 2^n - 2$. A direct count gives the same: the block that contains $1$ is $\{1\}$ together with a subset of $\{2, \dots, n\}$ that is not the whole set, and there are $2^{n-1} - 1$ such subsets. The values for $k = 0$ are in the example after the definition. $\square$

### Proof

Every proof above is a count. The recurrence follows the last element. The change of basis counts functions by the partition that they define, and the polynomial argument carries the result from the positive integers to all real $x$. The explicit formula counts the same functions by their image, which gives a binomial transform, and binomial inversion from Chapter 7 undoes it.

### Examples

**Example P2.8.8.** For $n = 3$ the theorem on powers says $x^3 = x^{\underline{3}} + 3x^{\underline{2}} + x^{\underline{1}}$. At $x = 4$ this reads $64 = 24 + 36 + 4$. At $x = -1$ it reads $-1 = -6 + 6 - 1$, so the identity holds off the positive integers too.

**Example P2.8.9.** The explicit formula agrees with the table. With $n = 4$ and $m = 2$ it gives $2{4 \brace 2} = -\binom21 \cdot 1 + \binom22 \cdot 16 = 14$, so ${4 \brace 2} = 7$, the value found by listing. With $n = 5$ and $m = 3$ it gives $6{5 \brace 3} = 3^5 - 3 \cdot 2^5 + 3 = 150$, so ${5 \brace 3} = 25$.

**Example P2.8.10.** The change of basis is the tool for summing powers: it turns a sum of powers into a sum of falling powers, which Chapter 3 can sum: $\sum_{0 \le x < N} x^{\underline{k}} = N^{\underline{k+1}}/(k+1)$. For $n = 3$,
$$\sum_{0 \le x < N} x^3 = \frac{N^{\underline{4}}}{4} + N^{\underline{3}} + \frac{N^{\underline{2}}}{2}.$$
For $N = 4$ the right side is $6 + 24 + 6 = 36 = 0 + 1 + 8 + 27$, as the direct sum requires.

**Example P2.8.11.** The recurrence computes the table row by row, and one step of it is easy by hand. From the row $n = 4$, which is $0, 1, 7, 6, 1$, it gives ${5 \brace 3} = 3 \cdot 6 + 7 = 25$ and ${5 \brace 4} = 4 \cdot 1 + 6 = 10$.

### Exercises

1. [10] Compute the row $n = 7$ of the numbers ${n \brace k}$ with the recurrence.
2. [M15] Prove that ${n \brace 3} = \frac16(3^n - 3 \cdot 2^n + 3)$ for every $n \ge 1$.
3. [M15] Five people enter three rooms, and no room stays empty. In how many ways can this happen, if the people and the rooms are distinguishable?
4. [M20] The *Bell number* $\varpi_n$ is the number of all partitions of $\{1, \dots, n\}$, so $\varpi_n = \sum_k {n \brace k}$. Prove that $\varpi_{n+1} = \sum_k \binom{n}{k}\varpi_k$ for $n \ge 0$, and compute $\varpi_0, \dots, \varpi_6$.
5. [M20] Use the change of basis and the sums of falling powers to write $\sum_{0 \le x < N} x^4$ in falling powers of $N$. Check the result for $N = 3$.
6. [M20] Prove that ${n \brace n-3} = \binom{n}{4} + 10\binom{n}{5} + 15\binom{n}{6}$ for $n \ge 3$ by a count of the sizes of the blocks.
7. [M15] Prove that $\sum_k {n \brace k}(-1)^k k! = (-1)^n$ for every $n \ge 0$.

### Lean

Mathlib defines these numbers by the recurrence and proves the change of basis for natural numbers $x$, with the falling power as a product; the real case follows by the polynomial argument. What is missing is the link to the definition used here: no formal statement says that the number counts partitions of an $n$-element set into $k$ blocks. The explicit formula and the value for two blocks are also absent. The Bell numbers of Exercise 4 are in Mathlib with their recurrence.

### Notes and history

James Stirling introduced both kinds of numbers in his *Methodus differentialis* (1730), as the coefficients that change powers into falling powers and back; the link with partitions came later. The notation ${n \brace k}$ with braces is due to Jovan Karamata (1935), and Knuth made it standard in TAOCP and in GKP94. The Bell numbers carry the name of Eric Temple Bell, who wrote about them in the 1930s, although they are much older.

In TAOCP the change of basis is eq. 1.2.6(45), the recurrence is part of eq. 1.2.6(46), the special values are parts of eqs. 1.2.6(48) to 1.2.6(50) and the explicit formula is eq. 1.2.6(53). The theorem on powers is why Chapter 3 can sum any polynomial: change it to falling powers, then sum each one. Section 1.2.9 gives the generating function $\sum_n {n \brace k} z^n = z^k/((1-z)(1-2z)\cdots(1-kz))$, which P3 proves.
