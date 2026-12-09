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

**Example P5.9.27.** For $\alpha = 2$ the lemma gives $[z^n]\,L(z)/(1-z)^2 = (n+1)(H_{n+1} - 1)$, with the harmonic numbers $H_m = 1 + \frac12 + \cdots + \frac1m$. At $n = 2$ this is $3\cdot\frac56 = \frac52$, and indeed $L(z)(1-z)^{-2} = (z + \frac12z^2 + \cdots)(1 + 2z + \cdots)$ has the coefficient $\frac12 + 2$ at $z^2$. The transfer theorem with $\alpha = 2$, $\beta = 1$, $c = 1$ gives $n\ln n$ as the leading term. The ratio of the exact coefficient to $n\ln n$ is $0.965$ at $n = 10$, $0.940$ at $n = 1000$ and $0.969$ at $n = 10^6$, and slowly tends to $1$, while the ratio to $n(\ln n + \gamma - 1)$ is $1.0123$ at $n = 100$, $1.0012$ at $n = 1000$ and $1.0000011$ at $n = 10^6$.

**Example P5.9.28.** For $\alpha = \frac12$ one has $\sum_{k<n}\frac1{k+1/2} = 2H_{2n} - H_n$, and $H_m = \ln m + \gamma + O(1/m)$ gives $[z^n](1-z)^{-1/2}L(z) = \frac{n^{-1/2}}{\sqrt\pi}\bigl(\ln n + \gamma + 2\ln2 + O(1/n)\bigr)\bigl(1 + O(1/n)\bigr)$. The leading term $\ln n\,n^{-1/2}/\sqrt\pi$ is what part 3 of the transfer theorem says. The second term is smaller by only the factor $1/\ln n$, which explains why the ratio of the exact coefficient to the leading term is as slow as $1.83$, $1.43$, $1.28$ at $n = 10$, $100$, $1000$, while the ratio to the form with $\ln n + \gamma + 2\ln2$ is $0.9877$, $0.99875$, $0.999875$.

A transfer is only as good as its hypotheses allow. The $O$-statement does not upgrade to an equivalence, as the following function shows.

**Example P5.9.29.** The function $f(z) = (1-z)^{-1/2}\cos L(z)$ is Delta-analytic, and $|\cos L| \le \cosh\operatorname{Im}L \le \cosh\pi$ because $|\operatorname{Im}L| = |\arg(1-z)| < \pi$ on the domain. So $f = O(|1-z|^{-1/2})$ and part 1 gives $f_n = O(n^{-1/2})$. But $\cos L = \frac12\bigl((1-z)^{i} + (1-z)^{-i}\bigr)$, so $f_n = \operatorname{Re}\bigl(\Gamma(n + \frac12 + i)/(\Gamma(\frac12 + i)\,n!)\bigr)$, and the numbers $\sqrt n\,f_n$ at $n = 10, 50, 100, 300, 1000, 3000, 10^4, 3\cdot10^4, 10^5$ are $-1.79$, $0.29$, $1.43$, $1.78$, $-0.02$, $-1.72$, $-1.42$, $0.51$, $1.91$. They oscillate with $\ln n$ and have no limit, so $f_n$ is not asymptotic to any multiple of $n^{-1/2}$, although the bound is attained.

The theorem is compatible with the elementary operations on functions that are asymptotic to their singular parts.

**Proposition P5.9.30 (closure).** Let $f$ and $g$ be Delta-analytic. Then $f + g$, $fg$ and $f'$ are Delta-analytic. If $f(z) = O\bigl(|1-z|^{-\alpha}\bigr)$ and $g(z) = O\bigl(|1-z|^{-\gamma}\bigr)$ as $z \to 1$ in the domain, then $fg = O\bigl(|1-z|^{-\alpha-\gamma}\bigr)$. If $f$ is analytic in $\Delta(\varphi, \eta)$ with $\eta < 1$ and $f(z) = O\bigl(|1-z|^{-\alpha}\bigr)$ as $z \to 1$ in $\Delta(\varphi, \eta)$, then for all $\varphi' > \varphi$ and $\eta' < \eta$ one has $f'(z) = O\bigl(|1-z|^{-\alpha-1}\bigr)$ as $z \to 1$ in $\Delta(\varphi', \eta')$.

