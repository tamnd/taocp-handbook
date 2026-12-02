---
title: Stirling numbers of the first kind
sources: [GKP94, Knu97]
reads_with: [GKP94:6.1]
requires: [P1, P2.3, P2.6]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Stirling numbers of the first kind

### Statement

Section 8.1 changed powers into falling powers. The reverse problem is to expand a product such as $x^{\overline{n}} = x(x+1)\cdots(x+n-1)$, or the falling power $x^{\underline{n}}$, in ordinary powers of $x$. The coefficients are again integers that count, and this time they count permutations by their cycles, so the cycles come first.

**Definition P2.8.12 (cycle).** Let $\pi$ be a permutation of a finite set $S$. The *cycle* of an element $a$ is the list $a, \pi(a), \pi(\pi(a)), \dots$, which returns to $a$ after a finite number of steps because $S$ is finite and $\pi$ is one to one. The cycles of $\pi$ split $S$ into disjoint sets. A cycle is written $(a\ \pi(a)\ \pi(\pi(a))\ \dots)$, and it can start at any of its elements. A cycle of one element is a *fixed point*.

**Example P2.8.13.** A small permutation shows the notation. The permutation of $\{1, \dots, 5\}$ with $\pi(1) = 3$, $\pi(2) = 1$, $\pi(3) = 2$, $\pi(4) = 5$ and $\pi(5) = 4$ has the cycles $(1\ 3\ 2)$ and $(4\ 5)$. The identity permutation of $\{1, \dots, n\}$ has $n$ cycles, all of them fixed points, and a permutation with one cycle moves every element.

**Example P2.8.14.** Sorting the permutations of $\{1, 2, 3\}$ by their number of cycles prepares the definition that follows. A permutation of $\{1, 2, 3\}$ with one cycle is $(1\ 2\ 3)$ or $(1\ 3\ 2)$. The permutations with two cycles are $(1\ 2)(3)$, $(1\ 3)(2)$ and $(2\ 3)(1)$. The identity has three cycles. Together these are the $3! = 6$ permutations of the set.

Counting permutations by cycles gives the numbers of the first kind.

**Definition P2.8.15 (Stirling number of the first kind).** For integers $n \ge 0$ and $k$, the *Stirling number of the first kind* ${n \brack k}$ is the number of permutations of $\{1, \dots, n\}$ with exactly $k$ cycles. The empty permutation has no cycle, so ${0 \brack 0} = 1$, and ${n \brack k} = 0$ for $k > n$ and for $k < 0$, and also for $k = 0 < n$.

**Example P2.8.16.** The list of Example P2.8.14 shows ${3 \brack 1} = 2$, ${3 \brack 2} = 3$ and ${3 \brack 3} = 1$. For $n = 4$ and $k = 2$ a permutation has either a cycle of three elements and a fixed point, with $4 \cdot 2 = 8$ choices, or two cycles of two elements, with $3$ choices. So ${4 \brack 2} = 11$.

**Example P2.8.17.** The rows for $n\le6$ are
$$\begin{array}{c|ccccccc} n & k=0 & 1 & 2 & 3 & 4 & 5 & 6 \\ \hline 0 & 1 \\ 1 & 0 & 1 \\ 2 & 0 & 1 & 1 \\ 3 & 0 & 2 & 3 & 1 \\ 4 & 0 & 6 & 11 & 6 & 1 \\ 5 & 0 & 24 & 50 & 35 & 10 & 1 \\ 6 & 0 & 120 & 274 & 225 & 85 & 15 & 1 \end{array}$$
Each row has the sum $n!$, since every permutation has some number of cycles.

**Theorem P2.8.18 (recurrence of the first kind).** For every integer $n \ge 0$ and every integer $k$,
$${n+1 \brack k} = n{n \brack k} + {n \brack k-1}.$$

Lean: Mathlib `Nat.stirlingFirst_succ_succ`, and `TAOCP.stirling1_succ_succ` of TAOCP/Notation (tamnd/taocp-lean main), where `Nat.stirlingFirst` is defined by this recurrence (proved in Mathlib).

*Proof.* Follow the largest element again: it is either a cycle by itself or it sits right after some other element of its cycle. Split the permutations $\pi$ of $\{1, \dots, n+1\}$ with $k$ cycles into two classes. In the first class $n + 1$ is a fixed point. Delete it; the result is a permutation of $\{1, \dots, n\}$ with $k - 1$ cycles, and each one arises once. So the first class has ${n \brack k-1}$ members. In the second class $\pi(i) = n + 1$ for some $i \le n$. Delete $n + 1$ from its cycle, that is, define $\sigma(i) = \pi(n+1)$ and $\sigma(j) = \pi(j)$ for the other $j \le n$. Then $\sigma$ is a permutation of $\{1, \dots, n\}$ with $k$ cycles. Conversely, from $\sigma$ and the choice of $i$ in $\{1, \dots, n\}$, put $n + 1$ in the cycle of $i$ right after $i$. So each $\sigma$ arises from exactly $n$ permutations $\pi$, and the second class has $n{n \brack k}$ members. The two classes give the recurrence. $\square$

