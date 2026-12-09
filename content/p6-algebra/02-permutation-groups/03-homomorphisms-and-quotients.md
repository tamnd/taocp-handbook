---
title: Homomorphisms and quotients
sources: [Sho09, Knu97b]
reads_with: [Sho09:6]
requires: [P1, P2.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Homomorphisms and quotients

### Statement

A homomorphism usually forgets something: the sign keeps only the parity of a permutation, and reduction modulo $n$ cannot tell $x$ from $x + n$. What is forgotten is the kernel, and what remains, the image, is the group obtained by dividing the kernel out. The sign of Section 2.1 is the example to keep in mind: it sends $S_n$ onto $\{1, -1\}$, forgets everything but the parity, and has the kernel $A_n$. The section shows that every homomorphism follows this pattern.

**Definition P6.2.91 (kernel and image).** Let $f: G \to H$ be a homomorphism. The kernel of $f$ is $\ker f = \{g \in G : f(g) = e_H\}$. The image of $f$ is $\operatorname{im} f = \{f(g) : g \in G\}$.

**Example P6.2.92 (the sign and the reduction).** The kernel of $\operatorname{sgn}: S_n \to \{1, -1\}$ is $A_n$ and the image is $\{1, -1\}$ for $n \ge 2$. The reduction $\mathbb{Z} \to \mathbb{Z}/n$ has the kernel $n\mathbb{Z}$, the multiples of $n$, and the image $\mathbb{Z}/n$.

**Example P6.2.93 (the map $x \mapsto 2^x$).** The map $\mathbb{Z}/12 \to (\mathbb{Z}/13)^{\times}$, $x \mapsto 2^x \bmod 13$, is a homomorphism, since $2^{12} \equiv 1$. Its kernel is $\{0\}$, since $2$ has the order $12$ modulo $13$. So the map is injective, and its image has $12$ elements, so it is all of $(\mathbb{Z}/13)^{\times}$.

The kernel and the image are subgroups, and the kernel detects whether anything is forgotten.

**Proposition P6.2.94 (kernel and image).** The kernel of $f$ is a subgroup of $G$, the image of $f$ is a subgroup of $H$, and $f$ is injective if and only if $\ker f = \{e\}$.

*Proof.* Everything follows from $f(ab^{-1}) = f(a) f(b)^{-1}$. The set $\ker f$ holds $e$, and for $a, b$ in it $f(ab^{-1}) = f(a) f(b)^{-1} = e$. The set $\operatorname{im} f$ holds $e = f(e)$, and $f(a) f(b)^{-1} = f(ab^{-1})$. If $f$ is injective, then $f(g) = e = f(e)$ gives $g = e$. If $\ker f = \{e\}$ and $f(a) = f(b)$, then $f(ab^{-1}) = e$, so $ab^{-1} = e$ and $a = b$. $\square$

**Example P6.2.95 (a kernel of order 4).** Let $S_4$ act on the three partitions of $\{1, 2, 3, 4\}$ into two pairs: $P_1 = \{\{1,2\},\{3,4\}\}$, $P_2 = \{\{1,3\},\{2,4\}\}$, $P_3 = \{\{1,4\},\{2,3\}\}$. This gives a homomorphism $\rho: S_4 \to S_3$. Its kernel is the set of the permutations that fix each of the three partitions, namely $V = \{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$. Testing all $24$ permutations of $\{1, 2, 3, 4\}$ finds exactly these four.

**Example P6.2.96 (a map with a trivial kernel).** The map $\mathbb{Z}/4 \to S_4$ that sends $k$ to the $k$-th power of $(1\ 2\ 3\ 4)$ is a homomorphism with the kernel $\{0\}$.

Not every subgroup is a kernel. A kernel contains with each element all its conjugates, and the subgroups with this property need a name.

**Definition P6.2.97 (normal subgroup).** A subgroup $N$ of $G$ is normal, written $N \trianglelefteq G$, when $gng^{-1} \in N$ for all $g \in G$ and $n \in N$.

**Example P6.2.98 (normal and not normal in $S_3$).** In $S_3$ the subgroup $A_3 = \{e, (1\ 2\ 3), (1\ 3\ 2)\}$ is normal: a conjugate of a $3$-cycle is a $3$-cycle, by the proposition on conjugation, and $A_3$ holds both $3$-cycles. The subgroup $\{e, (1\ 2)\}$ is not normal: the conjugate of $(1\ 2)$ by $(2\ 3)$ is $(1\ 3)$, which is not in the subgroup.

**Example P6.2.99 (the subgroups of $S_4$).** The subgroup $V$ of the last example is normal in $S_4$. A conjugate of a permutation of the type $2, 2$ has the type $2, 2$, and $V$ holds all three of them. The subgroup $\langle (1\ 2\ 3) \rangle$ is not normal: its conjugate by $(3\ 4)$ is $\langle (1\ 2\ 4) \rangle$, a different subgroup.

The definition has two other forms, which are the ones used in practice.

**Proposition P6.2.100 (equivalent forms).** For a subgroup $N$ of $G$ these statements are equivalent. (a) $N$ is normal. (b) $gNg^{-1} = N$ for all $g$. (c) $gN = Ng$ for all $g$, that is, each left coset is a right coset. In a commutative group each subgroup is normal. A kernel is a normal subgroup. A subgroup of index $2$ is normal.

Lean: `MonoidHom.normal_ker` is the instance that says that a kernel is normal, and `Subgroup.normal_of_index_eq_two` says that a subgroup of index $2$ is normal (proved in Mathlib).

*Proof.* The forms are proved in a circle, (a) to (b) to (c) to (a). If (a) holds, then $gNg^{-1} \subseteq N$ and, with $g^{-1}$, $g^{-1} N g \subseteq N$, so $N \subseteq gNg^{-1}$. This is (b). The statement (b) gives $gN = gNg^{-1} g = Ng$, which is (c). The statement (c) gives $gng^{-1} \in Ng g^{-1} = N$, which is (a). For a commutative group $gng^{-1} = n$. For a kernel, $f(gng^{-1}) = f(g) f(n) f(g)^{-1} = e$ when $f(n) = e$. For the index $2$, the left cosets of $N$ are $N$ and $G \setminus N$, and the right cosets are also $N$ and $G \setminus N$, so (c) holds. $\square$

**Example P6.2.101 (index 2).** The group $A_n$ has the index $2$ in $S_n$, and the cosets are the even and the odd permutations. The subgroup $\langle 2 \rangle = \{0, 2, 4, 6, 8, 10\}$ of $\mathbb{Z}/12$ has the index $2$, and it is normal as $\mathbb{Z}/12$ is commutative.

**Example P6.2.102 (a subgroup of index 3 that is not normal).** The subgroup $\{e, (1\ 2)\}$ of $S_3$ has the index $3$. The left coset $(1\ 3)\{e, (1\ 2)\} = \{(1\ 3), (1\ 3)(1\ 2)\} = \{(1\ 3), (1\ 2\ 3)\}$ differs from the right coset $\{e, (1\ 2)\}(1\ 3) = \{(1\ 3), (1\ 2)(1\ 3)\} = \{(1\ 3), (1\ 3\ 2)\}$.

Normality is what lets cosets be multiplied. Multiply $aN$ by $bN$ through representatives, and the answer must not depend on which representatives are taken; this is exactly where the condition $gng^{-1} \in N$ is used.

**Theorem P6.2.103 (the quotient group).** Let $N \trianglelefteq G$. The rule $(aN)(bN) = (ab)N$ is well defined on the set $G/N$ of the left cosets, and it makes $G/N$ a group of order $[G : N]$. The map $\pi: G \to G/N$, $g \mapsto gN$, is a homomorphism onto $G/N$ with the kernel $N$.

Lean: the quotient group is `G ⧸ N` for a normal subgroup `N`, and `QuotientGroup.mk'` is the map $\pi$ (proved in Mathlib).

*Proof.* The only thing to prove is that the product does not depend on the representatives; the group laws are then inherited. Let $aN = a'N$ and $bN = b'N$, so $a' = an_1$ and $b' = bn_2$ with $n_1, n_2 \in N$. Then $a'b' = a n_1 b n_2 = ab (b^{-1} n_1 b) n_2$, and $b^{-1} n_1 b \in N$ since $N$ is normal. So $a'b' \in abN$ and the product is well defined. The associative law, the identity $N$ and the inverse $a^{-1}N$ of $aN$ are inherited from $G$. The map $\pi$ is a homomorphism by the rule, it is onto, and $\pi(g) = N$ if and only if $g \in N$. $\square$

**Example P6.2.104 ($\mathbb{Z}/12$ modulo $\langle 4 \rangle$).** The subgroup $N = \{0, 4, 8\}$ has the four cosets $\{0, 4, 8\}$, $\{1, 5, 9\}$, $\{2, 6, 10\}$ and $\{3, 7, 11\}$. The quotient is cyclic of order $4$, generated by the coset of $1$, and the product of cosets is the sum of residues modulo $4$.

**Example P6.2.105 ($S_n$ modulo $A_n$).** The quotient $S_n/A_n$ has the two elements $A_n$ and $(1\ 2)A_n$, and the product of the odd coset with itself is the even coset. The quotient is the group of order $2$, which is the image of the sign.

That last remark is the general fact. The quotient by the kernel is the image, so the sign and $\mathbb{Z}/12 \to \mathbb{Z}/4$ are two cases of one theorem. The proof checks that a coset of the kernel is exactly a fibre of the map.

**Theorem P6.2.106 (the first isomorphism theorem).** Let $f: G \to H$ be a homomorphism. The map $\bar f: G/\ker f \to \operatorname{im} f$, $\bar f(g \ker f) = f(g)$, is a well defined isomorphism. So $G/\ker f \cong \operatorname{im} f$ and $|G| = |\ker f| \cdot |\operatorname{im} f|$ for a finite $G$.

Lean: `QuotientGroup.quotientKerEquivRange` is the isomorphism of $G/\ker\varphi$ with the range of $\varphi$ (proved in Mathlib).

*Proof.* Let $K = \ker f$; it is normal by Proposition P6.2.100, so $G/K$ is a group by Theorem P6.2.103. One computation gives both well definedness and injectivity: $g K = g' K$ if and only if $g^{-1} g' \in K$, which is $f(g) = f(g')$. This shows that $\bar f$ is well defined, and also that it is injective. It is a homomorphism, since $\bar f(gK \cdot g'K) = f(gg') = f(g) f(g')$. It is onto $\operatorname{im} f$ by definition. The count is the theorem of Lagrange, $|G| = [G : K] |K|$. $\square$

The theorem is most useful when a map is known and its image is not. The action of $S_4$ on the three pair-partitions, whose kernel $V$ was found above, is a case in point.

**Example P6.2.107 ($S_4/V \cong S_3$).** The kernel of $\rho: S_4 \to S_3$ is $V$, of order $4$. By the theorem the image has $24/4 = 6$ elements, so $\rho$ is onto $S_3$, and $S_4/V \cong S_3$. The subgroup $V$ is a normal subgroup of order $4$, and the quotient is not commutative.

**Example P6.2.108 ($A_4/V \cong \mathbb{Z}/3$).** The restriction of $\rho$ to $A_4$ has the kernel $V$, since $V \subseteq A_4$. The image has $12/4 = 3$ elements, so it is a subgroup of $S_3$ of order $3$, which is $A_3$, and $A_4/V \cong \mathbb{Z}/3$.

**Example P6.2.109 (units modulo a product).** Let $\gcd(m, n) = 1$. The map $(\mathbb{Z}/mn)^{\times} \to (\mathbb{Z}/m)^{\times} \times (\mathbb{Z}/n)^{\times}$, $x \mapsto (x \bmod m, x \bmod n)$, is a homomorphism. Its kernel is the set of the $x$ with $m \mid x - 1$ and $n \mid x - 1$, which is $mn \mid x - 1$, so $x = 1$. So it is injective. For $m = 3$ and $n = 7$ both sides have $12$ elements, and the map is an isomorphism. The map is an isomorphism for all coprime $m$ and $n$, by the Chinese remainder theorem, which Example P6.3.102 meets for $m = 4$ and $n = 9$.

The permutation groups of this chapter are not special cases: they contain every finite group.

**Theorem P6.2.110 (Cayley).** Let $G$ be a group. The map $\lambda: G \to \operatorname{Sym}(G)$, where $\lambda_g(x) = gx$, is an injective homomorphism. So $G$ is isomorphic to a subgroup of $\operatorname{Sym}(G)$, and a group of order $n$ is isomorphic to a subgroup of $S_n$.

Lean: `MulAction.toPermHom` is the homomorphism of an action to the permutations of the set; the action of $G$ on itself by the left product gives $\lambda$ (proved in Mathlib).

*Proof.* The idea is to let $G$ act on itself and apply the proposition that an action is a homomorphism. The action of $G$ on itself by the left product is an action, so $\lambda$ is a homomorphism, by the proposition on actions. If $\lambda_g$ is the identity map, then $g = \lambda_g(e) = e$. So $\ker \lambda = \{e\}$. For the second statement, number the elements of $G$ as $1, \dots, n$. $\square$

**Example P6.2.111 ($\mathbb{Z}/4$ in $S_4$).** The element $1$ of $\mathbb{Z}/4$ acts on $\mathbb{Z}/4$ as $x \mapsto x + 1$, which is the cycle $(0\ 1\ 2\ 3)$, and the element $2$ acts as $(0\ 2)(1\ 3)$. The group $\mathbb{Z}/4$ is the subgroup $\{e, (0\ 1\ 2\ 3), (0\ 2)(1\ 3), (0\ 3\ 2\ 1)\}$ of $S_4$.

**Example P6.2.112 ($S_3$ in $S_6$).** In the embedding of $S_3$ in $S_6$ the identity goes to the identity, each of the three transpositions goes to a product of three disjoint $2$-cycles, and each of the two $3$-cycles goes to a product of two disjoint $3$-cycles. In general an element of order $k$ goes to a permutation with $|G|/k$ cycles of length $k$, since each orbit of $\langle g \rangle$ on $G$ is a coset and has $k$ elements.

The last definition names the subgroups that a few elements build.

**Definition P6.2.113 (generating set).** Let $S$ be a subset of a group $G$. The subgroup generated by $S$, written $\langle S \rangle$, is the smallest subgroup of $G$ that contains $S$. It is the set of the products $s_1^{\epsilon_1} \cdots s_r^{\epsilon_r}$ with $s_i \in S$ and $\epsilon_i = \pm 1$, including the empty product $e$.

**Example P6.2.114 (generators of $S_4$ and $A_4$).** The permutations $(1\ 2)$ and $(1\ 2\ 3\ 4)$ generate $S_4$. The permutations $(1\ 2\ 3)$ and $(2\ 3\ 4)$ generate $A_4$, which has $12$ elements. Listing all products of the generators gives $24$ and $12$ permutations.

**Example P6.2.115 (a cyclic and a non-cyclic case).** The set $S = \{4, 6\}$ in $\mathbb{Z}/12$ generates $\{0, 2, 4, \dots, 10\}$, since $6 - 4 = 2$. The set $\{(1\ 2), (3\ 4)\}$ in $S_4$ generates a group of order $4$, as the two elements commute.

**Example P6.2.116 (a sliding puzzle).** The sign gives an invariant for a sliding puzzle. A board with $2 \times 3$ cells holds five numbered tiles and one blank. A move slides a tile into the blank. A state is a bijection from the six cells to the labels $\{0, 1, \dots, 5\}$, where $0$ is the blank. A move exchanges the contents of the blank cell and a neighbor, so it multiplies the state by a transposition of the cells. After $m$ moves the sign of the state has changed by $(-1)^m$. Color the cells like a chessboard. Each move changes the color of the cell of the blank, so the blank is on a cell of the starting color after an even number of moves. Thus, for each position of the blank, the reachable states are in one coset of $A_6$, which means at most $60$ of the $120$ arrangements of the five tiles. With six positions of the blank the number of reachable states is at most $360$. A breadth-first search from the start $1, 2, 3, 4, 5, 0$ over all $720$ states reaches exactly $360$ of them, so the half that the parity allows is all reachable.

The same argument, with a board of $4 \times 4$ cells, proves that at most half of the arrangements of the classical fifteen puzzle can be reached.

### Examples

**Example P6.2.117 (homomorphisms from a cyclic group).** A homomorphism $\mathbb{Z}/12 \to \mathbb{Z}/8$ is fixed by the image $x$ of $1$, with $12 x \equiv 0 \pmod 8$, which is $4x \equiv 0$, so $x$ is even. There are four homomorphisms, with $x = 0, 2, 4, 6$. The one with $x = 2$ has the kernel $\{0, 4, 8\}$.

**Example P6.2.118 (the commutator subgroup of $S_3$).** The commutators $aba^{-1}b^{-1}$ in $S_3$ generate a subgroup that holds $(1\ 2)(1\ 3)(1\ 2)(1\ 3) = (1\ 3\ 2)^2 = (1\ 2\ 3)$. The commutators are all in $A_3$, since the sign of a commutator is $1$. So the subgroup is $A_3$, and $S_3/A_3$ is commutative.

**Example P6.2.119 (a homomorphism from $S_3$ to $\mathbb{Z}/6$).** The image of a homomorphism $S_3 \to \mathbb{Z}/6$ is commutative, so the kernel holds all commutators and so $A_3$. So it factors through $S_3/A_3 \cong \mathbb{Z}/2$. The image of a transposition has order at most $2$, so it is $0$ or $3$. There are exactly two homomorphisms.

### Exercises

Exercises 1 to 3 test the definitions of normal subgroup and quotient, and 4 to 6 use the first isomorphism theorem on orders, on units and on subgroups of a quotient. Exercises 7 and 8 return to Cayley's embedding and to $A_4/V$. Exercises 9 to 12 lead further, to commutators, centers, groups of order $p^2$ and counts of homomorphisms.

1. [M15] Which of these subgroups are normal: $\langle (1\ 2) \rangle$ in $S_4$, $A_4$ in $S_4$, $\langle (1\ 2\ 3) \rangle$ in $A_4$?
2. [M20] Prove that a subgroup of index $2$ is normal, and that the intersection of normal subgroups is normal.
3. [M20] List the cosets of $\langle 6 \rangle$ in $\mathbb{Z}/12$, and show that the quotient is isomorphic to $\mathbb{Z}/6$.
4. [M15] Prove that a homomorphism from a group of order $15$ to a group of order $8$ is trivial.
5. [M25] Let $\gcd(m, n) = 1$. Prove that the map $(\mathbb{Z}/mn)^{\times} \to (\mathbb{Z}/m)^{\times} \times (\mathbb{Z}/n)^{\times}$ is onto, so it is an isomorphism, and check it for $m = 3$, $n = 5$ with a table of the eight pairs.
6. [M25] Let $N \trianglelefteq G$. Prove that the subgroups of $G/N$ correspond one to one to the subgroups of $G$ that hold $N$, and find the subgroups of $\mathbb{Z}/12 / \langle 4 \rangle$ by this rule.
7. [M22] Prove that in the embedding of Cayley an element of order $k$ goes to a permutation with $|G|/k$ cycles of length $k$, and write the images of $s_{12}$ and of $a$ in $S_3$ as permutations of its six elements.
8. [M20] Prove that $A_4 / V$ is cyclic of order $3$, and that $A_4$ has no normal subgroup of order $2$ or $3$.
9. [M25] Prove that the commutators $aba^{-1}b^{-1}$ of a group $G$ generate a normal subgroup $G'$, that $G/G'$ is commutative, and that each homomorphism from $G$ to a commutative group has $G'$ in its kernel. Find $G'$ for $G = S_4$.
10. [M25] Prove that if $G/Z(G)$ is cyclic, then $G$ is commutative.
11. [M30] Prove that a group of order $p^2$ with a prime $p$ is commutative, and give a commutative group of order $p^2$ that is not cyclic.
12. [M22] Count the homomorphisms $S_3 \to \mathbb{Z}/6$ again by a table of the possible images of $(1\ 2)$ and $(1\ 2\ 3)$, and count the homomorphisms $\mathbb{Z}/12 \to (\mathbb{Z}/13)^{\times}$.

### Lean

Mathlib has kernels, normal subgroups, quotient groups and the first isomorphism theorem. It proves that a kernel is normal and that a subgroup of index $2$ is normal, and it turns an action into a homomorphism to the permutations, which for the left product of a group on itself is Cayley's map.

### Notes and history

The normal subgroup and the quotient group are due to Galois, who used the normal subgroups in 1832 to study the roots of polynomial equations, and to Holder, who defined the quotient group in 1889. The theorem of Cayley is from 1854. The invariant of the sliding puzzle is the argument that Johnson and Story gave in 1879 for the "fifteen puzzle". TAOCP Section 5.1.1 studies the inversions as a measure of disorder, and Section 7.2.1.2 of Volume 4 generates all permutations by exchanges. `Sho09` covers the first isomorphism theorem, and Chapter 3 of this volume proves it for rings.
