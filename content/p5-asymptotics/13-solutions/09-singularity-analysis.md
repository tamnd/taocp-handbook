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

With $\alpha = \frac32$ the coefficient is $\binom{n+1/2}{n} = (2n+1)4^{-n}\binom{2n}{n}$, which is $8.03851$ at $n = 50$. The leading term is $n^{1/2}/\Gamma(\frac32) = 2\sqrt{n/\pi} = 7.97885$. The correction factor is $1 + \alpha(\alpha-1)/(2n) = 1 + \frac38\cdot\frac1{50} = 1.0075$, which gives $8.03869$. The leading term falls short of the exact value by $0.0597$, and the corrected value exceeds it by $1.7\cdot10^{-4}$, a gain of a factor of about $340$.

**Exercise 9.1-2.** Idea: each singularity on $|z| = 1$ is a point where one of the two factors fails to be analytic, and the other factor supplies the constant $g_{j0}$.

The factor $(1+z)^{-3/2}$ is singular at $z = -1$ and $(1-z)^{1/3}$ at $z = 1$, and $f$ is analytic elsewhere on the circle. At $z = 1$ write $f = (1-z)^{1/3}G_1(z)$ with $G_1 = (1+z)^{-3/2}$, so $\alpha_1 = -\frac13$ and $g_{10} = 2^{-3/2}$. At $z = -1$ write $1 + z = 1 - z/(-1)$ and $f = (1+z)^{-3/2}G_2(z)$ with $G_2 = (1-z)^{1/3}$, so $\alpha_2 = \frac32$ and $g_{20} = 2^{1/3}$. By Theorem P5.9.13 the contribution of $z = -1$ is $(-1)^n2^{1/3}n^{1/2}/\Gamma(\frac32)$ and that of $z = 1$ is of the order $n^{-4/3}$, so
$$[z^n]f = (-1)^n\,2^{4/3}\sqrt{n/\pi}\,\bigl(1 + O(1/n)\bigr).$$
At $n = 50$ the exact coefficient is $10.1107$ and the formula gives $10.0527$, at $n = 51$ they are $-10.2111$ and $-10.1527$, at $n = 100$ they are $14.2579$ and $14.2167$. The relative errors are $0.6\%$, $0.6\%$ and $0.3\%$, of the size $1/n$.

**Exercise 9.1-3.** Idea: take logarithms of the ratio of gamma values, expand each with Stirling's series shifted to $n + a$, and exponentiate.

The coefficient is $\binom{n+\alpha-1}{n} = \Gamma(n+\alpha)/(\Gamma(\alpha)\Gamma(n+1))$. Stirling's series, Theorem P5.4.40, gives $\ln\Gamma(x) = (x - \frac12)\ln x - x + \frac12\ln2\pi + \frac1{12x} + O(x^{-3})$. Put $x = n + a$ and expand $\ln(n + a) = \ln n + \frac an - \frac{a^2}{2n^2} + O(n^{-3})$ and $\frac1{12(n+a)} = \frac1{12n} - \frac a{12n^2} + O(n^{-3})$. Collecting powers of $n$,
$$\ln\Gamma(n+a) = (n + a - \tfrac12)\ln n - n + \tfrac12\ln2\pi + \frac{B_2(a)}{2n} - \frac{B_3(a)}{6n^2} + O(n^{-3}),$$
with the Bernoulli polynomials $B_2(x) = x^2 - x + \frac16$ and $B_3(x) = x^3 - \frac32x^2 + \frac12x$ of Chapter 3. Subtract the series for $a = 1$ from that for $a = \alpha$, using $B_2(1) = \frac16$ and $B_3(1) = 0$:
$$\ln\frac{\Gamma(n+\alpha)}{\Gamma(n+1)} = (\alpha-1)\ln n + \frac{\alpha(\alpha-1)}{2n} - \frac{\alpha(\alpha-1)(2\alpha-1)}{12n^2} + O(n^{-3}).$$
Put $A = \alpha(\alpha-1)/2$ and $B = -\alpha(\alpha-1)(2\alpha-1)/12$. Exponentiating gives $n^{\alpha-1}\bigl(1 + A/n + (A^2/2 + B)/n^2 + O(n^{-3})\bigr)$, and
$$\frac{A^2}2 + B = \frac{\alpha(\alpha-1)}{24}\bigl(3\alpha(\alpha-1) - 2(2\alpha-1)\bigr) = \frac{\alpha(\alpha-1)(3\alpha^2 - 7\alpha + 2)}{24} = \frac{\alpha(\alpha-1)(\alpha-2)(3\alpha-1)}{24}.$$
For $\alpha = 3$ the coefficient is $\binom{n+2}{2} = \frac{n^2}2(1 + 3/n + 2/n^2)$ and the formula gives $3$ and $\frac{3\cdot2\cdot1\cdot8}{24} = 2$, so the expansion is exact. For $\alpha = \frac12$ it gives $-\frac18$ and $\frac{1}{128}$ as the two coefficients.

**Exercise 9.1-4.** Idea: expand the entire factor $e^{-z}$ around $z = 1$ in powers of $1-z$ and keep the terms that meet the pole.

Since $e^{-z} = e^{-1}e^{1-z} = e^{-1}\bigl(1 + (1-z) + (1-z)^2/2 + \cdots\bigr)$,
$$f(z) = e^{-1}\Bigl((1-z)^{-2} + (1-z)^{-1}\Bigr) + H(z),\qquad H(z) = e^{-1}\frac{e^{1-z} - 1 - (1-z)}{(1-z)^2},$$
and $H$ is entire. The coefficients of the first part are $e^{-1}\bigl((n+1) + 1\bigr)$, and the coefficients of the entire function $H$ decay faster than any exponential. So $[z^n]f = (n+2)/e + o(1)$. The exact coefficient is $\sum_{k\le n}(-1)^k(n+1-k)/k!$, which is $4.414553295855$ at $n = 10$ against $12/e = 4.414553294057$, and $8.09334770577173$ at $n = 20$ against $22/e$ with a difference of $8.2\cdot10^{-22}$.