Node: none · Lean: not yet stated

**Example P5.9.31.** The function $f(z) = 1/(1+\sqrt{1-z})$ above has $f'(z) = \frac12(1-z)^{-1/2}\bigl(1 + \sqrt{1-z}\bigr)^{-2}$, which is Delta-analytic and satisfies $f'(z) \to \frac12(1-z)^{-1/2}$ in the sense that $f'(z)(1-z)^{1/2} \to \frac12$. Part 3 gives $[z^n]f' \sim \frac12n^{-1/2}/\sqrt\pi$. These coefficients are $(n+1)f_{n+1}$, and the estimate $f_n \sim n^{-3/2}/(2\sqrt\pi)$ gives the same value.

**Example P5.9.32.** The function $(1-z)^{-1/2}(2-z)^{-1}$ is the product of two Delta-analytic functions, because the pole of $(2-z)^{-1}$ at $2$ lies outside $\Delta(\varphi, \eta)$ when $\eta < 1$. Writing $w = 1 - z$ it is $w^{-1/2}(1 + w)^{-1} = w^{-1/2} - w^{1/2} + w^{3/2} + O(w^{5/2})$, so the Corollary with $\gamma = -\frac52$ gives $f_n = \binom{n-1/2}{n} - \binom{n-3/2}{n} + \binom{n-5/2}{n} + O(n^{-7/2})$. At $n = 10$, $50$ and $100$ the error times $n^{7/2}$ is $3.03$, $1.25$ and $1.15$.

### Proof

The proof of the transfer theorem is a computation with Cauchy's coefficient integral on a contour that wraps around the slit.

*Proof of the lemma on the logarithmic derivative.* For $|z| < 1$ the series $\sum_n\binom{n+\alpha-1}{n}z^n$ converges for every real $\alpha$, locally uniformly in $\alpha$, since for $|z| \le r < 1$ and $|\alpha| \le A$ the terms are at most $\binom{n+A-1}{n}r^n$, which is summable. Differentiate $(1-z)^{-\alpha} = \exp(-\alpha\operatorname{Log}(1-z))$ with respect to $\alpha$: the derivative is $-\operatorname{Log}(1-z)\,(1-z)^{-\alpha} = L(z)(1-z)^{-\alpha}$. By the Cauchy coefficient formula on $|z| = r$ the $n$th coefficient is an integral over a compact set of a function that is analytic in $\alpha$, so the derivative with respect to $\alpha$ passes under the integral sign, and
$$[z^n]\,(1-z)^{-\alpha}L(z) = \frac{\partial}{\partial\alpha}\,\frac{\alpha(\alpha+1)\cdots(\alpha+n-1)}{n!}.$$
The logarithmic derivative of the product is $\sum_{k<n}1/(\alpha+k)$, and so the derivative of the product is the product times the sum, provided no factor vanishes. $\square$

*Proof of the transfer theorem.* Let $\theta_0$ be a number with $\varphi < \theta_0 < \pi/2$, let $R = 1 + \eta/2$, and let $n \ge 2$ be so large that $1/n$ is less than $\frac12$ and $R > 1 + 1/n$. The coefficient is
$$f_n = \frac1{2\pi i}\oint_{|z| = r}f(z)\,z^{-n-1}\,dz\qquad(0 < r < 1).$$
Let $C_n$ be the closed curve that consists of the following four pieces, traversed so that the curve winds once positively around $0$.

- $\gamma_1$: the circular arc $z = 1 + e^{i\psi}/n$ with $\theta_0 \le \psi \le 2\pi - \theta_0$, which goes around $1$ on the side of the origin;
- $\gamma_2$ and $\gamma_3$: the segments $z = 1 + (t/n)e^{\pm i\theta_0}$, $t \ge 1$, from the two ends of $\gamma_1$ until they meet the circle $|z| = R$;
- $\gamma_4$: the arc of $|z| = R$ that joins the outer ends of $\gamma_2$ and $\gamma_3$ and goes around the origin.

