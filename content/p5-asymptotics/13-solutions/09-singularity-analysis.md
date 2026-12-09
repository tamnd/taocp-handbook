---
title: Solutions to Chapter 9
sources: [Knu97, Knu98, FlSe09, GrKn90]
level: guide
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Solutions to Chapter 9: Singularity analysis and transfer theorems

### Section 9.1: Darboux's method

**Exercise 9.1-1.** Idea: the exact value is a binomial coefficient in disguise, and the two approximations are the first and the first two terms of the expansion of Theorem P5.9.7.

With $\alpha = \frac32$ the coefficient is $\binom{n+1/2}{n} = (2n+1)4^{-n}\binom{2n}{n}$, which is $8.03851$ at $n = 50$. The leading term is $n^{1/2}/\Gamma(\frac32) = 2\sqrt{n/\pi} = 7.97885$. The correction factor is $1 + \alpha(\alpha-1)/(2n) = 1 + \frac{3}{4}\cdot\frac1{50} = 1.015$, which gives $8.03869$. The error is $-0.0597$ without the correction and $-1.7\cdot10^{-4}$ with it, a gain of a factor $340$.

**Exercise 9.1-2.** Idea: each singularity on $|z| = 1$ is a point where one of the two factors fails to be analytic, and the other factor supplies the constant $g_{j0}$.

The factor $(1+z)^{-3/2}$ is singular at $z = -1$ and $(1-z)^{1/3}$ at $z = 1$, and $f$ is analytic elsewhere on the circle. At $z = 1$ write $f = (1-z)^{1/3}G_1(z)$ with $G_1 = (1+z)^{-3/2}$, so $\alpha_1 = -\frac13$ and $g_{10} = 2^{-3/2}$. At $z = -1$ write $1 + z = 1 - z/(-1)$ and $f = (1+z)^{-3/2}G_2(z)$ with $G_2 = (1-z)^{1/3}$, so $\alpha_2 = \frac32$ and $g_{20} = 2^{1/3}$. By Theorem P5.9.13 the contribution of $z = -1$ is $(-1)^n2^{1/3}n^{1/2}/\Gamma(\frac32)$ and that of $z = 1$ is of the order $n^{-4/3}$, so
$$[z^n]f = (-1)^n\,2^{4/3}\sqrt{n/\pi}\,\bigl(1 + O(1/n)\bigr).$$
At $n = 50$ the exact coefficient is $10.1107$ and the formula gives $10.0527$, at $n = 51$ they are $-10.2111$ and $-10.1527$, at $n = 100$ they are $14.2579$ and $14.2167$. The relative errors are $0.6\%$, $0.6\%$ and $0.3\%$, of the size $1/n$.

**Exercise 9.1-3.** Idea: take logarithms of the ratio of gamma values, expand each with Stirling's series in Bernoulli polynomials, and exponentiate.

The coefficient is $\binom{n+\alpha-1}{n} = \Gamma(n+\alpha)/(\Gamma(\alpha)\Gamma(n+1))$. Stirling's series from Chapter 4 reads
$$\ln\Gamma(n+a) = (n + a - \tfrac12)\ln n - n + \tfrac12\ln2\pi + \sum_{k\ge2}\frac{(-1)^kB_k(a)}{k(k-1)n^{k-1}}.$$
Subtract the series for $a = 1$ from that for $a = \alpha$, using $B_2(x) = x^2 - x + \frac16$ and $B_3(x) = x^3 - \frac32x^2 + \frac12x$, so $B_2(1) = \frac16$ and $B_3(1) = 0$:
$$\ln\frac{\Gamma(n+\alpha)}{\Gamma(n+1)} = (\alpha-1)\ln n + \frac{\alpha(\alpha-1)}{2n} - \frac{\alpha(\alpha-1)(2\alpha-1)}{12n^2} + O(n^{-3}).$$
Put $A = \alpha(\alpha-1)/2$ and $B = -\alpha(\alpha-1)(2\alpha-1)/12$. Exponentiating gives $n^{\alpha-1}\bigl(1 + A/n + (A^2/2 + B)/n^2 + O(n^{-3})\bigr)$, and
$$\frac{A^2}2 + B = \frac{\alpha(\alpha-1)}{24}\bigl(3\alpha(\alpha-1) - 2(2\alpha-1)\bigr) = \frac{\alpha(\alpha-1)(3\alpha^2 - 7\alpha + 2)}{24} = \frac{\alpha(\alpha-1)(\alpha-2)(3\alpha-1)}{24}.$$
For $\alpha = 3$ the coefficient is $\binom{n+2}{2} = \frac{n^2}2(1 + 3/n + 2/n^2)$ and the formula gives $3$ and $\frac{3\cdot2\cdot1\cdot8}{24} = 2$, so the expansion is exact. For $\alpha = \frac12$ it gives $-\frac18$ and $\frac{1}{128}$ as the two coefficients.

