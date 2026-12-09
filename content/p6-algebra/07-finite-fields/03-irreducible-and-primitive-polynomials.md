---
title: Irreducible and primitive polynomials
sources: [Sho09, LiNi97, GaGe13, Knu97b]
reads_with: [Sho09:19, LiNi97:3, GaGe13:14]
requires: [P1, P6.1, P6.3, P6.4, P6.7]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Irreducible and primitive polynomials

### Statement

To compute in $\mathbb{F}_{q^n}$ one needs an irreducible polynomial of degree $n$ over $\mathbb{F}_q$, and for a generator of random bits one needs one for which the class of $x$ runs through all nonzero elements. How many such polynomials are there, and how can they be recognized? Everything follows from the factorization of one polynomial, $x^{q^n} - x$, and from the Frobenius map of Section 7.1.

Throughout, $q$ is a prime power, $\mathbb{F}_q$ is the field with $q$ elements, and for a finite field $K \supseteq \mathbb{F}_q$ the map $\psi(a) = a^q$ is the automorphism of $K$ that fixes the elements of $\mathbb{F}_q$.

**Theorem P6.7.41 (the factorization of $x^{q^n} - x$).** Over $\mathbb{F}_q$, the polynomial $x^{q^n} - x$ is the product of all monic irreducible polynomials whose degree divides $n$, each taken once.

Node: none · Lean: `Irreducible.natDegree_dvd_iff_dvd_X_pow_card_pow_sub_X`, from Mathlib

*Proof.* The polynomial $f = x^{q^n} - x$ has the derivative $-1$, as in the Lemma of Section 7.2. If $g^2 \mid f$ then $g \mid f'$ by the product rule, so $g$ divides $-1$ and is constant. So no square of a nonconstant polynomial divides $f$. By unique factorization (Theorem P6.3.113), $f$ is the product of distinct monic irreducible polynomials, and it remains to show for a monic irreducible $g$ of degree $d$ that $g \mid f$ if and only if $d \mid n$.

Let $K = \mathbb{F}_q[x]/(g)$, a field with $q^d$ elements by Theorem P6.3.107, and let $\alpha$ be the class of $x$. Then $K = \mathbb{F}_q[\alpha]$, and $g(\alpha) = 0$. For each $h \in \mathbb{F}_q[x]$ the value $h(\alpha)$ is the class of $h$ modulo $g$, so $h(\alpha) = 0$ exactly when $g \mid h$. Hence $g \mid f$ if and only if $f(\alpha) = 0$, that is, if and only if $\psi^n(\alpha) = \alpha$.

Suppose $d \mid n$. By part (2) of the theorem on the Frobenius map in Section 7.1, $a^{q^d} = a$ for all $a \in K$, so $\psi^d = \mathrm{id}$ on $K$ and so $\psi^n = \mathrm{id}$, hence $f(\alpha) = 0$.

Suppose conversely that $\psi^n(\alpha) = \alpha$. The map $\psi^n$ is a ring homomorphism of $K$ that fixes each element of $\mathbb{F}_q$ and fixes $\alpha$, so it fixes each polynomial expression $\sum c_i \alpha^i$, that is, every element of $K$. So $\psi^n = \mathrm{id}$ on $K$. Now consider the order of $\psi$ in the group of permutations of $K$. If $\psi^k = \mathrm{id}$ with $k \ge 1$, then all $q^d$ elements of $K$ are roots of $x^{q^k} - x$, which has at most $q^k$ roots, so $d \le k$. And $\psi^d = \mathrm{id}$ by Section 7.1. So the order of $\psi$ is exactly $d$, and $\psi^n = \mathrm{id}$ gives $d \mid n$ by Lemma P6.1.48. $\square$

**Example P6.7.42 ($q = 2$, $n = 4$).** The monic irreducible polynomials over $\mathbb{F}_2$ of degree dividing $4$ are $x$, $x + 1$, $x^2 + x + 1$ and the three of degree $4$: $x^4 + x + 1$, $x^4 + x^3 + 1$ and $x^4 + x^3 + x^2 + x + 1$. Their product is $x^{16} - x$; the degrees add up to $1 + 1 + 2 + 12 = 16$.

