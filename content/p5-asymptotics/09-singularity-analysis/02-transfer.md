---
title: Delta-domains and transfer theorems
follows: "5.2.2"
sources: [FlSe09, Knu98, GrKn90]
reads_with: [FlSe09:B.2, FlSe09:B.3]
requires: [P3, P5.4, P5.7, P5.8]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Delta-domains and transfer theorems

### Statement

Darboux's method asks for smooth boundary values and pays for fractional smoothness in powers of $n$. It also needs the function to be of the product form $(1-z)^{-\alpha}G(z)$ with $G$ analytic. Both restrictions can be removed if more is known about $f$ inside the disc. When $f$ is analytic in a slightly larger region that omits only a sector at $z = 1$, the size of $f$ near $1$ alone determines the size of its coefficients, and no smoothness on the circle is needed. The region has the shape of a disc with an indentation.

**Definition P5.9.20 (Delta-domain).** For $0 < \varphi < \pi/2$ and $\eta > 0$ let
$$\Delta(\varphi, \eta) = \bigl\{z : |z| < 1 + \eta,\ z \ne 1,\ |\arg(z - 1)| > \varphi\bigr\}.$$
A function $f$ is Delta-analytic if it is analytic in $\Delta(\varphi, \eta)$ for some such $\varphi$ and $\eta$.

Node: none · Lean: no statement in the project (not yet stated).

The domain is the disc of radius $1 + \eta$ with a closed sector of half-angle $\varphi$ removed, with its vertex at $1$ and opening towards the right. It contains the whole open unit disc, and the only point of the unit circle that it omits is $1$.

**Example P5.9.21.** The functions $(1-z)^{-\alpha}$ for real $\alpha$ and $L(z) = \ln\frac1{1-z} = -\operatorname{Log}(1-z)$ are analytic in the plane with the ray $[1, \infty)$ removed, and the domain $\Delta(\varphi, \eta)$ meets this ray in no point: a real $z > 1$ has $\arg(z-1) = 0$ and a real $z < 1$ has $\arg(z - 1) = \pi$. So they are Delta-analytic for every $\varphi$ and $\eta$. The same holds for the function $2(1 - \sqrt{1-z})/z$, which has the value $1$ at the removable singularity $z = 0$ and equals $C(z/4)$ for the generating function $C$ of the Catalan numbers.

**Example P5.9.22.** The function $1/(1 - z^2)$ is not Delta-analytic, because it has a pole at $-1$ and $-1$ lies in $\Delta(\varphi, \eta)$ for every choice of the parameters. The same is true of $(1-z)^{-1/2}/(1 + z^2)$, whose poles at $\pm i$ lie on the unit circle. For these functions the coefficients can only be found by treating each singularity on the circle in turn, as in Theorem P5.9.13.

When the dominant singularity is at $\rho$ instead of $1$, replace $f(z)$ by $f(\rho z)$: the coefficients get multiplied by $\rho^n$. On a Delta-domain write $L(z) = \ln\frac1{1-z}$. Near $z = 1$ the real part of $L$ is $\ln\frac1{|1-z|}$ and is large, so $L^\beta$ has an unambiguous meaning there as a principal power.

**Theorem P5.9.23 (transfer).** Let $f$ be analytic in $\Delta(\varphi, \eta)$, let $\alpha$ and $\beta$ be real numbers, and write $f_n = [z^n]f$.

1. If $f(z) = O\bigl(|1-z|^{-\alpha}|L(z)|^\beta\bigr)$ as $z \to 1$ in $\Delta(\varphi, \eta)$, then $f_n = O\bigl(n^{\alpha-1}(\ln n)^\beta\bigr)$.
2. If $f(z) = o\bigl(|1-z|^{-\alpha}|L(z)|^\beta\bigr)$ as $z \to 1$ in $\Delta(\varphi, \eta)$, then $f_n = o\bigl(n^{\alpha-1}(\ln n)^\beta\bigr)$.
3. If $f(z)\,(1-z)^\alpha L(z)^{-\beta} \to c$ as $z \to 1$ in $\Delta(\varphi, \eta)$, then
$$\frac{f_n}{n^{\alpha-1}(\ln n)^\beta} \to \frac{c}{\Gamma(\alpha)},$$
where $1/\Gamma(\alpha) = 0$ for $\alpha \in \{0, -1, -2, \dots\}$. In particular $f_n \sim c\,n^{\alpha-1}(\ln n)^\beta/\Gamma(\alpha)$ when $c \ne 0$ and $\alpha$ is not a non-positive integer.

Node: none · Lean: not yet stated

