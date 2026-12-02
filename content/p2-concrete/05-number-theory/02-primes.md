---
title: Primes and factorization
sources: [GKP94, Knu97]
reads_with: [GKP94:4.2, GKP94:4.3, GKP94:4.4]
requires: [P1, P2.4]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Primes and factorization

### Statement

Every integer greater than $1$ is made of primes, and the point is not only that a factorization exists but that it is unique: each integer then has a well defined list of exponents, and questions about divisors, gcds and factorials become questions about these lists. The exponent list also gives the exact power of a prime in $n!$, which is eq. 1.2.5(8). The letter $p$ always stands for a prime.

**Definition P2.5.26 (prime).** An integer $p \ge 2$ is prime when its only positive divisors are $1$ and $p$. An integer $n \ge 2$ that is not prime is composite. The integer $1$ is neither prime nor composite.

**Example P2.5.27.** The primes below $50$ are $2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47$. There are $15$ of them. The number $2$ is the only even prime, since each other even number has the divisor $2$.

**Example P2.5.28.** The number $91$ seems prime, but $91 = 7 \cdot 13$. To test $n$, it is enough to try the divisors $d$ with $2 \le d \le \sqrt{n}$: if $n = ab$ with $1 < a \le b$, then $a^2 \le ab = n$, so the smaller factor is at most $\sqrt n$. For $n = 97$ the trial divisors are $2, \dots, 9$, none of them divides $97$, so $97$ is prime.

Existence of a factorization needs a prime divisor, and the smallest divisor above $1$ is one.

**Lemma P2.5.29 (a least divisor is prime).** Each integer $n \ge 2$ has a prime divisor. The least divisor $d \ge 2$ of $n$ is prime.

Lean: `Nat.exists_prime_and_dvd` and `Nat.minFac_prime` in Mathlib.

*Proof.* The set of divisors $d \ge 2$ of $n$ holds $n$, so it has a least element $d$. If $d$ had a divisor $e$ with $1 < e < d$, then $e \mid n$ by transitivity, and $e$ would be a smaller divisor of $n$. So $d$ is prime. $\square$

Uniqueness hangs on a property that composite numbers lack: a prime that divides a product divides one of the factors. Since $6 \mid 2 \cdot 3$ but $6$ divides neither factor, the property singles out primes.

