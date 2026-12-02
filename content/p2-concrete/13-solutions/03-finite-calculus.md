---
title: Solutions to Chapter 3
sources: [GKP94]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 3: Finite calculus

### Section 3.1: Differences, falling powers and definite sums

**Exercise 3.1-1.** $6^{\underline{4}} = 6 \cdot 5 \cdot 4 \cdot 3 = 360$ and $6^{\overline{4}} = 6 \cdot 7 \cdot 8 \cdot 9 = 3024$. Next, $(-2)^{\underline{3}} = (-2)(-3)(-4) = -24$. Last, a negative exponent gives a quotient: $4^{\underline{-2}} = \frac{1}{(4+1)(4+2)} = \frac{1}{30}$. As a check of the proposition on falling and rising powers, $6^{\overline{4}} = 9^{\underline{4}} = 9 \cdot 8 \cdot 7 \cdot 6$.

**Exercise 3.1-2.** Shift the argument. Since $1/x = 1/((x-1) + 1)$, the definition gives $1/x = (x-1)^{\underline{-1}}$. If $g(x) = h(x - 1)$, then $\Delta g(x) = h(x) - h(x-1) = (\Delta h)(x-1)$. With $h(y) = y^{\underline{-1}}$ and $\Delta h(y) = -y^{\underline{-2}}$, this gives $\Delta(1/x) = -(x-1)^{\underline{-2}} = -\frac{1}{x(x+1)}$. Directly, $\frac{1}{x+1} - \frac{1}{x} = \frac{x - (x+1)}{x(x+1)} = -\frac{1}{x(x+1)}$, which agrees. The formula holds for $x \ne 0, -1$.

**Exercise 3.1-3.** Here $k^{\underline{0}} = 1$, so the sum is $\sum_{0 \le k < n} c^k$. Since $\Delta c^x = (c-1) c^x$, the function $c^x/(c-1)$ is an indefinite sum of $c^x$, and the fundamental theorem gives $\sum_{0 \le k < n} c^k = \frac{c^n - 1}{c - 1}$. For $c = 3$ and $n = 4$: $1 + 3 + 9 + 27 = 40$, and $(81 - 1)/2 = 40$.

**Exercise 3.1-4.** The condition $\Delta f = f$ says $f(x+1) = 2 f(x)$ for every integer $x$, so $f$ is fixed by its value at $0$, in both directions. Induction upward gives $f(n) = 2^n f(0)$ for $n \ge 0$, and the relation $f(x) = f(x+1)/2$ with induction downward gives $f(-n) = 2^{-n} f(0)$. So $f(x) = C \cdot 2^x$ with $C = f(0)$. Conversely, $\Delta(C 2^x) = C 2^x$ for every constant $C$. In the same way, $\Delta f = 2f$ says $f(x+1) = 3 f(x)$, and the solutions are exactly the functions $C \cdot 3^x$.

**Exercise 3.1-5.** Pull out powers of $2$ and signs. By the definition, $(1/2)^{\underline{m}} = \prod_{0 \le j < m} \bigl(\frac{1}{2} - j\bigr) = 2^{-m} \prod_{0 \le j < m} (1 - 2j)$. The factor for $j = 0$ is $1$, and for $1 \le j < m$ the factor is $-(2j - 1)$. So the product is $(-1)^{m-1} \cdot 1 \cdot 3 \cdot 5 \cdots (2m - 3)$. The product of the odd numbers below $2m - 2$ is $(2m-2)!$ divided by the product of the even numbers $2 \cdot 4 \cdots (2m-2) = 2^{m-1} (m-1)!$. So

$$\Bigl(\frac{1}{2}\Bigr)^{\underline{m}} = (-1)^{m-1} \frac{(2m-2)!}{2^m \cdot 2^{m-1} (m-1)!} = (-1)^{m-1} \frac{(2m-2)!}{2^{2m-1} (m-1)!}.$$

For $m = 1$ this gives $\frac{0!}{2 \cdot 0!} = \frac{1}{2}$, and for $m = 2$ it gives $-\frac{2!}{8 \cdot 1!} = -\frac{1}{4} = \frac{1}{2} \cdot \bigl(-\frac{1}{2}\bigr)$.

