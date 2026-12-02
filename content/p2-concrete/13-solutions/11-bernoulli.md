---
title: Solutions to Chapter 11
sources: [GKP94, Knu97]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 11: Bernoulli numbers and sums of powers

### Section 11.1: Sums of powers

**Exercise 11.1-1.** Add the powers. $S_3(5) = 0 + 1 + 8 + 27 + 64 = 100$, and the table gives $\frac{25 \cdot 16}{4} = 100$. $S_4(6) = 0 + 1 + 16 + 81 + 256 + 625 = 979$, and the table gives $\frac{6 \cdot 5 \cdot 11 \cdot (3 \cdot 36 - 3 \cdot 6 - 1)}{30} = \frac{6 \cdot 5 \cdot 11 \cdot 89}{30} = 979$.

**Exercise 11.1-2.** Use the recurrence for $m = 4$, $5S_4(n) = n^5 - S_0(n) - 5S_1(n) - 10S_2(n) - 10S_3(n)$. With $S_0 = n$, $S_1 = \frac{n(n-1)}{2}$, $S_2 = \frac{n(n-1)(2n-1)}{6}$ and $S_3 = \frac{n^2(n-1)^2}{4}$ the terms expand as $n$, $\frac52n^2 - \frac52n$, $\frac53n(2n^2 - 3n + 1) = \frac{10}{3}n^3 - 5n^2 + \frac53n$ and $\frac52(n^4 - 2n^3 + n^2) = \frac52n^4 - 5n^3 + \frac52n^2$. Their sum is $\frac52n^4 + (\frac{10}{3} - 5)n^3 + (\frac52 - 5 + \frac52)n^2 + (1 - \frac52 + \frac53)n = \frac52n^4 - \frac53n^3 + \frac16n$. So $5S_4 = n^5 - \frac52n^4 + \frac53n^3 - \frac16n$, and $S_4(n) = \frac{n^5}{5} - \frac{n^4}{2} + \frac{n^3}{3} - \frac{n}{30}$.

**Exercise 11.1-3.** By the table, $S_1(n)^2 = \frac{n^2(n-1)^2}{4} = S_3(n)$. Without the table, compare differences. Both sides are $0$ for $n = 0$. Then $S_1(n+1)^2 - S_1(n)^2 = \bigl(S_1(n+1) - S_1(n)\bigr)\bigl(S_1(n+1) + S_1(n)\bigr) = n\bigl(\frac{n(n+1)}{2} + \frac{n(n-1)}{2}\bigr) = n \cdot n^2 = n^3 = S_3(n+1) - S_3(n)$. By induction the two sequences are equal.

**Exercise 11.1-4.** Compute directly. $S_2(-1) = \frac{(-1)(-2)(-3)}{6} = -1$, $S_2(-2) = \frac{(-2)(-3)(-5)}{6} = -5$ and $S_2(-3) = \frac{(-3)(-4)(-7)}{6} = -14$. Also $S_2(2) = 1$, $S_2(3) = 5$ and $S_2(4) = 14$. The symmetry $S_2(1 - x) = -S_2(x)$ with $x = 2, 3, 4$ gives $-1$, $-5$ and $-14$, which agrees.

**Exercise 11.1-5.** Use falling powers. With ${4 \brace j} = 1, 7, 6, 1$ for $j = 1, \dots, 4$: $S_4(n) = \frac{n^{\underline2}}{2} + \frac{7n^{\underline3}}{3} + \frac{6n^{\underline4}}{4} + \frac{n^{\underline5}}{5}$. To expand, use $n^{\underline2} = n^2 - n$, $n^{\underline3} = n^3 - 3n^2 + 2n$, $n^{\underline4} = n^4 - 6n^3 + 11n^2 - 6n$ and $n^{\underline5} = n^5 - 10n^4 + 35n^3 - 50n^2 + 24n$. The coefficient of $n^5$ is $\frac15$, of $n^4$ it is $\frac32 - 2 = -\frac12$, of $n^3$ it is $\frac73 - 9 + 7 = \frac13$, of $n^2$ it is $\frac12 - 7 + \frac{33}{2} - 10 = 0$, and of $n$ it is $-\frac12 + \frac{14}{3} - 9 + \frac{24}{5} = -\frac1{30}$. So $S_4(n) = \frac{n^5}{5} - \frac{n^4}{2} + \frac{n^3}{3} - \frac{n}{30}$. For $n = 4$: $4^{\underline2} = 12$, $4^{\underline3} = 24$, $4^{\underline4} = 24$ and $4^{\underline5} = 0$, so the sum is $6 + 56 + 36 + 0 = 98 = 0 + 1 + 16 + 81$.

