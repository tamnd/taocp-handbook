---
title: The notation for sums and products
sources: [GKP94, Knu97]
reads_with: [GKP94:2.1]
requires: [P1]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## The notation for sums and products

### Statement

A sum is a short way to write $a_1 + a_2 + \cdots + a_n$ with no dots. The dots hide a rule, and a reader can read the rule in more than one way. This section gives the rule in a form that has one meaning. The terms $a_j$ are numbers: integers, rationals, reals or complex numbers. All the results hold in every commutative ring, and the reader can keep that case in mind.

**Definition P2.1.1 (sum with limits).** Let $m$ and $n$ be integers and let $a_m, a_{m+1}, \dots$ be numbers. The sum $\sum_{k=m}^{n} a_k$ is $0$ when $n < m$, and it is $\bigl(\sum_{k=m}^{n-1} a_k\bigr) + a_n$ when $n \ge m$. The letter $k$ is the *index of summation*, $m$ is the *lower limit* and $n$ is the *upper limit*. Another form of the same sum is $\sum_{m \le k \le n} a_k$. The index is a bound variable: $\sum_{k=m}^{n} a_k$ and $\sum_{j=m}^{n} a_j$ are the same number.

Lean: Mathlib `Finset.sum` over `Finset.Icc m n`, or over `Finset.range n` for the limits $0$ and $n - 1$; the recursive step is `Finset.sum_range_succ` (proved in Mathlib).

**Example P2.1.2.** The definition gives $\sum_{k=1}^{4} k^2 = 1 + 4 + 9 + 16 = 30$ and $\sum_{k=0}^{3} (2k + 1) = 1 + 3 + 5 + 7 = 16$. The index does not occur in the value. A formula such as $\sum_{k=1}^{n} k^2$ is a function of $n$ only.

**Example P2.1.3.** The sum $\sum_{k=5}^{3} a_k$ has its upper limit below its lower limit, so its value is $0$. It is not $-a_4$, and it is not $a_3 + a_4 + a_5$. For each $n \ge 0$ the definition gives $\sum_{k=1}^{n} 1 = n$; for $n = 0$ the sum is empty and the value is $0$, which agrees.

**Definition P2.1.4 (sum over a relation).** Let $R(j)$ be a relation on the integers that is true for a finite set $F$ of integers, and let $a_j$ be a number for each $j \in F$. Write the elements of $F$ in a list $j_1, j_2, \dots, j_N$, each element once. The sum $\sum_{R(j)} a_j$ is $\sum_{t=1}^{N} a_{j_t}$. When $F$ is empty the sum is $0$, the *empty sum*. The lemma below shows that the value does not depend on the order of the list. The same definition applies to a relation on any set, for example on pairs of integers.

Lean: Mathlib `Finset.sum` over the Finset `Finset.filter R s` of a finite set `s`; the empty sum is `Finset.sum_empty` (proved in Mathlib).

**Example P2.1.5.** The sum $\sum_{p \text{ prime},\, p < 20} p$ is $2 + 3 + 5 + 7 + 11 + 13 + 17 + 19 = 77$. Here $R(p)$ is the relation "$p$ is prime and $p < 20$". The sum $\sum_{d \mid 12} d$, over the positive divisors of $12$, is $1 + 2 + 3 + 4 + 6 + 12 = 28$.

**Example P2.1.6.** The relation $m \le j \le n$ gives back the sum with limits: $\sum_{m \le j \le n} a_j = \sum_{j=m}^{n} a_j$. The relation $j^2 = 2$ is true for no integer, so $\sum_{j^2 = 2} a_j = 0$ for every family $a_j$.

**Lemma P2.1.7 (order of the terms).** Let $F$ be a finite set with $N$ elements and let $a_x$ be a number for each $x \in F$. Let $x_1, \dots, x_N$ and $y_1, \dots, y_N$ be two lists that each contain every element of $F$ once. Then $a_{x_1} + \cdots + a_{x_N} = a_{y_1} + \cdots + a_{y_N}$.

Lean: Mathlib defines `Finset.sum` through `Multiset`, so the independence of the order is part of the definition; `Finset.sum_list_count` and `List.Perm.sum_eq` state forms of it (proved in Mathlib).

