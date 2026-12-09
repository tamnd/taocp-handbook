---
title: Cyclic groups and orders
sources: [Sho09, Knu97b]
reads_with: [Sho09:6]
requires: [P1, P2.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Cyclic groups and orders

### Statement

When one element reaches all others by its powers, the subgroups, the orders of the powers and the number of elements of each order follow from the order of the group alone. The harder question is how to tell that a group is of this kind when no generator is in sight, and the section ends with a criterion that answers it by counting solutions of equations.

**Definition P6.1.65 (cyclic group).** A group $G$ is cyclic when $G = \langle a \rangle$ for some $a \in G$. The element $a$ is a generator.

**Example P6.1.66 (cyclic groups).** The group $\mathbb{Z}$ is cyclic with the generators $1$ and $-1$. The group $\mathbb{Z}/12$ is cyclic, and its generators are $1, 5, 7, 11$. The group of units modulo $7$ is cyclic with the generators $3$ and $5$: the powers of $3$ are $3, 2, 6, 4, 5, 1$.

**Example P6.1.67 (groups that are not cyclic).** The units modulo $15$ have order $8$, and no element has an order above $4$, so they are not cyclic. The units modulo $12$ have order $4$ and each element has order at most $2$, and so does $\mathbb{Z}/2 \times \mathbb{Z}/2$. In each case the order of the group exceeds the order of every element, which is exactly what rules out a generator.

Which powers of a generator are again generators? The answer comes from the order of a power.

**Proposition P6.1.68 (the order of a power).** Let $a$ have a finite order $d$. Then $\operatorname{ord}(a^k) = d / \gcd(d, k)$ for each $k \ge 1$.

Lean: Mathlib `orderOf_pow'` states $\operatorname{orderOf}(x^n) = \operatorname{orderOf}(x) / \gcd(\operatorname{orderOf}(x), n)$ for $n \ne 0$ (proved in Mathlib).

The idea is to divide out the gcd, which leaves two coprime numbers. *Proof.* Put $g = \gcd(d, k)$, $d = g d'$ and $k = g k'$ with $\gcd(d', k') = 1$. Then $(a^k)^{d'} = a^{g k' d'} = (a^d)^{k'} = e$, so $\operatorname{ord}(a^k)$ divides $d'$. Conversely suppose $(a^k)^j = e$. Then $d \mid kj$ by the lemma on powers, so $g d' \mid g k' j$ and $d' \mid k' j$. Since $\gcd(d', k') = 1$, $d' \mid j$. So $d'$ divides every such $j$ and $\operatorname{ord}(a^k) = d'$. $\square$

**Example P6.1.69 (orders of the powers of $3$ modulo $7$).** The element $3$ has order $6$. The powers $3^1, \dots, 3^6$ are $3, 2, 6, 4, 5, 1$, with the orders $6, 3, 2, 3, 6, 1$. The formula gives $6/\gcd(6, k)$ for $k = 1, \dots, 6$, which is $6, 3, 2, 3, 6, 1$.

**Example P6.1.70 (a larger case).** In the units modulo $101$ the element $2$ has order $100$. Then $2^{10} \equiv 14$, and $\operatorname{ord}(14) = 100/\gcd(100, 10) = 10$. The formula gives the order without listing any power of $14$.

**Corollary P6.1.71 (the generators of a cyclic group).** Let $a$ have order $d$. The power $a^k$ generates $\langle a \rangle$ if and only if $\gcd(k, d) = 1$. So a cyclic group of order $n$ has exactly $\varphi(n)$ generators.

Lean: `IsCyclic.card_orderOf_eq_totient` (proved in Mathlib); it says that a cyclic group of order $n$ has exactly $\varphi(d)$ elements of order $d$, for each divisor $d$ of $n$, and the case $d = n$ is this corollary.

*Proof.* A subgroup of $\langle a \rangle$ with the full number of elements is all of $\langle a \rangle$, so the question is about orders. The subgroup $\langle a^k \rangle$ has $\operatorname{ord}(a^k)$ elements and lies inside $\langle a \rangle$, which has $d$ elements. So they are equal if and only if $\operatorname{ord}(a^k) = d$, which is $\gcd(d, k) = 1$ by the proposition. The exponents $k$ with $0 \le k < d$ and $\gcd(k, d) = 1$ give different elements, and there are $\varphi(d)$ of them. $\square$

**Example P6.1.72 (the generators of $\mathbb{Z}/12$).** The exponents $k$ in $1, \dots, 12$ with $\gcd(k, 12) = 1$ are $1, 5, 7, 11$, so $\varphi(12) = 4$, as in the example above.

**Example P6.1.73 (the generators of the units modulo $17$).** The element $3$ has order $16$, so the generators are the powers $3^k$ with $k$ odd, which are $3, 10, 5, 11, 14, 7, 12, 6$. In increasing order: $3, 5, 6, 7, 10, 11, 12, 14$. There are $\varphi(16) = 8$ of them.

A cyclic group has as few subgroups as Lagrange's theorem allows: one for each divisor of its order.

**Theorem P6.1.74 (the subgroups of a cyclic group).** Let $G = \langle a \rangle$ be cyclic of order $n$. Each subgroup of $G$ is cyclic. For each divisor $d$ of $n$ there is exactly one subgroup of order $d$, namely $\langle a^{n/d} \rangle$, and there is no other subgroup.

Lean: Mathlib has the instance `Subgroup.isCyclic`, which says that a subgroup of a cyclic group is cyclic (proved in Mathlib).

Division with remainder makes every other exponent of $a$ in the subgroup a multiple of the least one. *Proof.* Let $H \le G$ with $H \ne \{e\}$ and let $m$ be the least positive exponent with $a^m \in H$. It exists, since $a^n = e \in H$ and some positive exponent works. Take $a^k \in H$ and write $k = qm + r$ with $0 \le r < m$. Then $a^r = a^k (a^m)^{-q} \in H$, so $r = 0$ by the minimality of $m$. So $H = \langle a^m \rangle$ is cyclic. Also $m \mid n$, since $a^n = e \in H$ has $n = qm + r$ with $a^r \in H$ and so $r = 0$ in the same way. Then $\operatorname{ord}(a^m) = n / \gcd(n, m) = n/m$. So $H$ has order $d = n/m$ and $H = \langle a^{n/d} \rangle$. The subgroup $\{e\}$ is $\langle a^n \rangle$, the case $d = 1$. Now let $H'$ be another subgroup of order $d$. By the first part it equals $\langle a^{m'} \rangle$ for a divisor $m'$ of $n$ with $n/m' = d$, so $m' = m$ and $H' = H$. For the divisor $d$ of $n$ the element $a^{n/d}$ has order $d$, so a subgroup of order $d$ exists. $\square$