**Exercise 11.1-6.** Substitute $u = n^2 - n$. The corollary on the factors of the power sums gives $S_7(x) = g(x(x-1))$ for a polynomial $g$, and Faulhaber's formula of Section 11.2 gives $S_7(n) = \frac{n^8}{8} - \frac{n^7}{2} + \frac{7n^6}{12} - \frac{7n^4}{24} + \frac{n^2}{12}$. With $u = n^2 - n$, $u^2 = n^4 - 2n^3 + n^2$, $u^3 = n^6 - 3n^5 + 3n^4 - n^3$ and $u^4 = n^8 - 4n^7 + 6n^6 - 4n^5 + n^4$. Then $g(u) = \frac{u^2}{12} - \frac{u^3}{6} + \frac{u^4}{8}$ gives the coefficients $\frac18$ of $n^8$, $-\frac12$ of $n^7$, $-\frac16 + \frac68 = \frac7{12}$ of $n^6$, $\frac36 - \frac48 = 0$ of $n^5$, $\frac1{12} - \frac36 + \frac18 = -\frac7{24}$ of $n^4$, $-\frac2{12} + \frac16 = 0$ of $n^3$, and $\frac1{12}$ of $n^2$. So $g(u) = \frac{u^2(3u^2 - 4u + 2)}{24}$.

**Exercise 11.1-7.** Expand the cube. Write $(2k-1)^3 = 8k^3 - 12k^2 + 6k - 1$ and sum over $1 \le k \le n$, using $\sum_{k=1}^nk^m = S_m(n+1)$ for $m \ge 1$. The sum is $8\cdot\frac{n^2(n+1)^2}{4} - 12\cdot\frac{n(n+1)(2n+1)}{6} + 6\cdot\frac{n(n+1)}{2} - n = 2n^2(n+1)^2 - 2n(n+1)(2n+1) + 3n(n+1) - n$. Expanded: $(2n^4 + 4n^3 + 2n^2) - (4n^3 + 6n^2 + 2n) + (3n^2 + 3n) - n = 2n^4 - n^2 = n^2(2n^2 - 1)$. For $n = 2$: $1 + 27 = 28 = 4 \cdot 7$.

**Exercise 11.1-8.** The product is a falling power. $k(k+1)(k+2) = (k+2)^{\underline3}$. With $j = k + 2$ the sum is $\sum_{j=3}^{n+2}j^{\underline3} = \sum_{0 \le j < n+3}j^{\underline3}$, since $j^{\underline3} = 0$ for $j = 0, 1, 2$. By Chapter 3 this is $\frac{(n+3)^{\underline4}}{4} = \frac{(n+3)(n+2)(n+1)n}{4}$. For $n = 3$: $6 + 24 + 60 = 90 = \frac{6 \cdot 5 \cdot 4 \cdot 3}{4}$.

**Exercise 11.1-9.** Use the first two terms. By the theorem on the first two terms, $S_m(n) = \frac{n^{m+1}}{m+1} - \frac{n^m}{2} + O(n^{m-1})$. Divide by $n^{m+1}$: the limit is $\frac1{m+1}$. Subtract $\frac{n^{m+1}}{m+1}$ and divide by $n^m$: the limit is $-\frac12$. For $m = 0$ the second limit is $0$, since $S_0(n) = n$ has no term $-\frac12n^0$. So the second limit is for $m \ge 1$.

**Exercise 11.1-10.** Two such polynomials differ by a periodic polynomial. Let $P$ and $P'$ be polynomials with $P(0) = P'(0) = 0$ and $P(x+1) - P(x) = x^m = P'(x+1) - P'(x)$. Then $D = P - P'$ has $D(x+1) = D(x)$ and $D(0) = 0$, so $D(n) = 0$ for all integers $n \ge 0$. A polynomial with infinitely many zeros is zero. For $Q(x) = \frac{x^2(x-1)^2}{4}$: $Q(0) = 0$ and $Q(x+1) - Q(x) = \frac{x^2\bigl((x+1)^2 - (x-1)^2\bigr)}{4} = \frac{x^2 \cdot 4x}{4} = x^3$. So $Q$ is the polynomial $S_3$.