*Proof.* Use induction on $N$. For $N = 0$ both lists are empty and both sums are $0$. Let $N \ge 1$. The element $y_N$ is $x_i$ for one index $i$. By the associative and commutative laws for two terms, $a_{x_1} + \cdots + a_{x_N} = (a_{x_1} + \cdots + a_{x_{i-1}} + a_{x_{i+1}} + \cdots + a_{x_N}) + a_{x_i}$. The list $x_1, \dots, x_{i-1}, x_{i+1}, \dots, x_N$ and the list $y_1, \dots, y_{N-1}$ each contain every element of $F \setminus \{y_N\}$ once. This set has $N - 1$ elements, so the induction hypothesis says that their sums are equal. So $a_{x_1} + \cdots + a_{x_N} = (a_{y_1} + \cdots + a_{y_{N-1}}) + a_{y_N}$, which is the claim. $\square$

**Definition P2.1.8 (Iverson bracket).** Let $P$ be a statement that is true or false. The *Iverson bracket* $[P]$ is $1$ when $P$ is true and $0$ when $P$ is false. A term $a_j [R(j)]$ is $a_j$ when $R(j)$ is true and $0$ when it is false, also when $a_j$ has no value; the bracket is a "strong zero".

Lean: `TAOCP.iverson` in TAOCP/Notation (tamnd/taocp-lean main), defined as `if P then 1 else 0`, with `TAOCP.iverson_true` and `TAOCP.iverson_false`; Mathlib has `Finset.sum_boole` for the sum of such terms (proved in Mathlib).

**Example P2.1.9.** $[7 \text{ is prime}] = 1$, $[6 \text{ is prime}] = 0$ and $[k \text{ is even}] + [k \text{ is odd}] = 1$ for each integer $k$. The number of primes up to $20$ is $\sum_{k=1}^{20} [k \text{ is prime}] = 8$.

**Example P2.1.10.** The sum $\sum_{k=1}^{10} [k \text{ is odd}]\, k$ is $1 + 3 + 5 + 7 + 9 = 25$. The bracket chooses the terms, and the sum runs over a simple range. The term $[k \ne 0] / k$ is defined for all integers $k$: it is $1/k$ for $k \ne 0$ and $0$ for $k = 0$.

**Definition P2.1.11 (Kronecker delta).** For integers $i$ and $j$, the *Kronecker delta* is $\delta_{ij} = [i = j]$. So $\delta_{ij} = 1$ when $i = j$ and $\delta_{ij} = 0$ when $i \ne j$, and $\delta_{ij} = \delta_{ji}$.

Lean: Mathlib writes `if i = j then 1 else 0`, and `Pi.single` and `Finsupp.single` for the family $j \mapsto \delta_{ij}$; `Finset.sum_ite_eq` evaluates $\sum_j \delta_{ij} a_j$ (proved in Mathlib).

**Example P2.1.12.** For each integer $i$ the family $j \mapsto \delta_{ij} a_j$ has one term that can be nonzero, the term with $j = i$. So $\sum_{j} \delta_{ij} a_j = a_i$, where the sum is over all integers in the sense of the definition of finite support below.

**Example P2.1.13.** The $n \times n$ identity matrix is the matrix with entries $\delta_{ij}$ for $1 \le i, j \le n$. Its trace is $\sum_{i=1}^{n} \delta_{ii} = n$. The product of two matrices $A$ and $B$ has the entries $\sum_{k=1}^{n} a_{ik} b_{kj}$, and with $B$ the identity this sum is $\sum_{k} a_{ik} \delta_{kj} = a_{ij}$.

**Proposition P2.1.14 (algebra of brackets).** For statements $P$ and $Q$:

1. $[P \text{ and } Q] = [P][Q]$;
2. $[\text{not } P] = 1 - [P]$;
3. $[P \text{ or } Q] = [P] + [Q] - [P][Q]$;
4. $[P]^2 = [P]$;
5. if $P$ and $Q$ are never both true, then $[P \text{ or } Q] = [P] + [Q]$.

Lean: rule 1 is `TAOCP.iverson_mul_iverson` in TAOCP/Notation (tamnd/taocp-lean main); rules 2 to 5 are not yet stated, and for `if then else` the four cases are closed by `split_ifs` and `simp`.

*Proof.* Each side of each equation depends only on the truth values of $P$ and $Q$, so it is enough to check the four cases. If $P$ and $Q$ are both true, then rule 1 reads $1 = 1 \cdot 1$, rule 3 reads $1 = 1 + 1 - 1$, and rule 2 reads $0 = 1 - 1$. If $P$ is true and $Q$ is false, rule 1 reads $0 = 1 \cdot 0$ and rule 3 reads $1 = 1 + 0 - 0$. The case with $P$ false and $Q$ true is the same with the roles exchanged. If both are false, rule 1 reads $0 = 0$, rule 2 reads $1 = 1 - 0$ and rule 3 reads $0 = 0$. Rule 4 holds because $0^2 = 0$ and $1^2 = 1$. Rule 5 is rule 3 with $[P][Q] = [P \text{ and } Q] = 0$. $\square$

