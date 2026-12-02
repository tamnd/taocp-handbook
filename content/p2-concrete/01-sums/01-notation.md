---
title: The notation for sums and products
sources: [GKP94, Knu97]
reads_with: [GKP94:2.1]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The notation for sums and products

### Statement

The expression $a_1 + a_2 + \cdots + a_n$ is easy to read and hard to reason with: the dots hide a rule, and two readers may reconstruct it differently. Every manipulation in this chapter, such as moving a term, splitting a range or swapping two sums, is a statement about that hidden rule, so the first task is to give it a form with exactly one meaning. The terms $a_j$ are numbers, whether integers, rationals, reals or complex numbers; everything below holds in any commutative ring, and a reader may keep that case in mind.

The simplest form fixes the first and last index and builds the sum one term at a time, the way a loop would.

**Definition P2.1.1 (sum with limits).** Let $m$ and $n$ be integers and let $a_m, a_{m+1}, \dots$ be numbers. The sum $\sum_{k=m}^{n} a_k$ is $0$ when $n < m$, and it is $\bigl(\sum_{k=m}^{n-1} a_k\bigr) + a_n$ when $n \ge m$. The letter $k$ is the *index of summation*, $m$ is the *lower limit* and $n$ is the *upper limit*. Another form of the same sum is $\sum_{m \le k \le n} a_k$. The index is a bound variable: $\sum_{k=m}^{n} a_k$ and $\sum_{j=m}^{n} a_j$ are the same number.

Lean: Mathlib `Finset.sum` over `Finset.Icc m n`, or over `Finset.range n` for the limits $0$ and $n - 1$; the recursive step is `Finset.sum_range_succ` (proved in Mathlib).

**Example P2.1.2.** The definition gives $\sum_{k=1}^{4} k^2 = 1 + 4 + 9 + 16 = 30$ and $\sum_{k=0}^{3} (2k + 1) = 1 + 3 + 5 + 7 = 16$. The index does not occur in the value, so a formula such as $\sum_{k=1}^{n} k^2$ is a function of $n$ only.

**Example P2.1.3.** The empty range is the case that deserves care. The sum $\sum_{k=5}^{3} a_k$ has its upper limit below its lower limit, so its value is $0$; it is not $-a_4$, and it is not $a_3 + a_4 + a_5$. Consistently, $\sum_{k=1}^{n} 1 = n$ for every $n \ge 0$, and for $n = 0$ the sum is empty and equals $0$.

When the terms are chosen by a property, such as the primes below $20$ or the divisors of $12$, the condition itself goes under the sign.

**Definition P2.1.4 (sum over a relation).** Let $R(j)$ be a relation on the integers that is true for a finite set $F$ of integers, and let $a_j$ be a number for each $j \in F$. Write the elements of $F$ in a list $j_1, j_2, \dots, j_N$, each element once. The sum $\sum_{R(j)} a_j$ is $\sum_{t=1}^{N} a_{j_t}$. When $F$ is empty the sum is $0$, the *empty sum*. The lemma below shows that the value does not depend on the order of the list. The same definition applies to a relation on any set, for example on pairs of integers.

Lean: Mathlib `Finset.sum` over the Finset `Finset.filter R s` of a finite set `s`; the empty sum is `Finset.sum_empty` (proved in Mathlib).

**Example P2.1.5.** The sum $\sum_{p \text{ prime},\, p < 20} p$ is $2 + 3 + 5 + 7 + 11 + 13 + 17 + 19 = 77$; here $R(p)$ is the relation "$p$ is prime and $p < 20$". The sum $\sum_{d \mid 12} d$ runs over the positive divisors of $12$ and equals $1 + 2 + 3 + 4 + 6 + 12 = 28$.

**Example P2.1.6.** A relation can restate a range, and it can describe no terms at all. The relation $m \le j \le n$ gives back the sum with limits, $\sum_{m \le j \le n} a_j = \sum_{j=m}^{n} a_j$. The relation $j^2 = 2$ is true for no integer, so $\sum_{j^2 = 2} a_j = 0$ for every family $a_j$.

The definition names a list, so before it can be used, one must know that two lists of the same terms give the same sum. The idea is to pull one term to the end of both lists and compare what is left.

**Lemma P2.1.7 (order of the terms).** Let $F$ be a finite set with $N$ elements and let $a_x$ be a number for each $x \in F$. Let $x_1, \dots, x_N$ and $y_1, \dots, y_N$ be two lists that each contain every element of $F$ once. Then $a_{x_1} + \cdots + a_{x_N} = a_{y_1} + \cdots + a_{y_N}$.