The conditions are about $z \to 1$ inside the whole domain $\Delta(\varphi, \eta)$, with the same $\varphi$ as in the analyticity hypothesis, and not only along the real axis. A statement along the axis does not control the sector. The theorem puts no bound on $f$ away from $1$ beyond analyticity, and it ignores everything about $f$ on the circle except at $z = 1$.

**Corollary P5.9.24 (expansions).** Let $f$ be Delta-analytic, let $\alpha_0, \dots, \alpha_{m-1}$ and $\gamma$ be real numbers and $c_0, \dots, c_{m-1}$ complex numbers, and suppose that
$$f(z) = \sum_{k=0}^{m-1}c_k(1-z)^{-\alpha_k} + O\bigl(|1-z|^{-\gamma}\bigr)\qquad(z \to 1\text{ in the domain}).$$
Then $f_n = \sum_{k=0}^{m-1}c_k\binom{n+\alpha_k-1}{n} + O\bigl(n^{\gamma-1}\bigr)$.

Node: none · Lean: not yet stated

Together with the expansion of $\binom{n+\alpha-1}{n}$ in Theorem P5.9.7 this turns every local expansion of $f$ at $1$ into an expansion of $f_n$.

**Example P5.9.25.** Take $f(z) = 1/\bigl(1 + \sqrt{1-z}\bigr)$. Since $\operatorname{Re}\sqrt{1-z} > 0$ on the domain, the denominator does not vanish, and $f$ is Delta-analytic. Near $z = 1$ the geometric series gives $f(z) = 1 - (1-z)^{1/2} + (1-z) + O(|1-z|^{3/2})$. The terms $1$ and $1 - z$ are polynomials and contribute nothing to $f_n$ for $n \ge 2$, so the Corollary with $\gamma = -\frac32$ gives $f_n = -\binom{n-3/2}{n} + O(n^{-5/2})$, which in the form of Theorem P5.9.7 reads
$$f_n = -\frac{n^{-3/2}}{\Gamma(-\frac12)}\bigl(1 + O(n^{-1})\bigr) + O\bigl(n^{-5/2}\bigr) = \frac{1}{2\sqrt\pi}\,n^{-3/2}\bigl(1 + O(n^{-1})\bigr).$$
The ratio of the exact coefficient to $n^{-3/2}/(2\sqrt\pi)$ is $0.8978$, $0.98886$, $0.998876$ and $0.999625$ at $n = 10$, $100$, $1000$ and $3000$.

The singular term $(1-z)^{-\alpha}$ may carry logarithms, and these are where the contour method goes beyond Darboux's method. They have an exact source, a differentiation with respect to $\alpha$.

**Lemma P5.9.26 (a logarithmic derivative).** For real $\alpha$ and $n \ge 1$,
$$[z^n]\,(1-z)^{-\alpha}L(z) = \binom{n+\alpha-1}{n}\sum_{k=0}^{n-1}\frac1{\alpha+k}\qquad(\alpha \notin \{0, -1, \dots, -(n-1)\}).$$

Node: none · Lean: not yet stated

**Example P5.9.27.** For $\alpha = 2$ the lemma gives $[z^n]\,L(z)/(1-z)^2 = (n+1)(H_{n+1} - 1)$, with the harmonic numbers $H_m = 1 + \frac12 + \cdots + \frac1m$. At $n = 2$ this is $3\cdot\frac56 = \frac52$, and indeed $L(z)(1-z)^{-2} = (z + \frac12z^2 + \cdots)(1 + 2z + \cdots)$ has the coefficient $\frac12 + 2$ at $z^2$. The transfer theorem with $\alpha = 2$, $\beta = 1$, $c = 1$ gives $n\ln n$ as the leading term. The ratio of the exact coefficient to $n\ln n$ is $0.965$ at $n = 10$, $0.940$ at $n = 1000$ and $0.969$ at $n = 10^6$, and slowly tends to $1$, while the ratio to $n(\ln n + \gamma - 1)$ is $1.0136$ at $n = 100$, $1.0012$ at $n = 1000$ and $1.0000011$ at $n = 10^6$.

**Example P5.9.28.** For $\alpha = \frac12$ one has $\sum_{k<n}\frac1{k+1/2} = 2H_{2n} - H_n$, and $H_m = \ln m + \gamma + O(1/m)$ gives $[z^n](1-z)^{-1/2}L(z) = \frac{n^{-1/2}}{\sqrt\pi}\bigl(\ln n + \gamma + 2\ln2 + O(1/n)\bigr)\bigl(1 + O(1/n)\bigr)$. The leading term $\ln n\,n^{-1/2}/\sqrt\pi$ is what part 3 of the transfer theorem says. The second term is smaller by only the factor $1/\ln n$, which explains why the ratio of the exact coefficient to the leading term is as slow as $1.83$, $1.42$, $1.28$ at $n = 10$, $100$, $1000$, while the ratio to the form with $\ln n + \gamma + 2\ln2$ is $0.9877$, $0.99875$, $0.999875$.

