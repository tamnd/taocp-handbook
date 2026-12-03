---
title: The Chinese remainder theorem
sources: [Sho09, GaGe13, Knu97b]
reads_with: [Sho09:2, GaGe13:5]
requires: [P1, P2.5, P6.1, P6.3, P6.4, P6.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The Chinese remainder theorem

### Statement

A residue modulo $15$ carries exactly the information of a residue modulo $3$ together with a residue modulo $5$: from $x \bmod 15$ one reads off both, and from the pair one can rebuild $x \bmod 15$. Sums and products can be done on the pair, componentwise, and each component is a smaller computation. This is the Chinese remainder theorem, and its two uses are the reason for this section. A computation modulo a large number $M$ can be split into computations modulo the factors of $M$, and a computation with integers too large for a word can be carried out modulo several word-sized numbers and assembled at the end.

The theorem is stated for a Euclidean domain, because the proof needs only the Bezout identity, and then it holds for the integers and for polynomials over a field at the same time. Throughout this section $R$ is a Euclidean domain, so that Euclid's algorithm computes the gcd and the Bezout coefficients (Theorem P6.3.93 and Algorithm P6.4.7), and $x \equiv y \pmod m$ means $m \mid x - y$. Two elements are coprime when their gcd is a unit, which by Bezout means that $sa + tb = 1$ for some $s, t \in R$.

**Definition P6.5.21 (pairwise coprime).** Elements $m_1, \dots, m_k$ of $R$, all nonzero, are pairwise coprime when $m_i$ and $m_j$ are coprime for all $i \ne j$. Their product is $M = m_1 \cdots m_k$.

**Example P6.5.22 (three primes).** The integers $5, 7, 11$ are pairwise coprime, and $M = 385$. In $\mathbb{Q}[x]$ the polynomials $x - 1$, $x - 2$ and $x^2 + 1$ are pairwise coprime: $x^2 + 1$ has no root in $\mathbb{Q}$, so it is prime to each linear polynomial, and two different linear polynomials are prime to each other.

**Example P6.5.23 (a failure).** The integers $12$ and $18$ are not coprime, $\gcd(12, 18) = 6$, and $4, 9, 25$ are pairwise coprime while $4, 6, 9$ are not even though $\gcd(4, 6, 9) = 1$. The moduli must be coprime two at a time, not merely jointly.

The proof of the theorem constructs, for each $i$, an element that is $1$ modulo $m_i$ and $0$ modulo all the others. The construction needs the following three facts about coprime elements, all consequences of the Bezout identity.

**Lemma P6.5.24 (coprime elements).** Let $a, b, c, d \in R$.
1. If $a$ is coprime to $b$ and to $c$, then $a$ is coprime to $bc$.
2. If $a \mid bc$ and $a$ is coprime to $b$, then $a \mid c$.
3. If $b \mid d$ and $c \mid d$ and $b$ is coprime to $c$, then $bc \mid d$.

Lean: no statement in the project (not yet stated). Mathlib has the coprimality of products as `IsCoprime.mul_right` and the divisibility statements as `IsCoprime.dvd_of_dvd_mul_left` and `IsCoprime.mul_dvd` (proved in Mathlib).

*Proof.* Part 1. Write $sa + tb = 1$ and $ua + vc = 1$. Multiplying, $1 = (sa + tb)(ua + vc) = a(sua + svc + tbu) + tv\,bc$, so $1$ is a combination of $a$ and $bc$. Part 2. With $sa + tb = 1$ multiply by $c$: $c = sac + t\,bc$. Both terms are divisible by $a$, the second because $a \mid bc$, so $a \mid c$. Part 3. Write $d = bd'$. Since $c \mid bd'$ and $c$ is coprime to $b$, part 2 gives $c \mid d'$, so $bc \mid bd' = d$. $\square$

**Example P6.5.25 (the lemma in $\mathbb{Z}$).** Since $\gcd(4, 9) = \gcd(4, 25) = 1$, also $\gcd(4, 225) = 1$. Since $6 \mid 90$ and $10 \mid 90$ but $\gcd(6, 10) = 2$, the third part does not apply, and indeed $60 \nmid 90$.

**Example P6.5.26 (the lemma in $\mathbb{Q}[x]$).** The polynomial $x - 1$ divides $x^3 - x$ and $x^2 + 1$ does not; both $x - 1$ and $x + 1$ divide $x^3 - x$ and are coprime, so $x^2 - 1 \mid x^3 - x$, which is $x^3 - x = x(x^2 - 1)$.

Now the theorem. The construction is the heart of it; the uniqueness is a divisibility argument with the lemma.

**Theorem P6.5.27 (the Chinese remainder theorem).** Let $m_1, \dots, m_k \in R$ be pairwise coprime with product $M$, and let $a_1, \dots, a_k \in R$. Then:
1. The system $x \equiv a_i \pmod{m_i}$ for $i = 1, \dots, k$ has a solution $x \in R$.
2. Two solutions are congruent modulo $M$, and each element congruent to a solution modulo $M$ is a solution.
3. The map $R/(M) \to R/(m_1) \times \cdots \times R/(m_k)$, $x + (M) \mapsto (x + (m_1), \dots, x + (m_k))$, is an isomorphism of rings.

Lean: Mathlib has `ZMod.chineseRemainder` for the ring isomorphism $\mathbb{Z}/mn \cong \mathbb{Z}/m \times \mathbb{Z}/n$ with $m, n$ coprime, `Nat.chineseRemainder` for the solution below $mn$, and `Ideal.quotientInfRingEquivPiQuotient` for pairwise coprime ideals of any commutative ring (proved in Mathlib).

The theorem says that $x \mapsto (x \bmod m_1, \dots, x \bmod m_k)$ loses nothing and is compatible with the sum and the product. The proof of existence is the construction that a program runs, so it is worth stating as an algorithm.

**Algorithm P6.5.28 (CRT by idempotents).** The input is pairwise coprime $m_1, \dots, m_k$ and residues $a_1, \dots, a_k$. The output is a solution $x$ of the system, reduced modulo $M$.

```text
crt(m[1..k], a[1..k]):
    M := m[1] * ... * m[k]
    x := 0
    for i := 1 to k:
        Mi := M div m[i]
        s  := inverse of Mi modulo m[i]     # extended algorithm
        x  := x + a[i] * s * Mi
    return x mod M
```

Lean: no statement of the algorithm in the project (not yet stated); the existence it computes is `Nat.chineseRemainder` (proved in Mathlib).

**Example P6.5.29 (the system $x \equiv 4 \pmod 5$, $x \equiv 5 \pmod 7$, $x \equiv 6 \pmod{11}$).** Here $M = 385$. For $m = 5$: $M_1 = 77 \equiv 2$, inverse $3$, so $e_1 = 3 \cdot 77 = 231$. For $m = 7$: $M_2 = 55 \equiv 6$, inverse $6$, $e_2 = 330$. For $m = 11$: $M_3 = 35 \equiv 2$, inverse $6$, $e_3 = 210$. Then $x = 4 \cdot 231 + 5 \cdot 330 + 6 \cdot 210 = 3834 \equiv 369 \pmod{385}$. Check: $369 = 73 \cdot 5 + 4 = 52 \cdot 7 + 5 = 33 \cdot 11 + 6$. The three numbers $231, 330, 210$ are $1$ modulo one modulus and $0$ modulo the others, for example $231 = 46 \cdot 5 + 1 = 33 \cdot 7 = 21 \cdot 11$.

**Example P6.5.30 (moduli that are not coprime).** The theorem needs coprimality. For $x \equiv 5 \pmod{12}$ and $x \equiv 11 \pmod{18}$ the only solution below $36$ is $29$, and for $x \equiv 5 \pmod{12}$ with $x \equiv 10 \pmod{18}$ there is none, since $x$ would be odd and even. With $g = \gcd(12, 18) = 6$ the system is solvable exactly when $5 \equiv 11 \pmod 6$, as Exercise 8 asks the reader to prove.

The idempotent method needs an inversion for each modulus and products of numbers of the size of $M$. For $k$ moduli of one word each, the numbers $e_i$ have $k$ words. Garner's method avoids that: it writes the answer as $x = v_1 + m_1 v_2 + m_1 m_2 v_3 + \cdots$ with $0 \le v_i < m_i$, the mixed radix form, and finds the digits $v_i$ one at a time by arithmetic modulo a single $m_i$.

**Algorithm P6.5.31 (Garner).** The input is pairwise coprime integers $m_1, \dots, m_k \ge 2$ and residues $a_1, \dots, a_k$. The output is the digits $v_1, \dots, v_k$ with $0 \le v_i < m_i$, such that $x = v_1 + m_1 (v_2 + m_2 (v_3 + \cdots + m_{k-1} v_k))$ satisfies $x \equiv a_i \pmod{m_i}$ and $0 \le x < M$.

```text
garner(m[1..k], a[1..k]):
    for i := 1 to k:
        t := a[i] mod m[i]
        for j := 1 to i - 1:
            t := ((t - v[j]) * inverse(m[j] mod m[i], m[i])) mod m[i]
        v[i] := t
    return v
```

Lean: no statement in the project (not yet stated).

**Example P6.5.32 (Garner on $(5, 7, 11, 13)$).** Take $a = (3, 2, 10, 7)$. Then $v_1 = 3$. For $i = 2$: $t = 2$, $(2 - 3) \cdot 5^{-1} = -1 \cdot 3 = -3 \equiv 4 \pmod 7$, so $v_2 = 4$. For $i = 3$: $t = 10$, $(10 - 3) \cdot 5^{-1} \bmod 11 = 7 \cdot 9 = 63 \equiv 8$, then $(8 - 4) \cdot 7^{-1} = 4 \cdot 8 = 32 \equiv 10$, so $v_3 = 10$. For $i = 4$: $t = 7$, $(7-3) \cdot 5^{-1} \bmod 13 = 4 \cdot 8 = 32 \equiv 6$, $(6 - 4) \cdot 7^{-1} = 2 \cdot 2 = 4$, $(4 - 10) \cdot 11^{-1} = -6 \cdot 6 = -36 \equiv 3$, so $v_4 = 3$. Hence $x = 3 + 5(4 + 7(10 + 11 \cdot 3)) = 3 + 5 \cdot 305 = 1528$, and $1528 \bmod (5, 7, 11, 13) = (3, 2, 10, 7)$.

### Proof

The existence proof builds, for each $i$, the element that is $1$ at $m_i$ and $0$ at the others, and the sum of these weighted by the data solves the system. Uniqueness is the third part of the lemma. The map of part 3 then is a bijection because its kernel and its image are determined by these two.

*Proof of the theorem.* Existence. Put $M_i = M/m_i = \prod_{j \ne i} m_j$. Each $m_j$ with $j \ne i$ is coprime to $m_i$, so $M_i$ is coprime to $m_i$ by part 1 of the lemma, applied repeatedly. By the Bezout identity there are $s_i, t_i$ with $s_i M_i + t_i m_i = 1$. Put $e_i = s_i M_i$. Then $e_i \equiv 1 \pmod{m_i}$, and $e_i \equiv 0 \pmod{m_j}$ for $j \ne i$, because $m_j \mid M_i$. The element $x = \sum_i a_i e_i$ satisfies $x \equiv a_i e_i \equiv a_i \pmod{m_i}$, since the terms $a_j e_j$ with $j \ne i$ vanish modulo $m_i$. Uniqueness. If $x$ and $y$ both solve the system, then $m_i \mid x - y$ for each $i$. By induction on $i$, $m_1 \cdots m_i \mid x - y$: the step uses part 3 of the lemma with $b = m_1 \cdots m_{i}$, $c = m_{i+1}$, which are coprime by part 1. So $M \mid x - y$. Conversely, if $x$ is a solution and $x' \equiv x \pmod M$, then $m_i \mid M \mid x' - x$, so $x'$ is a solution. This is part 2. For part 3, the map is well defined and is a ring homomorphism because reduction modulo $m_i$ is one, and $(M) \subseteq (m_i)$. Part 2 says that it is injective, since $x + (M)$ maps to zero exactly when $x \equiv 0 \pmod{m_i}$ for all $i$, and then $M \mid x$. Part 1 says that it is onto. $\square$

In $\mathbb{Z}$ the unique solution in $[0, M)$ is the least solution, and the isomorphism is a bijection between two sets of $M$ elements, so that injectivity alone would also suffice.

*Proof that the idempotent algorithm is correct.* It is the construction of the proof, with $s_i$ the inverse of $M_i$ modulo $m_i$ that the extended algorithm of Chapter 4 provides, as in Section 5.1. $\square$

The Garner digits are correct for a different reason: the partial sums solve the system of the first $i$ equations, and one digit at a time can be chosen to fix the next equation.

**Theorem P6.5.33 (correctness of Garner's algorithm).** In the notation of the algorithm, let $P_j = m_1 \cdots m_j$ with $P_0 = 1$ and $x_j = v_1 + m_1 v_2 + \cdots + P_{j-1} v_j$ with $x_0 = 0$. Then $x_j \equiv a_i \pmod{m_i}$ for $1 \le i \le j$, and $0 \le x_j < P_j$. In particular $x = x_k$ is the least nonnegative solution of the system.

Lean: no statement in the project (not yet stated).

*Proof.* Let $t_{i,0} = a_i \bmod m_i$ and $t_{i,j} = (t_{i,j-1} - v_j) m_j^{-1} \bmod m_i$, so that $v_i = t_{i,i-1}$. The first claim is $t_{i,j} P_j \equiv a_i - x_j \pmod {m_i}$ for $0 \le j < i$, where the left side uses the unit $P_j$ modulo $m_i$. For $j = 0$ this is $t_{i,0} \equiv a_i$. If it holds for $j - 1$, then $t_{i,j} P_j = (t_{i,j-1} - v_j) m_j^{-1} P_{j-1} m_j \equiv t_{i,j-1} P_{j-1} - v_j P_{j-1} \equiv a_i - x_{j-1} - v_j P_{j-1} = a_i - x_j$. Taking $j = i - 1$ gives $v_i P_{i-1} \equiv a_i - x_{i-1} \pmod{m_i}$, that is $x_i = x_{i-1} + P_{i-1} v_i \equiv a_i \pmod{m_i}$. For $l < i$, $P_{i-1} v_i \equiv 0 \pmod{m_l}$ because $m_l \mid P_{i-1}$, so $x_i \equiv x_{i-1} \equiv a_l \pmod{m_l}$ by induction on $i$. The bound follows from $v_j \le m_j - 1$: $x_j \le \sum_{l=1}^{j} P_{l-1}(m_l - 1) = P_j - 1$, the sum telescoping. A solution of the system in $[0, M)$ is unique by the theorem. $\square$

**Example P6.5.34 (the telescoping bound).** For $m = (5, 7, 11, 13)$ the largest value is $x = 4 + 5 \cdot 6 + 35 \cdot 10 + 385 \cdot 12 = 4 + 30 + 350 + 4620 = 5004 = 5005 - 1$, with $M = 5005$.

**Example P6.5.35 (the failure of uniqueness when $M$ is dropped).** The system $x \equiv 3 \pmod 5$, $x \equiv 2 \pmod 7$ has the solution $23$, and also $23 + 35 = 58$; the isomorphism identifies them as one element of $\mathbb{Z}/35$.

### Examples

Exact integer arithmetic is the first use. Let $x$ and $y$ be integers with known bounds, and suppose the result $z = xy$ satisfies $|z| < M/2$. Compute $z \bmod m_i$ for each $i$ from $x \bmod m_i$ and $y \bmod m_i$, with word operations, and recover $z$ from the residues by Garner's algorithm. The residues of a negative $z$ come out as the residues of $z + M$, and the recovery returns the representative in $[0, M)$; subtract $M$ if it exceeds $M/2$.

**Example P6.5.36 (a product by residues).** Take $m = (99, 100, 101)$, $M = 999900$, and $x = 876$, $y = 543$. Then $x \bmod m = (84, 76, 68)$ and $y \bmod m = (48, 43, 38)$, so $xy \bmod m = (72, 68, 59)$. Garner's algorithm gives $v = (72, 4, 48)$ and $z = 72 + 99(4 + 100 \cdot 48) = 475668 = 876 \cdot 543$. For $x = -876$ the residues are $(27, 32, 42)$, the digits are $(27, 95, 52)$, and the result is $524232$; since it exceeds $M/2$, the product is $524232 - 999900 = -475668$.

The same theorem with polynomial moduli is interpolation. In $F[x]$ the moduli $m_i = x - c_i$ for different $c_i$ are pairwise coprime, since $(x - c_i) - (x - c_j) = c_j - c_i$ is a unit, and $f \bmod (x - c_i) = f(c_i)$ by the factor theorem (Theorem P6.3.55). A solution of the system $f \equiv y_i \pmod{x - c_i}$ is a polynomial with $f(c_i) = y_i$, unique modulo $\prod (x - c_i)$, which is the interpolation Theorem P6.3.67 again, with the degree bound read as the choice of the least representative.

**Example P6.5.37 (Newton interpolation by Garner).** Over $\mathbb{Z}/7$ take the points $c = (0, 1, 2, 3)$ with values $y = (2, 5, 3, 1)$. Garner's algorithm with the moduli $m_i = x - c_i$ needs, instead of $m_j^{-1} \bmod m_i$, the inverse of the constant $c_i - c_j$ modulo $7$. It gives $v = (2, 3, 1, 2)$, so $f = 2 + 3x + x(x-1) + 2x(x-1)(x-2) = 2x^3 + 2x^2 + 6x + 2$. Check at $3$: $54 + 18 + 18 + 2 = 92 = 13 \cdot 7 + 1$. All values: $f(0), f(1), f(2), f(3) = 2, 5, 3, 1$. The digits $v_i$ are now the divided differences, constants rather than residues, and the form $v_1 + (x - c_1) v_2 + \cdots$ is Newton's form of the interpolating polynomial.

The third use is about units. Since the isomorphism is one of rings, it sends units to units, and by Proposition P6.3.33 it restricts to a group isomorphism.

**Corollary P6.5.38 (units and Euler's function).** Let $m_1, \dots, m_k$ be pairwise coprime integers $\ge 2$. Then $(\mathbb{Z}/M)^{\times} \cong (\mathbb{Z}/m_1)^{\times} \times \cdots \times (\mathbb{Z}/m_k)^{\times}$, and $\varphi(M) = \varphi(m_1) \cdots \varphi(m_k)$. If $p_1^{e_1} \cdots p_r^{e_r}$ is the prime factorization of $n$, then $\varphi(n) = \prod p_i^{e_i - 1}(p_i - 1)$.

Lean: `Nat.totient_mul`, `Nat.totient_prime_pow` and `Nat.totient_eq_prod_factorization` (proved in Mathlib).

*Proof.* An element of a product ring is a unit exactly when each component is, because the inverse is computed componentwise. So the isomorphism of the theorem maps $(\mathbb{Z}/M)^{\times}$ onto the product of the unit groups, and counting gives $\varphi$. For a prime power, the residues modulo $p^e$ that are not units are the multiples of $p$, which number $p^{e-1}$, so $\varphi(p^e) = p^e - p^{e-1}$. $\square$

**Example P6.5.39 (square roots of $1$ modulo $105$).** Since $105 = 3 \cdot 5 \cdot 7$ and in each prime field $x^2 = 1$ has the two roots $\pm 1$ (Corollary P6.3.58), the corollary gives $2^3 = 8$ roots modulo $105$: $1, 29, 34, 41, 64, 71, 76, 104$. For instance $29 \equiv (-1, -1, 1)$ modulo $(3, 5, 7)$, and $29^2 = 841 = 8 \cdot 105 + 1$. The group is not cyclic, since it has more than one element of order $2$.

**Example P6.5.40 ($\varphi(360)$).** $360 = 8 \cdot 9 \cdot 5$ gives $\varphi(360) = 4 \cdot 6 \cdot 4 = 96$.

### Exercises

Exercises 1 to 3 are computations with the two algorithms. Exercises 4 and 5 use the theorem to count and to solve, and Exercise 6 is the polynomial form. Exercises 7 and 8 test the proof, with the case of moduli that are not coprime in Exercise 8, and Exercises 9 and 10 give further uses.

1. [10] Solve $x \equiv 2 \pmod 3$, $x \equiv 3 \pmod 5$, $x \equiv 2 \pmod 7$ with the idempotent method.
2. [15] Solve the same system with Garner's algorithm and give the digits $v_i$.
3. [M20] Find all $x$ with $0 \le x < 9000$ such that $x \equiv 7 \pmod{8}$, $x \equiv 4 \pmod{9}$ and $x \equiv 3 \pmod{125}$.
4. [M20] Count the solutions of $x^2 \equiv 1 \pmod n$ for $n = 105, 120$ and $n = 2^e \cdot 3$ with $e = 1, 2, 3$, using the theorem and the roots of $x^2 = 1$ modulo prime powers.
5. [M22] Show that $x^2 \equiv x \pmod n$ has only the solutions $0$ and $1$ if and only if $n$ is a power of a prime, and that for $n$ with $r$ different prime factors it has $2^r$ solutions. Find all of them modulo $60$.
6. [M22] Over $\mathbb{Z}/5$ find the polynomial $f$ of degree less than $3$ with $f(1) = 2$, $f(2) = 0$, $f(3) = 4$ by Garner's algorithm with the moduli $x - 1, x - 2, x - 3$, and check it by evaluation.
7. [M25] Prove that $e_1, \dots, e_k$ of the proof satisfy $e_i^2 \equiv e_i$ and $e_i e_j \equiv 0$ modulo $M$ for $i \ne j$, and $\sum e_i \equiv 1$. Verify this for the three numbers $231, 330, 210$ modulo $385$.
8. [M25] Let $m, n \ge 1$ and $g = \gcd(m, n)$. Prove that $x \equiv a \pmod m$, $x \equiv b \pmod n$ has a solution if and only if $a \equiv b \pmod g$, and that then the solution is unique modulo $\mathrm{lcm}(m, n)$.
9. [M25] A computation modulo each of the primes $2^{31} - 1$, $2^{31} - 19$ and $2^{31} - 61$ gives residues of an integer determinant. If the determinant is known to satisfy $|\det| < 10^{27}$, show that three primes suffice and explain how the sign is decided. (The three numbers are primes, as the exercise may assume.)
10. [M30] Let $m_1, \dots, m_k$ be pairwise coprime and let $x_i$ be integers modulo $m_i$ chosen at random, independently and uniformly. Show that the integer $x \in [0, M)$ they determine is uniform on $[0, M)$, and deduce that the probability that $\gcd(x, M) = 1$ is $\prod_i \varphi(m_i)/m_i$.

### Lean

Mathlib states the theorem in the three forms named above: as a ring isomorphism for two coprime moduli (`ZMod.chineseRemainder`), as an existence statement with a bound (`Nat.chineseRemainder_lt_mul`), and for pairwise coprime ideals of an arbitrary commutative ring (`Ideal.quotientInfRingEquivPiQuotient`). They prove the existence and the uniqueness, and that the solution can be chosen below the product. They do not mention Garner's mixed radix form or any algorithm, so the cost of the reconstruction is not stated. Lagrange interpolation is `Lagrange.interpolate` with the uniqueness `Lagrange.eq_interpolate`, which is the polynomial case.

### Notes and history

The theorem takes its name from a problem in the Sunzi Suanjing, a Chinese treatise of about the fourth century, which asks for a number with given remainders modulo $3$, $5$ and $7$. Qin Jiushao gave a general method in 1247, and Gauss stated and proved the theorem in the language of congruences in the Disquisitiones Arithmeticae of 1801. The method of the mixed radix digits is due to Garner (1959). TAOCP Section 4.3.2 uses the theorem for modular arithmetic on large integers, with moduli of the form $2^e - 1$, for which reduction is cheap, and gives the reconstruction in mixed radix. Section 4.6.2 uses the polynomial form in the factoring of polynomials modulo a prime. `Sho09` proves the theorem in the same generality of rings, and `GaGe13` treats the cost of the reconstruction and its relation to fast interpolation.
