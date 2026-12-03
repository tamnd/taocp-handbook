---
title: Solutions to Chapter 6
sources: [Sho09]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 6: Primality and factoring

### Section 6.1: Quadratic residues

**Exercise 6.1-1.** Strip the squares and the factor $2$ first, then reciprocity does the rest. Since $50 = 2 \cdot 5^2$, $\left(\frac{50}{101}\right) = \left(\frac{2}{101}\right)$, and $101 \equiv 5 \pmod 8$, so the symbol is $-1$ and $50$ is not a square modulo $101$. For $15 = 3 \cdot 5$ modulo $97$, $97 \equiv 1 \pmod 4$ makes reciprocity free of signs: $\left(\frac{3}{97}\right) = \left(\frac{97}{3}\right) = \left(\frac{1}{3}\right) = 1$ and $\left(\frac{5}{97}\right) = \left(\frac{97}{5}\right) = \left(\frac{2}{5}\right) = -1$. The product is $-1$, so $15$ is not a square modulo $97$.

**Exercise 6.1-2.** The residues are the squares of $1, \dots, h$ with $h = (p-1)/2$, so their product is $(h!)^2$. Pair $k$ with $p - k$ in Wilson's product: $(p-1)! = \prod_{k=1}^{h} k(p - k) \equiv (-1)^h (h!)^2$. Since $(p-1)! \equiv -1$, $(h!)^2 \equiv (-1)^{h+1}$. For $p \equiv 3 \pmod 4$ the number $h$ is odd and the product is $1$, and for $p \equiv 1 \pmod 4$ the number $h$ is even and the product is $-1$.

**Exercise 6.1-3.** For $p \equiv 1 \pmod 4$ the number $-1$ is a residue, so $a$ is a residue exactly when $p - a$ is. The $(p-1)/2$ residues in $\{1, \dots, p-1\}$ therefore split into $(p-1)/4$ pairs $\{a, p - a\}$, each with sum $p$, and the total is $p(p-1)/4$. The pairs are disjoint because $a \ne p - a$ for odd $p$.

**Exercise 6.1-4.** Reciprocity turns the symbol of $3$ modulo $p$ into the symbol of $p$ modulo $3$, with a sign that depends on $p$ modulo $4$. If $p \equiv 1 \pmod 4$ then $\left(\frac{3}{p}\right) = \left(\frac{p}{3}\right)$, which is $1$ exactly when $p \equiv 1 \pmod 3$; together with $p \equiv 1 \pmod 4$ this is $p \equiv 1 \pmod{12}$. If $p \equiv 3 \pmod 4$ then $\left(\frac{3}{p}\right) = -\left(\frac{p}{3}\right)$, which is $1$ exactly when $p \equiv 2 \pmod 3$; with $p \equiv 3 \pmod 4$ this is $p \equiv 11 \pmod{12}$. A prime above $3$ is $\equiv \pm1$ or $\pm5 \pmod{12}$, and the other two classes give $-1$. As a check, $3 \equiv 6^2 \pmod{11}$ and $3 \equiv 4^2 \pmod{13}$, while modulo $5$ and $7$ the squares are $\{1, 4\}$ and $\{1, 2, 4\}$, which miss $3$.

**Exercise 6.1-5.** Run the loop and write down $(a, n)$ and $t$ after the reduction of each pass. The start is $(3571, 8081)$ with $t = 1$.

| pass | $(a, n)$ | $t$ |
|---|---|---|
| 1 | $(939, 3571)$ | $1$ |
| 2 | $(754, 939)$ | $-1$ |
| 3 | $(185, 377)$ | $1$ |
| 4 | $(7, 185)$ | $1$ |
| 5 | $(3, 7)$ | $1$ |
| 6 | $(1, 3)$ | $-1$ |
| 7 | $(0, 1)$ | $-1$ |

The sign changes three times. In pass 2 the swap puts $a = 3571$ against $n = 939$, both $\equiv 3 \pmod 4$. In pass 3 the number $754$ is halved while $n = 939 \equiv 3 \pmod 8$. In pass 6 the swap puts $a = 7$ against $n = 3$, both $\equiv 3 \pmod 4$. The loop ends with $n = 1$ and $t = -1$, so $\left(\frac{3571}{8081}\right) = -1$.

