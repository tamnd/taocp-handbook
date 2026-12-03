---
title: Factoring algorithms
sources: [Sho09, Knu97b]
reads_with: [Sho09:12]
requires: [P1, P2.5, P6.1, P6.2, P6.4, P6.5]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Factoring algorithms

### Statement

A primality test answers yes or no, and when the answer is no it usually says nothing about where the factors are. Finding them is a different and harder problem, and no method known today does it in a time polynomial in the number of digits. The methods below buy speed by different means. Trial division is slow but certain. Fermat's method is fast when the factors lie close together. Pollard's two methods are fast when a factor is small or when it has a special form, and the last idea of the section, the combination of congruences of squares, is the common root of the strongest methods in use.

The first method uses one observation: a composite number cannot have all its prime factors large.

**Theorem P6.6.47 (trial division).** If $n \ge 2$ is composite, its least divisor $d > 1$ is prime and satisfies $d \le \sqrt n$. Hence $n$ is prime if and only if no $d$ with $2 \le d \le \sqrt n$ divides it.

Node: none · Lean: `Nat.minFac_prime`, `Nat.minFac_sq_le_self`, from Mathlib

So a number is factored completely by dividing by $2, 3, 4, \dots$ up to the square root of what is left, and the cost for a prime $n$ is $\lfloor \sqrt n \rfloor - 1$ divisions, or $1 + \lfloor (\lfloor\sqrt n\rfloor - 1)/2 \rfloor$ if only $2$ and the odd numbers are tried. For $n = 1000003$, which is prime, this is $500$ divisions, and for the prime $999999999989$ it is $500000$.

**Definition P6.6.48 (the wheel modulo 30).** The numbers prime to $30$ are those congruent to $1, 7, 11, 13, 17, 19, 23$ or $29$ modulo $30$. The trial division by $2$, $3$, $5$ and then by every $d \ge 7$ prime to $30$ is called the wheel of $30$.

**Example P6.6.49 (the wheel up to 50).** The divisors tried after $2, 3, 5$ are $7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47$. They are $8$ in each block of $30$ consecutive numbers, instead of $15$ for the odd numbers.

**Example P6.6.50 (costs).** For the prime $1000003$ the wheel does $3 + 265 = 268$ divisions, against $500$ for the odd numbers, and for $999999999989$ it does $266668$ against $500000$. The wheel is correct for the same reason as the plain method, because a composite $n$ has a prime factor at most $\sqrt n$ and every prime above $5$ is prime to $30$. Its saving is the ratio $8/30$ against $1/2$, a factor $15/8$.

Trial division costs about $\sqrt n$ in the worst case, which is hopeless for numbers of forty digits. Fermat's method reverses the viewpoint: instead of looking for the small factor, it looks for the pair of factors nearest to the square root.

