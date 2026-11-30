---
title: Solutions to Chapter 5
sources: [GKP94]
level: guide
status: drafted
drafted_by: writer@claude-opus-5-5
reviewed_by: []
---
## Solutions to Chapter 5: Divisibility, primes, gcd and congruences

### Section 5.1: Divisibility and the greatest common divisor

**Exercise 5.1-1.** The pairs are $(2310, 1001)$, then $(1001, 308)$ since $2310 = 2 \cdot 1001 + 308$, then $(308, 77)$ since $1001 = 3 \cdot 308 + 77$, then $(77, 0)$ since $308 = 4 \cdot 77$. The algorithm stops after three passes with $\gcd(2310, 1001) = 77$. Check: $2310 = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 11$ and $1001 = 7 \cdot 11 \cdot 13$, and the common part is $7 \cdot 11 = 77$.

**Exercise 5.1-2.** Divide $n^2 + 1$ by $n + 1$: $n^2 + 1 = (n + 1)(n - 1) + 2$. By the step of Euclid, $\gcd(n^2 + 1, n + 1) = \gcd(n + 1, 2)$. (The step uses the remainder, and $2$ is the remainder when $n + 1 > 2$; for $n \le 1$ the same identity holds by rule (iii) of the rules of divisibility.) So the gcd is $2$ when $n$ is odd and $1$ when $n$ is even. Check: $n = 3$ gives $\gcd(10, 4) = 2$, and $n = 4$ gives $\gcd(17, 5) = 1$.

**Exercise 5.1-3.** The rows $(r, a, b)$ are $(391, 1, 0)$ and $(299, 0, 1)$ at the start. Then $q = 1$ gives $(92, 1, -1)$; $q = 3$ gives $(23, -3, 4)$; $q = 4$ gives $(0, 13, -17)$. So $\gcd(391, 299) = 23$ with $a = -3$ and $b = 4$. Check: $-3 \cdot 391 + 4 \cdot 299 = -1173 + 1196 = 23$. The last row gives $391 = 17 \cdot 23$ and $299 = 13 \cdot 23$.

**Exercise 5.1-4.** For $k = 0$ both sides are $0$. Let $k > 0$ and $g = \gcd(m, n)$. The number $kg$ divides $km$ and $kn$. By Bézout, $g = am + bn$, so $kg = a(km) + b(kn)$. Each common divisor of $km$ and $kn$ divides this combination, that is $kg$. So $kg$ is a common divisor that each common divisor divides. When $m$ and $n$ are not both $0$, it is positive, and by rule (iv) it is the largest common divisor. When $m = n = 0$ both sides are $0$.

A second proof uses Euclid's algorithm: the run on $(km, kn)$ is the run on $(m, n)$ with every number multiplied by $k$, since $(km) \bmod (kn) = k (m \bmod n)$ for $k > 0$ (the distributive law of Section 4.3).

**Exercise 5.1-5.** Use the exponents of Section 5.2. Fix a prime $p$ and let $x$, $y$, $z$ be the exponents of $p$ in $a$, $b$, $c$. The exponent of $p$ in $\gcd(ab, bc, ca)$ is $\min(x + y, y + z, z + x)$. The least of the three pairwise sums leaves out the largest of $x$, $y$, $z$, so it equals $x + y + z - \max(x, y, z)$. Hence the exponent of $p$ in $abc / \gcd(ab, bc, ca)$ is $\max(x, y, z)$, the exponent of $p$ in $\operatorname{lcm}(a, b, c)$. Since this holds for each $p$, the two numbers are equal.

For the example take $a = 4$, $b = 6$, $c = 10$. Then $\gcd(a, b, c) = 2$ and $\operatorname{lcm}(a, b, c) = 60$, with product $120$, but $abc = 240$. The formula gives $240 / \gcd(24, 60, 40) = 240 / 4 = 60$.

**Exercise 5.1-6.** An amount is $6i + 15j = 3(2i + 5j)$ with $i, j \ge 0$. So it is a multiple of $3$, and the question is which $k$ have the form $2i + 5j$. The values $k = 0$ and $k = 2$ do. The values $k = 1$ and $k = 3$ do not: $j = 0$ leaves an odd $k$ that is not $2i$, and $j \ge 1$ gives $k \ge 5$. Each even $k$ is $2i$. Each odd $k \ge 5$ is $5 + 2i$. So $k$ can be each nonnegative integer except $1$ and $3$, and the machine takes exactly the multiples of $3$ except $3$ and $9$. From $0$ to $60$ these are $0, 6, 12, 15, 18, 21, \dots, 57, 60$: all multiples of $3$ in the range except $3$ and $9$.

