---
title: Solutions to Chapter 3
sources: [Vel19, LLM18]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Solutions to Chapter 3: Methods of proof

### Section 3.1: Direct proof

**Exercise 3.1-1.** Let $a = 2k$ be even and $b = 2m + 1$ be odd. Then $a + b = 2(k + m) + 1$, which is odd.

**Exercise 3.1-2.** Let $b = au$ and $c = av$. Then $b + c = a(u + v)$, so $a \mid b + c$. Also $bc = b \cdot av = a(bv)$, so $a \mid bc$.

**Exercise 3.1-3.** Split on the parity of $n$ and write each case as $2m$. If $n = 2k$, then $3n^2 + n = 12k^2 + 2k = 2(6k^2 + k)$. If $n = 2k + 1$, then $3n^2 + n = 3(4k^2 + 4k + 1) + 2k + 1 = 12k^2 + 14k + 4 = 2(6k^2 + 7k + 2)$. Both are even.

**Exercise 3.1-4.** The absolute value is the only obstacle, and each case removes it. If $x \le y$, then $\max = y$ and $|x - y| = y - x$, so the right side is $(x + y + y - x)/2 = y$. If $x > y$, then $\max = x$ and $|x - y| = x - y$, so the right side is $(x + y + x - y)/2 = x$.

**Exercise 3.1-5.** Squares have only two remainders mod $4$. If $n = 2k$ then $n^2 = 4k^2$ has remainder $0$. If $n = 2k + 1$ then $n^2 = 4(k^2 + k) + 1$ has remainder $1$. A sum $a^2 + b^2$ then has remainder $0$, $1$ or $2$, never $3$. The number $2023$ has remainder $3$ (since $2020 = 4 \cdot 505$), so it is not a sum of two squares.

**Exercise 3.1-6.** Show separately that $2$ and $3$ divide the product, and then combine. Of three consecutive integers $n - 1$, $n$, $n + 1$, at least one is even, since the parities alternate. Exactly one is a multiple of $3$, since the remainders mod $3$ of consecutive integers are three different values in a cycle. So the product has the factors $2$ and $3$. To combine them, let $m$ be a multiple of both: write $m = 2t$; then $3 \mid 2t$, so $3 \mid 3t - 2t = t$, and $6 \mid m$.

**Exercise 3.1-7.** The difference of the two sides is a square: $(x^2 + y^2)/2 - xy = (x - y)^2/2 \ge 0$. For $x, y \ge 0$ apply this to $\sqrt x$ and $\sqrt y$: $\sqrt{xy} = \sqrt x \sqrt y \le (x + y)/2$.

**Exercise 3.1-8.** Divisibility in both directions forces the two cofactors to be $1$. Let $b = ac$ and $a = bd$ with positive integers $c$ and $d$. Then $a = acd$, so $cd = 1$ since $a > 0$. Positive integers with product $1$ are both $1$, so $b = a$.

**Exercise 3.1-9.** For $n = 0, \dots, 39$ the numbers $41, 43, 47, 53, \dots$ are prime (a computer check), and for $n = 40$ the value is $1681 = 41^2$. The statement is false, so no proof of it can exist, direct or otherwise; forty true cases are a check, not an argument for every $n$.

**Exercise 3.1-10.** The idea is to find a multiple of $3$ among the factors of $n^3 - n = (n - 1) n (n + 1)$. If $n = 3k$, then $3 \mid n$. If $n = 3k + 1$, then $n - 1 = 3k$. If $n = 3k + 2$, then $n + 1 = 3(k + 1)$. In each case one factor is a multiple of $3$, so $3 \mid n^3 - n$. The product of three consecutive integers is divisible by $6$ (Exercise 3.1-6), so $n^3 - n$ is divisible by $6$.

### Section 3.2: Indirect proof

**Exercise 3.2-1.** The contrapositive is: if $n$ is odd, then $5n + 3$ is even. Suppose $n$ is odd, $n = 2k + 1$. Then $5n + 3 = 10k + 8 = 2(5k + 4)$ is even. This proves the contrapositive, and so the claim.