**Exercise 6.1-6.** The Jacobi symbol is the product of the two Legendre symbols, which a count by residues gives directly. The units modulo $21$ are $1, 2, 4, 5, 8, 10, 11, 13, 16, 17, 19, 20$, and those with symbol $1$ are $1, 4, 5, 16, 17, 20$, half of them. The squares are $1, 4, 16$, a quarter, and $5$, $17$, $20$ have symbol $1$ without being squares. In general a unit $a$ modulo $n = pq$ corresponds to a pair of units modulo $p$ and modulo $q$ by the Chinese remainder theorem, and modulo $p$ exactly $(p-1)/2$ units are residues and $(p-1)/2$ are nonresidues, and the same holds modulo $q$. The symbol is $1$ when the two signs agree, which gives $2 \cdot \frac{p-1}{2} \cdot \frac{q-1}{2} = \varphi(n)/2$ units. It is a square modulo $n$ exactly when it is a square modulo both primes, which gives $\frac{p-1}{2} \cdot \frac{q-1}{2} = \varphi(n)/4$ units.

**Exercise 6.1-7.** The order of a nonresidue cannot divide half of $p - 1$. Let $a$ be a nonresidue, so $a^{(p-1)/2} \equiv -1$ by Euler's criterion. The order of $a$ divides $p - 1 = 2^{N}$ with $N = 2^k$, so it is $2^j$ with $j \le N$. If $j < N$ the order would divide $(p-1)/2$ and give $a^{(p-1)/2} \equiv 1$, which contradicts $-1 \ne 1$. So $j = N$, the order is $p - 1$ and $a$ is a primitive root.

**Exercise 6.1-8.** The square of $x = a^{(p+3)/8}$ is $a \cdot a^{(p-1)/4}$, and the extra factor is a square root of $a^{(p-1)/2}$. Since $a$ is a residue, $a^{(p-1)/2} \equiv 1$, so $u = a^{(p-1)/4}$ has $u^2 = 1$ and $u = \pm1$ in the field $\mathbb{Z}/p$. If $u = 1$ then $x^2 = a$. If $u = -1$ then $x^2 = -a$, and $p \equiv 5 \pmod 8$ makes $2$ a nonresidue (second supplement), so $v = 2^{(p-1)/4}$ has $v^2 = 2^{(p-1)/2} = -1$. Then $(xv)^2 = (-a)(-1) = a$. For $p = 13$ and $a = 3$ (a residue since $4^2 = 16 \equiv 3$) one has $a^{(p-1)/4} = 27 \equiv 1$, and $x = 3^2 = 9$ has $x^2 = 81 \equiv 3$. For $a = 4$ one has $4^3 = 64 \equiv -1$, $x = 4^2 = 16 \equiv 3$ has $x^2 = 9$, and $xv = 3 \cdot 2^3 = 24 \equiv 11$ has $11^2 = 121 \equiv 4$.

**Exercise 6.1-9.** Reduce to prime powers with the Chinese remainder theorem and solve there by one factorization. Write $n = \prod p_i^{e_i}$ with $k$ factors. By the Chinese remainder theorem a solution modulo $n$ is the same as a tuple of solutions modulo the $p_i^{e_i}$, so it suffices to show that each factor contributes exactly two. If $x^2 \equiv 1 \pmod{p^e}$ then $p^e \mid (x-1)(x+1)$; $p$ cannot divide both factors, since their difference is $2$ and $p$ is odd, so $p^e \mid x - 1$ or $p^e \mid x + 1$, giving $x \equiv \pm1$, two distinct classes. For $x^2 \equiv a$ with a root $x_0$ modulo $p^e$ and $a$ a unit, $x^2 \equiv x_0^2$ gives $p^e \mid (x - x_0)(x + x_0)$, and $p$ cannot divide both factors since it would divide $2x_0$, a unit. So $x \equiv \pm x_0$, two classes. The hypothesis of the exercise says that each factor has a root, so there are $2^k$ solutions.

