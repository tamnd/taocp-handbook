---
title: Solutions to Chapter 9
sources: [GKP94]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 9: Harmonic numbers

### Section 9.1: Definition and growth

**Exercise 9.1-1.** Start from $H_8 = \frac{761}{280}$. Then $H_9 = \frac{761}{280} + \frac19 = \frac{6849 + 280}{2520} = \frac{7129}{2520}$ and $H_{10} = \frac{7129}{2520} + \frac{1}{10} = \frac{7129 + 252}{2520} = \frac{7381}{2520}$. Both fractions are in lowest terms. In decimals, $H_{10} = 2.92897$.

**Exercise 9.1-2.** The function $\frac1x$ falls, so for $k \ge n+1$, $\int_k^{k+1}\frac{dx}{x} \le \frac1k$, and $\frac1{k} \le \int_{k-1}^k\frac{dx}{x}$. Add the first inequality over $k = n+1, \dots, 2n$: $\int_{n+1}^{2n+1}\frac{dx}{x} \le H_{2n} - H_n$, and the integral is $\ln\frac{2n+1}{n+1}$. Add the second inequality over the same $k$: $H_{2n} - H_n \le \int_n^{2n}\frac{dx}{x} = \ln 2$. For $n = 1$: $\ln 1.5 = 0.405 \le \frac12 \le 0.693$.

**Exercise 9.1-3.** The upper bound $H_n \le 1 + \ln n$ is at most $4$ when $\ln n \le 3$, that is, $n \le e^3 = 20.09$. So $a = 20$. The lower bound $H_n \ge \ln(n+1)$ exceeds $4$ when $n + 1 > e^4 = 54.6$, that is, $n \ge 54$. For $n = 54$, $\ln 55 = 4.007 > 4$. So $b = 54$. Direct addition gives $H_{30} = 3.99499$ and $H_{31} = 4.02725$, so the least $n$ is $31$. The bounds are far from tight, since $\ln n + \gamma$ is the better estimate: $\ln 31 + 0.5772 = 4.0112$.

**Exercise 9.1-4.** Let $0 \le m < n$ and $S = H_n - H_m = \sum_{k=m+1}^n\frac1k$. Among consecutive integers there is exactly one with the largest power of $2$ in it. Indeed, if two numbers $k < k'$ in the range had the same largest power $2^v$, then $k = 2^vq$ and $k' = 2^vq'$ with odd $q, q'$, and some even $e$ lies between $q$ and $q'$, so $2^ve$ is in the range and has a larger power of $2$ than $2^v$, which contradicts the choice of $v$. Let $k_0$ be the number with the largest power $2^v$. If $n - m \ge 2$, the range holds an even number, so $v \ge 1$. Multiply $S$ by $M = \operatorname{lcm}(m+1, \dots, n)/2$. Every term $M/k$ with $k \ne k_0$ is an integer, and $M/k_0$ is half an odd number. So $MS$ is not an integer, and $S$ is not an integer. If $n - m = 1$, then $S = \frac1n$, an integer only for $n = 1$. So $H_n - H_m$ is an integer only for $m = 0$ and $n = 1$. This gives the claim of the section for $m = 0$ and $n \ge 2$. Example: $H_{12} - H_8 = \frac19 + \frac1{10} + \frac1{11} + \frac1{12} = \frac{763}{1980}$, and $1980 = 4 \cdot 495$, with $12$ the term with the largest power of $2$. For $n = 12$ and $m = 0$ the denominator of $H_{12} = \frac{86021}{27720}$ is $8 \cdot 3465$, as the theorem on the denominators says for $a = 3$.

**Exercise 9.1-5.** Let $d_k = \gamma_k - \gamma_{k+1} = \int_k^{k+1}\frac{dx}{x} - \frac1{k+1}$. The function $\frac1x$ is strictly convex on $x > 0$. So the chord from $k$ to $k+1$ lies above the graph, and $\int_k^{k+1}\frac{dx}{x} < \frac12\bigl(\frac1k + \frac1{k+1}\bigr)$. This gives $d_k < \frac12\bigl(\frac1k - \frac1{k+1}\bigr)$. The tangent at the midpoint $k + \frac12$ lies below the graph, and its integral over $[k, k+1]$ is its value $\frac{2}{2k+1}$ at the midpoint. So $d_k > \frac{2}{2k+1} - \frac1{k+1} = \frac{1}{(2k+1)(k+1)} > \frac{1}{2(k+1)(k+2)} = \frac12\bigl(\frac1{k+1} - \frac1{k+2}\bigr)$. Since $\gamma_n - \gamma = \sum_{k \ge n}d_k$, the sums of the two bounds over $k \ge n$ telescope to $\frac1{2(n+1)} < \gamma_n - \gamma < \frac1{2n}$. Each inequality is strict, because the term with $k = n$ is strict and the other terms do not reverse it. For $n = 20$, $\gamma_{20} = H_{20} - \ln 20 = 3.5977397 - 2.9957323 = 0.6020074$. So $\gamma > 0.6020074 - \frac1{40} = 0.5770074$ and $\gamma < 0.6020074 - \frac1{42} = 0.5781979$. The value $\gamma = 0.5772157$ lies in this interval.

