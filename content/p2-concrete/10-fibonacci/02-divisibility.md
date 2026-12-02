---
title: Divisibility of the Fibonacci numbers
sources: [GKP94, Knu97]
reads_with: [GKP94:6.6]
requires: [P1, P2.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Divisibility of the Fibonacci numbers

### Statement

Which Fibonacci numbers divide which? The indices decide: the gcd of two Fibonacci numbers is the Fibonacci number of the gcd of the indices. The same tools give the periodicity modulo $m$ and Lamé's theorem on the worst case of Euclid's algorithm. Two lemmas come first: neighbouring Fibonacci numbers are coprime, and $F_m$ divides $F_{km}$.

**Lemma P2.10.18 (consecutive numbers are coprime).** For every $n \ge 0$, $\gcd(F_n, F_{n+1}) = 1$.

Lean: Mathlib `Nat.fib_coprime_fib_succ` (proved in Mathlib).

*Proof.* Cassini's identity gives $F_{n+1}F_{n-1} - F_n^2 = \pm1$ for $n \ge 1$, so a common divisor of $F_n$ and $F_{n+1}$ divides $1$. For $n = 0$, $\gcd(0, 1) = 1$. $\square$

**Lemma P2.10.19 (multiples of the index).** For all integers $m \ge 1$ and $k \ge 0$, $F_m$ divides $F_{km}$.

Lean: Mathlib `Nat.fib_dvd`, and `Int.fib_dvd` for integer indices (proved in Mathlib).

*Proof.* Induction on $k$ with the addition law. The claim holds for $k = 0$, since $F_0 = 0$, and for $k = 1$. Let $k \ge 1$ and suppose $F_m \mid F_{km}$. The addition law with $km$ and $m$ in the places of $m$ and $n$ gives $F_{(k+1)m} = F_{km}F_{m+1} + F_{km-1}F_m$. Both terms are divisible by $F_m$. $\square$

**Example P2.10.20.** $F_4 = 3$ divides $F_8 = 21$ and $F_{12} = 144$, and $F_6 = 8$ divides $F_{12} = 144$ and $F_{18} = 2584 = 8 \cdot 323$.

The lemmas let Euclid's algorithm on the indices be followed step by step.

**Theorem P2.10.21 (the gcd law, TAOCP eq. 1.2.8(7)).** For all integers $m, n \ge 0$,
$$\gcd(F_m, F_n) = F_{\gcd(m, n)}.$$

Lean: Mathlib `Nat.fib_gcd` (proved in Mathlib).

*Proof.* One step of Euclid's algorithm on the indices, from $(m, n)$ to $(n, m \bmod n)$, leaves $\gcd(F_m, F_n)$ unchanged, and the algorithm ends at $(g, 0)$ with $g = \gcd(m, n)$, where both sides equal $F_g$. If one index is $0$, say $n = 0$, both sides are $F_m$, because $\gcd(F_m, 0) = F_m$ and $\gcd(m, 0) = m$. Let $m, n \ge 1$. Both sides are symmetric in $m$ and $n$, so let $m \ge n$. Let $m = qn + r$ with $0 \le r < n$. Then $q \ge 1$, since $m \ge n$. By the addition law, $F_m = F_{qn + r} = F_{qn}F_{r+1} + F_{qn-1}F_r$. By the lemma, $F_n \mid F_{qn}$. So
$$\gcd(F_m, F_n) = \gcd(F_{qn-1}F_r, F_n),$$
since $F_m$ differs from $F_{qn-1}F_r$ by a multiple of $F_n$. Now $F_{qn-1}$ is coprime to $F_{qn}$ by the first lemma, and $F_n$ divides $F_{qn}$, so $F_{qn-1}$ is coprime to $F_n$. A factor that is coprime to $F_n$ does not change the gcd with $F_n$, so $\gcd(F_{qn-1}F_r, F_n) = \gcd(F_r, F_n)$. So $\gcd(F_m, F_n) = \gcd(F_n, F_r)$ with $r = m \bmod n$. The pair $(n, r)$ again has its first index at least its second, and its sum $n + r$ is less than $m + n$. By induction on the sum of the indices, this equals $F_{\gcd(n, r)} = F_{\gcd(m, n)}$, where the last step uses the base case $r = 0$: $\gcd(F_n, F_0) = F_n = F_{\gcd(n, 0)}$. $\square$

**Example P2.10.22.** $\gcd(F_{12}, F_{18}) = \gcd(144, 2584) = 8 = F_6$, and $\gcd(12, 18) = 6$. Also $\gcd(F_{24}, F_{36}) = \gcd(46368, 14930352) = 144 = F_{12}$, and $\gcd(24, 36) = 12$.

The gcd law turns divisibility of values into divisibility of indices, except at the start, where $F_1 = F_2 = 1$. It also limits when a Fibonacci number can be prime.

**Corollary P2.10.23 (divisibility).** For $m \ge 3$ and $n \ge 1$, $F_m \mid F_n$ if and only if $m \mid n$. For every $n \ge 1$, $\gcd(F_n, F_{n+2}) = 1$. If $F_n$ is prime with $n \ge 5$, then $n$ is prime. So $F_n$ is composite for every composite $n \ge 5$.

Lean: not stated.

*Proof.* If $m \mid n$ then $F_m \mid F_n$ by the lemma. If $F_m \mid F_n$, then $\gcd(F_m, F_n) = F_m$, so $F_{\gcd(m, n)} = F_m$. For $m \ge 3$ the sequence is strictly increasing from $F_2$ on and $F_m \ge 2$, so $F_g = F_m$ with $g \le m$ implies $g = m$, and $g = \gcd(m, n)$ gives $m \mid n$. For the second claim, $\gcd(n, n+2)$ is $1$ or $2$ and $F_1 = F_2 = 1$. For the third, let $n \ge 5$ be composite, $n \ne 4$. Then $n$ has a divisor $d$ with $3 \le d < n$: write $n = ab$ with $2 \le a \le b$, and take $d = b$, which is at least $3$ since $n \ge 5$. By the lemma $F_d \mid F_n$, and $2 \le F_d < F_n$. So $F_n$ is composite. Only $n = 4$ has no such divisor, and $F_4 = 3$ is prime. $\square$

**Example P2.10.24.** The condition is necessary but not sufficient: the index $n = 19$ is prime and $F_{19} = 4181 = 37 \cdot 113$ is not. The first primes among the Fibonacci numbers are $F_3 = 2$, $F_4 = 3$, $F_5 = 5$, $F_7 = 13$, $F_{11} = 89$ and $F_{13} = 233$.

Modulo $m$ the residues must repeat, and the repetition begins at the very start because the recurrence can be run backwards.

**Theorem P2.10.25 (periodicity modulo $m$).** Let $m \ge 1$. The sequence $F_n \bmod m$ is purely periodic. Let $\pi(m)$ be its least period. For $m \ge 2$ there is a least index $\alpha(m) \ge 1$ with $m \mid F_{\alpha(m)}$, and $m \mid F_n$ if and only if $\alpha(m) \mid n$. Also $\alpha(m) \mid \pi(m)$.

Lean: not stated.

*Proof.* The step on pairs of residues can be undone, so no pair lies outside the cycle. Look at the pairs $(F_n \bmod m, F_{n+1} \bmod m)$. There are $m^2$ possible pairs. The map $(a, b) \mapsto (b, a + b)$ on pairs modulo $m$ is a bijection, with inverse $(b, c) \mapsto (c - b, b)$. A bijection on a finite set has no pre-period: the orbit of $(0, 1)$ returns to $(0, 1)$. So the sequence is purely periodic with a period at most $m^2$. In the period, $F_0 \equiv 0$ comes back, so $m \mid F_{\pi(m)}$ and $\alpha(m) \le \pi(m)$ exists. If $m \mid F_n$ and $m \mid F_{\alpha}$ with $\alpha = \alpha(m)$, then $m \mid \gcd(F_n, F_\alpha) = F_{\gcd(n, \alpha)}$ by the gcd law. By the minimality of $\alpha$, $\gcd(n, \alpha) \ge \alpha$, so $\alpha \mid n$. The other direction follows from the lemma on multiples. With $n = \pi(m)$ it gives $\alpha \mid \pi(m)$. $\square$

**Example P2.10.26.** The values for $2 \le m \le 12$ are
$$\begin{array}{c|ccccccccccc} m & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 & 11 & 12 \\ \hline \alpha(m) & 3 & 4 & 6 & 5 & 12 & 8 & 6 & 12 & 15 & 10 & 12 \\ \pi(m) & 3 & 8 & 6 & 20 & 24 & 16 & 12 & 24 & 60 & 10 & 24 \end{array}$$
For $m = 5$ the sequence $F_n \bmod 5$ is $0, 1, 1, 2, 3, 0, 3, 3, 1, 4, 0, 4, 4, 3, 2, 0, 2, 2, 4, 1$ and then it repeats, with the period $20$ and the zeros at the multiples of $5$. For $m = 10$ the period is $60$, which is why the last digits of the Fibonacci numbers repeat every $60$ terms.

Fibonacci numbers also measure Euclid's algorithm: many divisions force large numbers, and the slowest case has every quotient equal to $1$.

**Theorem P2.10.27 (Lamé).** Let $a > b \ge 1$ be integers, and suppose that Euclid's algorithm on $(a, b)$ makes exactly $n$ divisions, the last one with remainder $0$. Then $b \ge F_{n+1}$ and $a \ge F_{n+2}$.

Lean: not stated.

*Proof.* Induct on $n$; the first division reduces $(a, b)$ to $(b, r)$. For $n = 1$, $b \mid a$ and $a > b \ge 1$, so $b \ge 1 = F_2$ and $a \ge 2 = F_3$. Let $n \ge 2$. The first division gives $a = qb + r$ with $q \ge 1$ and $0 < r < b$, since $n \ge 2$ means the first remainder is not $0$. The algorithm on $(b, r)$ makes $n - 1$ divisions. By the induction hypothesis $r \ge F_n$ and $b \ge F_{n+1}$. Then $a = qb + r \ge b + r \ge F_{n+1} + F_n = F_{n+2}$. $\square$

**Example P2.10.28.** Euclid's algorithm on $(F_{n+2}, F_{n+1})$ takes exactly $n$ divisions for $n \ge 1$, so the bound is sharp. For $(89, 55)$ the divisions are $89 = 1 \cdot 55 + 34$, $55 = 1 \cdot 34 + 21$, $34 = 1 \cdot 21 + 13$, $21 = 1 \cdot 13 + 8$, $13 = 1 \cdot 8 + 5$, $8 = 1 \cdot 5 + 3$, $5 = 1 \cdot 3 + 2$, $3 = 1 \cdot 2 + 1$ and $2 = 2 \cdot 1 + 0$. That is $9$ divisions, and $F_{11} = 89$ gives $n = 9$. Every quotient but the last is $1$, which is the slowest possible case.

### Proof

Cassini's identity gives the coprimality, the addition law the multiples, and the steps of Euclid's algorithm the gcd law, which is Euclid's algorithm on the indices run beside Euclid's algorithm on the values. The periodicity uses that the pair map is a bijection. Lamé's theorem is the same picture from the other side: the pair shrinks slowest when all quotients are $1$, and then it consists of Fibonacci numbers.

### Examples

**Example P2.10.29.** Is $F_{100}$ divisible by $F_{20}$? Yes, since $20 \mid 100$. And $\gcd(F_{100}, F_{75}) = F_{25} = 75025$.

**Example P2.10.30.** Every $F_n$ with $3 \mid n$ is even, since $F_3 = 2$ divides it. The even Fibonacci numbers are $F_0, F_3, F_6, \dots = 0, 2, 8, 34, 144, \dots$. Likewise $F_n$ is divisible by $5$ exactly when $5 \mid n$, and $F_n$ is divisible by $13$ exactly when $7 \mid n$, since $F_7 = 13$.

### Exercises

Exercises 1, 6 and 8 check the theorems on small cases. Exercises 2, 4 and 7 use the gcd law to find the Fibonacci numbers divisible by a given $m$, and exercise 3 asks for a proof that avoids it. Exercise 5 tests the sharpness of Lamé's theorem, and exercise 9 is a Cassini-type identity with a second index.

1. [10] Find $\gcd(F_{24}, F_{36})$ with the gcd law, and check it by the values $F_{24} = 46368$ and $F_{36} = 14930352$.
2. [M15] Prove that $F_n$ is even if and only if $3 \mid n$, and that $F_n$ is divisible by $4$ if and only if $6 \mid n$.
3. [M20] Prove that $F_m \mid F_n$ implies $m \mid n$ for $m \ge 3$ with a direct argument on the least positive residue of $n$ modulo $m$, without the gcd law.
4. [M20] Prove that $\gcd(F_n, F_{n-1} + F_{n+1})$ is $2$ if $3 \mid n$ and $1$ otherwise.
5. [M20] Show that Euclid's algorithm on $(F_{n+1}, F_n)$, with $n \ge 2$, makes $n - 1$ divisions.
6. [15] Find the period of $F_n \bmod m$ for $m = 2, 3, 4$ and $10$, and show that it is a multiple of $\alpha(m)$ in each case.
7. [M15] Prove that $5 \mid F_n$ if and only if $5 \mid n$.
8. [10] Find $\gcd(F_n, F_{n+2})$ for all $n \ge 1$.
9. [M25] Prove Catalan's identity $F_n^2 - F_{n-r}F_{n+r} = (-1)^{n-r}F_r^2$ for $0 \le r \le n$.

### Lean

Mathlib proves that consecutive Fibonacci numbers are coprime, the gcd law, and the divisibility of $F_{km}$ by $F_m$, also for integer indices. The periodicity modulo $m$ and Lamé's theorem are not stated there in this form.

### Notes and history

Lucas proved the gcd law in 1876, and the theorem of Lamé is from 1844, the first use of the Fibonacci numbers in the analysis of an algorithm. Lagrange noted in 1774 that the Fibonacci numbers repeat modulo $m$, and the period carries the name of Leonardo of Pisa in the later literature. The question whether infinitely many Fibonacci numbers are prime is open.

TAOCP states the gcd law as eq. 1.2.8(7), and it proves it in Theorem 1.2.8A with two lemmas, eqs. 1.2.8(8) and 1.2.8(9). The proof here follows the steps of Euclid's algorithm and does not use the steps of the book. The exercises of 1.2.8 on Lamé's theorem and on the period are in X1.