### Section 11.2: Bernoulli numbers

**Exercise 11.2-1.** Use the defining recurrence. For $m = 7$: $\sum_{j<7}\binom8jB_j = 1 + 8(-\frac12) + 28 \cdot\frac16 + 0 + 70(-\frac1{30}) + 0 + 28 \cdot\frac1{42} = 1 - 4 + \frac{14}{3} - \frac73 + \frac23 = 0$. So $B_7 = 0$. For $m = 8$: $\sum_{j<8}\binom9jB_j = 1 + 9(-\frac12) + 36 \cdot\frac16 + 0 + 126(-\frac1{30}) + 0 + 84 \cdot\frac1{42} + 0 = 1 - \frac92 + 6 - \frac{21}{5} + 2 = \frac3{10}$. So $B_8 = -\frac19 \cdot\frac3{10} = -\frac1{30}$.

**Exercise 11.2-2.** Use Faulhaber's formula with $m = 5$. Here $B_0, \dots, B_5 = 1, \frac12, \frac16, 0, -\frac1{30}, 0$ (the number $B_1^+$), and $\sum_{k=1}^nk^5 = \frac16\bigl(n^6 + 6 \cdot\frac12n^5 + 15 \cdot\frac16n^4 + 0 + 15(-\frac1{30})n^2 + 0\bigr) = \frac{n^6}{6} + \frac{n^5}{2} + \frac{5n^4}{12} - \frac{n^2}{12}$. For $n = 10$ the terms are $166666.667 + 50000 + 4166.667 - 8.333 = 220825$. Addition gives $1 + 32 + 243 + 1024 + 3125 + 7776 + 16807 + 32768 + 59049 + 100000 = 220825$.

**Exercise 11.2-3.** In Faulhaber's formula the coefficient of $n^{m-1}$ comes from $j = 2$: $\frac1{m+1}\binom{m+1}{2}B_2 = \frac1{m+1}\cdot\frac{(m+1)m}{2}\cdot\frac16 = \frac m{12}$. For $m = 4$ this is $\frac13$, and for $m = 6$ it is $\frac12$, as in the table of Section 11.1.

**Exercise 11.2-4.** Find the coefficient of $n$ in $S_m(n)$ in two ways. By Faulhaber's formula it comes from $j = m$ and is $\frac1{m+1}\binom{m+1}{m}B_m = B_m$, also for $m = 0$. By the theorem on power sums by falling powers, $S_m(n) = \sum_j{m \brace j}\frac{n^{\underline{j+1}}}{j+1}$. The product $n^{\underline{j+1}} = n(n-1)\cdots(n-j)$ has the coefficient $(-1)^jj!$ of $n$. So $B_m = \sum_{j=0}^{m}{m \brace j}\frac{(-1)^jj!}{j+1}$. For $m = 4$: $j = 1, 2, 3, 4$ give $-\frac12$, $7 \cdot\frac{2}{3} = \frac{14}3$, $6 \cdot\frac{-6}{4} = -9$ and $\frac{24}5$. The sum is $\frac{-15 + 140 - 270 + 144}{30} = -\frac1{30}$.

**Exercise 11.2-5.** The vanishing of $B_m$ kills the linear term. Let $m \ge 3$ be odd. By the corollary on the factors, $S_m(n) = g(u)$ with $u = n(n-1)$, and $g(0) = S_m(0) = 0$. Write $g(u) = g_1u + g_2u^2 + \cdots$. In $u = n^2 - n$ the coefficient of $n$ is $-1$, and in $u^2, u^3, \dots$ it is $0$. So the coefficient of $n$ in $S_m(n)$ is $-g_1$. By Exercise 11.2-4 it is $B_m = 0$. So $g_1 = 0$ and $u^2$ divides $g(u)$. Then $n^2(n-1)^2$ divides $S_m(n)$.

