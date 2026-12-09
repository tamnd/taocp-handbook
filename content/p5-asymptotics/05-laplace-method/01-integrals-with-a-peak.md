---
title: Integrals with a peak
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
## Integrals with a peak

### Statement

Take the integral $\int_0^\infty x^n e^{-x}\,dx = n!$ and look at its integrand for $n = 50$. It is a smooth bump whose top is at $x = 50$ and whose height is about $10^{63}$, and it is smaller than one part in a million of that height once $x$ leaves the interval $[20, 100]$. The integral is the area of the bump, and the area is decided by the bump near its top. The same happens for $\int \cos^n x\,dx$, for the Beta integral and for every integral in which a high power, or $e^{n h(x)}$ with $n$ large, multiplies a fixed function: raising to the $n$th power exaggerates the differences between the values, and only the largest value survives.

Near the top the bump has the shape of a parabola on a logarithmic scale, and $e^{-cy^2/2}$ has an area that is known exactly. That is the whole method: replace the exponent by its quadratic Taylor polynomial at the maximum, integrate the Gaussian, and prove that nothing else matters. The proof is a matter of three estimates, one for the Gaussian error near the top, one for the part of the interval that is far from the top, and one for the Gaussian tails.

The assumptions about the exponent are the ones that make the top a single, sharp point.

**Definition P5.5.1 (nondegenerate peak).** Let $J$ be an interval and $h : J \to \mathbb R$ a continuous function. Say that $h$ has a *nondegenerate peak* at the interior point $x_0$ of $J$ when

