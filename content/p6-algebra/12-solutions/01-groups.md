---
title: Solutions to Chapter 1
sources: [Sho09]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 1: Groups

### Section 1.1: Groups and subgroups

**Exercise 1.1-1.** The inverse of $ab$ can be computed in two ways, and comparing them gives the result. Let $a, b \in G$. Each of $a$, $b$ and $ab$ is its own inverse, since $x^2 = e$. By the rule for the inverse of a product, $ab = (ab)^{-1} = b^{-1} a^{-1} = ba$. So $G$ is abelian.

**Exercise 1.1-2.** The table settles everything at once, and an element of order $4$ settles the last question. The products are $3 \cdot 3 = 9$, $3 \cdot 7 = 21 \equiv 1$, $3 \cdot 9 = 27 \equiv 7$, $7 \cdot 7 = 49 \equiv 9$, $7 \cdot 9 = 63 \equiv 3$ and $9 \cdot 9 = 81 \equiv 1$.

| $\cdot$ | 1 | 3 | 7 | 9 |
|---|---|---|---|---|
| 1 | 1 | 3 | 7 | 9 |
| 3 | 3 | 9 | 1 | 7 |
| 7 | 7 | 1 | 9 | 3 |
| 9 | 9 | 7 | 3 | 1 |

The inverses are $1^{-1} = 1$, $3^{-1} = 7$, $7^{-1} = 3$ and $9^{-1} = 9$. The powers of $3$ are $3, 9, 7, 1$, so $3$ has order $4$ and generates the group. The map $k \mapsto 3^k \bmod 10$ from $\mathbb{Z}/4$ is a bijection and a homomorphism, so the group is isomorphic to $\mathbb{Z}/4$.

**Exercise 1.1-3.** In a finite group a subset that holds $0$ and is closed under the sum is a subgroup, so one sum that falls outside the set rules the set out. The set $\{0, 4, 8\}$ is a subgroup: $4 + 4 = 8$, $4 + 8 = 0$, $8 + 8 = 4$. The set $\{0, 2, 4, 6\}$ is not, since $4 + 4 = 8$ is not in it. The set $\{0, 3, 6\}$ is not, since $3 + 6 = 9$ is not in it. The set $\{0, 6\}$ is a subgroup, since $6 + 6 = 0$.

**Exercise 1.1-4.** The intersection passes the subgroup test directly, and the union fails exactly when neither subgroup contains the other. Let $H$ and $K$ be subgroups. Both hold $e$, so $H \cap K$ is not empty. For $a, b \in H \cap K$ the element $ab^{-1}$ is in $H$ and in $K$, so the subgroup test applies. For the union, if $H \subseteq K$ or $K \subseteq H$, the union is one of the two and is a subgroup. Otherwise take $h \in H \setminus K$ and $k \in K \setminus H$. If $hk \in H$, then $k = h^{-1}(hk) \in H$, which is false. If $hk \in K$, then $h = (hk) k^{-1} \in K$, which is false. So $hk$ is in neither, and $H \cup K$ is not closed under the product.

**Exercise 1.1-5.** Only a left identity and left inverses are given, so the work is to show that they are two-sided, and the key is to take a left inverse of the left inverse. Take $b$ with $ba = e$ and $c$ with $cb = e$. Then $ab = e(ab) = (cb)(ab) = c(b(ab)) = c((ba)b) = c(eb) = cb = e$. So $b$ is a two-sided inverse of $a$. Then $ae = a(ba) = (ab)a = ea = a$. So $e$ is a two-sided identity, and all the axioms hold.

**Exercise 1.1-6.** The coordinates of $(1, 1)$ have coprime orders, and coprime orders multiply. They are $2$ and $3$, so $(1, 1)$ has order $6$ and generates the whole group. The map $k \mapsto (k \bmod 2, k \bmod 3)$ from $\mathbb{Z}/6$ is a homomorphism. It is injective, since $k \bmod 2 = 0$ and $k \bmod 3 = 0$ give $6 \mid k$. Both groups have $6$ elements, so it is an isomorphism. For the second claim, an isomorphism $\varphi$ keeps orders, since $\varphi(a)^k = \varphi(a^k)$. The group $\mathbb{Z}/4$ has an element of order $4$, namely $1$, while each element of $\mathbb{Z}/2 \times \mathbb{Z}/2$ has order at most $2$, so no isomorphism exists.