The region between the circle $|z| = r$ and $C_n$ lies in $\Delta(\varphi, \eta)$: its points have $|z| < R$, and they are outside the sector $|\arg(z-1)| \le \theta_0$ and outside the disc $|z - 1| \le 1/n$. The integrand $f(z)z^{-n-1}$ is analytic there, so Cauchy's theorem (Chapter 8) allows the circle to be replaced by $C_n$:
$$f_n = \frac1{2\pi i}\int_{C_n}f(z)\,z^{-n-1}\,dz.$$

The sizes of $z^{-n-1}$ on the pieces are as follows.

- On $\gamma_1$, $|z| \ge 1 - 1/n$, so $|z|^{-n-1} \le (1 - 1/n)^{-n-1} \le 8$ for $n \ge 2$, because the quantity decreases from $8$ at $n = 2$ to $e$.
- On $\gamma_2$ and $\gamma_3$, $|z|^2 = 1 + 2(t/n)\cos\theta_0 + t^2/n^2 \ge 1 + 2(t/n)\cos\theta_0$, so $|z| \ge 1$ and $|z|^{-n-1} \le |z|^{-n} \le (1 + 2t\cos\theta_0/n)^{-n/2}$. On these segments $t/n \le R + 1 \le 3$, so $u = 2t\cos\theta_0/n \le U = 6$, and the concavity of $\ln(1 + u)$ gives $\ln(1+u) \ge \kappa u$ with $\kappa = \ln(1 + U)/U$. Hence $|z|^{-n-1} \le e^{-ct}$ with $c = \kappa\cos\theta_0 > 0$.
- On $\gamma_4$, $|z|^{-n-1} \le R^{-n-1}$.

Now take part 1. By hypothesis there are $C$ and $\delta \in (0, \frac12)$ such that $|f(z)| \le C|1-z|^{-\alpha}|L(z)|^\beta$ for $z$ in $\Delta(\varphi, \eta)$ with $|z - 1| < \delta$, and $n$ is taken so large that $1/n < \delta$. The part of $C_n$ with $|z - 1| \ge \delta$ lies in the compact set $\{|z| \le R,\ |\arg(z-1)| \ge \theta_0,\ |z - 1| \ge \delta\}$, which is contained in $\Delta(\varphi, \eta)$, so $|f| \le M$ there for one constant $M$. Write $z = 1 + (t/n)e^{i\theta}$, so that $|1 - z| = t/n$. On $\gamma_1$ one has $t = 1$, on $\gamma_{2,3}$ one has $t \ge 1$. The modulus of $L$ is bounded above by
$$|L(z)| \le \ln\frac{1}{|1-z|} + \pi = \ln n - \ln t + \pi \le (1 + \pi/\ln 2)\ln n$$
for $n \ge 2$ and $t \ge 1$, and, if $\beta < 0$, it is bounded below by $|L(z)| \ge \ln\frac1{|1-z|} = \ln n - \ln t$. When $t \le \sqrt n$ the last quantity is at least $\frac12\ln n$. When $\sqrt n < t \le \delta n$ it is at least $\ln\frac1\delta$ and $\ln n \le \sqrt n < t$. In all cases, with a constant $K$ that depends on $\beta$ and $\delta$ only,
$$|L(z)|^\beta \le K(\ln n)^\beta(1 + t)^{|\beta|}.$$
Then
$$\Bigl|\int_{\gamma_1}\Bigr| \le \frac{2\pi}n\cdot 8\cdot C\,n^{\alpha}K\,2^{|\beta|}(\ln n)^\beta = O\bigl(n^{\alpha-1}(\ln n)^\beta\bigr),$$
and on $\gamma_2$ and $\gamma_3$, with $dz = e^{\pm i\theta_0}\,dt/n$,
$$\Bigl|\int_{\gamma_{2,3}}\Bigr| \le \frac{C K}n\,n^{\alpha}(\ln n)^\beta\int_1^\infty t^{-\alpha}(1+t)^{|\beta|}e^{-ct}\,dt + 3M\,e^{-c\delta n},$$
where the second term is the contribution of the points with $|z - 1| \ge \delta$, which have $t \ge \delta n$ and so $|z|^{-n-1} \le e^{-c\delta n}$ on a path of length less than $3$. The integral over $t$ converges for every real $\alpha$ and $\beta$. Finally $|\int_{\gamma_4}| \le 2\pi R\,M\,R^{-n-1}$. The last two terms are exponentially small and so $O\bigl(n^{\alpha-1}(\ln n)^\beta\bigr)$ for every $\alpha$ and $\beta$. Adding the four bounds proves part 1.