Lean: Mathlib defines `Finset.sum` through `Multiset`, so the independence of the order is part of the definition; `Finset.sum_list_count` and `List.Perm.sum_eq` state forms of it (proved in Mathlib).

*Proof.* Use induction on $N$, moving the last term of the second list to the end of the first. For $N = 0$ both lists are empty and both sums are $0$. Let $N \ge 1$. The element $y_N$ is $x_i$ for one index $i$. By the associative and commutative laws for two terms, $a_{x_1} + \cdots + a_{x_N} = (a_{x_1} + \cdots + a_{x_{i-1}} + a_{x_{i+1}} + \cdots + a_{x_N}) + a_{x_i}$. The list $x_1, \dots, x_{i-1}, x_{i+1}, \dots, x_N$ and the list $y_1, \dots, y_{N-1}$ each contain every element of $F \setminus \{y_N\}$ once. This set has $N - 1$ elements, so the induction hypothesis says that their sums are equal. So $a_{x_1} + \cdots + a_{x_N} = (a_{y_1} + \cdots + a_{y_{N-1}}) + a_{y_N}$, which is the claim. $\square$

Many sums have a condition built into the terms rather than into the range: count the primes up to $20$, add the odd numbers in a range, pick out the diagonal of a matrix. A device of Iverson turns each such condition into a factor of $0$ or $1$, and then the sum can run over a simple range.

**Definition P2.1.8 (Iverson bracket).** Let $P$ be a statement that is true or false. The *Iverson bracket* $[P]$ is $1$ when $P$ is true and $0$ when $P$ is false. A term $a_j [R(j)]$ is $a_j$ when $R(j)$ is true and $0$ when it is false, also when $a_j$ has no value; the bracket is a "strong zero".

Lean: `TAOCP.iverson` in TAOCP/Notation (tamnd/taocp-lean main), defined as `if P then 1 else 0`, with `TAOCP.iverson_true` and `TAOCP.iverson_false`; Mathlib has `Finset.sum_boole` for the sum of such terms (proved in Mathlib).

**Example P2.1.9.** The bracket is $[7 \text{ is prime}] = 1$ and $[6 \text{ is prime}] = 0$, and for each integer $k$ exactly one of $[k \text{ is even}]$ and $[k \text{ is odd}]$ is $1$, so their sum is $1$. Summing the bracket counts: the number of primes up to $20$ is $\sum_{k=1}^{20} [k \text{ is prime}] = 8$.

**Example P2.1.10.** Multiplying a term by a bracket selects it. In $\sum_{k=1}^{10} [k \text{ is odd}]\, k = 1 + 3 + 5 + 7 + 9 = 25$ the sum runs over a plain range and the bracket chooses the terms. The strong zero shows in $[k \ne 0] / k$, which is defined for every integer $k$: it is $1/k$ for $k \ne 0$ and $0$ for $k = 0$, although $1/0$ has no value.

A bracket with an equality inside it has a name of its own.

**Definition P2.1.11 (Kronecker delta).** For integers $i$ and $j$, the *Kronecker delta* is $\delta_{ij} = [i = j]$. So $\delta_{ij} = 1$ when $i = j$ and $\delta_{ij} = 0$ when $i \ne j$, and $\delta_{ij} = \delta_{ji}$.

Lean: Mathlib writes `if i = j then 1 else 0`, and `Pi.single` and `Finsupp.single` for the family $j \mapsto \delta_{ij}$; `Finset.sum_ite_eq` evaluates $\sum_j \delta_{ij} a_j$ (proved in Mathlib).

**Example P2.1.12.** The delta picks one term out of a sum. For each integer $i$ the family $j \mapsto \delta_{ij} a_j$ has one term that can be nonzero, the term with $j = i$, so $\sum_{j} \delta_{ij} a_j = a_i$, where the sum is over all integers in the sense of the definition of finite support below.

**Example P2.1.13.** In matrix language the delta is the identity. The $n \times n$ identity matrix has the entries $\delta_{ij}$ for $1 \le i, j \le n$, and its trace is $\sum_{i=1}^{n} \delta_{ii} = n$. The product of two matrices $A$ and $B$ has the entries $\sum_{k=1}^{n} a_{ik} b_{kj}$, and with $B$ the identity this sum is $\sum_{k} a_{ik} \delta_{kj} = a_{ij}$.