**Theorem P6.6.51 (Fermat's method).** Let $n$ be odd and not a square. Factorizations $n = ab$ with $a \ge b \ge 1$ correspond one to one to representations $n = x^2 - y^2$ with $x > y \ge 0$, by $x = (a+b)/2$, $y = (a-b)/2$ and $a = x + y$, $b = x - y$. The loop that tries $x = \lceil \sqrt n \rceil, \lceil \sqrt n \rceil + 1, \dots$ and stops at the first $x$ for which $x^2 - n$ is a square $y^2$ always stops, at the factorization in which $b$ is the largest divisor of $n$ that is at most $\sqrt n$, after $(a + b)/2 - \lceil \sqrt n \rceil + 1$ steps.

Node: none · Lean: not yet stated

**Algorithm P6.6.52 (Fermat).** The input is an odd $n$ that is not a square. The output is $b$ and $a$ with $n = ab$ and $b \le \sqrt n \le a$.

Node: none · Lean: not yet stated

```text
fermat(n):
    x := ceil(sqrt(n))
    loop:
        r := x^2 - n
        y := floor(sqrt(r))
        if y^2 = r:  return (x - y, x + y)
        x := x + 1
```

The run for $n = 5959$ starts at $\lceil \sqrt{5959} \rceil = 78$. The values of $x^2 - n$ are $125$ for $x = 78$ and $282$ for $x = 79$, neither a square, and $441 = 21^2$ for $x = 80$. So $5959 = (80 - 21)(80 + 21) = 59 \cdot 101$ after $3$ steps. The run for $n = 7429 = 17 \cdot 19 \cdot 23$ needs $87$ steps, from $x = 87$ to $x = 173$, and returns $23 \cdot 323$, since $23$ is the largest divisor of $7429$ below $\sqrt{7429} \approx 86.2$.

The method is as good as the factors are close and as bad as they are far apart. For $n = 3 \cdot 1000003 = 3000009$ it takes $498271$ steps, although trial division finds $3$ after two divisions. For $n = 3 \cdot 10007 = 30021$ it takes $4832$ steps.

Pollard's method of 1975 looks for a factor $p$ without any condition on the size of the cofactor, in about $\sqrt p$ steps. The idea is a collision. Take a map $f$ on $\mathbb{Z}/n$ that is easy to compute, such as $f(x) = x^2 + 1$, and form the sequence $x_0, x_1 = f(x_0), x_2, \dots$. Reduce it modulo an unknown prime factor $p$ of $n$: since $\mathbb{Z}/p$ is finite, the reduced sequence repeats a value among its first $p + 1$ terms, and when $x_i \equiv x_j \pmod p$ the number $\gcd(x_i - x_j, n)$ is divisible by $p$. One never sees $p$, but one sees the gcd. By the birthday paradox a repeat is expected after about $\sqrt p$ values, not $p$.

A sequence that repeats has the shape of the letter rho: a tail of $\mu$ distinct values before the cycle, then a cycle of $\lambda$ values. Storing all of the values would cost memory, so Floyd's trick compares $x_i$ only with $x_{2i}$.

**Definition P6.6.53 (tail and period).** For a sequence $x_{i+1} = f(x_i)$ in a finite set let $\mu$ be the least index with $x_\mu = x_j$ for some $j > \mu$ and $\lambda$ the least positive integer with $x_{\mu + \lambda} = x_\mu$. The number $T = \mu + \lambda$ is the number of distinct values of the sequence.

**Example P6.6.54 (a small map).** For $f(x) = x^2 + 1$ modulo $7$ and $x_0 = 2$ the sequence is $2, 5, 5, \dots$ since $5^2 + 1 = 26 \equiv 5$. So $\mu = 1$, $\lambda = 1$, $T = 2$.

**Example P6.6.55 (a longer tail).** For $f(x) = x^2 + 1$ modulo $97$ and $x_0 = 2$ the sequence begins $2, 5, 26, 95, \dots$ and then $x_4 = 95^2 + 1 = 9026 \equiv 5 \pmod{97}$ returns to $x_1$. So $\mu = 1$, $\lambda = 3$, $T = 4$.

**Theorem P6.6.56 (Floyd).** In the notation above, for $i \ge 1$ one has $x_i = x_{2i}$ if and only if $i \ge \mu$ and $\lambda \mid i$. So the least $i \ge 1$ with $x_i = x_{2i}$ is the least multiple of $\lambda$ that is at least $\max(\mu, 1)$, and it is at most $T = \mu + \lambda$.

Node: none · Lean: not yet stated

**Algorithm P6.6.57 (Pollard's rho).** The input is a composite $n$, a constant $c$ and a start $x_0$. The output is a divisor $g$ with $1 < g < n$ or a failure.

Node: none · Lean: not yet stated

```text
rho(n, c, x0):
    x := x0;  y := x0
    loop:
        x := (x^2 + c) mod n
        y := (y^2 + c) mod n;  y := (y^2 + c) mod n
        g := gcd(|x - y|, n)
        if g = n:  return failure
        if g > 1:  return g
```

At step $i$ the variable $x$ holds $x_i$ and $y$ holds $x_{2i}$. The run for $n = 8051 = 83 \cdot 97$ with $c = 1$ and $x_0 = 2$ is this.

| $i$ | $x_i$ | $y_i = x_{2i}$ | $\gcd(\lvert x_i - y_i \rvert, 8051)$ |
|---|---|---|---|
| 1 | 5 | 26 | 1 |
| 2 | 26 | 7474 | 1 |
| 3 | 677 | 871 | 97 |

At $i = 3$ one has $871 - 677 = 194 = 2 \cdot 97$, so the gcd is $97$. Modulo $97$ the values are $x_3 = 677 \equiv 95$ and $x_6 = 871 \equiv 95$, a collision after $3$ steps, while modulo $83$ there is none yet. The run for $n = 10403 = 101 \cdot 103$ finds $101$ at $i = 9$ and the run for $n = 455839 = 599 \cdot 761$ finds $761$ at $i = 23$.

The cost depends on how fast the sequence modulo $p$ repeats. The map $x^2 + c$ is not random, but it behaves like a random map in experiments, and the analysis uses that as a model.

**Theorem P6.6.58 (expected cost of rho).** Let $p$ be a prime and suppose that each $x_{i+1}$ is uniform on $\mathbb{Z}/p$ and independent of $x_0, \dots, x_i$. Then the expected value of $T$ is
$$E[T] = \sum_{k \ge 0} \prod_{i=1}^{k} \left(1 - \frac ip\right) \le 1 + \sqrt{\frac{\pi p}{2}}.$$
So Floyd's detection stops, in the model, after at most $1 + \sqrt{\pi p/2}$ steps on average, each step costing three evaluations of $f$ and one gcd.

Node: none · Lean: not yet stated

For $p = 101$, $1009$, $10007$, $100003$, $1000003$ the sum is $12.27$, $39.48$, $125.04$, $396.01$, $1252.98$ and the bound is $13.60$, $40.81$, $126.38$, $397.34$, $1254.32$. The model is not exact for $x^2 + c$, yet the average of $T$ over the maps $x^2 + c$ with $x_0 = 2$ and $c = 1, \dots, p - 1$, $c \ne p - 2$, is $125.13$ for $p = 10007$ and $394.69$ for $p = 100003$.

Pollard's second method of 1974 works for a different reason. Fermat's little theorem says that $a^{p-1} \equiv 1 \pmod p$, so $p$ divides $a^M - 1$ whenever $p - 1$ divides $M$. If $p - 1$ has only small prime factors, then a smooth number $M$ such as $k!$ is a multiple of it, and $\gcd(a^M - 1, n)$ reveals $p$ without knowing $p$.

**Algorithm P6.6.59 (the $p - 1$ method).** The input is $n$, a base $a$ and a bound $B$. The output is a divisor $g$ with $1 < g < n$ or a failure.

Node: none · Lean: not yet stated

```text
pminus1(n, a, B):
    x := a
    for k = 2, 3, ..., B:
        x := x^k mod n
        g := gcd(x - 1, n)
        if 1 < g < n:  return g
    return failure
```

After step $k$ the variable $x$ is $a^{k!} \bmod n$.

**Theorem P6.6.60 (when $p - 1$ succeeds).** Let $p$ be a prime divisor of $n$ with $p \nmid a$. Then $p$ divides $x - 1$ after step $k$ if and only if the order of $a$ modulo $p$ divides $k!$. In particular this holds when every prime power dividing $p - 1$ is at most $k$.

Node: none · Lean: not yet stated

The run for $n = 213743 = 211 \cdot 1013$ with $a = 2$ is below.

| $k$ | $x$ after step $k$ | $\gcd(x - 1, n)$ |
|---|---|---|
| 2 | 4 | 1 |
| 3 | 64 | 1 |
| 4 | 105262 | 1 |
| 5 | 133289 | 1 |
| 6 | 202282 | 1 |
| 7 | 105712 | 211 |

Here $211 - 1 = 210 = 2 \cdot 3 \cdot 5 \cdot 7$ and the order of $2$ modulo $211$ is $210$, which divides $7! = 5040$ and not $6! = 720$. The prime $1013$ has $1012 = 4 \cdot 11 \cdot 23$ and the order of $2$ modulo $1013$ is $92 = 4 \cdot 23$, which needs $k = 23$. So the method splits $n$ at $k = 7$ and would find $1013$ only at $k = 23$.

All the methods so far need a special feature of $n$. The last idea needs none, and it is the base of the quadratic sieve. It starts from a different goal, not a factor but two numbers with equal squares.

**Theorem P6.6.61 (congruence of squares).** Let $n$ be odd and let $x^2 \equiv y^2 \pmod n$ with $n \nmid x - y$ and $n \nmid x + y$. Then $\gcd(x - y, n)$ is a divisor of $n$ with $1 < \gcd(x - y, n) < n$.

Node: none · Lean: not yet stated

**Proposition P6.6.62 (half of the square roots are useful).** Let $n = pq$ with $p \ne q$ odd primes and $y$ prime to $n$. Then $x^2 \equiv y^2 \pmod n$ has exactly four solutions $x$ modulo $n$, namely $\pm y$ and two others $\pm z$, and for each of the two others the theorem applies.

Node: none · Lean: not yet stated

Where to find a pair $x, y$ is the question. The sieve takes $x$ just above $\sqrt n$, so that $x^2 - n$ is small, hence more likely to factor completely over a short list of primes, the factor base. A value that does is a relation. For every relation $x^2 \equiv \prod p_j^{e_j} \pmod n$ record the parities of the exponents $e_j$ as a vector over the field $\mathbb{F}_2$. A set of relations whose vectors add up to zero has a product of the right sides that is a square of a number $Y$ in the integers, and the product of the left sides is $X^2$ with $X$ the product of the $x$. Then $X^2 \equiv Y^2 \pmod n$. A dependency among vectors exists as soon as there are more relations than primes in the factor base, and finding it is a linear algebra problem over $\mathbb{F}_2$, solved in Chapter 8.

Besides the primes that divide $n$, which give a factor at once, only odd primes $p$ with $n$ a square modulo $p$ can appear in a relation, as the proof below shows, and by Section 6.1 they are recognized by the Legendre symbol. The prime $2$ is always allowed.

**Example P6.6.63 (relations for $n = 4531$).** Take the factor base $\{2, 3, 5, 7\}$. For $68 \le x \le 107$ the numbers $x^2 - 4531$ that factor completely over the base occur at $x = 74$, $91$ and $101$ only:

| $x$ | $x^2 - 4531$ | factorization | parities of exponents of $2, 3, 5, 7$ |
|---|---|---|---|
| 74 | 945 | $3^3 \cdot 5 \cdot 7$ | $(0, 1, 1, 1)$ |
| 91 | 3750 | $2 \cdot 3 \cdot 5^4$ | $(1, 1, 0, 0)$ |
| 101 | 5670 | $2 \cdot 3^4 \cdot 5 \cdot 7$ | $(1, 0, 1, 1)$ |

The three vectors add up to $(0, 0, 0, 0)$ over $\mathbb{F}_2$, and no two of them are equal. The product of the right sides is $945 \cdot 3750 \cdot 5670 = 2^2 \cdot 3^8 \cdot 5^6 \cdot 7^2 = 141750^2$. With $X = 74 \cdot 91 \cdot 101 \equiv 484$ and $Y = 141750 \equiv 1289 \pmod{4531}$ one gets $484^2 \equiv 1289^2$ and $\gcd(484 - 1289, 4531) = \gcd(3726, 4531) = 23$, while $\gcd(484 + 1289, 4531) = 197$. So $4531 = 23 \cdot 197$.

### Proof

**Trial division.** Let $d$ be the least divisor of $n$ with $d > 1$; it exists because $n$ itself is one. If $d = uv$ with $1 < u < d$ then $u$ is a smaller divisor of $n$, so $d$ is prime. If $n$ is composite then $n = d m$ with $m > 1$, and $m$ is a divisor of $n$ greater than $1$, so $m \ge d$. Then $n = dm \ge d^2$, that is $d \le \sqrt n$. The last sentence of the theorem follows: a composite number has a divisor in $[2, \sqrt n]$, and a prime has none, because its only divisors are $1$ and $n > \sqrt n$ for $n \ge 2$. For the cost, the odd numbers in $[3, \lfloor \sqrt n \rfloor]$ number $\lfloor (\lfloor \sqrt n \rfloor - 1)/2 \rfloor$; for $n = 1000003$, $\lfloor \sqrt n \rfloor = 1000$ and the count is $499$, plus the division by $2$. $\square$

**Fermat's method.** If $n = ab$ with $a \ge b \ge 1$, both $a$ and $b$ are odd because $n$ is odd, so $x = (a + b)/2$ and $y = (a - b)/2$ are integers with $x^2 - y^2 = ab = n$. Conversely $x^2 - y^2 = n$ with $x > y \ge 0$ gives $n = (x - y)(x + y)$ with $x - y \le x + y$. The two maps are inverse to each other. Since $n$ is not a square, $b < a$ for every factorization, so $y \ge 1$ and $x > \sqrt n$, because $x^2 = n + y^2 > n$; hence the factorizations are found at $x \ge \lceil \sqrt n \rceil$, as the loop assumes. The loop stops at the least $x$ with $x^2 - n$ a square, so at the factorization with the least $x = (a + b)/2 = (b + n/b)/2$. The function $t \mapsto t + n/t$ is decreasing on $(0, \sqrt n]$, since its derivative $1 - n/t^2$ is negative there, so the least $x$ comes from the largest $b \le \sqrt n$. The loop does stop: the factorization $b = 1$, $a = n$ gives $x = (n+1)/2$, and the loop reaches it at the latest. The number of steps is the number of values of $x$ from $\lceil \sqrt n \rceil$ to $(a + b)/2$, which is $(a + b)/2 - \lceil \sqrt n \rceil + 1$. $\square$

**Floyd's theorem.** The values $x_0, \dots, x_{\mu + \lambda - 1}$ are distinct and $x_j = x_{j + \lambda}$ for all $j \ge \mu$; hence $x_j = x_k$ for $j < k$ if and only if $j \ge \mu$ and $\lambda \mid k - j$ (when $j < \mu$ the value $x_j$ appears once, and when $j \ge \mu$ the values on the cycle repeat exactly every $\lambda$). Apply this with $j = i$, $k = 2i$: for $i \ge 1$, $x_i = x_{2i}$ if and only if $i \ge \mu$ and $\lambda \mid i$. The least such $i$ is the least multiple of $\lambda$ that is at least $\max(\mu, 1)$. Among the $\lambda$ consecutive integers $\max(\mu, 1), \dots, \max(\mu, 1) + \lambda - 1$ one is a multiple of $\lambda$, so $i \le \max(\mu, 1) + \lambda - 1 \le \mu + \lambda$ (if $\mu = 0$ this is $\lambda = T$). $\square$

**Expected cost of rho.** The sequence $x_0, x_1, \dots$ has $T$ equal to the least $j$ with $x_j \in \{x_0, \dots, x_{j-1}\}$: before that index all values are new, and at that index one repeats. So $T > k$ exactly when $x_0, \dots, x_k$ are distinct. Given that $x_0, \dots, x_{i-1}$ are distinct, $x_i$ is a new value with probability $1 - i/p$, since $x_i$ is uniform and independent of the earlier ones and $i$ values are excluded. Hence $P(T > k) = \prod_{i=1}^{k} (1 - i/p)$, and $E[T] = \sum_{k \ge 0} P(T > k)$ because $T$ takes values in the non-negative integers. This is the first formula.

For the bound use $1 - t \le e^{-t}$: $P(T > k) \le e^{-(1 + 2 + \dots + k)/p} = e^{-k(k+1)/(2p)} \le e^{-k^2/(2p)}$. The function $u \mapsto e^{-u^2/(2p)}$ is decreasing for $u \ge 0$, so $\sum_{k \ge 1} e^{-k^2/(2p)} \le \int_0^\infty e^{-u^2/(2p)}\,du = \sqrt{\pi p/2}$, the integral of a Gaussian. The term $k = 0$ contributes $1$, so $E[T] \le 1 + \sqrt{\pi p/2}$. By Floyd's theorem the detection stops at a step $i \le T$, so its expected number of steps is at most $E[T]$. $\square$

When $n$ has a second prime factor $q$ the gcd can also be divisible by $q$, if the two sequences collide at the same step, and then it can equal $n$ and the method fails; changing $c$ or $x_0$ usually repairs it. For $n = 21$ with $c = 1$ and $x_0 = 2$ one gets $x_1 = 5$ and $x_2 = 26 \equiv 5$, since $5$ is a fixed point both modulo $3$ and modulo $7$, so the gcd at $i = 1$ is $21$ and the run fails. With $c = 2$ the pairs $(x_i, x_{2i})$ are $(6, 17)$ and $(17, 11)$, and the gcd at $i = 2$ is $\gcd(17 - 11, 21) = 3$.

**The $p - 1$ method.** By induction $x = a^{k!} \bmod n$ after step $k$: for $k = 2$ it is $a^2 = a^{2!}$, and $(a^{(k-1)!})^k = a^{k!}$. For a prime $p \mid n$ with $p \nmid a$, $p \mid x - 1$ if and only if $a^{k!} \equiv 1 \pmod p$, which holds if and only if the order of $a$ modulo $p$ divides $k!$ (Lemma P6.1.48). The order divides $p - 1$ by Fermat's theorem, so if $p - 1 \mid k!$ the order divides $k!$. If every prime power $r^e$ that divides $p - 1$ exactly has $r^e \le k$, then $r^e$ is one of the factors $1, \dots, k$ of $k!$, so it divides $k!$. The prime powers are pairwise coprime, so their product $p - 1$ divides $k!$. $\square$

The method fails to split $n$ if another prime of $n$ reaches $1$ at the same step, and it is slow for a prime $p$ for which $p - 1$ has a large prime factor $r$. If $p = 2r + 1$ with $r$ prime and $a \not\equiv \pm1 \pmod p$, the order of $a$ is $r$ or $2r$, so the least suitable $k$ is at least $r$.

**Congruence of squares.** The hypothesis says that $n$ divides $(x - y)(x + y)$ but neither factor. Let $g = \gcd(x - y, n)$. If $g = 1$ then $n$ divides $x + y$, since $n \mid (x - y)(x + y)$ and $\gcd(n, x - y) = 1$ (Lemma P6.5.24); this is excluded. If $g = n$ then $n \mid x - y$, which is also excluded. So $1 < g < n$. $\square$

**Half of the square roots.** By the Chinese remainder theorem $x^2 \equiv y^2 \pmod n$ if and only if $x^2 \equiv y^2$ modulo $p$ and modulo $q$. Modulo a prime $r$ the congruence $x^2 \equiv y^2$ means $(x - y)(x + y) \equiv 0$, so $x \equiv \pm y$, and as $y \not\equiv 0$ and $r$ is odd these two classes differ. So there are $2 \cdot 2 = 4$ solutions modulo $n$: the choices of signs modulo $p$ and $q$. The two with equal signs are $\pm y$. For the other two, $x \equiv y \pmod p$ and $x \equiv -y \pmod q$, or the reverse, so $x - y$ is divisible by $p$ and not by $q$ (as $2y \not\equiv 0 \pmod q$), and the same holds for $x + y$ with $p$ and $q$ exchanged; neither is divisible by $n$, so the theorem applies. $\square$

**Which primes appear.** If an odd prime $p \nmid n$ divides $x^2 - n$, then $x^2 \equiv n \pmod p$, so $n$ is a square modulo $p$ and its Legendre symbol is $1$. $\square$

**The relation product.** If the parity vectors of relations $x_s^2 \equiv \prod_j p_j^{e_{s,j}} \pmod n$, $s = 1, \dots, m$, add up to zero in $\mathbb{F}_2$, then each $E_j = \sum_s e_{s,j}$ is even, and $\prod_s x_s^2 \equiv \prod_j p_j^{E_j} = Y^2$ with $Y = \prod_j p_j^{E_j/2}$. Then $X = \prod_s x_s$ satisfies $X^2 \equiv Y^2 \pmod n$. If there are more relations than primes in the factor base, the $m$ vectors lie in a space of dimension at most the number of primes, so a nonzero set of coefficients in $\mathbb{F}_2$ with sum zero exists. $\square$

### Examples

**Example P6.6.64 (a run that compares the methods).** The number $n = 455839 = 599 \cdot 761$ is factored by trial division with $2$ and the odd numbers after $300$ divisions, the last one by $599$; by Fermat's method after $5$ steps, since $599$ and $761$ are close, with $x = 680$ and $y = 81$; by rho after $23$ steps. The costs are very different because the three methods exploit three different features of $n$: the size of the least factor, the gap between the factors, and the square root of the least factor.

**Example P6.6.65 (two large factors that are close).** For $n = 1000036000099 = 1000003 \cdot 1000033$ Fermat's method succeeds at its first step, $x = 1000018$ and $y = 15$. Trial division needs $500000$ divisions to reach $1000003$, and rho finds $1000033$ at step $478$, well below the model average $1253$ for a prime of that size.

**Example P6.6.66 (the case of a small factor).** For $n = 110077 = 11 \cdot 10007$ Fermat's method needs $4678$ steps and trial division finds $11$ after $6$ divisions, by $2, 3, 5, 7, 9, 11$.

The loop of Fermat's method also handles a square $n = b^2$, which the theorem excludes: it starts at $x = b$ with $y = 0$ and stops at once, returning $a = b = \sqrt n$, and the count $(a + b)/2 - \lceil \sqrt n \rceil + 1$ is $1$. For $455839$ the count is $680 - 676 + 1 = 5$, since $675^2 = 455625 < 455839 < 676^2 = 456976$, which matches Example P6.6.64.

### Exercises

Exercise 1 counts the divisions of the wheel, Exercises 2 and 3 study how many steps Fermat's method needs and how a multiplier cures a bad ratio of factors, and Exercises 4 and 5 are about rho: a hand run and a lower bound that shows the $\sqrt p$ cost cannot be improved in the model. Exercise 6 asks why the $p - 1$ method splits a number with one prime and not the other. Exercises 7 and 8 treat congruences of squares and one relation search.

1. [10] List the divisors tried by the wheel of $30$ in factoring the prime $1009$ and compare their number with the number of divisors tried among $2$ and the odd numbers.
2. [M20] Let $n = pq$ with $p < q$ odd primes. Show that Fermat's method stops after at most $(q - p)^2/(8p) + 1$ steps, and check the bound for $5959 = 59 \cdot 101$ and $200819 = 409 \cdot 491$.
3. [M22] Let $p = 1009$ and $q = 3023$, both prime, and $n = pq = 3050207$. Show that Fermat's method on $n$ needs $270$ steps, and that applied to $3n$ it stops at the first step. Explain how to recover $p$ and $q$ from the result for $3n$.
4. [M20] Run Pollard's rho on $n = 1649$ with $f(x) = x^2 + 1$ and $x_0 = 2$ and give the table of $x_i$, $y_i$ and the gcds. Which collision modulo which prime produced the factor?
5. [M25] In the model of the expected cost, show that $P(T > k) \ge 1 - k(k+1)/(2p)$ and deduce that $E[T] > \lfloor \sqrt p \rfloor / 2$.
6. [M22] For $n = 213743 = 211 \cdot 1013$ and $a = 2$ explain, from the orders of $2$ modulo $211$ and modulo $1013$, why the $p - 1$ method finds $211$ at $k = 7$, and find the least $k$ at which it would find $1013$.
7. [M25] For $n = 1649 = 17 \cdot 97$ and $y = 80$ find the four solutions of $x^2 \equiv y^2 \pmod n$ and the factors obtained from the two nontrivial ones. Then derive the same pair from the relations $41^2 \equiv 2^5$ and $43^2 \equiv 2^3 \cdot 5^2$.
8. [M25] Let $n = 4939$ and the factor base $\{2, 3, 5, 7\}$. The numbers $x = 72$, $75$, $103$ give smooth values of $x^2 - n$. Find the dependency over $\mathbb{F}_2$ and the factors of $n$.

### Lean

Mathlib has the facts behind trial division: `Nat.minFac_prime` says that the least divisor greater than $1$ is prime, `Nat.minFac_sq_le_self` says that $\mathrm{minFac}(n)^2 \le n$ for a composite $n > 0$, and `Nat.minFac_le_of_dvd` says that the least prime factor is at most any divisor at least $2$. Fermat's method, Pollard's rho, the $p - 1$ method, the congruence of squares and the analysis of rho have no Lean statement, in Mathlib or in the project.

### Notes and history

Fermat described his method in a letter of 1643. Pollard published the $p - 1$ method in 1974 and the rho method in 1975; the analysis in the random-map model is classical, and the bound with the constant $\sqrt{\pi/2}$ comes from the birthday computation. The method of Floyd for finding a cycle is older than rho and is credited to him. The idea of combining congruences of squares goes back to Kraitchik in the 1920s, was made into an algorithm by Morrison and Brillhart in 1975 with the continued fraction method, and the quadratic sieve of Pomerance in 1981 replaced the search for smooth values by a sieve. Dixon proved in 1981 a bound on the cost of a random version. TAOCP treats Fermat's method and Pollard's two methods in Section 4.5.4, and the solution of the linear systems over $\mathbb{F}_2$ that the sieve needs is the subject of Chapter 8 of this volume.