**Exercise 9.1-6.** The numbers $\frac1{2k}$ for $k = 1, \dots, n$ are the even terms of $H_{2n}$, and their sum is $\frac12H_n$. The odd terms are the rest. So $\sum_{k=1}^n\frac{1}{2k-1} = H_{2n} - \frac12H_n$. For $n = 2$: $1 + \frac13 = \frac43$, and $H_4 - \frac12H_2 = \frac{25}{12} - \frac34 = \frac{16}{12} = \frac43$.

**Exercise 9.1-7.** In block $j$ every term is at most $\frac{1}{2^{j-1}+1}$, which is less than $\frac{1}{2^{j-1}}$, and the block has $2^{j-1}$ terms. So each block is less than $1$, and for $m \ge 1$, $H_{2^m} < 1 + m$. The lower bound $H_{2^m} \ge 1 + \frac m2$ exceeds $10$ only when $\frac m2 > 9$ in the strict sense, that is for $m \ge 19$. For $m = 18$ it says only $H_{2^{18}} \ge 10$. So the bound proves $H_n > 10$ at $n = 2^{19} = 524288$. The true least $n$ with $H_n > 10$ is $12367$, so the bound is weak, but it is a proof by hand.

**Exercise 9.1-8.** In $\sum_{k=1}^{2n}\frac{(-1)^{k+1}}{k}$ the terms with odd $k$ add to $\sum_{k=1}^n\frac{1}{2k-1} = H_{2n} - \frac12H_n$, and the terms with even $k$ add to $-\frac12H_n$. So the sum is $H_{2n} - H_n$. In terms of $\gamma_n$, $H_{2n} - H_n = \gamma_{2n} - \gamma_n + \ln 2n - \ln n = \gamma_{2n} - \gamma_n + \ln 2$. Both $\gamma_{2n}$ and $\gamma_n$ tend to $\gamma$, so the limit is $\ln 2$. For $n = 5$ the sum is $H_{10} - H_5 = 0.6456$, and $\ln 2 = 0.6931$.

**Exercise 9.1-9.** Count the pairs $(k, j)$ with $1 \le j \le n$ and $k \mid j$ in two ways. For fixed $j$ there are $d(j)$ pairs. For fixed $k$ the multiples of $k$ up to $n$ are $k, 2k, \dots, \lfloor n/k\rfloor k$, so there are $\lfloor n/k\rfloor$ pairs. So $\sum_{j=1}^{n}d(j) = \sum_{k=1}^{n}\lfloor n/k\rfloor$. Each term satisfies $\frac nk - 1 < \lfloor\frac nk\rfloor \le \frac nk$. The sum over $k = 1, \dots, n$ gives $nH_n - n < \sum_{j=1}^nd(j) \le nH_n$. For $n = 10$ the divisor counts are $1, 2, 2, 3, 2, 4, 2, 4, 3, 4$, with the sum $27$. Also $\sum_k\lfloor 10/k\rfloor = 10 + 5 + 3 + 2 + 2 + 1 + 1 + 1 + 1 + 1 = 27$. With $10H_{10} = 29.290$ the bounds read $19.290 < 27 \le 29.290$.

**Exercise 9.1-10.** $H_{10} = 2.928968$ and $\ln 10 = 2.302585$, so $\gamma_{10} = 0.626383$. $H_{20} = 3.597740$ and $\ln 20 = 2.995732$, so $\gamma_{20} = 0.602007$. The value $\gamma = 0.577216$ satisfies $0.602007 - 0.05 = 0.552007 < 0.577216 < 0.602007$.

### Section 9.2: Harmonic sums

**Exercise 9.2-1.** The first theorem with $n = 6$ gives $7H_6 - 6 = 7 \cdot \frac{49}{20} - 6 = \frac{343 - 120}{20} = \frac{223}{20}$. Direct addition with the denominator $60$: $\frac{60 + 90 + 110 + 125 + 137 + 147}{60} = \frac{669}{60} = \frac{223}{20}$.

