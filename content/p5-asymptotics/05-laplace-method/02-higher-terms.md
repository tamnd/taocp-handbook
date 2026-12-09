---
title: Higher terms and endpoint maxima
follows: "1.2.11.3"
sources: [Knu97, GKP94, dBr81, GrKn90]
reads_with: [GKP94:9.6, dBr81:4, GrKn90:2.4]
requires: [P2, P3, P5.1, P5.2, P5.3]
level: prereq
kind: prereq
status: drafted
drafted_by: writer@claude-sonnet-5-5
reviewed_by: []
---
## Higher terms and endpoint maxima

### Statement

Section 5.1 ends with a leading term and an error bound that is far from the truth. The cubic and quartic terms of $h$ shift the answer by a relative amount of order $1/n$, and the proof there throws away the cancellation between the two sides of the peak. A proof that keeps the cancellation needs an exponent that is exactly a quadratic, so that the odd moments of the Gaussian vanish by symmetry and the even moments are known. That can be arranged by a change of variable: if $u$ is a new variable with $h(x) = h_0 - u^2/2$, then the integral is a Gaussian integral against a smooth weight, and the expansion of the weight in powers of $u$ gives the expansion of the integral.

The same idea handles a maximum at an endpoint of the interval, with $u = h(a) - h(x)$ when the slope is not zero and with $u^2/2 = h(a) - h(x)$ when it is. In each case the integral becomes $\int_0^\delta G(u)\,e^{-\lambda n u^\alpha}\,du$, with $\alpha = 1$ or $2$, and one lemma about such integrals does the analysis.

**Lemma P5.5.13 (a one-sided Gaussian-type integral).** Let $\alpha > 0$, $\lambda > 0$, $\delta > 0$ and let $p \ge 1$ be an integer. Let $G : (0, \delta] \to \mathbb R$ be continuous with
$$G(u) = \sum_{j=0}^{p-1}\gamma_j u^j + R(u),\qquad |R(u)| \le M u^p\quad(0 < u \le \delta).$$
Then for $n \ge 1$
$$\Bigl|\int_0^\delta G(u)\,e^{-\lambda n u^\alpha}du - \sum_{j=0}^{p-1}\gamma_j\,\frac{\Gamma(\frac{j+1}\alpha)}{\alpha\,(\lambda n)^{(j+1)/\alpha}}\Bigr| \le \frac{M\,\Gamma(\frac{p+1}\alpha)}{\alpha\,(\lambda n)^{(p+1)/\alpha}} + e^{-\lambda(n-1)\delta^\alpha}\sum_{j=0}^{p-1}|\gamma_j|\,\frac{\Gamma(\frac{j+1}\alpha)}{\alpha\,\lambda^{(j+1)/\alpha}}.$$
So the integral equals the sum plus $O(n^{-(p+1)/\alpha})$, where $\Gamma(s) = \int_0^\infty t^{s-1}e^{-t}\,dt$.

Node: none · Lean: not yet stated

**Example P5.5.14.** Take $\alpha = 1$, $\lambda = 1$, $G(u) = 1/(1+u)$ on $(0, 1]$. Then $\gamma_j = (-1)^j$ and, for $p = 3$, $|R(u)| \le u^3$ since $1/(1+u) - (1 - u + u^2) = -u^3/(1+u)$. The lemma says $\int_0^1 \frac{e^{-nu}}{1+u}\,du = \frac1n - \frac1{n^2} + \frac2{n^3} + E$ with $|E| \le \frac{3!}{n^4} + e^{-(n-1)}(1 + 1 + 2)$. For $n = 10$ the integral is $0.0915612$ and the three terms give $0.0920$, so $E = -0.00044$, inside the bound $0.0006 + 0.0005$. The two parts of the bound are of the same size here, but the second falls like $e^{-n}$ and the first only like $n^{-4}$.

**Example P5.5.15.** Take $\alpha = 2$, $\lambda = \frac12$, $G(u) = 1 + u^2$: then $\int_0^\infty (1 + u^2)e^{-nu^2/2}du$ is $\sqrt{\pi/(2n)} + \sqrt{\pi/2}\,n^{-3/2}$. By the lemma with $\gamma_0 = \gamma_2 = 1$, $\Gamma(\frac12)/(2(n/2)^{1/2}) = \sqrt{\pi/(2n)}$ and $\Gamma(\frac32)/(2(n/2)^{3/2}) = \sqrt{\pi/2}\,n^{-3/2}$. Since $G$ is a polynomial, $M = 0$ for every $p \ge 3$, and on $(0, \delta]$ the only error is the tail beyond $\delta$, which the lemma bounds by a multiple of $e^{-(n-1)\delta^2/2}$.

