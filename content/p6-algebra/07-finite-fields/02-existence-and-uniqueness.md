---
title: Existence and uniqueness of finite fields
sources: [Sho09, LiNi97, GaGe13]
reads_with: [Sho09:19, LiNi97:2]
requires: [P1, P6.1, P6.3, P6.4, P6.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Existence and uniqueness of finite fields

### Statement

Section 7.1 showed that the size of a finite field is a prime power $p^n$ and built a field of that size whenever an irreducible polynomial of degree $n$ over $\mathbb{F}_p$ is at hand. Two questions remain. Is there a field of size $p^n$ for every $n$, without searching for a polynomial? And do the different constructions, such as $\mathbb{F}_3[x]/(x^2 + 1)$ and $\mathbb{F}_3[x]/(x^2 + x + 2)$, give different fields? The answers are yes and no, and both come from one polynomial, $x^q - x$, whose roots are exactly the elements of a field with $q$ elements.

The polynomial has the best property that a polynomial can have for counting roots: it has no repeated root.

**Lemma P6.7.19 (roots of $x^q - x$).** Let $p$ be a prime, $q = p^n$, $L$ a field of characteristic $p$, and $R$ the set of roots of $f = x^q - x$ in $L$. Then $R$ is a subfield of $L$, and no root of $f$ is repeated. If $R$ has $q$ elements, then $f = \prod_{a \in R} (x - a)$ in $L[x]$.

Node: none · Lean: not yet stated

*Proof.* The derivative of $f$ is $q x^{q-1} - 1 = -1$, because $q = 0$ in characteristic $p$. By Theorem P6.3.74 a root $c$ is repeated only if $f'(c) = 0$, and $f'(c) = -1 \ne 0$, so no root is repeated. If $R = \{a_1, \dots, a_q\}$ has $q$ elements, then $\prod (x - a_i)$ divides $f$: the monic polynomials $x - a_i$ are different irreducibles, each divides $f$ by the factor theorem, and unique factorization (Theorem P6.3.113) puts their product into the factorization of $f$. Both are monic of degree $q$, so they are equal.

For the subfield, put $\sigma(a) = a^p$ and let $\psi = \sigma^n$, so $\psi(a) = a^q$. By Theorem P6.3.27 the map $\psi$ respects sums and products. Hence $R = \{a : \psi(a) = a\}$ contains $0$ and $1$, and for $a, b \in R$ it contains $a - b$ (as $\psi(a - b) = \psi(a) - \psi(b)$) and $ab$, and also $a^{-1}$ for $a \ne 0$, because $\psi(a^{-1}) = \psi(a)^{-1}$. So $R$ is a subfield. $\square$

**Example P6.7.20 (the roots in $\mathbb{F}_5$).** In $\mathbb{F}_5$, $x^5 - x = x(x - 1)(x - 2)(x - 3)(x - 4)$, as in Example P6.3.115. There are $5$ roots in the field, so the field is all of $R$.

**Example P6.7.21 (the roots in $\mathbb{F}_{16}$ of $x^4 - x$).** The elements $a$ of $\mathbb{F}_{16}$ with $a^4 = a$ are $0, 1, \alpha^5, \alpha^{10}$ in the notation of Section 7.1, and they form a field with four elements, the field $R$ of the Lemma for $q = 4$.

Lemma P6.7.19 gives existence once there is some field $L$ in which $x^q - x$ has $q$ different roots. A polynomial always has such a field, and building it only repeats the quotient construction of Section 7.1.

**Lemma P6.7.22 (a field where a polynomial splits).** Let $F$ be a field and $f \in F[x]$ of degree $m \ge 1$. There is a field $L \supseteq F$ such that $f = c \prod_{i=1}^{m} (x - a_i)$ with $c, a_i \in L$. The field $L$ is called a splitting field.

Node: none · Lean: `Polynomial.SplittingField`, from Mathlib

*Proof.* Induction on $m$. For $m = 1$ take $L = F$. For $m > 1$ choose an irreducible factor $g$ of $f$, which exists by Theorem P6.3.113, and let $E = F[x]/(g)$. It is a field containing $F$, by Theorem P6.3.107, and the class $a$ of $x$ is a root of $g$, hence of $f$. So $f = (x - a) h$ in $E[x]$ by the factor theorem, with $\deg h = m - 1$. By induction there is a field $L \supseteq E$ in which $h$ splits, and then $f$ splits in $L$. $\square$

**Theorem P6.7.23 (existence of finite fields).** For each prime $p$ and each $n \ge 1$ there is a field with exactly $p^n$ elements.

Node: none · Lean: `GaloisField.card`, from Mathlib

*Proof.* Put $q = p^n$, and let $L$ be a splitting field of $f = x^q - x$ over $\mathbb{F}_p$. The polynomial $f$ splits in $L$ into $q$ linear factors, and by Lemma P6.7.19 no root is repeated, so $f$ has $q$ different roots in $L$. By the same Lemma the set $R$ of these roots is a subfield of $L$, and it has $q$ elements. $\square$

**Example P6.7.24 (a field with $8$ elements without a chosen polynomial).** Take $p = 2$, $n = 3$. Over $\mathbb{F}_2$, $x^8 - x = x(x + 1)(x^3 + x + 1)(x^3 + x^2 + 1)$, as expansion confirms. Adjoining a root $a$ of $x^3 + x + 1$ gives $\mathbb{F}_2[x]/(x^3 + x + 1)$, in which Lemma P6.7.19 finds $8$ roots of $x^8 - x$; in this example they are all of the elements. The field is the field with eight elements.

**Example P6.7.25 (what the theorem does not give).** The proof gives a field, but not a list of its elements or an irreducible polynomial. For $p = 2$ and $n = 100$ it shows that $\mathbb{F}_{2^{100}}$ exists. To compute in it one needs an irreducible polynomial of degree $100$, and Section 7.3 shows that there are many of them.

Next, uniqueness. Two fields with the same number of elements should be the same field with the elements renamed. The proof compares them through the polynomial that a generator of the multiplicative group satisfies.

**Theorem P6.7.26 (the multiplicative group is cyclic).** Let $K$ be a finite field with $q$ elements. The group $K^{\times}$ is cyclic of order $q - 1$. Its generators are the primitive elements of $K$, and there are $\varphi(q - 1)$ of them.

Node: none · Lean: `isCyclic_subgroup_units`, from Mathlib

*Proof.* The idea is to count the elements of each order: a polynomial has few roots, so the field allows at most $\varphi(d)$ elements of order $d$, and these bounds add up to exactly $q - 1$, so none of them can fall short, not even the one for $d = q - 1$. For a divisor $d$ of $q - 1$ let $c(d)$ be the number of elements of order $d$ in $K^{\times}$. The order of each element divides $q - 1$ by Corollary P6.1.49, so $\sum_{d \mid q - 1} c(d) = q - 1$. Suppose $c(d) > 0$ and let $a$ have order $d$. The $d$ powers $1, a, \dots, a^{d-1}$ are different by Lemma P6.1.48, and each is a root of $x^d - 1$, which has at most $d$ roots in the field $K$ by Corollary P6.3.58. So these powers are all the roots of $x^d - 1$. An element of order $d$ is such a root, hence it lies in the cyclic group $\langle a \rangle$ of order $d$, and that group has exactly $\varphi(d)$ elements of order $d$ by Theorem P6.1.77. Hence $c(d)$ is either $0$ or $\varphi(d)$, and in both cases $c(d) \le \varphi(d)$. Now
$$q - 1 = \sum_{d \mid q - 1} c(d) \le \sum_{d \mid q - 1} \varphi(d) = q - 1,$$
where the last step is the identity of Theorem P6.1.77. So equality holds term by term, and in particular $c(q - 1) = \varphi(q - 1) \ge 1$: some element has order $q - 1$, and its powers are all of $K^{\times}$. The number of generators of a cyclic group of order $q - 1$ is $\varphi(q - 1)$ by Corollary P6.1.71. The same count, for any finite group in which $x^d = 1$ has at most $d$ solutions, is Theorem P6.1.92, and Theorem P6.3.64 applies it to the finite subgroups of the units of any field. $\square$

**Example P6.7.27 ($\mathbb{F}_9$ and $\mathbb{F}_{16}$).** The group $\mathbb{F}_9^{\times}$ has order $8$ and $\varphi(8) = 4$ generators, in $\mathbb{F}_3[x]/(x^2 + x + 2)$ the powers $\alpha, \alpha^3, \alpha^5, \alpha^7$, that is $\alpha$, $2\alpha + 2$, $2\alpha$, $\alpha + 1$. The group $\mathbb{F}_{16}^{\times}$ has order $15$ and $\varphi(15) = 8$ generators, the powers $\alpha^k$ with $\gcd(k, 15) = 1$, in the notation of Section 7.1.

**Example P6.7.28 (a non-generator).** In $\mathbb{F}_{16}$ the element $\alpha^3$ has order $5$, and $\alpha^5$ has order $3$. Both lie in the cyclic group of order $15$ and neither generates it.

A generator $\gamma$ of $K^{\times}$ gives $K = \mathbb{F}_p[\gamma]$, since every nonzero element is a power of $\gamma$. So $K$ is a quotient of $\mathbb{F}_p[x]$ by the polynomial that $\gamma$ satisfies, and this polynomial is the same up to renaming in any field of the same size.

**Definition P6.7.29 (the minimal polynomial over $\mathbb{F}_p$).** Let $K$ be a finite field of characteristic $p$ and $a \in K$. The minimal polynomial of $a$ over $\mathbb{F}_p$ is the monic polynomial $m \in \mathbb{F}_p[x]$ of least degree with $m(a) = 0$.

Node: none · Lean: `minpoly`, from Mathlib

**Example P6.7.30 (in $\mathbb{F}_{16}$).** The element $\alpha$ of Section 7.1 has the minimal polynomial $x^4 + x + 1$, by construction. The element $\alpha^5$ has the minimal polynomial $x^2 + x + 1$, because $\alpha^{10} + \alpha^5 + 1 = 0111 + 0110 + 0001 = 0000$, and no polynomial of degree $1$ vanishes at it since $\alpha^5 \notin \{0, 1\}$.

**Example P6.7.31 (in $\mathbb{F}_9$).** In $\mathbb{F}_3[x]/(x^2 + 1)$ the element $i$ has the minimal polynomial $x^2 + 1$. The element $1 + i$ has $(1 + i)^2 = 2i$ and $(1 + i)^2 - 2(1 + i) + 2 = 2i - 2 - 2i + 2 = 0$, so its minimal polynomial is $x^2 - 2x + 2 = x^2 + x + 2$.

**Proposition P6.7.32 (the minimal polynomial).** Let $a \in K$, with $K$ finite of characteristic $p$. The evaluation map $\mathrm{ev}_a : \mathbb{F}_p[x] \to K$, $g \mapsto g(a)$, has the kernel $(m)$ where $m$ is the minimal polynomial of $a$. The polynomial $m$ is unique and irreducible, it divides each $g$ with $g(a) = 0$, and the image $\mathbb{F}_p[a]$ is a subfield of $K$ isomorphic to $\mathbb{F}_p[x]/(m)$, with $p^{\deg m}$ elements.

Node: none · Lean: `minpoly.dvd`, `minpoly.irreducible`, from Mathlib

*Proof.* The kernel is an ideal by Proposition P6.3.82, and it is not zero, since $a^{|K|} - a = 0$ by Theorem P6.7.13(2), so $x^{|K|} - x$ is in it. Since $\mathbb{F}_p[x]$ is a PID by Theorem P6.3.89, the kernel is generated by one monic polynomial $m$, and each element of the kernel is a multiple of $m$. So $m$ is a monic polynomial of the least degree with $m(a) = 0$, and it is unique, since two such polynomials divide each other and are monic. If $m = gh$ with factors of smaller degree, then $g(a) h(a) = 0$ in the field $K$ gives $g(a) = 0$ or $h(a) = 0$, against the minimality of $\deg m$, so $m$ is irreducible. By the first isomorphism theorem P6.3.100 the image is isomorphic to $\mathbb{F}_p[x]/(m)$, which is a field with $p^{\deg m}$ elements by Theorem P6.3.107. $\square$

**Theorem P6.7.33 (uniqueness of finite fields).** Let $K$ and $K'$ be fields with $q = p^n$ elements. Then there is a ring isomorphism $K \to K'$.

Node: none · Lean: `FiniteField.ringEquivOfCardEq`, from Mathlib

*Proof.* The idea is to move a generator of $K^{\times}$ to a root of its minimal polynomial in $K'$. Both fields have characteristic $p$ by Proposition P6.7.4, and every element of each field is a root of $x^q - x$. Let $\gamma$ generate $K^{\times}$, let $m$ be its minimal polynomial over $\mathbb{F}_p$, and note $\mathbb{F}_p[\gamma] = K$, since every nonzero element is a power of $\gamma$. By Proposition P6.7.32, $K \cong \mathbb{F}_p[x]/(m)$ with $p^{\deg m} = q$, so $\deg m = n$. The polynomial $m$ divides $x^q - x$, since $\gamma^q - \gamma = 0$. In $K'$ the polynomial $x^q - x$ is the product $\prod_{b \in K'} (x - b)$ by Lemma P6.7.19, since $K'$ has $q$ different roots of it. By unique factorization in $K'[x]$ (Theorem P6.3.113), the divisor $m$ is a product of some of the factors $x - b$, so $m$ has a root $\gamma' \in K'$. Then $\mathrm{ev}_{\gamma'} : \mathbb{F}_p[x] \to K'$ has $m$ in its kernel, so the minimal polynomial of $\gamma'$ divides $m$, and since $m$ is irreducible and the minimal polynomial has positive degree, they are equal. By Proposition P6.7.32 again, $\mathbb{F}_p[\gamma']$ has $p^n = q$ elements, so $\mathbb{F}_p[\gamma'] = K'$ and $\mathbb{F}_p[x]/(m) \cong K'$. The composite $K \cong \mathbb{F}_p[x]/(m) \cong K'$ sends $\gamma$ to $\gamma'$. $\square$

The uniqueness means that the notation $\mathbb{F}_q$ for the field with $q$ elements is justified, with the understanding that its elements may be named in several ways. The isomorphism is not unique: there are exactly $n$ of them, one for each conjugate of $\gamma'$ (Exercise 4 of this section).

**Example P6.7.34 (two fields with nine elements).** The fields $K = \mathbb{F}_3[x]/(x^2 + 1)$ and $K' = \mathbb{F}_3[x]/(x^2 + x + 2)$ are isomorphic. The element $1 + i$ generates $K^{\times}$ and has the minimal polynomial $x^2 + x + 2$ (Example above), so the proof gives $K' \to K$, $\alpha \mapsto 1 + i$. Check on a power: $\alpha^7 = \alpha + 1 \mapsto (1 + i) + 1 = 2 + i$, and $(1 + i)^7 = i(1 + i) = 2 + i$ since $(1 + i)^2 = 2i$, $(1 + i)^4 = 4 i^2 = 2$ and $(1 + i)^6 = 2 \cdot 2i = i$.

**Example P6.7.35 (two fields with eight elements).** In $K = \mathbb{F}_2[x]/(x^3 + x + 1)$ with $a$ the class of $x$, the polynomial $x^3 + x^2 + 1$ has the roots $a + 1$, $a^2 + 1$ and $a^2 + a + 1$. Indeed $(a + 1)^3 + (a + 1)^2 + 1 = (a^3 + a^2 + a + 1) + (a^2 + 1) + 1 = a^3 + a + 1 = 0$. So $\mathbb{F}_2[x]/(x^3 + x^2 + 1) \cong K$ by $x \mapsto a + 1$. The three roots are $a + 1$, its square $a^2 + 1$, and $(a^2 + 1)^2 = a^4 + 1 = a^2 + a + 1$.

The cyclic group of a finite field and its Frobenius map determine the subfields.

**Theorem P6.7.36 (the subfields).** Let $K$ be a field with $p^n$ elements. Each subfield of $K$ has $p^d$ elements for a divisor $d$ of $n$. Conversely, for each divisor $d$ of $n$, $K$ has exactly one subfield with $p^d$ elements, namely $\{a \in K : a^{p^d} = a\}$.

Node: none · Lean: `FiniteField.nonempty_algHom_iff_finrank_dvd`, from Mathlib

*Proof.* The idea is that the subfield with $p^d$ elements has to consist of roots of $x^{p^d} - x$, and a divisibility of polynomials shows that this polynomial splits in $K$ exactly when $d \mid n$. Let $F$ be a subfield with $|F| = p^d$. By Proposition P6.7.4, $|K| = |F|^k$, so $p^n = p^{dk}$ and $d \mid n$. Each $a \in F$ satisfies $a^{p^d} = a$, by Theorem P6.7.13(2) applied to $F$. So $F \subseteq S_d := \{a \in K : a^{p^d} = a\}$. The polynomial $x^{p^d} - x$ has at most $p^d$ roots, so $|S_d| \le p^d = |F|$ and hence $F = S_d$. This shows uniqueness.

For existence let $d \mid n$ and put $n = dk$. The set $S_d$ is the set of fixed points of the automorphism $\sigma^d$ of $K$, so it is a subfield by the argument of Lemma P6.7.19. It has exactly $p^d$ elements, as follows. Write $y = x^{p^d - 1}$. Then $y - 1$ divides $y^{k'} - 1 = (y - 1)(y^{k'-1} + \cdots + 1)$ for each $k' \ge 1$. Now $p^n - 1 = (p^d - 1) k'$ with $k' = 1 + p^d + \cdots + p^{d(k-1)}$, so $x^{p^d - 1} - 1$ divides $x^{p^n - 1} - 1$. The last polynomial has the $p^n - 1$ roots $K^{\times}$, hence it is $\prod_{a \in K^{\times}} (x - a)$, and its divisor $x^{p^d - 1} - 1$ is a product of $p^d - 1$ of these factors, by unique factorization. So $p^d - 1$ nonzero elements of $K$ are roots of it, and with $0$ these are $p^d$ elements of $S_d$. Since $|S_d| \le p^d$, $|S_d| = p^d$. $\square$