**Exercise 9.1-4.** Idea: expand the entire factor $e^{-z}$ around $z = 1$ in powers of $1-z$ and keep the terms that meet the pole.

Since $e^{-z} = e^{-1}e^{1-z} = e^{-1}\bigl(1 + (1-z) + (1-z)^2/2 + \cdots\bigr)$,
$$f(z) = e^{-1}\Bigl((1-z)^{-2} + (1-z)^{-1}\Bigr) + H(z),\qquad H(z) = e^{-1}\frac{e^{1-z} - 1 - (1-z)}{(1-z)^2},$$
and $H$ is entire. The coefficients of the first part are $e^{-1}\bigl((n+1) + 1\bigr)$, and the coefficients of the entire function $H$ decay faster than any exponential. So $[z^n]f = (n+2)/e + o(1)$. The exact coefficient is $\sum_{k\le n}(-1)^k(n+1-k)/k!$, which is $4.414553295855$ at $n = 10$ against $12/e = 4.414553294057$, and $8.09334770577173$ at $n = 20$ against $22/e$ with a difference below $2\cdot10^{-15}$.

**Exercise 9.1-5.** Idea: the factor $(1+z)^{-1}$ is a simple pole at $-1$, and the factor $(1-z)^{-1/2}$ is a branch point at $1$.

At $z = 1$: $\alpha = \frac12$ and $g_0 = (1+1)^{-1} = \frac12$, giving $\frac12n^{-1/2}/\Gamma(\frac12) = 1/(2\sqrt{\pi n})$. At $z = -1$: $\alpha = 1$ and $g_0 = (1-(-1))^{-1/2} = 2^{-1/2}$, giving $(-1)^n2^{-1/2}$. The rest is $O(n^{-3/2})$, so
$$a_n = \frac{(-1)^n}{\sqrt2} + \frac1{2\sqrt{\pi n}} + O(n^{-3/2}).$$
Thus $a_n \to \pm 1/\sqrt2$ along the even and odd integers, with the correction $\frac12(\pi n)^{-1/2}$. At $n = 50$ the exact value is $0.746703$ and the formula gives $0.747001$, at $n = 51$ they are $-0.667894$ and $-0.667606$, and at $n = 100$ they are $0.735211$ and $0.735316$.

**Exercise 9.1-6.** Idea: write the Taylor series of $e^z$ at $z = 1$ and apply Theorem P5.9.13 with $\alpha_k = \frac12 - k$.

Here $e^z = e\sum_k(-1)^k(1-z)^k/k!$, so $g_k = e(-1)^k/k!$ and the term of index $k$ is $g_k\binom{n-k-1/2}{n}$. At $n = 100$ the three terms are $0.153171047$, $0.000769704$ and $0.000005861$. The exact coefficient is $0.153946662$. The first two terms leave an error of $5.91\cdot10^{-6}$ and all three leave an error of $5.05\cdot10^{-8}$, smaller by a factor $117$, as expected when a term of relative size $n^{-2}$ is added.

**Exercise 9.1-7.** Idea: the coefficients of $F$ are explicit, so the lemma can be compared with the truth.

Since $[z^n]L = 1/n$, one gets $F_n = \frac1n - \frac1{n-1} = -\frac1{n(n-1)}$ for $n \ge 2$ and $F_1 = 1$. The function $F = (1-z)L$ is continuous on the closed disc, with the value $0$ at $z = 1$, and the lemma with $r = 0$ gives $F_n = o(1)$. The truth $F_n = -1/(n(n-1))$ is of order $n^{-2}$, so the lemma is not sharp for this function. The lemma with $r = 1$ does not apply because $F'(z) = 1 - L(z)$ is unbounded at $1$. The loss of two powers of $n$ is the price of using continuity on the circle only, and the transfer theorem recovers it (Section 9.2, Exercise 4).

**Exercise 9.1-8.** Idea: subtract the principal part at $z = 1$ and use the coefficients of the powers.

