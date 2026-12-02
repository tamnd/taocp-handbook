---
title: The cycle index and the theorem of Pólya
sources: [FlSe09, Knu97]
reads_with: [FlSe09:A.5]
requires: [P3.2, P3.4, P6.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The cycle index and the theorem of Pólya

### Statement

The count of Section 10.1 depends on a symmetry only through the number of its cycles, and the weighted count will turn out to depend on its whole cycle type. So the group can be replaced by a polynomial that records the cycle types of its elements, and every question about colourings becomes a substitution into that polynomial. That polynomial is the cycle index.

**Definition P3.10.17 (cycle index).** Let a finite group $G$ act on a set $D$ with $n$ elements. The cycle index of the action is the polynomial in $x_1, \ldots, x_n$
$$Z(G) = Z(G; x_1, \ldots, x_n) = \frac{1}{|G|} \sum_{g \in G} x_1^{c_1(g)}\, x_2^{c_2(g)} \cdots x_n^{c_n(g)},$$
where $c_k(g)$ is the number of cycles of length $k$ of $g$ on $D$.

Lean: no statement in the project (not yet stated).

**Example P3.10.18.** The cyclic group $\mathbb Z/4$ acts on the corners of a square by rotation, with the cycle types $x_1^4$, $x_4$, $x_2^2$, $x_4$ for $r = 0, 1, 2, 3$. So $Z(\mathbb Z/4) = \frac14(x_1^4 + x_2^2 + 2x_4)$.

**Example P3.10.19.** The group $S_3$ on three points has the identity ($x_1^3$), three transpositions ($x_1x_2$) and two $3$-cycles ($x_3$), so $Z(S_3) = \frac16(x_1^3 + 3x_1x_2 + 2x_3)$.

The cycle index has two properties that make it more than notation. At $x_1 = \cdots = x_n = 1$ it equals $1$, because the average of $1$ is $1$. At $x_k = k_0$ for every $k$ it is the number of orbits of colourings with $k_0$ colours, by the theorem of Section 10.1. The theorem that follows says what happens when the variable $x_k$ is replaced by a sum of $k$-th powers, which is how colours with weights enter.

**Theorem P3.10.20 (Pólya).** Let $G$ act on a finite set $D$ with $n$ elements, let $R$ be a finite set of colours, and give each colour $r$ a variable $y_r$. The weight of a colouring $f \in R^D$ is the monomial $\prod_{d \in D} y_{f(d)}$. Then the sum of the weights of the orbits of $G$ on $R^D$, one weight for each orbit, is
$$Z\bigl(G;\ p_1, p_2, \ldots, p_n\bigr), \qquad p_k = \sum_{r \in R} y_r^{\,k}.$$

Lean: no statement in the project (not yet stated).

The weight of a colouring records how many positions have each colour, and it is the same for all colourings in an orbit, because a symmetry moves colours between positions without changing how many of each there are. So the coefficient of $\prod y_r^{m_r}$ in the left side is the number of orbits in which the colour $r$ is used $m_r$ times, for each $r$. The power sum $p_k$ is the sum, over the colours, of what one cycle of length $k$ contributes when it is painted in a single colour.

Three specialisations are used again and again. Put $y_r = 1$ for all $r$: the sum counts orbits and $p_k = |R|$. Give the colours integer weights $a(r) \ge 0$, put $y_r = z^{a(r)}$, and let $f(z) = \sum_r z^{a(r)}$: the coefficient of $z^m$ in $Z(G; f(z), f(z^2), \ldots, f(z^n))$ is the number of orbits of total weight $m$. With two colours of weights $0$ and $1$, called white and black, $f(z) = 1 + z$ and the coefficient of $z^m$ counts the orbits with $m$ black positions.

**Example P3.10.21.** For $\mathbb Z/4$ on the corners of a square, $Z(\mathbb Z/4; 1 + z, 1 + z^2, 1 + z^3, 1 + z^4) = \frac14\bigl((1+z)^4 + (1 + z^2)^2 + 2(1 + z^4)\bigr) = 1 + z + 2z^2 + z^3 + z^4$, which says that there is one necklace of four beads with no black bead, one with one, two with two, one with three, one with four. This is the table of Section 10.1, obtained in one substitution.

**Example P3.10.22.** For $S_3$ and three colours $a, b, c$ the theorem gives $h = \frac16(p_1^3 + 3p_1p_2 + 2p_3)$ with $p_k = a^k + b^k + c^k$. The coefficient of $a^2 b$ is $\frac16(3 + 3 \cdot 1 + 0) = 1$: there is one multiset with two $a$'s and one $b$. The coefficient of $abc$ is $\frac16(6 + 0 + 0) = 1$, and the whole polynomial is the sum of all ten monomials of degree $3$ in $a, b, c$.

The two groups that give the classical necklaces are the cyclic and the dihedral groups. The cycle structure of a rotation depends on a greatest common divisor, and the number of rotations with a given one is a value of Euler's function $\varphi$.

**Theorem P3.10.23 (necklaces and bracelets).** Let $C_n$ be the group of the $n$ rotations $d \mapsto d + j$ of the positions $\mathbb Z/n$, and $D_n$ the group of the $2n$ maps $d \mapsto \pm d + j$. Then
$$Z(C_n) = \frac1n \sum_{e \mid n} \varphi(e)\, x_e^{n/e}.$$
For odd $n$,
$$Z(D_n) = \frac12 Z(C_n) + \frac12\, x_1 x_2^{(n-1)/2},$$
and for even $n$,
$$Z(D_n) = \frac12 Z(C_n) + \frac14\bigl(x_2^{n/2} + x_1^2\, x_2^{(n-2)/2}\bigr).$$
So the number of necklaces of $n$ beads in $k$ colours is $N_k(n) = \frac1n\sum_{e \mid n}\varphi(e)k^{n/e}$, and the number of bracelets, in which a necklace and its mirror image count once, is $B_k(n) = \frac12 N_k(n) + \frac12 k^{(n+1)/2}$ for odd $n$, and $\frac12 N_k(n) + \frac14 (k+1)k^{n/2}$ for even $n$.

Lean: no statement in the project (not yet stated). Mathlib has `Nat.sum_totient`, the identity $\sum_{e \mid n} \varphi(e) = n$, which says that $Z(C_n) = 1$ when every variable is $1$.

**Example P3.10.24.** For $n = 6$ the formula gives $Z(C_6) = \frac16(x_1^6 + x_2^3 + 2x_3^2 + 2x_6)$, since $\varphi(1), \varphi(2), \varphi(3), \varphi(6) = 1, 1, 2, 2$. With two colours there are $(64 + 8 + 8 + 4)/6 = 14$ necklaces, with three colours $(729 + 27 + 18 + 6)/6 = 130$ and, from the dihedral correction $\frac12 \cdot 130 + \frac14 \cdot 4 \cdot 27 = 92$, $92$ bracelets.

**Example P3.10.25.** For $n = 7$ and $k = 3$ the necklaces number $(3^7 + 6 \cdot 3)/7 = 2205/7 = 315$, and the bracelets $\frac12 \cdot 315 + \frac12 \cdot 3^4 = 157.5 + 40.5 = 198$. For a prime $n = p$ in general, $N_k(p) = (k^p + (p-1)k)/p$, which is the form of Fermat's little theorem that says $p \mid k^p - k$.

Section 10.1 left a gap: the identity $\frac1{n!}\sum_{\sigma} k^{c(\sigma)} = \binom{n+k-1}{n}$, that the orbits of $S_n$ are the multisets, was only checked for small $n$. To use $S_n$ for trees, the whole cycle index of $S_n$ is needed, and for that one must know how many permutations have a given cycle type. Theorem P3.6.10 answers this by the symbolic method; the next theorem gives the answer again with a direct count, which shows where each factor comes from.

**Theorem P3.10.26 (permutations of a given cycle type).** Let $c = (c_1, \ldots, c_n)$ with $\sum_k k\,c_k = n$. The number of permutations of $\{1, \ldots, n\}$ that have exactly $c_k$ cycles of length $k$ for each $k$ is
$$\frac{n!}{\prod_{k=1}^n k^{c_k}\, c_k!}.$$

Lean: `Equiv.Perm.card_of_cycleType` and `Equiv.Perm.card_of_cycleType_mul_eq` count the permutations of a given cycle type, in terms of the list of the cycles of length at least $2$ (proved in Mathlib).

**Example P3.10.27.** For $n = 4$ the types $1^4$, $2\,1^2$, $2^2$, $3\,1$, $4$ have $24/24 = 1$, $24/(2 \cdot 2) = 6$, $24/(4 \cdot 2) = 3$, $24/3 = 8$ and $24/4 = 6$ permutations, and $1 + 6 + 3 + 8 + 6 = 24$.

**Example P3.10.28.** For $n = 6$ the type $3^2$ has $720/(9 \cdot 2) = 40$ permutations: two disjoint $3$-cycles can be chosen in $\binom63/2 = 10$ ways, and each $3$-cycle on a given set has $2$ orientations, $10 \cdot 4 = 40$.

Summing the theorem over all types gives the cycle index of the symmetric group in closed form, and then a generating function in the extra variable $u$ that collects all $n$ at once. This is the form in which $S_n$ is used for trees, and it is Theorem P3.6.8 with $u_j = x_j$ and $z = u$, because $Z(S_n) = F_n/n!$.

**Theorem P3.10.29 (the cycle index of the symmetric groups).** The cycle index of $S_n$ acting on $n$ points is
$$Z(S_n) = \sum_{\substack{c_1, \ldots, c_n \ge 0 \\ c_1 + 2c_2 + \cdots + nc_n = n}}\ \prod_{k=1}^{n} \frac{1}{c_k!}\Bigl(\frac{x_k}{k}\Bigr)^{c_k},$$
and
$$\sum_{n \ge 0} Z(S_n)\, u^n = \exp\Bigl(\sum_{k \ge 1} \frac{x_k u^k}{k}\Bigr),$$
with $Z(S_0) = 1$. For the power sums $p_k = \sum_r y_r^k$ of colours $r \in R$ this gives
$$\sum_{n \ge 0} Z(S_n; p_1, \ldots, p_n)\, u^n = \prod_{r \in R} \frac{1}{1 - y_r u},$$
and for $k$ colours, $Z(S_n; k, \ldots, k) = \binom{n+k-1}{n}$.

Lean: no statement in the project (not yet stated).

The last two lines are the content of the theorem for counting. An orbit of $S_n$ on colourings is a multiset of $n$ colours, so the sum of its weights is the sum of all monomials of degree $n$ in the $y_r$, which is the coefficient of $u^n$ in $\prod_r (1 - y_r u)^{-1}$. The theorem of Pólya and the product of geometric series count the same multisets in two ways, and the cycle index theorem explains why the answers agree.

**Example P3.10.30.** The series $\exp(x_1u + x_2u^2/2 + x_3u^3/3 + x_4u^4/4 + \cdots)$ has at $u^4$ the terms $\frac{x_1^4}{24} + \frac{x_1^2x_2}{4} + \frac{x_2^2}{8} + \frac{x_1x_3}{3} + \frac{x_4}{4}$, which is $Z(S_4)$: the coefficients are $1/24$, $6/24$, $3/24$, $8/24$ and $6/24$, as the counts of the classes of $S_4$ require.

**Example P3.10.31.** For $k = 2$, $\prod_r (1 - y_r u)^{-1} = \frac{1}{(1-u)^2}$ at $y_r = 1$, whose coefficient of $u^n$ is $n + 1$. So $Z(S_n; 2, \ldots, 2) = n+1$; for $n = 3$, $\frac16(8 + 3 \cdot 4 + 2 \cdot 2) = 4$, the multisets $aaa, aab, abb, bbb$.

For the graphs on $n$ vertices, one more use of the cycle index is needed: the group is $S_n$, but it acts on the $\binom n2$ pairs of vertices, the colours are "edge" and "no edge", and the cycle type of a permutation of the vertices on the pairs must be found.

**Theorem P3.10.32 (cycles on pairs).** Let $\sigma \in S_n$ have $c_k$ cycles of length $k$, and let it act on the $2$-element subsets of $\{1, \ldots, n\}$ by $\sigma \cdot \{a, b\} = \{\sigma a, \sigma b\}$. The cycles on pairs are of the following kinds.

1. Within one cycle of $\sigma$ of length $k$: for odd $k$, $(k-1)/2$ cycles of length $k$; for even $k$, $(k-2)/2$ cycles of length $k$ and one cycle of length $k/2$.
2. For two different cycles of $\sigma$, of lengths $j$ and $k$: $\gcd(j, k)$ cycles of length $\operatorname{lcm}(j, k)$.

Every pair is in exactly one cycle, so these kinds describe the whole cycle type of $\sigma$ on the pairs. The number of graphs on $n$ unlabelled vertices is
$$g_n = \sum_{c} \frac{2^{\,m(c)}}{\prod_k k^{c_k}\,c_k!}, \qquad m(c) = \sum_k \Bigl\lfloor \frac k2 \Bigr\rfloor c_k + \sum_k k\binom{c_k}{2} + \sum_{j<k} \gcd(j,k)\, c_j c_k,$$
where the sum is over all $c$ with $\sum_k k\, c_k = n$.

Lean: no statement in the project (not yet stated).

**Example P3.10.33.** For $n = 4$ the five cycle types of $S_4$ act on the six pairs as follows: the identity as $x_1^6$; a transposition $(1\ 2)$ fixes $\{1,2\}$ and $\{3,4\}$ and swaps $\{1,3\}$ with $\{2,3\}$ and $\{1,4\}$ with $\{2,4\}$, so $x_1^2x_2^2$; a product of two transpositions also gives $x_1^2x_2^2$; a $3$-cycle gives $x_3^2$; a $4$-cycle gives $x_2x_4$. The class sizes are $1, 6, 3, 8, 6$, so $Z = \frac1{24}(x_1^6 + 9x_1^2x_2^2 + 8x_3^2 + 6x_2x_4)$. With two colours, $g_4 = (64 + 9 \cdot 16 + 8 \cdot 4 + 6 \cdot 4)/24 = 264/24 = 11$.

**Example P3.10.34.** The substitution $x_k = 1 + z^k$ counts the graphs by their number of edges. For $n = 4$, $\frac1{24}\bigl((1+z)^6 + 9(1+z)^2(1+z^2)^2 + 8(1 + z^3)^2 + 6(1+z^2)(1+z^4)\bigr) = 1 + z + 2z^2 + 3z^3 + 2z^4 + z^5 + z^6$. The coefficient of $z^3$ is $(20 + 9 \cdot 4 + 8 \cdot 2 + 0)/24 = 3$: the graphs with three edges on four vertices are the triangle with an isolated vertex, the star with three leaves, and the path with four vertices.

### Proof

The proof of the theorem of Pólya has one idea: the weighted form of Burnside's lemma in Section 10.1 turns the sum over orbits into a sum over fixed colourings, and a fixed colouring is chosen cycle by cycle, independently, so the sum factorises.

*Proof of the theorem of Pólya.* Let $G$ act on $X = R^D$ as in Section 10.1, and let $A = \mathbb Q[y_r : r \in R]$. The weight $w(f) = \prod_{d} y_{f(d)}$ is constant on orbits: the colouring $g \cdot f$ takes the value $f(g^{-1} \cdot d)$ at $d$, and as $d$ runs over $D$ so does $g^{-1} \cdot d$, so the product is the same. By the weighted theorem the sum over the orbits is $\frac{1}{|G|}\sum_{g} \sum_{f \in X^g} w(f)$. By the lemma on fixed colourings, $f \in X^g$ if and only if $f$ is constant on every cycle of $g$, so such an $f$ is a choice of a colour $r_C$ for each cycle $C$, and its weight is $\prod_C y_{r_C}^{|C|}$. The sum over all these choices is a product, because each factor depends on its own cycle only:
$$\sum_{f \in X^g} w(f) = \prod_{C} \Bigl(\sum_{r \in R} y_r^{|C|}\Bigr) = \prod_{C} p_{|C|} = \prod_{k} p_k^{\,c_k(g)}.$$
Averaging over $g$ gives $Z(G; p_1, \ldots, p_n)$. $\square$

For the cyclic and dihedral groups, the work is to find the cycles of a rotation and of a reflection.

*Proof of the theorem on necklaces and bracelets.* The rotation $d \mapsto d + j$ of $\mathbb Z/n$ has the cycle of $0$ equal to $\{0, j, 2j, \ldots\}$, the subgroup generated by $j$, which consists of the multiples of $e_0 = \gcd(j, n)$ and has $n/e_0$ elements. Every other cycle is a translate of this subgroup, so it has the same length, and there are $e_0$ cycles of length $n/e_0$. So the rotation contributes $x_{n/e_0}^{e_0}$, with $e_0 = \gcd(j, n)$. The residues $j$ with $\gcd(j, n) = e_0$ are the $j = e_0 m$ with $0 \le m < n/e_0$ and $\gcd(m, n/e_0) = 1$, and there are $\varphi(n/e_0)$ of them. Put $e = n/e_0$ and group the terms by $e$: $Z(C_n) = \frac1n\sum_{e \mid n}\varphi(e)x_e^{n/e}$.

The reflection $s_j: d \mapsto -d + j$ is its own inverse, so its cycles have length $1$ or $2$. Its fixed positions are the solutions of $2d \equiv j \pmod n$. For odd $n$, $2$ is invertible, so there is one solution for each $j$, and the other $n - 1$ positions form $(n-1)/2$ pairs: $x_1x_2^{(n-1)/2}$ for each of the $n$ reflections. For even $n$, the equation has two solutions when $j$ is even and none when $j$ is odd; so the $n/2$ reflections with even $j$ give $x_1^2x_2^{(n-2)/2}$ and the $n/2$ with odd $j$ give $x_2^{n/2}$. The $2n$ elements of $D_n$ are the $n$ rotations and these $n$ reflections, so the averages are as stated. The counts $N_k(n)$ and $B_k(n)$ are $Z(C_n)$ and $Z(D_n)$ at $x_k = k$: for odd $n$ the reflection term is $\frac12 k^{(n+1)/2}$, and for even $n$ it is $\frac14(k^{n/2} + k^{n/2+1}) = \frac14(k+1)k^{n/2}$. $\square$

The theorem on the cycle types uses a counting of words, which is the shortest route to the number of permutations of a given type.

*Proof of the theorem on permutations of a given cycle type.* The idea is to build every permutation of type $c$ from an ordering of $1, \ldots, n$, and to show that each permutation is built the same number of times. Take any ordering $w_1 w_2 \cdots w_n$ of the numbers $1, \ldots, n$ and cut it from the left into $c_1$ blocks of length $1$, then $c_2$ blocks of length $2$, and so on up to $c_n$ blocks of length $n$; this is possible because $\sum_k k\,c_k = n$. Read each block $(w_i\ w_{i+1}\ \cdots\ w_{i+k-1})$ as a cycle, which sends each entry to the next and the last to the first. The product of the cycles is a permutation of type $c$, and every permutation of type $c$ is obtained, since its cycles can be written down block by block in this way. Now count the orderings that give a fixed $\sigma$ of type $c$. Each cycle of length $k$ can be written from any of its $k$ elements, so each of the $c_k$ cycles of length $k$ has $k$ writings, and the $c_k$ cycles of length $k$ can fill the $c_k$ blocks of length $k$ in $c_k!$ orders. All these choices give different orderings and give all the orderings that produce $\sigma$, so the number is $\prod_k k^{c_k}c_k!$, whatever $\sigma$ is. The $n!$ orderings are therefore divided into equal groups, one for each permutation of type $c$, and the number of permutations is $n!/\prod_k k^{c_k}c_k!$. $\square$

*Proof of the theorem on the symmetric groups.* The first formula is the definition of $Z(S_n)$ with the number of permutations of each type from the last theorem: the permutations of type $c$ contribute $\frac{1}{n!}\cdot\frac{n!}{\prod k^{c_k}c_k!}\prod x_k^{c_k}$. For the generating function, use the rules of the exponential in Theorem P3.2.28 for series in $u$ with coefficients in the polynomials of the $x_k$: $\exp(H_1 + H_2) = \exp H_1\,\exp H_2$, and $\exp$ is the series $\sum_m H^m/m!$. Each term $x_ku^k/k$ has no constant term, so the product over $k$ of $\exp(x_k u^k/k) = \sum_{c_k \ge 0} \frac{1}{c_k!}(x_ku^k/k)^{c_k}$ may be multiplied out: the coefficient of $u^n$ involves only the factors with $k \le n$, which are finitely many. Multiplying out, the coefficient of $u^n$ is the sum over all $c_1, c_2, \ldots$ with $\sum_k kc_k = n$ of $\prod_k \frac{1}{c_k!}(x_k/k)^{c_k}$, which is $Z(S_n)$ by the first formula.

For the power sums, $\sum_{k \ge 1} p_ku^k/k = \sum_r \sum_{k \ge 1} (y_ru)^k/k = \sum_r \ln\frac{1}{1 - y_ru}$, by the series of $\ln\frac1{1-z}$ in Definition P3.2.11 with $z$ replaced by $y_ru$. By the exponential rules, $\exp\bigl(\sum_r \ln\frac{1}{1-y_ru}\bigr) = \prod_r \exp\bigl(\ln\frac{1}{1-y_ru}\bigr) = \prod_r \frac{1}{1 - y_ru}$, using $\exp\ln G = G$ from the same theorem. For $y_r = 1$ the product is $(1-u)^{-k}$, and the coefficient of $u^n$ in $(1-u)^{-k}$ is $\binom{n+k-1}{n}$. $\square$

The proof about pairs checks the cycles inside one cycle of $\sigma$ and between two of them, and nothing else, because a pair of vertices lies either in one cycle or in two.

*Proof of the theorem on pairs.* Take a cycle of length $k$ and identify its elements with $\mathbb Z/k$, with $\sigma$ acting as $a \mapsto a + 1$. The pair $\{a, b\}$ has the difference class $\{\delta, -\delta\}$ with $\delta = b - a \ne 0$, and $\sigma$ does not change the class, so the pairs with a given class form unions of cycles. If $2\delta \not\equiv 0$, the pairs with the class $\{\pm\delta\}$ are the $k$ pairs $\{a, a + \delta\}$, and $\sigma$ carries $\{a, a+\delta\}$ to $\{a+1, a+1+\delta\}$, and these $k$ pairs are distinct, because $\{a, a+\delta\} = \{a', a'+\delta\}$ with $a' \ne a$ would force $a' = a + \delta$ and $2\delta \equiv 0$. So they form one cycle of length $k$. The classes with $2\delta \not\equiv 0$ number $(k-1)/2$ for odd $k$, since the $k - 1$ nonzero residues pair up as $\delta, -\delta$, and $(k-2)/2$ for even $k$, since the residue $k/2$ is its own negative. For even $k$ the class $\{k/2\}$ has the $k/2$ pairs $\{a, a + k/2\}$, and $\sigma^{k/2}$ maps each to itself, and $\sigma^m$ fixes $\{a, a+k/2\}$ if and only if $(k/2) \mid m$, so they form one cycle of length $k/2$. This proves part 1. For part 2, let the two cycles be $\mathbb Z/j$ and $\mathbb Z/k$ with $\sigma$ adding $1$ to each. The pairs, one element from each, correspond to the $jk$ pairs $(a, b)$, and $\sigma^m$ fixes $(a, b)$ if and only if $j \mid m$ and $k \mid m$, that is, if $\operatorname{lcm}(j, k) \mid m$. So every cycle has length $\operatorname{lcm}(j,k)$, and the number of cycles is $jk/\operatorname{lcm}(j,k) = \gcd(j, k)$. Counting the cycles of $\sigma$ on pairs: $\lfloor k/2 \rfloor$ inside each cycle of length $k$, since $(k-1)/2$ for odd $k$ and $(k-2)/2 + 1$ for even $k$; $\gcd(j,k)$ for each pair of cycles of lengths $j < k$, and $\gcd(k,k) = k$ for each of the $\binom{c_k}{2}$ pairs of cycles of length $k$. The sum is $m(c)$. The formula for $g_n$ is the theorem on colourings of Section 10.1 for $R = \{\text{edge}, \text{no edge}\}$, with the number of permutations of type $c$ from the theorem above. $\square$

### Examples

Some counts need the cycle index in the full form, with several kinds of cycle at once.

**Example P3.10.35 (the faces, the corners and the edges of a cube).** The $24$ rotations of a cube act on the six faces, the eight corners and the twelve edges, and the cycle index of each action is found by sorting the rotations into the five kinds of Example P6.2.78: the identity, $6$ quarter turns about axes through opposite faces, $3$ half turns about the same axes, $8$ third turns about axes through opposite corners, $6$ half turns about axes through the midpoints of opposite edges. A quarter turn about a face axis fixes two faces and cycles the four side faces: $x_1^2x_4$ on faces; on corners it makes two $4$-cycles, $x_4^2$; on edges, three $4$-cycles $x_4^3$. A third turn has two $3$-cycles on the faces $x_3^2$, two fixed corners and two $3$-cycles of the others $x_1^2x_3^2$, and four $3$-cycles on edges $x_3^4$. Doing the same for all the kinds gives
$$Z_{\text{faces}} = \tfrac1{24}\bigl(x_1^6 + 3x_1^2x_2^2 + 6x_1^2x_4 + 6x_2^3 + 8x_3^2\bigr),$$
$$Z_{\text{corners}} = \tfrac1{24}\bigl(x_1^8 + 9x_2^4 + 6x_4^2 + 8x_1^2x_3^2\bigr),$$
$$Z_{\text{edges}} = \tfrac1{24}\bigl(x_1^{12} + 3x_2^6 + 6x_4^3 + 6x_1^2x_2^5 + 8x_3^4\bigr).$$
With two colours these give $10$ colourings of the faces, $23$ of the corners and $218$ of the edges. The weighted count $x_k = 1 + z^k$ on the faces gives $1, 1, 2, 2, 2, 1, 1$ colourings with $0, \ldots, 6$ black faces; for instance the coefficient of $z^2$ is $(15 + 3 \cdot 3 + 6 \cdot 1 + 6 \cdot 3 + 0)/24 = 48/24 = 2$, the two black faces being neighbours or opposite. On the corners, the numbers with $0, \ldots, 8$ black corners are $1, 1, 3, 3, 7, 3, 3, 1, 1$. For each of the three actions, listing all colourings with two colours by brute force and merging those that a rotation maps into one another gives the same totals $10$, $23$ and $218$, and for three colours it gives $57$, $333$ and $22815$ colourings, the same as $Z$ at $x_k = 3$.

**Example P3.10.36 (counting graphs).** The cycle type of $S_n$ on pairs gives $g_n$ for $n = 1, \ldots, 9$ as
$$1,\ 2,\ 4,\ 11,\ 34,\ 156,\ 1044,\ 12346,\ 274668.$$
The number of graphs on $5$ vertices is $34$, with the numbers of graphs with $0, 1, \ldots, 10$ edges $1, 1, 2, 4, 6, 6, 6, 4, 2, 1, 1$, symmetric because a graph and its complement have $e$ and $10 - e$ edges. For $n \le 6$, listing all $2^{\binom n2}$ graphs and merging those that differ by a relabelling of the vertices gives $1, 2, 4, 11, 34, 156$ graphs, and the same numbers by number of edges as the cycle index. For $n = 6$ the coefficients $1, 1, 2, 5, 9, 15, 21, 24, 24, 21, 15, 9, 5, 2, 1, 1$ add to $156$, and the symmetric pairs show that the complement is a bijection between graphs with $e$ and $15 - e$ edges.

**Example P3.10.37 (necklaces with a prescribed number of black beads).** The coefficient of $z^j$ in $Z(C_n; 1 + z, \ldots, 1 + z^n) = \frac1n\sum_{e \mid n}\varphi(e)(1 + z^e)^{n/e}$ is $\frac1n\sum_{e \mid \gcd(n, j)}\varphi(e)\binom{n/e}{j/e}$. For $n = 6$ it gives $1, 1, 3, 4, 3, 1, 1$ necklaces with $0, \ldots, 6$ black beads, and for $j$ coprime to $n$ it is $\binom{n}{j}/n$. With the dihedral group the middle entry drops from $4$ to $3$: the four necklaces of three black and three white beads are $111000$, $110100$, $110010$ and $101010$. The first and the last are their own mirror images, but $110100$ and $110010$ are mirror images of each other, so they become one bracelet. The numbers of bracelets with $0, \ldots, 6$ black beads are $1, 1, 3, 3, 3, 1, 1$, and the formulas for $N_k(n)$ and $B_k(n)$ agree with a brute-force count for two and three colours when $n \le 12$ and for four colours when $n \le 9$.

### Exercises

Exercises 1 and 2 apply the formulas for necklaces, and Exercises 3 and 4 push them to beads of a fixed colour and to bracelets. Exercises 5 and 6 work with the cube and with graphs, and Exercise 7 shows that the cycle index of a product of groups is the product of the cycle indices. Exercises 8 to 11 lead further: the derivative of $Z(S_n)$, the necklaces that have no period, a generating function over all lengths, and the orbits on subsets.

1. [10] Find $Z(C_3)$ and the numbers of necklaces and of bracelets of three beads with $k$ colours. For $k = 3$ compare the counts with $Z(S_3)$.
2. [M20] Find the number of necklaces of nine beads in two colours, and the number of necklaces of ten beads in two colours.
3. [M22] For a prime $p$ and $0 < j < p$, show that the number of necklaces of $p$ beads with exactly $j$ black beads is $\binom pj/p$, and use it to prove that $p$ divides $\binom pj$. Find the number for $n = 6$ and $j = 3$ and list them.
4. [M22] Find the number of bracelets of $7$ beads in $3$ colours and of $8$ beads in $2$ colours. Show that for two colours the bracelets and the necklaces are equally many when $n \le 5$, and find the first $n$ at which they differ.
5. [M25] Find the number of colourings of the edges of a cube with two colours up to rotation, and the number of them with exactly three black edges.
6. [M25] Show that the number of graphs on $4$ vertices with $3$ edges is $3$, from the cycle index of $S_4$ on pairs, and find the numbers of graphs with $2$ and with $4$ edges. Why must the two answers be equal?
7. [M24] Let $G$ act on $D$ and $H$ on $E$, with $D \cap E = \emptyset$. The group $G \times H$ acts on $D \cup E$ by letting $G$ move the elements of $D$ and $H$ those of $E$. Show that $Z(G \times H) = Z(G)Z(H)$, and find the number of ways to colour the corners of a square, up to rotation, together with the beads of a necklace of three beads, the square and the necklace turned independently, in two colours.
8. [M25] Prove that $\frac{\partial}{\partial x_1}Z(S_n) = Z(S_{n-1})$, by the generating function. Check it for $n = 4$.
9. [M30] A necklace is aperiodic if its rotations are all different. Show that every necklace is the repetition of exactly one aperiodic necklace, so that $N_k(n) = \sum_{d \mid n} L_k(d)$ for the number $L_k(d)$ of aperiodic necklaces of length $d$. Compute $L_2(6)$ and $L_3(6)$, and show that $L_k(p) = (k^p - k)/p$ for a prime $p$.
10. [M25] Prove that $\sum_{n \ge 1} N_k(n) z^n = \sum_{d \ge 1}\frac{\varphi(d)}{d}\ln\frac{1}{1 - kz^d}$, and check the coefficients for $k = 3$ and $n \le 8$.
11. [M30] Let $G$ act on $n$ points. Show that the number of orbits of $G$ on the $m$-element subsets of the points is the coefficient of $z^m$ in $Z(G; 1 + z, 1 + z^2, \ldots, 1 + z^n)$. The rotation group $A_4$ of the tetrahedron, with $12$ elements, acts on the six edges: the identity gives $x_1^6$, the three half turns give $x_1^2x_2^2$ and the eight third turns give $x_3^2$. Find the number of orbits on the $3$-element sets of edges.

### Lean

Mathlib has the lemma of Burnside, the cycle type of a permutation and the number of permutations of a given cycle type, and the identity $\sum_{e \mid n}\varphi(e) = n$. It does not have the cycle index, the theorem of Pólya or the counts of necklaces, and the project states none of them. The count of the permutations of a given type is stated for the cycles of length at least $2$, with the fixed points entering through the factor $(n - m)!$; with $c_1$ fixed points this is the factor $c_1!$ of the formula above, so the two statements are the same count. The proof of the theorem of Pólya above is short enough to state in Lean once the action on colourings and the product over cycles are available.

### Notes and history

Redfield published the idea of the cycle index in 1927, in a paper that was not noticed for decades; Pólya found it again and published it in 1937 with the application to the chemical compounds, and the theorem is usually called by his name.

The number of unlabelled graphs, $1, 2, 4, 11, 34, 156, 1044, 12346$, is the standard first example of the theorem. TAOCP counts trees, which are the structures of Section 10.3, in Section 2.3.4.4; the cycle index theorem of the symmetric group is the source of the series $\exp\bigl(\sum_k T(z^k)/k\bigr)$ that governs them.
