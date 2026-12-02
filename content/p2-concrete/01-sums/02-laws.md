---
title: The laws of sums
sources: [GKP94, Knu97]
reads_with: [GKP94:2.3]
requires: [P1, P2.1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The laws of sums

### Statement

A notation earns its keep by the rules it allows: a sum can be split, scaled, reindexed, reordered or collapsed, and each move turns a hard sum into an easy one. Every such rule is a fact about finite sums, and every proof below comes down to the laws of addition and multiplication for two terms, carried to many terms by induction. The relations $R$, $S$ are true for finitely many integers, or the families have finite support in the sense of Section 1.1, so all sums are finite.

**Theorem P2.1.30 (distributive law).** For a number $c$, $c \sum_{R(i)} a_i = \sum_{R(i)} c\, a_i$. For two families,
$$\Bigl(\sum_{R(i)} a_i\Bigr) \Bigl(\sum_{S(j)} b_j\Bigr) = \sum_{R(i)} \Bigl(\sum_{S(j)} a_i b_j\Bigr).$$

Lean: Mathlib `Finset.mul_sum`, `Finset.sum_mul` and `Finset.sum_mul_sum` (proved in Mathlib).

*Proof.* The law for two terms, $c(a + b) = ca + cb$, extends to any number of terms by induction on the number of terms; the product of two sums then follows by applying the first claim twice. Let $F$ be the finite set where $R$ is true, and use induction on its size $N$. For $N = 0$ both sides of the first claim are $0$, since $c \cdot 0 = 0$. For $N \ge 1$ take one element $x$ of $F$. By the proposition on disjoint relations in Section 1.1, $\sum_{F} a_i = \sum_{F \setminus \{x\}} a_i + a_x$. So $c \sum_F a_i = c \sum_{F \setminus \{x\}} a_i + c\, a_x$ by the distributive law for two terms, and the induction hypothesis turns the first term into $\sum_{F \setminus \{x\}} c\, a_i$. The sum of the two terms is $\sum_F c\, a_i$. For the second claim let $B = \sum_{S(j)} b_j$. The first claim, used twice, gives $\bigl(\sum_{R(i)} a_i\bigr) B = \sum_{R(i)} a_i B = \sum_{R(i)} \sum_{S(j)} a_i b_j$. $\square$

Next, a sum of sums: adding two families term by term and adding their totals give the same number.

**Theorem P2.1.31 (sum of two families).** $\sum_{R(i)} (b_i + c_i) = \sum_{R(i)} b_i + \sum_{R(i)} c_i$.

Lean: Mathlib `Finset.sum_add_distrib` (proved in Mathlib).

*Proof.* This is the commutative and associative law of addition, regrouped term by term, and induction on the number of terms carries it to any number. Use induction on the size $N$ of the set $F$ where $R$ is true. For $N = 0$ all three sums are $0$. For $N \ge 1$ take $x \in F$ and let $G = F \setminus \{x\}$. Then $\sum_F (b_i + c_i) = \sum_G (b_i + c_i) + (b_x + c_x)$. By the induction hypothesis this is $\sum_G b_i + \sum_G c_i + b_x + c_x$. The laws of addition for two terms reorder this as $\bigl(\sum_G b_i + b_x\bigr) + \bigl(\sum_G c_i + c_x\bigr) = \sum_F b_i + \sum_F c_i$. $\square$

**Theorem P2.1.32 (change of variable).** Let $p$ be a bijection from the set of integers $j$ with $S(j)$ true onto the set of integers $i$ with $R(i)$ true. Then
$$\sum_{R(i)} a_i = \sum_{S(j)} a_{p(j)}.$$

Lean: Mathlib `Finset.sum_nbij'` (with an explicit inverse), `Finset.sum_bij'` and `Finset.sum_equiv` (proved in Mathlib).

*Proof.* A bijection turns one list of the terms into another list of the same terms, and the sum does not depend on the list. Let $j_1, \dots, j_N$ list the set where $S$ is true, each element once. Since $p$ is a bijection, the list $p(j_1), \dots, p(j_N)$ contains every integer $i$ with $R(i)$ true exactly once. By the definition of the sum over a relation, $\sum_{R(i)} a_i = a_{p(j_1)} + \cdots + a_{p(j_N)}$, and the right side is $\sum_{S(j)} a_{p(j)}$ by the same definition. $\square$

**Corollary P2.1.33 (shift and reflection).** For each integer $c$, $\sum_{R(i)} a_i = \sum_{R(j + c)} a_{j + c} = \sum_{R(c - j)} a_{c - j}$. With limits, $\sum_{k=m}^{n} a_k = \sum_{k=m+c}^{n+c} a_{k-c}$ and $\sum_{k=m}^{n} a_k = \sum_{k=m}^{n} a_{m+n-k}$.

Lean: Mathlib `Finset.sum_Ico_add` and `Finset.sum_range_reflect` (proved in Mathlib).

*Proof.* The maps $j \mapsto j + c$ and $j \mapsto c - j$ are bijections of the integers, with inverses $i \mapsto i - c$ and $i \mapsto c - i$. Each maps the set where $R(j + c)$, or $R(c - j)$, is true onto the set where $R$ is true. The theorem on the change of variable gives the first two equations. For the forms with limits, take $R(i)$ to be $m \le i \le n$. The relation $m \le k - c \le n$ is $m + c \le k \le n + c$, and the shift by $-c$ gives the third equation. The relation $m \le m + n - k \le n$ is $m \le k \le n$, and the reflection with $c = m + n$ gives the fourth. $\square$

A sum over a relation can be written as a sum over all integers with the bracket, and that form lets a change of variable act on the whole line at once.

**Proposition P2.1.34 (sums with the bracket).** If the family $a_j$ has finite support on $R$, then
$$\sum_{R(j)} a_j = \sum_{j} a_j [R(j)].$$
If $p$ is a bijection of the integers onto the integers, then $\sum_{j} a_j [R(j)] = \sum_{j} a_{p(j)} [R(p(j))]$.

Lean: Mathlib `Finset.sum_filter` for the first equation, and `finsum_comp_equiv` for the second, a sum with finite support over a type such as `ℤ` (proved in Mathlib).

*Proof.* The bracket only adds zeros. The term $a_j [R(j)]$ is $a_j$ when $R(j)$ is true and $0$ otherwise. So the family $a_j [R(j)]$ has finite support on all integers, its nonzero terms are the nonzero terms $a_j$ with $R(j)$ true, and the two sums add the same nonzero numbers. For the second claim, apply the theorem on the change of variable to the family $b_j = a_j [R(j)]$, over the finite set $F$ where $b_j \ne 0$, with the bijection $p$ from $p^{-1}(F)$ onto $F$. Then $\sum_j b_j = \sum_j b_{p(j)}$, and $b_{p(j)} = a_{p(j)} [R(p(j))]$. $\square$

Now the rule that justifies most manipulations of double sums: the order of two sums may be exchanged.

**Theorem P2.1.35 (interchange of the order).** For numbers $a_{ij}$,
$$\sum_{R(i)} \sum_{S(j)} a_{ij} = \sum_{S(j)} \sum_{R(i)} a_{ij}.$$

Lean: Mathlib `Finset.sum_comm` (proved in Mathlib).

*Proof.* Peel one index off the inner range at a time; the sum of two families lets the peeled term be handled separately. Use induction on the size $N$ of the set $G$ where $S$ is true. For $N = 0$ each inner sum on the left is empty, so the left side is $\sum_{R(i)} 0 = 0$, and the right side is an empty sum. For $N \ge 1$ take $y \in G$ and let $G' = G \setminus \{y\}$. The left side is $\sum_{R(i)} \bigl(\sum_{j \in G'} a_{ij} + a_{iy}\bigr)$. The theorem on the sum of two families splits it as $\sum_{R(i)} \sum_{j \in G'} a_{ij} + \sum_{R(i)} a_{iy}$. By the induction hypothesis the first part is $\sum_{j \in G'} \sum_{R(i)} a_{ij}$, and adding the term for $j = y$ gives $\sum_{j \in G} \sum_{R(i)} a_{ij}$. $\square$