**Definition P2.1.15 (sum with finite support).** Let $a_j$ be a number for each integer $j$ and let $R(j)$ be a relation. Suppose that only finitely many integers $j$ have $R(j)$ true and $a_j \ne 0$. Then $\sum_{R(j)} a_j$ is the sum of $a_j$ over this finite set. The family has *finite support* on $R$. When $R(j)$ is true for all $j$ the sum is written $\sum_{j} a_j$. When $R(j)$ is true for only finitely many $j$, the new sum equals the sum of the definition above, since the terms that are left out are $0$.

Lean: Mathlib `finsum`, written `∑ᶠ j, a j`, with the hypothesis that `Function.support a` is finite; or `Finset.sum` over an explicit Finset that contains the support (`Finset.sum_subset` moves between the two, proved in Mathlib).

**Example P2.1.16.** A polynomial $p(x) = \sum_{j} c_j x^j$ has coefficients $c_j$ for all integers $j$, with $c_j = 0$ for $j < 0$ and for $j$ above the degree. For $(1 + x)^3 = 1 + 3x + 3x^2 + x^3$ the coefficients are $1, 3, 3, 1$ at $j = 0, 1, 2, 3$, and $\sum_j c_j = p(1) = 8$. The sum over all integers has finite support.

**Example P2.1.17.** The relation $j \ge 0$ is true for infinitely many $j$, but the family $a_j = [j \mid 6]\, j$ is $0$ for $j \ge 0$ outside the set $\{1, 2, 3, 6\}$. So $\sum_{j \ge 0} [j \mid 6]\, j = 1 + 2 + 3 + 6 = 12$. The convention $[0 \mid 6] = 0$ holds since $6$ is not a multiple of $0$.

**Definition P2.1.18 (product).** Let $R(j)$ be a relation and $a_j$ numbers, and suppose that only finitely many $j$ with $R(j)$ have $a_j \ne 1$. The product $\prod_{R(j)} a_j$ is the product of $a_j$ over this finite set, in any order. The product over an empty set is $1$, the *empty product*. With limits, $\prod_{k=m}^{n} a_k$ is $1$ for $n < m$ and $\bigl(\prod_{k=m}^{n-1} a_k\bigr) a_n$ for $n \ge m$. The lemma on the order of the terms holds for products with the same proof.

Lean: Mathlib `Finset.prod`, `finprod` (written `∏ᶠ`), `Finset.prod_empty` and `Finset.prod_range_succ` (proved in Mathlib).

**Example P2.1.19.** The factorial is $n! = \prod_{k=1}^{n} k$. The empty product gives $0! = 1$, and the recursive step gives $n! = (n - 1)!\, n$ for $n \ge 1$. Section 2.1 uses these facts. The product of the positive divisors of $12$ is $\prod_{d \mid 12} d = 1 \cdot 2 \cdot 3 \cdot 4 \cdot 6 \cdot 12 = 1728 = 12^3$.

**Example P2.1.20.** For $n \ge 0$, $\prod_{k=1}^{n} (1 + 1/k) = n + 1$. The factor $1 + 1/k$ is $(k + 1)/k$. For $n = 0$ the product is empty and equals $1$. If the claim holds for $n - 1$, then the product for $n$ is $n \cdot (n + 1)/n = n + 1$.

**Proposition P2.1.21 (disjoint relations).** Let $R$ and $S$ be relations that are never both true and that are each true for finitely many integers. Then $\sum_{R(j) \text{ or } S(j)} a_j = \sum_{R(j)} a_j + \sum_{S(j)} a_j$ and $\prod_{R(j) \text{ or } S(j)} a_j = \prod_{R(j)} a_j \prod_{S(j)} a_j$. The value $0$ for the empty sum is the only value that keeps the first rule true when $S$ is false for all $j$, and the value $1$ for the empty product is the only value that keeps the second rule true when the terms are nonzero.

Lean: Mathlib `Finset.sum_union` and `Finset.prod_union`, with a disjointness hypothesis (proved in Mathlib).

*Proof.* Let $F$ and $G$ be the finite sets where $R$ and $S$ are true. They are disjoint. Write $F$ as a list $x_1, \dots, x_M$ and $G$ as a list $y_1, \dots, y_N$. The list $x_1, \dots, x_M, y_1, \dots, y_N$ contains every element of $F \cup G$ once. By the associative law its sum is $(a_{x_1} + \cdots + a_{x_M}) + (a_{y_1} + \cdots + a_{y_N})$, and by the lemma on the order of the terms this is the sum over $F \cup G$. The same argument works for products. Now let $S$ be false for all $j$ and let $e$ be the value of the empty sum. The rule reads $\sum_{R(j)} a_j = \sum_{R(j)} a_j + e$, so $e = 0$. For products, let $e$ be the value of the empty product, let $R$ be true at one integer $j$ only, with $a_j \ne 0$, and let $S$ be false for all integers. The rule reads $a_j = a_j e$, and division by $a_j$ gives $e = 1$. $\square$

