---
title: Solutions to Chapter 4
sources: [GKP94]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 4: Floors, ceilings, logarithms and mod

### Section 4.1: Powers and logarithms

**Exercise 4.1-1.** $16^{3/4} = (16^{1/4})^3 = 2^3 = 8$. $27^{-2/3} = 1/(27^{1/3})^2 = 1/9$. $\log_3 \frac{1}{81} = -4$, because $3^{-4} = \frac{1}{81}$. $\log_4 32 = \frac{5}{2}$, because $4^{5/2} = (4^{1/2})^5 = 2^5 = 32$.

**Exercise 4.1-2.** Rewrite $x$ as a power of $b^k$. Since $k \ne 0$ and $b \ne 1$, the base $b^k$ is positive and not $1$. Let $u = \log_b x$. Then $x = b^u = (b^k)^{u/k}$ by the law $(b^r)^s = b^{rs}$, so $\log_{b^k} x = u/k$. For example $\log_8 x = \frac{1}{3} \lg x$.

**Exercise 4.1-3.** Since $2 < 3 < 4$, $1 < \lg 3 < 2$. Suppose $\lg 3 = p/q$ with integers $p, q \ge 1$. Then $2^{p/q} = 3$, and the $q$th power gives $2^p = 3^q$. The left side is even and the right side is odd, which is impossible. So $\lg 3$ is irrational.

**Exercise 4.1-4.** $3^{63} = 2^{63 \lg 3}$. With $1.58496 \le \lg 3 < 1.58497$, the exponent lies between $63 \cdot 1.58496 = 99.85248$ and $63 \cdot 1.58497 = 99.85311$. Both bounds are below $100$, and $x \mapsto 2^x$ is increasing, so $2^{100}$ is larger. The quotient $2^{100}/3^{63}$ is about $2^{0.1475} = 1.108$.

**Exercise 4.1-5.** $\log_{10} 2^{1000} = 1000 \log_{10} 2 = 301.0299957$, with an error below $10^{-7}$. By Theorem P2.4.21, $2^{1000}$ has $\lfloor 301.03 \rfloor + 1 = 302$ digits. Also $2^{1000} = 10^{301} \cdot 10^{0.0299957}$ and $10^{0.0299957} = 1.0715$, so the leading digit is $1$ and the number starts with $107$.

**Exercise 4.1-6.** Bound $n^2$ between powers of $2$. By Theorem P2.4.21, $2^{d-1} \le n < 2^d$. Square: $2^{2d-2} \le n^2 < 2^{2d}$. So $n^2$ has $2d - 1$ binary digits if $n^2 < 2^{2d-1}$, and $2d$ digits otherwise. Examples: $n = 2 = 10_2$ has $d = 2$, and $n^2 = 100_2$ has $3 = 2d - 1$ digits; $n = 3 = 11_2$ has $d = 2$, and $n^2 = 1001_2$ has $4 = 2d$ digits. The first case happens exactly when $n < 2^{d - 1/2}$, that is when $n/2^{d-1} < \sqrt{2}$.

**Exercise 4.1-7.** Repeated squaring yields one binary digit per step. Since $5 = 4 \cdot 1.25$, $\lg 5 = 2 + \lg 1.25$. Square $y = 1.25$: $y^2 = 1.5625 < 2$, bit $0$, $y = 1.5625$. Then $y^2 = 2.4414 \ge 2$, bit $1$, $y = 1.2207$. Then $y^2 = 1.4901$, bit $0$. Then $y^2 = 2.2204$, bit $1$, $y = 1.1102$. So $\lg 5 = 10.0101\ldots_2$, and the four bits give $2.3125$. The true value is $2.32193$, which is $10.01010010\ldots_2$.

**Exercise 4.1-8.** Squeeze $n^{1/n}$ between $1$ and $1 + \sqrt{2/(n-1)}$. For $n \ge 1$, $n^{1/n} \ge 1$, so $n^{1/n} = 1 + t_n$ with $t_n \ge 0$. For $n \ge 2$ the binomial theorem gives $n = (1 + t_n)^n \ge \binom{n}{2} t_n^2 = \frac{n(n-1)}{2} t_n^2$, since all terms are nonnegative. So $t_n^2 \le \frac{2}{n-1}$ and $0 \le t_n \le \sqrt{2/(n-1)}$, which tends to $0$. So $n^{1/n} \to 1$.