**Example P6.7.37 (the subfields of $\mathbb{F}_{2^{12}}$).** The divisors of $12$ are $1, 2, 3, 4, 6, 12$, so the field $\mathbb{F}_{2^{12}}$ has exactly six subfields, with $2, 4, 8, 16, 64$ and $4096$ elements. The field with $16$ elements lies in $\mathbb{F}_{2^{12}}$ together with the field of $4$ elements, since $2 \mid 4$, but the field with $8$ elements does not lie in the field with $16$ elements, since $3 \nmid 4$.

**Example P6.7.38 (the lattice of subfields of $\mathbb{F}_{3^{6}}$).** The divisors $1, 2, 3, 6$ of $6$ give subfields with $3, 9, 27, 729$ elements. The subfield $\mathbb{F}_9$ is contained in $\mathbb{F}_{3^6}$ because $2 \mid 6$, and it is not contained in $\mathbb{F}_{27}$ because $2 \nmid 3$. For two subfields of sizes $3^a$ and $3^b$ the intersection has $3^{\gcd(a, b)}$ elements (Exercise 9): $\mathbb{F}_9 \cap \mathbb{F}_{27} = \mathbb{F}_3$.

### Examples

**Example P6.7.39 (a generator found by search).** The element $\alpha$ of Example P6.7.14 generates $\mathbb{F}_{16}^{\times}$, but in $\mathbb{F}_2[x]/(x^4 + x^3 + x^2 + x + 1)$ the class of $x$ has order $5$ since $x^5 - 1 = (x - 1)(x^4 + x^3 + x^2 + x + 1)$. This field also has $16$ elements, and it has a generator, for instance $x + 1$, but the class of $x$ is not one. So an irreducible polynomial does not always make $x$ a generator, and the polynomials for which it does are the primitive polynomials of Section 7.3.

