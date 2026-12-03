---
title: Powers, orders and primitive roots
sources: [Sho09, GaGe13, Knu97b]
reads_with: [Sho09:2, GaGe13:5]
requires: [P1, P2.5, P6.1, P6.3, P6.4, P6.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Powers, orders and primitive roots

### Statement

The number $a^e \bmod n$ is wanted for exponents with hundreds of digits, so it cannot be computed by $e - 1$ multiplications, and it is needed in the cases where the answer has structure: Fermat's theorem says that the powers of $a$ modulo a prime return to $1$, and a primitive root is an element whose powers run through all the units. This section gives the fast method, proves the theorems of Fermat and Euler once more by a proof that needs no group theory, determines exactly which moduli have a primitive root, treats the inverse problem of finding $e$ from $a^e$, and lifts a root from modulo $p$ to modulo $p^k$.

The fast method rests on the binary form of the exponent. If $e = 2e' + c$ with $c \in \{0, 1\}$, then $a^e = (a^{e'})^2 a^c$, so $a^e$ comes from $a^{e'}$ by one squaring and at most one multiplication. This halves the exponent at each step.

**Algorithm P6.5.41 (fast powering).** The input is a residue $a$, an integer $e \ge 0$ and a modulus $n$. The output is $a^e \bmod n$.

```text
power(a, e, n):
    r := 1
    b := a mod n
    while e > 0:
        if e is odd: r := (r * b) mod n
        e := e div 2
        if e > 0: b := (b * b) mod n
    return r
```

Lean: Mathlib defines the binary method in any monoid as `npowBinRec`, and `npowRec_eq_npowBinRec` says that it agrees with the power defined by $a^{n+1} = a^n a$ (proved in Mathlib).

**Proposition P6.5.42 (correctness and cost of fast powering).** The algorithm returns $a^e \bmod n$. For $e \ge 1$ it makes exactly $\lfloor \log_2 e \rfloor$ squarings and as many multiplications of $r$ as there are $1$ bits in the binary form of $e$.

Lean: no statement of the count in the project (not yet stated). The two identities behind the invariant are `pow_mul` and `pow_succ` (proved in Mathlib).

*Proof.* The invariant is $r \, b^{e} \equiv a^{e_0} \pmod n$, where $e_0$ is the input exponent and $e$ is the current one. At the start $r = 1$, $b = a$ and $e = e_0$. At a pass with $e$ odd, $r b^e = (rb) (b^2)^{(e-1)/2}$, and with $e$ even, $r b^e = r (b^2)^{e/2}$, so the invariant holds after the pass with the new $r$, $b^2$ and the new $e = \lfloor e/2 \rfloor$. At the end $e = 0$ and $r \equiv a^{e_0}$. The exponent has $\lfloor \log_2 e_0 \rfloor + 1$ binary digits, and the loop runs once for each; each pass but the last squares $b$, and each pass with a digit $1$ multiplies $r$. $\square$

**Example P6.5.43 ($13^{45} \bmod 101$).** The binary form $45 = 101101_2$ has four $1$ bits and the loop makes five squarings, so at most $9$ products instead of $44$. The table gives $(e, b, r)$ at the start of each pass.

| pass | $e$ | $b$ | $r$ |
|---|---|---|---|
| 1 | 45 | 13 | 1 |
| 2 | 22 | 68 | 13 |
| 3 | 11 | 79 | 13 |
| 4 | 5 | 80 | 17 |
| 5 | 2 | 37 | 47 |
| 6 | 1 | 56 | 47 |

The values of $b$ are $13^{2^j}$: $13^2 = 169 \equiv 68$, $68^2 = 4624 \equiv 79$. In the last pass $r = 47 \cdot 56 = 2632 = 26 \cdot 101 + 6$, so $13^{45} \equiv 6 \pmod{101}$.

**Example P6.5.44 (the saving).** For an exponent of $1000$ bits the algorithm makes $999$ squarings and, on average, about $500$ further multiplications. A loop of repeated multiplication would need about $2^{1000}$ products.

The theorems of Fermat and Euler say where the powers of $a$ come back to $1$. Theorem P6.1.52 proved them from Lagrange's theorem. The following proof uses nothing but the cancellation of units: multiplication by a unit permutes the units, so the product of all of them does not change when each is multiplied by $a$.

**Theorem P6.5.45 (Euler and Fermat).** Let $n \ge 2$ and $\gcd(a, n) = 1$. Then $a^{\varphi(n)} \equiv 1 \pmod n$. If $p$ is a prime, then $a^{p-1} \equiv 1 \pmod p$ for $p \nmid a$ and $a^p \equiv a \pmod p$ for all $a$.

Lean: `ZMod.pow_totient`, `Nat.ModEq.pow_totient` and `ZMod.pow_card_sub_one_eq_one` (proved in Mathlib).

*Proof.* Let $u_1, \dots, u_\varphi$ be the $\varphi = \varphi(n)$ units modulo $n$. The map $x \mapsto ax$ sends units to units, since a product of units is a unit (Chapter 3), and the map is injective, since $ax \equiv ax'$ gives $x \equiv x'$ after multiplying by the inverse of $a$. So it permutes the units, and the products agree: $\prod (a u_i) \equiv \prod u_i$. Hence $a^{\varphi} U \equiv U$ with $U = \prod u_i$, and $U$ is a unit, so $a^\varphi \equiv 1$. For a prime $p$, $\varphi(p) = p - 1$, since $1, \dots, p - 1$ are all prime to $p$. For $p \mid a$ both sides of $a^p \equiv a$ are $0$, and otherwise multiply $a^{p-1} \equiv 1$ by $a$. $\square$

**Example P6.5.46 (the last two digits of $3^{2026}$).** The question is $3^{2026} \bmod 100$. Here $\varphi(100) = 40$ and $2026 = 50 \cdot 40 + 26$, so Euler's theorem cuts the exponent to $26$. Squaring finishes the work: $3^5 = 243 \equiv 43$, $3^{10} \equiv 43^2 = 1849 \equiv 49$ and $3^{20} \equiv 49^2 = 2401 \equiv 1$. The last value shows that $3^{20}$ is already $1$, so $3^{26} \equiv 3^6 = 729 \equiv 29$, and $3^{2026}$ ends in the digits $29$. The theorem reduced the exponent, but the exponent $20$ that the computation found does better than $\varphi(100) = 40$.

**Example P6.5.47 (the exponent $\varphi(n)$ is not the least).** As the last example showed, $\varphi(n)$ is only an exponent that works, not the least one. Modulo $15$ every unit satisfies $a^4 \equiv 1$, since $\varphi(15) = 8$ and the orders are $1, 2, 4$; modulo $p = 7$, the element $2$ has order $3$, a proper divisor of $6$.

Now the structure. The group of units modulo $n$ is cyclic exactly when $n$ has a primitive root, and the next theorems say which $n$ these are. Start with a prime. Theorem P6.3.64 showed that a finite subgroup of the nonzero elements of a field is cyclic, so primitive roots modulo a prime exist; what is useful here is a test that avoids computing every order.

**Theorem P6.5.48 (primitive roots modulo a prime).** Let $p$ be a prime. Then there are exactly $\varphi(p - 1)$ primitive roots modulo $p$. An element $g$ prime to $p$ is a primitive root if and only if $g^{(p-1)/q} \not\equiv 1 \pmod p$ for each prime divisor $q$ of $p - 1$.

Lean: `ZMod.isCyclic_units_prime` and `IsCyclic.card_orderOf_eq_totient` (proved in Mathlib).

*Proof.* The group $(\mathbb{Z}/p)^{\times}$ is the group of nonzero elements of the field $\mathbb{Z}/p$, so it is cyclic of order $p - 1$ by Theorem P6.3.64, and a cyclic group of order $n$ has $\varphi(n)$ generators by Corollary P6.1.71. For the test, the order $d$ of $g$ divides $p - 1$ by Corollary P6.1.49. If $d < p - 1$, then $(p-1)/d > 1$ has a prime factor $q$, and then $d$ divides $(p-1)/q$, so $g^{(p-1)/q} = 1$ by Lemma P6.1.48. Conversely if $g^{(p-1)/q} = 1$ for some prime $q \mid p - 1$, then $d \mid (p-1)/q$ by the same lemma, so $d < p - 1$. $\square$

**Example P6.5.49 (the primitive roots of the primes up to 17).** The primitive roots are $2$ for $p = 3$, $2, 3$ for $5$, $3, 5$ for $7$, $2, 6, 7, 8$ for $11$, $2, 6, 7, 11$ for $13$, and $3, 5, 6, 7, 10, 11, 12, 14$ for $17$, in agreement with $\varphi(2), \varphi(4), \varphi(6), \varphi(10), \varphi(12), \varphi(16) = 1, 2, 2, 4, 4, 8$.

**Example P6.5.50 (the test for $p = 31$).** Here $p - 1 = 30 = 2 \cdot 3 \cdot 5$, so three powers decide: $3^{15} \equiv 30$, $3^{10} \equiv 25$, $3^6 \equiv 16$, none is $1$, so $3$ is a primitive root modulo $31$. For $g = 2$: $2^5 = 32 \equiv 1$, so $2$ has order $5$, and the test fails already at the exponents $10$ and $15$, where $2^{10} \equiv 2^{15} \equiv 1$.

Prime powers need a new tool, because $(\mathbb{Z}/p^e)^{\times}$ has order $p^{e-1}(p-1)$ and the part $p^{e-1}$ must be accounted for. The elements $1 + p u$ form a subgroup of that order, and raising to the $p$th power increases the power of $p$ in $a - 1$ by exactly one.

**Lemma P6.5.51 (lifting the exponent).** Let $p$ be a prime, $k \ge 1$ and $a = 1 + p^k u$ with $p \nmid u$. If $p$ is odd, or if $p = 2$ and $k \ge 2$, then $a^p = 1 + p^{k+1} u'$ with $p \nmid u'$. Consequently $a^{p^j} = 1 + p^{k+j} u_j$ with $p \nmid u_j$ for $j \ge 0$.

Lean: `ZMod.orderOf_one_add_mul_prime_pow` and `ZMod.orderOf_one_add_mul_prime` state the resulting orders (proved in Mathlib).

*Proof.* The binomial theorem gives $a^p = 1 + p^{k+1} u + \sum_{i=2}^{p} \binom{p}{i} p^{ik} u^i$, and it is enough to show that every term of the sum is divisible by $p^{k+2}$. Let $p$ be odd. For $2 \le i \le p - 1$ the binomial coefficient is divisible by $p$, so the term is divisible by $p^{ik+1}$, and $ik + 1 \ge 2k + 1 \ge k + 2$ since $k \ge 1$. For $i = p$ the term is divisible by $p^{pk}$, and $pk \ge 3k \ge k + 2$. Let $p = 2$ and $k \ge 2$. The only term is $2^{2k} u^2$, and $2k \ge k + 2$. So $a^p \equiv 1 + p^{k+1} u \pmod{p^{k+2}}$, that is $a^p = 1 + p^{k+1} u'$ with $u' \equiv u \pmod p$, so $p \nmid u'$. The statement for $a^{p^j}$ follows by induction on $j$, since the hypotheses are preserved. $\square$

**Example P6.5.52 (the lemma at $p = 3$).** $a = 4 = 1 + 3 \cdot 1$: $4^3 = 64 = 1 + 3^2 \cdot 7$ and $4^9 = 262144 = 1 + 3^3 \cdot 9709$, with $3 \nmid 7$ and $3 \nmid 9709$.

**Example P6.5.53 (the failure at $p = 2$, $k = 1$).** $a = 3 = 1 + 2 \cdot 1$ has $a^2 = 9 = 1 + 2^3$, so the exponent rose by two instead of one: $v_2(a^2 - 1) = 3$ while the lemma would give $2$. The hypothesis $k \ge 2$ for $p = 2$ is needed.

The lemma computes the order of every element $a = 1 + p^k u$ that satisfies its hypotheses. Modulo $p^e$ the power $a^{p^{\max(e-k,\,0)}}$ is $1$, so the order of $a$ divides a power of $p$ and is itself a power $p^j$ (Lemma P6.1.48); and $a^{p^j} \equiv 1 \pmod{p^e}$ exactly when $k + j \ge e$. So the order of $a$ modulo $p^e$ is $p^{\max(e-k,\,0)}$. For $p = 2$ this covers the units $a \equiv 1 \pmod 4$, which make up half of the units modulo $2^e$.

**Theorem P6.5.54 (primitive roots modulo odd prime powers).** Let $p$ be an odd prime and $g$ a primitive root modulo $p$. If $g^{p-1} \not\equiv 1 \pmod{p^2}$, then $g$ is a primitive root modulo $p^e$ for every $e \ge 1$. Of $g$ and $g + p$ at least one satisfies this condition. So each power of an odd prime has a primitive root, the group $(\mathbb{Z}/p^e)^{\times}$ is cyclic, and so is $(\mathbb{Z}/2p^e)^{\times}$.

Lean: `ZMod.isCyclic_units_of_prime_pow` (proved in Mathlib).

The proof has three steps: the order of $g$ modulo $p^e$ is a multiple of $p - 1$, it divides $\varphi(p^e) = p^{e-1}(p-1)$, and the extra factor $p^{e-1}$ is forced by the lemma. *Proof.* Let $d$ be the order of $g$ modulo $p^e$. Since $g^d \equiv 1 \pmod{p^e}$ it is $1$ modulo $p$, so $p - 1 \mid d$ because $g$ has order $p - 1$ modulo $p$ (Lemma P6.1.48). By Corollary P6.1.49, $d \mid \varphi(p^e) = p^{e-1}(p-1)$. So $d = (p-1) p^j$ with $0 \le j \le e - 1$. Put $h = g^{p-1} = 1 + p u$. The hypothesis says $p \nmid u$. By the lemma with $k = 1$, $h^{p^j} = 1 + p^{j+1} u_j$ with $p \nmid u_j$. Now $g^d = h^{p^j} \equiv 1 \pmod{p^e}$ means $j + 1 \ge e$. So $j = e - 1$ and $d = \varphi(p^e)$. For the second claim, write $g^{p-1} = 1 + p u$. If $p \mid u$ then, by the binomial theorem, $(g + p)^{p-1} \equiv g^{p-1} + (p-1) g^{p-2} p \pmod{p^2}$, so $(g+p)^{p-1} \equiv 1 + p (u + (p-1) g^{p-2}) \pmod {p^2}$ with $p \mid u$, and $p \nmid (p-1) g^{p-2}$. So $(g + p)^{p-1} \not\equiv 1 \pmod{p^2}$, and $g + p$ is also a primitive root modulo $p$ since it is congruent to $g$. For the last claim, $(\mathbb{Z}/2p^e)^{\times} \cong (\mathbb{Z}/2)^{\times} \times (\mathbb{Z}/p^e)^{\times}$ by the Chinese remainder theorem, and the first factor has one element. $\square$

**Example P6.5.55 (modulo $7^e$ and $5^e$).** $g = 3$ is a primitive root modulo $7$, and $3^6 = 729 = 14 \cdot 49 + 43$, so $3^6 \not\equiv 1 \pmod{49}$. So $3$ is a primitive root modulo $7^e$ for all $e$; indeed $\operatorname{ord}_{49}(3) = 42$ and $\operatorname{ord}_{343}(3) = 294 = \varphi(343)$. Likewise $2$ is a primitive root modulo $5^e$: $2^4 = 16 \not\equiv 1 \pmod{25}$, and $\operatorname{ord}_{125}(2) = 100$.

**Example P6.5.56 (the exceptional case).** For $p = 29$ the element $g = 14$ is a primitive root with $14^{28} \equiv 1 \pmod{29^2}$, so it fails the condition, and the order of $14$ modulo $841$ is $28$, not $\varphi(841) = 812$. Then $14 + 29 = 43$ has $43^{28} \not\equiv 1 \pmod{841}$ and is a primitive root modulo every power of $29$. The primes $37$ with $g = 18$ and $43$ with $g = 19$ are two more such cases.

The case of $2^e$ is different, and the group is not cyclic for $e \ge 3$. It is generated by two elements, $-1$ and $5$.

**Theorem P6.5.57 (the units modulo $2^e$).** The groups $(\mathbb{Z}/2)^{\times}$ and $(\mathbb{Z}/4)^{\times}$ are cyclic, of orders $1$ and $2$. For $e \ge 3$ the element $5$ has order $2^{e-2}$ modulo $2^e$, each unit is $\pm 5^j$ for exactly one choice of the sign $\pm$ and one $j$ with $0 \le j < 2^{e-2}$, and the group is not cyclic. For $e \ge 4$, the units of order $2^{e-2}$ are exactly the residues $a \equiv 3$ or $5 \pmod 8$.

Lean: `ZMod.orderOf_five`, `ZMod.isCyclic_units_two_pow_iff` and `ZMod.not_isCyclic_units_eight` (proved in Mathlib).

*Proof.* The first sentence is direct: $\varphi(2) = 1$ and $\varphi(4) = 2$, with units $1$ and $\{1, 3\}$. Let $e \ge 3$. Write $5 = 1 + 2^2 \cdot 1$, so the lemma with $p = 2$, $k = 2$ gives $5^{2^j} = 1 + 2^{2+j} u_j$ with $u_j$ odd. This is $1$ modulo $2^e$ exactly when $2 + j \ge e$, so the order of $5$ modulo $2^e$ is $2^{e-2}$. The elements $5^j$ for $0 \le j < 2^{e-2}$ are distinct, and all are $1$ modulo $4$. The elements $-5^j$ are distinct from each other and are $3$ modulo $4$. So the $2^{e-1}$ residues $\pm 5^j$ are all different, and there are $\varphi(2^e) = 2^{e-1}$ units, so they are all of them, each in exactly one way. The group is not cyclic: every element satisfies $x^{2^{e-2}} = 1$, since $(\pm 5^j)^{2^{e-2}} = (\pm 1)^{2^{e-2}} (5^{2^{e-2}})^j = 1$ with $2^{e-2}$ even for $e \ge 3$. So every order divides $2^{e-2}$ (Lemma P6.1.48), no element has the order $2^{e-1}$ of the group, and no element generates it. Finally let $e \ge 4$ and $a = \epsilon 5^j$. For $\epsilon = +1$ the order is $2^{e-2}/\gcd(2^{e-2}, j)$ by Proposition P6.1.68, and it is $2^{e-2}$ exactly when $j$ is odd. For $\epsilon = -1$, $a^{2^{e-2}} = 1$ and $a^{2^{e-3}} = (-1)^{2^{e-3}} 5^{j 2^{e-3}} = 5^{j2^{e-3}}$ because $2^{e-3}$ is even for $e \ge 4$; this is $1$ exactly when $2^{e-2} \mid j 2^{e-3}$, that is when $j$ is even. So again the order is $2^{e-2}$ exactly when $j$ is odd. Now $5^j \equiv 5 \pmod 8$ for odd $j$ and $\equiv 1$ for even $j$, as $25 \equiv 1$; and $-5^j \equiv 3$ or $7$. So the units of the maximal order are those $\equiv 5$ or $3 \pmod 8$. $\square$

**Example P6.5.58 (modulo $32$).** The units $1, 3, 5, \dots, 31$ have the orders $1, 8, 8, 4, 4, 8, 8, 2, 2, 8, 8, 4, 4, 8, 8, 2$. The elements of order $8 = 2^{5-2}$ are $3, 5, 11, 13, 19, 21, 27, 29$, all $\equiv 3$ or $5 \pmod 8$. The powers of $5$ are $1, 5, 25, 29, 17, 21, 9, 13$, and the negatives $31, 27, 7, 3, 15, 11, 23, 19$ fill the other half.

**Example P6.5.59 (modulo $16$).** The orders of $1, 3, 5, \dots, 15$ are $1, 4, 4, 2, 2, 4, 4, 2$; the group has exponent $4 < 8$, so it is not cyclic. The element $5$ has order $4$, and $-1 = 15$ has order $2$.

Section 3.2.1.2 of TAOCP asks for the maximal period of $x_{k+1} = a x_k \bmod m$. If the seed $x_0$ is a unit, then $x_k = a^k x_0$ returns to $x_0$ exactly when $a^k \equiv 1$, so the period is the order of $a$ (Lemma P6.1.48). The previous two theorems give its maximum for a prime power: it is $\varphi(m)$ when $m$ has a primitive root, namely $p - 1$ for an odd prime and $p^{e-1}(p-1)$ for its powers, and $2^{e-2}$ for $m = 2^e$ with $e \ge 4$, reached exactly by $a \equiv 3$ or $5 \pmod 8$.

The final step determines all moduli. A product of two coprime moduli greater than $2$ never has a primitive root, because each unit group has even order, and an element of the product has an order that divides the lcm of the orders in the factors.

**Theorem P6.5.60 (the moduli with a primitive root).** The integer $n \ge 2$ has a primitive root if and only if $n = 2$, $n = 4$, $n = p^e$ or $n = 2p^e$ with $p$ an odd prime and $e \ge 1$. Then there are exactly $\varphi(\varphi(n))$ primitive roots modulo $n$.

Lean: `ZMod.isCyclic_units_iff` (proved in Mathlib).

*Proof.* The listed moduli have cyclic unit groups by the theorems above, and the number of generators of a cyclic group of order $\varphi(n)$ is $\varphi(\varphi(n))$ by Corollary P6.1.71. Conversely, suppose $n$ is not in the list. Then either $n = 2^e$ with $e \ge 3$, which is excluded by the previous theorem, or $n = n_1 n_2$ with $n_1, n_2 > 2$ coprime. The latter holds for the remaining $n$: if $n$ has an odd prime factor $p$ and is not of the form $p^e$ or $2p^e$, write $n = p^e m$ with $m$ prime to $p$, $m > 2$, and $n_1 = p^e$, $n_2 = m$; and if $n$ has no odd prime factor it is $2^e$. For $m > 2$ the number $\varphi(m)$ is even: the units modulo $m$ pair as $a \leftrightarrow m - a$, and $a \ne m - a$, because $2a \equiv 0$ would give $2 \equiv 0$ after multiplying by $a^{-1}$, contrary to $m > 2$. By the corollary on units in Section 5.2, $(\mathbb{Z}/n)^{\times} \cong (\mathbb{Z}/n_1)^{\times} \times (\mathbb{Z}/n_2)^{\times}$. By Euler's theorem in each factor, each element $(x, y)$ satisfies $(x, y)^{L} = 1$ with $L = \operatorname{lcm}(\varphi(n_1), \varphi(n_2))$, and since both numbers are even, $L \le \varphi(n_1)\varphi(n_2)/2 < \varphi(n)$. So no element has order $\varphi(n)$. $\square$

**Example P6.5.61 (the table of moduli up to $30$).** The moduli up to $30$ that have a primitive root are $2, 3, 4, 5, 6, 7, 9, 10, 11, 13, 14, 17, 18, 19, 22, 23, 25, 26, 27, 29$; the others, $8, 12, 15, 16, 20, 21, 24, 28, 30$, have none. The modulus $35 = 5 \cdot 7$ has the unit group of order $24$ and the largest order of an element is $12$.

**Example P6.5.62 (counting the primitive roots).** Modulo $25$ there are $\varphi(20) = 8$: $2, 3, 8, 12, 13, 17, 22, 23$. Modulo $18$ there are $\varphi(6) = 2$: $5$ and $11$.

### Proof

The structure of the units is settled, and two procedures remain, each with its proof: one undoes fast powering, and one lifts a root from modulo $p$ to modulo $p^k$. Given $g$ and $h$ in $(\mathbb{Z}/p)^{\times}$ with $g$ a primitive root, the discrete logarithm of $h$ is the exponent $x$ with $g^x = h$. Fast powering computes $h$ from $x$ in about $\log_2 x$ products, but no comparably fast method is known for the way back.

**Definition P6.5.63 (index, discrete logarithm).** Let $g$ be a primitive root modulo $n$. For a unit $h$ the index $\operatorname{ind}_g(h)$ is the integer $x$ with $0 \le x < \varphi(n)$ and $g^x \equiv h \pmod n$.

**Example P6.5.64 (indices modulo $17$ to the base $3$).** The indices of $1, 2, \dots, 16$ are $0, 14, 1, 12, 5, 15, 11, 10, 2, 3, 7, 13, 4, 9, 6, 8$. For example $3^{14} \equiv 2$, because $3^{8} \equiv 16 \equiv -1$ and $3^6 = 729 \equiv 15$, so $3^{14} \equiv -15 \equiv 2$.

**Example P6.5.65 (the logarithm in use).** Indices turn products into sums modulo $\varphi(n)$, as the next proposition says. To find $5 \cdot 7 \bmod 17$, add $5 + 11 = 16 \equiv 0$ and read off $g^0 = 1$ in the table. Indeed $35 = 2 \cdot 17 + 1$.

**Proposition P6.5.66 (rules of the index).** For units $a, b$ modulo $n$ and a primitive root $g$: $\operatorname{ind}(ab) \equiv \operatorname{ind}(a) + \operatorname{ind}(b)$ and $\operatorname{ind}(a^k) \equiv k \operatorname{ind}(a)$ modulo $\varphi(n)$; $g^x \equiv g^y$ if and only if $x \equiv y \pmod{\varphi(n)}$.

Lean: no statement in the project (not yet stated).

*Proof.* The last statement holds because $g$ has order $\varphi(n)$, by Lemma P6.1.48. The first two follow from it: $g^{\operatorname{ind} a + \operatorname{ind} b} = g^{\operatorname{ind} a} g^{\operatorname{ind} b} = ab = g^{\operatorname{ind}(ab)}$, and $g^{k \operatorname{ind} a} = (g^{\operatorname{ind} a})^k = a^k = g^{\operatorname{ind}(a^k)}$. $\square$

Trying $x = 0, 1, 2, \dots$ in turn costs up to $N$ products for an element $g$ of order $N$. Shanks's method trades memory for time and needs only about $\sqrt N$. Write $x = im + j$ with $m = \lceil \sqrt{N} \rceil$ for the order $N$. Then $g^{im + j} = h$ means $h (g^{-m})^i = g^j$, so tabulate the $m$ values $g^j$ and compute $h (g^{-m})^i$ until one is found in the table.

**Algorithm P6.5.67 (baby-step giant-step).** The input is $g$ of order $N$ modulo a prime $p$ and $h$ in $\langle g \rangle$. The output is $x$ with $0 \le x < N$ and $g^x \equiv h$.

```text
bsgs(g, h, p, N):
    m := ceil(sqrt(N))
    table := {g^j mod p -> j : 0 <= j < m}      # baby steps
    c := inverse of g^m modulo p
    y := h
    for i := 0 to m - 1:
        if y is in table: return i*m + table[y]
        y := (y * c) mod p                       # giant step
```

Lean: no statement in the project (not yet stated).

**Proposition P6.5.68 (baby-step giant-step).** The algorithm is correct and uses at most $m$ table entries and $2m$ multiplications, so $O(\sqrt N)$, besides one inversion.

Lean: no statement in the project (not yet stated).

*Proof.* The exponent $x \in [0, N)$ with $g^x = h$ has the form $im + j$ with $0 \le j < m$ and $0 \le i < m$, since $m^2 \ge N$. At the pass $i$, $y = h c^i = g^{x - im} = g^{j}$ and so $y$ is in the table. If a hit occurs earlier, at $i' < i$ with $y = g^{j'}$, then $h = g^{i'm + j'}$ is also correct, and $i'm + j' < (i' + 1)m \le im \le x < N$, so the answer lies in $[0, N)$. The table is well defined because $m \le N$, so the powers $g^j$ with $0 \le j < m$ are distinct. The table and $g^m$ take $m$ multiplications, and each pass one more. $\square$

**Example P6.5.69 ($2^x \equiv 57 \pmod{101}$).** The element $2$ is a primitive root modulo $101$ with $N = 100$, so $m = 10$. The baby steps $g^j$ for $j = 0, \dots, 9$ are $1, 2, 4, 8, 16, 32, 64, 27, 54, 7$. The inverse of $2^{10} = 1024 \equiv 14$ is $c = 65$ (since $14 \cdot 65 = 910 = 9 \cdot 101 + 1$). The giant steps give $y = 57, 69, 41, 39, 10, 44, 32$ for $i = 0, \dots, 6$, and $32 = g^5$ appears at $i = 6$. So $x = 6 \cdot 10 + 5 = 65$, and indeed $2^{65} \equiv 57 \pmod{101}$.

The last topic is the extension of a solution from modulo $p$ to modulo $p^k$. A root $a$ of an integer polynomial $f$ modulo $p$ is the first digit of a $p$-adic root, and each further digit is determined when the derivative does not vanish. The theorem below describes one lifting step and also the quadratic one that doubles the number of digits.

**Theorem P6.5.70 (Hensel's lifting).** Let $f \in \mathbb{Z}[x]$, let $p$ be a prime, $k \ge 1$, and let $a$ satisfy $f(a) \equiv 0 \pmod{p^k}$ and $p \nmid f'(a)$. Then there is exactly one residue class $a'$ modulo $p^{k+1}$ with $a' \equiv a \pmod{p^k}$ and $f(a') \equiv 0 \pmod{p^{k+1}}$, namely $a' = a - f(a) f'(a)^{-1} \bmod p^{k+1}$, with the inverse taken modulo $p$ or modulo $p^{k+1}$ (both give the same class, because $p^k \mid f(a)$). Also $p \nmid f'(a')$, and the Newton step $a'' = a - f(a) f'(a)^{-1}$ with the inverse taken modulo $p^{2k}$ satisfies $f(a'') \equiv 0 \pmod{p^{2k}}$ and $a'' \equiv a \pmod{p^k}$.

Lean: Mathlib states Hensel's lemma for $p$-adic integers as `hensels_lemma`, and for Henselian rings in `Mathlib/RingTheory/Henselian.lean` (proved in Mathlib); the congruence form above is not stated in the project.

The reason is the Taylor expansion, which holds for every polynomial with integer coefficients, with no analysis: $f(a + t) = f(a) + t f'(a) + t^2 g_a(t)$ for a polynomial $g_a$ with integer coefficients that depends on $a$. *Proof.* The expansion holds for $f = x^i$ by the binomial theorem, $(a + t)^i = a^i + i a^{i-1} t + t^2 \sum_{l \ge 2} \binom{i}{l} a^{i-l} t^{l-2}$, and it extends to $f$ by linearity. Let $a' = a + t p^k$. Then $f(a') = f(a) + t p^k f'(a) + t^2 p^{2k} g_a(t p^k)$, and modulo $p^{k+1}$ the last term vanishes as $2k \ge k + 1$. Dividing the congruence by $p^k$, the condition $f(a') \equiv 0 \pmod{p^{k+1}}$ is $f(a)/p^k + t f'(a) \equiv 0 \pmod p$, which has exactly one solution $t$ modulo $p$ because $f'(a)$ is a unit modulo $p$. So the lift is unique and $a' = a + t p^k$ with $t = -(f(a)/p^k) f'(a)^{-1}$, which is the formula. The derivative satisfies $f'(a') \equiv f'(a) \pmod p$, since $f'(a + s) - f'(a)$ is a multiple of $s$ for a polynomial with integer coefficients. For the Newton step put $a'' = a + h$ with $h = -f(a) f'(a)^{-1}$ computed modulo $p^{2k}$, so $p^k \mid h$. Then $f(a + h) = f(a) + h f'(a) + h^2 g_a(h) \equiv f(a) - f(a) + 0 \pmod{p^{2k}}$ because $h f'(a) \equiv -f(a)$ and $p^{2k} \mid h^2$. $\square$

**Example P6.5.71 (the square root of $2$ modulo $7^k$).** Let $f = x^2 - 2$, with the root $3$ modulo $7$ since $9 = 7 + 2$, and $f'(3) = 6$ with the inverse $6$ modulo $7$. The linear steps give $3 \to 10 \pmod{49} \to 108 \pmod{343} \to 2166 \pmod{2401}$, and $10^2 - 2 = 98 = 2 \cdot 49$, $108^2 - 2 = 11662 = 34 \cdot 343$ and $2166^2 - 2 = 4691554 = 1954 \cdot 2401$. The Newton step reaches the same classes faster: from $3$ modulo $7$ to $10$ modulo $49$, then from $10$ modulo $49$ to $2166$ modulo $2401 = 49^2$, with $f'(10) = 20$. The other root, $-a$, is lifted in the same way.

**Example P6.5.72 (the lifting fails when $p \mid f'(a)$).** For $f = x^2 - 7$ the root $a = 0$ of $f$ modulo $7$ has $f'(0) = 0$, and $x^2 \equiv 7 \pmod{49}$ has no solution at all, since $x$ would be divisible by $7$ and then $x^2$ by $49$. For $f = x^2 - 17$ and $p = 2$ the derivative $2x$ is always even: the roots modulo $8, 16, 32, 64$ are $\{1, 3, 5, 7\}$, $\{1, 7, 9, 15\}$, $\{7, 9, 23, 25\}$ and $\{9, 23, 41, 55\}$, so the number of solutions is four and the roots do not lift one for one.

The inverse of a unit $a$ modulo $p^k$ is the root of $f = ax - 1$, but the Newton step for this $f$ needs $f'(x)^{-1} = a^{-1}$, the very number sought. The iteration $x \mapsto x(2 - ax)$ of Section 5.1 is the Newton step $x - (ax - 1) \cdot x$ with $a^{-1}$ replaced by its current approximation $x$; the error is still squared at each step, as Theorem P6.5.16 and Exercise 8 of Section 5.1 show.

### Examples

**Example P6.5.73 (the order of $2$ modulo $2^e - 1$).** Modulo $n = 2^e - 1$ the power $2^e = n + 1 \equiv 1$, and no smaller power is $1$ because $2^j < n$ for $j < e$ and $j \ge 1$. So $\operatorname{ord}_{n}(2) = e$ for $e \ge 2$, and $e \mid \varphi(2^e - 1)$ by Lagrange. For $e = 5$, $\varphi(31) = 30$ and $5 \mid 30$.

**Example P6.5.74 (cubic residues modulo $19$).** The group of units modulo $19$ is cyclic of order $18$ with the primitive root $2$, so $x^3 \equiv 1$ has exactly $\gcd(3, 18) = 3$ solutions, $1, 7, 11$, and the cubes are the $6$ elements $2^{3j}$, namely $1, 8, 7, 18, 11, 12$. The map $x \mapsto x^3$ has kernel of size $3$ and image of size $18/3 = 6$.

### Exercises

Exercises 1 to 3 are computations with powers and orders, and Exercises 4 and 5 use the structure theorems on particular moduli. Exercises 6 to 8 test the proofs of the section. Exercise 9 applies the section to the period of a generator, and Exercises 10 to 12 are about the logarithm and about lifting.

1. [10] Compute $7^{222} \bmod 11$ and $3^{1000} \bmod 13$ using the theorem of Fermat, and $2^{45} \bmod 101$ by fast powering, giving the table.
2. [15] Find the orders of $2, 3, 5, 7$ modulo $19$ and list the primitive roots modulo $19$.
3. [M20] Find a primitive root modulo $23$ with the test of the theorem, and give the indices of $2$ and $3$ to that base.
4. [M22] Show that $3$ is a primitive root modulo $49$ and modulo $98$. Which of $2, 3, 5$ is a primitive root modulo $121$?
5. [M22] Which of the moduli $45, 50, 54, 63, 64, 81, 98, 100$ have a primitive root? Find $\varphi(\varphi(n))$ when they do.
6. [M25] Prove that $\sum_{d \mid n} \varphi(d) = n$ by counting the fractions $k/n$ for $1 \le k \le n$ by their lowest terms, and deduce a second proof of the number of elements of each order in a cyclic group.
7. [M25] Let $g$ be a primitive root modulo a prime $p > 2$. Prove that $g^{(p-1)/2} \equiv -1$, and that $g$ is a quadratic non-residue, that is, $x^2 \equiv g$ has no solution. Prove that the product of all primitive roots modulo $p$ is $1$ modulo $p$ when $p > 3$.
8. [M25] Prove Wilson's theorem, $(p - 1)! \equiv -1 \pmod p$, by pairing each element of $(\mathbb{Z}/p)^{\times}$ with its inverse, and by a second proof with a primitive root.
9. [M25] A multiplicative congruential generator has $m = 2^{32}$ and the multiplier $a = 69069$. Show that the period from an odd seed is $2^{30}$, using $69069 \bmod 8$ and the theorem on the units modulo $2^e$.
10. [M25] Run baby-step giant-step to solve $3^x \equiv 13 \pmod{17}$ (with $m = 4$) and $5^x \equiv 8 \pmod{23}$ (with $m = 5$), checking the first with the table of indices.
11. [M28] Prove that for $e \ge 1$ and an odd prime $p$ the congruence $x^2 \equiv 1 \pmod{p^e}$ has $2$ solutions, that it has $4$ solutions modulo $2^e$ for $e \ge 3$, and use the theorem of Chinese remainders to count the solutions modulo $n$ in terms of the number of prime factors.
12. [M30] Lift the root $x = 1$ of $x^3 + x + 1 \equiv 0 \pmod 3$ to a root modulo $3^4$ by the linear step and by Newton's step, and show that the root is unique. Then list the roots of $x^2 \equiv 1 \pmod{2^k}$ for $k = 3, 4, 5$ and explain why the theorem does not apply.

### Lean

Mathlib has Euler's and Fermat's theorems for units of `ZMod n` and for natural numbers, the cyclicity of the units of a finite field, and a complete treatment of the units modulo $n$: `ZMod.isCyclic_units_iff` says that $(\mathbb{Z}/n)^{\times}$ is cyclic exactly for the moduli of the theorem above, and the files around it have the order of $5$ modulo $2^e$ and the orders of $1 + p^k a$. Hensel's lemma is proved for $p$-adic integers, from which the lifting of roots in the form of congruences follows by reduction modulo $p^k$. Mathlib defines the power in a monoid by $a^{n+1} = a^n a$ and proves that the binary method `npowBinRec` gives the same result, which is the correctness of fast powering; the count of squarings is not stated, and neither is baby-step giant-step.

### Notes and history

Fermat stated his theorem in a letter of 1640 without proof, and Euler gave the first published proof in 1736 and the generalization to $\varphi(n)$ in 1760. Primitive roots were named by Euler, whose argument for their existence modulo a prime was incomplete, and Gauss gave a complete proof, together with the determination of the moduli that have one, in the Disquisitiones Arithmeticae of 1801. The lifting of roots is due to Hensel, who introduced the $p$-adic numbers in 1897. The method of the giant and the baby steps is due to Shanks (1971). TAOCP Section 3.2.1.2 uses the structure of $(\mathbb{Z}/p^e)^{\times}$ and of $(\mathbb{Z}/2^e)^{\times}$ for the period of a generator, and Section 4.5.4 uses powers modulo $n$ in the tests of primality. The method of fast powering by the binary form of the exponent is in Section 4.6.3, where it is treated as a problem of addition chains. `Sho09` treats the same material in its chapters on congruences and on the structure of the units.