**Example P6.7.43 ($q = 3$, $n = 2$).** Over $\mathbb{F}_3$, $x^9 - x = x(x - 1)(x + 1)(x^2 + 1)(x^2 + x + 2)(x^2 + 2x + 2)$, the three linear factors and the three irreducible quadratics of Example P6.3.112.

Comparing degrees in the theorem counts the irreducible polynomials, but only after a way to undo the sum over divisors is at hand.

**Definition P6.7.44 (the Möbius function).** For $m \ge 1$ let $\mu(m) = 0$ if $m$ is divisible by the square of a prime, and $\mu(m) = (-1)^r$ if $m$ is a product of $r$ different primes ($\mu(1) = 1$).

Node: none · Lean: `ArithmeticFunction.moebius`, from Mathlib

**Example P6.7.45 (values).** $\mu(1) = 1$, $\mu(2) = \mu(3) = \mu(5) = -1$, $\mu(6) = \mu(10) = 1$, and $\mu(4) = \mu(12) = 0$.

**Example P6.7.46 (a sum over divisors).** $\sum_{d \mid 12} \mu(d) = \mu(1) + \mu(2) + \mu(3) + \mu(4) + \mu(6) + \mu(12) = 1 - 1 - 1 + 0 + 1 + 0 = 0$.

**Theorem P6.7.47 (Möbius inversion).** Let $f$ and $g$ be functions from the positive integers to the integers, or to the real numbers. Then $g(n) = \sum_{d \mid n} f(d)$ for all $n \ge 1$ if and only if $f(n) = \sum_{d \mid n} \mu(n/d) g(d)$ for all $n \ge 1$.

Node: none · Lean: `ArithmeticFunction.sum_eq_iff_sum_mul_moebius_eq`, from Mathlib

*Proof.* The function $\mu$ is an inverse of the sum over divisors, because of one identity: $\sum_{d \mid m} \mu(d) = 1$ for $m = 1$ and $0$ for $m > 1$. For $m > 1$ let $r_1, \dots, r_s$ be its different prime divisors, $s \ge 1$. Only squarefree divisors count, and they correspond to the subsets of $\{r_1, \dots, r_s\}$, so the sum is $\sum_{j=0}^{s} \binom{s}{j} (-1)^j = (1 - 1)^s = 0$.

Suppose now $g(n) = \sum_{d \mid n} f(d)$ for all $n$. Then
$$\sum_{d \mid n} \mu(n/d) g(d) = \sum_{d \mid n} \mu(n/d) \sum_{e \mid d} f(e) = \sum_{e \mid n} f(e) \sum_{e \mid d \mid n} \mu(n/d).$$
For fixed $e$ the numbers $m = n/d$ run over the divisors of $n/e$ as $d$ runs over the numbers with $e \mid d \mid n$, so the inner sum is $\sum_{m \mid n/e} \mu(m)$, which is $1$ for $e = n$ and $0$ otherwise. So the whole sum is $f(n)$. Conversely suppose $f(n) = \sum_{d \mid n} \mu(n/d) g(d)$ for all $n$. Then $\sum_{d \mid n} f(d) = \sum_{d \mid n} \sum_{e \mid d} \mu(d/e) g(e) = \sum_{e \mid n} g(e) \sum_{m \mid n/e} \mu(m) = g(n)$ in the same way. $\square$