**Exercise 11.2-6.** Rescale the series in the proof of the theorem on the odd Bernoulli numbers. There $\frac{z}{e^z - 1} + \frac z2 = \frac z2\cdot\frac{e^z + 1}{e^z - 1} = \frac z2\coth\frac z2$, and the left side is $\sum_nB_{2n}\frac{z^{2n}}{(2n)!}$. Replace $z$ by $2z$: $z\coth z = \sum_nB_{2n}\frac{(2z)^{2n}}{(2n)!} = \sum_n\frac{2^{2n}B_{2n}}{(2n)!}z^{2n}$. The terms up to $z^4$ are $1 + \frac{4 \cdot\frac16}{2}z^2 + \frac{16 \cdot(-\frac1{30})}{24}z^4 = 1 + \frac{z^2}{3} - \frac{z^4}{45}$. Check with $\coth z = \frac1z + \frac z3 - \frac{z^3}{45} + \cdots$.

**Exercise 11.2-7.** The sum is $S_{10}(21)$, so evaluate the polynomial $S_{10}(n)$ at $n = 21$. Its terms are
$$\frac{21^{11}}{11} = \frac{350277500542221}{11},\qquad -\frac{21^{10}}{2} = -\frac{16679880978201}{2},\qquad \frac{5 \cdot 21^9}{6} = \frac{1323800077635}{2},$$
$$-21^7 = -1801088541,\qquad 21^5 = 4084101,\qquad -\frac{21^3}{2} = -\frac{9261}{2},\qquad \frac{5 \cdot 21}{66} = \frac{35}{22}.$$
Their sum is $24163571680850$. Adding $1, 1024, 59049, \dots, 10240000000000$ gives the same number.

**Exercise 11.2-8.** Use Faulhaber's formula. For $m = 3$: $\sum_{k=1}^nk^3 = \frac14\bigl(n^4 + 4 \cdot\frac12n^3 + 6 \cdot\frac16n^2 + 0\bigr) = \frac{n^4 + 2n^3 + n^2}{4} = \frac{n^2(n+1)^2}{4}$. For $m = 4$: $\frac15\bigl(n^5 + 5 \cdot\frac12n^4 + 10 \cdot\frac16n^3 + 0 + 5(-\frac1{30})n\bigr) = \frac{n^5}{5} + \frac{n^4}{2} + \frac{n^3}{3} - \frac n{30}$. For $n = 3$: $\frac{9 \cdot 16}{4} = 36 = 1 + 8 + 27$, and $\frac{243}{5} + \frac{81}{2} + 9 - \frac1{10} = 48.6 + 40.5 + 9 - 0.1 = 98 = 1 + 16 + 81$.

**Exercise 11.2-9.** Compare with Faulhaber's sum, which has the terms $j = 0, \dots, m$. Now $B_{m+1}(x) = \sum_{j=0}^{m+1}\binom{m+1}{j}B_jx^{m+1-j}$ has the extra term $B_{m+1}$ for $j = m + 1$. So $B_{m+1}(n) - B_{m+1} = \sum_{j=0}^{m}\binom{m+1}{j}B_jn^{m+1-j} = (m+1)S_m(n)$. For the second claim, let $m \ge 1$. By the first claim with $m - 1$, $S_{m-1}(x) = \frac{B_m(x) - B_m}{m}$ as polynomials, and $S_{m-1}(x+1) - S_{m-1}(x) = x^{m-1}$. So $\frac{B_m(x+1) - B_m(x)}{m} = x^{m-1}$.

### Section 11.3: Zeta values and Euler's summation formula

**Exercise 11.3-1.** Compare the coefficients of $x^2$ in two expansions of $\frac{\sin\pi x}{\pi x}$. The series of $\sin\pi x$ gives $1 - \frac{\pi^2x^2}{6} + \cdots$. In the product $\prod_k(1 - \frac{x^2}{k^2})$ the coefficient of $x^2$ is $-\sum_kk^{-2} = -\zeta(2)$, by the rule of the exercise. So $\zeta(2) = \frac{\pi^2}{6}$.

**Exercise 11.3-2.** Remove the even terms. They are $\sum_{j \ge 1}\frac1{(2j)^{2m}} = 2^{-2m}\zeta(2m)$. So $\sum_{k \ge 1}\frac1{(2k-1)^{2m}} = \zeta(2m) - 2^{-2m}\zeta(2m) = (1 - 2^{-2m})\zeta(2m)$. For $m = 2$: $\frac{15}{16}\cdot\frac{\pi^4}{90} = \frac{\pi^4}{96} = 1.01468$.