**Example P6.7.40 (Wilson's theorem in a field).** For a field with $q$ elements, $x^{q-1} - 1 = \prod_{a \ne 0} (x - a)$ by Lemma P6.7.19 after division by $x$. The constant terms give $-1 = (-1)^{q-1} \prod_{a \ne 0} a$, so the product of the nonzero elements is $-1$ for odd $q$, and for $q$ even it is $1 = -1$ since $-1 = 1$ in characteristic $2$. In $\mathbb{F}_{16}$ the product of all nonzero elements is $\alpha^{0 + 1 + \cdots + 14} = \alpha^{105} = (\alpha^{15})^7 = 1$.

### Exercises

Exercises 1 to 3 compute with the uniqueness theorem in small fields. Exercises 4 to 7 use the cyclic group of the nonzero elements, and Exercise 7 is a Euler criterion for every finite field. Exercises 8 and 9 test the proof of the theorem on subfields and prove a statement on intersections.

1. [M20] List the subfields of $\mathbb{F}_{2^{12}}$ and of $\mathbb{F}_{5^{8}}$ by their number of elements, and say for each pair whether one contains the other.
2. [M22] In $K = \mathbb{F}_3[x]/(x^2 + 1)$ find all the roots of $x^2 + x + 2$, and write the two isomorphisms $\mathbb{F}_3[x]/(x^2 + x + 2) \to K$ by the images of the powers $\alpha, \dots, \alpha^8$.
3. [M25] Show that $\mathbb{F}_2[x]/(x^3 + x^2 + 1)$ and $\mathbb{F}_2[x]/(x^3 + x + 1)$ are isomorphic and give all three isomorphisms. Show that none of them sends the class of $x$ to the class of $x$.
4. [M25] Prove that a field with $p^n$ elements has exactly $n$ ring automorphisms (and so exactly $n$ isomorphisms to any other field with $p^n$ elements), and that they are the powers $\sigma^k$ of the Frobenius map.
5. [M25] Let $K$ be a field with $q$ elements and $k \ge 1$. Prove that the power sum $\sum_{a \in K} a^k$ is $-1$ if $(q - 1) \mid k$ and $0$ otherwise, and check the claim in $\mathbb{F}_7$ for $k = 1, \dots, 12$.
6. [M25] Prove that in a finite field of odd size $q$ each element is a sum of two squares. Hint: count the squares.
7. [M25] Let $q$ be odd. Prove that $a \in \mathbb{F}_q^{\times}$ is a square if and only if $a^{(q-1)/2} = 1$, that exactly $(q - 1)/2$ nonzero elements are squares, and that in a field of even size every element is a square.
8. [M28] Let $K$ have $q$ elements and $L \supseteq K$ have $q^m$ elements. Prove that the map $N(a) = a^{(q^m - 1)/(q - 1)}$ sends $L^{\times}$ onto $K^{\times}$ and that each element of $K^{\times}$ has $(q^m - 1)/(q - 1)$ preimages.
9. [M30] Let $K$ be a finite field of characteristic $p$ that contains subfields with $p^a$ and $p^b$ elements. Prove that their intersection has $p^{\gcd(a,b)}$ elements, and that the smallest subfield of $K$ that contains both has $p^{\mathrm{lcm}(a,b)}$ elements.

### Lean

Mathlib has the splitting field of $x^{p^n} - x$ over `ZMod p` as `GaloisField`, proves that it has $p^n$ elements (`GaloisField.card`), and proves the uniqueness: two finite fields with the same number of elements are isomorphic (`FiniteField.algEquivOfCardEq` and `FiniteField.ringEquivOfCardEq`). It also proves that a finite field has a cyclic group of units (an instance of `IsCyclic` for the units of a finite field, from `Mathlib/RingTheory/IntegralDomain.lean`) and the criterion for a field embedding in terms of degrees (`FiniteField.nonempty_algHom_iff_finrank_dvd`), which is the theorem on subfields in the language of dimension. The proofs of this section are on paper, and Lean works with the abstract fields, not with the tables above.

### Notes and history

Galois constructed the fields $\mathbb{F}_{p^n}$ in 1830 as the field generated by a root of an irreducible congruence of degree $n$ modulo $p$, and Moore's theorem of 1893 is the uniqueness. The route through $x^q - x$ is the one of most modern texts; the other route, through a count of irreducible polynomials, is in Section 7.3 and also gives the existence. `LiNi97` proves the existence and the uniqueness in its Chapter 2, and `Sho09` in Chapter 19. TAOCP Section 3.2.2 uses the existence of a primitive element for the sequences of maximal period.
