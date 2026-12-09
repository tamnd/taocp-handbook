---
title: The summation formula and its remainder
follows: "1.2.11.2"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.5, dBr81:3.6, GrKn90:2.2]
requires: [P2, P3, P5.2]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## The summation formula and its remainder

### Statement

The trapezoid value $\int_a^b f + \frac{f(a) + f(b)}{2}$ is the first guess for $\sum_{k=a}^{b} f(k)$. Its error is a series in the derivatives of $f$ at the two ends, with Bernoulli numbers as coefficients, together with an exact remainder. Here $a < b$ are integers and $f$ is real with as many continuous derivatives on $[a, b]$ as the statement needs. The functions $B_m$ and $\bar B_m$ are those of Section 3.1.

**Definition P5.3.21 (end term).** For $j \ge 1$ the *end term* of $f$ on $[a, b]$ is
$$T_j(f; a, b) = \frac{B_{2j}}{(2j)!}\,\bigl(f^{(2j-1)}(b) - f^{(2j-1)}(a)\bigr).$$

**Example P5.3.22.** For $f(x) = x^3$ on $[0, 7]$: $T_1 = \frac{1}{12}\,(f'(7) - f'(0)) = \frac{147}{12} = 12.25$, and $T_2 = -\frac{1}{720}\,(f'''(7) - f'''(0)) = 0$, since $f''' = 6$ is constant. All later end terms are $0$.

**Example P5.3.23.** For $f(x) = 1/x$ on $[1, 10]$ no end term vanishes, but they shrink: $f'(x) = -x^{-2}$, so $T_1 = \frac1{12}(-0.01 + 1) = 0.0825$, and $f'''(x) = -6x^{-4}$, so $T_2 = -\frac{1}{720}(-0.0006 + 6) = -0.0083325$.

The end terms are the boundary terms of repeated integration by parts, and the integral that is left over is the remainder.

**Theorem P5.3.24 (Euler-Maclaurin summation formula).** Let $p \ge 1$ and let $f$ have $p$ continuous derivatives on $[a, b]$. Then
$$\sum_{k=a}^{b} f(k) = \int_a^b f(x)\,dx + \frac{f(a) + f(b)}{2} + \sum_{j=2}^{p} \frac{B_j}{j!}\,\bigl(f^{(j-1)}(b) - f^{(j-1)}(a)\bigr) + R_p,$$
$$R_p = \frac{(-1)^{p+1}}{p!} \int_a^b \bar B_p(x)\,f^{(p)}(x)\,dx.$$
Since $B_j = 0$ for odd $j \ge 3$, the sum over $j$ is the sum of the end terms $T_1 + \dots + T_m$ when $p = 2m$ or $p = 2m + 1$. The sum from $a$ to $b - 1$ has the form $\sum_{k=a}^{b-1} f(k) = \int_a^b f - \frac{f(b) - f(a)}{2} + \sum_{j \le m} T_j + R_{2m}$ with the same $R_{2m}$.

Lean: the case $p = 1$ in the form for $\sum_{k=a}^{b-1}$ is `TAOCP.S1_2_11.eq3_euler` (with $a = 1$ and $B_1(\{x\}) = \{x\} - \frac12$), and its integration by parts on one interval is `TAOCP.S1_2_11.eq2_euler`. The general $p$ has no Lean statement in the project.

**Example P5.3.25.** For $f(x) = x^3$ and $a = 0$, $b = 7$ take $p = 4$. Then $f^{(4)} = 0$, so $R_4 = 0$ and the formula is exact. The terms are $\int_0^7 x^3\,dx = 600.25$, $\frac{0 + 343}{2} = 171.5$, $T_1 = 12.25$ and $T_2 = 0$. The sum is $784$, and $\sum_{k=0}^{7} k^3 = 784$.