**Example P6.1.75 (the subgroups of $\mathbb{Z}/12$).** The divisors of $12$ are $1, 2, 3, 4, 6, 12$, so $\mathbb{Z}/12$ has six subgroups. They are $\langle 0 \rangle = \{0\}$, $\langle 6 \rangle = \{0, 6\}$, $\langle 4 \rangle = \{0, 4, 8\}$, $\langle 3 \rangle = \{0, 3, 6, 9\}$, $\langle 2 \rangle = \{0, 2, 4, 6, 8, 10\}$ and $\langle 1 \rangle = \mathbb{Z}/12$, of the orders $1, 2, 3, 4, 6, 12$.

**Example P6.1.76 (the subgroups of $\mathbb{Z}/36$).** The number $36$ has the nine divisors $1, 2, 3, 4, 6, 9, 12, 18, 36$, so the group has nine subgroups. The subgroup of order $9$ is $\langle 4 \rangle = \{0, 4, 8, \dots, 32\}$.

Each subgroup of a cyclic group has its own generators, so the elements of $G$ can be sorted by the subgroup that they generate, and this gives a count.

**Theorem P6.1.77 (the number of elements of each order).** Let $G$ be cyclic of order $n$. For each divisor $d$ of $n$, $G$ has exactly $\varphi(d)$ elements of order $d$. Consequently $\sum_{d \mid n} \varphi(d) = n$.

Lean: `IsCyclic.card_orderOf_eq_totient` and `Nat.sum_totient` (proved in Mathlib).

*Proof.* An element of order $d$ generates a subgroup of order $d$. By the theorem on subgroups there is exactly one such subgroup, which is cyclic of order $d$, and by the corollary it has $\varphi(d)$ generators. So there are $\varphi(d)$ elements of order $d$ in $G$. Each element has an order dividing $n$, so these numbers add up to $n$. $\square$