The lemma applies once the exponent is straightened.

**Lemma P5.5.16 (straightening the exponent).** Let $k \ge 3$ and let $h$ have a continuous $k$th derivative near $x_0$, with $h'(x_0) = 0$ and $h''(x_0) = -c < 0$. Then there is $\delta > 0$ and a function $u$ of class $C^{k-2}$ on $(x_0 - \delta, x_0 + \delta)$ with
$$h(x) = h(x_0) - \tfrac12\,u(x)^2,\qquad u(x_0) = 0,\qquad u'(x) > 0,\qquad u'(x_0) = \sqrt c.$$
So $u$ is a $C^{k-2}$ diffeomorphism onto an interval around $0$, and $u(x)$ has the sign of $x - x_0$.

Node: none · Lean: not yet stated

**Example P5.5.17.** For $h(x) = 1 - \cosh x$ at $x_0 = 0$, $h(x) = -x^2/2 - x^4/24 - \cdots$, so $c = 1$ and $u = \sqrt{2(\cosh x - 1)} = 2\sinh(x/2)$. Indeed $\cosh x - 1 = 2\sinh^2(x/2)$.

**Example P5.5.18.** For $h(t) = \ln t - t$ at $t_0 = 1$, $u = \operatorname{sign}(t-1)\sqrt{2(t - 1 - \ln t)}$. At $t = 2$ the value is $u = \sqrt{2(1 - \ln 2)} = 0.7834$, and at $t = \frac12$ it is $u = -\sqrt{2(-\frac12 + \ln 2)} = -0.6215$. The map is not odd, and that is why the weight $G$ below has odd terms.

With the lemmas in hand the expansion at an interior peak follows. The theorem assumes infinitely many derivatives for convenience only: the proof of $p$ terms uses the derivatives of $g$ up to the order $2p$ and those of $h$ up to the order $2p+3$, because $G(u) = g(x(u))\,x'(u)$ must have $2p$ derivatives and, by the straightening lemma, $x'(u)$ has three fewer than $h$.