**Exercise 3.1-6.** Apply the law with exponents $-m$ and $m$: $p_0(x) = p_{-m}(x) \, p_m(x + m)$. By the assumption, $p_0(x) = x^{\underline{0}} = 1$ and $p_m(x + m) = (x+m)^{\underline{m}} = (x+m)(x+m-1) \cdots (x+1)$. So $p_{-m}(x) = \frac{1}{(x+1)(x+2)\cdots(x+m)} = x^{\underline{-m}}$. The law of exponents leaves no other choice for the negative falling powers.

**Exercise 3.1-7.** By the proposition on falling and rising powers, $k(k+1)(k+2) = k^{\overline{3}} = (k+2)^{\underline{3}}$. Put $j = k + 2$:

$$\sum_{0 \le k < n} k(k+1)(k+2) = \sum_{2 \le j < n+2} j^{\underline{3}} = \frac{(n+2)^{\underline{4}} - 2^{\underline{4}}}{4} = \frac{(n+2)(n+1)n(n-1)}{4},$$

since $2^{\underline{4}} = 0$. For $n = 3$ the sum is $0 + 6 + 24 = 30$ and $5 \cdot 4 \cdot 3 \cdot 2/4 = 30$.

**Exercise 3.1-8.** For $k \ge 1$, $\frac{1}{k(k+1)(k+2)} = (k-1)^{\underline{-3}}$. Put $j = k - 1$, so $0 \le j < n$. The corollary on sums of falling powers with $m = -3$ and $a = 0$ gives

$$\sum_{0 \le j < n} j^{\underline{-3}} = \frac{n^{\underline{-2}} - 0^{\underline{-2}}}{-2} = \frac{1}{2}\Bigl(\frac{1}{2} - \frac{1}{(n+1)(n+2)}\Bigr) = \frac{1}{4} - \frac{1}{2(n+1)(n+2)}.$$

For $n = 2$ the sum is $\frac{1}{6} + \frac{1}{24} = \frac{5}{24}$, and $\frac{1}{4} - \frac{1}{24} = \frac{5}{24}$.

**Exercise 3.1-9.** For $m \ge 2$ the exponent $1 - m$ is not $0$, and the corollary on sums of falling powers gives

$$\sum_{0 \le k < n} k^{\underline{-m}} = \frac{n^{\underline{1-m}} - 0^{\underline{1-m}}}{1 - m} = \frac{1}{m-1}\Bigl(\frac{1}{(m-1)!} - \frac{1}{(n+1)(n+2)\cdots(n+m-1)}\Bigr).$$

As $n \to \infty$ the last fraction tends to $0$, because its denominator is at least $n + 1$. The terms of the series are positive, so the series converges, and its sum is $\frac{1}{(m-1)(m-1)!}$. For $m = 2$ this is $\sum_{k \ge 0} \frac{1}{(k+1)(k+2)} = 1$, as in Example P2.3.25.

**Exercise 3.1-10.** The products $x^{\overline{m}} = x(x+1)\cdots(x+m-1)$ and $(x-1)^{\overline{m}} = (x-1)x\cdots(x+m-2)$ share the $m - 1$ factors $x, \dots, x + m - 2$, whose product is $x^{\overline{m-1}}$. So $\nabla x^{\overline{m}} = x^{\overline{m-1}} \bigl((x + m - 1) - (x - 1)\bigr) = m \, x^{\overline{m-1}}$. For the sum, let $g(x) = x^{\overline{m+1}}/(m+1)$, so $\nabla g(x) = x^{\overline{m}}$. A sum of backward differences telescopes: $\sum_{1 \le k \le n} \nabla g(k) = \sum_{1 \le k \le n} (g(k) - g(k-1)) = g(n) - g(0)$. Since $m + 1 \ge 1$, the product $0^{\overline{m+1}}$ has the factor $0$, so $g(0) = 0$ and $\sum_{1 \le k \le n} k^{\overline{m}} = \frac{n^{\overline{m+1}}}{m+1}$. For $m = 1$ this is $1 + 2 + \cdots + n = \frac{n(n+1)}{2}$.