For part 2, let $\varepsilon > 0$ and choose $\delta$ so that $|f(z)| \le \varepsilon|1-z|^{-\alpha}|L(z)|^\beta$ on $|z - 1| < \delta$. The same estimates give $|f_n| \le \varepsilon K'n^{\alpha-1}(\ln n)^\beta + (\text{exponentially small})$ with $K'$ independent of $\varepsilon$ and $n$. Hence $\limsup|f_n|/(n^{\alpha-1}(\ln n)^\beta) \le \varepsilon K'$ for every $\varepsilon$.

For part 3, put $u = n(z - 1)$ on $\gamma_1$, $\gamma_2$ and $\gamma_3$. Then $u$ runs over the fixed contour $\mathcal H$: the arc $|u| = 1$, $\theta_0 \le \arg u \le 2\pi - \theta_0$, and the two rays $u = te^{\pm i\theta_0}$, $t \ge 1$. On the part of the contour with $|z - 1| \le \delta$,
$$n^{1-\alpha}(\ln n)^{-\beta}\,\frac1{2\pi i}\int f(z)\,z^{-n-1}\,dz = \frac1{2\pi i}\int_{\mathcal H_n}\frac{f(1 + u/n)}{n^{\alpha}(\ln n)^{\beta}}\Bigl(1 + \frac un\Bigr)^{-n-1}du,$$
with $\mathcal H_n$ the part of $\mathcal H$ with $|u| \le \delta n$. For each fixed $u \in \mathcal H$ as $n \to \infty$, $(1 + u/n)^{-n-1} \to e^{-u}$ and $1 - z = -u/n$, so that $(1-z)^{-\alpha} = n^{\alpha}(-u)^{-\alpha}$ with the principal power, since $|\arg(-u)| < \pi$ on $\mathcal H$. Also $L(z) = \ln n - \operatorname{Log}(-u)$ gives $L(z)/\ln n \to 1$. So the hypothesis gives
$$\frac{f(1 + u/n)}{n^{\alpha}(\ln n)^{\beta}} \to c\,(-u)^{-\alpha}.$$
By the bounds proved above, the integrand is dominated by $K''t^{-\alpha}(1+t)^{|\beta|}e^{-ct}$, which is integrable on $\mathcal H$, and the dominated convergence theorem gives
$$\frac{f_n}{n^{\alpha-1}(\ln n)^\beta} \to c\,\mathcal K(\alpha),\qquad \mathcal K(\alpha) = \frac1{2\pi i}\int_{\mathcal H}(-u)^{-\alpha}e^{-u}\,du,$$
the parts of $C_n$ with $|z - 1| \ge \delta$ and the arc $\gamma_4$ being exponentially small as before. The number $\mathcal K(\alpha)$ depends on $\alpha$ only. To find it apply what has just been proved to $f(z) = (1-z)^{-\alpha}$, which is Delta-analytic with $c = 1$ and $\beta = 0$: its coefficients satisfy $f_n \sim n^{\alpha-1}/\Gamma(\alpha)$ for $\alpha \notin \{0, -1, \dots\}$ by Theorem P5.9.7, and $f_n = 0$ for large $n$ otherwise. Hence $\mathcal K(\alpha) = 1/\Gamma(\alpha)$ for every real $\alpha$, with $1/\Gamma = 0$ at non-positive integers. $\square$

*Proof of the corollary.* The function $h(z) = f(z) - \sum_kc_k(1-z)^{-\alpha_k}$ is Delta-analytic, because each $(1-z)^{-\alpha_k}$ is, and $h = O(|1-z|^{-\gamma})$ by hypothesis. By part 1 with $\beta = 0$, $h_n = O(n^{\gamma-1})$, and the coefficients of $(1-z)^{-\alpha_k}$ are $\binom{n+\alpha_k-1}{n}$. $\square$