**Corollary P2.1.36 (interchange in a triangle).** For $n \ge 0$,
$$\sum_{i=1}^{n} \sum_{j=1}^{i} a_{ij} = \sum_{j=1}^{n} \sum_{i=j}^{n} a_{ij}.$$

Lean: Mathlib `Finset.sum_sigma'` together with `Finset.sum_comm'`, which allows the inner range to depend on the outer index (proved in Mathlib).

*Proof.* Extend the inner range to a full square and let a bracket cancel the extra terms. For $1 \le i \le n$ the inner sum on the left is $\sum_{j=1}^{n} a_{ij} [j \le i]$, since the bracket removes the terms with $j > i$. So the left side is $\sum_{i=1}^{n} \sum_{j=1}^{n} a_{ij} [j \le i]$, a sum over a square. The theorem on the interchange of the order turns it into $\sum_{j=1}^{n} \sum_{i=1}^{n} a_{ij} [j \le i]$. For $1 \le j \le n$ the inner sum is $\sum_{i=j}^{n} a_{ij}$. $\square$

Two ranges that overlap can be combined by counting the overlap twice and correcting for it. This is inclusion and exclusion for sums.

**Theorem P2.1.37 (change of the domain).** For two relations $R$ and $S$,
$$\sum_{R(j)} a_j + \sum_{S(j)} a_j = \sum_{R(j) \text{ or } S(j)} a_j + \sum_{R(j) \text{ and } S(j)} a_j.$$