**Example P6.1.78 ($n = 12$).** The values $\varphi(d)$ for $d = 1, 2, 3, 4, 6, 12$ are $1, 1, 2, 2, 2, 4$, and $1 + 1 + 2 + 2 + 2 + 4 = 12$. In $\mathbb{Z}/12$ the elements of order $4$ are $3$ and $9$, those of order $6$ are $2$ and $10$.

**Example P6.1.79 ($n = 10$).** The units modulo $11$ form a cyclic group of order $10$. It has $\varphi(1) = 1$ element of order $1$, one of order $2$ (namely $10$), four of order $5$ and four of order $10$.

The order of a product is easy to find when the factors commute and have coprime orders, and Example 82 shows that coprimality cannot be dropped.

**Theorem P6.1.80 (coprime orders).** Let $a$ and $b$ commute, let $a$ have the order $m$ and $b$ the order $n$, and let $\gcd(m, n) = 1$. Then $ab$ has order $mn$.

Lean: Mathlib `orderOf_mul_eq_mul_orderOf_of_coprime` (proved in Mathlib).

The key point is that a power of $a$ equal to a power of $b$ has an order dividing both $m$ and $n$, so it is $e$. *Proof.* Since $a$ and $b$ commute, $(ab)^{mn} = (a^m)^n (b^n)^m = e$, so $\operatorname{ord}(ab) \mid mn$. Let $(ab)^j = e$. Then $a^j = b^{-j}$. Raise to the power $n$: $a^{jn} = (b^n)^{-j} = e$, so $m \mid jn$, and $m \mid j$ since $\gcd(m, n) = 1$. In the same way $n \mid j$. Then $mn \mid j$, since $m$ and $n$ are coprime. So $mn \mid \operatorname{ord}(ab)$. $\square$

**Example P6.1.81 (an element of order 12).** In $\mathbb{Z}/12$ the elements $3$ and $4$ have the orders $4$ and $3$. These are coprime, and $3 + 4 = 7$ has order $12$.

**Example P6.1.82 (the hypothesis matters).** In $\mathbb{Z}/12$ the elements $a = 2$ and $b = 10 = -a$ both have order $6$, and $a + b = 0$ has order $1$, although the lcm of the orders is $6$. For commuting elements of orders that are not coprime, the order of the product divides the lcm and may be much smaller.

Even then the lcm is not out of reach: the coprime case yields an element whose order is the lcm, built from the right powers of $a$ and $b$.

**Lemma P6.1.83 (an element of order lcm).** Let $a$ and $b$ commute and have the orders $m$ and $n$. Then $G$ has an element of order $\operatorname{lcm}(m, n)$.

Lean: Mathlib `Commute.exists_orderOf_eq_lcm` (proved in Mathlib).

The construction splits the lcm into prime powers and takes each prime power from whichever of $a$ and $b$ carries it. *Proof.* Write $L = \operatorname{lcm}(m, n) = p_1^{e_1} \cdots p_r^{e_r}$ with distinct primes $p_i$. For each $i$, the exponent $e_i$ is the larger of the exponents of $p_i$ in $m$ and in $n$. Suppose it is the exponent in $m$, so that $p_i^{e_i}$ divides $m$ exactly. Then $x_i = a^{m / p_i^{e_i}}$ has the order $p_i^{e_i}$ by the proposition on the order of a power. In the other case put $x_i = b^{n / p_i^{e_i}}$. All $x_i$ are powers of $a$ or of $b$, so they commute. By the theorem on coprime orders, applied $r - 1$ times, $x = x_1 \cdots x_r$ has order $p_1^{e_1} \cdots p_r^{e_r} = L$. $\square$

**Example P6.1.84 (the lcm element).** In the units modulo $15$ take $a = 2$ of order $4$ and $b = 11$ of order $2$. The lcm is $4$, and the construction returns $a$ itself.

**Example P6.1.85 (an element of order 12).** In $\mathbb{Z}/36$ the elements $a = 9$ (order $4$) and $b = 6$ (order $6$) have $\operatorname{lcm}(4, 6) = 12$, which neither has as its order. By the proof, $4 = 2^2$ comes from $a$ and $3$ comes from $b$: $x_1 = 9$ of order $4$, $x_2 = 6 \cdot (6/3) = 12$ of order $3$. Then $9 + 12 = 21$ has order $36/\gcd(36, 21) = 12$.

The lcm of all the orders in a group has a name.