**Exercise 11.3-3.** The alternating sum is the sum over all $k$ minus twice the sum over even $k$. So $\sum_{k \ge 1}\frac{(-1)^{k+1}}{k^{s}} = \zeta(s) - 2 \cdot 2^{-s}\zeta(s) = (1 - 2^{1-s})\zeta(s)$. For $s = 2$: $\frac12\zeta(2) = \frac{\pi^2}{12} = 0.822467$. For $s = 4$: $\frac78\cdot\frac{\pi^4}{90} = \frac{7\pi^4}{720} = 0.947033$.

**Exercise 11.3-4.** Evaluate both bounds. For $k = 6$: $\frac{2 \cdot 12!}{(2\pi)^{12}} = 0.253051$ and $\frac{4 \cdot 12!}{(2\pi)^{12}} = 0.506103$, and $|B_{12}| = \frac{691}{2730} = 0.253114$ lies between them, near the lower bound. For $k = 15$: the bounds are $601580873.34$ and $1203161746.68$, and $|B_{30}| = \frac{8615841276005}{14322} = 601580873.90$.

**Exercise 11.3-5.** Divide consecutive values of the theorem on the even arguments. $\frac{|B_{2k+2}|}{|B_{2k}|} = \frac{(2k+2)!}{(2k)!}\cdot\frac{1}{(2\pi)^2}\cdot\frac{\zeta(2k+2)}{\zeta(2k)} = \frac{(2k+2)(2k+1)}{4\pi^2}\cdot\frac{\zeta(2k+2)}{\zeta(2k)}$. Both zeta values tend to $1$, so the ratio of the left side to $\frac{(2k+1)(2k+2)}{4\pi^2}$ tends to $1$.

**Exercise 11.3-6.** Sum over $k$ first. $\sum_{k \ge 1}\bigl(\zeta(2k) - 1\bigr) = \sum_{k \ge 1}\sum_{j \ge 2}j^{-2k}$. All terms are positive, so the order can be changed. For each $j \ge 2$ the geometric series gives $\sum_{k \ge 1}j^{-2k} = \frac{1}{j^2 - 1}$. Then $\sum_{j \ge 2}\frac1{j^2-1} = \frac12\sum_{j \ge 2}\Bigl(\frac1{j-1} - \frac1{j+1}\Bigr) = \frac12\Bigl(1 + \frac12\Bigr) = \frac34$. The terms $\frac1{j+1}$ cancel the terms $\frac1{j'-1}$ with $j' = j + 2$, and $\frac11$ and $\frac12$ are left.

**Exercise 11.3-7.** Take $f(x) = x^4$ on $[0, 3]$. The left side is $0 + 1 + 16 = 17$. On the right, $\int_0^3x^4\,dx = \frac{243}{5} = 48.6$, then $-\frac12(81 - 0) = -40.5$, $\frac{B_2}{2!}(f'(3) - f'(0)) = \frac1{12}\cdot108 = 9$, $\frac{B_4}{4!}(f'''(3) - f'''(0)) = -\frac1{720}\cdot72 = -0.1$ and $\frac{B_6}{6!}\bigl(f^{(5)}(3) - f^{(5)}(0)\bigr) = 0$, since $f^{(5)} = 0$. The sum is $48.6 - 40.5 + 9 - 0.1 = 17$. The terms with odd $j \ge 3$ are $0$.

**Exercise 11.3-8.** Use Euler's series. With $n = 20$: $\ln 20 = 2.995732274$, $\gamma = 0.5772156649$, $\frac1{2n} = 0.025$, $-\frac1{12n^2} = -0.000208333$ and $\frac1{120n^4} = 0.0000000521$. The sum is $3.59773965721$. Since $H_{20} = 3.59773965714$, the error is $6.18 \cdot 10^{-11}$, which is nearly the size of the next term $\frac1{252n^6} = 6.20 \cdot 10^{-11}$ of the series.

**Exercise 11.3-9.** Write the products in powers of $\pi$. $\zeta(2)^2 = \frac{\pi^4}{36} = \frac{90}{36}\cdot\frac{\pi^4}{90} = \frac52\zeta(4)$. Next, $\zeta(2)\zeta(4) = \frac{\pi^2}{6}\cdot\frac{\pi^4}{90} = \frac{\pi^6}{540}$ and $\zeta(6) = \frac{\pi^6}{945}$, so $\zeta(2)\zeta(4) = \frac{945}{540}\zeta(6) = \frac74\zeta(6)$. Numerically $1.644934 \cdot 1.082323 = 1.780350$ and $\frac74 \cdot 1.017343 = 1.780350$.
