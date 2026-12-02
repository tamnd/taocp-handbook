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

A subgroup cuts its group into pieces of equal size, and from this comes the main counting rule of group theory: the order of a subgroup divides the order of the group. Applied to the units modulo $n$, it gives the theorems of Fermat and Euler. The pieces are called cosets, and the first step is to show that they partition the group.

**Definition P6.1.35 (coset).** Let $H$ be a subgroup of a group $G$ and let $a \in G$. The left coset of $H$ with representative $a$ is $aH = \{ah : h \in H\}$. In an additive group the coset is written $a + H$.

**Example P6.1.36 (cosets in $\mathbb{Z}/12$).** Let $H = \{0, 4, 8\}$ in $\mathbb{Z}/12$. The cosets are $0 + H = \{0, 4, 8\}$, $1 + H = \{1, 5, 9\}$, $2 + H = \{2, 6, 10\}$ and $3 + H = \{3, 7, 11\}$. Then $4 + H = H$ and $5 + H = 1 + H$. The four cosets cover $\mathbb{Z}/12$ and are disjoint.

**Example P6.1.37 (cosets in the units modulo 15).** Let $H = \{1, 4\}$ in $(\mathbb{Z}/15)^{\times}$. It is a subgroup, since $4 \cdot 4 = 16 \equiv 1$. The cosets are $1H = \{1, 4\}$, $2H = \{2, 8\}$, $7H = \{7, 13\}$ and $11H = \{11, 14\}$, because $2 \cdot 4 = 8$, $7 \cdot 4 = 28 \equiv 13$ and $11 \cdot 4 = 44 \equiv 14$. The group has eight elements and the four cosets have two each.

The lemma proves what both examples show: each element lies in exactly one coset, and all cosets have the size of $H$.

**Lemma P6.1.38 (the cosets partition the group).** Let $H \le G$.

- (i) $a \in aH$.
- (ii) $aH = bH$ if and only if $a^{-1}b \in H$.
- (iii) Two cosets are equal or disjoint.
- (iv) The map $h \mapsto ah$ is a bijection of $H$ onto $aH$, so each coset has $|H|$ elements when $H$ is finite.

Lean: Mathlib `QuotientGroup.leftRel_apply` gives the relation $x^{-1}y \in H$, and `Subgroup.card_eq_card_quotient_mul_card_subgroup` is the counting statement (both proved in Mathlib).

Condition (ii) is the test for equality of cosets, and the rest follows from it. *Proof.* (i) $a = ae$ and $e \in H$. (ii) Suppose $aH = bH$. Then $b \in bH = aH$, so $b = ah$ for some $h \in H$, and $a^{-1}b = h \in H$. Conversely let $a^{-1}b = h_0 \in H$. Each element $bh$ of $bH$ equals $a(h_0 h)$, and $h_0 h \in H$, so $bH \subseteq aH$. Also $a = b h_0^{-1}$, so in the same way $aH \subseteq bH$. (iii) Suppose $x \in aH \cap bH$. Then $x = ah = bh'$ for some $h, h' \in H$, so $a^{-1}b = h h'^{-1} \in H$, and $aH = bH$ by (ii). (iv) The map is onto by the definition of $aH$. If $ah = ah'$, then $h = h'$ by cancellation. $\square$

The number of cosets has a name.

**Definition P6.1.39 (index).** The number of different left cosets of $H$ in $G$ is the index $[G : H]$.

**Example P6.1.40 (indices).** In $\mathbb{Z}/12$, $[\mathbb{Z}/12 : \{0, 4, 8\}] = 4$. In $\mathbb{Z}$, the index of $n\mathbb{Z}$ is $n$, since the cosets are the classes $k + n\mathbb{Z}$ for $k = 0, \dots, n-1$.

**Example P6.1.41 (an index in a unit group).** In $(\mathbb{Z}/15)^{\times}$ the subgroup $\{1, 4\}$ has index $4$, by the example above.

Counting the elements of $G$ coset by coset gives the theorem.

**Theorem P6.1.42 (Lagrange).** Let $G$ be a finite group and $H \le G$. Then $|G| = [G : H] \cdot |H|$. In particular $|H|$ divides $|G|$.

Lean: `Subgroup.card_subgroup_dvd_card` for the divisibility, and `Subgroup.index_mul_card` for the equation $[G : H] \cdot |H| = |G|$ (both proved in Mathlib).