**Definition P6.1.86 (exponent).** The exponent of a finite group $G$ is the least $e \ge 1$ with $g^e = e_G$ for all $g \in G$, where $e_G$ is the identity. Equivalently it is the lcm of the orders of the elements.

**Example P6.1.87 (exponents).** The exponent of $\mathbb{Z}/12$ is $12$, that of $(\mathbb{Z}/15)^{\times}$ is $4$, and that of $\mathbb{Z}/2 \times \mathbb{Z}/2$ is $2$.

**Example P6.1.88 (an exponent equal to the order of a group that is not cyclic).** The exponent of $S_3$ is $6$: the elements have the orders $1, 2, 2, 2, 3, 3$ and $\operatorname{lcm} = 6$. It is not cyclic, since no element has order $6$. So a group that is not abelian can have exponent equal to its order without being cyclic. The next theorem shows that an abelian group cannot.

**Theorem P6.1.89 (an element of maximal order).** Let $G$ be a finite abelian group with exponent $e$. Then $G$ has an element of order $e$. So $G$ is cyclic if and only if its exponent equals $|G|$.

Lean: `Monoid.exponent` is the exponent in Mathlib, and `IsCyclic.iff_exponent_eq_card` states that a finite commutative group is cyclic if and only if its exponent equals its order (proved in Mathlib).

Run through the elements, keeping one whose order is the lcm of the orders seen so far. *Proof.* List the elements $g_1, \dots, g_N$. Build elements $c_1, \dots, c_N$ with $c_1 = g_1$ and $c_{i+1}$ of order $\operatorname{lcm}(\operatorname{ord}(c_i), \operatorname{ord}(g_{i+1}))$, using the lemma, which applies since $G$ is abelian. Then $\operatorname{ord}(c_N)$ is the lcm of all the orders, so it is $e$. If $G$ is cyclic of order $n$, the exponent is $n$ since a generator has order $n$. Conversely if $e = |G|$, an element of order $|G|$ generates $G$. $\square$

**Example P6.1.90 ($(\mathbb{Z}/21)^{\times}$).** The orders of the twelve elements $1, 2, 4, 5, 8, 10, 11, 13, 16, 17, 19, 20$ are $1, 6, 3, 6, 2, 6, 6, 2, 3, 6, 6, 2$. The exponent is $6$, less than $12$, so this abelian group is not cyclic.

**Example P6.1.91 ($(\mathbb{Z}/17)^{\times}$).** The exponent is $16$, equal to the order, and the group is cyclic with the generator $3$. The order of each other element divides $16$, so it is $1, 2, 4, 8$ or $16$.

An exponent needs the order of every element. For the units modulo a prime less suffices: a bound on the number of solutions of $x^d = e$.

**Theorem P6.1.92 (a criterion for cyclic groups).** Let $G$ be a finite group of order $n$. Suppose that, for each divisor $d$ of $n$, the equation $x^d = e$ has at most $d$ solutions in $G$. Then $G$ is cyclic. Conversely, in a cyclic group of order $n$ the equation $x^d = e$ has exactly $d$ solutions for each divisor $d$ of $n$.

Lean: Mathlib `isCyclic_of_card_pow_eq_one_le` (proved in Mathlib).

The hypothesis allows at most $\varphi(d)$ elements of order $d$, and these bounds add up to exactly $n$, so none can be strict. *Proof.* Let $\psi(d)$ be the number of elements of order $d$, for a divisor $d$ of $n$. Suppose $\psi(d) > 0$ and take $a$ of order $d$. The $d$ elements of $\langle a \rangle$ solve $x^d = e$. By the hypothesis there are no other solutions. An element of order $d$ solves the equation, so it lies in $\langle a \rangle$. The subgroup $\langle a \rangle$ is cyclic of order $d$, so it has $\varphi(d)$ elements of order $d$, and $\psi(d) = \varphi(d)$. So in all cases $\psi(d) \le \varphi(d)$.

Now $n = \sum_{d \mid n} \psi(d) \le \sum_{d \mid n} \varphi(d) = n$, the last step by the previous theorem. So equality holds in each term, and $\psi(n) = \varphi(n) \ge 1$. So $G$ has an element of order $n$ and is cyclic. For the converse, in the cyclic group $\langle a \rangle$ of order $n$ the solutions of $x^d = e$ are the elements whose order divides $d$, and by the theorem on the number of elements of each order there are $\sum_{c \mid d} \varphi(c) = d$ of them. $\square$