**Theorem P5.5.19 (the expansion at an interior peak).** Let $h$ have a nondegenerate peak at $x_0 \in J$, and let $g$ be continuous on $J$ with $\int_J |g|\,e^{n_0 h}\,dx < \infty$ for some $n_0 \ge 0$. Assume that $g$ and $h$ are infinitely differentiable near $x_0$. Let $x(u)$ be the inverse of the function $u(x)$ of the straightening lemma, and put $G(u) = g(x(u))\,x'(u)$, with Taylor coefficients $\gamma_j = G^{(j)}(0)/j!$. Then for every $p \ge 1$
$$I(n) = \int_J g\,e^{nh}\,dx = e^{n h_0}\sqrt{\frac{2\pi}{n}}\Bigl(\sum_{k=0}^{p-1}(2k-1)!!\,\gamma_{2k}\,n^{-k} + O(n^{-p})\Bigr),$$
with $(-1)!! = 1$ and $(2k-1)!! = 1\cdot3\cdots(2k-1)$. The first two coefficients are $\gamma_0 = g_0/\sqrt c$ and
$$\sqrt c\,\gamma_2 = \frac{g_2}{2c} + \frac{g_1 h_3}{2c^2} + \frac{g_0 h_4}{8c^2} + \frac{5\,g_0 h_3^2}{24\,c^3},$$
where $g_j = g^{(j)}(x_0)$, $h_3 = h'''(x_0)$ and $h_4 = h^{(4)}(x_0)$. So
$$I(n) = e^{nh_0}\sqrt{\frac{2\pi}{nc}}\Bigl(g_0 + \frac{1}{n}\Bigl(\frac{g_2}{2c} + \frac{g_1h_3}{2c^2} + \frac{g_0h_4}{8c^2} + \frac{5g_0h_3^2}{24c^3}\Bigr) + O(n^{-2})\Bigr).$$

Node: none · Lean: not yet stated

**Example P5.5.20 (the factorial, four terms).** For $n! = n^{n+1}\int_0^\infty e^{n(\ln t - t)}dt$ the exponent has $h_3 = h'''(1) = 2$, $h_4 = h^{(4)}(1) = -6$, $c = 1$, and $g = 1$ gives $g_j = 0$ for $j \ge 1$. The correction is $\frac{h_4}{8} + \frac{5h_3^2}{24} = -\frac34 + \frac56 = \frac1{12}$, so $n! = \sqrt{2\pi n}\,(n/e)^n\bigl(1 + \frac1{12n} + O(n^{-2})\bigr)$. To get four terms solve $u^2/2 = t - 1 - \ln t$ for $t$ as a series in $u$ (the work is in the proof below). The result is $t(u) = 1 + u + \frac{u^2}3 + \frac{u^3}{36} - \frac{u^4}{270} + \frac{u^5}{4320} + \frac{u^6}{17010} - \frac{139\,u^7}{5443200} + \cdots$, and so
$$G(u) = t'(u) = 1 + \tfrac23 u + \tfrac1{12}u^2 - \tfrac2{135}u^3 + \tfrac1{864}u^4 + \tfrac1{2835}u^5 - \tfrac{139}{777600}u^6 + \cdots.$$
The even coefficients $\gamma_0, \gamma_2, \gamma_4, \gamma_6 = 1, \frac1{12}, \frac1{864}, -\frac{139}{777600}$ times $(2k-1)!! = 1, 1, 3, 15$ give
$$n! = \sqrt{2\pi n}\Bigl(\frac ne\Bigr)^n\Bigl(1 + \frac{1}{12n} + \frac1{288n^2} - \frac{139}{51840n^3} + O(n^{-4})\Bigr),$$
which is the series of Theorem P5.3.44 obtained from the Euler-Maclaurin formula, now obtained from the gamma integral. The ratio $n!/\bigl(\sqrt{2\pi n}(n/e)^n\bigr)$ divided by the sum of the first $m$ terms is $1 + \varepsilon_m$, with these computed values of $\varepsilon_m$:

| $n$ | $m=1$ | $m=2$ | $m=3$ | $m=4$ |
|---|---|---|---|---|
| 5 | $1.678 \cdot 10^{-2}$ | $1.154 \cdot 10^{-4}$ | $-2.121 \cdot 10^{-5}$ | $-1.171 \cdot 10^{-7}$ |
| 10 | $8.365 \cdot 10^{-3}$ | $3.176 \cdot 10^{-5}$ | $-2.674 \cdot 10^{-6}$ | $-1.497 \cdot 10^{-8}$ |
| 50 | $1.668 \cdot 10^{-3}$ | $1.365 \cdot 10^{-6}$ | $-2.145 \cdot 10^{-8}$ | $-3.415 \cdot 10^{-11}$ |

Each added term reduces the error by a factor of about $n^{-1}$ or more, and with four terms and $n = 50$ the relative error is $3 \cdot 10^{-11}$.

**Example P5.5.21 (a numerical test of the correction).** Let $h(x) = x - e^x + 1$ and $g(x) = 1 + x + x^2$ on $\mathbb R$. Then $h(0) = 0$, $h' = 1 - e^x$ vanishes only at $0$, and $h^{(m)}(0) = -1$ for $m \ge 2$, so $c = 1$, $h_3 = h_4 = -1$, and $g_0 = 1$, $g_1 = 1$, $g_2 = 2$. The correction in the theorem is $\frac{2}{2} + \frac{-1}{2} + \frac{-1}{8} + \frac{5}{24} = \frac{7}{12}$. The computed values of $n\bigl(I(n)/\sqrt{2\pi/n} - 1\bigr)$ for $n = 10, 40, 160, 640$ are $0.6576$, $0.6013$, $0.5878$ and $0.5844$, and over this range their distance from $\frac7{12} = 0.5833$ falls by a factor of about $4$ each time $n$ is multiplied by $4$, as a next term of order $1/n$ predicts.

Now the maximum at an endpoint. If $h$ is decreasing from the left end $a$ with $h'(a) < 0$, then the contribution is $O(1/n)$ and the relative scale of the peak is $1/n$, not $1/\sqrt n$.