**Lemma P2.5.30 (Euclid's lemma).** If $p \mid ab$, then $p \mid a$ or $p \mid b$. More generally, if $p$ divides a product $a_1 a_2 \cdots a_k$, then it divides one of the factors.

Lean: `Nat.Prime.dvd_mul` in Mathlib.

*Proof.* A prime is coprime to everything it does not divide, so cancellation applies. Let $p \mid ab$ and $p \nmid a$. The gcd of $p$ and $a$ is a positive divisor of $p$, so it is $1$ or $p$. It is not $p$, since $p \nmid a$. So $p \perp a$, and the corollary of Section 5.1 on cancelling a coprime factor gives $p \mid b$. The general form follows by induction on $k$, with $a = a_1 \cdots a_{k-1}$ and $b = a_k$. $\square$

**Theorem P2.5.31 (unique factorization).** Each integer $n \ge 1$ is a product of primes,
$$n = p_1 p_2 \cdots p_k, \qquad p_1 \le p_2 \le \cdots \le p_k,$$
and the list $p_1, \dots, p_k$ is the same for each such product. The case $n = 1$ is the empty product, with $k = 0$.

Lean: `Nat.prod_primeFactorsList` and `Nat.primeFactorsList_unique` in Mathlib.

*Proof.* See the proof section. $\square$

Group the equal primes: $n = \prod_p p^{e_p}$, where the product runs over all primes and only finitely many exponents $e_p$ are not $0$. This is the canonical form of $n$, and the exponents deserve a notation.

**Definition P2.5.32 (exponent of a prime).** For $n \ge 1$, the exponent $\nu_p(n)$ is the exponent $e_p$ of $p$ in the canonical form of $n$. Equally, $\nu_p(n)$ is the largest $e$ with $p^e \mid n$.

**Example P2.5.33.** $360 = 2^3 \cdot 3^2 \cdot 5$, so $\nu_2(360) = 3$, $\nu_3(360) = 2$, $\nu_5(360) = 1$ and $\nu_p(360) = 0$ for each other prime $p$.

**Example P2.5.34.** Exponents add under multiplication: $\nu_p(mn) = \nu_p(m) + \nu_p(n)$, since the canonical form of $mn$ is the product of those of $m$ and $n$. For instance $5040 = 7! = 2^4 \cdot 3^2 \cdot 5 \cdot 7$, and $\nu_2(5040) = \nu_2(2) + \nu_2(4) + \nu_2(6) = 1 + 2 + 1 = 4$.

The gcd and the lcm can be read off the exponents.

**Corollary P2.5.35 (gcd and lcm by exponents).** For $m \ge 1$ and $n \ge 1$ and each prime $p$,
$$\nu_p(\gcd(m, n)) = \min(\nu_p(m), \nu_p(n)), \qquad \nu_p(\operatorname{lcm}(m, n)) = \max(\nu_p(m), \nu_p(n)).$$

Lean: `Nat.factorization_gcd` and `Nat.factorization_lcm` in Mathlib.

*Proof.* By uniqueness, $d \mid m$ if and only if $\nu_p(d) \le \nu_p(m)$ for each $p$. So the common divisors of $m$ and $n$ are the $d$ with $\nu_p(d) \le \min(\nu_p(m), \nu_p(n))$ for each $p$, and the largest of them has equality at each $p$. The lcm is the same with $\ge$ and $\max$. $\square$

A finite list of primes can always be extended: the proof builds a number that none of them divides.

**Theorem P2.5.36 (infinitely many primes).** For each $n$ there is a prime $p > n$.

Lean: `Nat.exists_infinite_primes` in Mathlib, in the form $\exists p, \, n \le p \wedge p \text{ prime}$.

*Proof.* Let $N = n! + 1$. By the first lemma, $N$ has a prime divisor $p$. If $p \le n$, then $p \mid n!$, and so $p \mid N - n! = 1$, which is false. So $p > n$. $\square$

Counting the factors $p$ in $n!$ one multiple at a time gives a sum of floors, and the sum is exact.

**Theorem P2.5.37 (Legendre's formula).** For each prime $p$ and each $n \ge 0$,
$$\nu_p(n!) = \sum_{k \ge 1} \left\lfloor \frac{n}{p^k} \right\rfloor = \left\lfloor \frac{n}{p} \right\rfloor + \left\lfloor \frac{n}{p^2} \right\rfloor + \left\lfloor \frac{n}{p^3} \right\rfloor + \cdots.$$
The sum is finite: its terms are $0$ once $p^k > n$. This is eq. 1.2.5(8).

Lean: `padicValNat_factorial` in Mathlib, with the sum over $1 \le k < b$ for any $b$ with $\log_p n < b$.

*Proof.* See the proof section. $\square$

The same count has a form in terms of the digits of $n$ in base $p$.

**Corollary P2.5.38 (Legendre's formula by digits).** Let $s_p(n)$ be the sum of the digits of $n$ in base $p$. Then
$$\nu_p(n!) = \frac{n - s_p(n)}{p - 1}.$$

Lean: `Nat.Prime.sub_one_mul_multiplicity_factorial` in Mathlib, in the form $(p - 1)\,\nu_p(n!) = n - s_p(n)$.

*Proof.* See the proof section. $\square$

### Proof

**Existence of the factorization.** Split off one prime and apply the statement to the smaller cofactor, by induction on $n$. For $n = 1$ the empty product works. Let $n \ge 2$ and suppose each $m$ with $1 \le m < n$ is a product of primes. By the first lemma $n$ has a prime divisor $p$. Then $n = p \cdot (n/p)$ with $1 \le n/p < n$. The induction hypothesis writes $n/p$ as a product of primes, and the factor $p$ completes a product for $n$. Sort the factors to get $p_1 \le \cdots \le p_k$.

**Uniqueness of the factorization.** A least counterexample, with a prime cancelled, gives a smaller one. Suppose that some $n$ has two different sorted lists, and let $n$ be the least such number. Write
$$n = p_1 p_2 \cdots p_k = q_1 q_2 \cdots q_l.$$
Here $n \ge 2$, since $1$ has only the empty list. So $k \ge 1$ and $l \ge 1$. The prime $p_1$ divides $q_1 \cdots q_l$, so by Euclid's lemma $p_1 \mid q_j$ for some $j$. The only prime divisor of the prime $q_j$ is $q_j$, so $p_1 = q_j$. Cancel this prime from both products. The quotient $n / p_1$ has the two lists with one copy of $p_1$ removed. These two lists are different, since the full lists were different and the same prime left both. But $n / p_1 < n$, and $n$ was the least number with two lists. This is a contradiction. So no $n$ has two lists.

Note where the proof uses Euclid's lemma. That lemma came from Bézout's identity, so unique factorization rests on Euclid's algorithm. In some number systems other than the integers the lemma fails, and factorization into irreducible elements is not unique. A standard example is $6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$ among the numbers $a + b\sqrt{-5}$.

**Legendre's formula.** Write $n! = 1 \cdot 2 \cdots n$. Since $\nu_p$ of a product is the sum of the values $\nu_p$ of the factors,
$$\nu_p(n!) = \sum_{j=1}^{n} \nu_p(j).$$
Now count in a different order. The value $\nu_p(j)$ is the number of $k \ge 1$ with $p^k \mid j$. So
$$\sum_{j=1}^{n} \nu_p(j) = \sum_{j=1}^{n} \sum_{k \ge 1} [\, p^k \mid j \,] = \sum_{k \ge 1} \sum_{j=1}^{n} [\, p^k \mid j \,].$$
The inner sum counts the multiples of $p^k$ in $\{1, \dots, n\}$. These are $p^k, 2p^k, \dots, \lfloor n/p^k \rfloor p^k$, so there are $\lfloor n / p^k \rfloor$ of them. This gives the formula. The exchange of the two sums is allowed, since only finitely many terms are not $0$.

**Legendre's formula by digits.** Add up the floors digit by digit. Write $n = d_r p^r + \cdots + d_1 p + d_0$ in base $p$, with digits $0 \le d_i < p$. Then $\lfloor n / p^k \rfloor = d_r p^{r-k} + \cdots + d_{k+1} p + d_k$ for $1 \le k \le r$, since the rest $d_{k-1} p^{k-1} + \cdots + d_0$ is less than $p^k$. Add over $k$. The digit $d_i$ appears in the terms $k = 1, \dots, i$, with weights $p^{i-1}, p^{i-2}, \dots, 1$. Their sum is
$$p^{i-1} + \cdots + p + 1 = \frac{p^i - 1}{p - 1}.$$
So
$$\nu_p(n!) = \sum_{i=0}^{r} d_i \frac{p^i - 1}{p - 1} = \frac{\sum_i d_i p^i - \sum_i d_i}{p - 1} = \frac{n - s_p(n)}{p - 1}.$$

### Examples

**Example P2.5.39.** The exponents of the small primes in $100!$ show Legendre's formula at work. For $p = 2$ the terms are
$$\lfloor 100/2 \rfloor + \lfloor 100/4 \rfloor + \lfloor 100/8 \rfloor + \lfloor 100/16 \rfloor + \lfloor 100/32 \rfloor + \lfloor 100/64 \rfloor = 50 + 25 + 12 + 6 + 3 + 1 = 97.$$
For $p = 3$: $33 + 11 + 3 + 1 = 48$. For $p = 5$: $20 + 4 = 24$. For $p = 7$: $14 + 2 = 16$. The digit form checks the first value: $100 = 1100100_2$ has three $1$ digits, and $(100 - 3)/1 = 97$. It also checks the value for $p = 3$: $100 = 10201_3$ has digit sum $4$, and $(100 - 4)/2 = 48$.

**Example P2.5.40.** The number of zeros at the end of $n!$ in decimal is $\min(\nu_2(n!), \nu_5(n!))$, since $10 = 2 \cdot 5$. The exponent of $5$ is the smaller one, since each term $\lfloor n/5^k \rfloor$ is at most the term $\lfloor n/2^k \rfloor$. So $100!$ ends in $24$ zeros, and $1000!$ ends in $200 + 40 + 8 + 1 = 249$ zeros.

**Example P2.5.41.** The proof of the infinity of primes does not claim that $n! + 1$ is prime, only that its prime factors are large. For $n = 5$, $5! + 1 = 121 = 11^2$: the new prime is $11$. For $n = 4$, $4! + 1 = 25 = 5^2$. Likewise $2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 + 1 = 30031$, is $59 \cdot 509$, and both factors exceed $13$, as the argument says they must.

**Example P2.5.42.** The gcd and the lcm by exponents need only the two canonical forms. Take $m = 360 = 2^3 \cdot 3^2 \cdot 5$ and $n = 1001 \cdot 6 = 6006 = 2 \cdot 3 \cdot 7 \cdot 11 \cdot 13$. Then
$$\gcd(360, 6006) = 2 \cdot 3 = 6, \qquad \operatorname{lcm}(360, 6006) = 2^3 \cdot 3^2 \cdot 5 \cdot 7 \cdot 11 \cdot 13 = 360360.$$
The check of Section 5.1 holds: $6 \cdot 360360 = 2162160 = 360 \cdot 6006$.

**Example P2.5.43.** The canonical form also counts divisors. A positive divisor of $n = \prod p^{e_p}$ is $\prod p^{f_p}$ with $0 \le f_p \le e_p$, and each choice of the $f_p$ gives a different divisor by uniqueness. So $n$ has $\prod_p (e_p + 1)$ positive divisors. For $360$ that is $(3+1)(2+1)(1+1) = 24$.

### Exercises

Exercises 1, 2 and 4 are computations in the style of the examples. Exercises 3, 6 and 8 prove short statements by the methods of the section. Exercise 5 changes the base of the zero counting, and Exercise 7 uses Legendre's formula on a binomial coefficient.

1. [10] Factor $9991$ and $10001$ into primes.
2. [15] Compute $N = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 + 1$ and its prime factors. Explain without the factors why no prime $p \le 13$ divides $N$.
3. [M20] Prove that $n^4 + 64$ is composite for each integer $n \ge 1$.
4. [12] Compute $\nu_2(50!)$, $\nu_3(50!)$, $\nu_5(50!)$ and $\nu_7(50!)$. How many zeros are at the end of $50!$ in decimal?
5. [M20] How many zeros are at the end of $2024!$ when it is written in base $12$?
6. [M20] Prove that $\nu_2(n!) = n - s_2(n)$, where $s_2(n)$ is the number of $1$ digits of $n$ in binary. Find all $n \ge 1$ with $\nu_2(n!) = n - 1$.
7. [M25] Let $n \ge 1$, and let $p^e$ be the largest power of the prime $p$ that divides $\binom{2n}{n} = (2n)!/(n!)^2$. Prove that $p^e \le 2n$.
8. [M22] Prove that an integer $n \ge 1$ is a perfect square if and only if it has an odd number of positive divisors.

### Lean

Mathlib proves the first half of this section as stated: the least prime divisor, Euclid's lemma and the infinity of primes. A factorization is represented twice, as the sorted list of prime factors, which carries existence and uniqueness, and as a finitely supported function from primes to exponents, whose value at $p$ is $\nu_p(n)$; the rules for the gcd and the lcm are stated for that function.

Legendre's formula is proved with a bound $b$ above $\log_p n$ and a sum of floors for $1 \le i < b$, so the infinite sum of the text is the case in which the omitted terms vanish. The digit form is proved as well, as $(p-1)\,\nu_p(n!) = n - s_p(n)$.

### Notes and history

Euclid proved the infinity of primes in Book IX of the *Elements*, with a product of primes plus one. The existence of the factorization is also in the *Elements*, but a clear statement and proof of its uniqueness first appear in Gauss's *Disquisitiones Arithmeticae* of 1801. Legendre gave the formula for $\nu_p(n!)$ in his *Essai sur la théorie des nombres* of 1808; TAOCP states it as eq. 1.2.5(8). Exercise 7 above is a first step to the exponent of a prime in a binomial coefficient, a question that the exercises of Section 1.2.6 of TAOCP take further.

Section 4.5.4 of TAOCP studies factoring and primality tests; the trial division of Example P2.5.28 is the first and slowest method. The distribution of primes, the prime number theorem and the sieve of Eratosthenes are topics of P6.