**Exercise 9.2-2.** The theorem on binomial weights with $m = 1$ and $n + 1$ in place of $n$ gives $\sum_{0 \le k \le n}kH_k = \binom{n+1}{2}\bigl(H_{n+1} - \frac12\bigr)$. Put $H_{n+1} = H_n + \frac1{n+1}$: the right side is $\frac{n(n+1)}{2}H_n + \frac n2 - \frac{n(n+1)}{4} = \frac{n(n+1)}{2}H_n - \frac{n(n-1)}{4}$. For $n = 3$: $1 + 3 + \frac{11}{2} = 9.5$, and $6 \cdot \frac{11}{6} - \frac64 = 11 - 1.5 = 9.5$.

**Exercise 9.2-3.** Write $k^2 = 2\binom k2 + \binom k1$. By the theorem on binomial weights with $m = 2$ and $m = 1$,
$$\sum_{0 \le k < n}k^2H_k = 2\binom n3\Bigl(H_n - \frac13\Bigr) + \binom n2\Bigl(H_n - \frac12\Bigr).$$
For $n = 4$: $2 \cdot 4 \cdot \bigl(\frac{25}{12} - \frac13\bigr) + 6\bigl(\frac{25}{12} - \frac12\bigr) = 8 \cdot \frac{21}{12} + 6 \cdot \frac{19}{12} = 14 + \frac{19}{2} = \frac{47}{2}$. The direct sum is $1 \cdot 1 + 4 \cdot \frac32 + 9 \cdot \frac{11}{6} = 1 + 6 + \frac{33}{2} = \frac{47}{2}$.

**Exercise 9.2-4.** At $x = 1$ and $n = 4$ the theorem gives $2^4\bigl(H_4 - \sum_{k=1}^4\frac{1}{k2^k}\bigr) = 16\bigl(\frac{25}{12} - \frac{131}{192}\bigr) = 16 \cdot \frac{269}{192} = \frac{269}{12}$. The direct sum is $4 \cdot 1 + 6 \cdot \frac32 + 4 \cdot \frac{11}{6} + \frac{25}{12} = 4 + 9 + \frac{22}{3} + \frac{25}{12} = \frac{269}{12}$.

**Exercise 9.2-5.** Let $T_n$ be the left side. Pascal's rule splits $\binom nk = \binom{n-1}{k} + \binom{n-1}{k-1}$. The first part gives $T_{n-1}$. For the second part, absorption gives $\frac1k\binom{n-1}{k-1} = \frac1n\binom nk$, so the second part is $\frac1n\sum_{k=1}^n(-1)^{k+1}\binom nk\frac1k = \frac{H_n}{n}$ by the alternating theorem for $H_n$. So $T_n = T_{n-1} + \frac{H_n}{n}$ with $T_1 = 1 = \frac{H_1}{1}$. By induction $T_n = \sum_{k=1}^n\frac{H_k}{k}$. For $n = 4$: $4 - \frac{6}{4} + \frac{4}{9} - \frac1{16} = \frac{576 - 216 + 64 - 9}{144} = \frac{415}{144}$, and $\sum_{k=1}^4\frac{H_k}{k} = \frac{415}{144}$.

**Exercise 9.2-6.** Put $x = -2$, so $1 + x = -1$ and $\frac{1}{k(1+x)^k} = \frac{(-1)^k}{k}$. The theorem gives $\sum_k\binom nk(-2)^kH_k = (-1)^n\bigl(H_n - \sum_{k=1}^n\frac{(-1)^k}{k}\bigr)$. For $n = 3$: $\sum_{k=1}^3\frac{(-1)^k}{k} = -1 + \frac12 - \frac13 = -\frac56$, so the value is $-\bigl(\frac{11}{6} + \frac56\bigr) = -\frac83$. The direct sum is $3 \cdot (-2) \cdot 1 + 3 \cdot 4 \cdot \frac32 + (-8)\cdot\frac{11}{6} = -6 + 18 - \frac{44}{3} = -\frac83$.

**Exercise 9.2-7.** The number $H_n - H_{k-1}$ is $\sum_{j=k}^n\frac1j$. The sum over $k = 1, \dots, n$ is a double sum over pairs $1 \le k \le j \le n$ of $\frac1j$. For fixed $j$ there are $j$ values of $k$, so the double sum is $\sum_{j=1}^nj \cdot \frac1j = n$. For $n = 3$: $\frac{11}{6} + \frac56 + \frac13 = 3$.