**Example P5.3.26.** For $f(x) = 1/x$ on $[1, 10]$ the integral is $\ln 10 = 2.3025851$, the end values give $0.55$, and $T_1 = 0.0825$. With $p = 2$ the sum of these three is $2.9350851$, and $H_{10} = 2.9289683$, so $R_2 = -0.0061168$. With $p = 4$ the sum is $2.9350851 - 0.0083325 = 2.9267526$, so $R_4 = 0.0022157$. The remainder is smaller by the factor $2.8$ and has changed sign.

The change of sign is no accident: $R_2 = T_2 + R_4$, and the next theorem shows that $T_2$ and $R_4$ have opposite signs, so that $R_2$ lies between $0$ and $T_2$, whenever $f^{(4)}$ and $f^{(6)}$ have one constant sign.

**Theorem P5.3.27 (size of the remainder).** Let $m \ge 1$ and let $f$ have $2m + 2$ continuous derivatives on $[a, b]$. Then:

1. $R_{2m} = T_{m+1} + R_{2m+2}$, and $R_{2m} = -\dfrac{1}{(2m+2)!} \displaystyle\int_a^b \bigl(\bar B_{2m+2}(x) - B_{2m+2}\bigr)\,f^{(2m+2)}(x)\,dx$.
2. If $f^{(2m+2)}(x)$ has the constant sign $s \in \{+1, -1\}$ on $[a, b]$, that is $s f^{(2m+2)} \ge 0$, then $(-1)^m s R_{2m} \ge 0$ and $(-1)^m s T_{m+1} \ge 0$.
3. If $f$ has $2m + 4$ continuous derivatives and both $f^{(2m+2)}$ and $f^{(2m+4)}$ have the same constant sign $s$ on $[a, b]$, then $R_{2m} = \theta\,T_{m+1}$ with $0 \le \theta \le 1$. In words, the remainder has the sign of the first omitted end term and is not larger than it.
4. For every $p \ge 2$, $|R_p| \le \dfrac{2\,\zeta(p)}{(2\pi)^p} \displaystyle\int_a^b |f^{(p)}(x)|\,dx$.

**Example P5.3.28.** For $f(x) = \ln x$ on $[1, 10]$, $f^{(4)} = -6x^{-4} < 0$ and $f^{(6)} = -120 x^{-6} < 0$, so $s = -1$ for $m = 1$. Item 3 applies. Here $R_2 = 0.0022691$ (the sum of $\ln k$ minus the right side with $p = 2$) and $T_2 = 0.0027750$, so $\theta = 0.8177$. Both have the sign $(-1)^1 \cdot (-1) = +1$.

**Example P5.3.29.** For $f(x) = x^{-2}$ on $[1, 10]$, $f^{(4)} = 120x^{-6} > 0$ and $f^{(6)} > 0$, so $s = +1$. With $m = 1$: $R_2 = -0.0217323$ and $T_2 = -0.0333330$, so $\theta = 0.6520$, and both have the sign $(-1)^1 = -1$. Item 4 with $p = 2$ gives only $|R_2| \le \frac{2\zeta(2)}{4\pi^2}\int_1^{10} 6x^{-4}\,dx = 0.0833 \cdot 1.998 = 0.1665$, which is true but about eight times the actual size.

The sign hypothesis of item 3 cannot be dropped. For $f(x) = \cos 2\pi x$ on $[0, 7]$ every odd derivative is a multiple of $\sin 2\pi x$, which vanishes at the integers, so every end term is $0$. But $\sum_{k=0}^{7} f(k) = 8$, the integral is $0$ and the end values give $1$, so $R_{2m} = 7$ for every $m$, where item 3 would give $R_{2m} = \theta \cdot 0$. The hypothesis fails because $f^{(2m+2)} = \pm(2\pi)^{2m+2}\cos 2\pi x$ changes sign. Item 4 needs no sign, and with $\int_0^7 |\cos 2\pi x|\,dx = \frac{14}{\pi}$ it gives $|R_2| \le \frac{1}{12} \cdot 4\pi^2 \cdot \frac{14}{\pi} = \frac{14\pi}{3} = 14.66$.