Lean: Mathlib `Finset.sum_union_inter` (proved in Mathlib).

*Proof.* The identity is already true index by index, in the form of brackets. Rules 1 and 3 of the algebra of brackets of Section 1.1 give $[R(j)] + [S(j)] = [R(j) \text{ or } S(j)] + [R(j) \text{ and } S(j)]$ for each $j$. Multiply by $a_j$ and sum over all $j$. The theorem on the sum of two families splits each side into two sums, and the proposition on sums with the bracket turns each of the four sums into a sum over a relation. $\square$

**Corollary P2.1.38 (overlapping ranges).** For integers $1 \le m \le n$,
$$\sum_{j=1}^{m} a_j + \sum_{j=m}^{n} a_j = \sum_{j=1}^{n} a_j + a_m.$$

Lean: Mathlib `Finset.sum_range_add_sum_Ico` covers the case without overlap (proved in Mathlib); this form follows with one more use of `Finset.sum_range_succ`.

*Proof.* Take $R(j)$ to be $1 \le j \le m$ and $S(j)$ to be $m \le j \le n$. Since $m \le n$, the relation "$R(j)$ or $S(j)$" is $1 \le j \le n$, and the relation "$R(j)$ and $S(j)$" is $j = m$. The theorem on the change of the domain gives the claim. $\square$

**Theorem P2.1.39 (laws for products).** Let the relations be true for finitely many integers. Then
$$\prod_{R(j)} b_j c_j = \prod_{R(j)} b_j \prod_{R(j)} c_j, \qquad \prod_{R(i)} a_i = \prod_{S(j)} a_{p(j)}, \qquad \prod_{R(i)} \prod_{S(j)} a_{ij} = \prod_{S(j)} \prod_{R(i)} a_{ij},$$
where $p$ is a bijection as in the theorem on the change of variable, and
$$\prod_{R(j)} a_j \prod_{S(j)} a_j = \prod_{R(j) \text{ or } S(j)} a_j \prod_{R(j) \text{ and } S(j)} a_j.$$
For an integer $e \ge 0$, $\bigl(\prod_{R(j)} a_j\bigr)^e = \prod_{R(j)} a_j^e$.

Lean: Mathlib `Finset.prod_mul_distrib`, `Finset.prod_nbij'`, `Finset.prod_comm`, `Finset.prod_union_inter` and `Finset.prod_pow` (proved in Mathlib).

*Proof.* The earlier proofs use only the associative and commutative laws of addition, the empty sum $0$ and induction on the number of terms. Multiplication has the same laws, and the empty product is $1$. So the same proofs, with products in place of sums, give the first three equations. The proof of the change of the domain used brackets, so it needs a new form. Let $F$ and $G$ be the sets where $R$ and $S$ are true. The set $F$ is the disjoint union of $F \setminus G$ and $F \cap G$, and $F \cup G$ is the disjoint union of $F \setminus G$ and $G$. The proposition on disjoint relations of Section 1.1 gives $\prod_F a_j \prod_G a_j = \prod_{F \setminus G} a_j \prod_{F \cap G} a_j \prod_G a_j = \prod_{F \cup G} a_j \prod_{F \cap G} a_j$. The last claim is the first equation used $e - 1$ times, by induction on $e$; for $e = 0$ both sides are $1$. $\square$

The last law is the one that makes closed forms possible. If every term is a difference of consecutive values of a function, all the interior values cancel.