**Definition P2.1.22 (infinite sum).** Let $R(j)$ be a relation and $a_j$ numbers such that infinitely many $j$ have $R(j)$ true and $a_j \ne 0$. Split the indices at $0$. The sum $\sum_{R(j)} a_j$ is the number
$$\lim_{n \to \infty} \sum_{R(j),\ 0 \le j < n} a_j \; + \; \lim_{n \to \infty} \sum_{R(j),\ -n \le j < 0} a_j,$$
when both limits exist and are finite. When one of them does not exist, the sum has no value. Each sum inside a limit is a finite sum of the earlier definitions.

Lean: Mathlib `tsum` (written `∑'`), `HasSum` and `Summable`, which use all finite subsums and so agree with this definition only when the terms are absolutely summable; P5 makes the comparison precise.

**Example P2.1.23.** For $n \ge 1$, $\sum_{0 \le k < n} 2^{-k} = 2 - 2^{1-n}$. This holds for $n = 1$, where both sides are $1$, and the step from $n$ to $n + 1$ adds $2^{-n}$ to both sides, since $2 - 2^{1-n} + 2^{-n} = 2 - 2^{-n}$. The limit is $2$, so $\sum_{k \ge 0} 2^{-k} = 2$; the negative part is empty. For the family $2^{-|j|}$ over all integers, the negative part is $\sum_{1 \le k \le n} 2^{-k} = 1 - 2^{-n}$, with limit $1$. So $\sum_{j} 2^{-|j|} = 3$.

**Example P2.1.24.** The sum $\sum_{k \ge 0} (-1)^k$ has no value. Its partial sums are $1, 0, 1, 0, \dots$, and this sequence has no limit. A grouping of the terms as $(1 - 1) + (1 - 1) + \cdots$ suggests $0$, and a grouping as $1 + (-1 + 1) + \cdots$ suggests $1$. The definition refuses both, and P5 explains when a grouping is safe.

**Proposition P2.1.25 (sums of nonnegative terms).** Let $a_j \ge 0$ for all $j$ with $R(j)$. Then $\sum_{R(j)} a_j$ has a value if and only if the finite subsums $\sum_{j \in F} a_j$, over finite sets $F$ of integers with $R(j)$ true, are bounded. In that case the value is the least upper bound of the finite subsums. So for every bijection $p$ from the set where $S$ is true onto the set where $R$ is true, $\sum_{S(i)} a_{p(i)} = \sum_{R(j)} a_j$, with one side defined when the other is.

Lean: Mathlib `hasSum_iff_tendsto_nat_of_nonneg` and `summable_of_sum_le` give forms of this for nonnegative real terms (proved in Mathlib); `Equiv.tsum_eq` is the change of variable.

*Proof.* Let $P_n = \sum_{R(j),\, 0 \le j < n} a_j$ and $Q_n = \sum_{R(j),\, -n \le j < 0} a_j$. Since the terms are nonnegative, both sequences are nondecreasing. A nondecreasing sequence of reals has a finite limit if and only if it is bounded, and then the limit is its least upper bound. Each finite set $F$ lies in the interval $-n \le j < n$ for some $n$, so $\sum_{j \in F} a_j \le P_n + Q_n$. Each $P_n + Q_n$ is itself a finite subsum. So the finite subsums are bounded exactly when $P_n + Q_n$ is bounded, that is, when both $P_n$ and $Q_n$ are bounded. Then the least upper bound of the finite subsums is $\lim (P_n + Q_n) = \lim P_n + \lim Q_n$. For the last claim, $p$ maps the finite subsets where $S$ is true one to one onto the finite subsets where $R$ is true, and it keeps the value of each finite subsum. So the two sets of finite subsums are the same, with the same least upper bound. $\square$

### Proof

The proofs of this section reduce each claim to a finite sum over a finite set. The lemma on the order of the terms does the main work. It makes the sum over a relation well defined, and every later law of Section 1.2 uses it. Its proof is an induction on the number of terms that moves one term to the end of the list.

The bracket turns a statement into a number. The rules for brackets follow from a check of the four cases of two truth values. This check is short, and it is complete, since a bracket expression depends only on the truth values of its statements.