For sums such as $H_N$ the interval has no right end, and the left end contributes a constant.

**Theorem P5.3.30 (the form for an interval that ends at infinity).** Let $m \ge 1$ and let $N_0$ be an integer. Let $f$ have $2m + 4$ continuous derivatives on $[N_0, \infty)$. Assume that

1. $\int_{N_0}^\infty |f^{(2m)}(x)|\,dx < \infty$,
2. $f^{(2m+1)}(x) \to 0$ as $x \to \infty$, and
3. $f^{(2m+2)}$ and $f^{(2m+4)}$ have the same constant sign on $[N_0, \infty)$.

Then there is a constant $K$ such that for every integer $N \ge N_0$
$$\sum_{k=N_0}^{N} f(k) = \int_{N_0}^{N} f(x)\,dx + \frac{f(N)}{2} + \sum_{j=1}^{m} \frac{B_{2j}}{(2j)!}\,f^{(2j-1)}(N) + K + E_N,$$
and $E_N = \theta_N\,\dfrac{B_{2m+2}}{(2m+2)!}\,f^{(2m+1)}(N)$ with $0 \le \theta_N \le 1$. The error $E_N$ has the sign of the first omitted term of the sum over $j$, and it is not larger than that term.

**Example P5.3.31.** For $f(x) = x^{-2}$ and $N_0 = 1$ the assumptions hold for every $m$, and $f^{(2j-1)}(N) = -(2j)!\,N^{-2j-1}$. The formula reads $\sum_{k=1}^{N} k^{-2} = 1 - \frac1N + \frac{1}{2N^2} - \sum_{j \le m} B_{2j} N^{-2j-1} + K + E_N$. Let $N \to \infty$: the left side tends to $\zeta(2)$ and the right side to $1 + K$, so $K = \zeta(2) - 1$. For $m = 1$ and $N = 10$ the error is $E_{10} = 3.3098 \cdot 10^{-7}$, and the first omitted term is $-B_4 N^{-5} = \frac{1}{30 \cdot 10^5} = 3.3333 \cdot 10^{-7}$. So $\theta_{10} = 0.9930$.

**Example P5.3.32.** For $f(x) = \ln x$ and $N_0 = 1$ the assumptions hold for $m \ge 1$. The formula reads $\ln N! = (N + \frac12)\ln N - N + (1 + K) + \sum_{j \le m} \frac{B_{2j}}{2j(2j-1)N^{2j-1}} + E_N$, and Section 3.3 shows that $1 + K = \frac12 \ln 2\pi$. For $m = 1$ and $N = 10$ the error is $E_{10} = -2.7699 \cdot 10^{-6}$ and the first omitted term is $\frac{B_4}{12 N^3} = -\frac{1}{360 \cdot 10^3} = -2.7778 \cdot 10^{-6}$, so $\theta_{10} = 0.9972$.

### Proof

One integration by parts turns $p$ into $p + 1$, and its boundary terms are end terms.

*Proof of Theorem P5.3.24.* Step 1, the case $p = 1$. For an integer $k$ integrate by parts over $[k, k+1]$ with $u = x - k - \frac12$ and $v = f$:
$$\int_k^{k+1} \bigl(x - k - \tfrac12\bigr) f'(x)\,dx = \Bigl[\bigl(x - k - \tfrac12\bigr) f(x)\Bigr]_k^{k+1} - \int_k^{k+1} f(x)\,dx = \frac{f(k) + f(k+1)}{2} - \int_k^{k+1} f(x)\,dx.$$
On $(k, k+1)$ the function $\bar B_1(x)$ is $x - k - \frac12$. Add the equations for $k = a, \dots, b-1$. The sum of $\frac{f(k) + f(k+1)}{2}$ is $\sum_{k=a}^{b} f(k) - \frac{f(a) + f(b)}{2}$. So $\int_a^b \bar B_1 f' = \sum_{k=a}^{b} f(k) - \frac{f(a)+f(b)}{2} - \int_a^b f$, which is the formula with $p = 1$ and $R_1 = \int_a^b \bar B_1 f'$.