**Exercise 9.1-5.** Idea: the factor $(1+z)^{-1}$ is a simple pole at $-1$, and the factor $(1-z)^{-1/2}$ is a branch point at $1$.

At $z = 1$: $\alpha = \frac12$ and $g_0 = (1+1)^{-1} = \frac12$, giving $\frac12n^{-1/2}/\Gamma(\frac12) = 1/(2\sqrt{\pi n})$. At $z = -1$: $\alpha = 1$ and $g_0 = (1-(-1))^{-1/2} = 2^{-1/2}$, giving $(-1)^n2^{-1/2}$. The rest is $O(n^{-3/2})$, so
$$a_n = \frac{(-1)^n}{\sqrt2} + \frac1{2\sqrt{\pi n}} + O(n^{-3/2}).$$
Thus $a_n \to \pm 1/\sqrt2$ along the even and odd integers, with the correction $\frac12(\pi n)^{-1/2}$. At $n = 50$ the exact value is $0.746703$ and the formula gives $0.747001$, at $n = 51$ they are $-0.667894$ and $-0.667606$, and at $n = 100$ they are $0.735211$ and $0.735316$.

**Exercise 9.1-6.** Idea: write the Taylor series of $e^z$ at $z = 1$ and apply Theorem P5.9.13 with $\alpha_k = \frac12 - k$.

Here $e^z = e\sum_k(-1)^k(1-z)^k/k!$, so $g_k = e(-1)^k/k!$ and the term of index $k$ is $g_k\binom{n-k-1/2}{n}$. At $n = 100$ the three terms are $0.153171047$, $0.000769704$ and $0.000005861$. The exact coefficient is $0.153946662$. The first two terms leave an error of $5.91\cdot10^{-6}$ and all three leave an error of $5.05\cdot10^{-8}$, smaller by a factor $117$, as expected when a term of relative size $n^{-2}$ is added.

**Exercise 9.1-7.** Idea: the coefficients of $F$ are explicit, so the lemma can be compared with the truth.

Since $[z^n]L = 1/n$, one gets $F_n = \frac1n - \frac1{n-1} = -\frac1{n(n-1)}$ for $n \ge 2$ and $F_1 = 1$. The function $F = (1-z)L$ is continuous on the closed disc, with the value $0$ at $z = 1$, and the lemma with $r = 0$ gives $F_n = o(1)$. The truth $F_n = -1/(n(n-1))$ is of order $n^{-2}$, so the lemma is not sharp for this function. The lemma with $r = 1$ does not apply because $F'(z) = 1 - L(z)$ is unbounded at $1$. The loss of two powers of $n$ is the price of using continuity on the circle only, and the transfer theorem recovers it (Section 9.2, Exercise 4).

**Exercise 9.1-8.** Idea: subtract the principal part at $z = 1$ and use the coefficients of the powers.