*Proof.* The idea is to count $G$ coset by coset. By the lemma the cosets of $H$ cover $G$, they are pairwise disjoint, and each has $|H|$ elements. So $|G|$ is the number of cosets times $|H|$. $\square$

The theorem restricts the subgroups a group can have, but its converse is false.

**Example P6.1.43 (subgroups of $S_3$).** The group $S_3$ has $6$ elements. A subgroup has order $1$, $2$, $3$ or $6$, and cannot have order $4$ or $5$. All four orders occur: the subgroup $\{123\}$, three subgroups of order $2$ such as $\{123, 213\}$, one subgroup of order $3$, namely $\{123, 231, 312\}$, and $S_3$ itself, six subgroups in all.

**Example P6.1.44 (a group with no subgroup of a given order).** The group $(\mathbb{Z}/15)^{\times}$ has order $8$. A subgroup of order $3$ or $5$ cannot exist. The group $\mathbb{Z}/12$ has a subgroup for each divisor of $12$, as Section 1.3 shows. A group of order $n$ need not have a subgroup of each order that divides $n$. The group $A_4$ of order $12$ has no subgroup of order $6$.

Each element has an order, which links Lagrange's theorem to powers.

**Definition P6.1.45 (order of an element).** The order of $a \in G$ is the least integer $d \ge 1$ with $a^d = e$, written $\operatorname{ord}(a)$, or $\infty$ if no such integer exists.

**Example P6.1.46 (orders of elements).** In $(\mathbb{Z}/15)^{\times}$ the elements $1, 2, 4, 7, 8, 11, 13, 14$ have the orders $1, 4, 2, 4, 4, 2, 4, 2$. For instance the powers of $2$ are $2, 4, 8, 1$, so $\operatorname{ord}(2) = 4$.

**Example P6.1.47 (orders in $\mathbb{Z}/12$).** In the additive group $\mathbb{Z}/12$ the order of $a$ is the least $d \ge 1$ with $da \equiv 0 \pmod{12}$, which is $12/\gcd(a, 12)$. So $0, 1, 2, 3, 4, 6$ have the orders $1, 12, 6, 4, 3, 2$, and $5$ has order $12$.

The powers of an element repeat with period equal to its order, so $\langle a \rangle$ has exactly $\operatorname{ord}(a)$ elements.

**Lemma P6.1.48 (powers and the order).** Let $a$ have a finite order $d$. Then $a^k = e$ if and only if $d \mid k$. The elements $e, a, \dots, a^{d-1}$ are distinct, and $\langle a \rangle$ has exactly $d$ elements. If $G$ is finite, the order of each element is finite.

Lean: Mathlib `orderOf_dvd_iff_pow_eq_one` and `Nat.card_zpowers` (proved in Mathlib), with `orderOf` as the Lean name of the order.

Division with remainder by $d$ does the work, and minimality of $d$ kills the remainder. *Proof.* If $d \mid k$, say $k = dq$, then $a^k = (a^d)^q = e$. Conversely write $k = dq + r$ with $0 \le r < d$. Then $e = a^k = (a^d)^q a^r = a^r$, so $r = 0$ by the minimality of $d$. Next, if $a^i = a^j$ with $0 \le i < j < d$, then $a^{j-i} = e$ with $0 < j - i < d$, which contradicts the minimality of $d$. So the $d$ elements are distinct. Each power $a^k$ equals $a^{k \bmod d}$ by the first part, so $\langle a \rangle = \{e, a, \dots, a^{d-1}\}$. For a finite group, the powers $a, a^2, \dots$ cannot all be distinct, so $a^i = a^j$ for some $i < j$, and $a^{j-i} = e$. $\square$

**Corollary P6.1.49 (the order divides the order of the group).** Let $G$ be finite. Then $\operatorname{ord}(a)$ divides $|G|$, and $a^{|G|} = e$ for each $a \in G$.

Lean: `orderOf_dvd_card` and `pow_card_eq_one` (proved in Mathlib).

*Proof.* The subgroup $\langle a \rangle$ has $\operatorname{ord}(a)$ elements, so $\operatorname{ord}(a) \mid |G|$ by the theorem of Lagrange, and the lemma on powers and the order gives $a^{|G|} = e$. $\square$