**Exercise 5.1-7.** Number the rows of the run $0, 1, \dots, t + 1$, with $r_0 = m$, $r_1 = n$, $r_t = g$ and $r_{t+1} = 0$. Row $j + 1$ is row $j - 1$ minus $q_j$ times row $j$, where $q_j = \lfloor r_{j-1} / r_j \rfloor \ge 1$. The output is $(a_t, b_t)$.

First, the signs alternate and the sizes grow. The column $a$ starts $a_0 = 1$, $a_1 = 0$, $a_2 = 1$. By induction on $j$, $a_j$ has the sign $(-1)^j$ for $j \ge 2$, and $|a_{j+1}| = |a_{j-1}| + q_j |a_j|$ for $j \ge 1$, since $a_{j-1}$ and $-q_j a_j$ have the same sign (or one of them is $0$). So $|a_1| \le |a_2| \le \cdots \le |a_{t+1}|$. The column $b$ starts $b_0 = 0$, $b_1 = 1$, $b_2 = -q_1$, and in the same way $|b_1| \le |b_2| \le \cdots \le |b_{t+1}|$.

Second, the last row. The number $D_j = a_j b_{j+1} - a_{j+1} b_j$ is $1$ for $j = 0$, and each pass changes its sign, since $a_{j+2} = a_j - q a_{j+1}$ and $b_{j+2} = b_j - q b_{j+1}$. So $D_t = \pm 1$, and $\gcd(a_{t+1}, b_{t+1}) = 1$. Now $a_{t+1} m + b_{t+1} n = r_{t+1} = 0$. Divide by $g$: $a_{t+1} (m/g) = -b_{t+1} (n/g)$, with $m/g \perp n/g$. So $n/g \mid a_{t+1}$ by the corollary on cancelling a coprime factor. Write $a_{t+1} = c \, n/g$. Then $b_{t+1} = -c \, m/g$. The integer $c$ divides both $a_{t+1}$ and $b_{t+1}$, which are coprime, so $c = \pm 1$. Hence $|a_{t+1}| = n/g$ and $|b_{t+1}| = m/g$.

Together, $|a_t| \le |a_{t+1}| = n/g$ and $|b_t| \le |b_{t+1}| = m/g$. The run on $(1517, 943)$ in Section 5.1 shows the last row $(-23, 37)$ and the output $(5, -8)$. A check by machine of all pairs $m > n > 0$ with $m < 700$ found no exception.

### Section 5.2: Primes and factorization

**Exercise 5.2-1.** $9991 = 10000 - 9 = 100^2 - 3^2 = 97 \cdot 103$, and both factors are prime (no prime up to $\sqrt{103} < 11$ divides either). For $10001$, trial division by the primes $2, 3, 5, 7, 11, \dots$ finds the first divisor at $73$: $10001 = 73 \cdot 137$. Both factors are prime, since no prime up to $11$ divides $137$.

**Exercise 5.2-2.** $N = 30030 + 1 = 30031$. For each prime $p \le 13$, $p$ divides $30030$, so $N \equiv 1 \pmod{p}$ and $p \nmid N$. Trial division gives $30031 = 59 \cdot 509$, and $509$ is prime (it has no prime divisor up to $22$). Both factors exceed $13$, as they must. So $N$ is not prime, and the proof of the infinity of primes does not claim that it is.

**Exercise 5.2-3.** Complete the square:
$$n^4 + 64 = (n^2 + 8)^2 - 16n^2 = (n^2 - 4n + 8)(n^2 + 4n + 8).$$
The first factor is $(n - 2)^2 + 4 \ge 4$, and the second is larger than the first for $n \ge 1$. So both factors exceed $1$, and $n^4 + 64$ is composite. For example $n = 1$ gives $65 = 5 \cdot 13$, and $n = 3$ gives $145 = 5 \cdot 29$.

**Exercise 5.2-4.** By Legendre's formula:
$$\nu_2(50!) = 25 + 12 + 6 + 3 + 1 = 47, \qquad \nu_3(50!) = 16 + 5 + 1 = 22,$$
$$\nu_5(50!) = 10 + 2 = 12, \qquad \nu_7(50!) = 7 + 1 = 8.$$
The number of zeros at the end is $\min(47, 12) = 12$. Check of $\nu_2$ by digits: $50 = 110010_2$ has three $1$ digits, and $50 - 3 = 47$.