**Exercise 3.2-2.** Suppose $n$ is the largest integer. Then $n + 1$ is an integer and $n + 1 > n$, which contradicts the choice of $n$.

**Exercise 3.2-3.** The proof of Theorem P1.3.27 for $\sqrt 2$ works again once the fact about $p^2$ is proved. If $3 \nmid p$, then $p = 3k + 1$ or $p = 3k + 2$, and $p^2 = 9k^2 + 6k + 1$ or $p^2 = 9k^2 + 12k + 4$, with remainder $1$ in both cases. So $3 \mid p^2$ implies $3 \mid p$. Suppose $\sqrt 3 = p/q$ in lowest terms. Then $p^2 = 3q^2$, so $3 \mid p$, $p = 3k$, and $9k^2 = 3q^2$ gives $q^2 = 3k^2$, so $3 \mid q$. Both are multiples of $3$, a contradiction.

**Exercise 3.2-4.** If $rx$ were rational, dividing by $r$ would make $x$ rational. Suppose $rx$ is rational, $rx = u/v$, and write $r = s/t$ with $s \ne 0$, which is possible because $r \ne 0$. Then $x = (rx)/r = ut/(vs)$ is rational, which contradicts the choice of $x$.

**Exercise 3.2-5.** Suppose $x^2 - y^2 = 2$. Then $(x - y)(x + y) = 2$ with $x - y$ and $x + y$ of the same parity, because their difference is $2y$. If both are odd, the product is odd. If both are even, the product is a multiple of $4$. Neither gives $2$. The same argument shows that $x^2 - y^2 = 4k + 2$ has no solution for any $k$: the product is $2$ more than a multiple of $4$, so it is even but not a multiple of $4$.

**Exercise 3.2-6.** The two sides of $10^p = 2^q$ have different prime factors. Suppose $\log_{10} 2 = p/q$ with positive integers $p$ and $q$ (the number is positive). Then $10^p = 2^q$, that is, $2^p 5^p = 2^q$. If $p \le q$, divide by $2^p$ to get $5^p = 2^{q - p}$. The left side is odd, so $q > p$ is impossible, because then the right side is even. If $q = p$, the equation reads $5^p = 1$, which is false for $p \ge 1$. If $p > q$, divide by $2^q$ to get $2^{p - q} 5^p = 1$, which is false since the left side is larger than $1$.

**Exercise 3.2-7.** A prime divisor $q \le n$ would divide both $n!$ and $n! + 1$. Let $N = n! + 1 \ge 3$, and let $q$ be its smallest divisor larger than $1$. The number $q$ is a prime, as in the proof of Theorem P1.3.30. Suppose $q \le n$. Then $q \mid n!$ and $q \mid N$, so $q \mid N - n! = 1$, which is false. So $q > n$.

**Exercise 3.2-8.** Let $ab = e = ba$ and $ac = e = ca$. Then $b = be = b(ac) = (ba)c = ec = c$.

**Exercise 3.2-9.** Suppose $\sqrt 6 = p/q$ in lowest terms. Then $p^2 = 6q^2$, so $p^2$ is even and $p$ is even, $p = 2k$. Then $4k^2 = 6q^2$ and $2k^2 = 3q^2$. If $q$ were odd, $3q^2$ would be odd, but $2k^2$ is even. So $q$ is even, which contradicts the lowest terms. For the sum, suppose $r = \sqrt 2 + \sqrt 3$ is rational. Then $r^2 = 5 + 2\sqrt 6$, so $\sqrt 6 = (r^2 - 5)/2$ is rational. This contradicts the first part.

**Exercise 3.2-10.** Suppose $a$ and $b$ are both odd. Then $a^2$ and $b^2$ have remainder $1$ mod $4$, so $a^2 + b^2$ has remainder $2$. A square has remainder $0$ or $1$ mod $4$ (Exercise 3.1-5), so $a^2 + b^2 \ne c^2$. This is a contradiction. So at least one of $a$ and $b$ is even.

### Section 3.3: Writing proofs and common errors