**Exercise 9.2-8.** Take $u(k) = H_k$ and $v(k) = -\frac1{k+1}$. Then $\Delta v(k) = \frac1{k+1} - \frac1{k+2} = \frac{1}{(k+1)(k+2)}$, $\Delta u(k) = \frac1{k+1}$ and $v(k+1) = -\frac1{k+2}$. Summation by parts gives
$$\sum_{0 \le k < n}\frac{H_k}{(k+1)(k+2)} = -\frac{H_n}{n+1} + \sum_{0 \le k < n}\frac{1}{(k+1)(k+2)} = -\frac{H_n}{n+1} + \Bigl(1 - \frac{1}{n+1}\Bigr) = \frac{n - H_n}{n+1}.$$
For $n = 3$: $\frac{1}{6} + \frac{3/2}{12} = \frac{7}{24}$, and $\frac{3 - 11/6}{4} = \frac{7}{24}$.

**Exercise 9.2-9.** Binomial inversion in the form of Theorem P2.7.22 says that $g(n) = \sum_k\binom nkf(k)$ for all $n \ge 0$ if and only if $f(n) = \sum_k\binom nk(-1)^{n-k}g(k)$. Take $g(n) = H_n$ and $f(k) = \frac{(-1)^{k+1}}{k}$ for $k \ge 1$ and $f(0) = 0$. The alternating theorem for $H_n$ says that $g(n) = \sum_k\binom nkf(k)$. So $f(n) = \sum_k\binom nk(-1)^{n-k}H_k$ for all $n \ge 0$. For $n \ge 1$, $\frac{(-1)^{n+1}}{n} = (-1)^n\sum_k\binom nk(-1)^kH_k$, and multiplication by $(-1)^n$ gives $\sum_k(-1)^k\binom nkH_k = -\frac1n$.

### Section 9.3: Harmonic numbers of higher order

**Exercise 9.3-1.** $H_4^{(3)} = 1 + \frac18 + \frac1{27} + \frac1{64}$. The common denominator is $1728$: $\frac{1728 + 216 + 64 + 27}{1728} = \frac{2035}{1728}$.

**Exercise 9.3-2.** For $r = 3$ the error bound is $0 < \zeta(3) - H_{10}^{(3)} \le \frac{1}{2 \cdot 10^2} = 0.005$. The sum is $H_{10}^{(3)} = 1.19753$, so $1.19753 < \zeta(3) \le 1.20253$, which is inside $1.19 < \zeta(3) < 1.21$.

**Exercise 9.3-3.** For $m \ge 2$, $\sum_{k \ge 2}(-1)^km^{-k} = \frac{m^{-2}}{1 + 1/m} = \frac{1}{m(m+1)}$, a geometric series with ratio $-\frac1m$. The double sum $\sum_{k \ge 2}\sum_{m \ge 2}m^{-k}$ converges absolutely, by the theorem on the telescoping sum, so the order of the sums can change. Hence $\sum_{k \ge 2}(-1)^k(\zeta(k) - 1) = \sum_{m \ge 2}\frac{1}{m(m+1)} = \sum_{m \ge 2}\bigl(\frac1m - \frac1{m+1}\bigr) = \frac12$.

**Exercise 9.3-4.** Write $\frac{H_k}{k+1} = \frac{H_{k+1}}{k+1} - \frac{1}{(k+1)^2}$. Then
$$\sum_{k=1}^n\frac{H_k}{k+1} = \sum_{j=2}^{n+1}\frac{H_j}{j} - \sum_{j=2}^{n+1}\frac1{j^2} = \Bigl(S_{n+1} - 1\Bigr) - \Bigl(H_{n+1}^{(2)} - 1\Bigr),$$
where $S_N = \sum_{j=1}^N\frac{H_j}{j} = \frac12(H_N^2 + H_N^{(2)})$. So the sum is $\frac12(H_{n+1}^2 + H_{n+1}^{(2)}) - H_{n+1}^{(2)} = \frac12(H_{n+1}^2 - H_{n+1}^{(2)})$. For $n = 2$: $\frac{H_1}{2} + \frac{H_2}{3} = \frac12 + \frac12 = 1$, and $\frac12\bigl(\frac{121}{36} - \frac{49}{36}\bigr) = 1$.