**Exercise 6.1-10.** The search for $z$ is settled by the two supplements before any power is taken, and then the table is a direct run. Here $p - 1 = 40 = 2^3 \cdot 5$, so $e = 3$ and $q = 5$. The candidate $2$ is a residue since $41 \equiv 1 \pmod 8$, and $41 \equiv 5 \pmod{12}$ makes $3$ a nonresidue by Exercise 4, so $z = 3$. The start is $c = 3^5 = 243 \equiv 38$, $t = 5^5 = 3125 \equiv 9$, $R = 5^3 = 125 \equiv 2$ and $M = 3$. In pass 1 the squares of $t$ are $9$, $81 \equiv 40$, $40^2 \equiv 1$, so $i = 2$ and $b = c^{2^{M-i-1}} = 38$. In pass 2 the square of $t = 40$ is $1$, so $i = 1$ and $b = 9$.

| pass | $i$ | $b$ | $M$ | $c$ | $t$ | $R$ |
|---|---|---|---|---|---|---|
| start | | | 3 | 38 | 9 | 2 |
| 1 | 2 | 38 | 2 | 9 | 40 | 35 |
| 2 | 1 | 9 | 1 | 40 | 1 | 28 |

The result is $28$, and $28^2 = 784 = 19 \cdot 41 + 5$, so $28^2 \equiv 5$. The other root is $41 - 28 = 13$.

### Section 6.2: Primality tests

**Exercise 6.2-1.** Two congruences do it, one for each base. From $2^{10} = 1024 = 3 \cdot 341 + 1$ one gets $2^{340} = (2^{10})^{34} \equiv 1 \pmod{341}$, so $341$ is a pseudoprime to base $2$; it is composite as $341 = 11 \cdot 31$. For base $3$ square repeatedly: $3^2 = 9$, $3^4 = 81$, $3^8 = 6561 \equiv 82$, $3^{16} \equiv 82^2 = 6724 \equiv 245$, $3^{32} \equiv 245^2 = 60025 \equiv 9$. So $3^{32} \equiv 3^2$, and since $3$ is a unit $3^{30} \equiv 1$. Then $3^{340} = (3^{30})^{11} \cdot 3^{10} \equiv 3^{10} = 3^8 \cdot 3^2 \equiv 82 \cdot 9 = 738 \equiv 56$, which is not $1$.

**Exercise 6.2-2.** An even number is caught by the unit $-1$, and two prime factors are caught by a divisibility count. If $n$ is even and composite, then $n - 1$ is odd and a unit, and $(n-1)^{n-1} \equiv (-1)^{n-1} = -1 \not\equiv 1$ for $n > 2$, so $n$ is not a Carmichael number. By Korselt's criterion a Carmichael number is squarefree, so it is not a prime power. Suppose $n = pq$ with primes $p < q$. Then $n - 1 = p(q - 1) + (p - 1)$, and $q - 1 \mid n - 1$ forces $q - 1 \mid p - 1$, impossible since $0 < p - 1 < q - 1$. So $n$ has at least three prime factors.

**Exercise 6.2-3.** Korselt's criterion needs $p - 1 \mid n - 1$ for the three primes, and a single expansion gives all three. For $n = (6k+1)(12k+1)(18k+1)$ the product expands to $1296k^3 + 396k^2 + 36k + 1$, since the triple product is $6 \cdot 12 \cdot 18 k^3$, the pairwise products give $(72 + 108 + 216)k^2$ and the single terms give $36k$. So $n - 1 = 36k(36k^2 + 11k + 1)$, which is a multiple of $6k$, $12k$ and $18k$. The three primes are distinct, so $n$ is squarefree, and Korselt's criterion applies. The first four values of $k$ for which all three are prime are $1$, $6$, $35$ and $45$, giving $1729$, $294409$, $56052361$ and $118901521$. The fifth is $k = 51$, giving $307 \cdot 613 \cdot 919 = 172947529$.