**Exercise 4.1-9.** $\log_{10} 5 = \log_{10} 10 - \log_{10} 2 = 1 - 0.30103 = 0.69897$. Since $72 = 2^3 \cdot 3^2$, $\log_{10} 72 = 3 \cdot 0.30103 + 2 \cdot 0.47712 = 0.90309 + 0.95424 = 1.85733$. The true values are $0.698970$ and $1.857332$.

### Section 4.2: Floors and ceilings

**Exercise 4.2-1.** $\lfloor -0.5 \rfloor = -1$ and $\lceil -0.5 \rceil = 0$. Since $\lceil 2.3 \rceil = 3$, $\lfloor \lceil 2.3 \rceil - 0.5 \rfloor = \lfloor 2.5 \rfloor = 2$.

**Exercise 4.2-2.** By part 5 of Theorem P2.4.30, $\lfloor -x \rfloor = -\lceil x \rceil$. So the sum is $\lfloor x \rfloor - \lceil x \rceil = -[x \notin \mathbb{Z}]$, by part 6.

**Exercise 4.2-3.** Split off the fractional parts. Write $x = \lfloor x \rfloor + a$ and $y = \lfloor y \rfloor + b$ with $a, b \in [0, 1)$. By part 4 of Theorem P2.4.30, $\lfloor x + y \rfloor = \lfloor x \rfloor + \lfloor y \rfloor + \lfloor a + b \rfloor$, and $0 \le a + b < 2$ gives $\lfloor a + b \rfloor \in \{0, 1\}$. For the ceiling apply this to $-x$ and $-y$: $\lceil x + y \rceil = -\lfloor -x - y \rfloor$, which is $-\lfloor -x \rfloor - \lfloor -y \rfloor = \lceil x \rceil + \lceil y \rceil$ or this number minus $1$. Examples: $x = y = 0.2$ gives $\lfloor 0.4 \rfloor = 0 = 0 + 0$ and $\lceil 0.4 \rceil = 1 = 1 + 1 - 1$; $x = y = 0.6$ gives $\lfloor 1.2 \rfloor = 1 = 0 + 0 + 1$ and $\lceil 1.2 \rceil = 2 = 1 + 1$.

**Exercise 4.2-4.** Write $x = n + a$ with $n = \lfloor x \rfloor$ and $a = x - \lfloor x \rfloor \in [0, 1)$. Then $2x = 2n + 2a$ and $\lfloor 2x \rfloor = 2n + \lfloor 2a \rfloor$. Here $\lfloor 2a \rfloor = 0$ when $a < \frac{1}{2}$ and $\lfloor 2a \rfloor = 1$ when $\frac{1}{2} \le a < 1$.

**Exercise 4.2-5.** Block $b$ holds the bytes $j$ with $bm \le j < (b+1)m$, that is with $b \le j/m < b + 1$. By part 1 of Theorem P2.4.30 this says $b = \lfloor j/m \rfloor$. The bytes $0, \ldots, n-1$ of the file lie in the blocks $\lfloor 0/m \rfloor = 0$ to $\lfloor (n-1)/m \rfloor$, and each block in between holds at least one byte, since the map $j \mapsto \lfloor j/m \rfloor$ increases by at most $1$ at each step. So the file needs $\lfloor (n-1)/m \rfloor + 1$ blocks, which is $\lceil n/m \rceil$ by Theorem P2.4.34.

**Exercise 4.2-6.** Both claims are false. (a) For $x = 3.5$: $\lfloor \sqrt{4} \rfloor = 2$, but $\lfloor \sqrt{3.5} \rfloor = 1$. (b) For $x = 4.5$: $\lceil \sqrt{4} \rceil = 2$, but $\lceil \sqrt{4.5} \rceil = 3$. Theorem P2.4.31 pairs the floor outside with the floor inside, and the ceiling with the ceiling. A mixed pair can cross an integer value of $f$: in (a) the inner ceiling moves $3.5$ up to the square $4$.