The infinite sum is a limit of finite sums. For nonnegative terms the order of the terms does not matter, by the proposition on sums of nonnegative terms. For terms of both signs the order can matter, and P5 gives the theory of absolute convergence that decides when it does.

### Examples

**Example P2.1.26 (counting with brackets).** The number of integers $k$ with $1 \le k \le 100$ that are divisible by $2$ or by $3$ is $\sum_{k=1}^{100} [2 \mid k \text{ or } 3 \mid k]$. Rule 3 of the algebra of brackets and rule 1 with $[2 \mid k][3 \mid k] = [6 \mid k]$ give
$$\sum_{k=1}^{100} [2 \mid k] + \sum_{k=1}^{100} [3 \mid k] - \sum_{k=1}^{100} [6 \mid k] = 50 + 33 - 16 = 67.$$
A direct count by computer gives $67$ too.

**Example P2.1.27 (divisors).** The number of positive divisors of $n \ge 1$ is $\sum_{d \mid n} 1 = \sum_{k=1}^{n} [k \mid n]$. The second form has limits, and the bracket keeps the divisors. For $n = 12$ the bracket is $1$ at $k = 1, 2, 3, 4, 6, 12$ and the sum is $6$. The sum of the divisors is $\sum_{k=1}^{n} k [k \mid n]$, which is $28$ for $n = 12$.

**Example P2.1.28 (a sum over all integers).** The family $a_j = [j^2 \le 10] (10 - j^2)$ has finite support: the bracket is $1$ only for $-3 \le j \le 3$. So $\sum_j a_j = 1 + 6 + 9 + 10 + 9 + 6 + 1 = 42$. The bracket gives a clear meaning to the sum over all integers, and it is not needed to state the range of $j$ in the sum sign.

**Example P2.1.29 (an index that is not an integer).** The relation can run over any set. Let $R(A)$ be "$A$ is a subset of $\{1, 2, 3\}$". Then $\sum_{R(A)} |A| = 0 + 1 + 1 + 1 + 2 + 2 + 2 + 3 = 12$, a sum of eight terms, one for each subset. The lemma on the order of the terms makes this sum well defined although the subsets have no natural order.

### Exercises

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

The finite sum of this section is Mathlib `Finset.sum`, written `∑ i ∈ s, f i`, and the finite product is `Finset.prod`. The sum with limits $\sum_{k=0}^{n-1} a_k$ is `∑ k ∈ Finset.range n, a k`, and $\sum_{k=m}^{n} a_k$ is a sum over `Finset.Icc m n`. The recursive step of the definition is `Finset.sum_range_succ`, and the empty sum and product are `Finset.sum_empty` and `Finset.prod_empty`.

A sum over a relation becomes a sum over `Finset.filter`, and `Finset.sum_filter` turns it into a sum with `if then else`, which is the Iverson bracket. The project defines the bracket as `TAOCP.iverson P`, which is `if P then 1 else 0`, in TAOCP/Notation of tamnd/taocp-lean (spec 06.1), with the lemmas `TAOCP.iverson_true`, `TAOCP.iverson_false` and `TAOCP.iverson_mul_iverson`. A sum with finite support over all integers is Mathlib `finsum`, which takes the value $0$ when the support is infinite, so a statement about it carries the hypothesis that the support is finite.

The infinite sum is Mathlib `tsum`, with the predicates `HasSum` and `Summable`. Mathlib's definition uses the limit over all finite subsets, so it gives a value only to sums that converge without regard to order. The definition of this section, with two limits of partial sums, agrees with it for nonnegative terms and, more generally, for absolutely convergent sums. P5 states the comparison.

### Notes and history

Euler used the letter $\Sigma$ for sums in the eighteenth century, and Fourier put the limits of the index below and above the sign in the 1820s. TAOCP Section 1.2.3 introduces the notation with limits as eq. 1.2.3(1) and the sum over a relation as eq. 1.2.3(2), and it treats the infinite sum as two limits in eq. 1.2.3(3). The bracket notation is eq. 1.2.3(16) and the Kronecker delta is eq. 1.2.3(19).

Kenneth Iverson used a bracket for the truth value of a statement in his language APL in 1962. Knuth made the bracket a standard tool of discrete mathematics in a paper on notation in 1992, and the spine text `GKP94` uses it from Chapter 2 on. The Kronecker delta is named after Leopold Kronecker, who used it in the theory of determinants.

The infinite sum returns in P5, with absolute convergence, the interchange of limits and the asymptotic methods of TAOCP Section 1.2.11. The proposition on nonnegative terms is the part of that theory that the next sections need.
