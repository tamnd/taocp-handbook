---
title: Well ordering
sources: [Vel19, LLM18]
reads_with: [Vel19:6.4, LLM18:2.1, LLM18:5.1, LLM18:9.1]
requires: [P1.4, P1.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Well ordering

### Statement

Induction climbs from the bottom: it starts at the least case and works upward. Well ordering looks from the other side. If a statement fails somewhere, then there is a first place where it fails, and a first failure is a very strong thing to know, because everything below it is fine. To use this idea one must be sure that "the first" exists, and that is what the principle below guarantees for the natural numbers.

**Definition P1.5.12 (least element).** Let $S$ be a set of integers. An element $m \in S$ is a *least element* of $S$ if $m \le s$ for every $s \in S$. A least element is unique: if $m$ and $m'$ are both least, then $m \le m'$ and $m' \le m$, so $m = m'$.

The set $\{9, 4, 7\}$ has the least element $4$, and the set of the primes greater than $20$ has the least element $23$, since $21$ and $22$ are not prime. Some sets have none: the set $\{-1, -2, -3, \dots\}$ of the negative integers, since $-k - 1 < -k$, and the set $\{1/n : n \ge 1\}$, since $1/(n + 1) < 1/n$, although it has the lower bound $0$.

**Axiom or theorem (the well-ordering principle).** Every nonempty set of natural numbers has a least element.

Lean: `Nat.find` with `Nat.find_spec` and `Nat.find_min`; `WellFounded.min` and `Nat.lt_wfRel` state the same fact in the language of well-founded relations (Mathlib).

The principle fails for other sets. The set of integers has no least element, and the set of positive rationals has none either: for each $x > 0$ the number $x/2$ is positive and smaller.



**Theorem P1.5.13 (the three principles are equivalent).** Weak induction, strong induction and well ordering imply each other.

*Proof.* Weak induction implies strong induction (Section 1). Strong induction implies well ordering: let $S$ be a set of natural numbers with no least element, and let $P(n)$ be "$n \notin S$". Let $k$ be a natural number and assume $P(j)$ for all $j < k$. If $k \in S$, then $k$ is a least element, since no smaller number is in $S$, which contradicts the choice of $S$. So $k \notin S$. By strong induction $S$ has no element, that is, $S$ is empty. So a nonempty set has a least element. Well ordering implies weak induction: this is the proof of Chapter 4, Section 1. $\square$



**Definition P1.5.14 (the method of the least counterexample).** To prove $P(n)$ for all $n \ge a$ by well ordering, suppose it is false for some $n$. The set $C = \{n \ge a : P(n) \text{ is false}\}$ is nonempty, so it has a least element $m$. Show that $m$ cannot exist: either $P(m)$ is true after all, or a smaller element of $C$ exists.

**Example P1.5.15.** Claim: $n < 2^n$ for $n \ge 0$. Suppose it is false, and let $m$ be the least $n$ with $n \ge 2^n$. Since $0 < 1$, $m \ge 1$. The number $m - 1$ is smaller than $m$, so $m - 1 < 2^{m-1}$, which gives $m \le 2^{m-1}$. Then $2^m = 2 \cdot 2^{m-1} \ge 2m \ge m + 1 > m$, which contradicts $m \ge 2^m$.



**Theorem P1.5.16 (the division theorem).** Let $a$ and $b$ be integers with $b > 0$. There are unique integers $q$ and $r$ with $a = qb + r$ and $0 \le r < b$.

Lean: `Int.mul_ediv_add_emod : b * (a / b) + a % b = a`, with `Int.emod_nonneg` and `Int.emod_lt_of_pos` for the bounds on the remainder (Lean core).

*Proof of existence.* The set $S = \{a - qb : q \in \mathbb Z, a - qb \ge 0\}$ is nonempty: for $q = -|a|$ the number $a + |a| b \ge a + |a| \ge 0$. By well ordering $S$ has a least element $r = a - qb \ge 0$. If $r \ge b$, then $r - b = a - (q + 1)b$ is in $S$ and smaller than $r$, a contradiction. So $0 \le r < b$.

*Proof of uniqueness.* Let $a = qb + r = q'b + r'$ with $0 \le r, r' < b$. Then $(q - q')b = r' - r$, and $|r' - r| < b$. The multiple $(q - q')b$ of $b$ with absolute value less than $b$ is $0$. So $q = q'$ and $r = r'$. $\square$

The number $q$ is the *quotient* and $r$ is the *remainder*. For $a = -17$ and $b = 5$: $-17 = (-4) \cdot 5 + 3$, so $q = -4$ and $r = 3$, and the remainder is not negative. The numbers are $\lfloor a/b \rfloor$ and $a \bmod b$ in TAOCP (Section 1.2.4).

### Proof

The set $S$ in the proof of the division theorem is the set of all values $a - qb$ that are not negative, and the remainder is its least element. The same plan serves in many proofs: *define the set of numbers that have a property, show that it is not empty, take the least element, and show that a smaller one exists if the least element lacks a second property*.

The next theorem uses the plan on a loop: why does it stop?

**Theorem P1.5.17 (Euclid's algorithm ends).** Let $m$ and $n$ be natural numbers with $n > 0$. Consider the repeated step: let $r$ be the remainder of $m$ divided by $n$; if $r = 0$ stop; otherwise replace $(m, n)$ by $(n, r)$. The steps cannot go on forever.

*Proof.* The idea is to look at the sequence of second numbers, which decreases, and to apply well ordering to its set of values. Suppose the steps go on forever, with the values $n = n_0 > n_1 > n_2 > \cdots$ of the second number before each step. Each $n_{i+1}$ is a remainder of a division by $n_i$, so $0 < n_{i+1} < n_i$ (it is not $0$, since the algorithm did not stop). The set $\{n_0, n_1, \dots\}$ of natural numbers is nonempty, so it has a least element $n_t$. But $n_{t+1} < n_t$ is in the set, a contradiction. $\square$

The proof also gives a bound: the number of steps is at most $n$, since each step lowers the second number by at least $1$ and it stays positive. The bound is poor, and Section 3 gives a good one.

### Examples



**Example P1.5.18 ($\sqrt 2$ by least denominator).** Suppose $\sqrt 2$ is rational. Then the set $S$ of positive integers $q$ such that $q\sqrt 2$ is an integer is nonempty. Let $q$ be its least element and $p = q\sqrt 2$. Since $1 < \sqrt 2 < 2$, $q < p < 2q$. Let $q' = p - q$. Then $0 < q' < q$, and $q'\sqrt 2 = p\sqrt 2 - q\sqrt 2 = 2q - p$ is an integer. So $q' \in S$ is smaller than $q$, a contradiction. This is a proof without the notion of lowest terms.

**Example P1.5.19 (a greatest element).** Claim: a nonempty set $S$ of natural numbers with an upper bound $B$ has a greatest element. The set $T = \{B - s : s \in S\}$ is a nonempty set of natural numbers, so it has a least element $B - s^*$. Then $s^*$ is the greatest element of $S$, since $B - s^* \le B - s$ gives $s \le s^*$ for every $s \in S$.

**Example P1.5.20 (the number of digits).** For each integer $n \ge 1$ the set of $m$ with $10^m > n$ is nonempty, so it has a least element $d$, and $10^{d-1} \le n < 10^d$. This $d$ is the number of digits of $n$ in base $10$. For $n = 2023$ it is $4$, and for $n = 10^6$ it is $7$.

### Exercises

Exercises 1 and 2 test the definitions, 3, 6, 7 and 10 use the least counterexample, 4, 5 and 8 fill in parts of the theorems, and 9 asks for a faster bound on Euclid's algorithm than the one in the text.

1. [10] Find a nonempty set of integers with no least element, and a nonempty set of rational numbers with no least element, and a set of positive rationals bounded below with no least element.
2. [12] Find the quotient and remainder of the division of $a$ by $b$ for $(a, b) = (100, 7)$, $(-100, 7)$, $(0, 5)$ and $(3, 5)$.
3. [14] Prove by the method of the least counterexample that $n < 2^n$ for $n \ge 0$.
4. [15] Prove the uniqueness of the quotient and the remainder in the division theorem, and show by an example that uniqueness fails if the condition $0 \le r < b$ is replaced by $|r| < b$.
5. [15] Prove that strong induction implies the well-ordering principle.
6. [M18] Prove that there is no integer $n$ with $0 < n < 1$, by well ordering.
7. [M20] Prove by well ordering that $\sqrt 3$ is irrational, with the set of positive integers $q$ such that $q\sqrt 3$ is an integer.
8. [M20] Prove that every nonempty set of natural numbers that has an upper bound has a greatest element.
9. [M22] Let the steps of Euclid's algorithm on $(m, n)$ with $m \ge n > 0$ be run. Prove that the remainders $r_1, r_2, \dots$ strictly decrease, and that the second number is halved at least every two steps: $r_{i+2} < r_i / 2$.
10. [M25] Let $S$ be a set of natural numbers with $0 \in S$, and with $k + 1 \in S$ whenever all of $0, \dots, k \in S$. Prove by well ordering that $S$ is the set of all natural numbers.

### Lean

Given a decidable property and a proof that some number has it, Lean returns the least such number, together with the two facts on which every least-counterexample proof rests: it has the property, and no smaller number does. The division theorem is in the core library.

### Notes and history

The well-ordering principle was an axiom in early treatments of the integers and a theorem in the treatment of Peano; the proof of the equivalence above is in many books. The method of the least counterexample is *infinite descent* in the form of Fermat, who used it for number theory around 1640. Euclid's *Elements*, Book VII, gives the algorithm for the greatest common divisor by repeated subtraction. TAOCP Section 1.1 argues that Algorithm E ends because the second number decreases at each step, which is the theorem above.