**Exercise 3.1-11.** Let $p = g - h$. Then $\Delta p = \Delta g - \Delta h = 0$, so $p(x+1) = p(x)$ for every real $x$: $p$ has period $1$. For the example take $g(x) = x^2$, which has $\Delta g = 2x + 1$, and $h(x) = x^2 + \sin 2\pi x$. Then $\Delta h(x) = 2x + 1 + \sin(2\pi x + 2\pi) - \sin 2\pi x = 2x + 1$, and $g - h = -\sin 2\pi x$ is not constant. On the integers the two functions agree, as part 4 of the rules of the difference operator requires.

**Exercise 3.1-12.** Pascal's rule makes each term a difference of consecutive terms. The rule, which is the corollary on the difference of a binomial coefficient at $x = r - 1$, gives $\binom{r}{k} = \binom{r-1}{k} + \binom{r-1}{k-1}$. Let $a_k = (-1)^k \binom{r-1}{k}$, so $a_{-1} = 0$. Then

$$(-1)^k \binom{r}{k} = (-1)^k \binom{r-1}{k} + (-1)^k \binom{r-1}{k-1} = a_k - a_{k-1}.$$

The sum over $0 \le k \le n$ telescopes to $a_n - a_{-1} = (-1)^n \binom{r-1}{n}$. For $r = 5$ and $n = 2$: $1 - 5 + 10 = 6 = \binom{4}{2}$.

### Section 3.2: Summation by parts and the harmonic numbers

**Exercise 3.2-1.** Take $u = x^2$ and $v = 2^x$, so $\Delta u = 2x + 1$ and $\Delta v = 2^x$. The first form of the product rule gives $\Delta(x^2 2^x) = x^2 2^x + 2^{x+1}(2x+1) = 2^x (x^2 + 4x + 2)$. At $x = 1$ the difference is $4 \cdot 4 - 1 \cdot 2 = 14$, and $2 \cdot 7 = 14$.