*Proof of the closure proposition.* If $f$ and $g$ are analytic in $\Delta(\varphi, \eta)$ and $\Delta(\varphi_1, \eta_1)$, both are analytic in $\Delta(\max(\varphi, \varphi_1), \min(\eta, \eta_1))$, where $f + g$ and $fg$ are analytic, and the bound for $fg$ is the product of the bounds. The derivative of an analytic function is analytic. For the bound let $\eta < 1$, $\varphi < \varphi' < \pi/2$ and $0 < \eta' < \eta$, and let $z \in \Delta(\varphi', \eta')$. The complement of $\Delta(\varphi, \eta)$ consists of the point $1$, the closed sector $S$ of half-angle $\varphi$ at $1$, and the points with $|w| \ge 1 + \eta$. The distance from $z$ to $S$ is $|z-1|\sin a$ if $a = |\arg(z-1)| - \varphi \le \pi/2$ and $|z - 1|$ otherwise, so it is at least $|z-1|\sin(\varphi' - \varphi)$; the distance to the outer circle is at least $\eta - \eta'$, and $|z - 1| \le 3$. So with $\kappa = \min\{\sin(\varphi' - \varphi),\,(\eta - \eta')/3,\,\frac13\}$ the circle $|w - z| = r$ with $r = \kappa|z-1|$ lies in $\Delta(\varphi, \eta)$. On it $(1 - \kappa)|z-1| \le |w - 1| \le (1 + \kappa)|z-1|$, so for $z$ near enough to $1$ the hypothesis gives $|f(w)| \le C'|z - 1|^{-\alpha}$, with $C'$ depending on $\alpha$ and $\kappa$. Cauchy's estimate gives $|f'(z)| \le r^{-1}\max|f(w)| \le C'\kappa^{-1}|z-1|^{-\alpha-1}$. $\square$

### Examples

**Example P5.9.33.** Take $f(z) = L(z)/(1-z)$, so that $f_n = H_n$. Part 3 with $\alpha = 1$, $\beta = 1$, $c = 1$ gives $H_n \sim \ln n$, with $\Gamma(1) = 1$. The ratio $H_n/\ln n$ is $1.27$ at $n = 100$ and $1.08$ at $n = 10^4$, tending to $1$ because $H_n = \ln n + \gamma + O(1/n)$.

**Example P5.9.34.** For $\alpha = 3$, $\beta = 2$ take $f = L(z)^2/(1-z)^3$; the coefficient is of the order of $n^2\ln^2n/2$. For a finite sum $\sum_kc_k(1-z)^{-\alpha_k}L^{\beta_k}$ the first term of $f_n$ comes from the term with the largest $\alpha_k$ and, among those, the largest $\beta_k$, provided $1/\Gamma(\alpha_k)$ is not $0$.

**Example P5.9.35.** The function $f(z) = (1-z)^{1/2}L(z)$ is Delta-analytic with $\alpha = -\frac12$, $\beta = 1$ and $c = 1$. Part 3 gives $f_n \sim -\frac{1}{2\sqrt\pi}\,n^{-3/2}\ln n$. The lemma gives the exact value: for $\alpha = -\frac12$, $f_n = \binom{n-3/2}{n}\bigl(-2 + \sum_{k=1}^{n-1}\frac1{k-1/2}\bigr)$, and the ratio of this to the leading term is $0.976$, $0.994$ and $0.9958$ at $n = 10$, $100$ and $5000$, which are correct to the order $1/\ln n$ since $\sum_{k=1}^{n-1}\frac1{k-1/2} - 2 = \ln n + \gamma + 2\ln2 - 2 + O(1/n) \approx \ln n - 0.04$.

**Example P5.9.36.** Take $f(z) = 1/\bigl((1-z)(1 + L(z))\bigr)$. The factor $1 + L$ vanishes only where $1 - z = e$, that is at $z = 1 - e = -1.718\ldots$, so $f$ is Delta-analytic in $\Delta(\varphi, \eta)$ for $\eta < 0.7$. Since $L/(1+L) \to 1$, part 3 with $\alpha = 1$, $\beta = -1$ gives $f_n \sim 1/\ln n$. The convergence is slow: $f_n\ln n$ is $0.52$, $0.71$, $0.79$, $0.82$ at $n = 10$, $100$, $1000$ and $3000$. A function with this behaviour cannot be handled by Darboux's method at all, and the sequence is not a polynomial multiple of anything exact.

### Exercises

1. [10] Decide which of the functions $\sqrt{1-z}$, $1/(1+z)$, $1/(2-z)$, $\ln\frac1{1-z}$ and $\exp\bigl(1/(1-z)\bigr)$ are Delta-analytic, and say for the others which hypothesis fails.
2. [M15] Find $[z^n]\bigl(1 + (1-z)^{1/2}\bigr)^{-1}$ to the leading order, and explain the value of $c$ and $\alpha$ you use. Why is $1 + \sqrt{1-z}$ never zero on $\Delta(\varphi, \eta)$?
3. [M20] Use the lemma on the logarithmic derivative to show $[z^n]L(z)^2/(1-z) = H_n^2 - H_n^{(2)}$, where $H_n^{(2)} = \sum_{k\le n}k^{-2}$, and compare with $\ln^2n$ at $n = 1000$.
4. [M20] The function $(1-z)L(z)$ has $\alpha = -1$, $\beta = 1$. What does part 3 say, what is the truth, and what does the example teach about the case $\alpha \in \{0, -1, -2, \dots\}$?
5. [M24] Prove that $[z^n](1-z)^{-\alpha}L(z)^2 = \binom{n+\alpha-1}{n}\bigl(S_1^2 - S_2\bigr)$ with $S_1 = \sum_{k<n}\frac1{\alpha+k}$ and $S_2 = \sum_{k<n}\frac1{(\alpha+k)^2}$, and deduce the formula of Exercise 3.
6. [M25] Show that if $f$ is Delta-analytic and $f(z) = O(|1-z|^{-\alpha})$ with $\alpha > 1$, then $F(z) = \int_0^zf(w)\,dw$ is Delta-analytic, $F(z) = O(|1-z|^{1-\alpha})$, and $F_n = f_{n-1}/n$. Which estimate of Theorem P5.9.23 for $F$ follows from that for $f$?
7. [M28] State and prove the $O$-part of the transfer theorem for a function with two singularities, at $1$ and at $-1$, each with its own indentation. How does the contour change, and what is the form of the conclusion?
8. [M22] Show that $f(z) = (1-z)^{-1/2}(2-z)^{-1}$ is Delta-analytic for $\eta < 1$, and find $f_n$ in the form $\binom{n-1/2}{n} - \binom{n-3/2}{n} + \binom{n-5/2}{n} + O(n^{-7/2})$. Check the error numerically at $n = 100$.
9. [M20] The function $f(z) = \sum_{k \ge 1}z^{2^k}/k^2$ is bounded and continuous on $|z| \le 1$ and analytic in $|z| < 1$. Show that it satisfies $f(z) = O(1) = O(|1-z|^{-0})$ in the open disc but $f_n \ne O(1/n)$. Which hypothesis of part 1 fails?
10. [M20] For $f(z) = (1-z)^{-1/2}\cos L(z)$ show that $f_n = \operatorname{Re}\bigl((\tfrac12 + i)(\tfrac32 + i)\cdots(n - \tfrac12 + i)/n!\bigr)$, compute $f_0, \dots, f_5$, and find the first $n$ with $f_n < 0$.

### Lean

There is no statement of the transfer theorem in Mathlib or in the project. The pieces that exist are the ones used in Section 9.1: the binomial series of $(1+z)^a$ on the unit ball, `Complex.one_add_cpow_hasFPowerSeriesOnBall_zero`, and the Cauchy integral formula for circles in `Mathlib.Analysis.Complex.CauchyIntegral`. A formal proof of the theorem would need Cauchy's theorem for a keyhole contour, which the project does not have in this form. The harmonic number estimate used in the examples, $H_n = \ln n + \gamma + O(1/n)$, is in Mathlib as `Real.tendsto_harmonic_sub_log`.

### Notes and history

The transfer theorems of this section are due to Flajolet and Odlyzko, in their paper of 1990 on singularity analysis of generating functions. The contour, a small circle around the singularity joined to the outer circle by two rays, is a Hankel contour. The lemma on the logarithmic derivative gives the first two terms of the expansion of $[z^n](1-z)^{-\alpha}L^\beta$ in powers of $1/\ln n$ for $\beta = 1$ and $\beta = 2$.