**Proposition P2.1.14 (algebra of brackets).** For statements $P$ and $Q$:

1. $[P \text{ and } Q] = [P][Q]$;
2. $[\text{not } P] = 1 - [P]$;
3. $[P \text{ or } Q] = [P] + [Q] - [P][Q]$;
4. $[P]^2 = [P]$;
5. if $P$ and $Q$ are never both true, then $[P \text{ or } Q] = [P] + [Q]$.

Lean: rule 1 is `TAOCP.iverson_mul_iverson` in TAOCP/Notation (tamnd/taocp-lean main); rules 2 to 5 are not yet stated, and for `if then else` the four cases are closed by `split_ifs` and `simp`.

*Proof.* Each side of each equation depends only on the truth values of $P$ and $Q$, so it is enough to run through the four cases. If $P$ and $Q$ are both true, then rule 1 reads $1 = 1 \cdot 1$, rule 3 reads $1 = 1 + 1 - 1$, and rule 2 reads $0 = 1 - 1$. If $P$ is true and $Q$ is false, rule 1 reads $0 = 1 \cdot 0$ and rule 3 reads $1 = 1 + 0 - 0$. The case with $P$ false and $Q$ true is the same with the roles exchanged. If both are false, rule 1 reads $0 = 0$, rule 2 reads $1 = 1 - 0$ and rule 3 reads $0 = 0$. Rule 4 holds because $0^2 = 0$ and $1^2 = 1$. Rule 5 is rule 3 with $[P][Q] = [P \text{ and } Q] = 0$. $\square$

With the bracket, a sum over a relation can be written as a sum over every integer, provided that all but finitely many terms vanish. This is also the cleanest way to say what a sum with no limits means.

**Definition P2.1.15 (sum with finite support).** Let $a_j$ be a number for each integer $j$ and let $R(j)$ be a relation. Suppose that only finitely many integers $j$ have $R(j)$ true and $a_j \ne 0$. Then $\sum_{R(j)} a_j$ is the sum of $a_j$ over this finite set. The family has *finite support* on $R$. When $R(j)$ is true for all $j$ the sum is written $\sum_{j} a_j$. When $R(j)$ is true for only finitely many $j$, the new sum equals the sum of the definition above, since the terms that are left out are $0$.

Lean: Mathlib `finsum`, written `∑ᶠ j, a j`, with the hypothesis that `Function.support a` is finite; or `Finset.sum` over an explicit Finset that contains the support (`Finset.sum_subset` moves between the two, proved in Mathlib).

**Example P2.1.16.** A polynomial is a sum with finite support. In $p(x) = \sum_{j} c_j x^j$ the coefficients $c_j$ are defined for all integers, with $c_j = 0$ for $j < 0$ and for $j$ above the degree. For $(1 + x)^3 = 1 + 3x + 3x^2 + x^3$ the coefficients are $1, 3, 3, 1$ at $j = 0, 1, 2, 3$, and $\sum_j c_j = p(1) = 8$.

**Example P2.1.17.** An infinite range can still give a finite sum. The relation $j \ge 0$ is true for infinitely many $j$, but the family $a_j = [j \mid 6]\, j$ is $0$ for $j \ge 0$ outside the set $\{1, 2, 3, 6\}$, so $\sum_{j \ge 0} [j \mid 6]\, j = 1 + 2 + 3 + 6 = 12$. The term at $j = 0$ vanishes because $[0 \mid 6] = 0$: $6$ is not a multiple of $0$.

Products follow sums with the roles of $0$ and $1$ exchanged.

**Definition P2.1.18 (product).** Let $R(j)$ be a relation and $a_j$ numbers, and suppose that only finitely many $j$ with $R(j)$ have $a_j \ne 1$. The product $\prod_{R(j)} a_j$ is the product of $a_j$ over this finite set, in any order. The product over an empty set is $1$, the *empty product*. With limits, $\prod_{k=m}^{n} a_k$ is $1$ for $n < m$ and $\bigl(\prod_{k=m}^{n-1} a_k\bigr) a_n$ for $n \ge m$. The lemma on the order of the terms holds for products with the same proof.

Lean: Mathlib `Finset.prod`, `finprod` (written `∏ᶠ`), `Finset.prod_empty` and `Finset.prod_range_succ` (proved in Mathlib).