A transfer is only as good as its hypotheses allow. The $O$-statement does not upgrade to an equivalence, as the following function shows.

**Example P5.9.29.** The function $f(z) = (1-z)^{-1/2}\cos L(z)$ is Delta-analytic, and $|\cos L| \le \cosh\operatorname{Im}L \le \cosh\pi$ because $|\operatorname{Im}L| = |\arg(1-z)| < \pi$ on the domain. So $f = O(|1-z|^{-1/2})$ and part 1 gives $f_n = O(n^{-1/2})$. But $\cos L = \frac12\bigl((1-z)^{i} + (1-z)^{-i}\bigr)$, so $f_n = \operatorname{Re}\bigl(\Gamma(n + \frac12 + i)/(\Gamma(\frac12 + i)\,n!)\bigr)$, and the numbers $\sqrt n\,f_n$ at $n = 10, 50, 100, 300, 1000, 3000, 10^4, 3\cdot10^4, 10^5$ are $-1.79$, $0.29$, $1.43$, $1.78$, $-0.02$, $-1.72$, $-1.42$, $0.51$, $1.91$. They oscillate with $\ln n$ and have no limit, so $f_n$ is not asymptotic to any multiple of $n^{-1/2}$, although the bound is attained.

The theorem is compatible with the elementary operations on functions that are asymptotic to their singular parts.

**Proposition P5.9.30 (closure).** Let $f$ and $g$ be Delta-analytic. Then $f + g$, $fg$ and $f'$ are Delta-analytic. If $f(z) = O\bigl(|1-z|^{-\alpha}\bigr)$ and $g(z) = O\bigl(|1-z|^{-\gamma}\bigr)$ as $z \to 1$ in the domain, then $fg = O\bigl(|1-z|^{-\alpha-\gamma}\bigr)$. If $f$ is analytic in $\Delta(\varphi, \eta)$ with $\eta < 1$ and $f(z) = O\bigl(|1-z|^{-\alpha}\bigr)$ as $z \to 1$ in $\Delta(\varphi, \eta)$, then for all $\varphi' > \varphi$ and $\eta' < \eta$ one has $f'(z) = O\bigl(|1-z|^{-\alpha-1}\bigr)$ as $z \to 1$ in $\Delta(\varphi', \eta')$.

Node: none · Lean: not yet stated

**Example P5.9.31.** The function $f(z) = 1/(1+\sqrt{1-z})$ above has $f'(z) = \frac12(1-z)^{-1/2}\bigl(1 + \sqrt{1-z}\bigr)^{-2}$, which is Delta-analytic and satisfies $f'(z) \to \frac12(1-z)^{-1/2}$ in the sense that $f'(z)(1-z)^{1/2} \to \frac12$. Part 3 gives $[z^n]f' \sim \frac12n^{-1/2}/\sqrt\pi$. These coefficients are $(n+1)f_{n+1}$, and the estimate $f_n \sim n^{-3/2}/(2\sqrt\pi)$ gives the same value.

**Example P5.9.32.** The function $(1-z)^{-1/2}(2-z)^{-1}$ is the product of two Delta-analytic functions, because the pole of $(2-z)^{-1}$ at $2$ lies outside $\Delta(\varphi, \eta)$ when $\eta < 1$. Writing $w = 1 - z$ it is $w^{-1/2}(1 + w)^{-1} = w^{-1/2} - w^{1/2} + w^{3/2} + O(w^{5/2})$, so the Corollary with $\gamma = -\frac52$ gives $f_n = \binom{n-1/2}{n} - \binom{n-3/2}{n} + \binom{n-5/2}{n} + O(n^{-7/2})$. At $n = 10$, $50$ and $100$ the error times $n^{7/2}$ is $3.03$, $1.25$ and $1.15$.

### Proof

The proof of the transfer theorem is a computation with Cauchy's coefficient integral on a contour that runs into the indentation of the Delta-domain and passes at distance about $1/n$ from the singularity.

*Proof of the lemma on the logarithmic derivative.* For $|z| < 1$ the series $\sum_n\binom{n+\alpha-1}{n}z^n$ converges for every real $\alpha$, locally uniformly in $\alpha$, since for $|z| \le r < 1$ and $|\alpha| \le A$ the terms are at most $\binom{n+A-1}{n}r^n$, which is summable. Differentiate $(1-z)^{-\alpha} = \exp(-\alpha\operatorname{Log}(1-z))$ with respect to $\alpha$: the derivative is $-\operatorname{Log}(1-z)\,(1-z)^{-\alpha} = L(z)(1-z)^{-\alpha}$. By the Cauchy coefficient formula on $|z| = r$ the $n$th coefficient is an integral over a compact set of a function that is analytic in $\alpha$, so the derivative with respect to $\alpha$ passes under the integral sign, and
$$[z^n]\,(1-z)^{-\alpha}L(z) = \frac{\partial}{\partial\alpha}\,\frac{\alpha(\alpha+1)\cdots(\alpha+n-1)}{n!}.$$
The logarithmic derivative of the product is $\sum_{k<n}1/(\alpha+k)$, and so the derivative of the product is the product times the sum, provided no factor vanishes. $\square$