**Exercise 1.1-7.** For the first part, check the subgroup test. For $S_3$, one element that fails to commute excludes a candidate from the center, so the table of witnesses finishes the problem. The identity is in $Z(G)$. Let $z, w \in Z(G)$ and $g \in G$. Taking inverses on both sides of $wg^{-1} = g^{-1}w$ gives $gw^{-1} = w^{-1}g$, so $w^{-1}$ is central. Then $zw^{-1} g = z g w^{-1} = g z w^{-1}$, so $zw^{-1}$ is central. For $S_3$ the table below gives, for each element other than the identity, an element that does not commute with it.

| element | $213$ | $132$ | $231$ | $312$ | $321$ |
|---|---|---|---|---|---|
| a witness | $132$ | $213$ | $132$ | $132$ | $132$ |

So $Z(S_3) = \{123\}$.

**Exercise 1.1-8.** The least positive element generates, by division with remainder. The set $\{0\}$ is $0\mathbb{Z}$. Let $H \ne \{0\}$ be a subgroup. It holds a positive element, since it holds $-k$ together with $k$. Let $n$ be the least positive element. Each multiple of $n$ is in $H$, so $n\mathbb{Z} \subseteq H$. For $k \in H$ write $k = qn + r$ with $0 \le r < n$. Then $r = k - qn \in H$, so $r = 0$ by the choice of $n$. So $H = n\mathbb{Z}$. The number $n$ is unique, as the least positive element of $H$.

**Exercise 1.1-9.** Inversion reverses products, so it can respect them only if the factors commute. If the map is a homomorphism, then $x^{-1}y^{-1} = (xy)^{-1} = y^{-1}x^{-1}$ for all $x, y$. As $x$ and $y$ run over $G$, so do $x^{-1}$ and $y^{-1}$, so $G$ is abelian. Conversely, if $G$ is abelian, then $(xy)^{-1} = y^{-1}x^{-1} = x^{-1}y^{-1}$.

**Exercise 1.1-10.** In an abelian group squaring respects products, because $(xy)^2 = xyxy = x^2y^2$, and so $\varphi$ is a homomorphism. The squares of $1, 2, 4, 7, 8, 11, 13, 14$ modulo $15$ are $1, 4, 1, 4, 4, 1, 4, 1$. The image is $\{1, 4\}$. The elements with $\varphi(x) = 1$ are $1, 4, 11, 14$. Since $4 \cdot 4 = 16 \equiv 1$, this set is a subgroup of order $4$, and the orders agree: $8 = 4 \cdot 2$.

**Exercise 1.1-11.** The subgroup test passes through $\varphi$. Let $S = \{g : \varphi(g) \in K\}$. Then $e \in S$, since $\varphi(e) = e \in K$. For $g, h \in S$, $\varphi(gh^{-1}) = \varphi(g)\varphi(h)^{-1} \in K$, so $gh^{-1} \in S$. By the subgroup test $S$ is a subgroup. For the reduction $\mathbb{Z} \to \mathbb{Z}/12$ and $K = \{0, 4, 8\}$, the set $S$ holds the integers $k$ with $k \bmod 12 \in \{0, 4, 8\}$. These are exactly the multiples of $4$, since $k \bmod 12$ is a multiple of $4$ if and only if $k$ is. So $S = 4\mathbb{Z}$.

**Exercise 1.1-12.** Elements that are not their own inverses come in pairs. The elements with $a \ne a^{-1}$ split into the sets $\{a, a^{-1}\}$, so their number is even, and since $|G|$ is even, so is the number of elements with $a = a^{-1}$. The identity is one of them, so there is at least one more, $a \ne e$ with $a = a^{-1}$, that is $a^2 = e$. For $G = (\mathbb{Z}/12)^{\times}$ every non-identity element is of this kind.

### Section 1.2: Cosets and the theorem of Lagrange

**Exercise 1.2-1.** The cosets of a subgroup must cover the group, each element once, and this is what the lists below are checked against. For $H = \{1, 11\}$ in $(\mathbb{Z}/12)^{\times}$ the coset $1H = \{1, 11\}$, and $5H = \{5, 55 \bmod 12\} = \{5, 7\}$. These two cosets cover the four elements. For $H = \{1, 4\}$ in $(\mathbb{Z}/15)^{\times}$ the cosets are $\{1, 4\}$, $\{2, 8\}$, $\{7, 13\}$ and $\{11, 14\}$, with $2 \cdot 4 = 8$, $7 \cdot 4 = 28 \equiv 13$ and $11 \cdot 4 = 44 \equiv 14$. Each of the eight units lies in exactly one of them.