The same recurrence, read as a statement about the coefficients of a product, expands the rising power.

**Theorem P2.8.19 (rising and falling powers in powers).** For every real $x$ and every integer $n \ge 0$,
$$x^{\overline{n}} = \sum_k {n \brack k} x^k, \qquad x^{\underline{n}} = \sum_k {n \brack k}(-1)^{n-k} x^k.$$

Lean: not in Mathlib in this form; the falling power is `descPochhammer`, and `descPochhammer_eval_eq_descFactorial` is the bridge to `Nat.descFactorial` (proved in Mathlib).

*Proof.* Multiplying $x^{\overline{n}}$ by $x+n$ gives $x^{\overline{n+1}}$, and on coefficients this is exactly the recurrence, so induction on $n$ works. For $n = 0$ both sides of the first identity are $1$. Assume it for $n$. Then
$$x^{\overline{n+1}} = (x + n)\,x^{\overline{n}} = \sum_k {n \brack k} x^{k+1} + \sum_k n{n \brack k} x^k.$$
The coefficient of $x^k$ is ${n \brack k-1} + n{n \brack k}$, which is ${n+1 \brack k}$ by the recurrence. For the second identity, note that $x^{\underline{n}} = x(x-1)\cdots(x-n+1) = (-1)^n(-x)(-x+1)\cdots(-x+n-1) = (-1)^n(-x)^{\overline{n}}$. Put $-x$ into the first identity and multiply by $(-1)^n$; the term $k$ gets the sign $(-1)^{n+k} = (-1)^{n-k}$. $\square$

The recurrence also gives the simple columns, and the second leads to the harmonic numbers.

**Theorem P2.8.20 (special values of the first kind).** For every integer $n \ge 1$,
$${n \brack 1} = (n-1)!, \qquad {n \brack n-1} = \binom{n}{2}, \qquad {n \brack n} = 1, \qquad {n+1 \brack 2} = n!\,H_n,$$
where $H_n = 1 + \frac12 + \cdots + \frac1n$. Also ${n \brack 0} = 0$ and ${0 \brack 0} = 1$, and $\sum_k {n \brack k} = n!$.

Lean: Mathlib `Nat.stirlingFirst_one_right`, `Nat.stirlingFirst_succ_self_left` and `Nat.stirlingFirst_self` (proved in Mathlib); the value of ${n+1 \brack 2}$ with `harmonic` is not in Mathlib.

*Proof.* The first three values are counts; the last comes from the recurrence divided by $n!$. A permutation with one cycle is the cycle $(1\ a_2\ a_3 \dots a_n)$ written from $1$, where $a_2, \dots, a_n$ is any order of $\{2, \dots, n\}$; so there are $(n-1)!$ of them. A permutation with $n - 1$ cycles exchanges two elements and fixes the others, and there are $\binom{n}{2}$ choices of the two elements. The identity is the only permutation with $n$ cycles. The row sum is the number of all permutations. For the value with $k = 2$, the recurrence gives ${n+1 \brack 2} = n{n \brack 2} + {n \brack 1} = n{n \brack 2} + (n-1)!$. Divide by $n!$: with $a_n = {n+1 \brack 2}/n!$ this reads $a_n = a_{n-1} + \frac1n$ for $n \ge 2$, and $a_1 = {2 \brack 2}/1! = 1 = H_1$. So $a_n = H_n$ by induction. $\square$

The harmonic numbers also give the mean number of cycles.

**Theorem P2.8.21 (mean number of cycles).** For every integer $n \ge 1$, $\sum_k k{n \brack k} = n!\,H_n$. So a permutation of $\{1, \dots, n\}$, chosen with all $n!$ permutations equally likely, has $H_n$ cycles on average.

Lean: not in Mathlib.

*Proof.* The sum is a derivative at $x = 1$, and the product form of $x^{\overline{n}}$ makes that derivative easy to compute. Let $p(x) = x^{\overline{n}} = \sum_k {n \brack k}x^k$. Then $p'(1) = \sum_k k{n \brack k}$. On the other hand $p(x) = \prod_{j=0}^{n-1}(x + j)$, and the product rule gives $p'(x) = p(x)\sum_{j=0}^{n-1}\frac{1}{x+j}$ for $x > 0$. At $x = 1$ this is $n!\,(1 + \frac12 + \cdots + \frac1n) = n!\,H_n$. $\square$