**Exercise 3.3-1.** If $x \ge 0$ then $|x| = x$. If $x < 0$ then $|x| = -x > 0 > x$. For the product, take the signs of $x$ and $y$ in turn. If $x, y \ge 0$ then $xy \ge 0$ and $|xy| = xy = |x||y|$. If $x \ge 0 > y$ then $xy \le 0$, so $|xy| = -xy = x(-y) = |x||y|$. The case $x < 0 \le y$ is the same by symmetry. If $x, y < 0$ then $xy > 0$ and $|xy| = xy = (-x)(-y) = |x||y|$.

**Exercise 3.3-2.** If $n = 2k$ then $n^2 + n = 2(2k^2 + k)$. If $n = 2k + 1$ then $n + 1 = 2(k + 1)$ and $n^2 + n = n(n + 1)$ is even. For $n^3 - n = (n - 1) n (n + 1)$ one of the three factors is a multiple of $3$: the remainders of $n - 1$, $n$, $n + 1$ mod $3$ are three consecutive values of a cycle, and one of them is $0$.

**Exercise 3.3-3.** The error is the step "divide by $a - b$", since $a - b = 0$. In a false proof of $0 = 1$ the zero can hide inside a logarithm: $1^0 = 1^1$, so taking logarithms gives $0 \cdot \log 1 = 1 \cdot \log 1$, and "comparing the exponents", which is dividing by $\log 1$, gives $0 = 1$. The error is the same division, since $\log 1 = 0$.

**Exercise 3.3-4.** The claim is unchanged by the exchange of $a$ and $b$, so wlog $a \le b$. Then $\max(a, b) = b$ and $|a - b| = b - a$, so $(a + b + |a - b|)/2 = (a + b + b - a)/2 = b$.

**Exercise 3.3-5.** (a) $a = 6$, $b = 2$, $c = 3$: $6 \mid 6$, but $6 \nmid 2$ and $6 \nmid 3$. (b) $n = -1$: $n^2 = 1 > -1 = n$, but $n \not> 1$. (c) $a = 1$, $b = -1$: $a^2 = b^2$ and $a \ne b$.

**Exercise 3.3-6.** Prove a cycle, which is shorter than three pairs. (i) implies (iii): if $n = 2k$ then $n^2 = 4k^2$. (iii) implies (ii): a multiple of $4$ is a multiple of $2$. (ii) implies (i): if $n$ is odd then $n^2$ is odd (parity theorem), which is the contrapositive. The cycle proves all three equivalent.

**Exercise 3.3-7.** The step divides by $x$, and $x$ may be $0$. The claim is false: $x = 0$ satisfies $x^2 = x$ and $x \ne 1$. The correct statement is $x = 0$ or $x = 1$, by $x(x - 1) = 0$.

**Exercise 3.3-8.** For $n = 40$ the value is $1681 = 41 \cdot 41$, and for $n = 0, \dots, 39$ the value is prime, as a computer check shows, so $40$ is the smallest. The values $n \le 100$ with a composite value are $40, 41, 44, 49, 56, 65, 76, 81, 82, 84, 87, 89, 91, 96$, which is $14$ values.

**Exercise 3.3-9.** If $a$ and $b$ are both even, $a = 2k$, $b = 2m$, then $a + b = 2(k + m)$. If both are odd, $a = 2k + 1$, $b = 2m + 1$, then $a + b = 2(k + m + 1)$. If one is even and one is odd, the sum is odd (Exercise 3.1-1). The three cases cover all pairs. So $a + b$ is even iff $a$ and $b$ have the same parity.

**Exercise 3.3-10.** The two sentences differ only in the order of the quantifiers. In the integers, the first sentence is true ($y = x + 1$) and the second is false (there is no largest integer). In the interval $[0, 1]$ of the reals, both are false: for $x = 1$ there is no $y > 1$ in the interval, and for each $y$ the element $x = y$ gives $y > x$ false. The proof that passes from the first sentence to the second swaps the quantifiers: the $y$ of the first depends on $x$, and the second needs one $y$ for all $x$.
