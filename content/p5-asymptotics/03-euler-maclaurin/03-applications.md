---
title: Applications of the summation formula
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
## Applications of the summation formula

### Statement

The tail form of Theorem P5.3.30 gives the shape of an expansion but leaves one constant undetermined. For $H_n$ the constant gets a name, for $\ln n!$ a separate argument finds it, and for the sums of $\sqrt k$ and $k \ln k$ it is read off from numbers.

**Definition P5.3.35 (Euler's constant).** $\gamma = \lim_{n \to \infty} (H_n - \ln n)$, where $H_n = \sum_{k=1}^{n} 1/k$. The limit exists (proof below).

**Example P5.3.36.** $H_{10} - \ln 10 = 0.6263832$, $H_{100} - \ln 100 = 0.5822073$ and $H_{1000} - \ln 1000 = 0.5777156$. The values fall toward $\gamma = 0.5772157$, slowly: the error is about $\frac{1}{2n}$.

**Example P5.3.37.** The limit exists because the sequence $H_n - \ln n$ is bounded below (proof below) and falls at each step, since $H_{n+1} - H_n = \frac{1}{n+1}$ is smaller than $\ln(n+1) - \ln n = \ln(1 + 1/n)$. For $n = 1$ the step is $0.5$ against $0.6931$, and for $n = 9$ it is $0.1$ against $0.10536$.

The slow fall suggests correcting $H_n - \ln n$ by $\frac{1}{2n}$ and then by smaller terms, and the tail form says which.

**Theorem P5.3.38 (harmonic numbers).** For $m \ge 1$ and $n \ge 1$,
$$H_n = \ln n + \gamma + \frac{1}{2n} - \sum_{j=1}^{m} \frac{B_{2j}}{2j\,n^{2j}} + E_n,$$
where $E_n$ has the sign of the first omitted term $-\dfrac{B_{2m+2}}{(2m+2)\,n^{2m+2}}$ and $|E_n|$ is not larger than that term. In particular
$$H_n = \ln n + \gamma + \frac{1}{2n} - \frac{1}{12 n^2} + \frac{1}{120 n^4} - \frac{1}{252 n^6} + \cdots.$$

**Example P5.3.39.** For $n = 10$ the error of the sum with $m = 1, 2, 3, 4$ terms of the series in $1/n^{2j}$ is $8.294 \cdot 10^{-7}$, $-3.927 \cdot 10^{-9}$, $4.093 \cdot 10^{-11}$ and $-7.373 \cdot 10^{-13}$. The first omitted terms are $8.3333 \cdot 10^{-7}$, $-3.9683 \cdot 10^{-9}$, $4.1667 \cdot 10^{-11}$ and $-7.576 \cdot 10^{-13}$. Each error has the sign of its omitted term and is a little smaller, so every added term gains about two digits at $n = 10$.

**Example P5.3.40.** For $n = 100$ and $m = 1$: $\ln 100 + \gamma + \frac{1}{200} - \frac{1}{120000} = 5.1873775176$, and $H_{100} = 5.1873775176$. The error is $8.33 \cdot 10^{-11}$, and the next term is $\frac{1}{120 \cdot 100^4} = 8.33 \cdot 10^{-11}$.

For the tail of a convergent series nothing stays unknown: with $N_0 = n$ and $N \to \infty$, the constant of Theorem P5.3.30 is the tail itself, and its definition gives the expansion.

**Theorem P5.3.41 (the tail of $\sum 1/k^2$).** For $m \ge 1$ and $n \ge 1$,
$$\sum_{k=n}^{\infty} \frac{1}{k^2} = \frac1n + \frac{1}{2n^2} + \sum_{j=1}^{m} \frac{B_{2j}}{n^{2j+1}} + E_n,$$
where $E_n$ has the sign of the first omitted term $B_{2m+2}/n^{2m+3}$ and is not larger than it in absolute value. That is, $\sum_{k \ge n} k^{-2} = \frac1n + \frac{1}{2n^2} + \frac{1}{6n^3} - \frac{1}{30 n^5} + \frac{1}{42 n^7} - \cdots$.

**Example P5.3.42.** For $n = 10$ the exact tail is $\zeta(2) - H^{(2)}_9 = 0.1051663357$. The sum with $m = 1, 2, 3, 4$ terms of the $B$-series has the errors $-3.31 \cdot 10^{-7}$, $2.348 \cdot 10^{-9}$, $-3.260 \cdot 10^{-11}$ and $7.334 \cdot 10^{-13}$. The omitted terms are $-3.3333 \cdot 10^{-7}$, $2.381 \cdot 10^{-9}$, $-3.333 \cdot 10^{-11}$ and $7.576 \cdot 10^{-13}$.

**Example P5.3.43.** For $n = 1$ the series is $1 + \frac12 + \frac16 - \frac1{30} + \frac1{42} - \frac1{30} + \frac{5}{66} - \cdots$. Its terms grow in the end, so it diverges, but the partial sums $1.6667$ and $1.6333$ lie on the two sides of $\zeta(2) = 1.6449$.

For $\ln n!$ the formula cannot find the constant, and it comes from outside, from the Wallis integrals.

**Theorem P5.3.44 (Stirling's series).** For $m \ge 1$ and $n \ge 1$,
$$\ln n! = \Bigl(n + \tfrac12\Bigr)\ln n - n + \tfrac12 \ln(2\pi) + \sum_{j=1}^{m} \frac{B_{2j}}{2j(2j-1)\,n^{2j-1}} + E_n,$$
where $E_n$ has the sign of the first omitted term $\dfrac{B_{2m+2}}{(2m+2)(2m+1)\,n^{2m+1}}$ and is not larger than it in absolute value. In particular
$$\ln n! = \Bigl(n + \tfrac12\Bigr)\ln n - n + \tfrac12 \ln(2\pi) + \frac{1}{12n} - \frac{1}{360 n^3} + \frac{1}{1260 n^5} - \cdots,$$
and $n! = \sqrt{2\pi n}\,(n/e)^n\,\bigl(1 + \frac{1}{12n} + \frac{1}{288 n^2} - \frac{139}{51840 n^3} + O(n^{-4})\bigr)$.

Lean: the leading term, $n! \sim \sqrt{2\pi n}\,(n/e)^n$, is `TAOCP.S1_2_11.eq19_stirling` in the project. The series has no Lean statement.

**Example P5.3.45.** For $n = 10$: $\ln 10! = 15.1044126$ and $(10.5)\ln 10 - 10 + \frac12\ln 2\pi = 15.0960820$. The error of the sum with $m = 1, 2, 3$ terms of the series is $-2.7699 \cdot 10^{-6}$, $7.878 \cdot 10^{-9}$ and $-5.870 \cdot 10^{-11}$. The first omitted terms are $-2.7778 \cdot 10^{-6}$, $7.9365 \cdot 10^{-9}$ and $-5.952 \cdot 10^{-11}$. The errors alternate in sign, as the signs of $B_4, B_6, B_8$ require.

**Example P5.3.46.** For $n = 10$ the ratio $n!/(\sqrt{2\pi n}\,(n/e)^n)$ is $1.0083654$. The bracket $1 + \frac{1}{120} + \frac{1}{28800} - \frac{139}{51840000}$ is $1.00833333 + 0.00003472 - 0.00000268 = 1.00836537$, which differs from the ratio only in the eighth decimal.

The method also covers $\sqrt k$ and $k \ln k$, but there the constants are only computed.

**Theorem P5.3.47 (a sum of square roots and a sum with logarithms).**

1. For $n \ge 1$, $\displaystyle\sum_{k=1}^{n} \sqrt k = \frac23 n^{3/2} + \frac12 n^{1/2} + C_1 + \frac{1}{24\sqrt n} - \frac{1}{1920\,n^{5/2}} + \cdots$, with a constant $C_1 = -0.2078862250$ that agrees with $\zeta(-\frac12)$ to the digits shown. The error after any number of the terms in $n^{-1/2}, n^{-5/2}, \dots$ has the sign of the first omitted term and is not larger than it.
2. For $m = 2$ and $n \ge 1$, $\displaystyle\sum_{k=1}^{n} k \ln k = \Bigl(\frac{n^2}{2} + \frac n2 + \frac1{12}\Bigr)\ln n - \frac{n^2}{4} + C_2 + \frac{1}{720 n^2} + E_n$, where $E_n$ has the sign of the first omitted term $-\dfrac{1}{5040 n^4}$ and is not larger than it. The constant is $C_2 = 0.2487544770$.

**Example P5.3.48.** For $n = 100$ the sum $\sum_{k \le 100} \sqrt k$ is $671.4629471031$. The formula with $m = 1$, that is the three terms and $\frac{1}{24 \sqrt n} = 0.0041667$, gives $671.4629471084$. The error is $-5.208 \cdot 10^{-9}$, and the first omitted term is $-\frac{1}{1920 \cdot 10^5} = -5.2083 \cdot 10^{-9}$.

**Example P5.3.49.** For $n = 100$ the sum $\sum_{k \le 100} k \ln k$ is $20756.74195804$. The formula with $C_2$ gives $20756.74195804$, and the error is $-1.984 \cdot 10^{-12}$. The first omitted term is $-\frac{1}{5040 \cdot 10^8} = -1.984 \cdot 10^{-12}$.

None of these series converges. Their terms fall at first and then grow, so the question is where to stop and how small the error can then be.

**Theorem P5.3.50 (divergence and the best truncation).** Let $n \ge 1$ and let $u_j = |B_{2j}|/(2j\,n^{2j})$ be the size of the term $j$ of the series of Theorem P5.3.38.

1. The ratio satisfies $u_{j+1}/u_j \ge \dfrac{2j(2j+1)}{1.65\,(2\pi n)^2}$, so $u_j \to \infty$ and the series of Theorem P5.3.38 diverges for every $n$.
2. Let $j^*$ be an index with $u_{j^*} = \min_j u_j$. The error of the sum that stops before the term $j^*$ has the sign of that term and is not larger than $u_{j^*}$.
3. $u_{j^*}$ is about $2 e^{-2\pi n}/\sqrt{n}$, and $j^*$ is about $\pi n$.

The same statements hold for the series of Theorems P5.3.41 and P5.3.44 with their own terms.

**Example P5.3.51.** For $n = 3$ the terms $u_j$ for $j = 1, \dots, 11$ are $9.26 \cdot 10^{-3}$, $1.03 \cdot 10^{-4}$, $5.44 \cdot 10^{-6}$, $6.35 \cdot 10^{-7}$, $1.28 \cdot 10^{-7}$, $3.97 \cdot 10^{-8}$, $1.74 \cdot 10^{-8}$, $1.03 \cdot 10^{-8}$, $7.88 \cdot 10^{-9}$, $7.59 \cdot 10^{-9}$ and $8.97 \cdot 10^{-9}$. The smallest is $u_{10} = 7.59 \cdot 10^{-9}$, and $\pi n = 9.4$. The error of the sum with $j = 1, \dots, 9$ is $3.67 \cdot 10^{-9}$, which is below $u_{10}$ and above zero as item 2 says. The estimate of item 3 gives $2e^{-6\pi}/\sqrt3 = 7.52 \cdot 10^{-9}$.

**Example P5.3.52.** For $n = 10$ the smallest term is $u_{32} = 3.27 \cdot 10^{-28}$, and $2e^{-20\pi}/\sqrt{10} = 3.26 \cdot 10^{-28}$. The sum with $j = 1, \dots, 31$ has the error $1.62 \cdot 10^{-28}$. So the series gives $H_{10} - \ln 10 - \gamma$ with an absolute error of $1.6 \cdot 10^{-28}$, and no truncation does better.

### Proof

The proofs of Theorems P5.3.38 to P5.3.47 check the hypotheses of Theorem P5.3.30, and the new work in each is the constant.

*Proof of Theorem P5.3.38 and of the existence of $\gamma$.* The sequence $d_n = H_n - \ln n$ has $d_n - d_{n+1} = \ln(1 + 1/n) - \frac{1}{n+1} > 0$, because $\ln(1 + 1/n) > \frac{1}{n+1}$ (the area under $1/x$ on $[n, n+1]$ is larger than the rectangle of height $1/(n+1)$). It is bounded below by $0$ since $H_n > \int_1^{n+1} dx/x > \ln n$. So $\gamma = \lim d_n$ exists.

For the expansion take $f(x) = 1/x$, $N_0 = 1$ in Theorem P5.3.30. The derivatives are $f^{(k)}(x) = (-1)^k k!\,x^{-k-1}$, so $f^{(2m)} = (2m)!\,x^{-2m-1}$ is integrable on $[1, \infty)$, $f^{(2m+1)} \to 0$, and $f^{(2m+2)}, f^{(2m+4)} > 0$. The theorem gives $H_n = \ln n + \frac{1}{2n} - \sum_j \frac{B_{2j}}{2j n^{2j}} + K + E_n$, because $f^{(2j-1)}(n) = -(2j-1)!\,n^{-2j}$. Let $n \to \infty$: $H_n - \ln n \to \gamma$ and the terms with $n$ tend to $0$ (since $E_n$ is at most the first omitted term in size), so $K = \gamma$. The bound on $E_n$ is the one of the theorem: $E_n = \theta_n \frac{B_{2m+2}}{(2m+2)!}f^{(2m+1)}(n) = -\theta_n\frac{B_{2m+2}}{(2m+2)n^{2m+2}}$ with $0 \le \theta_n \le 1$. $\square$

*Proof of Theorem P5.3.41.* Take $f(x) = x^{-2}$ in Theorem P5.3.30 and let $N \to \infty$ in the formula for $\sum_{k=n}^{N}$, as in Example P5.3.31. The constant for $N_0 = n$ is $K = \sum_{k \ge n} k^{-2} - \frac1n$. By the definition of $K$ in the proof of Theorem P5.3.30, $K = \frac{f(n)}{2} - \sum_{j \le m} \frac{B_{2j}}{(2j)!}f^{(2j-1)}(n) + R_{2m}[n, \infty)$, and with $f^{(2j-1)}(n) = -(2j)!\,n^{-2j-1}$ this is $\frac{1}{2n^2} + \sum_j B_{2j}n^{-2j-1} + R_{2m}[n, \infty)$. The same proof shows $R_{2m}[n, \infty) = -\theta\,\frac{B_{2m+2}}{(2m+2)!}f^{(2m+1)}(n) = \theta B_{2m+2}\,n^{-2m-3}$ with $0 \le \theta \le 1$. $\square$

*Proof of Theorem P5.3.44.* Take $f(x) = \ln x$, $N_0 = 1$ in Theorem P5.3.30. Here $f^{(k)}(x) = (-1)^{k-1}(k-1)!\,x^{-k}$, so $f^{(2m)} = -(2m-1)!\,x^{-2m}$ is integrable for $m \ge 1$, $f^{(2m+1)} \to 0$, and $f^{(2m+2)}, f^{(2m+4)}$ are negative. Also $f^{(2j-1)}(n) = (2j-2)!\,n^{-(2j-1)}$, so $\frac{B_{2j}}{(2j)!}f^{(2j-1)}(n) = \frac{B_{2j}}{2j(2j-1)n^{2j-1}}$. The theorem gives $\ln n! = n \ln n - n + 1 + \frac12\ln n + \sum_j \frac{B_{2j}}{2j(2j-1)n^{2j-1}} + K + E_n$, so $\ln n! = (n+\frac12)\ln n - n + \sigma + \sum_j (\dots) + E_n$ with a constant $\sigma = 1 + K$. The bound on $E_n$ is that of the theorem.

It remains to show $\sigma = \frac12 \ln 2\pi$. The idea is to compute $\binom{2n}{n}$ twice for large $n$, once from the Wallis integrals, which involve no unknown constant, and once from the expansion with $\sigma$, and to compare.

First the Wallis integrals. Let $I_k = \int_0^{\pi/2} \sin^k x\,dx$. Integration by parts gives $I_k = \frac{k-1}{k} I_{k-2}$ for $k \ge 2$, with $I_0 = \frac\pi2$ and $I_1 = 1$. Induction gives $I_{2n} = \frac{\pi}{2}\binom{2n}{n}4^{-n}$ and $I_{2n+1} = \dfrac{4^n}{(2n+1)\binom{2n}{n}}$. Since $0 \le \sin x \le 1$, $I_{2n+1} \le I_{2n} \le I_{2n-1}$, and $I_{2n-1}/I_{2n+1} = (2n+1)/(2n) \to 1$. So $I_{2n}/I_{2n+1} \to 1$, that is $\frac{\pi}{2}(2n+1)\binom{2n}{n}^2 4^{-2n} \to 1$, and $\binom{2n}{n} \sim 4^n/\sqrt{\pi n}$.

Second, the expansion $\ln m! = (m + \frac12)\ln m - m + \sigma + o(1)$ gives $\ln\binom{2n}{n} = \ln (2n)! - 2\ln n! = 2n\ln 2 + \frac12 \ln 2 - \frac12 \ln n - \sigma + o(1)$. So $\binom{2n}{n} \sim 4^n \sqrt2\,e^{-\sigma}/\sqrt n$. The two forms agree only if $\sqrt 2\,e^{-\sigma} = 1/\sqrt\pi$, that is $\sigma = \frac12 \ln (2\pi)$.

Finally, the form with $n!$ follows by exponentiating the series: $\exp\bigl(\frac{1}{12n} - \frac{1}{360n^3} + \dots\bigr) = 1 + \frac{1}{12n} + \frac{1}{288n^2} + \bigl(\frac{1}{6 \cdot 1728} - \frac{1}{360}\bigr)n^{-3} + \cdots$, and $\frac{1}{10368} - \frac{1}{360} = -\frac{139}{51840}$. $\square$

*Proof of Theorem P5.3.47.* Item 1: take $f(x) = \sqrt x$, $N_0 = 1$. Then $f^{(k)}(x) = c_k x^{1/2 - k}$ with $c_k$ of the sign $(-1)^{k-1}$, so $f^{(2m)} = O(x^{1/2-2m})$ is integrable for $m \ge 1$, $f^{(2m+1)} \to 0$ and $f^{(2m+2)}, f^{(2m+4)}$ are negative. The integral is $\frac23(n^{3/2} - 1)$. The terms are $\frac{B_2}{2}f'(n) = \frac{1}{12}\cdot\frac{1}{2\sqrt n} = \frac{1}{24\sqrt n}$ and $\frac{B_4}{24}f'''(n) = -\frac{1}{720}\cdot\frac{3}{8}n^{-5/2} = -\frac{1}{1920 n^{5/2}}$.

Item 2: take $f(x) = x\ln x$ and $m = 2$. Then $f'' = 1/x$, $f''' = -x^{-2}$, $f^{(4)} = 2x^{-3}$ (integrable), $f^{(5)} = -6x^{-4} \to 0$, $f^{(6)} = 24x^{-5} > 0$ and $f^{(8)} = 720 x^{-7} > 0$. The integral is $\frac{n^2}{2}\ln n - \frac{n^2}{4} + \frac14$ and $\frac{f(n)}{2} = \frac{n \ln n}{2}$. The end terms are $\frac{B_2}{2}f'(n) = \frac{\ln n + 1}{12}$ and $\frac{B_4}{24}f'''(n) = \frac{1}{720 n^2}$, and the first omitted term is $\frac{B_6}{720}f^{(5)}(n) = \frac{1}{30240}\cdot(-6 n^{-4}) = -\frac{1}{5040 n^4}$. The constant $C_2$ collects the terms that do not depend on $n$. Its value and the value of $C_1$ are read from the formulas at $n = 100$ with the error bounds, and they agree with $\zeta(-\frac12)$ and with $\ln A$ for the Glaisher-Kinkelin constant $A = 1.2824271291$ to every digit shown. $\square$

Theorem P5.3.13 gives $|B_{2j}|$ exactly through $\zeta(2j)$, which lies between $1$ and $1.65$, so the ratio of consecutive terms is about $(2j)^2/(2\pi n)^2$: the terms fall while $2j < 2\pi n$ and grow after.

*Proof of Theorem P5.3.50.* Item 1: by Theorem P5.3.13, $|B_{2j}| = c_j \zeta(2j)$ with $c_j = 2(2j)!/(2\pi)^{2j}$, so $u_{j+1}/u_j = \frac{2j(2j+1)}{(2\pi n)^2}\cdot\frac{\zeta(2j+2)}{\zeta(2j)}$. Here $\zeta(2j+2) \ge 1$ and $\zeta(2j) \le \zeta(2) < 1.65$. This is the ratio of item 1, and it tends to $\infty$ with $j$.

Item 2: the error after the terms $j = 1, \dots, j^* - 1$ is $E_n$ of Theorem P5.3.38 with $m = j^* - 1$, and the first omitted term has size $u_{j^*}$. Theorem P5.3.38 gives the sign and the bound.

Item 3: by item 1 of Theorem P5.3.16, $u_j = (1 + o(1))\,2(2j-1)!/(2\pi n)^{2j}$, and the ratio of item 1 shows that the terms fall while $2j(2j+1) < (2\pi n)^2$, up to the factor $\zeta(2j)/\zeta(2j+2)$, which tends to $1$. So $j^*$ is near $\pi n$. Put $x = 2\pi n$ and $2j = x$. Stirling's formula gives $2\,(x-1)!/x^x = 2\,x!/(x \cdot x^x) \approx 2\sqrt{2\pi x}\,e^{-x}/x = 2\sqrt{2\pi/x}\,e^{-x} = 2e^{-2\pi n}/\sqrt n$. The two numeric examples show this estimate to within $1\%$. $\square$

### Examples

**Example P5.3.53 ($\gamma$ by the formula).** Put $n = 10$, $m = 3$ and solve for $\gamma$: $\gamma \approx H_{10} - \ln 10 - \frac{1}{20} + \frac{1}{1200} - \frac{1}{1200000} + \frac{1}{252000000}$. The values are $0.62638316 - 0.05 + 0.00083333 - 0.00000083 + 0.00000000397 = 0.57721566$, and with more digits the sum is $0.5772156649$. The error is $4.1 \cdot 10^{-11}$, which is the size of the first omitted term $\frac{B_8}{8 \cdot 10^8}$. So the ten terms of $H_{10}$ and four terms of the series give ten digits of $\gamma$.

**Example P5.3.54 (the central binomial coefficient).** Theorem P5.3.44 for $\ln(2n)!$ and $2\ln n!$ gives $\ln\binom{2n}{n} = 2n\ln 2 - \frac12\ln(\pi n) - \frac{1}{8n} + \frac{1}{192n^3} - \cdots$, since $\frac{1}{24n} - \frac{2}{12n} = -\frac{1}{8n}$ and $-\frac{1}{360 \cdot 8 n^3} + \frac{2}{360 n^3} = \frac{1}{192n^3}$. For $n = 10$ the value is $\ln 184756 = 12.1267913$. The first two terms give $12.1392861$, the three terms give $12.1267861$, and the four terms give $12.1267913$. The error after the three terms is $5.193 \cdot 10^{-6}$, against the next term $\frac{1}{192000} = 5.208 \cdot 10^{-6}$.

### Exercises

Exercises 1 to 4 apply the theorems to a new sum and test the result, and 6 and 7 do the same for sums whose constant must first be defined as a limit. Exercises 5 and 8 concern the divergence and the smallest term.

1. [M22] Use Theorem P5.3.38 with $m = 3$ to find $H_{50}$, and give the first omitted term.
2. [M24] Find $\sum_{k \ge n} k^{-3}$ to the term in $n^{-6}$ and test the result at $n = 10$.
3. [M25] Find the expansion of $\sum_{k=1}^{n} k^{-1/2}$ to the term in $n^{-3/2}$ and test it at $n = 100$ with $\zeta(\frac12) = -1.4603545088$.
4. [M26] Find the expansion of $\sum_{k=1}^{n} \ln(2k - 1)$ to the term in $1/n$ by Theorem P5.3.44, and test it at $n = 10$.
5. [M25] Show that the series of Theorem P5.3.44 diverges for every $n$ and find its smallest term for $n = 5$.
6. [M26] Find the expansion of $\sum_{k=1}^{n} (\ln k)/k$ to the term in $n^{-2}$, with a constant $\gamma_1$ defined as a limit, and test it at $n = 100$ with $\gamma_1 = -0.0728158455$.
7. [M25] Find the expansion of $\sum_{k=1}^{n} H_k$ to the term in $1/n$ and test it at $n = 100$.
8. [M27] For $n = 3$ find the smallest term of the series of Theorem P5.3.38, the error of the truncation before it, and compare them with $2e^{-2\pi n}/\sqrt n$.

### Lean

The Lean file proves the leading term of Stirling's formula, that $n!$ is asymptotic to $\sqrt{2\pi n}\,(n/e)^n$, from the Stirling theorem in Mathlib. The expansions with several terms, the constants and the divergence have no Lean statement.

### Notes and history

The constant $\sqrt{2\pi}$ in Stirling's formula is due to Stirling, who found it with the Wallis product, and the series in $1/n$ goes back to de Moivre. The identification of $C_1$ with $\zeta(-\frac12)$ and of $C_2$ with $\ln A$ rests on numerical agreement and is not proved here.