**Exercise 6.2-4.** The order of $2$ modulo $n = 2^m - 1$ divides $m$, and $m$ divides $n - 1$. Let $n = 2^m - 1$ with $m$ an odd prime. Then $2^m \equiv 1 \pmod n$. Also $n - 1 = 2(2^{m-1} - 1)$ and $m \mid 2^{m-1} - 1$ by Fermat's theorem, so $m \mid n - 1$, hence $2^{n-1} = (2^m)^{(n-1)/m} \equiv 1$. So $n$ is a pseudoprime to base $2$ whenever it is composite. To find the composite ones, apply the Fermat test with the base $3$: it is a witness, $3^{n-1} \not\equiv 1 \pmod n$, for exactly the $19$ exponents $11, 23, 29, 37, 41, 43, 47, 53, 59, 67, 71, 73, 79, 83, 97, 101, 103, 109, 113$, which proves these $2^m - 1$ composite. For example $2^{11} - 1 = 2047 = 23 \cdot 89$. For the other $11$ odd primes below $130$, namely $3, 5, 7, 13, 17, 19, 31, 61, 89, 107, 127$, the number $2^m - 1$ passes the base $3$; that it is in fact prime is proved by the test of Lucas and Lehmer, which lies outside this chapter, so the answer is the list of $19$ exponents.

**Exercise 6.2-5.** Count the solutions of $a^{n-1} = 1$ separately modulo $p$ and $q$ in the cyclic groups of units. The group of units modulo a prime $r$ is cyclic of order $r - 1$, and in a cyclic group of order $N$ the equation $x^M = 1$ has exactly $\gcd(M, N)$ solutions. So $a^{n-1} \equiv 1$ has $\gcd(n-1, p-1)$ solutions modulo $p$ and $\gcd(n-1, q-1)$ modulo $q$, and by the Chinese remainder theorem $\gcd(n-1, p-1)\gcd(n-1, q-1)$ modulo $n$. For $n = 91 = 7 \cdot 13$ it is $\gcd(90, 6)\gcd(90, 12) = 6 \cdot 6 = 36$; for $341 = 11 \cdot 31$ it is $\gcd(340, 10)\gcd(340, 30) = 10 \cdot 10 = 100$; for $187 = 11 \cdot 17$ it is $\gcd(186, 10)\gcd(186, 16) = 2 \cdot 2 = 4$. A direct count over the units of $91$, $341$ and $187$ agrees.

**Exercise 6.2-6.** A nontrivial square root of $1$ makes $n$ divide a product without dividing either factor. From $x^2 \equiv 1$ one gets $n \mid (x-1)(x+1)$, and $n \nmid x - 1$, $n \nmid x + 1$ by $x \not\equiv \pm1$. If $g = \gcd(x - 1, n)$ were $1$, then $n \mid x + 1$ by Euclid's lemma, and if $g = n$ then $n \mid x - 1$; both are excluded, so $1 < g < n$. For $n = 561$ and $a = 5$ the chain is $5^{35} \equiv 23$, $5^{70} \equiv 529$, $5^{140} \equiv 463$, $5^{280} \equiv 67$, $5^{560} \equiv 1$. The number $67$ is a square root of $1$ other than $\pm1$, and $\gcd(66, 561) = 33$, $\gcd(68, 561) = 17$ give $561 = 33 \cdot 17$, hence $561 = 3 \cdot 11 \cdot 17$.

**Exercise 6.2-7.** Evaluate the count formula on $91$, then compare with a list. Here $91 = 7 \cdot 13$, $90 = 2 \cdot 45$, so $s = 1$ and $d = 45$, and $\varphi(7) = 6 = 2 \cdot 3$, $\varphi(13) = 12 = 4 \cdot 3$ give $o_1 = o_2 = 3$, $k_1 = 1$, $k_2 = 2$. Then $g = \gcd(45, 3)^2 = 9$ and $t = \min(1, 1, 2) = 1$, so the count is $g(1 + 2^{\omega \cdot 0}) = 9 \cdot 2 = 18 = 72/4$. The liars are the nine solutions of $a^{45} \equiv 1$, namely $1, 9, 16, 22, 29, 53, 74, 79, 81$, and the nine solutions of $a^{45} \equiv -1$, namely $10, 12, 17, 38, 62, 69, 75, 82, 90$. In the proof of the bound one quarter this is the case $\omega = 2$ with $\rho = 1$ and $\sigma = \sum k_i - \omega t = 3 - 2 = 1$, where the bound $2^{1-\omega}/(2^\sigma \rho) = 1/4$ is attained. The case $\sigma = 0$ and $\rho = 1$ is the one the proof excludes.