**Exercise 4.2-7.** The squares in $[1, 1000]$ are $j^2$ with $1 \le j \le \lfloor \sqrt{1000} \rfloor = 31$. The cubes are $j^3$ with $1 \le j \le 10$. A number is both a square and a cube exactly when it is a sixth power, and the sixth powers in range are $1$, $64$ and $729$. By inclusion and exclusion the answer is $31 + 10 - 3 = 38$.

**Exercise 4.2-8.** Turn each inequality on $\lfloor k\alpha \rfloor$ into one on $k$. Let $k \ge 1$ be an integer. By part 3 of Theorem P2.4.30, $\lfloor k\alpha \rfloor \le N$ holds if and only if $\lfloor k\alpha \rfloor < N + 1$, if and only if $k\alpha < N + 1$, that is $k < (N+1)/\alpha$. Again by part 3, $k < (N+1)/\alpha$ holds if and only if $k < \lceil (N+1)/\alpha \rceil$, that is $k \le \lceil (N+1)/\alpha \rceil - 1$. So the integers in question are $1, \ldots, \lceil (N+1)/\alpha \rceil - 1$. Their number is $\lceil (N+1)/\alpha \rceil - 1$, which is at least $0$ because $(N+1)/\alpha > 0$. Check: $\alpha = 2.5$, $N = 5$: $\lfloor 2.5 \rfloor = 2$, $\lfloor 5 \rfloor = 5$, $\lfloor 7.5 \rfloor = 7$, so two values of $k$; and $\lceil 6/2.5 \rceil - 1 = 3 - 1 = 2$.

**Exercise 4.2-9.** Apply part 2 of Theorem P2.4.35 with $k = 2$ to the real number $y = \sqrt{x} \ge 0$: $\lfloor \sqrt{\lfloor y \rfloor} \rfloor = \lfloor \sqrt{y} \rfloor = \lfloor x^{1/4} \rfloor$.

**Exercise 4.2-10.** Squaring keeps the order of nonnegative numbers and reverses it for negative ones, so the two signs need separate arguments. First let $x \ge 0$ and $n = \lfloor x \rfloor$. Then $n^2 \le x^2 < (n+1)^2$, so $\lfloor x^2 \rfloor \ge n^2$, with equality if and only if $x^2 < n^2 + 1$, that is $x < \sqrt{n^2 + 1}$. Now let $x < 0$, and let $m \ge 1$ with $-m \le x < -m + 1$, so $\lfloor x \rfloor^2 = m^2$. Then $(m-1)^2 < x^2 \le m^2$, so $\lfloor x^2 \rfloor \le m^2$, with equality if and only if $x^2 = m^2$, that is $x = -m$. The solutions are the $x$ in $\bigcup_{n \ge 0} [n, \sqrt{n^2 + 1})$ and the negative integers.

### Section 4.3: The mod operation

**Exercise 4.3-1.** $13 \bmod 5 = 13 - 5 \cdot 2 = 3$. $(-13) \bmod 5 = -13 - 5 \cdot (-3) = 2$. $13 \bmod (-5) = 13 - (-5)(-3) = -2$. $(-13) \bmod (-5) = -13 - (-5) \cdot 2 = -3$. $13 \bmod 0 = 13$.

**Exercise 4.3-2.** $7.5 \bmod 2 = 7.5 - 2 \cdot 3 = 1.5$. $(-7.5) \bmod 2 = -7.5 - 2 \cdot (-4) = 0.5$. $7.5 \bmod (-2) = 7.5 - (-2)(-4) = -0.5$. The last value also follows from Exercise 4.3-10: $-\bigl((-7.5) \bmod 2\bigr) = -0.5$.

