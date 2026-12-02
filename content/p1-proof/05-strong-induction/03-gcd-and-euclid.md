---
title: The greatest common divisor and Euclid's algorithm
sources: [Vel19, LLM18]
reads_with: [Vel19:6.4, LLM18:9.1, LLM18:9.2]
requires: [P1.4, P1.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## The greatest common divisor and Euclid's algorithm

### Statement

Euclid's algorithm is the oldest algorithm that is still in use, and it is the first one that TAOCP proves correct. The proof needs three tools from this chapter: the division theorem, to define the remainder; well ordering, to show that the loop stops; and strong induction, to show that when it stops the answer is right. Before the algorithm can be stated, one needs the quantity it computes.

**Definition P1.5.21 (common divisors).** For an integer $m$ let $D(m)$ be the set of positive divisors of $m$. The set $D(0)$ holds every positive integer, since every positive integer divides $0$. A *common divisor* of $m$ and $n$ is an element of $D(m) \cap D(n)$. If $m$ and $n$ are not both $0$, the set is finite, and its greatest element is the *greatest common divisor* $\gcd(m, n)$. By convention $\gcd(0, 0) = 0$.

Lean: `Nat.gcd` and `Int.gcd`, with `Nat.gcd_dvd_left`, `Nat.gcd_dvd_right` and `Nat.dvd_gcd` (Lean core and Mathlib).

**Example P1.5.22.** $D(12) = \{1, 2, 3, 4, 6, 12\}$ and $D(18) = \{1, 2, 3, 6, 9, 18\}$. The common divisors are $1, 2, 3, 6$, so $\gcd(12, 18) = 6$. Also $\gcd(m, 0) = |m|$ for $m \ne 0$, since each divisor of $m$ divides $0$.

Euclid's idea is that replacing $(m, n)$ by $(n, r)$, with $r$ the remainder, changes the numbers but not their common divisors. That is the whole mathematical content of the algorithm.

**Lemma P1.5.23 (the key lemma of Euclid).** If $m = qn + r$ for integers $m, n, q, r$, then $m$ and $n$ have the same common divisors as $n$ and $r$. So $\gcd(m, n) = \gcd(n, r)$, and $D(m) \cap D(n) = D(n) \cap D(r)$ when these are defined.

*Proof.* Let $d \mid m$ and $d \mid n$. Then $d \mid m - qn = r$ (Chapter 3). Conversely, let $d \mid n$ and $d \mid r$. Then $d \mid qn + r = m$. So a number divides both $m$ and $n$ iff it divides both $n$ and $r$. $\square$

Lean: `Nat.gcd_rec : Nat.gcd m n = Nat.gcd (n % m) m` (Lean core), which is the lemma in the form that the algorithm uses.

The correctness half of the proof is a strong induction on $n$, because the pair $(n, r)$ has a second number that may be far below $n - 1$.

**Theorem P1.5.24 (Algorithm 1.1E).** Let $m$ and $n$ be positive integers. Euclid's algorithm, in the pseudocode of the handbook, is:

```text
Euclid(m, n):                  -- m >= 1, n >= 1
  loop
    r := m mod n
    if r = 0: return n
    (m, n) := (n, r)
```

It ends, and the answer is $\gcd(m, n)$.

Lean: the function is `Nat.gcd`, which is defined by this recursion, and `Nat.gcd_rec` states it.

*Proof.* The algorithm ends by the theorem of Section 2. For the answer, the statement to prove by strong induction on $n \ge 1$ is $P(n)$: for every positive $m$, the algorithm started on $(m, n)$ ends with the answer $\gcd(m, n)$. Let $n \ge 1$ and assume $P(j)$ for $1 \le j < n$. Let $m \ge 1$ and let $r$ be the remainder of $m$ by $n$, so $m = qn + r$ and $0 \le r < n$. If $r = 0$, the algorithm answers $n$, and $n \mid m$, so the common divisors of $m$ and $n$ are the divisors of $n$, with greatest element $n$. If $r > 0$, the algorithm continues on $(n, r)$ with $1 \le r < n$, and by the hypothesis it ends with the answer $\gcd(n, r)$. By the key lemma $\gcd(n, r) = \gcd(m, n)$. $\square$

**Example P1.5.25.** For $m = 544$ and $n = 119$ the steps are $544 = 4 \cdot 119 + 68$, $119 = 1 \cdot 68 + 51$, $68 = 1 \cdot 51 + 17$, $51 = 3 \cdot 17 + 0$. The answer is $17$, in four divisions. For $(2024, 1024)$ the answer is $8$ in five divisions.

The gcd is also a combination of the two inputs, by the identity of Bezout, whose proof is a second use of well ordering.

**Theorem P1.5.26 (the identity of Bezout).** For integers $m$ and $n$, not both $0$, there are integers $x$ and $y$ with $mx + ny = \gcd(m, n)$.

Lean: `Nat.gcd_eq_gcd_ab : (Nat.gcd x y : ℤ) = x * Nat.gcdA x y + y * Nat.gcdB x y` (Mathlib).

*Proof.* The idea is to take the smallest positive combination of $m$ and $n$ and to show that it is the gcd: the division theorem shows that it divides both numbers, and any common divisor divides it. The set $L$ of positive integers of the form $mx + ny$ is nonempty, since it holds $m^2 + n^2 > 0$. By well ordering let $g = mx_0 + ny_0$ be its least element. To show that $g$ divides $m$, use the division theorem: $m = qg + r$ with $0 \le r < g$. Then $r = m - qg = m(1 - qx_0) + n(-qy_0)$ has the form $mx + ny$, and if $r > 0$ it would be an element of $L$ smaller than $g$. So $r = 0$ and $g \mid m$. The same proof gives $g \mid n$. Thus $g$ is a common divisor, and $g \le \gcd(m, n)$. Conversely, $\gcd(m, n)$ divides $mx_0 + ny_0 = g$, so $\gcd(m, n) \le g$. Hence $g = \gcd(m, n)$. $\square$

**Corollary P1.5.27.** A common divisor of $m$ and $n$ divides $\gcd(m, n)$. The equation $mx + ny = c$ has an integer solution iff $\gcd(m, n) \mid c$. Two integers are *coprime*, with $\gcd = 1$, iff $mx + ny = 1$ has a solution.

*Proof.* A common divisor $d$ divides $mx_0 + ny_0 = \gcd(m, n)$. If $c = k \gcd(m, n)$, take the solution $kx_0$, $ky_0$. If $mx + ny = c$, then $\gcd(m, n)$ divides $c$ since it divides $m$ and $n$. $\square$

The lemma below is the step that the uniqueness of the prime factorization needs.

**Lemma P1.5.28 (Euclid's lemma).** If $\gcd(a, b) = 1$ and $a \mid bc$, then $a \mid c$. If $p$ is a prime and $p \mid bc$, then $p \mid b$ or $p \mid c$.

*Proof.* Let $ax + by = 1$. Then $c = acx + bcy$. Since $a \mid acx$ and $a \mid bc$, it follows that $a \mid c$. For the prime, if $p \nmid b$, then $\gcd(p, b) = 1$ since the only positive divisors of $p$ are $1$ and $p$, and the first part applies. $\square$

This lemma gives the uniqueness of a prime factorization, the second half of the theorem of Euclid: two factorizations of a number into primes agree up to the order of the factors. The proof is by strong induction using Euclid's lemma, and it is Exercise 9. Chapter 3 has shown that the lemma is false for a composite $a$: $6 \mid 2 \cdot 3$ but $6 \nmid 2$ and $6 \nmid 3$.

### Proof

The extended algorithm finds the numbers $x$ and $y$ of Bezout together with the answer. Its proof is by the method of Chapter 4, Section 3: induction on the passes of a loop. Run Euclid's algorithm on $(M, N)$, and keep four more integers $a, b, c, d$ with the *invariant*

$$m = aM + bN, \qquad n = cM + dN.$$

At the start $m = M$ and $n = N$, so take $(a, b, c, d) = (1, 0, 0, 1)$. In a pass let $q$ be the quotient of $m$ by $n$. The new pair is $(n, m - qn)$, and by the invariant $m - qn = (a - qc)M + (b - qd)N$. So the new coefficients are $(c, d, a - qc, b - qd)$ and the invariant holds again. When $n = 0$, the answer is $m = aM + bN$.

**Example P1.5.29.** The quotients are $4, 1, 1, 3$ and the rows $(m, n; a, b; c, d)$ are

$$(544, 119; 1, 0; 0, 1),\ (119, 68; 0, 1; 1, -4),\ (68, 51; 1, -4; -1, 5),\ (51, 17; -1, 5; 2, -9),\ (17, 0; 2, -9; -7, 32).$$

The answer is $17 = 2 \cdot 544 - 9 \cdot 119$. Check: $1088 - 1071 = 17$.

**Example P1.5.30 (the inverse modulo a number).** If $\gcd(a, p) = 1$, the numbers $x, y$ of Bezout satisfy $ax + py = 1$, so $ax \equiv 1 \pmod p$ and $x$ is an inverse of $a$ modulo $p$. For $a = 17$ and $p = 31$ the extended algorithm gives $17 \cdot 11 + 31 \cdot (-6) = 187 - 186 = 1$, so $11$ is the inverse of $17$ modulo $31$.

### Examples



**Example P1.5.31 (the worst case).** For consecutive Fibonacci numbers, Euclid's algorithm is slowest: $\gcd(F_{k+1}, F_k)$ takes $k - 1$ divisions for $k \ge 2$, since $F_{k+1} = 1 \cdot F_k + F_{k-1}$ with $F_{k-1} < F_k$ for $k \ge 3$ gives the quotient $1$ at each division except the last one, $F_3 = 2 \cdot F_2$. For $\gcd(89, 55)$ the sequence is $89, 55, 34, 21, 13, 8, 5, 3, 2, 1$, which is $9$ divisions ($k = 10$). The theorem of Lame of 1844 says that if the algorithm on $m > n \ge 1$ takes $k$ divisions, then $n \ge F_{k+1}$ and $m \ge F_{k+2}$, so $k$ is at most about $\log_\varphi n$.

**Example P1.5.32 (coprime pairs).** Among the $10000$ pairs $(m, n)$ with $1 \le m, n \le 100$, exactly $6087$ have $\gcd(m, n) = 1$, a little over $60$ percent. The proportion is close to $6/\pi^2 \approx 0.6079$.

**Example P1.5.33 (a divisor that ends the algorithm at once).** For $(1001, 91)$ the first division gives $1001 = 11 \cdot 91 + 0$, so the answer is $91$ after one division. The numbers of Bezout are $x = 0$ and $y = 1$.

### Exercises

Exercises 1, 2 and 4 are hand runs of the algorithm and its extended form, 3 and 5 to 7 prove basic properties of the gcd, 10 turns Bezout into a test for linear equations, and 8 and 9 are the longer proofs, on the worst case and on uniqueness of the prime factorization.

1. [10] Run Euclid's algorithm on $(544, 119)$ and on $(2024, 1024)$, and count the divisions.
2. [12] Find $\gcd(240, 46)$ and numbers $x$ and $y$ with $240x + 46y = \gcd(240, 46)$.
3. [14] Prove the key lemma: if $m = qn + r$ then $\gcd(m, n) = \gcd(n, r)$.
4. [14] Find the inverse of $17$ modulo $31$ and the inverse of $5$ modulo $12$.
5. [15] Prove that $\gcd(ka, kb) = k \gcd(a, b)$ for $k > 0$.
6. [M18] Prove that if $\gcd(a, b) = 1$ and $a \mid bc$ then $a \mid c$.
7. [M20] Prove that $\gcd(m, n) = 1$ and $\gcd(m, n') = 1$ imply $\gcd(m, nn') = 1$.
8. [M22] Prove that $\gcd(F_{k+1}, F_k) = 1$, and that the algorithm on them takes $k - 1$ divisions for $k \ge 2$.
9. [M25] Prove the uniqueness of the prime factorization by strong induction, using Euclid's lemma.
10. [M25] Prove that $mx + ny = c$ has an integer solution iff $\gcd(m, n) \mid c$, and find all solutions of $15x + 21y = 9$.

### Lean

The gcd of natural numbers in Lean is defined by Euclid's recursion, and the library proves that the result divides both numbers and is divisible by every common divisor. Bezout's identity is available with explicit coefficients, and a gcd such as that of $544$ and $119$ is computed by evaluation, which checks one case only.

### Notes and history

Euclid's algorithm is in Book VII of the *Elements*, written about 300 BC, and programs today still compute the greatest common divisor by the same plan of repeated division. TAOCP uses it as the first algorithm in Section 1.1, and in Section 1.2.1 it proves the extended form correct by the method of assertions at the arrows, which Chapter 8 teaches. The identity of Bezout is named after Bezout (1779), who proved it for polynomials; Bachet had it for integers in 1624. The theorem of Lame is the first analysis of the running time of an algorithm.