*Proof of the transfer theorem.* A function analytic in $\Delta(\varphi, \eta)$ is analytic in every $\Delta(\varphi, \eta')$ with $\eta' < \eta$, and the hypotheses only concern $z$ near $1$, so it may be assumed that $\eta \le 1$. Fix $\theta_0$ with $\varphi < \theta_0 < \pi/2$, put $R = 1 + \eta/2 \le \frac32$, and for $n \ge 2$ put $v = 1 - 1/n$. For a real $p$ and $0 < \theta < \pi/2$ write $S(p, \theta) = \{p + w : w \ne 0,\ |\arg w| < \theta\}$ for the open sector with vertex $p$ and half-angle $\theta$, and $\bar S(p, \theta)$ for its closure. Two facts about these sectors are used. First, $S(p, \theta) + s \subset S(p, \theta)$ for $s \ge 0$, because adding a positive real number to a nonzero $w$ with $|\arg w| < \theta$ gives a number of argument between $0$ and $\arg w$; so $\bar S(p', \theta') \subset S(p, \theta)$ when $p < p'$ and $\theta' < \theta$. Second, if $p > 0$ then $\mu\bar S(p, \theta) \subset \bar S(p, \theta)$ for $\mu \ge 1$, because $\mu w - p = \mu(w - p) + (\mu - 1)p$.

The two rays $v + se^{\pm i\theta_0}$, $s \ge 0$, bound $S(v, \theta_0)$. Each meets the circle $|z| = R$ in exactly one point, since $|v + se^{i\theta_0}|^2$ is a quadratic in $s$ with value $v^2 < R^2$ at $s = 0$; call these points $Re^{\pm i\theta_1}$ with $0 < \theta_1 < \pi$. Let $C_n$ be the closed path that runs along $|z| = R$ counterclockwise from $Re^{i\theta_1}$ through $-R$ to $Re^{-i\theta_1}$, then along the lower ray in to $v$, then along the upper ray out to $Re^{i\theta_1}$. Its points satisfy $|z| \le R$ and $z \notin S(v, \theta_0)$. By the first fact $S(v, \theta_0) \supset S(1, \theta_0) \cup \{1\}$, so every point of $C_n$ has $z \ne 1$ and $|\arg(z - 1)| \ge \theta_0$.

The integral of $f(z)z^{-n-1}$ along $C_n$ is $2\pi i f_n$. To see this choose $v < v' < 1$, $\varphi < \theta' < \theta_0$ and $R < R' < 1 + \eta$, and let $U = \{|z| < R'\} \setminus \bar S(v', \theta')$. This open set contains $C_n$, because $\bar S(v', \theta') \subset S(v, \theta_0)$ by the first fact, and $U \subset \Delta(\varphi, \eta)$, because $\bar S(v', \theta') \supset \bar S(1, \theta') \supset \bar S(1, \varphi)$. It is star-shaped about $0$: $0 \notin \bar S(v', \theta')$, and if $w \in U$ and $0 < \lambda \le 1$ had $\lambda w \in \bar S(v', \theta')$, the second fact would put $w$ there too. Theorem P5.7.85 holds for a star-shaped open set with the same proof: for $z \in U$ and $h$ so small that the disc of radius $|h|$ about $z$ lies in $U$, the triangle with vertices $0$, $z$, $z + h$ is the union of segments from $0$ to points of $[z, z + h]$ and so lies in $U$, Goursat's Theorem P5.7.82 applies to it, and $F(z) = \int_{[0, z]}g$ is a primitive of a holomorphic $g$ on $U$. Now $P_n(z) = \sum_{k \le n}f_kz^k$ agrees with $f$ to order $n$ at $0$, so $(f - P_n)z^{-n-1}$ has a removable singularity at $0$ and is holomorphic on $U$; its integral along $C_n$ is $0$. For $k < n$ the function $z^{k-n-1}$ has the primitive $z^{k-n}/(k - n)$ on $\mathbb C \setminus \{0\}$, so its integral is $0$ by Theorem P5.7.79. Finally $C_n$ meets the ray $\{-s : s > 0\}$ only at $-R$, since the rays from $v$ stay in $\operatorname{Re}z \ge v > 0$, and there it runs downward, so Lemma P5.8.51 gives $\oint_{C_n}dz/z = 2\pi i$. Hence
$$f_n = \frac1{2\pi i}\oint_{C_n}f(z)\,z^{-n-1}\,dz.$$

On the rays put $u = n(z - 1)$, so that $u = -1 + te^{\pm i\theta_0}$ with $t = ns \ge 0$, $|dz| = dt/n$ and $|1 - z| = |u|/n$. Three estimates hold on the rays with constants that depend only on $\theta_0$.

- Size of $u$: $|u| \le 1 + t$, and $|u| \ge \frac13\sin\theta_0\,(1 + t)$. Indeed $|u| \ge \sin\theta_0$, the distance from $0$ to the line through $-1$ in the direction $e^{i\theta_0}$, which settles $t \le 2$, and $|u| \ge t - 1 \ge \frac13(1 + t)$ for $t \ge 2$.
- Size of $z^{-n-1}$: with $\kappa = \frac13\ln 4$, $c = \kappa\cos\theta_0$ and $A = 8e^{\kappa}$, one has $|z|^{-n-1} \le Ae^{-ct}$. Indeed $|z| \ge \operatorname{Re}z = 1 + x/n$ with $x = t\cos\theta_0 - 1$. If $x \le 0$ then $|z| \ge 1 - 1/n$ and $|z|^{-n-1} \le (1 - 1/n)^{-n-1} \le 8$, the value at $n = 2$, while $e^{-ct} \ge e^{-\kappa}$. If $x > 0$ then $0 < x/n \le R - 1 < 3$, the concavity of $\ln$ gives $\ln(1 + y) \ge \kappa y$ on $[0, 3]$, and $|z|^{-n-1} \le |z|^{-n} \le e^{-\kappa x} = e^{\kappa}e^{-ct}$.
- Size of $L$: let $0 < \delta \le \frac12$ and $|1 - z| < \delta$. Then $|\operatorname{Im}L| < \pi$ and $\operatorname{Re}L = \ln n - \ln|u| \ge \ln 2$. From the first estimate $\operatorname{Re}L \le \ln n + \ln(3/\sin\theta_0)$, so $|L| \le K_1\ln n$ with $K_1 = 1 + (\ln(3/\sin\theta_0) + \pi)/\ln 2$. In the other direction, if $1 + t \le \sqrt n$ then $\operatorname{Re}L \ge \frac12\ln n$, and if $1 + t > \sqrt n$ then $\ln n < 2\ln(1 + t) < 2(1 + t)$ while $|L| \ge \ln 2$; in both cases $\ln n \le (2/\ln 2)(1 + t)|L|$. So for every real $\beta$, with $K = \max\bigl(K_1^{\beta}, (2/\ln 2)^{|\beta|}\bigr)$, which does not depend on $\delta$,
$$|L(z)|^\beta \le K(\ln n)^\beta(1 + t)^{|\beta|}.$$

Similarly $|1 - z|^{-\alpha} = n^\alpha|u|^{-\alpha} \le Bn^\alpha(1 + t)^{-\alpha}$ with $B = (3/\sin\theta_0)^{\max(\alpha, 0)}$.

Now take part 1. By hypothesis there are $C$ and $\delta \in (0, \frac12]$ with $|f(z)| \le C|1 - z|^{-\alpha}|L(z)|^\beta$ for $z \in \Delta(\varphi, \eta)$ and $|z - 1| < \delta$. The points of the rays with $|z - 1| < \delta$ contribute at most
$$\frac{2}{2\pi}\int_0^\infty CBn^\alpha(1 + t)^{-\alpha}K(\ln n)^\beta(1 + t)^{|\beta|}Ae^{-ct}\,\frac{dt}n = \frac{ABCK}{\pi}\,I\,n^{\alpha-1}(\ln n)^\beta,\qquad I = \int_0^\infty(1 + t)^{|\beta|-\alpha}e^{-ct}\,dt,$$
and $I$ is finite for all real $\alpha$ and $\beta$. The remaining points of $C_n$ lie in the compact set $\{|z| \le R,\ |z - 1| \ge \delta,\ |\arg(z - 1)| \ge \theta_0\}$, which is contained in $\Delta(\varphi, \eta)$, so $|f| \le M$ there for one constant $M$. On the rays these points have $1 + t \ge |u| \ge \delta n$, so $|z|^{-n-1} \le Ae^{c}e^{-c\delta n}$, on a length at most $2(R + 1) \le 5$; on the arc $|z|^{-n-1} = R^{-n-1}$, on a length at most $2\pi R$. These contributions are exponentially small, hence $O\bigl(n^{\alpha-1}(\ln n)^\beta\bigr)$, and part 1 follows.

For part 2, let $\varepsilon > 0$ and choose $\delta \le \frac12$ so that $|f(z)| \le \varepsilon|1 - z|^{-\alpha}|L(z)|^\beta$ for $|z - 1| < \delta$ in the domain. The same estimates with $C = \varepsilon$ give $|f_n| \le \varepsilon\,ABKI\pi^{-1}n^{\alpha-1}(\ln n)^\beta$ plus an exponentially small term, and $ABKI/\pi$ depends on $\alpha$, $\beta$ and $\theta_0$ but not on $\varepsilon$ or $\delta$. Hence $\limsup|f_n|/(n^{\alpha-1}(\ln n)^\beta) \le \varepsilon ABKI/\pi$ for every $\varepsilon > 0$.

For part 3, the hypothesis implies that of part 1, with some $C$ and some $\delta \le \frac12$. Let $\mathcal H$ be the path in the $u$-plane that comes in along $-1 + te^{-i\theta_0}$ from $t = \infty$ to $t = 0$ and goes out along $-1 + te^{i\theta_0}$; it does not meet $[0, \infty)$, so $-u$ is never real and $\le 0$ on it. The points of the rays with $|z - 1| < \delta$ correspond to the part $\mathcal H_n$ of $\mathcal H$ with $|u| < \delta n$, and their contribution, divided by $n^{\alpha-1}(\ln n)^\beta$, is
$$\frac1{2\pi i}\int_{\mathcal H_n}g_n(u)\,du,\qquad g_n(u) = \frac{f(1 + u/n)}{n^{\alpha}(\ln n)^{\beta}}\Bigl(1 + \frac un\Bigr)^{-n-1}.$$
For fixed $u \in \mathcal H$, as $n \to \infty$, $(1 + u/n)^{-n-1} \to e^{-u}$; $1 - z = -u/n$ gives $(1 - z)^{-\alpha} = n^{\alpha}(-u)^{-\alpha}$ with principal powers; and $L(z) = \ln n - \operatorname{Log}(-u)$ gives $L(z)^\beta = (\ln n)^\beta\bigl(L(z)/\ln n\bigr)^\beta$ with $L(z)/\ln n \to 1$. So $g_n(u) \to c(-u)^{-\alpha}e^{-u}$. By the estimates above, $|g_n(u)| \le ABCK(1 + t)^{|\beta|-\alpha}e^{-ct}$ on $\mathcal H_n$, which is integrable on $\mathcal H$, and $\mathcal H_n$ exhausts $\mathcal H$. Dominated convergence, together with the exponentially small bound for the rest of $C_n$, gives
$$\frac{f_n}{n^{\alpha-1}(\ln n)^\beta} \to c\,\mathcal K(\alpha),\qquad \mathcal K(\alpha) = \frac1{2\pi i}\int_{\mathcal H}(-u)^{-\alpha}e^{-u}\,du.$$
The number $\mathcal K(\alpha)$ depends on $\alpha$ only. To find it apply what has just been proved to $f(z) = (1-z)^{-\alpha}$, which is Delta-analytic and satisfies the hypothesis with $c = 1$ and $\beta = 0$: its coefficients satisfy $f_n \sim n^{\alpha-1}/\Gamma(\alpha)$ for $\alpha \notin \{0, -1, \dots\}$ by Theorem P5.9.7, and $f_n = 0$ for $n > -\alpha$ otherwise. Hence $\mathcal K(\alpha) = 1/\Gamma(\alpha)$ for every real $\alpha$, with $1/\Gamma = 0$ at the non-positive integers. $\square$

*Proof of the corollary.* The function $h(z) = f(z) - \sum_kc_k(1-z)^{-\alpha_k}$ is Delta-analytic, because each $(1-z)^{-\alpha_k}$ is, and $h = O(|1-z|^{-\gamma})$ by hypothesis. By part 1 with $\beta = 0$, $h_n = O(n^{\gamma-1})$, and the coefficients of $(1-z)^{-\alpha_k}$ are $\binom{n+\alpha_k-1}{n}$. $\square$

*Proof of the closure proposition.* If $f$ and $g$ are analytic in $\Delta(\varphi, \eta)$ and $\Delta(\varphi_1, \eta_1)$, both are analytic in $\Delta(\max(\varphi, \varphi_1), \min(\eta, \eta_1))$, where $f + g$ and $fg$ are analytic, and the bound for $fg$ is the product of the bounds. The derivative of an analytic function is analytic. For the bound let $\eta < 1$, $\varphi < \varphi' < \pi/2$ and $0 < \eta' < \eta$, and let $z \in \Delta(\varphi', \eta')$. The complement of $\Delta(\varphi, \eta)$ consists of the point $1$, the closed sector $S$ of half-angle $\varphi$ at $1$, and the points with $|w| \ge 1 + \eta$. The distance from $z$ to $S$ is $|z-1|\sin a$ if $a = |\arg(z-1)| - \varphi \le \pi/2$ and $|z - 1|$ otherwise, so it is at least $|z-1|\sin(\varphi' - \varphi)$; the distance to the outer circle is at least $\eta - \eta'$, and $|z - 1| \le 3$. So with $\kappa = \min\{\sin(\varphi' - \varphi),\,(\eta - \eta')/3,\,\frac13\}$ the circle $|w - z| = r$ with $r = \kappa|z-1|$ lies in $\Delta(\varphi, \eta)$. On it $(1 - \kappa)|z-1| \le |w - 1| \le (1 + \kappa)|z-1|$, so for $z$ near enough to $1$ the hypothesis gives $|f(w)| \le C'|z - 1|^{-\alpha}$, with $C'$ depending on $\alpha$ and $\kappa$. Cauchy's estimate, Theorem P5.8.11, gives $|f'(z)| \le r^{-1}\max|f(w)| \le C'\kappa^{-1}|z-1|^{-\alpha-1}$. $\square$

### Examples

**Example P5.9.33.** Take $f(z) = L(z)/(1-z)$, so that $f_n = H_n$. Part 3 with $\alpha = 1$, $\beta = 1$, $c = 1$ gives $H_n \sim \ln n$, with $\Gamma(1) = 1$. The ratio $H_n/\ln n$ is $1.126$ at $n = 100$ and $1.063$ at $n = 10^4$. It tends to $1$ only like $1 + \gamma/\ln n$, because $H_n = \ln n + \gamma + O(1/n)$; part 3 sees the logarithm and not the constant behind it.

**Example P5.9.34.** For $\alpha = 3$, $\beta = 2$ take $f = L(z)^2/(1-z)^3$. Part 3 with $c = 1$ and $\Gamma(3) = 2$ gives $f_n \sim \frac12n^2\ln^2n$. Exercise 5 gives the exact value $\binom{n+2}{2}(S_1^2 - S_2)$ with $S_1 = H_{n+2} - \frac32$ and $S_2 = H_{n+2}^{(2)} - \frac54$, so $S_1 = \ln n + \gamma - \frac32 + O(1/n)$ and $f_n = \frac12n^2\bigl(\ln^2 n + (2\gamma - 3)\ln n + O(1)\bigr)$: the correction is of relative size $(2\gamma - 3)/\ln n$, which is $-0.27$ at $n = 1000$. For a finite sum $\sum_kc_k(1-z)^{-\alpha_k}L^{\beta_k}$ the first term of $f_n$ comes from the term with the largest $\alpha_k$ and, among those, the largest $\beta_k$, provided $1/\Gamma(\alpha_k)$ is not $0$.

**Example P5.9.35.** The function $f(z) = (1-z)^{1/2}L(z)$ is Delta-analytic with $\alpha = -\frac12$, $\beta = 1$ and $c = 1$. Part 3 gives $f_n \sim -\frac{1}{2\sqrt\pi}\,n^{-3/2}\ln n$. The lemma gives the exact value: for $\alpha = -\frac12$, $f_n = \binom{n-3/2}{n}\bigl(-2 + \sum_{k=1}^{n-1}\frac1{k-1/2}\bigr)$, and the ratio of this to the leading term is $0.976$, $0.994$ and $0.9958$ at $n = 10$, $100$ and $5000$. The ratio approaches $1$ like $1 - 0.0365/\ln n$, because $\sum_{k=1}^{n-1}\frac1{k-1/2} - 2 = \ln n + \gamma + 2\ln2 - 2 + O(1/n)$ and $\gamma + 2\ln 2 - 2 = -0.0365\ldots$.

**Example P5.9.36.** Take $f(z) = 1/\bigl((1-z)(1 + L(z))\bigr)$. The factor $1 + L$ vanishes only where $1 - z = e$, that is at $z = 1 - e = -1.718\ldots$, so $f$ is Delta-analytic in $\Delta(\varphi, \eta)$ for $\eta < 0.7$. Since $L/(1+L) \to 1$, part 3 with $\alpha = 1$, $\beta = -1$ gives $f_n \sim 1/\ln n$. The convergence is slow: $f_n\ln n$ is $0.52$, $0.71$, $0.79$, $0.82$ at $n = 10$, $100$, $1000$ and $3000$. Darboux's method does not apply, since $L/(1 + L)$ has no expansion in powers of $1 - z$.

### Exercises

1. [10] Decide which of the functions $\sqrt{1-z}$, $1/(1+z)$, $1/(2-z)$, $\ln\frac1{1-z}$ and $\exp\bigl(1/(1-z)\bigr)$ are Delta-analytic, and say for the others which hypothesis fails.
2. [M18] Show that $f(z) = e^{-\sqrt{1-z}}$ is Delta-analytic and that $f_n = \frac{n^{-3/2}}{2\sqrt\pi}\bigl(1 + \frac1{8n} + O(n^{-2})\bigr)$. Compare with the exact coefficient at $n = 100$.
3. [M20] Use the lemma on the logarithmic derivative to show $[z^n]L(z)^2/(1-z) = H_n^2 - H_n^{(2)}$, where $H_n^{(2)} = \sum_{k\le n}k^{-2}$, and compare with $\ln^2n$ at $n = 1000$.
4. [M20] The function $(1-z)L(z)$ has $\alpha = -1$, $\beta = 1$. What does part 3 say, what is the truth, and what does the example teach about the case $\alpha \in \{0, -1, -2, \dots\}$?
5. [M24] Prove that $[z^n](1-z)^{-\alpha}L(z)^2 = \binom{n+\alpha-1}{n}\bigl(S_1^2 - S_2\bigr)$ with $S_1 = \sum_{k<n}\frac1{\alpha+k}$ and $S_2 = \sum_{k<n}\frac1{(\alpha+k)^2}$, and deduce the formula of Exercise 3.
6. [M25] Show that if $f$ is Delta-analytic and $f(z) = O(|1-z|^{-\alpha})$ with $\alpha > 1$, then $F(z) = \int_0^zf(w)\,dw$ is Delta-analytic, $F(z) = O(|1-z|^{1-\alpha})$, and $F_n = f_{n-1}/n$. Which estimate of Theorem P5.9.23 for $F$ follows from that for $f$?
7. [M28] State and prove the $O$-part of the transfer theorem for a function with two singularities, at $1$ and at $-1$, each with its own indentation. How does the contour change, and what is the form of the conclusion?
8. [M24] A labelled graph in which every vertex has degree $2$ is a set of cycles of length at least $3$, so the exponential generating function of these graphs is $g(z) = e^{-z/2-z^2/4}/\sqrt{1-z}$. Show that the number $g_n$ of such graphs on $n$ vertices satisfies $g_n/n! = \frac{e^{-3/4}}{\sqrt{\pi n}}\bigl(1 - \frac5{8n} + O(n^{-2})\bigr)$, and check the first terms $1, 0, 0, 1, 3, 12, 70, 465$ of the sequence.
9. [M20] The function $f(z) = \sum_{k \ge 1}z^{2^k}/k^2$ is bounded and continuous on $|z| \le 1$ and analytic in $|z| < 1$. Show that it satisfies $f(z) = O(1) = O(|1-z|^{-0})$ in the open disc but $f_n \ne O(1/n)$. Which hypothesis of part 1 fails?
10. [M20] For $f(z) = (1-z)^{-1/2}\cos L(z)$ show that $f_n = \operatorname{Re}\bigl((\tfrac12 + i)(\tfrac32 + i)\cdots(n - \tfrac12 + i)/n!\bigr)$, compute $f_0, \dots, f_5$, and find the first $n$ with $f_n < 0$.

### Lean

There is no statement of the transfer theorem in Mathlib or in the project. The pieces that exist are the ones used in Section 9.1: the binomial series of $(1+z)^a$ on the unit ball, `Complex.one_add_cpow_hasFPowerSeriesOnBall_zero`, and the Cauchy integral formula for circles in `Mathlib.Analysis.Complex.CauchyIntegral`. A formal proof of the theorem would need Cauchy's theorem for a star-shaped open set and the winding number of the contour $C_n$, neither of which the project has. The harmonic number estimate used in the examples, $H_n = \ln n + \gamma + O(1/n)$, is in Mathlib as `Real.tendsto_harmonic_sub_log`.

### Notes and history

The transfer theorems of this section are due to Flajolet and Odlyzko, in their paper of 1990 on singularity analysis of generating functions. Their contour passes at distance about $1/n$ from the singularity, and after the change of variable $u = n(z - 1)$ it becomes a fixed contour around $[0, \infty)$ on which the integral of $(-u)^{-\alpha}e^{-u}$ is Hankel's integral for $1/\Gamma(\alpha)$; here that value is found without Hankel's formula, from the coefficients of $(1-z)^{-\alpha}$. The lemma on the logarithmic derivative and Exercise 5 give the coefficients of $(1-z)^{-\alpha}L^\beta$ exactly for $\beta = 1$ and $\beta = 2$; Flajolet and Odlyzko expand them for every real $\beta$ in powers of $1/\ln n$.