**Exercise 4.3-3.** Let $t = x/y$. By the definition, $x \bmod y + (-x) \bmod y = x - y\lfloor t \rfloor - x - y \lfloor -t \rfloor = -y\bigl(\lfloor t \rfloor + \lfloor -t \rfloor\bigr)$. By Exercise 4.2-2 the bracket is $-[t \notin \mathbb{Z}]$, so the sum is $y\,[x/y \notin \mathbb{Z}]$.

**Exercise 4.3-4.** By the definition with the divisor $1$, $x/y \bmod 1 = x/y - \lfloor x/y \rfloor$. Multiply by $y$: $y(x/y \bmod 1) = x - y\lfloor x/y \rfloor = x \bmod y$.

**Exercise 4.3-5.** Write both numbers as remainder plus multiple of $n$. For $n = 0$ both sides are $ab$. Let $n \ne 0$. Then $a = a \bmod n + kn$ and $b = b \bmod n + ln$ with integers $k$ and $l$, and $a \bmod n$ and $b \bmod n$ are integers by Theorem P2.4.52. So $ab = (a \bmod n)(b \bmod n) + n\bigl(k (b \bmod n) + l (a \bmod n) + kln\bigr)$, and the bracket is an integer. Part 3 of Theorem P2.4.46 gives equal remainders. For real numbers the bracket need not be an integer: with $a = 1.5$, $b = 0.5$ and $n = 1$, $(ab) \bmod 1 = 0.75 \bmod 1 = 0.75$, but $\bigl((a \bmod 1)(b \bmod 1)\bigr) \bmod 1 = 0.25$.

**Exercise 4.3-6.** By Theorem P2.4.50 with $c = 10$, $10\,(3.7 \bmod 0.4) = 37 \bmod 4 = 1$. So $3.7 \bmod 0.4 = 0.1$. Check: $3.7 = 9 \cdot 0.4 + 0.1$.

**Exercise 4.3-7.** Compare $ with /2$. If $y \le x/2$, then $x \bmod y < y \le x/2$ by Theorem P2.4.45. If $y > x/2$, then $1 \le x/y < 2$, so $\lfloor x/y \rfloor = 1$ and $x \bmod y = x - y < x - x/2 = x/2$. In the algorithm of Euclid this means that each number at least halves after two steps.

**Exercise 4.3-8.** Both laws reduce to facts about the remainder by $1$. If $x$ is an integer, then $-x$ and $x + 1$ are integers, and all three values of the sawtooth function are $0$. Let $x$ not be an integer. Then $-x$ is not an integer, and Exercise 4.3-3 with $y = 1$ gives $(-x) \bmod 1 = 1 - x \bmod 1$. So $((-x)) = 1 - x \bmod 1 - \frac{1}{2} = -\bigl(x \bmod 1 - \frac{1}{2}\bigr) = -((x))$. Also $x + 1$ is not an integer and $(x + 1) \bmod 1 = x \bmod 1$ by part 1 of Theorem P2.4.46, so $((x + 1)) = ((x))$.

**Exercise 4.3-9.** By the definition and part 5 of Theorem P2.4.30, $(-x) \bmod y = -x - y\lfloor -x/y \rfloor = -x + y \lceil x/y \rceil$.

**Exercise 4.3-10.** Theorem P2.4.50 with $c = -1$, applied to the numbers $-x$ and $y$, gives $-\bigl((-x) \bmod y\bigr) = \bigl((-1)(-x)\bigr) \bmod \bigl((-1) y\bigr) = x \bmod (-y)$. The law holds for all $y$, also $y = 0$, where both sides are $x$.

### Section 4.4: Sums of floors

**Exercise 4.4-1.** The parts are $\lfloor (100 + k)/7 \rfloor$ for $0 \le k < 7$: $14, 14, 14, 14, 14, 15, 15$. Since $100 \bmod 7 = 2$, two parts are $15$, and $5 \cdot 14 + 2 \cdot 15 = 100$.