Step 2, from $p$ to $p + 1$. Let $f$ have $p + 1$ continuous derivatives, with $p \ge 1$. On each interval $(k, k+1)$, $\bar B_{p+1}' = (p+1)\bar B_p$ by Theorem P5.3.4 of Section 3.1, and $\bar B_{p+1}$ is continuous since $p + 1 \ge 2$. So integration by parts over $[a, b]$ has no boundary terms at the integers inside the interval, and
$$\int_a^b \bar B_p f^{(p)}\,dx = \frac{1}{p+1}\Bigl[\bar B_{p+1} f^{(p)}\Bigr]_a^b - \frac{1}{p+1} \int_a^b \bar B_{p+1} f^{(p+1)}\,dx.$$
Here $\bar B_{p+1}(a) = \bar B_{p+1}(b) = B_{p+1}$. Divide by $p!$ and multiply by $(-1)^{p+1}$:
$$R_p = (-1)^{p+1} \frac{B_{p+1}}{(p+1)!}\bigl(f^{(p)}(b) - f^{(p)}(a)\bigr) + R_{p+1}.$$
If $p + 1$ is even then $(-1)^{p+1} = 1$. If $p + 1 \ge 3$ is odd then $B_{p+1} = 0$. In both cases $(-1)^{p+1} B_{p+1} = B_{p+1}$, so the first term on the right is the term $j = p + 1$ of the sum, and the formula for $p$ becomes the formula for $p + 1$. By induction the formula holds for every $p$. The form for $\sum_{k=a}^{b-1}$ follows by subtracting $f(b)$ from both sides. $\square$

For Theorem P5.3.27, one more integration by parts splits $R_{2m}$ into $T_{m+1}$ and $R_{2m+2}$, and the sign of $\bar B_{2r} - B_{2r}$ makes them opposite.

*Proof of Theorem P5.3.27.* Item 1: the identity of Step 2 for $p = 2m$ has $B_{2m+1} = 0$, so $R_{2m} = R_{2m+1}$. For $p = 2m + 1$ it gives $R_{2m+1} = T_{m+1} + R_{2m+2}$, since $(-1)^{2m+2} = 1$. Together, $R_{2m} = T_{m+1} + R_{2m+2}$. Next $T_{m+1} = \frac{B_{2m+2}}{(2m+2)!}\int_a^b f^{(2m+2)}\,dx$ and $R_{2m+2} = -\frac{1}{(2m+2)!}\int_a^b \bar B_{2m+2} f^{(2m+2)}\,dx$. The sum of these two is the integral formula of item 1.

Item 2: by item 3 of Theorem P5.3.16 with $r = m + 1$, $(-1)^{m+1}(\bar B_{2m+2} - B_{2m+2}) \ge 0$. With $s f^{(2m+2)} \ge 0$ the integral in item 1 has the sign $(-1)^{m+1} s$ or is $0$, so $R_{2m}$ has the sign $-(-1)^{m+1}s = (-1)^m s$ or is $0$. The sign of $B_{2m+2}$ is $(-1)^m$ by Theorem P5.3.13, and $\int f^{(2m+2)}$ has the sign $s$, so $T_{m+1}$ has the sign $(-1)^m s$ or is $0$.

Item 3: apply item 2 with $m + 1$ in place of $m$. It shows that $R_{2m+2}$ has the sign $(-1)^{m+1}s$, that is the sign opposite to $T_{m+1}$ and to $R_{2m}$ (item 2). Write $R_{2m} = T_{m+1} + R_{2m+2}$ from item 1. If $T_{m+1} = 0$ then $f^{(2m+2)} \equiv 0$ and $R_{2m} = 0$, so any $\theta$ works. Otherwise $|R_{2m}| = |T_{m+1}| - |R_{2m+2}| \le |T_{m+1}|$, and $R_{2m}$ has the sign of $T_{m+1}$, so $\theta = R_{2m}/T_{m+1}$ lies in $[0, 1]$.