**Exercise 3.2-2.** Write $u, v$ for the values at $x$ and $u', v'$ for the values at $x + 1$. Then $\frac{u'}{v'} - \frac{u}{v} = \frac{u' v - u v'}{v v'}$. Add and subtract $uv$ in the numerator: $u'v - uv' = (u' - u) v - u (v' - v) = v \Delta u - u \Delta v$. The denominator is $v \cdot E v$.

**Exercise 3.2-3.** The theorem on the sum of $k x^k$ with $x = 3$ gives $\frac{3 - n 3^n + (n-1) 3^{n+1}}{4} = \frac{3 + 3^n (3n - 3 - n)}{4} = \frac{(2n - 3) 3^n + 3}{4}$. For $n = 3$ the sum is $0 + 3 + 18 = 21$, and $(3 \cdot 27 + 3)/4 = 21$.

**Exercise 3.2-4.** With $x = \frac{1}{2}$ the same theorem gives

$$\sum_{0 \le k < n} \frac{k}{2^k} = 4\Bigl(\frac{1}{2} - \frac{n}{2^n} + \frac{n-1}{2^{n+1}}\Bigr) = 2 - \frac{4n - 2n + 2}{2^n} = 2 - \frac{n+1}{2^{n-1}}.$$

Since $(n+1)/2^{n-1} \to 0$, the limit is $2$, which is also $\frac{x}{(1-x)^2}$ at $x = \frac{1}{2}$. For $n = 3$ the sum is $0 + \frac{1}{2} + \frac{2}{4} = 1$ and $2 - \frac{4}{4} = 1$.

**Exercise 3.2-5.** Take $u(k) = k^2$ and $\Delta v(k) = (-1)^k$, with $v(k) = -\frac{1}{2}(-1)^k$, so $v(k+1) = \frac{1}{2}(-1)^k$ and $\Delta u(k) = 2k + 1$. Summation by parts gives

$$\sum_{0 \le k < n} (-1)^k k^2 = -\frac{n^2 (-1)^n}{2} - \sum_{0 \le k < n} (-1)^k k - \frac{1}{2}\sum_{0 \le k < n} (-1)^k.$$

Example P2.3.41 gives $\sum (-1)^k k = \frac{(-1)^{n+1} n}{2} - \frac{1 - (-1)^n}{4}$, and $\sum (-1)^k = \frac{1 - (-1)^n}{2}$. The terms with $1 - (-1)^n$ cancel, and the sum is $\frac{(-1)^{n+1} n^2}{2} + \frac{(-1)^n n}{2} = (-1)^{n-1} \frac{n(n-1)}{2}$. For $n = 4$: $0 - 1 + 4 - 9 = -6$ and $-\frac{4 \cdot 3}{2} = -6$.

**Exercise 3.2-6.** Let $S$ be the sum, and take $u(k) = H_k$ and $\Delta v(k) = \frac{1}{k+1}$, so $v(k) = H_k$ by the theorem on the discrete logarithm, and $\Delta u(k) = \frac{1}{k+1}$. Summation by parts gives

$$S = H_n^2 - \sum_{0 \le k < n} \frac{H_{k+1}}{k+1} = H_n^2 - \sum_{0 \le k < n} \frac{H_k + \frac{1}{k+1}}{k+1} = H_n^2 - S - H_n^{(2)}.$$

So $2S = H_n^2 - H_n^{(2)}$. For $n = 3$: $S = 0 + \frac{1}{2} + \frac{3/2}{3} = 1$, and $\frac{1}{2}\bigl(\frac{121}{36} - \frac{49}{36}\bigr) = 1$.

**Exercise 3.2-7.** Take $u(k) = H_k^2$ and $\Delta v(k) = 1$, so $v(k) = k$. Here $\Delta u(k) = (H_{k+1} - H_k)(H_{k+1} + H_k) = \frac{1}{k+1}\bigl(2 H_k + \frac{1}{k+1}\bigr)$, and $v(k+1) \Delta u(k) = 2H_k + \frac{1}{k+1}$. So

$$\sum_{0 \le k < n} H_k^2 = n H_n^2 - 2 \sum_{0 \le k < n} H_k - H_n = n H_n^2 - 2(n H_n - n) - H_n,$$

by the theorem on the sum of harmonic numbers. Add $H_n^2$ and drop the term $H_0^2 = 0$: $\sum_{1 \le k \le n} H_k^2 = (n+1) H_n^2 - (2n+1) H_n + 2n$. For $n = 2$: $1 + \frac{9}{4} = \frac{13}{4}$, and $3 \cdot \frac{9}{4} - 5 \cdot \frac{3}{2} + 4 = \frac{27 - 30 + 16}{4} = \frac{13}{4}$.

**Exercise 3.2-8.** Since $k(k-1) = 2\binom{k}{2}$, the theorem on the sum of $\binom{k}{m} H_k$ with $m = 2$ gives

$$\sum_{0 \le k < n} k(k-1) H_k = 2 \binom{n}{3}\Bigl(H_n - \frac{1}{3}\Bigr) = \frac{n(n-1)(n-2)}{3}\Bigl(H_n - \frac{1}{3}\Bigr).$$

For $n = 4$: $2 H_2 + 6 H_3 = 3 + 11 = 14$, and $8\bigl(\frac{25}{12} - \frac{4}{12}\bigr) = 8 \cdot \frac{7}{4} = 14$.

**Exercise 3.2-9.** For $k \ge 1$, $\frac{1}{k(k+1)} = \frac{1}{k} - \frac{1}{k+1} = \Delta v(k)$ with $v(k) = -\frac{1}{k}$. Use summation by parts on $1 \le k < n+1$ with $u(k) = H_k$:

$$\sum_{1 \le k \le n} \frac{H_k}{k(k+1)} = -\frac{H_{n+1}}{n+1} + \frac{H_1}{1} + \sum_{1 \le k \le n} \frac{1}{k+1} \cdot \frac{1}{k+1} = 1 - \frac{H_{n+1}}{n+1} + H_{n+1}^{(2)} - 1.$$

Now $H_{n+1}^{(2)} = H_n^{(2)} + \frac{1}{(n+1)^2}$ and $\frac{H_{n+1}}{n+1} = \frac{H_n}{n+1} + \frac{1}{(n+1)^2}$, so the sum is $H_n^{(2)} - \frac{H_n}{n+1}$. For $n = 2$: $\frac{1}{2} + \frac{3/2}{6} = \frac{3}{4}$, and $\frac{5}{4} - \frac{1}{2} = \frac{3}{4}$. As $n \to \infty$ the sum tends to $\frac{\pi^2}{6}$, by the two given limits.

**Exercise 3.2-10.** With $u(k) = k$ and $\Delta v(k) = \binom{k}{m}$ take $v(k) = \binom{k}{m+1}$ and $\Delta u = 1$. Summation by parts gives

$$\sum_{0 \le k < n} k \binom{k}{m} = n \binom{n}{m+1} - \sum_{0 \le k < n} \binom{k+1}{m+1} = n \binom{n}{m+1} - \binom{n+1}{m+2},$$

since $\sum_{0 \le k < n} \binom{k+1}{m+1} = \sum_{0 \le j \le n} \binom{j}{m+1}$ (the term $j = 0$ is $0$), which is $\binom{n+1}{m+2}$ by the corollary on sums over the upper index. For $m = 1$ and $n = 4$: $0 + 1 + 4 + 9 = 14$, and $4 \cdot 6 - 10 = 14$.

**Exercise 3.2-11.** Write $b_k$ as a difference of partial sums. Put $B_0 = 0$, so $b_k = B_{k+1} - B_k = \Delta B(k)$. Summation by parts with $u(k) = a_k$ on $0 \le k < n - 1$, plus the last term, gives

$$\sum_{0 \le k < n} a_k b_k = a_{n-1} B_n - \sum_{0 \le k < n-1} B_{k+1} (a_{k+1} - a_k).$$

(Expanding shows that the coefficient of each $B_j$ on the right is $a_{j-1} - a_j$ for $1 \le j < n$ and $a_{n-1}$ for $j = n$, as on the left.) Each $a_k - a_{k+1} \ge 0$, and $|B_j| \le M$. So the absolute value is at most $M a_{n-1} + M \sum_{0 \le k < n-1} (a_k - a_{k+1}) = M a_{n-1} + M (a_0 - a_{n-1}) = M a_0$.

### Section 3.3: Difference tables and Newton's formula

**Exercise 3.3-1.** The table of $x^4$ for $0 \le x \le 5$ has the rows $0, 1, 16, 81, 256, 625$; then $1, 15, 65, 175, 369$; then $14, 50, 110, 194$; then $36, 60, 84$; then $24, 24$; then $0$. The left edge is $0, 1, 14, 36, 24$, and Newton's formula gives $x^4 = \binom{x}{1} + 14\binom{x}{2} + 36\binom{x}{3} + 24\binom{x}{4}$. Divide by the factorials: $x^4 = x^{\underline{1}} + 7 x^{\underline{2}} + 6 x^{\underline{3}} + x^{\underline{4}}$. The fourth row is $4! = 24$, as the theorem on the $n$th difference says.

**Exercise 3.3-2.** By Exercise 3.3-1 and the corollary on sums of falling powers,

$$\sum_{0 \le k < n} k^4 = \frac{n^{\underline{2}}}{2} + \frac{7 n^{\underline{3}}}{3} + \frac{6 n^{\underline{4}}}{4} + \frac{n^{\underline{5}}}{5}.$$

Take out $\frac{n(n-1)}{30}$. What is left is $15 + 70(n-2) + 45(n-2)(n-3) + 6(n-2)(n-3)(n-4)$. Expand: the constant term is $15 - 140 + 270 - 144 = 1$, the coefficient of $n$ is $70 - 225 + 156 = 1$, the coefficient of $n^2$ is $45 - 54 = -9$, and that of $n^3$ is $6$. So the sum is $\frac{n(n-1)(6n^3 - 9n^2 + n + 1)}{30} = \frac{n(n-1)(2n-1)(3n^2 - 3n - 1)}{30}$. For $n = 3$: $0 + 1 + 16 = 17$, and $\frac{3 \cdot 2 \cdot 5 \cdot 17}{30} = 17$.

**Exercise 3.3-3.** The table is $1, 0, 3, 16$; then $-1, 3, 13$; then $4, 10$; then $6$. Since $p$ has degree at most $3$, the row $\Delta^3 p$ is constant, so its next entry is $6$. Then the next entries of the rows above are $10 + 6 = 16$, then $13 + 16 = 29$, then $16 + 29 = 45$. So $p(4) = 45$. Newton's formula with the left edge $1, -1, 4, 6$ gives

$$p(x) = 1 - x + 4\binom{x}{2} + 6\binom{x}{3} = 1 - x + 2x(x-1) + x(x-1)(x-2) = x^3 - x^2 - x + 1 = (x-1)^2 (x+1).$$

Indeed $p(4) = 9 \cdot 5 = 45$.

**Exercise 3.3-4.** Compute $\Delta^n$ of $1/x$ in two ways. Let $f(x) = \frac{1}{x} = (x-1)^{\underline{-1}}$. The theorem on the difference of a falling power, applied $n$ times, gives $\Delta^n (x-1)^{\underline{-1}} = (-1)(-2)\cdots(-n) (x-1)^{\underline{-1-n}} = \frac{(-1)^n n!}{x (x+1) \cdots (x+n)}$, valid for $x \notin \{0, -1, \dots, -n\}$. The theorem on powers of the difference operator gives $\Delta^n f(x) = \sum_k \binom{n}{k} (-1)^{n-k} \frac{1}{x+k}$. Compare and multiply by $(-1)^n$:

$$\sum_{0 \le k \le n} \binom{n}{k} \frac{(-1)^k}{x+k} = \frac{n!}{x(x+1)\cdots(x+n)}.$$

For $n = 2$ and $x = 1$ the left side is $1 - 1 + \frac{1}{3} = \frac{1}{3}$, and $\frac{2}{6} = \frac{1}{3}$.

**Exercise 3.3-5.** Since $\Delta c^x = (c-1) c^x$ and $\Delta$ is linear, induction gives $\Delta^n c^x = (c-1)^n c^x$. The theorem on powers of the difference operator at $x = 0$ gives $\sum_k \binom{n}{k} (-1)^{n-k} c^k = \Delta^n c^x \big|_{x=0} = (c-1)^n$. This is the binomial theorem for $(c + (-1))^n$.

**Exercise 3.3-6.** By Newton's formula, $p(x) = \sum_{0 \le k \le d} \Delta^k p(0) \binom{x}{k}$. Each $\Delta^k p(0) = \sum_j \binom{k}{j} (-1)^{k-j} p(j)$ is an integer, since it uses only $p(0), \dots, p(k)$ with $k \le d$. It remains to show that $\binom{n}{k}$ is an integer for each integer $n$ and $k \ge 0$. For $n \ge 0$ it counts the subsets of size $k$ of a set of $n$ elements (Chapter 6 proves this; it also follows from Pascal's rule by induction on $n$). For $n < 0$, the proposition on falling and rising powers gives $n^{\underline{k}} = (-1)^k (-n)^{\overline{k}} = (-1)^k (k - n - 1)^{\underline{k}}$, so $\binom{n}{k} = (-1)^k \binom{k - n - 1}{k}$ with $k - n - 1 \ge 0$. So $p(n)$ is an integer. The polynomial $\binom{x}{2} = \frac{x^2 - x}{2}$ has degree $2$, takes the integer values $0, 0, 1$ at $0, 1, 2$, and its coefficients are not integers.

