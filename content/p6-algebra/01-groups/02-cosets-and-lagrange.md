---
title: Cosets and the theorem of Lagrange
sources: [Sho09, Knu97b]
reads_with: [Sho09:6]
requires: [P1, P2.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Cosets and the theorem of Lagrange

### Statement

A subgroup cuts its group into pieces of equal size, so the order of a subgroup divides the order of the group. This one counting rule, applied to the units modulo $n$, gives the theorems of Fermat and Euler. The pieces come first.

**Definition P6.1.35 (coset).** Let $H$ be a subgroup of a group $G$ and let $a \in G$. The left coset of $H$ with representative $a$ is $aH = \{ah : h \in H\}$. In an additive group the coset is written $a + H$.

**Example P6.1.36 (cosets in $\mathbb{Z}/12$).** Let $H = \{0, 4, 8\}$ in $\mathbb{Z}/12$. The cosets are $0 + H = \{0, 4, 8\}$, $1 + H = \{1, 5, 9\}$, $2 + H = \{2, 6, 10\}$ and $3 + H = \{3, 7, 11\}$. Then $4 + H = H$ and $5 + H = 1 + H$, so different representatives can give the same coset. The four cosets cover $\mathbb{Z}/12$ and are disjoint.

**Example P6.1.37 (cosets in the units modulo 15).** Let $H = \{1, 4\}$ in $(\mathbb{Z}/15)^{\times}$. It is a subgroup, since $4 \cdot 4 = 16 \equiv 1$. The cosets are $1H = \{1, 4\}$, $2H = \{2, 8\}$, $7H = \{7, 13\}$ and $11H = \{11, 14\}$, because $2 \cdot 4 = 8$, $7 \cdot 4 = 28 \equiv 13$ and $11 \cdot 4 = 44 \equiv 14$. The group has eight elements and the four cosets have two each.

In both examples each element lies in exactly one coset, and all cosets have the size of $H$. The lemma shows that this is no accident, and that equality of cosets can be tested by one element of $H$.

**Lemma P6.1.38 (the cosets partition the group).** Let $H \le G$.

- (i) $a \in aH$.
- (ii) $aH = bH$ if and only if $a^{-1}b \in H$.
- (iii) Two cosets are equal or disjoint.
- (iv) The map $h \mapsto ah$ is a bijection of $H$ onto $aH$, so each coset has $|H|$ elements when $H$ is finite.

Lean: Mathlib `QuotientGroup.leftRel_apply` gives the relation $x^{-1}y \in H$, and `Subgroup.card_eq_card_quotient_mul_card_subgroup` is the counting statement (both proved in Mathlib).

Part (ii) carries the rest: once equality of cosets is a membership test, disjointness follows from one common element. *Proof.* (i) $a = ae$ and $e \in H$. (ii) Suppose $aH = bH$. Then $b \in bH = aH$, so $b = ah$ for some $h \in H$, and $a^{-1}b = h \in H$. Conversely let $a^{-1}b = h_0 \in H$. Each element $bh$ of $bH$ equals $a(h_0 h)$, and $h_0 h \in H$, so $bH \subseteq aH$. Also $a = b h_0^{-1}$, so in the same way $aH \subseteq bH$. (iii) Suppose $x \in aH \cap bH$. Then $x = ah = bh'$ for some $h, h' \in H$, so $a^{-1}b = h h'^{-1} \in H$, and $aH = bH$ by (ii). (iv) The map is onto by the definition of $aH$. If $ah = ah'$, then $h = h'$ by cancellation. $\square$

The number of cosets gets a name.

**Definition P6.1.39 (index).** The number of different left cosets of $H$ in $G$ is the index $[G : H]$.

**Example P6.1.40 (indices).** In $\mathbb{Z}/12$, $[\mathbb{Z}/12 : \{0, 4, 8\}] = 4$. In $\mathbb{Z}$, the index of $n\mathbb{Z}$ is $n$, since the cosets are the classes $k + n\mathbb{Z}$ for $k = 0, \dots, n-1$.

**Example P6.1.41 (an index in a unit group).** In $(\mathbb{Z}/15)^{\times}$ the subgroup $\{1, 4\}$ has index $4$, by the example above.

Counting the elements of $G$ coset by coset now gives the main theorem of the section.

**Theorem P6.1.42 (Lagrange).** Let $G$ be a finite group and $H \le G$. Then $|G| = [G : H] \cdot |H|$. In particular $|H|$ divides $|G|$.

Lean: `Subgroup.card_subgroup_dvd_card` for the divisibility, and `Subgroup.index_mul_card` for the equation $[G : H] \cdot |H| = |G|$ (both proved in Mathlib).

*Proof.* The lemma gives all that the count needs. The cosets of $H$ cover $G$, they are pairwise disjoint, and each has $|H|$ elements. So $|G|$ is the number of cosets times $|H|$. $\square$

The theorem rules out most orders of subgroups, but it does not say that every divisor occurs.

**Example P6.1.43 (subgroups of $S_3$).** The group $S_3$ has $6$ elements. A subgroup has order $1$, $2$, $3$ or $6$, and cannot have order $4$ or $5$. All four orders occur: the subgroup $\{123\}$, three subgroups of order $2$ such as $\{123, 213\}$, one subgroup of order $3$, namely $\{123, 231, 312\}$, and $S_3$ itself, six subgroups in all.

**Example P6.1.44 (a group with no subgroup of a given order).** The group $(\mathbb{Z}/15)^{\times}$ has order $8$. A subgroup of order $3$ or $5$ cannot exist. The group $\mathbb{Z}/12$ has a subgroup for each divisor of $12$, as Section 1.3 shows, but a group of order $n$ need not have a subgroup of each order that divides $n$. The group $A_4$ of order $12$ has no subgroup of order $6$.

Applied to the powers of one element, the theorem says even more. For that, the size of the subgroup $\langle a \rangle$ needs a name of its own.

**Definition P6.1.45 (order of an element).** The order of $a \in G$ is the least integer $d \ge 1$ with $a^d = e$, written $\operatorname{ord}(a)$, or $\infty$ if no such integer exists.

**Example P6.1.46 (orders of elements).** In $(\mathbb{Z}/15)^{\times}$ the elements $1, 2, 4, 7, 8, 11, 13, 14$ have the orders $1, 4, 2, 4, 4, 2, 4, 2$. For instance the powers of $2$ are $2, 4, 8, 1$, so $\operatorname{ord}(2) = 4$.

**Example P6.1.47 (orders in $\mathbb{Z}/12$).** In the additive group $\mathbb{Z}/12$ the order of $a$ is the least $d \ge 1$ with $da \equiv 0 \pmod{12}$, which is $12/\gcd(a, 12)$. So $0, 1, 2, 3, 4, 6$ have the orders $1, 12, 6, 4, 3, 2$, and $5$ has order $12$.

The next lemma shows that the order is the number of elements of $\langle a \rangle$, and that the powers of $a$ repeat with that period.

**Lemma P6.1.48 (powers and the order).** Let $a$ have a finite order $d$. Then $a^k = e$ if and only if $d \mid k$. The elements $e, a, \dots, a^{d-1}$ are distinct, and $\langle a \rangle$ has exactly $d$ elements. If $G$ is finite, the order of each element is finite.

Lean: Mathlib `orderOf_dvd_iff_pow_eq_one` and `Nat.card_zpowers` (proved in Mathlib), with `orderOf` as the Lean name of the order.

The idea is division with remainder: divide the exponent by $d$, and the minimality of $d$ kills the remainder. *Proof.* If $d \mid k$, say $k = dq$, then $a^k = (a^d)^q = e$. Conversely write $k = dq + r$ with $0 \le r < d$. Then $e = a^k = (a^d)^q a^r = a^r$, so $r = 0$ by the minimality of $d$. Next, if $a^i = a^j$ with $0 \le i < j < d$, then $a^{j-i} = e$ with $0 < j - i < d$, which contradicts the minimality of $d$. So the $d$ elements are distinct. Each power $a^k$ equals $a^{k \bmod d}$ by the first part, so $\langle a \rangle = \{e, a, \dots, a^{d-1}\}$. For a finite group, the powers $a, a^2, \dots$ cannot all be distinct, so $a^i = a^j$ for some $i < j$, and $a^{j-i} = e$. $\square$

Lagrange's theorem applies to $\langle a \rangle$, which the lemma has just counted.

**Corollary P6.1.49 (the order divides the order of the group).** Let $G$ be finite. Then $\operatorname{ord}(a)$ divides $|G|$, and $a^{|G|} = e$ for each $a \in G$.

Lean: `orderOf_dvd_card` and `pow_card_eq_one` (proved in Mathlib).

*Proof.* The subgroup $\langle a \rangle$ has $\operatorname{ord}(a)$ elements, so $\operatorname{ord}(a) \mid |G|$ by the theorem of Lagrange, and the lemma on powers and the order gives $a^{|G|} = e$. $\square$

**Example P6.1.50 (the corollary).** In $(\mathbb{Z}/15)^{\times}$ every element has order $1$, $2$ or $4$, and each of $1, 2, 4$ divides $8$. So $a^8 \equiv 1 \pmod{15}$ for $a = 2, 4, 7, 8, 11, 13, 14$. For $a = 7$: the powers are $7, 4, 13, 1$, and $7^8 = 1$.

**Example P6.1.51 (a corollary of the corollary).** A group of order $5$ has an element of order $5$ if and only if it has an element other than $e$: an element $a \ne e$ has order $d > 1$ dividing $5$, so $d = 5$. So every group of prime order $p$ is generated by any element other than $e$, hence cyclic, and has only the subgroups $\{e\}$ and the whole group.

In the group of units modulo $n$, the corollary becomes a statement about integers, and it is what the tests of primality use.

**Theorem P6.1.52 (Euler and Fermat).** Let $n \ge 2$ and $\gcd(a, n) = 1$. Then $a^{\varphi(n)} \equiv 1 \pmod n$. If $p$ is a prime, then $a^{p-1} \equiv 1 \pmod p$ for $p \nmid a$, and $a^p \equiv a \pmod p$ for every integer $a$.

Lean: `ZMod.pow_totient` for a unit of `ZMod n` and `ZMod.pow_card_sub_one_eq_one` for a nonzero element of `ZMod p` (both proved in Mathlib); a statement on natural numbers is `Nat.ModEq.pow_totient`.

*Proof.* The residue of $a$ lies in the group $(\mathbb{Z}/n)^{\times}$ of order $\varphi(n)$, so the corollary gives $a^{\varphi(n)} \equiv 1$. For a prime $p$, $\varphi(p) = p - 1$, since each of $1, \dots, p-1$ is coprime to $p$. If $p \mid a$, then both sides of $a^p \equiv a$ are $0$ modulo $p$. Otherwise multiply $a^{p-1} \equiv 1$ by $a$. $\square$

**Example P6.1.53 (Euler).** Compute $3^{100} \bmod 35$. Here $\varphi(35) = 24$ and $\gcd(3, 35) = 1$, so $3^{24} \equiv 1$. Then $3^{100} = (3^{24})^4 \cdot 3^4 \equiv 81 \equiv 11 \pmod{35}$. The exponent $100$ has been replaced by $100 - 96 = 4$.

**Example P6.1.54 (the last two digits).** $\varphi(100) = 40$, and in the group of units modulo $100$ the element $7$ has $7^4 = 2401 \equiv 1$. So $7^{2026} = (7^4)^{506} \cdot 7^2 \equiv 49 \pmod{100}$, and the last two digits are $49$. Here the order $4$ of $7$, a proper divisor of $\varphi(100) = 40$, does the work.

**Example P6.1.55 (an inverse by Fermat).** In $\mathbb{Z}/101$ the inverse of $5$ is $5^{99}$, since $5^{100} \equiv 1$. A computation gives $5^{99} \equiv 81$, and $5 \cdot 81 = 405 = 4 \cdot 101 + 1$.

Lagrange's theorem also counts products of two subgroups.

**Definition P6.1.56 (product of two subsets).** For subgroups $H$ and $K$ of $G$ the set $HK$ is $\{hk : h \in H, k \in K\}$.

**Example P6.1.57 ($HK$ in $\mathbb{Z}/12$).** Let $H = \{0, 4, 8\}$ and $K = \{0, 6\}$. Then $H + K = \{0, 2, 4, 6, 8, 10\}$ with $6$ elements, and $H \cap K = \{0\}$.

**Example P6.1.58 ($HK$ is all of the group).** Let $H = \{0, 4, 8\}$ and $K = \{0, 3, 6, 9\}$. Then $H \cap K = \{0\}$ and $H + K$ has $12$ elements, so it is $\mathbb{Z}/12$.

In both examples $|HK| = |H||K|$, because $H \cap K = \{0\}$ and no two pairs give the same sum. A larger intersection makes pairs collide, and the loss is exactly the size of the intersection.

**Proposition P6.1.59 (the product formula).** Let $H$ and $K$ be subgroups of a finite group $G$. Then $|HK| \cdot |H \cap K| = |H| \cdot |K|$.

Lean: no Mathlib name is given for this form.

Count the pairs $(h, k)$ by their product: each element of $HK$ comes from exactly $|H \cap K|$ pairs. *Proof.* Consider the map $f : H \times K \to HK$ with $f(h, k) = hk$. It is onto by the definition of $HK$. Fix $x = h_0 k_0$ in $HK$ and let $(h, k)$ be a pair with $hk = x$. Put $t = h_0^{-1} h$, which is in $H$. From $hk = h_0 k_0$ it follows that $t = h_0^{-1} h = k_0 k^{-1}$, which is in $K$. So $t \in H \cap K$, and $(h, k) = (h_0 t, t^{-1} k_0)$. Conversely each $t \in H \cap K$ gives the pair $(h_0 t, t^{-1} k_0)$ of $H \times K$ with the product $h_0 t t^{-1} k_0 = x$, and different $t$ give different pairs. So each $x \in HK$ has exactly $|H \cap K|$ preimages, and $|H||K| = |H \cap K| \cdot |HK|$. $\square$

Indices of nested subgroups multiply, as the orders suggest.

**Theorem P6.1.60 (the tower of indices).** Let $G$ be finite and $K \le H \le G$. Then $[G : K] = [G : H] \cdot [H : K]$.

Lean: `Subgroup.relIndex_mul_index` states $K.\mathrm{relIndex}\ H \cdot H.\mathrm{index} = K.\mathrm{index}$ for $K \le H$ (proved in Mathlib).

*Proof.* By the theorem of Lagrange, $[G : K] = |G|/|K|$, $[G : H] = |G|/|H|$ and $[H : K] = |H|/|K|$. The product of the last two is the first, because $|H|$ cancels. $\square$

**Example P6.1.61 (the tower).** In $\mathbb{Z}/12$ take $K = \{0, 4, 8\}$ and $H = \{0, 2, 4, 6, 8, 10\}$. Then $[G : K] = 4$, $[G : H] = 2$ and $[H : K] = 2$, and $4 = 2 \cdot 2$.

### Examples

**Example P6.1.62 (cosets and a congruence).** The cosets of $n\mathbb{Z}$ in $\mathbb{Z}$ are the residue classes modulo $n$. The condition $a^{-1}b \in H$ in part (ii) of the lemma reads $b - a \in n\mathbb{Z}$, which is $a \equiv b \pmod n$, so part (iii) says that two residue classes are equal or disjoint.

**Example P6.1.63 (the exponent that is not needed).** Fermat's theorem needs only the order $p - 1$ of the group of units. Take $p = 13$ and $a = 10$. The powers of $10$ modulo $13$ are $10, 9, 12, 3, 4, 1$, so $\operatorname{ord}(10) = 6$, which divides $12$. Also $10^{12} = (10^6)^2 \equiv 1$. So the exponent $p - 1$ works, but a smaller one can work too.

**Example P6.1.64 (a prime test by the order).** Suppose that $2^{n-1} \not\equiv 1 \pmod n$. Then $n$ is not a prime, by Fermat's theorem. For $n = 91$ the number $2^{90} \bmod 91$ is $64$, not $1$, so $91$ is composite. Indeed $91 = 7 \cdot 13$. The converse fails: $2^{340} \equiv 1 \pmod{341}$ although $341 = 11 \cdot 31$, so the test can prove that $n$ is composite but never that it is prime.

### Exercises

Exercise 1 lists cosets by hand, and Exercises 2, 3 and 7 work on small groups. Exercises 4, 5, 6 and 12 apply the theorems of Fermat and Euler, and Exercise 9 needs only Lagrange's theorem. Exercises 8, 10 and 11 go further: subgroups of index $2$, Wilson's theorem and the index of an intersection.

1. [M15] List the left cosets of $H = \{1, 11\}$ in $(\mathbb{Z}/12)^{\times}$, and then the cosets of $H = \{1, 4\}$ in $(\mathbb{Z}/15)^{\times}$ and check that the four cosets partition the group.
2. [M20] Prove that a group of order $4$ is either cyclic or has $a^2 = e$ for all $a$.
3. [M22] Find all the subgroups of $S_3$ and prove that the list is complete.
4. [M20] Find the last two digits of $3^{2026}$ and of $13^{1000}$.
5. [M20] Prove that if $\gcd(a, n) = 1$, then $a^k \equiv a^{k \bmod \varphi(n)} \pmod n$ for all $k \ge 0$.
6. [M20] Prove that $x^{p-2}$ is the inverse of $x$ modulo a prime $p$, and use it to find the inverse of $7$ modulo $101$ with the fewest multiplications you can.
7. [M22] Let $H = \{1, 4, 16\}$ and $K = \{1, 8\}$ in $(\mathbb{Z}/21)^{\times}$. Show that both are subgroups, find $HK$, and check the product formula.
8. [M25] Let $H$ be a subgroup of index $2$ in a finite group $G$. Prove that $a^2 \in H$ for each $a \in G$, and that $aH = Ha$ for each $a$.
9. [M25] Prove that if $\gcd(|H|, |K|) = 1$ for two subgroups of a finite group, then $H \cap K = \{e\}$.
10. [M25] Prove Wilson's theorem: $(p - 1)! \equiv -1 \pmod p$ for a prime $p$. Hint: pair each residue with its inverse.
11. [M30] Let $H$ and $K$ be subgroups of finite index in $G$. Prove that $[G : H \cap K] \le [G : H][G : K]$.
12. [M25] Let $n = pq$ with distinct primes $p$ and $q$. Prove that $a^{(p-1)(q-1)+1} \equiv a \pmod n$ for every integer $a$. Test it with $n = 15$ and $a = 6$.

### Lean

Mathlib has this section, except the product formula in this form. Its cosets are the classes of the relation of part (ii) of the lemma, and it states Lagrange's theorem both as a divisibility and as an equation with the index.

### Notes and history

Lagrange proved a special case in 1771, for the permutations of the roots of a polynomial. Fermat stated his theorem in a letter of 1640 without proof; Euler gave a proof in 1736 and the general theorem for $\varphi(n)$ in 1763. The general form for finite groups is from the nineteenth century, and `Sho09` gives the same proof by cosets. TAOCP uses the theorem in Section 3.2.1.2, where the period of the sequence $X_{n+1} = aX_n \bmod p$ with $p$ prime and $p \nmid aX_0$ is the order of $a$ and so divides $p - 1$, and in Section 4.5.4, where the tests of primality start from Fermat's theorem.