Item 4: $|R_p| \le \frac{1}{p!}\max|\bar B_p| \int |f^{(p)}|$, and $\max|\bar B_p| \le 2\,p!\,\zeta(p)/(2\pi)^p$ by item 4 of Theorem P5.3.16. $\square$

Split $R_{2m}$ at $N$: the part from $N_0$ to $\infty$ goes into $K$, and the part from $N$ to $\infty$ is $E_N$, bounded by Theorem P5.3.27 on intervals $[N, M]$ with $M \to \infty$.

*Proof of Theorem P5.3.30.* Write $R_{2m}[u, v]$ and $T_j[u, v]$ for the quantities of the interval $[u, v]$. By Theorem P5.3.24 on $[N_0, N]$,
$$\sum_{k=N_0}^{N} f(k) = \int_{N_0}^N f + \frac{f(N_0) + f(N)}{2} + \sum_{j=1}^m T_j[N_0, N] + R_{2m}[N_0, N].$$
The end terms are $T_j[N_0, N] = \frac{B_{2j}}{(2j)!}\bigl(f^{(2j-1)}(N) - f^{(2j-1)}(N_0)\bigr)$. By assumption 1 the integral $\int_{N_0}^\infty \bar B_{2m} f^{(2m)}$ converges, and so $R_{2m}[N_0, N] = R_{2m}[N_0, \infty) - R_{2m}[N, \infty)$, where $R_{2m}[u, \infty) = -\frac{1}{(2m)!}\int_u^\infty \bar B_{2m} f^{(2m)}$. Put
$$K = \frac{f(N_0)}{2} - \sum_{j=1}^{m} \frac{B_{2j}}{(2j)!} f^{(2j-1)}(N_0) + R_{2m}[N_0, \infty), \qquad E_N = -R_{2m}[N, \infty).$$
This is the formula of the theorem.

For the bound on $E_N$, fix $N$ and let $M > N$ be an integer. Theorem P5.3.27 item 3 on $[N, M]$ gives $R_{2m}[N, M] = \theta_M T_{m+1}[N, M]$ with $0 \le \theta_M \le 1$. As $M \to \infty$, $R_{2m}[N, M] \to R_{2m}[N, \infty)$ by assumption 1, and $T_{m+1}[N, M] \to -\frac{B_{2m+2}}{(2m+2)!} f^{(2m+1)}(N)$ by assumption 2. If this limit is not $0$, then $\theta_M$ converges to a number $\theta_N \in [0, 1]$ with $R_{2m}[N, \infty) = -\theta_N \frac{B_{2m+2}}{(2m+2)!}f^{(2m+1)}(N)$. If the limit is $0$, then $f^{(2m+1)}(N) = 0$, and then $f^{(2m+2)} \equiv 0$ on $[N, \infty)$ since it has a constant sign and its integral over $[N, \infty)$ is $-f^{(2m+1)}(N) = 0$. So $R_{2m}[N, \infty) = 0$ and any $\theta_N$ works. In both cases $E_N = -R_{2m}[N, \infty) = \theta_N \frac{B_{2m+2}}{(2m+2)!} f^{(2m+1)}(N)$. $\square$

### Examples

**Example P5.3.33 (a sum of fifth powers).** Take $f(x) = x^5$ on $[0, 6]$ and $p = 6$, so $R_6 = 0$ since $f^{(6)} = 0$. The integral is $6^6/6 = 7776$ and the end values give $\frac{6^5}{2} = 3888$. Next $T_1 = \frac{1}{12}\,f'(6) = \frac{5 \cdot 6^4}{12} = 540$ and $T_2 = -\frac{1}{720}\,f'''(6) = -\frac{60 \cdot 36}{720} = -3$. Further, $T_3 = 0$ since $f^{(5)} = 120$ is constant. The sum is $7776 + 3888 + 540 - 3 = 12201$, which equals $1 + 32 + 243 + 1024 + 3125 + 7776$.