**Example P2.1.19.** The factorial is the standard product, $n! = \prod_{k=1}^{n} k$. The empty product gives $0! = 1$, and the recursive step gives $n! = (n - 1)!\, n$ for $n \ge 1$; Section 2.1 uses both facts. A product over a relation is $\prod_{d \mid 12} d = 1 \cdot 2 \cdot 3 \cdot 4 \cdot 6 \cdot 12 = 1728 = 12^3$.

**Example P2.1.20.** For $n \ge 0$, $\prod_{k=1}^{n} (1 + 1/k) = n + 1$. The factor $1 + 1/k$ is $(k + 1)/k$, so consecutive factors cancel. For $n = 0$ the product is empty and equals $1$. If the claim holds for $n - 1$, then the product for $n$ is $n \cdot (n + 1)/n = n + 1$.

The definitions make one promise that still has to be kept: splitting a set of indices into two disjoint parts splits the sum into two sums. The proof is also what forces the values $0$ and $1$ for the empty sum and product.

**Proposition P2.1.21 (disjoint relations).** Let $R$ and $S$ be relations that are never both true and that are each true for finitely many integers. Then $\sum_{R(j) \text{ or } S(j)} a_j = \sum_{R(j)} a_j + \sum_{S(j)} a_j$ and $\prod_{R(j) \text{ or } S(j)} a_j = \prod_{R(j)} a_j \prod_{S(j)} a_j$. The value $0$ for the empty sum is the only value that keeps the first rule true when $S$ is false for all $j$, and the value $1$ for the empty product is the only value that keeps the second rule true when the terms are nonzero.

Lean: Mathlib `Finset.sum_union` and `Finset.prod_union`, with a disjointness hypothesis (proved in Mathlib).

*Proof.* Concatenate the two lists. Let $F$ and $G$ be the finite sets where $R$ and $S$ are true. They are disjoint. Write $F$ as a list $x_1, \dots, x_M$ and $G$ as a list $y_1, \dots, y_N$. The list $x_1, \dots, x_M, y_1, \dots, y_N$ contains every element of $F \cup G$ once. By the associative law its sum is $(a_{x_1} + \cdots + a_{x_M}) + (a_{y_1} + \cdots + a_{y_N})$, and by the lemma on the order of the terms this is the sum over $F \cup G$. The same argument works for products. Now let $S$ be false for all $j$ and let $e$ be the value of the empty sum. The rule reads $\sum_{R(j)} a_j = \sum_{R(j)} a_j + e$, so $e = 0$. For products, let $e$ be the value of the empty product, let $R$ be true at one integer $j$ only, with $a_j \ne 0$, and let $S$ be false for all integers. The rule reads $a_j = a_j e$, and division by $a_j$ gives $e = 1$. $\square$

When infinitely many terms are nonzero, a sum can only be a limit. The definition below splits the integers at $0$ so that each half is a limit of ordinary finite sums.

**Definition P2.1.22 (infinite sum).** Let $R(j)$ be a relation and $a_j$ numbers such that infinitely many $j$ have $R(j)$ true and $a_j \ne 0$. Split the indices at $0$. The sum $\sum_{R(j)} a_j$ is the number
$$\lim_{n \to \infty} \sum_{R(j),\ 0 \le j < n} a_j \; + \; \lim_{n \to \infty} \sum_{R(j),\ -n \le j < 0} a_j,$$
when both limits exist and are finite. When one of them does not exist, the sum has no value. Each sum inside a limit is a finite sum of the earlier definitions.

Lean: Mathlib `tsum` (written `∑'`), `HasSum` and `Summable`, which use all finite subsums and so agree with this definition only when the terms are absolutely summable; P5 makes the comparison precise.

**Example P2.1.23.** A geometric series shows how a closed form for the partial sums gives the limit. For $n \ge 1$, $\sum_{0 \le k < n} 2^{-k} = 2 - 2^{1-n}$. This holds for $n = 1$, where both sides are $1$, and the step from $n$ to $n + 1$ adds $2^{-n}$ to both sides, since $2 - 2^{1-n} + 2^{-n} = 2 - 2^{-n}$. The limit is $2$, so $\sum_{k \ge 0} 2^{-k} = 2$; the negative part is empty. For the family $2^{-|j|}$ over all integers, the negative part is $\sum_{1 \le k \le n} 2^{-k} = 1 - 2^{-n}$, with limit $1$, so $\sum_{j} 2^{-|j|} = 3$.

**Example P2.1.24.** A sum can also fail to exist, and the definition then says so instead of choosing an answer. The partial sums of $\sum_{k \ge 0} (-1)^k$ are $1, 0, 1, 0, \dots$, and this sequence has no limit. The grouping $(1 - 1) + (1 - 1) + \cdots$ suggests $0$ and the grouping $1 + (-1 + 1) + \cdots$ suggests $1$; the definition accepts neither, and P5 explains when a regrouping is safe.