**Exercise 6.2-8.** Here $3277 = 29 \cdot 113$ and $3276 = 2^2 \cdot 819$, so $s = 2$ and $d = 819$. For the base $2$: $x = 2^{819} \equiv 128$, which is neither $1$ nor $3276$; one squaring gives $128^2 = 16384 = 5 \cdot 3277 - 1 \equiv -1 = 3276$. So the answer is "probably prime", and $3277$ is a strong pseudoprime to base $2$. For the base $3$: $x = 3^{819} \equiv 2564$, neither $1$ nor $3276$, and one squaring gives $2564^2 \equiv 434$, which is not $3276$. So the answer is "composite", and the base $3$ is a strong witness; in fact the chain $2564, 434, 1567$ ends at $3^{3276} \equiv 1567 \ne 1$, so it is also a Fermat witness.

### Section 6.3: Factoring algorithms

**Exercise 6.3-1.** Divide by $2, 3, 5$ and then by the numbers prime to $30$ up to $\lfloor \sqrt{1009} \rfloor = 31$. The divisors are $2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31$, which is $11$ divisions, and the next candidate $37$ has $37^2 = 1369 > 1009$. With $2$ and the odd numbers the divisors are $2, 3, 5, \dots, 31$, which is $1 + 15 = 16$ divisions; the extra ones are $9, 15, 21, 25, 27$. The number $1009$ is prime.

**Exercise 6.3-2.** Express the number of steps with the two factors and bound it with a square. The loop starts at $\lceil \sqrt n \rceil \ge \sqrt n$ and stops at $x = (p+q)/2$, so the number of steps is at most $(p+q)/2 - \sqrt{pq} + 1 = (\sqrt q - \sqrt p)^2/2 + 1$. Now $(\sqrt q - \sqrt p)^2 = (q - p)^2/(\sqrt q + \sqrt p)^2 \le (q-p)^2/(4p)$ because $(\sqrt q + \sqrt p)^2 \ge 4p$. Hence the number of steps is at most $(q-p)^2/(8p) + 1$. For $5959 = 59 \cdot 101$ the bound is $42^2/472 + 1 \approx 4.74$ and the number of steps is $3$; for $200819 = 409 \cdot 491$ the bound is $82^2/3272 + 1 \approx 3.06$ and the number of steps is $2$.

**Exercise 6.3-3.** A multiplier by $3$ makes the factors nearly equal. For $n = 3050207$ one has $1746^2 = 3048516 < n < 1747^2 = 3052009$, so the loop starts at $1747$. It stops at $x = (1009 + 3023)/2 = 2016$, after $2016 - 1747 + 1 = 270$ steps. For $3n = 9150621 = 3027 \cdot 3023$ the start is $3025$, since $3024^2 = 9144576 < 3n \le 3025^2 = 9150625$, and $3025^2 - 3n = 4 = 2^2$, so the first step succeeds with $3n = (3025 - 2)(3025 + 2) = 3023 \cdot 3027$. Then $\gcd(3023, n) = 3023$, and $3027 = 3 \cdot 1009$ gives $\gcd(3027, n) = 1009$, so $n = 1009 \cdot 3023$.

**Exercise 6.3-4.** The sequence is $x_i$ with $x_{i+1} = x_i^2 + 1$ and $y_i = x_{2i}$.

| $i$ | $x_i$ | $y_i$ | $\gcd(\lvert x_i - y_i \rvert, 1649)$ |
|---|---|---|---|
| 1 | 5 | 26 | 1 |
| 2 | 26 | 1557 | 1 |
| 3 | 677 | 580 | 97 |

At $i = 3$, $\lvert 677 - 580 \rvert = 97$, so the gcd is $97$ and $1649 = 17 \cdot 97$. Modulo $97$ one has $677 = 6 \cdot 97 + 95 \equiv 95$ and $580 = 5 \cdot 97 + 95 \equiv 95$, a collision, while modulo $17$ the values are $677 \equiv 14$ and $580 \equiv 2$, which differ.