**Example P5.3.34 ($\zeta(2)$ from twenty terms).** The tail form for $x^{-2}$ gives $\zeta(2) = \sum_{k=1}^{N} k^{-2} + \frac1N - \frac{1}{2N^2} + \frac{1}{6N^3} - \frac{1}{30N^5} + \cdots$. For $N = 20$ the sum of twenty terms is $1.5961632$, and the three correction terms give $1.6449341$. The error is $-1.0398 \cdot 10^{-8}$, and the first omitted term is $-\frac{1}{30 \cdot 20^5} = -1.0417 \cdot 10^{-8}$. The true value is $\zeta(2) = \pi^2/6 = 1.6449341$.

### Exercises

Exercises 1 and 2 are exact for polynomials. Exercises 4 and 5 test the bounds of Theorem P5.3.27, and 3 and 6 apply the formula to an exponential and to the trapezoid rule. Exercises 7 and 8 ask whether the series that the formula produces converges to the sum.

1. [M20] Use Theorem P5.3.24 with $p = 5$ to find $\sum_{k=0}^{10} k^4$, and check the value $25333$.
2. [M22] Derive the form of Theorem P5.3.24 for $\sum_{k=a}^{b-1}$, and use it with $p = 3$ for $f(x) = x^2$, $a = 0$, $b = 5$.
3. [M24] Apply Theorem P5.3.24 to $f(x) = e^{-tx}$ on $[0, N]$ and let $N \to \infty$. Show that $\sum_{k \ge 0} e^{-tk} = \frac1t + \frac12 + \sum_{j \ge 1} B_{2j} t^{2j-1}/(2j)!$ for $0 < t < 2\pi$, and find the partial sums for $t = 1$ up to $j = 4$.
4. [M23] Find the bound of Theorem P5.3.27 item 4 for $f(x) = \ln x$ on $[1, 10]$ with $p = 2$, and compare it with the actual $R_2 = 0.0022691$.
5. [M25] Show that $f(x) = 1/(x+1)$ satisfies the assumptions of Theorem P5.3.27 item 3 for every $m \ge 1$ on every interval $[a, b]$ with $a \ge 0$. Find $R_2$ and $T_2$ for $a = 0$, $b = 9$ and check that $0 \le R_2/T_2 \le 1$.
6. [M26] Apply Theorem P5.3.24 to $g(k) = f(kh)$ with $h = 1/n$ to find the error of the trapezoid rule $T_h = h\bigl(\frac{f(0)}{2} + f(h) + \dots + f(1 - h) + \frac{f(1)}{2}\bigr)$ as a series in $h$. Test it with $f = e^x$ and $n = 4$.
7. [M25] Let $\vartheta(a) = \sum_{k=-\infty}^{\infty} e^{-a k^2}$. Show that every end term of the series for $f(x) = e^{-ax^2}$ on $(-\infty, \infty)$ is $0$, and compare $\vartheta(\frac12)$ with $\int_{-\infty}^\infty e^{-x^2/2}\,dx = \sqrt{2\pi}$. Explain why the series does not contradict the numbers.
8. [M28] Let $f(x) = 2^x$. Show that $R_p \to 0$ as $p \to \infty$ for every interval $[0, n]$, so that Theorem P5.3.24 gives an infinite series for $\sum_{k=0}^{n} 2^k$. Find the sum of this series.

### Lean

The Lean file proves the first step of the formula, for a function with one continuous derivative. It covers the integration by parts over one unit interval and the identity $\sum_{1 \le k < n} f(k) = \int_1^n f - \frac{f(n) - f(1)}{2} + \int_1^n (\{x\} - \frac12) f'(x)\,dx$. The higher orders, the sign theorem and the tail form have no Lean statement.

### Notes and history

Euler and Maclaurin both found the formula in the first half of the eighteenth century. The remainder in terms of the periodic Bernoulli functions makes the error of a truncation computable, and item 3 of Theorem P5.3.27 is the usual way to use the formula for sums such as $H_n$.