Near $z = 1$ write $f(z) = \sum_{j=1}^pc_j(1-z)^{-j} + h(z)$ with $h$ analytic at $1$ and, since $f$ is otherwise analytic on $|z| \le 1$, analytic on a disc of radius $R > 1$. Then $h_n = O(R'^{-n})$ for any $1 < R' < R$ by Cauchy's estimate, Corollary P5.7.89, on the circle $|z| = R'$. The coefficient of $(1-z)^{-j}$ is $\binom{n+j-1}{j-1}$, a polynomial of degree $j - 1$ in $n$ with leading term $n^{j-1}/(j-1)!$. Therefore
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

**Exercise 9.2-2.** Idea: the exponential series in $s = \sqrt{1-z}$ splits into polynomials, the even powers of $s$, and singular terms, the odd powers, and two singular terms give the correction $\frac1{8n}$.

The function $e^{-s}$ is entire in $s$ and $\sqrt{1-z}$ is analytic off $[1, \infty)$, so $f$ is Delta-analytic. Near $z = 1$, $e^{-s} = 1 - s + \frac12s^2 - \frac16s^3 + \frac1{24}s^4 + O(|s|^5)$, and $s^2 = 1 - z$ and $s^4 = (1-z)^2$ are polynomials that contribute nothing for $n \ge 3$. The Corollary P5.9.24 with $\gamma = -\frac52$ gives
$$f_n = -\binom{n-3/2}{n} - \frac16\binom{n-5/2}{n} + O(n^{-7/2}).$$
By Theorem P5.9.7 with $\alpha = -\frac12$, $\Gamma(-\frac12) = -2\sqrt\pi$ and $\alpha(\alpha-1)/2 = \frac38$, the first term is $\frac{n^{-3/2}}{2\sqrt\pi}\bigl(1 + \frac3{8n} + O(n^{-2})\bigr)$. With $\alpha = -\frac32$ and $\Gamma(-\frac32) = \frac43\sqrt\pi$ the second is $-\frac16\cdot\frac3{4\sqrt\pi}n^{-5/2}\bigl(1 + O(n^{-1})\bigr) = -\frac{n^{-3/2}}{2\sqrt\pi}\cdot\frac1{4n}\bigl(1 + O(n^{-1})\bigr)$. Since $\frac38 - \frac14 = \frac18$,
$$f_n = \frac{n^{-3/2}}{2\sqrt\pi}\Bigl(1 + \frac1{8n} + O(n^{-2})\Bigr).$$
At $n = 100$ the exact coefficient is $2.824404\cdot10^{-4}$; its ratio to the leading term is $1.001225$, and to the leading term with the factor $1 + \frac1{800}$ it is $0.999975$.

**Exercise 9.2-3.** Idea: $L^2(1-z)^{-\alpha}$ is the second derivative in $\alpha$ of $(1-z)^{-\alpha}$, and Exercise 5 computes it.

By Exercise 5 with $\alpha = 1$ the binomial is $\binom{n}{n} = 1$, $S_1 = \sum_{k<n}\frac1{1+k} = H_n$ and $S_2 = \sum_{k<n}\frac1{(1+k)^2} = H_n^{(2)}$, so $[z^n]L^2/(1-z) = H_n^2 - H_n^{(2)}$. At $n = 1000$, $H_n = 7.48547$, $H_n^2 - H_n^{(2)} = 54.3883$ and $\ln^2n = 47.7171$. The ratio is $1.14$, which is of the size $2\gamma/\ln n$ of the next term and not a failure of the theorem: part 3 gives only $f_n/\ln^2n \to 1$, at the rate $1/\ln n$.

**Exercise 9.2-4.** Idea: $\alpha$ is a non-positive integer, so $1/\Gamma(\alpha) = 0$ and part 3 says that the main term vanishes.

Part 3 gives $f_n/(n^{-2}\ln n) \to 0$, that is $f_n = o(n^{-2}\ln n)$. The truth is $f_n = -1/(n(n-1)) \sim -n^{-2}$, so the logarithm disappears altogether. The lesson is that for $\alpha \in \{0, -1, -2, \dots\}$ the theorem gives only an upper estimate, and the real size comes from the derivative of $1/\Gamma$ at $\alpha$: the coefficient is $\beta\,(1/\Gamma)'(\alpha)\,n^{\alpha-1}(\ln n)^{\beta-1}$, here $1\cdot(1/\Gamma)'(-1) = -1$ times $n^{-2}$. Polynomial times a power of $L$ loses one power of $\ln n$.

**Exercise 9.2-5.** Idea: differentiate $(1-z)^{-\alpha} = e^{\alpha L}$ twice in $\alpha$ under the coefficient integral, as in the proof of the lemma on the logarithmic derivative.

Write $c(\alpha) = \binom{n+\alpha-1}{n} = \frac1{n!}\prod_{k<n}(\alpha+k)$. Then $[z^n]L^j(1-z)^{-\alpha} = c^{(j)}(\alpha)$. The logarithmic derivative of $c$ is $c'/c = \sum_{k<n}\frac1{\alpha+k} = S_1$, so $c' = cS_1$ (the lemma), and $c'' = c'S_1 + cS_1' = c(S_1^2 - S_2)$ because $S_1' = -\sum(\alpha+k)^{-2} = -S_2$. At $\alpha = 1$ this is the formula of Exercise 3.

**Exercise 9.2-6.** Idea: $\Delta$ is star-shaped from $0$, so the integral is path independent, and along the segment from $0$ the distance to $1$ is comparable to $|1-z|$ plus the arc length.

$\Delta(\varphi, \eta)$ is star-shaped with respect to $0$. Inside the disc $|z| < 1 + \eta$ its complement is the closed sector $\bar S = \{1 + w : |\arg w| \le \varphi\} \cup \{1\}$, and $\mu\bar S \subset \bar S$ for $\mu \ge 1$ because $\mu(1 + w) - 1 = \mu w + (\mu - 1)$ adds a nonnegative real number to a point of the sector. So if $z \in \Delta$ and $0 < \lambda \le 1$, then $\lambda z \notin \bar S$, for otherwise $z = \lambda^{-1}(\lambda z) \in \bar S$; and $|\lambda z| < 1 + \eta$, $0 \in \Delta$. Hence the segment $[0, z]$ lies in $\Delta$, and the proof of Theorem P5.7.85, with triangles that have a vertex at $0$, shows that $F(z) = \int_{[0, z]}f$ is analytic on $\Delta$ with $F' = f$. Near $0$ termwise integration gives $F_n = f_{n-1}/n$.

For the bound let $|f(w)| \le K|1 - w|^{-\alpha}$ for $w \in \Delta$, $|w - 1| < \delta$, and take $z \in \Delta$ near $1$. Write the points of $[0, z]$ as $w = z - ue^{i\psi}$ with $e^{i\psi} = z/|z|$ and $0 \le u \le |z|$. Let $\theta$ be the angle at $z$ between the directions to $1$ and to $0$. The direction to $0$ has argument $\psi + \pi$ with $\psi \to 0$ as $z \to 1$, and the direction to $1$ has argument $\arg(1 - z)$ of modulus less than $\pi - \varphi$, so $\theta \ge \varphi/2$ once $|\psi| \le \varphi/2$. By the law of cosines $|1 - w|^2 = |1 - z|^2 + u^2 - 2|1 - z|u\cos\theta$. If $\cos\theta \le 0$ this is at least $|1 - z|^2 + u^2$, and otherwise $2|1 - z|u\cos\theta \le \cos\theta\,(|1 - z|^2 + u^2)$; in both cases $|1 - w|^2 \ge (1 - \cos\frac\varphi2)(|1 - z|^2 + u^2) \ge c^2(|1 - z| + u)^2$ with $c^2 = \frac12(1 - \cos\frac\varphi2)$. The points of the segment with $|w - 1| \ge \delta$ have $w = \lambda z$ with $|w - \lambda| = \lambda|z - 1|$, so for $|z - 1| < \delta/4$ they lie within $\delta/4$ of $[0, 1 - \frac34\delta]$, in the disc $|w| \le 1 - \delta/2$, where $|f|$ is bounded. So
$$|F(z)| \le Kc^{-\alpha}\int_0^\infty(|1-z| + u)^{-\alpha}\,du + O(1) = \frac{Kc^{-\alpha}}{\alpha - 1}|1 - z|^{1-\alpha} + O(1) = O\bigl(|1-z|^{1-\alpha}\bigr)\qquad(\alpha > 1).$$
If $f_n = O(n^{\alpha-1})$ then $F_n = f_{n-1}/n = O(n^{\alpha-2})$, which is the $O$-estimate of part 1 for $F$ with exponent $\alpha - 1$. So part 1 for $F$ follows from part 1 for $f$, and the same for $o$ and, with $f(z)(1-z)^\alpha \to c$, for the limit, with $c/(\alpha - 1)$ in place of $c$.

**Exercise 9.2-7.** Idea: the contour of the proof has a V at $1$; give it a second V at $-1$, the mirror image under $z \mapsto -z$, and join the two by an upper and a lower arc of the circle $|z| = R$.

The statement. Let $0 < \varphi < \pi/2$ and $\eta > 0$, and let $D$ be the set of $z$ with $|z| < 1 + \eta$, $z \ne \pm1$, $|\arg(z - 1)| > \varphi$ and $|\arg(-z - 1)| > \varphi$, the disc with a sector removed at $1$ and the mirror sector removed at $-1$. Let $f$ be analytic in $D$, with $f(z) = O(|1 - z|^{-\alpha})$ as $z \to 1$ and $f(z) = O(|1 + z|^{-\alpha'})$ as $z \to -1$ in $D$, for real $\alpha$ and $\alpha'$. Then
$$f_n = O\bigl(n^{\alpha-1}\bigr) + O\bigl(n^{\alpha'-1}\bigr) = O\bigl(n^{\max(\alpha, \alpha')-1}\bigr).$$

The proof. Take $\eta \le 1$, $\theta_0$, $R$, $v = 1 - 1/n$ and the sectors $S(p, \theta)$ as in the proof of the transfer theorem, and let $Re^{\pm i\theta_1}$ be the ends of the two rays from $v$. The contour $C_n$ now runs along $|z| = R$ counterclockwise from $Re^{i\theta_1}$ to $-Re^{-i\theta_1}$, in along the ray $-v - se^{-i\theta_0}$ to $-v$ and out along $-v - se^{i\theta_0}$ to $-Re^{i\theta_1}$, along $|z| = R$ counterclockwise to $Re^{-i\theta_1}$, and in to $v$ and out to $Re^{i\theta_1}$ along the two rays of the old contour. The left V is the image of the right V under $z \mapsto -z$, and the points of $C_n$ satisfy $|z| \le R$, $z \notin S(v, \theta_0)$ and $-z \notin S(v, \theta_0)$.

The formula $f_n = \frac1{2\pi i}\oint_{C_n}f(z)z^{-n-1}\,dz$ is proved as before with $U = \{|z| < R'\} \setminus \bigl(\bar S(v', \theta') \cup -\bar S(v', \theta')\bigr)$. It contains $C_n$ and lies in $D$ by the first fact about sectors. It is star-shaped about $0$, since $\lambda w \in -\bar S(v', \theta')$ with $0 < \lambda \le 1$ gives $-\lambda w \in \bar S(v', \theta')$ and so $-w \in \bar S(v', \theta')$ by the second fact, and the same holds for the other sector. For the winding number, the points of $C_n$ on the ray $\{is : s > 0\}$ are only $iR$, because the V's lie in $|\operatorname{Re}z| \ge v > 0$, and at $iR$ the arc runs in the direction $-1$. So the closed path $iC_n$ meets the ray $\{-s : s > 0\}$ only at $-R$, where it runs in the direction $-i$, downward, and Lemma P5.8.51 gives $\oint_{C_n}dz/z = \oint_{iC_n}dw/w = 2\pi i$.

The estimates. On the right V the three estimates of the proof hold unchanged, and its part near $1$ contributes $O(n^{\alpha-1})$ as in part 1 with $\beta = 0$. The substitution $z = -\zeta$ maps the left V onto the right V with $|z|^{-n-1} = |\zeta|^{-n-1}$ and $|1 + z| = |1 - \zeta|$, so the part of the left V near $-1$ contributes $O(n^{\alpha'-1})$ by the same computation, applied to the bound $|f(-\zeta)| \le C'|1 - \zeta|^{-\alpha'}$. With $\delta < \eta/2$, so that the arcs keep the distance $R - 1 = \eta/2$ from $\pm1$, the rest of $C_n$ lies in the compact set of points with $|z| \le R$, $|z - 1| \ge \delta$, $|z + 1| \ge \delta$, $|\arg(z - 1)| \ge \theta_0$ and $|\arg(-z - 1)| \ge \theta_0$, which is contained in $D$; there $|f|$ is bounded, and $|z|^{-n-1}$ is at most $Ae^ce^{-c\delta n}$ on the rays and $R^{-n-1}$ on the two arcs, so this part is exponentially small. Adding the three parts gives the claim.

The form of the conclusion. The two singularities add their contributions, and the larger exponent wins in the $O$-statement. With $f(z)(1 - z)^\alpha \to c$ and $f(z)(1 + z)^{\alpha'} \to c'$ the same splitting, with dominated convergence on each V, gives
$$f_n = \frac{c}{\Gamma(\alpha)}n^{\alpha-1} + (-1)^n\frac{c'}{\Gamma(\alpha')}n^{\alpha'-1} + o\bigl(n^{\alpha-1}\bigr) + o\bigl(n^{\alpha'-1}\bigr),$$
where the factor $(-1)^n$ comes from $z^{-n-1}\,dz = (-1)^n\zeta^{-n-1}\,d\zeta$. When $\alpha = \alpha'$ and $c' = \pm c$ the two main terms cancel on every other $n$, as for $f = 1/(1 - z^2)$, which has $\alpha = \alpha' = 1$, $c = c' = \frac12$, and coefficients $\frac12(1 + (-1)^n)$.

**Exercise 9.2-8.** Idea: the entire factor $e^{-z/2-z^2/4}$ is expanded at $z = 1$ to first order, and each of its two terms meets the singular factor $(1-z)^{-1/2}$.

An undirected cycle on $k \ge 3$ labelled vertices can be drawn in $(k-1)!/2$ ways, so the cycles have the exponential generating function $\sum_{k \ge 3}z^k/(2k) = \frac12\bigl(L(z) - z - \frac12z^2\bigr)$, and the sets of cycles have $g = \exp$ of it, which is the stated function. It is an entire function $E(z) = e^{-z/2-z^2/4}$ times $(1-z)^{-1/2}$, so it is Delta-analytic. Here $E(1) = e^{-3/4}$ and $E'(z) = -\frac12(1 + z)E(z)$, so $E'(1) = -E(1)$ and $E(z) = e^{-3/4}\bigl(1 + (1-z) + O(|1-z|^2)\bigr)$. Hence $g(z) = e^{-3/4}\bigl((1-z)^{-1/2} + (1-z)^{1/2}\bigr) + O(|1-z|^{3/2})$, and the Corollary P5.9.24 with $\gamma = -\frac32$ gives
$$\frac{g_n}{n!} = e^{-3/4}\Bigl(\binom{n-1/2}{n} + \binom{n-3/2}{n}\Bigr) + O(n^{-5/2}).$$
By Theorem P5.9.7, $\binom{n-1/2}{n} = \frac{n^{-1/2}}{\sqrt\pi}\bigl(1 - \frac1{8n} + O(n^{-2})\bigr)$ and $\binom{n-3/2}{n} = -\frac{n^{-3/2}}{2\sqrt\pi}\bigl(1 + O(n^{-1})\bigr)$, and $-\frac18 - \frac12 = -\frac58$ gives the claim. Multiplying the series of $E$ and of $(1-z)^{-1/2}$ gives $g_0, \dots, g_{10} = 1, 0, 0, 1, 3, 12, 70, 465, 3507, 30016, 286884$; for instance $g_6 = 70$ counts the $60$ hexagons and the $10$ pairs of triangles. At $n = 100$ the ratio of $g_n/n!$ to $e^{-3/4}/\sqrt{\pi n}$ is $0.993751$, and to the form with the factor $1 - \frac5{800}$ it is $1.0000012$.

**Exercise 9.2-9.** Idea: the coefficient of $z^{2^k}$ is $1/k^2$, and a lacunary series has no analytic continuation across the circle.

The series $\sum k^{-2}$ converges, so $f$ is bounded by $\pi^2/6$ and continuous on $|z| \le 1$, and $f = O(1)$. But $f_n = 1/k^2 = 1/\log_2^2n$ for $n = 2^k$, which is not $O(1/n)$. The hypothesis that fails is analyticity in a Delta-domain: the exponents $2^k$ have gaps that grow geometrically, so by Hadamard's gap theorem the circle $|z| = 1$ is a natural boundary and $f$ cannot be continued to any larger disc minus a sector.

**Exercise 9.2-10.** Idea: $\cos L = \operatorname{Re}\,e^{iL}$ and $e^{iL} = (1-z)^{-i}$.

For real $z$ the function is $\operatorname{Re}(1-z)^{-(1/2+i)}$, and its coefficients are the real parts of $\binom{n+\alpha-1}{n}$ with $\alpha = \frac12 + i$, that is $\operatorname{Re}\bigl(\alpha(\alpha+1)\cdots(\alpha+n-1)/n!\bigr)$. Multiplying successively by $(k - \frac12 + i)/k$ gives $f_0, \dots, f_5 = 1,\ 0.5,\ -0.125,\ -0.4375,\ -0.580729,\ -0.639323$. The first negative coefficient is $f_2$. The function does not satisfy part 3, since $(1-z)^{1/2}f(z) = \cos L(z)$ has no limit at $1$, and the coefficients change sign infinitely often: $\sqrt n\,f_n \approx \operatorname{Re}\bigl(n^{i}/\Gamma(\frac12+i)\bigr)$ oscillates with $\ln n$.

### Section 9.3: Trees, path length and the square-root law

**Exercise 9.3-1.** Idea: solve $\tau\varphi'(\tau) = \varphi(\tau)$ numerically and substitute into the formulas of the square-root law.

For $\varphi = 1 + u + u^2 + u^3$ the equation is $u(1 + 2u + 3u^2) = 1 + u + u^2 + u^3$, that is $2u^3 + u^2 - 1 = 0$, with the root $\tau = 0.657298$. Then $\varphi(\tau) = 2.37332$, $\rho = \tau/\varphi(\tau) = 0.276953$ and $\varphi''(\tau) = 2 + 6\tau = 5.94379$, so $a = \sqrt{2\varphi/\varphi''} = 0.893637$ and $\sqrt{\varphi(\tau)/(2\pi\varphi''(\tau))} = 0.252090$. The formula is
$$y_n \sim 0.252090\cdot3.61072^n\,n^{-3/2}.$$
The exact values $y_1, \dots, y_9 = 1, 1, 2, 5, 13, 36, 104, 309, 939$ and $y_{20} = 393\,133\,485$, $y_{40} = 19\,883\,643\,328\,529\,880\,013$. The ratios of exact to formula are $0.98323$ at $n = 20$ and $0.99148$ at $n = 40$.

**Exercise 9.3-2.** Idea: the exponential generating function fits the square-root law with $\varphi(u) = 1 + u + \frac12u^2$, whose characteristic equation is solved by $\tau = \sqrt2$.

A tree of this kind is a root together with a set of zero, one or two subtrees, and a set of $k$ labelled structures has the exponential generating function $y^k/k!$, so $y = z(1 + y + \frac12y^2)$. The function $\varphi(u) = 1 + u + \frac12u^2$ has $\varphi_0 > 0$, $\varphi_1 > 0$ and $\varphi_2 > 0$, so (H1) holds, and $R = \infty$. The equation $\tau\varphi'(\tau) = \varphi(\tau)$ reads $\tau + \tau^2 = 1 + \tau + \frac12\tau^2$, so $\tau^2 = 2$ and $\tau = \sqrt2$. Then $\varphi(\tau) = 2 + \sqrt2$, $\rho = \sqrt2/(2 + \sqrt2) = \sqrt2 - 1$, $\rho^{-1} = 1 + \sqrt2$ and $\varphi''(\tau) = 1$, and the square-root law gives
$$\frac{t_n}{n!} = y_n \sim \sqrt{\frac{2 + \sqrt2}{2\pi}}\,(1 + \sqrt2)^n\,n^{-3/2} = 0.737149\,(1 + \sqrt2)^nn^{-3/2}.$$
Iterating the equation on power series gives $y_1, \dots, y_5 = 1, 1, \frac32, \frac52, \frac92$, that is $t_1, \dots, t_5 = 1, 2, 9, 60, 540$, followed by $6120$, $83790$, $1345680$. For instance $t_3 = 9$: the $6$ paths, and the $3$ trees in which one root carries the other two nodes as leaves. The exact value $t_{20} = 863\,322\,072\,620\,761\,353\,600\,000$ is $0.95175$ times the formula, and at $n = 40$ the ratio is $0.97526$; the gap shrinks roughly by half when $n$ doubles, as the factor $1 + O(n^{-1})$ of the law predicts.

**Exercise 9.3-3.** Idea: write the characteristic equation as $g(\tau) = 0$ with $g(u) = u\varphi'(u) - \varphi(u)$, and use that $g$ is increasing.

Let $g(u) = u\varphi'(u) - \varphi(u) = \sum_{k\ge2}(k-1)\varphi_ku^k - \varphi_0$. It is continuous, with $g(0) = -\varphi_0 < 0$ and $g'(u) = u\varphi''(u) \ge 0$, strictly positive for $u > 0$ when some $\varphi_k > 0$ with $k \ge 2$. For a polynomial of degree $d \ge 2$ with $\varphi_d > 0$, $g(u) \to +\infty$ as $u \to \infty$, so there is exactly one root $\tau > 0$, and $R = \infty$.

For $\varphi(u) = 1 + u + \sum_{k\ge2}u^k/k^3$ the radius is $R = 1$ and $g(u) = -1 + \sum_{k\ge2}(k-1)u^k/k^3$ is increasing on $[0, 1]$ with
$$g(1) = -1 + \sum_{k\ge2}\Bigl(\frac1{k^2} - \frac1{k^3}\Bigr) = -1 + (\zeta(2) - 1) - (\zeta(3) - 1) = \zeta(2) - \zeta(3) - 1 = -0.557.$$
So $g < 0$ on $(0, 1]$ and there is no $\tau$ inside the disc of convergence. The singularity of $y$ is then of the type of $\varphi$ at $u = 1$ and not a square root, and the law does not apply.

**Exercise 9.3-4.** Idea: Lagrange inversion for both $y$ and $v$, then compare constants.

By Lagrange inversion (Theorem P3.9.11), $y_n = \frac1n[u^{n-1}](1+u^3)^n$. For $n = 3k+1$, $[u^{3k}](1+u^3)^{3k+1} = \binom{3k+1}{k}$, so $y_{3k+1} = \binom{3k+1}{k}/(3k+1) = \binom{3k}{k}/(2k+1)$ since $\binom{3k+1}{k} = \binom{3k}{k}\frac{3k+1}{2k+1}$. If $n \not\equiv 1 \pmod 3$ then $n - 1$ is not a multiple of $3$ and the coefficient is zero.

Since $y_n = 0$ unless $n \equiv 1 \pmod 3$, write $y = z\bigl(1 + v(z^3)\bigr)$ with $v(x) = \sum_{k \ge 1}y_{3k+1}x^k$. Then $y^3 = z^3(1 + v)^3$, and $y = z(1 + y^3)$ becomes $1 + v = 1 + z^3(1 + v)^3$, that is $v = x(1+v)^3$ with $x = z^3$. This is the tree equation with $\varphi(u) = (1+u)^3$, which satisfies (H1), and $v_k = y_{3k+1}$. Here $\tau\varphi'(\tau) = \varphi(\tau)$ reads $3\tau = 1 + \tau$, so $\tau = \frac12$, $\varphi(\tau) = \frac{27}8$, $\rho = \frac4{27}$ and $\varphi''(\tau) = 6(1+\tau) = 9$. The law gives
$$y_{3k+1} \sim \sqrt{\frac{27/8}{18\pi}}\Bigl(\frac{27}4\Bigr)^kk^{-3/2} = \frac{\sqrt3}{4\sqrt\pi}\Bigl(\frac{27}4\Bigr)^kk^{-3/2},$$
and the ratio of exact to formula is $0.9205$ at $k = 7$ and $0.9558$ at $k = 13$.

For $y$ itself $\varphi = 1 + u^3$ has $\tau^3 = \frac12$, $\varphi(\tau) = \frac32$, $\rho = \tau/\varphi(\tau) = 0.529134$ with $\rho^3 = \frac4{27}$, and the formula would give $\frac3{4\sqrt\pi}\,(27/4)^k\,n^{-3/2}$ at $n = 3k+1$, which is $\frac{\sqrt3}{12\sqrt\pi}(27/4)^kk^{-3/2}$ to leading order, one third of the truth. The truth is three times as large because $\varphi$ is periodic: $y(\omega z) = \omega y(z)$ for $\omega = e^{2\pi i/3}$, so $y$ has three singularities of equal modulus at $\rho\omega^j$, and on the residue class $n \equiv 1$ their three contributions add up to three times one of them. The ratios of exact to formula at $n = 22$ and $n = 40$ are $2.961$ and $2.978$, tending to $3$.

**Exercise 9.3-5.** Idea: every node of a subtree of the root is one level deeper in the whole tree, which gives a linear equation for the generating function of the total path length.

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
which tends to infinity like $2\ln n$. At $n = 1000$ the exact value is $10.985913$. The first three terms $2\ln n + 2\gamma - 4$ give $10.969942$, and adding the term of order $1/n$, $(2\ln n + 2\gamma + 1)/n = 0.015970$, gives $10.985912$, within $10^{-6}$ of the exact value.

**Exercise 9.3-8.** Idea: in the variable $u$ the map $G \mapsto z/(1 - G)$ is a linear fractional map, and the claimed formula is closed under it.

The substitution. The plane-tree series $y = \sum_nC_{n-1}z^n$ satisfies $y = z/(1 - y)$, so $y^2 = y - z$, and $u = y/(1 - y) = y^2/z = \sum_{m \ge 1}C_mz^m$. Then $y = u/(1+u)$ and $z = y(1 - y) = u/(1+u)^2$. Also $1 - 4z = \bigl((1+u)^2 - 4u\bigr)/(1+u)^2 = \bigl((1-u)/(1+u)\bigr)^2$, and both $\sqrt{1-4z}$ and $(1-u)/(1+u)$ have constant term $1$, so $(1-u)/(1+u) = \sqrt{1-4z}$.

The induction. For $h = 0$ the formula gives $u(1 - 1)/\cdots = 0 = G_0$. If it holds for $h$, then
$$1 - G_h = \frac{(1+u)(1 - u^{h+1}) - u(1 - u^h)}{(1+u)(1 - u^{h+1})} = \frac{1 - u^{h+2}}{(1+u)(1 - u^{h+1})},$$
since the numerator is $1 + u - u^{h+1} - u^{h+2} - u + u^{h+1}$. So
$$G_{h+1} = \frac{z}{1 - G_h} = \frac{u}{(1+u)^2}\cdot\frac{(1+u)(1 - u^{h+1})}{1 - u^{h+2}} = \frac{u(1 - u^{h+1})}{(1+u)(1 - u^{h+2})},$$
which is the formula for $h + 1$.

The total height. Since $u = z + O(z^2)$, the power $u^h$ starts at $z^h$, so $G_h \to u/(1+u) = y$ coefficientwise, and
$$y - G_h = \frac u{1+u}\Bigl(1 - \frac{1 - u^h}{1 - u^{h+1}}\Bigr) = \frac u{1+u}\cdot\frac{u^h(1 - u)}{1 - u^{h+1}} = \frac{1-u}{1+u}\cdot\frac{u^{h+1}}{1 - u^{h+1}}.$$
The coefficient of $z^n$ in $y - G_h$ is the number of plane trees with $n$ nodes and height at least $h$, and the height of a tree is the number of $h \ge 1$ with height at least $h$. Summing over $h \ge 1$ and writing $m = h + 1$,
$$\sum_nC_{n-1}\mathrm{E}H_nz^n = \frac{1-u}{1+u}\sum_{m \ge 2}\frac{u^m}{1 - u^m} = \frac{1-u}{1+u}\sum_{m \ge 2}\sum_{j \ge 1}u^{mj} = \frac{1-u}{1+u}\sum_{k \ge 2}\bigl(d(k) - 1\bigr)u^k,$$
because $u^k$ arises once for each divisor $m \ge 2$ of $k$, and there are $d(k) - 1$ of them.

The check. With $u = z + 2z^2 + 5z^3 + 14z^4 + 42z^5 + \cdots$ and $d(k) - 1 = 1, 1, 2, 1, 3$ for $k = 2, \dots, 6$, the sum is $u^2 + u^3 + 2u^4 + u^5 + 3u^6 + \cdots = z^2 + 5z^3 + 22z^4 + 92z^5 + 376z^6 + \cdots$, and multiplying by $\sqrt{1-4z} = 1 - 2z - 2z^2 - 4z^3 - 10z^4 - \cdots$ gives
$$z^2 + 3z^3 + 10z^4 + 34z^5 + 118z^6 + \cdots.$$
For instance $n = 3$: the path has height $2$ and the root with two leaves has height $1$, total $3$. For $n = 4$ the five trees have heights $3, 2, 2, 2, 1$, total $10$.

**Exercise 9.3-9.** Idea: the singular expansion of $y$ has only half-integer powers as singular terms, so the coefficient has an expansion in powers of $1/n$ and the ratio of consecutive terms follows from it.

Near $z = \rho$ write $y = \tau - a\sqrt{1-z/\rho} + b(1-z/\rho) + c_3(1-z/\rho)^{3/2} + \cdots$ (Steps 1 to 6 of the proof give the expansion to any order, since $y$ is an analytic function of $\sqrt{1-z/\rho}$). The integer powers are analytic and contribute nothing, and by the expansion corollary $y_n = \rho^{-n}n^{-3/2}K(1 + c/n + O(n^{-2}))$ for some constants $K$ and $c$. Then
$$\frac{y_{n+1}}{y_n} = \rho^{-1}\Bigl(\frac{n}{n+1}\Bigr)^{3/2}\frac{1 + c/(n+1) + O(n^{-2})}{1 + c/n + O(n^{-2})} = \rho^{-1}\Bigl(1 - \frac3{2n} + O(n^{-2})\Bigr),$$
since $(n/(n+1))^{3/2} = 1 - \frac3{2n} + O(n^{-2})$ and the ratio of the last two factors is $1 + O(n^{-2})$. For binary trees $C_{n+1}/C_n = 4(2n+1)/(2n+4)$, so that $\frac14C_{n+1}/C_n = 0.875$ at $n = 10$ against $1 - \frac3{20} = 0.85$, and $0.985294$ at $n = 100$ against $0.985$. The differences are $0.025$ and $2.9\cdot10^{-4}$, of order $3/n^2$.

**Exercise 9.3-10.** Idea: expand both sides of $Te^{-T} = zA(z)$ to third order in $\varepsilon = 1 - T$ and solve for $\varepsilon$ as a series in $\sqrt w$; the coefficient of $w^{3/2}$ in $-\frac12\varepsilon^2$ is then $ab = a^3/3$.

The expansion. Write $s = \sqrt w$. As in the proof sketch, $Te^{-T} = e^{-1}(1 - \varepsilon)e^{\varepsilon} = e^{-1}\bigl(1 - \frac12\varepsilon^2 - \frac13\varepsilon^3 + O(\varepsilon^4)\bigr)$, since $(1 - \varepsilon)(1 + \varepsilon + \frac12\varepsilon^2 + \frac16\varepsilon^3) = 1 - \frac12\varepsilon^2 - \frac13\varepsilon^3 + O(\varepsilon^4)$. The right side $zA(z)$ is analytic at $\rho$, equal to $e^{-1}$ there, and its logarithmic derivative in $w$ at $w = 0$ is $-\rho\bigl(\frac1\rho + \frac{A'(\rho)}{A(\rho)}\bigr) = -\kappa$, so $zA(z) = e^{-1}\bigl(1 - \kappa w + O(w^2)\bigr)$. As in Steps 1 to 6 of the proof of the square-root law, $\varepsilon$ is an analytic function of $s$ near $0$ with $\varepsilon = as + \beta s^2 + O(s^3)$ and $a > 0$. Then $\varepsilon^2 = a^2s^2 + 2a\beta s^3 + O(s^4)$ and $\varepsilon^3 = a^3s^3 + O(s^4)$, and the equation $\frac12\varepsilon^2 + \frac13\varepsilon^3 + O(\varepsilon^4) = \kappa s^2 + O(s^4)$ gives, at $s^2$ and $s^3$,
$$\tfrac12a^2 = \kappa,\qquad a\beta + \tfrac13a^3 = 0.$$
So $a = \sqrt{2\kappa}$ and $\beta = -a^2/3$, and $T = 1 - \varepsilon = 1 - a\sqrt w + bw + O(|w|^{3/2})$ with $b = -\beta = a^2/3$.

The constants. The term $-a\sqrt w$ has the coefficients $-a\rho^{-n}\binom{n-3/2}{n} \sim -a\rho^{-n}n^{-3/2}/\Gamma(-\frac12) = \frac{a}{2\sqrt\pi}\rho^{-n}n^{-3/2}$, which gives $C = a/(2\sqrt\pi)$. For the free trees $T - \frac12T^2 = \frac12 - \frac12\varepsilon^2$, and with $\varepsilon = as - bs^2 + O(s^3)$,
$$-\tfrac12\varepsilon^2 = -\tfrac12a^2w + ab\,w^{3/2} + O(w^2),\qquad ab = \frac{a^3}3.$$
The term $\frac12T(z^2)$ is analytic for $|z| < \sqrt\rho$, so its coefficients are $O(r^{-n})$ for some $r > \rho$. The constant and $w$ are polynomials, the remainder transfers to $O(\rho^{-n}n^{-3})$, and $\Gamma(-\frac32) = \frac43\sqrt\pi$ gives
$$F_n \sim \frac{a^3}3\cdot\frac{3}{4\sqrt\pi}\rho^{-n}n^{-5/2},\qquad D = \frac{a^3}{4\sqrt\pi} = \frac{(2\sqrt\pi C)^3}{4\sqrt\pi} = 2\pi C^3.$$

The check. The recurrence $nT_{n+1} = \sum_{k=1}^n\bigl(\sum_{d \mid k}dT_d\bigr)T_{n-k+1}$, which comes from differentiating the functional equation, gives $T_1, \dots, T_{11} = 1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842$, and the formula for $F$ gives $F_1, \dots, F_{11} = 1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235$. Solving $\rho A(\rho) = 1/e$ with the series of $T$ gives $\rho = 0.338321857$, $\kappa = 1 + \rho A'(\rho)/A(\rho)$, $C = 0.439924013$ and $D = 0.534949606$. The ratios of exact to formula are $1.00106$ for $T_{100}$ and $1.00955$ for $F_{100}$, and $1.00025$ and $1.00230$ at $n = 400$; the errors fall like $1/n$, as the next terms of the expansions predict.
