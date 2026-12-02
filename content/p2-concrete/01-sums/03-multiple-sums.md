---
title: Multiple sums
sources: [GKP94, Knu97]
reads_with: [GKP94:2.4]
requires: [P1, P2.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Multiple sums

### Statement

Sums over a single index soon run out. A table of values, the pairs of divisors of a number, the terms of a product of two polynomials: each of these is a sum over pairs or longer lists of integers. The plan is to reduce such a sum to sums over one index at a time, and then to ask the question that makes double sums useful, which is when the order of the two sums can be exchanged and what the new limits become. The bracket gives a short, uniform answer. The section ends with sums over the solutions of an equation $j_1 + \cdots + j_m = n$, which TAOCP uses for partitions.

A multiple sum is first of all a sum over a relation, as in Section 1.1, with the index running over a set of pairs or lists.

**Definition P2.1.46 (multiple sum).** Let $R(i, j)$ be a relation on pairs of integers that is true for finitely many pairs, and let $a_{ij}$ be numbers. The *double sum* $\sum_{R(i,j)} a_{ij}$ is the sum of $a_{ij}$ over the finite set of pairs where $R$ is true, as in the definition of the sum over a relation of Section 1.1. In the same way a relation on lists $(j_1, \dots, j_m)$ gives a multiple sum. The bracket form is $\sum_{i,j} a_{ij} [R(i,j)]$.

Lean: Mathlib `Finset.sum` over a Finset of pairs, such as `Finset.product s t` or `(s ×ˢ t).filter R` (proved in Mathlib to split by `Finset.sum_product` and `Finset.sum_filter`).

**Example P2.1.47.** The sum $\sum_{1 \le i < j \le 3} i j$ runs over the pairs $(1,2)$, $(1,3)$ and $(2,3)$, so its value is $2 + 3 + 6 = 11$. The sum $\sum_{1 \le i, j \le n} 1$ counts the pairs in a square and is $n^2$.

**Example P2.1.48.** A relation with an equation inside it picks out a diagonal. The sum $\sum_{i + j = 4,\ i, j \ge 0} a_i b_j$ runs over the five pairs $(0,4), (1,3), (2,2), (3,1), (4,0)$ and equals $a_0 b_4 + a_1 b_3 + a_2 b_2 + a_3 b_1 + a_4 b_0$. This is the coefficient of $x^4$ in the product of the polynomials $\sum_i a_i x^i$ and $\sum_j b_j x^j$.

A double sum is meant to be computed one index at a time. The next proposition says that this is legitimate, in either order, once the bracket carries the relation.

**Proposition P2.1.49 (iterated sums).** If $R(i, j)$ is true for finitely many pairs, then
$$\sum_{R(i,j)} a_{ij} = \sum_{i} \sum_{j} a_{ij} [R(i,j)] = \sum_{j} \sum_{i} a_{ij} [R(i,j)].$$
Each outer sum has finite support, and each inner sum is finite.

Lean: Mathlib `Finset.sum_sigma'`, `Finset.sum_product` and `Finset.sum_comm` (proved in Mathlib).

*Proof.* The idea is to group the pairs by their first coordinate, and then by their second. Let $P$ be the finite set of pairs where $R$ is true, and let $I$ be the finite set of first coordinates of pairs in $P$. For $i \in I$ let $P_i$ be the set of pairs in $P$ with first coordinate $i$. The sets $P_i$ are disjoint and their union is $P$. The proposition on disjoint relations of Section 1.1, with an induction on the size of $I$, gives $\sum_{P} a_{ij} = \sum_{i \in I} \sum_{(i,j) \in P_i} a_{ij}$. The inner sum is $\sum_j a_{ij} [R(i,j)]$, and for $i \notin I$ this sum is $0$. This proves the first equation. The same argument with the second coordinate proves the second one. $\square$

The proposition exchanges two sums over a fixed set of pairs, but in practice the limits of the inner sum depend on the outer index, as in $\sum_{i=1}^{n} \sum_{j=1}^{i}$, and the question is what the limits become after the exchange. The next theorem answers it for all such cases at once: if the condition on the pair can be described in two ways, once starting from $i$ and once starting from $j$, the sums can be swapped.

**Theorem P2.1.50 (general change of the order).** Let $R(i)$, $S(i, j)$, $S'(j)$ and $R'(i, j)$ be relations such that
$$[R(i)]\,[S(i,j)] = [S'(j)]\,[R'(i,j)]$$
for all integers $i$ and $j$, and suppose that this bracket is $1$ for finitely many pairs. Then
$$\sum_{R(i)} \sum_{S(i,j)} a_{ij} = \sum_{S'(j)} \sum_{R'(i,j)} a_{ij}.$$
The relations $S'(j)$: "there is an $i$ with $R(i)$ and $S(i,j)$", and $R'(i,j)$: "$R(i)$ and $S(i,j)$", always satisfy the condition.

Lean: Mathlib `Finset.sum_comm'` (proved in Mathlib), whose hypothesis is the condition of the theorem in the form of an equivalence of memberships.

*Proof.* The bracket turns both sides into the same sum over a square. By the proposition on sums with the bracket of Section 1.2, the left side is $\sum_i [R(i)] \sum_j a_{ij} [S(i,j)]$. The distributive law moves $[R(i)]$ inside, so the left side is $\sum_i \sum_j a_{ij} [R(i)][S(i,j)]$. The hypothesis changes the bracket product into $[S'(j)][R'(i,j)]$. The proposition on iterated sums exchanges the two sums, and the same two steps in reverse give $\sum_{S'(j)} \sum_{R'(i,j)} a_{ij}$. For the last claim, if $R(i)$ and $S(i,j)$ are both true, then $S'(j)$ and $R'(i,j)$ are both true, and both sides of the condition are $1$. If one of $R(i)$, $S(i,j)$ is false, then $R'(i,j)$ is false and both sides are $0$. $\square$

**Corollary P2.1.51 (sums along diagonals).** For $n \ge 0$,
$$\sum_{i=0}^{n} \sum_{j=0}^{n-i} a_{ij} = \sum_{s=0}^{n} \sum_{i=0}^{s} a_{i,\, s-i}.$$

Lean: Mathlib `Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk` gives the inner sum over the diagonal $i + j = s$ (proved in Mathlib).

*Proof.* A change of variable to $s = i + j$ reduces the claim to the general change of the order. The left side is the sum of $a_{ij}$ over the pairs with $i, j \ge 0$ and $i + j \le n$. The map $(i, j) \mapsto (i, s)$ with $s = i + j$ is a bijection from this set onto the set of pairs $(i, s)$ with $0 \le i \le s \le n$; its inverse is $(i, s) \mapsto (i, s - i)$. The theorem on the change of variable of Section 1.2, applied to pairs, turns the sum into $\sum_{0 \le i \le s \le n} a_{i,\, s-i}$. The general change of the order, with $R(i)$: $0 \le i \le n$, $S(i, s)$: $i \le s \le n$, $S'(s)$: $0 \le s \le n$ and $R'(i, s)$: $0 \le i \le s$, gives the right side. The condition holds, since both bracket products are $[0 \le i \le s \le n]$. $\square$

**Definition P2.1.52 (symmetric family).** A family $a_{ij}$, for $1 \le i, j \le n$, is *symmetric* if $a_{ij} = a_{ji}$ for all $i$ and $j$.

Lean: Mathlib `Matrix.IsSymm` for a matrix with $A^{\mathsf T} = A$.

**Example P2.1.53.** The family $a_{ij} = 1$ is symmetric, and so are $a_{ij} = \min(i, j)$ and $a_{ij} = |i - j|$. The family $a_{ij} = i$ is not symmetric when $n \ge 2$, since $a_{12} = 1$ and $a_{21} = 2$.

**Example P2.1.54.** For numbers $x_1, \dots, x_n$, the family $a_{ij} = x_i x_j$ is symmetric, and its sum over the square is $\sum_{i,j} x_i x_j = \bigl(\sum_i x_i\bigr)^2$, by the distributive law of Section 1.2. The theorem on the square of a sum below uses this family.

**Proposition P2.1.55 (symmetric sums).** For a symmetric family $a_{ij}$, $1 \le i, j \le n$,
$$\sum_{1 \le i < j \le n} a_{ij} = \frac12 \Bigl(\sum_{i=1}^{n} \sum_{j=1}^{n} a_{ij} - \sum_{i=1}^{n} a_{ii}\Bigr), \qquad \sum_{1 \le i \le j \le n} a_{ij} = \frac12 \Bigl(\sum_{i=1}^{n} \sum_{j=1}^{n} a_{ij} + \sum_{i=1}^{n} a_{ii}\Bigr).$$

Lean: not in Mathlib in this form; Mathlib has `Finset.sum_product` and `Finset.sum_comm` for the steps, and `Finset.offDiag` and `Finset.diag` for the parts of the square.

*Proof.* Cut the square into the part above the diagonal, the diagonal and the part below, and let the symmetry show that the two off-diagonal parts are equal. Let $U = \sum_{1 \le i < j \le n} a_{ij}$, $L = \sum_{1 \le j < i \le n} a_{ij}$ and $D = \sum_{i=1}^{n} a_{ii}$. Each pair in the square has exactly one of $i < j$, $i = j$ and $i > j$, so the sum over the square is $U + D + L$, by the proposition on disjoint relations. The map $(i, j) \mapsto (j, i)$ is a bijection from the pairs with $i < j$ onto the pairs with $i > j$. By the change of variable and the symmetry, $L = \sum_{1 \le i < j \le n} a_{ji} = U$. So the square is $2U + D$, which gives the first formula. The second sum is $U + D = \frac12 (2U + D) + \frac12 D$, which gives the second formula. $\square$

Applied to the symmetric family $a_i a_j$, the proposition gives a formula for the sum of all products of two different terms, which turns up in the study of symmetric functions and in many variance computations.

**Theorem P2.1.56 (square of a sum).** For numbers $a_0, \dots, a_n$,
$$\sum_{0 \le j \le i \le n} a_i a_j = \frac12 \biggl(\Bigl(\sum_{i=0}^{n} a_i\Bigr)^2 + \sum_{i=0}^{n} a_i^2\biggr), \qquad \sum_{0 \le j < i \le n} a_i a_j = \frac12 \biggl(\Bigl(\sum_{i=0}^{n} a_i\Bigr)^2 - \sum_{i=0}^{n} a_i^2\biggr).$$

Lean: Mathlib `Finset.sum_mul_sum` gives the square as a sum over the square of indices (proved in Mathlib); the two formulas are not stated in this form.

*Proof.* Apply the proposition on symmetric sums to $a_i a_j$. This family is symmetric, its sum over the square $0 \le i, j \le n$ is $\bigl(\sum_i a_i\bigr)^2$, and its diagonal sum is $\sum_i a_i^2$. The proposition, with the indices $0$ to $n$ in place of $1$ to $n$, gives both formulas; the sums over $j \le i$ and $j < i$ are the sums over $i \le j$ and $i < j$ with the names of the indices exchanged. $\square$

**Definition P2.1.57 (sums over the solutions of an equation).** Let $m \ge 1$ and $n \ge 0$. The sum $\sum_{j_1 + \cdots + j_m = n} a_{j_1 \dots j_m}$, with the condition $j_1, \dots, j_m \ge 0$ understood, runs over all lists of $m$ nonnegative integers with sum $n$. With the extra condition $j_1 \ge j_2 \ge \cdots \ge j_m \ge 0$ it runs over the *partitions* of $n$ into at most $m$ parts. A partition of $n$ is a list $j_1 \ge \cdots \ge j_n \ge 0$ with sum $n$; its parts are its nonzero entries.

Lean: Mathlib `Finset.Nat.antidiagonalTuple m n` is the Finset of lists of $m$ natural numbers with sum $n$, and `Nat.Partition n` is the type of partitions of $n$ (proved in Mathlib to be finite, with `Fintype`).

**Example P2.1.58.** For $m = 2$ the sum $\sum_{j_1 + j_2 = n} a_{j_1} b_{j_2}$ is $\sum_{k=0}^{n} a_k b_{n-k}$, the coefficient of $x^n$ in a product of two polynomials. For $m = 3$ and $n = 2$ the lists are $(2,0,0)$, $(0,2,0)$, $(0,0,2)$, $(1,1,0)$, $(1,0,1)$ and $(0,1,1)$, six in all.

**Example P2.1.59.** The ordering condition removes the repeated lists that differ only in the order of their entries. The partitions of $4$ in the form $j_1 \ge j_2 \ge j_3 \ge j_4 \ge 0$ are $(4,0,0,0)$, $(3,1,0,0)$, $(2,2,0,0)$, $(2,1,1,0)$ and $(1,1,1,1)$, so $\sum_{j_1 + \cdots + j_4 = 4,\ j_1 \ge \cdots \ge j_4 \ge 0} 1 = 5$, the number of partitions of $4$.

Without the ordering condition the number of lists has a simple form, and the six lists of Example P2.1.58 are a first instance.

**Proposition P2.1.60 (number of solutions).** For $m \ge 1$ and $n \ge 0$ the number of lists $(j_1, \dots, j_m)$ of nonnegative integers with $j_1 + \cdots + j_m = n$ is $\binom{n + m - 1}{m - 1}$.

Lean: Mathlib has no lemma for the size of `Finset.Nat.antidiagonalTuple m n`; it has `Sym.card_sym_eq_choose` (proved in Mathlib), the count of multisets of size $n$ from $m$ elements, which is the same count in another form: $j_t$ is the number of copies of element $t$.

*Proof.* The proof encodes a list as a row of stars and bars, so that counting lists becomes choosing places for the bars. Write a list as a row of $n + m - 1$ symbols: $j_1$ stars, a bar, $j_2$ stars, a bar, and so on, with $m - 1$ bars in all. The row has $n$ stars and $m - 1$ bars. Each row of $n$ stars and $m - 1$ bars comes from exactly one list: $j_1$ is the number of stars before the first bar, $j_t$ is the number between bar $t - 1$ and bar $t$, and $j_m$ is the number after the last bar. So the lists correspond one to one to the choices of the $m - 1$ places of the bars among $n + m - 1$ places, and there are $\binom{n + m - 1}{m - 1}$ such choices. $\square$

A partition can be described in two ways, by listing its parts in decreasing order or by saying how many times each size occurs. A sum over partitions is often easier to evaluate in the second description, and the next proposition is the dictionary between the two.

**Proposition P2.1.61 (two forms of a partition).** Let $n \ge 1$. For a partition $j_1 \ge \cdots \ge j_n \ge 0$ of $n$ and $1 \le r \le n$, let $k_r$ be the number of indices $t$ with $j_t = r$. The map $(j_1, \dots, j_n) \mapsto (k_1, \dots, k_n)$ is a bijection from the partitions of $n$ onto the lists of nonnegative integers with $k_1 + 2k_2 + \cdots + n k_n = n$. So for every function $g$,
$$\sum_{\substack{j_1 + \cdots + j_n = n \\ j_1 \ge \cdots \ge j_n \ge 0}} g(k_1, \dots, k_n) = \sum_{k_1 + 2 k_2 + \cdots + n k_n = n} g(k_1, \dots, k_n).$$

Lean: Mathlib `Nat.Partition` stores a partition as a multiset of parts, and `Multiset.count r` gives $k_r$; the bijection is not stated in this form.

*Proof.* The two descriptions determine each other, so the proof shows that the map lands in the right set and then builds its inverse. The map lands in the right set because every entry $j_t$ lies between $0$ and $n$ and the entries with $j_t = 0$ add nothing; grouping the indices $t$ by the value $r = j_t$ gives $n = \sum_{t} j_t = \sum_{r=1}^{n} r\, k_r$. For the inverse, given $(k_1, \dots, k_n)$ with $\sum r k_r = n$, form the list that has $k_n$ entries equal to $n$, then $k_{n-1}$ entries equal to $n - 1$, and so on down to $k_1$ entries equal to $1$, and then zeros. The number of nonzero entries is $\sum_r k_r \le \sum_r r k_r = n$, so zeros fill the list to length $n$. This list is nonincreasing and has sum $n$, and its value counts are $k_1, \dots, k_n$. A nonincreasing list is fixed by its value counts, so the two maps are inverse to each other. The equation of sums is the theorem on the change of variable for this bijection. $\square$

### Proof

A multiple sum over a finite set of pairs is an iterated sum, and a relation becomes a bracket. With these the general change of the order takes three lines; what is hard in an application is to find $S'$ and $R'$. The method is always the same: write the condition "$R(i)$ and $S(i, j)$" as a chain of inequalities and solve it for $i$ with $j$ fixed, so that $S'(j)$ is the condition for the solution set to be nonempty and $R'(i, j)$ is the solution set. The two forms of a partition are a change of variable between two descriptions of one object.

### Examples

**Example P2.1.62 (pairs below the diagonal).** The family $a_{ij} = 1$ is symmetric. The proposition on symmetric sums gives the number of pairs with $1 \le i \le j \le n$ as $\frac12 (n^2 + n) = n(n+1)/2$, and the number with $i < j$ as $\frac12 (n^2 - n) = n(n-1)/2$. No formula for $\sum k$ is used.

**Example P2.1.63 (products of pairs).** The theorem on the square of a sum gives $\sum_{1 \le i < j \le n} i j = \frac12 \bigl((\sum_{k=1}^{n} k)^2 - \sum_{k=1}^{n} k^2\bigr)$. Section 2.2 proves $\sum_{k=1}^{n} k = n(n+1)/2$ and $\sum_{k=1}^{n} k^2 = n(n+1)(2n+1)/6$. With these values the sum is
$$\frac12 \Bigl(\frac{n^2 (n+1)^2}{4} - \frac{n(n+1)(2n+1)}{6}\Bigr) = \frac{(n-1) n (n+1)(3n+2)}{24}.$$
For $n = 3$ this is $2 \cdot 3 \cdot 4 \cdot 11 / 24 = 11$, which agrees with the direct sum in the example after the definition of the multiple sum.

**Example P2.1.64 (divisors, counted twice).** Let $d(n)$ be the number of positive divisors of $n$. Then $\sum_{n=1}^{N} d(n) = \sum_{n=1}^{N} \sum_{e \mid n} 1$. Take $R(n)$: $1 \le n \le N$ and $S(n, e)$: $e \mid n$, with $e \ge 1$. The condition "$1 \le n \le N$ and $e \mid n$" means that $n$ is a multiple of $e$ in the range $1$ to $N$. Such an $n$ exists exactly when $1 \le e \le N$. So $S'(e)$ is $1 \le e \le N$ and $R'(n, e)$ is "$1 \le n \le N$ and $e \mid n$", and
$$\sum_{n=1}^{N} d(n) = \sum_{e=1}^{N} \sum_{1 \le n \le N,\ e \mid n} 1 = \sum_{e=1}^{N} \Bigl\lfloor \frac{N}{e} \Bigr\rfloor,$$
since the multiples of $e$ in the range are $e, 2e, \dots, \lfloor N/e \rfloor e$. Chapter 4 treats the floor function. For $N = 6$ both sides are $14$: on the left $1 + 2 + 2 + 3 + 2 + 4$, on the right $6 + 3 + 2 + 1 + 1 + 1$. The right side is much cheaper to compute, since it has $N$ terms and needs no factoring.

**Example P2.1.65 (a product of polynomials).** Let $p(x) = \sum_{i=0}^{N} a_i x^i$ and $q(x) = \sum_{j=0}^{N} b_j x^j$. By the distributive law, $p(x) q(x) = \sum_{i=0}^{N} \sum_{j=0}^{N} a_i b_j x^{i+j}$. For $s \le N$ the terms with $i + j = s$ all have $i, j \le N$, and the corollary on sums along diagonals collects them, so the coefficient of $x^s$ is $\sum_{i=0}^{s} a_i b_{s-i}$. With all $a_i = b_j = 1$ the coefficient is $s + 1$ for $0 \le s \le N$.

### Exercises

Exercises 1 to 4 and 9 are applications of the square of a sum, of symmetry and of the exchange of the order, and are the place to practise finding $S'$ and $R'$. Exercise 6 asks for that step in a range that depends on the outer index in a less obvious way, and Exercise 7 shows why the finiteness hypothesis of Theorem P2.1.50 cannot be dropped. Exercises 2 and 8 prove two inequalities of analysis by manipulating double sums. Exercises 5 and 10 are about partitions and use the two descriptions of Proposition P2.1.61, and Exercise 11 extends the theorem on the square of a sum to triples.

1. [M15] Compute $\sum_{1 \le i < j \le 4} i j$ from the theorem on the square of a sum, and check the value by a list of the six terms.
2. [M20] Let $a_1, \dots, a_n$ be positive. Prove that $\sum_{j=1}^{n} \sum_{k=1}^{n} a_j / a_k \ge n^2$.
3. [M22] Prove that $\sum_{i=1}^{n} \sum_{j=1}^{n} \min(i, j) = \sum_{m=1}^{n} m^2$.
4. [M20] Prove that $\sum_{1 \le i < j \le n} (j - i) = \sum_{d=1}^{n-1} d (n - d)$, and compute the value for $n = 5$.
5. [M22] List the partitions of $4$ in the form $(k_1, k_2, k_3, k_4)$ of the proposition on the two forms of a partition, and find the number of all lists $(j_1, j_2, j_3, j_4)$ of nonnegative integers with sum $4$.
6. [M25] Change the order of summation in $\sum_{i=0}^{n} \sum_{j=i}^{2i} a_{ij}$, so that the outer sum runs over $j$.
7. [M25] Let $a_{ij} = 1$ for $j = i$, $a_{ij} = -1$ for $j = i + 1$, and $a_{ij} = 0$ otherwise, for $i, j \ge 0$. Show that $\sum_{i \ge 0} \sum_{j \ge 0} a_{ij} = 0$ and $\sum_{j \ge 0} \sum_{i \ge 0} a_{ij} = 1$. Which hypothesis of the theorem on the interchange of the order fails?
8. [M25] Prove the identity of Lagrange, $\bigl(\sum_{i=1}^{n} a_i^2\bigr) \bigl(\sum_{i=1}^{n} b_i^2\bigr) - \bigl(\sum_{i=1}^{n} a_i b_i\bigr)^2 = \sum_{1 \le i < j \le n} (a_i b_j - a_j b_i)^2$ for real numbers, and deduce the inequality of Cauchy for sums.
9. [M20] Prove that $\sum_{n=1}^{N} \sigma(n) = \sum_{e=1}^{N} e \lfloor N/e \rfloor$, where $\sigma(n)$ is the sum of the positive divisors of $n$, and check it for $N = 6$.
10. [M28] Let $p(n)$ be the number of partitions of $n$, with $p(0) = 1$. Prove that the total number of parts equal to $1$, over all partitions of $n \ge 1$, is $\sum_{m=1}^{n} p(n - m)$. Check the claim for $n = 4$.
11. [M30] Let $S_r = \sum_{i=1}^{n} a_i^r$. Prove that $\sum_{1 \le i < j < k \le n} a_i a_j a_k = \frac16 (S_1^3 - 3 S_1 S_2 + 2 S_3)$.

### Lean

Mathlib treats a multiple sum as a sum over a finite set of pairs or tuples, with lemmas that split a sum over a product into an iterated sum, also when the inner range depends on the outer index. The general change of the order corresponds to a lemma whose hypothesis says that a pair lies in the first description of the domain exactly when it lies in the second, which is the bracket condition written for sets. Antidiagonals, lists with a given sum and partitions are defined there, and the square of a sum is available in expanded form; the two formulas of Theorem P2.1.56 are short consequences of it and of the symmetry argument. The inequality of Cauchy, which follows from the identity of Lagrange, is in Mathlib for ordered semirings and inner product spaces.

### Notes and history

TAOCP states the general change of the order as eq. 1.2.3(9), with the bracket condition of eq. 1.2.3(21), and its first example is the triangle of eq. 1.2.3(10). The square of a sum is eq. 1.2.3(13), and the sum over partitions is eq. 1.2.3(22). The second form of a partition, with the counts $k_r$, appears in TAOCP where a formula of Faà di Bruno type needs it, and the proposition on the two forms of a partition lets a reader pass between them.

The theory of partitions goes back to Euler, who counted them with generating functions; P3 continues that story. The count of the lists of nonnegative integers with a given sum by stars and bars is a standard argument of elementary combinatorics, and Chapter 6 gives the binomial coefficient that it uses. The identity of Lagrange of Exercise 8 dates from 1773.

The results of Chapter 1 and the equations of TAOCP Section 1.2.3 that they prove:

| TAOCP 1.2 | Result of P2 |
|---|---|
| 1.2.3 eq. 1 | Definition P2.1.1 |
| 1.2.3 eq. 2 | Definition P2.1.4 |
| 1.2.3 eq. 3 | Definition P2.1.22, with a pointer to P5 |
| 1.2.3 eqs. 4 to 8 | Theorems P2.1.30, P2.1.31, P2.1.32, P2.1.35 and P2.1.37 |
| 1.2.3 eq. 9 | Theorem P2.1.50 |
| 1.2.3 eq. 10 | Corollary P2.1.36 and Theorem P2.1.50 |
| 1.2.3 eqs. 11, 12 | Theorem P2.1.37 and Corollary P2.1.38 |
| 1.2.3 eq. 13 | Theorem P2.1.56 |
| 1.2.3 eq. 16 | Definition P2.1.8 |
| 1.2.3 eqs. 17, 18 | Proposition P2.1.34 |
| 1.2.3 eq. 19 | Definition P2.1.11 |
| 1.2.3 eq. 20 | Theorem P2.1.39 |
| 1.2.3 eq. 21 | Proposition P2.1.14 and Theorem P2.1.50 |
| 1.2.3 eq. 22 | Definition P2.1.57 and Proposition P2.1.61 |
