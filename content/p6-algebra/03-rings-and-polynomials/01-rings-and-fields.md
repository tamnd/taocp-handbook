---
title: Rings and fields
sources: [Sho09, GaGe13, Knu97b]
reads_with: [Sho09:7]
requires: [P1, P2.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Rings and fields

### Statement

In $\mathbb{Z}$ one cannot always divide: $3$ has no inverse. In $\mathbb{Z}/7$ one can divide by every nonzero element, and in $\mathbb{Z}/6$ a factor $2$ cannot even be cancelled, since $2 \cdot 1 = 2 \cdot 4$ and $1 \ne 4$. Units, zero divisors, domains and fields sort out these cases. The residues modulo $n$ turn out to form a field exactly when $n$ is prime, and in prime characteristic the map $x \mapsto x^p$ respects the sum, which gives a new proof of the theorem of Fermat. All rings in this volume are commutative and have an identity for the product, unless the text says otherwise.

**Definition P6.3.1 (ring).** A ring is a set $R$ with two operations, the sum $a + b$ and the product $ab$, and two elements $0$ and $1$, such that these rules hold. The set $R$ is a commutative group under the sum with the identity $0$. The product is associative and commutative, and $1 a = a$ for all $a$. The product distributes over the sum: $a(b + c) = ab + ac$.

**Example P6.3.2 (the integers and the residues).** The set $\mathbb{Z}$ is a ring. For each $n \ge 1$ the set $\mathbb{Z}/n$ of the residues, with the sum and the product modulo $n$, is a ring. The ring $\mathbb{Z}/1$ has one element, with $0 = 1$.

**Example P6.3.3 (rings of numbers).** The sets $\mathbb{Q}$ and $\mathbb{R}$ are rings. The set $\mathbb{Z}[i]$ of the numbers $a + bi$ with $a, b \in \mathbb{Z}$ is a ring, the Gaussian integers, since the sum and the product of two such numbers are such numbers: $(a + bi)(c + di) = (ac - bd) + (ad + bc) i$.

A ring that is not commutative is the set of the $2 \times 2$ matrices with integer entries; this volume does not use such rings.

The axioms give no rule for $0a$ or for $(-a)(-b)$, so these must be derived, and distributivity, the only link between the two operations, is enough.

**Proposition P6.3.4 (first rules).** In each ring, $0 a = 0$, $(-1) a = -a$ and $(-a)(-b) = ab$.

*Proof.* The idea is to write $0$ as $0 + 0$ and as $1 + (-1)$ and let distributivity act. From $0 a = (0 + 0) a = 0a + 0a$ and cancellation in the group $(R, +)$ follows $0a = 0$. Then $0 = (1 + (-1)) a = a + (-1) a$, so $(-1) a = -a$. Last, $(-a)(-b) = (-1) a (-1) b = (-1)(-1) ab$, and $(-1)(-1) = -(-1) = 1$. $\square$

**Example P6.3.5 (the rules in $\mathbb{Z}/7$).** In $\mathbb{Z}/7$, $(-1) \cdot 3 = 6 = -3$, and $(-3)(-5) = 4 \cdot 2 = 8 = 1$, which is $3 \cdot 5 = 15 \equiv 1 \pmod 7$ as the proposition says.

**Example P6.3.6 (a ring with $0 = 1$).** The rules have a degenerate case. If $0 = 1$ in a ring, then $a = 1a = 0a = 0$ for all $a$, so the ring has one element, like $\mathbb{Z}/1$. All other rings have $0 \ne 1$.

Dividing by $a$ means multiplying by an inverse, so the first question about an element is whether it has one.

**Definition P6.3.7 (unit, group of units).** An element $a$ of a ring $R$ is a unit when some $b \in R$ has $ab = 1$. The set of the units is written $R^{\times}$.

**Example P6.3.8 (units of $\mathbb{Z}$ and $\mathbb{Z}[i]$).** The units of $\mathbb{Z}$ are $1$ and $-1$. The units of $\mathbb{Z}[i]$ are $1, -1, i, -i$. Exercise 7 proves this.

**Example P6.3.9 (units of $\mathbb{Z}/12$).** The units of $\mathbb{Z}/12$ are $1, 5, 7, 11$, the residues coprime to $12$. This is the group $(\mathbb{Z}/12)^{\times}$ of Chapter 1,.

**Proposition P6.3.10 (the units form a group).** For each ring $R$ the set $R^{\times}$ is a commutative group under the product.

*Proof.* The product of two units $a, a'$ with $ab = 1$, $a'b' = 1$ is a unit, since $(aa')(bb') = 1$. The element $1$ is a unit. If $ab = 1$, then $b$ is a unit with the inverse $a$. The product is associative and commutative in $R$. $\square$

An element can also fail by killing something, and that defeats cancellation.

**Definition P6.3.11 (zero divisor, integral domain, field).** A nonzero element $a$ of a ring $R$ is a zero divisor when $ab = 0$ for some nonzero $b \in R$. A ring is an integral domain, or a domain, when $0 \ne 1$ and it has no zero divisors. A ring is a field when $0 \ne 1$ and each nonzero element is a unit.

**Example P6.3.12 (a ring with zero divisors).** In $\mathbb{Z}/6$ the elements $2$ and $3$ are zero divisors, since $2 \cdot 3 = 6 = 0$, and $4$ is also one, since $4 \cdot 3 = 12 = 0$. So $\mathbb{Z}/6$ is not a domain.

**Example P6.3.13 (domains and fields).** The rings $\mathbb{Z}$ and $\mathbb{Z}[i]$ are domains, and neither is a field: $2$ is a unit in neither. The rings $\mathbb{Q}$, $\mathbb{R}$ and $\mathbb{Z}/7$ are fields.

**Proposition P6.3.14 (fields and domains).** Each field is a domain. In a domain, $ab = ac$ and $a \ne 0$ give $b = c$.

*Proof.* Let $F$ be a field and $a \ne 0$, $b \ne 0$. If $ab = 0$, then $b = a^{-1} a b = 0$, which is false. For the second statement, $a(b - c) = 0$ and $a \ne 0$, so $b - c = 0$, since $a$ is not a zero divisor. $\square$

**Example P6.3.15 (cancellation fails with zero divisors).** In $\mathbb{Z}/6$, $2 \cdot 1 = 2 = 2 \cdot 4$, since $8 \equiv 2$, but $1 \ne 4$.

**Example P6.3.16 (cancellation in $\mathbb{Z}/7$).** In $\mathbb{Z}/7$, $3 \cdot b = 3 \cdot c$ gives $b = c$, as $3$ is a unit with the inverse $5$.

In $\mathbb{Z}/n$ the greatest common divisor decides which elements are units and which are zero divisors.

**Theorem P6.3.17 (the ring $\mathbb{Z}/n$).** Let $n \ge 2$. A residue $a \in \mathbb{Z}/n$ is a unit if and only if $\gcd(a, n) = 1$. If $\gcd(a, n) > 1$ and $a \ne 0$, it is a zero divisor. So each nonzero element is a unit or a zero divisor, and $\mathbb{Z}/n$ is a field if and only if $n$ is prime, and it is a domain if and only if $n$ is prime.

Lean: Mathlib has `ZMod n` for the ring $\mathbb{Z}/n$; the field instance for a prime is `ZMod.instField`, which requires the fact `Fact (Nat.Prime p)` (proved in Mathlib).

*Proof.* Bezout's identity supplies the inverse when $\gcd(a, n) = 1$, and the cofactor $n/d$ supplies a zero divisor when $d = \gcd(a, n) > 1$. If $\gcd(a, n) = 1$, the theorem of Bezout gives $u, v$ with $ua + vn = 1$, so $ua \equiv 1 \pmod n$ and $a$ is a unit. Conversely, if $ua \equiv 1$, then $\gcd(a, n)$ divides $ua + vn = 1$ for a suitable $v$, so it is $1$. If $d = \gcd(a, n) > 1$ and $a \ne 0$, then $b = n/d$ is a nonzero residue, since $0 < b < n$, and $ab = (a/d) n \equiv 0$. So $a$ is a zero divisor, and a unit is not one, since $ab = 0$ gives $b = a^{-1} ab = 0$. If $n$ is prime, each $a$ with $0 < a < n$ has $\gcd(a, n) = 1$, so the ring is a field, and a field is a domain. If $n = rs$ with $1 < r, s < n$, then $rs = 0$ and the ring is not a domain, so it is not a field. $\square$

**Example P6.3.18 (the classification for $n = 12$ and $n = 15$).** In $\mathbb{Z}/12$ the $4$ units are $1, 5, 7, 11$ and the $7$ zero divisors are $2, 3, 4, 6, 8, 9, 10$, and $4 + 7 + 1 = 12$ with the element $0$. In $\mathbb{Z}/15$ there are $8$ units and $6$ zero divisors $3, 5, 6, 9, 10, 12$, with $8 + 6 + 1 = 15$.

**Example P6.3.19 (a field with 11 elements).** The ring $\mathbb{Z}/11$ is a field. The inverse of $7$ is $8$, since $56 = 5 \cdot 11 + 1$, and the inverse of $2$ is $6$.

Exercise 3 shows that in a finite ring the two ways of failing are the only ones, so excluding zero divisors should leave only units.

**Theorem P6.3.20 (finite domains).** A finite domain is a field.

*Proof.* Multiplication by a nonzero element loses no information, and on a finite set that forces it to reach every element. Let $a \ne 0$. The map $x \mapsto ax$ of the finite set $R$ to itself is injective by cancellation, and an injective map of a finite set to itself is onto. So $ax = 1$ for some $x$. $\square$

**Example P6.3.21 (the necessity of finiteness).** The ring $\mathbb{Z}$ is an infinite domain that is not a field. The map $x \mapsto 2x$ is injective and not onto, which is where the proof above breaks down.

**Example P6.3.22 (the ring $\mathbb{Z}/p$ again).** The map $x \mapsto 3x$ on $\mathbb{Z}/7$ sends $0, 1, \dots, 6$ to $0, 3, 6, 2, 5, 1, 4$, a permutation. The value $1$ is taken at $x = 5$, the inverse of $3$.

The additivity of the $p$th power depends on how many copies of $1$ add up to $0$.

**Definition P6.3.23 (characteristic).** The characteristic of a ring $R$ is the least $n \ge 1$ with $n \cdot 1 = 1 + \dots + 1 = 0$ ($n$ terms), and it is $0$ when no such $n$ exists.

**Example P6.3.24 (characteristics).** The ring $\mathbb{Z}/12$ has the characteristic $12$, and the rings $\mathbb{Z}$, $\mathbb{Q}$ and $\mathbb{Z}[i]$ have the characteristic $0$. The field $\mathbb{Z}/7$ has the characteristic $7$.

**Example P6.3.25 (a ring of characteristic 6).** The ring $\mathbb{Z}/6$ has the characteristic $6$, which is not prime. It is not a domain.

**Proposition P6.3.26 (the characteristic of a domain).** The characteristic of a domain is $0$ or a prime number.

Lean: `CharP.char_is_prime_or_zero` (proved in Mathlib).

*Proof.* A composite characteristic would give two nonzero elements with product $0$. Let the characteristic be $n = rs$ with $1 < r, s < n$. Then $(r \cdot 1)(s \cdot 1) = n \cdot 1 = 0$, so $r \cdot 1 = 0$ or $s \cdot 1 = 0$ in a domain, which contradicts the minimality of $n$. The case $n = 1$ gives $1 = 0$, which a domain does not allow. $\square$

In prime characteristic the middle binomial coefficients $\binom{p}{k}$ vanish, which makes the $p$th power additive.

**Theorem P6.3.27 (the map $x \mapsto x^p$).** Let $R$ be a commutative ring of prime characteristic $p$. Then $(a + b)^p = a^p + b^p$ for all $a, b \in R$. So the map $x \mapsto x^p$ respects the sum and the product.

Lean: `add_pow_char` (proved in Mathlib).

*Proof.* By the binomial theorem $(a + b)^p = \sum_{k} \binom{p}{k} a^k b^{p - k}$. For $0 < k < p$ the number $\binom{p}{k} = p!/(k!(p - k)!)$ is divisible by $p$, since $p$ divides the numerator and does not divide the denominator, which has only factors smaller than $p$. In characteristic $p$ these terms are zero. $\square$

**Example P6.3.28 (the power $(x + 1)^5$ modulo $5$).** In the ring of polynomials with coefficients in $\mathbb{Z}/5$, the binomial coefficients $1, 5, 10, 10, 5, 1$ reduce to $1, 0, 0, 0, 0, 1$, so $(x + 1)^5 = x^5 + 1$.

**Example P6.3.29 (the theorem of Fermat).** Let $a \in \mathbb{Z}/p$. By induction on $a$, $a^p = a$: it holds for $0$ and $1$, and $(a + 1)^p = a^p + 1 = a + 1$. So $a^p = a$ for each residue $a$, which is the theorem of Fermat in the form of Chapter 1. For $p = 7$ and $a = 3$: $3^7 = 2187 = 312 \cdot 7 + 3$.

Maps between rings must respect both operations, and the product of rings builds new rings from old ones.

**Definition P6.3.30 (ring homomorphism, product of rings).** A ring homomorphism is a map $f: R \to S$ with $f(a + b) = f(a) + f(b)$, $f(ab) = f(a) f(b)$ and $f(1) = 1$. It is an isomorphism when it is a bijection. The product ring $R \times S$ is the set of the pairs with the sum and the product by components.

**Example P6.3.31 (reduction).** The map $\mathbb{Z} \to \mathbb{Z}/n$ that sends $a$ to its residue is a ring homomorphism. The map $\mathbb{Z}/12 \to \mathbb{Z}/4$ with $a \mapsto a \bmod 4$ is a ring homomorphism, since $4 \mid 12$. There is no ring homomorphism $\mathbb{Z}/12 \to \mathbb{Z}/18$, since $f(12 \cdot 1) = 12 \cdot 1 = 12 \ne 0$ in $\mathbb{Z}/18$, while $12 \cdot 1 = 0$ in $\mathbb{Z}/12$.

**Example P6.3.32 (the product $\mathbb{Z}/2 \times \mathbb{Z}/3$).** The map $\mathbb{Z}/6 \to \mathbb{Z}/2 \times \mathbb{Z}/3$, $a \mapsto (a \bmod 2, a \bmod 3)$ is a ring homomorphism. The six pairs $(0,0), (1,1), (0,2), (1,0), (0,1), (1,2)$ for $a = 0, \dots, 5$ are all different, so it is an isomorphism. The product ring has zero divisors: $(1, 0)(0, 1) = (0, 0)$.

**Proposition P6.3.33 (homomorphisms and units).** A ring homomorphism $f$ sends units to units, and it is a homomorphism of the groups $R^{\times} \to S^{\times}$. A homomorphism from a field to a nonzero ring is injective.

*Proof.* If $ab = 1$, then $f(a) f(b) = f(1) = 1$. If $F$ is a field and $f(a) = 0$ with $a \ne 0$, then $1 = f(a a^{-1}) = f(a) f(a^{-1}) = 0$, so the target ring is zero. $\square$

**Example P6.3.34 (the homomorphism of units).** The reduction $\mathbb{Z}/35 \to \mathbb{Z}/5$ sends the $24$ units of $\mathbb{Z}/35$ to units of $\mathbb{Z}/5$. For example $6 \mapsto 1$, $12 \mapsto 2$, $8 \mapsto 3$ and $9 \mapsto 4$.

**Example P6.3.35 (a field maps in).** The inclusion $\mathbb{Q} \to \mathbb{R}$ is an injective homomorphism of fields.

### Examples

**Example P6.3.36 (nilpotent elements).** An element $a$ is nilpotent when $a^k = 0$ for some $k$. In $\mathbb{Z}/72$, $72 = 2^3 3^2$, an element is nilpotent exactly when $6$ divides it. These are the twelve elements $0, 6, 12, \dots, 66$. A domain has no nonzero nilpotent element.

**Example P6.3.37 (idempotents).** An element is idempotent when $e^2 = e$. The idempotents of $\mathbb{Z}/12$ are $0, 1, 4, 9$. Indeed $4^2 = 16 = 4$ and $9^2 = 81 = 6 \cdot 12 + 9$. A domain has only the idempotents $0$ and $1$, since $e(e - 1) = 0$. The extra idempotents $4$ and $9$ satisfy $4 + 9 = 1$ and $4 \cdot 9 = 0$, the splitting of $\mathbb{Z}/12$ into $\mathbb{Z}/4 \times \mathbb{Z}/3$ seen from inside.

**Example P6.3.38 (the numbers $a + b\sqrt{2}$).** The set of the numbers $a + b\sqrt{2}$ with $a, b \in \mathbb{Q}$ is a field. The inverse of $3 + \sqrt 2$ is $(3 - \sqrt 2)/7$, since $(3 + \sqrt 2)(3 - \sqrt 2) = 9 - 2 = 7$.

### Exercises

Start with Exercises 1 to 5; Exercise 3 proves in general what Exercise 2 checks in two rings. Exercises 6 and 12 use the map $x \mapsto x^p$ and homomorphisms out of $\mathbb{Z}/n$, and Exercises 7 to 11 lead further, the last to a ring where factorization is not unique.

1. [M15] Prove that in each ring $0 a = 0$, $(-1)a = -a$ and $(-a)(-b) = ab$, and that $a(b - c) = ab - ac$.
2. [M15] List the units and the zero divisors of $\mathbb{Z}/12$ and of $\mathbb{Z}/15$ and check that each nonzero element is exactly one of the two.
3. [M20] Prove that a nonzero element of a finite ring is a unit or a zero divisor, and that it is not both.
4. [M20] Prove that a finite domain is a field, and give an infinite domain that is not a field.
5. [M20] Prove that the characteristic of $\mathbb{Z}/n$ is $n$, and that the characteristic of a domain is $0$ or a prime.
6. [M22] Prove that $(a + b)^p = a^p + b^p$ in a commutative ring of prime characteristic $p$, deduce that $x \mapsto x^p$ is a ring homomorphism of $\mathbb{Z}/p[x]$ into itself, and compute $(x + y)^9$ in characteristic $3$.
7. [M20] For $z = a + bi \in \mathbb{Z}[i]$ put $N(z) = a^2 + b^2$. Prove that $N(zw) = N(z) N(w)$, that $\mathbb{Z}[i]$ is a domain, and that its units are $\pm 1$, $\pm i$.
8. [M22] Find the nilpotent elements of $\mathbb{Z}/72$ and prove that a nonzero nilpotent element is a zero divisor.
9. [M20] Find all the idempotents of $\mathbb{Z}/12$, and prove that a domain has only two.
10. [M25] Prove that $\mathbb{Q}[\sqrt 2] = \{a + b\sqrt{2} : a, b \in \mathbb{Q}\}$ is a field, and find the inverse of $3 + \sqrt 2$ and of $1 - 2\sqrt 2$.
11. [M30] Let $R = \mathbb{Z}[\sqrt{-5}]$ with the norm $N(a + b\sqrt{-5}) = a^2 + 5b^2$. Prove that $N$ is multiplicative, that the units are $\pm 1$, and that $2$, $3$, $1 + \sqrt{-5}$ and $1 - \sqrt{-5}$ cannot be written as a product of two non-units. Deduce that $6$ has two different factorizations.
12. [M20] Prove that there is at most one ring homomorphism from $\mathbb{Z}/n$ to a ring $S$, and that it exists if and only if $n \cdot 1 = 0$ in $S$. Decide the question for $\mathbb{Z}/12 \to \mathbb{Z}/6 \times \mathbb{Z}/4$ and for $\mathbb{Z}/12 \to \mathbb{Z}/8$.

### Lean

Three results of the section are theorems of Mathlib, with its residue ring as the model of $\mathbb{Z}/n$: the residues modulo a prime form a field, a domain has characteristic zero or a prime, and $(x + y)^p = x^p + y^p$ in prime characteristic. The rest, including the theorem on finite domains, is proved on paper only.

### Notes and history

The word ring comes from the Zahlring, the number ring, of Hilbert's report of 1897, and Fraenkel gave an axiomatic definition in 1914. The arithmetic of $\mathbb{Z}/p$ is in the work of Gauss on congruences, and Weber gave an abstract definition of a field in 1893. The proof of the theorem of Fermat by $(a + 1)^p = a^p + 1$ is Euler's first proof, of 1736. TAOCP Section 4.3.2 uses the ring $\mathbb{Z}/m$ for modular arithmetic with several moduli, and Section 4.6 works over a field or over $\mathbb{Z}$. `Sho09` treats rings in the chapter on abstract algebra, and `GaGe13` gives the basic definitions in an appendix and in the chapter on the Euclidean algorithm.