**Theorem P5.5.22 (a maximum at an endpoint with a slope).** Let $J = [a, b)$ with $b \le \infty$, let $h$ be continuous with $h'(a) < 0$ and $h(x) < h(a)$ for $x > a$, so that $\sup_{x \ge a + \delta}h < h(a)$ for each $\delta > 0$. Let $g$ be continuous with $\int_J|g|e^{n_0 h}\,dx < \infty$. Let $g$ and $h$ be infinitely differentiable near $a$, and put $u = h(a) - h(x)$, $x = x(u)$ for its inverse, $G(u) = g(x(u))/\bigl(-h'(x(u))\bigr)$ and $\gamma_j = G^{(j)}(0)/j!$. Then for every $p \ge 1$
$$\int_a^b g\,e^{nh}\,dx = e^{n h(a)}\Bigl(\sum_{k=0}^{p-1}\frac{k!\,\gamma_k}{n^{k+1}} + O(n^{-p-1})\Bigr),\qquad \gamma_0 = \frac{g(a)}{|h'(a)|},\quad \gamma_1 = \frac{g'(a)}{h'(a)^2} + \frac{g(a)\,h''(a)}{|h'(a)|^3}.$$

Node: none · Lean: not yet stated

**Example P5.5.23.** For $\int_0^1 \frac{e^{-nx}}{1+x}\,dx$, $h(x) = -x$, $g = 1/(1+x)$, $u = x$, $G(u) = \frac1{1+u}$, $\gamma_k = (-1)^k$, so the series is $\sum_k (-1)^k k!/n^{k+1}$, the divergent series of Theorem P5.2.13 (there the integral runs to $\infty$, and the part beyond $1$ is below $e^{-n}$). The computed errors after $m = 1, 2, 3, 4$ terms are $-5.959 \cdot 10^{-4}$, $2.912 \cdot 10^{-5}$, $-2.135 \cdot 10^{-6}$, $2.088 \cdot 10^{-7}$ for $n = 40$, and $-3.858 \cdot 10^{-5}$, $4.793 \cdot 10^{-7}$, $-8.933 \cdot 10^{-9}$, $2.22 \cdot 10^{-10}$ for $n = 160$. The errors alternate in sign, and each is about the size of the first omitted term: for $n = 160$ and $m = 4$ the omitted term is $4!/160^5 = 2.29 \cdot 10^{-10}$.

**Example P5.5.24.** For $\int_0^{\pi/2}e^{-n\sin x}\,dx$, $h(x) = -\sin x$, $u = \sin x$, $x(u) = \arcsin u$ and $G(u) = x'(u) = (1 - u^2)^{-1/2} = 1 + \frac12u^2 + \frac38u^4 + \frac5{16}u^6 + \cdots$ (since $h'(x) = -\cos x = -\sqrt{1-u^2}$). The theorem gives $\frac1n + \frac{2!}{2n^3} + \frac{4!\cdot3}{8\,n^5} + \cdots = \frac1n + \frac1{n^3} + \frac9{n^5} + \frac{225}{n^7} + \cdots$. The slope term $\gamma_1$ vanishes here because $h''(0) = 0$ and $g' = 0$.

When the slope at the end is zero the peak is half a Gaussian, and then powers of $n^{-1/2}$ appear.

**Theorem P5.5.25 (a maximum at an endpoint with zero slope).** Let $J = [a, b)$, let $h$ be continuous with $h(x) < h(a)$ for $x > a$ and $\sup_{x \ge a+\delta}h < h(a)$, let $g$ be continuous with $\int_J |g|\,e^{n_0 h}\,dx < \infty$, and let $g$ and $h$ be infinitely differentiable near $a$ with $h'(a) = 0$ and $h''(a) = -c < 0$. Let $u(x) = \sqrt{2(h(a) - h(x))}$ for $x \ge a$, $x(u)$ its inverse for $u \ge 0$, $G(u) = g(x(u))\,x'(u)$ and $\gamma_j = G^{(j)}(0)/j!$. Then for every $p \ge 1$
$$\int_a^b g\,e^{nh}\,dx = e^{nh(a)}\Bigl(\sum_{j=0}^{p-1}\gamma_j\,\Gamma\bigl(\tfrac{j+1}2\bigr)\,2^{(j-1)/2}\,n^{-(j+1)/2} + O(n^{-(p+1)/2})\Bigr),$$
and $\gamma_0 = g(a)/\sqrt c$. In particular the integral is asymptotic to $\frac12 g(a)\,e^{nh(a)}\sqrt{2\pi/(nc)}$, half of the value for an interior peak.