**Theorem P2.1.40 (telescoping sum).** Let $f$ be a function on the integers and let $m \le n$. Then
$$\sum_{k=m}^{n-1} \bigl(f(k+1) - f(k)\bigr) = f(n) - f(m).$$
If $f(k) \ne 0$ for $m \le k \le n$, then $\prod_{k=m}^{n-1} f(k+1)/f(k) = f(n)/f(m)$.

Lean: Mathlib `Finset.sum_range_sub` and `Finset.prod_range_div` (proved in Mathlib, for the range $0$ to $n - 1$).

*Proof.* Each step of the induction adds one new term and one new boundary value, and the old boundary value cancels. Use induction on $n$, starting at $n = m$. For $n = m$ the sum is empty and the right side is $f(m) - f(m) = 0$. For the step from $n$ to $n + 1$, the recursive definition of the sum with limits adds the term $f(n+1) - f(n)$ to the left side. The right side becomes $f(n) - f(m) + f(n+1) - f(n) = f(n+1) - f(m)$. The proof for products is the same, with $f(n)/f(m) \cdot f(n+1)/f(n) = f(n+1)/f(m)$. $\square$

### Proof

Each law holds for one or two terms by the axioms of a commutative ring, and induction on the number of terms carries it to all finite sums; the lemma on the order of the terms of Section 1.1 lets the induction remove any element, not only the last. The bracket is the second tool: it turns a sum over a relation into a sum over all integers, so that a rule about relations becomes a rule about the numbers $0$ and $1$. The telescoping sum is the discrete form of the fundamental theorem of calculus, and Chapter 3 builds the finite calculus on it.

### Examples

**Example P2.1.41 (a telescoping sum).** For $k \ge 1$, $\frac{1}{k(k+1)} = \frac{1}{k} - \frac{1}{k+1} = f(k+1) - f(k)$ with $f(k) = -1/k$. So
$$\sum_{k=1}^{n} \frac{1}{k(k+1)} = f(n+1) - f(1) = 1 - \frac{1}{n+1}.$$
For $n = 3$ this gives $\tfrac12 + \tfrac16 + \tfrac1{12} = \tfrac34$, which agrees, and the formula shows that the sum approaches $1$ as $n$ grows.

**Example P2.1.42 (factorials).** For $k \ge 0$, $(k+1)! - k! = k!\,(k + 1 - 1) = k \cdot k!$. So $\sum_{k=0}^{n} k \cdot k! = (n+1)! - 0! = (n+1)! - 1$. For $n = 3$ the sum is $0 + 1 + 4 + 18 = 23 = 4! - 1$.

**Example P2.1.43 (reflection).** Let $S = \sum_{k=0}^{n} (n - 2k)$. The reflection $k \mapsto n - k$ maps the range $0 \le k \le n$ onto itself, and it changes the term $n - 2k$ into $n - 2(n - k) = 2k - n$. So $S = \sum_{k=0}^{n} (2k - n) = -S$, and $S = 0$. No formula for $\sum k$ is needed, because the terms cancel in pairs.

**Example P2.1.44 (a product that telescopes).** For $n \ge 2$,
$$\prod_{k=2}^{n} \Bigl(1 - \frac{1}{k^2}\Bigr) = \prod_{k=2}^{n} \frac{k-1}{k} \prod_{k=2}^{n} \frac{k+1}{k} = \frac{1}{n} \cdot \frac{n+1}{2} = \frac{n+1}{2n}.$$
The first step is the law $\prod b_k c_k = \prod b_k \prod c_k$, and each product on the right telescopes, with $f(k) = 1/k$ and $f(k) = k + 1$ after a shift of the index. For $n = 3$ the product is $\tfrac34 \cdot \tfrac89 = \tfrac23 = \tfrac{4}{6}$.

**Example P2.1.45 (an interchange that helps).** The sum $\sum_{i=1}^{n} \sum_{j=i}^{n} 1/j$ has an inner sum with no closed form. The corollary on the interchange in a triangle, read from right to left, changes it into $\sum_{j=1}^{n} \sum_{i=1}^{j} 1/j$. The inner sum is now $j \cdot (1/j) = 1$, so the whole sum is $n$.

### Exercises

