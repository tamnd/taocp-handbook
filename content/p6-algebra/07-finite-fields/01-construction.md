---
title: The construction of finite fields
sources: [Sho09, LiNi97, GaGe13]
reads_with: [Sho09:19, LiNi97:2]
requires: [P1, P6.1, P6.3, P6.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The construction of finite fields

### Statement

The finite fields met so far are the fields $\mathbb{Z}/p$. They are not enough: a field with four elements cannot be $\mathbb{Z}/4$, which has the zero divisor $2$, and the machine words of the introduction need a field with $2^w$ elements. Counting will show that only prime powers can occur, the quotient by an irreducible polynomial will produce a field of such a size, and the $p$-th power map will turn out to be the key to the structure of all of them.

The prime fields come first, because every finite field contains one.

**Definition P6.7.1 (the prime field).** For a prime $p$ the field $\mathbb{F}_p$ is the ring $\mathbb{Z}/p$ of residues modulo $p$. It is a field by Theorem P6.3.17: each residue $a \ne 0$ has $\gcd(a, p) = 1$, hence is a unit.

Node: none · Lean: `ZMod`, from Mathlib

**Example P6.7.2 (the field with two elements).** In $\mathbb{F}_2 = \{0, 1\}$ the sum is the exclusive or and the product is the logical and, so $1 + 1 = 0$ and $1 \cdot 1 = 1$. The only nonzero element is its own inverse.

**Example P6.7.3 (inverses modulo $5$).** In $\mathbb{F}_5$ the inverses of $1, 2, 3, 4$ are $1, 3, 2, 4$, since $2 \cdot 3 = 6 = 1$ and $4 \cdot 4 = 16 = 1$ modulo $5$.

Which other sizes are possible? A finite field is a vector space over its prime field in disguise, and counting the combinations gives the size. The argument works as well for a finite field over any subfield, which Section 7.2 needs.

**Proposition P6.7.4 (the size of a finite field).** Let $K$ be a finite field and $F$ a subfield of $K$, that is, a subset that is a field under the operations of $K$. Then $|K| = |F|^k$ for some $k \ge 1$. Also $K$ has a prime characteristic $p$, it contains a subfield with $p$ elements that is a copy of $\mathbb{F}_p$, and $|K| = p^n$ for some $n \ge 1$.

Node: none · Lean: `FiniteField.card`, from Mathlib

*Proof.* Every element of $K$ is a combination $c_1 a_1 + \cdots + c_k a_k$ with $c_i \in F$ of some list $a_1, \dots, a_k$, for instance the list of all elements of $K$. Take such a list of the least length $k$. The map $(c_1, \dots, c_k) \mapsto c_1 a_1 + \cdots + c_k a_k$ from $F^k$ to $K$ is onto by the choice of the list. It is also one to one. Suppose that two different vectors give the same element. Their difference is a combination $d_1 a_1 + \cdots + d_k a_k = 0$ with some $d_j \ne 0$. Then $a_j = -d_j^{-1} \sum_{i \ne j} d_i a_i$, so $a_j$ can be left out of the list, and the shorter list still gives all of $K$, against the minimality of $k$ (for $k = 1$ the relation gives $a_1 = 0$ and $K = \{0\}$). Hence $|K| = |F|^k$.

For the characteristic, the elements $1, 1 + 1, 1 + 1 + 1, \dots$ of the finite field $K$ cannot all be different, so $j \cdot 1 = l \cdot 1$ for some $j < l$ and $(l - j) \cdot 1 = 0$. The characteristic is therefore positive, and it is a prime $p$ by Proposition P6.3.26, since a field is a domain. The map $k \bmod p \mapsto k \cdot 1$ from $\mathbb{F}_p$ to $K$ is well defined because $p \cdot 1 = 0$, and it keeps sums and products because $(k \cdot 1)(l \cdot 1) = (kl) \cdot 1$. It is a ring homomorphism from a field, hence injective by Proposition P6.3.33, and its image $P$ is a subfield with $p$ elements. Applying the first part with $F = P$ gives $|K| = p^n$. $\square$

**Example P6.7.5 (sizes that do not occur).** There is no field with $6$, $10$, $12$ or $15$ elements, because none of these numbers is a prime power. The equation $|K| = |F|^k$ also forbids some pairs of a field and a subfield: a field with $8$ elements has no subfield with $4$ elements, because $8$ is not a power of $4$, and a field with $27$ elements has none with $9$ elements, because $27$ is not a power of $9$.

**Example P6.7.6 (the prime field inside a larger field).** The field with nine elements of Example P6.3.109 has characteristic $3$ and contains $\{0, 1, 2\} \cong \mathbb{F}_3$. It has $9 = 3^2$ elements, the combinations $c_0 + c_1 i$ of the list $1, i$.

So the sizes are the prime powers; the next question is how to build a field of size $p^n$ when $n > 1$. The construction of Section 3.3 does it, and the theorem below restates it for a finite base field and adds what a program needs: the form of the elements and the inverse.

**Theorem P6.7.7 (the field $F[x]/(f)$).** Let $F$ be a finite field with $q$ elements and $f \in F[x]$ monic and irreducible of degree $n$. Then $K = F[x]/(f)$ is a field with $q^n$ elements, and $F$ is a subfield of $K$ through the constants. The class $\alpha$ of $x$ satisfies $f(\alpha) = 0$, and each element of $K$ is written in exactly one way as $c_0 + c_1 \alpha + \cdots + c_{n-1} \alpha^{n-1}$ with $c_i \in F$. If $g \in F[x]$ has degree less than $n$ and $g \ne 0$, then $\gcd(g, f) = 1$, and the inverse of the class of $g$ is the class of $s$, where $sg + tf = 1$ is the identity that the extended algorithm computes.

Node: none · Lean: `AdjoinRoot.instField`, from Mathlib

*Proof.* Theorem P6.3.107 shows that $K$ is a field, that each class has exactly one representative of degree less than $n$, and so that $|K| = q^n$. The map $c \mapsto c + (f)$ from $F$ to $K$ is a ring homomorphism from a field, hence injective by Proposition P6.3.33, so $F$ is identified with the constants. The quotient map is a ring homomorphism, so the value of a polynomial at the class of $x$ is the class of the polynomial; in particular $f(\alpha)$ is the class of $f$, which is $0$. For the last claim, a common divisor of $g$ and $f$ is a unit or an associate of $f$, because $f$ is irreducible, and $f \nmid g$ because $0 \ne g$ has degree less than $\deg f$. So the gcd that the extended algorithm (Algorithm P6.4.7) returns is a nonzero constant $c$, with $s'g + t'f = c$; dividing by $c$ gives $s = s'/c$ and $t = t'/c$ with $sg + tf = 1$. In $K$ the class of $f$ is zero, so the class of $s$ times the class of $g$ is $1$. $\square$

The proof also shows what the field is. Its elements are the polynomials of degree less than $n$, they are added coefficientwise, and they are multiplied as polynomials and then reduced by $f$. When $F = \mathbb{F}_2$ a polynomial is a word of $n$ bits, the sum is the exclusive or, and the product of a word by $\alpha$ is a shift by one place followed, when a bit leaves at the top, by an exclusive or with the word of $f - x^n$.

**Example P6.7.8 (the field with sixteen elements).** The polynomial $x^4 + x + 1$ is irreducible over $\mathbb{F}_2$. It has no root, since its values at $0$ and $1$ are $1$ and $1$, and the only irreducible quadratic over $\mathbb{F}_2$ is $x^2 + x + 1$, which does not divide it: modulo $x^2 + x + 1$ the congruence $x^2 \equiv x + 1$ gives $x^4 \equiv x^2 + 1 \equiv x$, so $x^4 + x + 1 \equiv 2x + 1 = 1$. So $\mathbb{F}_2[x]/(x^4 + x + 1)$ is a field with $16$ elements, written $\mathbb{F}_{16}$ for now. In it $\alpha^4 = \alpha + 1$, so multiplication by $\alpha$ is a shift of the word followed by an exclusive or with $0011$. The powers of $\alpha$ are listed in the Examples below.

**Example P6.7.9 (the field with nine elements again).** The polynomial $x^2 + x + 2$ over $\mathbb{F}_3$ has the values $2, 1, 2$ at $0, 1, 2$, so it has no root and by Theorem P6.3.110 it is irreducible. In $\mathbb{F}_3[x]/(x^2 + x + 2)$ the class $\alpha$ of $x$ has $\alpha^2 = -\alpha - 2 = 2\alpha + 1$. This is a second construction of a field with nine elements, different from $\mathbb{F}_3[x]/(x^2 + 1)$ of Example P6.3.109; Section 7.2 shows that the two are the same field with different names for the elements.

The hypothesis that $f$ is irreducible cannot be dropped. For $F = \mathbb{F}_2$ and $f = x^2 + 1 = (x + 1)^2$ the ring $F[x]/(f)$ has four elements, but $(x + 1)^2 = 0$ for the class of $x + 1$, so $x + 1$ is a nonzero element with no inverse. A polynomial of degree $n$ over $\mathbb{F}_2$ that is reducible gives a ring of size $2^n$ that is not a field. The theorem therefore produces a field of size $q^n$ exactly when $F$ has an irreducible polynomial of degree $n$, and Section 7.3 shows that one always exists.

Now turn to the structure that every finite field has. In characteristic $p$ the map $a \mapsto a^p$ respects sums by Theorem P6.3.27, and on a field with $p^n$ elements it turns out to be a permutation whose powers form a cyclic group of order exactly $n$.

**Definition P6.7.10 (the Frobenius map).** Let $K$ be a finite field of characteristic $p$. The Frobenius map of $K$ is $\sigma : K \to K$, $\sigma(a) = a^p$. Its iterates are $\sigma^k(a) = a^{p^k}$.

Node: none · Lean: `frobenius`, from Mathlib

**Example P6.7.11 (in $\mathbb{F}_5$).** On $\mathbb{F}_5$ the Frobenius map is the identity, since $a^5 = a$ for all residues $a$ by Theorem P6.1.52.

**Example P6.7.12 (in the field with nine elements).** In $K = \mathbb{F}_3[x]/(x^2 + 1)$ with $i$ the class of $x$, one has $i^3 = i \cdot i^2 = -i$, so $\sigma(a + bi) = a^3 + b^3 i^3 = a - bi$ for $a, b \in \mathbb{F}_3$, because $a^3 = a$ and $b^3 = b$. So here the Frobenius map acts as complex conjugation does on $a + bi$.

**Theorem P6.7.13 (the Frobenius map).** Let $K$ be a finite field with $p^n$ elements and $\sigma$ its Frobenius map.

1. The map $\sigma$ is a ring automorphism of $K$, that is, a bijection with $\sigma(a + b) = \sigma(a) + \sigma(b)$ and $\sigma(ab) = \sigma(a)\sigma(b)$.
2. Every $a \in K$ satisfies $a^{p^n} = a$, and the elements with $\sigma(a) = a$ are exactly the $p$ elements of the prime field.
3. The order of $\sigma$ in the group of permutations of $K$ is exactly $n$: $\sigma^k$ is the identity if and only if $n \mid k$.
4. Let $F$ be a subfield of $K$ with $q$ elements, $f \in F[x]$, and $a \in K$ with $f(a) = 0$. Then $f(a^q) = 0$.

Node: none · Lean: `FiniteField.frobeniusAlgEquiv`, `FiniteField.pow_card`, from Mathlib

*Proof.* Two counting facts do the work: on a finite set an injective map is a bijection, and a nonzero polynomial has no more roots than its degree. For (1), the map $\sigma$ respects sums by Theorem P6.3.27, and products and $1$ because $K$ is commutative. It is a ring homomorphism from a field, hence injective by Proposition P6.3.33, and so bijective since $K$ is finite.

For (2), the group $K^{\times}$ has $p^n - 1$ elements, so $a^{p^n - 1} = 1$ for $a \ne 0$ by Corollary P6.1.49, and $a^{p^n} = a$ for all $a$, including $0$. The prime field $P$ has $p$ elements, and the same argument for $P$ gives $a^p = a$ for $a \in P$. So the $p$ elements of $P$ are roots of $x^p - x$. This polynomial is nonzero of degree $p$ and has at most $p$ roots by Corollary P6.3.58. So its roots are exactly the elements of $P$.

For (3), $\sigma^n$ is the identity by (2). Suppose $\sigma^k$ is the identity for some $1 \le k < n$. Then all $p^n$ elements of $K$ are roots of the nonzero polynomial $x^{p^k} - x$ of degree $p^k < p^n$, which contradicts Corollary P6.3.58. So the least $k \ge 1$ with $\sigma^k = \mathrm{id}$ is $n$, and by Lemma P6.1.48 the power $\sigma^k$ is the identity if and only if $n \mid k$.

For (4), the map $a \mapsto a^q$ is a power of $\sigma$, since $q$ is a power of $p$ by the Proposition, so it respects sums and products. Each coefficient $c \in F$ satisfies $c^q = c$, by the argument of (2) applied to $F$. Write $f = \sum c_i x^i$. Then $f(a^q) = \sum c_i (a^q)^i = \sum c_i^q (a^i)^q = (\sum c_i a^i)^q = f(a)^q = 0$. $\square$

Part (4) says that the roots of a polynomial over $F$ come in families closed under the $q$-th power, which Section 7.3 turns into the roots of an irreducible polynomial.

### Examples

**Example P6.7.14 (the powers in $\mathbb{F}_{16}$).** Let $\alpha$ be the class of $x$ in $\mathbb{F}_2[x]/(x^4 + x + 1)$, and write an element $c_3 \alpha^3 + c_2 \alpha^2 + c_1 \alpha + c_0$ as the word $c_3 c_2 c_1 c_0$. Multiplication by $\alpha$ shifts the word left and, when a bit leaves the top, adds $0011$.

| $i$ | $\alpha^i$ | $i$ | $\alpha^i$ | $i$ | $\alpha^i$ |
|---|---|---|---|---|---|
| 0 | 0001 | 5 | 0110 | 10 | 0111 |
| 1 | 0010 | 6 | 1100 | 11 | 1110 |
| 2 | 0100 | 7 | 1011 | 12 | 1111 |
| 3 | 1000 | 8 | 0101 | 13 | 1101 |
| 4 | 0011 | 9 | 1010 | 14 | 1001 |

The next step gives $\alpha^{15} = \alpha(\alpha^3 + 1) = \alpha^4 + \alpha = (\alpha + 1) + \alpha = 1$. So $\alpha^{15} = 1$, the powers $\alpha^0, \dots, \alpha^{14}$ are all different, and they are the $15$ nonzero words. The class $\alpha$ therefore has order $15$ and generates the multiplicative group. The table is a table of antilogarithms, and read backwards it is a table of logarithms: the word $0111$ is $\alpha^{10}$. A product of two words is the word of $\alpha^{i+j \bmod 15}$. For $(\alpha^3 + \alpha + 1)(\alpha^2 + \alpha) = \alpha^7 \alpha^5 = \alpha^{12} = 1111$, and expansion agrees: $(x^3 + x + 1)(x^2 + x) = x^5 + x^4 + x^3 + x$, and with $x^4 = x + 1$ and $x^5 = x^2 + x$ this is $x^3 + x^2 + x + 1$.

**Example P6.7.15 (an inverse by the extended algorithm).** The inverse of $g = x^3 + x + 1$ in $\mathbb{F}_2[x]/(x^4 + x + 1)$ comes from two divisions: $x^4 + x + 1 = x \cdot g + (x^2 + 1)$ and $g = x(x^2 + 1) + 1$. Back substitution gives $1 = g + x(x^2 + 1) = g + x(f + xg) = (1 + x^2) g + x f$ for $f = x^4 + x + 1$. So the inverse is $x^2 + 1$, the word $0101$. The table agrees: $g$ is $\alpha^7$, its inverse is $\alpha^{15 - 7} = \alpha^8 = 0101$.

**Example P6.7.16 (powers in the second field with nine elements).** In $\mathbb{F}_3[x]/(x^2 + x + 2)$ the powers of $\alpha$ are
$$1,\ \alpha,\ 2\alpha + 1,\ 2\alpha + 2,\ 2,\ 2\alpha,\ \alpha + 2,\ \alpha + 1,\ 1,$$
each obtained from the last by multiplying by $\alpha$ and replacing $\alpha^2$ by $2\alpha + 1$; for instance $\alpha \cdot (2\alpha + 1) = 2\alpha^2 + \alpha = 2(2\alpha + 1) + \alpha = 5\alpha + 2 = 2\alpha + 2$. So $\alpha$ has order $8$ and generates the nonzero elements. In the field $\mathbb{F}_3[x]/(x^2 + 1)$ the class of $x$ has order only $4$, so it does not generate; the same field has the generator $1 + i$.

**Example P6.7.17 (the Frobenius map on $\mathbb{F}_{16}$).** Squaring sends $\alpha \mapsto \alpha^2 \mapsto \alpha^4 \mapsto \alpha^8 \mapsto \alpha^{16} = \alpha$, so the orbit of $\alpha$ under $\sigma$ has the four elements $0010, 0100, 0011, 0101$. The fixed points of $\sigma^2$ are the roots of $x^4 - x$, and the table shows that they are $0$, $1$, $\alpha^5 = 0110$ and $\alpha^{10} = 0111$: indeed $\alpha^{20} = \alpha^5$ and $\alpha^5 + \alpha^{10} = 0110 + 0111 = 0001 = 1$. These four elements form a field with four elements inside $\mathbb{F}_{16}$.

**Example P6.7.18 (squaring is linear over $\mathbb{F}_2$).** By part (1) of the theorem, $a \mapsto a^2$ respects sums, so on the words of $\mathbb{F}_{16}$ it is a map that is linear over $\mathbb{F}_2$, and it is given by a bit matrix. The words $1, \alpha, \alpha^2, \alpha^3$ square to $0001$, $0100$, $0011$ and $1100$, since $\alpha^6 = 1100$. So the word $a_3 a_2 a_1 a_0$ squares to the word with the bits $a_3,\ a_1 + a_3,\ a_2,\ a_0 + a_2$, from the left. For $a = 1011$ this gives the bits $1,\ 1 + 1,\ 0,\ 1 + 0$, that is, $1001$, which is $\alpha^{14}$, and indeed $a = \alpha^7$ and $(\alpha^7)^2 = \alpha^{14}$.

### Exercises

Exercises 1 to 4 are hand computations in the small fields, and Exercise 5 shows that the additive group is always a sum of copies of $\mathbb{Z}/p$. Exercises 6 and 7 use the Frobenius map to compute, and Exercises 8 and 9 go further: the trace is a first example of a map from a large field to a small one that is defined by Frobenius powers, and the bit matrix of squaring ties the section to linear algebra over $\mathbb{F}_2$.

1. [10] Which of the numbers $9, 10, 12, 16, 18, 25, 27, 30$ cannot be the number of elements of a field? Give the reason for each.
2. [M20] Let $a$ be the class of $x$ in $\mathbb{F}_2[x]/(x^3 + x^2 + 1)$. List $a^0, \dots, a^7$ as polynomials of degree less than $3$, show that this field has $8$ elements, and solve $(a + 1) z = a^2$ for $z$.
3. [M22] In $\mathbb{F}_3[x]/(x^2 + x + 2)$ find the inverse of $x + 2$ by the extended algorithm, and check the answer against the list of powers of $\alpha$.
4. [M20] Show that $\mathbb{F}_2[x]/(x^4 + x^2 + 1)$ is not a field. Find its nonzero elements without an inverse, and count the units.
5. [M20] Prove that $p \cdot a = 0$ for each element $a$ of a field of characteristic $p$. Conclude that the field with four elements is not $\mathbb{Z}/4$ and that its additive group is not cyclic.
6. [M25] In $\mathbb{F}_9 = \mathbb{F}_3[x]/(x^2 + 1)$ prove $(a + bi)^4 = a^2 + b^2$ for $a, b \in \mathbb{F}_3$. Find the four elements with $z^4 = 1$ and the four with $z^4 = -1$.
7. [M25] Let $K$ have $2^n$ elements. Show that each $a \in K$ has exactly one square root in $K$, namely $a^{2^{n-1}}$. In $\mathbb{F}_{16}$ find the square root of $\alpha^3$ by this rule and by the table.
8. [M28] Let $K$ have $2^n$ elements and put $\operatorname{Tr}(a) = a + a^2 + a^4 + \cdots + a^{2^{n-1}}$. Prove that $\operatorname{Tr}(a) \in \{0, 1\}$, that $\operatorname{Tr}(a + b) = \operatorname{Tr}(a) + \operatorname{Tr}(b)$, and that $\operatorname{Tr}(a) = 1$ for some $a$. Deduce that exactly $2^{n-1}$ elements have trace $0$.
9. [M25] Write the $4 \times 4$ bit matrix $S$ of the squaring map of $\mathbb{F}_{16}$ in the basis $1, \alpha, \alpha^2, \alpha^3$. Prove that $S^4$ is the identity and that $S^k$ is not the identity for $k = 1, 2, 3$.

### Lean

Mathlib proves the main facts of this section: a finite field has $p^n$ elements (`FiniteField.card`), every element satisfies $a^q = a$ (`FiniteField.pow_card`), the Frobenius map is an automorphism (`FiniteField.frobeniusAlgEquiv`), and the Galois group of a finite extension of finite fields is cyclic. The quotient $F[x]/(f)$ by an irreducible $f$ is a field there as well, under the name `AdjoinRoot`. These statements are about an abstract finite field, so they say nothing about the tables of the small fields above; those rest on the hand computations, which the reader can repeat.

### Notes and history

Galois introduced the finite fields in 1830, as the "imaginary roots" of a congruence modulo a prime, and Moore proved in 1893 that every finite field is of this kind and that two fields with the same number of elements agree. Kronecker's construction of a root by a quotient ring is the one used here. TAOCP Section 3.2.2 uses the field with $2^n$ elements for sequences of random bits, and Section 4.6.2 uses the finite fields for the factoring of polynomials. `Sho09` develops the fields in its Chapter 19, and `LiNi97` builds them in its second chapter, with the Frobenius map as the basic tool.