Node: none · Lean: not yet stated

**Example P5.5.26.** For $\int_0^{\pi/2}\cos^n x\,dx$, which is half of $\int_{-\pi/2}^{\pi/2}\cos^n$ by symmetry, the theorem gives the leading term $\frac12\sqrt{2\pi/n}$, and the whole series is $\sqrt{\frac{\pi}{2n}}\bigl(1 - \frac1{4n} + \frac1{32n^2} + \frac5{128n^3} + \cdots\bigr)$. The relative errors $\varepsilon_m$ of the sum of the first $m$ terms of this bracket, for the exact value $\frac{\sqrt\pi}2\Gamma(\frac{n+1}2)/\Gamma(\frac n2+1)$ and computed to 30 digits, are

| $n$ | $m=1$ | $m=2$ | $m=3$ | $m=4$ |
|---|---|---|---|---|
| 10 | $-2.465 \cdot 10^{-2}$ | $3.591 \cdot 10^{-4}$ | $3.853 \cdot 10^{-5}$ | $-1.523 \cdot 10^{-6}$ |
| 100 | $-2.497 \cdot 10^{-3}$ | $3.172 \cdot 10^{-6}$ | $3.905 \cdot 10^{-8}$ | $-1.077 \cdot 10^{-10}$ |
| 1000 | $-2.500 \cdot 10^{-4}$ | $3.13 \cdot 10^{-8}$ | $3.906 \cdot 10^{-11}$ | $-1.031 \cdot 10^{-14}$ |

The series has only integer powers of $1/n$ although the theorem allows half-integer ones, because $\cos^n$ is even: the odd coefficients of $G$ vanish.

**Example P5.5.27.** For $\int_0^\infty e^{-n(x^2/2 + x^3/3)}dx$ the exponent is not even, and both kinds of powers appear. Solving $u^2/2 = y^2/2 + y^3/3$ gives $y = u - \frac{u^2}3 + \frac{5u^3}{18} - \frac{8u^4}{27} + \cdots$, so $G = y'(u) = 1 - \frac23u + \frac56u^2 - \frac{32}{27}u^3 + \cdots$. The term $\gamma_j\Gamma(\frac{j+1}2)2^{(j-1)/2}n^{-(j+1)/2}$ for $j = 0, 1, 2, 3$ gives
$$\sqrt{\frac{\pi}{2n}} - \frac{2}{3n} + \frac56\sqrt{\frac{\pi}{2}}\,n^{-3/2} - \frac{64}{27\,n^2} + \cdots.$$
For $n = 500$ the computed errors after $p = 1, \dots, 5$ terms are $-1.248 \cdot 10^{-3}$, $8.498 \cdot 10^{-5}$, $-8.435 \cdot 10^{-6}$, $1.047 \cdot 10^{-6}$ and $-1.521 \cdot 10^{-7}$.

The proofs reduce everything to Lemma P5.5.13.

### Proof

*Proof of the lemma on one-sided integrals.* The integral $\int_0^\infty u^j e^{-\lambda n u^\alpha}du$ equals $\Gamma(\frac{j+1}\alpha)/(\alpha(\lambda n)^{(j+1)/\alpha})$, by the substitution $s = \lambda n u^\alpha$, $u = (s/(\lambda n))^{1/\alpha}$, $du = \frac1\alpha (\lambda n)^{-1/\alpha}s^{1/\alpha - 1}ds$. Replace $G$ by its Taylor sum and $R$. For the sum, integrate over $(0, \delta]$ instead of $(0, \infty)$ and subtract the tail: for $u \ge \delta$ and $n \ge 1$, $e^{-\lambda n u^\alpha} = e^{-\lambda(n-1)u^\alpha}e^{-\lambda u^\alpha} \le e^{-\lambda(n-1)\delta^\alpha}e^{-\lambda u^\alpha}$, so
$$\int_\delta^\infty u^j e^{-\lambda n u^\alpha}du \le e^{-\lambda(n-1)\delta^\alpha}\int_0^\infty u^je^{-\lambda u^\alpha}du = e^{-\lambda(n-1)\delta^\alpha}\,\frac{\Gamma(\frac{j+1}\alpha)}{\alpha\,\lambda^{(j+1)/\alpha}}.$$
For the remainder, $\bigl|\int_0^\delta R(u)e^{-\lambda nu^\alpha}du\bigr| \le M\int_0^\infty u^pe^{-\lambda nu^\alpha}du = M\,\Gamma(\frac{p+1}\alpha)/(\alpha(\lambda n)^{(p+1)/\alpha})$. Adding the two errors gives the bound. $\square$