Exercises 1 to 3 and 11 are telescoping sums, in increasing difficulty: each asks for a function $f$ with a given difference, and Exercise 11 builds one from a cubic. Exercise 4 uses a reflection of the range, and Exercise 7 splits a sum into its even and odd terms. Exercise 5 is a product that telescopes after factoring, and its limit is a short step after that. Exercises 6 and 8 test the change of the domain and the change of variable, and Exercise 8 shows what a many-to-one map does to the change of variable. Exercise 9 uses the interchange in a triangle, and Exercise 10 proves that every sequence of terms has an antiderivative, which is the reason telescoping can be tried at all.

1. [M15] Prove that $\sum_{k=1}^{n} \frac{k}{(k+1)!} = 1 - \frac{1}{(n+1)!}$ for $n \ge 0$.
2. [M18] Find a closed form for $\sum_{k=1}^{n} \frac{k^2 + k - 1}{k(k+1)}$.
3. [M20] Prove that $\sum_{k=1}^{n} \frac{1}{k(k+1)(k+2)} = \frac14 - \frac{1}{2(n+1)(n+2)}$ for $n \ge 0$.
4. [M20] Let $a_k = a_{n-k}$ for $0 \le k \le n$. Prove that $\sum_{k=0}^{n} k\, a_k = \frac{n}{2} \sum_{k=0}^{n} a_k$.
5. [M20] Evaluate $\prod_{k=2}^{n} \frac{k^3 - 1}{k^3 + 1}$ for $n \ge 2$, and find its limit as $n \to \infty$.
6. [M22] Prove the rule for three relations: $\sum_{R \text{ or } S \text{ or } T} a_j = \sum_R a_j + \sum_S a_j + \sum_T a_j - \sum_{R \text{ and } S} a_j - \sum_{R \text{ and } T} a_j - \sum_{S \text{ and } T} a_j + \sum_{R \text{ and } S \text{ and } T} a_j$, where the index $j$ is left out of the relations.
7. [M22] Prove that $\sum_{k=1}^{2n} \frac{(-1)^{k+1}}{k} = \sum_{k=n+1}^{2n} \frac{1}{k}$ for $n \ge 1$.
8. [M22] The map $p(j) = \lfloor j/2 \rfloor$ maps $\{0, 1, 2, 3\}$ onto $\{0, 1\}$. Show that $\sum_{0 \le j \le 3} a_{p(j)} \ne \sum_{0 \le i \le 1} a_i$ in general. Then prove that for every map $p$ from the set where $S$ is true into the set where $R$ is true, $\sum_{S(j)} a_{p(j)} = \sum_{R(i)} a_i\, N(i)$, where $N(i)$ is the number of $j$ with $S(j)$ and $p(j) = i$.
9. [M20] Use the interchange in a triangle to evaluate $\sum_{i=1}^{n} \sum_{j=i}^{n} \frac{i}{j}$.
10. [M20] Let $a_m, a_{m+1}, \dots$ be numbers. Prove that there is a function $f$ on the integers $k \ge m$ with $f(k+1) - f(k) = a_k$ for all $k \ge m$, and that two such functions differ by a constant.
11. [M25] Use a telescoping sum with $f(k) = (k-1)k(k+1)/3$ to evaluate $\sum_{k=1}^{n} k(k+1)$, and then find $\sum_{k=1}^{n} k(k+1)(k+2)$ in the same way.

### Lean

Mathlib has every law of this section for finite sums and products, stated for products and carried to sums by a mechanical translation. The distributive law, the sum of two families, the interchange of the order (including the triangular form), the change of the domain, the reflection of a range and the telescoping sum are all there. The change of variable comes in three forms: with a map and its inverse, with a map that depends on membership, and with an equivalence of index types. A law for a sum with brackets follows from its Mathlib form once the bracket is unfolded into an if-then-else.

### Notes and history

TAOCP Section 1.2.3 gives the laws of this section as eqs. 1.2.3(4) to 1.2.3(8), with the change of the domain in eqs. 1.2.3(11) and 1.2.3(12). The bracket forms are eqs. 1.2.3(17) and 1.2.3(18), and the laws for products are eq. 1.2.3(20). The interchange in a triangle, eq. 1.2.3(10), is a special case of the general rule of Section 1.3.

The laws for finite sums are as old as algebra, but their use as a calculus of manipulations is newer. TAOCP made the sum over a relation and the change of the domain standard tools in the analysis of algorithms, and `GKP94` Chapter 2 develops the same laws with the bracket from the start. Each law here has the same proof in every commutative ring, so the laws hold for sums of integers, of polynomials and of matrices with commuting entries alike.