**Example P6.1.93 (a group that passes the test).** In the units modulo $7$ the equation $x^2 = 1$ has the solutions $1$ and $6$, $x^3 = 1$ has the solutions $1, 2, 4$, and $x^6 = 1$ has six solutions. The condition holds, and the group is cyclic.

**Example P6.1.94 (a group that fails the test).** In the units modulo $15$ the equation $x^2 = 1$ has the four solutions $1, 4, 11, 14$. This is more than $2$, so by the converse part the group is not cyclic. The same holds for the units modulo $8$: $x^2 = 1$ has the four solutions $1, 3, 5, 7$.

Chapter 3 proves that a polynomial of degree $d$ over a field has at most $d$ roots. Since $x^d = 1$ is a polynomial equation of degree $d$, the criterion proves that a finite subgroup of the multiplicative group of a field is cyclic: in particular the units modulo a prime, and the nonzero elements of a finite field.

For the integers modulo $m$ the order of a residue has a notation of its own, and so has the best case.

**Definition P6.1.95 (the order modulo $m$).** Let $\gcd(a, m) = 1$ and $m \ge 2$. The order of $a$ modulo $m$ is the order of the residue of $a$ in $(\mathbb{Z}/m)^{\times}$, written $\operatorname{ord}_m(a)$. An integer $a$ is a primitive root modulo $m$ when $\operatorname{ord}_m(a) = \varphi(m)$.

**Example P6.1.96 (orders modulo $7$ and modulo $35$).** $\operatorname{ord}_7(3) = 6 = \varphi(7)$, so $3$ is a primitive root modulo $7$. Also $\operatorname{ord}_7(2) = 3$. Modulo $35$, $\varphi(35) = 24$ and $\operatorname{ord}_{35}(2) = 12$, so $2$ is not a primitive root modulo $35$.

**Example P6.1.97 (powers of $5$ modulo powers of $2$).** The order of $5$ modulo $2^e$ is $2^{e-2}$ for $e = 3, \dots, 9$: the orders are $2, 4, 8, 16, 32, 64, 128$. Exercise 7 asks for the proof.

These orders are the periods of multiplicative congruential sequences, which is where TAOCP needs them.

**Theorem P6.1.98 (the period of a multiplicative sequence).** Let $\gcd(a, m) = 1$ and $\gcd(x_0, m) = 1$, and let $x_{k+1} = a x_k \bmod m$. Then $x_k = x_0 a^k \bmod m$, and the sequence is periodic with the least period $\operatorname{ord}_m(a)$ from the start, with no pre-period.

Lean: no declaration needed; the statement is the lemma on powers with `orderOf`.

The sequence is a geometric progression in the group of units. *Proof.* The formula $x_k = x_0 a^k \bmod m$ follows by induction. Then $x_{k+j} = x_k$ for one $k$ if and only if $x_0 a^k (a^j - 1) \equiv 0 \pmod m$, which is $a^j \equiv 1$ since $x_0 a^k$ is a unit. So the equality holds for each $k$ if and only if $\operatorname{ord}_m(a) \mid j$. The least period is the order, and since $x_0 a^k$ returns to $x_0$ after exactly $\operatorname{ord}_m(a)$ steps, there is no pre-period. $\square$

**Example P6.1.99 (the sequence modulo $7$).** With $a = 3$, $m = 7$ and $x_0 = 1$ the sequence is $1, 3, 2, 6, 4, 5, 1, \dots$ of period $6$. With $a = 2$ it is $1, 2, 4, 1, \dots$ of period $3$.

**Example P6.1.100 (the sequence modulo $17$).** With $a = 3$, $m = 17$ and $x_0 = 1$ the sequence is $1, 3, 9, 10, 13, 5, 15, 11, 16, 14, 8, 7, 4, 12, 2, 6$ and then $1$ again, so the period is $16$, the full length. With $a = 4$ the period is $\operatorname{ord}_{17}(4) = 4$.

The theorem is part of TAOCP Theorem 3.2.1.2B, and Exercise 7 below treats $a = 5$, $m = 2^e$. With an increment, $x_{k+1} = (a x_k + c) \bmod m$, the period can reach $m$, and TAOCP Theorem 3.2.1.2A says exactly when.

### Examples