**Example P6.1.50 (the corollary).** In $(\mathbb{Z}/15)^{\times}$ every element has order $1$, $2$ or $4$, and each of $1, 2, 4$ divides $8$. So $a^8 \equiv 1 \pmod{15}$ for $a = 2, 4, 7, 8, 11, 13, 14$. For $a = 7$: the powers are $7, 4, 13, 1$, and $7^8 = 1$.

**Example P6.1.51 (a corollary of the corollary).** A group of order $5$ has an element of order $5$ if and only if it has an element other than $e$: an element $a \ne e$ has order $d > 1$ dividing $5$, so $d = 5$. So every group of prime order $p$ is generated by any element other than $e$, hence cyclic, and has only the subgroups $\{e\}$ and the whole group.

In the group of units modulo $n$ the corollary is a statement about integers.

**Theorem P6.1.52 (Euler and Fermat).** Let $n \ge 2$ and $\gcd(a, n) = 1$. Then $a^{\varphi(n)} \equiv 1 \pmod n$. If $p$ is a prime, then $a^{p-1} \equiv 1 \pmod p$ for $p \nmid a$, and $a^p \equiv a \pmod p$ for every integer $a$.

Lean: `ZMod.pow_totient` for a unit of `ZMod n` and `ZMod.pow_card_sub_one_eq_one` for a nonzero element of `ZMod p` (both proved in Mathlib); a statement on natural numbers is `Nat.ModEq.pow_totient`.

*Proof.* The residue of $a$ lies in the group $(\mathbb{Z}/n)^{\times}$ of order $\varphi(n)$, so the corollary gives $a^{\varphi(n)} \equiv 1$. For a prime $p$, $\varphi(p) = p - 1$, since each of $1, \dots, p-1$ is coprime to $p$. If $p \mid a$, then both sides of $a^p \equiv a$ are $0$ modulo $p$. Otherwise multiply $a^{p-1} \equiv 1$ by $a$. $\square$

**Example P6.1.53 (Euler).** Compute $3^{100} \bmod 35$. Here $\varphi(35) = 24$ and $\gcd(3, 35) = 1$, so $3^{24} \equiv 1$. Then $3^{100} = (3^{24})^4 \cdot 3^4 \equiv 81 \equiv 11 \pmod{35}$.

**Example P6.1.54 (the last two digits).** $\varphi(100) = 40$, and the group of units modulo $100$ has $7^4 = 2401 \equiv 1$. So $7^{2026} = (7^4)^{506} \cdot 7^2 \equiv 49 \pmod{100}$. The last two digits are $49$. Note that the order of $7$ is $4$, a divisor of $\varphi(100) = 40$ that is smaller than $40$.

**Example P6.1.55 (an inverse by Fermat).** In $\mathbb{Z}/101$ the inverse of $5$ is $5^{99}$, since $5^{100} \equiv 1$. A computation gives $5^{99} \equiv 81$, and $5 \cdot 81 = 405 = 4 \cdot 101 + 1$.

For two subgroups of one group, the size of the set of products depends on their intersection.

**Definition P6.1.56 (product of two subsets).** For subgroups $H$ and $K$ of $G$ the set $HK$ is $\{hk : h \in H, k \in K\}$.

**Example P6.1.57 ($HK$ in $\mathbb{Z}/12$).** Let $H = \{0, 4, 8\}$ and $K = \{0, 6\}$. Then $H + K = \{0, 2, 4, 6, 8, 10\}$ with $6$ elements, and $H \cap K = \{0\}$.

**Example P6.1.58 ($HK$ is all of the group).** Let $H = \{0, 4, 8\}$ and $K = \{0, 3, 6, 9\}$. Then $H \cap K = \{0\}$ and $H + K$ has $12$ elements, so it is $\mathbb{Z}/12$.

In both examples $|HK| = |H||K|$, because the intersection is $\{0\}$; the proposition covers larger intersections.

**Proposition P6.1.59 (the product formula).** Let $H$ and $K$ be subgroups of a finite group $G$. Then $|HK| \cdot |H \cap K| = |H| \cdot |K|$.

Lean: no Mathlib name is given for this form.

