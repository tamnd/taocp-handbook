---
title: Solutions to Chapter 8
sources: [Vel19, LLM18]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: [auditor@claude-opus-5-5]
---
## Solutions to Chapter 8: Loop invariants and termination

### Section 8.1: States and invariants

**Exercise 8.1-1.** Take the invariant $s = i(i - 1)/2$ with $1 \le i \le n + 1$, for $n \ge 0$. Initially $i = 1$ and $s = 0 = 1 \cdot 0 / 2$. A pass runs only when $i \le n$. It gives $s' = s + i = i(i-1)/2 + i = i(i + 1)/2 = i'(i' - 1)/2$ for $i' = i + 1 \le n + 1$. At exit $i > n$, so $i = n + 1$ and $s = (n + 1) n / 2$.

**Exercise 8.1-2.** The states $(r, b, e)$ at the start of each pass, and the final state, are $(1, 2, 10)$, $(1, 4, 5)$, $(4, 16, 2)$, $(4, 256, 1)$ and $(1024, 65536, 0)$. The product $r\, b^e$ is $2^{10} = 1024$ in each row, and the loop makes $4$ passes.

**Exercise 8.1-3.** *Initialization.* At the start $z = 0$, $x = m$, $y = n$, so $z + xy = mn$. *Maintenance.* Let $z + xy = mn$ and $y > 0$. If $y$ is odd the pass gives $z' = z + x$, $x' = x$ and $y' = y - 1$, so $z' + x'y' = z + x + x y - x = z + xy$. If $y$ is even the pass gives $x' = 2x$, $y' = y / 2$ and $z' = z$, so $z' + x'y' = z + 2x \cdot y/2 = z + xy$. *Use at exit.* At exit $y = 0$, so $z = z + x \cdot 0 = mn$.

**Exercise 8.1-4.** The invariant is $a^2 \le n$, with $n \ge 0$ and $a \ge 0$. Initially $0 \le n$. A pass runs only when $(a + 1)^2 \le n$, which says that the new value $a' = a + 1$ has $a'^2 \le n$. At exit the test fails, so $(a + 1)^2 > n$. Together $a^2 \le n < (a + 1)^2$, so $a = \lfloor \sqrt n \rfloor$. For $n = 1000$ the value $a$ rises from $0$ to $31$, because $31^2 = 961 \le 1000 < 1024 = 32^2$. So there are $31$ passes.

**Exercise 8.1-5.** The invariant is $m = qn + r$ and $r \ge 0$. Initially $q = 0$ and $r = m$, so $m = 0 \cdot n + m$ and $r \ge 0$. A pass runs only when $r \ge n$. It gives $q' n + r' = (q + 1) n + (r - n) = qn + r = m$ and $r' = r - n \ge 0$. At exit $r < n$, so $m = qn + r$ with $0 \le r < n$.

**Exercise 8.1-6.** The invariant is the parity of the sum of the numbers on the board. A step removes $a$ and $b$, which contribute $a + b$, and adds $|a - b|$. Since $|a - b| \equiv a - b \equiv a + b \pmod 2$, the parity of the sum is the same after the step. At the start the sum is $n(n + 1)/2$, and at the end there is one number, equal to the sum. So its parity is the parity of $n(n+1)/2$. For $n = 7$ the sum is $28$, which is even, so the last number is even and cannot be $1$.

**Exercise 8.1-7.** The loop is the one of the text, with the invariant $s + n \equiv N \pmod 9$. Initially $s + n = N$. In a pass write $n = 10q + d$ with $0 \le d \le 9$. The new values are $s' = s + d$ and $n' = q$, so $s' + n' = s + d + q = (s + 10q + d) - 9q = s + n - 9q$, which has the same residue mod $9$. At exit $n = 0$, so $s = S(N) \equiv N \pmod 9$. So $9 \mid N$ iff $9 \mid S(N)$, since $N$ and $S(N)$ have the same residue.

**Exercise 8.1-8.** The invariant is $m = \max(a_1, \dots, a_{i-1})$ and $2 \le i \le n + 1$. Initially $i = 2$ and $m = a_1$. A pass runs when $i \le n$. If $a_i > m$ the new $m$ is $a_i$, otherwise it is $m$, so the new $m$ is $\max(m, a_i) = \max(a_1, \dots, a_i)$, and the new $i$ is $i + 1 \le n + 1$. At exit $i = n + 1$, so $m = \max(a_1, \dots, a_n)$.

**Exercise 8.1-9.** Let $P(k)$ be the statement "if the state $s_k$ exists, then $I(s_k)$". *Base case.* $P(0)$ says $I(s_0)$, which is the initialization condition. *Step.* Let $P(k)$ hold and let $s_{k+1}$ exist. Then pass $k + 1$ ran, so the test was true in the state $s_k$, and $s_k$ exists, so $I(s_k)$ holds by $P(k)$. The maintenance condition applied to $s_k$ gives $I(s_{k+1})$. So $P(k + 1)$ holds. By induction $P(k)$ holds for all $k$. The maintenance condition is used in the step, and the initialization in the base case.

**Exercise 8.1-10.** The invariant is $u = F_k$ and $v = F_{k+1}$, with $0 \le k \le n$. Initially $k = 0$, $u = 0 = F_0$ and $v = 1 = F_1$. A pass runs when $k < n$, and gives $u' = v = F_{k+1}$, $v' = u + v = F_k + F_{k+1} = F_{k+2}$ and $k' = k + 1$. At exit $k = n$, so $u = F_n$. For the claim "$u = F_k$" alone, take a state with $k = 3$, $u = 2 = F_3$ and $v = 7$. The claim holds, and after one pass $u' = 7$ and $k' = 4$ but $F_4 = 3$, so the claim fails. So the claim is not maintained.

### Section 8.2: Variants and termination

**Exercise 8.2-1.** For the sum loop, $\mu = n + 1 - i$, which is a natural number since $i \le n + 1$ is in the invariant, and which falls by $1$. For the power loop, $\mu = e$, since $\lfloor e/2 \rfloor < e$ for $e > 0$. For the doubling loop, $\mu = y$, since a pass gives $y - 1$ or $y / 2$ with $y > 0$ (in the second case $y$ is even and positive, so $y / 2 < y$). For the division loop, $\mu = r$, since $r \ge n > 0$ gives $r - n < r$ and $r - n \ge 0$.

**Exercise 8.2-2.** After $t$ passes $e = \lfloor n / 2^t \rfloor$, by induction on $t$ ($\lfloor \lfloor n/2^t \rfloor / 2 \rfloor = \lfloor n / 2^{t+1} \rfloor$). The loop exits at the first $t$ for which $\lfloor n / 2^t \rfloor = 0$, which is the first $t$ with $2^t > n$. That $t$ is $\lfloor \log_2 n \rfloor + 1$. For $n = 13$, $2^3 = 8 \le 13 < 16 = 2^4$, so $t = 4$.

**Exercise 8.2-3.** The invariant is $n \equiv N \pmod 2$. At exit $n = 0$, so $N$ is even. So the loop is partially correct for the postcondition "$N$ is even". It is totally correct for the precondition "$N$ is a natural number and $N$ is even": then $n$ takes the values $N, N - 2, \dots, 0$, and the variant $n$ falls and is a natural number while the invariant holds and $n \ne 0$ (an even natural number that is not $0$ is at least $2$, so $n - 2 \ge 0$).

**Exercise 8.2-4.** From $7$: $7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1$, which is $16$ passes. From $9$: $9, 28, 14, 7$, and then the $16$ passes from $7$, so $19$ passes. From $12$: $12, 6, 3, 10, 5, 16, 8, 4, 2, 1$, which is $9$ passes.

**Exercise 8.2-5.** From $(2, 3)$: $3$ passes bring $y$ from $3$ to $0$. Then the pass with $y = 0$ takes $(2, 0)$ to $(1, 10)$, and $10$ passes bring $y$ to $0$, which is $11$ passes for $x = 2$. In the same way the pass for $x = 1$ and the $10$ passes after it make $11$ passes. The total is $3 + 11 + 11 = 25$.

**Exercise 8.2-6.** The invariant is $a, b \ge 1$ and $\gcd(a, b) = \gcd(A, B)$. Initially $a = A$ and $b = B$. A pass with $a > b$ gives $(a - b, b)$ with $a - b \ge 1$ and $\gcd(a - b, b) = \gcd(a, b)$ by the key lemma of Chapter 5. The case $b > a$ is the same. At exit $a = b$ and $\gcd(a, a) = a$, so the answer is $\gcd(A, B)$. The variant is $a + b$, a natural number that falls by $\min(a, b) \ge 1$. For $(48, 36)$ the passes give $(12, 36)$, $(12, 24)$ and $(12, 12)$, which is $3$ passes with the answer $12$.

**Exercise 8.2-7.** Let $\ell(N)$ be the number of binary digits of $N - 1$ for $N \ge 2$. It equals $\lceil \log_2 N \rceil$, since $2^{j-1} < N \le 2^j$ iff $2^{j-1} \le N - 1 < 2^j$. Let $f(N)$ be the number of passes. The claim $f(N) = \ell(N)$ is proved by strong induction on $N \ge 2$. For $N = 2$ the loop makes one pass to $1$, and $\ell(2) = 1$ since $N - 1 = 1$ has one digit. Let $N \ge 3$. The first pass gives $N' = \lceil N/2 \rceil \ge 2$ and $N' < N$, and then $f(N) = 1 + f(N')$. Since $N' - 1 = \lfloor (N - 1)/2 \rfloor$ is $N - 1$ with its last binary digit removed, $\ell(N') = \ell(N) - 1$. By the hypothesis $f(N') = \ell(N')$, so $f(N) = 1 + \ell(N) - 1 = \ell(N)$. For $N = 3$ the loop goes $3 \to 2 \to 1$, which is two passes, and $2 = \ell(3)$ since $N - 1 = 2 = 10_2$.

**Exercise 8.2-8.** Let the variant be a natural number with $\mu(s_0) = V$ and let it fall by at least $1$ at each pass. After $k$ passes $\mu(s_k) \le V - k$, by induction on $k$. Since $\mu(s_k) \ge 0$, $k \le V$ for every pass that happens, so there are at most $V$ passes. For the sum loop the variant $n + 1 - i$ starts at $n$ and falls by exactly $1$, so there are exactly $n$ passes. For Euclid's loop the variant $n = 851$ falls much faster than by $1$, and $(1147, 851)$ takes $4$ passes, far below the bound.

**Exercise 8.2-9.** The pair $(x, y)$ falls in the lexicographic order of $\mathbb N \times \mathbb N$: a pass with $y > 0$ keeps $x$ and lowers $y$, and a pass with $y = 0$ lowers $x$ (and sets $y$ to the new $x$). The invariant $x, y \ge 0$ holds. So the loop ends. Let $T(n)$ be the number of passes from $(n, n)$. From $(x, x)$ with $x \ge 1$ the loop makes $x$ passes that bring $y$ to $0$, and one pass that takes $(x, 0)$ to $(x - 1, x - 1)$, which is $x + 1$ passes. So $T(n) = T(n - 1) + n + 1$ and $T(0) = 0$, and $T(n) = \sum_{x=1}^{n} (x + 1) = n(n+1)/2 + n = n(n + 3)/2$. For $n = 3$ this is $9$.

**Exercise 8.2-10.** From $n = 7$ one pass gives $22$, which is larger, so $n$ does not fall. The number of binary digits of $7$ is $3$ and of $22 = 10110_2$ is $5$, so it rises too.

### Section 8.3: Euclid's algorithm and numbered assertions

**Exercise 8.3-1.** The rows $(m, n, r)$ are $(2024, 1024, 1000)$, $(1024, 1000, 24)$, $(1000, 24, 16)$, $(24, 16, 8)$ and $(16, 8, 0)$. The next $(m, n)$ is $(n, r)$ in each case. The gcd of the pair in each row is $8$: $\gcd(2024, 1024) = 8$, $\gcd(1024, 1000) = 8$, $\gcd(1000, 24) = 8$, $\gcd(24, 16) = 8$ and $\gcd(16, 8) = 8$. The answer is $8$ after $5$ divisions.

**Exercise 8.3-2.** The rows $(a', b', a, b, c, d)$ at the head of the loop are $(1, 0, 0, 1, 391, 299)$, $(0, 1, 1, -1, 299, 92)$ and $(1, -1, -3, 4, 92, 23)$. The quotients are $1$, $3$, $4$, and the last remainder is $0$. The algorithm stops with $d = 23$, $a = -3$ and $b = 4$. The check of the equations: row 1: $391 = c$ and $299 = d$. Row 2: $0 \cdot 391 + 299 = 299 = c$ and $391 - 299 = 92 = d$. Row 3: $391 - 299 = 92 = c$ and $-1173 + 1196 = 23 = d$.

**Exercise 8.3-3.** The invariant is $m \ge 1$, $n \ge 1$ and $\gcd(m, n) = \gcd(M, N)$. After a pass that does not stop, the new pair is $(n, r)$ with $m = qn + r$, and $\gcd(n, r) = \gcd(m, n)$ by the key lemma of Chapter 5: a number divides $m$ and $n$ iff it divides $n$ and $r = m - qn$. So the gcd of the new pair equals the old one, which equals $\gcd(M, N)$ by the invariant. Also $n \ge 1$ and $r \ge 1$ since $r \ne 0$.

**Exercise 8.3-4.** In the second row $(a', b', a, b, c, d) = (0, 1, 1, -1, 851, 296)$ and $q = 2$, $r = 851 - 592 = 259$. The new values are $\bar c = 296$, $\bar d = 259$, $\bar a' = 1$, $\bar b' = -1$, $\bar a = a' - qa = 0 - 2 = -2$ and $\bar b = b' - qb = 1 + 2 = 3$. Check: $\bar a' m + \bar b' n = 1147 - 851 = 296 = \bar c$ and $\bar a m + \bar b n = -2294 + 2553 = 259 = \bar d$. These are the values of the third row.

**Exercise 8.3-5.** For $(48, 36)$: both even, so halve twice to $(12, 9)$ with $k = 2$ (since $12$ and $9$ are not both even). Then the passes give $(6, 9)$, $(3, 9)$, $(3, 6)$ and $(3, 3)$, and the answer is $2^2 \cdot 3 = 12$. For $(100, 75)$: not both even, $k = 0$. Then $(50, 75)$, $(25, 75)$, $(25, 50)$ and $(25, 25)$, so the answer is $25$ after $4$ passes.

**Exercise 8.3-6.** The invariant $J$ keeps $u, v \ge 1$. In each of the four cases of a pass the new value of $u + v$ is lower. If $u$ is even, $u$ is replaced by $u / 2 < u$ (as $u \ge 2$). If $v$ is even and $u$ is odd, $v$ is replaced by $v / 2 < v$. If both are odd and $u > v$, $u$ is replaced by $u - v < u$, and $u - v \ge 1$. If both are odd and $v > u$, $v$ is replaced by $v - u < v$ with $v - u \ge 1$. In every case the sum is a smaller natural number, and so the variant falls. The loop stops by the termination theorem.

**Exercise 8.3-7.** The flow chart is: $x \gets 0$, then the arrow $A$ with the assertion "$x = 0$", then the box $x \gets x + 1$, then the arrow $B$ with the assertion "$x = 0$", and the exit with the postcondition "$x = 0$". The entry condition holds, since $x \gets 0$ gives $x = 0$ on arrow $A$. The exit condition holds, since the assertion on $B$ is the postcondition. The step condition fails for the box: from $x = 0$ the box gives $x = 1$, which does not satisfy the assertion on $B$. In the run the assertion on $B$ is false, and the postcondition is false too.

**Exercise 8.3-8.** Let $P(k)$ be the statement that $a'a \le 0$ and $b'b \le 0$ at the head of the loop after $k$ passes. At the start $a' = 1$, $a = 0$, $b' = 0$, $b = 1$, so both products are $0$. Let $P(k)$ hold, and let a pass run with the quotient $q \ge 0$. The new pair is $(\bar a', \bar a) = (a, a' - qa)$, and $\bar a' \bar a = a (a' - qa) = a a' - q a^2$. Here $a a' \le 0$ by $P(k)$, and $q a^2 \ge 0$, so $\bar a' \bar a \le 0$. In the same way $\bar b' \bar b = b b' - q b^2 \le 0$. For $(1147, 851)$ the pairs $(a', a)$ are $(1, 0)$, $(0, 1)$, $(1, -2)$, $(-2, 3)$, and the pairs $(b', b)$ are $(0, 1)$, $(1, -1)$, $(-1, 3)$, $(3, -4)$. The products are $0, 0, -2, -6$ and $0, -1, -3, -12$, all at most $0$.

**Exercise 8.3-9.** Let $S(n)$ be the sum of the decimal digits of $n$, with $S(0) = 0$ and $S(10 q + d) = S(q) + d$ for $0 \le d \le 9$. The flow chart is: the box $s \gets 0$; the box $n \gets N$; the test $n > 0$ with the exit "no" and the body $s \gets s + (n \bmod 10)$, $n \gets \lfloor n / 10 \rfloor$, which returns to the test. The assertions are: on the entry arrow, $N \ge 0$. After $s \gets 0$: $N \ge 0$ and $s = 0$. On the arrow into the test (the cutting arrow): $n \ge 0$ and $s + S(n) = S(N)$. On the "yes" arrow: the same with $n > 0$. On the "no" arrow: $n = 0$ and $s + S(n) = S(N)$, which says $s = S(N)$. The step conditions: after $n \gets N$ and $s = 0$, $s + S(n) = S(N)$. For the body, write $n = 10q + d$. The new $s' = s + d$, $n' = q \ge 0$, and $s' + S(n') = s + d + S(q) = s + S(n) = S(N)$. On the "no" arrow $n = 0$, so $S(n) = 0$ and $s = S(N)$. The exit condition is the postcondition $s = S(N)$. The variant is $n$, which falls since $\lfloor n/10 \rfloor < n$ for $n > 0$.

**Exercise 8.3-10.** In each pass that does not stop, the divisor $n$ is replaced by $r < n$ with $r \ge 1$. So the divisors in the successive divisions $n_0 = n > n_1 > \dots > n_{T-1} \ge 1$ are strictly decreasing positive integers, and the number $T$ of divisions is at most $n$. For $n = 1$ every $m$ gives $T = 1$. For $n = 2$, $m = 1$ gives $1 \bmod 2 = 1$, then $2 \bmod 1 = 0$, so $T = 2$. For $n = 3$, $m = 2$ gives $2 \bmod 3 = 2$, then $3 \bmod 2 = 1$, then $2 \bmod 1 = 0$, so $T = 3$. For $(1147, 851)$ the bound is $851$ and the algorithm uses $4$ divisions.
