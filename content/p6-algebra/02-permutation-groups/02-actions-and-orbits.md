---
title: Actions and orbits
sources: [Sho09, Knu97b]
reads_with: [Sho09:6]
requires: [P1, P2.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Actions and orbits

### Statement

How many different necklaces can be made from four beads in two colors? There are $16$ colorings of the four positions, but turning a necklace does not make a new one, so some colorings must be counted as one. Listing the classes is easy here and hopeless for ten beads and five colors. The way out is to see the rotations as a group that moves the colorings about, and to count the classes, called orbits, with a formula. That needs a language for "the group moves the points", which is an action. The size of an orbit turns out to be the index of a stabilizer, and from this Burnside's lemma counts the orbits by counting fixed points.

**Definition P6.2.49 (action).** Let $G$ be a group and $X$ a set. An action of $G$ on $X$ is a rule that sends each pair $(g, x)$ to an element $g \cdot x$ of $X$, such that $e \cdot x = x$ and $(gh) \cdot x = g \cdot (h \cdot x)$ for all $g, h \in G$ and $x \in X$.

**Example P6.2.50 (the symmetric group on its letters).** The group $S_n$ acts on $X = \{1, \dots, n\}$ by $\sigma \cdot x = \sigma(x)$. The first rule holds, since $e$ is the identity map. The second rule is the definition of the product $\sigma\tau$.

**Example P6.2.51 (rotation of colorings).** Let $X$ be the set of the $16$ words of length $4$ over the letters $0$ and $1$, and let $G = \mathbb{Z}/4$. Let $r \cdot w$ move each letter of $w$ by $r$ places to the right, with a wrap around at the end. For example $1 \cdot 0011 = 1001$ and $2 \cdot 0011 = 1100$. Then $0 \cdot w = w$, and the shift by $r$ followed by the shift by $s$ is the shift by $r + s$. The rule is an action.

**Example P6.2.52 (the action of a group on itself).** Every group $G$ acts on the set $G$ by the left product $g \cdot x = gx$, and by the conjugation $g \cdot x = gxg^{-1}$. For the conjugation, $(gh) \cdot x = ghx h^{-1} g^{-1} = g \cdot (h \cdot x)$. The map $x \mapsto xg$ is not an action in this form, since it reverses the order of the product. The map $x \mapsto x g^{-1}$ is one.

An action is a group of permutations in disguise, which is why it belongs in this chapter.

**Proposition P6.2.53 (an action is a homomorphism).** Let $G$ act on $X$. For each $g$ the map $x \mapsto g \cdot x$ is a permutation of $X$, and the map $G \to \operatorname{Sym}(X)$ that sends $g$ to this permutation is a homomorphism. Conversely, each homomorphism $G \to \operatorname{Sym}(X)$ defines an action.

*Proof.* The map $x \mapsto g\cdot x$ has the inverse $x \mapsto g^{-1} \cdot x$, since $g^{-1} \cdot (g \cdot x) = (g^{-1} g) \cdot x = e \cdot x = x$, and the same in the other order. The second rule says that the permutation of $gh$ is the composite of the permutations of $g$ and $h$, which is the homomorphism property. For the converse put $g \cdot x = \phi(g)(x)$. $\square$

**Example P6.2.54 (the homomorphism of the rotations).** In the example of the words of length $4$, the rotation by $1$ is the permutation of the $16$ words that has the cycles $(0000)$, $(1111)$, $(0101\ 1010)$ and the three cycles of four words that contain $0001$, $0011$ and $0111$. Its order is $4$, like the order of $1 \in \mathbb{Z}/4$.

**Example P6.2.55 (the units acting on the residues).** The group $(\mathbb{Z}/7)^{\times}$ acts on $\mathbb{Z}/7$ by $g \cdot x = gx$. The element $3$ gives the permutation $0 \to 0$, $1 \to 3 \to 2 \to 6 \to 4 \to 5 \to 1$, a cycle of length $6$ on the nonzero residues.

Two questions can be asked about a point: where the group sends it, and what fixes it.

**Definition P6.2.56 (orbit, stabilizer, fixed points).** Let $G$ act on $X$ and let $x \in X$. The orbit of $x$ is $G \cdot x = \{g \cdot x : g \in G\}$. The stabilizer of $x$ is $G_x = \{g \in G : g \cdot x = x\}$. For $g \in G$ the set of fixed points of $g$ is $X^g = \{x \in X : g \cdot x = x\}$.

**Example P6.2.57 (rotations of words).** For the action of $\mathbb{Z}/4$ on words of length $4$, the orbit of $0011$ is $\{0011, 1001, 1100, 0110\}$ and its stabilizer is $\{0\}$. The orbit of $0101$ is $\{0101, 1010\}$ and its stabilizer is $\{0, 2\}$. The orbit of $0000$ is itself and its stabilizer is $\mathbb{Z}/4$.

**Example P6.2.58 (the action on pairs).** The group $S_4$ acts on the six $2$-element subsets of $\{1, 2, 3, 4\}$ by $\sigma \cdot \{a, b\} = \{\sigma(a), \sigma(b)\}$. The orbit of $\{1, 2\}$ is all six subsets. Its stabilizer is $\{e, (1\ 2), (3\ 4), (1\ 2)(3\ 4)\}$, with four elements. The fixed set of $(1\ 2)$ is $\{\{1, 2\}, \{3, 4\}\}$.

Orbits are the classes of the necklace question, so they had better split the set cleanly.

**Proposition P6.2.59 (orbits partition the set).** The orbits of an action are the classes of an equivalence relation, so they split $X$ into disjoint sets. Each stabilizer $G_x$ is a subgroup of $G$.

*Proof.* Write $x \sim y$ when $y = g \cdot x$ for some $g$. The relation is reflexive with $g = e$, symmetric with $g^{-1}$, and transitive with the product, by the second rule of an action. The classes are the orbits. For the stabilizer, $e \in G_x$. If $g, h \in G_x$, then $(gh) \cdot x = g \cdot (h \cdot x) = g \cdot x = x$. Also $g^{-1} \cdot x = g^{-1} \cdot (g \cdot x) = x$. $\square$

**Example P6.2.60 (the orbits of the rotation).** The $16$ words of length $4$ split into $6$ orbits: $\{0000\}$, $\{1111\}$, $\{0101, 1010\}$, and the three orbits of size $4$ that hold $0001$, $0011$ and $0111$. The sizes are $1 + 1 + 2 + 4 + 4 + 4 = 16$.

**Example P6.2.61 (orbits of conjugation).** The orbits of the conjugation action of $G$ on itself are the conjugacy classes. For $G = S_3$ they are $\{e\}$, the three transpositions and the two $3$-cycles, by the theorem on cycle types. The stabilizer of $x$ is the centralizer $C(x) = \{g : gx = xg\}$.

How large is an orbit? The orbit of $0011$ has $4$ words, and its stabilizer has $1$ element; the orbit of $0101$ has $2$ words and a stabilizer with $2$. In both cases the product is $|G| = 4$. The reason is that two group elements send $x$ to the same place exactly when they differ by an element of the stabilizer, so the cosets of the stabilizer, which are counted by the index, correspond to the points of the orbit.

**Theorem P6.2.62 (orbit and stabilizer).** Let $G$ act on $X$ and $x \in X$. The map $g G_x \mapsto g \cdot x$ is a well defined bijection from the set of left cosets of $G_x$ onto the orbit $G \cdot x$. So $|G \cdot x| = [G : G_x]$, and if $G$ is finite, $|G| = |G \cdot x| \cdot |G_x|$.

Lean: `MulAction.card_orbit_mul_card_stabilizer_eq_card_group` states $|\text{orbit}| \cdot |\text{stabilizer}| = |G|$ and `MulAction.orbitEquivQuotientStabilizer` is the bijection (proved in Mathlib).

*Proof.* The equality $g \cdot x = h \cdot x$ holds if and only if $h^{-1} g \cdot x = x$, which is $h^{-1} g \in G_x$, which is $g G_x = h G_x$. So the map is well defined and injective. It is onto by the definition of the orbit. The last formula is the theorem of Lagrange. $\square$

**Example P6.2.63 (the orbit of a pair).** In the action of $S_4$ on pairs, the orbit of $\{1, 2\}$ has $6$ elements and the stabilizer has $4$, and $6 \cdot 4 = 24 = |S_4|$.

**Example P6.2.64 (the 3-subsets of 5 letters).** The theorem finds the size of a stabilizer without listing it. The group $S_5$ acts on the $\binom{5}{3} = 10$ subsets of three letters. The orbit of $\{1, 2, 3\}$ is all of them. So the stabilizer has $120 / 10 = 12$ elements. It is the group of the permutations that permute $\{1, 2, 3\}$ among themselves and $\{4, 5\}$ among themselves, which has $3! \cdot 2! = 12$ elements.

**Proposition P6.2.65 (stabilizers in an orbit).** If $y = g \cdot x$, then $G_y = g G_x g^{-1}$. So the stabilizers of the points of one orbit are conjugate subgroups and have the same size.

*Proof.* If $h \in G_x$, then $(ghg^{-1}) \cdot y = g \cdot (h \cdot x) = g \cdot x = y$, so $g G_x g^{-1} \subseteq G_y$. By the same argument with $g^{-1}$ and $y$, $g^{-1} G_y g \subseteq G_x$, which is the other inclusion. $\square$

**Example P6.2.66 (stabilizers of pairs).** The stabilizer of $\{1, 2\}$ in $S_4$ is $\{e, (1\ 2), (3\ 4), (1\ 2)(3\ 4)\}$. With $g = (2\ 3)$ the pair $\{1, 3\} = g \cdot \{1, 2\}$ has the stabilizer $g G_x g^{-1} = \{e, (1\ 3), (2\ 4), (1\ 3)(2\ 4)\}$.

**Example P6.2.67 (rotations of the square).** The cyclic group of order $4$ acts on the word $0101$ with the stabilizer $\{0, 2\}$. The word $1010$ is in the same orbit, and its stabilizer is the same group, since in the commutative group $\mathbb{Z}/4$ conjugation changes nothing.

Applied to conjugation, the theorem splits a group into its center and classes whose sizes divide the order.

**Theorem P6.2.68 (the class equation).** Let $G$ be a finite group with the center $Z(G) = \{z : zg = gz \text{ for all } g\}$. Let $x_1, \dots, x_r$ be one element from each conjugacy class of size more than $1$. Then
$$|G| = |Z(G)| + \sum_{i = 1}^{r} [G : C(x_i)].$$

*Proof.* Under the conjugation action the orbit of $x$ is its class. An orbit has one element if and only if $gxg^{-1} = x$ for all $g$, which means $x \in Z(G)$. So the classes of size $1$ are the elements of the center. The other classes have the sizes $[G : C(x_i)]$ by the theorem on orbit and stabilizer, and the classes split $G$. $\square$

**Example P6.2.69 (the class equation of $S_4$).** The classes of $S_4$ are the five cycle types, with $1, 6, 3, 8, 6$ elements. The center is $\{e\}$. So $24 = 1 + 3 + 6 + 6 + 8$, and each number divides $24$.

**Example P6.2.70 (the class equation of $A_4$).** Conjugation by the elements of $A_4$ alone gives the classes of the sizes $1, 3, 4, 4$: the identity, the three products of two transpositions, and two classes of four $3$-cycles each. So $12 = 1 + 3 + 4 + 4$. The $3$-cycles $(1\ 2\ 3)$ and $(1\ 3\ 2)$ are conjugate in $S_4$ but not in $A_4$, so a class of $S_4$ can split in a subgroup.

Back to the necklaces. A coloring is counted once for each rotation that leaves it alone, so the number of orbits should come from the total number of pairs (rotation, coloring) with the rotation fixing the coloring. That total can be counted in two ways, by rotation or by coloring.

**Lemma P6.2.71 (counting fixed points).** Let $G$ be finite and act on the finite set $X$. Then $\sum_{g \in G} |X^g| = \sum_{x \in X} |G_x|$.

*Proof.* Both sums count the pairs $(g, x)$ with $g \cdot x = x$: the left sum by the group element, the right sum by the point. $\square$

**Example P6.2.72 (the lemma for $S_3$ on $\{1, 2, 3\}$).** The fixed sets have the sizes $3$ for $e$, $1$ for each of the three transpositions and $0$ for the two $3$-cycles, so the sum is $3 + 3 + 0 = 6$. The stabilizers have the size $2$ for each of the three points, so the sum is $6$.

**Example P6.2.73 (the lemma for the rotation of words).** The fixed sets of the rotations $0, 1, 2, 3$ on words of length $4$ have the sizes $16, 2, 4, 2$, so the sum is $24$. The stabilizers have the sizes $4$ for the two constant words, $2$ for the two words $0101$ and $1010$, and $1$ for the twelve other words, so the sum is $8 + 4 + 12 = 24$.

The right-hand side of the lemma is where the theorem on orbit and stabilizer enters: an orbit of size $m$ has $|G|/m$ in each of its $m$ stabilizers, so every orbit contributes the same amount, $|G|$. Hence the total divided by $|G|$ is the number of orbits.

**Theorem P6.2.74 (Burnside's counting lemma).** Let a finite group $G$ act on a finite set $X$. The number of orbits is
$$\frac{1}{|G|} \sum_{g \in G} |X^g|.$$

Lean: `MulAction.sum_card_fixedBy_eq_card_orbits_mul_card_group` states that the sum of the sizes of the fixed sets equals the number of orbits times $|G|$ (proved in Mathlib).

*Proof.* Each orbit contributes exactly $|G|$ to the sum of the stabilizer sizes. By the lemma the sum equals $\sum_{x} |G_x|$. By the theorem on orbit and stabilizer, $|G_x| = |G| / |G \cdot x|$. Group the points by orbit. An orbit $O$ has $|O|$ points, each with $|G_x| = |G|/|O|$, so the points of $O$ add $|G|$ to the sum. So the sum is $|G|$ times the number of orbits. $\square$

**Example P6.2.75 (necklaces of four beads, two colors).** The group $\mathbb{Z}/4$ of the rotations acts on the $16$ colorings. The sizes of the fixed sets are $16, 2, 4, 2$, as above. The number of orbits is $(16 + 2 + 4 + 2) / 4 = 6$, which agrees with the list of the six orbits. A coloring is fixed by a rotation if and only if it is constant on the cycles of the rotation, so the fixed set of a rotation with $c$ cycles has $k^c$ elements for $k$ colors.

**Example P6.2.76 (necklaces of six beads, three colors).** The rotations of the six positions have $6, 1, 2, 3, 2, 1$ cycles for the shifts $0, 1, 2, 3, 4, 5$. With three colors the sum of $3^c$ is $729 + 3 + 9 + 27 + 9 + 3 = 780$, and $780 / 6 = 130$ necklaces. If the reflections are also allowed, the group has $12$ elements (the dihedral group of order $12$), and the number of bracelets is $92$.

**Example P6.2.77 (the six reflections).** The reflections of a hexagon of positions fall in two kinds. Three of them fix two opposite positions and swap the other four in two pairs, so they have $4$ cycles. Three of them swap the six positions in three pairs, so they have $3$ cycles. For three colors the fixed sets have the sizes $81$ and $27$. The sum for the twelve elements is $780 + 3 \cdot 81 + 3 \cdot 27 = 1104$, and $1104 / 12 = 92$.

**Example P6.2.78 (the faces of a cube).** The rotation group of a cube has $24$ elements and acts on the six faces. By Example P6.2.75 only the number of cycles of each rotation on the faces matters.

| Kind of rotation | Number | Cycles on the faces |
|---|---|---|
| identity | $1$ | $6$ |
| a quarter turn about the axis of two opposite faces | $6$ | $3$ |
| a half turn about the axis of two opposite faces | $3$ | $4$ |
| a third of a turn about the axis of two opposite vertices | $8$ | $2$ |
| a half turn about the axis of two opposite edges | $6$ | $3$ |

By the lemma of Burnside the number of colorings with $k$ colors, up to rotation, is
$$\frac{k^6 + 3 k^4 + 12 k^3 + 8 k^2}{24}.$$
For $k = 2, 3, 4$ the values are $10$, $57$ and $240$. A direct count of the orbits of the $2^6$ and the $3^6$ colorings under the $24$ rotations gives $10$ and $57$ again.

A second use of orbit counting needs the sizes of orbits to be restricted. When $|G|$ is a power of a prime $p$, so is every orbit size, and fixed points can be counted modulo $p$.

**Definition P6.2.79 (p-group).** Let $p$ be a prime. A finite group is a $p$-group when its order is a power of $p$.

**Example P6.2.80 (small p-groups).** The groups $\mathbb{Z}/8$, $\mathbb{Z}/2 \times \mathbb{Z}/4$ and the symmetry group of a square are $2$-groups of order $8$. The group $\mathbb{Z}/9$ is a $3$-group.

**Example P6.2.81 (a group that is not a p-group).** The group $S_3$ has order $6$, so it is not a $p$-group for any prime.

**Proposition P6.2.82 (fixed points of a p-group).** Let a $p$-group $G$ act on a finite set $X$, and let $X^G = \{x : g \cdot x = x \text{ for all } g\}$. Then $|X| \equiv |X^G| \pmod p$.

*Proof.* The orbits split $X$. The size of an orbit divides $|G|$, so it is a power of $p$. The orbits of size $1$ are the points of $X^G$. Every other orbit has a size divisible by $p$. $\square$

**Example P6.2.83 (a group of order 9 on 7 points).** A group of order $9$ acts on a set of $7$ points. Then $|X^G| \equiv 7 \equiv 1 \pmod 3$, so there is at least one fixed point.

**Example P6.2.84 (a group of order 4 on 6 points).** A group of order $4$ acts on $6$ points. Then $|X^G| \equiv 0 \pmod 2$, and the action can indeed have no fixed point: let $\mathbb{Z}/4$ act with the generator as the permutation $(1\ 2\ 3\ 4)(5\ 6)$. The orbits have the sizes $4$ and $2$.

The congruence has a famous use: a group of order divisible by $p$ must contain an element of order $p$. The trick is to let a cyclic group of order $p$ permute a set of tuples whose size is divisible by $p$, and count the fixed points modulo $p$.

**Theorem P6.2.85 (Cauchy).** Let $G$ be a finite group and $p$ a prime that divides $|G|$. Then $G$ has an element of order $p$. More exactly, the number of solutions of $x^p = e$ is divisible by $p$.

Lean: `exists_prime_orderOf_dvd_card` states that a prime that divides the order of a finite group is the order of some element (proved in Mathlib).

*Proof.* Let $X$ be the set of the $p$-tuples $(g_1, \dots, g_p)$ of elements of $G$ with $g_1 g_2 \cdots g_p = e$. The first $p - 1$ entries can be chosen in an arbitrary way, and then $g_p = (g_1 \cdots g_{p-1})^{-1}$ is fixed. So $|X| = |G|^{p-1}$, and $p$ divides $|X|$. The group $\mathbb{Z}/p$ acts on $X$ by the cyclic shift $(g_1, \dots, g_p) \mapsto (g_2, \dots, g_p, g_1)$. The shifted tuple is in $X$, since $g_1 g_2 \cdots g_p = e$ gives $g_2 \cdots g_p = g_1^{-1}$ and then $g_2 \cdots g_p g_1 = e$. Since $\mathbb{Z}/p$ is a $p$-group, the proposition gives $|X^{\mathbb{Z}/p}| \equiv |X| \equiv 0 \pmod p$. A tuple is fixed by the shift if and only if all its entries are equal, so the fixed tuples are $(g, \dots, g)$ with $g^p = e$. The tuple $(e, \dots, e)$ is one of them, so the number of such tuples is a positive multiple of $p$, and it is at least $p \ge 2$. So some $g \ne e$ has $g^p = e$, and its order is $p$, since it divides the prime $p$ and is not $1$. $\square$

**Example P6.2.86 ($S_4$).** The number of $x \in S_4$ with $x^2 = e$ is $10$, which is divisible by $2$, and the number with $x^3 = e$ is $9$, which is divisible by $3$. Elements of order $2$ and $3$ exist: $(1\ 2)$ and $(1\ 2\ 3)$.

**Example P6.2.87 ($\mathbb{Z}/12$).** The group has $2$ solutions of $2x = 0$, which are $0$ and $6$, and $3$ solutions of $3x = 0$, which are $0, 4, 8$; each count is divisible by its prime. There is no solution of $5x = 0$ other than $0$, and $5$ does not divide $12$.

### Examples

**Example P6.2.88 (the necklaces of five beads).** The rotations of five positions have $5, 1, 1, 1, 1$ cycles. With two colors the sum is $32 + 4 \cdot 2 = 40$, and $40 / 5 = 8$ necklaces. With three colors the sum is $243 + 4 \cdot 3 = 255$, and $255 / 5 = 51$.

**Example P6.2.89 (bracelets of six beads, two colors).** The rotations give $(64 + 2 + 4 + 8 + 4 + 2) / 6 = 14$ necklaces. The three reflections with $4$ cycles fix $16$ colorings each and the three with $3$ cycles fix $8$ each. The total is $84 + 48 + 24 = 156$ and $156 / 12 = 13$ bracelets.

**Example P6.2.90 (commuting pairs).** Let $G$ act on itself by conjugation. The fixed set of $g$ is its centralizer, so by the lemma of Burnside the number of conjugacy classes is the number of pairs $(g, h)$ with $gh = hg$, divided by $|G|$. For $S_3$ there are $18$ commuting pairs, and $18 / 6 = 3$ classes. For $S_4$ there are $120$ pairs, and $120 / 24 = 5$ classes.

### Exercises

Exercises 1 to 3 work with the definitions: which rules are actions, what the orbits and stabilizers are, how stabilizers move along an orbit. Exercises 4 to 6 apply Burnside's lemma to necklaces, cubes and words. Exercises 7 and 8 apply the congruence for $p$-groups. Exercise 9 shows that Lagrange's theorem has no converse, and Exercise 10 finds an element of order $2$ in a group of even order. Exercises 11 and 12 lead further, to the action on cosets and the orbits of a cyclic subgroup.

1. [M15] Prove that the rule $g \cdot x = x g^{-1}$ is an action of $G$ on $G$, and that the rule $g \cdot x = xg$ is an action only if $G$ is commutative.
2. [M15] List the orbits and the stabilizers of the action of $(\mathbb{Z}/7)^{\times}$ on $\mathbb{Z}/7$ by $g \cdot x = gx$.
3. [M20] Prove that if $y = g \cdot x$ then $G_y = g G_x g^{-1}$, and that the kernel of the homomorphism $G \to \operatorname{Sym}(X)$ is $\bigcap_{x} G_x$.
4. [M20] Count the necklaces of eight beads in two colors, first with the rotations alone and then with the rotations and the reflections.
5. [M20] Count the colorings of the faces of a cube with $k$ colors for $k = 2$, with the group of the $24$ rotations, and list the $10$ colorings by the number of faces of each color.
6. [M22] The group $S_3$ acts on the $27$ words of length $3$ over $\{0, 1, 2\}$ by permuting the places. Count the orbits by the lemma of Burnside and check that the answer is $\binom{5}{3}$.
7. [M20] Show that a group of order $15$ that acts on a set of $7$ points has a fixed point.
8. [M22] Let $G$ be a group of order $p^k$ with $k \ge 1$. Prove that its center is not trivial.
9. [M25] Prove that $A_4$ has no subgroup of order $6$.
10. [M20] Prove that a group of even order has an element of order $2$ without the theorem of Cauchy, and count the elements of order $2$ and $3$ in $A_4$.
11. [M25] Let $G$ be a finite group and $H$ a subgroup. Let $G$ act on the set $G/H$ of the left cosets by $g \cdot xH = gxH$. Show that this is an action, find the stabilizer of the coset $xH$, and find the kernel of the action.
12. [M25] Let $G$ act on $X$ and let $g \in G$ have order $m$. Prove that the number of orbits of $\langle g \rangle$ on $X$ is $\frac{1}{m} \sum_{j=0}^{m-1} |X^{g^j}|$, and compute it for $g = (1\ 2\ 3\ 4)$ acting on the $2$-subsets of $\{1, 2, 3, 4\}$.

### Lean

Mathlib proves the orbit-stabilizer theorem, as an equality of sizes and as a bijection, Burnside's lemma in the form $\sum_g |X^g| = |G|$ times the number of orbits, and Cauchy's theorem. For the class equation and the congruence for $p$-groups the proofs above are the reference.

### Notes and history

The lemma that is called the lemma of Burnside was known to Cauchy and to Frobenius before Burnside printed it in 1897. Polya used it in 1937 for the enumeration of chemical compounds, in the form that gives the generating function by the cycle index. P3 treats this form. The proof of the theorem of Cauchy by the cyclic shift of tuples is due to McKay in 1959. TAOCP Section 1.3.3 counts the cycles of a product of permutations, which is the count of the orbits of a cyclic group. `Sho09` also treats group actions.