The idea is to count the pairs $(h, k)$ by the product $hk$ and to show that each element of $HK$ is hit by exactly $|H \cap K|$ pairs. *Proof.* Consider the map $f : H \times K \to HK$ with $f(h, k) = hk$. It is onto by the definition of $HK$. Fix $x = h_0 k_0$ in $HK$ and let $(h, k)$ be a pair with $hk = x$. Put $t = h_0^{-1} h$, which is in $H$. From $hk = h_0 k_0$ it follows that $t = h_0^{-1} h = k_0 k^{-1}$, which is in $K$. So $t \in H \cap K$, and $(h, k) = (h_0 t, t^{-1} k_0)$. Conversely each $t \in H \cap K$ gives the pair $(h_0 t, t^{-1} k_0)$ of $H \times K$ with the product $h_0 t t^{-1} k_0 = x$, and different $t$ give different pairs. So each $x \in HK$ has exactly $|H \cap K|$ preimages, and $|H||K| = |H \cap K| \cdot |HK|$. $\square$

For nested subgroups the indices multiply.

**Theorem P6.1.60 (the tower of indices).** Let $G$ be finite and $K \le H \le G$. Then $[G : K] = [G : H] \cdot [H : K]$.

Lean: `Subgroup.relIndex_mul_index` states $K.\mathrm{relIndex}\ H \cdot H.\mathrm{index} = K.\mathrm{index}$ for $K \le H$ (proved in Mathlib).

*Proof.* By the theorem of Lagrange, $[G : K] = |G|/|K|$, $[G : H] = |G|/|H|$ and $[H : K] = |H|/|K|$. The product of the last two is the first. $\square$

**Example P6.1.61 (the tower).** In $\mathbb{Z}/12$ take $K = \{0, 4, 8\}$ and $H = \{0, 2, 4, 6, 8, 10\}$. Then $[G : K] = 4$, $[G : H] = 2$ and $[H : K] = 2$, and $4 = 2 \cdot 2$.

### Examples

**Example P6.1.62 (cosets and a congruence).** The cosets of $n\mathbb{Z}$ in $\mathbb{Z}$ are the residue classes modulo $n$, and the condition $a^{-1}b \in H$ in part (ii) of the lemma is $b - a \in n\mathbb{Z}$, which is $a \equiv b \pmod n$. So the lemma on cosets holds for congruences, and part (iii) says that two residue classes are equal or disjoint.

**Example P6.1.63 (the exponent that is not needed).** Fermat's theorem needs only the order $p - 1$ of the group of units. Take $p = 13$ and $a = 10$. The powers of $10$ modulo $13$ are $10, 9, 12, 3, 4, 1$, so $\operatorname{ord}(10) = 6$, which divides $12$. Also $10^{12} = (10^6)^2 \equiv 1$.

**Example P6.1.64 (a prime test by the order).** Suppose that $2^{n-1} \not\equiv 1 \pmod n$. Then $n$ is not a prime, by Fermat's theorem. For $n = 91$ the number $2^{90} \bmod 91$ is $64$, not $1$, so $91$ is composite. Indeed $91 = 7 \cdot 13$. The converse fails: $2^{340} \equiv 1 \pmod{341}$ although $341 = 11 \cdot 31$. Chapter 6 treats this.

### Exercises

Exercise 1 lists cosets by hand. Exercises 4, 5, 6 and 12 apply the theorems of Fermat and Euler, and exercise 6 asks for the shortest chain of multiplications. Exercises 2, 3 and 7 treat small groups, and exercise 9 needs only Lagrange's theorem. Exercises 8, 10 and 11 are the longest: subgroups of index $2$, Wilson's theorem by pairing each residue with its inverse, and the index of an intersection.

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

Mathlib has the material of this section. A coset is an element of the quotient `G ⧸ H`, defined by the relation of part (ii) of the lemma. Lagrange's theorem is stated there as a divisibility and as an equation with the index, and the order of an element and the theorems of Fermat and Euler for the units of `ZMod n` are library theorems as well. The product formula is the one statement here for which the library has no theorem in this form.

### Notes and history

Lagrange proved a special case of the theorem for the group of permutations of the roots of a polynomial in 1771. The form for general finite groups is from the nineteenth century. Fermat stated his theorem in a letter of 1640 without proof, and Euler published the first proof in 1736 and the general theorem for $\varphi(n)$ in 1763. The proof by cosets, in which the theorems of Fermat and Euler are the case of the unit group, is the one given by all texts of algebra, and it is also the proof of `Sho09`. TAOCP uses the theorem in Section 3.2.1.2, where the period of a linear congruential sequence modulo a prime divides $p - 1$, and in Section 4.5.4, where the tests of primality start from Fermat's theorem.