*Proof of the straightening lemma.* Taylor's formula with the integral form of the remainder and $h'(x_0) = 0$ gives $h(x_0 + y) - h_0 = y^2\int_0^1 (1-t)\,h''(x_0 + ty)\,dt$. Put $q(y) = \int_0^1(1-t)\bigl(-h''(x_0 + ty)\bigr)dt$, so that $h(x_0+y) - h_0 = -y^2q(y)$. Since $h''$ is of class $C^{k-2}$, differentiation under the integral sign shows that $q$ is of class $C^{k-2}$, and $q(0) = -h''(x_0)\int_0^1(1-t)\,dt = c/2 > 0$. So $q > 0$ for $|y| < \delta_0$. Put $u = y\sqrt{2q(y)}$. It is of class $C^{k-2}$, $u^2/2 = y^2 q(y) = h_0 - h(x_0 + y)$, $u(0) = 0$ and $u'(0) = \sqrt{2q(0)} = \sqrt c > 0$. By continuity $u' > 0$ near $0$. $\square$

*Proof of the expansion at an interior peak.* The window. Choose $\delta > 0$ small enough for the straightening lemma, with $h, g$ smooth on $[x_0 - \delta, x_0 + \delta]$. Then $u$ maps this interval onto $[u_-, u_+]$ with $u_- < 0 < u_+$. Let $w = \min(-u_-, u_+)$ and let $W = (x(-w), x(w))$, a window with $[x(-w), x(w)] \subset (x_0 - \delta, x_0 + \delta)$. On $W$, $h - h_0 = -u^2/2$, and $dx = x'(u)\,du$, so
$$\int_W g\,e^{n(h - h_0)}dx = \int_{-w}^{w}G(u)\,e^{-nu^2/2}\,du,\qquad G(u) = g(x(u))\,x'(u).$$
$G$ is smooth on $[-w, w]$.

The Gaussian part. By Taylor's formula $G(u) = \sum_{j<2p}\gamma_ju^j + R(u)$ with $|R(u)| \le M|u|^{2p}$ for $|u| \le w$. Fold the integral: $\int_{-w}^w = \int_0^w\bigl(G(u) + G(-u)\bigr)e^{-nu^2/2}du$, and $G(u) + G(-u) = 2\sum_{k<p}\gamma_{2k}u^{2k} + R(u) + R(-u)$, because the odd terms cancel. The lemma with $\alpha = 2$, $\lambda = \frac12$, with $2p$ in the place of $p$ and $2M$ for the remainder constant, gives
$$\int_{-w}^w G\,e^{-nu^2/2}du = \sum_{k<p}2\gamma_{2k}\,\frac{\Gamma(k+\frac12)}{2\,(n/2)^{k+1/2}} + O(n^{-p-1/2}).$$
Now $\Gamma(k + \frac12) = \sqrt\pi\,(2k-1)!!/2^k$, so $2\Gamma(k+\frac12)/(2(n/2)^{k+1/2}) = \sqrt{\pi}\,(2k-1)!!\,2^{-k}\,2^{k+1/2}n^{-k-1/2} = \sqrt{2\pi/n}\,(2k-1)!!\,n^{-k}$, which is the series of the theorem. The remainder is $\sqrt{2\pi/n}\cdot O(n^{-p})$.