For terms that are never negative there is no such danger, because partial sums can only grow. A sum of nonnegative terms either stays bounded and has a value, or it does not exist, and in neither case does the order of the terms matter.

**Proposition P2.1.25 (sums of nonnegative terms).** Let $a_j \ge 0$ for all $j$ with $R(j)$. Then $\sum_{R(j)} a_j$ has a value if and only if the finite subsums $\sum_{j \in F} a_j$, over finite sets $F$ of integers with $R(j)$ true, are bounded. In that case the value is the least upper bound of the finite subsums. So for every bijection $p$ from the set where $S$ is true onto the set where $R$ is true, $\sum_{S(i)} a_{p(i)} = \sum_{R(j)} a_j$, with one side defined when the other is.

Lean: Mathlib `hasSum_iff_tendsto_nat_of_nonneg` and `summable_of_sum_le` give forms of this for nonnegative real terms (proved in Mathlib); `Equiv.tsum_eq` is the change of variable.

*Proof.* The idea is that monotone sequences converge exactly when they are bounded, and that every finite subsum is trapped between two partial sums. Let $P_n = \sum_{R(j),\, 0 \le j < n} a_j$ and $Q_n = \sum_{R(j),\, -n \le j < 0} a_j$. Since the terms are nonnegative, both sequences are nondecreasing. A nondecreasing sequence of reals has a finite limit if and only if it is bounded, and then the limit is its least upper bound. Each finite set $F$ lies in the interval $-n \le j < n$ for some $n$, so $\sum_{j \in F} a_j \le P_n + Q_n$. Each $P_n + Q_n$ is itself a finite subsum. So the finite subsums are bounded exactly when $P_n + Q_n$ is bounded, that is, when both $P_n$ and $Q_n$ are bounded. Then the least upper bound of the finite subsums is $\lim (P_n + Q_n) = \lim P_n + \lim Q_n$. For the last claim, $p$ maps the finite subsets where $S$ is true one to one onto the finite subsets where $R$ is true, and it keeps the value of each finite subsum. So the two sets of finite subsums are the same, with the same least upper bound. $\square$

### Proof

The lemma on the order of the terms carries most of the weight: it makes the sum over a relation well defined, and every law of Section 1.2 relies on it. The bracket turns a statement into a number, so the rules for brackets need only a check of the four cases of two truth values. For nonnegative terms the order of an infinite sum does not matter; for terms of both signs it can, and P5 develops the theory that tells when.

### Examples

**Example P2.1.26 (counting with brackets).** The number of integers $k$ with $1 \le k \le 100$ that are divisible by $2$ or by $3$ is $\sum_{k=1}^{100} [2 \mid k \text{ or } 3 \mid k]$. Rule 3 of the algebra of brackets, together with rule 1 and $[2 \mid k][3 \mid k] = [6 \mid k]$, gives
$$\sum_{k=1}^{100} [2 \mid k] + \sum_{k=1}^{100} [3 \mid k] - \sum_{k=1}^{100} [6 \mid k] = 50 + 33 - 16 = 67.$$
This is inclusion and exclusion in one line: the multiples of $6$ are counted twice, once among the even numbers and once among the multiples of $3$, so one copy is subtracted. Listing the $100$ integers and counting directly gives $67$ too.

**Example P2.1.27 (divisors).** The number of positive divisors of $n \ge 1$ is $\sum_{d \mid n} 1 = \sum_{k=1}^{n} [k \mid n]$. The second form has limits, and the bracket keeps the divisors. For $n = 12$ the bracket is $1$ at $k = 1, 2, 3, 4, 6, 12$, so the sum is $6$. The sum of the divisors is $\sum_{k=1}^{n} k [k \mid n]$, which is $28$ for $n = 12$.

**Example P2.1.28 (a sum over all integers).** The family $a_j = [j^2 \le 10] (10 - j^2)$ has finite support, because the bracket is $1$ only for $-3 \le j \le 3$. So $\sum_j a_j = 1 + 6 + 9 + 10 + 9 + 6 + 1 = 42$. The bracket carries the range, so the sum sign needs no limits.