**Theorem P6.7.48 (Gauss's formula).** Let $N_q(n)$ be the number of monic irreducible polynomials of degree $n$ over $\mathbb{F}_q$. Then
$$\sum_{d \mid n} d N_q(d) = q^n, \qquad N_q(n) = \frac{1}{n} \sum_{d \mid n} \mu(n/d) q^d.$$
Also $N_q(n) > 0$ for all $n \ge 1$.

Node: none · Lean: not yet stated

*Proof.* Compare the degrees on the two sides of the factorization theorem. The left side has the degree $q^n$. The right side is a product of $N_q(d)$ polynomials of degree $d$ for each divisor $d$ of $n$, so its degree is $\sum_{d \mid n} d N_q(d)$. This is the first formula. Möbius inversion with $f(d) = d N_q(d)$ and $g(n) = q^n$ gives the second.

For the positivity, $N_q(1) = q$, since every $x - c$ is irreducible. The first formula, applied to $d$ in place of $n$, gives $d N_q(d) \le q^d$ for every $d$, since the other terms of its sum are not negative. For $n \ge 2$ every divisor $d < n$ of $n$ satisfies $d \le n/2$, so
$$n N_q(n) \ge q^n - \sum_{d \mid n, d < n} q^d \ge q^n - \sum_{d=1}^{\lfloor n/2 \rfloor} q^d.$$
For $m = \lfloor n/2 \rfloor$ the geometric sum is $(q^{m+1} - q)/(q - 1) \le q^{m+1} - q < q^{m+1}$ since $q \ge 2$. Since $m + 1 \le n/2 + 1 \le n$ for $n \ge 2$, it follows that $n N_q(n) > q^n - q^{m+1} \ge 0$. $\square$

The theorem gives more than existence. The proof shows $q^n - q^{n/2 + 1} < n N_q(n) \le q^n$, so $N_q(n)$ is close to $q^n / n$ and a random monic polynomial of degree $n$ is irreducible with probability about $1/n$.

**Example P6.7.49 (the table).** Direct counting over the sizes $q = 2, 3, 5, 7$ agrees with the formula for $n \le 12$, $8$, $5$ and $4$ respectively, and the formula gives $N_q(2) = (q^2 - q)/2$, $N_q(3) = (q^3 - q)/3$ and $N_q(4) = (q^4 - q^2)/4$.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $q = 2$ | 2 | 1 | 2 | 3 | 6 | 9 | 18 | 30 | 56 | 99 | 186 | 335 |
| $q = 3$ | 3 | 3 | 8 | 18 | 48 | 116 | 312 | 810 | | | | |
| $q = 5$ | 5 | 10 | 40 | 150 | 624 | | | | | | | |
| $q = 7$ | 7 | 21 | 112 | 588 | | | | | | | | |

For $q = 2$ and $n = 6$ the formula gives $(2^6 - 2^3 - 2^2 + 2)/6 = 54/6 = 9$. The value $N_2(6) = 9$ is about $2^6/6 \approx 10.7$, which supports the estimate. The degree $12$ count is $335$ out of $4096$ monic polynomials, about $8.2$ percent, against $1/12 \approx 8.3$ percent.

**Example P6.7.50 (the count for $n = 2$).** A monic quadratic over $\mathbb{F}_q$ is reducible exactly when it is a product $(x - a)(x - b)$, and there are $q$ such products with $a = b$ and $\binom{q}{2}$ with $a \ne b$. So there are $q + q(q-1)/2 = (q^2 + q)/2$ reducible monic quadratics and $q^2 - (q^2 + q)/2 = (q^2 - q)/2$ irreducible ones, as Gauss's formula says.

Gauss's formula counts the polynomials. To tell what each one does, one needs the polynomial that an element of a field generates.

**Theorem P6.7.51 (conjugates and the minimal polynomial).** Let $K = \mathbb{F}_{q^n}$, let $a \in K$, and let $m$ be the minimal polynomial of $a$ over $\mathbb{F}_q$, of degree $d$. Then $d \mid n$, $m$ is irreducible, and
$$m = \prod_{i=0}^{d-1} (x - a^{q^i}),$$
where $a, a^q, \dots, a^{q^{d-1}}$ are different. The number $d$ is the least $d \ge 1$ with $a^{q^d} = a$. Each root of $m$ in $K$ is one of these conjugates of $a$.

Node: none · Lean: not yet stated

*Proof.* The minimal polynomial over $\mathbb{F}_q$ is defined as in Section 7.2 over $\mathbb{F}_p$, with the same proof: the kernel of $h \mapsto h(a)$ on $\mathbb{F}_q[x]$ is generated by one monic irreducible $m$, and $\mathbb{F}_q[a] \cong \mathbb{F}_q[x]/(m)$ has $q^d$ elements. Since $a^{q^n} = a$, $m$ divides $x^{q^n} - x$, so $d \mid n$ by the factorization theorem. For each $i$ the element $a^{q^i} = \psi^i(a)$ is a root of $m$, since $m$ has coefficients in $\mathbb{F}_q$ and $\psi$ respects sums and products and fixes $\mathbb{F}_q$ (part (4) of the theorem on the Frobenius map).

Suppose $a^{q^i} = a^{q^j}$ for some $0 \le i < j < d$. Applying $\psi^{d - j}$, which is a bijection, gives $a^{q^{i + d - j}} = a^{q^d} = a$, where $a^{q^d} = a$ because $\mathbb{F}_q[a]$ has $q^d$ elements. Put $e = i + d - j$, so $0 < e < d$ and $\psi^e(a) = a$. As in the proof of the factorization theorem, $\psi^e$ then fixes every element of $\mathbb{F}_q[a]$, so the $q^d$ elements of this field are roots of $x^{q^e} - x$, which has at most $q^e < q^d$ roots. This is a contradiction, so the conjugates $a^{q^i}$ for $0 \le i < d$ are different, and also $d$ is the least positive $e$ with $a^{q^e} = a$. They are $d$ different roots of $m$, which has degree $d$, so $m = \prod (x - a^{q^i})$ by the factorization argument of the Lemma in Section 7.2, and these are all the roots of $m$. $\square$

**Example P6.7.52 (the conjugates in $\mathbb{F}_{16}$).** Let $\alpha$ be the class of $x$ in $\mathbb{F}_2[x]/(x^4 + x + 1)$, as in Section 7.1. The conjugates of $\alpha^i$ are the powers $\alpha^{2^j i}$, so their exponents are the orbits of $i \mapsto 2i$ modulo $15$. There are five orbits:
$$\{0\},\ \{1, 2, 4, 8\},\ \{3, 6, 12, 9\},\ \{5, 10\},\ \{7, 14, 13, 11\}.$$
The minimal polynomials are $x + 1$, $x^4 + x + 1$, $x^4 + x^3 + x^2 + x + 1$, $x^2 + x + 1$ and $x^4 + x^3 + 1$. For instance the roots of the last are $\alpha^7, \alpha^{14}, \alpha^{13}, \alpha^{11}$, and the table of Section 7.1 confirms that $x^4 + x^3 + 1$ vanishes at each. These five polynomials multiply to $x^{16} - x$ together with $x$.

**Example P6.7.53 (a root in another field).** The polynomial $x^2 + x + 2$ over $\mathbb{F}_3$ has the roots $1 + i$ and $(1 + i)^3 = 1 - i = 1 + 2i$ in $\mathbb{F}_3[x]/(x^2 + 1)$, in agreement with the Frobenius map of $\mathbb{F}_9$.

Now to the elements of the largest possible order. For an irreducible $f$ with $f(0) \ne 0$ the class of $x$ is a unit of the field $\mathbb{F}_q[x]/(f)$, and its order tells how far the powers of $x$ go before they return to $1$.

**Definition P6.7.54 (order of a polynomial, primitive polynomial).** Let $f \in \mathbb{F}_q[x]$ be monic and irreducible of degree $n$ with $f(0) \ne 0$. The order of $f$, written $\operatorname{ord}(f)$, is the order of the class of $x$ in the group $(\mathbb{F}_q[x]/(f))^{\times}$. Equivalently it is the least $e \ge 1$ with $f \mid x^e - 1$. The polynomial $f$ is primitive when its order is $q^n - 1$. An element of $\mathbb{F}_{q^n}$ of order $q^n - 1$ is also called primitive.

Node: none · Lean: not yet stated

**Example P6.7.55 (over $\mathbb{F}_2$).** The polynomial $x^4 + x + 1$ has order $15$ by the table of Section 7.1, so it is primitive. The polynomial $x^4 + x^3 + x^2 + x + 1$ divides $x^5 - 1$, so its order is $5$ and it is not primitive.

**Example P6.7.56 (over $\mathbb{F}_3$).** The polynomials $x^2 + x + 2$ and $x^2 + 2x + 2$ both have order $8$, so they are primitive, and $x^2 + 1$ has order $4$ since $x^4 - 1 = (x^2 - 1)(x^2 + 1)$.

**Theorem P6.7.57 (the orders of irreducible polynomials).** Let $f \in \mathbb{F}_q[x]$ be monic irreducible of degree $n$ with $f(0) \ne 0$, and let $\alpha$ be a root of $f$ in $\mathbb{F}_{q^n}$.
1. The order of $f$ equals the multiplicative order of $\alpha$, and it divides $q^n - 1$.
2. If $e = \operatorname{ord}(f)$, then $n$ is the least $d \ge 1$ with $e \mid q^d - 1$, the order of $q$ modulo $e$.
3. For each $e \ge 1$ with $\gcd(e, q) = 1$ whose order of $q$ modulo $e$ is $n$, the number of monic irreducible polynomials of degree $n$ and order $e$ is $\varphi(e)/n$.
4. The number of primitive polynomials of degree $n$ over $\mathbb{F}_q$ is $\varphi(q^n - 1)/n$. In particular $n \mid \varphi(q^n - 1)$.

Node: none · Lean: not yet stated

*Proof.* A root $\alpha$ exists: $f$ divides $x^{q^n} - x$ by Theorem P6.7.41, and this polynomial is the product of the $q^n$ factors $x - b$, $b \in \mathbb{F}_{q^n}$, by Lemma P6.7.19, so by unique factorization $f$ is a product of some of them. (1) The minimal polynomial of $\alpha$ over $\mathbb{F}_q$ divides $f$, has positive degree, and $f$ is irreducible and monic, so it is $f$. As in the proof of Proposition P6.7.32, the map $\mathbb{F}_q[x]/(f) \to \mathbb{F}_q[\alpha]$ that sends the class of $h$ to $h(\alpha)$ is then an isomorphism of fields, and it sends the class of $x$ to $\alpha$. So the order of the class of $x$ is the order of $\alpha$, which divides $q^n - 1$ by Corollary P6.1.49 since $\alpha \ne 0$ lies in a group of that order.

(2) The order of $\alpha$ is $e$, so $\alpha^{q^d} = \alpha$ if and only if $\alpha^{q^d - 1} = 1$, if and only if $e \mid q^d - 1$ (Lemma P6.1.48). By the theorem on conjugates, $n = \deg f$ is the least $d$ with $\alpha^{q^d} = \alpha$.

(3) Since the order of $q$ modulo $e$ is $n$, $e \mid q^n - 1$, so the cyclic group $\mathbb{F}_{q^n}^{\times}$ of order $q^n - 1$ has exactly $\varphi(e)$ elements of order $e$ by Theorem P6.1.77. Let $b$ be one of them. The argument of (2) shows that the least $d$ with $b^{q^d} = b$ is the least $d$ with $e \mid q^d - 1$, which is $n$, so by Theorem P6.7.51 the minimal polynomial of $b$ has degree $n$, and by (1) its order is $e$. The minimal polynomial has exactly $n$ roots, which are the conjugates of the element, and they have the same order $e$, since $\psi$ is an automorphism. Conversely each monic irreducible polynomial of degree $n$ and order $e$ has all of its $n$ roots among these elements. So the $\varphi(e)$ elements are partitioned into groups of $n$ roots of the polynomials, and the number of polynomials is $\varphi(e)/n$.

(4) is (3) with $e = q^n - 1$: the order of $q$ modulo $q^n - 1$ is $n$, because $q^d - 1 < q^n - 1$ for $d < n$ so $q^n - 1 \nmid q^d - 1$. The divisibility $n \mid \varphi(q^n - 1)$ follows because the quotient counts polynomials. $\square$

**Example P6.7.58 (orders over $\mathbb{F}_2$ of degree $6$).** The number of irreducible sextics is $9$. The orders $e$ of such polynomials divide $2^6 - 1 = 63$, and the divisors $e$ of $63$ for which $2$ has order $6$ modulo $e$ are $9, 21, 63$ (for $e = 3, 7$ the order of $2$ is $2, 3$). The counts $\varphi(9)/6 = 1$, $\varphi(21)/6 = 2$, $\varphi(63)/6 = 6$ add up to $9$. The polynomial of order $9$ is $x^6 + x^3 + 1$, since $x^9 - 1 = (x^3 - 1)(x^6 + x^3 + 1)$.

**Example P6.7.59 (a Mersenne exponent).** When $q^n - 1$ is a prime, every element other than $1$ has order $q^n - 1$, so every irreducible polynomial of degree $n \ge 2$ is primitive. Over $\mathbb{F}_2$ this holds for $n = 2, 3, 5, 7$, and the number of primitive polynomials is $(2^n - 2)/n$, which is $1, 2, 6, 18$, the values of $N_2(n)$ in the table.

The counts of primitive polynomials are $\varphi(q^n - 1)/n$; the table lists them for small $q$ and $n$.

**Example P6.7.60 (primitive polynomials).** For $q = 2$ and $n = 1, \dots, 12$ the count $\varphi(2^n - 1)/n$ is $1, 1, 2, 2, 6, 6, 18, 16, 48, 60, 176, 144$, and exhaustive search over all irreducible polynomials agrees. For $q = 3$ and $n = 1, \dots, 6$ it is $1, 2, 4, 8, 22, 48$, for $q = 5$ and $n = 1, \dots, 4$ it is $2, 4, 20, 48$, and for $q = 7$ and $n = 1, 2, 3$ it is $2, 8, 36$.

### Examples

**Example P6.7.61 (the irreducible polynomials over $\mathbb{F}_2$ with their orders).**

| degree | polynomial | order |
|---|---|---|
| 2 | $x^2 + x + 1$ | 3 |
| 3 | $x^3 + x + 1$, $x^3 + x^2 + 1$ | 7, 7 |
| 4 | $x^4 + x + 1$, $x^4 + x^3 + 1$ | 15, 15 |
| 4 | $x^4 + x^3 + x^2 + x + 1$ | 5 |
| 5 | $x^5 + x^2 + 1$, $x^5 + x^3 + 1$, $x^5 + x^3 + x^2 + x + 1$, $x^5 + x^4 + x^2 + x + 1$, $x^5 + x^4 + x^3 + x + 1$, $x^5 + x^4 + x^3 + x^2 + 1$ | 31 each |
| 6 | $x^6 + x + 1$, $x^6 + x^5 + 1$, $x^6 + x^4 + x^3 + x + 1$, $x^6 + x^5 + x^2 + x + 1$, $x^6 + x^5 + x^3 + x^2 + 1$, $x^6 + x^5 + x^4 + x + 1$ | 63 each |
| 6 | $x^6 + x^4 + x^2 + x + 1$, $x^6 + x^5 + x^4 + x^2 + 1$ | 21 each |
| 6 | $x^6 + x^3 + 1$ | 9 |

Reversing the coefficients of a polynomial of the table, $f \mapsto x^n f(1/x)$, gives a polynomial of the table with the same order (Exercise 9), so the rows come in pairs, except for the polynomials that are their own reversal, such as $x^4 + x^3 + x^2 + x + 1$ and $x^6 + x^3 + 1$.

**Example P6.7.62 (a primitive polynomial of each degree).** The least primitive polynomial over $\mathbb{F}_2$, when a polynomial is read as the integer whose bits are its coefficients, is listed for each degree. A primitive trinomial $x^n + x^k + 1$ exists for the values of $k$ in the last column, and for no $k$ with $1 \le k < n$ when the column says none.

| $n$ | least primitive polynomial | $k$ with $x^n + x^k + 1$ primitive |
|---|---|---|
| 2 | $x^2 + x + 1$ | 1 |
| 3 | $x^3 + x + 1$ | 1, 2 |
| 4 | $x^4 + x + 1$ | 1, 3 |
| 5 | $x^5 + x^2 + 1$ | 2, 3 |
| 6 | $x^6 + x + 1$ | 1, 5 |
| 7 | $x^7 + x + 1$ | 1, 3, 4, 6 |
| 8 | $x^8 + x^4 + x^3 + x^2 + 1$ | none |
| 9 | $x^9 + x^4 + 1$ | 4, 5 |
| 10 | $x^{10} + x^3 + 1$ | 3, 7 |
| 11 | $x^{11} + x^2 + 1$ | 2, 9 |
| 12 | $x^{12} + x^6 + x^4 + x + 1$ | none |

For $n = 8$ and $n = 12$ there is no irreducible trinomial that is primitive. For $n = 9$ the trinomial $x^9 + x + 1$ is irreducible but not primitive, since it has order $73$, and $n = 6$ has the irreducible trinomial $x^6 + x^3 + 1$ of order $9$. The shift register of the next chapters is simplest in the sparse case, which is why such trinomials matter in TAOCP Section 3.2.2.

**Example P6.7.63 (a table of logarithms).** For the field of Section 7.1 with the primitive polynomial $x^4 + x + 1$, a product is a sum of exponents modulo $15$. With $\alpha^7 = 1011$ and $\alpha^5 = 0110$ the product is $\alpha^7 \cdot \alpha^5 = \alpha^{12} = 1111$, and the inverse of $\alpha^k$ is $\alpha^{15 - k}$. The classes of conjugate exponents are those of Example P6.7.52, and the order of $\alpha^k$ is $15 / \gcd(15, k)$: $15$ for $k = 1, 2, 4, 7, 8, 11, 13, 14$, $5$ for $k = 3, 6, 9, 12$, and $3$ for $k = 5, 10$. The eight elements of order $15$ are the roots of the $\varphi(15)/4 = 2$ primitive polynomials $x^4 + x + 1$ and $x^4 + x^3 + 1$.

### Exercises

Exercises 1 to 3 count and factor in small cases. Exercises 4 to 6 compute minimal polynomials and orders. Exercises 7 and 8 use the theorem on the orders of irreducible polynomials, and Exercise 8 gives a test for primitivity that needs only the factorization of $2^n - 1$. Exercise 9 is the reciprocal polynomial, a symmetry of all the tables.

1. [10] Compute $N_2(n)$ for $n = 1, \dots, 6$ from Gauss's formula, and $N_3(4)$.
2. [M20] Prove $N_q(6) = (q^6 - q^3 - q^2 + q)/6$, and check that it is an integer for $q = 2, 3, 4, 5$.
3. [M22] Factor $x^8 - x$ over $\mathbb{F}_2$ and $x^{27} - x$ over $\mathbb{F}_3$ into irreducibles, by counting the irreducible factors of each degree.
4. [M25] In $\mathbb{F}_{16} = \mathbb{F}_2[x]/(x^4 + x + 1)$ find the minimal polynomials of $\alpha^3$ and $\alpha^7$ by their conjugates, and verify the second by substitution.
5. [M25] Prove that $\gcd(x^{q^m} - x, x^{q^n} - x) = x^{q^{\gcd(m,n)}} - x$ over $\mathbb{F}_q$.
6. [M22] Find the order of $x^3 + x + 1$ and of $x^4 + x^3 + x^2 + x + 1$ over $\mathbb{F}_2$, and show that $x^6 + x^3 + 1$ has order $9$.
7. [M25] Count the primitive polynomials of degree $8$ over $\mathbb{F}_2$, and of degree $2$ over $\mathbb{F}_3$, and list the latter.
8. [M30] Show that a monic irreducible $f$ of degree $n$ over $\mathbb{F}_2$ is primitive if and only if $f \nmid x^{(2^n - 1)/r} - 1$ for each prime $r$ dividing $2^n - 1$. Use it to prove that $x^6 + x + 1$ is primitive.
9. [M25] For $f$ monic of degree $n$ with $f(0) \ne 0$ let $f^*(x) = f(0)^{-1} x^n f(1/x)$. Show that $f$ is irreducible if and only if $f^*$ is, and then that the two have the same order.

### Lean

Mathlib has the Möbius function and the inversion formula (`ArithmeticFunction.sum_eq_iff_sum_mul_moebius_eq`), the splitting field of $x^{p^n} - x$ (`GaloisField`) and the cyclic Galois group of an extension of finite fields, and it proves the main step of Theorem P6.7.41, that an irreducible $f$ over $\mathbb{F}_q$ divides $x^{q^n} - x$ exactly when its degree divides $n$ (`Irreducible.natDegree_dvd_iff_dvd_X_pow_card_pow_sub_X`). It does not state Gauss's formula for the number of irreducible polynomials, nor the count of primitive polynomials, so these two theorems are not stated in the project yet. The tables of this section come from a search over all polynomials of small degree, which the reader can repeat with a short program, and not from Lean.

### Notes and history

The formula for the number of irreducible polynomials is due to Gauss, who stated it for a prime modulus, and the use of Möbius inversion for it is classical. TAOCP Section 3.2.2 uses primitive polynomials, in particular trinomials, for the sequences of shift registers. TAOCP Section 4.6.2 uses the factorization of $x^{q^n} - x$ for the distinct degree method of Chapter 11. `LiNi97` treats the irreducible polynomials in its Chapter 3, and `GaGe13` Chapter 14 uses them for factoring.