The rest. Let $\delta' = \min(x_0 - x(-w),\,x(w) - x_0) > 0$. The complement of the window $W = [x(-w), x(w)]$ in $J$ lies in the set $|x - x_0| \ge \delta'$, so by the estimate of tails in Section 5.1 the integral of $|g|e^{n(h-h_0)}$ over it is at most $Ae^{-(n-n_0)\eta(\delta')}$, which is $O(n^{-m})$ for every $m$. So the series of the theorem holds for $I(n)e^{-nh_0}$.

The coefficients. Write $s = \sqrt c$ and expand $h(x_0 + y) - h_0 = -\frac c2y^2 + \frac{h_3}6y^3 + \frac{h_4}{24}y^4 + O(y^5)$. The equation $u^2/2 = \frac c2y^2 - \frac{h_3}6y^3 - \frac{h_4}{24}y^4 + O(y^5)$ is solved for $y$ as a power series in $u$, $y = u/s + a_2u^2 + a_3u^3 + O(u^4)$, by comparing coefficients. The coefficient of $u^3$ is $c\,a_2/s - h_3/(6s^3) = 0$, so $a_2 = h_3/(6c^2)$. The coefficient of $u^4$ is $\frac c2\bigl(a_2^2 + 2a_3/s\bigr) - \frac{h_3}{6}\cdot\frac{3a_2}{s^2} - \frac{h_4}{24s^4} = 0$. Solving for $a_3$ and inserting $a_2$,
$$a_3 = \frac{1}{\sqrt c}\Bigl(\frac{h_3a_2}{2c} + \frac{h_4}{24c^2} - \frac{c\,a_2^2}{2}\Bigr) = \frac{5h_3^2 + 3c\,h_4}{72\,c^{7/2}}.$$
Now $G = \bigl(g_0 + g_1y + \tfrac12g_2y^2 + \cdots\bigr)\bigl(\tfrac1s + 2a_2u + 3a_3u^2 + \cdots\bigr)$. The constant term is $g_0/s$. The coefficient of $u^2$ gets $3a_3g_0$ from the first term, $g_1\cdot\bigl(\tfrac{2a_2}{s} + \tfrac{a_2}s\bigr) = 3g_1a_2/s$ from the product of $y$ and $y'$, and $\tfrac12g_2\cdot\tfrac1{s^3}$ from $y^2y'$. So
$$\gamma_2 = 3g_0a_3 + \frac{3g_1a_2}{s} + \frac{g_2}{2s^3} = \frac1{\sqrt c}\Bigl(\frac{5g_0h_3^2}{24c^3} + \frac{g_0h_4}{8c^2} + \frac{g_1h_3}{2c^2} + \frac{g_2}{2c}\Bigr).\ \square$$

*Proof of the theorem on an endpoint with a slope.* Put $u = h(a) - h(x)$. Then $du = -h'(x)\,dx$ and $-h'(a) > 0$, so $u$ is a smooth increasing function near $a$, with $u(a) = 0$, and it has an inverse $x(u)$ on $[0, u_1]$. In the window, $e^{n(h-h(a))} = e^{-nu}$ and $dx = du/(-h'(x))$, so $\int_a^{x(u_1)}g\,e^{n(h - h(a))}dx = \int_0^{u_1}G(u)e^{-nu}du$. The lemma with $\alpha = 1$, $\lambda = 1$ and $\Gamma(j+1) = j!$ gives $\sum_j j!\,\gamma_j\,n^{-j-1}$ with an error of order $n^{-p-1}$. The rest of $J$ gives an exponentially small contribution by the tail estimate. For $\gamma_1$ put $\pi_0 = -h'(a) > 0$: $\gamma_1 = G'(0) = \frac{dG}{dx}\cdot\frac{dx}{du}$ at $a$, where $\frac{dx}{du} = 1/\pi_0$ and $\frac{dG}{dx} = \frac{g'}{\pi_0} + \frac{g\,h''}{\pi_0^2}$, because $\frac{d}{dx}\frac1{-h'} = \frac{h''}{(h')^2}$. $\square$

*Proof of the theorem on an endpoint with zero slope.* The straightening lemma applies on $[a, a + \delta)$ in the same way as in the interior (the formula $u = y\sqrt{2q(y)}$ with $y = x - a \ge 0$). In the window, $\int_a^{x(u_1)}g\,e^{n(h - h_0)}dx = \int_0^{u_1}G(u)e^{-nu^2/2}du$. The lemma with $\alpha = 2$, $\lambda = \frac12$ gives the terms $\gamma_j\,\Gamma(\frac{j+1}2)/(2(n/2)^{(j+1)/2}) = \gamma_j\,\Gamma(\frac{j+1}2)\,2^{(j-1)/2}\,n^{-(j+1)/2}$. The first is $\gamma_0\sqrt\pi\,2^{-1/2}n^{-1/2}$ with $\gamma_0 = g(a)\,x'(0) = g(a)/\sqrt c$, which is $\frac12g(a)\sqrt{2\pi/(nc)}$. $\square$

### Examples

**Example P5.5.28 (two proofs of Stirling's series).** The expansion of $n!$ is the one place in this chapter where a result proved earlier by the Euler-Maclaurin formula is reproved by a different method, and the two methods can be compared term by term. The Euler-Maclaurin proof gives $\ln n!$ as a series, and the Laplace method gives $n!$ itself. Taking the logarithm of the second, $\ln(1 + \frac1{12n} + \frac1{288n^2} - \frac{139}{51840n^3}) = \frac1{12n} - \frac1{360n^3} + O(n^{-4})$, which is the series of $\ln n!$ with the coefficients $B_2/2 = \frac1{12}$ and $B_4/12 = -\frac1{360}$. The coefficient of $n^{-2}$ in the logarithm is $\frac1{288} - \frac12\cdot\frac1{144} = 0$.

**Example P5.5.29 (a weight that vanishes at the peak).** For $g(x) = x^2$ and $h = 1 - \cosh x$ one has $c = 1$, $g_0 = g_1 = 0$, $g_2 = 2$, so the theorem gives $I(n) = \sqrt{2\pi/n}\,\bigl(\frac1n + O(n^{-2})\bigr)$. A weight with a double zero at the peak costs one full power of $n$. This is the value that Section 5.1 quoted, and the tests there agree with it.

### Exercises

1. [M22] Find the leading term of $\int_{-\infty}^{\infty}x^2e^{n(1-\cosh x)}dx$ and its relative correction of order $1/n$, and test them for $n = 100$.
2. [M20] Find the term in $1/n$ for $\int_{-\pi/2}^{\pi/2}\cos^nx\,dx$ from the formula of the theorem, and check it against $\sqrt\pi\,\Gamma(\frac{n+1}2)/\Gamma(\frac n2+1) = \sqrt{2\pi/n}\,(1 - \frac1{4n} + \cdots)$.
3. [M24] Find the first two terms of $\Gamma(n + a + 1)/\bigl(\sqrt{2\pi n}\,(n/e)^n n^a\bigr)$ for fixed $a$ by taking $g(t) = t^a$ in the integral for the gamma function, and test the result for $a = \frac12$ and $n = 50$.
4. [M22] Find the first three terms of $\int_0^\infty e^{-n(x + x^2)}dx$ from the theorem on an endpoint with a slope, and test them for $n = 100$ against the exact value $\frac12e^{n/4}\sqrt{\pi/n}\,\operatorname{erfc}(\sqrt n/2) = 0.00981094307$.
5. [M24] Find the first two terms of $\int_0^\infty e^{-n(\cosh x - 1)}dx$ and of $\int_0^\infty x\,e^{-n(\cosh x - 1)}dx$, and test them for $n = 50$. Explain why the first series runs in the powers $n^{-1/2-k}$ and the second in the powers $n^{-1-k}$.
6. [M23] Use the lemma on one-sided integrals with $\alpha = 4$ to find the leading term of $\int_{-1}^1e^{-nx^4}dx$, and test it for $n = 100$.
7. [M22] The series $\sum(-1)^kk!/n^{k+1}$ for $\int_0^\infty e^{-nu}/(1+u)\,du$ diverges. For $n = 10$ find the smallest term and the errors of the sums of the first $9$ and the first $10$ terms, using the value $0.0915633$.
8. [M25] Show by comparing coefficients that if $t(u) = 1 + u + b_2u^2 + \cdots$ solves $u^2/2 = t - 1 - \ln t$ then $b_2 = \frac13$ and $b_3 = \frac1{36}$, and find $b_4$.

### Lean

Nothing in this section has a Lean statement. The straightening lemma needs the inverse function theorem in one real variable together with smoothness of the inverse, and the lemma on one-sided integrals needs the integral of $u^je^{-\lambda nu^\alpha}$ in terms of `Real.Gamma`; both pieces exist in Mathlib, but no statement of the project joins them into the series of the theorems above. The Bernoulli coefficients of Stirling's series, which Example P5.5.28 recovers, are likewise proved only on paper.

### Notes and history

The change of variable that makes the exponent exactly quadratic is the one-dimensional form of the lemma of Morse. The lemma on one-sided integrals is the lemma that G. N. Watson proved in 1918 for $\alpha = 1$, and the series that it produces at an endpoint is in general divergent, as the example with $1/(1+u)$ shows.