1. $h$ is twice differentiable at $x_0$ (so $h'$ exists near $x_0$), and $h''(x_0) < 0$;
2. $h(x) < h(x_0)$ for every $x \ne x_0$ in $J$, and for each $\delta > 0$ the number $\eta(\delta) = h(x_0) - \sup\{h(x) : x \in J,\ |x - x_0| \ge \delta\}$ is positive.

Node: none · Lean: not yet stated

Throughout the chapter $h_0 = h(x_0)$ and $c = -h''(x_0) > 0$. The second condition asks for more than a unique maximum. If $J$ is bounded and closed, or if $h \to -\infty$ at the infinite ends of $J$, then a unique maximum already gives it, because the supremum over the part of $J$ at distance at least $\delta$ from $x_0$ is attained. If $h$ comes back up to $h_0$ at an end of $J$ that is not in $J$, the supremum is $h_0$ and the condition fails.

**Example P5.5.2.** On $J = (0, \infty)$ let $h(t) = \ln t - t$. Then $h'(t) = 1/t - 1$ vanishes only at $t = 1$, and $h''(t) = -1/t^2$, so $h''(1) = -1 < 0$. Also $h \to -\infty$ at both ends, so $h$ has a nondegenerate peak at $x_0 = 1$, with $h_0 = -1$ and $c = 1$.

**Example P5.5.3.** On $J = (-\pi/2, \pi/2)$ let $h(x) = \ln\cos x$. Then $h'(x) = -\tan x$ vanishes only at $0$, $h''(x) = -\sec^2 x$ gives $c = 1$, and $h \to -\infty$ at both ends. The peak is at $x_0 = 0$ with $h_0 = 0$. Three functions are not peaks in this sense. The function $-x^4$ has $h''(0) = 0$. The function $-|x|$ is not twice differentiable at $0$. The function $-(x^2-1)^2$ has two maxima, at $\pm 1$, and no unique one.

The first theorem says that the integral is asymptotic to the Gaussian area. The weight $g$ is any continuous function that does not spoil the integrability.

**Theorem P5.5.4 (leading term).** Let $h$ have a nondegenerate peak at $x_0 \in J$, let $g : J \to \mathbb R$ be continuous, and assume that for some $n_0 \ge 0$ the integral $\int_J |g(x)|\,e^{n_0 h(x)}\,dx$ is finite. Then $I(n) = \int_J g(x)\,e^{n h(x)}\,dx$ exists for every $n \ge n_0$, and
$$I(n)\,e^{-n h_0}\,\sqrt{\frac{n c}{2\pi}} \longrightarrow g(x_0) \qquad (n \to \infty).$$

Node: none · Lean: not yet stated

In words, $I(n) \sim g(x_0)\,e^{n h_0}\sqrt{2\pi/(n c)}$ when $g(x_0) \ne 0$, and $I(n) = o\bigl(e^{n h_0}/\sqrt n\bigr)$ when $g(x_0) = 0$. The theorem has an $o$ and no rate. The next theorem pays for a rate by asking for a third derivative of $h$, a Lipschitz bound on $g$, and a window in which both are controlled, and it states every constant.

**Theorem P5.5.5 (explicit error).** Keep the hypotheses of the theorem on the leading term, and suppose in addition that there are $\delta > 0$ and constants $K$, $L$ such that $[x_0 - \delta, x_0 + \delta] \subset J$ and on this interval

1. $h$ has a continuous third derivative with $|h'''| \le K$, and $\delta \le 3c/(2K)$;
2. $|g(x) - g(x_0)| \le L\,|x - x_0|$.

Put $g_0 = g(x_0)$, $\eta = \eta(\delta)$ and $A = \int_J |g|\,e^{n_0(h - h_0)}\,dx$. Then for every $n \ge \max(n_0, 1)$,
$$\Bigl|\,I(n)\,e^{-n h_0} - g_0\sqrt{\frac{2\pi}{n c}}\,\Bigr| \le \frac{4L}{nc} + \frac{8K|g_0|}{3\,n c^2} + \frac{2|g_0|\,e^{-n c\delta^2/2}}{n c\,\delta} + A\,e^{-(n - n_0)\eta}.$$
In particular $I(n)e^{-nh_0} = g_0\sqrt{2\pi/(nc)} + O(n^{-1})$, with the constants $n_1 = \max(n_0, 1)$ and $M = \dfrac{4L}{c} + \dfrac{8K|g_0|}{3c^2} + \dfrac{2|g_0|}{c\,\delta} + \dfrac{A\,e^{n_0\eta}}{e\,\eta}$ in the $O$.

Node: none · Lean: not yet stated

The constant $M$ comes from the display term by term. The third term is at most $2|g_0|/(nc\delta)$ because the exponential is at most $1$, and the fourth is $Ae^{n_0\eta}e^{-n\eta} \le Ae^{n_0\eta}/(e\,\eta\,n)$ because $te^{-t} \le 1/e$ for $t = n\eta$. So the error is $O(1/n)$, while the main term $g_0\sqrt{2\pi/(nc)}$ has the order $n^{-1/2}$; when $g_0 \ne 0$ the relative error is $O(n^{-1/2})$. A Lean statement of the theorem would take the form `TAOCP.BigOWith M n₀ f g` with these constants.

**Example P5.5.6 (the factorial).** Substitute $x = nt$ in $n! = \int_0^\infty x^n e^{-x}\,dx$: $n! = n^{n+1}\int_0^\infty t^n e^{-nt}\,dt = n^{n+1}\int_0^\infty e^{n(\ln t - t)}\,dt$. Here $h(t) = \ln t - t$ and $g = 1$, with $x_0 = 1$, $h_0 = -1$ and $c = 1$. The integrability hypothesis fails for $n_0 = 0$, since $\int_0^\infty 1\,dt$ is infinite, but it holds for $n_0 = 1$, because $\int_0^\infty e^{\ln t - t}\,dt = 1$. The theorem gives
$$n! \sim n^{n+1} e^{-n} \sqrt{2\pi/n} = \sqrt{2\pi n}\,(n/e)^n,$$
which is Stirling's approximation (the gamma function and its approximation are the subject of Chapter 4, and Theorem P5.3.44 proves the series by Euler-Maclaurin summation). The ratio of $n!$ to the right side is $1.0167840$ for $n = 5$, $1.0083654$ for $n = 10$ and $1.0016680$ for $n = 50$. It tends to $1$ like $1 + 1/(12n)$, and the next section explains why.

**Example P5.5.7 (powers of the cosine).** With $h = \ln\cos$, $g = 1$ and $J = (-\pi/2, \pi/2)$ the constants are $x_0 = 0$, $h_0 = 0$, $c = 1$ and $n_0 = 0$ ($\int_J 1\,dx = \pi$). So $\int_{-\pi/2}^{\pi/2}\cos^n x\,dx \sim \sqrt{2\pi/n}$. The integral is $\sqrt\pi\,\Gamma(\frac{n+1}2)/\Gamma(\frac n2 + 1)$ exactly. For $n = 10$ it is $0.7731263$ against $\sqrt{2\pi/10} = 0.7926654$, and for $n = 100$ it is $0.2500370$ against $0.2506628$. The ratios are $0.97535$ and $0.99750$. At these two values of $n$ the relative errors $0.02465$ and $0.00250$ are within $2$ percent of $1/(4n)$, far below the $n^{-1/2}$ that the explicit theorem proves, and Section 5.2 shows that $-1/(4n)$ is the true first correction.

**Example P5.5.8 (a double peak).** For $h(x) = -(x^2-1)^2$ on $\mathbb R$ the maximum is not unique, and the Gaussian formula for one peak gives half of the integral. The peaks at $x = \pm 1$ each have $h'' = -8$, so $c = 8$ and each contributes $\sqrt{2\pi/(8n)} = \sqrt{\pi/(4n)}$, together $\sqrt{\pi/n}$. The computed values of $\int_{\mathbb R} e^{-n(x^2-1)^2}dx / \sqrt{\pi/n}$ are $1.0215$ for $n = 10$, $1.0019$ for $n = 100$ and $1.00047$ for $n = 400$. The method applies to each peak after a split of the interval.

**Example P5.5.9 (a flat top).** For $h(x) = -x^4$ the second derivative at the maximum vanishes, and the scaling $x = n^{-1/4}s$ gives $\int_{\mathbb R} e^{-n x^4}\,dx = n^{-1/4}\int_{\mathbb R} e^{-s^4}\,ds$ exactly. The integral is of the order $n^{-1/4}$ and not $n^{-1/2}$, so the condition $h''(x_0) < 0$ cannot be dropped.

The proofs follow the plan above.

### Proof

The idea of both proofs is to cut $J$ in two, a small window around $x_0$ in which $h$ is a parabola up to a small error, and the rest, where $e^{n h}$ is smaller than $e^{n h_0}$ by a factor $e^{-n\eta}$ that beats every power of $n$. The window is handled by the substitution $y = x - x_0$ and by integrals of Gaussians, for which two facts are used.

For $a > 0$, $\int_{-\infty}^{\infty} e^{-a y^2}\,dy = \sqrt{\pi/a}$, and for $\delta > 0$
$$\int_{|y| \ge \delta} e^{-a y^2}\,dy \le \frac{e^{-a\delta^2}}{a\,\delta}.\tag{1}$$
The second follows from $e^{-ay^2} \le (y/\delta)\,e^{-ay^2}$ for $y \ge \delta$ and $\int_\delta^\infty y\,e^{-ay^2}\,dy = e^{-a\delta^2}/(2a)$, doubled for the two sides. The absolute moments are
$$\int_{\mathbb R}|y|\,e^{-a y^2}\,dy = \frac1a,\qquad \int_{\mathbb R}|y|^3 e^{-a y^2}\,dy = \frac1{a^2},\tag{2}$$
because $\int_0^\infty y^{2m+1}e^{-ay^2}dy = m!/(2a^{m+1})$ by $s = a y^2$.

The tail estimate of Step 3 below is the same in both proofs. For $n \ge n_0$ and $|x - x_0| \ge \delta$, $h(x) - h_0 \le -\eta(\delta)$, so
$$e^{n(h(x) - h_0)} = e^{n_0(h(x) - h_0)}\,e^{(n - n_0)(h(x) - h_0)} \le e^{n_0(h(x) - h_0)}\,e^{-(n - n_0)\eta(\delta)}.$$
Multiply by $|g(x)|$ and integrate over $\{x \in J : |x - x_0| \ge \delta\}$:
$$\int_{|x - x_0| \ge \delta}|g|\,e^{n(h - h_0)}\,dx \le A\,e^{-(n - n_0)\eta(\delta)},\qquad A = \int_J |g|\,e^{n_0(h - h_0)}\,dx < \infty.\tag{3}$$
This also shows that $I(n)$ exists for $n \ge n_0$, since the window is compact and the integrand is continuous there.

*Proof of the theorem on the leading term.* Write $s_n = \sqrt{2\pi/(nc)}$ and $g_0 = g(x_0)$. Fix $\varepsilon$ with $0 < \varepsilon < \frac12$.

Step 1, the window. Since $h$ is twice differentiable at $x_0$ with $h'(x_0) = 0$ (an interior maximum of a differentiable function), the Taylor formula with Peano's remainder gives $h(x_0 + y) = h_0 - \frac c2 y^2 + o(y^2)$ as $y \to 0$. Because $g$ is continuous, there is a $\delta > 0$ with $[x_0 - \delta, x_0 + \delta] \subset J$ such that for $|y| \le \delta$
$$\bigl|h(x_0 + y) - h_0 + \tfrac c2 y^2\bigr| \le \varepsilon\,\tfrac c2\,y^2,\qquad |g(x_0 + y) - g_0| \le \varepsilon.$$
Then for $|y| \le \delta$,
$$-(1+\varepsilon)\tfrac{c}{2}y^2 \le h(x_0 + y) - h_0 \le -(1-\varepsilon)\tfrac{c}{2}y^2.\tag{4}$$

Step 2, the Gaussian pieces. For $\sigma > 0$ put $\Gamma_n(\sigma) = \int_{|y| \le \delta} e^{-\sigma n c y^2/2}\,dy$. The Gaussian integral over $\mathbb R$ is $\sqrt{2\pi/(\sigma n c)} = s_n/\sqrt\sigma$, and by (1) with $a = \sigma n c/2$ the part outside the window is at most $\tau_n(\sigma) = 2e^{-\sigma n c\delta^2/2}/(\sigma n c\,\delta)$. So
$$\frac{s_n}{\sqrt\sigma} - \tau_n(\sigma) \le \Gamma_n(\sigma) \le \frac{s_n}{\sqrt\sigma}.\tag{5}$$
Split the integral over the window as $\int_{|y| \le \delta} g\,e^{n(h - h_0)} = g_0 L_n + M_n$, with $L_n = \int_{|y| \le \delta} e^{n(h - h_0)}\,dy$ and $M_n = \int_{|y| \le \delta}(g - g_0)\,e^{n(h - h_0)}\,dy$. By (4) and (5),
$$\frac{s_n}{\sqrt{1+\varepsilon}} - \tau_n(1+\varepsilon) \le \Gamma_n(1+\varepsilon) \le L_n \le \Gamma_n(1-\varepsilon) \le \frac{s_n}{\sqrt{1-\varepsilon}},\qquad |M_n| \le \varepsilon\,\Gamma_n(1-\varepsilon) \le \frac{\varepsilon\,s_n}{\sqrt{1-\varepsilon}}.$$

Step 3, the rest. The tail $T_n = \int_{|x - x_0| \ge \delta} g\,e^{n(h-h_0)}\,dx$ satisfies $|T_n| \le A\,e^{-(n-n_0)\eta(\delta)}$ by (3).

Step 4, the limit. Since $I(n)e^{-nh_0} = g_0L_n + M_n + T_n$, dividing by $s_n$ gives
$$\Bigl|\frac{I(n)e^{-nh_0}}{s_n} - g_0\Bigr| \le |g_0|\Bigl|\frac{L_n}{s_n} - 1\Bigr| + \frac{|M_n|}{s_n} + \frac{|T_n|}{s_n}.$$
The last term tends to $0$, because $s_n^{-1} = O(\sqrt n)$ and $\sqrt n\,e^{-(n-n_0)\eta} \to 0$. Likewise $\tau_n(\sigma)/s_n \to 0$. By the bounds of Step 2, $\limsup|L_n/s_n - 1| \le \max\{(1-\varepsilon)^{-1/2} - 1,\ 1 - (1+\varepsilon)^{-1/2}\}$ and $\limsup |M_n|/s_n \le \varepsilon(1-\varepsilon)^{-1/2}$. Thus the upper limit of the left side is at most $|g_0|\bigl((1-\varepsilon)^{-1/2} - 1\bigr) + \varepsilon(1-\varepsilon)^{-1/2}$, which tends to $0$ with $\varepsilon$. As $\varepsilon$ was arbitrary, the left side tends to $0$. $\square$

*Proof of the theorem on the explicit error.* Put $y = x - x_0$, $r(y) = h(x_0 + y) - h_0 + \frac c2 y^2$ and $s_n = \sqrt{2\pi/(nc)}$.

Step 1, the cubic remainder. For $|y| \le \delta$ Taylor's formula with Lagrange's remainder, with $h'(x_0) = 0$, $h''(x_0) = -c$, gives $r(y) = h'''(\xi)y^3/6$ for some $\xi$ between $x_0$ and $x_0 + y$, so $|r(y)| \le K|y|^3/6$. Since $|y| \le \delta \le 3c/(2K)$, $K|y|/6 \le c/4$, so $|r(y)| \le c y^2/4$ and
$$h(x_0 + y) - h_0 = -\tfrac c2 y^2 + r(y) \le -\tfrac c4 y^2.\tag{6}$$

Step 2, the main term. On the window, $g\,e^{n(h-h_0)} = g_0 e^{-ncy^2/2} + g_0\bigl(e^{n r} - 1\bigr)e^{-ncy^2/2} + (g - g_0)e^{n(h - h_0)}$, so that
$$\int_{|y| \le \delta} g\,e^{n(h-h_0)}\,dy = g_0 s_n - g_0\int_{|y| > \delta}e^{-ncy^2/2}dy + g_0 P_n + Q_n,$$
with $P_n = \int_{|y| \le \delta}(e^{nr} - 1)e^{-ncy^2/2}dy$ and $Q_n = \int_{|y| \le \delta}(g - g_0)e^{n(h - h_0)}dy$. By (1) with $a = nc/2$ the second term has size at most $2|g_0|e^{-nc\delta^2/2}/(nc\,\delta)$.

Step 3, the two corrections. The inequality $|e^t - 1| \le |t|\,e^{|t|}$ holds for all real $t$ (expand the exponential in its power series). With $|nr| \le n c y^2/4$ it gives $|e^{nr} - 1|\,e^{-ncy^2/2} \le (nK|y|^3/6)\,e^{ncy^2/4}e^{-ncy^2/2} = (nK|y|^3/6)\,e^{-ncy^2/4}$. By (2) with $a = nc/4$, $|P_n| \le \frac{nK}{6}\cdot\frac{16}{n^2c^2} = \frac{8K}{3nc^2}$. For $Q_n$, (6) and $|g - g_0| \le L|y|$ give $|Q_n| \le L\int_{\mathbb R}|y|\,e^{-ncy^2/4}dy = 4L/(nc)$.

Step 4, adding. The window contributes $g_0 s_n$ up to $4L/(nc) + 8K|g_0|/(3nc^2) + 2|g_0|e^{-nc\delta^2/2}/(nc\delta)$, and by (3) the rest contributes at most $A e^{-(n-n_0)\eta}$. This is the stated bound. For the last sentence: the right side is $O(1/n)$ while $g_0 s_n$ has the order $n^{-1/2}$. $\square$

### Examples

The explicit theorem is pessimistic, and the table shows by how much.

**Example P5.5.10 (the bound on the cosine integral).** Take $\int_{-\pi/2}^{\pi/2}\cos^n x\,dx$ again, with $g = 1$ (so $L = 0$, $g_0 = 1$, $n_0 = 0$, $A = \pi$) and $\delta = \frac12$. On $[-\frac12, \frac12]$, $h''' = -2\sec^2 x\tan x$ has absolute value at most $K = 2\sec^2(\frac12)\tan(\frac12) = 1.418689$, and $3c/(2K) = 1.0573 \ge \delta$. Also $\eta = -\ln\cos\frac12 = 0.130584$. The bound is $\frac{8K}{3n} + \frac{4e^{-n/8}}{n} + \pi e^{-0.130584\,n}$. The exact error is $|I(n) - \sqrt{2\pi/n}|$:

| $n$ | exact error | bound | bound over error |
|---|---|---|---|
| 10 | $0.019539$ | $1.3441$ | $69$ |
| 50 | $0.0017679$ | $0.080405$ | $45$ |
| 100 | $6.2586 \cdot 10^{-4}$ | $0.037839$ | $60$ |
| 1000 | $1.9814 \cdot 10^{-5}$ | $0.0037832$ | $191$ |

The bound is true but loose, and the last column shows it getting looser. The true error is of the order $n^{-3/2}$ (by Section 5.2, $n^{3/2}$ times the error tends to $\sqrt{2\pi}/4 = 0.6267$, and at $n = 1000$ it is already $0.6266$), because the cubic term of $h$ is odd and its first-order effect integrates to zero against the Gaussian. Step 3 of the proof takes absolute values, so it cannot see this cancellation and gets only $n^{-1}$; the next section keeps the cancellation.

**Example P5.5.11 (the Beta integral).** Let $B_n = \int_0^1 x^{2n}(1-x)^n\,dx = \dfrac{(2n)!\,n!}{(3n+1)!}$. Here $h(x) = 2\ln x + \ln(1-x)$ and $g = 1$. Then $h'(x) = 2/x - 1/(1-x)$ vanishes at $x_0 = \frac23$, $h''(x) = -2/x^2 - 1/(1-x)^2$ gives $c = \frac92 + 9 = \frac{27}{2}$, and $h_0 = 2\ln\frac23 + \ln\frac13 = \ln\frac{4}{27}$. So $B_n \sim (4/27)^n\sqrt{2\pi/(13.5\,n)} = (4/27)^n\sqrt{4\pi/(27n)}$. For $n = 10$ the ratio of the two sides is $0.97719$ and for $n = 100$ it is $0.99765$, so a tenfold $n$ makes the relative error ten times smaller, as for the factorial. The exponential $(4/27)^n$ is the value of the largest part of the integrand, and $\sqrt{4\pi/(27 n)}$ is the width of the bump. Stirling's formula (Theorem P5.3.44) applied to the three factorials gives the same asymptotic value, as it must.

**Example P5.5.12 (a weight that vanishes at the top).** The theorem gives only $o(\cdot)$ when $g(x_0) = 0$. For $g(x) = x^2$ and $h(x) = 1 - \cosh x$ on $\mathbb R$, the leading term is zero, and the true size is $\sqrt{2\pi/n}\cdot\frac1n$ by the next section. The computed ratio of $\int x^2 e^{n(1-\cosh x)}dx$ to $\sqrt{2\pi/n}/n$ is $0.94337$ for $n = 10$, $0.99382$ for $n = 100$ and $0.99938$ for $n = 1000$.

### Exercises

1. [10] Which of the following functions have a nondegenerate peak at $0$ on the interval $J$ named? (a) $-x^2/(1+x^2)$ on $\mathbb R$; (b) $-x^4$ on $\mathbb R$; (c) $-|x|$ on $\mathbb R$; (d) $\cos x - 1$ on $(-\pi, \pi)$; (e) $-x^2/(1+x^4)$ on $\mathbb R$.
2. [M20] Find the leading term of $\int_{-1}^{1}(1-x^2)^n\,dx$, and compare it for $n = 10$ and $n = 100$ with the exact value $\sqrt\pi\,\Gamma(n+1)/\Gamma(n + \frac32)$.
3. [M22] Find the leading term of $\int_0^\infty e^{-n(x + 1/x)}\,dx$ and test it for $n = 10$ and $n = 100$ with the exact value $2K_1(2n)$, where $K_1$ is the modified Bessel function of order $1$.
4. [M22] For $a, b > 0$ find the leading term of $\int_0^1 x^{an}(1-x)^{bn}\,dx$. Take $a = 2$, $b = 1$ and compare with $\frac{(2n)!\,n!}{(3n+1)!}$ for $n = 10$.
5. [M24] Let $h(x) = -(x^2-1)^2$ on $\mathbb R$. Split $\mathbb R$ at $0$ and use the leading term on each half to prove $\int_{\mathbb R}e^{nh} \sim \sqrt{\pi/n}$. What changes in the theorem when the peak is at an endpoint of $J$ with $h'' < 0$?
6. [M25] Let $g(x) = 1$ for $x < 0$ and $g(x) = 3$ for $x \ge 0$, and $h = \ln\cos$ on $(-\pi/2, \pi/2)$. Find the leading term of $\int g\,e^{nh}$, and say what replaces $g(x_0)$ in the theorem when $g$ has a jump at $x_0$.
7. [M20] Under the hypotheses of the theorem on the leading term with $g(x_0) \ne 0$, prove that $I(n+1)/I(n) \to e^{h_0}$.

### Lean

The project has no statement about the Laplace method. The leading term of Stirling's formula, which is the first example above, is in the project as `TAOCP.S1_2_11.eq19_stirling`, proved from the Stirling theorem of Mathlib; the derivation here, from the integral of the gamma function, has no Lean version. The explicit theorem is written to give constants, which is the form that `TAOCP.BigOWith` takes, and the Lean translation would have to carry them through the three steps of the proof.

### Notes and history

Laplace introduced the method in his memoir of 1774 on the probability of causes, where the integrals are of the Beta type of the example above, and he developed it in his treatise on probability of 1812. The estimate of the integral by the behaviour near the maximum is the real-variable half of the saddle point method of Chapter 10, in which the integration path in the complex plane is bent to pass through the maximum. The weakness of the proof above is the use of absolute values in the cubic term. It is removed in the next section by a change of variable that makes the exponent exactly quadratic.