**Exercise 5.2-5.** Since $12 = 2^2 \cdot 3$, the power $12^z$ divides $2024!$ exactly when $2z \le \nu_2(2024!)$ and $z \le \nu_3(2024!)$. Here $2024 = 11111101000_2$ has seven $1$ digits, so $\nu_2 = 2024 - 7 = 2017$. And
$$\nu_3 = 674 + 224 + 74 + 24 + 8 + 2 = 1006.$$
So the number of zeros is $\min(\lfloor 2017/2 \rfloor, 1006) = \min(1008, 1006) = 1006$. A direct computation of $2024!$ confirms it.

**Exercise 5.2-6.** The digit form of Legendre's formula with $p = 2$ gives $\nu_2(n!) = (n - s_2(n))/1$. The value is $n - 1$ exactly when $s_2(n) = 1$, that is when $n$ has a single $1$ digit in binary. So the answer is the powers of $2$: $n = 1, 2, 4, 8, \dots$.

**Exercise 5.2-7.** By Legendre's formula,
$$\nu_p\binom{2n}{n} = \nu_p((2n)!) - 2\nu_p(n!) = \sum_{k \ge 1} \left( \left\lfloor \frac{2n}{p^k} \right\rfloor - 2 \left\lfloor \frac{n}{p^k} \right\rfloor \right).$$
For each real $x$, $\lfloor 2x \rfloor - 2\lfloor x \rfloor$ is $0$ or $1$: write $x = \lfloor x \rfloor + f$ with $0 \le f < 1$, and the value is $\lfloor 2f \rfloor$. So each term of the sum is $0$ or $1$. A term with $p^k > 2n$ is $0 - 0 = 0$. So $e$ is at most the number of $k \ge 1$ with $p^k \le 2n$, and then $p^e \le 2n$. Check: $\binom{20}{10} = 184756 = 2^2 \cdot 11 \cdot 13 \cdot 17 \cdot 19$, and each prime power is at most $20$.

**Exercise 5.2-8.** Pair each positive divisor $d$ of $n$ with $n/d$. The pairing is a map of the set of divisors to itself, and applying it twice gives $d$ back. A divisor is paired with itself exactly when $d = n/d$, that is $d^2 = n$. So the divisors that are not paired with themselves come in pairs of two, and the number of divisors is odd if and only if there is a $d$ with $d^2 = n$. A second proof: the number of divisors is $\prod_p (e_p + 1)$, which is odd exactly when each $e_p$ is even.

### Section 5.3: Congruences