**Exercise 1.2-2.** Lagrange's theorem leaves only three possible orders for an element, and the cases split on whether $4$ occurs. By Lagrange each element has order $1$, $2$ or $4$. If some element has order $4$, it generates a subgroup of order $4$, which is the whole group, so $G$ is cyclic. Otherwise each element has order $1$ or $2$, so $a^2 = e$ for all $a$. Both cases occur, in $\mathbb{Z}/4$ and in $\mathbb{Z}/2 \times \mathbb{Z}/2$.

**Exercise 1.2-3.** Lagrange gives the possible orders, and each is settled by the elements of that order. A subgroup has order $1$, $2$, $3$ or $6$. Order $1$ gives $\{123\}$ and order $6$ gives $S_3$. A subgroup of order $2$ is $\{e, x\}$ with $x^2 = e$ and $x \ne e$. The elements with $x^2 = e$ are the three swaps $213$, $132$, $321$, since the elements $231$ and $312$ have the squares $312$ and $231$. This gives three subgroups. A subgroup of prime order $3$ is generated by any of its elements of order $3$. The elements of order $3$ are $231$ and $312$, and they generate the same subgroup $\{123, 231, 312\}$. So there are $1 + 3 + 1 + 1 = 6$ subgroups, with the orders $1, 2, 2, 2, 3, 6$.

**Exercise 1.2-4.** The exponent can be cut down modulo the order of the element, and the order is easy to find by repeated squaring. Modulo $100$, $3^{10} = 59049 \equiv 49$ and $3^{20} \equiv 49^2 = 2401 \equiv 1$. Since $2026 = 20 \cdot 101 + 6$, $3^{2026} \equiv 3^6 = 729 \equiv 29$. The last two digits are $29$. For $13$: $13^2 = 169 \equiv 69$, $13^4 \equiv 69^2 = 4761 \equiv 61$, $13^5 \equiv 61 \cdot 13 = 793 \equiv 93$, $13^{10} \equiv 93^2 = 8649 \equiv 49$ and $13^{20} \equiv 49^2 \equiv 1$. Since $20 \mid 1000$, $13^{1000} \equiv 1$, so the last two digits are $01$. In both cases the order divides $20$, which divides $\varphi(100) = 40$.

**Exercise 1.2-5.** Euler's theorem lets the exponent be reduced modulo $\varphi(n)$. Write $k = q\varphi(n) + r$ with $r = k \bmod \varphi(n)$. Then $a^k = (a^{\varphi(n)})^q a^r \equiv a^r$, since $a^{\varphi(n)} \equiv 1$.

**Exercise 1.2-6.** Fermat's theorem gives the inverse as a power, and the cost of the power can then be compared with the cost of Euclid's algorithm. By Fermat, $x \cdot x^{p-2} = x^{p-1} \equiv 1$, so $x^{p-2}$ is the inverse of $x$. For $x = 7$ and $p = 101$ use $7^{99}$ with the chain $7^2 = 49$, $7^3 = 343 \equiv 40$, $7^6 \equiv 40^2 = 1600 \equiv 85$, $7^{12} \equiv 85^2 = 7225 \equiv 54$, $7^{24} \equiv 54^2 = 2916 \equiv 88$, $7^{48} \equiv 88^2 = 7744 \equiv 68$, $7^{96} \equiv 68^2 = 4624 \equiv 79$ and $7^{99} = 7^{96} \cdot 7^3 \equiv 79 \cdot 40 = 3160 \equiv 29$. That is eight multiplications. The extended Euclidean algorithm is cheaper: $101 = 14 \cdot 7 + 3$, $7 = 2 \cdot 3 + 1$, so $1 = 7 - 2 \cdot 3 = 7 - 2(101 - 14 \cdot 7) = 29 \cdot 7 - 2 \cdot 101$. Both give $29$, and indeed $7 \cdot 29 = 203 = 2 \cdot 101 + 1$.