**Exercise 3.3-7.** The number $\Delta^k q(0)$ depends only on $q(0), \dots, q(k)$, by the theorem on powers of the difference operator. For $k \le n$ these are the values $2^0, \dots, 2^k$, so $\Delta^k q(0) = \Delta^k 2^x \big|_{x=0} = 1$. Newton's formula gives $q(x) = \sum_{0 \le k \le n} \binom{x}{k}$. So $q(n+1) = \sum_{0 \le k \le n} \binom{n+1}{k} = 2^{n+1} - \binom{n+1}{n+1} = 2^{n+1} - 1$, by the binomial theorem (Example P2.3.58 with $c = 2$). The example $1, 2, 4, 8, 16, 31$ in the text is the case $n = 4$.

**Exercise 3.3-8.** The left side is $\Delta^n f(0)$ for $f(x) = x^{n+1}$. Expand $x^{\underline{n+1}} = \prod_{0 \le j \le n} (x - j) = x^{n+1} - (0 + 1 + \cdots + n) x^n + \cdots = x^{n+1} - \binom{n+1}{2} x^n + (\text{lower terms})$. So $x^{n+1} - x^{\underline{n+1}} - \binom{n+1}{2} x^{\underline{n}}$ has degree less than $n$, because $x^{\underline{n}} = x^n + (\text{lower terms})$. Apply $\Delta^n$ and the theorem on the $n$th difference of a polynomial: the part of degree less than $n$ goes to $0$, $\Delta^n x^{\underline{n}} = n!$ and $\Delta^n x^{\underline{n+1}} = (n+1)! \, x$, which is $0$ at $x = 0$. So $\Delta^n f(0) = \binom{n+1}{2} n!$. For $n = 2$: $1 \cdot 0 - 2 \cdot 1 + 1 \cdot 8 = 6$, and $2! \cdot 3 = 6$.