**Example P2.1.29 (an index that is not an integer).** The relation can run over any set. Let $R(A)$ be "$A$ is a subset of $\{1, 2, 3\}$". Then $\sum_{R(A)} |A| = 0 + 1 + 1 + 1 + 2 + 2 + 2 + 3 = 12$, a sum of eight terms, one for each subset. The subsets have no natural order, and the lemma on the order of the terms is what makes the sum meaningful anyway.

### Exercises

The first four exercises are exercises in reading and writing the notation: evaluate sums with empty ranges, translate a condition into a bracket and use the bracket to count. Exercises 5 to 8 apply the finite-support and delta conventions, and prove two identities that are used constantly, one on products with exponents and one on a geometric sum over all integers. Exercise 9 is the one to attempt last: it shows that symmetric partial sums can vanish while the infinite sum of the definition does not exist.

1. [10] Compute $\sum_{k=-2}^{3} k^2$, $\sum_{k=4}^{2} k^2$ and $\prod_{k=4}^{2} k$.
2. [15] Compute $\sum_{k=1}^{30} [k \text{ is odd or } 5 \mid k]\, k$ with the algebra of brackets.
3. [M15] Prove that $([P] - [Q])^2 = [\text{exactly one of } P \text{ and } Q \text{ is true}]$.
4. [M18] Write $\sum_{d \mid 36} d$ as a sum with limits and a bracket, and compute it.
5. [M20] Decide which of the families $a_j = [j^2 \le 50]\, j^3$, $b_j = [j \ge 0]\, 2^{-j}$ and $c_j = [|j| \le 3] (j^2 - 1)$, over all integers $j$, have finite support, and compute $\sum_j a_j$ and $\sum_j c_j$.
6. [M20] Let $c > 0$ and let $R(j)$ be true for finitely many $j$. Prove that $\prod_{R(j)} c^{a_j} = c^{\sum_{R(j)} a_j}$, and use $\sum_{k=1}^{n} k = n(n+1)/2$ to find $\prod_{k=1}^{n} 2^k$.
7. [M20] Prove that $\sum_{i=1}^{n} \sum_{j=1}^{n} \delta_{i,j+1} = n - 1$ for $n \ge 1$, and that $\sum_{i=1}^{n} \sum_{j=1}^{n} \delta_{ij} a_i b_j = \sum_{i=1}^{n} a_i b_i$.
8. [M22] Prove that $\sum_{0 \le k < n} 3^{-k} = \tfrac{3}{2} (1 - 3^{-n})$ for $n \ge 0$, and find $\sum_j 3^{-|j|}$ over all integers $j$.
9. [HM26] Let $a_j = 1/j$ for $j \ne 0$ and $a_0 = 0$. Show that $\sum_{-n \le j \le n} a_j = 0$ for every $n$, but that $\sum_j a_j$ has no value in the sense of the definition of the infinite sum.

### Lean

Mathlib has finite sums and products over finite sets, with the empty sum, the empty product and the recursive step of Definition P2.1.1 as proved lemmas; a sum over a relation is a sum over the filtered set, and filtering turns it into a sum with an if-then-else, which is the Iverson bracket. The project defines the bracket as $1$ when the statement holds and $0$ otherwise, in the notation file of its Lean library.

Two cautions matter for a reader who restates these results in Lean. Mathlib's sum over all integers takes the value $0$ when the support is infinite, so a statement about it needs the hypothesis that the support is finite. Its infinite sum takes limits over all finite subsets, so it gives a value only to sums that converge regardless of order; it agrees with Definition P2.1.22 for nonnegative and for absolutely convergent terms and differs on conditionally convergent ones. P5 states the comparison.

### Notes and history

Euler used the letter $\Sigma$ for sums in the eighteenth century, and Fourier put the limits of the index below and above the sign in the 1820s. TAOCP Section 1.2.3 introduces the notation with limits as eq. 1.2.3(1) and the sum over a relation as eq. 1.2.3(2), and it treats the infinite sum as two limits in eq. 1.2.3(3). The bracket notation is eq. 1.2.3(16) and the Kronecker delta is eq. 1.2.3(19).

Kenneth Iverson used a bracket for the truth value of a statement in his language APL in 1962. Knuth made the bracket a standard tool of discrete mathematics in a paper on notation in 1992, and the spine text `GKP94` uses it from Chapter 2 on. The Kronecker delta is named after Leopold Kronecker, who used it in the theory of determinants.

The infinite sum returns in P5, with absolute convergence, the interchange of limits and the asymptotic methods of TAOCP Section 1.2.11. The proposition on nonnegative terms is the part of that theory that the next sections need.
