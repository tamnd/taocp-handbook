---
title: Groups and subgroups
sources: [Sho09, Knu97b]
reads_with: [Sho09:6]
requires: [P1, P2.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Groups and subgroups

### Statement

Adding integers, multiplying residues and composing permutations obey the same rules of calculation. This section proves those rules once, from three axioms. The running examples are the integers, the residues modulo $n$, the units modulo $n$ and the permutations of three letters.

**Definition P6.1.1 (group).** A group is a set $G$ with an operation that sends two elements $a$ and $b$ to an element $ab$ of $G$, and that has three properties. The operation is associative: $(ab)c = a(bc)$ for all $a, b, c$. There is an identity $e$ with $ea = ae = a$ for all $a$. Each $a$ has an inverse $a^{-1}$ with $aa^{-1} = a^{-1}a = e$. The number of elements of $G$ is its order $|G|$, which may be infinite.

When the operation is written as $+$, the identity is written $0$ and the inverse of $a$ is $-a$.

**Example P6.1.2 (the integers and the residues).** The set $\mathbb{Z}$ with addition is a group of infinite order, with identity $0$ and inverse $-a$. The set $\mathbb{Z}/n = \{0, 1, \dots, n-1\}$ with addition modulo $n$ is a group of order $n$. In the table for $n = 4$ each row is a shift of the first, and each element has the inverse $4 - a$, except $0$, which is its own inverse.

| $+$ | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| 0 | 0 | 1 | 2 | 3 |
| 1 | 1 | 2 | 3 | 0 |
| 2 | 2 | 3 | 0 | 1 |
| 3 | 3 | 0 | 1 | 2 |

Multiplication gives a second kind of example, provided that elements without an inverse are left out.

**Example P6.1.3 (units modulo 12).** Let $G = \{1, 5, 7, 11\}$ with multiplication modulo $12$. A product of two elements stays in $G$, since $\gcd(ab, 12) = 1$ when $\gcd(a, 12) = \gcd(b, 12) = 1$. The identity is $1$, and every diagonal entry of the table is $1$, so each element is its own inverse. Associativity is inherited from the integers. The residues $0, 2, 3, 4, 6, 8, 9, 10$ are missing because none of them has an inverse modulo $12$.

| $\cdot$ | 1 | 5 | 7 | 11 |
|---|---|---|---|---|
| 1 | 1 | 5 | 7 | 11 |
| 5 | 5 | 1 | 11 | 7 |
| 7 | 7 | 11 | 1 | 5 |
| 11 | 11 | 7 | 5 | 1 |

The axioms ask for little, yet they force identities and inverses to be unique, inverses to reverse a product, and cancellation to hold.

**Lemma P6.1.4 (first consequences).** In every group $G$:

- (i) the identity is unique;
- (ii) the inverse of an element is unique;
- (iii) $(a^{-1})^{-1} = a$ and $(ab)^{-1} = b^{-1} a^{-1}$;
- (iv) if $ab = ac$ then $b = c$, and if $ba = ca$ then $b = c$;
- (v) for all $a$ and $b$ the equation $ax = b$ has exactly one solution $x = a^{-1} b$.

Lean: Mathlib `inv_unique`, `mul_inv_rev` and `mul_left_cancel` (proved in Mathlib).

Every part has the same method: put an identity or an inverse at the right place, and let associativity regroup the factors. *Proof.* (i) If $e$ and $e'$ are two identities, then $e = ee' = e'$, the first step because $e'$ is an identity and the second because $e$ is one. (ii) If $b$ and $c$ are two inverses of $a$, then $b = be = b(ac) = (ba)c = ec = c$. (iii) The element $a$ satisfies the two equations that define the inverse of $a^{-1}$, so $a = (a^{-1})^{-1}$ by (ii). Also $(ab)(b^{-1}a^{-1}) = a(bb^{-1})a^{-1} = aa^{-1} = e$, and the product in the other order is $e$ in the same way, so $b^{-1}a^{-1}$ is the inverse of $ab$. (iv) Multiply $ab = ac$ on the left by $a^{-1}$ and use associativity. The second claim is the same on the right. (v) The element $a^{-1}b$ is a solution, since $a(a^{-1}b) = b$. If $ax = b$, then $x = a^{-1}(ax) = a^{-1}b$. $\square$

Parts (iv) and (v) say something visible about a finite table: a row holds no element twice, by (iv), and holds every element, by (v). So the table of a finite group is a Latin square, with each element once in each row and once in each column, as both tables above show.

Both tables are symmetric about the diagonal. The axioms do not demand this, and the next definition names it.

**Definition P6.1.5 (abelian group).** A group is abelian when $ab = ba$ for all $a$ and $b$.

**Example P6.1.6 (abelian).** The groups $\mathbb{Z}$, $\mathbb{Z}/n$ and the group of units modulo $12$ are abelian, which is why the tables above are symmetric about the diagonal.

**Example P6.1.7 (a group that is not abelian).** Let $S_3$ be the set of the six bijections of $\{1, 2, 3\}$ onto itself, with the product $(fg)(x) = f(g(x))$, so that the right factor acts first. Write a bijection $f$ as the word $f(1)\, f(2)\, f(3)$. Let $s = 213$ swap $1$ and $2$ and let $t = 132$ swap $2$ and $3$. Then $st$ sends $1 \mapsto 1 \mapsto 2$, $2 \mapsto 3 \mapsto 3$ and $3 \mapsto 2 \mapsto 1$, so $st = 231$. In the other order, $ts$ sends $1 \mapsto 2 \mapsto 3$, $2 \mapsto 1 \mapsto 1$ and $3 \mapsto 3 \mapsto 2$, so $ts = 312$. Since $231 \ne 312$, the group $S_3$ is not abelian. Chapter 2 studies these groups.

The even integers sit inside the integers and form a group by themselves. A group inside a group is common enough to need a name.

**Definition P6.1.8 (subgroup).** A subset $H$ of a group $G$ is a subgroup when $H$ is a group under the operation of $G$. The notation is $H \le G$. The identity of $H$ is then the identity of $G$, and the inverse in $H$ of $a$ is the inverse in $G$.

**Example P6.1.9 (subgroups of $\mathbb{Z}/12$ and of the integers).** The set $\{0, 3, 6, 9\}$ is a subgroup of $\mathbb{Z}/12$. The set $2\mathbb{Z}$ of even integers is a subgroup of $\mathbb{Z}$, and so is $n\mathbb{Z}$ for each $n$.

**Example P6.1.10 (a set that is not a subgroup).** The set $\{1, 5, 7\}$ is not a subgroup of the units modulo $12$, since $5 \cdot 7 = 35 \equiv 11$ is not in it. The set $\{1, 11\}$ is a subgroup, because $11 \cdot 11 = 121 \equiv 1$. The set of odd integers is not a subgroup of $\mathbb{Z}$, because $1 + 1 = 2$. Each failure is a product that leaves the set, and the next theorem shows that nothing else needs checking.

A subset inherits associativity from $G$, so a check has to cover only the identity, the products and the inverses. One condition covers all three.

**Theorem P6.1.11 (the subgroup test).** A subset $H$ of a group $G$ is a subgroup if and only if $H$ is not empty and $ab^{-1} \in H$ for all $a, b \in H$. If $G$ is finite, $H$ is a subgroup if and only if $H$ is not empty and $ab \in H$ for all $a, b \in H$.

Lean: Mathlib `Subgroup.ofDiv` builds a subgroup from a nonempty set closed under $x y^{-1}$ (proved in Mathlib).

The identity, the inverses and the products can all be built from $ab^{-1}$; in the finite case the products alone suffice, because the powers of an element must eventually repeat. *Proof.* A subgroup is not empty, since it holds an identity, and it is closed under $ab^{-1}$ by closure under the inverse and the product. Conversely let $H$ satisfy the condition. Take $a \in H$. Then $e = aa^{-1} \in H$. For $b \in H$ the element $b^{-1} = eb^{-1}$ is in $H$. For $a, b \in H$ the product $ab = a(b^{-1})^{-1}$ is in $H$. Associativity is inherited from $G$. So $H$ is a group.

For the finite case, a subgroup is closed under the product, by definition. Conversely let $H$ be finite, not empty and closed under the product. Take $a \in H$. The powers $a, a^2, a^3, \dots$ are in $H$, and $H$ is finite, so $a^m = a^n$ for some $m < n$. Cancel $a^m$ to get $a^d = e$ with $d = n - m \ge 1$. So $e \in H$, and the inverse of $a$ is $a^{d-1}$, which is in $H$ for $d \ge 2$ and equals $e$ for $d = 1$. The first part of the theorem now gives that $H$ is a subgroup. $\square$

The finite case needs finiteness: the natural numbers are closed under addition, but they are not a subgroup of $\mathbb{Z}$, since $1$ has no inverse in them. The simplest subgroups consist of the powers of one element, and for these the powers have to be defined first.

**Definition P6.1.12 (power).** For an element $a$ of a group, put $a^0 = e$, $a^{n+1} = a^n a$ for $n \ge 0$, and $a^{-n} = (a^{-1})^n$ for $n > 0$. In the additive notation the power $a^n$ is the multiple $na$.

**Example P6.1.13 (powers).** In $\mathbb{Z}/7$ with multiplication on the nonzero residues, $3^1 = 3$, $3^2 = 2$, $3^3 = 6$, $3^4 = 4$, $3^5 = 5$ and $3^6 = 1$. The power $3^{-1}$ is the inverse of $3$, which is $5$, and $3^{-2} = 5^2 = 4$. In the additive group $\mathbb{Z}/12$ the multiple $5 \cdot 7 = 35 \equiv 11$.

**Example P6.1.14 (a negative power).** In the units modulo $12$, $5^{-1} = 5$ and $5^{-3} = 5^3 = 125 \equiv 5$. In $S_3$ the element $c = 231$ has $c^2 = 312$ and $c^3 = 123$, which is the identity, so $c^{-1} = c^2$.

The usual rules for exponents must hold for these definitions, and the third rule below needs a hypothesis that the first two do not.

**Lemma P6.1.15 (laws of exponents).** For an element $a$ and integers $m$ and $n$: $a^m a^n = a^{m+n}$ and $(a^m)^n = a^{mn}$. If $ab = ba$, then $(ab)^n = a^n b^n$.

Lean: Mathlib `zpow_add` (proved in Mathlib); the other two laws are `zpow_mul` (in the form $a^{mn} = (a^m)^n$) and `mul_zpow` for a commutative group (proved in Mathlib).

The hypothesis $ab = ba$ cannot be dropped, as $S_3$ shows: with $s$ and $t$ as above, $(st)^2 = 231 \cdot 231 = 312$, while $s^2t^2 = 123$. The proof is an induction for non-negative exponents, followed by a check of the sign cases. *Proof.* First let $m, n \ge 0$. Fix $m$ and use induction on $n$. For $n = 0$ the claim is $a^m e = a^m$. For the step, $a^m a^{n+1} = a^m (a^n a) = (a^m a^n) a = a^{m+n} a = a^{m+n+1}$. Next let $m, n < 0$. Then $a^m a^n = (a^{-1})^{-m} (a^{-1})^{-n}$, and the first case, for the element $a^{-1}$, gives $(a^{-1})^{-m-n} = a^{m+n}$. Next take $m \ge 0$ and $n = -k < 0$. First, $a^k (a^{-1})^k = e$ by induction on $k$: the case $k = 0$ is clear, and $a^{k+1}(a^{-1})^{k+1} = a^k (a a^{-1}) (a^{-1})^k = e$, since $a^{-1}$ commutes with its own powers. If $m \ge k$, then $a^m a^{-k} = a^{m-k} a^k (a^{-1})^k = a^{m-k}$. If $m < k$, then $a^m (a^{-1})^k = a^m (a^{-1})^m (a^{-1})^{k-m} = (a^{-1})^{k-m} = a^{m-k}$. The case $m < 0 \le n$ is the same with $a$ and $a^{-1}$ exchanged.

The second law follows from the first for $n \ge 0$ by induction on $n$, since $(a^m)^{n+1} = (a^m)^n a^m = a^{mn + m}$. For $n < 0$ use $(a^m)^{-1} = a^{-m}$ and the case $n > 0$. The third law for $n \ge 0$ is by induction, using that $b$ commutes with $a$: $(ab)^{n+1} = (ab)^n ab = a^n b^n a b = a^{n+1} b^{n+1}$. The case $n < 0$ follows from $(ab)^{-1} = b^{-1} a^{-1} = a^{-1} b^{-1}$. $\square$

**Definition P6.1.16 (cyclic subgroup).** For an element $a$ of $G$, the set $\langle a \rangle = \{a^k : k \in \mathbb{Z}\}$ is the subgroup generated by $a$.

**Example P6.1.17 (generated subgroups).** In $\mathbb{Z}/12$ the element $3$ generates $\langle 3 \rangle = \{0, 3, 6, 9\}$, and $5$ generates all of $\mathbb{Z}/12$, since $5k \bmod 12$ for $k = 0, \dots, 11$ takes the values $0, 5, 10, 3, 8, 1, 6, 11, 4, 9, 2, 7$. In the units modulo $7$ the element $2$ generates $\langle 2 \rangle = \{1, 2, 4\}$.

**Example P6.1.18 (generated subgroup in $S_3$).** In $S_3$ the element $c = 231$ generates $\{123, 231, 312\}$. The element $s = 213$ generates $\{123, 213\}$, since $s^2 = 123$.

The name subgroup is justified, and $\langle a \rangle$ is the smallest subgroup that holds $a$.

**Theorem P6.1.19 (the subgroup generated by an element).** The set $\langle a \rangle$ is a subgroup of $G$. It is contained in each subgroup that holds $a$, and it is abelian.

Lean: Mathlib `Subgroup.zpowers` and `Subgroup.mem_zpowers` (proved in Mathlib).

*Proof.* The laws of exponents turn the subgroup test into a one-line check. The set holds $e = a^0$. For $a^j, a^k \in \langle a \rangle$ the element $a^j (a^k)^{-1} = a^{j-k}$ is in $\langle a \rangle$, so the subgroup test applies. A subgroup that holds $a$ holds $a^{-1}$ and all products of copies of $a$ and $a^{-1}$, so it holds each $a^k$. Finally $a^j a^k = a^{j+k} = a^k a^j$. $\square$

Two groups can be combined into a larger one by working in each coordinate.

**Definition P6.1.20 (direct product).** For groups $G$ and $H$ the direct product $G \times H$ is the set of pairs $(g, h)$ with the operation $(g, h)(g', h') = (gg', hh')$.

The direct product is a group: the identity is $(e, e)$, the inverse of $(g, h)$ is $(g^{-1}, h^{-1})$, and associativity holds in each coordinate. The order of $G \times H$ is $|G| \, |H|$. Whether the product is cyclic depends on the factors, as the next two examples show.

**Example P6.1.21 ($\mathbb{Z}/2 \times \mathbb{Z}/3$).** The group has $6$ elements. The element $(1, 1)$ has the multiples $(1, 1), (0, 2), (1, 0), (0, 1), (1, 2), (0, 0)$ for $k = 1, \dots, 6$. So it generates the whole group.

**Example P6.1.22 ($\mathbb{Z}/2 \times \mathbb{Z}/2$).** The group has the four elements $(0,0), (1,0), (0,1), (1,1)$, and each element added to itself gives $(0, 0)$. So no element generates the group.

Is the group of Example 21 the same as $\mathbb{Z}/6$ under other names? To ask this one needs maps that respect the operation.

**Definition P6.1.23 (homomorphism and isomorphism).** A map $\varphi : G \to H$ between groups is a homomorphism when $\varphi(ab) = \varphi(a) \varphi(b)$ for all $a, b$. It is an isomorphism when it is also a bijection. Two groups are isomorphic, written $G \cong H$, when an isomorphism exists.

**Example P6.1.24 (reduction).** The map $\mathbb{Z} \to \mathbb{Z}/n$ that sends $k$ to $k \bmod n$ is a homomorphism of the additive groups, since $(j + k) \bmod n = ((j \bmod n) + (k \bmod n)) \bmod n$. It is not injective, so it is not an isomorphism.

**Example P6.1.25 (an isomorphism).** The map $k \mapsto 2^k \bmod 5$ from $\mathbb{Z}/4$ to the units modulo $5$ sends $0, 1, 2, 3$ to $1, 2, 4, 3$, so it is a bijection. It is a homomorphism, since $2^{j+k} = 2^j 2^k$ and $2^4 = 16 \equiv 1 \pmod 5$, so the exponent matters only modulo $4$. Hence $\mathbb{Z}/4$ is isomorphic to the group of units modulo $5$, which the definition below names $(\mathbb{Z}/5)^{\times}$.

**Lemma P6.1.26 (homomorphisms).** Let $\varphi : G \to H$ be a homomorphism. Then $\varphi(e) = e$ and $\varphi(a^{-1}) = \varphi(a)^{-1}$. The image $\varphi(G)$ is a subgroup of $H$. The inverse of an isomorphism is an isomorphism, and a composition of homomorphisms is a homomorphism.

Lean: Mathlib `map_one` and `map_inv` for `MonoidHom` (proved in Mathlib); the isomorphisms are `MulEquiv`.

Cancellation in $H$ does the work. *Proof.* From $\varphi(e) = \varphi(ee) = \varphi(e)\varphi(e)$ and the cancellation law, $\varphi(e) = e$. Then $\varphi(a)\varphi(a^{-1}) = \varphi(e) = e$, so $\varphi(a^{-1}) = \varphi(a)^{-1}$ by the uniqueness of the inverse. The image is not empty, and for $\varphi(a), \varphi(b)$ the element $\varphi(a)\varphi(b)^{-1} = \varphi(ab^{-1})$ is in the image, so the subgroup test applies. Let $\varphi$ be a bijection and a homomorphism, and let $\psi$ be its inverse map. For $x, y \in H$ put $a = \psi(x)$ and $b = \psi(y)$. Then $\varphi(ab) = xy$, so $\psi(xy) = ab = \psi(x)\psi(y)$. Finally, for homomorphisms $\varphi : G \to H$ and $\chi : H \to K$, $\chi(\varphi(ab)) = \chi(\varphi(a)\varphi(b)) = \chi(\varphi(a))\chi(\varphi(b))$. $\square$

The residues prime to $n$ in Examples 3 and 25 form the group that this volume uses most.

**Definition P6.1.27 (the group of units modulo $n$).** For $n \ge 2$ let $(\mathbb{Z}/n)^{\times}$ be the set of residues $a$ with $0 \le a < n$ and $\gcd(a, n) = 1$, with multiplication modulo $n$. Its order is Euler's function $\varphi(n)$.

**Example P6.1.28 (small cases).** $(\mathbb{Z}/10)^{\times} = \{1, 3, 7, 9\}$ and $\varphi(10) = 4$. The inverses are $1^{-1} = 1$, $3^{-1} = 7$ (since $21 \equiv 1$), $7^{-1} = 3$ and $9^{-1} = 9$ (since $81 \equiv 1$).

**Example P6.1.29 (a larger case).** $(\mathbb{Z}/15)^{\times} = \{1, 2, 4, 7, 8, 11, 13, 14\}$ and $\varphi(15) = 8$. The inverse of $2$ is $8$, since $16 \equiv 1$. The inverse of $7$ is $13$, since $91 = 6 \cdot 15 + 1$.

The definition quietly claims that the set is closed under the product and that every element has an inverse. This is where the theorem of Bezout enters.

**Theorem P6.1.30 (the units form a group).** The set $(\mathbb{Z}/n)^{\times}$ is an abelian group under multiplication modulo $n$.

Lean: Mathlib `ZMod n` is a commutative ring, and its group of units is `(ZMod n)ˣ`; the order is `Fintype.card (ZMod n)ˣ`, equal to `Nat.totient n` by `ZMod.card_units_eq_totient` (proved in Mathlib).

Closure is a fact about primes, and the inverse comes from the theorem of Bezout. *Proof.* Let $\gcd(a, n) = \gcd(b, n) = 1$. A prime that divides $n$ and $ab$ divides $a$ or $b$, so it divides one of them together with $n$, which is false. So $\gcd(ab, n) = 1$, and the residue $ab \bmod n$ is in the set. The residue $1$ is an identity. By the theorem of Bezout in P2 Section 5.1 there are integers $x$ and $y$ with $ax + ny = 1$, so $ax \equiv 1 \pmod n$. The residue $x \bmod n$ has $\gcd(x, n) = 1$, since a common divisor of $x$ and $n$ divides $1$, so it is in the set and is an inverse of $a$. Associativity and commutativity are inherited from the integers. $\square$

The proof is also an algorithm: the extended Euclidean algorithm of P2 Section 5.1 finds the inverse $x$. For $a = 7$ and $n = 15$ it gives $7 \cdot (-2) + 15 \cdot 1 = 1$, so $7^{-1} \equiv -2 \equiv 13$.

### Examples

**Example P6.1.31 (a table check).** In the units modulo $12$, compute $5 \cdot 7 \cdot 11$ in two ways. First $(5 \cdot 7) \cdot 11 = 11 \cdot 11 = 1$. Then $5 \cdot (7 \cdot 11) = 5 \cdot 5 = 1$. The two results agree, as associativity demands. Also $(5 \cdot 7)^{-1} = 11^{-1} = 11$, and $7^{-1} 5^{-1} = 7 \cdot 5 = 11$, which agrees with the rule $(ab)^{-1} = b^{-1} a^{-1}$.

**Example P6.1.32 (a solution of an equation).** In $(\mathbb{Z}/15)^{\times}$ solve $7x = 11$. By part (v) of the lemma, $x = 7^{-1} \cdot 11 = 13 \cdot 11 = 143 = 9 \cdot 15 + 8$, so $x = 8$. The check is $7 \cdot 8 = 56 = 3 \cdot 15 + 11$.

**Example P6.1.33 (not a subgroup, by the test).** In $S_3$ the set $\{123, 213, 132\}$ holds $s = 213$ and $t = 132$, but not $st = 231$. It is finite and not closed under the product, so it is not a subgroup.

**Example P6.1.34 (an isomorphism that fails).** The groups $\mathbb{Z}/4$ and $\mathbb{Z}/2 \times \mathbb{Z}/2$ both have order $4$, yet they are not isomorphic. In $\mathbb{Z}/4$ the element $1$ has the four distinct multiples $1, 2, 3, 0$. In $\mathbb{Z}/2 \times \mathbb{Z}/2$ every element has $a + a = 0$. An isomorphism would carry the first property to the second group, which has no such element. The units modulo $12$ have the same table shape as $\mathbb{Z}/2 \times \mathbb{Z}/2$: the map $5 \mapsto (1, 0)$, $7 \mapsto (0, 1)$, $11 \mapsto (1, 1)$ is an isomorphism, because $5 \cdot 7 = 11$ matches $(1,0) + (0,1) = (1,1)$.

### Exercises

Exercises 1, 3 and 5 work from the axioms and the subgroup test, Exercise 5 with one-sided identities and inverses. Exercises 2 and 6 compare small groups. Exercises 4, 7, 8 and 11 build subgroups, and Exercises 9, 10 and 12 use homomorphisms and elements of order 2.

1. [M10] Let $G$ be a group with $x^2 = e$ for all $x \in G$. Prove that $G$ is abelian.
2. [M15] Make the table of $(\mathbb{Z}/10)^{\times}$ and find the inverse of each element. Is the group isomorphic to $\mathbb{Z}/4$?
3. [M15] Which of the following are subgroups of $\mathbb{Z}/12$: $\{0, 4, 8\}$, $\{0, 2, 4, 6\}$, $\{0, 3, 6\}$, $\{0, 6\}$?
4. [M20] Prove that the intersection of two subgroups of $G$ is a subgroup. Prove that the union of two subgroups is a subgroup if and only if one contains the other.
5. [M20] Let $G$ be a set with an associative operation, an element $e$ with $ea = a$ for all $a$, and for each $a$ an element $b$ with $ba = e$. Prove that $G$ is a group.
6. [M20] Prove that $\mathbb{Z}/2 \times \mathbb{Z}/3$ is isomorphic to $\mathbb{Z}/6$, and that $\mathbb{Z}/2 \times \mathbb{Z}/2$ is not isomorphic to $\mathbb{Z}/4$.
7. [M22] The center of a group $G$ is $Z(G) = \{z : zg = gz \text{ for all } g \in G\}$. Prove that $Z(G)$ is a subgroup. Find $Z(S_3)$.
8. [M25] Prove that each subgroup of $(\mathbb{Z}, +)$ is $n\mathbb{Z}$ for exactly one $n \ge 0$.
9. [M20] Prove that the map $x \mapsto x^{-1}$ of a group $G$ is a homomorphism if and only if $G$ is abelian.
10. [M22] In $G = (\mathbb{Z}/15)^{\times}$ let $\varphi(x) = x^2$. Show that $\varphi$ is a homomorphism. List the image of $\varphi$ and the set of $x$ with $\varphi(x) = 1$.
11. [M25] Let $\varphi : G \to H$ be a homomorphism and let $K \le H$. Prove that $\{g \in G : \varphi(g) \in K\}$ is a subgroup of $G$. Apply this to the reduction map $\mathbb{Z} \to \mathbb{Z}/12$ and the subgroup $\{0, 4, 8\}$.
12. [M25] Let $G$ be a finite group of even order. Prove that $G$ has an element $a \ne e$ with $a^2 = e$.

### Lean

Mathlib contains all of this section: groups, subgroups, homomorphisms, isomorphisms and direct products are structures of the library, and each lemma and theorem above has a counterpart there, which the Lean lines name.

### Notes and history

The axioms in this form date from the end of the nineteenth century, after Galois had used groups of permutations and Cauchy, Jordan and others had studied finite groups. TAOCP does not define groups in Volume 2; it uses permutations in Section 1.3.3 of Volume 1 and residues in Sections 3.2.1.2 and 4.5.4 of Volume 2 without the axioms, and this section gives the axioms that those places assume. `Sho09` gives the same development, with the residue classes defined in its chapter on congruences.