**Exercise 5.3-1.** $1000 + 1 = 1001 = 7 \cdot 143$, so $1000 \equiv -1 \pmod{7}$ holds. $2^{10} - 1 = 1023 = 11 \cdot 93$, so $2^{10} \equiv 1 \pmod{11}$ holds as well. (The second one is also Fermat's theorem of Section 5.4 with $p = 11$.)

**Exercise 5.3-2.** Since $p > 3$ is prime, $p$ is odd and $3 \nmid p$. Write $p^2 - 1 = (p - 1)(p + 1)$. The factors are consecutive even numbers, so one of them is a multiple of $4$ and the other a multiple of $2$; hence $8 \mid p^2 - 1$. Of the three consecutive numbers $p - 1$, $p$, $p + 1$, one is a multiple of $3$, and it is not $p$; hence $3 \mid p^2 - 1$. Since $8 \perp 3$, Law D gives $24 \mid p^2 - 1$.

**Exercise 5.3-3.** The rows $(r, a, b)$ for $m = 60$, $n = 17$ are $(60, 1, 0)$, $(17, 0, 1)$, then $(9, 1, -3)$ with $q = 3$, $(8, -1, 4)$ with $q = 1$, $(1, 2, -7)$ with $q = 1$. So $2 \cdot 60 - 7 \cdot 17 = 1$, and $17 \cdot (-7) \equiv 1 \pmod{60}$. The inverse is $-7 \equiv 53$. Check: $17 \cdot 53 = 901 = 15 \cdot 60 + 1$.

**Exercise 5.3-4.** Here $\gcd(91, 154) = 7$, and $7 \mid 35$, so there are $7$ solutions modulo $154$. Divide by $7$ (Law C): $13x \equiv 5 \pmod{22}$. The inverse of $13$ modulo $22$ is $17$, since $13 \cdot 17 = 221 = 10 \cdot 22 + 1$. So $x \equiv 85 \equiv 19 \pmod{22}$. The solutions modulo $154$ are
$$x \equiv 19, 41, 63, 85, 107, 129, 151 \pmod{154}.$$
Check one: $91 \cdot 19 = 1729 = 11 \cdot 154 + 35$.

**Exercise 5.3-5.** Solve one congruence at a time. From $x \equiv 3 \pmod{25}$, $x = 3 + 25t$. Modulo $9$: $3 + 25t \equiv 3 + 7t \equiv 2$, so $7t \equiv 8 \pmod 9$. The inverse of $7$ modulo $9$ is $4$, since $28 \equiv 1$. So $t \equiv 32 \equiv 5$, and $x \equiv 3 + 125 = 128 \pmod{225}$. Write $x = 128 + 225u$. Modulo $4$: $128 + 225u \equiv u \equiv 1$. So $u = 1$ gives the least positive solution $x = 353$. Check: $353 = 88 \cdot 4 + 1 = 39 \cdot 9 + 2 = 14 \cdot 25 + 3$.

**Exercise 5.3-6.** Write $n = b_0 + b_1 \cdot 1000 + b_2 \cdot 1000^2 + \cdots$ with blocks $0 \le b_i < 1000$. Since $1000 \equiv -1 \pmod{1001}$, Law A gives $1000^i \equiv (-1)^i$, and so $n \equiv b_0 - b_1 + b_2 - \cdots \pmod{1001}$. The same congruence holds modulo each divisor $7$, $11$, $13$ of $1001$. For $n = 123456789$ the blocks are $789$, $456$, $123$, and $789 - 456 + 123 = 456$. Then $456 = 65 \cdot 7 + 1 = 41 \cdot 11 + 5 = 35 \cdot 13 + 1$. So $123456789$ is $1$ modulo $7$, $5$ modulo $11$ and $1$ modulo $13$. A direct division confirms all three.

**Exercise 5.3-7.** If $x^2 \equiv 1 \pmod p$, then $p \mid (x - 1)(x + 1)$, and Euclid's lemma gives $p \mid x - 1$ or $p \mid x + 1$. So $x \equiv \pm 1$. (For $p = 2$ the two values coincide.)

For $105 = 3 \cdot 5 \cdot 7$, Law D says that $x^2 \equiv 1 \pmod{105}$ holds exactly when it holds modulo $3$, $5$ and $7$, that is when $x \equiv \pm 1$ modulo each of them. That gives $2^3 = 8$ choices of signs, and by the Chinese remainder theorem each choice gives one class modulo $105$. The eight solutions are
$$x \equiv 1, 29, 34, 41, 64, 71, 76, 104 \pmod{105}.$$
For example $29 \equiv -1 \pmod 3$, $29 \equiv -1 \pmod 5$ and $29 \equiv 1 \pmod 7$, and $29^2 = 841 = 8 \cdot 105 + 1$. The solutions come in pairs $x$ and $105 - x$.

**Exercise 5.3-8.** The two congruences say $r \mid a - b$ and $s \mid a - b$, that is $a - b$ is a common multiple of $r$ and $s$. By the theorem of Section 5.1 on the gcd times the lcm, the common multiples of $r$ and $s$ are exactly the multiples of $\operatorname{lcm}(r, s)$. So the two congruences hold together if and only if $\operatorname{lcm}(r, s) \mid a - b$. When $r \perp s$, $\operatorname{lcm}(r, s) = rs/\gcd(r, s) = rs$, which is Law D.

### Section 5.4: The theorems of Fermat, Euler and Wilson

**Exercise 5.4-1.** $1000 = 2^3 \cdot 5^3$, so $\varphi(1000) = 2^2 \cdot 1 \cdot 5^2 \cdot 4 = 400$. $1001 = 7 \cdot 11 \cdot 13$, so $\varphi(1001) = 6 \cdot 10 \cdot 12 = 720$. $1024 = 2^{10}$, so $\varphi(1024) = 2^9 = 512$.

**Exercise 5.4-2.** By Fermat, $3^6 \equiv 1 \pmod{7}$. Since $1000 = 166 \cdot 6 + 4$, $3^{1000} \equiv 3^4 = 81 \equiv 4 \pmod{7}$. Modulo $13$, a shorter cycle exists: $3^3 = 27 \equiv 1$. Since $1000 = 333 \cdot 3 + 1$, $3^{1000} \equiv 3 \pmod{13}$.

**Exercise 5.4-3.** Euler's theorem with $\varphi(100) = 40$ would do. A shorter cycle exists: $7^2 = 49$ and $7^4 = 2401 \equiv 1 \pmod{100}$. Since $2026 = 506 \cdot 4 + 2$, $7^{2026} \equiv 7^2 = 49 \pmod{100}$. The last two digits are $49$.

**Exercise 5.4-4.** Let $a \perp 1105$. Then $a$ is coprime to each of $5$, $13$ and $17$. Fermat gives $a^4 \equiv 1 \pmod 5$, $a^{12} \equiv 1 \pmod{13}$ and $a^{16} \equiv 1 \pmod{17}$. The exponent $1104$ is a multiple of $4$, $12$ and $16$: $1104 = 4 \cdot 276 = 12 \cdot 92 = 16 \cdot 69$. So $a^{1104} \equiv 1$ modulo each of the three primes. The primes are pairwise coprime, so Law D, applied twice, gives $a^{1104} \equiv 1 \pmod{1105}$. A composite number with this property is called a Carmichael number. A machine check of all $a < 1105$ with $a \perp 1105$ confirms the result.

**Exercise 5.4-5.** Let $\varphi(n) = 12$ and $p \mid n$. Then $p - 1$ divides $\varphi(n)$ by the product formula, so $p - 1 \in \{1, 2, 3, 4, 6, 12\}$ and $p \in \{2, 3, 5, 7, 13\}$. Also $p^2 \mid n$ forces $p \mid 12$, so only $2$ and $3$ can appear squared.

If $5 \mid n$, write $n = 5m$ with $5 \perp m$ (since $5^2 \nmid n$); then $\varphi(m) = 3$. No $m$ has $\varphi(m) = 3$: the value is $1$ for $m \le 2$ and even for $m \ge 3$. So $5 \nmid n$.

If $13 \mid n$, then $n = 13m$ with $\varphi(m) = 1$, so $m \in \{1, 2\}$ and $n \in \{13, 26\}$. If $7 \mid n$ and $13 \nmid n$, then $n = 7m$ with $\varphi(m) = 2$ and $m$ built from $2$ and $3$: $m \in \{3, 4, 6\}$, and $n \in \{21, 28, 42\}$. Otherwise $n = 2^a 3^b$. With $a, b \ge 1$, $\varphi(n) = 2^{a-1} \cdot 2 \cdot 3^{b-1} = 2^a 3^{b-1} = 12$ gives $a = 2$, $b = 2$, $n = 36$. With $b = 0$, $\varphi(n) = 2^{a-1}$ is a power of $2$; with $a = 0$, $\varphi(n) = 2 \cdot 3^{b-1}$ is not $12$. So the answer is $n \in \{13, 21, 26, 28, 36, 42\}$. The cases cover each $n$, since the primes and their exponents are limited as above. A search by machine up to $n = 200$ finds the same six values.

**Exercise 5.4-6.** Wilson gives $(p - 1)! \equiv -1$. Also $(p - 1)! = (p - 1)(p - 2)! \equiv -(p - 2)!$. So $(p - 2)! \equiv 1 \pmod p$. For $p = 53$: $51! \equiv 1$, and $51! = 51 \cdot 50! \equiv -2 \cdot 50!$. So $-2 \cdot 50! \equiv 1$. The inverse of $2$ modulo $53$ is $27$, so $50! \equiv -27 \equiv 26 \pmod{53}$. A direct computation of $50! \bmod 53$ gives $26$.

**Exercise 5.4-7.** $2730 = 2 \cdot 3 \cdot 5 \cdot 7 \cdot 13$, a product of distinct primes. For each of these primes $p$, $p - 1 \in \{1, 2, 4, 6, 12\}$ divides $12$. If $p \nmid a$, Fermat gives $a^{p-1} \equiv 1$, so $a^{12} = (a^{p-1})^{12/(p-1)} \equiv 1$ and $a^{13} \equiv a \pmod p$. If $p \mid a$, both sides are $\equiv 0$. So $p \mid a^{13} - a$ for each of the five primes. They are pairwise coprime, and Law D gives $2730 \mid a^{13} - a$. A check of all $a$ from $0$ to $2729$ confirms it.

**Exercise 5.4-8.** For $n = 2$ the sum is $1 = 2 \cdot 1/2$. Let $n \ge 3$. The map $k \mapsto n - k$ sends the numbers $k \in \{1, \dots, n - 1\}$ with $k \perp n$ to themselves, since $\gcd(n - k, n) = \gcd(k, n)$. No such $k$ is fixed: $k = n - k$ would mean $n = 2k$ and $\gcd(k, n) = k > 1$. So the $\varphi(n)$ numbers fall into $\varphi(n)/2$ pairs $\{k, n - k\}$, each with sum $n$. The total is $n\varphi(n)/2$. Check: for $n = 12$ the numbers are $1, 5, 7, 11$ with sum $24 = 12 \cdot 4/2$.