**Exercise 1.2-7.** In a finite group a subset closed under the product is a subgroup, so each of $H$ and $K$ needs only its products. For $H = \{1, 4, 16\}$ the products are $4 \cdot 4 = 16$, $4 \cdot 16 = 64 \equiv 1$ and $16 \cdot 16 = 256 \equiv 4$, so $H$ is a subgroup. For $K = \{1, 8\}$, $8 \cdot 8 = 64 \equiv 1$. The products $hk$ are $1, 8, 4, 32 \equiv 11, 16, 128 \equiv 2$, so $HK = \{1, 2, 4, 8, 11, 16\}$ has $6$ elements. The intersection is $\{1\}$, and $|H||K|/|H \cap K| = 6$.

**Exercise 1.2-8.** Index $2$ means that there are two left cosets, and since they partition $G$ they are $H$ and $G \setminus H$. Everything follows from this. If $a \in H$, then $a^2 \in H$. If $a \notin H$, suppose $a^2 \notin H$. Then $a^2 \in aH$ (the coset of $a$ is $G \setminus H$), so $a^2 = ah$ with $h \in H$ and $a = h \in H$, a contradiction. So $a^2 \in H$. For the second claim, if $a \in H$ then $aH = H = Ha$. If $a \notin H$, then $aH = G \setminus H$. The set $Ha$ has $|H| = |G|/2$ elements and is disjoint from $H$, since $ha \in H$ would give $a \in H$. So $Ha = G \setminus H = aH$.

**Exercise 1.2-9.** The set $H \cap K$ is a subgroup of $H$ and of $K$, so Lagrange's theorem applies in both: its order divides $|H|$ and $|K|$, hence divides their gcd, which is $1$. So $|H \cap K| = 1$.

**Exercise 1.2-10.** In the group of nonzero residues modulo $p$, the elements other than $\pm 1$ pair off with their inverses, and the products of the pairs are $1$. For $p = 2$, $1! = 1 \equiv -1$. Let $p$ be odd. An element equals its inverse if and only if $x^2 \equiv 1$, that is, $p \mid (x - 1)(x + 1)$, that is, $x \equiv \pm 1$. The other $p - 3$ elements split into pairs $\{x, x^{-1}\}$ with $x \ne x^{-1}$, and each pair has the product $1$. So $(p-1)! \equiv 1 \cdot (-1) \cdot 1 \cdots 1 = -1$. For $p = 7$, $6! = 720 = 102 \cdot 7 + 6 \equiv -1$.

**Exercise 1.2-11.** A coset of $H \cap K$ is determined by the two cosets, of $H$ and of $K$, that contain it, and this gives a map into pairs. Define it from the cosets of $H \cap K$ to pairs of cosets by $x(H \cap K) \mapsto (xH, xK)$. It is well defined, since $x(H \cap K) \subseteq xH \cap xK$. It is injective: if $xH = yH$ and $xK = yK$, then $x^{-1}y \in H$ and $x^{-1}y \in K$, so $x^{-1}y \in H \cap K$ and $x(H \cap K) = y(H \cap K)$. So $[G : H \cap K] \le [G : H][G : K]$.

**Exercise 1.2-12.** Check each prime separately. If $p \mid a$, then both $a^{(p-1)(q-1)+1}$ and $a$ are $0$ modulo $p$. Otherwise $a^{p-1} \equiv 1$ modulo $p$, so $a^{(p-1)(q-1)} = (a^{p-1})^{q-1} \equiv 1$ and $a^{(p-1)(q-1)+1} \equiv a$. The same holds modulo $q$. So $p$ and $q$ both divide the difference $a^{(p-1)(q-1)+1} - a$, and $pq$ divides it as $p$ and $q$ are coprime. For $n = 15$ and $a = 6$ the exponent is $(2)(4) + 1 = 9$. Since $6^2 = 36 \equiv 6 \pmod{15}$, every power $6^k$ with $k \ge 1$ is $6$ modulo $15$, so $6^9 \equiv 6$. Here $\gcd(6, 15) = 3$, so Euler's theorem does not apply to $a = 6$, and the argument by primes is needed.

### Section 1.3: Cyclic groups and orders

**Exercise 1.3-1.** The group has order $12$, so it is cyclic only if some element has order $12$, and the list of orders decides it. The orders of $1, 2, 4, 5, 8, 10, 11, 13, 16, 17, 19, 20$ modulo $21$ are $1, 6, 3, 6, 2, 6, 6, 2, 3, 6, 6, 2$. The powers of $2$ are $2, 4, 8, 16, 11, 1$, so its order is $6$. No element has order $12$, so the group is not cyclic. The exponent is $6$.