**Exercise 3.3-9.** Let $p(x) = \sum_{0 \le k \le d} \Delta^k f(0) \binom{x}{k}$ and $g = f - p$ on $\mathbb{Z}$. By the corollary on the difference of a binomial coefficient, $\Delta^k \binom{x}{j} = \binom{x}{j-k}$, which is $[j = k]$ at $x = 0$ for $0 \le j, k \le d$. So $\Delta^k p(0) = \Delta^k f(0)$, and $\Delta^k g(0) = 0$ for $0 \le k \le d$. Also $\Delta^{d+1} p = 0$ because $p$ has degree at most $d$, so $\Delta^{d+1} g = 0$ on $\mathbb{Z}$. Now show by downward induction on $k$ that $\Delta^k g = 0$ on $\mathbb{Z}$ for $k = d, d-1, \dots, 0$. The function $\Delta^k g$ has difference $\Delta^{k+1} g = 0$, so it is constant on $\mathbb{Z}$ by part 4 of the rules of the difference operator, and the constant is $\Delta^k g(0) = 0$. For $k = 0$ this says $f = p$ on all of $\mathbb{Z}$.

**Exercise 3.3-10.** By the lemma on the basis of falling powers, $k^m = \sum_{0 \le j \le m} c_j k^{\underline{j}}$ with $c_m = 1$. By the corollary on sums of falling powers, $S_m(n) = \sum_{0 \le j \le m} c_j \frac{n^{\underline{j+1}}}{j+1}$. Each $n^{\underline{j+1}}$ is a polynomial of degree $j + 1$ with the factor $n$, so $S_m$ is a polynomial with constant term $0$. Its degree is $m + 1$, and only the term $j = m$ has degree $m + 1$, with leading coefficient $\frac{c_m}{m+1} = \frac{1}{m+1}$. For $m = 0$ the sum is $n$, with the convention $0^0 = 1$.

**Exercise 3.3-11.** By the theorem on the discrete logarithm, $\Delta H_x = x^{\underline{-1}}$ for integers $x \ge 0$. Then $k - 1$ more differences give $\Delta^k H_x = (-1)(-2)\cdots(-(k-1)) \, x^{\underline{-k}} = (-1)^{k-1} (k-1)! \, x^{\underline{-k}}$. At $x = 0$, with $0^{\underline{-k}} = \frac{1}{k!}$, this is $\frac{(-1)^{k-1}}{k}$. Newton's formula holds for every function on the nonnegative integers, so

$$H_n = H_0 + \sum_{1 \le k \le n} \binom{n}{k} \frac{(-1)^{k-1}}{k} = \sum_{1 \le k \le n} \binom{n}{k} \frac{(-1)^{k-1}}{k}.$$

For $n = 3$: $3 - \frac{3}{2} + \frac{1}{3} = \frac{11}{6} = H_3$.