### Proof

The recurrence follows the largest element, as in Section 8.1, but now the element can enter an existing cycle in $n$ ways, one after each element, so the factor is $n$ and not $k$. The expansion of the rising power is the recurrence in the language of polynomials: multiplication by $x + n$ shifts the coefficients and adds $n$ times them. The falling power differs from the rising power only by the signs. The special values are direct counts, and the value of ${n+1 \brack 2}$ comes from the recurrence divided by $n!$. The mean number of cycles is the derivative of $x^{\overline{n}}$ at $x = 1$ and it equals ${n+1 \brack 2}/n!$, a fact that Section 8.3 explains.

### Examples

**Example P2.8.22.** The signs in the two expansions differ, as $n=3$ shows. The theorem on powers gives $x^{\overline{3}} = x^3 + 3x^2 + 2x$ and $x^{\underline{3}} = x^3 - 3x^2 + 2x$. At $x = 2$ these read $2 \cdot 3 \cdot 4 = 24 = 8 + 12 + 4$ and $2 \cdot 1 \cdot 0 = 0 = 8 - 12 + 4$.

**Example P2.8.23.** The formula with harmonic numbers agrees with the table. The value of ${n+1 \brack 2}$ for $n = 3$ is $3!\,H_3 = 6\left(1 + \frac12 + \frac13\right) = 11$, which is the number ${4 \brack 2}$ counted by hand above. For $n = 5$ it is $120 \cdot \frac{137}{60} = 274$, the entry of the table.

**Example P2.8.24.** For $n = 4$ all the numbers are at hand, and the mean number of cycles is $\frac{1}{24}(1 \cdot 6 + 2 \cdot 11 + 3 \cdot 6 + 4 \cdot 1) = \frac{50}{24} = \frac{25}{12} = H_4$, a little over two cycles.

**Example P2.8.25.** One step of the recurrence turns the row $n = 4$, which is $0, 6, 11, 6, 1$, into entries of the row $n=5$: ${5 \brack 2} = 4 \cdot 11 + 6 = 50$ and ${5 \brack 3} = 4 \cdot 6 + 11 = 35$.

### Exercises

1. [10] Compute the row $n = 7$ of the numbers ${n \brack k}$ with the recurrence.
2. [M20] Prove that ${n \brack n-3} = 6\binom{n}{4} + 20\binom{n}{5} + 15\binom{n}{6}$ for $n \ge 3$ by a count of the lengths of the cycles.
3. [M15] Prove that $\sum_k {n \brack k}2^k = (n+1)!$ for every $n \ge 0$.
4. [M15] Prove that $\sum_k (-1)^k{n \brack k} = 0$ for every $n \ge 2$. What is the sum for $n = 0$ and $n = 1$?
5. [M15] List the cycle types of the permutations of $\{1, \dots, 5\}$ with three cycles, count each type, and check the total against the table.
6. [M22] Prove that ${n+1 \brack 3} = \frac{n!}{2}\left(H_n^2 - H_n^{(2)}\right)$ for every $n \ge 0$, where $H_n^{(2)} = 1 + \frac14 + \cdots + \frac1{n^2}$.
7. [M15] Prove that $\sum_k {n \brack k}(-1)^{n-k}n^k = n!$ for every $n \ge 0$.

### Lean

Mathlib defines the unsigned numbers of the first kind by the recurrence, the same numbers as here. It proves the recurrence and the simple values, but not the count of permutations by cycles, the expansion of the rising power or the formula ${n+1 \brack 2} = n!\,H_n$, so in Lean these numbers are not tied to cycles. The missing statements need no new definitions, since Mathlib has the harmonic numbers and the rising and falling powers as polynomials.

### Notes and history

Stirling's tables of 1730 had the numbers of the first kind as the coefficients of $x^{\underline{n}}$, with signs. The link with cycles is due to Cauchy, who studied permutations by their cycles in the 1840s. Some authors use the signed numbers $s(n, k) = (-1)^{n-k}{n \brack k}$, which make the second identity of the theorem on powers free of signs. Knuth and GKP94 prefer the unsigned numbers with brackets, and so does Mathlib.

In TAOCP the expansion of the rising and falling powers is eq. 1.2.6(44), the recurrence is part of eq. 1.2.6(46) and the special values are parts of eqs. 1.2.6(48) to 1.2.6(50). Section 1.2.10 uses ${n \brack k}$ for the number of changes of the maximum in Algorithm M: the probability of $k$ changes is ${n \brack k+1}/n!$, and the mean is $H_n - 1$ by the theorem on the mean number of cycles. Chapter 9 of this volume continues with the harmonic numbers.