**Exercise 1.3-2.** A generator $g$ of a cyclic group of order $n$ yields the others as the $g^k$ with $\gcd(k, n) = 1$. The element $3$ has order $16$, with the powers $3, 9, 10, 13, 5, 15, 11, 16, 14, 8, 7, 4, 12, 2, 6, 1$, so the generators are the powers $3^k$ with $\gcd(k, 16) = 1$, that is $k$ odd: $3^1 = 3$, $3^3 = 10$, $3^5 = 5$, $3^7 = 11$, $3^9 = 14$, $3^{11} = 7$, $3^{13} = 12$ and $3^{15} = 6$. Sorted: $3, 5, 6, 7, 10, 11, 12, 14$, which are $8 = \varphi(16)$ elements.

**Exercise 1.3-3.** Commuting elements can be raised to a power one factor at a time. Let $L = \operatorname{lcm}(\operatorname{ord} a, \operatorname{ord} b)$. Since $a$ and $b$ commute, $(ab)^L = a^L b^L = e$, so $\operatorname{ord}(ab)$ divides $L$. The order can be strictly smaller: in $(\mathbb{Z}/15)^{\times}$ take $a = 2$ and $b = 8$, both of order $4$. Then $ab = 16 \equiv 1$ has order $1$, while $L = 4$.

**Exercise 1.3-4.** The orders in each factor decide the order of a pair, so count orders in each factor. In $\mathbb{Z}/36$ there are $\varphi(12) = 4$ elements of order $12$, namely $3, 15, 21, 33$. In $\mathbb{Z}/36 \times \mathbb{Z}/2$ the order of $(x, y)$ is $\operatorname{lcm}(\operatorname{ord} x, \operatorname{ord} y)$, and $\operatorname{ord} y \in \{1, 2\}$. If this lcm is $12$, then $\operatorname{ord} x$ divides $12$, and it is divisible by $3$ and by $4$, since $\operatorname{ord} y$ adds at most a factor $2$; so $\operatorname{ord} x = 12$. Then $y$ may be either of the two elements, so there are $4 \cdot 2 = 8$ such elements.

**Exercise 1.3-5.** Coprime orders give a generator, and a common factor lowers every order. Let $\gcd(m, n) = 1$. The elements $(1, 0)$ and $(0, 1)$ commute and have the coprime orders $m$ and $n$, so $(1, 1) = (1, 0) + (0, 1)$ has order $mn$, and the group is cyclic. Conversely let $d = \gcd(m, n) > 1$. For each $(x, y)$ the element $(mn/d)(x, y)$ is zero, since $m \mid mn/d$ and $n \mid mn/d$. So each element has order at most $mn/d < mn$, and none generates the group.

**Exercise 1.3-6.** A cyclic group has one subgroup for each divisor of its order, so the list is the list of the divisors of $36$. For each divisor $d$ of $36$ the subgroup of order $d$ is $\langle 36/d \rangle$.

| order | 1 | 2 | 3 | 4 | 6 | 9 | 12 | 18 | 36 |
|---|---|---|---|---|---|---|---|---|---|
| generator | 0 | 18 | 12 | 9 | 6 | 4 | 3 | 2 | 1 |

A subgroup of order $d$ lies in the subgroup of order $d'$ if and only if $d \mid d'$. So the diagram of the inclusions is the diagram of the divisors of $36 = 2^2 \cdot 3^2$. Each line joins an order $d$ to the order $dp$ for a prime $p$:

```
 1 -- 2 -- 4
 |    |    |
 3 -- 6 -- 12
 |    |    |
 9 -- 18 -- 36
```

Horizontal lines multiply by $2$ and vertical ones by $3$, twelve lines in all.

