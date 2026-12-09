---
title: The symmetric group
sources: [Sho09, Knu97b]
reads_with: [Sho09:6]
requires: [P1, P2.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The symmetric group

### Statement

A permutation written as a list of images hides two things: how often it must be repeated to return to the start, and which other permutations differ from it only in the names of the letters. Its cycles show both, and that is why cycle notation is worth the effort. Every computation below depends on the order of the factors. A product is a composition of maps, so in $\sigma\tau$ the permutation $\tau$ acts first, and $(\sigma\tau)(x) = \sigma(\tau(x))$.

**Definition P6.2.1 (permutation, symmetric group).** A permutation of a set $X$ is a bijection $X \to X$. The permutations of $X$ form a group under composition, the symmetric group on $X$. For $X = \{1, \dots, n\}$ the group is written $S_n$.

The identity of $S_n$ is the map $x \mapsto x$ and the inverse of $\sigma$ is the inverse map. The group $S_n$ has $n!$ elements, since a permutation chooses the image of $1$ in $n$ ways, the image of $2$ in $n - 1$ ways, and so on.

**Example P6.2.2 (the group $S_3$).** The smallest group in which the order of the factors matters has six elements. Write $e$ for the identity, $a$ for the map $1 \to 2 \to 3 \to 1$, $a^2$ for its square, and $s_{12}$, $s_{13}$, $s_{23}$ for the maps that exchange two letters and fix the third. To multiply, follow each letter through the right factor first. Then $s_{12} s_{13}$ sends $1 \to 3 \to 3$, $3 \to 1 \to 2$ and $2 \to 2 \to 1$, so it is $1 \to 3 \to 2 \to 1$, which is $a^2$. The product $s_{13} s_{12}$ sends $1 \to 2 \to 2$, $2 \to 1 \to 3$ and $3 \to 3 \to 1$, which is $a$. So $s_{12} s_{13} \ne s_{13} s_{12}$, and $S_3$ is not commutative. For $n \ge 3$ the group $S_n$ is never commutative, since $s_{12}$ and $s_{13}$ are in it.

**Example P6.2.3 (the group $S_2$ and the group $S_1$).** The group $S_2$ has two elements, the identity and the exchange of $1$ and $2$, and it is commutative; $S_1$ has one element. The groups grow fast: $S_4$ has $24$ elements and $S_8$ has $40320$.

Tracing letters one at a time is reliable but slow; cycles organise it.

**Definition P6.2.4 (cycle).** Let $a_1, \dots, a_k$ be distinct elements of $\{1, \dots, n\}$ with $k \ge 2$. The cycle $(a_1\ a_2\ \dots\ a_k)$ is the permutation that sends $a_1 \to a_2 \to \dots \to a_k \to a_1$ and fixes every other element. The number $k$ is the length of the cycle. A cycle of length $2$ is a transposition. Two cycles are disjoint when they have no element in common.

**Example P6.2.5 (cycles in $S_6$).** The cycle $(1\ 3\ 5)$ sends $1 \to 3$, $3 \to 5$, $5 \to 1$ and fixes $2$, $4$ and $6$. Since the loop has no starting point, $(1\ 3\ 5)$, $(3\ 5\ 1)$ and $(5\ 1\ 3)$ are the same permutation, and a cycle of length $k$ has $k$ names.

**Example P6.2.6 (a transposition).** The transposition $(2\ 6)$ sends $2 \to 6$ and $6 \to 2$. It is its own inverse. The cycles $(1\ 3\ 5)$ and $(2\ 6)$ are disjoint, and the cycles $(1\ 3\ 5)$ and $(5\ 6)$ are not, because both contain $5$.

Disjoint cycles move different letters, so neither can disturb the other.

**Proposition P6.2.7 (disjoint cycles commute).** If $\gamma$ and $\delta$ are disjoint cycles, then $\gamma\delta = \delta\gamma$.

*Proof.* The idea is to follow one letter and see which factor touches it. Let $x$ be an element. If $x$ is in $\gamma$, then $\gamma(x)$ is in $\gamma$ also, so $\delta$ fixes both $x$ and $\gamma(x)$, and $\gamma\delta(x) = \gamma(x) = \delta\gamma(x)$. The case of $x$ in $\delta$ is the same. If $x$ is in neither cycle, both products fix $x$. $\square$

**Example P6.2.8 (the product of two disjoint cycles).** In $S_6$ the product $(1\ 3\ 5)(2\ 6)$ sends $1 \to 3$, $3 \to 5$, $5 \to 1$, $2 \to 6$, $6 \to 2$ and fixes $4$. The product $(2\ 6)(1\ 3\ 5)$ is the same permutation.

**Example P6.2.9 (cycles that are not disjoint).** The hypothesis cannot be dropped. In $S_3$ the cycles $(1\ 2)$ and $(1\ 3)$ share the letter $1$, and the products $(1\ 2)(1\ 3) = (1\ 3\ 2)$ and $(1\ 3)(1\ 2) = (1\ 2\ 3)$ are different.

Every permutation is a product of disjoint cycles, in only one way.

**Theorem P6.2.10 (the cycle decomposition).** Each permutation $\sigma$ of a finite set, other than the identity, is a product of disjoint cycles. The cycles are unique up to their order, and each cycle is unique up to a rotation of its name.

Lean: Mathlib has the cycles of a permutation as `Equiv.Perm.cycleFactorsFinset` (proved in Mathlib).

*Proof.* The idea is to follow each letter under $\sigma$ until it returns; the loops that appear are the cycles. Write $x \sim y$ when $y = \sigma^j(x)$ for some integer $j$. This is an equivalence relation, since the identity, the inverse and the product of powers are powers. The classes are the orbits of $\langle \sigma \rangle$.

Take a class $C$ and an element $x \in C$. The elements $x, \sigma(x), \sigma^2(x), \dots$ in $C$ cannot all be different, since $C$ is finite. Let $k$ be the least positive number with $\sigma^k(x) = x$. This exists, since $\sigma^i(x) = \sigma^j(x)$ with $i < j$ gives $\sigma^{j-i}(x) = x$. The elements $x, \sigma(x), \dots, \sigma^{k-1}(x)$ are different, since an equality $\sigma^i(x) = \sigma^j(x)$ with $0 \le i < j < k$ would give $\sigma^{j-i}(x) = x$ with $0 < j - i < k$. They form the whole class $C$, since each power $\sigma^j(x)$ equals $\sigma^r(x)$ for the remainder $r$ of $j$ divided by $k$. On $C$ the permutation $\sigma$ acts as the cycle $(x\ \sigma(x)\ \dots\ \sigma^{k-1}(x))$.

Let $\gamma_C$ be this cycle when $k \ge 2$. The classes with $k = 1$ are the fixed points. Each element of a class of size at least $2$ is moved by $\sigma$ in the way $\gamma_C$ moves it, and the elements of the other classes are fixed by $\gamma_C$. So $\sigma$ is the product of the $\gamma_C$ over the classes of size at least $2$, and these cycles are disjoint.

For the uniqueness, let $\sigma = \delta_1 \cdots \delta_r$ be any product of disjoint cycles. An element $x$ in $\delta_i$ is moved only by $\delta_i$, so $\sigma(x) = \delta_i(x)$. So the set of the elements of $\delta_i$ is the class of $x$ under $\sim$, and $\delta_i$ is the cycle that $\sigma$ induces on this class. This is $\gamma_C$ for $C$ the class, and the list of the $\delta_i$ is the list of the $\gamma_C$ in some order. $\square$

The identity is the empty product. This is the cycle form that Section 1.3.3 of TAOCP uses. By hand, start at the smallest letter not yet used, follow it until it returns, and repeat.

**Example P6.2.11 (decomposition by hand).** Let $\sigma \in S_6$ be given in one-line form by $\sigma = [3, 5, 1, 4, 2, 6]$, which means $\sigma(1) = 3$, $\sigma(2) = 5$, and so on. Start at $1$ and follow the images: $1 \to 3 \to 1$, which is the cycle $(1\ 3)$. The first element not used is $2$: $2 \to 5 \to 2$, which is $(2\ 5)$. Then $4$ and $6$ are fixed. So $\sigma = (1\ 3)(2\ 5)$.

**Example P6.2.12 (a longer decomposition).** Let $\sigma = [4, 1, 6, 2, 5, 3]$. Start at $1$: $1 \to 4 \to 2 \to 1$, which is $(1\ 4\ 2)$. Then $3 \to 6 \to 3$ gives $(3\ 6)$, and $5$ is fixed. So $\sigma = (1\ 4\ 2)(3\ 6)$.

What survives a renaming of the letters is the list of cycle lengths, which deserves a name.

**Definition P6.2.13 (cycle type).** The cycle type of a permutation $\sigma \in S_n$ is the list of the lengths of the cycles in the decomposition of $\sigma$, with the fixed points counted as cycles of length $1$, written in decreasing order. The cycle type is a partition of $n$.

**Example P6.2.14 (cycle types).** The permutation $(1\ 3)(2\ 5)$ of $S_6$ has the cycle type $2, 2, 1, 1$. The permutation $(1\ 4\ 2)(3\ 6)$ has the cycle type $3, 2, 1$. The identity of $S_6$ has the cycle type $1, 1, 1, 1, 1, 1$.

**Example P6.2.15 (a product of cycles).** The type of a product cannot be read off from the factors. In $S_6$ put $\sigma = (1\ 3)(2\ 5)$ and $\tau = (1\ 2\ 3\ 4\ 5\ 6)$. For $\sigma\tau$, send each letter through $\tau$ and then through $\sigma$: $1 \to 2 \to 5$, $5 \to 6 \to 6$, $6 \to 1 \to 3$, $3 \to 4 \to 4$, $4 \to 5 \to 2$ and $2 \to 3 \to 1$. So $\sigma\tau = (1\ 5\ 6\ 3\ 4\ 2)$ has the cycle type $6$. For $\tau\sigma$, send each letter through $\sigma$ first: $1 \to 3 \to 4$, $4 \to 4 \to 5$, $5 \to 2 \to 3$, $3 \to 1 \to 2$, $2 \to 5 \to 6$ and $6 \to 6 \to 1$, so $\tau\sigma = (1\ 4\ 5\ 3\ 2\ 6)$. The two products differ.

Powers and orders can be computed cycle by cycle.

**Corollary P6.2.16 (the order of a permutation).** If $\sigma$ has cycles of the lengths $k_1, \dots, k_r$, then the order of $\sigma$ is $\operatorname{lcm}(k_1, \dots, k_r)$.

*Proof.* Disjoint cycles commute, so a power of $\sigma$ can be taken cycle by cycle. A cycle of length $k$ has order $k$: its $j$-th power moves $a_1$ to $a_{1+j}$, with the index read modulo $k$, so the power is the identity if and only if $k \mid j$. The cycles of the decomposition commute, so $\sigma^j$ is the product of the $j$-th powers of the cycles. The cycles are disjoint, so this product is the identity if and only if each factor is. That is, $k_i \mid j$ for all $i$, which means $\operatorname{lcm}(k_1, \dots, k_r) \mid j$. $\square$

**Example P6.2.17 (orders).** The permutation $(1\ 3)(2\ 5)$ has order $2$, and $(1\ 4\ 2)(3\ 6)$ has order $\operatorname{lcm}(3, 2) = 6$. In $S_8$ the permutation $(1\ 2\ 3)(4\ 5\ 6\ 7\ 8)$ has order $15$, and no element of $S_8$ has a larger order.

**Example P6.2.18 (the largest order).** Long cycles are not always best, because the lengths must sum to $n$. The largest order of an element of $S_7$ is $12$, reached by the cycle type $4, 3$, while a $7$-cycle gives only $7$. The largest order of an element of $S_6$ is $6$, reached by $3, 2, 1$ and by $6$.

Conjugation is a renaming of letters.

**Proposition P6.2.19 (conjugation changes the names).** Let $\sigma \in S_n$ and $h \in S_n$. If $\sigma$ has the cycle decomposition with the cycles $(a_1\ \dots\ a_k)$, then $h\sigma h^{-1}$ has the decomposition with the cycles $(h(a_1)\ \dots\ h(a_k))$.

*Proof.* The idea is to rename by $h$, run $\sigma$, and rename back. Take $y = h(x)$. Then $h\sigma h^{-1}(y) = h(\sigma(x))$. So $h\sigma h^{-1}$ sends $h(x)$ to $h(\sigma(x))$ for each $x$, which is the statement. $\square$

**Example P6.2.20 (conjugating a 3-cycle).** Let $\sigma = (1\ 2\ 3)$ and $h = (2\ 4)$ in $S_6$. Then $h\sigma h^{-1} = (h(1)\ h(2)\ h(3)) = (1\ 4\ 3)$.

**Example P6.2.21 (a larger conjugation).** Let $\sigma = (1\ 3)(2\ 5)$ and let $h$ send $1, 2, 3, 4, 5, 6$ to $4, 6, 1, 5, 2, 3$. Then $h\sigma h^{-1} = (h(1)\ h(3))(h(2)\ h(5)) = (4\ 1)(6\ 2)$.

Renaming keeps the lengths of the cycles and nothing else, so the lengths decide when two permutations are conjugate.

**Theorem P6.2.22 (conjugacy and the cycle type).** Two permutations of $S_n$ are conjugate in $S_n$ if and only if they have the same cycle type.

*Proof.* By the proposition, a conjugate of $\sigma$ has the same lengths of cycles as $\sigma$. For the converse the idea is to build the renaming $h$ by laying the cycles of the two permutations side by side. Let $\sigma$ and $\sigma'$ have the same cycle type. Write the cycles of $\sigma$ in a list with the fixed points as cycles of length $1$, with the lengths in decreasing order, and write the cycles of $\sigma'$ in the same way. Put the two lists one under the other, so that the entries in the same place form a bijection $h$ from the letters of the first list to the letters of the second. The lengths agree, so $h$ is defined on all $n$ letters. By the proposition $h\sigma h^{-1}$ has the cycles of $\sigma'$, so $h\sigma h^{-1} = \sigma'$. $\square$

**Example P6.2.23 (two conjugate permutations).** In $S_5$ the permutations $\sigma = (1\ 2\ 3)(4\ 5)$ and $\sigma' = (2\ 5\ 4)(1\ 3)$ have the same cycle type $3, 2$. The list for $\sigma$ is $1, 2, 3, 4, 5$ and the list for $\sigma'$ is $2, 5, 4, 1, 3$, so $h$ sends $1, 2, 3, 4, 5$ to $2, 5, 4, 1, 3$, and $h\sigma h^{-1} = \sigma'$.

**Example P6.2.24 (permutations that are not conjugate).** In $S_4$ the elements $(1\ 2)$ and $(1\ 2)(3\ 4)$ have the cycle types $2, 1, 1$ and $2, 2$, so they are not conjugate. Also the identity is conjugate only to itself.

Since conjugacy classes are cycle types, the size of a class has a closed form, and the proof is a count of lists of letters.

**Theorem P6.2.25 (the number of permutations of a cycle type).** Let $m_k$ be the number of cycles of length $k$ in a cycle type, with fixed points as cycles of length $1$, so that $\sum k m_k = n$. The number of permutations in $S_n$ of this cycle type is
$$\frac{n!}{\prod_{k} k^{m_k}\, m_k!}.$$

*Proof.* The method is to count lines of letters, and then divide by the number of lines that give the same permutation. Write the $n$ letters in a line, in $n!$ ways, and cut the line into pieces of the lengths that the type demands: first the $m_1$ pieces of length $1$, then the $m_2$ pieces of length $2$, and so on. Read each piece as a cycle. This gives each permutation of the type. A permutation is obtained from exactly $\prod_k k^{m_k} m_k!$ lines: each cycle of length $k$ has $k$ names, by a rotation, and the $m_k$ cycles of length $k$ can stand in $m_k!$ orders. These changes give different lines, and they are all the lines that give the same permutation, by the uniqueness in the theorem on the cycle decomposition. $\square$

**Example P6.2.26 (the permutations of $S_4$).** The five cycle types of $S_4$ check the formula.

| Cycle type | Number | Order |
|---|---|---|
| $1, 1, 1, 1$ | $1$ | $1$ |
| $2, 1, 1$ | $6$ | $2$ |
| $2, 2$ | $3$ | $2$ |
| $3, 1$ | $8$ | $3$ |
| $4$ | $6$ | $4$ |

The sum is $1 + 6 + 3 + 8 + 6 = 24$, so every permutation is counted once. For the type $2, 2$ the formula gives $24 / (2^2 \cdot 2!) = 3$.

**Example P6.2.27 (the permutations of $S_6$ of two types).** For the type $2, 2, 2$ the formula gives $720 / (2^3 \cdot 3!) = 15$. For the type $3, 3$ it gives $720 / (3^2 \cdot 2!) = 40$. For the type $6$ it gives $720 / 6 = 120$.

Cycles can be broken down further, into transpositions.

**Proposition P6.2.28 (transpositions generate).** A cycle $(a_1\ a_2\ \dots\ a_k)$ equals the product $(a_1\ a_2)(a_2\ a_3) \cdots (a_{k-1}\ a_k)$ of $k - 1$ transpositions. So each permutation of $S_n$ is a product of transpositions, and $S_n$ is generated by its transpositions.

*Proof.* The idea is to follow each letter through the factors from right to left. Apply the product to $a_j$ with $1 \le j < k$. The factors to the right of $(a_j\ a_{j+1})$ do not move $a_j$, since they are $(a_{j+1}\ a_{j+2}), \dots$ . The factor $(a_j\ a_{j+1})$ sends $a_j$ to $a_{j+1}$. The factors to the left, $(a_{j-1}\ a_j), \dots$, do not move $a_{j+1}$. So $a_j \to a_{j+1}$. The element $a_k$ moves through all the factors: $(a_{k-1}\ a_k)$ sends it to $a_{k-1}$, the next factor sends $a_{k-1}$ to $a_{k-2}$, and so on, down to $a_1$. Elements outside the cycle are fixed. The second statement follows from the theorem on the cycle decomposition. $\square$

**Example P6.2.29 (a 4-cycle).** In $S_4$ the product $(1\ 2)(2\ 3)(3\ 4)$ sends $4 \to 3 \to 2 \to 1$, $1 \to 1 \to 1 \to 2$, $2 \to 2 \to 3 \to 3$ and $3 \to 4 \to 4 \to 4$. It is the cycle $(1\ 2\ 3\ 4)$.

**Example P6.2.30 (a permutation as swaps).** The permutation $(1\ 3)(2\ 5)$ is already a product of two transpositions. The permutation $(1\ 4\ 2)(3\ 6) = (1\ 4)(4\ 2)(3\ 6)$ is a product of three.

The factorisation into transpositions is not unique, and not even its length is fixed. Its parity is fixed, but this is not obvious: for all that the definition shows, a product of $3$ transpositions might equal a product of $4$. Inversions give a direct handle on the parity.

**Definition P6.2.31 (inversion, sign).** Let $\sigma \in S_n$. A pair $i < j$ is an inversion of $\sigma$ when $\sigma(i) > \sigma(j)$. Write $\operatorname{inv}(\sigma)$ for the number of inversions. The sign of $\sigma$ is $\operatorname{sgn}(\sigma) = (-1)^{\operatorname{inv}(\sigma)}$. A permutation is even when its sign is $1$ and odd when its sign is $-1$.

**Example P6.2.32 (counting inversions).** For $\sigma = [3, 5, 1, 4, 2]$ the inversions are the pairs of places $(1, 3)$, $(1, 5)$, $(2, 3)$, $(2, 4)$, $(2, 5)$ and $(4, 5)$, since $3 > 1$, $3 > 2$, $5 > 1$, $5 > 4$, $5 > 2$ and $4 > 2$. So $\operatorname{inv}(\sigma) = 6$, and $\sigma$ is even. The reversal $[5, 4, 3, 2, 1]$ has all $10$ pairs as inversions, so it is even.

**Example P6.2.33 (a transposition).** The transposition $(2\ 4)$ in $S_5$ is $[1, 4, 3, 2, 5]$. Its inversions are $(2, 3)$, $(2, 4)$ and $(3, 4)$. So $\operatorname{inv} = 3$ and the sign is $-1$.

The definition gives the sign but no way to multiply it. The product rule needs a second description of the sign.

**Theorem P6.2.34 (the sign is a homomorphism).** For all $\sigma, \tau \in S_n$, $\operatorname{sgn}(\sigma\tau) = \operatorname{sgn}(\sigma)\operatorname{sgn}(\tau)$. So $\operatorname{sgn}: S_n \to \{1, -1\}$ is a homomorphism onto the group $\{1, -1\}$ under multiplication, when $n \ge 2$.

Lean: `Equiv.Perm.sign` is the sign as a homomorphism to the units $\mathbb{Z}^{\times}$; `Equiv.Perm.sign_mul` states the product rule and `Equiv.Perm.sign_surjective` states that it is onto when the set has two elements or more (proved in Mathlib).

*Proof.* Counting the inversions of $\sigma\tau$ directly is messy, so the idea is to write the sign as a product over pairs that is visibly multiplicative. For $\sigma \in S_n$ put
$$\Delta(\sigma) = \prod_{1 \le i < j \le n} \frac{\sigma(j) - \sigma(i)}{j - i}.$$
Each unordered pair $\{u, v\}$ of letters occurs once in the numerator as $\pm(v - u)$, since $\sigma$ is a bijection. The sign is $-1$ exactly for the pairs that are inversions. So $\Delta(\sigma) = (-1)^{\operatorname{inv}(\sigma)} \cdot \prod_{u < v}(v - u) / \prod_{i < j} (j - i) = \operatorname{sgn}(\sigma)$.

Now let $\tau$ be another permutation, and write
$$\Delta(\sigma\tau) = \prod_{i<j} \frac{\sigma(\tau(j)) - \sigma(\tau(i))}{\tau(j) - \tau(i)} \cdot \prod_{i<j} \frac{\tau(j) - \tau(i)}{j - i}.$$
The second product is $\Delta(\tau)$. The ratio $(\sigma(b) - \sigma(a))/(b - a)$ does not change when $a$ and $b$ change places. The map $\{i, j\} \mapsto \{\tau(i), \tau(j)\}$ is a bijection of the pairs, so the first product is the product of this ratio over all pairs $\{a, b\}$, which is $\Delta(\sigma)$. So $\Delta(\sigma\tau) = \Delta(\sigma)\Delta(\tau)$. The transposition $(1\ 2)$ has the sign $-1$, so the map is onto. $\square$

**Example P6.2.35 (the sign of a product).** In $S_3$ the transpositions $s_{12}$ and $s_{13}$ have the sign $-1$, and the product $s_{12} s_{13} = (1\ 3\ 2)$ has the sign $1$: the one-line form of $(1\ 3\ 2)$ is $[3, 1, 2]$, with the two inversions $(1, 2)$ and $(1, 3)$.

**Example P6.2.36 (a check with the formula).** In $S_4$ the permutation $(1\ 2\ 3\ 4)$ is $[2, 3, 4, 1]$, with the three inversions $(1, 4)$, $(2, 4)$ and $(3, 4)$, so its sign is $-1$. By the proposition on transpositions it is a product of three transpositions, and $(-1)^3 = -1$.

The sign can also be read from the cycle lengths, which is the quickest way to compute it.

**Corollary P6.2.37 (the sign from the cycles).** A transposition has the sign $-1$. A cycle of length $k$ has the sign $(-1)^{k-1}$. A permutation with $c$ cycles, counting the fixed points, has the sign $(-1)^{n - c}$.

*Proof.* Every transposition is a renaming of $(1\ 2)$, and the sign cannot see a renaming. A transposition $(i\ j)$ with $i < j$ is conjugate to $(1\ 2)$ by the proposition on conjugation, and the sign is a homomorphism to a commutative group, so it is constant on the conjugates. It is $-1$ for $(1\ 2)$, which has one inversion. A cycle of length $k$ is a product of $k - 1$ transpositions, so its sign is $(-1)^{k-1}$. A permutation with the cycle lengths $k_1, \dots, k_c$, with $\sum k_i = n$, has the sign $\prod (-1)^{k_i - 1} = (-1)^{n - c}$. $\square$

**Example P6.2.38 (signs by cycle type).** In $S_4$ the types $1^4$, $2\,2$ and $3\,1$ have $4$, $2$ and $2$ cycles, so they are even, and there are $1 + 3 + 8 = 12$ even permutations. The types $2\,1\,1$ and $4$ have $3$ and $1$ cycles, so they are odd, and there are $6 + 6 = 12$ odd permutations.

**Example P6.2.39 (the sign of a long permutation).** The same permutation can be tested three ways. Take $[4, 1, 6, 2, 5, 3]$ in $S_6$. By cycles it is $(1\ 4\ 2)(3\ 6)$ with the cycle lengths $3$, $2$ and $1$, so $c = 3$ and the sign is $(-1)^{6 - 3} = -1$. By transpositions it is $(1\ 4)(4\ 2)(3\ 6)$, a product of three, so the sign is $(-1)^3 = -1$. By inversions the one-line form has $(1, 2)$, $(1, 4)$, $(1, 6)$, $(3, 4)$, $(3, 5)$, $(3, 6)$ and $(5, 6)$, which makes seven, an odd number. The cycle count is the quicker, since the inversion count checks all $15$ pairs.

The even permutations form a subgroup worth a name.

**Definition P6.2.40 (alternating group).** The alternating group $A_n$ is the kernel of the sign: the set of the even permutations of $S_n$.

**Example P6.2.41 (small alternating groups).** The group $A_3$ is $\{e, (1\ 2\ 3), (1\ 3\ 2)\}$. The group $A_4$ has twelve elements: the identity, the three products $(1\ 2)(3\ 4)$, $(1\ 3)(2\ 4)$, $(1\ 4)(2\ 3)$, and the eight $3$-cycles.

**Example P6.2.42 ($A_5$).** The group $A_5$ has $60$ elements. They are the identity, $20$ cycles of length $3$, $15$ products of two transpositions and $24$ cycles of length $5$, and $1 + 20 + 15 + 24 = 60$.

**Theorem P6.2.43 (the order of $A_n$).** For $n \ge 2$ the group $A_n$ is a subgroup of $S_n$ with $n!/2$ elements.

Lean: Mathlib `two_mul_card_alternatingGroup` states that $2 |A_n| = |S_n|$ (proved in Mathlib); the group itself is `alternatingGroup`.

*Proof.* The kernel of a homomorphism is a subgroup. The sign is onto $\{1, -1\}$, so $A_n$ has the two cosets $A_n$ and $(1\ 2) A_n$, the even and the odd permutations. By the theorem of Lagrange they have the same size, $n!/2$. $\square$

**Example P6.2.44 ($|A_n|$ for small $n$).** The orders of $A_2, A_3, A_4, A_5, A_6$ are $1, 3, 12, 60, 360$.

**Example P6.2.45 (a coset of $A_4$).** The odd permutations of $S_4$ are the coset $(1\ 2) A_4$. They are the six transpositions and the six $4$-cycles.

### Examples

**Example P6.2.46 (a count of the elements of order 2).** Let $t(n)$ be the number of elements $x$ of $S_n$ with $x^2 = e$, the identity and the involutions. A permutation of this kind has only cycles of the lengths $1$ and $2$. So $t(n)$ counts the ways to choose a set of disjoint pairs among $n$ letters. The letter $n$ is fixed, which gives $t(n - 1)$ ways, or it is in a pair with one of the $n - 1$ other letters, which gives $(n - 1) t(n - 2)$ ways. So $t(n) = t(n - 1) + (n - 1) t(n - 2)$. With $t(1) = 1$ and $t(2) = 2$ the values for $n = 3, 4, 5, 6$ are $4, 10, 26, 76$.

**Example P6.2.47 (the cycle type of a product).** Two cycles that share a letter can multiply to something longer. In $S_5$ the product $(1\ 2\ 3)(3\ 4\ 5)$ sends $3 \to 4 \to 4$, $4 \to 5 \to 5$, $5 \to 3 \to 1$, $1 \to 1 \to 2$ and $2 \to 2 \to 3$. So it is $(1\ 2\ 3\ 4\ 5)$ of the type $5$, and two $3$-cycles can have a $5$-cycle as product.

**Example P6.2.48 (the number of cycles and the number of swaps).** The permutation $[2, 3, 4, 1, 6, 5]$ of $S_6$ has the cycles $(1\ 2\ 3\ 4)$ and $(5\ 6)$, so $c = 2$ and it needs $6 - 2 = 4$ transpositions: three for the $4$-cycle and one for the other cycle. Exercise 9 proves that no shorter product exists.

### Exercises

Exercises 1, 2, 3, 5 and 11 drill the cycle form: decomposing, multiplying, orders and counting by type. Exercises 4, 8 and 12 test the conjugacy theorem. Exercises 6 and 9 concern sorting by exchanges, by adjacent ones with $\operatorname{inv}$ and by arbitrary ones with the number of cycles. Exercises 7 and 10 ask for small generating sets of $S_n$ and $A_n$.

1. [M15] Write the permutation $[4, 1, 6, 2, 5, 3, 7]$ of $S_7$ as a product of disjoint cycles. Give its cycle type, its order and its sign.
2. [M15] Let $\sigma = (1\ 3\ 5)(2\ 4)$ and $\tau = (1\ 2\ 3\ 4\ 5)$ in $S_5$. Compute $\sigma\tau$ and $\tau\sigma$ as products of disjoint cycles.
3. [M20] Find the largest order of an element of $S_9$, and a permutation that has this order.
4. [M20] Prove that $\sigma^{-1}$ has the same cycle type as $\sigma$, and that $\sigma$ and $\sigma^{-1}$ are conjugate in $S_n$.
5. [M20] Compute the number of permutations in $S_7$ of each of the cycle types $3, 3, 1$ and $2, 2, 2, 1$, and the number of $5$-cycles in $S_7$.
6. [M20] Prove that exchanging two adjacent entries of the one-line form changes $\operatorname{inv}$ by exactly $1$. Use this to show that a permutation can be sorted by $\operatorname{inv}(\sigma)$ exchanges of adjacent entries, and compute $\operatorname{inv}$ and the sign for $[3, 5, 1, 4, 2, 6]$ and for $[2, 1, 4, 3, 6, 5]$.
7. [M22] Prove that the elements $(1\ 2)$ and $(1\ 2\ \dots\ n)$ generate $S_n$.
8. [M22] Prove that for $n \ge 3$ the only permutation that commutes with every permutation of $S_n$ is the identity.
9. [M22] A permutation has $c$ cycles, with the fixed points counted. Prove that at least $n - c$ transpositions are needed to write it as a product of transpositions, and that $n - c$ are enough.
10. [M25] Prove that for $n \ge 3$ the group $A_n$ is generated by the $3$-cycles.
11. [M22] Find the number of elements $x$ of $S_6$ with $x^3 = e$, and the number with $x^4 = e$.
12. [M25] Let $\sigma \in S_n$ and let $h \in S_n$ be a permutation that commutes with $\sigma$. Prove that $h$ permutes the cycles of $\sigma$ of the same length among themselves. Use this to find the number of permutations that commute with a $5$-cycle in $S_5$, and with $(1\ 2)(3\ 4)$ in $S_4$.

### Lean

Mathlib treats $S_n$ as the permutations of a type with $n$ elements. It proves that the sign is a homomorphism onto $\{1, -1\}$, that a swap has the sign $-1$, that the even permutations form a subgroup with $n!/2$ elements, and that the swaps generate the group, and it has the cycle decomposition and the cycle type. For the counting formula and the conjugacy theorem the proofs above are the reference.

### Notes and history

The cycle notation is due to Cauchy, who used permutations in 1815 and the notation of the cycle in 1844. The sign of a permutation, in the form of the product $\Delta$ above, goes back to the work of Cauchy and of Jacobi on determinants. TAOCP Section 1.3.3 gives an algorithm that multiplies permutations in the cycle form and shows that the number of cycles is a measure of the disorder, Section 5.1.1 studies the inversions, and Section 5.1.2 defines the canonical cycle form. `Sho09` treats $S_n$ as one example of a group and does not use the sign. The count of the permutations of a given cycle type is the first step to the theory of cycle indices, which P3 develops with generating functions.