**Exercise 4.4-2.** Each term is a difference of two floors, so the sum telescopes. Hermite's identity (Theorem P2.4.59) with two terms and $x = n/2^{k+1}$ gives $\lfloor n/2^{k+1} + \frac{1}{2} \rfloor = \lfloor n/2^k \rfloor - \lfloor n/2^{k+1} \rfloor$. The left side is the term $\lfloor (n + 2^k)/2^{k+1} \rfloor$. Choose $K$ with $2^K > n$. For $k \ge K$ the term is $0$, since $0 \le n + 2^k < 2^{k+1}$. The sum for $0 \le k < K$ telescopes to $\lfloor n \rfloor - \lfloor n/2^K \rfloor = n - 0 = n$. Check $n = 6$: $\lfloor 7/2 \rfloor + \lfloor 8/4 \rfloor + \lfloor 10/8 \rfloor + \lfloor 14/16 \rfloor = 3 + 2 + 1 + 0 = 6$.

**Exercise 4.4-3.** The two sums differ by one at each non-square. By part 6 of Theorem P2.4.30, $\lceil \sqrt{k} \rceil = \lfloor \sqrt{k} \rfloor + [\sqrt{k} \notin \mathbb{Z}]$, and $\sqrt{k}$ is an integer exactly when $k$ is a perfect square. So the difference of the two sums is the number of $k$ in $[0, n)$ that are not squares. The squares in $[0, n)$ are $j^2$ with $0 \le j < \sqrt{n}$, that is $0 \le j \le \lceil \sqrt{n} \rceil - 1$ by part 3; there are $\lceil \sqrt{n} \rceil$ of them. So the difference is $n - \lceil \sqrt{n} \rceil$. Check $n = 10$: the sum of the ceilings is $0 + 1 + 2 + 2 + 2 + 3 + 3 + 3 + 3 + 3 = 22$, and $16 + 10 - 4 = 22$.

**Exercise 4.4-4.** Follow the proof of Theorem P2.4.63. For $k \ge 0$, $\lfloor k^{1/3} \rfloor$ is the number of integers $j \ge 1$ with $j^3 \le k$. Change the order of summation: the sum is $\sum_{j \ge 1} \#\{k : j^3 \le k < n\}$. The count is $n - j^3$ for $j^3 \le n$, that is for $j \le a$ by Theorem P2.4.35, and $0$ otherwise. So the sum is $\sum_{1 \le j \le a} (n - j^3) = na - \bigl(\frac{a(a+1)}{2}\bigr)^2$, by the sum of cubes in Theorem P2.3.54. Check $n = 10$, $a = 2$: the terms are $0, 1, 1, 1, 1, 1, 1, 1, 2, 2$, with the sum $11$, and $20 - 9 = 11$.

**Exercise 4.4-5.** Here $m = 12$, $n = 8$, $x = 5$ and $d = 4$. Theorem P2.4.65 gives $4 \lfloor 5/4 \rfloor + \frac{11 \cdot 7}{2} + \frac{3}{2} = 4 + 38.5 + 1.5 = 44$. Term by term, $\lfloor (8k + 5)/12 \rfloor$ for $k = 0, \ldots, 11$ is $0, 1, 1, 2, 3, 3, 4, 5, 5, 6, 7, 7$, with the sum $44$.

**Exercise 4.4-6.** Divide out the common factor. Write $m = dm'$ and $n = dn'$ with $\gcd(m', n') = 1$, as in the proof of Theorem P2.4.65. Then $m \mid nk$ if and only if $m' \mid n'k$, if and only if $m' \mid k$, by the fact from Chapter 5 used in that proof. The multiples of $m'$ in $[0, m)$ are $0, m', \ldots, (d-1)m'$, and there are $d$ of them. For $n = 0$ the claim says that all $m$ numbers are multiples of $m$, which agrees with $\gcd(m, 0) = m$.

**Exercise 4.4-7.** Count the pairs $(k, j)$ with $k \mid j$ in two orders. By Theorem P2.4.36, $\lfloor n/k \rfloor$ is the number of multiples of $k$ among $1, \ldots, n$. So $\sum_{1 \le k \le n} \lfloor n/k \rfloor = \sum_{1 \le k \le n} \sum_{1 \le j \le n} [k \mid j] = \sum_{1 \le j \le n} \sum_{1 \le k \le n} [k \mid j] = \sum_{1 \le j \le n} \tau(j)$, since each divisor of $j \le n$ is at most $n$. For $n = 10$: $10 + 5 + 3 + 2 + 2 + 1 + 1 + 1 + 1 + 1 = 27$, and $\tau(1), \ldots, \tau(10)$ are $1, 2, 2, 3, 2, 4, 2, 4, 3, 4$, with the sum $27$.