**Example P6.1.101 (a full table of orders).** The units modulo $20$ are $1, 3, 7, 9, 11, 13, 17, 19$, with the orders $1, 4, 4, 2, 2, 4, 4, 2$. The exponent is $4$ and the order of the group is $8$, so the group is not cyclic.

**Example P6.1.102 (a product group).** The group $\mathbb{Z}/4 \times \mathbb{Z}/6$ has order $24$, and the largest order of an element is $\operatorname{lcm}(4, 6) = 12$, reached by $(1, 1)$. So the group is not cyclic. The group $\mathbb{Z}/4 \times \mathbb{Z}/9$ has the element $(1, 1)$ of order $\operatorname{lcm}(4, 9) = 36 = 4 \cdot 9$, and it is cyclic. The difference between the two is the common factor $2$ of $4$ and $6$.

**Example P6.1.103 (counting by order).** In $\mathbb{Z}/36$ the number of elements of order $12$ is $\varphi(12) = 4$. They are the multiples $3k$ with $k$ coprime to $12$: $3, 15, 21, 33$. A check: $\operatorname{ord}(3) = 36/\gcd(36, 3) = 12$ and $\operatorname{ord}(15) = 36/3 = 12$.

### Exercises

Exercises 1, 2, 4 and 6, the place to start, ask for the orders, generators and subgroups of particular groups. Exercises 3, 5 and 8 test the theorems on products and the exponent, Exercises 9, 10 and 11 apply orders to sequences and composite moduli, Exercise 7 is an induction on the exponent of $2$, and Exercise 12 asks how a homomorphism out of a cyclic group is determined.

1. [M15] Find the orders of all elements of $(\mathbb{Z}/21)^{\times}$, and decide whether the group is cyclic.
2. [M20] Find all the generators of $(\mathbb{Z}/17)^{\times}$ and show that the number of generators is $\varphi(16)$.
3. [M20] Let $a$ and $b$ commute. Prove that $\operatorname{ord}(ab)$ divides $\operatorname{lcm}(\operatorname{ord}(a), \operatorname{ord}(b))$, and give an example in which it is smaller.
4. [M20] How many elements of order $12$ does $\mathbb{Z}/36$ have? How many does $\mathbb{Z}/36 \times \mathbb{Z}/2$ have?
5. [M22] Prove that $\mathbb{Z}/m \times \mathbb{Z}/n$ is cyclic if and only if $\gcd(m, n) = 1$.
6. [M22] List all subgroups of $\mathbb{Z}/36$ with the generator of each, and draw the inclusions between them.
7. [M25] Prove by induction on $e \ge 3$ that $5^{2^{e-2}} \equiv 1 + 2^e u \pmod{2^{e+1}}$ with $u$ odd, and deduce that $\operatorname{ord}_{2^e}(5) = 2^{e-2}$.
8. [M25] Prove that in a finite abelian group the order of each element divides the exponent and that the exponent divides $|G|$.
9. [M20] A sequence has $x_{k+1} = 4 x_k \bmod 17$ and $x_0 = 3$. Find its period and the first four terms.
10. [M22] Show that the units modulo $8$ and the units modulo $16$ are not cyclic, and find the exponent of each.
11. [M22] Compute $\operatorname{ord}_{35}(2)$, $\operatorname{ord}_{63}(2)$ and $\operatorname{ord}_{91}(2)$ from the orders modulo the prime powers, and check each value by listing the powers.
12. [M25] Let $G$ be cyclic of order $n$ and $H$ a group. Prove that the homomorphisms $G \to H$ correspond to the elements $h \in H$ with $h^n = e$, and count the homomorphisms $\mathbb{Z}/12 \to (\mathbb{Z}/13)^{\times}$.

### Lean

The Lean lines name the Mathlib theorems behind this section. The period of a multiplicative sequence needs no theorem of its own, since it is the lemma on powers read for residues.

### Notes and history

The results of this section go back to Gauss, whose Disquisitiones Arithmeticae of 1801 proves that each prime has a primitive root and determines which moduli have one, and the proof by counting the elements of each order with $\sum \varphi(d) = n$ is his. The abstract form is from the late nineteenth century. TAOCP Section 3.2.1.2 uses the order of a multiplier modulo $m$ in its theorems on the period, and Section 4.5.4 uses primitive roots in the tests of primality of Lucas and Lehmer type. `Sho09` develops cyclic groups and the structure of the units modulo a prime in the same order, and `LiNi97` uses the criterion of this section for the multiplicative group of a finite field.