**Exercise 9.3-5.** The sum is $\sum_{1 \le a \le k \le n-1}\frac{1}{a(n-k)}$ after $H_k = \sum_{a \le k}\frac1a$. Put $b = n - k$, so $b \ge 1$ and $a + b \le n$. The pairs $(a, b)$ with $a, b \ge 1$ and $a + b \le n$ are exactly these. So the sum is $\sum_{m=2}^n\sum_{a+b=m}\frac{1}{ab}$. Since $\frac1{ab} = \frac1m\bigl(\frac1a + \frac1b\bigr)$ for $a + b = m$, the inner sum is $\frac{2H_{m-1}}{m}$. Then the sum is $2\sum_{m=2}^n\frac{H_{m-1}}{m} = 2\sum_{m=1}^n\frac{H_m}{m} - 2H_n^{(2)} = H_n^2 + H_n^{(2)} - 2H_n^{(2)} = H_n^2 - H_n^{(2)}$. For $n = 3$: $\frac{H_1}{2} + \frac{H_2}{1} = \frac12 + \frac32 = 2$, and $\frac{121}{36} - \frac{49}{36} = 2$.

**Exercise 9.3-6.** Use summation by parts on $1 \le k \le n$ with $u(k) = H_k$ and $v(k) = -\frac1k$, so $\Delta v(k) = \frac1{k(k+1)}$. The formula gives $\sum_{k=1}^n\frac{H_k}{k(k+1)} = \bigl[-\frac{H_k}{k}\bigr]_1^{n+1} - \sum_{k=1}^n\bigl(-\frac{1}{k+1}\bigr)\frac{1}{k+1} = 1 - \frac{H_{n+1}}{n+1} + \sum_{k=1}^n\frac{1}{(k+1)^2}$. The last sum is $H_{n+1}^{(2)} - 1$. So the sum is $H_{n+1}^{(2)} - \frac{H_{n+1}}{n+1}$. As $n \to \infty$, $H_{n+1}^{(2)} \to \zeta(2)$ and $\frac{H_{n+1}}{n+1} \to 0$, since $H_n \le 1 + \ln n$. So $\sum_{k \ge 1}\frac{H_k}{k(k+1)} = \zeta(2) = \frac{\pi^2}{6}$. For $n = 3$: $\frac12 + \frac{3/2}{6} + \frac{11/6}{12} = \frac12 + \frac14 + \frac{11}{72} = \frac{65}{72}$, and $H_4^{(2)} - \frac{H_4}{4} = \frac{205}{144} - \frac{25}{48} = \frac{130}{144} = \frac{65}{72}$.

**Exercise 9.3-7.** Since $\frac1{k(k+1)} < \frac1{k^2} < \frac1{k(k-1)}$ for $k \ge 2$, add over $k > n$. The left sum telescopes to $\sum_{k > n}\bigl(\frac1k - \frac1{k+1}\bigr) = \frac1{n+1}$, and the right sum telescopes to $\sum_{k > n}\bigl(\frac1{k-1} - \frac1k\bigr) = \frac1n$. So $\frac{1}{n+1} < \zeta(2) - H_n^{(2)} < \frac1n$. For $n = 10$: $0.0909 < 0.0952 < 0.1$.

**Exercise 9.3-8.** The sum over the odd numbers is $\zeta(2)$ minus the sum over the even numbers. The even terms are $\sum_{k \ge 1}\frac{1}{(2k)^2} = \frac14\zeta(2)$. So the odd sum is $\frac34\zeta(2) = \frac{\pi^2}{8}$. The alternating sum is the odd terms minus the even terms: $\frac34\zeta(2) - \frac14\zeta(2) = \frac12\zeta(2) = \frac{\pi^2}{12} \approx 0.8225$. Check: $1 - \frac14 + \frac19 - \frac1{16} + \frac1{25} = 0.8386$, and the next terms oscillate around $0.8225$.

**Exercise 9.3-9.** Summation by parts with $u(k) = H_k^{(2)}$ and $v(k) = k$ on $0 \le k < n+1$: $\Delta u(k) = \frac{1}{(k+1)^2}$, $v(k+1) = k + 1$. So $\sum_{0 \le k < n+1}H_k^{(2)} = (n+1)H_{n+1}^{(2)} - \sum_{0 \le k \le n}\frac{1}{k+1} = (n+1)H_{n+1}^{(2)} - H_{n+1}$. Put $H_{n+1}^{(2)} = H_n^{(2)} + \frac1{(n+1)^2}$: the right side is $(n+1)H_n^{(2)} + \frac{1}{n+1} - H_n - \frac{1}{n+1} = (n+1)H_n^{(2)} - H_n$. For $n = 3$: $1 + \frac54 + \frac{49}{36} = \frac{36 + 45 + 49}{36} = \frac{130}{36}$, and $4 \cdot \frac{49}{36} - \frac{11}{6} = \frac{196 - 66}{36} = \frac{130}{36}$.