**Exercise 4.4-8.** By part 5 of Theorem P2.4.30, $\lceil (nk + x)/m \rceil = -\lfloor ((-n)k + (-x))/m \rfloor$. Apply Theorem P2.4.65 to $-n$ and $-x$; the greatest common divisor of $m$ and $-n$ is $d$. The sum is

$$-\Bigl(d \Bigl\lfloor \frac{-x}{d} \Bigr\rfloor + \frac{(m-1)(-n-1)}{2} + \frac{d-1}{2}\Bigr) = d \Bigl\lceil \frac{x}{d} \Bigr\rceil + \frac{(m-1)(n+1)}{2} - \frac{d-1}{2}.$$

Check $m = 4$, $n = 6$, $x = 1$: the terms $\lceil 1/4 \rceil, \lceil 7/4 \rceil, \lceil 13/4 \rceil, \lceil 19/4 \rceil$ are $1, 2, 4, 5$, with the sum $12$, and the formula gives $2 + \frac{21}{2} - \frac{1}{2} = 12$.

**Exercise 4.4-9.** Write $\lfloor x + 2k/n \rfloor = \lfloor (2k + nx)/n \rfloor$. This is Theorem P2.4.65 with the modulus $n$, the multiplier $2$ and the real number $nx$. Since $n$ is odd, $\gcd(n, 2) = 1$, and the sum is $\lfloor nx \rfloor + \frac{(n-1)(2-1)}{2} + 0 = \lfloor nx \rfloor + \frac{n-1}{2}$. Check $n = 3$, $x = 0$: $0 + 0 + 1 = 1$.

**Exercise 4.4-10.** Split $\sqrt{n}$ into its integer and fractional parts and expand the exact formula. Let $a = \lfloor \sqrt{n} \rfloor$ and $\theta = \sqrt{n} - a$, so $0 \le \theta < 1$ and $n = (a + \theta)^2$. Theorem P2.4.63 gives $S(n) = na - \frac{a^3}{3} - \frac{a^2}{2} - \frac{a}{6}$. Expand $na = a^3 + 2a^2\theta + a\theta^2$, $\frac{2}{3} n^{3/2} = \frac{2}{3}(a^3 + 3a^2\theta + 3a\theta^2 + \theta^3)$ and $\frac{n}{2} = \frac{1}{2}(a^2 + 2a\theta + \theta^2)$. Then

$$R(n) = S(n) - \frac{2}{3} n^{3/2} + \frac{n}{2} = a\Bigl(\theta - \theta^2 - \frac{1}{6}\Bigr) + \frac{\theta^2}{2} - \frac{2\theta^3}{3}.$$

The terms in $a^3$, $a^2\theta$ and $a^2$ cancel. For $0 \le \theta < 1$, $0 \le \theta - \theta^2 \le \frac{1}{4}$, so the first bracket lies in $[-\frac{1}{6}, \frac{1}{12}]$ and the first term has absolute value at most $\frac{a}{6}$. The function $g(\theta) = \frac{\theta^2}{2} - \frac{2\theta^3}{3}$ has $g'(\theta) = \theta(1 - 2\theta)$, so on $[0, 1]$ it rises from $0$ to $g(\frac{1}{2}) = \frac{1}{24}$ and falls to $g(1) = -\frac{1}{6}$; so $|g(\theta)| \le \frac{1}{6}$. Together, $|R(n)| \le \frac{a + 1}{6} \le \frac{\sqrt{n} + 1}{6}$. Check $n = 100$: $S = 615$ and $\frac{2}{3} \cdot 1000 - 50 = 616.67$, so $R = -1.67$, within the bound $\frac{11}{6} = 1.83$.