**Exercise 6.3-5.** Bound the product from below by the sum, then count over a range of $k$. For numbers $a_i \in [0, 1]$ one has $\prod (1 - a_i) \ge 1 - \sum a_i$, by induction from $(1 - a)(1 - s) \ge 1 - a - s$ for $a, s \ge 0$. With $a_i = i/p$ this gives $P(T > k) \ge 1 - k(k+1)/(2p)$. Put $K = \lfloor \sqrt p \rfloor - 1$. For $0 \le k \le K$ one has $k(k+1) \le K(K+1) = (\lfloor \sqrt p \rfloor - 1)\lfloor \sqrt p \rfloor < p$, so $P(T > k) > 1/2$. Summing the $K + 1 = \lfloor \sqrt p \rfloor$ terms $k = 0, \dots, K$ gives $E[T] > \lfloor \sqrt p \rfloor / 2$. So no analysis in the model can give an expected cost below a constant times $\sqrt p$. For $p = 10007$ the bound is $50$ and the exact value is $125.04$.

**Exercise 6.3-6.** The method finds $p$ at the least $k$ for which the order of $a$ divides $k!$. The order of $2$ modulo $211$ is $210 = 2 \cdot 3 \cdot 5 \cdot 7$, and $7! = 5040 = 24 \cdot 210$ is a multiple of it, while $6! = 720$ is not, because $7 \nmid 720$. So at $k = 7$ the number $x - 1$ is divisible by $211$. The order of $2$ modulo $1013$ is $92 = 2^2 \cdot 23$, and $23 \mid k!$ needs $k \ge 23$; for $k = 23$, $92 \mid 23!$. So $1013$ would be found at $k = 23$ and not before, and as $211$ appears first at $k = 7$, the gcd at that step is $211$ alone.

**Exercise 6.3-7.** Count the sign choices modulo the two primes. Here $80^2 = 6400 = 3 \cdot 1649 + 1453$ and the four roots of $x^2 \equiv 1453 \pmod{1649}$ are $80$, $114$, $1535$ and $1569$, the last two being $-114$ and $-80$. The nontrivial ones are $\pm 114$: $\gcd(114 - 80, 1649) = \gcd(34, 1649) = 17$ and $\gcd(114 + 80, 1649) = \gcd(194, 1649) = 97$, so $1649 = 17 \cdot 97$. From the relations, $41^2 = 1681 \equiv 32 = 2^5$ and $43^2 = 1849 \equiv 200 = 2^3 \cdot 5^2$ have the same exponent parities of $2$ and $5$, namely $(1, 0)$, so their product is a square: $(41 \cdot 43)^2 \equiv 2^8 \cdot 5^2 = 80^2$. Here $41 \cdot 43 = 1763 \equiv 114$, which is the nontrivial root found above.

**Exercise 6.3-8.** Compute the three values, the parity vectors and the product. For $n = 4939$: $72^2 - n = 5184 - 4939 = 245 = 5 \cdot 7^2$, $75^2 - n = 5625 - 4939 = 686 = 2 \cdot 7^3$ and $103^2 - n = 10609 - 4939 = 5670 = 2 \cdot 3^4 \cdot 5 \cdot 7$. The parity vectors for $(2, 3, 5, 7)$ are $(0, 0, 1, 0)$, $(1, 0, 0, 1)$ and $(1, 0, 1, 1)$, and they add up to $(0, 0, 0, 0)$ over $\mathbb{F}_2$, and no two of them are equal. The product of the three values is $245 \cdot 686 \cdot 5670 = 2^2 \cdot 3^4 \cdot 5^2 \cdot 7^6 = 30870^2$. With $X = 72 \cdot 75 \cdot 103 = 556200 \equiv 3032 \pmod{4939}$ and $Y = 30870 \equiv 30870 - 6 \cdot 4939 = 1236$ one has $X^2 \equiv Y^2$. The gcds are $\gcd(X - 30870, 4939) = 449$ and $\gcd(X + 30870, 4939) = 11$, so $4939 = 11 \cdot 449$.