Near $z = 1$ write $f(z) = \sum_{j=1}^pc_j(1-z)^{-j} + h(z)$ with $h$ analytic at $1$ and, since $f$ is otherwise analytic on $|z| \le 1$, analytic on a disc of radius $R > 1$. Then $h_n = O(R'^{-n})$ for any $1 < R' < R$ by Cauchy's estimate. The coefficient of $(1-z)^{-j}$ is $\binom{n+j-1}{j-1}$, a polynomial of degree $j - 1$ in $n$ with leading term $n^{j-1}/(j-1)!$. Therefore
$$a_n = \sum_{j=1}^pc_j\binom{n+j-1}{j-1} + O(R'^{-n}) = \frac{c_p}{(p-1)!}n^{p-1}\bigl(1 + O(1/n)\bigr),$$
with $c_p = \lim_{z\to1}(1-z)^pf(z) = c$. No lemma about smooth boundary values is needed, since $h$ is analytic across the circle, and the remainder is exponentially small: $a_n$ is a polynomial in $n$ of degree $p - 1$ plus an exponentially small term.

**Exercise 9.1-9.** Idea: expand $G$ to order $m$ at $z = 1$; the remainder is $(1-z)^{m-\alpha}$ times an entire function, which is smooth enough for the lemma.

Taylor's formula at $1$ gives $G(z) = \sum_{k<m}g_k(1-z)^k + (1-z)^mG_m(z)$ with $G_m$ entire. Hence $f = \sum_{k<m}g_k(1-z)^{k-\alpha} + (1-z)^{m-\alpha}G_m(z)$. If $m - \alpha > r$ then the remainder has a continuous $r$th derivative on the closed disc: it is analytic in the open disc, and $(1-z)^{m-\alpha}$ has continuous derivatives up to order $r$ at $z = 1$ because the exponent exceeds $r$. By the lemma its coefficients are $o(n^{-r})$, and the coefficients of the sum are those of Theorem P5.9.13.

For $f = e^{-z}/(1-z)$ take $\alpha = 1$, $G = e^{-z}$, $g_k = e^{-1}/k!$. The term $(1-z)^{k-1}$ is a polynomial for $k \ge 1$ and contributes nothing once $n \ge k$. With $m > r + 1$ and $n \ge m$ only $g_0\binom{n}{n} = e^{-1}$ survives, so $d_n/n! = e^{-1} + o(n^{-r})$ for every $r$. In fact $d_n/n! = \sum_{k\le n}(-1)^k/k!$ differs from $e^{-1}$ by less than $1/(n+1)!$.

**Exercise 9.1-10.** Idea: a lacunary series puts a full-size coefficient at $n = 2^k$ and still has $r$ continuous derivatives.

Put $F(z) = \sum_{k\ge0}2^{-k(r+1)}z^{2^k}$. The $r$th derivative is $\sum_k2^{-k(r+1)}2^k(2^k-1)\cdots(2^k-r+1)z^{2^k-r}$, whose terms are at most $2^{-k}$ in modulus on the closed disc, so the series of derivatives up to order $r$ converge uniformly and $F^{(r)}$ is continuous on $|z| \le 1$. But $F_n = n^{-r-1}$ for $n = 2^k$, so $F_n$ is not $o(n^{-r-1})$ along this subsequence.

### Section 9.2: Delta-domains and transfer theorems

**Exercise 9.2-1.** Idea: check the pole and branch positions against $\Delta(\varphi, \eta)$, which contains the open unit disc and every point of the circle except $1$.

$\sqrt{1-z}$ and $L(z)$ are analytic off the ray $[1, \infty)$, which $\Delta$ misses, so they are Delta-analytic. $1/(2-z)$ has its pole at $2$, outside the disc $|z| < 1 + \eta$ for $\eta < 1$, so it is Delta-analytic. $1/(1+z)$ has a pole at $-1 \in \Delta$, so analyticity fails. The function $\exp\bigl(1/(1-z)\bigr)$ is analytic in $\Delta$ and so is Delta-analytic in the sense of the definition, but it satisfies no bound $O(|1-z|^{-\alpha}|L|^\beta)$: on the real segment $z = 1 - \varepsilon$, which has $\arg(z-1) = \pi$ and lies in the domain, it equals $e^{1/\varepsilon}$. So the theorem does not apply to it, and indeed its coefficients grow like $e^{2\sqrt n}$ times a power of $n$, outside the range of the transfer.

**Exercise 9.2-2.** Idea: expand in the geometric series of $\sqrt{1-z}$ and apply part 3, or the expansion corollary.

The first singular term of $f = 1 - (1-z)^{1/2} + (1-z) - \cdots$ is $-(1-z)^{1/2}$, so $\alpha = -\frac12$ and $c = -1$, and part 3 gives $f_n \sim -n^{-3/2}/\Gamma(-\frac12) = n^{-3/2}/(2\sqrt\pi)$ because $\Gamma(-\frac12) = -2\sqrt\pi$. The denominator is $1 + \sqrt{1-z}$, and on $\Delta$ the number $1-z$ is not in $(-\infty, 0]$, so the principal root has positive real part and $|1 + \sqrt{1-z}| > 1$. The ratio of $f_n$ to $n^{-3/2}/(2\sqrt\pi)$ is $0.8978$ at $n = 10$ and $0.99888$ at $n = 100$, of the form $1 + O(1/n)$.

**Exercise 9.2-3.** Idea: $L^2(1-z)^{-\alpha}$ is the second derivative in $\alpha$ of $(1-z)^{-\alpha}$, and Exercise 5 computes it.

By Exercise 5 with $\alpha = 1$ the binomial is $\binom{n}{n} = 1$, $S_1 = \sum_{k<n}\frac1{1+k} = H_n$ and $S_2 = \sum_{k<n}\frac1{(1+k)^2} = H_n^{(2)}$, so $[z^n]L^2/(1-z) = H_n^2 - H_n^{(2)}$. At $n = 1000$, $H_n = 7.48547$, $H_n^2 - H_n^{(2)} = 54.3883$ and $\ln^2n = 47.7171$. The ratio is $1.14$, which is of the size $2\gamma/\ln n$ of the next term and not a failure of the theorem: part 3 gives only $f_n/\ln^2n \to 1$, at the rate $1/\ln n$.

**Exercise 9.2-4.** Idea: $\alpha$ is a non-positive integer, so $1/\Gamma(\alpha) = 0$ and part 3 says that the main term vanishes.

Part 3 gives $f_n/(n^{-2}\ln n) \to 0$, that is $f_n = o(n^{-2}\ln n)$. The truth is $f_n = -1/(n(n-1)) \sim -n^{-2}$, so the logarithm disappears altogether. The lesson is that for $\alpha \in \{0, -1, -2, \dots\}$ the theorem gives only an upper estimate, and the real size comes from the derivative of $1/\Gamma$ at $\alpha$: the coefficient is $\beta\,(1/\Gamma)'(\alpha)\,n^{\alpha-1}(\ln n)^{\beta-1}$, here $1\cdot(1/\Gamma)'(-1) = -1$ times $n^{-2}$. Polynomial times a power of $L$ loses one power of $\ln n$.

**Exercise 9.2-5.** Idea: differentiate $(1-z)^{-\alpha} = e^{\alpha L}$ twice in $\alpha$ under the coefficient integral, as in the proof of the lemma on the logarithmic derivative.

Write $c(\alpha) = \binom{n+\alpha-1}{n} = \frac1{n!}\prod_{k<n}(\alpha+k)$. Then $[z^n]L^j(1-z)^{-\alpha} = c^{(j)}(\alpha)$. The logarithmic derivative of $c$ is $c'/c = \sum_{k<n}\frac1{\alpha+k} = S_1$, so $c' = cS_1$ (the lemma), and $c'' = c'S_1 + cS_1' = c(S_1^2 - S_2)$ because $S_1' = -\sum(\alpha+k)^{-2} = -S_2$. At $\alpha = 1$ this is the formula of Exercise 3.

**Exercise 9.2-6.** Idea: $\Delta$ is star-shaped from $0$, so the integral is path independent, and along the segment from $0$ the distance to $1$ is comparable to $|1-z|$ plus the arc length.

$\Delta(\varphi, \eta)$ is star-shaped with respect to $0$: a line through $0$ with slope $s$ enters the removed cone at $1$ only when $s < \tan\varphi$ and never leaves it, so if $z \in \Delta$ the segment $[0, z]$ stays in $\Delta$. Hence $F(z) = \int_0^zf$ is analytic with $F' = f$, and $F_n = f_{n-1}/n$ by integrating the series termwise.

For the bound take $z$ near $1$ and $w = z - ue^{i\psi}$ on the segment, $u \ge 0$. The angle $\theta$ at $z$ between the directions to $1$ and to $0$ is at least $\varphi/2$ when $z$ is near $1$ (the direction to $0$ is nearly $\pi$ and the direction $\arg(1-z)$ is at most $\pi - \varphi$). By the law of cosines $|1-w|^2 = |1-z|^2 + u^2 - 2|1-z|u\cos\theta \ge (1 - |\cos\theta|)(|1-z|^2 + u^2) \ge c^2(|1-z| + u)^2$ with $c > 0$ depending on $\varphi$ only. The segment away from $1$ is bounded. So
$$|F(z)| \le K\int_0^\infty c^{-\alpha}(|1-z| + u)^{-\alpha}\,du + O(1) = O\bigl(|1-z|^{1-\alpha}\bigr)\qquad(\alpha > 1).$$
If $f_n = O(n^{\alpha-1})$ then $F_n = f_{n-1}/n = O(n^{\alpha-2})$, which is the $O$-estimate of part 1 for $F$ with exponent $\alpha - 1$. So part 1 for $F$ follows from part 1 for $f$, and the same for $o$ and, with $f(z)(1-z)^\alpha \to c$, for the limit, with $c/(\alpha - 1)$ in place of $c$.

**Exercise 9.2-7.** Idea: use one Hankel loop at each singularity and one long arc.

Let $f$ be analytic in $|z| < 1 + \eta$ minus two sectors, one at $1$ and one at $-1$, and let $f = O(|1-z|^{-\alpha})$ near $1$ and $f = O(|1+z|^{-\alpha'})$ near $-1$. The contour is made of four pieces: an arc of $|z| = R = 1 + \eta/2$ for the upper half, an arc of the same circle for the lower half, and at each of the two points a loop that consists of a circle of radius $1/n$ and two rays at angles $\pm\theta_0$ from the point, as in the proof of the transfer theorem. The factor $|z|^{-n-1}$ is bounded on the small circles by $8$ and decays like $e^{-ct}$ along the rays, and on the arcs it is at most $R^{-n-1}$. So the loop at $1$ contributes $O(n^{\alpha-1})$, the loop at $-1$ contributes $O(n^{\alpha'-1})$, and the arcs contribute an exponentially small amount, giving
$$f_n = O\bigl(n^{\max(\alpha,\alpha')-1}\bigr).$$
If instead $f(z)(1-z)^\alpha \to c$ and $f(z)(1+z)^{\alpha'} \to c'$, the same argument gives the sum $f_n = \frac{c}{\Gamma(\alpha)}n^{\alpha-1}(1 + o(1)) + (-1)^n\frac{c'}{\Gamma(\alpha')}n^{\alpha'-1}(1 + o(1))$, since the substitution $z \to -z$ turns the second loop into the first and multiplies the coefficient by $(-1)^n$.

**Exercise 9.2-8.** Idea: expand $1/(2-z) = 1/(1 + (1-z))$ in powers of $1-z$ and use the expansion corollary.

The only singularities of $f = (1-z)^{-1/2}(2-z)^{-1}$ are at $1$ and $2$, so $f$ is analytic in $\Delta(\varphi, \eta)$ for every $\eta < 1$. Near $1$, $1/(2-z) = 1 - (1-z) + (1-z)^2 - \cdots$, so $f = (1-z)^{-1/2} - (1-z)^{1/2} + (1-z)^{3/2} + O(|1-z|^{5/2})$. The corollary with $\alpha_k = \frac12, -\frac12, -\frac32$ and $\gamma = -\frac52$ gives
$$f_n = \binom{n-1/2}{n} - \binom{n-3/2}{n} + \binom{n-5/2}{n} + O(n^{-7/2}).$$
At $n = 100$ the exact coefficient is $0.0566360640$ and the three terms sum to $0.0566359492$. The error times $n^{7/2}$ is $1.148$, so the constant in the $O$ is about $1$.

**Exercise 9.2-9.** Idea: the coefficient of $z^{2^k}$ is $1/k^2$, and a lacunary series has no analytic continuation across the circle.

The series $\sum k^{-2}$ converges, so $f$ is bounded by $\pi^2/6$ and continuous on $|z| \le 1$, and $f = O(1)$. But $f_n = 1/k^2 = 1/\log_2^2n$ for $n = 2^k$, which is not $O(1/n)$. The hypothesis that fails is analyticity in a Delta-domain: the exponents $2^k$ have gaps that grow geometrically, so by Hadamard's gap theorem the circle $|z| = 1$ is a natural boundary and $f$ cannot be continued to any larger disc minus a sector.

**Exercise 9.2-10.** Idea: $\cos L = \operatorname{Re}\,e^{iL}$ and $e^{iL} = (1-z)^{-i}$.

For real $z$ the function is $\operatorname{Re}(1-z)^{-(1/2+i)}$, and its coefficients are the real parts of $\binom{n+\alpha-1}{n}$ with $\alpha = \frac12 + i$, that is $\operatorname{Re}\bigl(\alpha(\alpha+1)\cdots(\alpha+n-1)/n!\bigr)$. Multiplying successively by $(k - \frac12 + i)/k$ gives $f_0, \dots, f_5 = 1,\ 0.5,\ -0.125,\ -0.4375,\ -0.580729,\ -0.639323$. The first negative coefficient is $f_2$. The function does not satisfy part 3, since $(1-z)^{1/2}f(z) = \cos L(z)$ has no limit at $1$, and the coefficients change sign infinitely often: $\sqrt n\,f_n \approx \operatorname{Re}\bigl(n^{i}/\Gamma(\frac12+i)\bigr)$ oscillates with $\ln n$.

### Section 9.3: Trees, path length and the square-root law

**Exercise 9.3-1.** Idea: solve $\tau\varphi'(\tau) = \varphi(\tau)$ numerically and substitute into the formulas of the square-root law.

For $\varphi = 1 + u + u^2 + u^3$ the equation is $u(1 + 2u + 3u^2) = 1 + u + u^2 + u^3$, that is $2u^3 + u^2 - 1 = 0$, with the root $\tau = 0.657298$. Then $\varphi(\tau) = 2.37332$, $\rho = \tau/\varphi(\tau) = 0.276953$ and $\varphi''(\tau) = 2 + 6\tau = 5.94379$, so $a = \sqrt{2\varphi/\varphi''} = 0.893637$ and $\sqrt{\varphi(\tau)/(2\pi\varphi''(\tau))} = 0.252090$. The formula is
$$y_n \sim 0.252090\cdot3.61077^n\,n^{-3/2}.$$
The exact values $y_1, \dots, y_9 = 1, 1, 2, 5, 13, 36, 104, 309, 939$ and $y_{20} = 393\,133\,485$, $y_{40} = 19\,883\,643\,328\,529\,880\,013$. The ratios of exact to formula are $0.98323$ at $n = 20$ and $0.99148$ at $n = 40$.

**Exercise 9.3-2.** Idea: a Motzkin number counts plane trees with nodes of degree at most $2$, and one more node than the index.

With $\varphi(u) = 1 + u + u^2$ the series $y = z\varphi(y)$ has $y_{n+1} = M_n$ ($y_1, y_2, y_3, \dots = 1, 1, 2, 4, 9$). The equation $\tau\varphi'(\tau) = \varphi(\tau)$ is $\tau + 2\tau^2 = 1 + \tau + \tau^2$, so $\tau = 1$, $\varphi(1) = 3$, $\rho = \frac13$ and $\varphi''(1) = 2$, which gives $y_n \sim \sqrt{3/(4\pi)}\,3^nn^{-3/2}$. Then
$$M_n = y_{n+1} \sim \frac{\sqrt3}{2\sqrt\pi}3^{n+1}n^{-3/2} = \frac{3^{n+3/2}}{2\sqrt\pi\,n^{3/2}}.$$
The exact values are $M_{20} = 50\,852\,019$ and $M_{40} = 66\,368\,199\,913\,921\,497$, and the ratios to the formula are $0.8899$ and $0.9422$.

**Exercise 9.3-3.** Idea: write the characteristic equation as $g(\tau) = 0$ with $g(u) = u\varphi'(u) - \varphi(u)$, and use that $g$ is increasing.

Let $g(u) = u\varphi'(u) - \varphi(u) = \sum_{k\ge2}(k-1)\varphi_ku^k - \varphi_0$. It is continuous, with $g(0) = -\varphi_0 < 0$ and $g'(u) = u\varphi''(u) \ge 0$, strictly positive for $u > 0$ when some $\varphi_k > 0$ with $k \ge 2$. For a polynomial of degree $d \ge 2$ with $\varphi_d > 0$, $g(u) \to +\infty$ as $u \to \infty$, so there is exactly one root $\tau > 0$, and $R = \infty$.

For $\varphi(u) = 1 + u + \sum_{k\ge2}u^k/k^3$ the radius is $R = 1$ and $g(u) = -1 + \sum_{k\ge2}(k-1)u^k/k^3$ is increasing on $[0, 1]$ with
$$g(1) = -1 + \sum_{k\ge2}\Bigl(\frac1{k^2} - \frac1{k^3}\Bigr) = -1 + (\zeta(2) - 1) - (\zeta(3) - 1) = \zeta(2) - \zeta(3) - 1 = -0.557.$$
So $g < 0$ on $(0, 1]$ and there is no $\tau$ inside the disc of convergence. The singularity of $y$ is then of the type of $\varphi$ at $u = 1$ and not a square root, and the law does not apply.

**Exercise 9.3-4.** Idea: Lagrange inversion for both $y$ and $v$, then compare constants.

By Lagrange inversion (Theorem P3.9.11), $y_n = \frac1n[u^{n-1}](1+u^3)^n$. For $n = 3k+1$, $[u^{3k}](1+u^3)^{3k+1} = \binom{3k+1}{k}$, so $y_{3k+1} = \binom{3k+1}{k}/(3k+1) = \binom{3k}{k}/(2k+1)$ since $\binom{3k+1}{k} = \binom{3k}{k}\frac{3k+1}{2k+1}$. If $n \not\equiv 1 \pmod 3$ then $n - 1$ is not a multiple of $3$ and the coefficient is zero.

Put $x = z^3$ and $y = zv$: the equation becomes $v = x(1+v)^3$, with $\varphi(u) = (1+u)^3$, which has $v_k = y_{3k+1}$. Here $\tau\varphi'(\tau) = \varphi(\tau)$ reads $3\tau = 1 + \tau$, so $\tau = \frac12$, $\varphi(\tau) = \frac{27}8$, $\rho = \frac4{27}$ and $\varphi''(\tau) = 6(1+\tau) = 9$. The law gives
$$y_{3k+1} \sim \sqrt{\frac{27/8}{18\pi}}\Bigl(\frac{27}4\Bigr)^kk^{-3/2} = \frac{\sqrt3}{4\sqrt\pi}\Bigl(\frac{27}4\Bigr)^kk^{-3/2},$$
and the ratio of exact to formula is $0.9205$ at $k = 7$ and $0.9558$ at $k = 13$.

For $y$ itself $\varphi = 1 + u^3$ has $\tau^3 = \frac12$, $\varphi(\tau) = \frac32$, $\rho = \tau/\varphi(\tau) = 0.529134$ with $\rho^3 = \frac4{27}$, and the formula would give $\frac3{4\sqrt\pi}\,(27/4)^k\,n^{-3/2}$ at $n = 3k+1$, which is $\frac{\sqrt3}{12\sqrt\pi}(27/4)^kk^{-3/2}$ to leading order, one third of the truth. The truth is three times as large because $\varphi$ is periodic: $y$ has three singularities of equal modulus at $\tau\omega^j$, $\omega = e^{2\pi i/3}$, and on the residue class $n \equiv 1$ their three contributions add up to three times one of them. The ratios of exact to formula at $n = 22$ and $n = 40$ are $2.961$ and $2.978$, tending to $3$.

**Exercise 9.3-5.** Idea: a node of depth $d$ lies below $d$ ancestors, so the sum of depths is the sum over non-root nodes of (the sizes of subtrees) in a different form; write a recurrence for the path length and solve it with the generating function.

Let $W(z) = \sum_tz^{|t|}\ell(t)$ where $\ell(t)$ is the sum of depths of the nodes of $t$, summed over all plane trees, and let $y = z/(1-y)$ be their generating function. A plane tree is a root with a sequence of subtrees, and $\ell(t) = \sum_c\bigl(\ell(c) + |c|\bigr)$ over the subtrees $c$, because every node of $c$ is one level deeper in $t$. Summing over sequences of subtrees,
$$W = z\,\frac{W + zy'}{(1-y)^2}.$$
The relation $z = y(1-y)$ gives $z/(1-y)^2 = y/(1-y)$ and $y' = 1/(1-2y)$, so $W\frac{1-2y}{1-y} = \frac{z^2y'}{(1-y)^2}$ and
$$W = \frac{z^2}{(1-y)(1-2y)^2} = \frac{zy}{1-4z},$$
using $1/(1-y) = y/z$ and $(1-2y)^2 = 1 - 4z$. With $s = \sqrt{1-4z}$ one has $y = (1-s)/2$ and $z = (1-s^2)/4$, so $zy = (1-s)(1-s^2)/8$ and
$$W = \frac{(1-s)(1-s^2)}{8s^2} = \frac18\bigl(s^{-2} - s^{-1} - 1 + s\bigr).$$
The coefficients are $4^n$, $\binom{2n}n$, $0$ for $n \ge 1$, and $-2C_{n-1}$ (the series of $\sqrt{1-4z}$ is $1 - 2\sum_{n\ge1}C_{n-1}z^n$). Therefore $Q_n = \bigl(4^n - \binom{2n}n - 2C_{n-1}\bigr)/8$. Brute-force enumeration of all plane trees gives $Q_n = 0, 1, 5, 22, 93, 386, 1586, 6476$ for $n = 1, \dots, 8$, in agreement.

The mean depth of a node is $Q_n/(nC_{n-1})$ with $C_{n-1} \sim 4^{n-1}/(\sqrt\pi\,n^{3/2})$, and $Q_n \sim 4^n/8$, so the mean is asymptotic to $\frac{4^n}8\cdot\frac{\sqrt\pi\,n^{3/2}}{n\,4^{n-1}} = \frac12\sqrt{\pi n}$.

**Exercise 9.3-6.** Idea: subtract the two recurrences; the difference has a recurrence that induction solves.

Let $D_n = A_n - I_n$. Subtracting the recurrences gives $D_n = (n+1) - (n-1) + \frac2n\sum_{k<n}D_k = 2 + \frac2n\sum_{k<n}D_k$ with $D_0 = 0$. If $D_k = 2k$ for $k < n$ then $D_n = 2 + \frac2n\cdot n(n-1) = 2n$. By induction $D_n = 2n$ for all $n \ge 0$.

**Exercise 9.3-7.** Idea: divide the closed form by $n$ and expand $H_n$.

The mean depth of a node counted from the root at depth $0$ is $I_n/n = 2(1 + 1/n)H_n - 4$. With $H_n = \ln n + \gamma + \frac1{2n} + O(n^{-2})$,
$$\frac{I_n}n = 2\ln n + 2\gamma - 4 + \frac{2\ln n + 2\gamma + 1}n + O(n^{-2}),$$
which tends to infinity like $2\ln n$. At $n = 1000$ the exact value is $10.985913$. The first three terms $2\ln n + 2\gamma - 4$ give $10.969942$, and adding the term of order $1/n$, $(2\ln n + 2\gamma + 1)/n = 0.015973$, gives $10.985912$, within $10^{-6}$ of the exact value.

**Exercise 9.3-8.** Idea: compute $I_n/(2n\ln n)$ from $I_n = 2(n+1)H_n - 4n$ for increasing $n$.

The values are $0.5306$, $0.7034$, $0.7952$, $0.8456$, $0.8764$, $0.8970$, $0.9117$, $0.9228$ at $n = 10, \dots, 10^8$. The first power of $10$ with ratio at least $0.9$ is therefore $10^7$. The convergence is of order $(\gamma - 2)/\ln n$ relative, so each extra digit of accuracy costs a number of keys that grows exponentially.

**Exercise 9.3-9.** Idea: the singular expansion of $y$ has only half-integer powers as singular terms, so the coefficient has an expansion in powers of $1/n$ and the ratio of consecutive terms follows from it.

Near $z = \rho$ write $y = \tau - a\sqrt{1-z/\rho} + b(1-z/\rho) + c_3(1-z/\rho)^{3/2} + \cdots$ (Steps 1 to 6 of the proof give the expansion to any order, since $y$ is an analytic function of $\sqrt{1-z/\rho}$). The integer powers are analytic and contribute nothing, and by the expansion corollary $y_n = \rho^{-n}n^{-3/2}K(1 + c/n + O(n^{-2}))$ for some constants $K$ and $c$. Then
$$\frac{y_{n+1}}{y_n} = \rho^{-1}\Bigl(\frac{n}{n+1}\Bigr)^{3/2}\frac{1 + c/(n+1) + O(n^{-2})}{1 + c/n + O(n^{-2})} = \rho^{-1}\Bigl(1 - \frac3{2n} + O(n^{-2})\Bigr),$$
since $(n/(n+1))^{3/2} = 1 - \frac3{2n} + O(n^{-2})$ and the ratio of the last two factors is $1 + O(n^{-2})$. For binary trees $C_{n+1}/C_n = 4(2n+1)/(2n+4)$, so that $\frac14C_{n+1}/C_n = 0.875$ at $n = 10$ against $1 - \frac3{20} = 0.85$, and $0.985294$ at $n = 100$ against $0.985$. The differences are $0.025$ and $2.9\cdot10^{-4}$, of order $3/n^2$.