**Exercise 1.3-7.** Each squaring of $1 + 2^e u$ with $u$ odd raises the power of $2$ by one, and the induction carries that fact. Let $P(e)$ be the claim $5^{2^{e-2}} = 1 + 2^e u_e$ with $u_e$ odd. For $e = 2$: $5 = 1 + 4 \cdot 1$. Assume $P(e)$. Squaring gives $5^{2^{e-1}} = 1 + 2^{e+1}u_e + 2^{2e}u_e^2 = 1 + 2^{e+1}(u_e + 2^{e-1}u_e^2)$. For $e \ge 2$ the number $2^{e-1} u_e^2$ is even, so $u_{e+1} = u_e + 2^{e-1}u_e^2$ is odd. This proves $P(e+1)$. Now let $e \ge 3$. By $P(e)$, $5^{2^{e-2}} \equiv 1 \pmod{2^e}$, so the order is $2^j$ with $j \le e - 2$. By $P(e-1)$, $5^{2^{e-3}} = 1 + 2^{e-1}u$ with $u$ odd, which is not $1$ modulo $2^e$. So $j > e - 3$, and $\operatorname{ord}_{2^e}(5) = 2^{e-2}$.

**Exercise 1.3-8.** Both claims follow from division with remainder by the exponent. Let $e$ be the least positive integer with $g^e = e_G$ for all $g$; it exists, since $|G|$ works. If $\operatorname{ord}(g) = d$, then $g^e = e_G$ gives $d \mid e$. For the second claim, $g^{|G|} = e_G$ for all $g$, by the corollary of Lagrange. Write $|G| = qe + r$ with $0 \le r < e$. Then $g^r = g^{|G|}(g^e)^{-q} = e_G$ for all $g$, so $r = 0$ by the minimality of $e$. So $e \mid |G|$.

**Exercise 1.3-9.** The sequence is geometric, so its period is the order of $4$. It is $x_k = 3 \cdot 4^k \bmod 17$, with $x_0 = 3$, $x_1 = 12$, $x_2 = 48 \bmod 17 = 14$, $x_3 = 56 \bmod 17 = 5$ and $x_4 = 20 \bmod 17 = 3$. The period is $\operatorname{ord}_{17}(4) = 4$.

**Exercise 1.3-10.** A cyclic group has exponent equal to its order, so a smaller exponent shows that the group is not cyclic. The units modulo $8$ are $1, 3, 5, 7$, and $x^2 \equiv 1$ for each, so the exponent is $2$, less than the order $4$ of the group. The units modulo $16$ are $1, 3, 5, 7, 9, 11, 13, 15$ with the orders $1, 4, 4, 2, 2, 4, 4, 2$. The exponent is $4 < 8$. So neither group is cyclic.

**Exercise 1.3-11.** The congruence $2^k \equiv 1$ splits by the prime powers of the modulus, so the order is an lcm. An integer $k$ has $2^k \equiv 1 \pmod{35}$ if and only if $2^k \equiv 1$ modulo $5$ and modulo $7$. The order of $2$ modulo $5$ is $4$ and modulo $7$ is $3$, so $\operatorname{ord}_{35}(2) = \operatorname{lcm}(4, 3) = 12$. The powers $2^1, \dots, 2^{12}$ modulo $35$ are $2, 4, 8, 16, 32, 29, 23, 11, 22, 9, 18, 1$. Modulo $63 = 9 \cdot 7$: the order modulo $9$ is $6$ ($2, 4, 8, 7, 5, 1$) and modulo $7$ it is $3$, so $\operatorname{ord}_{63}(2) = 6$, and the powers are $2, 4, 8, 16, 32, 1$. Modulo $91 = 7 \cdot 13$: the order modulo $13$ is $12$ and modulo $7$ it is $3$, so the lcm is $12$, and the powers are $2, 4, 8, 16, 32, 64, 37, 74, 57, 23, 46, 1$.

**Exercise 1.3-12.** The image of the generator fixes the homomorphism, and the only constraint on that image is its order. Let $g$ generate $G$ and let $\varphi : G \to H$ be a homomorphism. Put $h = \varphi(g)$. Then $h^n = \varphi(g^n) = \varphi(e) = e$, and $\varphi(g^k) = h^k$ determines $\varphi$. Conversely let $h^n = e$. Put $\varphi(g^k) = h^k$. This is well defined: if $g^k = g^j$, then $n \mid k - j$, so $h^k = h^j$. It is a homomorphism by the law $h^{j+k} = h^j h^k$. So the homomorphisms correspond to the elements $h$ with $h^n = e$. For $n = 12$ and $H = (\mathbb{Z}/13)^{\times}$ of order $12$, each $h$ has $h^{12} = 1$ by Lagrange, so there are $12$ homomorphisms.
