---
title: The theorems of Fermat, Euler and Wilson
sources: [GKP94, Knu97]
reads_with: [GKP94:4.8, GKP94:4.9]
requires: [P1, P2.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The theorems of Fermat, Euler and Wilson

### Statement

Powers modulo $m$ are periodic, because there are only $m$ residue classes, and the question is how long the period is. For a prime modulus Fermat's theorem answers it; it is Theorem 1.2.4F of TAOCP. For any modulus, Euler's theorem answers it with Euler's function $\varphi$ in place of $p - 1$. Wilson's theorem is about products instead of powers: it computes $(p - 1)! \bmod p$ and characterizes the primes by the result. All three rest on one idea: multiplication by a number coprime to $m$ permutes the residue classes that are coprime to $m$, so the product of the classes does not change.

**Theorem P2.5.64 (Fermat's theorem).** Let $p$ be prime. For each integer $a$,
$$a^p \equiv a \pmod{p}.$$
If $p \nmid a$, then also $a^{p-1} \equiv 1 \pmod{p}$.

Lean: `ZMod.pow_card` (the form $x^p = x$ in `ZMod p`) and `Int.ModEq.pow_card_sub_one_eq_one` in Mathlib.

The first proof below is the one of TAOCP, by eqs. 1.2.4(6) to 1.2.4(8), and uses the permutation idea. The second counts strings of letters and shows why a prime length matters.

*Proof.* See the proof section. $\square$

For a general modulus the residue classes coprime to $m$ must be counted, and the count has a name.

**Definition P2.5.65 (Euler's function).** For $n \ge 1$, $\varphi(n)$ is the number of integers $k$ with $1 \le k \le n$ and $k \perp n$.

**Example P2.5.66.** The integers in $\{1, \dots, 12\}$ that are coprime to $12$ are $1, 5, 7, 11$. So $\varphi(12) = 4$. For a prime $p$, each of $1, \dots, p - 1$ is coprime to $p$, and $p$ is not, so $\varphi(p) = p - 1$.

**Example P2.5.67.** The first values are
$$\varphi(1), \dots, \varphi(12) = 1, 1, 2, 2, 4, 2, 6, 4, 6, 4, 10, 4.$$
Here $\varphi(1) = 1$, because $\gcd(1, 1) = 1$. The values are even from $n = 3$ on, since $k \perp n$ exactly when $n - k \perp n$, and the two numbers $k$ and $n - k$ are different unless $n = 2k$, a case with $\gcd(k, n) = k > 1$ for $n > 2$.

A formula for $\varphi$ comes in two steps: prime powers, where only multiples of $p$ are excluded, and then products of coprime numbers.

**Lemma P2.5.68 (prime powers).** For a prime $p$ and $e \ge 1$, $\varphi(p^e) = p^e - p^{e-1} = p^{e-1}(p - 1)$.

Lean: `Nat.totient_prime_pow` and `Nat.totient_prime` in Mathlib.

*Proof.* A number $k$ fails to be coprime to $p^e$ exactly when $p \mid k$. In $\{1, \dots, p^e\}$ there are $p^{e-1}$ multiples of $p$. $\square$

**Theorem P2.5.69 (multiplicativity of $\varphi$).** If $m \perp n$, then $\varphi(mn) = \varphi(m)\varphi(n)$. Hence
$$\varphi(n) = \prod_{p \mid n} p^{e_p - 1}(p - 1) = n \prod_{p \mid n} \left(1 - \frac{1}{p}\right), \qquad n = \prod_p p^{e_p}.$$

Lean: `Nat.totient_mul` and `Nat.totient_eq_prod_factorization` in Mathlib.

The idea is the Chinese remainder theorem: a class modulo $mn$ is a pair of classes modulo $m$ and $n$, and being coprime to $mn$ is being coprime to both.

*Proof.* See the proof section. $\square$

A second property of $\varphi$ comes from sorting $1, \dots, n$ by their gcd with $n$.

**Theorem P2.5.70 (the divisor sum of $\varphi$).** For each $n \ge 1$,
$$\sum_{d \mid n} \varphi(d) = n,$$
where the sum runs over the positive divisors $d$ of $n$.

Lean: `Nat.sum_totient` in Mathlib.

*Proof.* See the proof section. $\square$

Euler's theorem repeats the first proof of Fermat with the coprime classes in place of $1, \dots, p - 1$.

**Theorem P2.5.71 (Euler's theorem).** If $a \perp m$, then $a^{\varphi(m)} \equiv 1 \pmod{m}$.

Lean: `Nat.ModEq.pow_totient` and `ZMod.pow_totient` in Mathlib.

*Proof.* See the proof section. $\square$

Wilson's theorem computes the product of all nonzero classes modulo $p$ by pairing each class with its inverse.

**Theorem P2.5.72 (Wilson's theorem).** An integer $n \ge 2$ is prime if and only if $(n - 1)! \equiv -1 \pmod{n}$.

Lean: `ZMod.wilsons_lemma` (one direction) and `Nat.prime_iff_fac_equiv_neg_one` (both) in Mathlib.

*Proof.* See the proof section. $\square$

### Proof

**Fermat, first proof.** Multiplying $1, 2, \dots, p - 1$ by $a$ rearranges them modulo $p$, so the two products agree up to the factor $a^{p-1}$. Let $p \nmid a$. Consider the $p - 1$ numbers
$$a \bmod p, \quad 2a \bmod p, \quad \dots, \quad (p - 1)a \bmod p.$$
None of them is $0$: $p \mid ka$ with $p \nmid a$ would give $p \mid k$ by Euclid's lemma, but $0 < k < p$. No two are equal: $ka \equiv la$ gives $k \equiv l$ by Law B, since $a \perp p$, and two numbers in $\{1, \dots, p - 1\}$ that are congruent modulo $p$ are equal. So the list holds $p - 1$ different values in $\{1, \dots, p - 1\}$. It is a permutation of $1, 2, \dots, p - 1$. Multiply the list (Law A):
$$a \cdot 2a \cdots (p - 1)a \equiv 1 \cdot 2 \cdots (p - 1) \pmod{p}, \qquad \text{that is} \qquad a^{p-1}(p - 1)! \equiv (p - 1)! \pmod{p}.$$
The number $(p - 1)!$ is coprime to $p$, since no factor of it has the factor $p$. Law B cancels it: $a^{p-1} \equiv 1$. Multiply by $a$ to get $a^p \equiv a$. If $p \mid a$, then both sides of $a^p \equiv a$ are $\equiv 0$.

**Fermat, second proof.** Count strings under rotation: the rotations of a string that is not constant are all different, so these strings come in groups of size $p$. Let $a \ge 1$, and think of $a$ as the size of an alphabet. There are $a^p$ strings of length $p$. Of these, $a$ strings are constant, such as $xx \cdots x$. Call two strings equivalent when one is a cyclic shift of the other. Let $s$ be a string that is not constant, and let $d$ be the least positive shift that maps $s$ to itself. The shift by $p$ maps $s$ to itself. The shifts that fix $s$ are closed under sums and differences, so by Bézout the shift by $\gcd(d, p)$ also fixes $s$. Hence $d \mid p$. Since $p$ is prime, $d = 1$ or $d = p$. If $d = 1$, then $s$ is constant. So $d = p$, and the $p$ shifts of $s$ are all different. So the strings that are not constant fall into classes of exactly $p$ strings each, and
$$p \mid a^p - a.$$
This proves the theorem for $a \ge 1$. For $a = 0$ it is clear. For $a < 0$, use $a \equiv a + kp \pmod p$ with $a + kp \ge 1$, and Law A.

**Multiplicativity of $\varphi$.** Let $m \perp n$. By the Chinese remainder theorem of Section 5.3, the map
$$x \bmod mn \;\mapsto\; (x \bmod m, \; x \bmod n)$$
is a one to one correspondence between the $mn$ classes modulo $mn$ and the $mn$ pairs of classes. A number $x$ is coprime to $mn$ if and only if it is coprime to $m$ and to $n$, since a prime divides $mn$ only if it divides $m$ or $n$. Also $x \perp m$ depends only on $x \bmod m$, since $\gcd(x, m) = \gcd(x \bmod m, m)$. So the correspondence maps the classes coprime to $mn$ onto the pairs of a class coprime to $m$ and a class coprime to $n$. There are $\varphi(m)\varphi(n)$ such pairs. The product formula follows from the lemma on prime powers: the prime powers $p^{e_p}$ of $n$ are pairwise coprime.

**The divisor sum.** Each class of numbers with the same gcd has the size of some $\varphi$. Sort the $n$ numbers $k \in \{1, \dots, n\}$ by the value of $\gcd(k, n)$. For a divisor $g$ of $n$, the numbers $k$ with $\gcd(k, n) = g$ are $k = g j$ with $1 \le j \le n/g$ and $\gcd(j, n/g) = 1$, by the rule $\gcd(gj, g \cdot n/g) = g \gcd(j, n/g)$ (Exercise 4 of Section 5.1). There are $\varphi(n/g)$ of them. So $n = \sum_{g \mid n} \varphi(n/g)$. As $g$ runs over the divisors of $n$, so does $d = n/g$.

**Euler's theorem.** Let $r_1, \dots, r_{\varphi(m)}$ be the numbers in $\{1, \dots, m\}$ that are coprime to $m$. The numbers $a r_i \bmod m$ are coprime to $m$, since $a$ and $r_i$ are. They are different, by Law B. So they are the $r_i$ in another order. Multiply them all:
$$a^{\varphi(m)} r_1 \cdots r_{\varphi(m)} \equiv r_1 \cdots r_{\varphi(m)} \pmod{m}.$$
The product of the $r_i$ is coprime to $m$, and Law B cancels it. For a prime $m = p$ this is the first proof of Fermat again, since $\varphi(p) = p - 1$.

**Wilson's theorem.** Pair each class with its inverse; only the classes that are their own inverse have no partner. Let $p$ be prime. For $p = 2$, $1! = 1 \equiv -1$. Let $p \ge 3$. Each $a$ in $\{1, \dots, p - 1\}$ has an inverse $a'$ in the same set (Section 5.3). The inverse is $a$ itself exactly when $a^2 \equiv 1$, that is $p \mid (a - 1)(a + 1)$. By Euclid's lemma this means $a = 1$ or $a = p - 1$. So the numbers $2, \dots, p - 2$ fall into pairs $\{a, a'\}$ with $a a' \equiv 1$, and their product is $\equiv 1$. Hence $(p - 1)! \equiv 1 \cdot 1 \cdot (p - 1) \equiv -1$.

For the other direction, let $n \ge 2$ be composite, with a divisor $d$ and $1 < d < n$. Then $d \mid (n - 1)!$, since $d \le n - 1$. If $(n - 1)! \equiv -1 \pmod{n}$, then $d \mid (n - 1)! + 1$, and so $d \mid 1$, which is false. So the congruence fails for each composite $n$.

### Examples

**Example P2.5.73.** The permutation of the first proof, for $p = 13$ and $a = 5$. The numbers $5k \bmod 13$ for $k = 1, \dots, 12$ are
$$5, 10, 2, 7, 12, 4, 9, 1, 6, 11, 3, 8,$$
each of $1, \dots, 12$ once. So $5^{12} \equiv 1 \pmod{13}$, and indeed $a^{12} \equiv 1 \pmod{13}$ for each $a$ from $1$ to $12$.

**Example P2.5.74.** Fermat's theorem reduces large exponents. To find $2^{1000} \bmod 13$, use $2^{12} \equiv 1$ and $1000 = 83 \cdot 12 + 4$: $2^{1000} = (2^{12})^{83} \cdot 2^4 \equiv 16 \equiv 3 \pmod{13}$. In general $a^n \equiv a^{n \bmod (p-1)} \pmod p$ for $p \nmid a$.

**Example P2.5.75.** Euler's function by the product formula. $360 = 2^3 \cdot 3^2 \cdot 5$, so
$$\varphi(360) = 360 \cdot \frac{1}{2} \cdot \frac{2}{3} \cdot \frac{4}{5} = 96 = (2^2 \cdot 1)(3 \cdot 2)(4).$$
Euler's theorem then gives the last three digits of a power. Since $\varphi(1000) = 1000 \cdot \frac12 \cdot \frac45 = 400$ and $3 \perp 1000$, $3^{2026} \equiv 3^{26} \pmod{1000}$. The value of $3^{26} \bmod 1000$ is $329$, so $3^{2026}$ ends in the digits $329$.

**Example P2.5.76.** The divisor sum for $n = 12$. Write the fractions $k/12$ for $k = 1, \dots, 12$ in lowest terms:
$$\tfrac{1}{12}, \tfrac16, \tfrac14, \tfrac13, \tfrac{5}{12}, \tfrac12, \tfrac{7}{12}, \tfrac23, \tfrac34, \tfrac56, \tfrac{11}{12}, \tfrac11.$$
The denominators are divisors of $12$, and the denominator $d$ appears with the $\varphi(d)$ numerators coprime to $d$. The counts for $d = 1, 2, 3, 4, 6, 12$ are $1, 1, 2, 2, 2, 4$, and their sum is $12$. This is the proof of the theorem, seen on one case.

**Example P2.5.77.** Wilson's pairs for $p = 13$. The inverses modulo $13$ pair the numbers $2, \dots, 11$ as
$$\{2, 7\}, \; \{3, 9\}, \; \{4, 10\}, \; \{5, 8\}, \; \{6, 11\},$$
with products $14, 27, 40, 40, 66$, all $\equiv 1 \pmod{13}$. So $12! \equiv 1 \cdot 12 \equiv -1 \pmod{13}$. For $p = 11$: $10! = 3628800 = 329890 \cdot 11 + 10$, and $10 \equiv -1$.

**Example P2.5.78.** Fermat's theorem does not decide primality. The composite number $341 = 11 \cdot 31$ satisfies $2^{340} \equiv 1 \pmod{341}$. But $3^{340} \equiv 56 \pmod{341}$, so the base $3$ shows that $341$ is not prime. Some composite numbers pass the test for each base coprime to them; Exercise 4 below gives one.

### Exercises

Exercises 1 and 2 compute with the product formula and Fermat's theorem; Exercises 3 and 7 do so with composite moduli. Exercise 4 explores the failure in Example P2.5.78. Exercises 5 and 8 are about $\varphi$ itself, and Exercise 6 is a Wilson-type computation.

1. [10] Compute $\varphi(1000)$, $\varphi(1001)$ and $\varphi(1024)$.
2. [12] Find $3^{1000} \bmod 7$ and $3^{1000} \bmod 13$.
3. [M18] Find the last two decimal digits of $7^{2026}$.
4. [M20] Let $n = 1105 = 5 \cdot 13 \cdot 17$. Prove that $a^{1104} \equiv 1 \pmod{1105}$ for each $a \perp 1105$, although $1105$ is not prime.
5. [M20] Find all $n$ with $\varphi(n) = 12$.
6. [M22] Prove that $(p - 2)! \equiv 1 \pmod{p}$ for each prime $p$. Then find $50! \bmod 53$.
7. [M23] Prove that $a^{13} \equiv a \pmod{2730}$ for each integer $a$.
8. [M24] Prove that for $n \ge 2$ the sum of the numbers $k$ with $1 \le k \le n$ and $k \perp n$ is $n\varphi(n)/2$.

### Lean

Mathlib counts the integers $a < n$ with $a \perp n$, where the text counts $1 \le k \le n$. For $n \ge 1$ the two counts agree, since $0 \perp n$ only for $n = 1$, and then the text counts $k = 1$ in its place. The library proves the values at primes and prime powers, multiplicativity, the product formula and the divisor sum.

Fermat's theorem is proved in the ring of residue classes modulo $p$, as $x^p = x$, and in the integers as $a^{p-1} \equiv 1$. Euler's theorem exists in both settings, and Wilson's theorem is proved in both directions. Theorem 1.2.4F is an instance of the library theorem for $x^p = x$.

### Notes and history

Fermat stated his theorem in a letter of 1640 without proof. Euler gave the first published proofs, in the 1730s and 1740s, and in 1763 the general theorem with the function $\varphi$, whose name is Gauss's. The second proof above, by counting strings, is a standard proof of combinatorics; it shows why the prime $p$ matters, since a string of prime length has no period between $1$ and $p$. Wilson's theorem was announced by Edward Waring in 1770 as a result of his student John Wilson. Lagrange gave the first proof in 1771, together with the converse.

In TAOCP, Theorem 1.2.4F and its proof come with eqs. 1.2.4(6) to 1.2.4(8), and the first proof above follows that route. It returns in Section 3.2.1.2 on random number generators, and in Section 4.5.4 as the base of primality tests. Section 4.6.3 computes large powers, and Euler's theorem reduces the exponent modulo $\varphi(m)$.

The table lists the results of TAOCP Section 1.2 proved in this chapter.

| TAOCP 1.2 | Result of P2 |
|---|---|
| 1.2.1, Algorithm E (extended Euclid) | Algorithm P2.5.12, Theorem P2.5.11 |
| 1.2.4 eq. 5 | Definition P2.5.44, Lemma P2.5.47 |
| 1.2.4 Law A | Theorem P2.5.49 |
| 1.2.4 Law B | Theorem P2.5.50 |
| 1.2.4 Law C | Theorem P2.5.51 |
| 1.2.4 Law D | Theorem P2.5.52 |
| 1.2.4 Theorem F and eqs. 6 to 8 | Theorem P2.5.64 |
| 1.2.5 eq. 8 | Theorem P2.5.37, Corollary P2.5.38 |
| 1.2.8 eqs. 7 to 9 | Lemma P2.5.9, Algorithm P2.5.10 |
